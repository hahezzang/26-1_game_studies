"""Robustness ①: take `structure` from the game side (research/design_status_table.csv), not from the comment.

The LLM is asked ONLY which listed activity the comment evaluates (no voluntariness judgement). The activity id is then
mapped to its design status (V/I/F) in the table. `travel_unspecified`, `other`, `none` -> U (excluded from tests).
Input : data/vif/units_{yt,rp}.csv restricted to units the first pass judged about slowness (and, for rp, not upload-waiting)
Output: data/vif/act_<layer>.csv (unit_id, activity, design_status)
  TMPDIR=/home3/hahely/tmp VLLM_USE_FLASHINFER_SAMPLER=0 CUDA_VISIBLE_DEVICES=1,2 \
    /home3/hahely/sovereign_llm_audit/.venv-vllm/bin/python scripts/vif/12_activity_extract.py yt rp
"""
import json, sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
TAB = pd.read_csv(ROOT / "research/design_status_table.csv")
GAMES = {"gtav": "Grand Theft Auto V", "rdr2": "Red Dead Redemption 2", "bongnudo1": "Korean GTA5 role-play server 봉누도 (season 1)",
         "bongnudo2": "Korean GTA5 role-play server 봉누도 2", "kongbap": "Korean GTA5 role-play server 콩밥특별시"}
EXTRA = [("travel_unspecified", "Travel or getting around, purpose not stated (not clearly to/between missions, not clearly free roaming)"),
         ("other", "Some other slow, long, repetitive or waiting activity not in the list"),
         ("none", "The comment does not evaluate any slow activity of play")]
SYS = """You read one online comment about a video game. Identify which ACTIVITY the comment is evaluating when it talks
about slow, long, repetitive or waiting time. Choose exactly one id from the list. Do NOT judge whether the activity
is voluntary or forced; only identify the activity. If several are mentioned, choose the one the evaluation is about.
Comments about waiting for a new video or upload are 'none'."""


def options(game):
    rows = TAB[TAB.game == game][["activity_id", "activity"]].values.tolist()
    if game in ("rdr2", "gtav"):
        rows += EXTRA
    else:
        rows += EXTRA[1:]
    return rows


def main():
    from vllm import LLM, SamplingParams
    from vllm.sampling_params import StructuredOutputsParams
    llm = LLM("Qwen/Qwen3-32B-AWQ", tensor_parallel_size=2, max_model_len=4096, gpu_memory_utilization=0.88,
              enable_prefix_caching=True, enforce_eager=True)
    tok = llm.get_tokenizer()
    for layer in sys.argv[1:] or ["yt", "rp"]:
        u = pd.read_csv(D / f"units_{layer}.csv")
        c = pd.read_csv(D / f"llm_{layer}.csv")[["unit_id", "about_slow"]]
        u = u.merge(c, on="unit_id")
        u = u[u.about_slow == "yes"]
        if layer == "rp":
            ex = set(pd.read_csv(ROOT / "outputs/vif/followup5_excluded_upload_waiting.csv").unit_id)
            u = u[~u.unit_id.isin(ex)]
        prompts, params = [], []
        for g, t in zip(u.group, u.text):
            opts = options(g)
            ids = [o[0] for o in opts]
            listing = "\n".join(f"- {i}: {d}" for i, d in opts)
            prompts.append(tok.apply_chat_template(
                [{"role": "system", "content": SYS},
                 {"role": "user", "content": f"Game: {GAMES[g]}\nActivities:\n{listing}\n\nComment:\n{t}\n\nReturn JSON {{\"activity\": id}}."}],
                tokenize=False, add_generation_prompt=True, enable_thinking=False))
            schema = {"type": "object", "required": ["activity"], "additionalProperties": False,
                      "properties": {"activity": {"type": "string", "enum": ids}}}
            params.append(SamplingParams(temperature=0, max_tokens=30, structured_outputs=StructuredOutputsParams(json=schema)))
        res = llm.generate(prompts, params)
        acts = []
        for r in res:
            try:
                acts.append(json.loads(r.outputs[0].text)["activity"])
            except Exception:  # noqa: BLE001
                acts.append("parse_error")
        out = u[["unit_id", "group"]].copy()
        out["activity"] = acts
        st = TAB.set_index(["game", "activity_id"]).design_status.to_dict()
        out["design_status"] = [st.get((g, a), "U") for g, a in zip(out.group, out.activity)]
        out.to_csv(D / f"act_{layer}.csv", index=False)
        print(layer, len(out), out.design_status.value_counts().to_dict(), flush=True)


if __name__ == "__main__":
    main()
