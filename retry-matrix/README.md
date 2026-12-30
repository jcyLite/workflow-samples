# Checkout passed on retry. Which browser still fails?

A build runs the same checkout case in two browsers. A report keeping only the last row per case would show a pass. The browser matrix keeps both outcomes.

| Case | Browser | First attempt | Retry | Review |
|---|---|---|---|---|
| checkout | Chrome | fail | pass | recovered |
| checkout | Safari | fail | — | failed |

Run `python3 check.py` and `python3 -m unittest check` in this directory. No packages or live account are needed.

The expected plan and results are synthetic. Each row holds a case, browser, attempt number and normalized result. Use one build, suite, OS and parameter set per batch. Include the browser version in the browser key if it varies. Attempts start at one. A missing case or gap is incomplete. Identical repeats collapse, while contradictory rows stop the comparison.

A recovered result alone cannot establish flakiness. Compare both traces before assigning a cause. This check assumes a finished export and cannot detect a missing final row without an independent attempt count. Map skipped tests and infrastructure errors separately before using real data. Prepared with Codex assistance.
