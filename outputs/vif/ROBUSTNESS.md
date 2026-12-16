# Robustness checks without human coding (pilot)

Conventions as in RESULTS_vif.md § 'How to read the statistics'. RP excludes upload-waiting comments (FOLLOWUPS §5).

## ① Structure from the design-status table (not from the comment)

The LLM only named the activity; V/I/F comes from `research/design_status_table.csv`. Activities without a design status (travel_unspecified, other, none) and GTA V vehicle speed are excluded. GEE OR vs V, adjusted for game/server.

| layer   | outcome   | contrast   |   OR |   lo |   hi |      p |     n |
|:--------|:----------|:-----------|-----:|-----:|-----:|-------:|------:|
| yt      | NEG       | I vs V     | 1.23 | 0.94 | 1.62 | 0.1282 | 11154 |
| yt      | NEG       | F vs V     | 1.59 | 1.24 | 2.02 | 0.0002 | 11154 |
| yt      | POS       | I vs V     | 0.54 | 0.44 | 0.68 | 0      | 11154 |
| yt      | POS       | F vs V     | 0.52 | 0.44 | 0.61 | 0      | 11154 |
| yt      | BORED     | I vs V     | 1.3  | 1.05 | 1.61 | 0.0151 | 11154 |
| yt      | BORED     | F vs V     | 0.91 | 0.78 | 1.07 | 0.2583 | 11154 |
| rp      | NEG       | I vs V     | 1.2  | 0.58 | 2.48 | 0.6222 |   787 |
| rp      | NEG       | F vs V     | 1.86 | 0.93 | 3.73 | 0.0777 |   787 |
| rp      | POS       | I vs V     | 0.49 | 0.19 | 1.28 | 0.1457 |   787 |
| rp      | POS       | F vs V     | 0.41 | 0.16 | 1.06 | 0.0645 |   787 |
| rp      | BORED     | I vs V     | 1    | 0.43 | 2.32 | 0.9923 |   787 |
| rp      | BORED     | F vs V     | 0.92 | 0.42 | 2.01 | 0.8353 |   787 |
| rp      | TIRED     | I vs V     | 0.57 | 0.21 | 1.55 | 0.2664 |   787 |
| rp      | TIRED     | F vs V     | 0.62 | 0.24 | 1.62 | 0.3279 |   787 |

### yt: 11154 of 17234 slowness units mapped to a design status

Agreement between the design-table status and the LLM's comment-based structure code: Cohen's κ = 0.41.
Row = design status, column = LLM structure (row shares):

| design_status   |    F |    I |    V |
|:----------------|-----:|-----:|-----:|
| F               | 0.69 | 0.05 | 0.27 |
| I               | 0.27 | 0.52 | 0.21 |
| V               | 0.2  | 0.04 | 0.77 |

Emotion shares by design status:

| design_status   |   NEG |   POS |   BORED |    n |
|:----------------|------:|------:|--------:|-----:|
| V               | 0.263 | 0.529 |   0.387 | 1278 |
| I               | 0.293 | 0.362 |   0.345 | 2536 |
| F               | 0.366 | 0.378 |   0.371 | 7340 |

Design status × stance:

|            |    n |   NEG |   POS |
|:-----------|-----:|------:|------:|
| ('F', 'F') | 4798 | 0.48  | 0.31  |
| ('F', 'I') |  223 | 0.238 | 0.399 |
| ('F', 'V') | 1636 | 0.134 | 0.62  |
| ('I', 'F') | 1016 | 0.496 | 0.266 |
| ('I', 'I') | 1013 | 0.174 | 0.394 |
| ('I', 'V') |  434 | 0.124 | 0.535 |
| ('V', 'F') |  290 | 0.545 | 0.279 |
| ('V', 'I') |   27 | 0.185 | 0.481 |
| ('V', 'V') |  874 | 0.161 | 0.643 |

### rp: 787 of 1218 slowness units mapped to a design status

Agreement between the design-table status and the LLM's comment-based structure code: Cohen's κ = 0.23.
Row = design status, column = LLM structure (row shares):

| design_status   |    F |    I |    V |
|:----------------|-----:|-----:|-----:|
| F               | 0.82 | 0.08 | 0.1  |
| I               | 0.59 | 0.2  | 0.21 |
| V               | 0.04 | 0.08 | 0.88 |

Emotion shares by design status:

