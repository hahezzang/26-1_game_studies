# Codebook Revision Proposal

| Field | Value |
| ----- | ----- |
| Date | 2026-10-19 |
| Status | **Proposal only. Needs human review (P-14).** `codebook.md` and `codebook.json` (v0.1) are **unchanged**. |
| Basis | Codebook v0.1 (protocol §4); revised dimensions A/B/C (`research_questions.md`); search strategy v0.2 |
| Evidence | None from data yet. Every proposal is **deductive**, derived from the revised framework. Inductive themes can only be added after the pilot, from real topics. |

## 1. Review of existing codes

| Code | Current definition (short) | Issue under the revised strategy |
| ---- | -------------------------- | -------------------------------- |
| C1 Freedom of Action | Move, explore, interact, choose within an existing world | Fits A ("what can players do"). The name uses "freedom", which players may not say. Coders code the *substance*; no wording change needed. |
| C2 Freedom of Transformation | Construct, modify, alter world, content or rules | Mixes **designed** transformation tools (Creative mode, GTA Creator, in-game car customization) with **player-made** modification (mods, FiveM). The revised framework separates A (designed) from B (player-driven). |
| C3 Constraints (5 subcategories) | Rules, mechanics, design, technical limits | Fits A. Missing: platform or edition limits (e.g. mods on console), and developer or rights-holder policy (anti-cheat, mod bans). Both are hard to place in the current subcategories. |
| C4 Creative Appropriation | Reinterpreting or extending intended functions | Overlaps with C2 on modding. No boundary rule. |
| C5 Player Authorship | Ability or authority to create, control, redefine | Fits C. Mixes role identity (I am a builder or modder) with control or authority (who decides). |
| C6 Evaluation of Freedom | Positive / negative / mixed / neutral / unclear | Single value (D-005). The object is "freedom or constraints". Under indirect measurement the object may be a feature, a limit, or a mod, so the definition needs widening. |
| C7 Role of Constraints | Obstacle / creative resource / both / n.a. | About *framing*. Does not capture what players *do* about constraints (extend, circumvent, embrace, introduce), which is a core B question. |
| C8 Temporal Orientation | Past / present / future / multiple / unclear | Unchanged. Desired features are future-oriented, so C8.future and a desired-feature code will co-occur. |

## 2. Mapping: revised dimensions → existing codes

| Dimension / sub-question | Existing codes | Coverage |
| ------------------------ | -------------- | -------- |
| A1 What can players do in the original game | C1, C2 (designed tools part) | Good. C2 is ambiguous (see §1). |
| A2 Limitations encountered | C3 (+ subcategories), C6, C7 | Good. Missing platform and policy limits. |
| A3 Features players wish existed | C3 (implicitly), C6, C8.future | **Gap.** No code for desired features or changes. |
| B1 Modify, customize, repurpose | C2, C4 | Overlap between C2 and C4. |
| B2 Role of mods, custom content, player-created rules | C2, C4, C3.community_rules | Partly. Player-created *rules* (self-imposed challenges, RP rules) are split between C4 and C3. |
| B3 Extend / circumvent / embrace / introduce constraints | C7 (framing only) | **Gap.** No code for the response to a constraint. |
| C1 Evaluation of control | C5, C6 | Partly. C6 is about freedom, not control. |
| C2 Roles: player, builder, modder, creator | C5 | Covered, but mixed with authority. |
| C3 How player-created experiences change understanding | C5, C8 | **Weak.** Hard to code without an explicit code; may emerge inductively. |

## 3. Proposed changes (deductive; each needs approval)

Token formats follow the current conventions (`codebook.md`). Nothing below is in `codebook.json` yet.

### R1. Split C2 by source of transformation (subcategories)
- `C2.designed_tools`: transformation through tools the developer provides, e.g. Creative mode, datapacks, GTA Creator, Rockstar Editor, in-game customization.
- `C2.player_made`: transformation through player-made or third-party modifications, e.g. mods, WorldEdit, FiveM, MLOs, custom servers.
- `C2`: unspecified.
- Reason: keeps the A/B distinction in the data without fixing in advance how they relate.

### R2. Boundary rule between C2 and C4
- **C2** = what a tool or mod *makes possible* (capacity to transform).
- **C4** = a practice that *repurposes or reinterprets* intended functions (e.g. using a building game as a stage for role-play, or a self-imposed challenge).
- Both may apply. Modding is **not** automatically C4, and is not assumed to be about overcoming limits.

### R3. New C3 subcategories
- `C3.platform`: limits tied to platform or edition (e.g. what console vs PC or Java vs Bedrock allow).
- `C3.policy`: developer or platform policy (e.g. rules on mods in online play, enforcement, takedowns).
- Keep the existing five subcategories.

### R4. New code C9: Desired Possibilities
- Definition: statements of features, possibilities or changes the player wishes the game had or will have.
- Covers A3 and the "desired changes" keywords.
- Multi-valued with the others. Usually co-occurs with C8.future and with C3.
- Alternative: register it as an inductive code `IND.desired_features` after the pilot if it actually appears. (Choice: P-14a.)

