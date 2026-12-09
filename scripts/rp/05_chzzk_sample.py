"""Stage C step 2: draw the VOD sample for ASR and chat collection (D-047).

Strata per server: role_class x phase (early / mid / late third of the server days).
One VOD per cell, drawn at random (seed 47) among GTA 5 category VODs >= 2 h. Staff (guides, host) are excluded.
Output: data/rp/processed/chzzk_sample.csv (chzzk_vods.csv columns + phase)
"""
import random
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
V = pd.read_csv(ROOT / "data/rp/processed/chzzk_vods.csv")
ROLES = ["police", "ems", "press", "transit", "crime", "business", "citizen"]
# role per (server, channel) from the current roster: the most public role a streamer held
PRIO = {r: i for i, r in enumerate(["staff", "police", "ems", "press", "transit", "crime", "business",
                                     "government", "crew", "citizen"])}
R = pd.read_csv(ROOT / "data/rp/processed/roster.csv")
R = R[R.keep] if "keep" in R else R
R["prio"] = R.role_class.map(PRIO)
best = R.sort_values("prio").drop_duplicates(["server", "chzzk_id"])[["server", "chzzk_id", "role_class"]]
V = V.drop(columns="role_class").merge(best, on=["server", "chzzk_id"], how="left")
V["role_class"] = V.role_class.fillna("citizen").replace({"crew": "citizen", "government": "citizen"})
MIN_S = 2 * 3600

rows = []
rng = random.Random(47)
for srv, g in V.groupby("server"):
    g = g[(g.duration_s >= MIN_S) & g.role_class.isin(ROLES) & (g.category == "GTA 5")].copy()
    last = g.server_day.max()
    g["phase"] = pd.cut(g.server_day, bins=[0, last / 3, 2 * last / 3, last + 1], labels=["early", "mid", "late"])
    for role in ROLES:
        for ph in ["early", "mid", "late"]:
            c = g[(g.role_class == role) & (g.phase == ph)]
            if len(c):
                rows.append(c.iloc[rng.randrange(len(c))])
S = pd.DataFrame(rows)
S.to_csv(ROOT / "data/rp/processed/chzzk_sample.csv", index=False)
print(S.groupby(["server", "role_class"]).size().unstack(fill_value=0))
print("VODs", len(S), "hours", round(S.duration_s.sum() / 3600))

# Replacements: replays that cannot be downloaded (HTTP 401 = restricted after the fact) are listed in
# data/rp/raw/media/<video_no>.failed by 06_chzzk_asr.py. Each is swapped for another VOD of the same
# server x role x phase cell, drawn with its own seed so the other cells stay unchanged.
failed = {int(p.stem) for p in (ROOT / "data/rp/raw/media").glob("*.failed")}
if failed & set(S.video_no):
    pool = V[(V.duration_s >= MIN_S) & (V.category == "GTA 5")].copy()
    for srv, g in pool.groupby("server"):
        last = g.server_day.max()
        pool.loc[g.index, "phase"] = pd.cut(g.server_day, bins=[0, last / 3, 2 * last / 3, last + 1],
                                            labels=["early", "mid", "late"]).astype(str)
    for i, vno in enumerate(sorted(failed & set(S.video_no))):
        row = S[S.video_no == vno].iloc[0]
        c = pool[(pool.server == row.server) & (pool.role_class == row.role_class) & (pool.phase == str(row.phase))
                 & ~pool.video_no.isin(failed | set(S.video_no))]
        S = S[S.video_no != vno]
        if len(c):
            new = c.iloc[random.Random(4700 + i).randrange(len(c))].copy()
            new["replaces"] = vno
            S = pd.concat([S, new.to_frame().T], ignore_index=True)
            print(f"replaced {vno} -> {new.video_no} ({row.server} {row.role_class} {row.phase})")
        else:
            print(f"no replacement for {vno} ({row.server} {row.role_class} {row.phase})")
    S.to_csv(ROOT / "data/rp/processed/chzzk_sample.csv", index=False)
