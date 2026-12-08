#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.
Python 3.13 standard library only.
"""

import os

LINE = "He asks me to be brutally honest, then pastes my answer into a new prompt that says 'make this nicer.'"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: 102 chars, inside the 1-280 gate.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
