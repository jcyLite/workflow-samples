# Why a fresh search can pass while an old preference comes back

A traveller asks an assistant to forget a seat preference. A new search returns nothing. Later, a search that started **before** deletion finally returns a copy of the old preference. Should that result go into the next prompt?

Run `node test.mjs` with Node.js 22. The example controls completion order without timers. It checks both the value handed to the caller and the value saved for future turns.

| After deleting A's preference | Fresh search A | Delayed search A | Cache A | Cache B |
| --- | --- | --- | --- | --- |
| Clear cached values only | Empty | Aisle | Aisle | Window |
| Also check the user's generation | Empty | Discarded | Empty | Window |

Each lookup records its user's generation before reading. Deletion advances that generation. An old reply must pass the check before the application can use it or write it back. User B's reply is still valid.

This is a small application model with synthetic records, built with OpenAI Codex. It assumes a successful local delete. It does not call a hosted memory service or test any vendor's deletion guarantees. A distributed service needs shared fencing at the point of use. This example cannot recall values already sent to a model or protect copies in chat history.
