"""Does the emotion attached to slow time differ by voluntariness and context? (voluntariness_context.md §4.3)

Inputs : data/vif/units_*, llm_*, emo_* (01–03)
Outputs: outputs/vif/
  dist_<layer>.csv        structure / stance / social / object distributions per game or server (about_slow == yes)
  emo_by_vif_<layer>.csv  share of units with each key emotion by structure and by stance
  gee_<layer>.csv         GEE logistic, clustered by video: emotion ~ structure (ref V) + object + group
  h3_social_<layer>.csv   forced units only: emotion ~ together vs alone
  examples_<layer>.md     high-like examples per structure x stance cell
Key emotions (threshold 0.3 on sigmoid scores; provisional until the 100-item check):
  yt  NEG = annoyance|disappointment|anger|disapproval|sadness ; POS = joy|amusement|admiration|love|approval|excitement|relief|optimism ;
      BORED = boredom lexicon (GoEmotions has no boredom)
  rp  NEG = 짜증|불평/불만|지긋지긋|귀찮음|힘듦/지침|재미없음|안타까움/실망 ; POS = 즐거움/신남|행복|기쁨|편안/쾌적|흐뭇함(귀여움/예쁨)|뿌듯함 ;
      BORED = 재미없음|지긋지긋|귀찮음 ; TIRED = 힘듦/지침
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
OUT = ROOT / "outputs/vif"; OUT.mkdir(parents=True, exist_ok=True)
TH = 0.3
KEYS = {
    "yt": {"NEG": ["annoyance", "disappointment", "anger", "disapproval", "sadness"],
           "POS": ["joy", "amusement", "admiration", "love", "approval", "excitement", "relief", "optimism"]},
    "rp": {"NEG": ["짜증", "불평/불만", "지긋지긋", "귀찮음", "힘듦/지침", "재미없음", "안타까움/실망"],
           "POS": ["즐거움/신남", "행복", "기쁨", "편안/쾌적", "흐뭇함(귀여움/예쁨)", "뿌듯함"],
           "BORED": ["재미없음", "지긋지긋", "귀찮음"], "TIRED": ["힘듦/지침"]},
}


def load(layer):
    u = pd.read_parquet(D / f"units_{layer}.parquet")
    c = pd.read_csv(D / f"llm_{layer}.csv").drop(columns="raw")
    e = pd.read_parquet(D / f"emo_{layer}.parquet")
    m = u.merge(c, on="unit_id").merge(e, on="unit_id")
    for k, labs in KEYS[layer].items():
        m[k] = (m[[l for l in labs if l in m]] >= TH).any(axis=1).astype(int)
    if layer == "yt":
        m["BORED"] = m["bored_lex"].astype(int)
    m["LLM_NEG"] = (m.valence == "negative").astype(int)
    m["LLM_POS"] = (m.valence == "positive").astype(int)
    return m


def gee(df, y, rhs):
    d = df.dropna(subset=[y])
    if d[y].sum() < 10 or d.cluster.nunique() < 10:
        return None
    mod = smf.gee(f"{y} ~ {rhs}", groups="cluster", data=d, family=sm.families.Binomial(),
                  cov_struct=sm.cov_struct.Exchangeable())
    r = mod.fit()
    t = pd.DataFrame({"term": r.params.index, "OR": np.exp(r.params.values), "lo": np.exp(r.conf_int()[0].values),
                      "hi": np.exp(r.conf_int()[1].values), "p": r.pvalues.values})
    return t.assign(outcome=y, n=len(d))


def main(layer):
    m = load(layer)
    s = m[m.about_slow == "yes"].copy()
    print(f"{layer}: {len(m)} units, about_slow yes {len(s)} ({len(s)/len(m):.0%})")
    outs = [k for k in KEYS[layer]] + (["BORED"] if layer == "yt" else []) + ["LLM_NEG", "LLM_POS"]
    outs = list(dict.fromkeys(outs))

    dist = []
    for col in ["structure", "stance", "social", "object"]:
        t = pd.crosstab(s[col], s.group, normalize="columns").round(3)
        t["n_all"] = s[col].value_counts()
        dist.append(t.assign(field=col).reset_index().rename(columns={col: "value"}))
    pd.concat(dist).to_csv(OUT / f"dist_{layer}.csv", index=False)

    rows = []
    for col in ["structure", "stance"]:
        for (g, v), grp in s.groupby(["group", col]):
            rows.append({"group": g, "field": col, "value": v, "n": len(grp), **{o: round(grp[o].mean(), 3) for o in outs}})
        for v, grp in s.groupby(col):
            rows.append({"group": "ALL", "field": col, "value": v, "n": len(grp), **{o: round(grp[o].mean(), 3) for o in outs}})
    ebv = pd.DataFrame(rows)
    ebv.to_csv(OUT / f"emo_by_vif_{layer}.csv", index=False)
    print(ebv[ebv.group == "ALL"].to_string(index=False))

    s2 = s[s.structure.isin(["V", "I", "F"])].copy()
    s2["structure"] = pd.Categorical(s2.structure, ["V", "I", "F"])
    s2["object"] = s2.object.where(s2.object.isin(s2.object.value_counts()[lambda x: x >= 30].index), "other")
    rhs = "C(structure, Treatment('V')) + C(object) + C(group)"
    g = [t for o in outs if (t := gee(s2, o, rhs)) is not None]
    st = s[s.stance.isin(["V", "I", "F"])].copy()
    rhs2 = "C(stance, Treatment('V')) + C(group)"
    g += [t.assign(model="stance") for o in outs if (t := gee(st, o, rhs2)) is not None]
    G = pd.concat(g)
    G.to_csv(OUT / f"gee_{layer}.csv", index=False)
    print(G[G.term.str.contains("structure|stance")].round(3).to_string(index=False))

    f = s2[(s2.structure == "F") & s2.social.isin(["together", "alone"])].copy()
    f["together"] = (f.social == "together").astype(int)
    h3 = [t for o in outs if (t := gee(f, o, "together + C(group)")) is not None]
    if h3:
        H = pd.concat(h3); H.to_csv(OUT / f"h3_social_{layer}.csv", index=False)
        print("H3 forced: together vs alone\n", H[H.term == "together"].round(3).to_string(index=False))

    md = [f"# Examples by structure x stance ({layer}), most-liked first — LLM codes, provisional", ""]
    for (a, b), grp in s.groupby(["structure", "stance"]):
        if len(grp) < 5:
            continue
        md.append(f"## structure {a} / stance {b}  (n={len(grp)})")
        for _, r in grp.sort_values("likes", ascending=False).head(4).iterrows():
            md.append(f"- [{r.group}, {r.likes} likes, {r.object}, {r.valence}] {r.text[:260].replace(chr(10), ' ')}")
        md.append("")
    (OUT / f"examples_{layer}.md").write_text("\n".join(md))
    # blind key for the human sample
    hs = ROOT / "data/coded/vif_human_sample.csv"
    if hs.exists():
        h = pd.read_csv(hs)[["unit_id"]]
        h.merge(m[["unit_id", "about_slow", "object", "structure", "stance", "social", "valence"]], on="unit_id", how="inner") \
         .to_csv(ROOT / f"data/coded/vif_human_sample_llm_{layer}.csv", index=False)


if __name__ == "__main__":
    for layer in sys.argv[1:] or ["yt", "rp"]:
        main(layer)
