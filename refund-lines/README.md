# The credit memo balances. Which order line got the refund?

A shop sells two mugs for $12 each and one promotional mug for $9. The customer returns all three. The shop and the ERP each report three mugs and a $33 credit. Can finance close the return?

| Original line | Shop refund | Imported credit | Ledger minus shop |
|---|---:|---:|---:|
| L1 (two regular) | $24 | $9 | −$15 |
| L2 (one promotional) | $9 | $24 | +$15 |
| Total | $33 | $33 | $0 |

Run `python3 check.py` with assertions enabled. The example groups the credit postings by shop order, refund, original line and SKU. It adds quantities and integer cents separately so a legitimate split posting can reconcile. Review the two exceptions before reposting anything. Replaying the full refund could credit the customer twice.

Seven cases cover a valid split in a different order, swapped amounts, duplicate and missing credits, a wrong order, a wrong refund and a quantity error.

This is a local comparison of synthetic, normalized exports, built with Codex assistance. Both sides must carry the original identifiers, a consistent sign and the same currency and amount basis. Shipping and tax are excluded. No live platform, account or payment was used.
