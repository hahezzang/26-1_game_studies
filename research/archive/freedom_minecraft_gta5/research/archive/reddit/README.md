# Archived: Reddit planning materials

**Status: archived 2026-10-19 (decision D-015). Not in use.** Kept so the Reddit route can be reopened, and so the record shows why the project moved to GameFAQs.

| File | What it is |
| ---- | ---------- |
| `collection_feasibility.md` | Phase 2 Reddit access assessment (2026-10-19). Main finding: Reddit names Reddit for Researchers as its only authorized research route. |
| `schemas_v0.1/search_log.schema.json`, `schemas_v0.1/screening_log.schema.json` | Reddit-specific log schemas (v0.1, with a `subreddit` column). Replaced by the platform-neutral v0.2 schemas in `schemas/`. |
| `schemas_v0.1/*_template_v0.1.csv` | Header-only log templates matching the v0.1 schemas. |

These files are no longer checked by `scripts/validate_data.py`.

Reddit-related text that stays where it is:
- `research/protocol.md` is the verbatim protocol v0.1, which was written for Reddit. Its research questions, theoretical framework and codebook still apply. The platform change is recorded as amendment D-015 and is not edited into the protocol text.
- `schemas/threads.schema.json` still has a `subreddit` field. It will be revised before any thread-level data is stored (open item P-8 in `decisions.md`).
