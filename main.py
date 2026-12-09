#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office one-liner to entry.txt.
Deterministic: constant string, Python 3 stdlib only, no network,
no randomness, no date/time dependence.
"""

import sys
from pathlib import Path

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
    out = Path(argv[1]) if len(argv) > 1 else Path("entry.txt")
    out.write_text(LINE, encoding="utf-8")  # exact line, no trailing newline
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
