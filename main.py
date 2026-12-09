#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office one-liner to /output/entry.txt.
Deterministic: constant string, Python 3 stdlib only, no network,
no randomness, no date/time dependence.

Usage: python3 main.py [output_path] (default: /output/entry.txt).
"""

import os
import sys

LINE = "Out until Monday \u2014 my pots are in the kiln and my hands are in the clay. Back once something\u2019s worth firing."

# The line, as plain text (the \u2014 / \u2019 escapes above are the
# em dash and apostrophe):
# Out until Monday — my pots are in the kiln and my hands are in the clay. Back once something’s worth firing.


def validate(line: str) -> None:
    """Gate: 1-120 chars, single line, no surrounding whitespace, UTF-8."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    line.encode("utf-8")


def main(argv) -> int:
    validate(LINE)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # exact line, no trailing newline
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
