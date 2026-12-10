# context → structure → stance → emotion: 통합 틀과 분석 방법 (2026-12-09)

1차 결과(`outputs/vif/RESULTS_vif.md`)에서 감정은 설계(structure)보다 본인의 경험(stance)을 따라갔다. 이 결과를 사회심리 이론 하나의 흐름으로 묶고, 그 흐름을 검정할 분석을 정리한다.

## 1. 제안 모형

```
 맥락(context)                  설계상 지위             경험된 지위                  감정
 게임/서버, 역할, 국면,   →   structure (V/I/F)  →   stance (V/I/F)        →   짜증·분노 / 지루함 / 피로 / 편안·즐거움
 혼자·함께, 생활 시간                         ↘   (평가·재평가 단계)   ↗
                                   ↑ 조절: 함께 있음, 예측 가능성, 정당화, 시간 경과(적응 vs 소진)
```

- structure는 객관적 제약이다.
- stance는 그 제약을 어떻게 평가(appraisal)했는가이다. 매개변수다.
- emotion은 평가의 결과다.
- 맥락은 두 화살표 모두의 강도를 바꾼다(조절).

## 2. 연결 이론

| 단계 | 이론 | 우리 변수와의 대응 | 검정 가능한 예측 |
|---|---|---|---|
| **structure → stance → emotion 전체** | **인지 평가 이론** (Lazarus, 1991; Smith & Ellsworth, 1985; Scherer, 2001): 정서는 상황이 아니라 상황에 대한 평가(목표 관련성, 책임 주체, 통제 가능성)에서 나온다 | structure = 상황, stance = 평가, emotion = 결과 | stance가 structure의 효과를 매개한다 |
| **structure → stance** | **자기결정이론(SDT)** 중 인지평가이론(CET)과 지각된 인과 소재(PLOC; deCharms, 1968; Ryan & Connell, 1989). 같은 사건도 '통제적'으로 지각되면 외적 PLOC, '정보적'으로 지각되면 내적 PLOC | F 설계 = 통제적 사건, stance F = 외적 PLOC | 설계가 F여도 자율 지지적 맥락(설명, 선택권, 함께)에서는 stance V가 늘어난다 |
| **V / I / F 3단계 자체** | SDT의 **유기적 통합 이론(OIT)**: 외적 조절 → 내사 → 동일시 → 통합으로 이어지는 연속선 | I(도구적) = 동일시·외적 조절, V = 내적/통합, F = 외적 조절 | 3단계를 명목 범주가 아니라 **순서형**으로 다룰 근거가 된다 |
| **F → 짜증·분노** | **심리적 반발 이론** (Brehm, 1966): 자유가 위협되면 반발 정서(분노, 짜증)가 생긴다 | stance F + "forced/can't skip" | F의 대표 정서는 annoyance/anger이고, 지루함은 그다음이다 |
| **F → 지루함** | **MAC 지루함 모형** (Westgate & Wilson, 2018): 지루함 = 주의 불일치 + 의미 결여. Eastwood 외(2012)도 같은 계열 | 이동·대기가 의미 없다고 평가될 때 | 함께 있거나 이야기에 묻힌 대기(의미가 있음)는 지루함이 적다. RP 후반 결과와 연결된다 |
| **I → 피로** | **노력의 기회비용 모형** (Kurzban 외, 2013) 및 **직무요구-자원 모형(JD-R)** (Demerouti 외, 2001): 요구가 자원보다 크면 소진 | 그라인드·노가다·역할 업무 | I와 duty의 대표 정서는 지루함보다 **힘듦/지침**이다(KOTE 결과와 일치) |
| **F + stance V (강제인데 즐김)** | **2차 통제** (Rothbaum, Weisz & Snyder, 1982): 상황을 바꿀 수 없으면 자기를 바꿔 맞춘다. **정서 조절의 재평가** (Gross, 1998) | 설계 F × stance V 칸(259건): 부정 18%, 긍정 76% | 이 칸에는 재평가 어휘(immersion, realism, slow burn)가 많다 |
| **강제를 정당화하기** | **인지부조화와 노력 정당화** (Festinger, 1957; Aronson & Mills, 1959) | FINDINGS §2.4: realism 정당화가 두 게임에서 같다 | 오래 플레이한 사람일수록 F를 V로 재평가한다. 설문으로 플레이 시간과 함께 측정 |
| **함께 있음 (조절)** | Maister(1985); **공유 경험 증폭** (Boothby, Clark & Bargh, 2014): 함께 겪는 경험은 정서가 강해진다 | social together | 함께 있으면 F의 지루함은 줄지만, 정서 강도(양방향)는 커질 수 있다 |
| **초반 vs 후반 (조절)** | **쾌락 적응** (Frederick & Loewenstein, 1999) vs **소진** (JD-R) | phase, server_day | 시민의 대기·노가다는 적응(부정↓), 역할 업무는 소진(피로↑, F↑). RP 결과의 방향과 일치 |

**요약.** 인지 평가 이론이 뼈대(상황 → 평가 → 정서)다. SDT/PLOC는 "자발/비자발"을 평가 차원으로 정의해 준다. 반발·MAC·JD-R은 F/I가 *어떤* 부정 정서로 이어지는지를, 2차 통제·재평가·노력 정당화는 *왜* 강제를 즐기는 사람이 생기는지를 설명한다.

## 3. 분석 방법

