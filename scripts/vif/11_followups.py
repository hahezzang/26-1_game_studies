"""Follow-up analyses suggested by the paper draft (Google Doc, Final paper_js tab), all EXPLORATORY.

 5. RP comments: drop "waiting for the next upload" comments the LLM coded as in-game waiting; recompute §4.1 numbers.
 1. VOD minutes: the same job / waiting / travel minute done together vs alone -> viewer-chat emotion (within-VOD).
 2. VOD minutes: job done by crime-role streamers (labour as a means to gang play) vs citizen/business roles.
 4. RP comments: written during the server vs months later vs > 1 year later (post-hoc reappraisal).
 3. RP waiting: waiting for a person vs waiting for the system (queues, respawn, server).
Outputs: outputs/vif/followup_*.csv and outputs/vif/FOLLOWUPS.md
"""
import gzip, importlib.util, json, re, warnings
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
MD = ["# Follow-up analyses (exploratory; LLM + KOTE codes)", "",
      "Requested after the paper draft review (Google Doc tab 'Final paper_js'). Statistical conventions as in RESULTS_vif.md "
      "§ 'How to read the statistics'. Each server is described on its own.", ""]

UPLOAD = re.compile(r"업로드|올라오|올라왔|올려(줘|주|주세요|라)|다음\s*(편|화|영상|이야기)|다음편|다음화|영상\s*(언제|기다)|편집|업뎃|"
                    r"새\s*(편|영상)|정주행|몇\s*편|\d+\s*화|이\s*영상|이것만\s*기다|이거\s*기다|기다리고\s*있었|기다렸(다|어|습니다)|"
                    r"존버|알림|구독", re.I)
SNAME = {"bongnudo1": "봉누도", "bongnudo2": "봉누도 2", "kongbap": "콩밥특별시"}


def gee(d, f, fam, grp):
    return smf.gee(f, groups=grp, data=d, family=fam, cov_struct=sm.cov_struct.Exchangeable()).fit()


def ols_fe(d, f, grp):
    """OLS with fixed effects in the formula and cluster-robust SE by grp (within-VOD comparison)."""
    return smf.ols(f, data=d).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d[grp])[0]})


def row(r, term, **kw):
    ci = r.conf_int().loc[term]
    return dict(**kw, coef=round(r.params[term], 4), lo=round(ci[0], 4), hi=round(ci[1], 4), p=round(r.pvalues[term], 4))


# ---------------------------------------------------------------- 5
m = a.load("rp")
s = m[m.about_slow == "yes"].copy()
s["upload_wait"] = (s.object == "waiting") & s.text.str.contains(UPLOAD)
excl = s[s.upload_wait]
s5 = s[~s.upload_wait].copy()
excl[["unit_id", "group", "likes", "text"]].to_csv(OUT / "followup5_excluded_upload_waiting.csv", index=False, encoding="utf-8-sig")
obj = pd.DataFrame({"before_n": s.object.value_counts(), "after_n": s5.object.value_counts()}).fillna(0).astype(int)
obj["before_pct"] = (100 * obj.before_n / len(s)).round(1); obj["after_pct"] = (100 * obj.after_n / len(s5)).round(1)
obj = obj.sort_values("after_n", ascending=False)
obj.to_csv(OUT / "followup5_object_dist.csv")
v5 = s5[s5.structure.isin(["V", "I", "F"])].copy()
emo = v5.groupby("structure").agg(n=("unit_id", "size"), NEG=("NEG", "mean"), POS=("POS", "mean"), BORED=("BORED", "mean"),
                                  TIRED=("TIRED", "mean")).round(3).reindex(["V", "I", "F"])
st5 = s5[s5.stance.isin(["V", "I", "F"])].groupby("stance").agg(n=("unit_id", "size"), NEG=("NEG", "mean"),
                                                                 POS=("POS", "mean")).round(3).reindex(["V", "I", "F"])
