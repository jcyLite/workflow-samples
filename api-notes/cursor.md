# When zero belongs in an API request

Imagine exporting published posts ten at a time, ordered by increasing ID. The caller passes the last ID it has already saved. For a collection whose IDs start at one, zero is a useful first cursor. It is also the one value most likely to disappear in a JavaScript wrapper.

Consider a guard like `if (after) filter.id = { _gt: after }`. At zero, the wrapper omits the ID predicate. The first page may look perfect because every current ID is positive. A test that checks only the returned rows will happily miss a change to the request contract.

## Test at the transport boundary

The [runnable example](../cursor-guard/check.mjs) uses the Directus JavaScript SDK. From the repository root, enter `cursor-guard`, run `npm ci --ignore-scripts`, then run `node check.mjs` on Node.js 22.16. The SDK builds real request URLs. A local fetch stub captures them and returns the same illustrative post each time.

Try replacing the ID predicate with a conditional spread that drops it on zero. The returned post still has ID 4. The assertion on the decoded filter now fails. Checking the decoded object also keeps the test independent of percent encoding and query parameter order.

## Give callers a narrow contract

This wrapper accepts a nonnegative safe integer. It rejects eight inputs before fetch, including a missing value, the string `"0"`, and an integer beyond the safe range. If a command-line tool sends strings, decide how to parse them at that boundary. A blanket numeric conversion can quietly turn an empty string into the first page.

For the two valid cursors, zero and three, the test checks the path, fields, sort order, limit and both filter predicates. It cannot tell whether a server honors the filter. A separate integration test should cover permission checks and what happens when a post is published behind the current cursor during an export.

Written with OpenAI Codex assistance.
