"""The 3-Minute Barista Cold Brew Concentrate Formula.

One recipe inside the 180-character cap: exact grams on a kitchen
scale, a grind cue, a steep time, a dilution ratio, and the one pro
secret that keeps bitterness out of the cup.
"""

import os

ENTRY = (
    "Weigh 60g coarse coffee, add 500g cold water (1:8.3) in a jar; "
    "stir, steep 16h, filter. Dilute 1:1 with water. "
    "Secret: never squeeze grounds - bitterness hides there."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
