# Theory tests (exploratory; LLM + classifier codes, not human-validated)

## How to read the statistics in this file

Read this before the tables. Variable definitions are the same as in `RESULTS_vif.md`.
- **Unit:** one comment, or one 60-second VOD window in E.
- **V / I / F:** voluntary / instrumental / forced. `structure` is the design status, `stance` is the speaker's framing; both LLM-coded.
- **Emotion flags:** 1 when any emotion in the group has classifier probability ≥ 0.3.
- **OR, 95 % CI, p, GEE clustered by video:** explained in `RESULTS_vif.md` § "How to read the statistics". In short: the OR is the ratio of odds versus voluntary; a CI excluding 1 means a reliable difference; GEE keeps comments from one video from counting as independent evidence.

**A. Discrete emotion profiles**
- The emotion groups are chosen to match theories: reactance (annoyance/anger), boredom, tiredness, enjoyment/calm.
- The tables give the **share** of units with each emotion by structure, and by stance.
- The GEE table gives the **OR versus V**, adjusted for game/server. The question is *which* emotion rises most under F: if reactance rises more than boredom, forced slowness is felt mainly as a constraint on freedom.

**B. Reappraisal vocabulary**
- `reappraisal` = 1 if the comment contains words that reinterpret slowness positively (immersive, realism, slow burn, atmosphere, 힐링, 낭만…). The list is in `scripts/vif/10_theory_tests.py`.
- The table gives the share of such comments in each structure × stance cell.
- The test sentence uses only forced-by-design units and asks whether a voluntary stance carries more reappraisal words (GEE OR).

**C. Mediation**
Mediation asks how much of the effect of X on Y travels *through* M.

- **Variables:**
  - X = structure F (1) vs V (0)
  - M = stance F (1) vs other (0)
  - Y = an emotion flag
- **Estimation.** Linear probability models (ordinary regressions on 0/1 outcomes, so coefficients read as changes in probability), with game/server dummies:
  - `a` from M ~ X: how much forced design raises the probability of a forced stance. 0.83 = +83 percentage points.
  - `b` and `direct` from Y ~ X + M:
    - `b` = how much a forced stance raises the emotion, holding design fixed
    - `direct` = how much forced design raises the emotion *not* through stance
- **Derived quantities:**
  - **indirect = a × b**: the part of the effect carried by stance
  - **total = indirect + direct**
  - **prop_mediated = indirect / total**
  - If the direct effect has the opposite sign, prop_mediated can exceed 1 or be negative. That means the design alone works against the emotion (a "suppression" pattern), not that something is wrong.
- **Bootstrap CIs (indirect_ci, prop_ci).** Whole **videos** are resampled with replacement 500 times and everything is re-estimated each time. The 2.5th and 97.5th percentiles form the CI. Resampling videos rather than comments respects the clustering.
- **Moderated mediation.** The same mediation run separately in subgroups (game/server, together vs alone). If the indirect-effect CIs of two subgroups do not overlap, the mediation differs between them.
- **Main caution.** A very large `a` means X and M are nearly the same variable, so the split into direct and indirect is unstable.

**D. Latent class analysis (LCA)**
- LCA assumes there are a few hidden *types* of comment. Each type has its own probability of every code: structure, stance, together, and the emotion flags.
- The model estimates the types and assigns every comment to its most likely type.
- **k.** The number of types. Models with k = 2–6 were fitted (StepMix package, categorical indicators, 3 random starts each).
- **BIC.** A fit measure that penalises complexity; lower is better. The BIC-best k is reported, and all BIC values are listed so you can see whether the gains are small.
- **Profile table.** One row per class. `n` is the number of units; the other columns are the share of units in that class with each code. For example, `struct_F 0.90, NEG 1.00` means 90 % of the class is forced by design and all of it is negative.
- The **class names** in the interpretation (resisters, grinders, …) are our reading of these profiles, not model output.
- **Class shares by game/server.** Each column sums to 1. It shows how common each type is within one game or server.

