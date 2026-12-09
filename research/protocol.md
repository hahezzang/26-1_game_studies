# Protocol: YouTube Discourse on Slowness in RDR2 and GTA VI

| Field | Value |
| ----- | ----- |
| Version | 0.1 (agent-written, approved by researcher 2026-12-01, D-035) |
| Status | Approved. Creator speech layer by local ASR (D-036), replacing the manual-notes option in §4. |
| Related | Topic 6 survey; related works in `related_works.md` |

---

## 1. Purpose and research questions

### 1.1 Why YouTube

The Topic 6 survey has three known weaknesses (`related_works.md` §4). YouTube data can address each of them partly. It does not replace the survey.

| Survey weakness | What the YouTube stream adds |
| --------------- | ---------------------------- |
| **Exposure asymmetry.** RDR2 respondents look back over years; GTA VI respondents answer in the launch window. | Comments carry a publication time. RDR2 **launch-window** comments (Oct–Dec 2018) can be compared with GTA VI launch-window comments (Nov 2026 onward) under matched conditions. |
| **Q3 tipping point is retrospective** (recall bias). | Comments written at the time ("gave up in chapter 2", "hated it at first, love it now") are contemporaneous statements about turning points. |
| **Q4 asks players about developer intent.** | We can test whether the developers' framing (Nelson via Edge/Kotaku, 2026-10-29: slower pace needed for fidelity) appears in GTA VI discourse **after** it was published, compared with before. This addresses the realism-tax vs aesthetic-choice tension directly. |

### 1.2 Research questions

**YRQ (main, draft):** How do YouTube creators and commenters talk about slowness in RDR2 and GTA VI, and how do they justify, accept or reject it?

| ID | Sub-question | Survey link |
| -- | ------------ | ----------- |
| Y1 | Which dimensions of slowness do people name (animation, travel, clock, story downtime, chores, performance)? | Q1 |
| Y2 | How is slowness evaluated, and is it tied to setting or genre (western vs urban crime)? | Q2 |
| Y3 | At what point in play do evaluations turn, and in which direction? | Q3 |
| Y4 | What do people think slowness is for (realism/fidelity, setting fit, immersion, relaxation, monetization, technical limits)? Does the developers' fidelity framing spread after 2026-10-29? | Q4 |

### 1.3 Scope conditions

- Findings describe **YouTube discourse**, not players. Commenters include people who have not played (GTA VI is console-only and was released 12 days before this draft).
- **Creators** (video speech) and **commenters** are analysed separately and never pooled.
- Language: English (default). Korean is an optional extension (T-3).

---

## 2. Sampling frames

Searching for "slow" selects videos on the outcome. The design therefore uses two frames with different jobs.

### Frame A — baseline (prevalence claims)

- Video queries **without** slowness terms: reviews, first impressions, gameplay, "worth it", "RDR2 vs GTA 6" (`search_strategy.md` §2.1).
- All comments of included videos are collected, then flagged with the lexicon.
- **Only Frame A supports rates** ("slow mentions per 1,000 comments").

### Frame B — targeted (depth)

- Video queries **with** slowness terms: slow, pacing, too realistic, boring, animations; plus mod and guide videos that try to remove slowness (e.g. RDR2 PC faster-animation mods, fast-travel guides) (`search_strategy.md` §2.2).
- Used for qualitative analysis of arguments and justifications. **No rates from Frame B.**

### Common search rules

- Each query is run once a day for 14 days; results are pooled (search ranking changes over time: Rieder et al. 2018; Moe 2019).
- Every search is logged (query, UTC time, frame, game, result count) before screening.

---

## 3. Time windows

| Game | Window | Dates | Note |
| ---- | ------ | ----- | ---- |
| RDR2 | W1 console launch | 2018-10-26 to 2018-12-31 | Matched with GTA VI W5 |
| RDR2 | W2 PC launch | 2019-11-05 to 2019-12-31 | Mods and performance discourse |
| RDR2 | W3 retrospective | 2023-01-01 to 2026-11-18 | "RDR2 in 202x" videos; pre-GTA VI comparison |
| GTA VI | W4 pre-release | trailer 1 (2023-12-05), trailer 2 (2025-05-06), to 2026-11-18 | Split at **2026-10-29** (Nelson/Edge interview) |
| GTA VI | W5 launch | 2026-11-19 onward | Snapshot now, again at +4 and +12 weeks (T-6) |

Windows are applied to **comment publication time**, not only to video upload time. A 2018 RDR2 video keeps receiving comments in 2025; those comments belong to W3.

Comparison videos ("RDR2 vs GTA 6") are labelled `game = both` and analysed as a separate cell.

---

## 4. Units and layers

| Layer | Unit | Content | Candidate route |
| ----- | ---- | ------- | --------------- |
| Video metadata | video | title, description, upload date, duration, view/like/comment counts, channel subscriber count | YouTube Data API v3 `videos.list` |
| Creator speech | video | spoken content | **Open (T-2).** API caption download requires the video owner's authorization. Alternatives: manual viewing notes for Frame B videos, or another route if approved. |
| Commenter discourse | comment (top-level and reply) | text, publication and edit time, like count, reply depth | Data API v3 `commentThreads.list` / `comments.list` |

