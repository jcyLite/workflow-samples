# Two stores, one order number, and a misleading $96 total

North and South each export order 1001 for $48. The ERP has two $48 documents for order 1001. Both documents point to North.

| Store | Order | Expected | Linked documents | Finding |
|---|---|---:|---|---|
| North | 1001 | $48 | E7 and E8 | Two documents |
| South | 1001 | $48 | none | Missing document |

Run `python3 check.py` to print a CSV and `python3 -m unittest check` to run seven tests. Python's standard library is sufficient.

The comparison uses the store and its local reference together. Repeating the same export row counts once. Two documents with distinct IDs remain separate, and conflicting copies of a document stop the check. Review each source mapping before replaying anything.

This example assumes complete header snapshots in one currency, one ERP document per order, globally unique document IDs and stable references within each store. Split orders, cancellations and returns need separate rules.

Synthetic data and code prepared with Codex assistance. No merchant data, platform access or live integration tests.
