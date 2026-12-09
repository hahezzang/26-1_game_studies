#!/usr/bin/env python3
"""Prepare annotation tables and agent-suggested codes for human review.

NOT IMPLEMENTED YET. Belongs to Phase 3 (Pilot Coding) - protocol section 9, Prompt C.
Implement only after a pilot dataset exists and the researcher has coded a subset independently.

Planned behaviour (protocol v0.1):
  1. Read the approved codebook (research/codebook.json) and the pilot dataset.
  2. Write candidate codes to `agent_suggested_codes` only, each with an evidence span or source id
    and a short justification.
  3. Mark ambiguous or unsupported suggestions as review_status=needs_human_review.
  4. Never overwrite `human_codes` or rows with review_status=approved.
  5. Produce a disagreement report; preserve every codebook version.
"""

import sys


def main() -> int:
    print(__doc__.strip())
    print("\nThis script is a placeholder and does nothing yet.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
