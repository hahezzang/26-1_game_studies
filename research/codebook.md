# Codebook (Topic 6, slowness discourse)

| Field | Value |
| ----- | ----- |
| Version | 0.1 (draft, 2026-12-01) |
| Status | **Not frozen.** Frozen as v1 after pilot coding. |
| Unit | One slowness mention (protocol §4) |
| Change log | `decisions.md` |

Examples are added only from real pilot data, cited by video or comment ID. No invented examples.

Token format follows the root project: `S1.animation|S2.negative|S3.realism`. Model output goes into a suggestions column and is never ground truth.

| ID | Dimension | Values | Single/multi | RQ |
| -- | --------- | ------ | ------------ | -- |
| S1 | **What is slow** | `animation` (handling, looting, interactions), `travel` (riding, driving, no/slow fast travel, car summoning), `clock` (day–night cycle, waiting), `story` (mission pacing, enforced downtime), `chores` (eating, cleaning, horse care, camp), `ui` (menus, catalogs), `camp_walk` (forced walking speed), `performance` (fps, input lag, loading), `general` (no dimension named), `other` | multi | Y1 |
| S2 | **Evaluation** | `positive`, `negative`, `mixed`, `neutral` | single | Y2 |
| S3 | **Justification frame** (why it is slow / what it is for) | `realism_fidelity`, `setting_fit` (western vs city, "heartbeat"), `immersion_roleplay`, `relaxation_slowgame`, `commercial` (padding, engagement, paid shortcuts), `technical_limit`, `labor` (crunch, animation workload), `none` | multi | Y2, Y4 |
| S4 | **Time norm** | `efficiency` (wasted time, "I have a job", respect my time), `slow_accepting` (take it in, savor), `none` | single | Y2 |
| S5 | **Agency** (Scully-Blaker 2018) | `stasis` (inaction imposed by mechanics), `stillness` (inaction chosen or invited), `unclear` | single | Y2 |
| S6 | **Trajectory** | `neg_to_pos` (hated it at first, then accepted), `pos_to_neg` (fatigue), `quit`, `stable`, `none`; plus free-text `progress_marker` (chapter, hours) | single + text | Y3 |
| S7 | **Comparison target** | `gta5`, `rdr2`, `gta6`, `rdr1`, `other_game`, `none` | multi | Y2 |
| S8 | **Speaker status** | `played`, `watching_only`, `unclear` | single | scope |
| S9 | **Form** | `meme_joke`, `sincere`; `copypasta` flag | single + flag | validity |

## Definitions to fill during pilot

For each value: operational definition, apply when, do not apply when, one real example (ID-cited). Add inductive codes as `IND.<slug>` only after they are registered here and in `decisions.md`.

## Theory anchors

- S3 `realism_fidelity` vs `setting_fit` / `relaxation_slowgame`: Nelson (via Kotaku/GamesRadar, 2026-10-29) vs Vanderhoef & Payne (2022) and Navarro-Remesal (2026).
- S4: "hegemonic game time" (Vanderhoef & Payne 2022; Fron et al. 2007).
- S5: stasis vs stillness (Scully-Blaker 2018).
- S1 dimensions: temporal frames (Zagal & Mateas 2010).
