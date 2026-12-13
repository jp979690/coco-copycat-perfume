"""Write a short DIY perfume recipe inspired by Coco Mademoiselle.

At most 800 characters: an original inspired-by blend from the public
notes — citrus top, rose-jasmine-lychee heart, patchouli base — with
exact drops a beginner can mix at home.
Revised after a first run to add the maceration and patch-test steps.
"""

import os

LINE = (
    "Mademoiselle-at-Home (10ml): in a dark glass bottle add 6ml "
    "perfumer's alcohol, then drops — top: 12 sweet orange, 8 bergamot; "
    "heart: 10 rose absolute (or rose geranium), 8 jasmine, 4 lychee "
    "fragrance oil; base: 6 patchouli, 4 vetiver, 5 vanilla, 4 white "
    "musk oil. Top up with 2ml distilled water, shake 30 seconds, rest "
    "dark and cool 14 days, shaking daily. Strain through a coffee "
    "filter into a spray vial. Bright citrus first, rosy jasmine heart, "
    "warm patchouli-vanilla dry-down — inspired by, not a copy. "
    "Patch-test first; keep off broken skin."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 800


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
