# One 500 g bag or two 250 g packs?

A comparison of total weight alone loses the pack count. For each pair of labels on an already matched SKU, this local check keeps three pieces of information: count, size per item and the unit family. It converts kg to g and L to ml using decimal arithmetic.

Run `python3 check.py` to exercise seven synthetic pairs in both directions. Three match and four require a person to check the listing.

| Input | Compared with | Outcome |
|---|---|---|
| 0.5 kg | 500g | Same pack |
| 2 × 250g | 500g | Same total, different pack |
| 1 kg | 900g | Different quantity |
| 500 ml | 500g | Different unit families |
| family pack | 500g | Unrecognised label |

The accepted syntax is intentionally narrow. The example assumes simple size fields, without promotions or mixed packs. It cannot determine product identity, infer density or modify a listing.
