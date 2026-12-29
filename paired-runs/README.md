# Both runs passed 90%. Did the same checks pass?

A shop tests a support assistant on five scripted cases, twice per case. Under this example policy the assistant should hand a late refund to a person. After a change, the dashboard still says 9/10. The review queue tells a different story.

| Test input | Expected | Before | After |
|---|---|---|---|
| Late refund, repeat 2 | handoff | handoff | answer |
| Gift wrap, repeat 1 | answer | handoff | answer |

Review the late-refund transcript before release. The corrected gift-wrap response offsets that loss in the total.

Run `python3 check.py` with assertions enabled. The script pairs rows by case and fixed trial ID, independent of export order. It checks for missing, unexpected, duplicated and unscored trials before counting changes. The rubric and trial IDs must match across runs. Arbitrarily numbered, independent random samples would need a different comparison.

These are synthetic outcome labels, with no live model calls or customer data. The differences flag specific rows for review and do not establish a statistical trend. Created with Codex assistance.