| design_status   |   NEG |   POS |   BORED |   TIRED |   n |
|:----------------|------:|------:|--------:|--------:|----:|
| V               | 0.654 | 0.692 |   0.308 |   0.231 |  26 |
| I               | 0.668 | 0.525 |   0.273 |   0.134 | 238 |
| F               | 0.702 | 0.518 |   0.237 |   0.128 | 523 |

Design status × stance:

|            |   n |   NEG |   POS |
|:-----------|----:|------:|------:|
| ('F', 'F') | 440 | 0.736 | 0.489 |
| ('F', 'I') |  25 | 0.64  | 0.4   |
| ('F', 'V') |  47 | 0.426 | 0.894 |
| ('I', 'F') | 170 | 0.759 | 0.412 |
| ('I', 'I') |  24 | 0.5   | 0.792 |
| ('I', 'V') |  37 | 0.378 | 0.838 |
| ('V', 'F') |   5 | 0.8   | 0.6   |
| ('V', 'I') |   1 | 0     | 1     |
| ('V', 'V') |  18 | 0.611 | 0.778 |

### Mediation with design-based X (F vs V) → stance F → NEG (500 video bootstraps)

| layer   |    n |   videos |     a |     b |   direct |   indirect | indirect_ci    |   prop_mediated | prop_ci          |
|:--------|-----:|---------:|------:|------:|---------:|-----------:|:---------------|----------------:|:-----------------|
| yt      | 8618 |      398 | 0.425 | 0.334 |   -0.041 |      0.142 | [0.118, 0.178] |           1.41  | [0.941, 2.686]   |
| rp      |  549 |      253 | 0.647 | 0.206 |   -0.025 |      0.133 | [0.052, 0.211] |           1.232 | [-5.769, 10.088] |

## ② Second LLM coder (EXAONE-3.5-7.8B) vs first coder (Qwen3-32B)

Random samples of candidates (3,000 GTA V/RDR2, 1,500 RP). Fields other than about_slow are compared where both coders said 'yes'. κ bands: <.2 slight, .2–.4 fair, .4–.6 moderate, .6–.8 substantial (Landis & Koch 1977).

| layer   | field      |    n |   agree |   kappa |
|:--------|:-----------|-----:|--------:|--------:|
| yt      | about_slow | 3000 |   0.818 |   0.627 |
| yt      | object     |  950 |   0.714 |   0.643 |
| yt      | structure  |  950 |   0.645 |   0.424 |
| yt      | stance     |  950 |   0.66  |   0.475 |
| yt      | social     |  950 |   0.285 |   0.016 |
| yt      | valence    |  950 |   0.815 |   0.629 |
| rp      | about_slow | 1500 |   0.786 |   0.362 |
| rp      | object     |  139 |   0.799 |   0.686 |
| rp      | structure  |  139 |   0.748 |   0.295 |
| rp      | stance     |  139 |   0.719 |   0.298 |
| rp      | social     |  139 |   0.23  |   0.048 |
| rp      | valence    |  139 |   0.777 |   0.343 |

## ③ Emotion threshold sensitivity (F vs V, same model as the main H1 table)

`share` = proportion of units flagged at that threshold.

| layer   |   threshold |   share | outcome   | contrast   |   OR |   lo |   hi |   p |     n |
|:--------|------------:|--------:|:----------|:-----------|-----:|-----:|-----:|----:|------:|
| yt      |         0.2 |   0.417 | NEG       | F vs V     | 3.96 | 3.45 | 4.54 |   0 | 16011 |
| yt      |         0.2 |   0.459 | POS       | F vs V     | 0.38 | 0.33 | 0.44 |   0 | 16011 |
| yt      |         0.3 |   0.339 | NEG       | F vs V     | 3.94 | 3.41 | 4.55 |   0 | 16011 |
| yt      |         0.3 |   0.384 | POS       | F vs V     | 0.37 | 0.33 | 0.42 |   0 | 16011 |
| yt      |         0.4 |   0.265 | NEG       | F vs V     | 3.99 | 3.45 | 4.6  |   0 | 16011 |
| yt      |         0.4 |   0.324 | POS       | F vs V     | 0.38 | 0.34 | 0.43 |   0 | 16011 |
| yt      |         0.5 |   0.181 | NEG       | F vs V     | 3.57 | 3.02 | 4.21 |   0 | 16011 |
| yt      |         0.5 |   0.268 | POS       | F vs V     | 0.38 | 0.34 | 0.43 |   0 | 16011 |
| rp      |         0.2 |   0.739 | NEG       | F vs V     | 3.98 | 2.64 | 6    |   0 |  1136 |
| rp      |         0.2 |   0.591 | POS       | F vs V     | 0.24 | 0.15 | 0.38 |   0 |  1136 |
| rp      |         0.3 |   0.662 | NEG       | F vs V     | 3.91 | 2.63 | 5.8  |   0 |  1136 |
| rp      |         0.3 |   0.519 | POS       | F vs V     | 0.28 | 0.18 | 0.42 |   0 |  1136 |
| rp      |         0.4 |   0.57  | NEG       | F vs V     | 3.58 | 2.37 | 5.42 |   0 |  1136 |
| rp      |         0.4 |   0.471 | POS       | F vs V     | 0.31 | 0.2  | 0.47 |   0 |  1136 |
| rp      |         0.5 |   0.502 | NEG       | F vs V     | 3.83 | 2.42 | 6.05 |   0 |  1136 |
| rp      |         0.5 |   0.415 | POS       | F vs V     | 0.36 | 0.24 | 0.53 |   0 |  1136 |

