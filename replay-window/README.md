# Ten on the shelf, two delivered. Why does a retry show fourteen?

[Run the example](check.py) with `python3 check.py`. It uses the Python standard library and a fresh temporary SQLite file for each case.

A warehouse receives two units. The caller loses the reply, reopens the connection and retries request A. Both versions store a unique request ID. Their difference is **when the first commit happens**.

| After the first write | Units on hand | Receipts | After retry |
| --- | ---: | ---: | ---: |
| Commit stock, interrupt before saving the receipt | 12 | 0 | 14 |
| Commit stock and receipt together, interrupt before replying | 12 | 1 | 12 |

The second test then removes one item under key B. A late retry of A must still return its original result of 12, while the shelf holds 11. Reusing A for a different quantity must fail without changing anything.

This is a synthetic, AI-assisted local example. A Python exception simulates the interruption. There is one stock item and one database. The test does not simulate a power failure, a distributed transaction or an external shipping service.
