"""Probe which key files still have quota today, without printing any key value.

Quota is per Google Cloud project, not per key, so keys from one project share one pool.
One `videos.list` call costs 1 unit and tells us whether that project's pool is exhausted.

  python scripts/probe_keys.py            # probe line 1 of each known key file
  python scripts/probe_keys.py --all      # probe every line of every file (1 unit each)
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import requests

SOURCES = [
    ("A_shared_old", "/home3/hahely/shorts/us/api_keys.txt"),
    ("B_en_allcomments", "/home3/hahely/shorts/us/allcomments/api_keys.txt"),
    ("C_kr_allcomments", "/home3/hahely/shorts/kor/all comments/api_keys.txt"),
]
URL = "https://www.googleapis.com/youtube/v3/videos"


def fingerprint(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()[:8]


def probe(key: str):
    r = requests.get(URL, params={"part": "id", "id": "dQw4w9WgXcQ", "key": key}, timeout=30)
    if r.status_code == 200:
        return "OK", ""
    try:
        err = r.json()["error"]["errors"][0]
        return err.get("reason", "?"), err.get("message", "")[:70]
    except Exception:
        return f"HTTP{r.status_code}", r.text[:70]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    for label, path in SOURCES:
        p = Path(path)
        if not p.exists():
            print(f"{label}: file missing")
            continue
        keys = [k.strip() for k in p.read_text().splitlines() if k.strip()]
        lines = range(1, len(keys) + 1) if args.all else [1]
        for n in lines:
            reason, msg = probe(keys[n - 1])
            print(f"{label:18} line {n:>2}  fp={fingerprint(keys[n - 1])}  {reason:22} {msg}")


if __name__ == "__main__":
    main()
