"""Luxury Vanilla Coffee Room Scent Recipe.

Writes the entry recipe to /output/entry.txt for the grader.
A flameless toasted vanilla-coffee melt: espresso leads,
vanilla creams, warmed on an electric mug warmer.
"""

import os

TEXT = (
    "TOASTED VANILLA-COFFEE MELT - no flame. Makes 120 g: refined coconut oil 72 g, "
    "cracked dark beans 24 g, vanilla pods 8 g (2 pods), cocoa nibs 8 g, dried orange "
    "peel 4 g, cardamom pods 2 g, cinnamon stick 2 g. Spine 24 g coffee to 8 g vanilla: "
    "espresso leads, vanilla creams, never syrup. Toast beans, nibs and peel at 140C "
    "5 minutes; cool 10 minutes. Melt oil in lidded jar in 60C water, add split scraped "
    "pods and toasted mix, hold 45 minutes. Cool 15 minutes, fold in cracked cardamom "
    "and broken cinnamon last, cure sealed 3 days dark. Spoon 20 g into ramekin on "
    "electric mug warmer 2 hours; re-melt 6 times. Too bitter: stir in 10 g melted oil. "
    "Scent: orange-cardamom first, espresso crema, then vanilla silk over cocoa. Room "
    "only, no skin or eating, keep from kids and pets, never unattended."
)

MAX_CHARS = 1000  # brief cap; entry is 796 chars
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
