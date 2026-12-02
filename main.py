#!/usr/bin/env python3
"""Funniest one-line programmer horoscope.

The entry for make.fun's "Funniest One-Line Programmer Horoscope" bounty:
one line, a horoscope for a programmer, under 160 characters. The program
writes that line to /output/entry.txt, where the grader reads it, and also
prints it, so a local run shows the same line the judge sees.
"""

import os

HOROSCOPE = (
    "Saturn moves into your house of code review this week, bringing "
    "discipline, delays, and one reviewer who will leave seventeen "
    "comments on a two-line change."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(HOROSCOPE) <= 159:
        raise ValueError(
            "horoscope must be 1 to 159 characters, got %d" % len(HOROSCOPE)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(HOROSCOPE + "\n")
    print(HOROSCOPE)


if __name__ == "__main__":
    main()
