"""Build coding units for the voluntariness study (research/coding_guide_vif.md).

yt  : all GTA V / RDR2 slowness mentions (Frame A+B, core or extended lexicon) from data/processed/comments.parquet
rp  : Korean RP-server YouTube comments flagged by research/rp_servers/lexicon_rp.json (any code)
Output: data/vif/units_<layer>.parquet  (unit_id, layer, group, cluster, text, likes, ...)
"""
import gzip, json, re, sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/vif"; OUT.mkdir(parents=True, exist_ok=True)


def yt():
    df = pd.read_parquet(ROOT / "data/processed/comments.parquet")
    df = df[(df.snapshot == "base") & df.game.isin(["gtav", "rdr2"]) & (df.core_slow | df.ext_any)]
    u = pd.DataFrame({"unit_id": df.comment_id, "layer": "yt", "group": df.game, "cluster": df.video_id,
                      "frame": df.frame, "text": df.text.str.slice(0, 1500), "likes": df.like_count})
    return u


def rp():
    lex = {k: re.compile(v, re.I) for k, v in json.loads((ROOT / "research/rp_servers/lexicon_rp.json").read_text()).items()
           if not k.startswith("_")}
    v = pd.read_csv(ROOT / "data/rp/processed/yt_comment_queue.csv")
    rows = []
    for _, r in v.iterrows():
        f = ROOT / "data/raw/comments" / f"{r.video_id}.jsonl.gz"
        if not f.exists():
            continue
        for line in gzip.open(f, "rt"):
            c = json.loads(line)
            t = c["text"] or ""
            hits = [k for k, rx in lex.items() if rx.search(t)]
            if hits and len(t) >= 8:
                rows.append(dict(unit_id=c["comment_id"], layer="rp", group=r.server, cluster=r.video_id, frame="",
                                 text=t[:1500], likes=c["like_count"], rp_codes="|".join(hits)))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["yt", "rp"]:
        u = {"yt": yt, "rp": rp}[name]().drop_duplicates("unit_id")
        u.to_parquet(OUT / f"units_{name}.parquet", index=False)
        print(name, len(u), u.groupby("group").size().to_dict())
