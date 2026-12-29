# Three XML records from a one-test retry

Run in an isolated Python environment with pytest 8.4.2, using Python 3.12.

```sh
python -m pip install pytest==8.4.2
python check.py
```

The script runs a two-test suite, retries only one test under a second report name and then repeats the retry in a new folder. Both invocations in the shared folder succeed. A collector that sums every XML file there counts three executions. That is fine for historical execution volume but misleading for the latest attempt.

Use one report directory per job, shard and attempt. Pass the exact path to the collector. A retry report alone cannot tell you the final result of the full suite. For that, keep the baseline separately and reconcile retries by stable test identity.

AI-assisted local reproduction with synthetic tests and real pytest-generated XML. No hosted runner, customer repository or CI product is evaluated.
