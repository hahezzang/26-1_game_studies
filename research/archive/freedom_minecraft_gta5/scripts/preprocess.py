#!/usr/bin/env python3
"""Convert approved raw exports into data/processed/threads.csv and comments.csv.

NOT IMPLEMENTED YET. Belongs to Phase 2 (Feasibility and Collection).
Implement only after an authorized collection method is recorded in research/decisions.md (protocol 6, collection gate).

Planned behaviour (protocol v0.1):
  1. Read only files produced by an approved access method (research/decisions.md).
  2. Drop identity fields; replace usernames with local pseudonymous ids only where permitted,
    keeping any mapping in data/private/ (git-ignored).
  3. Normalise timestamps to ISO 8601 UTC (YYYY-MM-DDTHH:MM:SSZ).
  4. Keep parent-child links and depth; record deleted/removed/inaccessible comments in `availability`.
  5. Store `body` only if storage is permitted.
  6. Run scripts/validate_data.py on the output.
"""

import sys


def main() -> int:
    print(__doc__.strip())
    print("\nThis script is a placeholder and does nothing yet.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
