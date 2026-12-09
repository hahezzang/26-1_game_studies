# GameFAQs Feasibility Pilot Plan

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Prepared by | VS Code agent, for researcher review |
| Basis | Protocol v0.1 (RQs, framework, codebook unchanged) + amendment D-015 (platform: GameFAQs) |
| Status | **Plan only.** No GameFAQs page has been collected, copied or logged. Search terms are untested. |
| Pilot target | 3 relevant threads × 3 themes × 2 games = **18 threads**, subject to feasibility (D-016) |

Each statement below is tagged:
- **[V-official]**: an official GameFAQs/Fandom page, read through search-engine excerpts. Direct fetches by the agent were refused (HTTP 403 on gamefaqs.gamespot.com, 402 on fandom.com), so the full text was **not** read.
- **[V-index]**: a board or topic URL and title that appear in the search index. This shows the board existed when indexed. It does not show current activity.
- **[Secondary]**: forum posts by users or moderators, or third-party pages.
- **[Assumption]**: the agent's background knowledge or inference. Not checked in this session.

## 1. What stays the same

- Research questions (`research/research_questions.md`), theoretical framework (protocol §1.3) and codebook v0.1: **unchanged**.
- Approved decisions D-005, D-008 to D-012 still apply. Their status on GameFAQs is noted where it matters (for example FiveM, §3.3).
- The protocol text is not edited. The platform change is amendment D-015.

## 2. Terms of use: what is and is not permitted

### 2.1 Which terms apply
- GameFAQs is part of the Fandom network after the 2022 acquisition. Its footer links to a Terms of Use and a Privacy Policy, with a 2026 FANDOM copyright. [V-official: GameFAQs help page footer] [Secondary: press coverage of the acquisition]
- The terms for the GameSpot / Metacritic / TV Guide / ComicVine / GameFAQs network are at fandom.com/terms-of-service-pp1. The excerpt shows **"Date of Last Revision: August 22, 2025."** [V-official, excerpt only] The related Privacy Policy shows a revision dated 2026-04-01. [V-official, excerpt only]
- These are **separate** from Fandom's wiki Terms of Use (fandom.com/terms-of-use), which also forbid scraping but are not the document that governs GameFAQs. [V-official, excerpt]
- Conduct rules for posting are in the separate GameFAQs Message Board Rules. [V-official]
- **Not verified:** that the August 22, 2025 version is still the one in force, and the full wording. The researcher must read the live page in a browser (checklist §8).

### 2.2 Status of each research activity

| Activity | What the terms say (excerpt) | Status for this project |
| -------- | ---------------------------- | ----------------------- |
| **Reading boards** | The boards page says that without an account you can only read the message boards. [V-official] Content is licensed for "personal, non-commercial viewing". [V-official, excerpt of pp1 terms] | Reading is technically open. **Whether systematic reading for a course research project counts as "personal, non-commercial viewing" is not stated.** Needs approval (P-1). |
| **Keeping excerpts** (copying post text into notes or a dataset) | Users may not "download, stream capture, store in a database, archive or otherwise copy Content except as the Agreement allows". [V-official, excerpt] | **Not cleared.** Proposed default: record only topic id, URL, dates and counts, plus the researcher's own paraphrased notes. Copy no post text until P-2 is decided. Short quotation in the final paper or video may fall under a quotation exception in copyright law. **[Assumption]**, to be confirmed with the instructor; this is not legal advice. |
| **Automated collection** (scripts, crawlers, browser automation, bulk saving) | Prohibits "unauthorized spidering, 'scraping,' data mining or harvesting of Content, or use any other unauthorized automated means to gather data". [V-official, excerpt] Moderator and user statements say scraping is not allowed and may lead to blocking; there is no public API. [Secondary: GameFAQs Message Board Help topics] Fetches by the agent's own tool were refused with HTTP 403. [observed 2026-10-19] | **Not permitted** without written consent from the site. No collection code will be written. |
| **AI / LLM processing of post text** | Prohibits using Content "for the development of any software program, including ... training a machine learning or artificial intelligence (AI) system" without written consent. [V-official, excerpt] | Training is clearly excluded. Whether sending post text to an LLM to *suggest* codes (protocol §5.2, `scripts/coding_assistant.py`) is allowed is **unclear**. Needs approval (P-9). |
| **Recording usernames** | — | Not needed. Protocol §6 already forbids it; the validator rejects identity columns. |

`robots.txt` could not be read (HTTP 403 to the agent). This does not matter for manual reading, but it means the agent cannot confirm crawler rules.

