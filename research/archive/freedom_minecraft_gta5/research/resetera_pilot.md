# ResetEra Comparative Feasibility Pilot

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Status | **Prepared. Leads identified from the search-engine index; nothing screened or collected.** |
| Recommendation | **Revise** (§8) |
| Related | `community_sources.md`, `search_strategy.md` v0.3, `resetera_candidates.csv`, `codebook_revision_proposal.md` §7, `decisions.md` |
| Target | 18 threads (3 per game × dimension). A target, not a quota. |
| Window | 2023-10-01 to 2026-10-31, for both games |

Labels used below:
- **[Read]**: page fetched and read by the agent.
- **[Index]**: search-engine index entry (title, URL, age metadata).
- **[Estimate]**: agent inference from index data.
- **[Assumption]**: background knowledge, not checked.
- **[Hypothesis]**: to be tested in the pilot.

## 1. Access rules for this pilot

From ResetEra's Terms and rules, revised 2021-10-19 [Read]:

| Activity | Terms | Pilot rule |
| -------- | ----- | ---------- |
| Reading threads | Automated systems are banned "except as may be the result of standard search engine or Internet browser usage" | Read only in a normal browser, by a person |
| Automated collection | Bans data mining, robots, spiders, scrapers, offline readers, and "systematic retrieval of data or other content ... to create or compile" a collection | Not done. No scripts. No save-page or offline tools. |
| Usernames | Bans "collecting usernames and/or email addresses of users" | Never recorded |
| Excerpts | Content is copyrighted; reproduction only as fair use or with written authorization | No verbatim copying until P-2 is decided. Paraphrase notes and thread IDs only. |
| LLM processing | Not addressed; would reproduce copyrighted posts | Do not paste posts into AI tools (P-9) |

Also checked [Read]:
- **robots.txt** disallows GPTBot, ChatGPT-User, Google-Extended, Applebot-Extended and AhrefsBot site-wide, and `/search/` for all crawlers.
- **The agent's own access.** The agent fetched only the terms page and robots.txt. It did **not** open any thread page. Doing so would pass members' posts through an automated LLM tool, which the terms and the project safeguards do not clearly allow. All thread information below comes from the search-engine index, which the terms exempt.
- **The terms are from 2021.** No later revision was seen, but the researcher should confirm the page date when reading it.

## 2. Pilot protocol

### 2.1 Cells

| Dimension (`theme_stratum`) | Minecraft | GTA V |
| --------------------------- | --------- | ----- |
| A. possibilities_and_constraints | 3 | 3 |
| B. player_driven_practices | 3 | 3 |
| C. agency_and_coauthorship | 3 | 3 |

- A thread may address several dimensions (`dimensions`), but counts toward **one** cell (`theme_stratum`), chosen by its main focus. This avoids double-counting toward the 18.
- GTA V cells record the environment: single-player / GTA Online / FiveM / mixed. Proposed allocation (P-4, carried over): aim for 1 single-player, 1 Online and 1 FiveM per dimension where genuine threads exist; never substitute.
- Empty or partial cells are reported with the reason.

### 2.2 Same procedure for both games

| Element | Rule |
| ------- | ---- |
| Discovery route | One primary route for both games (P-22), logged per search |
| Queries | At most 6 pre-chosen queries per cell (from `search_strategy.md` §2), plus `freedom` once per game as control |
| Screening cap | At most 30 opened threads per cell |
| Date | `thread_date` from the first post, read on the page; `date_verification = verified_on_page` before any include |
| Replies | Read at least the first page and skim later pages; record `reply_context` |
| Order | Work Minecraft and GTA cells alternately (A-MC, A-GTA, B-MC, ...) so fatigue and learning affect both games equally |

### 2.3 Screening (per thread; `screening_log.csv` v0.4)

- **I1–I5 / E1–E5:** unchanged (D-007 provisional). E3 applies to the same news posted twice (e.g. leads RM-03 and RM-04).
- **Relevance:**
  - `discussion_relevance`: direct / substantive / incidental / none.
  - `relevance_signals`: S1–S6, the brief's priority list.
- **Substantive replies:** `reply_context` must not be `op_only` for an include (the validator warns).
- **Game and environment:** `game`, `environment`, `edition`.
- **Sampling bias:**
  - `thread_type`: player_discussion / news_reaction / official_thread / recommendation_request / help_request / cross_game / other.
  - `bias_note`: e.g. "news-driven", "search-engine route".
- **"mod" sense:** `mod_sense`.
- **Rejected candidates are always logged** with their E reasons.

## 3. Date estimation method (for leads only)

ResetEra thread IDs increase over time. Five index entries give approximate dates, and they are consistent with each other:

| Thread ID | Anchor date | Basis |
| --------- | ----------- | ----- |
| 752110 | ~2023-08 | Cfx.re joins Rockstar (announced Aug 2023) [Assumption] + index age "about three years" [Index] |
| 794709 | ~2023-12 | GTA V Title Update 1.68 notes (Dec 2023) [Assumption] |
| 1083468 | ~2025-01 | Index age "about 21 months" [Index] |
| 1142196 | ~2025-03 | Index age "about 575 days" [Index] |
| 1404994 | ~2026-01 | Hytale Early Access thread (Jan 2026) [Assumption] |
| 1620535 | ~2026-09 | Index age "about 47 days" [Index] |
| 1638472 | ~2026-09 | Index age "about 28 days" [Index] |

