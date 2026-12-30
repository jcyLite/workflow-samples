"""Compare the composition of one payout using signed integer cents."""
import unittest
from collections import Counter


def itemize(rows):
    amounts = Counter()
    for ref, kind, cents in rows:
        if not isinstance(ref, str) or not ref.strip() or type(cents) is not int:
            raise ValueError("provide a reference and integer cents")
        if kind not in {"sale", "fee", "refund"} or not cents or (kind == "sale") != (cents > 0):
            raise ValueError("unknown or incorrectly signed component")
        amounts[ref, kind] += cents
    if not amounts:
        raise ValueError("empty export")
    return amounts


def reconcile(expected, posted, deposit):
    if type(deposit) is not int:
        raise ValueError("deposit must be integer cents")
    left, right = itemize(expected), itemize(posted)
    differences = [(ref, kind, left[ref, kind], right[ref, kind])
                   for ref, kind in sorted(left.keys() | right.keys())
                   if left[ref, kind] != right[ref, kind]]
    return sum(left.values()) == sum(right.values()) == deposit, differences


SOURCE = [("S1", "sale", 12000), ("F1", "fee", -500), ("R1", "refund", -500)]
LEDGER = [SOURCE[0], SOURCE[1], SOURCE[1]]


class Tests(unittest.TestCase):
    def test_deposit_balances_but_details_differ(self):
        self.assertEqual(reconcile(SOURCE, LEDGER, 11000),
                         (True, [("F1", "fee", -500, -1000), ("R1", "refund", -500, 0)]))

    def test_split(self):
        rows = SOURCE[:2] + [("R1", "refund", -200), ("R1", "refund", -300)]
        self.assertEqual(reconcile(SOURCE, reversed(rows), 11000), (True, []))

    def test_deposit_mismatch(self):
        self.assertEqual(reconcile(SOURCE, SOURCE, 10999), (False, []))

    def test_unexpected(self):
        self.assertIn(("F2", "fee", 0, -20), reconcile(SOURCE, SOURCE + [("F2", "fee", -20)], 11000)[1])

    def test_changed_category(self):
        rows = SOURCE[:2] + [("R1", "fee", -500)]
        self.assertEqual(len(reconcile(SOURCE, rows, 11000)[1]), 2)

    def test_bad_rows(self):
        for row in [("", "fee", -5), ("a", "fee", 1), ("a", "fee", -1.0), ("a", "other", 0)]:
            with self.assertRaises(ValueError):
                itemize([row])

    def test_missing_input(self):
        with self.assertRaises(ValueError):
            reconcile([], [], 0)


if __name__ == "__main__":
    matches, issues = reconcile(SOURCE, LEDGER, 11000)
    print("Deposit matches:", matches)
    for issue in issues:
        print(*issue)
