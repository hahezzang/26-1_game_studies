# Voluntariness and the emotion of slow time — first pass (2026-12-08)

Plan and literature: `research/voluntariness_context.md`. Coding rules: `research/coding_guide_vif.md`.
Scripts: `scripts/vif/01–05`. **All codes are LLM-assisted (Qwen3-32B-AWQ, temperature 0) and provisional until the
302-item human double-coding (`data/coded/vif_human_sample.csv`) is done.**

## Data
| Layer | Units | About slowness (LLM) |
|---|---|---|
| GTA V / RDR2 YouTube comments with slowness lexicon hits | 38,165 | 17,234 (45 %) |
| Korean RP-server YouTube comments with RP lexicon hits | 4,684 | 1,373 (29 %) |

Emotions come from classifiers independent of the LLM: GoEmotions (English) and KOTE (Korean), threshold 0.3.
- **NEG**: annoyance, disappointment, anger, disapproval, sadness / 짜증, 불평, 지긋지긋, 귀찮음, 힘듦, 재미없음, 실망
- **POS**: joy, amusement, admiration, love, approval, excitement, relief, optimism / 즐거움, 행복, 기쁨, 편안, 흐뭇함, 뿌듯함
- **BORED**: boredom lexicon (English) / 재미없음, 지긋지긋, 귀찮음 (Korean)

The LLM's own valence (LLM_NEG/POS) is reported in the CSVs but **not used as evidence**: the same model coded both voluntariness and valence, so the two are not independent.

## H1 — forced slowness carries more negative emotion than voluntary slowness
GEE logistic models, clustered by video, controlling for what is slow (object) and for game/server. Odds ratios are vs **V (voluntary)**:

| Layer | Outcome | I (instrumental) | F (forced) |
|---|---|---|---|
| YouTube (GTA V/RDR2) | NEG | 1.56 [1.24–1.96] | **3.94 [3.42–4.55]** |
| | POS | 0.57 [0.49–0.67] | **0.37 [0.33–0.42]** |
| | BORED | 1.24 [1.05–1.46] | **1.78 [1.52–2.09]** |
| RP servers (Korean) | NEG | 2.83 [1.74–4.60] | **3.76 [2.55–5.53]** |
| | POS | 0.28 [0.17–0.47] | **0.28 [0.19–0.43]** |
| | BORED | 1.23 (n.s.) | **2.38 [1.50–3.76]** |

**Same activity, different voluntariness: travel only.**
- RDR2: forced travel (e.g. riding between story missions) is NEG in 44 % of units; voluntary travel (free roam, riding for its own sake) in 19 %. POS is 28 % vs 48 %.
- GTA V: NEG 26 % vs 17 %.

The professor's point holds in the data: the emotion attached to the same slow activity changes with its context.

## H2 — instrumental (grind) sits between, with fatigue
- Instrumental slowness is in the middle on NEG and POS in both layers.
- In Korean RP comments, KOTE "힘듦/지침" (tired) is higher when the speaker frames the slow time as instrumental (OR 2.44) or forced (OR 2.32) than when they frame it as voluntary.
- This matches Yee's "labor of fun": grinding reads as tiredness rather than boredom.

## The structure × stance result (the most useful one for the feedback)
Design-level voluntariness (structure) and the speaker's own framing (stance) were coded separately.
When they disagree, **emotion follows the speaker's framing, not the design**:

| structure | stance | n | NEG | POS | BORED |
|---|---|---|---|---|---|
| F (forced by design) | F (felt as forced) | 7,849 | 0.49 | 0.30 | 0.48 |
| **F (forced by design)** | **V (felt as chosen)** | 259 | **0.18** | **0.76** | 0.20 |
| **V (optional by design)** | **F (felt as forced)** | 341 | **0.40** | **0.28** | 0.43 |
| V | V | 3,978 | 0.14 | 0.59 | 0.25 |

(YouTube layer; `outputs/vif/structure_x_stance_yt.csv`.) Forced-by-design slowness that the speaker embraces ("I love the slow animations") looks emotionally like voluntary slowness. Optional slowness that the speaker experiences as an obligation looks like forced slowness.

This supports Deterding (2016) and Mollick & Rothbard (2014): **perceived** autonomy or consent, not the activity itself, predicts the affect. For the team's criterion, the voluntary/involuntary split should be coded at the level of *experience*, with design status kept as a separate variable.

