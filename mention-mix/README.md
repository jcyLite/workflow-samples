# A higher mention rate can hide a lost recommendation

A fictional store checks two questions on five assistants on Monday. Only two assistants run again Tuesday. A brand appears in 50% of all observed answers on Monday and 75% on Tuesday. Compare only the same four assistant/question pairs and the direction reverses, from 100% to 75%. Check the boots answer from daily-B. The other six pairs were not observed Tuesday.

Run from this directory with Python 3.9 or later.

    python3 check.py before.csv after.csv
    python3 -m unittest

Use one store, one market, stable question text and one completed answer per pair per file. Rank is the first position of the brand, starting at 1. Use a dash for an answer that did not mention it. Omit unobserved answers. A missing row alone cannot explain whether a check was unscheduled or failed.

Output starts with two counts of answers mentioning the brand over observed answers, before and after. Remaining rows give change type, assistant and question ID. This flags rows to inspect. It cannot establish a trend from one answer per pair.

Synthetic data, no API calls. Created with Codex assistance.
