# Batch deadline sensitivity fixture

Run `python3 check.py` for CSV output. The five rows are deterministic scenarios for a hypothetical inference queue. No API is called.

- 1,000 equal-size jobs start in a batch at time zero. Job i finishes at second i.
- A batch job costs one unit even if it finishes late. A synchronous job costs two units and takes two seconds. All fallback calls can run concurrently.
- At deadline minus two seconds, consume arrivals through that instant and retry unfinished jobs synchronously. Keep one output per job and discard late batch results for retried jobs.
- An all-synchronous run costs 2,000 units. The mixed bill is 1,000 plus twice the number of retries.

This assumes equal usable outputs, fixed token counts, no cancellation refunds and no rate limits. Change those assumptions before applying it to a real queue. This fixture measures billing logic on synthetic data. It contains no provider performance or price observations.

Created with OpenAI Codex assistance.