## H3 — company (Maister: "solo waits feel longer")
- Among forced units, "together" is coded rarely (YouTube 3 %, RP 4 % of slowness units).
- YouTube: forced slow time spent together is less often bored (OR 0.62 [0.40–0.94], p = .026). NEG and POS do not differ.
- RP: no detectable difference (n = 236).
- Mostly underpowered. The RP within-VOD design, which uses transcripts where co-presence is explicit, is the better test.

## Caveats
1. **Partial circularity of stance.** Phrases that signal a forced stance ("you have to", "can't skip") often carry negative wording that the emotion classifiers also pick up. Structure is less exposed to this, and its effects (OR ≈ 3.9) are smaller than stance's (OR ≈ 5.1), which is consistent with some inflation. The human double-coding must check stance separately.
2. Emotion thresholds (0.3) and KOTE labels on game slang are unvalidated. Check 100 items by hand.
3. "about_slow" filtering is by the LLM: 55 % of lexicon hits were judged not about game slowness (e.g. slowed+reverb, waiting for uploads). This is consistent with the main study's caution that the lexicon is noisy.
4. Commenters ≠ players. These are associations in discourse, not causal effects. The survey vignette (choice vs requirement) is the causal test.

## Files
`outputs/vif/`
- `dist_*`: distributions
- `emo_by_vif_*`: emotion shares by code
- `gee_*`: models
- `h3_social_*`: company effect among forced units
- `structure_x_stance_*`: structure × stance table
- `travel_by_structure_*`: travel-only comparison
- `examples_*.md`: quotes per cell

## Method comparison: emotion classifiers (CPU) vs LLM valence (2026-12-08)
Script: `scripts/vif/06_compare_emo_llm.py`. Classifier valence is NEG-only = negative, POS-only = positive, both = mixed, neither = neutral. It is compared with the LLM's valence on the same units, restricted to units the LLM judged to be about slowness.

| Layer | n | 4-class agreement | κ (4-class) | Polarity agreement (both polar) | κ (polarity) | Negative share: LLM / classifier |
|---|---|---|---|---|---|---|
| YouTube | 17,226 | 48 % | 0.26 | 71 % (n = 10,366) | 0.42 | 66 % / 34 % |
| RP | 1,373 | 47 % | 0.16 | 67 % (n = 938) | 0.30 | 79 % / 62 % |

**Agreement is moderate on polarity (κ 0.42) and weak on the 4-class scheme.** The two methods measure different things:
1. **Aspect vs whole comment.**
   - The LLM rates the evaluation *of the slow aspect*; the classifiers rate the *whole comment*.
   - Most disagreements are game praise with one complaint about slowness. Example (1,609 likes): "One of the greatest games of all time… Though I absolutely hate the mashing of x on a horse…" The LLM codes this negative, the classifier positive.
   - For our question, the aspect-level reading is the relevant one, which is a point in the LLM's favour.
2. **The LLM leans negative.**
   - It codes 66 % of slowness units negative, against 34 % for the classifier.
   - Part of this is aspect focus. Part is likely a prior that "talking about slowness = complaining".
3. **Korean slang and "ㅋㅋ".**
   - KOTE reads ㅋㅋ-heavy comments as 즐거움 even when the content is a complaint or a joke about suffering ("민원전화 받을때 텐션 1.15 ㅋㅋㅋ").
   - Polarity agreement in RP is therefore lower.
4. **LLM about_slow errors in RP.**
   - Comments about *waiting for the next upload* ("기다리느라 죽는줄 알았다", "다음 부터는 긴 러닝타임…") were coded as forced in-game waiting, although the guide excludes them.
   - The RP "WAIT" units need a re-check, and the guide's exclusion should be shown to the model with an example.

**The H1 direction is the same under both methods, but the size is not.**

| Negative share (NEG or mixed) | structure V | structure F |
|---|---|---|
| YouTube, classifier | 16 % | 46 % |
| YouTube, LLM | 28 % | 90 % |
| RP, classifier | 42 % | 67 % |
| RP, LLM | 28 % | 95 % |

The LLM's effect is far larger because the same model coded both voluntariness and valence (shared judgement, see caveat 1). **Report the classifier-based effects (§H1) as the main estimate; treat the LLM valence as an upper bound.** The human double-coding settles which one is closer.

