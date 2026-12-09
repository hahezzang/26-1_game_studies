# Decision Log

Every methodological or repository decision, newest at the bottom. Protocol changes also bump the version in `protocol.md`.

Format: `D-### | date | decided by | decision | reason | affected files`.

## Collection gate status (ResetEra, current)

| Item (protocol §6, applied to ResetEra) | Status | Evidence / date |
| --------------------------------------- | ------ | --------------- |
| Site terms checked | **done by agent, 2026-10-19**: Terms and rules (rev. 2021-10-19) read in full; robots.txt read. Researcher to confirm in a browser. | `community_sources.md`, `resetera_pilot.md` §1 |
| Manual research reading permitted | Terms exempt "standard ... Internet browser usage" from the automation ban. Reading in a browser is consistent with the terms. Instructor confirmation still advised. | P-1 |
| Excerpt retention | **not decided.** Content is copyrighted; only fair use or written authorization. Default: paraphrase plus thread IDs. | P-2 |
| Automated collection | **not permitted** (terms §22). Not pursued. | D-029 |
| LLM processing of posts | **not permitted** until clarified | P-9 |
| Retention and deletion procedure | **not done** | P-2 |
| Authorized collection method recorded | Candidate: manual browser reading with paraphrased notes. Pending P-1 and P-2. | P-1 |

The GameFAQs gate (below) is superseded by D-025.

## Superseded: Collection gate status (GameFAQs)

| Item (protocol §6, applied to GameFAQs) | Status | Evidence / date |
| --------------------------------------- | ------ | --------------- |
| Site terms checked | **partly done** (agent, 2026-10-19). Fandom pp1 terms (revision 2025-08-22) read only as search excerpts; live version not confirmed. | `gamefaqs_pilot.md` §2 |
| Manual research observation permitted | **not done** | P-1 |
| Excerpt retention permitted | **not done**. Default: no copied post text. | P-2 |
| Automated collection | **not permitted** (terms ban scraping and automated means). Not pursued. | `gamefaqs_pilot.md` §2.2 |
| Institutional guidance (instructor, KAIST IRB) | **not done** | P-1, P-2, P-9 |
| Retention and deletion procedure set | **not done** | P-2 |
| Authorized collection method recorded | **not done**. Candidate: manual reading with paraphrased notes. | P-1 |

**No collection, including the manual pilot, until P-1 and P-2 are decided.** `data/` stays empty either way. The pilot writes only to `search_log.csv` and `screening_log.csv`, which hold no post text.

The Reddit gate table (2026-10-19) is superseded. See `archive/reddit/collection_feasibility.md`.

## Decisions

### D-001 | 2026-10-19 | repository setup (agent) | Repository root is `/home3/hahely/26-1_game_studies`
- Reason: researcher asked for a `26-1 game studies` folder in the home directory; spaces were replaced with underscores to keep paths safe in shell commands and scripts. Protocol §7 calls the root `minecraft-gta-freedom/`; the layout below the root follows §7.
- Affected: whole repository.

### D-002 | 2026-10-19 | repository setup (agent) | Added folders not listed in protocol §7
- `schemas/`: dataset schemas (JSON) and header-only CSV templates; Prompt A asks for dataset schemas.
- `tests/`: validator tests; synthetic test data lives only under `tests/fixtures/synthetic/` (Prompt A).
- `data/private/`: for any pseudonym mapping, only if genuinely necessary (protocol §6). Git-ignored.
- Affected: `schemas/`, `tests/`, `data/private/`.

### D-003 | 2026-10-19 | repository setup (agent) | All data folders are git-ignored, not only `data/raw/`
- Reason: protocol §6 forbids distributing raw comment corpora without permission, and `processed/` and `coded/` can contain comment bodies. This is the cautious default; the researcher can narrow it once storage and sharing permissions are known.
- Affected: `.gitignore`.