Analysis unit for coding: **one slowness mention** (a comment can hold more than one; split only when two mentions get different codes).

---

## 5. Inclusion and exclusion criteria (videos)

| ID | Criterion |
| -- | --------- |
| I1 | Mainly about RDR2 (story or Red Dead Online), GTA VI, or a comparison of the two. RDR1 and GTA V alone are excluded. |
| I2 | Long-form: duration ≥ 4 min and not vertical. |
| I3 | English speech or English title (T-3 for Korean). |
| I4 | Public, comments enabled. |
| I5 | Found by a logged query in Frame A or B. |
| E1 | Shorts, music, trailer re-uploads without commentary. |
| E2 | Duplicate or re-upload of an included video. |
| E3 | Live-stream VODs over 3 h: kept but labelled `format = stream` (T-8). |

Each video gets: `frame`, `game`, `window`, `video_type` (review / essay-critique / gameplay-letsplay / guide / mod / news / comparison / other).

---

## 6. Sample size

Pilot (after the gate opens):
- Per game: Frame A 10 videos + Frame B 10 videos = 40 videos, all comments.
- The pilot measures: comments per video (GTA VI review videos may have tens of thousands), lexicon precision, the share of slowness talk the word "slow" misses, and how many 2018 launch-window comments still exist.

Main sample: set after the pilot (T-7). Planning cap: ≤ 60 Frame A videos per game × window, ≤ 30 Frame B videos per game.

---

## 7. Analysis

1. **Prevalence (Frame A only).** Slowness mentions per 1,000 comments and the valence split, by game × window × video type. Main contrast: RDR2 W1 vs GTA VI W5.
2. **Lexical contrast.** Keyword-in-context for "slow"; collocates of slowness terms in RDR2 vs GTA VI with log-odds and an informative Dirichlet prior (Monroe, Colaresi & Quinn 2008).
3. **Framing diffusion (Y4).** Share of realism/fidelity justifications in GTA VI comments before vs after 2026-10-29, and in RDR2 comments over the same calendar period as a reference.
4. **Qualitative discourse analysis.** Frame B comments and creator speech: a stratified sample of 300–500 mentions per game, coded with `codebook.md`, with memos.
5. **Model-assisted coding (optional, T-4).** Only if the instructor and course rules allow it. Two human coders code a gold set (≥ 200 mentions) first; agreement (κ) is reported; model codes stay as suggestions until checked.

Comment like counts are reported as visibility, not as agreement or representativeness.

---

## 8. Validity threats

| Threat | Handling |
| ------ | -------- |
| Selection on the outcome | Rates only from Frame A (§2). |
| Comment ordering | Collect all comments when feasible. If capped, use time order and record the cap. Do not rely on "top" order alone; it favours jokes and memes. |
| Survival bias | 2018 comments are those still present after deletion and moderation. Record `retrieved_utc` for every row. |
| Commenters ≠ players | Code speaker status (played / watching only / unclear). |
| Polysemy of "slow" | Lexicon disambiguation and a manual precision check (`search_strategy.md` §3). |
| Memes, copypasta, bots, spoilers | Deduplicate normalized text; flag copypasta; keep jokes but code them (irony is data). |
| Event priming | The 2026-10-29 interview and its news coverage introduced the "slower than GTA V" framing; treated as an event, not noise (§7.3). |
| Early-chapter exposure for GTA VI | Re-snapshot at +4 and +12 weeks; code stated progress (chapter, hours). |

---

## 9. Ethics and data handling

- Public data. Still: no usernames or channel IDs of commenters in shared files; pseudonymous IDs only. Any mapping stays in `data/private/`.
- Quotations in write-ups are paraphrased when the exact text could be searched back to a person.
- YouTube API Services Terms and Developer Policies apply to API data, including storage and refresh limits. **The exact retention rule must be confirmed and recorded before collection (gate item G-2).**
- IRB: confirm whether the course project needs a KAIST IRB exemption (T-5).
- Raw data is git-ignored and not shared outside the team.

---

## 10. Phases

1. Design approval (this document, T-1 to T-9).
2. Gate items G-1 to G-5 done → pilot collection (§6).
3. Pilot report → lexicon v1, codebook v1 frozen, main sample size.
4. Main collection and GTA VI re-snapshots.
5. Coding, analysis, integration with survey results.

## References used in this protocol

- Rieder, B., Matamoros-Fernández, A., & Coromina, Ò. (2018). From ranking algorithms to "ranking cultures". *Convergence*, 24(1). https://doi.org/10.1177/1354856517736982
- Moe, H. (2019). Comparing platform "ranking cultures" across languages. *Social Media + Society*, 5(1). https://doi.org/10.1177/2056305118817038
- Monroe, B. L., Colaresi, M. P., & Quinn, K. M. (2008). Fightin' words. *Political Analysis*, 16(4), 372–403. https://doi.org/10.1093/pan/mpn018
- Topic 6 theory sources: see `related_works.md`.
