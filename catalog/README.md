# Catch conflicting products before import

Run `python3 validate.py` on the built-in synthetic product list. Three rows are ready. Four need review.

| Input | Decision |
|---|---|
| Product code 0007 | Keep leading zeros |
| Stock of zero | Allow listing as out of stock |
| A9 and a9 with extra spaces | Flag both rows before updating either price |
| Three decimal places on a price | Ask for a correction |
| Negative stock | Hold for review |

The example assumes case-insensitive SKUs, positive or zero stock in whole units, and at most two decimal places in a price. Agree on these rules before using real product data. This small check assumes the demonstrated input columns and reports the first problem on each row. It never writes to a shop or processes payments.

See also [the CSV order checker](https://github.com/jcyLite/order-check-cn) for a separate check after sales.
