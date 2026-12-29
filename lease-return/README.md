# When the same worker comes back

Run `go test -race -count=10 -v lease_test.go` with a Go toolchain that supports the race detector. No modules, credentials or external services are needed.

| Tick | Operation | Result |
|---|---|---|
| 0 | A claims the job | Generation 1 |
| 4 | B tries early | Denied |
| 5 | A tries to publish at expiry | Denied |
| 5 | B claims the job | Generation 2 |
| 10 | A returns | Generation 3 |
| 11 | Delayed replies from the first A and B | Both rejected |
| 11 | Current A publishes | Accepted once |

Worker names match on the first and third claim. Comparing only the name would accept the first A's stale result. The second test races 32 submissions for one valid lease and counts successful commits.

This is a single-process model written with OpenAI Codex assistance. It uses a mutex, synthetic nondecreasing time, and a counter that cannot wrap within the test. It does not test a deployed runtime. A distributed implementation needs a durable generation and atomic enforcement at the store that owns the result. A separate external side effect would need its own protection.
