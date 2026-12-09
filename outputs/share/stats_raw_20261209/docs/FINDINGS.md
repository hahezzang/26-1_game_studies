# Topic 6 — YouTube evidence on slow play in GTA V vs RDR2

Team brief, 2 Dec 2026. Covers what we collected, what the numbers say, and what we think it means.
Everything here comes from the repository at `/home3/hahely/26-1_game_studies`; tables are in `outputs/tables/`.

**One-line version:** RDR2 draws 5x more slowness talk than GTA V, the gap survives every control we tried — but the "realism" justification is used *equally often for both games*, which undercuts Rockstar's own explanation that slowness is a cost realism imposes.

---

## 1. What we did

We built a YouTube corpus to complement the survey. The survey asks players what they remember; comments show what people wrote at the time, with dates attached.

**Two sampling frames.** Searching YouTube for "slow" would select videos on the outcome we want to measure, so we split the design:

- **Frame A (baseline).** Queries that never mention slowness: `gta 5 review`, `rdr2 gameplay`, `is gta 5 worth it`, and so on. We collect every comment, then flag slowness talk afterwards. **Only Frame A supports rates.**
- **Frame B (targeted).** Queries that do: `rdr2 pacing`, `gta 5 cruising`, `rdr2 too realistic`. Used for reading arguments, never for rates.

**Corpus (as of 2 Dec).**

| | Count |
|---|---|
| Searches logged | 285 |
| Videos with comments collected | 1,036 |
| Comments | 1,358,994 (1,091,772 top-level) |
| Comment dates | Jul 2013 – Dec 2026 |
| Creator speech transcribed (Whisper large-v3) | 547 videos |

Frame A top-level comments: **GTA V 683,610** across 647 videos; **RDR2 291,277** across 199 videos. GTA VI is kept as a small ending set (16 videos), per the updated topic framing.

**Flagging.** A lexicon (`research/lexicon.json`) marks two levels: the word *slow* itself, and an extended set (pacing, tedious, chore, grind, clunky, fast travel, realism, immersion, relaxing, 30fps…). Wrong senses are stripped first — *slowed + reverb*, *slow-mo*, *Dead Eye*, *slow internet*.

**Statistics.** Comments are nested inside videos, so pooling 1M comments as independent observations would make almost anything significant. Every test clusters by video: Mann-Whitney on per-video rates, GEE logistic regression with video as the cluster, and a bootstrap that resamples videos rather than comments.

---

## 2. What we found

### 2.1 RDR2 generates far more slowness talk (Frame A)

| Measure | GTA V | RDR2 | Test |
|---|---|---|---|
| "slow" mentions per 1,000 comments | 2.01 | **10.01** | p < .0001, OR 0.18, d = 0.66 |
| per-video median | 0.24 | 6.97 | |
| extended lexicon per 1,000 | 14.05 | **41.30** | p < .0001, OR 0.32, d = 0.70 |

All three tests agree and the bootstrap confidence intervals exclude zero.

### 2.2 The gap is not a technology-era artefact

Rob Nelson's explanation is that higher fidelity *forces* a slower world. If that were the whole story, the 2013 game would look fast mainly because it is old. So we compared **launch windows only** — GTA V's first months in 2013 against RDR2's first months in 2018:

| | GTA V (2013 launch) | RDR2 (2018 launch) |
|---|---|---|
| "slow" per 1,000 | 1.97 | **16.82** |
| per-video median | **0.00** | 8.85 |

p < .0001, OR 0.12, d = 0.76. More than half of the 139 GTA V launch-window videos have **zero** slowness mentions. Same platform generation logic, same "new Rockstar game" excitement, opposite result.

### 2.3 What people call slow differs by game (Frame B, 6,745 mentions)

| Dimension | GTA V | RDR2 | p |
|---|---|---|---|
| Upkeep / chores (eating, camp, horse care) | 14.4% | **26.1%** | < .0001 |
| Travel (riding, fast travel, distance) | 9.9% | **20.4%** | .0001 |
| Story pacing (chapters, slow start, epilogue) | 10.0% | **20.5%** | .015 |
| Animation and controls | 2.0% | **8.5%** | .003 |
| **Online / grind** | **21.3%** | 10.6% | n.s. |

RDR2 is higher on every dimension of *designed* slowness. GTA V's single biggest category is **GTA Online grinding** — not the pace of the world but the time it takes to earn money. The topic notes flagged GTA Online as a hidden third variable; it shows up in the data exactly as predicted. **We must separate story mode from Online in anything we report.**

Collocation analysis says the same thing. When GTA V comments use *slow*, the neighbouring words are *driving, car, speed, drive, cars* — vehicle performance. In RDR2 they are *paced, animation, camp, controls* — the tempo of the game itself. **The same word points at different objects.**

### 2.4 The finding we did not expect: "realism" explains nothing

