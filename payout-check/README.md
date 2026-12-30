# A $110 deposit with a missing refund

A seller records a $120 sale. The platform deducts a $5 fee and a $5 refund. A second export repeats the fee and omits the refund. Both totals still match the bank deposit.

| Component | Platform | Ledger |
| --- | ---: | ---: |
| S1 sale | $120 | $120 |
| F1 fee | −$5 | −$10 |
| R1 refund | −$5 | $0 |
| Deposit | $110 | $110 |

Run `python3 check.py` and `python3 -m unittest check` locally. The first output checks only the deposit. Read the exception rows too. Each shows the source reference, category, expected cents and posted cents. Review the two F1 postings before changing anything.

Use two complete normalized snapshots for a single account, payout and currency. Keep source references on the ledger rows. Grouping by reference and category allows split postings. It cannot distinguish identical copies from valid splits without further identifiers. Investigate partial exports, disputes and currency conversion separately.

Synthetic data only. No connection to a live platform or accounting file. Prepared with Codex assistance.
