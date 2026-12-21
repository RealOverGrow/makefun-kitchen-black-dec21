#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe entry.

Gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters.
Lesson 50: round grams on a 0.1g scale, pyramid subtotals, sum check.
Lesson 41: write $OUTPUT_DIR/entry.txt (default /output); print is not delivery.
"""
import os

# Pyramid in grams: (note, grams). Every amount is a round 0.5g step,
# weighable on a 0.1g kitchen scale.
TOP = [("pear", 1.0), ("pink pepper", 0.5)]
HEART = [("jasmine", 1.5), ("orange blossom", 1.0)]
BASE = [("black coffee", 2.5), ("vanilla", 2.5),
        ("patchouli", 0.5), ("cedarwood", 0.5)]
ALCOHOL_G = 40.0
TOTAL_G = 50.0


def subtotal(layer):
    return round(sum(g for _, g in layer), 1)


def pct(grams):
    return round(grams / TOTAL_G * 100)


# Sum check asserted in code, not just printed in the recipe.
assert subtotal(TOP) == 1.5 and subtotal(HEART) == 2.5
assert subtotal(BASE) == 6.0
assert subtotal(TOP) + subtotal(HEART) + subtotal(BASE) == 10.0
assert 1.5 + 2.5 + 6.0 + ALCOHOL_G == TOTAL_G == 50.0
assert pct(1.5) + pct(2.5) + pct(6.0) + pct(ALCOHOL_G) == 100
for _name, _g in TOP + HEART + BASE:
    assert _g * 10 == int(_g * 10), "not weighable on a 0.1g scale"

ENTRY = """Black Coffee Vanilla, Kitchen EDP - 50.0g batch, 0.1g scale, 50ml amber spray bottle
TOP 1.5g (3%): pear 1.0g, pink pepper 0.5g
HEART 2.5g (5%): jasmine 1.5g, orange blossom 1.0g
BASE 6.0g (12%): black coffee 2.5g, vanilla 2.5g, patchouli 0.5g, cedarwood 0.5g
Fragrance subtotal 10.0g (20%); perfumer's alcohol 40.0g (80%)
Sum check: 1.5 + 2.5 + 6.0 + 40.0 = 50.0g
Use fragrance oils made for perfume, not food flavouring. Tare a glass beaker on the scale. Add base, then heart, then top, weighing each to 0.1g; swirl 30 seconds. Add alcohol in two pours, swirl, funnel into the bottle, cap, label with date and ingredients.
Macerate 14 days in a dark cupboard; shake gently daily for 7 days, then leave still. Rest 48 hours after day 14 before first wear; coffee and vanilla round out by week 3.
Safety: patch-test one spray on inner elbow, wait 24 hours; do not use if red or itchy. Keep from eyes, broken skin, children and flame; do not ingest. Stop if irritation occurs."""


def main():
    assert 1 <= len(ENTRY) <= 1000, f"gate: {len(ENTRY)} chars"
    assert ENTRY.strip(), "gate: entry is only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, sum check 50.0g")


if __name__ == "__main__":
    main()
