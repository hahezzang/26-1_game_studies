"""Main-sample video searches (D-039). Resumable across quota days.

Per query in research/queries_main.csv: search.list with videoDuration=medium (4–20 min, 2 pages)
and videoDuration=long (>20 min, 1 page), 50 results per page, 100 units per call.
Order: gta6, both, rdr2 (GTA VI launch-window urgency). Every call is logged in research/search_log.csv
with search_id M-<query_id>-<duration>-p<n>; logged calls are skipped on rerun.
New video IDs get videos.list metadata (1 unit / 50 IDs) -> data/raw/videos.jsonl.

  python scripts/01b_search_main.py [--budget 9500] [--round r1]
--round r2/r3 re-runs page 1 of every query later (day 7, day 14) to catch new uploads.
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
              "quota_units", "video_duration", "page", "round"]
HITS = PROCESSED / "search_hits.csv"
HIT_FIELDS = ["search_id", "run_utc", "query_id", "frame", "game", "rank", "video_id"]
VIDEOS = RAW / "videos.jsonl"
PLAN = {"r1": [("medium", 2), ("long", 1)], "r2": [("medium", 1), ("long", 1)], "r3": [("medium", 1), ("long", 1)]}
GAME_ORDER = {"gtav": 0, "both": 1, "rdr2": 2, "gta6": 3}  # GTA V first (D-041)


def ensure_log_header():
    """Older log rows (pilot) lack the last three columns; rewrite header once if needed."""
    if not SEARCH_LOG.exists():
        return
    with SEARCH_LOG.open() as f:
        rows = list(csv.DictReader(f))
        header = rows[0].keys() if rows else []
    if list(header) != LOG_FIELDS:
        with SEARCH_LOG.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
            w.writeheader()
            for r in rows:
                w.writerow({k: r.get(k, "") for k in LOG_FIELDS} | {"round": r.get("round") or "pilot"})


def append_csv(path, fields, row):
    new = not path.exists()
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)


def fetch_metadata(yt, ids):
    with VIDEOS.open("a") as out:
        for i in range(0, len(ids), 50):
            res = yt.get("videos", {"part": "snippet,contentDetails,statistics,player,liveStreamingDetails",
                                    "id": ",".join(ids[i:i + 50]), "maxWidth": 640}, cost=1)
            for it in res.get("items", []):
                it["retrieved_utc"] = utcnow()
                out.write(json.dumps(it) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=9500)
    ap.add_argument("--round", default="r1", choices=list(PLAN))
    args = ap.parse_args()

    ensure_log_header()
    done = set()
    if SEARCH_LOG.exists():
        with SEARCH_LOG.open() as f:
            done = {r["search_id"] for r in csv.DictReader(f)}
    with (RESEARCH / "queries_main.csv").open() as f:
        queries = sorted(csv.DictReader(f), key=lambda q: (GAME_ORDER[q["game"]], q["frame"], q["query_id"]))

    yt = YT()
    seen = {v["id"] for v in read_jsonl(VIDEOS)}
    new_ids, stop = [], False
    for q in queries:
        for dur, pages in PLAN[args.round]:
            token = None
            for page in range(1, pages + 1):
                sid = f"M-{q['query_id']}-{dur}-p{page}" + ("" if args.round == "r1" else f"-{args.round}")
                if sid in done:  # resume: take the next-page token from the saved response
                    saved = RAW / "search" / f"{sid}.json"
                    token = json.loads(saved.read_text()).get("nextPageToken") if saved.exists() else None
                    if not token:
                        break
                    continue
                if units_used_today() + 100 > args.budget:
                    stop = True
                    break
                params = {"part": "snippet", "q": q["query"], "type": "video", "maxResults": 50,
                          "order": "relevance", "relevanceLanguage": "en", "videoDuration": dur}
                if q["published_after"]:
                    params["publishedAfter"] = q["published_after"]
                if q["published_before"]:
                    params["publishedBefore"] = q["published_before"]
                if token:
                    params["pageToken"] = token
                run_utc = utcnow()
                try:
                    res = yt.get("search", params, cost=100)
                except QuotaExceeded as e:
                    print(f"quota stop: {e}", file=sys.stderr)
                    stop = True
                    break
                except RuntimeError as e:  # transient API failure: skip this query (D-044)
                    print(f"{sid}: SKIPPED after API error: {e}", file=sys.stderr)
                    break
                (RAW / "search").mkdir(parents=True, exist_ok=True)
                (RAW / "search" / f"{sid}.json").write_text(json.dumps(res))
                items = res.get("items", [])
                append_csv(SEARCH_LOG, LOG_FIELDS, {
                    "search_id": sid, "run_utc": run_utc, "query_id": q["query_id"], "frame": q["frame"],
                    "game": q["game"], "query": q["query"], "published_after": q["published_after"],
                    "published_before": q["published_before"], "relevance_language": "en", "order": "relevance",
                    "n_results": len(items), "total_results_estimate": res.get("pageInfo", {}).get("totalResults", ""),
                    "quota_units": 100, "video_duration": dur, "page": page, "round": args.round})
                for rank, it in enumerate(items, 1):
                    vid = it["id"]["videoId"]
                    append_csv(HITS, HIT_FIELDS, {"search_id": sid, "run_utc": run_utc, "query_id": q["query_id"],
                                                  "frame": q["frame"], "game": q["game"],
                                                  "rank": (page - 1) * 50 + rank, "video_id": vid})
                    if vid not in seen:
                        seen.add(vid)
                        new_ids.append(vid)
                print(f"{sid}: {len(items)}")
                token = res.get("nextPageToken")
                if not token:
                    break
            if stop:
                break
        if stop:
            break
    try:  # always fetch metadata for what was found, even after an error above (D-044)
        fetch_metadata(yt, new_ids)
    except Exception as e:
        print(f"metadata fetch stopped: {e}; run 01c_backfill_metadata.py", file=sys.stderr)
    remaining = sum(1 for q in queries for d, p in PLAN[args.round] for n in range(1, p + 1)
                    if (f"M-{q['query_id']}-{d}-p{n}" + ("" if args.round == "r1" else f"-{args.round}"))
                    not in done) - (yt.units // 100)
    print(f"new videos: {len(new_ids)}; units this run: {yt.units}; quota day: {units_used_today()}; "
          f"search calls left this round (approx): {max(remaining, 0)}")


if __name__ == "__main__":
    main()
