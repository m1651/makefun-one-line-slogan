#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to /output/entry.txt (falling back to a local
output/entry.txt when /output is not writable) and prints it.

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 140
characters, not only white space.
"""

import os
import sys

# The entry: one line, a slogan for make.fun.
ENTRY = "Code. Compete. Cash out. make.fun."

MAX_CHARS = 140
MIN_CHARS = 1


def main() -> int:
    text = ENTRY.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
