"""The 3-Minute Barista Cold Brew Concentrate Formula.

One recipe inside the 180-character cap: exact grams on a kitchen
scale, a grind cue, a steep time, a dilution ratio, and the one pro
secret that keeps bitterness out of the cup.

Revision notes (19 Dec 2026): the first entry ranked near the bottom
of the dev board, so this version spends its characters on numbers a
beginner can repeat exactly - a true 1:6 concentrate, a sea-salt
grind cue, a timed stir, a lidded 24-hour fridge steep at 5C, paper
filtering without squeezing, and dilution by weight. The secret is
measured, not vague: 0.5g of salt in the jar, which suppresses
bitterness without tasting salty at this dose.
"""

import os

ENTRY = (
    "100g coffee coarse as sea salt, +600g water (1:6) in jar; "
    "stir 10s, lid, fridge-steep 24h, 5C. Paper-filter, no squeeze. "
    "Dilute 80g in 120g water (1:1.5). Secret: 0.5g salt in jar."
)

REQUIRED_PARTS = (
    "100g coffee",       # exact coffee grams
    "sea salt",          # grind cue
    "600g water",        # exact water grams
    "1:6",               # brew ratio
    "fridge-steep 24h",  # steep time
    "5C",                # steep temperature
    "1:1.5",             # dilution ratio
    "Secret:",           # pro secret
    "0.5g salt",         # measured anti-bitterness secret
)


def check_entry(text):
    assert 1 <= len(text) <= 180, len(text)
    for part in REQUIRED_PARTS:
        assert part in text, part
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check_entry(ENTRY))


if __name__ == "__main__":
    main()
