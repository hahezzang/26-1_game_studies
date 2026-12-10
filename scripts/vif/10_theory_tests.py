"""Exploratory tests of the context -> structure -> stance -> emotion model (research/theory_framework.md §3).

All codes are LLM / classifier codes, not yet validated by human coding, so every result here is EXPLORATORY.
  A. discrete emotion profiles (reactance / boredom / tiredness / calm-enjoyment) by structure and stance
  B. reappraisal vocabulary by structure x stance (secondary control: forced-but-embraced cell)
  C. mediation structure -> stance -> NEG (cluster bootstrap over videos), and moderated mediation by game/server and social
  D. latent class analysis of (structure, stance, social, emotions)
  E. RP time model: emotion over server_day, public-duty roles vs others (adaptation vs exhaustion)
Outputs: outputs/vif/theory_*.csv, outputs/vif/THEORY_TESTS.md
"""
import importlib.util, re, warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"; OUT = ROOT / "outputs/vif"
spec = importlib.util.spec_from_file_location("a", ROOT / "scripts/vif/05_analysis.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
TH = 0.3
rng = np.random.default_rng(47)
MD = ["# Theory tests (exploratory; LLM + classifier codes, not human-validated)", ""]

# discrete emotions mapped to theory
DISC = {"yt": {"reactance": ["annoyance", "anger"], "boredom": ["bored_lex"],
               "sadness_disappoint": ["disappointment", "sadness"], "enjoy_calm": ["joy", "approval", "admiration", "relief", "love"]},
        "rp": {"reactance": ["짜증", "화남/분노"], "boredom": ["재미없음", "지긋지긋"], "tired": ["힘듦/지침", "귀찮음"],
               "enjoy_calm": ["편안/쾌적", "즐거움/신남", "행복", "흐뭇함(귀여움/예쁨)"]}}
REAPP = re.compile(r"immers|realis|atmospher|slow burn|worth it|take (your|my) time|savor|savour|appreciat|grew on|"
                   r"get used|once you|patien|relax|chill|therapeut|cinematic|art|masterpiece|"
                   r"힐링|낭만|감성|분위기|몰입|여유|소소|잔잔|정겹|추억", re.I)


def load(layer):
    m = a.load(layer)
    s = m[(m.about_slow == "yes")].copy()
    for k, labs in DISC[layer].items():
        cols = [c for c in labs if c in s]
        s[k] = (s[cols].astype(float) >= (0.5 if labs == ["bored_lex"] else TH)).any(axis=1).astype(int)
    s["reappraisal"] = s.text.str.contains(REAPP).astype(int)
    return s


def gee_bin(d, f, grp="cluster"):
    return smf.gee(f, groups=grp, data=d, family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable()).fit()


# ---------------- A + B
for layer in ["yt", "rp"]:
    s = load(layer)
    v = s[s.structure.isin(["V", "I", "F"]) & s.stance.isin(["V", "I", "F"])].copy()
    emos = list(DISC[layer])
    prof = v.groupby("structure")[emos].mean().round(3).reindex(["V", "I", "F"])
    prof_st = v.groupby("stance")[emos].mean().round(3).reindex(["V", "I", "F"])
    rows = []
    for e in emos:
        try:
            r = gee_bin(v.assign(structure=pd.Categorical(v.structure, ["V", "I", "F"])),
                        f"{e} ~ C(structure) + C(group)")
            for lvl in ["I", "F"]:
                t = f"C(structure)[T.{lvl}]"
                rows.append(dict(layer=layer, emotion=e, contrast=f"{lvl} vs V", OR=np.exp(r.params[t]),
                                 lo=np.exp(r.conf_int().loc[t, 0]), hi=np.exp(r.conf_int().loc[t, 1]), p=r.pvalues[t]))
        except Exception as ex:  # noqa: BLE001
            print("A fail", layer, e, ex)
    A = pd.DataFrame(rows).round(3)
    A.to_csv(OUT / f"theory_A_discrete_{layer}.csv", index=False)
    cell = v.groupby(["structure", "stance"]).agg(n=("unit_id", "size"), reappraisal=("reappraisal", "mean"),
                                                   NEG=("NEG", "mean"), POS=("POS", "mean")).round(3)
    cell.to_csv(OUT / f"theory_B_reappraisal_{layer}.csv")
    # B test: within structure F, does stance V carry more reappraisal words than stance F?
    f = v[v.structure == "F"].copy()
    btxt = ""
    if f.stance.nunique() > 1 and (f.stance == "V").sum() >= 10:
        f["stanceV"] = (f.stance == "V").astype(int)
        r = gee_bin(f, "reappraisal ~ stanceV + C(group)")
        btxt = (f"Within forced-by-design units, stance V vs others: reappraisal vocabulary OR "
                f"{np.exp(r.params['stanceV']):.2f} [{np.exp(r.conf_int().loc['stanceV',0]):.2f}–"
                f"{np.exp(r.conf_int().loc['stanceV',1]):.2f}], p = {r.pvalues['stanceV']:.3g} "
                f"(n = {len(f)}, stance V = {f.stanceV.sum()}).")
    MD += [f"## A. Discrete emotions by structure ({layer})", "", "Share of units with each emotion:", "",
           prof.to_markdown(), "", "By stance:", "", prof_st.to_markdown(), "",
           "GEE (clustered by video), OR vs V:", "", A.to_markdown(index=False), "",
           f"## B. Reappraisal vocabulary by structure x stance ({layer})", "", cell.to_markdown(), "", btxt, ""]

# ---------------- C. mediation (linear probability, cluster bootstrap)


def ols_coef(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]


def mediation(d, B=500):
    """X = structure forced (F=1 vs V=0); M = stance forced (1/0); Y = NEG. Controls: group dummies.
    a: M~X+C ; b, c': Y~X+M+C ; indirect = a*b ; proportion = a*b / (a*b + c')."""
    G = pd.get_dummies(d.group, drop_first=True).astype(float).values
    X = d.X.values.astype(float); M = d.M.values.astype(float); Y = d.Y.values.astype(float)
    one = np.ones(len(d))

    def est(idx):
        Xa = np.column_stack([one[idx], X[idx], G[idx]]) if G.size else np.column_stack([one[idx], X[idx]])
        a_ = ols_coef(Xa, M[idx])[1]
        Xb = np.column_stack([one[idx], X[idx], M[idx], G[idx]]) if G.size else np.column_stack([one[idx], X[idx], M[idx]])
        cb = ols_coef(Xb, Y[idx])
        return a_, cb[2], cb[1]
    a_, b_, c_ = est(np.arange(len(d)))
    cl = d.cluster.values
    uc = np.unique(cl)
    pos = {c: np.where(cl == c)[0] for c in uc}
    boots = []
    for _ in range(B):
        idx = np.concatenate([pos[c] for c in rng.choice(uc, len(uc), replace=True)])
        boots.append(est(idx))
    bt = np.array(boots)
    ind = bt[:, 0] * bt[:, 1]; tot = ind + bt[:, 2]
    q = lambda x: np.percentile(x, [2.5, 97.5]).round(3)
    return dict(n=len(d), videos=len(uc), a=round(a_, 3), b=round(b_, 3), direct=round(c_, 3),
                indirect=round(a_ * b_, 3), indirect_ci=q(ind).tolist(), total=round(a_ * b_ + c_, 3),
                prop_mediated=round(a_ * b_ / (a_ * b_ + c_), 3), prop_ci=q(ind / tot).tolist())


rowsC = []
for layer in ["yt", "rp"]:
    s = load(layer)
    d = s[s.structure.isin(["V", "F"]) & s.stance.isin(["V", "I", "F", "none"])].copy()
    d["X"] = (d.structure == "F").astype(int); d["M"] = (d.stance == "F").astype(int)
    for yname in ["NEG", "BORED"] + (["tired"] if layer == "rp" else []):
        d["Y"] = d[yname]
        rowsC.append(dict(layer=layer, outcome=yname, subgroup="all", **mediation(d)))
        for g, gd in d.groupby("group"):
            if gd.cluster.nunique() >= 20:
                rowsC.append(dict(layer=layer, outcome=yname, subgroup=f"group={g}", **mediation(gd.assign(group="x"))))
        for soc in ["together", "alone"]:
            sd = d[d.social == soc]
            if len(sd) >= 100 and sd.X.nunique() == 2:
                rowsC.append(dict(layer=layer, outcome=yname, subgroup=f"social={soc}", **mediation(sd)))
C = pd.DataFrame(rowsC)
C.to_csv(OUT / "theory_C_mediation.csv", index=False)
MD += ["## C. Mediation: structure F (vs V) -> stance F -> emotion (linear probability; 500 video-cluster bootstraps)", "",
       "a = effect of forced design on forced stance; b = effect of forced stance on emotion given design; direct = design effect not via stance.",
       "Moderated mediation = compare the indirect effect across subgroups (non-overlapping CIs).", "",
       C.to_markdown(index=False), ""]

# ---------------- D. LCA
from stepmix.stepmix import StepMix  # noqa: E402

for layer in ["yt", "rp"]:
    s = load(layer)
    v = s[s.structure.isin(["V", "I", "F"])].copy()
    emo_cols = ["NEG", "POS", "BORED"] + (["tired"] if layer == "rp" else [])
    ind = pd.DataFrame({"structure": v.structure.map({"V": 0, "I": 1, "F": 2}),
                        "stance": v.stance.map({"V": 0, "I": 1, "F": 2, "none": 3}),
                        "together": (v.social == "together").astype(int),
                        **{e: v[e] for e in emo_cols}}).astype(int)
    fits = []
    for k in range(2, 7):
        mdl = StepMix(n_components=k, measurement="categorical", verbose=0, random_state=47, n_init=3)
        mdl.fit(ind)
        fits.append((k, mdl.bic(ind), mdl))
    k, bic, mdl = min(fits, key=lambda t: t[1])
    v["class"] = mdl.predict(ind)
    prof = v.groupby("class").agg(n=("unit_id", "size"),
                                  **{f"struct_{x}": ("structure", lambda s_, x=x: (s_ == x).mean()) for x in "VIF"},
                                  **{f"stance_{x}": ("stance", lambda s_, x=x: (s_ == x).mean()) for x in ["V", "I", "F", "none"]},
                                  together=("social", lambda s_: (s_ == "together").mean()),
                                  **{e: (e, "mean") for e in emo_cols}).round(2)
    share = pd.crosstab(v["class"], v.group, normalize="columns").round(3)
    prof.to_csv(OUT / f"theory_D_lca_profile_{layer}.csv"); share.to_csv(OUT / f"theory_D_lca_share_{layer}.csv")
    MD += [f"## D. Latent classes ({layer}); BIC-best k = {k}", "",
           "BIC by k: " + ", ".join(f"k={kk}: {b:.0f}" for kk, b, _ in fits), "", prof.to_markdown(), "",
           "Class shares by game/server:", "", share.to_markdown(), ""]

# ---------------- E. RP time model
u = pd.read_csv(D / "units_rpwin.csv").merge(pd.read_csv(D / "llm_rpwin.csv").drop(columns="raw"), on="unit_id")
ec = pd.read_parquet(D / "emo_rpwin_chat.parquet")
w = u.merge(ec, on="unit_id")
w = w[w.activity.isin(["waiting", "job", "duty", "travel"])].copy()
w["public_role"] = w.role_class.isin(["police", "ems", "press", "transit"]).astype(int)
w["is_F"] = (w.structure == "F").astype(int)
w["day_c"] = w.server_day - w.groupby("server").server_day.transform("mean")
rowsE = []
for srv, g in w.groupby("server"):
    for act in ["waiting", "job", "duty", "travel"]:
        d = g[g.activity == act].dropna(subset=["NEG"])
        if d.video_no.nunique() < 8 or len(d) < 80:
            continue
        for o in ["NEG", "BORED", "TIRED"]:
            try:
                r = smf.mixedlm(f"{o} ~ day_c * public_role", d, groups=d["video_no"]).fit(method="lbfgs")
                for t in ["day_c", "day_c:public_role"]:
                    if t in r.params:
                        rowsE.append(dict(server=srv, activity=act, outcome=f"chat_{o}", term=t, coef=r.params[t],
                                          lo=r.conf_int().loc[t, 0], hi=r.conf_int().loc[t, 1], p=r.pvalues[t], n=len(d),
                                          vods=d.video_no.nunique()))
            except Exception:  # noqa: BLE001
                pass
E = pd.DataFrame(rowsE).round(4)
E.to_csv(OUT / "theory_E_rp_time.csv", index=False)
MD += ["## E. RP time model: viewer-chat emotion share per minute ~ server_day x public role (mixed model, VOD random intercept)", "",
       "day_c = change per server day for non-public roles; day_c:public_role = how much steeper (positive = toward exhaustion) for police/EMS/press/transit.",
       "Adaptation predicts negative day_c; exhaustion predicts positive slopes for public roles.", "",
       E[E.p < 0.1].to_markdown(index=False) if len(E) else "no models", "",
       f"(all {len(E)} rows in theory_E_rp_time.csv)"]
(OUT / "THEORY_TESTS.md").write_text("\n".join(MD))
print("\n".join(MD))
