# GameFAQs Feasibility Pilot (v2)

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Status | **Prepared, not started.** No GameFAQs page has been collected or logged. Waiting on P-1 and P-2. |
| Replaces | v1, archived at `archive/gamefaqs_v1/gamefaqs_pilot_v1_2026-10-19.md` |
| Related | `research_questions.md` (CRQ, dimensions A/B/C), `search_strategy.md` (keywords), `codebook_revision_proposal.md`, `decisions.md` |
| Target | 18 threads: 3 per dimension per game. A target, not a quota. |

Evidence labels used throughout:
- **[V-official]**: GameFAQs or Fandom official page, read only through search-engine excerpts. The agent's direct requests were refused (gamefaqs.gamespot.com HTTP 403, fandom.com HTTP 402), and the agent did not try to get around that.
- **[V-index]**: URLs and titles in the search-engine index of gamefaqs.gamespot.com. These show that a board or topic existed when it was indexed. They say nothing about current activity, and the index is **not a sample** of the boards.
- **[Secondary]**: GameFAQs user or moderator posts, press coverage.
- **[Prelim]**: preliminary observation (the team's, or the agent's from the index). Not a finding.
- **[Hypothesis]** / **[Assumption]**: agent inference to be tested.

---

## 1. Feasibility assessment

### 1.1 Relevant boards

GameFAQs boards are split by game **and** hardware platform. [V-index]

| Game / environment | Board (platform) | Board id | Notes |
| ------------------ | ---------------- | -------- | ----- |
| Minecraft | Minecraft (PC) | 606524 | Lists Java Edition among its names. Tabs for Java, Bedrock, General, Help, Online, Story. [V-index] |
| Minecraft | Minecraft (Switch) | 204229 | [V-index] |
| Minecraft | Minecraft: PlayStation 4 Edition | 728000 | Has 2025 topics in the index. [V-index] |
| Minecraft | Minecraft: Xbox One Edition | 718567 | [V-index] |
| Minecraft | Minecraft: Xbox 360 Edition | 632873 | Legacy console edition; older topics. [V-index] |
| Minecraft | board 995185 | 995185 | **Platform unidentified.** [V-index] |
| GTA V single-player | Grand Theft Auto V: PS3 / Xbox 360 / PS4 / Xbox One / PC | 634490 / 634491 / 805601 / 805605 / 805606 | PC board has 2025 topics (Enhanced, DLSS). [V-index] |
| GTA V single-player | Grand Theft Auto V Enhanced (PC) | 517799 | Low activity in the index. [V-index] |
| GTA Online | Grand Theft Auto Online: PS4 / PS5 / Xbox One / Xbox Series X / PC | 805602 / 322201 / 805607 / 322203 / 805608 | PS4 board has 2025 posts in the index. [V-index] |
| GTA Online | Grand Theft Auto Online (two more boards) | 733723, 733724 | Probably PS3 and Xbox 360 [Assumption]; topics from about 2013–2016. [V-index] |
| FiveM | — | — | **No board, and no FiveM topic found.** [V-index, negative result] |
| (not sampled) | GTA V on PS5 / Xbox Series X | not found | A GTA V page exists for Xbox Series X (id 292898). [V-index] |

Boards are **not** environments. GTA Online topics also appear on GTA V boards. [V-index] Edition (Minecraft) and environment (GTA V) are assigned per thread by content.

### 1.2 Search and filtering functions

| Function | Evidence | Status |
| -------- | -------- | ------ |
| Topic search within a board | Indexed board URLs carry a `search=` parameter (e.g. `?search=%25&page=116`). [V-index] Older help topics describe a "Search Topic" box. [Secondary] | Probably exists. **What it matches (titles only? full text? phrases?) is unverified.** |
| Topic-list filter / tabs | Board URLs carry `filter=`; the Minecraft (PC) board shows Java, Bedrock, General, Help, Online, Story tabs. [V-index] | Exists on at least one board. Meaning of filter values is unverified. |
| Paging | `page=` parameter. [V-index] | Exists |
| Date filter or date sort | No evidence | **Unknown.** If absent, the window is enforced at screening (I4). |
| Site-wide or advanced search | An older help topic mentions advanced search options. [Secondary] | Unverified |
| Reading without an account | The boards page says that without an account you can only read. [V-official] | Readable. Does not settle permission (§1.6). |
| Archive vs purge | A moderator says some boards purge old topics instead of archiving them. [Secondary] | Varies by board. Check per board. |

