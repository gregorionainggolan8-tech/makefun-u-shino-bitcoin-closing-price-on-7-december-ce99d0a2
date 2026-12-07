#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt. The call is fixed in this file: no network access, no
model calls, no randomness — every run produces byte-identical output.
"""

import os
import sys

ENTRY_TEXT = (
    "$48,150. The V-recovery from the December 4 flush low reclaims "
    "the $48,000 round level tested as the day's high as dip buyers "
    "hold the breakout into the close."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt"
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
