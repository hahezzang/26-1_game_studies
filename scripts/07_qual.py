"""Qualitative layer: code slowness mentions with codebook dimensions, test frame differences,
and draw a stratified sample plus real examples for human reading (protocol §7.4).

A "mention" is a comment flagged by the lexicon (core `slow` or any extended term). Frame B
supplies depth; Frame A rates are not recomputed here. Rules come from research/qual_patterns.json
and are a FIRST PASS only: a human reads the sample and the rules get revised (README rule 3).

Outputs
  outputs/tables/qual_S1_dimensions.csv   what is called slow, by game (counts + % of mentions)
  outputs/tables/qual_S3_frames.csv       justification frames, by game, with a per-video test
  outputs/tables/qual_S4_S5_S6.csv        time norm, agency, trajectory
  outputs/qualitative_examples.md         real quoted examples per code per game, with IDs
  data/coded/qual_sample_for_reading.csv  stratified sample for human coding (blank code columns)

  python scripts/07_qual.py [--n-sample 300] [--frame B]
"""
from __future__ import annotations

import argparse
import json
import re

import numpy as np
import pandas as pd
from scipy import stats

from ytlib import CODED, PROCESSED, RESEARCH, ROOT, TABLES

PAT = json.loads((RESEARCH / "qual_patterns.json").read_text())
GROUPS = ["S1_dimension", "S3_frame", "S4_time_norm", "S5_agency", "S6_trajectory"]
COMPILED = {g: {k: [re.compile(p, re.I) for p in ps] for k, ps in PAT[g].items()} for g in GROUPS}
GAMES = ["gtav", "rdr2"]


def code(text: str) -> dict:
    out = {}
    for g, cats in COMPILED.items():
        hits = [k for k, rxs in cats.items() if any(rx.search(text) for rx in rxs)]
        out[g] = "|".join(hits)
    return out


def per_video_test(m: pd.DataFrame, group: str, cat: str):
    """Share of a video's mentions carrying this code, compared across games (Mann-Whitney)."""
    m = m.copy()
    m["hit"] = m[group].str.split("|").apply(lambda xs: cat in xs)
    v = m.groupby(["video_id", "game"], observed=True)["hit"].agg(["mean", "size"]).reset_index()
    v = v[v["size"] >= 5]
    a = v[v.game == "gtav"]["mean"]
    b = v[v.game == "rdr2"]["mean"]
    if len(a) < 3 or len(b) < 3:
        return np.nan, np.nan, len(a), len(b)
    u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    return p, a.mean() - b.mean(), len(a), len(b)


def table(m: pd.DataFrame, group: str, with_test: bool):
    rows = []
    tot = m.groupby("game").size()
    for cat in PAT[group]:
        hit = m[m[group].str.split("|").apply(lambda xs: cat in xs)]
        n = hit.groupby("game").size()
        r = {"code": cat}
        for g in GAMES:
            r[f"n_{g}"] = int(n.get(g, 0))
            r[f"pct_{g}"] = round(100 * n.get(g, 0) / tot.get(g, 1), 1)
        if with_test:
            p, d, na, nb = per_video_test(m, group, cat)
            r["p_mannwhitney"] = round(p, 4) if p == p else ""
            r["diff_gtav_minus_rdr2"] = round(d, 4) if d == d else ""
            r["videos_a_b"] = f"{na}/{nb}"
        rows.append(r)
    t = pd.DataFrame(rows).sort_values(f"n_rdr2", ascending=False)
    return t, tot


