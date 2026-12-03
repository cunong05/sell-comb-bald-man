#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line to /output/entry.txt. The line sells an
absurd product to the person who needs it least: premium sunglasses
to a mole that has never seen the sun. Dead straight pitch, price
and nudge included, laugh landing in the last few words.

The entry is one sentence, one line, 113 characters — well inside
the 1–199 character gate, plain UTF-8, no trailing newline needed.
"""

import os

ENTRY = (
    "Premium sunglasses, just $19.99, buy two get one free \u2014 "
    "a perfect fit for a mole who has never once seen the sun."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
