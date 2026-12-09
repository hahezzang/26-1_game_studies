"""Stage C step 1: inventory of Chzzk replay VODs from rostered channels inside each server window (D-047).

Input : data/rp/processed/roster.csv (02_roster.py)
Output: data/rp/processed/chzzk_vods.csv
        server, chzzk_id, streamer, role_class, video_no, video_id, title, publish_kst, duration_s,
        read_count, category, server_day (1 = first server day)
Uses the public api.chzzk.naver.com channel video list. 0.7 s between calls. Resumable per channel
via data/rp/raw/chzzk_channels/<server>_<chzzk_id>.json.
"""
import csv, json, time
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
ROSTER = ROOT / "data/rp/processed/roster.csv"
CACHE = ROOT / "data/rp/raw/chzzk_channels"
OUT = ROOT / "data/rp/processed/chzzk_vods.csv"

# KST windows from official opening (beta/test days excluded: 2024-11-24, 2025-05-24, 2026-09-13); server "day" starts at 06:00 KST so a 18:00-03:00 session is one day.
WINDOWS = {
    "bongnudo1": ("2024-11-26", "2024-12-17"),
    "kongbap": ("2025-05-25", "2025-06-09"),
    "bongnudo2": ("2026-09-14", "2026-10-05"),
}
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) Chrome/131 (course research)"


def channel_videos(cid, start):
    out, page = [], 0
    while True:
        r = S.get(f"https://api.chzzk.naver.com/service/v1/channels/{cid}/videos",
                  params=dict(sortType="LATEST", pagingType="PAGE", page=page, size=50), timeout=30)
        time.sleep(0.7)
        if r.status_code != 200:
            break
        c = r.json().get("content") or {}
        data = c.get("data") or []
        out += data
        if not data or data[-1]["publishDate"][:10] < start or page + 1 >= (c.get("totalPages") or 0):
            break
        page += 1
    return out


def server_day(publish, start):
    # replay publishDate is the stream END; subtract duration upstream if needed. Here: date of end - 6 h.
    d = datetime.strptime(publish, "%Y-%m-%d %H:%M:%S") - timedelta(hours=6)
    return (d.date() - datetime.strptime(start, "%Y-%m-%d").date()).days + 1


def main():
    roster = list(csv.DictReader(ROSTER.open()))
    chans = {}
    for r in roster:
        if r["chzzk_id"]:
            chans.setdefault((r["server"], r["chzzk_id"]), r)
    CACHE.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, ((srv, cid), r) in enumerate(sorted(chans.items())):
        start, end = WINDOWS[srv]
        cf = CACHE / f"{srv}_{cid}.json"
        if cf.exists():
            vids = json.loads(cf.read_text())
        else:
            vids = channel_videos(cid, start)
            cf.write_text(json.dumps(vids, ensure_ascii=False))
            print(f"[{i+1}/{len(chans)}] {srv} {r['streamer']}: {len(vids)} listed")
        for v in vids:
            p = v["publishDate"]
            if v.get("videoType") != "REPLAY" or not (start <= p[:10] <= end):
                continue
            rows.append(dict(server=srv, chzzk_id=cid, streamer=r["streamer"], role_class=r["role_class"],
                             video_no=v["videoNo"], video_id=v.get("videoId", ""), title=v["videoTitle"],
                             publish_kst=p, duration_s=v.get("duration"), read_count=v.get("readCount"),
                             category=v.get("videoCategoryValue", ""), server_day=server_day(p, start)))
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for srv in WINDOWS:
        sub = [x for x in rows if x["server"] == srv]
        hrs = sum(x["duration_s"] or 0 for x in sub) / 3600
        print(srv, len(sub), "VODs", round(hrs), "h", dict(Counter(x["role_class"] for x in sub)))


if __name__ == "__main__":
    main()
