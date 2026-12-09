"""Bundle statistical raw data + result tables into one shareable folder and zip (team sharing).

No author/channel IDs of commenters or chat users are included; comment texts are public YouTube text.
  python scripts/make_share_bundle.py  ->  outputs/share/stats_raw_<date>/ and outputs/share/stats_raw_<date>.zip
"""
import importlib.util, shutil
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NAME = f"stats_raw_{date.today():%Y%m%d}"
B = ROOT / "outputs/share" / NAME
if B.exists():
    shutil.rmtree(B)
for d in ["1_voluntariness/unit_level", "1_voluntariness/results", "1_voluntariness/human_coding",
          "2_rp_servers/unit_level", "2_rp_servers/results", "3_main_gtav_rdr2/results", "docs"]:
    (B / d).mkdir(parents=True)

# 1. voluntariness: unit-level merged (units + LLM codes + emotion scores + derived flags)
spec = importlib.util.spec_from_file_location("a", ROOT / "scripts/vif/05_analysis.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
for layer in ["yt", "rp"]:
    m = a.load(layer)
    lead = ["unit_id", "layer", "group", "cluster", "frame", "likes", "text", "about_slow", "object", "structure",
            "stance", "social", "valence", "NEG", "POS", "BORED"] + (["TIRED"] if "TIRED" in m else [])
    cols = lead + [c for c in m.columns if c not in lead]
    m[cols].rename(columns={"cluster": "video_id", "group": "game_or_server"}) \
        .to_csv(B / f"1_voluntariness/unit_level/units_coded_{layer}.csv", index=False, encoding="utf-8-sig")
# RP 60 s windows: speech + LLM activity/structure codes + KOTE flags (speech) + chat emotion shares
w = pd.read_csv(ROOT / "data/vif/units_rpwin.csv").merge(pd.read_csv(ROOT / "data/vif/llm_rpwin.csv").drop(columns="raw"),
                                                        on="unit_id", how="left")
es = pd.read_parquet(ROOT / "data/vif/emo_rpwin_speech.parquet")
for k, v in a.KEYS["rp"].items():
    es[f"speech_{k}"] = (es[[l for l in v if l in es]] >= a.TH).any(axis=1).astype(int)
ec = pd.read_parquet(ROOT / "data/vif/emo_rpwin_chat.parquet").rename(
    columns={k: f"chat_{k}_share" for k in ["NEG", "POS", "BORED", "TIRED"]})
w.merge(es[["unit_id"] + [c for c in es if c.startswith("speech_")]], on="unit_id", how="left") \
 .merge(ec, on="unit_id", how="left") \
 .to_csv(B / "1_voluntariness/unit_level/rp_windows_coded.csv", index=False, encoding="utf-8-sig")
for f in (ROOT / "outputs/vif").iterdir():
    shutil.copy(f, B / "1_voluntariness/results")
for f in (ROOT / "data/coded").glob("vif_human_sample*.csv"):
    shutil.copy(f, B / "1_voluntariness/human_coding")

# 2. RP servers
for f in ["roster.csv", "chzzk_vods.csv", "chzzk_sample.csv", "yt_videos.csv"]:
    shutil.copy(ROOT / "data/rp/processed" / f, B / "2_rp_servers/unit_level")
for f in (ROOT / "outputs/rp").iterdir():
    shutil.copy(f, B / "2_rp_servers/results")

# 3. main study tables
for f in (ROOT / "outputs/tables").iterdir():
    shutil.copy(f, B / "3_main_gtav_rdr2/results")
shutil.copy(ROOT / "outputs/qualitative_examples.md", B / "3_main_gtav_rdr2/results")

# docs
for f in ["FINDINGS.md", "research/voluntariness_context.md", "research/coding_guide_vif.md",
          "research/rp_servers/FINDINGS_rp.md", "research/rp_servers/design_analysis.md",
          "research/rp_servers/codebook_rp.md", "research/rp_servers/lexicon_rp.json", "research/lexicon.json"]:
    shutil.copy(ROOT / f, B / "docs")

(B / "README.md").write_text((ROOT / "scripts/share_bundle_README.md").read_text())
shutil.make_archive(str(B), "zip", B.parent, NAME)
print(B, "->", str(B) + ".zip")