**E. RP time model (linear mixed model)**
- **Unit and outcome.** Unit = one minute of a VOD in an activity (waiting, job, duty, travel). Outcome = share of viewer chat messages with NEG / BORED / TIRED in that minute.
- **Model:** `outcome ~ day_c × public_role`, with a **random intercept per VOD**. Every VOD gets its own baseline level, which handles repeated minutes from the same broadcast.
- **day_c.** The server day minus that server's mean day. Its coefficient is the change in the chat share **per server day** for non-public roles. −0.008 = 0.8 percentage points less per day.
- **day_c:public_role.** How much steeper or flatter the per-day slope is for public roles (police / EMS / press / transit) than for other roles.
- **Predictions.** Adaptation (hedonic adaptation) predicts negative slopes for negative emotions. Exhaustion (JD-R) predicts positive slopes, especially for public roles.
- Only rows with p < .1 are printed here; all 72 are in `theory_E_rp_time.csv`.

## A. Discrete emotions by structure (yt)

Share of units with each emotion:

| structure   |   reactance |   boredom |   sadness_disappoint |   enjoy_calm |
|:------------|------------:|----------:|---------------------:|-------------:|
| V           |       0.088 |     0.266 |                0.061 |        0.507 |
| I           |       0.178 |     0.315 |                0.114 |        0.289 |
| F           |       0.302 |     0.472 |                0.21  |        0.258 |

By stance:

| stance   |   reactance |   boredom |   sadness_disappoint |   enjoy_calm |
|:---------|------------:|----------:|---------------------:|-------------:|
| V        |       0.067 |     0.245 |                0.054 |        0.554 |
| I        |       0.114 |     0.27  |                0.077 |        0.319 |
| F        |       0.312 |     0.477 |                0.211 |        0.238 |

GEE (clustered by video), OR vs V:

| layer   | emotion            | contrast   |    OR |    lo |    hi |   p |
|:--------|:-------------------|:-----------|------:|------:|------:|----:|
| yt      | reactance          | I vs V     | 2.228 | 1.785 | 2.782 |   0 |
| yt      | reactance          | F vs V     | 4.205 | 3.513 | 5.034 |   0 |
| yt      | boredom            | I vs V     | 1.586 | 1.325 | 1.898 |   0 |
| yt      | boredom            | F vs V     | 1.819 | 1.498 | 2.208 |   0 |
| yt      | sadness_disappoint | I vs V     | 1.911 | 1.63  | 2.241 |   0 |
| yt      | sadness_disappoint | F vs V     | 3.483 | 2.986 | 4.062 |   0 |
| yt      | enjoy_calm         | I vs V     | 0.477 | 0.409 | 0.556 |   0 |
| yt      | enjoy_calm         | F vs V     | 0.321 | 0.291 | 0.355 |   0 |

## B. Reappraisal vocabulary by structure x stance (yt)

|            |    n |   reappraisal |   NEG |   POS |
|:-----------|-----:|--------------:|------:|------:|
| ('F', 'F') | 7849 |         0.389 | 0.486 | 0.295 |
| ('F', 'I') |   28 |         0.607 | 0.214 | 0.571 |
| ('F', 'V') |  259 |         0.606 | 0.181 | 0.761 |
| ('I', 'F') |  667 |         0.304 | 0.469 | 0.288 |
| ('I', 'I') | 1523 |         0.287 | 0.198 | 0.391 |
| ('I', 'V') |   17 |         0.529 | 0.059 | 0.647 |
| ('V', 'F') |  341 |         0.24  | 0.399 | 0.282 |
| ('V', 'I') |  146 |         0.418 | 0.212 | 0.37  |
| ('V', 'V') | 3978 |         0.472 | 0.143 | 0.591 |

Within forced-by-design units, stance V vs others: reappraisal vocabulary OR 2.00 [1.55–2.57], p = 9.77e-08 (n = 8136, stance V = 259).

## A. Discrete emotions by structure (rp)

Share of units with each emotion:

| structure   |   reactance |   boredom |   tired |   enjoy_calm |
|:------------|------------:|----------:|--------:|-------------:|
| V           |       0.245 |     0.146 |   0.109 |        0.781 |
| I           |       0.45  |     0.275 |   0.148 |        0.43  |
| F           |       0.486 |     0.255 |   0.165 |        0.506 |

