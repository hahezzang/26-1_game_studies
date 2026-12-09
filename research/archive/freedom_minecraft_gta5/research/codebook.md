# Codebook

| Field | Value |
| ----- | ----- |
| Version | 0.1 (preliminary) |
| Status | **Not frozen.** Codebook v1 is frozen only after pilot coding (protocol §5.1 step 7). |
| Machine-readable copy | `research/codebook.json` (keep the two in sync) |
| Change log | `research/decisions.md` |

Coding combines deductive categories (below, from protocol §4) with inductive categories found during pilot reading. **Multiple codes may apply to one comment.**

## How codes are recorded

In `comments.csv`, the `human_codes` and `agent_suggested_codes` columns hold tokens separated by `|`:

- category: `C1`, `C2`, `C4`, `C5`
- constraint subcategory: `C3` (unspecified) or `C3.mechanical`, `C3.technical`, `C3.narrative`, `C3.community_rules`, `C3.resource`
- dimension value: `C6.positive`, `C7.resource`, `C8.past`, and so on (one value per dimension per comment; see decision D-005)
- inductive code: `IND.<slug>`, only after it is registered below and in `codebook.json`

Example token string (format only, not a real coding): `C2|C3.technical|C6.mixed|C7.obstacle|C8.present`

`agent_suggested_codes` are suggestions. They are never treated as validated ground truth (protocol §5.2).

## Example policy

Examples are added **only** from real pilot data, cited by `comment_id` / `thread_id`. Paraphrase where an exact quotation creates re-identification risk (protocol §6). Do not write invented examples into this file.

---

## C1. Freedom of Action

**Definition (protocol):** Freedom to move, explore, interact, or choose actions within an existing world.

**Relevant topics:** open-world exploration; driving and interaction; mission choices; activities available to players.

**Operational definition (pilot):** _TBD_

**Apply when:** _TBD_

**Do not apply when / boundary with other codes:** _TBD_

**Examples (source IDs from pilot):** _none yet_

## C2. Freedom of Transformation

**Definition (protocol):** Freedom to construct, modify, or alter the world, its content, or its rules.

**Relevant topics:** Minecraft building and terrain alteration; world editing; GTA Creator and custom maps; mods and custom environments.

**Operational definition (pilot):** _TBD_

**Apply when:** _TBD_

**Do not apply when / boundary with C4:** _TBD_

**Examples (source IDs from pilot):** _none yet_

## C3. Constraints

**Definition (protocol):** References to rules, mechanics, design decisions, or technical limitations that restrict player action.

| Token | Subcategory | Operational definition (pilot) |
| ----- | ----------- | ------------------------------ |
| `C3.mechanical` | Mechanical constraints | _TBD_ |
| `C3.technical` | Technical constraints | _TBD_ |
| `C3.narrative` | Narrative constraints | _TBD_ |
| `C3.community_rules` | Community/server rules | _TBD_ |
| `C3.resource` | Resource constraints | _TBD_ |

**Examples (source IDs from pilot):** _none yet_

## C4. Creative Appropriation

**Definition (protocol):** Player practices that reinterpret or extend the game's intended functions.

**Relevant topics:** unconventional uses of mechanics; modding; custom challenges; emergent forms of play; repurposing existing spaces.

**Operational definition (pilot):** _TBD_

**Boundary with C2 (modding appears in both):** _TBD_

**Examples (source IDs from pilot):** _none yet_

## C5. Player Authorship

**Definition (protocol):** Discussions about players' ability or authority to create, control, or redefine game experiences.

**Relevant topics:** players as builders or creators; control over servers or worlds; ownership of player-created experiences; developer versus player authority.

**Operational definition (pilot):** _TBD_

**Examples (source IDs from pilot):** _none yet_

## C6. Evaluation of Freedom

**Definition (protocol):** Positive, negative, or ambivalent judgments concerning freedom or constraints.

| Token | Value | Operational definition (pilot) |
| ----- | ----- | ------------------------------ |
| `C6.positive` | Positive | _TBD_ |
| `C6.negative` | Negative | _TBD_ |
| `C6.mixed` | Mixed/ambivalent | _TBD_ |
| `C6.neutral` | Neutral/descriptive | _TBD_ |
| `C6.unclear` | Unclear | _TBD_ |

## C7. Role of Constraints

**Definition (protocol):** Whether constraints are framed as limiting or enabling meaningful play.

| Token | Value | Operational definition (pilot) |
| ----- | ----- | ------------------------------ |
| `C7.obstacle` | Constraint as obstacle | _TBD_ |
| `C7.resource` | Constraint as creative resource | _TBD_ |
| `C7.both` | Both | _TBD_ |
| `C7.not_applicable` | Not applicable | _TBD_ |

## C8. Temporal Orientation

**Definition (protocol):** The time frame referenced by the discussion.

| Token | Value | Operational definition (pilot) |
| ----- | ----- | ------------------------------ |
| `C8.past` | Past | _TBD_ |
| `C8.present` | Present | _TBD_ |
| `C8.future` | Future | _TBD_ |
| `C8.multiple` | Multiple | _TBD_ |
| `C8.unclear` | Unclear | _TBD_ |

**Coding note (protocol):** Historical orientation is not evidence that the author's claim about the past is accurate.

---

## Inductive codes (added during pilot)

Register each new code here **and** in `codebook.json` → `inductive_codes` (`{"id": "IND.<slug>", "label": ..., "definition": ..., "added_in_version": ..., "first_seen": "<comment_id>"}`), and log it in `decisions.md`.

| Token | Label | Definition | Added in version | First seen (source ID) |
| ----- | ----- | ---------- | ---------------- | ---------------------- |
| | | | | |

## Ambiguous cases (pilot)

Record here, or in `coding_memos.md`, and resolve before freezing v1.

| Source ID | Codes in question | Issue | Resolution | Date |
| --------- | ----------------- | ----- | ---------- | ---- |
| | | | | |
