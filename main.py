#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No network, no randomness, no time dependence:
the output is byte-identical on every run.
"""

import os
import sys

PREDICTION = (
    "By the end of 2027, AI agents will settle more stablecoin volume "
    "than all human traders combined, and the largest crypto wallet "
    "on Earth will belong to no one."
)


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 200 characters, not only white space, and a single line.
    """
    if not line or not line.strip():
        raise SystemExit("gate failed: prediction is empty or whitespace-only")
    if len(line) > 200:
        raise SystemExit(f"gate failed: prediction is {len(line)} chars, max 200")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: prediction must be a single line")


def normalize(line: str) -> str:
    """Collapse any accidental double spaces and strip the ends.

    Keeps the output exactly one sharp sentence with no stray
    whitespace, so the file the grader reads is the line as written.
    """
    return " ".join(line.split())


def main() -> int:
    line = normalize(PREDICTION)
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != line + "\n":
            raise SystemExit("gate failed: written file does not match prediction")
    return 0


if __name__ == "__main__":
    sys.exit(main())