v5["structure"] = pd.Categorical(v5.structure, ["V", "I", "F"])
v5["object2"] = v5.object.where(v5.object.isin(v5.object.value_counts()[lambda x: x >= 30].index), "other")
G5 = []
for o in ["NEG", "POS", "BORED", "TIRED"]:
    r = gee(v5, f"{o} ~ C(structure) + C(object2) + C(group)", sm.families.Binomial(), "cluster")
    for lv in ["I", "F"]:
        t = f"C(structure)[T.{lv}]"; ci = r.conf_int().loc[t]
        G5.append(dict(outcome=o, contrast=f"{lv} vs V", OR=round(np.exp(r.params[t]), 2), lo=round(np.exp(ci[0]), 2),
                       hi=round(np.exp(ci[1]), 2), p=round(r.pvalues[t], 4), n=len(v5)))
G5 = pd.DataFrame(G5); G5.to_csv(OUT / "followup5_gee.csv", index=False); emo.to_csv(OUT / "followup5_emo_by_structure.csv")
MD += ["## 5. RP §4.1 recomputed without upload-waiting comments", "",
       f"Comments the LLM coded as in-game `waiting` but that are about waiting for the next video (keyword rule): **{len(excl)}** of "
       f"{(s.object == 'waiting').sum()} waiting units excluded (list: `followup5_excluded_upload_waiting.csv`). Remaining slowness units: {len(s5)} (was {len(s)}).", "",
       "Object distribution before / after:", "", obj.to_markdown(), "",
       "Emotion by structure (after):", "", emo.to_markdown(), "", "By stance (after):", "", st5.to_markdown(), "",
       "GEE (video clusters, adjusted for object and server), OR vs V:", "", G5.to_markdown(index=False), ""]

# ---------------------------------------------------------------- windows
u = pd.read_csv(D / "units_rpwin.csv").merge(pd.read_csv(D / "llm_rpwin.csv").drop(columns="raw"), on="unit_id")
w = u.merge(pd.read_parquet(D / "emo_rpwin_chat.parquet"), on="unit_id")
w = w[w.n_chat >= 5].copy()  # need some chat to have a share
CH = ["NEG", "POS", "BORED", "TIRED"]

# 1
R1 = []
for act in ["job", "waiting", "travel", "duty"]:
    d = w[(w.activity == act) & w.social.isin(["together", "alone"])].copy()
    d["together"] = (d.social == "together").astype(int)
    for srv, g in list(d.groupby("server")) + [("ALL", d)]:
        if g.together.nunique() < 2 or g.video_no.nunique() < 6 or min(g.together.sum(), (1 - g.together).sum()) < 20:
            continue
        for o in CH + ["n_chat"]:
            f = f"{o} ~ together + C(video_no)"
            try:
                r = ols_fe(g, f, "video_no")
                R1.append(row(r, "together", activity=act, server=srv, outcome=o, n=len(g), n_together=int(g.together.sum()),
                              vods=g.video_no.nunique(), mean_alone=round(g[g.together == 0][o].mean(), 3),
                              mean_together=round(g[g.together == 1][o].mean(), 3)))
            except Exception:  # noqa: BLE001
                pass
R1 = pd.DataFrame(R1); R1.to_csv(OUT / "followup1_together_vs_alone.csv", index=False)
MD += ["## 1. Same activity minute, together vs alone → viewer chat (within-VOD)", "",
       "OLS with a fixed effect per VOD (so the comparison is inside the same broadcast), SE clustered by VOD. "
       "Outcome = share of chat messages in the minute with the KOTE emotion (n_chat = messages per minute). coef = together − alone. "
       "Minutes with ≥ 5 chat messages.", "",
       R1[R1.server == "ALL"].to_markdown(index=False), "", "Per server, p < .05 only:", "",
       R1[(R1.server != "ALL") & (R1.p < .05)].to_markdown(index=False) if len(R1) else "", ""]

