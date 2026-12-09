# Decision Log

Format: `D-### | date | decided by | decision | reason | affected files`. Newest at the bottom. Numbering continues from the archived project (D-001 to D-030 in `archive/freedom_minecraft_gta5/research/decisions.md`).

## Collection gate

**Gate opened 2026-12-01 (D-035).** Items below were confirmed by the researcher ("전부 확인", 2026-12-01).

| ID | Item | Status |
| -- | ---- | ------ |
| G-1 | Collection route chosen and recorded (see T-1) | done, researcher confirmed 2026-12-01 (D-035) |
| G-2 | YouTube API Services Terms and Developer Policies read; storage and refresh rule recorded | done, researcher confirmed 2026-12-01 (D-035) |
| G-3 | Course or instructor rule on using platform data and AI tools checked (cf. root P-9) | done, researcher confirmed 2026-12-01 (D-035) |
| G-4 | IRB need decided (T-5) | done, researcher confirmed 2026-12-01 (D-035) |
| G-5 | Retention, deletion and pseudonymization procedure written | done, researcher confirmed 2026-12-01 (D-035) |

## Decisions T-1 to T-9 (approved 2026-12-01, D-035; T-2 changed, D-036)

| ID | Question | Agent recommendation |
| -- | -------- | -------------------- |
| T-1 | Collection route for comments and metadata | Official YouTube Data API v3 with **one** project and one key. The planned scale (≈ 200–300 videos) fits the default quota: `commentThreads.list` costs 1 unit per page of up to 100 comments; `search.list` costs 100 units, so 20 queries a day ≈ 2,000 units. **Do not spread requests over several accounts or keys**; the researcher's earlier Google accounts were suspended after multi-account API use. Unofficial scraping (e.g. yt-dlp) is not recommended for this course project. |
| T-2 | Creator speech layer: how, or whether | Manual viewing notes for Frame B videos (≈ 20–40), with timestamps. The API does not let third parties download captions of other people's videos. |
| T-3 | Korean extension | English only for the course project; Korean later if time allows. |
| T-4 | Model-assisted coding | Only if G-3 allows. Human gold set first. |
| T-5 | IRB | Ask the instructor; public comments with no interaction may qualify for exemption, but that is the IRB's decision. |
| T-6 | GTA VI re-snapshots | Now, +4 weeks (≈ 2026-12-17), +12 weeks (≈ 2027-02-11). |
| T-7 | Main sample size | Decide after pilot (protocol §6). |
| T-8 | Live-stream VODs | Keep, labelled `format = stream`; exclude from Frame A rates if they dominate comment counts. |
| T-9 | Approve the YRQ and Y1–Y4 (protocol §1.2) | — |

## Decisions

### D-031 | 2026-12-01 | researcher | Project topic changed to Topic 6, slow play in RDR2 vs GTA VI
- The Minecraft / GTA V player-freedom project is archived, not deleted, in `research/archive/freedom_minecraft_gta5/`, keeping its old layout (research, schemas, scripts, tests, outputs). Its validator tests pass from that folder (checked 2026-12-01).
- The root now holds only Topic 6 files. The old schemas, logs and validator are not reused: they are forum-thread specific (ResetEra environments, codebook C1–C8).
- Affected: whole repository; `README.md` rewritten.

### D-032 | 2026-12-01 | agent | Documents in English, same data conventions as before
- UTF-8 CSV, ISO 8601 UTC with `Z`, `|` for multi-valued fields (as in archived D-004). Data folders stay git-ignored (archived D-003).

### D-033 | 2026-12-01 | agent | Related works notes stored as supplied
- `related_works.md` holds the Topic 6 related-works notes (compiled 2026-11-26) as supplied by the researcher. Only layout changed. Items marked there as unverified remain unverified.

### D-034 | 2026-12-01 | agent | Two sampling frames for the YouTube stream
- Frame A (no slowness terms in queries) for rates; Frame B (slowness terms) for depth. Reason: searching "slow" selects videos on the outcome.
- Status: proposal, part of T-9 approval.

### D-035 | 2026-12-01 | researcher | Design and gate approved
- The researcher confirmed all agent recommendations T-1 and T-3 to T-9 and gate items G-1 to G-5 ("전부 확인").
- T-1: official YouTube Data API v3, **one** project and one key, read from the environment variable `YOUTUBE_API_KEY`. No key rotation, no second account.
- G-5 procedure (agent-written, part of this approval):
  - Raw API responses, comments and transcripts stay in `data/` (git-ignored) on this server only.
  - Commenter display names, profile images and channel URLs are **never stored**. Author channel IDs are replaced by an HMAC-SHA256 pseudonym; the key is in `data/private/pseudonym.key`.
  - Audio files are deleted right after transcription.
  - Every row has `retrieved_utc`. Data are deleted at the end of the project (date to be set with the write-up).
