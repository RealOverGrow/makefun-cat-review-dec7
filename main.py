#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review to entry.txt in the output directory.
Gate (from the competition): exactly one line of UTF-8 text, 1-120
characters, not only whitespace. The program asserts the gate before
writing, so a line that breaks it can never be submitted.
Standard library only; no network, no secrets.
"""

import os
import sys

# The chosen line (96 characters). Drafted from 8 candidates; this one won
# because it is the only candidate that covers all four beats the brief
# names -- food service, closed doors, laptop as a bed, 3am zoomies -- in
# a genuine review voice, with the kicker ("apparently illegal") landing
# in the last clause.
LINE = "Three stars: warm laptop, late food, every door shut, and my 3am zoomies are apparently illegal."


def main():
    line = LINE
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert len(line) <= 120, (
        f"entry is {len(line)} characters, over the 120-character gate"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
