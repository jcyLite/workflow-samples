# Two unique preview IDs can still collide at publish time

A merchant removes a trailing `-UK` from two listing IDs in one channel. The preview has two distinct IDs. One is already taken by an unchanged product.

| SKU | Live ID | Preview | Action |
|---|---|---|---|
| J1 | COAT-07 | unchanged | Identify the current owner |
| J2 | COAT-07-UK | COAT-07 | Hold for review |
| J3 | COAT-09-UK | COAT-09 | No collision |
| S1 and S2 | OLD | unchanged | Existing issue outside this edit |

Run `python3 check.py` for a CSV of affected SKUs and `python3 -m unittest check` for six tests. Both use only the standard library.

The check applies every proposed change in memory before grouping by final ID. Swapping two IDs in the same batch therefore passes. It reports a duplicate group only if it gains an owner. An unrelated existing duplicate stays out of the review.

Assumptions include a complete live snapshot, one unique source SKU per variant, exact text IDs, and an atomic batch of additions or replacements. Deletions and concurrent edits are outside scope. Rerun against a fresh snapshot before deployment.

Synthetic example prepared with Codex assistance. No live store or third-party product was tested.
