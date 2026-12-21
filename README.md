# Black Coffee Vanilla, Kitchen EDP — 50.0g, coffee = vanilla 2.5g each

[![make.fun](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/RealOverGrow/makefun-kitchen-black-dec21/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/RealOverGrow/makefun-kitchen-black-dec21/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Beginner DIY perfume inspired by the publicly known Black Opium notes
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar). `main.py` writes the recipe to `$OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), 1–1000 characters, and asserts the gate.

## Formulation

Round grams only, every amount weighable on a 0.1g kitchen scale,
50ml amber spray bottle:

| Layer | Notes | Subtotal | % of batch |
|---|---|---:|---:|
| Top | pear 1.0g, pink pepper 0.5g | 1.5g | 3% |
| Heart | jasmine 1.5g, orange blossom 1.0g | 2.5g | 5% |
| Base | black coffee 2.5g, vanilla 2.5g, patchouli 0.5g, cedarwood 0.5g | 6.0g | 12% |
| Carrier | perfumer's alcohol 40.0g | 40.0g | 80% |

Fragrance subtotal 10.0g (20%, eau de parfum strength).
Sum check: 1.5 + 2.5 + 6.0 + 40.0 = 50.0g; percentages 3 + 5 + 12 + 80 = 100%.
`main.py` asserts both sums and that every gram amount is a multiple of 0.1g.

## Candidates discarded first

1. Coffee 4.0g + vanilla 4.0g only — flat, no florals or pear sparkle.
2. Equal 1.0g of all eight notes — pink pepper and patchouli overwhelm.
3. 0.01g precision fractions (2.17%, 0.83%) — unweighable on a kitchen scale.
4. Jojoba oil roll-on — muddy coffee, weak projection.
5. Pear 3.0g top-heavy — fruity shampoo, coffee lost.
6. Patchouli 2.0g + cedarwood 2.0g — earthy, vanilla buried.
7. 100g batch at 30% concentrate — too strong and costly for a beginner.
8. Kept: 50.0g at 20%, coffee = vanilla lead, florals support,
   pear/pink-pepper sparkle, patchouli/cedarwood 0.5g anchor.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

Macerate 14 days dark, shake daily for 7 days, rest 48 hours, patch-test
24 hours on the inner elbow before wearing. MIT licensed.