### D-004 | 2026-10-19 | repository setup (agent) | Data formats
- Tables are UTF-8 CSV. Datetimes are ISO 8601 UTC with a trailing `Z` (e.g. `2025-01-31T14:05:00Z`). Multi-valued fields use `|`.
- Code tokens use dot notation (`C3.technical`, `C6.positive`); inductive codes use `IND.<slug>`.
- Inclusion/exclusion criteria from protocol §3.2 are numbered I1–I5 / E1–E5 in the order the protocol lists them (`schemas/screening_log.schema.json`).
- Affected: `schemas/*`, `research/codebook.*`, `scripts/validate_data.py`.

### D-005 | 2026-10-19 | repository setup (agent); **approved by researcher 2026-10-19** | C6, C7, C8 take one value per comment
- Reason: their value sets already include combined values (Mixed/ambivalent, Both, Multiple), which suggests single-choice coding. The protocol does not state this explicitly.
- To change: set `single_value` to `false` in `codebook.json`.
- Status: approved (see D-012).

### D-006 | 2026-10-19 | repository setup (agent) | Optional fields added beyond protocol §7 required metadata
- threads: `sample_phase` (pilot/main), `temporal_component` (contemporary/historical, protocol §2.4 A/B).
- comments: `availability` (available/deleted/removed/inaccessible, protocol §3.3 step 8).
- All optional; the protocol's required fields are unchanged.

### D-007 | 2026-10-19 | repository setup (agent); **provisionally approved by researcher 2026-10-19** | Screening rule for `include`
- The validator requires all of I1–I5 for `decision=include`, no exclusion reasons, a theme stratum, and a specific environment (not `unclear`). `defer` is allowed for undecided candidates.
- Status: provisionally approved, pending review of the I1–I5 wording in `schemas/screening_log.schema.json` against protocol §3.2 (H-6). I4 and I5 depend on the collection route (H-1).

### D-008 | 2026-10-19 | researcher | Games and environments
- Minecraft vs the GTA V ecosystem: GTA V single-player, GTA Online and FiveM, each labeled separately (protocol §2.1).
- Matches the existing `environment` enum; no schema change.

### D-009 | 2026-10-19 | researcher | Main focus
- Player freedom and player co-authorship. Modding is studied as one practice within these, not as the main focus.
- Affected: analysis emphasis on C1, C2, C5 (with C3, C4, C6, C7 as supporting codes); `research_questions.md`.

### D-010 | 2026-10-19 | researcher | Pilot sample size
- 10 threads per game, 20 in total (protocol §2.3).
- Still open: split across GTA V environments and theme strata (H-4).

### D-011 | 2026-10-19 | researcher | Contemporary sampling window
- October 2023 to October 2026 (protocol §2.4 A). Already used by the validator's window warning; no code change.

### D-012 | 2026-10-19 | researcher | D-005 approved; D-007 provisionally approved
- See the status lines under D-005 and D-007.

### D-013 | 2026-10-19 | Phase 2 feasibility (agent) — **for researcher review** | Collection routes
- Based on `archive/reddit/collection_feasibility.md` §1: Reddit's help center names **Reddit for Researchers (RFR)** as the only authorized research route, and calls the use of developer tools or APIs for academic research a policy violation.
- Therefore, for this project:
  - **Excluded:** Data API / PRAW for research; scraping (HTML, `.json`, headless browsers); third-party dumps and archives; alternative front-ends and mirrors; commercial resellers; RSS for research use.
  - **Not applicable:** Pushshift (moderators only).
  - **Requires approval:** RFR (sponsor, institutional email, proposal, IRB letter).
  - **Unresolved:** manual, non-automated reading with notes (H-1).
- No collection code is written until a route is approved. `scripts/preprocess.py` and `scripts/sample.py` remain placeholders.

### D-014 | 2026-10-19 | Phase 2 feasibility (agent) | Draft search strategy recorded, not executed
- Draft queries by stratum are in `archive/reddit/collection_feasibility.md` §4. They are untested. Nothing has been entered in `search_log.csv`.

## Superseded: Reddit approvals (archived 2026-10-19, D-015)

Details in `archive/reddit/collection_feasibility.md` §5. Closed by the platform change unless Reddit is reopened.

