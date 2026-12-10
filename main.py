#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story to entry.txt.
Stdlib only, no network, deterministic output.
"""

import os

STORY = (
    "I deployed on Friday at 11:47 PM, the migration wiped 40,000 customer "
    "records, and the last backup was from 2019."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
