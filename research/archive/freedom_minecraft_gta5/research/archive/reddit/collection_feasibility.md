# Collection Feasibility Assessment (Phase 2)

| Field | Value |
| ----- | ----- |
| Date of assessment | 2026-10-19 |
| Prepared by | VS Code agent, for researcher review |
| Protocol | v0.1 (+ confirmed decisions D-008 to D-013 in `decisions.md`) |
| Data collected | **None.** No Reddit API call, scrape, or manual copy of Reddit content was made. |

## 0. Summary

1. **Reddit's own help center states that the Reddit for Researchers (RFR) program is the only authorized way to do research with Reddit data.** It says that using developer tools or APIs for academic research violates its policies, and that research using Reddit data collected outside RFR violates the Responsible Builder Policy. (Source S1, S2, S3; see §1.)
2. **The standard Data API is therefore not a permitted route for this project**, even though it still exists technically (100 queries/minute per OAuth client; S4). Since November 2025, new API access also needs explicit approval from Reddit (S1, S7).
3. **RFR requires** an accredited-university affiliation, an institutional email, a sponsor (faculty advisor, department chair, or research-office official), a detailed proposal naming the subreddits, and proof of ethics review (IRB approval or exemption). Processing time is not published. (S2)
4. **Third-party archives, mirrors, scrapers and resellers are not authorized** and are excluded from this project (§2).
5. **Whether manual reading and note-taking on reddit.com counts as "Reddit data collected outside RFR" is not settled by the sources I could read.** This is the main decision for the researcher and the course instructor / KAIST IRB (§5, H-1).
6. **Subreddit feasibility could not be verified directly**: the agent's web tools cannot open reddit.com or redditinc.com (blocked for this user agent), and I did not route around that block. Third-party listings suggest the communities exist and are large, but relevance and discussion depth must be checked by a person (§3).

Until H-1 and H-2 (§5) are decided, the collection gate stays closed and `data/` stays empty.

## 1. Access routes and their status

Verification level used below:
- **Official (excerpt)**: Reddit's own help center (support.reddithelp.com), read through search-engine excerpts. Direct fetches of these pages returned HTTP 403 to the agent, so the full text was not read.
- **Secondary**: third-party blogs, GitHub issues or trackers. Not authoritative and sometimes in conflict.
- **Not verified**: could not be checked.

| # | Route | Status for this project | Requirements / limits | Verification |
| - | ----- | ----------------------- | --------------------- | ------------ |
| R1 | **Reddit for Researchers (RFR)** | **Only authorized research route. Requires approval.** | University affiliation, institutional email (each researcher applies separately), sponsor, detailed proposal incl. subreddits, IRB/ethics approval or exemption letter. Apply via help-center ticket, reason "I'm a researcher". Ongoing: follow the Responsible Builder Policy, do not keep data beyond immediate project needs, re-run queries against the latest data export; no identifying or de-anonymizing users. Non-commercial only. Processing time unknown. | Official (excerpt): S2, S1 |
| R2 | Reddit Data API (OAuth app, e.g. PRAW) | **Not permitted for research** (S1, S3). Also needs explicit approval for any new access since Nov 2025. | 100 QPM per OAuth client id, averaged over 10 min; non-OAuth traffic blocked; descriptive User-Agent required (S4). Commercial use and ML/AI training need written approval (S1). Public Data API apps are being moved to the Developer Platform, with a migration deadline of 2026-12-31 (S5, S6). | Official (excerpt): S1, S3, S4, S5, S6. Nov 2025 date: Secondary (S7, S8) |
| R3 | Pushshift (official, restored) | **Not applicable.** | Verified moderators only, for moderation tasks, via r/pushshiftrequest. | Official (excerpt): S9 |
| R4 | Manual browsing of reddit.com by a researcher, with notes | **Unresolved. Needs human decision (H-1).** | Not automated, so it is outside the scraping clause. But S2 says research with Reddit data collected outside RFR violates the policy, and the excerpts do not say whether manual observation is covered. Course and IRB guidance are needed. | Not verified |
| R5 | Scraping (HTML, `.json` endpoints, headless browsers) | **Excluded.** | The User Agreement prohibits scraping without Reddit's prior written consent (S10, quoted in Reddit's own AB 587 filing). Protocol §6 and the task instructions also forbid bypassing restrictions. | Secondary quoting Reddit's filing (S10) |
| R6 | Third-party dumps and archives (Pushshift-era torrents, Arctic Shift, etc.), alternative front-ends (Redlib, Teddit mirrors), commercial "Reddit API" resellers | **Excluded.** | Data collected outside RFR (S2). Mirrors and resellers also bypass Reddit's access controls. | Official (excerpt) for the RFR rule; the specific services were not assessed |
| R7 | RSS feeds | **Excluded for research use.** | Technically available according to developer reports (S8), but it is still Reddit data collected outside RFR. | Secondary |