| ID | Decision | Owner | Status |
| -- | -------- | ----- | ------ |
| H-1 | Collection route: RFR application, instructor/IRB ruling on manual observation, both, or change of scope | Researcher, instructor, KAIST IRB | superseded |
| H-2 | IRB review or exemption letter | Researcher, KAIST IRB | superseded |
| H-3 | Confirm community names (r/GrandTheftAutoV vs r/GTAV), read rules of all five, decide on r/GTARP / r/FiveMRP, read User Agreement and Data API Terms in a browser | Researcher | superseded |
| H-4 | Pilot split across GTA V environments and theme strata; results screened per query | Researcher | superseded |
| H-5 | Retention, deletion, storage of `body` | Researcher | superseded |
| H-6 | Review I1–I5 wording (finalizes D-007) | Researcher | **still open**, carried over to GameFAQs (not Reddit-specific) |
| H-7 | Timeline fallback if RFR approval is slow (protocol §11) | Researcher, team | superseded |

### D-015 | 2026-10-19 | researcher | Platform changed from Reddit to GameFAQs (protocol amendment)
- Reason: compare both games on the same platform without depending on Reddit for Researchers approval.
- RQs, theoretical framework and codebook v0.1 are unchanged. The protocol text stays verbatim; this entry is the amendment. Protocol references to Reddit and subreddits now read as GameFAQs and boards.
- Reddit materials are archived, not deleted: `research/archive/reddit/`.

### D-016 | 2026-10-19 | researcher | GameFAQs pilot target
- 3 relevant threads per theme per game: 3 × 3 × 2 = 18, subject to feasibility. Replaces the 10-per-game pilot of D-010 for GameFAQs.
- Update 2026-10-19 (D-020): the total of 18 and 3 per cell are unchanged; the three themes are now the analytical dimensions A/B/C.

### D-017 | 2026-10-19 | agent (per researcher request) | Search and screening schemas v0.2 (platform-neutral)
- search_log: `subreddit` → `community`; added `source_platform`, `community_id`, `community_platform`, `theme_stratum` (required); `theme` now optional.
- screening_log: `subreddit` → `community`; `thread_created_utc` → `thread_date` (YYYY-MM-DD, required); added `source_platform`, `edition`, `community_id`, `last_post_date`, `post_count`, `discussion_relevance` (required), `relevance_note`; `environment` gains `GTA V mixed`.
- Validator: date type; screening platform must match its search; `include` requires relevance direct/substantive; warning for included threads outside the window.
- v0.1 schemas archived in `research/archive/reddit/schemas_v0.1/`. `threads` and `comments` schemas not changed yet (P-8).

### D-018 | 2026-10-19 | agent | Automated GameFAQs collection excluded
- The terms (excerpt) ban scraping and automated collection; the site refuses automated requests. No collection code will be written unless written consent from the site is obtained.

### D-019 | 2026-10-19 | researcher | Provisional community analysis RQ (CRQ) added
- CRQ: "How do Minecraft and GTA V players discuss the possibilities and limitations of their game worlds, and how do they extend these possibilities through player-driven practices?"
- The main RQ, RQ1–RQ3 and the historical component are unchanged. The CRQ is provisional (P-11).
- Reason: a preliminary, **unverified** team observation that players rarely use the word "freedom".
- Affected: `research_questions.md`.

### D-020 | 2026-10-19 | researcher | Analytical dimensions replace the pilot themes
- A. Designed possibilities and constraints; B. Player-driven practices; C. Perceived agency and co-authorship. Not a causal sequence.
- Strata values: `possibilities_and_constraints`, `player_driven_practices`, `agency_and_coauthorship` (were `freedom_and_constraints`, `creative_agency`, `player_defined_play`).
- Pilot stays 3 per dimension per game = 18 (D-016).

### D-021 | 2026-10-19 | researcher | Revised search strategy
- "freedom" is not a primary search keyword. Player-oriented keyword categories and game-specific vocabulary are used instead (`search_strategy.md`). All terms are candidates and must be tested.
- "mod" must be disambiguated (modification / moderation / cheating / vehicle customization). The last two senses are agent proposals.
- GameFAQs is the primary candidate platform. No other platform enters the main sample without a documented, approved design change.

