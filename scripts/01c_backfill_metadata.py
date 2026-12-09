"""Fetch videos.list metadata for search hits that have none yet (D-044).

01b_search_main.py fetches metadata at the end of its run, so a crash in the search loop
leaves logged hits without metadata and they never reach selection. This recovers them.
Cost: 1 unit per 50 videos.

  python scripts/01c_backfill_metadata.py [--budget 9500]
"""
from __future__ import annotations

import argparse
import csv
import json

from ytlib import PROCESSED, RAW, YT, QuotaExceeded, read_jsonl, units_used_today, utcnow

VIDEOS = RAW / "videos.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=9500)
    args = ap.parse_args()

    have = {v["id"] for v in read_jsonl(VIDEOS)}
    with (PROCESSED / "search_hits.csv").open() as f:
        wanted = {h["video_id"] for h in csv.DictReader(f)}
    missing = sorted(wanted - have)
    print(f"hits {len(wanted):,}, with metadata {len(have & wanted):,}, missing {len(missing):,} "
          f"(~{len(missing) // 50 + 1} units)")
    if not missing:
        return

    yt = YT()
    got = 0
    with VIDEOS.open("a") as out:
        for i in range(0, len(missing), 50):
            if units_used_today() + 1 > args.budget:
                print("budget reached; rerun to resume")
                break
            try:
                res = yt.get("videos", {"part": "snippet,contentDetails,statistics,player,"
                                                "liveStreamingDetails",
                                        "id": ",".join(missing[i:i + 50]), "maxWidth": 640}, cost=1)
            except QuotaExceeded as e:
                print(f"quota stop: {e}; rerun tomorrow")
                break
            except RuntimeError as e:
                print(f"batch {i // 50} skipped: {e}")
                continue
            for it in res.get("items", []):
                it["retrieved_utc"] = utcnow()
                out.write(json.dumps(it) + "\n")
                got += 1
    print(f"added {got:,} videos; units this run {yt.units}; quota day {units_used_today()}")


if __name__ == "__main__":
    main()
