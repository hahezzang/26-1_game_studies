"""Stage B: YouTube search + metadata for the three RP servers (D-047).

research/rp_servers/yt_queries.csv -> search.list (ko, KR, order=relevance, 50/page, 100 units/call)
Logs: data/rp/raw/yt_search/<search_id>.json, data/rp/processed/yt_search_log.csv, yt_hits.csv
Metadata: data/rp/raw/yt_videos.jsonl. Then builds data/rp/processed/yt_videos.csv with a
server label from the title (a video naming another server than its query is relabelled).
Resumable; stops at --budget units for the Pacific quota day.

  python scripts/rp/03_yt_search.py [--budget 6000]
"""
from __future__ import annotations

import argparse, csv, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ytlib import YT, QuotaExceeded, iso_duration_s, read_jsonl, units_used_today, utcnow  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data/rp/raw"
PROC = ROOT / "data/rp/processed"
LOG = PROC / "yt_search_log.csv"
HITS = PROC / "yt_hits.csv"
VIDEOS = RAW / "yt_videos.jsonl"

RX = {  # title/description server labels, checked in this order
    # "봉누도 2일차" is season 1 day 2, so a bare 2 must not be followed by a day/episode word
    "bongnudo2": re.compile(r"봉누도\s*(2(?![\d일화부시탄주차편분년])|시즌\s*2|ii\b)", re.I),
    "kongbap": re.compile(r"콩밥\s*특별시|콩밥시|콩밥"),
    "bongnudo1": re.compile(r"봉누도"),
}


def append(path, row):
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)


def label(title, desc, published):
    t = f"{title}\n{desc[:500]}"
    for k, rx in RX.items():
        if rx.search(title):
            if k == "bongnudo2" and published < "2026-08-01":
                continue  # season 2 did not exist yet
            if k == "bongnudo1" and published >= "2026-08-01":
                return "bongnudo2?"  # 봉누도 without a 2 after season 2 was announced
            return k
    for k, rx in RX.items():
        if rx.search(t):
            return k
    return "none"


def build_table():
    hits = list(csv.DictReader(HITS.open())) if HITS.exists() else []
    q_of = {}
    for h in hits:
        q_of.setdefault(h["video_id"], set()).add(h["query_id"])
    rows = []
    for v in read_jsonl(VIDEOS):
        s, d, st = v["snippet"], v.get("contentDetails", {}), v.get("statistics", {})
        qs = sorted(q_of.get(v["id"], []))
        rows.append(dict(
            video_id=v["id"], channel_id=s["channelId"], channel_title=s["channelTitle"],
            title=s["title"], published_at=s["publishedAt"], duration_s=iso_duration_s(d.get("duration")),
            view_count=st.get("viewCount", ""), comment_count=st.get("commentCount", ""),
            live=bool(v.get("liveStreamingDetails")), server=label(s["title"], s.get("description", ""), s["publishedAt"]),
            query_server=";".join(sorted({q.rsplit("-", 1)[0] for q in qs})),
            frames=";".join(sorted({q.rsplit("-", 1)[1][0] for q in qs})), query_ids=";".join(qs),
            main_frame="B" if all(q.rsplit("-", 1)[1][0] == "B" for q in qs) else "A"))
    with (PROC / "yt_videos.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    print("videos by server label:", dict(Counter(r["server"] for r in rows)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=6000)
    ap.add_argument("--table-only", action="store_true")
    a = ap.parse_args()
    PROC.mkdir(parents=True, exist_ok=True); (RAW / "yt_search").mkdir(parents=True, exist_ok=True)
    if a.table_only:
        return build_table()
    done = {r["search_id"] for r in csv.DictReader(LOG.open())} if LOG.exists() else set()
    queries = list(csv.DictReader((ROOT / "research/rp_servers/yt_queries.csv").open()))
    yt = YT()
    seen = {v["id"] for v in read_jsonl(VIDEOS)} if VIDEOS.exists() else set()
    new = []
    for q in queries:
        token = None
        for page in range(1, int(q["pages"]) + 1):
            sid = f"{q['query_id']}-p{page}"
            saved = RAW / "yt_search" / f"{sid}.json"
            if sid in done:
                token = json.loads(saved.read_text()).get("nextPageToken") if saved.exists() else None
                if not token:
                    break
                continue
            if units_used_today() + 100 > a.budget:
                print("budget reached", file=sys.stderr); break
            p = {"part": "snippet", "q": q["query"], "type": "video", "maxResults": 50, "order": "relevance",
                 "relevanceLanguage": "ko", "regionCode": "KR", "publishedAfter": q["published_after"]}
            if q["published_before"]:
                p["publishedBefore"] = q["published_before"]
            if token:
                p["pageToken"] = token
            run = utcnow()
            try:
                res = yt.get("search", p, cost=100)
            except QuotaExceeded as e:
                print("quota stop", e, file=sys.stderr); break
            except RuntimeError as e:
                print(sid, "skipped:", e, file=sys.stderr); break
            saved.write_text(json.dumps(res))
            items = res.get("items", [])
            append(LOG, dict(search_id=sid, run_utc=run, query_id=q["query_id"], server=q["server"],
                             frame=q["frame"], theme=q["theme"], query=q["query"], page=page,
                             n_results=len(items), total_est=res.get("pageInfo", {}).get("totalResults", ""),
                             quota_units=100))
            for rank, it in enumerate(items, 1):
                vid = it["id"]["videoId"]
                append(HITS, dict(search_id=sid, query_id=q["query_id"], server=q["server"], frame=q["frame"],
                                  theme=q["theme"], rank=(page - 1) * 50 + rank, video_id=vid))
                if vid not in seen:
                    seen.add(vid); new.append(vid)
            print(sid, len(items))
            token = res.get("nextPageToken")
            if not token:
                break
    with VIDEOS.open("a") as out:
        for i in range(0, len(new), 50):
            res = yt.get("videos", {"part": "snippet,contentDetails,statistics,liveStreamingDetails",
                                    "id": ",".join(new[i:i + 50])}, cost=1)
            for it in res.get("items", []):
                it["retrieved_utc"] = utcnow(); out.write(json.dumps(it, ensure_ascii=False) + "\n")
    print(f"new videos {len(new)}; units {yt.units}; quota day {units_used_today()}")
    build_table()


if __name__ == "__main__":
    main()