Points I could **not** verify and that must be read by a person in a normal browser:
- The current **Reddit User Agreement** and **Data API Terms** (redditinc.com is blocked for the agent). Secondary sources give a User Agreement revision of 2026-05-26 and Data API Terms of 2026-07-20 (S11). Neither date is confirmed.
- The **full text** of the Responsible Builder Policy and the RFR page, both recently updated: S1 about 2026-10-05, S2 dated 2026-10-05 in search metadata.
- The r/redditdev announcement of 2025-11-11 introducing the approval process (S7).

## 2. What this means for the protocol

- Protocol §6 already requires "an authorized collection method" before any harvesting. With the policy described above, **RFR is the only route that clearly satisfies that condition**.
- Protocol §2.3 pilot (20 threads) and the course timeline (§10: 2–3 days for access verification) are probably **shorter than RFR approval time**, which is unknown. This is a timeline risk, not a verified fact.
- Under RFR, data must not be kept beyond the immediate project and queries must be re-run against the latest export (S2). `decisions.md` needs a retention and deletion rule (H-5), and `comments.body` storage depends on the RFR terms.
- `threads.access_method` should record the route (e.g. `RFR` or `manual-observation`, depending on H-1). The schema already requires this field. No schema change is needed yet.

## 3. Subreddit feasibility

The agent could not open reddit.com, so it could not check rules, activity, search results, or whether relevant discussions exist. The table shows only what third-party sources say. **Every row needs a manual check by the researcher** (task H-3).

| Subreddit | Third-party information (unverified) | Fit with protocol / risks to check |
| --------- | ------------------------------------ | ---------------------------------- |
| r/Minecraft | Not looked up separately. | Main general community. Check whether text discussions (not only images or memes) are allowed and common. |
| r/Minecraftbuilds | About 1.3M members. Rules as copied by mirrors: posts must include an in-game screenshot; original builds only; no AI images; no "what should I build" requests (advice goes to r/BuildAdvice); redstone-only, technical, map-art and pixel-art builds excluded (S12, S13). | **Showcase-oriented.** Protocol §3.2 says a showcase is not enough without relevant discussion. Relevant material may sit mainly in comments, so check comment depth during the pilot. |
| r/GrandTheftAutoV | **Not confirmed.** Trackers surfaced **r/GTAV** (about 583K members, July 2026, declining) and r/GrandTheftAutoV_PC (about 140K, stale data), but not r/GrandTheftAutoV itself (S14, S15). | **Check the exact community name** and whether it is active. If the main GTA V single-player community is r/GTAV, the protocol table needs a correction (H-3). |
| r/gtaonline | About 1.8M members (Hive Index; GummySearch as of 2026-06-16) (S16, S17). | GTA Online environment. Likely to have much grind and economy talk; screen out pure troubleshooting (E2). |
| r/FiveM | No usable statistics found. Third-party guides call r/FiveM the "main hub", with r/GTARP and r/FiveMRP as related role-play communities (S18). | Check whether r/FiveM is mostly technical (server development, scripts), which may trigger E2. Role-play discussion may sit in r/GTARP, which is **not** in the protocol. Adding it would be a protocol change (H-3). |

Pilot balance (D-010) means about 10 GTA V threads split across three environments, so each environment gets only 3–4 threads. See H-4.

## 4. Preliminary search strategy (untested)

