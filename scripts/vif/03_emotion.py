"""Discrete emotions for coding units, independent of the LLM coder.

yt (English): SamLowe/roberta-base-go_emotions  — GoEmotions, 27 emotions + neutral (Demszky et al., 2020), multi-label, sigmoid.
rp (Korean) : searle-j/kote_for_easygoing_people — KOTE, 44 emotions (Jeon, Lee & Kim, 2024), multi-label, sigmoid.
Output: data/vif/emo_<layer>.parquet (unit_id + one probability column per emotion).
GoEmotions has no boredom label, so a boredom flag from the project lexicon is added for yt.
  CUDA_VISIBLE_DEVICES=0 python scripts/vif/03_emotion.py yt rp
"""
import re, sys
from pathlib import Path

import pandas as pd
import torch
from transformers import pipeline

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
MODELS = {"yt": "SamLowe/roberta-base-go_emotions", "rp": "searle-j/kote_for_easygoing_people"}
BORED = re.compile(r"\bbor(ed|ing|edom)\b|tedious|dull|snooze|sleep(y|ing)\b|drag(s|ged|ging)?\b|chore", re.I)

for layer in sys.argv[1:] or ["yt", "rp"]:
    u = pd.read_parquet(D / f"units_{layer}.parquet")
    clf = pipeline("text-classification", model=MODELS[layer], top_k=None, function_to_apply="sigmoid",
                   device=0 if torch.cuda.is_available() else -1, truncation=True, max_length=256)
    res = clf(u.text.tolist(), batch_size=64)
    emo = pd.DataFrame([{d["label"]: round(d["score"], 4) for d in r} for r in res])
    emo.insert(0, "unit_id", u.unit_id.values)
    if layer == "yt":
        emo["bored_lex"] = u.text.str.contains(BORED).values
    emo.to_parquet(D / f"emo_{layer}.parquet", index=False)
    print(layer, emo.shape)
