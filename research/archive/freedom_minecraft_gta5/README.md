# Player Freedom in Minecraft and GTA V: a Community Discourse Analysis

Game Studies final project (2026-1). A comparative qualitative discourse analysis of player discussions about player freedom in Minecraft and GTA V, supported by descriptive statistics and gameplay evidence.

**Community source: ResetEra** (primary), with NeoGAF as backup (amendment D-025, 2026-10-19). ResetEra is a general gaming forum, so findings describe how the two games are discussed there, not each game's own community. Earlier Reddit and GameFAQs plans are archived in [research/archive/](research/archive/). Source comparison: [research/community_sources.md](research/community_sources.md).

**Main RQ:** How has player freedom evolved from acting within game worlds to reshaping them?

**Provisional community analysis RQ (CRQ, provisional):** How do Minecraft and GTA V players discuss the possibilities and limitations of their game worlds, and how do they extend these possibilities through player-driven practices? Analysed along three dimensions: A. designed possibilities and constraints, B. player-driven practices, C. perceived agency and co-authorship.

The full plan is in [research/protocol.md](research/protocol.md) (v0.1). The research questions are in [research/research_questions.md](research/research_questions.md).

## Current status

| Phase (protocol §8) | Status |
| ------------------- | ------ |
| 1. Research design | Done. Confirmed decisions D-005, D-008 to D-012 in `research/decisions.md`. |
| 2. Feasibility and collection | ResetEra pilot prepared (`research/resetera_pilot.md`); 22 unverified leads from the search-engine index (`research/resetera_candidates.csv`). Agent recommendation: **Revise** (D-030). **Nothing collected or screened.** Gate closed pending P-1 and P-2. |
| Codebook | v0.1 unchanged. Proposals R1–R7 deferred until pilot evidence (D-028); preliminary mapping in `research/codebook_revision_proposal.md` §7. |
| 3–5 | Not started. |

The repository contains no posts, comments, quotations or findings. The only source URLs are the unverified thread leads in `research/resetera_candidates.csv`, taken from the search-engine index. The only data rows are synthetic test fixtures under `tests/fixtures/synthetic/`.

## Layout

```text
26-1_game_studies/
├── README.md
├── requirements.txt
├── .gitignore
├── research/
│   ├── protocol.md              research protocol v0.1 (verbatim)
│   ├── research_questions.md    RQs and open Phase 1 decisions
│   ├── search_log.csv           one row per executed search (header only, schema v0.4)
│   ├── screening_log.csv        one row per screened candidate thread (header only, schema v0.4)
│   ├── codebook.md              human-readable codebook template (v0.1, not frozen)
│   ├── codebook.json            machine-readable codebook
│   ├── coding_memos.md          analytic memo template
│   ├── community_sources.md     evaluation of Reddit, GameFAQs, ResetEra, NeoGAF
│   ├── search_strategy.md       ResetEra keyword matrix, "mod" disambiguation, discovery routes (v0.3)
│   ├── resetera_pilot.md        18-thread pilot protocol, feasibility assessment, recommendation
│   ├── resetera_candidates.csv  unverified thread leads (index only)
│   ├── codebook_revision_proposal.md  proposed codebook changes (not applied)
│   ├── archive/reddit/          archived Reddit planning (feasibility report, v0.1 log schemas)
│   ├── archive/gamefaqs_v1/     archived GameFAQs pilot v1 and v0.2 schemas
│   ├── archive/gamefaqs_v2/     archived GameFAQs pilot v2, search strategy v0.2, v0.3 schemas
│   └── decisions.md             decision log and collection-gate checklist
├── schemas/
│   ├── threads.schema.json      thread metadata (protocol §7; GameFAQs revision pending, P-8)
│   ├── comments.schema.json     comment metadata and coding fields (protocol §7)
│   ├── search_log.schema.json
│   ├── screening_log.schema.json  includes criteria I1–I5 / E1–E5
│   └── templates/               header-only threads.csv and comments.csv
├── data/                        git-ignored; empty
│   ├── raw/  processed/  coded/  private/
├── scripts/
│   ├── validate_data.py         implemented
│   ├── preprocess.py            placeholder (Phase 2)
│   ├── sample.py                placeholder (Phase 2)
│   ├── coding_assistant.py      placeholder (Phase 3)
│   └── analyze.py               placeholder (Phase 4)
├── outputs/
│   ├── tables/  figures/
│   └── qualitative_findings.md  template, no findings
└── tests/
    ├── test_validate_data.py
    └── fixtures/synthetic/      SYNTHETIC data, for tests only
```

