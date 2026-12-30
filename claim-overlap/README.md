# Three store orders, three ad claims. Which order has no claim?

| Order | Meta | Google |
| --- | --- | --- |
| 001 | Yes | Yes |
| 002 | | Yes |
| 003 | | |

Both platforms can legitimately claim 001 under their own attribution rules. Together they cover two orders. Order 003 could be organic. The counts alone cannot tell us why.

Run `python3 check.py` and `python3 -m unittest check` in this folder. The script groups by order, counts distinct order and channel pairs, and reports unknown orders separately. A repeated row for a single channel cannot create a cross-channel match.

Use one store, one agreed order cohort and exact string keys. Normalize the source names and align time zones, conversion windows and cancellations first. The exercise requires a common order identifier on each claim. Aggregate dashboards alone cannot support this join. This check does not assign last click, infer missing events or change any attribution.

Synthetic data only. No ad account, customer information or live Shopify connection. Written with Codex assistance.
