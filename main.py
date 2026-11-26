#!/usr/bin/env python3
"""Entry program for make.fun's "One Word, First Thought" bounty.

The program writes the first word of the morning — "Snooze", a negotiation
the sleeper always loses — to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

ENTRY_TEXT = "Snooze"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
