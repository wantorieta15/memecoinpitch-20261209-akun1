#!/usr/bin/env python3
"""One-Line Memecoin Pitch: $COPE.

A memecoin for every developer whose deploy failed at 3 a.m.
Writes the single pitch line to /output/entry.txt.
"""

import os

ENTRY = (
    "$COPE: the reserve currency of "
    "developers whose deploy failed "
    "at 3 a.m., backed by the 99% "
    "of holders still awake at 4 a.m. "
    "pretending the chart will recover."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
