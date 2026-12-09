# Search Strategy (revised, v0.2)

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Status | **Candidate terms, untested.** Not a final query list. Nothing has been run. |
| Replaces | Search terms in `archive/gamefaqs_v1/gamefaqs_pilot_v1_2026-10-19.md` §4.2 (archived, not deleted) |
| Decisions | D-020, D-021; pending P-12, P-13, P-15 |

Each item is tagged **[Researcher]** (given in the 2026-10-19 brief), **[Assumption]** (agent inference, unverified), or **[V-index]** (seen in search-engine index entries for gamefaqs.gamespot.com; current state not verified).

## 1. Principles

1. **"freedom" is not a primary search term.** [Researcher] Players' freedom is approached indirectly through possibilities, constraints and modification practices.
2. **The query does not decide the dimension.** A query targets a dimension, but each thread's `theme_stratum` (A/B/C) is assigned at screening, **by what the discussion is about** (P-15).
3. **Search usefulness is not player interest.** Record how many relevant threads a query finds out of how many were viewed, to judge the *query*. Do not use it as a measure of what players care about.
4. **Same procedure for both games.** Same number of queries per cell, same screening cap, same window. Differences in yield are reported as feasibility results; they are not equalized by searching harder on one side.
5. **Test before expanding.** Every term below is a candidate. Keep or drop it based on relevance in the pilot, and log the change in `decisions.md`.

## 2. General keyword matrix [Researcher]

| Keyword category (`keyword_category`) | General keywords | Main dimension |
| ------------------------------------- | ---------------- | -------------- |
| possibilities | can you, can I, is it possible, things to do, wish I could | A |
| constraints | limitations, restrictions, can't, missing features, why can't | A |
| desired_changes | should add, I wish, would be cool if, feature request | A (sometimes C) |
| creation | build, create, design, customize, customization | B (and C via creator roles) |
| modification | mods, modding, modded, vanilla, custom content | B |
| player_agency | choice, playstyle, my own way, decide | C |

The "main dimension" column is a search heuristic only (see principle 2).

## 3. Game-specific vocabulary

### 3.1 Minecraft [Researcher terms; meanings are Assumption]

| Term | Likely sense | Edition notes [Assumption] | Main dimension |
| ---- | ------------ | -------------------------- | -------------- |
| building | Construction in-game | All | B / C |
| terraform, terraforming | Reshaping terrain | All | B |
| WorldEdit | Third-party world-editing tool | Java (mod/plugin) | B |
| Creative vs Survival | Game modes with different limits | All | A |
| datapacks | Vanilla-supported content customization | Java | B |
| vanilla vs modded | Unmodified vs modified game | Mostly Java; Bedrock uses add-ons | B |
| self-imposed challenges | Player-created rules | All | B / C |
| build limits | World height or size limits | All, values differ by version | A |

Additional candidates (agent proposal, **[Assumption]**, approval P-12): `add-ons`, `marketplace` (Bedrock customization), `realms`, `server`, `hardcore`.

### 3.2 GTA V, by environment [Researcher terms; environment mapping is Assumption]

| Term | GTA V single-player | GTA Online | FiveM | Main dimension |
| ---- | ------------------- | ---------- | ----- | -------------- |
| free roam | ✓ | ✓ | | A |
| mission restrictions | ✓ | ✓ | | A |
| GTA Creator | | ✓ (Rockstar's in-game tool) | | B |
| custom maps | ✓ (PC mods) | ✓ (Creator jobs) | ✓ | B |
| map editor | ✓ (PC mod tools) | | ✓ | B |
| FiveM | | | ✓ (third-party multiplayer framework, PC) | B / C |
| MLO | | | ✓ (custom interiors) | B |
| modding | ✓ (PC) | ✗ for gameplay: Online mods are usually cheating | ✓ | B |
| roleplay | ✓ (self-directed) | ✓ (informal) | ✓ (organized servers) | C / B |
| custom servers | | | ✓ | B / C |

Additional candidates (**[Assumption]**, P-12): `Rockstar Editor`, `Director Mode` (single-player creative tools), `passive mode`, `lobby`, `crew`, `mod menu` (only to *identify* the cheating sense).

## 4. Candidate queries by dimension and game

GameFAQs topic titles are short. Use **one or two words**, or one short phrase per search. [Assumption] Whether multi-word phrases or operators work in board search is **unverified**. Test it first (`gamefaqs_pilot.md` §3).

| Dimension | Minecraft | GTA V single-player | GTA Online | FiveM |
| --------- | --------- | ------------------- | ---------- | ----- |
| **A. Possibilities & constraints** | can I; is it possible; why can't; limit; build limit; creative; survival; missing; should add; wish | can I; is it possible; why can't; free roam; missions; restrictions; things to do; should add | can I; why can't; free roam; restrictions; missing; should add; wish | (none planned on GameFAQs; see `gamefaqs_pilot.md` §2.3) |
| **B. Player-driven practices** | mods; modded; vanilla; datapack; WorldEdit; terraform; build; custom; challenge | mods; modding; modded; map editor; custom; trainer | Creator; custom maps; custom races; create; jobs | FiveM; MLO; custom server; roleplay server |
| **C. Agency & co-authorship** | playstyle; my own way; own rules; builder; creator; my world | roleplay; playstyle; my own way; choice | roleplay; playstyle; creator; my own | roleplay |

Dimension C is expected to be **hard to reach by keyword**. Agency talk is likely to appear inside threads found through A and B queries. [Assumption] That is why dimension is assigned by content (principle 2). If the C cells stay empty after the pilot cap, report that rather than stretching the definition.

## 5. Disambiguating "mod" (record in `screening_log.mod_sense`)

| Sense | Signals | Status |
| ----- | ------- | ------ |
| `modification` | mod names, install, load order, Forge/Fabric, OpenIV, vanilla vs modded | Target sense |
| `moderation` | "the mods deleted / closed my topic", "ask the mods" | GameFAQs has a board named Ask the Mods [V-index]. Moderation use is likely frequent. [Assumption] |
| `cheating` | "modders" in lobbies, "mod menu", bans | Common in GTA Online talk. [Assumption] Relevant only if the topic discusses legitimacy or control (could be C), not as modification. |
| `vehicle_customization` | modding a car in the in-game shop | A GTA Online topic title in the index uses "mod" for car customization. [V-index] This is a **designed** possibility (A), not player modification (B). |
| `mixed` / `unclear` / `not_applicable` | — | — |

Rule: a topic is **not** relevant to dimension B just because it contains "mod". Screen by what the discussion is about.

## 6. Control term "freedom" (proposal, P-13)

To check the preliminary observation without making "freedom" a primary term: run `freedom` **once per board in the pilot** as `keyword_category = control_term`. Record results viewed and relevant found, exactly as for other queries. Threads it finds are screened under the same rules. The result is reported only as "how productive this term was as a search term", **not** as how often players talk about freedom.

## 7. Recording

- Every search → one row in `research/search_log.csv` (`theme_stratum`, `query`, `keyword_category`, board, settings). Searches with zero relevant results are recorded too.
- Every opened candidate → one row in `research/screening_log.csv`.
- Query changes after the pilot → `decisions.md`.

## 8. Not verified

- How GameFAQs board search matches queries (title only or full text, phrases, operators, date filters).
- Whether the game-specific terms occur on GameFAQs at all in the 2023–2026 window.
- All "likely sense" and edition/environment mappings in §3.