By stance:

| stance   |   reactance |   boredom |   tired |   enjoy_calm |
|:---------|------------:|----------:|--------:|-------------:|
| V        |       0.213 |     0.135 |   0.101 |        0.798 |
| I        |       0.341 |     0.22  |   0.159 |        0.537 |
| F        |       0.494 |     0.261 |   0.163 |        0.492 |

GEE (clustered by video), OR vs V:

| layer   | emotion    | contrast   |    OR |    lo |    hi |     p |
|:--------|:-----------|:-----------|------:|------:|------:|------:|
| rp      | reactance  | I vs V     | 2.159 | 1.368 | 3.406 | 0.001 |
| rp      | reactance  | F vs V     | 2.77  | 1.905 | 4.028 | 0     |
| rp      | boredom    | I vs V     | 1.837 | 1.067 | 3.163 | 0.028 |
| rp      | boredom    | F vs V     | 2.125 | 1.335 | 3.381 | 0.001 |
| rp      | tired      | I vs V     | 1.401 | 0.741 | 2.65  | 0.299 |
| rp      | tired      | F vs V     | 1.742 | 1.091 | 2.782 | 0.02  |
| rp      | enjoy_calm | I vs V     | 0.249 | 0.157 | 0.395 | 0     |
| rp      | enjoy_calm | F vs V     | 0.298 | 0.205 | 0.434 | 0     |

## B. Reappraisal vocabulary by structure x stance (rp)

|            |   n |   reappraisal |   NEG |   POS |
|:-----------|----:|--------------:|------:|------:|
| ('F', 'F') | 894 |         0.053 | 0.672 | 0.51  |
| ('F', 'I') |   2 |         0     | 1     | 0.5   |
| ('F', 'V') |   2 |         0.5   | 0.5   | 1     |
| ('I', 'F') |  67 |         0.045 | 0.806 | 0.313 |
| ('I', 'I') |  79 |         0.089 | 0.557 | 0.557 |
| ('I', 'V') |   3 |         0.333 | 1     | 0.667 |
| ('V', 'F') |  18 |         0.111 | 0.667 | 0.556 |
| ('V', 'I') |   1 |         0     | 0     | 1     |
| ('V', 'V') | 173 |         0.237 | 0.37  | 0.827 |



## C. Mediation: structure F (vs V) -> stance F -> emotion (linear probability; 500 video-cluster bootstraps)

a = effect of forced design on forced stance; b = effect of forced stance on emotion given design; direct = design effect not via stance.
Moderated mediation = compare the indirect effect across subgroups (non-overlapping CIs).

