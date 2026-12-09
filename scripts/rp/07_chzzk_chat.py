"""Stage C step 4: replay chat for the sampled VODs (D-047).

api.chzzk.naver.com/service/v1/videos/<no>/chats?playerMessageTime=<ms> pages forward through the
replay. Viewer IDs are replaced by an HMAC pseudonym (ytlib.pseudonym). Nicknames are not stored.
Output: data/rp/raw/chat/<video_no>.jsonl.gz  {t_ms, user_pid, text}
"""
import csv, gzip, json, sys, time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ytlib import pseudonym  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/rp/raw/chat"
S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0 (X11; Linux x86_64) Chrome/131 (course research)"


def fetch(vno, out):
    t, n, last = 0, 0, -1
    while True:
        for i in range(4):
            try:
                r = S.get(f"https://api.chzzk.naver.com/service/v1/videos/{vno}/chats",
                          params=dict(playerMessageTime=t, previousVideoChatSize=50), timeout=30)
                if r.status_code == 200:
                    break
            except requests.RequestException:
                pass
            time.sleep(5 * (i + 1))
        else:
            raise RuntimeError(f"chat fetch failed at {t}")
        c = r.json().get("content") or {}
        for m in c.get("videoChats") or []:
            out.write(json.dumps({"t_ms": m.get("playerMessageTime"), "user_pid": pseudonym(m.get("userIdHash")),
                                  "text": m.get("content", "")}, ensure_ascii=False) + "\n")
            n += 1
        nxt = c.get("nextPlayerMessageTime")
        if nxt is None or nxt <= last:
            return n
        last = t = nxt
        time.sleep(0.3)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for r in csv.DictReader((ROOT / "data/rp/processed/chzzk_sample.csv").open()):
        f = OUT / f"{r['video_no']}.jsonl.gz"
        if f.exists():
            continue
        tmp = f.with_suffix(".part")
        try:
            with gzip.open(tmp, "wt") as out:
                n = fetch(r["video_no"], out)
            tmp.rename(f)
            print(r["video_no"], r["server"], r["role_class"], n, "messages", flush=True)
        except RuntimeError as e:
            tmp.unlink(missing_ok=True)
            print(r["video_no"], "FAILED", e, flush=True)


if __name__ == "__main__":
    main()