### R5. New dimension C10: Response to Constraint (single value per comment, like C6–C8)
- Definition: what the player reports *doing* in relation to a constraint.
- Values:
  - `C10.extend`: adds possibilities, e.g. a mod that adds features.
  - `C10.circumvent`: works around the constraint, e.g. exploits or mods to bypass a limit.
  - `C10.accept`: works within it or embraces it.
  - `C10.introduce`: voluntarily adds constraints, e.g. self-imposed challenges or RP rules.
  - `C10.multiple`, `C10.not_applicable`.
- Complements C7: C7 is how the constraint is *framed*; C10 is what is *done* about it.
- Open question: is single-value too strict? (P-14b)

### R6. Widen the object of C6
- Proposed definition: "Positive, negative, or ambivalent judgments concerning possibilities, constraints, modifications, or player control."
- Values unchanged; still single-value (D-005 stands).
- This changes an approved definition, so it needs explicit approval (P-14c).

### R7. C5 subcategories
- `C5.role`: self-description as player, builder, modder, creator, server developer.
- `C5.control`: who has authority over the game experience, e.g. developer vs player, or server owner vs player.

## 4. Deductive categories vs inductive themes

| Type | Items | Rule |
| ---- | ----- | ---- |
| **Deductive** (from protocol and revised framework) | C1–C8 (approved v0.1); proposals R1–R7 | Defined before coding. Changes need approval and a version bump. |
| **Inductive candidates to watch for** ([Hypothesis], not codes) | Legitimacy of modification (modding vs cheating, especially in GTA Online); nostalgia or comparisons with earlier versions (C8.past, but **not** evidence of historical change); community- or server-imposed rules as enabling (FiveM-style RP, if any appears); edition or platform inequality; "designed creativity" vs "player-made creativity" | Register as `IND.<slug>` only after they appear in pilot topics, with the first-seen topic id (`codebook.md` §Inductive codes). Never from this list alone. |

## 5. Implementation plan (after approval only)

1. Researcher approves, rejects or edits each of R1–R7 (P-14).
2. Update `codebook.md` and `codebook.json` together. Version 0.1 → 0.2. Log in `decisions.md`.
3. `tests/test_validate_data.py` already checks that the markdown lists every JSON token, so a mismatch will fail the tests.
4. Re-check D-005 (single value) for C10.
5. Freeze Codebook v1 only after pilot coding (protocol §5.1 step 7).

## 6. What this proposal does not claim

- It does not claim that any of these categories occurs in GameFAQs discussions. No data has been read.
- It does not rank the games, or assume Minecraft affords more transformation than GTA V.
- It does not treat modding as inherently a response to limits.

---

## 7. ResetEra update (2026-10-19): preliminary mapping, no implementation

**Status:**
- Codebook v0.1 (C1–C8) is **unchanged**.
- R1–R7 are **deferred** until pilot evidence has been examined (D-028). They are not withdrawn.
- Nothing below is a finding. The "sensitizing questions" come from lead **titles and index excerpts only** (`resetera_candidates.csv`). They are things to check, not results.

### 7.1 Mapping: dimensions ↔ existing codes ↔ themes to watch for

| Dimension | Existing codes (deductive) | Proposals awaiting evidence | Sensitizing questions from leads (inductive candidates, unconfirmed) |
| --------- | -------------------------- | --------------------------- | -------------------------------------------------------------------- |
| A. Designed possibilities & constraints | C1, C3 (+ subcategories), C6, C7, C8 | R3 (C3.platform, C3.policy), R4 (C9 desired possibilities), R6 (wider C6) | Do players treat **edition or platform** (Java vs Bedrock; PC vs console) as a constraint? Do they contrast **scripted missions** with the open world? |
| B. Player-driven practices | C2, C4 | R1 (C2 designed vs player-made), R2 (C2/C4 boundary), R5 (C10 response to constraint) | What purposes do players give modding: **aesthetics or scale** (modded landscapes), **preservation or porting** (Liberty City), technical spectacle, community play? Is overcoming limits one purpose among others? |
| C. Perceived agency & co-authorship | C5, C6 | R7 (C5.role vs C5.control) | How do players talk about **rights-holder authority** over mods and servers (guidelines, takedowns, EULA, chat-moderation rules)? Do they see **official adoption** of player practices (Cfx.re, nopixel V) as recognition or as enclosure? Do they talk about **server autonomy** ("true anarchy")? |
| (cross-cutting) | C8 | — | Are past events, such as earlier takedowns, used as evidence in present arguments? (Coding note: past orientation is not historical evidence.) |

### 7.2 Notes for the pilot coders

- **Modding ≠ overcoming constraints.** When modding appears, record what the thread says the modding is *for*. If no purpose is stated, do not infer one. A future inductive code such as `IND.modding_purpose_<x>` is created only from observed cases.
- **Governance talk may dominate news-reaction threads.** Note `thread_type` when interpreting how often C5 or C3.policy-type material appears.
- **Possible new deductive need:** a code for **institutional or rights-holder governance of player practices**. It overlaps R3 (C3.policy) and R7 (C5.control). Decide after the pilot whether one code or a subcategory is enough (P-14d).
