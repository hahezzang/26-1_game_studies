# Coding guide: voluntariness (V / I / F) and context of slowness — v0.1 (2026-12-08)

Purpose: answer the professor's feedback ("emotions/reactions/meanings could change due to the context — which
contexts?") with the team's proposed criterion, voluntary vs involuntary. Rationale and literature:
`voluntariness_context.md`. This guide is used by human coders **and** pasted into the LLM prompt
(`scripts/vif/02_llm_code.py`), so humans and model apply the same rules.

## Unit
One YouTube comment (GTA V / RDR2 slowness mentions; Korean RP-server comments) or one 60-second transcript window
(RP VODs). Code what the unit says about **slow, long, repetitive or waiting time in the game**.

## Fields

**about_slow** — `yes` if the unit talks about time, pace, waiting, travel, repetition or slowness *of play*.
`no` for other senses (slow internet, slowed+reverb song, slow-mo clip, a slow car being reviewed as a car spec, fan waiting for the next video).
If `no`, the remaining fields are `none`.

**object** — what is slow: `travel` (moving through the world, horses, cars, taxis, fast travel), `animation`
(animations, controls, looting), `chores` (eating, camp, upkeep, cleaning), `story` (mission/chapter pacing),
`grind` (earning money/items by repetition, jobs, 노가다), `waiting` (queues, timers, respawn, waiting for other players/roles),
`duty` (work done because of an RP role: police call-outs, EMS, taxi service), `other`.

**structure** — the design-level status of that activity, judged from game knowledge, not from the speaker's mood:
- `V` voluntary: can be skipped with nothing lost (free roam, cruising, fishing for fun, sightseeing).
- `I` instrumental: optional in principle but needed for progress, money, upgrades or group goals (grinding, hunting for satchels, RP jobs to fund a gang/business).
- `F` forced: cannot be skipped; set by the game, the server or another role (travel between story missions, unskippable animations, respawn timers, queues, mandatory duty).
- `U` cannot tell.

**stance** — how the *speaker* frames their own engagement:
- `V` presents it as chosen or enjoyed for itself ("I like to just ride", "I spend hours fishing", "놀러 감").
- `I` presents it as a means to an end ("had to grind to afford…", "돈 벌려고").
- `F` presents it as imposed ("you have to", "forced", "can't skip", "억지로", "해야 돼서").
- `none` no stance expressed (e.g. third-person description, joke).

**social** — `together` (doing/waiting with others, crew, party), `alone`, `unknown`.

**valence** — the speaker's evaluation of the slow time: `positive`, `negative`, `mixed`, `neutral`.
(Discrete emotions come from separate classifiers: GoEmotions for English, KOTE for Korean.)

## Decision rules
1. Structure and stance are coded **independently**. Mismatches are kept (e.g. structure F, stance V: "I love the slow animations").
2. If several activities are mentioned, code the one the evaluation is about.
3. Sarcasm: code the intended meaning ("great, another 5 minute ride 🙄" = stance F, negative).
4. Viewers commenting on a streamer: code the streamer's activity for structure, the commenter's framing for stance.

## Reliability
200 units stratified by game × lexicon cue are double-coded by two team members (`data/coded/vif_human_sample.csv`).
Report Cohen's κ for structure, stance, valence, and human–LLM agreement on the same items. Until then all LLM codes are provisional.
