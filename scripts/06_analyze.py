"""Significance tests for the slowness-rate comparison (protocol §7).

Comments are nested in videos, so a plain chi-square over pooled comments treats 100k
correlated observations as independent and will call almost anything significant. Every test
here clusters by video:

  1. video-level rates  -> Mann-Whitney U on per-video rates (no distributional assumption)
  2. GEE logistic       -> comment-level model, exchangeable working correlation, cluster = video
  3. bootstrap CI       -> resample videos (not comments) for the rate difference
  4. log-odds collocates (Monroe, Colaresi & Quinn 2008) for what "slow" attaches to
  5. post-hoc power     -> videos per arm needed to detect the observed difference

Frame A only for rates (protocol §2). Usage:
  python scripts/06_analyze.py --a gtav --b rdr2        # the Topic 6 pair
  python scripts/06_analyze.py --a gta6 --b rdr2 --window-a W5 --window-b W1
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter

import numpy as np
import pandas as pd
from scipy import stats

from ytlib import PROCESSED, TABLES

MIN_COMMENTS = 30  # videos with fewer comments give unstable rates


def video_rates(df, flag):
    g = df.groupby(["video_id", "game"], observed=True)
    out = g.agg(n=("comment_id", "size"), k=(flag, "sum")).reset_index()
    out["rate"] = out["k"] / out["n"]
    return out[out["n"] >= MIN_COMMENTS]


def gee_logit(df, flag):
    """Comment-level logistic with video as cluster. Returns (coef, se, p, OR)."""
    import statsmodels.api as sm
    d = df[["video_id", "game", flag]].copy()
    d["y"] = d[flag].astype(int)
    d["x"] = (d["game"] == d["game"].iloc[0]).astype(int)  # arm indicator
    codes = pd.Categorical(d["video_id"]).codes
    m = sm.GEE(d["y"], sm.add_constant(d[["x"]]), groups=codes,
               family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable())
    r = m.fit()
    return r.params["x"], r.bse["x"], r.pvalues["x"], np.exp(r.params["x"])


def boot_diff(ra, rb, n_boot=5000, seed=0):
    """Cluster bootstrap: resample videos within each arm, recompute pooled rates."""
    rng = np.random.default_rng(seed)
    a, b = ra[["n", "k"]].to_numpy(), rb[["n", "k"]].to_numpy()
    out = np.empty(n_boot)
    for i in range(n_boot):
        sa = a[rng.integers(0, len(a), len(a))]
        sb = b[rng.integers(0, len(b), len(b))]
        out[i] = sa[:, 1].sum() / sa[:, 0].sum() - sb[:, 1].sum() / sb[:, 0].sum()
    return np.percentile(out, [2.5, 97.5])


def logodds(texts_a, texts_b, prior=0.01, top=20):
    """Informative-Dirichlet log-odds z-scores (Monroe et al. 2008)."""
    tok = lambda ts: Counter(w for t in ts for w in re.findall(r"[a-z']{3,}", t.lower()))
    ca, cb = tok(texts_a), tok(texts_b)
    vocab = {w for w in set(ca) | set(cb) if ca[w] + cb[w] >= 10}
    na, nb = sum(ca[w] for w in vocab), sum(cb[w] for w in vocab)
    a0 = prior * (na + nb)
    rows = []
    for w in vocab:
        ya, yb = ca[w], cb[w]
        pri = a0 * (ya + yb) / (na + nb) + 1e-9
        d = np.log((ya + pri) / (na + a0 - ya - pri)) - np.log((yb + pri) / (nb + a0 - yb - pri))
        var = 1 / (ya + pri) + 1 / (yb + pri)
        rows.append((w, d / np.sqrt(var), ya, yb))
    r = pd.DataFrame(rows, columns=["word", "z", "n_a", "n_b"]).sort_values("z")
    return pd.concat([r.tail(top).iloc[::-1], r.head(top)])


def power_n(ra, rb, alpha=0.05, power=0.80):
    """Videos per arm needed for the observed difference in video-level rates (two-sample t)."""
    x, y = ra["rate"].to_numpy(), rb["rate"].to_numpy()
    sd = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
    d = abs(x.mean() - y.mean()) / sd if sd > 0 else np.inf
    if not np.isfinite(d) or d == 0:
        return np.inf, 0.0
    za, zb = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    return int(np.ceil(2 * ((za + zb) / d) ** 2)), d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", default="gtav")
    ap.add_argument("--b", default="rdr2")
    ap.add_argument("--window-a", default=None, help="restrict arm A to this comment window")
    ap.add_argument("--window-b", default=None)
    ap.add_argument("--flag", default="core_slow", choices=["core_slow", "ext_any"])
    ap.add_argument("--frame", default="A")
    args = ap.parse_args()

    df = pd.read_parquet(PROCESSED / "comments.parquet")
    df = df[(df["snapshot"] == "base") & (df["frame"] == args.frame) & (~df["is_reply"])]
    sel = lambda g, w: df[(df["game"] == g) & ((df["window"] == w) if w else True)]
    A, B = sel(args.a, args.window_a), sel(args.b, args.window_b)
    la = f"{args.a}" + (f"/{args.window_a}" if args.window_a else "")
    lb = f"{args.b}" + (f"/{args.window_b}" if args.window_b else "")
    if A.empty or B.empty:
        sys.exit(f"no data: {la} has {len(A)} comments, {lb} has {len(B)}. "
                 f"available games: {sorted(df.game.unique())}")

    ra, rb = video_rates(A, args.flag), video_rates(B, args.flag)
    print(f"\n=== {args.flag}, Frame {args.frame}, top-level comments only ===")
    print(f"{la}: {len(ra)} videos, {ra.n.sum():,} comments, pooled {1000*ra.k.sum()/ra.n.sum():.2f}/1000")
    print(f"{lb}: {len(rb)} videos, {rb.n.sum():,} comments, pooled {1000*rb.k.sum()/rb.n.sum():.2f}/1000")
    print(f"   per-video median: {1000*ra.rate.median():.2f} vs {1000*rb.rate.median():.2f} /1000")

    if len(ra) < 3 or len(rb) < 3:
        sys.exit("\nfewer than 3 videos in an arm; no test run.")

    u, p = stats.mannwhitneyu(ra["rate"], rb["rate"], alternative="two-sided")
    # rank-biserial correlation as effect size
    rbc = 1 - 2 * u / (len(ra) * len(rb))
    print(f"\n1. Mann-Whitney U on video rates: U={u:.0f}, p={p:.4f}, rank-biserial r={-rbc:+.3f}")

    pooled = pd.concat([A.assign(game=args.a), B.assign(game=args.b)])
    try:
        coef, se, pg, orr = gee_logit(pooled, args.flag)
        print(f"2. GEE logistic (cluster=video):   OR={orr:.3f}, p={pg:.4f}  [{la} vs {lb}]")
    except Exception as e:
        print(f"2. GEE failed: {e}")

    lo, hi = boot_diff(ra, rb)
    diff = 1000 * (ra.k.sum() / ra.n.sum() - rb.k.sum() / rb.n.sum())
    print(f"3. Cluster bootstrap diff: {diff:+.2f}/1000, 95% CI [{1000*lo:+.2f}, {1000*hi:+.2f}]"
          f"{'  (excludes 0)' if lo * hi > 0 else '  (includes 0 -> not significant)'}")

    n_need, d = power_n(ra, rb)
    print(f"5. Effect size d={d:.3f}; videos/arm for 80% power: {n_need}"
          f"   (have {len(ra)} and {len(rb)})")

    TABLES.mkdir(parents=True, exist_ok=True)
    tag = f"{args.a}{'_'+args.window_a if args.window_a else ''}_vs_{args.b}{'_'+args.window_b if args.window_b else ''}"
    ta = A[A[args.flag]]["text"]
    tb = B[B[args.flag]]["text"]
    if len(ta) > 20 and len(tb) > 20:
        col = logodds(ta, tb)
        col.to_csv(TABLES / f"collocates_{tag}.csv", index=False)
        print(f"\n4. Words distinctive of {la} (top 8): " + ", ".join(col.head(8).word))
        print(f"   Words distinctive of {lb} (top 8): " + ", ".join(col.tail(8).word))
    pd.concat([ra.assign(arm=la), rb.assign(arm=lb)]).to_csv(TABLES / f"video_rates_{tag}.csv", index=False)
    print(f"\nwritten: {TABLES}/video_rates_{tag}.csv")


if __name__ == "__main__":
    main()