# 2
d = w[(w.activity == "job") & w.role_class.isin(["crime", "citizen", "business"])].copy()
d["crime_role"] = (d.role_class == "crime").astype(int)
R2 = []
for srv, g in list(d.groupby("server")) + [("ALL", d)]:
    if g.crime_role.nunique() < 2 or g[g.crime_role == 1].video_no.nunique() < 2:
        continue
    for o in CH + ["n_chat"]:
        f = f"{o} ~ crime_role" + (" + C(server)" if srv == "ALL" else "")
        try:
            r = gee(g, f, sm.families.Gaussian(), "video_no")
            R2.append(row(r, "crime_role", server=srv, outcome=o, n=len(g), vods_crime=g[g.crime_role == 1].video_no.nunique(),
                          vods_other=g[g.crime_role == 0].video_no.nunique(),
                          mean_other=round(g[g.crime_role == 0][o].mean(), 3), mean_crime=round(g[g.crime_role == 1][o].mean(), 3)))
        except Exception:  # noqa: BLE001
            pass
# structure of job minutes by role: is job coded more 'I' for crime roles?
sj = d.groupby(["server", "crime_role"]).structure.value_counts(normalize=True).unstack(fill_value=0).round(3)
R2 = pd.DataFrame(R2); R2.to_csv(OUT / "followup2_job_by_role.csv", index=False); sj.to_csv(OUT / "followup2_job_structure_by_role.csv")
MD += ["## 2. Job minutes: crime-role streamers (labour as a means to gang play) vs citizen/business roles", "",
       "GEE (Gaussian, VOD clusters). coef = crime role − other roles. Between-streamer comparison: few VODs per cell, read as descriptive.", "",
       R2.to_markdown(index=False) if len(R2) else "not enough VODs", "",
       "LLM structure code of job minutes by role (share):", "", sj.to_markdown(), ""]

# ---------------------------------------------------------------- 4
END = {"bongnudo1": "2024-12-17", "kongbap": "2025-06-09", "bongnudo2": "2026-10-05"}
pub = {}
for vid in s.cluster.unique():
    f = ROOT / "data/raw/comments" / f"{vid}.jsonl.gz"
    for line in gzip.open(f, "rt"):
        c = json.loads(line); pub[c["comment_id"]] = c["published_at"]
s4 = s5.copy()
s4["published"] = pd.to_datetime(s4.unit_id.map(pub), utc=True)
s4["days_after_end"] = (s4.published - pd.to_datetime(s4.group.map(END)).dt.tz_localize("UTC")).dt.days
s4["when"] = pd.cut(s4.days_after_end, [-10_000, 7, 180, 100_000], labels=["during_or_1wk", "1wk_6mo", "over_6mo"])
desc4 = s4.groupby(["group", "when"]).agg(n=("unit_id", "size"), NEG=("NEG", "mean"), POS=("POS", "mean"),
                                          BORED=("BORED", "mean"), TIRED=("TIRED", "mean"),
                                          stanceV=("stance", lambda x: (x == "V").mean())).round(3)
R4 = []
d4 = s4.dropna(subset=["when"]).copy()
d4["when"] = pd.Categorical(d4.when.astype(str), ["during_or_1wk", "1wk_6mo", "over_6mo"])
d4["object2"] = d4.object.where(d4.object.isin(d4.object.value_counts()[lambda x: x >= 30].index), "other")
for o in ["NEG", "POS", "BORED", "TIRED"]:
    try:
        r = gee(d4, f"{o} ~ C(when) + C(object2) + C(group)", sm.families.Binomial(), "cluster")
        for t in [x for x in r.params.index if x.startswith("C(when)")]:
            ci = r.conf_int().loc[t]
            R4.append(dict(outcome=o, term=t.replace("C(when)[T.", "").rstrip("]") + " vs during_or_1wk",
                           OR=round(np.exp(r.params[t]), 2), lo=round(np.exp(ci[0]), 2), hi=round(np.exp(ci[1]), 2),
                           p=round(r.pvalues[t], 4), n=len(d4)))
    except Exception as e:  # noqa: BLE001
        print("4 fail", o, e)
R4 = pd.DataFrame(R4); R4.to_csv(OUT / "followup4_hindsight.csv", index=False); desc4.to_csv(OUT / "followup4_hindsight_desc.csv")
MD += ["## 4. Hindsight: comments written during the server vs later", "",
       "Comment date relative to the server's last day: during or ≤ 1 week after / 1 week–6 months / > 6 months. "
       "GEE (video clusters) adjusted for object and server. Upload-waiting comments already excluded.", "",
       desc4.to_markdown(), "", R4.to_markdown(index=False), ""]

