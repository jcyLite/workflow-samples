# Both baskets have four tubes. Did each get the right shades?

A bulk order screen passes two baskets to an ERP. Both systems show four tubes per basket and four tubes of each shade overall. Checking the quantities at the intersection reveals the swap.

| Basket | Shade | Ordered | Exported |
|---|---|---:|---:|
| A | 07 | 3 | 1 |
| A | 08 | 1 | 3 |
| B | 07 | 1 | 3 |
| B | 08 | 3 | 1 |

Run `python3 check.py` for the differences and `python3 -m unittest check` for five tests. No dependencies or network access required.

The example covers one product family, positive integer quantities and two complete snapshots taken before fulfilment. Each row contributes units once. Split lines are added together. A missing key counts as zero. Shade codes are text, so `07` and `7` remain distinct. Multiple product families would require a product identifier in the comparison key. The check locates discrepancies without assigning a cause.

Synthetic data prepared with Codex assistance. No customer data or live store tests.
