# Who has the order?

[Event log](events.csv) · [Python replay](replay.py)

Courier A collects a single-store order. A mobile retry repeats the pickup, then a changed payload tries to reuse the same ID for a delivery. Neither moves the buyer’s tracker. A separate delivery event completes the order. The store sees the parcel as released from pickup onward.

| Input | Decision |
|---|---|
| Assignment before store readiness | Block it. In this example only applied events consume IDs. |
| Drop before pickup or pickup by another courier | Keep the original assignment. |
| Same accepted ID and payload | Return duplicate. A different payload goes to conflict review. |
| Buyer cancellation | Allow before readiness. Later requests require a separate exception process. |
| Late status after delivery | Keep the final state. |

Run `python3 replay.py` and compare the output with the CSV. Assertions cover the twelve rows and a separate cancel-before-accept branch. State lives in memory, and the actors are synthetic. The rules are illustrative. A production service needs authenticated actors, atomic writes, durable event IDs, and explicit payment and refund rules. No maps, payment processing or live orders are involved.
