# Can two requests take the same slot?

Run `python3 test.py` with Python 3.12. Twelve local HTTP clients start together and request one synthetic appointment slot with different request IDs. The test then replays the winner and tries to reuse its ID for another time.

| Action | Expected result |
| --- | --- |
| Race for 09:00 | One 201, eleven 409s |
| Retry the successful request | 200 and no additional row |
| Reuse that request ID for 10:00 | 409 and no change to the first booking |

The SQLite transaction serialises writers. A unique constraint enforces one hold per slot. The test checks the one remaining row directly. The temporary database is deleted at exit.

This is an executable test fixture for trusted synthetic inputs on loopback. It uses Python's standard library. A deployed API would need its own validation, authentication, expiry policy and tests against its database. No patient records or external services are involved.
