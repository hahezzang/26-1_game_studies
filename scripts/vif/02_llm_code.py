"""LLM-assisted coding of voluntariness/context (research/coding_guide_vif.md), with vLLM structured output.

Model: Qwen3-32B-AWQ (local HF cache), thinking off, temperature 0. Same rules as the human coders.
Run with the vLLM venv:
  CUDA_VISIBLE_DEVICES=1,2 /home3/hahely/sovereign_llm_audit/.venv-vllm/bin/python scripts/vif/02_llm_code.py yt rp
Output: data/vif/llm_<layer>.csv (unit_id + coded fields + raw json). Resumable per layer.
"""
import json, sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/vif"
MODEL = "Qwen/Qwen3-32B-AWQ"

GUIDE = """You code online comments about video games for a study of slow play.
Code what the comment says about slow, long, repetitive or waiting time IN THE GAME.

Fields:
- about_slow: "yes" if it talks about time, pace, waiting, travel, repetition or slowness of play. "no" for other senses
  (slow internet, slowed+reverb music, slow-mo clips, a car's top speed as a spec, waiting for the next video/upload). If "no", set all other fields to "none".
- object: what is slow. travel (moving through the world, horse, car, taxi, fast travel) | animation (animations, controls, looting) |
  chores (eating, camp, upkeep, cleaning) | story (mission/chapter pacing) | grind (earning money/items by repetition, jobs, 노가다) |
  waiting (queues, timers, respawn, waiting for other players or roles) | duty (work done because of an RP role: police, EMS, taxi service, reporter) | other
- structure: design-level status of that activity, from game knowledge, NOT from the speaker's mood.
  V = voluntary, can be skipped with nothing lost (free roam, cruising, fishing for fun, sightseeing).
  I = instrumental, optional in principle but needed for progress, money, upgrades, group goals (grinding, hunting for upgrades, RP jobs to fund a gang/business).
  F = forced, cannot be skipped; set by the game, server or another role (travel between story missions, unskippable animations, respawn timers, queues, mandatory duty).
  U = cannot tell.
- stance: how the SPEAKER frames their own engagement. V = chosen/enjoyed for itself ("I like to just ride", "놀러 감").
  I = means to an end ("had to grind to afford", "돈 벌려고"). F = imposed ("you have to", "forced", "can't skip", "억지로").
  none = no stance expressed.
- social: together (with others, crew, party) | alone | unknown
- valence: the speaker's evaluation of that slow time: positive | negative | mixed | neutral
Rules: code structure and stance independently (mismatches are allowed). If several activities, code the one the evaluation is about.
Read sarcasm for its intended meaning. Comments may be in Korean about Korean GTA5 role-play streamer servers (봉누도, 콩밥특별시)."""

ENUM = lambda *v: {"type": "string", "enum": list(v)}
SCHEMA = {"type": "object", "additionalProperties": False,
          "required": ["about_slow", "object", "structure", "stance", "social", "valence"],
          "properties": {
              "about_slow": ENUM("yes", "no"),
              "object": ENUM("travel", "animation", "chores", "story", "grind", "waiting", "duty", "other", "none"),
              "structure": ENUM("V", "I", "F", "U", "none"),
              "stance": ENUM("V", "I", "F", "none"),
              "social": ENUM("together", "alone", "unknown", "none"),
              "valence": ENUM("positive", "negative", "mixed", "neutral", "none")}}
CTX = {"yt": "Context: a YouTube comment under a video about {game}.",
       "rp": "Context: a Korean YouTube comment under a video about the GTA5 role-play streamer server '{game}'."}