---

## Reading the checks (English)
- **① Design-based structure shrinks the voluntariness effect but keeps its direction (GTA V/RDR2).**
  - Negative-label odds, forced vs voluntary: 3.94 with comment-based structure → **1.59 [1.24–2.02]** with design-based structure.
  - Positive labels: 0.37 → 0.52.
  - Boredom: no longer higher for forced (0.91, n.s.); instrumental is mildly higher (1.30).
  - RP: same direction (NEG 1.86) but not significant. Only 26 RP units fall in a design-voluntary activity.
  - **Most of the earlier effect size came from deriving structure and emotion from the same comment.**
  - Agreement between design status and the LLM's comment-based structure: κ = .41 (GTA V/RDR2), .23 (RP).
- **Emotion follows stance even more clearly** once structure comes from design.
  - Within design-forced activities, stance V has 13.4 % negative / 62.0 % positive labels (n = 1,636); stance F has 48.0 % / 31.0 % (n = 4,798).
  - The forced-but-embraced cell is now large enough to analyse.
  - Mediation: the indirect path through stance is 0.142 [0.118–0.178] and the direct design effect is ≈ 0. Stance is still LLM-coded from the same text as the emotion labels, so the stance → emotion link remains partly circular.
- **② A second LLM (EXAONE-3.5-7.8B) agrees with the first unevenly.**

  | Field | GTA V/RDR2 κ | RP κ | Reading |
  |---|---|---|---|
  | about_slow | .63 | .36 | substantial / fair |
  | object | .64 | .69 | substantial |
  | structure | .42 | .30 | moderate / fair |
  | stance | .48 | .30 | moderate / fair |
  | valence | .63 | .34 | substantial / fair |
  | social | ≈ 0 | ≈ 0 | not reproducible; treat together/alone codes as unreliable |

- **③ Threshold choice does not matter.** Forced vs voluntary negative-label odds stay between 3.6 and 4.0 at classifier thresholds 0.2–0.5 in both layers.

## 해석 요약 (한국어)
- **① 설계 표 기준으로 바꾸면 효과는 작아지지만 방향은 유지된다.**
  - GTA V–RDR2에서 강제 vs 자발의 부정 감정 승산비가 3.94 → **1.59**로 줄어든다.
  - 지루함 차이는 사라진다.
  - RP는 방향만 같고 유의하지 않다(설계상 자발 활동이 26건뿐).
  - **기존 효과의 상당 부분은 '같은 댓글에서 구조와 감정을 함께 읽은' 순환성 때문이었다.**
- **감정은 설계보다 '본인 경험'을 따라간다는 결과는 더 선명해졌다.**
  - 설계상 강제 활동에서 본인이 즐긴다고 말하면 부정 13%, 강제로 느낀다고 말하면 부정 48%다.
  - 경험(stance)도 같은 댓글에서 LLM이 판단한 것이라, 이 연결에는 순환성이 일부 남는다.
- **② 두 번째 LLM과의 일치도:**
  - 활동·느림 판단·감정: κ ≈ .6 (상당)
  - 자발성(설계·경험): GTA V–RDR2 κ ≈ .4–.5 (보통), RP κ ≈ .3 (낮음)
  - **혼자/함께: κ ≈ 0** → 재현되지 않는다. 방송 채팅의 '함께 vs 혼자' 결과(FOLLOWUPS ①)는 이 코드에 기대므로 근거가 약하다는 점을 논문에 반영해야 한다.
- **③ 감정 기준값(0.2–0.5)을 바꿔도 결과는 거의 같다.**
