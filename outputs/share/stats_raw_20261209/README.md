# Statistical raw data — Game Studies Topic 6 (shared bundle)

Built by `scripts/make_share_bundle.py`. Everything here is **provisional**: lexicons and LLM codes are not yet
validated by human coding (see `docs/voluntariness_context.md`, `docs/coding_guide_vif.md`).
No commenter or chat-user IDs are included. Comment texts are public YouTube text; quote them with video ID only.
CSV files are UTF-8 with BOM, so they open in Excel with Korean intact.

## 1_voluntariness — voluntary / instrumental / forced slowness × emotion (professor feedback)
`unit_level/units_coded_yt.csv` (38,165 GTA V/RDR2 comments) and `units_coded_rp.csv` (4,684 Korean RP comments):

| column | meaning |
|---|---|
| unit_id, video_id | YouTube comment ID and video ID (cluster for statistics) |
| game_or_server | gtav / rdr2 / bongnudo1 / bongnudo2 / kongbap |
| frame | yt only: A = baseline search, B = slowness-targeted search |
| likes, text | like count, comment text |
| about_slow | LLM: is the comment about slowness of play (yes/no). **Analyses use yes only** |
| object | LLM: what is slow (travel, animation, chores, story, grind, waiting, duty, other) |
| structure | LLM: design-level status V voluntary / I instrumental / F forced / U unclear |
| stance | LLM: speaker's own framing V / I / F / none |
| social | LLM: together / alone / unknown |
| valence | LLM: positive / negative / mixed / neutral (**not used as evidence**: same model as structure/stance) |
| NEG, POS, BORED, TIRED | 0/1 from emotion classifiers (threshold 0.3), definitions in `results/RESULTS_vif.md` |
| other columns | raw classifier probabilities: GoEmotions 28 labels (yt) or KOTE 44 labels (rp); `bored_lex` (yt); `rp_codes` (rp lexicon hits) |

`unit_level/rp_windows_coded.csv` — 32,939 one-minute windows of the 59 RP VODs: server, role, phase (early/mid/late), server_day, streamer, minute, transcript text, LLM activity/structure/social/valence, speech KOTE flags (speech_NEG…), viewer chat emotion shares (chat_*_share) and chat count per minute (n_chat). Used for the early-vs-late comparison (`results/rp_phase_*`).

`results/` — GEE models (`gee_*`), emotion by code (`emo_by_vif_*`), structure × stance, travel-only, H3 social,
LLM vs classifier comparison (`compare_emo_llm_*`), summary `RESULTS_vif.md`.
`human_coding/vif_human_sample.csv` — 302 items for two coders (blank columns). `vif_human_sample_llm_*.csv` = LLM answers (do not open before coding).

## 2_rp_servers — 봉누도, 봉누도 2, 콩밥특별시
- `unit_level/roster.csv`: streamer → RP name → group → role class (`keep=False` = RP from another server)
- `chzzk_vods.csv`: Chzzk replays of rostered channels in server windows
- `chzzk_sample.csv`: the 59 VODs transcribed
- `yt_videos.csv`: RP YouTube videos with server label
- `results/`: lexicon code rates for YouTube comments (`yt_*`), replay chat (`chat_*`) and streamer speech (`asr_*`, 60 s windows), by role; VOD inventory by role

## 3_main_gtav_rdr2 — main YouTube study tables
Per-video rates, collocates, qualitative code tables and quoted examples behind `docs/FINDINGS.md`.

## docs
Findings briefs, plans, coding guide, codebook and lexicons.

Raw comment dumps, transcripts and chat logs are kept on the server (`data/`, git-ignored) and are not in this bundle because of size and privacy. Ask if you need them.