The placeholder scripts print their planned behaviour and exit with status 2. They should be written only when their phase is approved.

## Setup

Python 3.10 or newer. Validation needs no extra packages.

```bash
cd /home3/hahely/26-1_game_studies
python -m venv .venv && source .venv/bin/activate   # optional
pip install -r requirements.txt                       # optional: only pytest
```

## Validation

```bash
# Validate the codebook, the logs, and any data files that exist
python scripts/validate_data.py

# Make warnings fail too
python scripts/validate_data.py --strict

# Validate files somewhere else
python scripts/validate_data.py --threads path/threads.csv --comments path/comments.csv

# Run the validator's tests (46 tests, synthetic data only)
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest tests
```

Exit status 0 means no errors. Status 1 means errors, or warnings when `--strict` is used. Missing data files are reported as `INFO ... not present` and are not errors, since nothing has been collected yet.

What `validate_data.py` checks:

- **Codebook:** unique ids, every code has a definition, inductive codes are registered as `IND.<slug>`.
- **Search log:** required fields; UTC timestamps; game and theme values.
- **Screening log:** `search_id` exists in the search log and has the same `source_platform`; `include` needs all of I1–I5, a theme stratum, a specific environment and `discussion_relevance` direct or substantive; `exclude` needs a reason; E3 needs `duplicate_of`; a thread can be included once; dates are YYYY-MM-DD; a warning when an included thread falls outside Oct 2023–Oct 2026, has no relevance signals (S1–S6), uses "mod" in the moderation or cheating sense, or has only the opening post. `theme_stratum` must be one of `dimensions`. An include needs a date verified on the page.
- **Threads:** protocol §7 metadata; GTA V single-player, GTA Online and FiveM kept as distinct environments that match the game; `retrieved_utc` ≥ `created_utc`; the query appears in the search log; `included` threads have an include decision in the screening log; a warning for contemporary threads outside Oct 2023–Oct 2026.
- **Comments:** thread exists; parent is the thread or a comment in the same thread; depth = parent depth + 1; code tokens exist in the codebook; C6/C7/C8 take one value each; `approved` needs human codes, so agent suggestions never count as ground truth.
- **Every table:** rejects identity columns (`author`, `username`, `user_id`, ...).

## Next steps

1. Researcher: confirm the ResetEra terms in a browser (P-18). Ask the instructor about excerpts (P-2) and AI tools (P-9).
2. Researcher: decide the outcome (P-24; agent recommends Revise) and the revisions P-19 to P-23, plus the carried-over P-3 to P-7, P-12, P-14, P-17.
3. After approval: check each lead in `research/resetera_candidates.csv` in a browser, then fill the remaining cells with the same procedure for both games (`research/resetera_pilot.md` §7). Validate after each session.
4. Agent: update the feasibility assessment with the verified evidence. Revise the threads/comments schemas (P-8) and the codebook (P-14) only as approved.

## Working rules (from the protocol)

1. **Collection gate.** No collection until every item in the gate table in `research/decisions.md` is done and an authorized method is recorded.
2. **Log as you go.** Every search goes into `search_log.csv`; every candidate thread and its decision goes into `screening_log.csv`.
3. **Human coding is ground truth.** Agent output stays in `agent_suggested_codes` until a human reviews it.
4. **Codebook changes** go into `codebook.md`, `codebook.json` and `decisions.md` together. Freeze v1 before main coding.
5. **No invented content.** Examples, quotations and findings must cite real source IDs. Synthetic data stays in `tests/`.
6. **Privacy.** No usernames or profiles. Any pseudonym mapping goes in `data/private/` and only if genuinely necessary. Paraphrase where quoting risks re-identification.
7. **Descriptive counts are not population estimates.** Report denominators and missing data.