| layer   | outcome   | subgroup        |     n |   videos |     a |      b |   direct |   indirect | indirect_ci      |   total |   prop_mediated | prop_ci           |
|:--------|:----------|:----------------|------:|---------:|------:|-------:|---------:|-----------:|:-----------------|--------:|----------------:|:------------------|
| yt      | NEG       | all             | 13743 |      515 | 0.832 |  0.28  |    0.059 |      0.233 | [0.201, 0.254]   |   0.292 |           0.797 | [0.686, 0.88]     |
| yt      | NEG       | group=gtav      |  2381 |      314 | 0.807 |  0.274 |    0.026 |      0.221 | [0.172, 0.26]    |   0.246 |           0.896 | [0.638, 1.161]    |
| yt      | NEG       | group=rdr2      | 11362 |      201 | 0.838 |  0.28  |    0.068 |      0.235 | [0.201, 0.264]   |   0.303 |           0.775 | [0.659, 0.878]    |
| yt      | NEG       | social=together |   132 |       60 | 0.906 |  0.32  |    0.099 |      0.29  | [-0.042, 0.448]  |   0.388 |           0.746 | [-0.088, 1.411]   |
| yt      | NEG       | social=alone    |  3465 |      297 | 0.911 |  0.336 |    0.078 |      0.306 | [0.223, 0.376]   |   0.384 |           0.796 | [0.568, 0.972]    |
| yt      | BORED     | all             | 13743 |      515 | 0.832 |  0.274 |   -0.039 |      0.228 | [0.186, 0.25]    |   0.189 |           1.208 | [0.991, 1.535]    |
| yt      | BORED     | group=gtav      |  2381 |      314 | 0.807 |  0.196 |   -0.013 |      0.158 | [0.098, 0.207]   |   0.145 |           1.093 | [0.536, 1.907]    |
| yt      | BORED     | group=rdr2      | 11362 |      201 | 0.838 |  0.291 |   -0.045 |      0.244 | [0.196, 0.271]   |   0.199 |           1.227 | [0.966, 1.618]    |
| yt      | BORED     | social=together |   132 |       60 | 0.906 |  0.325 |   -0.144 |      0.294 | [-0.083, 0.578]  |   0.15  |           1.965 | [-0.968, 12.316]  |
| yt      | BORED     | social=alone    |  3465 |      297 | 0.911 |  0.394 |   -0.115 |      0.359 | [0.258, 0.41]    |   0.244 |           1.469 | [1.001, 1.842]    |
| rp      | NEG       | all             |  1111 |      403 | 0.902 |  0.173 |    0.109 |      0.156 | [-0.022, 0.318]  |   0.265 |           0.59  | [-0.082, 1.381]   |
| rp      | NEG       | group=bongnudo1 |   378 |      148 | 0.968 | -0.088 |    0.315 |     -0.085 | [-0.458, 0.246]  |   0.23  |          -0.37  | [-2.727, 1.284]   |
| rp      | NEG       | group=bongnudo2 |   468 |      157 | 0.888 |  0.24  |    0.107 |      0.213 | [0.003, 0.455]   |   0.32  |           0.666 | [0.011, 1.605]    |
| rp      | NEG       | group=kongbap   |   265 |       98 | 0.844 |  0.293 |   -0.051 |      0.248 | [-0.023, 0.584]  |   0.197 |           1.257 | [-0.219, 5.811]   |
| rp      | NEG       | social=together |   122 |       84 | 0.981 |  0.29  |    0.002 |      0.285 | [-0.287, 0.854]  |   0.287 |           0.993 | [-2.308, 4.9]     |
| rp      | NEG       | social=alone    |   249 |      155 | 0.908 |  0.158 |    0.064 |      0.144 | [-0.178, 0.438]  |   0.208 |           0.691 | [-1.071, 2.775]   |
| rp      | BORED     | all             |  1111 |      403 | 0.902 |  0.143 |   -0.004 |      0.129 | [-0.029, 0.307]  |   0.125 |           1.028 | [-0.314, 2.945]   |
| rp      | BORED     | group=bongnudo1 |   378 |      148 | 0.968 | -0.013 |    0.131 |     -0.013 | [-0.454, 0.22]   |   0.118 |          -0.107 | [-7.715, 3.869]   |
| rp      | BORED     | group=bongnudo2 |   468 |      157 | 0.888 |  0.201 |   -0.013 |      0.178 | [-0.051, 0.464]  |   0.166 |           1.076 | [-0.363, 3.345]   |
| rp      | BORED     | group=kongbap   |   265 |       98 | 0.844 |  0.154 |   -0.081 |      0.13  | [-0.154, 0.539]  |   0.049 |           2.657 | [-28.763, 27.29]  |
| rp      | BORED     | social=together |   122 |       84 | 0.981 |  0.389 |   -0.233 |      0.381 | [0.037, 0.524]   |   0.149 |           2.562 | [-8.178, 17.068]  |
| rp      | BORED     | social=alone    |   249 |      155 | 0.908 |  0.206 |   -0.08  |      0.187 | [-0.176, 0.56]   |   0.106 |           1.755 | [-2.478, 12.697]  |
| rp      | tired     | all             |  1111 |      403 | 0.902 |  0.052 |    0.009 |      0.047 | [-0.062, 0.151]  |   0.056 |           0.841 | [-2.089, 8.046]   |
| rp      | tired     | group=bongnudo1 |   378 |      148 | 0.968 |  0.085 |   -0.035 |      0.082 | [-0.025, 0.14]   |   0.047 |           1.758 | [-8.14, 7.907]    |
| rp      | tired     | group=bongnudo2 |   468 |      157 | 0.888 |  0.109 |   -0.035 |      0.097 | [-0.077, 0.315]  |   0.062 |           1.573 | [-11.372, 20.654] |
| rp      | tired     | group=kongbap   |   265 |       98 | 0.844 | -0.105 |    0.145 |     -0.089 | [-0.173, -0.021] |   0.057 |          -1.571 | [-17.765, 14.947] |
| rp      | tired     | social=together |   122 |       84 | 0.981 |  0.245 |   -0.16  |      0.24  | [0.014, 0.37]    |   0.08  |           2.985 | [-22.04, 21.097]  |
| rp      | tired     | social=alone    |   249 |      155 | 0.908 | -0.065 |    0.181 |     -0.059 | [-0.288, 0.151]  |   0.122 |          -0.479 | [-4.499, 1.605]   |

