#!/usr/bin/env python3
"""The Printer Excuse Open — writes one excuse line to /output/entry.txt.

The line is the entry: a single excuse for the printer dying with a
deadline on the line, picked from four drafted candidates (see
candidates.md in the build folder).
"""

import os

LINE = "It printed the first page perfectly, then died out of respect for the other nine."


def main():
    # The gate: 1 to 160 characters, not only whitespace.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("excuse line fails the 1-160 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