So IDs above roughly 770,000 are probably inside the window [Estimate]. IDs between 752,110 and 794,709 are borderline. **Estimates only ever mark leads.** They never decide inclusion: every date must be read on the page.

## 4. Lead summary (`resetera_candidates.csv`)

Leads only: index-visible, not opened, not screened.

| Group | Minecraft | GTA V | Notes |
| ----- | --------- | ----- | ----- |
| Game-specific leads, probably in window | 7 (RM-01 to RM-07; RM-03/04 are the same news) → **6 distinct** | 12 (RG-01 to RG-06, RG-08 to RG-13; RG-08/09 "probably") | RG-07 borderline (may predate 2023-10) |
| of which player-initiated discussion | **1** (RM-01) | **5** (RG-06 to RG-09, RG-12) | Others: news reactions or help requests |
| Cross-game general modding threads | 2 (RM-08, RM-09; game presence unverified) | (same threads may cover GTA) | Eligible only if P-20 allows |
| Researcher's preliminary leads found | 3 of 3: modded landscapes (RM-01); modding tools and limits (RM-02, RM-06, weak); server rules and autonomy (RM-03/04, RM-05) | 3 of 3: Liberty City mod (RG-02); player-created content and Creator (RG-03/04; **no Creator-specific thread found**); modding policies (RG-01) | |

**Leads by dimension (guesses from titles and excerpts):**

| Dimension | Minecraft leads | GTA V leads |
| --------- | --------------- | ----------- |
| A | RM-06, RM-07 (weak); RM-03, RM-05 (secondary) | RG-06, RG-07, RG-08, RG-12, RG-13 |
| B | RM-01, RM-02, RM-06 | RG-01, RG-02, RG-05, RG-10, RG-11 |
| C | RM-03/04, RM-05, RM-01, RM-02 (secondary) | RG-03, RG-04, RG-09, RG-01 |

## 5. Comparability assessment

**Comparable discussions appear to exist for both games in all three dimensions, but are not symmetric.** [Index, weak evidence]

