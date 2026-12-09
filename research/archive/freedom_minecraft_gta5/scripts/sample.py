#!/usr/bin/env python3
"""Select the pilot and main samples from research/screening_log.csv.

NOT IMPLEMENTED YET. Belongs to Phase 2 (Feasibility and Collection).
Implement only after the researcher approves search terms and screens pilot threads.

Planned behaviour (protocol v0.1):
  1. Use only threads with decision=include in the screening log.
  2. Stratify by game x theme_stratum (provisional targets in protocol 2.3).
  3. Apply the comment-selection rule fixed during the pilot (protocol 2.3); never all comments by default.
  4. Use a recorded random seed so the selection can be reproduced.
  5. Detect duplicate / cross-posted threads (criterion E3).
"""

import sys


def main() -> int:
    print(__doc__.strip())
    print("\nThis script is a placeholder and does nothing yet.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
