"""RP VODs: build 60-second windows (streamer speech + replay chat) for the early-vs-late comparison.

Input : data/rp/raw/transcripts/*.json, data/rp/raw/chat/*.jsonl.gz, data/rp/processed/chzzk_sample.csv
Output: data/vif/units_rpwin.csv   one row per window: unit_id, video_no, server, role_class, phase, server_day, streamer,
                                   t_min, text (speech, ≤1,500 chars), n_chat, words
        data/vif/chat_msgs.parquet one row per chat message: unit_id (window), text
Windows with < 5 words of speech are kept for chat analysis but flagged (speech_ok = False).
"""
import gzip, json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
S = pd.read_csv(ROOT / "data/rp/processed/chzzk_sample.csv").set_index("video_no")

rows, chats = [], []
for f in sorted((ROOT / "data/rp/raw/transcripts").glob("*.json")):
    d = json.loads(f.read_text())
    vno = int(d["video_no"])
    if vno not in S.index:
        continue
    meta = S.loc[vno]
    W = {}
    for s in d["segments"]:
        W.setdefault(int(s["start"] // 60), []).append(s["text"])
    n_win = int(d["duration"] // 60) + 1
    cf = ROOT / "data/rp/raw/chat" / f"{vno}.jsonl.gz"
    cnt = {}
    if cf.exists():
        for line in gzip.open(cf, "rt"):
            m = json.loads(line)
            if m.get("t_ms") is None:
                continue
            w = int(m["t_ms"] // 60000)
            cnt[w] = cnt.get(w, 0) + 1
            chats.append((f"{vno}-{w}", m["text"]))
    for w in range(n_win):
        txt = " ".join(W.get(w, []))
        rows.append(dict(unit_id=f"{vno}-{w}", video_no=vno, server=meta.server, role_class=meta.role_class,
                         phase=meta.phase, server_day=meta.server_day, streamer=meta.streamer, t_min=w,
                         text=txt[:1500], words=len(txt.split()), n_chat=cnt.get(w, 0)))
u = pd.DataFrame(rows)
u["speech_ok"] = u.words >= 5
u.to_csv(D / "units_rpwin.csv", index=False)
pd.DataFrame(chats, columns=["unit_id", "text"]).to_parquet(D / "chat_msgs.parquet", index=False)
print(len(u), "windows;", u.speech_ok.sum(), "with speech;", len(chats), "chat messages")
print(u.groupby(["server", "phase"]).size().unstack())
