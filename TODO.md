# TODO

## RP servers: 봉누도 · 봉누도 2 · 콩밥특별시 (request from 하혜린, 2026-12-06, D-047)

Each server is described on its own (no cross-server comparison). Lens: slow play — movement, tasks/jobs, repetitive work, role-based responsibilities.

- [x] A. Design documents: crawl namu.moe (namu.wiki mirror), bongnudo.site, wwme.kr → `data/rp/raw/docs/` (173 pages)
- [x] A. Roster (wwme + namu group types) → `data/rp/processed/roster.csv`
- [x] A. Design analysis per server → `research/rp_servers/design_analysis.md`
- [x] B. YouTube: 36 searches, 1,040 videos, 106,638 comments
- [x] B. Flag comments with lexicon v0.2 → `outputs/rp/yt_*`
- [ ] B. Hand-check lexicon: `data/rp/coded/yt_check_sample.csv` (50 per code × server)
- [x] C. Chzzk VOD inventory (4,138 GTA replays in window) → sample 59 VODs / 557 h (role × phase)
- [x] C. Replay chat for all 59 VODs; first-pass flags → `outputs/rp/chat_*`
- [x] C. ASR of 59 VODs (done 2026-12-07 20:09; one 401 replay replaced)
- [x] C. First-pass lexicon flags on 60 s windows → `outputs/rp/asr_*`
- [ ] C. Flag transcripts (`08 asr`), align chat reactions to transcript windows by role, write C section of FINDINGS_rp.md
- [ ] C. Chzzk VODs: sample by role × day, ASR (faster-whisper), code segments
- [ ] Write-up: `research/rp_servers/FINDINGS_rp.md`

## Voluntary vs involuntary + context (professor feedback, 2026-12-07) — plan in `research/voluntariness_context.md`

- [x] Coding guide v0.1 (`research/coding_guide_vif.md`); human sample of 302 drawn (`data/coded/vif_human_sample.csv`)
- [ ] 302 items double-coded by two team members, κ + human–LLM agreement (key: `data/coded/vif_human_sample_llm_*.csv`)
- [x] LLM-assisted coding (Qwen3-32B-AWQ): 38,165 YT + 4,684 RP units
- [x] Emotion: GoEmotions (EN) / KOTE (KO)
- [ ] 100-item hand check of emotion labels
- [x] GEE tests H1–H3 → `outputs/vif/RESULTS_vif.md` (provisional)
- [x] RP early vs late, same activity, per server → `outputs/vif/rp_phase_*` (exploratory; 12–14 VODs/server)
- [ ] RP within-VOD: voluntary vs imposed windows × chat emotion (windows now coded: data/vif/llm_rpwin.csv)

## Pilot robustness (no human coding; 2026-12-16) → `outputs/vif/ROBUSTNESS.md`
- [x] ① design-table structure (activity extraction + mapping)
- [x] ② second LLM coder κ (EXAONE-3.5-7.8B)
- [x] ③ emotion threshold sensitivity
- [ ] Reflect in the Overleaf paper. **Do not touch the Overleaf-linked repo until the researcher says so (teammate editing).**

## Topic 6 (GTA V vs RDR2) — carried over from FINDINGS.md §5

- [ ] Lexicon precision check (200 flagged comments)
- [ ] Read 243-comment qualitative sample
- [ ] Split GTA V story vs Online
- [ ] Creator transcript analysis
- [ ] Slides for 8 Dec progress check