def examples(m: pd.DataFrame, group: str, per_cell: int = 3, maxlen: int = 240):
    """Real comments per code per game, longest first (more codable), with IDs."""
    out = []
    for cat in PAT[group]:
        for g in GAMES:
            sub = m[(m.game == g) & m[group].str.split("|").apply(lambda xs: cat in xs)]
            if sub.empty:
                continue
            sub = sub.assign(L=sub.text.str.len())
            sub = sub[(sub.L > 60) & (sub.L < 600)].nlargest(per_cell * 3, "like_count")
            for _, r in sub.head(per_cell).iterrows():
                t = re.sub(r"\s+", " ", r.text).strip()[:maxlen]
                out.append((group, cat, g, r.video_id, r.comment_id, r.like_count, t))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frame", default="B", choices=["A", "B", "all"])
    ap.add_argument("--n-sample", type=int, default=300)
    args = ap.parse_args()

    df = pd.read_parquet(PROCESSED / "comments.parquet")
    df = df[(df.snapshot == "base") & (df.game.isin(GAMES + ["both"]))]
    if args.frame != "all":
        df = df[df.frame == args.frame]
    m = df[df.core_slow | df.ext_any].copy()
    # comparison videos: assign the mention to whichever game it names, else drop
    comp = m.game == "both"
    m.loc[comp, "game"] = np.where(
        m.loc[comp, "text"].str.contains(r"\brdr|red dead", case=False, regex=True), "rdr2",
        np.where(m.loc[comp, "text"].str.contains(r"\bgta|grand theft", case=False, regex=True),
                 "gtav", "drop"))
    m = m[m.game.isin(GAMES)]
    codes = pd.DataFrame([code(t) for t in m.text], index=m.index)
    m = pd.concat([m, codes], axis=1)

    print(f"Frame {args.frame}: {len(m):,} slowness mentions "
          f"({(m.game == 'gtav').sum():,} GTA V / {(m.game == 'rdr2').sum():,} RDR2) "
          f"in {m.video_id.nunique()} videos\n")

    TABLES.mkdir(parents=True, exist_ok=True)
    ex = []
    for group, fname, test in [("S1_dimension", "qual_S1_dimensions.csv", True),
                               ("S3_frame", "qual_S3_frames.csv", True),
                               ("S4_time_norm", "qual_S4_S5_S6.csv", False),
                               ("S5_agency", None, False),
                               ("S6_trajectory", None, False)]:
        t, tot = table(m, group, test)
        if fname:
            t.to_csv(TABLES / fname, index=False)
        print(f"--- {group}  (denominator: GTA V {tot.get('gtav', 0):,}, RDR2 {tot.get('rdr2', 0):,} mentions)")
        print(t.to_string(index=False), "\n")
        ex += examples(m, group)

    md = ["# Qualitative examples (rule-based first pass, Frame " + args.frame + ")",
          "", "Real comments, quoted verbatim and cited by ID. Codes are a first pass from",
          "`research/qual_patterns.json` and are not validated (README rule 3).", ""]
    last = None
    for group, cat, g, vid, cid, likes, text in ex:
        if (group, cat) != last:
            md += [f"\n## {group} / {cat}", ""]
            last = (group, cat)
        md.append(f"- **{g}** ({likes} likes, `{vid}` / `{cid}`): {text}")
    (ROOT / "outputs" / "qualitative_examples.md").write_text("\n".join(md))

    CODED.mkdir(parents=True, exist_ok=True)
    g = m.groupby(["game", "window"], observed=True)
    n_per = max(1, args.n_sample // max(1, g.ngroups))
    idx = [i for _, sub in g for i in sub.sample(min(len(sub), n_per), random_state=7).index]
    samp = m.loc[idx]
    cols = ["comment_id", "video_id", "game", "frame", "window", "like_count", "text"] + GROUPS
    samp[cols].rename(columns={g: f"auto_{g}" for g in GROUPS}).assign(
        **{f"human_{g}": "" for g in GROUPS}, human_S2_evaluation="", note=""
    ).to_csv(CODED / "qual_sample_for_reading.csv", index=False)
    print(f"written: outputs/qualitative_examples.md ({len(ex)} examples)")
    print(f"written: data/coded/qual_sample_for_reading.csv ({len(samp)} mentions to read)")


if __name__ == "__main__":
    main()
