"""Agreement between the emotion classifiers (03_emotion.py, run on CPU) and the LLM's valence code (02_llm_code.py).

Classifier valence: NEG only -> negative, POS only -> positive, both -> mixed, neither -> neutral (threshold 0.3,
same key emotions as 05_analysis.py). Compared with the LLM's valence on units the LLM judged about slowness.
Outputs: outputs/vif/compare_emo_llm_<layer>.csv (confusion), compare_emo_llm_summary.csv,
         compare_emo_llm_disagree_<layer>.md (examples where they disagree on polarity)
"""
import importlib.util, sys
from pathlib import Path

import pandas as pd
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "outputs/vif"
spec = importlib.util.spec_from_file_location("a", ROOT / "scripts/vif/05_analysis.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

summ = []
for layer in sys.argv[1:] or ["yt", "rp"]:
    m = a.load(layer)
    s = m[(m.about_slow == "yes") & m.valence.isin(["positive", "negative", "mixed", "neutral"])].copy()
    s["clf"] = [("mixed" if n and p else "negative" if n else "positive" if p else "neutral")
                for n, p in zip(s.NEG, s.POS)]
    conf = pd.crosstab(s.valence.rename("llm"), s.clf.rename("classifier"), margins=True)
    conf.to_csv(OUT / f"compare_emo_llm_{layer}.csv")
    pol = s[s.valence.isin(["positive", "negative"]) & s.clf.isin(["positive", "negative"])]
    row = {"layer": layer, "n": len(s),
           "exact_agree_4class": round((s.valence == s.clf).mean(), 3),
           "kappa_4class": round(cohen_kappa_score(s.valence, s.clf), 3),
           "n_both_polar": len(pol),
           "polarity_agree": round((pol.valence == pol.clf).mean(), 3),
           "kappa_polarity": round(cohen_kappa_score(pol.valence, pol.clf), 3),
           "llm_neg_share": round((s.valence == "negative").mean(), 3),
           "clf_neg_share": round((s.clf == "negative").mean() + (s.clf == "mixed").mean(), 3)}
    # does the voluntariness effect hold within each method? NEG share for structure F vs V
    for meth, col in [("llm", s.valence.isin(["negative", "mixed"])), ("clf", s.clf.isin(["negative", "mixed"]))]:
        for st in ["V", "F"]:
            row[f"{meth}_neg_share_structure_{st}"] = round(col[s.structure == st].mean(), 3)
    summ.append(row)
    print(layer); print(conf.to_string()); print(row, "\n")
    dis = s[(s.valence == "positive") & (s.clf == "negative") | (s.valence == "negative") & (s.clf == "positive")]
    md = [f"# LLM vs classifier polarity disagreements ({layer}), most-liked first", ""]
    for _, r in dis.sort_values("likes", ascending=False).head(20).iterrows():
        md.append(f"- LLM **{r.valence}** / classifier **{r.clf}** [{r.group}, {r.likes} likes, {r.structure}/{r.stance}] "
                  f"{r.text[:240].replace(chr(10), ' ')}")
    (OUT / f"compare_emo_llm_disagree_{layer}.md").write_text("\n".join(md))
pd.DataFrame(summ).to_csv(OUT / "compare_emo_llm_summary.csv", index=False)
