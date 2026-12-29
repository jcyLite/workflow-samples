# Which delivery notices should a webhook replay produce?

Seller A receives a delivery scan twice, then an earlier transit update. Seller B uses the same local parcel and scan IDs. In this batch, each seller should have one delivery notice candidate. If a scan ID carries two different statuses for A, hold A for review and keep B's candidate.

Run `python3 check.py` and `python3 -m unittest check` from this directory. The script only prints keys. It sends no messages.

| Input | Candidates | Review |
| --- | --- | --- |
| A, retry, late transit | A | — |
| Add seller B | A and B | — |
| A, conflicting copy, B | B | A |

The rows are synthetic, with a seller ID, parcel ID, scan ID and normalized status. Assume IDs are stable for this batch, scan IDs are scoped to a seller and parcel, and delivery is terminal. Unrecognized statuses require review. An empty field stops the batch. Treat returns, corrections and identifier reuse separately.

For live ingestion, confirm the provider's event semantics and authenticate requests before normalization. Replays across batches need durable deduplication and a transactionally queued notice. This offline illustration uses no live API or customer data. Prepared with Codex assistance.