## 3. Candidate boards

GameFAQs boards are **per game and per platform**. Board ids below come from URLs in the search index (`/boards/<id>-<slug>`). [V-index] Activity in the Oct 2023–Oct 2026 window is **not verified**; indexed snapshots showed last-post dates from 2017 to 2025. [V-index]

### 3.1 Minecraft

| Board | Board id | Notes |
| ----- | -------- | ----- |
| Minecraft (PC) | 606524 | Board page lists "Java Edition" among its alternative names and has Java and Bedrock tabs alongside General, Help, Online and Story. Topics about Java vs Bedrock appear here. [V-index] Likely the main board for Java and modding discussion. [Assumption] |
| Minecraft (Nintendo Switch) | 204229 | Help and general topics. A thread there states that all platforms now run Bedrock. [V-index, user statement] |
| Minecraft: PlayStation 4 Edition (PS4) | 728000 | Threads about the move to Bedrock on PS4 and save incompatibility. [V-index] |
| Minecraft: Xbox One Edition (Xbox One) | 718567 | General discussion and help. [V-index] |
| Minecraft (board 995185) | 995185 | Appears in the index ("The Official Minecraft Club Post!"). **Platform not identified.** Check manually. |

**Edition differences** (to record in `screening_log.edition`):
- **Java Edition**: PC only (Windows, macOS, Linux); the main edition for mods and custom servers. **[Assumption]**
- **Bedrock Edition**: Windows, consoles and mobile, with cross-play; customization through add-ons and the Marketplace rather than open modding. **[Assumption]** Search snippets confirm that the PS4 and Switch versions moved to Bedrock. [V-index, user statements]
- **Legacy Console Editions**: older Xbox, PlayStation, Wii U and early Switch editions, replaced by Bedrock around 2017–2019. **[Assumption]**
- **Why it matters:** edition shapes what "freedom to transform" means (open mods vs curated add-ons; C2, C4, C5). So edition is recorded for every Minecraft thread. **The board's platform does not settle the edition**, because PC players may discuss Bedrock.

### 3.2 GTA V

| Board | Board id | Environment focus |
| ----- | -------- | ----------------- |
| Grand Theft Auto V (PS3) | 634490 | Single-player; early Online talk. [V-index] |
| Grand Theft Auto V (Xbox 360) | 634491 | Single-player; also has GTA Online threads. [V-index] |
| Grand Theft Auto V (PS4) | 805601 | Single-player. A pinned note says GTA Online has its own board. [V-index] |
| Grand Theft Auto V (Xbox One) | 805605 | Single-player. [V-index] |
| Grand Theft Auto V (PC) | 805606 | Single-player. Recent topics mention the Enhanced edition. [V-index] **Most likely place for mod and FiveM mentions.** [Assumption] |
| Grand Theft Auto V Enhanced (PC) | 517799 | Board for the PC Enhanced release, listed as released 2025-03-04. Listings mostly older threads; low activity. [V-index] |
| Grand Theft Auto Online (PS4) | 805602 | Online. Newest indexed posts from 2025. [V-index] |
| Grand Theft Auto Online (PS5) | 322201 | Online. [V-index] |
| Grand Theft Auto Online (Xbox One) | 805607 | Online. [V-index] |
| Grand Theft Auto Online (Xbox Series X) | 322203 | Online. [V-index] |
| Grand Theft Auto Online (PC) | 805608 | Online. [V-index] |
| GTA V on PS5 / Xbox Series X | **not found** | A GTA V cheats page exists for Xbox Series X (game id 292898), so a board probably exists. [Assumption] Check manually. |

**Environment differences** (to record in `screening_log.environment`, judged by **content**, not by board):
- **GTA V single-player**: story missions and open-world play. Boards: "Grand Theft Auto V" per platform.
- **GTA Online**: has its own boards, but **Online topics also appear on GTA V boards**, as with the Xbox 360 example. [V-index] Label each thread by what it discusses.
- **GTA V mixed**: a topic that substantively covers both. Whether such topics can be included is decision P-5.
- **FiveM**: a third-party multiplayer modification framework for the PC version. **[Assumption]** **No GameFAQs board was found and no FiveM topic surfaced in a site search.** [V-index, negative result] Any FiveM discussion is likely to be incidental, on the GTA V (PC) board. **[Assumption]** This conflicts with D-008 (include FiveM). See P-4.

## 4. Pilot design

### 4.1 Cells and targets

