# The build failed. Why is the log step green?

Run `bash check.bash` in a new Bash process. A simulated test runner prints a line and exits with a chosen status. A collector consumes the entire stream before exiting, so a broken pipe cannot change the result.

The default pipeline reports only the final command. With `pipefail`, the rightmost nonzero exit code wins. If both stages fail, that single number hides the runner failure. Capture `$?` and Bash's `PIPESTATUS` together immediately after the pipeline, then decide how your CI job should report each failure.

The script disables automatic exit on error to inspect expected failures and exits successfully only if all five assertions pass. It uses Bash arrays, runs without credentials and modifies no CI configuration. AI-assisted example, tested locally with Bash 3.2.
