"""KOTE emotions for RP windows: streamer speech (per window) and viewer chat (per message, averaged per window).

Chat is deduplicated before classification (ㅋㅋㅋ, emotes repeat a lot), then mapped back.
Output: data/vif/emo_rpwin_speech.parquet (unit_id + 44 probs)
        data/vif/emo_rpwin_chat.parquet   (unit_id + per-window mean of NEG/POS/BORED/TIRED flags + n_chat_scored)
  CUDA_VISIBLE_DEVICES=0 /home3/hahely/.venvs/topic3-cu124/bin/python scripts/vif/08_rp_emotion.py  (topic3_models torch has no CUDA)
"""
from pathlib import Path

import pandas as pd
import torch
from transformers import pipeline

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
TH = 0.3
KEYS = {"NEG": ["짜증", "불평/불만", "지긋지긋", "귀찮음", "힘듦/지침", "재미없음", "안타까움/실망"],
        "POS": ["즐거움/신남", "행복", "기쁨", "편안/쾌적", "흐뭇함(귀여움/예쁨)", "뿌듯함"],
        "BORED": ["재미없음", "지긋지긋", "귀찮음"], "TIRED": ["힘듦/지침"]}
clf = pipeline("text-classification", model=str(D / "kote_local"), framework="pt", top_k=None,  # safetensors copy of searle-j/kote_for_easygoing_people (torch<2.6 cannot load .bin)
               function_to_apply="sigmoid", device=0 if torch.cuda.is_available() else -1, truncation=True, max_length=128)


def score(texts, bs):
    res = clf(texts, batch_size=bs)
    return pd.DataFrame([{d["label"]: round(d["score"], 4) for d in r} for r in res])


u = pd.read_csv(D / "units_rpwin.csv")
sp = u[u.speech_ok]
e = score(sp.text.tolist(), 64)
e.insert(0, "unit_id", sp.unit_id.values)
e.to_parquet(D / "emo_rpwin_speech.parquet", index=False)
print("speech", e.shape, flush=True)

c = pd.read_parquet(D / "chat_msgs.parquet")
c["text"] = c.text.fillna("").str.strip().str.slice(0, 200)
c = c[c.text.str.len() >= 2]
uniq = c.text.drop_duplicates().tolist()
print("chat", len(c), "messages,", len(uniq), "unique", flush=True)
flags = []
for i in range(0, len(uniq), 50000):
    s = score(uniq[i:i + 50000], 512)
    f = pd.DataFrame({k: (s[[l for l in v if l in s]] >= TH).any(axis=1).astype("int8") for k, v in KEYS.items()})
    f.insert(0, "text", uniq[i:i + 50000])
    flags.append(f)
    print(" scored", i + len(f), flush=True)
F = pd.concat(flags)
c = c.merge(F, on="text", how="left")
agg = c.groupby("unit_id")[list(KEYS)].mean().round(4)
agg["n_chat_scored"] = c.groupby("unit_id").size()
agg.reset_index().to_parquet(D / "emo_rpwin_chat.parquet", index=False)
print("chat windows", len(agg))