| 분석 | 하는 일 | 우리 데이터 | 비고 |
|---|---|---|---|
| **① 다수준 매개분석** structure → stance → emotion | stance가 structure 효과의 얼마를 설명하는지(간접효과 비율) | YouTube 17k, RP 1.3k. 영상으로 군집 | Imai, Keele & Tingley(2010)의 인과 매개, 또는 영상 군집 부트스트랩. **stance가 감정 단어와 겹치므로(순환성), 사람 코딩 302건으로 검증한 뒤 본 분석에 쓴다** |
| **② 조절된 매개** (Hayes PROCESS 모형 7/14 형태) | 함께 있음, 게임/서버, 역할, 국면이 structure→stance 또는 stance→emotion 경로를 바꾸는지 | 위와 같음 + RP 1분 구간 | 예: 함께면 F→stance V(재평가)가 늘어나는가 |
| **③ 이산 정서 프로파일** (다항 모형) | F→짜증(반발), I→피로(노력), F·의미 없음→지루함, V→편안이라는 **정서별 대응**을 검정 | GoEmotions 27개, KOTE 44개 라벨이 이미 있음 | 긍정/부정 이분보다 이론을 직접 검정한다 |
| **④ 잠재 계층 분석 (LCA)** | (structure, stance, social, emotion) 조합으로 유형을 찾는다: 수용자(F-V), 저항자(F-F), 그라인더(I), 여유파(V-V) 등 | YouTube, RP | 유형 비율이 게임·서버·국면마다 어떻게 다른지 기술 |
| **⑤ 시간 모형** | server_day에 따른 정서 궤적을 역할별로(적응 vs 소진) | RP 1분 구간 59편 | 혼합효과 성장모형. 방송 수가 적어 탐색적 |
| **⑥ 비네트 실험 (설문)** | structure(선택/필수) × social(혼자/함께) 조작 → stance(PLOC·PENS 자율성) → 정서 | 설문 | 위 모형을 **인과적으로** 검정할 수 있는 유일한 설계 |

### 측정 보완
- **stance를 감정과 분리한다.** 사람 코딩 지침에서 stance는 "선택 / 수단 / 강요 표현"만 보고 판단하고, 평가 어휘(good/boring)는 보지 않게 한다. 그러면 순환성이 줄어든다.
- **재평가 어휘를 따로 코딩한다.** 2차 통제 검정용이다(immersive, realism, slow burn, 힐링, 낭만).
- **설문 척도**
  - PLOC / 자기조절 질문지(Ryan & Connell, 1989)
  - PENS 자율성 문항(Ryan 외, 2006)
  - 지루함·짜증·피로·편안을 각각 단일 문항으로

## 4. 바로 해볼 수 있는 것과 기다려야 하는 것

| 지금 바로 (탐색적) | 사람 코딩 이후 (본 분석) |
|---|---|
| ③ 이산 정서 프로파일 (분류기 점수만 사용) | ① 매개, ② 조절된 매개 |
| ④ LCA 기술 | stance 순환성 점검 후 효과 크기 보고 |
| ⑤ RP 시간 모형 | ⑥ 설문 비네트 |

## 참고문헌
- Aronson, E., & Mills, J. (1959). The effect of severity of initiation on liking for a group. *J. Abnormal and Social Psychology, 59*(2), 177–181.
- Boothby, E. J., Clark, M. S., & Bargh, J. A. (2014). Shared experiences are amplified. *Psychological Science, 25*(12), 2209–2216.
- Brehm, J. W. (1966). *A Theory of Psychological Reactance*. Academic Press.
- deCharms, R. (1968). *Personal Causation*. Academic Press.
- Demerouti, E., Bakker, A. B., Nachreiner, F., & Schaufeli, W. B. (2001). The job demands-resources model of burnout. *J. Applied Psychology, 86*(3), 499–512.
- Eastwood, J. D., Frischen, A., Fenske, M. J., & Smilek, D. (2012). The unengaged mind. *Perspectives on Psychological Science, 7*(5), 482–495.
- Festinger, L. (1957). *A Theory of Cognitive Dissonance*. Stanford UP.
- Frederick, S., & Loewenstein, G. (1999). Hedonic adaptation. In Kahneman, Diener & Schwarz (Eds.), *Well-Being*. Russell Sage.
- Gross, J. J. (1998). The emerging field of emotion regulation. *Review of General Psychology, 2*(3), 271–299.
- Hayes, A. F. (2018). *Introduction to Mediation, Moderation, and Conditional Process Analysis* (2nd ed.). Guilford.
- Imai, K., Keele, L., & Tingley, D. (2010). A general approach to causal mediation analysis. *Psychological Methods, 15*(4), 309–334.
- Kurzban, R., Duckworth, A., Kable, J. W., & Myers, J. (2013). An opportunity cost model of subjective effort and task performance. *Behavioral and Brain Sciences, 36*(6), 661–679.
- Lazarus, R. S. (1991). *Emotion and Adaptation*. Oxford UP.
- Maister, D. H. (1985). The psychology of waiting lines. In Czepiel et al. (Eds.), *The Service Encounter*. Lexington.
- Rothbaum, F., Weisz, J. R., & Snyder, S. S. (1982). Changing the world and changing the self. *J. Personality and Social Psychology, 42*(1), 5–37.
- Ryan, R. M., & Connell, J. P. (1989). Perceived locus of causality and internalization. *J. Personality and Social Psychology, 57*(5), 749–761.
- Ryan, R. M., Rigby, C. S., & Przybylski, A. (2006). The motivational pull of video games. *Motivation and Emotion, 30*, 347–363.
- Scherer, K. R. (2001). Appraisal considered as a process of multilevel sequential checking. In Scherer, Schorr & Johnstone (Eds.), *Appraisal Processes in Emotion*. Oxford UP.
- Smith, C. A., & Ellsworth, P. C. (1985). Patterns of cognitive appraisal in emotion. *J. Personality and Social Psychology, 48*(4), 813–838.
- Westgate, E. C., & Wilson, T. D. (2018). Boring thoughts and bored minds: The MAC model of boredom and cognitive engagement. *Psychological Review, 125*(5), 689–713.