Status: **draft, not run.** The queries below come from protocol §3.1 keywords. None has been executed, and no result counts exist. They must be tested manually (protocol §3.3 step 2) under whichever route H-1 approves, and every run goes into `search_log.csv`.

### 4.1 Things to check during testing
- Reddit's native search offers a fixed time filter (past year, all time, ...) rather than a custom date range, as far as the agent knows. **Not verified for 2026.** If so, the Oct 2023–Oct 2026 window (D-011) has to be enforced at screening (criterion I4) using each thread's date.
- Whether `subreddit:`, `title:`, `selftext:` and boolean `OR` work in the current search interface.
- Record sort order and time filter for each run (`search_log.sort_and_time_filter`), because results change with both.

### 4.2 Draft queries by stratum

`search_log.theme` is one of freedom / transformation / agency / authorship (protocol §3.1). The stratum below is `theme_stratum` (protocol §2.3). A query can be logged under one theme while serving one stratum.

**Stratum A: freedom_and_constraints** (search themes: freedom, agency)

| Game / community | Draft queries |
| ---------------- | ------------- |
| Minecraft (r/Minecraft) | `freedom`; `sandbox freedom`; `limitations` OR `restrictions`; `survival vs creative`; `"too restrictive"`; `"no goals"` |
| GTA V (r/GrandTheftAutoV or r/GTAV) | `open world freedom`; `free roam`; `"mission restrictions"`; `"linear missions"`; `"fail the mission"` |
| GTA Online (r/gtaonline) | `free roam`; `freedom`; `restrictions`; `"forced to grind"` |
| FiveM (r/FiveM) | `"roleplay rules"`; `"server rules"`; `restrictions`; `freedom` |

**Stratum B: creative_agency** (search themes: transformation, authorship)

| Game / community | Draft queries |
| ---------------- | ------------- |
| Minecraft (r/Minecraft, r/Minecraftbuilds) | `creativity`; `"world editing"`; `mods`; `builders`; `"creative mode"`; `customization` |
| GTA V | `mods`; `"modding community"`; `customization` |
| GTA Online | `"GTA Creator"`; `"custom maps"`; `"custom races"`; `"user-generated content"` |
| FiveM | `"server developers"`; `"custom content"`; `mappers`; `"custom scripts"` |

**Stratum C: player_defined_play** (search themes: agency, authorship)

| Game / community | Draft queries |
| ---------------- | ------------- |
| Minecraft | `"self-imposed challenges"`; `"own goals"`; `"hardcore challenge"`; `"make your own fun"` |
| GTA V | `"role play"` OR `roleplay`; `"own rules"`; `"just driving around"` |
| GTA Online | `roleplay`; `"own rules"`; `"chill lobby"` |
| FiveM | `roleplay`; `"character story"`; `"player-run"` |

Phrases in quotes, such as `"make your own fun"`, are untested guesses at how players might phrase things. They are **not** observed Reddit language. Drop or replace them after the pilot.

### 4.3 Screening workflow (no change to the schema)
1. Run a query and log it in `search_log.csv` (one row per run, including runs with zero useful results).
2. Screen the first N results (N fixed before the pilot; see H-4) against I1–I5 / E1–E5, and log every candidate in `screening_log.csv`, not just the included ones.
3. Mark cross-posts with E3 and `duplicate_of`.
4. Stop once the stratum target is reached. Do not keep searching for threads that fit the expected argument (protocol §3.3).

## 5. Decisions needed from people