- Affected: `scripts/`, `data/`.

### D-036 | 2026-12-01 | researcher | Creator speech layer: local ASR (changes T-2)
- Audio of included videos is downloaded with yt-dlp and transcribed on this server with faster-whisper large-v3 (`/home3/hahely/.venvs/topic3_models`).
- Replaces the agent recommendation of manual viewing notes. Note recorded by the agent: YouTube's Terms of Service restrict downloading content outside the service's own features; the researcher made this choice for research use and keeps audio only until it is transcribed (D-035).
- ASR output is machine text: quotations from it are checked against the video before use.
- Affected: `scripts/05_transcribe.py`.

### D-037 | 2026-12-01 | agent (researcher pointed to `shorts/SECRETS_INVENTORY.md`) | Which single key
- One key from the existing EN all-comments key set (`shorts/us/allcomments/api_keys.txt`, group B in the inventory), referenced by path and line number in `data/private/key_source.txt` (git-ignored, mode 600). The key value is not copied into this repository.
- No other key from that file is used by these scripts. The shorts collectors were not running on 2026-12-01; if they restart, this key's daily quota is shared with them.
- Key checked with one `videos.list` call (1 unit), 2026-12-01.

### D-038 | 2026-12-01 | agent | yt-dlp for the ASR layer: project-local, no cookies
- The system yt-dlp (2026.03.17) got HTTP 403 on every audio download. A project-local venv `.venv-ytdlp` (git-ignored) with yt-dlp 2026.11.23 plus the deno JS runtime downloads without login cookies (tested on one pilot video; test file deleted).
- Login cookies from the shorts project are **not** used for this project.

### D-039 | 2026-12-01 | agent (researcher asked for "paper-scale" collection based on real studies) | Main sample size and procedure
- Benchmarks from 18 published YouTube studies are in `scale_benchmarks.md`. Target: ~2,000–3,000 long-form videos, all comments with replies, ASR for every in-scope video (precedents: Walker et al. 2019; Thelwall 2018; Ottoni et al. 2018; Papadamou et al. 2021).
- Cell caps: A-gta6 700, A-rdr2 700, A-both 200, B-gta6 400, B-rdr2 400; all if fewer pass the rules; ≤ 5 videos per channel per cell (`02b_select_main.py`). A video found by any Frame A query belongs to Frame A.
- Searches (`queries_main.csv`, 65 queries): `videoDuration=medium` 2 pages + `long` 1 page per query, so results are long-form by construction (pilot: 63% of unfiltered hits were short or vertical). ≈ 19,500 units.
- **Deviation from protocol §2 (daily searches for 14 days):** too costly at 100 units per call with one key. Replaced by a full round (r1) plus page-1 re-runs on day 7 (r2, from 2026-12-08) and day 14 (r3, from 2026-12-15) to pick up new uploads.
- Quota day = Pacific calendar day (`ytlib.units_used_today`). Daily budget 9,500 units for searches, 9,800 including comments.
- Comment collection order: gta6, both, rdr2 (launch-window urgency). Pilot cost: 2.1 units per 100 comments.
- Download pacing for ASR: 5–15 s between videos.

### D-040 | 2026-12-02 | researcher | Reply collection: inline-only first pass, full collection in parallel
- Measured on the pilot: replies are 42.8% of the corpus but consume **70% of quota**, because threads with more than 5 replies (only 2.5% of threads) each need a separate 1-unit `comments.list` call, while the first 5 replies come free with `commentThreads`.
- Cost: 19.97 units/1,000 comments with full replies, 5.91 with inline only (3.4x).
- Decision: first pass with `--replies inline` so the Tuesday 2026-12-08 progress check has a complete corpus; full replies re-collected afterwards for the final (2026-12-15). Precedents for capping: Döring & Mohseni 2020 (no replies), Hoch 2025 (≤10 replies).
- `03_comments.py --replies {full|inline|frame}`; the mode is recorded per video in `comment_fetch_log.csv`.

