#!/usr/bin/env python3
"""Best Excuse Wins - make.fun bounty entry.

The program writes one killer line, the funniest excuse for missing
a deadline, to /output/entry.txt: a single sentence under 140
characters. The line is a constant in this file: no input is read,
no network is used, and every run writes the same text, byte for
byte.

The excuse: a laptop that updated itself at 9 a.m. and spent the
morning teaching its owner patience.
"""

import os

TEXT = (
    "The deadline moved because my laptop updated itself at 9am and "
    "spent the morning teaching me patience."
)


def main():
    # Gate: one sentence, 1-140 characters.
    assert 1 <= len(TEXT) <= 140, "line must be 1-140 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