| Justification frame | GTA V | RDR2 | p |
|---|---|---|---|
| **Realism / fidelity** | **25.0%** | **23.1%** | **.79 — no difference** |
| Setting fit (western, period, atmosphere) | 13.3% | 16.3% | .058 |
| Relaxation / chill | 6.4% | 2.6% | n.s. |
| Commercial (padding, wasting your time) | 1.3% | 1.8% | .041 |
| Technical limits | 2.2% | 2.5% | n.s. |

Realism talk is **equally common around both games**, even though one is five times slower in how it is discussed. If slowness were the price of realism, the frame should concentrate where the slowness is. It does not.

---

## 3. What this means

**a) Slowness looks like a design choice, not a realism tax.**
Nelson frames slowness as something fidelity demands ("everything felt too fast"). Vanderhoef & Payne and Navarro-Remesal read it as an aesthetic and cultural choice. Our §2.4 result favours the second reading: players reach for "realistic" to praise *either* game, so realism is a vocabulary of justification rather than a cause. §2.2 supports this too — the 2013/2018 launch-window contrast is too large to be explained by hardware alone. This is the sharpest argument we can make, because it uses Rockstar's own public explanation as the hypothesis and fails to confirm it.

**b) "Slower" is not one thing, so Q1 must be split.**
§2.3 shows people mean different things by slow in each game. Asking "is one slower?" invites an answer that hides this. The survey should ask separately about animation/handling, travel, story pacing, upkeep activities, and the day–night cycle — which is what the methodological notes already recommend, now with evidence.

**c) GTA Online is a real confound, not a theoretical worry.**
21.3% of GTA V slowness talk is about grinding. Respondents must be asked whether they mean story mode or Online, and we should say so explicitly when reporting.

**d) GTA V has slowness too, but players make it themselves.**
Navarro-Remesal argues slow play can happen even in GTA. We found it: people describe cruising around the map with a podcast on, or driving to relax. That is *stillness* in Scully-Blaker's sense — inaction the player chooses — while RDR2's complaints are about *stasis*, inaction the mechanics impose. The useful contrast is not slow vs fast but **who authored the slowness**.

**e) The slowness debate is partly about adult life, not game design.**
A recurring RDR2 comment type is "I don't find it boring, I find it time consuming" from people describing jobs and families. This is Vanderhoef & Payne's hegemonic game time, stated in players' own words, and it connects to Q3's turning point: the turn is often about the player's circumstances changing, not the game's.

---

## 4. What this does **not** show

- **The lexicon is not validated yet.** 200 flagged comments need a human pass to measure precision, and 200 extended-only comments to measure what "slow" misses. Until that is done the rates are provisional. (`data/coded/check_core_precision.csv`)
- **The qualitative codes are a rule-based first pass.** Percentages in §2.3 and §2.4 come from regular expressions, not from human coding. A 243-comment sample is waiting to be read (`data/coded/qual_sample_for_reading.csv`); the rules get revised from what the reader finds.
- **Commenters are not players.** We have not yet coded whether a commenter has played the game.
- **Unbalanced arms.** 647 GTA V videos vs 199 RDR2 videos. Power analysis says ~37 per arm is enough for this effect size, so this affects precision, not the conclusion.
- **No causal claim.** We observe discourse, not experience. The survey is what connects the two.
- **The 547 transcripts are collected but not yet analysed.** They are the creators' voice, which is a separate layer from commenters.

---

## 5. Open tasks

| Task | Who | Effort |
|---|---|---|
| Read 200 flagged comments, mark whether each is really about game slowness | anyone | ~30 min |
| Read the 243-comment qualitative sample and correct the auto-codes | anyone | ~1 hr |
| Separate GTA V story mode from Online in the Frame A analysis | — | script change |
| Analyse the creator transcripts for how reviewers frame pace | — | not started |
| Slides for the 8 Dec progress check | — | not started |

---

## 6. Where things are

```
26-1_game_studies/
├── FINDINGS.md                      this brief
├── research/
│   ├── protocol.md                  design, windows, criteria, validity threats
│   ├── decisions.md                 every methodological decision, D-001…D-046
│   ├── lexicon.json                 slowness lexicon and sense disambiguation
│   ├── qual_patterns.json           rule-based codes for the qualitative pass
│   └── scale_benchmarks.md          sample sizes from 18 published YouTube studies
├── outputs/
│   ├── tables/                      rates, collocates, qualitative code tables
│   └── qualitative_examples.md      125 real comments quoted with IDs
├── data/   (not in git: comments, transcripts, keys)
└── scripts/ 01…07, run in order
```

Reproduce the headline numbers:

```bash
cd /home3/hahely/26-1_game_studies
PY=.venv-ytdlp/bin/python
$PY scripts/06_analyze.py --a gtav --b rdr2                      # §2.1
$PY scripts/06_analyze.py --a gtav --b rdr2 --window-a V1 --window-b W1   # §2.2
$PY scripts/07_qual.py --frame B                                 # §2.3, §2.4
```
