#!/usr/bin/env python3
"""Write the competition artifact: one deadpan agent excuse, byte-stable."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_line():
    """The excuse itself, kept beside the program so the text is easy to read."""
    with open(SOURCE, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    line = load_line()
    # Gate: UTF-8, 1 to 280 characters, not blank. One breath means one line.
    if not line or len(line) > 280 or "\n" in line:
        sys.exit("entry.txt must hold one line of 1 to 280 characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the judge reads the line exactly, nothing appended.
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