### 1.3 Can both games use the same observation period?

- **By design, yes**: Oct 2023–Oct 2026 for both games (D-011), applied at screening.
- **Feasibility unknown.** [Prelim] Index searches with revised-strategy terms (mods, vanilla, Creator, custom races, roleplay, FiveM) returned **mostly topics from about 2011–2016** for both games. Few results were from 2024–2025, though some 2025 topics exist on the Minecraft PS4, GTA V PC and GTA Online PS4 boards. Search engines favour old, well-linked pages, so **this does not show** that recent discussion is scarce. It is a risk to check first, not a conclusion.
- If the window turns out thin for one or both games, **do not widen it during the pilot.** Record the yield, then decide (P-7). Widening would also change what "contemporary" means for the main RQ.

### 1.4 Activity and format differences (so comparability is not assumed)

| Aspect | Minecraft | GTA V | Consequence |
| ------ | --------- | ----- | ----------- |
| Board split | One game, several platform boards; PC board has edition tabs | Separate GTA V and GTA Online boards for each platform | Different search paths. Record board for every search. |
| Volume | PC board had about 2,760 topic-list pages when indexed (`page=2761`) [V-index] | No comparable figure | Historical size only. **Current activity is unknown** for both. |
| Online play | Inside the same board | Separate GTA Online boards | GTA Online may be over-represented as a separate stream. Allocation P-4. |
| Modding culture | Java (PC) mods, Bedrock add-ons [Assumption] | PC single-player mods; FiveM outside GameFAQs; "mods" in Online mostly means cheating [Assumption] | "mod" means different things per game (`search_strategy.md` §5). |
| FiveM | — | Not present on GameFAQs | FiveM cells will likely be empty (P-4). |
| Discussion format | Topics are flat, numbered posts with quoting, not nested replies [Assumption, verify] | same | Context is reconstructed from post order and quotes. Relevant to the comment schema (P-8). |
| Q&A pages | GameFAQs has separate per-game Q&A pages (`/answers/`) [V-index] | same | Proposed: **exclude** Q&A, since the unit is the discussion thread (P-16). |

### 1.5 Do discussions address the revised dimensions?

[Prelim, from index titles only, mostly 2011–2016, not read in full]
- **Minecraft:** several topics on mods vs vanilla, and on whether players like mods at all. These look like B and possibly C (evaluating modification). One title uses "mods" to mean changes to the original game.
- **GTA Online:** topics on Creator custom races and restricting custom cars in them. A (designed limits) and B (player-made jobs).
- **GTA V single-player:** at least one topic on single-player role-play (C/B). An older PS3 role-play community topic.
- **FiveM:** none.

[Hypothesis] Both games had A/B-type discussions in the past. Whether this holds in 2023–2026 is what the pilot tests.

### 1.6 Access, research use, retention (from v1 §2; still current)

| Activity | Status |
| -------- | ------ |
| Reading boards manually | Technically open. The licence covers "personal, non-commercial viewing" (Fandom pp1 terms, revision 2025-08-22) [V-official, excerpt]. Whether course research fits that is **unconfirmed** (**P-1**). |
| Keeping post text | The terms bar copying or storing Content except as allowed [V-official, excerpt]. Default: **no copied text**; IDs, dates, counts and own paraphrase only (**P-2**). |
| Automated collection | **Not permitted** (scraping and automated means banned [V-official, excerpt]; site refuses automated requests). Not pursued (D-018). |
| LLM processing of post text | Unclear under the terms' AI clause (**P-9**). Manual coding only until clarified. |
| Usernames | Never recorded. |

The live Terms of Use have **not** been read in full. Step 1 of §3 covers that.

### 1.7 Overall assessment

**Feasibility is uncertain and cannot be settled without the manual check.** Main risks, in order:
1. Permission (P-1, P-2) is unresolved. It blocks everything.
2. Recent (2023–2026) relevant discussion may be thin. [Prelim, weak evidence]
3. Asymmetry: GTA has two board families, FiveM is missing, and "mod" means different things in the two games.
4. Dimension C may not be reachable by keyword.

---

## 2. Pilot sampling plan (18 threads)

| Dimension (`theme_stratum`) | Minecraft | GTA V |
| --------------------------- | --------- | ----- |
| A. possibilities_and_constraints | 3 | 3 |
| B. player_driven_practices | 3 | 3 |
| C. agency_and_coauthorship | 3 | 3 |
| **Total** | **9** | **9** |

