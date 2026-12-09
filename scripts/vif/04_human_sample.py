"""Stratified sample for double human coding (coding_guide_vif.md § Reliability).

200 YouTube units: game x lexicon cue (involuntary cue / voluntary cue / neither), plus 100 RP units by server.
The LLM codes are NOT shown, so coders are blind; the LLM answers are stored separately for the agreement check.
Output: data/coded/vif_human_sample.csv (blank coder columns). The LLM key is written by 05_analysis.py
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
INV = re.compile(r"forced|force(s|d)? you|makes? you|have to|had to|need to|must|can'?t skip|unskippable|no choice|"
                 r"mandatory|required|every (single )?time|tedious|chore|억지|해야|강제|어쩔 수 없", re.I)
VOL = re.compile(r"i (like|love|enjoy|prefer|choose|chose) to|i just (ride|drive|walk|cruise|sit|fish|hunt)|i (spend|spent) hours|"
                 r"you don'?t have to|optional|if you want|take my time|no rush|cruis|힐링|놀러|그냥 (낚시|드라이브|산책)|재미로", re.I)

yt = pd.read_parquet(D / "units_yt.parquet")
rp = pd.read_parquet(D / "units_rp.parquet")
yt["cue"] = yt.text.map(lambda t: "involuntary" if INV.search(t) else "voluntary" if VOL.search(t) else "neither")
parts = []
for (g, c), grp in yt.groupby(["group", "cue"]):
    n = {"involuntary": 35, "voluntary": 35, "neither": 30}[c]
    parts.append(grp.sample(min(n, len(grp)), random_state=47))
for g, grp in rp.groupby("group"):
    parts.append(grp.assign(cue="rp").sample(min(34, len(grp)), random_state=47))
s = pd.concat(parts).sample(frac=1, random_state=47)
cols = ["unit_id", "layer", "group", "cue", "text"]
blank = {f"{c}_{f}": "" for c in ["coder1", "coder2"] for f in ["about_slow", "object", "structure", "stance", "social", "valence"]}
out = s[cols].assign(**blank)
(ROOT / "data/coded").mkdir(exist_ok=True)
out.to_csv(ROOT / "data/coded/vif_human_sample.csv", index=False)
print(len(out), out.groupby(["layer", "group", "cue"]).size().to_dict())
