"""Run the logged video searches (protocol §2) and fetch metadata for every hit.

Per query: one search.list page of 50 results (100 units), logged in research/search_log.csv.
New video IDs: videos.list (1 unit per 50 IDs) -> data/raw/videos.jsonl.

Usage:
  python scripts/01_search.py                 # all queries in research/queries.csv
  python scripts/01_search.py --frame A --dry-run
"""
from __future__ import annotations

import argparse
import csv
import json
import sys

from ytlib import PROCESSED, RAW, RESEARCH, YT, QuotaExceeded, read_jsonl, units_used_today, utcnow

SEARCH_LOG = RESEARCH / "search_log.csv"
LOG_FIELDS = ["search_id", "run_utc", "query_id", "frame", "game", "query", "published_after",
              "published_before", "relevance_language", "order", "n_results", "total_results_estimate",
              "quota_units"]
HITS = PROCESSED / "search_hits.csv"
HIT_FIELDS = ["search_id", "run_utc", "query_id", "frame", "game", "rank", "video_id"]
VIDEOS = RAW / "videos.jsonl"


def append_csv(path, fields, row):
    new = not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frame", choices=["A", "B"])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--budget", type=int, default=8000, help="stop before today's units exceed this")
    args = ap.parse_args()

    with (RESEARCH / "queries.csv").open() as f:
        queries = [q for q in csv.DictReader(f) if not args.frame or q["frame"] == args.frame]
    print(f"{len(queries)} queries, ~{len(queries) * 100} search units")
    if args.dry_run:
        for q in queries:
            print(q["query_id"], q["frame"], q["game"], repr(q["query"]), q["published_after"], q["published_before"])
        return

    yt = YT()
    run_day = utcnow()[:10].replace("-", "")
    seen = {v["id"] for v in read_jsonl(VIDEOS)}
    new_ids: list[str] = []
    try:
        for q in queries:
            if units_used_today() + 100 > args.budget:
                print("budget reached; stopping", file=sys.stderr)
                break
            sid = f"S{run_day}-{q['query_id']}"
            params = {"part": "snippet", "q": q["query"], "type": "video", "maxResults": 50,
                      "order": "relevance", "relevanceLanguage": "en", "safeSearch": "none"}
            if q["published_after"]:
                params["publishedAfter"] = q["published_after"]
            if q["published_before"]:
                params["publishedBefore"] = q["published_before"]
            run_utc = utcnow()
            res = yt.get("search", params, cost=100)
            (RAW / "search").mkdir(parents=True, exist_ok=True)
            (RAW / "search" / f"{sid}.json").write_text(json.dumps(res))
            items = res.get("items", [])
            append_csv(SEARCH_LOG, LOG_FIELDS, {
                "search_id": sid, "run_utc": run_utc, "query_id": q["query_id"], "frame": q["frame"],
                "game": q["game"], "query": q["query"], "published_after": q["published_after"],
                "published_before": q["published_before"], "relevance_language": "en", "order": "relevance",
                "n_results": len(items), "total_results_estimate": res.get("pageInfo", {}).get("totalResults", ""),
                "quota_units": 100})
            for rank, it in enumerate(items, 1):
                vid = it["id"]["videoId"]
                append_csv(HITS, HIT_FIELDS, {"search_id": sid, "run_utc": run_utc, "query_id": q["query_id"],
                                              "frame": q["frame"], "game": q["game"], "rank": rank, "video_id": vid})
                if vid not in seen:
                    seen.add(vid)
                    new_ids.append(vid)
            print(f"{sid}: {len(items)} hits")
    except QuotaExceeded as e:
        print(f"quota stop: {e}", file=sys.stderr)

    # metadata for new videos
    with VIDEOS.open("a") as out:
        for i in range(0, len(new_ids), 50):
            res = yt.get("videos", {"part": "snippet,contentDetails,statistics,player,liveStreamingDetails",
                                    "id": ",".join(new_ids[i:i + 50]), "maxWidth": 640}, cost=1)
            for it in res.get("items", []):
                it["retrieved_utc"] = utcnow()
                out.write(json.dumps(it) + "\n")
    print(f"new videos: {len(new_ids)}; units this run: {yt.units}; today: {units_used_today()}")


if __name__ == "__main__":
    main()