# ---------------------------------------------------------------- 3
PERSON = re.compile(r"택시|태워|데리러|데려|올\s*때까지|기다려\s*(줘|줄|준)|약속|동료|친구|형님|누나|언니|오빠|손님|구하러|살리러|EMS\s*(오|기다)|"
                    r"경찰\s*(오|기다)|와\s*줘|올게|금방\s*갈", re.I)
SYSTEM = re.compile(r"대기열|줄\s*서|순서|순번|리스폰|리붓|재부팅|서버|쿨\s*타임|쿨타임|타이머|대기\s*시간|콜\s*(밀|대기)|로딩|점검|"
                    r"업데이트|패치|오픈\s*(대기|기다)|접속", re.I)
wt = s5[s5.object == "waiting"].copy()
wt["target"] = np.select([wt.text.str.contains(PERSON) & ~wt.text.str.contains(SYSTEM),
                          wt.text.str.contains(SYSTEM) & ~wt.text.str.contains(PERSON)], ["person", "system"], "unclear")
desc3 = wt.groupby("target").agg(n=("unit_id", "size"), NEG=("NEG", "mean"), POS=("POS", "mean"), BORED=("BORED", "mean"),
                                 TIRED=("TIRED", "mean"), stanceV=("stance", lambda x: (x == "V").mean())).round(3)
d3 = wt[wt.target.isin(["person", "system"])].copy(); d3["person"] = (d3.target == "person").astype(int)
R3 = []
for o in ["NEG", "POS", "BORED", "TIRED"]:
    try:
        r = gee(d3, f"{o} ~ person + C(group)", sm.families.Binomial(), "cluster")
        ci = r.conf_int().loc["person"]
        R3.append(dict(outcome=o, OR_person_vs_system=round(np.exp(r.params["person"]), 2), lo=round(np.exp(ci[0]), 2),
                       hi=round(np.exp(ci[1]), 2), p=round(r.pvalues["person"], 4), n=len(d3)))
    except Exception as e:  # noqa: BLE001
        print("3 fail", o, e)
# VOD minutes: waiting minutes mentioning a person vs the system in the streamer's speech
ww = w[w.activity == "waiting"].copy()
ww["target"] = np.select([ww.text.str.contains(PERSON) & ~ww.text.str.contains(SYSTEM),
                          ww.text.str.contains(SYSTEM) & ~ww.text.str.contains(PERSON)], ["person", "system"], "unclear")
desc3w = ww.groupby(["server", "target"]).agg(n=("unit_id", "size"), **{f"chat_{c}": (c, "mean") for c in CH}).round(3)
d3w = ww[ww.target.isin(["person", "system"])].copy(); d3w["person"] = (d3w.target == "person").astype(int)
R3w = []
for o in CH:
    try:
        r = ols_fe(d3w, f"{o} ~ person + C(video_no)", "video_no")
        R3w.append(row(r, "person", outcome=f"chat_{o}", n=len(d3w), vods=d3w.video_no.nunique()))
    except Exception:  # noqa: BLE001
        pass
pd.DataFrame(R3).to_csv(OUT / "followup3_wait_target_comments.csv", index=False)
pd.DataFrame(R3w).to_csv(OUT / "followup3_wait_target_vod.csv", index=False)
MD += ["## 3. Waiting for a person vs waiting for the system", "",
       "Keyword rule (person: taxi, pick-up, promise, friend, EMS/police coming…; system: queue, respawn, reboot, server, cooldown, calls backed up…). "
       "Mixed or no cue = unclear (not tested).", "", "YouTube comments:", "", desc3.to_markdown(), "",
       pd.DataFrame(R3).to_markdown(index=False), "", "VOD waiting minutes (viewer chat; within-VOD OLS, coef = person − system):", "",
       desc3w.to_markdown(), "", pd.DataFrame(R3w).to_markdown(index=False), ""]

(OUT / "FOLLOWUPS.md").write_text("\n".join(MD))
print("\n".join(MD))
