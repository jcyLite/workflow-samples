"""Compare on-time rates for two carriers at one common lane mix."""
from fractions import Fraction
import unittest


def compare(rows, mix):
    """Rows are (carrier, lane, on time, eligible). Weights need not sum to one."""
    if not mix or any(type(w) is not int or w <= 0 for w in mix.values()):
        raise ValueError("supply positive integer lane weights")
    table = {}
    for carrier, lane, on_time, eligible in rows:
        if type(eligible) is not int or type(on_time) is not int or not (
            0 <= on_time <= eligible and eligible > 0
        ):
            raise ValueError("invalid shipment counts")
        lanes = table.setdefault(carrier, {})
        if lane not in mix or lane in lanes:
            raise ValueError("unexpected or repeated lane")
        lanes[lane] = (on_time, eligible)
    if len(table) != 2 or any(lanes.keys() != mix.keys() for lanes in table.values()):
        raise ValueError("need two carriers and full coverage of the agreed lanes")
    result = {}
    for carrier, lanes in sorted(table.items()):
        hits, totals = zip(*lanes.values())
        raw = Fraction(sum(hits), sum(totals))
        adjusted = sum(mix[k] * Fraction(*lanes[k]) for k in mix) / sum(mix.values())
        result[carrier] = raw, adjusted
    return result


rows = [("A", "metro", 9, 10), ("A", "regional", 60, 100),
        ("B", "metro", 85, 100), ("B", "regional", 5, 10)]
mix = {"metro": 1, "regional": 1}


class Tests(unittest.TestCase):
    def test_reversal(self):
        a, b = compare(rows, mix).values()
        self.assertLess(a[0], b[0])
        self.assertGreater(a[1], b[1])
        self.assertEqual((a[1], b[1]), (Fraction(3, 4), Fraction(27, 40)))

    def test_weights(self):
        result = compare(rows, {"metro": 2, "regional": 1})
        self.assertEqual(result["A"][1], Fraction(4, 5))

    def test_order(self):
        self.assertEqual(compare(rows, mix), compare(reversed(rows), mix))

    def test_incomplete(self):
        for bad in (rows[:-1], rows + rows[:1], rows[:2]):
            with self.assertRaises(ValueError):
                compare(bad, mix)

    def test_counts(self):
        for bad in ((1, 0), (3, 2), (-1, 4), (1.5, 2)):
            with self.assertRaises(ValueError):
                compare(rows[:-1] + [("B", "regional", *bad)], mix)


if __name__ == "__main__":
    for carrier, (raw, adjusted) in compare(rows, mix).items():
        print(f"{carrier} observed {float(raw):.1%}, common mix {float(adjusted):.1%}")