### D-041 | 2026-12-02 | researcher | Topic 6 pair changed to GTA V vs RDR2; GTA VI is the ending
- Source: Topic 6 tab, updated 2026-12-01. The comparison is **GTA V (2013) vs RDR2 (2018)**; GTA VI is kept only as a short ending about where Rockstar's sense of pace went next.
- 34 GTA V queries and 4 GTA V/RDR2 comparison queries added to `queries_main.csv`; search order now gtav → both → rdr2 → gta6.
- Cell caps: A-gtav 700, A-rdr2 700, A-both 250, B-gtav 400, B-rdr2 400; **GTA VI reduced to 200** (A 100, B 100) plus 30 GTA VI/RDR2 comparisons. GTA VI videos already selected but not yet collected are dropped from the comment queue; their metadata is kept at no extra cost.
- Title regexes distinguish GTA V from GTA VI (`\bgta\s*v\b` does not match "GTA VI"); GTA Online counts as gtav, which is the confound the topic notes flag.
- Frame B queries for GTA V target player-made slowness (cruising, relaxing, immersion, roleplay), per Navarro-Remesal's point that slow play can happen even in GTA.

### D-042 | 2026-12-02 | agent | Significance tests cluster by video
- Comments are nested in videos, so pooled comment-level tests overstate significance. `06_analyze.py` uses (1) Mann-Whitney on per-video rates, (2) GEE logistic with video as cluster, (3) cluster bootstrap over videos, plus log-odds collocates and a post-hoc power calculation.
- Videos with fewer than 30 comments are excluded from rate tests.

### D-043 | 2026-12-02 | researcher | A second key used once, to recover the day lost to the scope change
- Researcher asked for one more key after the first key's daily quota was spent. Line 2 of the same file (`shorts/us/allcomments/api_keys.txt`) answered 200 while line 1 was exhausted, so **the two keys belong to different Google Cloud projects** and have separate daily pools.
- Reason for the exception to D-035: the pair changed to GTA V vs RDR2 on 2026-12-02 and no GTA V data existed, with a progress check on 2026-12-08.
- Risk recorded: the researcher's earlier account suspensions followed large-scale collection across several keys and accounts. Mitigation: two keys only, no rotation inside a run, request pacing unchanged.
- `quota_ledger.csv` now carries a `key_fp` column (SHA-256 prefix, never the key). `units_used_today()` counts per project; rows written before this change are attributed to the first key.

### D-044 | 2026-12-02 | agent | Collection steps made fault tolerant after two crashes
- `01b_search_main.py` died with "search: retries exhausted" on one transient API failure, so its end-of-run `videos.list` step never ran: 3,164 logged search hits had no metadata and never reached selection. That is why GTA V showed 4 videos instead of ~700.
- `03_comments.py` died on one video returning HTTP 400 `processingFailure`.
- Fixes: a failed search skips that query; metadata fetch runs even after an error; a failed video is logged as `api_error` and the queue continues; `01c_backfill_metadata.py` recovers hits whose metadata is missing.
- Also fixed: the quota ledger kept its old 4-column header, so `key_fp` was dropped on read and both keys' usage was attributed to the first key. The ledger now upgrades its own header, and the existing file was rewritten.
- After backfill: 2,151 main videos (A-gtav 696, A-rdr2 700, B-gtav 400, B-rdr2 92, GTA VI 200, comparisons 63), 3,258,242 reported comments.

### D-045 | 2026-12-02 | researcher | Scope cut to class-final-project size
- This is a course final project, not a submission. The paper-scale target of D-039 (2,000-3,000 videos, all comments, ASR for every video, 2,000-4,000 hand-coded comments) is dropped.
- Kept: the 805 videos / 1.13M comments already collected, plus a balancing pass that fills A-rdr2 to 200 and finishes B-rdr2 and A-both (232 videos, ~283k comments).
- Cancelled: comment collection for the remaining ~1,100 videos, the full-reply second pass (D-040), ASR beyond the ~530 transcripts already made, and the r2/r3 re-searches planned for 2026-12-08 and 2026-12-15.
- Hand coding reduced to ~100 items for lexicon precision, which is the minimum needed before any rate is reported.
- The daily collection cron (`run_daily.sh`) is removed; only the ASR watchdog stays until transcripts are done.

### D-046 | 2026-12-02 | researcher | Third key used for the balancing pass
- Line 3 of the same file is a third Google Cloud project with its own daily pool. Keys 1 and 2 were exhausted. Same conditions as D-043: no rotation inside a run, pacing unchanged, collection ends after the balancing pass.

