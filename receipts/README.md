# Does a matching delivery total clear an invoice?

Run `python3 check.py` with Python 3. The example contains one invoice, two split deliveries and a repeated receipt line. It compares quantities before any approval decision.

| Item | Invoiced | Delivered | Difference |
|---|---:|---:|---:|
| A | 12 | 6 + 4 | –2 |
| B | 8 | 10 | +2 |
| C | 5 | 5 | 0 |
| Total | 25 | 25 | 0 |

The extra copy of R1-1 is ignored only when the whole line is identical. A changed quantity under that ID stops the run. All 60 distinct input orders produce the same two exceptions. A fully balanced example produces none.

The fixture assumes stable receipt line IDs, a single invoice and matching units. A real export would need agreed keys, return handling and conversion rules. The output is for review. No payment is approved.

See [order reconciliation](https://github.com/jcyLite/order-check-cn) for a separate CSV tool that checks order amounts.
