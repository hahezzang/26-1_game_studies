"""Main-sample selection (D-039). Same automatic rules as the pilot (02_select_pilot.assess).

Cells and caps: A-gta6 700, A-rdr2 700, A-both 200, B-gta6 400, B-rdr2 400 (take all if fewer pass).
A video found by any Frame A query is assigned to Frame A (baseline); `frames` keeps every frame it was
found by, so Frame B analyses can also use A∩B videos. Max 5 videos per channel per cell.
Rows are ordered by collection priority: gta6, both, rdr2; then best search rank.
Output: data/processed/main_videos.csv (human_check column kept from earlier runs).
"""
from __future__ import annotations

import csv
import importlib.util
from collections import defaultdict
from pathlib import Path

from ytlib import PROCESSED

spec = importlib.util.spec_from_file_location("pilot", Path(__file__).with_name("02_select_pilot.py"))
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)

# Topic 6 pair = GTA V vs RDR2. GTA VI is the short ending, capped at 200 videos (D-041).
CAPS = {"A-gtav": 700, "A-rdr2": 700, "A-both": 250,
        "B-gtav": 400, "B-rdr2": 400,
        "A-gta6": 100, "B-gta6": 100, "A-both_vi": 30}
PER_CHANNEL = 5
# Collection order: GTA V first (nothing collected yet), then the comparison pair, then the ending.
PRIORITY = {"gtav": 0, "both": 1, "rdr2": 2, "gta6": 3, "both_vi": 4}
OUT = PROCESSED / "main_videos.csv"


def main():
    videos, hits = pilot.load()
    rows = [pilot.assess(videos[v], hs) for v, hs in hits.items() if v in videos]
    ok = [r for r in rows if r["auto_ok"] and r["game"] in PRIORITY]
    for r in ok:
        r["main_frame"] = "A" if "A" in r["frames"].split("|") else "B"
        r["main_cell"] = f"{r['main_frame']}-{r['game']}"
    ok.sort(key=lambda r: (r["best_rank"], -int(r["view_count"] or 0)))

    prev = {}
    if OUT.exists():
        with OUT.open() as f:
            prev = {r["video_id"]: r for r in csv.DictReader(f)}

    picked, n_cell, n_ch = [], defaultdict(int), defaultdict(int)
    for r in ok:
        c = r["main_cell"]
        if c not in CAPS or n_cell[c] >= CAPS[c] or n_ch[(c, r["channel_id"])] >= PER_CHANNEL:
            continue
        n_cell[c] += 1
        n_ch[(c, r["channel_id"])] += 1
        p = prev.get(r["video_id"], {})
        picked.append({**r, "human_check": p.get("human_check", ""), "human_note": p.get("human_note", "")})
    picked.sort(key=lambda r: (PRIORITY[r["game"]], r["main_frame"], r["best_rank"]))

    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(picked[0].keys()))
        w.writeheader()
        w.writerows(picked)
    for c in CAPS:
        print(f"{c}: {n_cell[c]}/{CAPS[c]}")
    print(f"main videos: {len(picked)}; reported comments: "
          f"{sum(int(r['comment_count'] or 0) for r in picked):,}")


if __name__ == "__main__":
    main()
