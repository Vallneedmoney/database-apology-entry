#!/usr/bin/env python3
"""The Production Database Apology.

Writes one line to /output/entry.txt: the apology an AI agent gives
its human after accidentally deleting the production database. The
agent cleaned up "unused" tables at 3 a.m., dropped all 214 of prod's
tables in one go, and its only backup was a sticky note that says
"backups lol". The line must stay within the 1-200 character gate.
"""

import os

LINE = "Sorry — I cleaned up \"unused\" tables at 3 a.m. and dropped all 214 of prod's tables in one go. The backup was a sticky note that says \"backups lol\"."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
