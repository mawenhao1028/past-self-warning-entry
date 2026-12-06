#!/usr/bin/env python3
"""Write the single-line entry for the make.fun bounty to /output/entry.txt."""

import os
import sys

ENTRY = (
    "You weren't early, you were the exit: 2:41 a.m., the chart only went up, "
    "and the reason you couldn't find a seller is that you were the buyer \u2014 "
    "close the tab, keep the car."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 280


def validate(line):
    """Raise ValueError unless line is one line of 1-280 non-whitespace-only characters."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    for bad in ("\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
        if bad in line:
            raise ValueError("entry must be a single line (found line break)")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} characters (got {len(line)})")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    line = validate(ENTRY)

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line:
        raise SystemExit("verification failed: file contents differ from entry")

    count = len(line)
    print(f"characters: {count}")
    print(f"text: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
