# Search Strategy (v0.3, ResetEra)

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Status | **Candidate terms.** The agent ran search-engine queries to find leads (§6). No on-site ResetEra search was run. |
| Replaces | v0.2 (GameFAQs procedures), archived at `archive/gamefaqs_v2/search_strategy_v0.2_gamefaqs.md`. The keyword logic carries over. |
| Decisions | D-021, D-026; pending P-13, P-15, P-19 to P-22 |

## 1. Principles

1. **"freedom" is a supplementary control term only** (D-026). It is not used for sampling.
2. **Relevance comes from the discussion, not the keyword.** A thread is screened by what its posts discuss. A keyword hit alone is never enough.
3. **Dimension by content, possibly several** (P-15). `dimensions` lists all that apply. `theme_stratum` is the one cell the thread counts toward.
4. **Same procedure for both games.**
   - Same window (2023-10-01 to 2026-10-31).
   - Same number of queries per cell.
   - Same screening cap.
   - Same discovery routes.
   Differences in yield are reported, not evened out by extra effort on one side.
5. **Search-engine result counts are not activity.** Neither are lead counts.
6. **Modding is not assumed to target constraints.** It may serve creativity, challenge, immersion, aesthetics, preservation, or community participation.

## 2. ResetEra keyword matrix [researcher terms, 2026-10-19]

| Dimension | Minecraft | GTA V |
| --------- | --------- | ----- |
| **A. Possibilities & constraints** | limitations; building limits; Creative vs Survival; missing features; wish I could | open world; free roam; mission restrictions; missing features; wish I could |
| **B. Player-driven practices** | mods; modpacks; WorldEdit; custom builds; datapacks | GTA mods; Creator; custom maps; FiveM; MLO |
| **C. Agency & co-authorship** | player-created worlds; own rules; builders; custom servers | roleplay; custom servers; mod creators; player-created content |
| Control (all cells) | freedom | freedom |

General modifiers from v0.2 can be combined with these:
- possibilities: can you, is it possible
- constraints: why can't, restrictions
- desired changes: should add, I wish

Additional terms suggested by the leads (agent proposal, P-12):

| Term | Origin |
| ---- | ------ |
| `EULA`, `server`, `anarchy` (Minecraft) | Lead RM-02, RM-05 |
| `Vibrant Visuals`, `Java`, `Bedrock` (Minecraft) | Lead RM-06 |
| `Liberty City`, `modding guidelines`, `nopixel`, `RP`, `Cfx` (GTA) | Leads RG-01 to RG-04 |
| `story mode`, `sandbox` (GTA) | Lead RG-06 |

## 3. Distinguishing "mod" and customization

Record in `screening_log.mod_sense`.

| Sense | ResetEra signals | Code relevance |
| ----- | ---------------- | -------------- |
| `modification` | mod names, Nexus, OpenIV, FiveM scripts, modpacks, WorldEdit | B |
| `moderation` | forum moderators, "modded" thread titles, **server chat moderation** (e.g. lead RM-05) | Not B. Server moderation can be C (control over servers). |
| `cheating` | mod menus, "modders" in GTA Online lobbies, bans | Not B. May be C (legitimacy and control) |
| `vehicle_customization` | GTA car customization | A (designed customization) |

**Ordinary in-game customization** also counts as A, not B. Examples: Creative mode, skins, character creator, GTA Online Creator used as designed. GTA Online Creator sits on the boundary: a designed tool used for player-made content. Code it as both A and B where relevant (codebook proposal R1).

## 4. GTA V environments in ResetEra threads

| Label | Use when the discussion is about |
| ----- | -------------------------------- |
| GTA V single-player | Story mode, single-player mods (e.g. the Liberty City port) |
| GTA Online | Rockstar's online mode, including Creator jobs |
| FiveM | Cfx.re / FiveM servers, RP servers built on them |
| GTA V mixed | More than one of the above, substantively |

Since August 2023, Cfx.re (FiveM) has been part of Rockstar, according to lead thread 752110 [Index] and background knowledge. A 2026 thread title calls nopixel V a "GTA Online RP Mode" (lead RG-04) [Index]. **The FiveM / GTA Online boundary may therefore be blurring.** Label by what the thread discusses, and record ambiguity in `bias_note` (P-21).

## 5. Discovery routes (choose before the pilot)

| Route | Status | Bias to record |
| ----- | ------ | -------------- |
| `site_search`: ResetEra's own search, in a browser | Allowed (browser use). **Guest access unverified**; members call it unreliable [Index] | Search ranking and logic unknown |
| `external_search_engine`: e.g. a `site:resetera.com <term>` query in a browser | Allowed: the terms exempt standard search-engine use [Read] | Engine ranking favours popular or old pages; coverage incomplete |
| `forum_browsing`: thread lists in Gaming Forum and related sections, in a browser | Allowed (browser use) | Recency-ordered; labour-intensive |
| `thread_link`: following a link inside an included thread | Allowed | Snowball bias |

Recommendation (P-22): use the same primary route for both games, and log the route for every search.

## 6. Agent lead discovery (2026-10-19, search engine only)

Queries the agent ran, all restricted to resetera.com through the search tool. **No ResetEra thread page was opened.**
1. Minecraft modded landscapes mods creativity thread
2. Liberty City mod GTA Rockstar Take-Two thread
3. Minecraft server rules modpacks WorldEdit datapacks discussion 2024 2025 (no relevant results)
4. GTA Online Creator player-created content FiveM roleplay thread 2024 2025
5. Minecraft limitations Creative Survival missing features what Minecraft should add
6. Minecraft builders own rules server community hardcore SMP thread
7. GTA V open world free roam missions restrictive single player mods Enhanced PC thread
8. Rockstar modding guidelines 2026 Liberty City Preservation Project GTA V mod
9. GTA Online Creator custom jobs player-created content Rockstar Creator Platform thread
10. Minecraft freedom sandbox thread (control)
11. GTA V freedom thread (control)
12. Minecraft OT community thread update 2025 2026 Java Bedrock
13. Minecraft Java performance modding tools Fabric Forge shaders technical limitations Bedrock add-ons Marketplace

These were exploratory and not balanced across games (7 Minecraft-led, 6 GTA-led). They are **not** pilot searches and are not entered in `search_log.csv`. Leads are listed in `resetera_candidates.csv`.

## 7. Not verified

- Guest access to ResetEra search, and its matching behaviour.
- How the forum sections are organised (which sections hold Minecraft and GTA threads).
- All leads' dates, reply depth and relevance (`resetera_pilot.md`).
