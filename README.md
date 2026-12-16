# Slow Play in GTA V and RDR2 (+ Korean GTA5 RP servers)

Game Studies final project (2026-1), Topic 6. How is slowness designed and experienced in *Grand Theft Auto V* (2013) and *Red Dead Redemption 2* (2018), with *GTA VI* as an ending (D-041)? Evidence: YouTube videos, comments and creator speech. Side studies: three Korean GTA5 role-play streamer servers (D-047) and the professor's feedback on context and voluntariness.

한국어 요약: **[README.ko.md](README.ko.md)**

**Everything here is a first pass.** Lexicons and LLM codes are not yet validated by human coding. Read the caveats in each findings file before citing a number.

## Where to start

| What | File |
|---|---|
| Main study: GTA V vs RDR2 slowness on YouTube | [FINDINGS.md](FINDINGS.md) |
| Voluntary / instrumental / forced slowness and emotion (professor feedback) | [outputs/vif/RESULTS_vif.md](outputs/vif/RESULTS_vif.md), plan: [research/voluntariness_context.md](research/voluntariness_context.md), coding guide: [research/coding_guide_vif.md](research/coding_guide_vif.md) |
| Theory tests: context → structure → stance → emotion (appraisal, SDT, reactance, reappraisal; mediation, LCA) | [outputs/vif/THEORY_TESTS.md](outputs/vif/THEORY_TESTS.md), framework: [research/theory_framework.md](research/theory_framework.md) |
| Follow-ups after the paper draft review (upload-waiting fix, together vs alone, hindsight, person vs system waiting) | [outputs/vif/FOLLOWUPS.md](outputs/vif/FOLLOWUPS.md) |
| Pilot robustness without human coding (design-table structure, second LLM coder, thresholds) | [outputs/vif/ROBUSTNESS.md](outputs/vif/ROBUSTNESS.md) |
| RP servers 봉누도 · 봉누도 2 · 콩밥특별시 | [research/rp_servers/FINDINGS_rp.md](research/rp_servers/FINDINGS_rp.md), [design_analysis.md](research/rp_servers/design_analysis.md) |
| Statistical raw data for the team (unit-level CSVs + all result tables) | [outputs/share/stats_raw_20261210/](outputs/share/stats_raw_20261210/) (README inside); zip under Releases |
| Every methodological decision | [research/decisions.md](research/decisions.md) |
| Open tasks | [TODO.md](TODO.md) |

## Data and privacy
- Raw collections (all comments, transcripts, chat logs, keys) stay in `data/` on the research server and are **not** in this repository.
- The shared unit-level CSVs contain public YouTube comment texts with comment and video IDs, but **no commenter IDs or names**.
- Chat users appear only as aggregate shares.
- Quote comments in reports without usernames (working rule 5).

## Layout

```text
FINDINGS.md, README.md, README.ko.md, TODO.md
research/            protocol, lexicons, codebooks, decisions, related works, rp_servers/, voluntariness plan
scripts/             01–07 main YouTube pipeline · rp/ RP-server pipeline · vif/ voluntariness × emotion pipeline
outputs/tables/      main study tables
outputs/rp/          RP lexicon rates (comments, chat, speech) by role
outputs/vif/         voluntariness results, early-vs-late RP comparison
outputs/share/       bundle of unit-level data + tables for the team
data/                git-ignored
```

## Running the pilot

Use the `topic3_models` venv (requests, pandas, pyarrow, faster-whisper). One API key only (D-035).

```bash
cd /home3/hahely/26-1_game_studies
export YOUTUBE_API_KEY=...            # the single project key
PY=/home3/hahely/.venvs/topic3_models/bin/python
$PY scripts/01_search.py             # 33 searches (~3,300 units) + metadata -> research/search_log.csv
$PY scripts/02_select_pilot.py       # rules I1–I5/E1–E3 -> data/processed/pilot_videos.csv (human_check column)
$PY scripts/03_comments.py           # all comments + replies, resumable, stops at the daily budget
$PY scripts/04_flag.py               # lexicon flags, windows, rates table, 2 x 200 check samples
$PY scripts/05_transcribe.py         # yt-dlp audio -> faster-whisper large-v3 -> audio deleted
```

Main sample (D-039): `scripts/run_daily.sh` once per quota day (after 17:00 KST) and `scripts/run_asr_loop.sh` once in the background.

GTA VI re-snapshots (T-6): `03_comments.py --refresh` at about 2026-12-17 and 2027-02-11.

## Working rules

1. **Collection gate.** No collection, including the pilot, until every gate item in `research/decisions.md` is done.
2. **Log as you go.** Every search (query, UTC time, frame, result count) is logged before results are screened.
3. **Human coding is ground truth.** Model output stays a suggestion until a human reviews it.
4. **No invented content.** Examples and quotations cite real video or comment IDs.
5. **Privacy.** No commenter usernames or channel IDs in shared files. Paraphrase quotations that could be searched back to a person.
6. **Counts are not population estimates.** YouTube commenters are not the player population. Report denominators.

## Side study: Korean GTA5 RP servers (D-047)

봉누도, 봉누도 2 and 콩밥특별시, each described on its own through movement, jobs, repetitive work and role duties.
Notes: `research/rp_servers/` (start with `FINDINGS_rp.md`). Data: `data/rp/` (git-ignored).

```bash
PY=/home3/hahely/.venvs/topic3_models/bin/python
$PY scripts/rp/01_crawl_docs.py        # namu.moe, bongnudo.site, wwme.kr -> data/rp/raw/docs/
$PY scripts/rp/02_roster.py            # roster.csv (role classes from research/rp_servers/group_types.csv)
$PY scripts/rp/03_yt_search.py         # YouTube search + metadata (uses ytlib key pointer)
$PY scripts/03_comments.py --videos data/rp/processed/yt_comment_queue.csv --replies inline
$PY scripts/rp/04_chzzk_inventory.py   # Chzzk replays of rostered channels inside server windows
$PY scripts/rp/05_chzzk_sample.py      # role x phase sample
$PY scripts/rp/07_chzzk_chat.py        # replay chat
$PY scripts/rp/06_chzzk_asr.py         # audio + faster-whisper (waits for a free GPU)
$PY scripts/rp/08_flag_rp.py yt|chat|asr
```