## D. Latent classes (yt); BIC-best k = 6

BIC by k: k=2: 116654, k=3: 110825, k=4: 108208, k=5: 107380, k=6: 107213

|   class |    n |   struct_V |   struct_I |   struct_F |   stance_V |   stance_I |   stance_F |   stance_none |   together |   NEG |   POS |   BORED |
|--------:|-----:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|--------------:|-----------:|------:|------:|--------:|
|       0 | 2726 |       0.92 |       0    |       0.07 |       0.94 |       0.02 |       0    |          0.04 |       0.02 |  0.04 |  1    |    0.22 |
|       1 | 2221 |       0.97 |       0    |       0.02 |       0.76 |       0.04 |       0    |          0.2  |       0.01 |  0.27 |  0    |    0.26 |
|       2 | 4401 |       0.03 |       0.07 |       0.9  |       0    |       0    |       0.97 |          0.03 |       0.01 |  1    |  0.08 |    0.6  |
|       3 |  557 |       0.16 |       0.07 |       0.76 |       0    |       0    |       0.16 |          0.84 |       0    |  0.02 |  0.3  |    0    |
|       4 | 1532 |       0    |       1    |       0    |       0    |       0.99 |       0.01 |          0    |       0.07 |  0.2  |  0.39 |    0.26 |
|       5 | 4574 |       0.02 |       0.08 |       0.9  |       0    |       0    |       0.98 |          0.01 |       0.01 |  0    |  0.5  |    0.38 |

Class shares by game/server:

|   class |   gtav |   rdr2 |
|--------:|-------:|-------:|
|       0 |  0.129 |  0.182 |
|       1 |  0.166 |  0.131 |
|       2 |  0.191 |  0.299 |
|       3 |  0.042 |  0.033 |
|       4 |  0.254 |  0.05  |
|       5 |  0.218 |  0.305 |

## D. Latent classes (rp); BIC-best k = 5

BIC by k: k=2: 9632, k=3: 9030, k=4: 8823, k=5: 8740, k=6: 8754

|   class |   n |   struct_V |   struct_I |   struct_F |   stance_V |   stance_I |   stance_F |   stance_none |   together |   NEG |   POS |   BORED |   tired |
|--------:|----:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|--------------:|-----------:|------:|------:|--------:|--------:|
|       0 | 137 |       1    |       0    |       0    |       0.96 |       0.01 |       0    |          0.03 |       0.12 |  0.17 |  0.95 |    0    |    0    |
|       1 |  57 |       0.95 |       0.05 |       0    |       0.77 |       0    |       0.04 |          0.19 |       0.14 |  1    |  0.39 |    0.53 |    0.4  |
|       2 | 455 |       0.02 |       0.04 |       0.94 |       0    |       0    |       0.98 |          0.01 |       0.09 |  0.31 |  0.92 |    0    |    0    |
|       3 | 532 |       0.01 |       0.09 |       0.89 |       0    |       0    |       1    |          0    |       0.12 |  1    |  0.14 |    0.51 |    0.3  |
|       4 |  82 |       0    |       1    |       0    |       0    |       0.96 |       0    |          0.04 |       0.13 |  0.55 |  0.56 |    0.21 |    0.15 |

