"""Flag YouTube comments, Chzzk chat and transcripts with the RP lexicon (codebook_rp.md, D-047).

Per server, separately (no cross-server tests, D-047):
  outputs/rp/<layer>_code_rates.csv     codes per 1,000 units, per-video median, n videos
  outputs/rp/<layer>_code_cooc.csv      code co-occurrence (share of units with code X that also have Y)
  data/rp/coded/<layer>_check_sample.csv  up to 50 random flagged units per server x code, for hand checking
Layers: yt (comments), chat (replay chat), asr (60 s transcript windows).

  python scripts/rp/08_flag_rp.py yt|chat|asr
"""
import gzip, json, re, sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LEX = {k: re.compile(v, re.I) for k, v in json.loads((ROOT / "research/rp_servers/lexicon_rp.json").read_text()).items()
       if not k.startswith("_")}
CODES = list(LEX)
OUTT = ROOT / "outputs/rp"; OUTT.mkdir(parents=True, exist_ok=True)
CODED = ROOT / "data/rp/coded"; CODED.mkdir(parents=True, exist_ok=True)


def load_yt():
    v = pd.read_csv(ROOT / "data/rp/processed/yt_comment_queue.csv")
    rows = []
    for _, r in v.iterrows():
        f = ROOT / "data/raw/comments" / f"{r.video_id}.jsonl.gz"
        if not f.exists():
            continue
        with gzip.open(f, "rt") as fh:
            for line in fh:
                c = json.loads(line)
                rows.append((r.server, r.video_id, r.main_frame, c["comment_id"], c["text"], c["is_reply"]))
    return pd.DataFrame(rows, columns=["server", "unit_group", "frame", "unit_id", "text", "is_reply"])


def load_chat():
    s = pd.read_csv(ROOT / "data/rp/processed/chzzk_sample.csv")
    rows = []
    for _, r in s.iterrows():
        f = ROOT / "data/rp/raw/chat" / f"{r.video_no}.jsonl.gz"
        if not f.exists():
            continue
        with gzip.open(f, "rt") as fh:
            for i, line in enumerate(fh):
                m = json.loads(line)
                rows.append((r.server, r.video_no, r.role_class, f"{r.video_no}-{i}", m["text"], m["t_ms"]))
    return pd.DataFrame(rows, columns=["server", "unit_group", "role_class", "unit_id", "text", "t_ms"])


def load_asr(win=60):
    rows = []
    for f in sorted((ROOT / "data/rp/raw/transcripts").glob("*.json")):
        d = json.loads(f.read_text())
        buckets = {}
        for s in d["segments"]:
            buckets.setdefault(int(s["start"] // win), []).append(s["text"])
        for b, txt in buckets.items():
            rows.append((d["server"], d["video_no"], d["role_class"], f"{d['video_no']}-{b}", " ".join(txt), b * win))
    return pd.DataFrame(rows, columns=["server", "unit_group", "role_class", "unit_id", "text", "t_s"])


def main(layer):
    df = {"yt": load_yt, "chat": load_chat, "asr": load_asr}[layer]()
    if df.empty:
        sys.exit("no data")
    df["text"] = df.text.fillna("").astype(str)
    for c in CODES:
        df[c] = df.text.map(lambda t, rx=LEX[c]: bool(rx.search(t)))
    rates, cooc, checks = [], [], []
    for srv, g in df.groupby("server"):
        per_vid = g.groupby("unit_group")[CODES].mean() * 1000
        sizes = g.groupby("unit_group").size()
        big = per_vid[sizes >= 30]
        for c in CODES:
            rates.append(dict(server=srv, code=c, n_units=len(g), n_flagged=int(g[c].sum()),
                              per_1000=round(g[c].mean() * 1000, 2), n_groups=len(sizes),
                              group_median_per_1000=round(big[c].median(), 2) if len(big) else None))
            fl = g[g[c]]
            for c2 in CODES:
                if c2 != c and len(fl):
                    cooc.append(dict(server=srv, code=c, with_code=c2, share=round(fl[c2].mean(), 3)))
            checks.append(fl.sample(min(50, len(fl)), random_state=47).assign(check_code=c, correct=""))
        if "role_class" in g:
            rr = (g.groupby("role_class")[CODES].mean() * 1000).round(2).assign(server=srv, n=g.groupby("role_class").size())
            rr.to_csv(OUTT / f"{layer}_{srv}_by_role.csv")
    pd.DataFrame(rates).to_csv(OUTT / f"{layer}_code_rates.csv", index=False)
    pd.DataFrame(cooc).to_csv(OUTT / f"{layer}_code_cooc.csv", index=False)
    cols = ["server", "unit_group", "unit_id", "check_code", "correct", "text"]
    pd.concat(checks)[cols].to_csv(CODED / f"{layer}_check_sample.csv", index=False)
    print(pd.DataFrame(rates).pivot(index="code", columns="server", values="per_1000"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "yt")
