#!/usr/bin/env python3
"""Descriptive comparison of Minecraft and GTA V on the approved coding dataset.

NOT IMPLEMENTED YET. Belongs to Phase 4 (Main Analysis) - protocol section 9, Prompt D.
Implement only after Codebook v1 is frozen and the approved coding dataset exists.

Planned behaviour (protocol v0.1):
  1. Use only rows with review_status=approved.
  2. Report denominators and missing data for every table.
  3. Produce game-by-code and environment-by-code frequency tables in outputs/tables/.
  4. Do not present frequencies as population estimates or differences as significant
    without an appropriate analysis.
  5. Link every example to a traceable source id; keep description separate from interpretation.
"""

import sys


def main() -> int:
    print(__doc__.strip())
    print("\nThis script is a placeholder and does nothing yet.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