Class shares by game/server:

|   class |   bongnudo1 |   bongnudo2 |   kongbap |
|--------:|------------:|------------:|----------:|
|       0 |       0.108 |       0.119 |     0.091 |
|       1 |       0.033 |       0.06  |     0.036 |
|       2 |       0.447 |       0.259 |     0.417 |
|       3 |       0.349 |       0.494 |     0.392 |
|       4 |       0.062 |       0.067 |     0.065 |

## E. RP time model: viewer-chat emotion share per minute ~ server_day x public role (mixed model, VOD random intercept)

day_c = change per server day for non-public roles; day_c:public_role = how much steeper (positive = toward exhaustion) for police/EMS/press/transit.
Adaptation predicts negative day_c; exhaustion predicts positive slopes for public roles.

| server    | activity   | outcome   | term              |    coef |      lo |      hi |      p |   n |   vods |
|:----------|:-----------|:----------|:------------------|--------:|--------:|--------:|-------:|----:|-------:|
| bongnudo1 | job        | chat_NEG  | day_c             | -0.008  | -0.0151 | -0.0009 | 0.0279 | 469 |     17 |
| kongbap   | job        | chat_NEG  | day_c:public_role |  0.0102 | -0.0002 |  0.0206 | 0.0543 | 774 |     21 |

(all 72 rows in theory_E_rp_time.csv)
---

## Interpretation (English)

Everything rests on LLM and classifier codes. These are **exploratory** results and must be re-run after the 302-item human double-coding.

### A. The signature emotion of forced slowness is reactance, not boredom
- **YouTube**, odds ratios vs voluntary slowness:
  - annoyance/anger: forced 4.2, instrumental 2.2
  - disappointment/sadness: forced 3.5
  - boredom: forced 1.8, instrumental 1.6
- Forced slowness is marked more by **reactance** than by boredom, as psychological reactance theory predicts (Brehm, 1966).
- **Korean RP comments:**
  - reactance: forced 2.8, instrumental 2.2
  - boredom: forced 2.1
  - tiredness: forced 1.7; the instrumental contrast is not significant (1.4)
- The prediction "instrumental → fatigue" (opportunity-cost and JD-R accounts) is only weakly supported at the comment level. In the earlier stance-based models, the instrumental-stance OR for tiredness was 2.4.

### B. Secondary control and reappraisal: supported (YouTube)
- **Among forced-by-design units:**
  - 61 % of those where the speaker embraces the slowness (stance V) use reappraisal vocabulary: immersive, realism, slow burn, atmosphere, 낭만…
  - 39 % of those where the speaker feels forced do so.
  - OR 2.00 [1.55–2.57].
- People who enjoy imposed slowness reinterpret it. This fits secondary control (Rothbaum, Weisz & Snyder, 1982) and cognitive reappraisal (Gross, 1998). It also fits the main finding that "realism" works as a vocabulary of justification.
- **Caveats:**
  - Some reappraisal terms (realism, immersion) are also cues for a voluntary stance.
  - The RP layer has only 2 such units, so it cannot be tested there.

### C. Mediation: about 80 % of the emotional effect runs through the speaker's stance, but the estimate is fragile
- **YouTube, negative emotion:**
  - a (design → stance) = 0.83, b = 0.28
  - indirect effect 0.23 [0.20–0.25], direct 0.06
  - proportion mediated 80 % [69–88 %], similar for GTA V and RDR2
- **Boredom:** the indirect effect exceeds the total effect. Forced design by itself adds almost no boredom; *experiencing* it as forced does.
- **RP:** only 봉누도 2 shows a significant indirect effect on negative emotion (0.21 [0.00–0.46]).
- **Company:** moderation by together vs alone cannot be judged (132 and 122 "together" units; very wide intervals).
- **Key limitation:** a = 0.83 means the LLM coded design and stance almost identically. Mismatches are rare, so the mediation estimate is unstable and exposed to circularity. **This analysis must be redone after human coding.**

### D. Latent classes
**YouTube, k = 6 (BIC)**