### D-022 | 2026-10-19 | agent (per D-020, D-021) | Schema changes (necessary for the renamed strata)
- `search_log` v0.3: `theme_stratum` values renamed; added `keyword_category` (optional). `theme` kept as an optional legacy field.
- `screening_log` v0.3: `theme_stratum` values renamed; added `relevance_signals` (S1–S6, the brief's sampling criteria) and `mod_sense`. Warnings when an include has no signals, or has `mod_sense` moderation or cheating.
- `threads` v0.2: `theme_stratum` values renamed only.
- Header-only logs and templates regenerated (they held no data). Synthetic fixtures and tests updated (41 tests).
- Earlier schemas archived in `research/archive/gamefaqs_v1/`.

### D-023 | 2026-10-19 | agent | Pilot plan v2 and codebook revision proposal
- `gamefaqs_pilot.md` v2: feasibility assessment, 18-thread plan, manual instructions.
- `codebook_revision_proposal.md`: proposals R1–R7. **Codebook v0.1 itself is unchanged.**

### D-024 | 2026-10-19 | agent | Archived GameFAQs pilot v1
- `research/archive/gamefaqs_v1/` holds pilot plan v1 and schemas v0.2 / threads v0.1. Nothing deleted.

### D-025 | 2026-10-19 | researcher | Community source: ResetEra primary, NeoGAF backup (protocol amendment)
- Reason: one platform for both games, which reduces differences caused by platform-specific discussion cultures.
- ResetEra is a general gaming forum. That is a scope condition, not a neutral container (P-19).
- GameFAQs pilot v2 and search strategy v0.2 archived in `research/archive/gamefaqs_v2/`. Nothing deleted.
- RQ, CRQ and dimensions A/B/C unchanged.

### D-026 | 2026-10-19 | researcher | ResetEra keyword matrix; "freedom" as supplementary control search
- Matrix in `search_strategy.md` §2. Relevance is judged from discussion content, never from keyword matches.
- Resolves P-13 (control term): yes, as a supplementary control search.

### D-027 | 2026-10-19 | agent (necessary for the brief) | Schema v0.4 (search_log, screening_log), backward compatible
- `source_platform` adds `resetera` and `neogaf`.
- search_log: `discovery_route`.
- screening_log: `dimensions` (multi-valued, new type `enum_list`), `reply_context`, `date_verification`, `thread_type`, `bias_note`.
- Validator rules:
  - `theme_stratum` must be one of `dimensions`.
  - An include needs `date_verification = verified_on_page`.
  - Warning if an include has `reply_context = op_only`.
- All new fields are optional. A test confirms that v0.3 rows still validate. 46 tests pass.
- v0.3 schemas archived in `research/archive/gamefaqs_v2/`.

### D-028 | 2026-10-19 | researcher | Codebook: preserve C1–C8; defer R1–R7 until pilot evidence
- Preliminary mapping added as `codebook_revision_proposal.md` §7. No implementation.

### D-029 | 2026-10-19 | agent | Access conduct for ResetEra
- The agent read only the terms page and robots.txt. Thread leads come from the search-engine index, which the terms exempt.
- No thread page was opened by the agent, so no member posts went through an automated LLM tool.
- Leads are in `resetera_candidates.csv`, marked `unverified_lead`. They are not screening decisions.

### D-030 | 2026-10-19 | agent — **for researcher decision** | Recommendation: Revise
- See `resetera_pilot.md` §8. Viable, but with lead asymmetry (GTA about 2× Minecraft; few Minecraft player-initiated threads), news-driven bias, cross-game threads, and a blurring FiveM / GTA Online line.

## Pending approvals (ResetEra pilot; P-1 to P-17 carried over from the GameFAQs pilot)

Details in `resetera_pilot.md`. Earlier GameFAQs context: `archive/gamefaqs_v2/`.

| ID | Decision | Agent's proposal | Owner | Status |
| -- | -------- | ---------------- | ----- | ------ |
| P-1 | Is manual, non-automated reading for this course project acceptable under "personal, non-commercial viewing"? | Ask the instructor, and KAIST IRB if they require it | Researcher, instructor | open |
| P-2 | Excerpt retention: may post text be copied into notes or data? Retention and deletion rule. | No copied text; IDs, dates and own paraphrased notes only; quote in final outputs only if the instructor confirms | Researcher, instructor | open |
| P-3 | `discussion_relevance` definitions; include only direct/substantive | As defined in `screening_log.schema.json` | Researcher | open (validator already enforces it) |
| P-4 | GTA V allocation per dimension; FiveM likely has no GameFAQs presence (conflicts with D-008) | 1 single-player + 1 Online + 1 open slot per dimension; report the FiveM shortfall instead of forcing it | Researcher | open |
| P-5 | May `GTA V mixed` topics be included? | Allow, labeled separately | Researcher | open (validator currently allows) |
| P-6 | Minecraft edition: record only, or stratify? | Record only in the pilot | Researcher | open |
| P-7 | If the Oct 2023–Oct 2026 window is too thin, widen it? | Do not widen during the pilot; decide after seeing the shortfall | Researcher | open |
| P-8 | Revise `threads`/`comments` schemas for GameFAQs (flat topics, no reply nesting, quoted posts, displayed time zone, `subreddit` field) | Do this after P-1 and P-2, before any post-level data is stored | Researcher, agent | open |
| P-9 | May post text be sent to an LLM for code suggestions (protocol §5.2), given the terms' AI clause? | Not until clarified; manual coding only | Researcher, instructor | open |
| P-10 | Go / adjust / stop after the pilot | Based on cell counts and board checks (`gamefaqs_pilot.md` §3 step 5, §4) | Researcher, team | open |
| P-11 | Approve the CRQ and its relation to RQ1–RQ3 (it operationalizes them for the discourse stream; it does not replace them) | As written in `research_questions.md` | Researcher, team | open |
| P-12 | Approve the agent-proposed extra search terms (add-ons, marketplace, Rockstar Editor, Director Mode, mod menu, ...) | Use only to test; drop any that yield nothing | Researcher | open |
| P-13 | Run "freedom" as a control term | Yes, reported as search-term productivity only | Researcher | **decided** (D-026: supplementary control search) |
| P-14 | Codebook proposals R1–R7: (a) C9 now or as an inductive code after the pilot; (b) C10 single-value; (c) widen C6 definition | See `codebook_revision_proposal.md` | Researcher | open |
| P-15 | Assign each thread's dimension by content at screening, not by the query that found it | Yes | Researcher | **decided** (2026-10-19 brief: assign by content; several dimensions allowed) |
| P-16 | Exclude GameFAQs Q&A pages from the sample | — | Researcher | not applicable (GameFAQs archived) |
| P-17 | Pilot caps: 30 opened threads per cell; at most 6 queries per cell; games worked alternately | As in `resetera_pilot.md` §2.2 | Researcher | open |
| P-18 | Confirm the ResetEra terms in a browser (revision date, §§10–13, 22) | Agent read rev. 2021-10-19 | Researcher | open |
| P-19 | Scope statement: the sample is general-forum discourse about the games, not their own communities | Adopt | Researcher, team | open |
| P-20 | Cross-game general threads: include, analysing only the exchanges about Minecraft or GTA V, or exclude | Include with that restriction; mark `thread_type = cross_game` | Researcher | open |
| P-21 | FiveM vs GTA Online labeling after Rockstar's ownership of Cfx.re (e.g. nopixel V "GTA Online RP Mode") | FiveM unless about Rockstar's own Online modes; flag ambiguity | Researcher | open |
| P-22 | Primary discovery route for both games (site search, external search engine, browsing) | Choose after checking guest access to site search; use the same route for both games | Researcher | open |
| P-23 | Thread-type balance: at most 2 of 3 per cell as news_reaction | Aim for it; report the actual mix | Researcher | open |
| P-24 | Outcome: Proceed / Revise / Switch | Revise (D-030) | Researcher | open |