| Theme (`theme_stratum`) | Minecraft | GTA V |
| ----------------------- | --------- | ----- |
| freedom_and_constraints | 3 | 3 |
| creative_agency | 3 | 3 |
| player_defined_play | 3 | 3 |
| **Total** | **9** | **9** |

Proposed rules, all **pending approval**:
- **GTA V environment allocation (P-4):** in each theme, aim for 1 single-player, 1 GTA Online, and 1 open slot (FiveM if one is found, otherwise either environment). Record the shortfall rather than forcing FiveM in.
- **Minecraft edition (P-6):** record the edition, but do not stratify by it in the pilot. Note how many Java vs Bedrock threads turn up.
- **Screening cap per cell:** screen up to **30 candidate topics** per game × theme cell. If fewer than 3 relevant threads are found within the cap, stop and record the shortfall. The shortfall itself is a feasibility result; do not pad the cell.
- **Order of boards** (fixed in advance so choices are not driven by results):
  - Minecraft: PC → Switch → PS4 Edition → Xbox One Edition.
  - GTA V single-player: PC → PS4 → Xbox One → PS3 / 360.
  - GTA Online: PC → PS4 → PS5 → Xbox One → Xbox Series X.
- **Time window:** threads first posted 2023-10-01 to 2026-10-31 (D-011, criterion I4). If the window yields too little, **do not widen it on your own**. Record the shortfall and raise P-7.

### 4.2 Search terms (draft, untested)

GameFAQs topic titles are short, so use **one or two keywords per search** rather than phrases or boolean operators. Whether board topic search exists and supports operators is **not verified**; an older help thread mentions a "Search Topic" box. [Secondary]

| Theme | Minecraft (boards in §3.1) | GTA V single-player | GTA Online |
| ----- | -------------------------- | ------------------- | ---------- |
| freedom_and_constraints | freedom; sandbox; limits; restriction; survival; creative mode; boring; goal | freedom; open world; free roam; missions; linear; restrictions | free roam; grind; restrictions; freedom; locked |
| creative_agency | build; building; mods; modding; world edit; custom; add-ons; marketplace; server | mods; modding; PC mods; custom; FiveM; Director mode; Rockstar Editor | Creator; custom maps; custom races; user-made; jobs |
| player_defined_play | challenge; hardcore; own goals; roleplay; self-imposed; playthrough | roleplay; own rules; cruising; just driving; challenge | roleplay; passive; chill; crew; own rules |

Each term comes from protocol §3.1 or is a plain GameFAQs-style variant of it. Terms such as "Director mode", "Rockstar Editor", "add-ons" and "marketplace" are **[Assumption]** guesses about game features and need confirming. Delete unproductive terms after the pilot and record the change in `decisions.md`.

**Browsing fallback:** if search does not work, browse topic lists page by page in a fixed order. Log it as `query = (browse)` with the pages viewed in `sort_and_time_filter`.

## 5. Screening criteria

Unchanged I1–I5 / E1–E5 (`schemas/screening_log.schema.json`; D-007 provisional), plus the new fields:

| Field | Rule |
| ----- | ---- |
| `discussion_relevance` | **direct**: the topic as a whole is about freedom, constraints, creation, or self-directed play. **substantive**: the topic is about something else, but at least one exchange engages these issues beyond a passing remark. **incidental**: passing mentions only. **none**: nothing relevant. Only direct and substantive can be included (P-3). |
| `environment` | Judged by content. `unclear` cannot be included. `GTA V mixed` is allowed for now (P-5). |
| `edition` | Minecraft only. Use `not_applicable` for GTA V. |
| `thread_date` | First post date as shown on the page (YYYY-MM-DD). Outside the window → I4 not met. |
| `post_count` | Number of posts, if shown. Helps check whether there is enough discussion (I2). |

Notes specific to GameFAQs:
- Topics in a board's **Help** tab are often pure troubleshooting (**E2**), unless the question opens a debate about what the game allows.
- **Polls and "rate my build" topics** with no exchange: usually `incidental`. Same rule as the showcase rule in protocol §3.2.
- **Closed or purged topics**: some boards purge rather than archive, according to a moderator. [Secondary] If a topic is gone, log **E5** with a note.
- **Same discussion on several platform boards** (cross-posts): **E3** with `duplicate_of`.

## 6. Recording rules for the pilot

1. Log **every** search in `research/search_log.csv`, including searches with no useful results.
2. Log **every** opened candidate in `research/screening_log.csv`, not only the included ones.
3. Record **no usernames** and **no copied post text**. `relevance_note` is one line in your own words. Exact quotations wait for P-2.
4. Thread URLs can be rebuilt from `community_id` + `candidate_thread_id`, so they do not need a separate column.
5. Run `python scripts/validate_data.py` after each session.