GUIDE_WIN = """You code one minute of a Korean streamer's speech (automatic transcript, may contain errors) recorded while
role-playing on a GTA5 role-play server. Classify what the streamer is doing in this minute, as a study of slow, repetitive
and waiting time in play.
- activity: travel (driving, walking, riding a bike/taxi, going somewhere) | job (citizen work: mining, fishing, logging,
  construction/노가다, delivery, farming, cleaning, cooking) | waiting (queues, waiting for police/EMS/taxi/others, respawn,
  server reboot) | duty (work of a public role: police dispatch/arrest, EMS revive/treatment, taxi or repair service, reporting,
  city hall) | crime_combat (robbery, heist, fights, chases) | business (running a shop/club/restaurant) | social_rp (conversation,
  banter, story scenes) | non_game (talking to chat/viewers, technical issues, out of character) | other
- structure: design-level status of that activity. V = voluntary, could stop with nothing lost (hanging out, fishing for fun,
  sightseeing). I = instrumental, done to earn money/items/reputation or reach a goal (jobs for money, grinding). F = forced,
  imposed by the server, role duty or other players (mandatory duty, queues, waiting for others, respawn). U = cannot tell.
- social: together (with other players present/talking) | alone | unknown
- valence: the streamer's evaluation of what they are doing: positive | negative | mixed | neutral"""
SCHEMA_WIN = {"type": "object", "additionalProperties": False,
              "required": ["activity", "structure", "social", "valence"],
              "properties": {
                  "activity": {"type": "string", "enum": ["travel", "job", "waiting", "duty", "crime_combat", "business",
                                                          "social_rp", "non_game", "other"]},
                  "structure": {"type": "string", "enum": ["V", "I", "F", "U"]},
                  "social": {"type": "string", "enum": ["together", "alone", "unknown"]},
                  "valence": {"type": "string", "enum": ["positive", "negative", "mixed", "neutral"]}}}

GAME = {"gtav": "Grand Theft Auto V", "rdr2": "Red Dead Redemption 2", "bongnudo1": "봉누도 (season 1)",
        "bongnudo2": "봉누도 2", "kongbap": "콩밥특별시"}


def main():
    from vllm import LLM, SamplingParams
    from vllm.sampling_params import StructuredOutputsParams
    llm = LLM(MODEL, tensor_parallel_size=2, max_model_len=4096, gpu_memory_utilization=0.88,
              enable_prefix_caching=True, enforce_eager=True)
    tok = llm.get_tokenizer()
    for layer in sys.argv[1:] or ["yt", "rp"]:
        win = layer == "rpwin"
        sch, guide = (SCHEMA_WIN, GUIDE_WIN) if win else (SCHEMA, GUIDE)
        sp = SamplingParams(temperature=0, max_tokens=120, structured_outputs=StructuredOutputsParams(json=sch))
        out = D / f"llm_{layer}.csv"  # CSV: the vLLM venv has no pyarrow
        u = pd.read_csv(D / f"units_{layer}.csv")
        if win:
            u = u[u.speech_ok].rename(columns={"server": "group"})
        if out.exists():
            done = pd.read_csv(out)
            u = u[~u.unit_id.isin(done.unit_id)]
        else:
            done = pd.DataFrame()
        prompts = [tok.apply_chat_template(
            [{"role": "system", "content": guide},
             {"role": "user", "content": (f"Server: {GAME[g]}. Transcript of one minute:\n" if win else
                                          CTX[layer].format(game=GAME[g]) + "\nComment:\n") + t + "\n\nReturn the JSON."}],
            tokenize=False, add_generation_prompt=True, enable_thinking=False)
            for g, t in zip(u.group, u.text)]
        rows = []
        for s in range(0, len(prompts), 4000):  # checkpoint every 4,000 units
            res = llm.generate(prompts[s:s + 4000], sp)
            for uid, r in zip(u.unit_id.iloc[s:s + 4000], res):
                txt = r.outputs[0].text
                try:
                    j = json.loads(txt)
                except json.JSONDecodeError:
                    j = {}
                rows.append({"unit_id": uid, **{k: j.get(k, "parse_error") for k in sch["properties"]}, "raw": txt})
            pd.concat([done, pd.DataFrame(rows)]).to_csv(out, index=False)
            print(layer, s + len(res), "/", len(prompts), flush=True)


if __name__ == "__main__":
    main()