Files:
- `outputs/vif/compare_emo_llm_summary.csv`
- `compare_emo_llm_<layer>.csv` (confusion matrices)
- `compare_emo_llm_disagree_<layer>.md` (top disagreements)

## Within one RP server: the same situation early vs late (2026-12-09)
Scripts:
- `scripts/vif/07_rp_windows.py`: 60 s windows of the 59 transcribed VODs + replay chat
- `02_llm_code.py rpwin`: activity, structure, social and valence per window (Qwen3-32B)
- `08_rp_emotion.py`: KOTE on speech and on 990k unique chat lines
- `09_rp_phase.py`: comparison

Full tables:
- `rp_phase_summary.md`
- `rp_phase_gee.csv`
- `rp_phase_desc.csv`
- `rp_phase_timeuse.csv`
- `rp_phase_within_streamer.csv`

**Same situation** = same LLM-coded activity in a minute (travel, job, waiting, duty, crime/combat, business, social RP, non-game). Each server is analysed on its own: early third vs late third of the server's days. GEE is clustered by VOD and adjusted for role.

### 1. Time use shifts the same way on all three servers
Share of coded minutes, early → late:

| Server | job (citizen labour) | social RP | crime/combat |
|---|---|---|---|
| 봉누도 | 6.7 % → 4.2 % | 20 % → 32 % | 12 % → 13 % |
| 콩밥특별시 | **14.3 % → 2.0 %** | 21 % → 35 % | 8 % → 14 % |
| 봉누도 2 | 7.6 % → 3.5 % | 29 % → 40 % | 7 % → 14 % |

Labour front-loads: people earn first, then spend their time on stories and conflict. 콩밥특별시's collapse in job time matches the community account that its early days were spent on 노가다 and 광질 to afford anything (`design_analysis.md`).

### 2. Duty becomes more "forced" late in the run
The share of duty minutes that the LLM codes as forced rises from early to late:
- 콩밥특별시: 71 % → 78 % (OR 1.58, p = .03)
- 봉누도 2: 70 % → 86 % (OR 3.34, p < .001)

On 콩밥특별시, duty minutes late in the run also carry more tiredness:
- in the streamer's speech, KOTE 힘듦/지침 31 % → 36 % (OR 1.25)
- in viewer chat, 6.4 → 8.0 % on 봉누도 and 8.3 → 9.3 % on 콩밥특별시

This is consistent with the burnout accounts of police and public roles on both servers.

### 3. The same waiting or job minute is received more calmly late
- **Viewer chat during waiting:** NEG and BORED shares fall from early to late on 봉누도 (NEG 40 → 33 %, BORED 16 → 11 %) and on 콩밥특별시 (NEG 39 → 37 %, BORED 15 → 13 %).
- **Viewer chat during job minutes on 봉누도:** NEG 41 → 29 %, BORED 18 → 11 %.
- **The streamer's own speech while waiting on 콩밥특별시:** less bored (35 → 30 %) but more tired (36 → 44 %).
- **Reading:** late in the run, the same kind of slow minute is less often framed as boredom and more often as fatigue. Viewers complain less. One possible reason, not tested here, is that late waiting and late jobs are rarer and more often embedded in story scenes than the default way to spend time. The LLM still codes almost all job minutes as instrumental in both phases.

### 4. Travel on 봉누도 2: more tired and more positive late
In travel minutes late in the run, the streamer's speech carries more of three labels at once:
- tired (18 → 29 %)
- bored (16 → 20 %)
- positive (47 → 54 %)

These minutes are a mix of late-game errand driving and celebratory drives. Our codes cannot separate the two, so this needs reading.

### Caveats (strong)
1. **Few clusters.** There are only 12–14 VODs per server, so cluster-robust p-values are optimistic. Dozens of tests were run, so treat p < .05 as **exploratory**. Degenerate estimates (OR ≈ 0 or 10¹⁰ from near-empty cells) are artefacts and are ignored.
2. **Different streamers early and late.** For streamers sampled in both phases (`rp_phase_within_streamer.csv`), most outcomes are stable. The aggregate shifts therefore partly reflect *who* was sampled.
3. **KOTE saturates on speech.** On one-minute speech windows, KOTE flags NEG in 70–90 % of windows at threshold 0.3, so speech NEG barely discriminates. Viewer chat (per message) and the LLM structure codes are the more informative measures.
4. The LLM codes are unvalidated. The transcripts are ASR output, and speech includes in-character performance.
