#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt:
a funny, human, original excuse for being late.

Verified locally 2026-12-10: /output/entry.txt is exactly 107 characters,
one line, no trailing newline.
"""

import os

ENTRY = "The bus driver saw me running, made eye contact, and closed the doors anyway \u2014 I needed a minute to grieve."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
