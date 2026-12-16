"""Robustness ②: a second, independent LLM coder with the same guide and schema as 02_llm_code.py.

Model: LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct (different model family; strong in Korean). Random samples
(seed 47): 3,000 GTA V/RDR2 candidates and 1,500 RP candidates. Output: data/vif/llm2_<layer>.csv
  TMPDIR=/home3/hahely/tmp VLLM_USE_FLASHINFER_SAMPLER=0 CUDA_VISIBLE_DEVICES=0 \
    /home3/hahely/sovereign_llm_audit/.venv-vllm/bin/python scripts/vif/13_second_coder.py
"""
import importlib.util, json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
spec = importlib.util.spec_from_file_location("c1", ROOT / "scripts/vif/02_llm_code.py")
c1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c1)
N = {"yt": 3000, "rp": 1500}


def main():
    from vllm import LLM, SamplingParams
    from vllm.sampling_params import StructuredOutputsParams
    llm = LLM("LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct", max_model_len=4096, gpu_memory_utilization=0.88,
              enforce_eager=True, trust_remote_code=True)
    tok = llm.get_tokenizer()
    sp = SamplingParams(temperature=0, max_tokens=120, structured_outputs=StructuredOutputsParams(json=c1.SCHEMA))
    for layer in ["yt", "rp"]:
        u = pd.read_csv(D / f"units_{layer}.csv").sample(N[layer], random_state=47)
        prompts = [tok.apply_chat_template(
            [{"role": "system", "content": c1.GUIDE},
             {"role": "user", "content": c1.CTX[layer].format(game=c1.GAME[g]) + "\nComment:\n" + t + "\n\nReturn the JSON."}],
            tokenize=False, add_generation_prompt=True) for g, t in zip(u.group, u.text)]
        res = llm.generate(prompts, sp)
        rows = []
        for uid, r in zip(u.unit_id, res):
            try:
                j = json.loads(r.outputs[0].text)
            except json.JSONDecodeError:
                j = {}
            rows.append({"unit_id": uid, **{k: j.get(k, "parse_error") for k in c1.SCHEMA["properties"]}})
        pd.DataFrame(rows).to_csv(D / f"llm2_{layer}.csv", index=False)
        print(layer, len(rows), flush=True)


if __name__ == "__main__":
    main()
