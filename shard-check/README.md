# Two parallel reports both call a test Checkout.submit

The east report records a failure. The west report records a pass. A dictionary keyed only by class and test name would discard the first result when the second arrives.

Run `python3 check.py` for three synthetic examples, then `python3 -m unittest check` for seven tests. Only the Python standard library is needed.

| Reports received | Decision | Evidence |
|---|---|---|
| East fails and west passes | FAIL | East retains the failing case, in either arrival order |
| Only west arrives | INCOMPLETE | East is missing |
| Both pass | PASS | Both expected reports have executed tests |

Use an expected shard list defined before the run. A known failure remains visible even if another report is missing. Reject repeated or unexpected shards and empty or fully skipped reports for manual review.

This small example assumes one trusted, unnamespaced JUnit XML document per shard, one execution and one attempt. It reads case-level failure and error elements. Real exports with retries, multiple files, or suite-level errors need explicit handling before use.

Synthetic fixtures prepared with Codex assistance. No live product or cluster was tested.