Rules. Proposals are marked; the rest restate approved decisions.
- **Targets, not quotas.** Include only threads that meet I1–I5 with `discussion_relevance` direct or substantive. An empty cell is a result.
- **GTA V allocation per dimension (proposal, P-4):** 1 single-player + 1 GTA Online + 1 open slot. FiveM goes in the open slot only if a genuine FiveM thread turns up; FiveM will not be filled from another platform without approval.
- **Minecraft (proposal, P-6):** record edition; do not stratify by edition.
- **Screening cap (proposal):** at most 30 candidate topics opened per game × dimension cell. Stop at 3 includes or at the cap.
- **Queries per cell (proposal):** at most 6 queries per cell per board, chosen from `search_strategy.md` §4 **before** starting, plus the control term once per board (P-13).
- **Board order (fixed in advance):**
  - Minecraft: PC → Switch → PS4 Edition → Xbox One Edition.
  - GTA single-player: PC → PS4 → Xbox One.
  - GTA Online: PC → PS4 → PS5 → Xbox One → Xbox Series X.
  - Legacy boards (Xbox 360, PS3, 733723/733724) only if the window yields enough there.
- **Window:** first post 2023-10-01 to 2026-10-31.
- **Dimension:** assigned by content at screening (P-15). A thread found by an A query may be logged as C.
- **Context:** judge relevance from the topic as a whole, reading enough surrounding posts to understand any single post (protocol §2.2).

## 3. Manual pilot instructions (step by step)

The agent could not open GameFAQs. Every step below must be done by a person in a normal browser, without logging in, and **only after P-1 and P-2 are approved**. Do not use download tools, browser automation, or save-page features.

### Step 0: Approvals (before anything else)
1. Open GameFAQs → page footer → **Terms of Use**. Note the "last revised" date and check the sections on licence, copying/storing, and automated access. Write the date and anything that differs from §1.6 into `decisions.md` (gate table).
2. Send the instructor the questions for P-1, P-2 and P-9 (§5 below). Record the answers in `decisions.md`.

### Step 1: Board check (about 5 minutes per board; record in `search_log.csv` notes)
For each board in the §2 order:
1. Open `https://gamefaqs.gamespot.com/boards/<board id>`. Does it load without logging in?
2. Date of the newest topic and the oldest topic on page 1.
3. Find the search box. Search a common word (e.g. `help`). Does it search titles only, or post text too? Try a two-word phrase. Do quotes change anything?
4. Are there filter tabs or a date sort?
5. Open one topic. Does it show the first-post date, post numbers, and a post count?
6. Log one row in `search_log.csv`: `query` = the test word, `keyword_category` empty, notes = answers to 1–5.

### Step 2: Searches
For each game × dimension cell, in the fixed board order:
1. Run each pre-chosen query. Log **one row per query** in `search_log.csv`, including:
   - `search_datetime_utc` (KST − 9 h), searcher initials, `source_platform = gamefaqs`
   - `game`, `community` (board name), `community_id`, `community_platform`
   - `theme_stratum`, `query`, `keyword_category`
   - `retrieval_method = manual: GameFAQs board topic search`
   - `sort_and_time_filter` (tab, pages viewed), `results_viewed`
2. Look at results dated inside the window. Open topics whose titles may be relevant, up to the cell cap.
3. Run `freedom` once per board as `control_term` (if P-13 is approved).

### Step 3: Screening (one row per opened topic in `screening_log.csv`)
For each opened topic:
1. **Identity:** `candidate_thread_id` (the number after the board in the URL), `community_id`, `thread_date`, `last_post_date`, `post_count`.
2. **Environment and edition, by content:**
   - `environment`: Minecraft / GTA V single-player / GTA Online / FiveM / GTA V mixed / unclear.
   - `edition`: Java / Bedrock / Legacy Console / mixed / unclear (`not_applicable` for GTA).
3. **`mod_sense`:** if "mod" occurs, which sense (`search_strategy.md` §5).
4. **`relevance_signals`:** which of S1–S6 are present.
   - S1 personal experience of possibilities or limits
   - S2 evaluation of mechanics or constraints
   - S3 desired features
   - S4 modding or customization experience
   - S5 arguments about creativity or control
   - S6 disagreement about intended vs player-created play
