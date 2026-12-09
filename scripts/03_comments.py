"""Collect all comments and replies of selected videos (protocol §4, D-035).

- commentThreads.list, order=time, 100 per page (1 unit/page); missing replies via comments.list.
- Stored per video: data/raw/comments/<video_id>.jsonl.gz. Display names, profile images and
  channel URLs are dropped; author channel IDs become HMAC pseudonyms.
- Resumable: a video with a finished file is skipped unless --refresh is given
  (re-snapshots write <video_id>__<YYYYMMDD>.jsonl.gz).

Usage:
  python scripts/03_comments.py                       # data/processed/pilot_videos.csv
  python scripts/03_comments.py --videos path.csv --max-comments 20000
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import sys

from ytlib import PROCESSED, RAW, YT, CommentsDisabled, QuotaExceeded, pseudonym, units_used_today, utcnow

OUTDIR = RAW / "comments"
LOG = PROCESSED / "comment_fetch_log.csv"
LOG_FIELDS = ["video_id", "snapshot", "started_utc", "finished_utc", "status", "n_top", "n_reply",
              "reported_comment_count", "units", "capped", "replies_mode"]


def row_from(c, video_id, channel_id, parent_id, retrieved):
    s = c["snippet"]
    author = (s.get("authorChannelId") or {}).get("value")
    return {
        "comment_id": c["id"], "video_id": video_id, "parent_id": parent_id,
        "is_reply": parent_id is not None,
        "author_pid": pseudonym(author),
        "author_is_creator": bool(author and author == channel_id),
        "text": s.get("textOriginal") or s.get("textDisplay", ""),
        "published_at": s.get("publishedAt"), "updated_at": s.get("updatedAt"),
        "like_count": s.get("likeCount", 0), "retrieved_utc": retrieved,
    }


def fetch_video(yt, vid, channel_id, out, cap, full_replies=True):
    n_top = n_rep = 0
    token = None
    while True:
        params = {"part": "snippet,replies", "videoId": vid, "maxResults": 100, "order": "time",
                  "textFormat": "plainText"}
        if token:
            params["pageToken"] = token
        res = yt.get("commentThreads", params, cost=1)
        now = utcnow()
        for th in res.get("items", []):
            top = th["snippet"]["topLevelComment"]
            r = row_from(top, vid, channel_id, None, now)
            r["total_reply_count"] = th["snippet"].get("totalReplyCount", 0)
            out.write(json.dumps(r) + "\n")
            n_top += 1
            inline = th.get("replies", {}).get("comments", [])
            # Replies beyond the 5 returned inline cost 1 unit per thread (D-040).
            if full_replies and r["total_reply_count"] > len(inline):
                rtoken = None
                while True:
                    rp = {"part": "snippet", "parentId": top["id"], "maxResults": 100, "textFormat": "plainText"}
                    if rtoken:
                        rp["pageToken"] = rtoken
                    rr = yt.get("comments", rp, cost=1)
                    rnow = utcnow()
                    for c in rr.get("items", []):
                        out.write(json.dumps(row_from(c, vid, channel_id, top["id"], rnow)) + "\n")
                        n_rep += 1
                    rtoken = rr.get("nextPageToken")
                    if not rtoken:
                        break
            else:
                for c in inline:
                    out.write(json.dumps(row_from(c, vid, channel_id, top["id"], now)) + "\n")
                    n_rep += 1
        token = res.get("nextPageToken")
        if not token:
            return n_top, n_rep, False
        if cap and n_top + n_rep >= cap:
            return n_top, n_rep, True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", default=str(PROCESSED / "pilot_videos.csv"))
    ap.add_argument("--max-comments", type=int, default=0, help="0 = all (protocol §8)")
    ap.add_argument("--refresh", action="store_true", help="new dated snapshot even if a file exists")
    ap.add_argument("--replies", choices=["full", "inline", "frame"], default="frame",
                    help="full = every reply (1 unit per thread with >5); inline = only the <=5 that come "
                         "free with each thread; frame = full for Frame B videos, inline for Frame A (D-040)")
    ap.add_argument("--budget", type=int, default=9000)
    args = ap.parse_args()

    with open(args.videos) as f:
        vids = list(csv.DictReader(f))
    OUTDIR.mkdir(parents=True, exist_ok=True)
    yt = YT()
    day = utcnow()[:10].replace("-", "")
    for v in vids:
        vid = v["video_id"]
        final = OUTDIR / (f"{vid}__{day}.jsonl.gz" if args.refresh else f"{vid}.jsonl.gz")
        if final.exists():
            continue
        if units_used_today() >= args.budget:
            print("daily budget reached; rerun tomorrow to resume", file=sys.stderr)
            break
        frame = v.get("main_frame") or v.get("pilot_frame") or "A"
        full = args.replies == "full" or (args.replies == "frame" and frame == "B")
        tmp = final.with_suffix(".part")
        start, u0 = utcnow(), yt.units
        status, n_top, n_rep, capped = "ok", 0, 0, False
        try:
            with gzip.open(tmp, "wt") as out:
                n_top, n_rep, capped = fetch_video(yt, vid, v.get("channel_id", ""), out, args.max_comments, full)
            tmp.rename(final)
        except CommentsDisabled:
            status = "comments_disabled"
            tmp.unlink(missing_ok=True)
        except QuotaExceeded as e:
            tmp.unlink(missing_ok=True)
            print(f"quota stop at {vid}: {e}; rerun tomorrow", file=sys.stderr)
            break
        except RuntimeError as e:  # e.g. HTTP 400 processingFailure on one video (D-044)
            status = f"api_error: {str(e)[:80]}"
            tmp.unlink(missing_ok=True)
            print(f"{vid}: SKIPPED {status}", file=sys.stderr)
        new = not LOG.exists()
        with LOG.open("a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
            if new:
                w.writeheader()
            w.writerow({"video_id": vid, "snapshot": day, "started_utc": start, "finished_utc": utcnow(),
                        "status": status, "n_top": n_top, "n_reply": n_rep,
                        "reported_comment_count": v.get("comment_count", ""), "units": yt.units - u0,
                        "capped": capped, "replies_mode": "full" if full else "inline"})
        print(f"{vid}: {status} top={n_top} reply={n_rep} units={yt.units - u0} "
              f"replies={'full' if full else 'inline'}")
    print(f"units this run: {yt.units}; today: {units_used_today()}")


if __name__ == "__main__":
    main()