## 7. Verified vs assumed: summary

| Claim | Basis |
| ----- | ----- |
| GameFAQs is governed by the Fandom terms for the GameSpot/Metacritic/TVGuide/ComicVine/GameFAQs network, last revised 2025-08-22 | V-official (excerpt). Live version not confirmed. |
| Those terms ban scraping and automated collection, and copying or storing Content except as allowed | V-official (excerpt) |
| Content licence covers "personal, non-commercial viewing" | V-official (excerpt) |
| Using Content to train AI needs written consent | V-official (excerpt) |
| Boards are readable without an account | V-official (boards page excerpt) |
| GameFAQs blocks automated requests | Observed (403 to the agent); Secondary (forum statements) |
| Board ids and names in §3 | V-index |
| Boards are active in Oct 2023–Oct 2026 | **Not verified** |
| No FiveM board or topics | V-index, negative result; may be a search-coverage gap |
| Minecraft edition history; FiveM description; feature names in search terms | Assumption |
| Board topic search exists and how it works | Secondary, old; not verified |
| Academic observation and quotation are allowed | **Not verified.** Needs approval (P-1, P-2) |

## 8. Feasibility checklist (manual, researcher)

Before the pilot:
- [ ] Read the live GameFAQs **Terms of Use** (footer link) and record its revision date in `decisions.md`.
- [ ] Read the **Message Board Rules** and **Privacy Policy** dates.
- [ ] Get answers on P-1 (observation), P-2 (excerpts) and P-9 (LLM use) from the instructor (and KAIST IRB if required).
- [ ] Decide P-3 to P-7.

During the pilot, for each board in §3:
- [ ] The board opens without logging in.
- [ ] Topic search works. Record how: field location, whether there are operators.
- [ ] There are topics dated after 2023-10-01. Note the date of the oldest topic on page 1.
- [ ] Old topics are archived (still readable) or purged.
- [ ] A topic page shows the first-post date and the post count.

After the pilot:
- [ ] Count relevant threads per cell, out of how many screened.
- [ ] FiveM: found or not.
- [ ] Java vs Bedrock split.
- [ ] Decide go / adjust / stop (P-10).

## 9. Sources

Accessed 2026-10-19 through search-engine excerpts unless noted.
- Fandom, Terms of Service (GameSpot/Metacritic/TVGuide/ComicVine/GameFAQs): https://www.fandom.com/terms-of-service-pp1
- Fandom, Privacy Policy (same network): https://www.fandom.com/privacy-policy-pp1
- Fandom, Terms of Use (wikis, for comparison): https://www.fandom.com/terms-of-use
- GameFAQs, Message Board Rules: https://gamefaqs.gamespot.com/features/board_rules
- GameFAQs, Help (footer): https://gamefaqs.gamespot.com/help
- GameFAQs, Video Game Message Boards: https://gamefaqs.gamespot.com/boards
- GameFAQs Message Board Help topics on scraping and APIs (Secondary): https://gamefaqs.gamespot.com/boards/2-message-board-help/77781979, https://gamefaqs.gamespot.com/boards/2-message-board-help/81003381, https://gamefaqs.gamespot.com/boards/2-message-board-help/80687531
- GameFAQs Message Board Help topics on search and archives (Secondary): https://gamefaqs.gamespot.com/boards/2-message-board-help/76841776, https://gamefaqs.gamespot.com/boards/2-message-board-help/76792094
- Variety, "Fandom Buys TV Guide, Metacritic, GameSpot and Other Brands" (2022): https://variety.com/2022/digital/news/fandom-buys-tv-guide-metacritic-gamespot-1235391144/
- Board pages (index entries): https://gamefaqs.gamespot.com/boards/606524-minecraft, /boards/204229-minecraft, /boards/728000-minecraft-playstation-4-edition, /boards/718567-minecraft-xbox-one-edition, /boards/634490-grand-theft-auto-v, /boards/634491-grand-theft-auto-v, /boards/805601-grand-theft-auto-v, /boards/805605-grand-theft-auto-v, /boards/805606-grand-theft-auto-v, /boards/517799-grand-theft-auto-v-enhanced, /boards/805602-grand-theft-auto-online, /boards/322201-grand-theft-auto-online, /boards/805607-grand-theft-auto-online, /boards/322203-grand-theft-auto-online, /boards/805608-grand-theft-auto-online
