"""Flag slowness talk with research/lexicon.json, assign comment windows, draw pilot check samples.

Outputs
  data/processed/comments.parquet           one row per comment, with flags and window
  outputs/tables/pilot_flag_summary.csv     rates per 1,000 comments by frame x game x window
  data/coded/check_core_precision.csv       200 core-flagged comments for manual precision check
  data/coded/check_extended_miss.csv        200 extended-only comments for miss-rate check
(search_strategy.md §3.4)
"""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
import re
from pathlib import Path

import pandas as pd

from ytlib import CODED, PROCESSED, RAW, RESEARCH, TABLES

LEX = json.loads((RESEARCH / "lexicon.json").read_text())
I = re.I
CORE = [re.compile(p, I) for p in LEX["core"]]
EXT = {g: [re.compile(p, I) for p in ps] for g, ps in LEX["extended"].items()}
EXCL = [re.compile(p, I) for p in LEX["exclude"]]
ROUTE = {g: [re.compile(p, I) for p in ps] for g, ps in LEX["route"].items()}

# protocol §3, applied to comment publication time. Windows are per game (D-041).
WINDOWS = {
    "gtav": [("V1", "2013-09-17", "2014-02-01"),   # console launch
             ("V2", "2015-04-14", "2015-10-01"),   # PC launch
             ("V3", "2023-01-01", "2100-01-01")],  # retrospective, overlaps RDR2 W3
    "rdr2": [("W1", "2018-10-26", "2019-01-01"), ("W2", "2019-11-05", "2020-01-01"),
             ("W3", "2023-01-01", "2100-01-01")],
    "gta6": [("W4a", "2023-12-05", "2026-10-29"), ("W4b", "2026-10-29", "2026-11-19"),
             ("W5", "2026-11-19", "2100-01-01")],
}
WINDOWS["both"] = WINDOWS["gtav"][2:]          # GTA V vs RDR2 comparison videos
WINDOWS["both_vi"] = WINDOWS["gta6"]


def window(game, ts):
    d = (ts or "")[:10]
    for name, a, b in WINDOWS.get(game, []):
        if a <= d < b:
            return name
    return "other"


def core_hit(text):
    """Core 'slow' match after removing excluded senses (slow-mo, slowed+reverb, slow internet...)."""
    t = text
    for rx in EXCL:
        t = rx.sub(" ", t)
    return any(rx.search(t) for rx in CORE)


def flags(text):
    out = {"core_slow": core_hit(text),
           "excluded_sense": any(rx.search(text) for rx in EXCL)}
    for g, rxs in EXT.items():
        out[f"ext_{g}"] = any(rx.search(text) for rx in rxs)
    for g, rxs in ROUTE.items():
        out[f"route_{g}"] = any(rx.search(text) for rx in rxs)
    out["ext_any"] = any(out[f"ext_{g}"] for g in EXT)
    return out


def norm_hash(text):
    t = re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", text.lower())).strip()
    return hashlib.sha1(t.encode()).hexdigest()[:12]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--videos", default=str(PROCESSED / "main_videos.csv"))
    ap.add_argument("--out", default=str(PROCESSED / "comments.parquet"))
    args = ap.parse_args()

    vids = pd.read_csv(args.videos, dtype=str)
    fcol = "main_frame" if "main_frame" in vids.columns else "pilot_frame"
    ccol = "main_cell" if "main_cell" in vids.columns else "pilot_cell"
    meta = vids.set_index("video_id")[[fcol, ccol, "game"]].rename(
        columns={fcol: "pilot_frame", ccol: "pilot_cell"})
    rows = []
    for p in sorted((RAW / "comments").glob("*.jsonl.gz")):
        vid = p.name.split(".jsonl")[0].split("__")[0]
        snap = p.name.split("__")[1][:8] if "__" in p.name else "base"
        if vid not in meta.index:
            continue
        m = meta.loc[vid]
        with gzip.open(p, "rt") as f:
            for line in f:
                c = json.loads(line)
                rows.append({**c, "snapshot": snap, "frame": m["pilot_frame"], "cell": m["pilot_cell"],
                             "game": m["game"], "window": window(m["game"], c["published_at"]),
                             "text_hash": norm_hash(c["text"]), **flags(c["text"])})
    df = pd.DataFrame(rows)
    df["dup_n"] = df.groupby("text_hash")["comment_id"].transform("count")
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)

    base = df[df["snapshot"] == "base"]
    g = base.groupby(["frame", "game", "window"])
    summ = g.agg(n_comments=("comment_id", "size"), n_videos=("video_id", "nunique"),
                 core=("core_slow", "sum"), ext_any=("ext_any", "sum")).reset_index()
    summ["core_per_1000"] = (summ["core"] / summ["n_comments"] * 1000).round(2)
    summ["ext_per_1000"] = (summ["ext_any"] / summ["n_comments"] * 1000).round(2)
    TABLES.mkdir(parents=True, exist_ok=True)
    summ.to_csv(TABLES / "pilot_flag_summary.csv", index=False)
    print(summ.to_string(index=False))
    print("note: Frame B rates are not prevalence estimates (protocol §2)")

    CODED.mkdir(parents=True, exist_ok=True)
    cols = ["comment_id", "video_id", "game", "frame", "window", "text"]
    core = base[base["core_slow"]].drop_duplicates("text_hash")
    core.sample(min(200, len(core)), random_state=1)[cols].assign(
        is_slowness_talk="", note="").to_csv(CODED / "check_core_precision.csv", index=False)
    miss = base[base["ext_any"] & ~base["core_slow"]].drop_duplicates("text_hash")
    miss.sample(min(200, len(miss)), random_state=1)[cols].assign(
        is_slowness_talk="", note="").to_csv(CODED / "check_extended_miss.csv", index=False)
    print(f"comments: {len(df)}; core-flagged: {int(df.core_slow.sum())}; samples written to {CODED}")


if __name__ == "__main__":
    main()
