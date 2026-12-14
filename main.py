"""DIY perfume recipe inspired by Coco Mademoiselle's public notes.

The fresh idea: the citrus top is added in two acts, an hour apart, so the
Sicilian-orange sparkle survives the overnight rest instead of fading into
the patchouli base. Everything else is one bottle, counted drops, and a
built-in fix-it dial for the morning wrist test.
"""

import os

ENTRY = """Siracusa Peel, Paris Petals — 30 ml spray, wear tomorrow
Need: 30 ml spray bottle, funnel, 25 ml perfumer's alcohol (or 190-proof vodka), skin-safe oils.
1. Base first: 10 drops patchouli, 5 vetiver, 12 vanilla fragrance oil, 15 white-musk fragrance oil. Swirl 10 seconds: the warm coat everything hangs on.
2. Heart: 18 May-rose, 12 jasmine, 8 lychee fragrance oils. Swirl; lychee should read juicy, never candy.
3. Top in two acts for sparkle: 12 Sicilian-orange + 8 bergamot FCF (sun-safe) now, shake 30 seconds, rest 1 hour, then 6 more orange. Cap; keep dark overnight — no month-long wait.
4. Morning wrist test, wait 15 minutes: citrus first, rose-jasmine next, patchouli-musk last. Too earthy? +3 orange. Too sweet? +2 vetiver. Patch-test first; wear 2 sprays."""


def main() -> None:
    # Gate: 1-800 UTF-8 characters; every public note must be named.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for note in ("Sicilian-orange", "bergamot", "May-rose", "jasmine",
                 "lychee", "patchouli", "vetiver", "vanilla", "white-musk"):
        assert note in ENTRY, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
