# Community Sources: Evaluation

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Current choice | **ResetEra (primary), NeoGAF (backup)**, chosen by the researcher (D-025) |
| Basis | Agent checks on 2026-10-19; earlier reports in `archive/` |

Labels used below:
- **[Read]**: page fetched and read by the agent.
- **[Excerpt]**: official page known only from search-engine excerpts.
- **[Index]**: search-engine index entries (titles, URLs, age metadata). Index hit counts are **not** evidence of community activity.
- **[Assumption]**: agent inference, not checked.

## 1. Criteria

| # | Criterion | Why it matters |
| - | --------- | -------------- |
| K1 | Permitted access for research reading; rules on excerpts and automation | Protocol §6 collection gate |
| K2 | Both games present under the **same** platform conditions | Comparison of Minecraft vs GTA V without platform-culture confounds |
| K3 | Relevant discussion in Oct 2023–Oct 2026 | Sampling window (D-011) |
| K4 | Substantive multi-party replies | Unit of analysis is the discussion thread (protocol §2.2) |
| K5 | Usable search and filtering | Reproducible sampling |
| K6 | Distinguishable GTA V environments (single-player / Online / FiveM) | D-008 |
| K7 | No dependency on approval programmes with uncertain timelines | Course timeline |

## 2. Summary

| Criterion | Reddit | GameFAQs | ResetEra | NeoGAF |
| --------- | ------ | -------- | -------- | ------ |
| K1 Access | Reddit names Reddit for Researchers as the **only** authorized research route; API use for research is a violation [Excerpt] | Fandom terms: licence for "personal, non-commercial viewing"; scraping and copying/storing restricted [Excerpt] | Terms (rev. 2021-10-19) **read in full**: bars automated systems except "standard search engine or Internet browser usage", systematic retrieval, and collecting usernames; content is copyrighted; reproduction only as fair use or with written permission [Read]. robots.txt blocks several AI crawlers and `/search/` [Read] | Terms page refused the agent (HTTP 403). **Not verified** |
| K2 Same platform conditions | Separate game subreddits (different cultures) | Separate per-game, per-platform boards | **One general gaming forum**: both games are discussed in the same forum sections by the same member base [Assumption, consistent with Index] | General forum like ResetEra [Assumption] |
| K3 Recent discussion | Not checked (route closed) | Index hits mostly 2011–2016; recent activity unclear [Index] | In-window leads found for both games; see `resetera_candidates.csv` [Index] | Index hits for GTA modding mostly 2015–2017; none for Minecraft [Index] |
| K4 Replies | — | Unknown | Several leads span multiple pages (`/page-3`, `/page-4` URLs) [Index] | Some multi-page GTA threads (2015–2017) [Index] |
| K5 Search | — | Board topic search (behaviour unverified) | On-site search behaviour for guests **unverified**; members complain it is unreliable; Google suggested as alternative [Index, user posts]. `/search/` is disallowed for crawlers [Read] | Unverified |
| K6 GTA environments | Separate subreddits | Separate GTA V / GTA Online boards; FiveM absent | Environments are mixed within threads; FiveM is present (RP / FiveM news threads) [Index] | FiveM present in older threads [Index] |
| K7 Approval dependency | RFR approval (sponsor, IRB letter, unknown wait) | None beyond instructor guidance | None beyond instructor guidance | Unknown |

## 3. Why ResetEra is currently preferred

1. **Single general forum.** Both games are discussed in the same space, by largely the same users, under the same moderation rules. Reddit and GameFAQs instead pair a Minecraft community with a separate GTA community, each with its own culture. *Caveat:* the same forum does not guarantee comparable samples. See §4.
2. **Terms readable and explicit.** The agent could read the full ResetEra terms. Reading in a standard browser is expressly carved out from the ban on automated systems [Read]. Reddit and GameFAQs terms could only be seen as excerpts.
3. **In-window candidates exist for both games**, including all six leads from the researcher's preliminary exploration (`resetera_candidates.csv`).
4. **FiveM is discussed**, which GameFAQs lacked.
5. **No approval programme** is needed, unlike Reddit for Researchers.

## 4. Known limitations of ResetEra

- **General forum ≠ two game communities.** Threads are started by a general gaming audience, many of them as reactions to news. The sample therefore reflects *how a general enthusiast forum talks about* each game, not each game's dedicated player community. This must be stated as a scope condition in the write-up (P-19).
- **Asymmetry in what is discussed.** [Index, weak] GTA leads outnumber Minecraft leads, and many GTA leads are reactions to Rockstar or Take-Two policy news. Minecraft player-initiated discussion threads were rare among the leads (`resetera_pilot.md` §5).
- **Cross-game threads.** Much modding talk sits in general threads ("mods you enjoyed more than the original game") rather than game-specific ones. Whether to count them is decision P-20.
- **Search.** Guest access to on-site search is unverified. If manual search goes through an external search engine, its ranking shapes the sample. Record `discovery_route`.
- **Excerpts.** Content is copyrighted. The terms allow only fair use or written authorization [Read]. Keeping verbatim excerpts needs instructor guidance (P-2).
- **LLM use.** Uploading members' posts to an external LLM would reproduce copyrighted content and is not authorized by the terms. Not permitted unless clarified (P-9).

## 5. NeoGAF (backup)

- Terms not readable by the agent (HTTP 403). They must be read manually before any use.
- Index results for GTA modding and FiveM were from about 2015–2017, with **no** Minecraft hits [Index]. This does not show the current forum lacks such threads, but it gives no reason to expect NeoGAF to solve ResetEra's Minecraft scarcity.
- Evaluate it with the same criteria K1–K7 only if the recommendation becomes **Switch**.

## 6. Earlier evaluations (archived)

- Reddit: `archive/reddit/collection_feasibility.md`
- GameFAQs: `archive/gamefaqs_v1/`, `archive/gamefaqs_v2/`

## 7. Sources

- ResetEra Terms and rules [Read]: https://www.resetera.com/help/terms/
- ResetEra robots.txt [Read]: https://www.resetera.com/robots.txt
- ResetEra Privacy policy (not read): https://www.resetera.com/help/privacy-policy/
- ResetEra member threads on search (user posts, ~2019–2022) [Index]: https://www.resetera.com/threads/does-anyone-elses-resetera-search-function-give-you-a-stroke.421580/, https://www.resetera.com/threads/how-does-one-search-within-a-thread.127399/
- NeoGAF terms (refused, 403): https://www.neogaf.com/help/terms/
- NeoGAF index examples [Index]: https://www.neogaf.com/threads/gta-v-modding-thread.1031110/page-11, https://neogaf.com/threads/gta-v-modders-behind-fivem-mp-mod-banned-by-rockstar.1094514/
- Candidate leads: `research/resetera_candidates.csv`
