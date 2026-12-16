"""Robustness checks without human coding (pilot framing). EXPLORATORY.

 ① design-based structure: structure taken from research/design_status_table.csv via the activity the comment evaluates
    (12_activity_extract.py), not from the LLM's reading of the comment. Re-run H1, structure x stance, mediation.
 ② second LLM coder (13_second_coder.py, EXAONE-3.5-7.8B): Cohen's kappa with the first coder (Qwen3-32B) per field.
 ③ emotion threshold sensitivity: H1 (F vs V) at classifier thresholds 0.2 / 0.3 / 0.4 / 0.5.
Outputs: outputs/vif/robust_*.csv and outputs/vif/ROBUSTNESS.md
"""
import importlib.util, warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from sklearn.metrics import cohen_kappa_score

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"; OUT = ROOT / "outputs/vif"
spec = importlib.util.spec_from_file_location("a", ROOT / "scripts/vif/05_analysis.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
EX = set(pd.read_csv(OUT / "followup5_excluded_upload_waiting.csv").unit_id)
rng = np.random.default_rng(47)
MD = ["# Robustness checks without human coding (pilot)", "",
      "Conventions as in RESULTS_vif.md § 'How to read the statistics'. RP excludes upload-waiting comments (FOLLOWUPS §5).", ""]


def base(layer):
    m = a.load(layer)
    m = m[m.about_slow == "yes"]
    if layer == "rp":
        m = m[~m.unit_id.isin(EX)]
    return m


def gee_or(d, y, x, ref, extra="C(group)"):
    d = d.copy(); d[x] = pd.Categorical(d[x], [ref] + [l for l in ["V", "I", "F"] if l != ref])
    r = smf.gee(f"{y} ~ C({x}) + {extra}", groups="cluster", data=d, family=sm.families.Binomial(),
                cov_struct=sm.cov_struct.Exchangeable()).fit()
    out = []
    for lv in ["I", "F"]:
        t = f"C({x})[T.{lv}]"
        if t in r.params:
            ci = r.conf_int().loc[t]
            out.append(dict(outcome=y, contrast=f"{lv} vs {ref}", OR=round(np.exp(r.params[t]), 2), lo=round(np.exp(ci[0]), 2),
                            hi=round(np.exp(ci[1]), 2), p=round(r.pvalues[t], 4), n=len(d)))
    return out


# ---------------------------------------------------------------- ①
R1, X1, M1 = [], [], []
for layer in ["yt", "rp"]:
    f = D / f"act_{layer}.csv"
    if not f.exists():
        MD += [f"## ① design-based structure ({layer}): act file missing", ""]; continue
    m = base(layer).merge(pd.read_csv(f)[["unit_id", "activity", "design_status"]], on="unit_id")
    acts = m.groupby(["group", "activity", "design_status"]).size().rename("n").reset_index()
    acts.to_csv(OUT / f"robust1_activity_counts_{layer}.csv", index=False)
    d = m[m.design_status.isin(["V", "I", "F"])].copy()
    if layer == "yt":
        d = d[d.activity != "vehicle_speed"]  # property of a chosen vehicle, analysed separately (design table rule 4)
    agree = d[d.structure.isin(["V", "I", "F"])]
    kap = cohen_kappa_score(agree.structure, agree.design_status)
    outs = ["NEG", "POS", "BORED"] + (["TIRED"] if layer == "rp" else [])
    for o in outs:
        R1 += [dict(layer=layer, **r) for r in gee_or(d, o, "design_status", "V")]
    shares = d.groupby("design_status")[outs].mean().round(3).reindex(["V", "I", "F"])
    shares["n"] = d.design_status.value_counts()
    xs = d[d.stance.isin(["V", "I", "F"])].groupby(["design_status", "stance"]).agg(
        n=("unit_id", "size"), NEG=("NEG", "mean"), POS=("POS", "mean")).round(3)
    xs.to_csv(OUT / f"robust1_design_x_stance_{layer}.csv")
    X1.append((layer, shares, xs, len(m), len(d), kap,
               pd.crosstab(agree.design_status, agree.structure, normalize="index").round(2)))
    # mediation with design-based X (F vs V), M = stance F, Y = NEG; video-cluster bootstrap
    md = d[d.design_status.isin(["V", "F"])].copy()
    md["X"] = (md.design_status == "F").astype(float); md["M"] = (md.stance == "F").astype(float); md["Y"] = md.NEG.astype(float)
    G = pd.get_dummies(md.group, drop_first=True).astype(float).values
    one = np.ones(len(md))

    def est(idx):
        Xa = np.column_stack([one[idx], md.X.values[idx], G[idx]])
        a_ = np.linalg.lstsq(Xa, md.M.values[idx], rcond=None)[0][1]
        Xb = np.column_stack([one[idx], md.X.values[idx], md.M.values[idx], G[idx]])
        cb = np.linalg.lstsq(Xb, md.Y.values[idx], rcond=None)[0]
        return a_, cb[2], cb[1]
    a_, b_, c_ = est(np.arange(len(md)))
    cl = md.cluster.values; uc = np.unique(cl); pos = {c: np.where(cl == c)[0] for c in uc}
    bt = np.array([est(np.concatenate([pos[c] for c in rng.choice(uc, len(uc))])) for _ in range(500)])
    ind = bt[:, 0] * bt[:, 1]
    M1.append(dict(layer=layer, n=len(md), videos=len(uc), a=round(a_, 3), b=round(b_, 3), direct=round(c_, 3),
                   indirect=round(a_ * b_, 3), indirect_ci=np.percentile(ind, [2.5, 97.5]).round(3).tolist(),
                   prop_mediated=round(a_ * b_ / (a_ * b_ + c_), 3),
                   prop_ci=np.percentile(ind / (ind + bt[:, 2]), [2.5, 97.5]).round(3).tolist()))
R1 = pd.DataFrame(R1); R1.to_csv(OUT / "robust1_gee_design.csv", index=False)
M1 = pd.DataFrame(M1); M1.to_csv(OUT / "robust1_mediation_design.csv", index=False)
MD += ["## ① Structure from the design-status table (not from the comment)", "",
       "The LLM only named the activity; V/I/F comes from `research/design_status_table.csv`. Activities without a design status "
       "(travel_unspecified, other, none) and GTA V vehicle speed are excluded. GEE OR vs V, adjusted for game/server.", "",
       R1.to_markdown(index=False), ""]
for layer, shares, xs, n_all, n_d, kap, ct in X1:
    MD += [f"### {layer}: {n_d} of {n_all} slowness units mapped to a design status", "",
           f"Agreement between the design-table status and the LLM's comment-based structure code: Cohen's κ = {kap:.2f}.",
           "Row = design status, column = LLM structure (row shares):", "", ct.to_markdown(), "",
           "Emotion shares by design status:", "", shares.to_markdown(), "",
           "Design status × stance:", "", xs.to_markdown(), ""]
MD += ["### Mediation with design-based X (F vs V) → stance F → NEG (500 video bootstraps)", "", M1.to_markdown(index=False), ""]

# ---------------------------------------------------------------- ②
R2 = []
for layer in ["yt", "rp"]:
    f = D / f"llm2_{layer}.csv"
    if not f.exists():
        continue
    q = pd.read_csv(D / f"llm_{layer}.csv").drop(columns="raw")
    e = pd.read_csv(f)
    mm = q.merge(e, on="unit_id", suffixes=("_qwen", "_exaone"))
    R2.append(dict(layer=layer, field="about_slow", n=len(mm),
                   agree=round((mm.about_slow_qwen == mm.about_slow_exaone).mean(), 3),
                   kappa=round(cohen_kappa_score(mm.about_slow_qwen, mm.about_slow_exaone), 3)))
    both = mm[(mm.about_slow_qwen == "yes") & (mm.about_slow_exaone == "yes")]
    for fld in ["object", "structure", "stance", "social", "valence"]:
        R2.append(dict(layer=layer, field=fld, n=len(both),
                       agree=round((both[f"{fld}_qwen"] == both[f"{fld}_exaone"]).mean(), 3),
                       kappa=round(cohen_kappa_score(both[f"{fld}_qwen"], both[f"{fld}_exaone"]), 3)))
R2 = pd.DataFrame(R2); R2.to_csv(OUT / "robust2_second_coder_kappa.csv", index=False)
MD += ["## ② Second LLM coder (EXAONE-3.5-7.8B) vs first coder (Qwen3-32B)", "",
       "Random samples of candidates (3,000 GTA V/RDR2, 1,500 RP). Fields other than about_slow are compared where both coders said 'yes'. "
       "κ bands: <.2 slight, .2–.4 fair, .4–.6 moderate, .6–.8 substantial (Landis & Koch 1977).", "",
       R2.to_markdown(index=False) if len(R2) else "not run", ""]

# ---------------------------------------------------------------- ③
R3 = []
for layer in ["yt", "rp"]:
    m = base(layer)
    m = m[m.structure.isin(["V", "I", "F"])].copy()
    m["object2"] = m.object.where(m.object.isin(m.object.value_counts()[lambda x: x >= 30].index), "other")
    for th in [0.2, 0.3, 0.4, 0.5]:
        for k in ["NEG", "POS"]:
            labs = [l for l in a.KEYS[layer][k] if l in m]
            m[k] = (m[labs] >= th).any(axis=1).astype(int)
        for o in ["NEG", "POS"]:
            for r in gee_or(m, o, "structure", "V", "C(object2) + C(group)"):
                if r["contrast"].startswith("F"):
                    R3.append(dict(layer=layer, threshold=th, share=round(m[o].mean(), 3), **r))
R3 = pd.DataFrame(R3); R3.to_csv(OUT / "robust3_threshold.csv", index=False)
MD += ["## ③ Emotion threshold sensitivity (F vs V, same model as the main H1 table)", "",
       "`share` = proportion of units flagged at that threshold.", "", R3.to_markdown(index=False), ""]
(OUT / "ROBUSTNESS.md").write_text("\n".join(MD))
print("\n".join(MD))