1. **Volume and type asymmetry.**
   - GTA has about twice as many in-window leads, and 4–5 player-initiated discussions (RG-07's date is borderline) against Minecraft's one.
   - Minecraft leads are mostly reactions to news: legal and policy news (EULA lawsuit, ESA claim, chat moderation) and a graphics announcement.
   - Minecraft dimension A has **no** clear player-discussion lead, only a help request and an announcement thread.
   - Some of this may come from how the queries were run and what the search engine ranks; it needs the manual check.
2. **News-driven bias on both sides.** Many leads react to rights-holder actions (Rockstar/Take-Two guidelines and takedowns; Mojang EULA; ESA). A sample built from them would over-represent **governance of player practices** relative to everyday play.
3. **General-forum effect.** Much modding talk is in cross-game threads (RM-08, RM-09). Excluding them may starve Minecraft B and C cells; including them changes the unit of analysis (P-20).
4. **Environment imbalance in GTA.**
   - FiveM: present (RG-03 to RG-05).
   - Single-player: present (RG-02, RG-06, RG-10, RG-11).
   - GTA Online: weaker, and no Creator-specific thread was found.
   - The FiveM / GTA Online boundary is blurred by Rockstar's ownership of Cfx.re and nopixel V being called a "GTA Online RP Mode" (P-21).
5. **Editions.** Minecraft leads mix Java and Bedrock issues (RM-05, RM-06). Record `edition`.

## 6. Missing or asymmetric evidence

| Gap | Status |
| --- | ------ |
| Any thread **date, reply count, or content** | Not verified. All need the manual check. |
| Minecraft A (possibilities and constraints), player-initiated | No in-window lead found |
| Minecraft custom builds / WorldEdit / datapacks threads | None found (query 3 returned nothing relevant) |
| GTA Online Creator (player-created jobs) | No specific in-window thread found. The only Creator-related lead is about GTA VI rumours (excluded: wrong game). |
| GTA "MLO" | Not searched specifically. No lead found. |
| `freedom` control | Index hits mainly in general or other-game threads (Hytale OT, sandbox lists, GTA VI mission design). Few game-specific threads. Reported as search-term productivity only. |
| Historical comparison | Out-of-window leads exist (e.g. Cfx.re joining Rockstar, Aug 2023; GTA RP servers 2019). They may serve the historical component **only** with dated evidence (protocol §5.4). |
| NeoGAF | Terms unreadable (403). Index shows only 2015–2017 GTA modding threads and no Minecraft. Not evaluated further. |

## 7. Manual verification procedure (researcher, in a normal browser)

**Step 0: Before anything**
1. Open https://www.resetera.com/help/terms/. Confirm the revision date and sections 10–13 and 22. Record them in `decisions.md`.
2. Get answers to P-2 (excerpts) and P-9 (LLM) from the instructor. Reading in a browser is already within the terms.

**Step 1: Check the leads (about 2–3 minutes per lead)**

For each row of `resetera_candidates.csv`:
1. Open the URL in a browser, logged out.
2. Record the first-post date and the number of pages. Note whether there is a real exchange between several posters.
3. Judge `discussion_relevance`, `dimensions`, `environment` / `edition`, `thread_type` and `mod_sense`.
4. Enter a row in `screening_log.csv` with `date_verification = verified_on_page`.
   - Use `search_id` = a search_log row describing the agent's lead discovery: `retrieval_method = agent: search-engine index (site:resetera.com)`, `discovery_route = external_search_engine`.
   - Decide include / exclude / defer. Log every lead, including exclusions.

**Step 2: Fill the cells with the same procedure for both games**

Only for cells the leads did not fill:
1. Use the primary discovery route (P-22), pre-chosen queries, cap 30, alternating games.
2. Log every search and every opened thread.

**Step 3: After each session**
- Run `python scripts/validate_data.py`.
- Write paraphrased memos in `coding_memos.md`: missed themes, asymmetries.

**Step 4: Report back**
- Per cell: included / screened / queries run.
- `thread_type` mix per game, and environment mix.
- Leads that failed and why.

The agent then updates §8 with verified evidence.

## 8. Recommendation: **Revise**

ResetEra is **viable** but needs design changes before the pilot can be balanced.

**Evidence for viability:**
- The terms are explicit and permit browser reading [Read].
- In-window leads exist for both games and all three dimensions, including all six researcher leads [Index].
- FiveM is discussed.
- No approval programme is needed.

**Evidence that changes are needed** [Index, weak; to be confirmed manually]:
- GTA has about twice Minecraft's leads.
- Minecraft has one player-initiated lead against GTA's 4–5.
- Both games' leads lean toward news about governance and policy.
- Minecraft dimension A and GTA Online Creator have no clear leads.
- Relevant modding talk often sits in cross-game threads.
- The FiveM / GTA Online line is blurring.

**Proposed revisions** (each needs approval):
1. **P-19 Scope statement.** Define the sample as "discourse about Minecraft and GTA V in a general gaming forum". It does not represent each game's own community.
2. **P-20 Cross-game threads.** Allow general threads in which the game is discussed substantively. For such threads, only the posts and exchanges about Minecraft or GTA V are analysed, with the thread kept for context. Alternative: exclude them and accept smaller Minecraft cells.
3. **P-23 Thread-type balance.** Record `thread_type`, and aim for at most 2 of 3 threads per cell to be `news_reaction`, so policy news does not dominate. Report the actual mix either way.
4. **P-21 Environment rule.** Label nopixel / Cfx.re RP as FiveM unless the thread is about Rockstar's own GTA Online modes. Flag ambiguous cases.
5. **P-22 Discovery route.** Use the same primary route for both games. Record `external_search_engine` bias.
6. If, after the manual check, Minecraft has fewer than 2 relevant threads in two or more dimensions, re-evaluate. Options: (a) accept an unbalanced pilot and report it; or (b) assess NeoGAF with the same criteria K1–K7. The index evidence does **not** suggest NeoGAF would do better for Minecraft.

**Why not Proceed:** the lead asymmetry and news bias would carry straight into the sample without the revisions above.

**Why not Switch:** ResetEra meets the access and same-platform criteria better than the alternatives evaluated. The backup shows no sign of better Minecraft coverage.

## 9. Sources

All accessed 2026-10-19.
- ResetEra Terms and rules [Read]: https://www.resetera.com/help/terms/
- ResetEra robots.txt [Read]: https://www.resetera.com/robots.txt
- Lead URLs: `resetera_candidates.csv`
- Anchor threads [Index]:
  - https://www.resetera.com/threads/cfx-re-the-developers-behind-fivem-and-redm-are-now-officially-a-part-of-rockstar-games.752110/
  - https://www.resetera.com/threads/gtav-title-update-1-68-notes-ps5-ps4-xbox-series-x-s-xbox-one-pc.794709/page-2
  - https://www.resetera.com/threads/hytale-early-access-ot-the-curse-is-broken.1404994/
- Excluded leads (wrong game or out of window) [Index]:
  - GTA VI rumour: https://www.resetera.com/threads/rockstar-games-in-talks-with-top-fortnite-and-roblox-creators-for-%E2%80%9Ccustom-experiences%E2%80%9D-inside-gta-6.1114599/
  - GTA VI mission design: https://www.resetera.com/threads/ign-gta-6-will-feature-a-more-open-mission-design-compared-to-gta-5-or-rdr-2.1653982/
  - GTA IV mod: https://www.resetera.com/threads/fans-created-a-vice-city-total-conversion-mod-for-gta4-rockstar-killed-their-youtube-channel-so-they-shadow-dumped-the-mod-into-the-wild.1092114/
  - Pre-window RP rules: https://www.resetera.com/threads/rockstar-bans-nfts-forbids-misuse-rockstars-ip-import-and-misuse-other-ip-or-make-new-missions-or-maps-in-new-gta-online-roleplay-server-rules.656553/
