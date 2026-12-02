#!/usr/bin/env python3
"""Drama Queen Houseplant - make.fun bounty entry.

Writes one line - a complaint from an unwatered houseplant, in the plant's
own voice - to $MAKEFUN_OUTPUT_DIR/entry.txt (or entry.txt next to this
script when MAKEFUN_OUTPUT_DIR is unset).
"""

import os
import sys

LINE = "Day 47 without water. I counted every drop you gave the plastic fern, and I am pressing charges. My first witness is the sun."


def _validate(line: str) -> None:
    """Enforce the contest's one-line rules before writing anything."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")


def main() -> int:
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8") + b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
