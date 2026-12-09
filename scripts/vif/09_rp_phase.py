"""Within one RP server: the same kind of situation early vs late in the server's run.

"Similar situation" = the same LLM-coded activity in a 60-second window (travel, job, waiting, duty, ...),
compared between the early and late thirds of that server's days (chzzk_sample phase). Each server is analysed on its own.
Outcomes:
  structure      share of windows coded F (forced) / I / V by the LLM
  speech NEG/POS/BORED/TIRED   KOTE on the streamer's speech in the window (threshold 0.3)
  chat_*         share of viewer chat messages in the window flagged NEG/POS/BORED/TIRED (KOTE)
  chat_rate      chat messages per minute (engagement)
Tests: GEE clustered by VOD, outcome ~ late (vs early) + role_class, per server x activity.
Also: time-use profile (share of minutes per activity) per server x phase, and within-streamer pairs
(streamers sampled in both the early and the late phase).
Outputs: outputs/vif/rp_phase_*.csv and rp_phase_summary.md
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
OUT = ROOT / "outputs/vif"
TH = 0.3
KEYS = {"NEG": ["짜증", "불평/불만", "지긋지긋", "귀찮음", "힘듦/지침", "재미없음", "안타까움/실망"],
        "POS": ["즐거움/신남", "행복", "기쁨", "편안/쾌적", "흐뭇함(귀여움/예쁨)", "뿌듯함"],
        "BORED": ["재미없음", "지긋지긋", "귀찮음"], "TIRED": ["힘듦/지침"]}
SNAME = {"bongnudo1": "봉누도", "bongnudo2": "봉누도 2", "kongbap": "콩밥특별시"}

u = pd.read_csv(D / "units_rpwin.csv")
c = pd.read_csv(D / "llm_rpwin.csv").drop(columns="raw")
es = pd.read_parquet(D / "emo_rpwin_speech.parquet")
ec = pd.read_parquet(D / "emo_rpwin_chat.parquet").rename(columns={k: f"chat_{k}" for k in KEYS})
for k, v in KEYS.items():
    es[k] = (es[[l for l in v if l in es]] >= TH).any(axis=1).astype(int)
m = u.merge(c, on="unit_id").merge(es[["unit_id"] + list(KEYS)], on="unit_id").merge(ec, on="unit_id", how="left")
m["chat_rate"] = m.n_chat
m = m[m.phase.isin(["early", "mid", "late"]) & (m.activity != "parse_error")]
for s in ["F", "I", "V"]:
    m[f"is_{s}"] = (m.structure == s).astype(int)
m["late"] = (m.phase == "late").astype(int)
print(len(m), "coded windows")

# 1. time-use profile
tu = (m.groupby(["server", "phase", "activity"]).size() / m.groupby(["server", "phase"]).size()).round(3) \
    .unstack("phase")[["early", "mid", "late"]].reset_index()
tu.to_csv(OUT / "rp_phase_timeuse.csv", index=False)

# 2. descriptive early vs late per server x activity
OUTC = ["is_F", "is_I", "is_V", "NEG", "POS", "BORED", "TIRED", "chat_NEG", "chat_POS", "chat_BORED", "chat_TIRED", "chat_rate"]
el = m[m.phase.isin(["early", "late"])]
desc = el.groupby(["server", "activity", "phase"]).agg(n=("unit_id", "size"), vods=("video_no", "nunique"),
                                                        **{o: (o, "mean") for o in OUTC}).round(3).reset_index()
desc.to_csv(OUT / "rp_phase_desc.csv", index=False)

# 3. GEE late vs early, per server x activity
rows = []
for (srv, act), g in el.groupby(["server", "activity"]):
    if g.video_no.nunique() < 6 or g.late.nunique() < 2 or (g.groupby("phase").size() < 30).any():
        continue
    for o in OUTC:
        d = g.dropna(subset=[o])
        binary = o in ["is_F", "is_I", "is_V", "NEG", "POS", "BORED", "TIRED"]
        if binary and (d[o].sum() < 5 or d[o].sum() > len(d) - 5):
            continue
        fam = sm.families.Binomial() if binary else sm.families.Gaussian()
        try:
            r = smf.gee(f"{o} ~ late + C(role_class)", groups="video_no", data=d, family=fam,
                        cov_struct=sm.cov_struct.Exchangeable()).fit()
        except Exception:  # noqa: BLE001
            try:
                r = smf.gee(f"{o} ~ late", groups="video_no", data=d, family=fam).fit()
            except Exception:  # noqa: BLE001
                continue
        b, (lo, hi), p = r.params["late"], r.conf_int().loc["late"], r.pvalues["late"]
        rows.append(dict(server=srv, activity=act, outcome=o, n=len(d), vods=d.video_no.nunique(),
                         early=round(d[d.late == 0][o].mean(), 3), late=round(d[d.late == 1][o].mean(), 3),
                         effect=round(np.exp(b) if binary else b, 3), lo=round(np.exp(lo) if binary else lo, 3),
                         hi=round(np.exp(hi) if binary else hi, 3), p=round(p, 4),
                         scale="OR" if binary else "diff"))
G = pd.DataFrame(rows)
G.to_csv(OUT / "rp_phase_gee.csv", index=False)

# 4. within-streamer pairs (same streamer, early and late VODs, same server)
pairs = el.groupby(["server", "streamer"]).phase.nunique()
pairs = pairs[pairs == 2].index
ws = el.set_index(["server", "streamer"]).loc[pairs].reset_index()
wsd = ws.groupby(["server", "streamer", "role_class", "activity", "phase"]).agg(
    n=("unit_id", "size"), **{o: (o, "mean") for o in ["is_F", "NEG", "POS", "BORED", "chat_NEG", "chat_POS", "chat_BORED", "chat_rate"]}
).round(3).reset_index()
wsd.to_csv(OUT / "rp_phase_within_streamer.csv", index=False)

# summary md
md = ["# RP servers: the same situation early vs late (first pass, LLM + KOTE codes, provisional)", "",
      "Each server alone. 'Same situation' = same LLM-coded activity in a 60 s window. Effects: OR (binary) or difference (chat shares, chat rate), late vs early, GEE clustered by VOD, adjusted for role.", ""]
for srv in ["bongnudo1", "kongbap", "bongnudo2"]:
    md.append(f"## {SNAME[srv]}")
    t = tu[tu.server == srv].set_index("activity")[["early", "mid", "late"]]
    md.append("Time use (share of coded minutes):\n\n" + t.to_markdown() + "\n")
    g = G[(G.server == srv) & (G.p < 0.05)].sort_values(["activity", "outcome"])
    if len(g):
        md.append("Significant late-vs-early differences (p < .05):\n\n" + g.drop(columns="server").to_markdown(index=False) + "\n")
    else:
        md.append("No late-vs-early difference reached p < .05.\n")
(OUT / "rp_phase_summary.md").write_text("\n".join(md))
print("\n".join(md))