5. **`discussion_relevance`:** direct / substantive / incidental / none.
6. **`theme_stratum`:** the dimension the discussion is mainly about (A/B/C).
7. **`decision`:**
   - `include` needs I1–I5 met, relevance direct or substantive, a specific environment, and a dimension.
   - `exclude` needs at least one of E1–E5. Typical cases: pure troubleshooting → E2; spam → E4; a showcase with no discussion → E1 or relevance `incidental`; a cross-post → E3 + `duplicate_of`.
   - `defer` if unsure.
8. **`relevance_note`:** one line in **your own words**. No copied text, no usernames.

### Step 4: After each session
1. Run `python scripts/validate_data.py`. Fix any errors it reports.
2. Write a short memo in `research/coding_memos.md`:
   - themes that the queries missed
   - topics that fit no dimension
   - surprises
   - for each game, whether comparable discussions exist

   Describe them in your own words, with topic ids only.

### Step 5: End of pilot
Report back the following, and the agent will prepare the go / adjust / stop summary (P-10):
- For each cell: included / screened / queries run.
- Board-check answers.
- FiveM: found or not.
- Java vs Bedrock counts.
- Notable `mod_sense` cases.
- Missed themes.

## 4. What the pilot is designed to answer

1. Are there enough relevant 2023–2026 threads for each game × dimension?
2. Do comparable discussions exist for both games, or does one dimension only appear for one game?
3. Which queries are productive and which are noise ("mod" senses, "can I" help topics)?
4. Can dimension C be reached?
5. Which themes do the A/B/C dimensions and C1–C8 miss? These feed `codebook_revision_proposal.md` as inductive candidates.
6. Does the pilot data support or contradict the preliminary observation that "freedom" is rarely used? This is answered only as a statement about search-term productivity.

## 5. Questions to send the instructor (P-1, P-2, P-9)

1. May we read GameFAQs boards manually, without logging in, for this course project, recording only topic ids, dates, counts and our own paraphrased notes?
2. May we keep short verbatim excerpts in our private notes, and quote short passages in the final presentation and video with attribution to the board (no usernames)?
3. May post text be given to an AI tool to suggest codes, given the site's terms on AI use? We propose not to.
4. Does this need IRB review or an exemption at KAIST?

## 6. Verified, preliminary, hypothesis: summary

| Statement | Label |
| --------- | ----- |
| Board ids and names in §1.1 | V-index |
| Board search, filter and page URL parameters exist | V-index (behaviour unverified) |
| Readable without an account; licence for personal, non-commercial viewing; scraping, copying and AI training restricted | V-official (excerpts) |
| No FiveM presence on GameFAQs | V-index, negative result |
| Players rarely say "freedom" | Prelim (team), unverified |
| Relevant index hits are mostly 2011–2016 | Prelim (agent), weak: search-index bias |
| Both games had A/B-type discussions in the past | Hypothesis |
| Topics are flat with quoting; mods = cheating in GTA Online; edition and environment mappings | Assumption |

## 7. Sources

Accessed 2026-10-19 through search-engine excerpts or index entries.
- Fandom Terms of Service (GameSpot/Metacritic/TVGuide/ComicVine/GameFAQs): https://www.fandom.com/terms-of-service-pp1
- GameFAQs boards index: https://gamefaqs.gamespot.com/boards; Help: https://gamefaqs.gamespot.com/help; Board rules: https://gamefaqs.gamespot.com/features/board_rules
- Message Board Help topics (search, archives, scraping): https://gamefaqs.gamespot.com/boards/2-message-board-help/76841776, https://gamefaqs.gamespot.com/boards/2-message-board-help/76792094, https://gamefaqs.gamespot.com/boards/2-message-board-help/77781979, and the search-parameter URL https://gamefaqs.gamespot.com/boards/2-message-board-help?search=%25&page=116
- Boards: /boards/606524-minecraft, /boards/204229-minecraft, /boards/728000-minecraft-playstation-4-edition, /boards/718567-minecraft-xbox-one-edition, /boards/632873-minecraft-xbox-360-edition, /boards/634490-, /634491-, /805601-, /805605-, /805606-grand-theft-auto-v, /boards/517799-grand-theft-auto-v-enhanced, /boards/805602-, /322201-, /805607-, /322203-, /805608-, /733723-, /733724-grand-theft-auto-online (all under https://gamefaqs.gamespot.com)
- Index topic lists used for §1.5 (titles only): searches "Minecraft board GameFAQs mods datapacks WorldEdit vanilla modded", "Grand Theft Auto V board GameFAQs FiveM roleplay servers mods map editor", "Grand Theft Auto Online board GameFAQs Creator custom races free roam restrictions" (run 2026-10-19)
