# Design-status table (structure fixed from the game side) — draft v0.1, 2026-12-10

Purpose: remove circularity from the voluntariness study. `structure` is no longer judged from the comment. Each slow
activity gets its design status **from game documentation first** (this table). Comments are then only asked *which
activity they talk about* (`object`), and the status is looked up here.

File: `research/design_status_table.csv` (one row per game × activity).

| Column | Meaning |
|---|---|
| design_status | **V** voluntary: no progress or loss if skipped. **I** instrumental: optional in principle but needed for progress, money, upgrades or bond. **F** forced: cannot be skipped and set by the game, server or another role |
| condition_or_note | When the status holds; default state at first play |
| shortcut_available | Ways the game lets you shorten it (fast travel, taxi skip, auto-ride, cutscene skip). Kept as a separate variable: a shortcut that costs money or must be unlocked does not turn F into V |
| confidence | high = documented in a guide, wiki, manual or official support page; medium = design fact without a single citable page, or depends on interpretation |
| sources | URLs for RDR2 / GTA V. For RP servers: S = bongnudo.site page, N = namu.moe page (crawled 2026-12-06, `data/rp/raw/docs/`) |

## Rules
1. **Default first-play state.** RDR2 fast travel exists but needs Chapter 2 and $545 of camp upgrades, so travel between missions stays **F**. Unlocked shortcuts go in `shortcut_available`.
2. **Split broad activities by purpose.** "Riding" is F when it is to or between missions, V when it is free roaming. A comment that names travel without purpose is coded `travel_unspecified` → status **U** (excluded from the main test, kept for sensitivity analysis).
3. **Activities with a status that depends on framing** (RP fishing as a job vs as hanging out; RDR2 hygiene) are marked `confidence = medium`. Report results with and without them.
4. Vehicle speed in GTA V (`vehicle_speed`) is a property of a chosen vehicle, not slowness of play. It is analysed separately.
5. **The team reviews and freezes this table before the extraction run.** After the freeze, rows may be added only with a note in `decisions.md`.

## Open points for review
- RDR2 `cutscenes`: most are skippable (hold prompt), so is this F or I? Proposed: F only for complaints about unskippable or long forced scenes. Otherwise merge into `story_pacing`.
- GTA V `mission_travel`: a taxi skip exists from the start. Should it stay F (default play drives), or become I?
- Korean RP `travel`: on 봉누도 it is F (citizenship limits), on 봉누도 2 / 콩밥특별시 it is I. Confirm with the design analysis.

## Next step (after review)
Activity-only extraction prompt: "Which activity from this list is the comment evaluating? (one id or `none`)". No voluntariness judgement. Then map to this table and re-run A–D of `scripts/vif/10_theory_tests.py`, with `structure` coming from the table.