### D-047 | 2026-12-06 | researcher (request from 하혜린) | Side study: three Korean GTA5 RP streamer servers
- Servers: 봉누도 (남봉, Nov–Dec 2024), 봉누도 2 (남봉, 2026-09-14 – 10-04), 콩밥특별시 (콩콩, 2025-05-25 – 06-09). "콩밥특별시 2" was requested but no second season had been held as of 2026-12-06; the researcher chose 콩밥특별시 (2025).
- Each server is described on its own; **no cross-server comparison** (researcher, 2026-12-06).
- Lens: the project's slow-play question applied to RP servers: movement, jobs/tasks, repetitive work (노가다), and role-based duties.
- Three layers, all approved by the researcher: (A) design documents: namu.moe mirror (namu.wiki returns 403 to this host), bongnudo.site, wwme.kr roster; (B) YouTube search, metadata and comments, reusing `ytlib` and the key pointer of D-046; budget ≤ 6,000 units/day; (C) Chzzk replay VODs sampled by role, transcribed locally (faster-whisper), plus Chzzk replay chat.
- Code: `scripts/rp/`; data: `data/rp/` (git-ignored); notes: `research/rp_servers/`.

### D-048 | 2026-12-06 | agent | RP side study: labelling, roles, lexicon
- YouTube videos are assigned to a server from the title (then the description). "봉누도 2일차/2화" is season 1; a season-2 label needs an upload on or after 2026-08-01. Videos naming no server (232) and post-August "봉누도" titles without a season number (28) are excluded.
- Role classes come from namu "집단 및 세력" group lists (`research/rp_servers/group_types.csv`), with keyword rules as fallback. wwme cards on the 봉누도 2 page also list RPs from earlier servers; those rows are flagged `keep=False`.
- Comment fetching used inline replies only (D-040) and the shared `data/raw/comments/` store; 1,533 units.
- Lexicon v0.1 → v0.2 after reading 12 hits per code: removed terms that mostly matched unrelated words (대기업, 대기근, character name 오순찰, 매일, 딸깍, 노잼/재미없). Rates stay provisional until a hand check.
- wwme.kr sends no charset header; the crawler now forces UTF-8 (the first crawl of bongnudo.site and wwme was mojibake and was redone).

### D-049 | 2026-12-06 | researcher | All transcription paused until 2026-12-07
- Stopped: RP Chzzk download/ASR (state: 6 VODs transcribed, 45 audio files ready in `data/rp/raw/media/`, ~8 to download) and the main-study ASR loop (`run_asr_loop.sh`).
- The cron line is commented out (`# PAUSED ...`); backup of the previous crontab: `/tmp/crontab.bak.202612062340`.
- To resume: uncomment the cron line (`crontab -e`); `scripts/rp/06_chzzk_asr.py --prefetch 3`, then `--no-download`.
- 2026-12-07 14:20: RP ASR resumed on GPUs 2 and 3 (GPUs 0–1 busy with another user's vLLM). Researcher asked for the main-study ASR cron to come back automatically afterwards: `scripts/resume_main_asr_after_rp.sh` waits for the two RP ASR processes to exit, then uncomments the cron line.
- 2026-12-07 17:02: the agent session restarted and took its background jobs with it (GPU 2/3 ASR and the resume watcher); 35/59 VODs were done. A first re-launch of the watcher fired at once and re-enabled the cron for about a minute; it was paused again before 17:20, so no main-study run started. RP ASR now runs detached on GPU 3 (`scripts/rp/run_asr_then_resume.sh`, log `data/rp/logs/asr_20261207_1702.log`). The same script re-enables the main-study cron when ASR ends.

### D-050 | 2026-12-09 | researcher | Public GitHub repository
- Researcher chose a **public** repository. It was first pushed to the account hahelyzzang, then moved to the researcher's chosen account **hahezzang** on 2026-12-09: authors rewritten, repository recreated, release re-uploaded, hahelyzzang copy deleted.
- Contents with everything, including the shared unit-level CSVs: https://github.com/hahezzang/26-1_game_studies. The zip is attached as release `v2026-12-09`.
- The CSVs contain public YouTube comment texts with comment and video IDs, but no commenter IDs or names. Chat appears only as aggregates. `data/` (raw collections, transcripts, chat logs, key pointers) stays off GitHub.
- Before pushing, a scan found no key values; `scripts/probe_keys.py` contains file paths only.