| Class | GTA V | RDR2 |
|---|---|---|
| Content wanderers: voluntary, positive | 13 % | 18 % |
| Neutral voluntary | 17 % | 13 % |
| **Resisters**: forced–forced, negative, bored | 19 % | **30 %** |
| Detached describers: forced, no stance | 4 % | 3 % |
| **Grinders**: instrumental–instrumental | **25 %** | 5 % |
| **Resigned / ambivalent**: forced–forced but no negative emotion, 50 % positive, 38 % bored | 22 % | **31 %** |

- RDR2 has as many *resigned/ambivalent* commenters as resisters.
- GTA V's grinders match the main study's GTA Online grind result.

**RP, k = 5.** Shares describe each server's own composition and are not ranked across servers.
- content (voluntary, positive): 9–12 %
- voluntary but negative: 3–6 %
- **forced but laughing** (forced–forced, 92 % positive; ㅋㅋ-style hardship stories): 봉누도 45 %, 콩밥특별시 42 %, 봉누도 2 26 %
- **forced resisters** (negative, bored, tired): 봉누도 35 %, 콩밥특별시 39 %, 봉누도 2 49 %
- grinders: 6–7 %
- 봉누도 2 has the largest resister share. This matches the design analysis, in which the community says labour crowded out role-play.

### E. RP time model: mostly null
- The mixed models with a VOD random intercept are more conservative than the earlier GEE phase comparison. Only 2 of 72 coefficients reach p < .1:
  - 봉누도: chat negativity during job minutes falls by 0.8 percentage points per server day (adaptation, p = .03).
  - 콩밥특별시: public-role job minutes have a steeper negative slope (toward exhaustion, p = .054).
- Adaptation vs exhaustion shows only in direction. 12–21 VODs per server cannot separate the two.

### Overall
The context → structure → stance → emotion chain is supported by:
1. the forced → reactance mapping;
2. reappraisal among those who embrace imposed slowness;
3. the stance carrying most of the design effect.

Point 3 depends on human validation because of coding circularity. The moderating roles of company and time cannot be judged with the present samples. A survey vignette (optional vs required × alone vs together) is the cleanest test.

---

## 해석 요약 (한국어)

모든 결과는 LLM과 감정 분류기 코드에 기반한 **탐색적 결과**다. 사람 302건 코딩으로 검증한 뒤 다시 돌려야 한다.

### A. 강제된 느림의 대표 감정은 '반발(짜증·분노)'
- **YouTube** (자발 대비 승산비):
  - 반발(annoyance/anger): 강제 4.2배, 도구적 2.2배
  - 실망·슬픔: 강제 3.5배
  - 지루함: 강제 1.8배, 도구적 1.6배
  - → 강제의 특징적 감정은 지루함보다 **반발**이다. 심리적 반발 이론(Brehm)의 예측과 맞는다.
- **RP 한국어 댓글:**
  - 반발: 강제 2.8배, 도구적 2.2배
  - 지루함: 강제 2.1배
  - 피로: 강제 1.7배만 유의하다. 도구적 1.4배는 유의하지 않다.
  - → "도구적 → 피로(JD-R)" 예측은 댓글 수준에서 **약하게만** 지지된다. 앞선 분석의 stance 기준에서는 도구적 피로가 2.4배였다.

### B. 2차 통제·재평가: 지지된다 (YouTube)
- 설계상 강제인데 본인은 즐긴다고 한 댓글의 61%에 재평가 표현이 있다(immersive, realism, slow burn, 분위기, 낭만 등).
- 설계상 강제이고 본인도 강제로 느낀 댓글은 39%다.
- 차이는 승산비 2.0배 [1.55–2.57]이다.
- → 강제를 즐기는 사람은 '사실감, 몰입'으로 그 느림을 다시 해석하고 있다(Rothbaum 외 1982; Gross 1998). 본 연구의 "realism은 정당화 어휘"라는 결과와도 연결된다.
- 주의할 점이 두 가지 있다.
  - 재평가 어휘 일부(realism, immersion)는 자발 stance를 판단하는 단서와도 겹친다.
  - RP에서는 이 칸이 2건뿐이라 검정할 수 없다.

