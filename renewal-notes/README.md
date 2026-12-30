# Two renewals, two notices, one missing match

Run `python3 check.py` locally. A statement lists two settled $25 payments, A and B. A teaching log contains two notifications for A and none for B. Both totals are $50. Counting the notifications would miss the discrepancy.

The example matches the gateway account and payment reference, checks the plan and amount, and flags repeats for review. A later notice for B resolves its missing match. Two different amounts for A require review in either arrival order.

This uses complete synthetic snapshots for a single currency, one gateway and one kind of notification. Multiple lifecycle events for one payment, refunds, incomplete reporting windows and real gateway formats require separate rules. A missing notification does not establish a missed charge. No membership, payment or message is changed. Created with Codex assistance.
