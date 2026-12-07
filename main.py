#!/usr/bin/env python3
"""One Perfect Dish: sate ayam, pitched in a single line.

Writes exactly one line (1-280 chars, UTF-8) to /output/entry.txt.
Deterministic: the same bytes on every run. Stdlib only.
"""

import os

ENTRY = (
    "Sate ayam: ten skewers over glowing charcoal, peanut sauce thick enough "
    "to stand a spoon in, smoke in your hair \u2014 "
    "the burnt edge isn't a mistake, it's the bite everyone fights over."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
