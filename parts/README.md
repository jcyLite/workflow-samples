# Which supplier rows need a person to check them?

Run `python3 check.py` with Python 3. All names, codes and SKUs in this fixture are fictional.

Part numbers stay as text. A supplier file and a shop export use a shared manufacturer name. A review key ignores case, single spaces and hyphens under this example’s rules. The output preserves the original supplier string.

| Situation | Decision |
|---|---|
| Same digits from two manufacturers | Compare separately |
| Missing leading zeros or a missing suffix | No automatic repair |
| Two SKUs collapse to one key | Hold both for review |
| Unexpected slash | Check formatting |

Three of seven rows produce one candidate each. The remaining four need review. Confirm separator and case rules for each manufacturer before adapting this test. A matching code alone cannot confirm fitment. This script never updates a store.