### C. 매개: 감정 효과의 약 80%가 '본인 경험'을 거친다. 다만 취약하다
- **YouTube 부정 감정**
  - 설계 → 경험 경로(a): 0.83
  - 경험 → 감정 경로(b): 0.28
  - 간접효과 0.23 [0.20–0.25], 직접효과 0.06
  - 매개 비율은 80% [69–88%]이고, GTA V와 RDR2가 비슷하다.
- **지루함:** 간접효과가 총효과보다 크다. 즉 강제 설계 자체는 지루함을 거의 늘리지 않고, '강제로 느끼는 것'이 지루함을 만든다.
- **RP:** 봉누도 2의 부정 감정만 간접효과가 유의하다(0.21 [0.00–0.46]). 나머지는 신뢰구간이 0을 포함한다.
- **혼자/함께 조절:** '함께'가 132건(YouTube)과 122건(RP)뿐이라 신뢰구간이 너무 넓어 판단할 수 없다.
- **해석상 한계(중요):** a = 0.83은 LLM이 설계와 경험을 거의 같게 코딩했다는 뜻이다. 둘이 어긋나는 사례가 적어서 매개 추정이 불안정하고, 순환성의 영향도 받는다. **사람 코딩 이후 다시 해야 하는 분석이다.**

### D. 잠재 계층 (유형)
**YouTube, 6개 유형**

| 유형 | GTA V | RDR2 |
|---|---|---|
| 만족 산책형: 자발, 긍정 | 13% | 18% |
| 중립 자발형 | 17% | 13% |
| **저항형**: 강제-강제, 부정, 지루함 | 19% | **30%** |
| 담담 서술형: 강제지만 입장 없음 | 4% | 3% |
| **그라인더**: 도구적-도구적 | **25%** | 5% |
| **체념·양가형**: 강제-강제인데 부정 없이 긍정 50%, 지루함 38% | 22% | **31%** |

→ RDR2에는 '강제인데 받아들이는(체념·양가)' 유형이 저항형만큼 많다. GTA V에는 그라인더가 많다. 본 연구의 GTA Online 그라인드 결과와 일치한다.

**RP, 5개 유형** (서버별 비율은 각 서버 안의 구성이고, 서버 간 우열 비교가 아니다)
- 만족형(자발, 긍정): 9–12%
- 자발인데 부정: 3–6%
- **강제인데 웃음**(강제-강제, 긍정 92%, 'ㅋㅋ' 고생담): 봉누도 45%, 콩밥특별시 42%, 봉누도 2 26%
- **강제 저항형**(부정, 지루함, 피로): 봉누도 35%, 콩밥특별시 39%, 봉누도 2 49%
- 그라인더: 6–7%
- 봉누도 2는 저항형 비중이 가장 크다. 커뮤니티가 "노동이 RP를 밀어냈다"고 평가한 설계 분석(design_analysis.md)과 맞는다.

### E. RP 시간 모형: 대부분 유의하지 않음
- VOD 무작위 절편을 넣은 혼합모형은 앞의 GEE 비교보다 보수적이다. 72개 계수 중 p < .1은 두 개뿐이다.
  - 봉누도: 노가다 중 채팅 부정이 하루에 −0.8%p씩 줄었다(적응, p = .03).
  - 콩밥특별시: 공무직의 노가다 중 채팅 부정 기울기가 더 가팔랐다(소진 방향, p = .054).
- → 적응과 소진은 **방향만 일부 보이고**, 서버당 방송 12–21편으로는 판별하기 어렵다.

### 종합
"맥락 → 설계 → 경험 → 감정" 흐름은 다음과 같이 지지된다.
1. 강제 → 반발이라는 감정 대응
2. 강제를 즐기는 사람의 재평가
3. 경험이 설계의 효과를 대부분 실어 나름(매개)

다만 3은 코딩의 순환성 때문에 사람 코딩 검증이 선행되어야 한다. 함께 있음과 시간의 조절 효과는 현재 표본으로는 판단하기 어렵다. 설문 비네트(선택/필수 × 혼자/함께)가 가장 확실한 검정이다.
