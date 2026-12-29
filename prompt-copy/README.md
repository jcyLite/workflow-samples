# What is still in the prompt after a preference is forgotten?

A travel assistant remembers a seat and a meal. Remove the seat record, keep the meal and ask it to book the return flight. Which details does the next request carry?

Run `node check.mjs` with Node.js 22. The program prints the two request objects locally. It sends neither to a service.

| Summary fragment | Blind reuse | Check source IDs at assembly |
| --- | --- | --- |
| Seat only | Included | Omitted |
| Meal only | Included | Included |
| Seat and meal together | Included | Omitted |
| No source recorded | Included | Omitted |

One deleted record still affects three fragments if the app reuses its old summary. This exercise discards a mixed fragment as a unit. A real summarizer could instead regenerate it from the remaining sources. Both runs check that the active request and the meal survive.

This is an AI-assisted local model of a single user's application. It assumes immutable IDs, complete source tags when present and a successful delete. A false tag or an untracked copy elsewhere can defeat this rule. A production system also needs scope checks, deletion of stored copies, and a policy for concurrent updates. Nothing here measures a vendor's retention practices.
