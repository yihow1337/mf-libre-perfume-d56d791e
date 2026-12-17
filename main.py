#!/usr/bin/env python3
"""Write the Kitchen Libre recipe to the competition output directory."""

import os
import pathlib

RECIPE = """FREE HAND - a 30 mL kitchen tribute to Libre's notes, not its formula

Grams, on a 0.01 g scale (abs = absolute).

TOP    mandarin 0.90 | lavender 0.60 | petitgrain 0.30 | blackcurrant bud abs 0.10
HEART  orange blossom abs 0.70 | jasmine abs 0.60 | lavender 0.40
BASE   vanilla 0.80 | white musk accord 0.70 | cedarwood 0.60 | ambergris accord 0.30
POUR   perfumer's alcohol 23.50 | water 0.50  (30.00 g in all)

1. Weigh the four BASE oils into a small jar, then HEART, then TOP. Swirl 1 min.
2. Add the alcohol, cap, shake 30 s.
3. Macerate 4 weeks in a dark cupboard; shake daily. Harsh at week 1, round by 4.
4. Stir in the water, fill the bottle.

PATCH TEST first: 1 drop in 5 drops of cooking oil, dab inside your elbow, leave 24 h; rinse and stop if it reddens or itches.
"""


def main():
    # The gate takes UTF-8 text of 1-800 characters that is not only whitespace.
    assert 0 < len(RECIPE) <= 800 and RECIPE.strip(), len(RECIPE)
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the bytes identical on every platform and every run.
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