| ID | Decision | Who | Blocking |
| -- | -------- | --- | -------- |
| H-1 | **Route.** (a) Apply to RFR; (b) ask the instructor and KAIST IRB whether manual, non-automated reading with paraphrased notes is acceptable for a course project, given the RFR statement; (c) both in parallel; or (d) change scope or platform. | Researcher, instructor, KAIST IRB | All collection |
| H-2 | **Ethics review.** Whether the project needs IRB review or an exemption. RFR requires a letter either way. | Researcher, KAIST IRB | R1, and probably R4 |
| H-3 | **Community list.** Confirm the exact name and activity of r/GrandTheftAutoV vs r/GTAV; read the rules of all five communities; decide on r/GTARP / r/FiveMRP (would be a protocol change); read the current User Agreement and Data API Terms in a browser. | Researcher | Search testing |
| H-4 | **Pilot allocation.** Split of the 10 GTA V threads across single-player / Online / FiveM; split of the 10 per game across the 3 strata (e.g. 3/3/4); how many results to screen per query. | Researcher | Pilot sampling |
| H-5 | **Retention and deletion.** Where notes or data live, who can access them, when they are deleted; whether `body` may be stored at all. | Researcher (and RFR terms, if R1) | Collection gate |
| H-6 | **D-007 review.** Confirm that I1–I5 (`schemas/screening_log.schema.json`) match protocol §3.2. Note that I4 (sampling period) and I5 (permitted methods) depend on H-1. | Researcher | Screening |
| H-7 | **Timeline.** If RFR approval takes longer than the course allows, use the Minimum Viable Study (protocol §11) or a fallback. | Researcher, team | Planning |

## 6. Sources

Accessed 2026-10-19. "Excerpt" means the agent read search-engine extracts and not the full page; the page itself returned 403 to the agent.

- S1. Reddit Help, *Responsible Builder Policy* (excerpt). https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy
- S2. Reddit Help, *Reddit for Researchers Program* (excerpt). https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program
- S3. Reddit Help, *Developer Platform & Accessing Reddit Data* (excerpt). https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data
- S4. Reddit Help, *Reddit Data API Wiki* (excerpt). https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki
- S5. Reddit Help, *Changelog - October 8, 2026* (excerpt). https://support.reddithelp.com/hc/en-us/articles/54353370049684-Changelog-October-8-2026
- S6. Reddit Help, *Reddit Developer Platform App Migration Program 2026 Terms* (excerpt). https://support.reddithelp.com/hc/en-us/articles/47822311698452-Reddit-Developer-Platform-App-Migration-Program-2026-Terms
- S7. GitHub issue citing the r/redditdev announcement of 2025-11-11 (secondary). https://github.com/Yaakovyitzchak1231/marketing-dashboard/issues/178
- S8. GitHub issue, "Reddit API credentials are no longer self-service" (secondary). https://github.com/jordanburke/reddit-mcp-server/issues/29
- S9. Reddit Help, *Pushshift Access Request* (excerpt). https://support.reddithelp.com/hc/en-us/articles/16470271632404-Pushshift-Access-Request
- S10. Reddit, Inc., *AB 587 Terms of Service Report H1 2024*, filed with the California AG (secondary copy). https://oag.ca.gov/sites/default/files/Reddit,%20Inc.%20-%20AB%20587%20Terms%20of%20Service%20Report%20(H1%202024).pdf/Reddit,%20Inc.%20-%20AB%20587%20Terms%20of%20Service%20Report%20(H1%202024).pdf
- S11. vorplabs, "Reddit Data API: no official MCP, OAuth required, and scraping is not a fallback" (secondary; source of the unconfirmed revision dates). https://vorplabs.com/agent-tools/reddit-data-api
- S12. The Hive Index, *About r/Minecraftbuilds* (secondary). https://thehiveindex.com/communities/r-minecraftbuilds/
- S13. GummySearch, r/Minecraftbuilds (secondary). https://gummysearch.com/r/Minecraftbuilds
- S14. The Hive Index, *About r/GTAV* (secondary). https://thehiveindex.com/communities/r-gtav/
- S15. GummySearch, r/GrandTheftAutoV_PC (secondary, stale). https://gummysearch.com/r/GrandTheftAutoV_PC/
- S16. The Hive Index, *About r/gtaonline* (secondary). https://thehiveindex.com/communities/r-gtaonline/
- S17. GummySearch, r/gtaonline (secondary). https://gummysearch.com/r/gtaonline/
- S18. fivemx.com, "How to find FiveM communities" (secondary, commercial). https://fivemx.com/blog/how-to-find-fivem-communities

Rule text for r/Minecraftbuilds was also visible in search results from unofficial Reddit front-end mirrors. Those mirrors were **not** opened or used, because using them would bypass Reddit's access controls (R6).
