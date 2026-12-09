# Search Strategy and Lexicon

Version 0.1 (draft, 2026-12-01). All queries and terms are **candidates**. They are tested in the pilot and changed only with an entry in `decisions.md`.

## 1. Principles

- Frame A queries never contain slowness terms. Frame B queries always do.
- Relevance of a video is judged from its content (I1–I5 in `protocol.md` §5), not from the query that found it.
- Each query is run daily for 14 days; every run is logged.

## 2. Video queries

### 2.1 Frame A (baseline)

| Game | Queries |
| ---- | ------- |
| RDR2 | `red dead redemption 2 review`, `rdr2 review`, `rdr2 first impressions`, `rdr2 gameplay`, `is rdr2 worth it`, `rdr2 in 2025` / `in 2026` |
| GTA VI | `gta 6 review`, `gta vi review`, `gta 6 first impressions`, `gta 6 gameplay`, `is gta 6 worth it` |
| Both | `rdr2 vs gta 6`, `gta 6 vs red dead redemption 2` |

For W1 and W2 (2018–2019), the API search is restricted with `publishedAfter` / `publishedBefore`.

### 2.2 Frame B (targeted)

| Game | Queries |
| ---- | ------- |
| RDR2 | `rdr2 slow`, `rdr2 pacing`, `rdr2 too realistic`, `rdr2 boring`, `rdr2 animations`, `rdr2 tedious`, `rdr2 faster animations mod`, `rdr2 fast travel` |
| GTA VI | `gta 6 slow`, `gta 6 pacing`, `gta 6 too realistic`, `gta 6 animations`, `gta 6 boring`, `gta 6 realism`, `gta 6 scooter bros` |
| Event | `gta 6 too fast rockstar`, `gta 6 slower than gta 5` (coverage of the 2026-10-29 interview) |

## 3. Comment lexicon

Comments are flagged at two levels. The machine-readable copy is `lexicon.json`.

### 3.1 Core term

`\bslow(er|est|ly|ness|s|ed|ing)?\b` and `slo+w` (elongated spelling), case-insensitive.

### 3.2 Extended terms (separate flag)

| Group | Terms |
| ----- | ----- |
| Pace | pace, pacing, paced, sluggish, molasses, drag, dragged, takes forever, so long |
| Burden | tedious, chore(s), grind, boring, padding, filler, busywork |
| Handling | clunky, heavy, weight(y), floaty, unresponsive, input lag/delay |
| Travel | fast travel, walking speed, walk(ing) in camp, horse whistle, ride/riding everywhere |
| Realism | realism, realistic, too real, simulator, sim |
| Acceptance | immersive, immersion, relaxing, chill, take my time, slow burn, savor |
| Performance | 30fps, 30 fps, frame rate, framerate, input latency |

### 3.3 Disambiguation (exclude or route)

| Sense | Example pattern | Action |
| ----- | --------------- | ------ |
| Media effect | slowed + reverb, slow-mo, slow motion, Dead Eye | exclude from slowness count; keep Dead Eye as a separate code if discussed as pacing |
| Connection | slow internet/download/upload/servers | exclude |
| Device performance | runs slow, slow on my PC/PS4 | **keep** → dimension `performance` |
| Story idiom | slow burn | **keep** → usually acceptance |
| Memes | "Arthur slowly walking", Dutch "I have a plan" | keep, code `meme = yes` |
| Non-game | slow song, slow day at work | exclude |

### 3.4 Pilot checks

1. Precision of the core term: 200 random core-flagged comments, manually judged.
2. Miss rate: 200 random comments flagged only by extended terms, judged for whether they discuss slowness. The share of real slowness talk that never uses "slow" is itself a finding (players may not call it "slow").
3. Record both results in `decisions.md` before freezing lexicon v1.

## 4. Optional Korean extension (T-3)

Candidate terms: 느리, 느려, 답답, 루즈, 지루, 노가다, 현실적, 사실적, 몰입, 힐링, 빠른 이동. Korean queries: `레데리2 리뷰`, `레데리2 후기`, `GTA6 리뷰`, `GTA6 후기`, plus `느림`, `답답` variants for Frame B.
