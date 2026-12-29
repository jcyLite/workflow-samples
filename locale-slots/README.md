# When a set of placeholders hides a missing code

Run `python3 check.py` with Python 3.10+ and its standard library. The synthetic pickup message displays a code twice, once for collection and again for returns. A translator can move the customer name after the code. Losing the first code leaves the same set of variable names but changes the counts.

The test accepts reordering, flags missing or renamed variables, rejects duplicate keys before the JSON decoder can silently keep only the last value, and refuses unsupported inputs. This is a strict project rule for flat JSON strings using single braces around ASCII identifiers. It is unsuitable for ICU plurals, escaped braces and languages where intentional omissions are allowed. Review every mismatch with a translator.

AI-assisted exercise. It checks structure only, without any calls to a translation service.
