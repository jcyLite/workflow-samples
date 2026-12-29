# Two conflicts, two different next steps

A booking client sees a 409 from `POST /reserve`. Should it generate a fresh request ID? It depends on what the server rejected. Getting that distinction wrong can turn one intended booking into two.

Try this [Python fixture](../slots/test.py). Run `python3 slots/test.py` from the repository root. Twelve local HTTP clients wait at a barrier, then each sends a different ticket for 09:00. Which one wins can vary. The interesting result is what happens when that client comes back.

| Request in this example | Response | Client decision |
|---|---|---|
| First successful ticket for 09:00 | 201 created | Keep the ticket with the booking |
| Another ticket for 09:00 | 409 occupied | Refresh availability |
| Winning ticket for 09:00 again | 200 replay | Show the existing booking |
| Winning ticket for 10:00 | 409 changed | Reconcile the original intent before doing anything else |

## Why lookup order matters

The server opens a write transaction, then searches by ticket. If the ticket already exists, the server compares the slot to the original. Only a new ticket gets as far as inserting a row. A unique constraint on the slot enforces availability.

Reverse those checks on paper. If the first response was lost, the winning client would retry and find the slot occupied by its own booking. A perfectly successful operation would look like a failure. The fixture catches this by asserting the body as well as the status and checking the surviving row directly.

## What belongs in the API reference

Document which inputs bind a ticket, how long the server remembers it, and what the client should do with each conflict. Here the example uses short plain-text bodies. A public service should expose stable machine-readable reasons, scope tickets to authenticated callers, and specify retention. This loopback example uses synthetic data and one SQLite database. It offers no cross-service delivery guarantee.

Written with OpenAI Codex assistance.
