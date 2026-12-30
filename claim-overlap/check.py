"""Compare order coverage across normalized ad claims in one store."""
from collections import defaultdict
import unittest


def compare(orders, claims):
    """Return raw count, distinct pairs, and order IDs requiring review."""
    ids = set()
    for order in orders:
        if not order.strip() or order in ids:
            raise ValueError("expected a nonempty unique order key")
        ids.add(order)
    channels = defaultdict(set)
    count = 0
    for order, channel in claims:
        if not order.strip() or not channel.strip():
            raise ValueError("claim needs both keys")
        channels[order].add(channel)
        count += 1
    return {
        "rows": count,
        "distinct_pairs": sum(map(len, channels.values())),
        "multi_channel": {k: sorted(channels[k]) for k in sorted(ids)
                          if len(channels.get(k, ())) > 1},
        "unclaimed": sorted(ids - channels.keys()),
        "outside_export": sorted(channels.keys() - ids),
    }


ORDERS = ["001", "002", "003"]
CLAIMS = [("001", "Meta"), ("001", "Google"), ("002", "Google")]


class Coverage(unittest.TestCase):
    def test_equal_totals(self):
        result = compare(ORDERS, CLAIMS)
        self.assertEqual(result["rows"], len(ORDERS))
        self.assertEqual(result["multi_channel"], {"001": ["Google", "Meta"]})
        self.assertEqual(result["unclaimed"], ["003"])

    def test_repeat_within_one_channel(self):
        result = compare(["001"], [CLAIMS[0]] * 2)
        self.assertEqual(result["distinct_pairs"], 1)
        self.assertEqual(result["multi_channel"], {})

    def test_keys_are_strings(self):
        result = compare(["001"], [("1", "Meta")])
        self.assertEqual(result["outside_export"], ["1"])
        self.assertEqual(result["unclaimed"], ["001"])

    def test_no_claims(self):
        self.assertEqual(compare(ORDERS, [])["unclaimed"], ORDERS)

    def test_order_independence(self):
        self.assertEqual(compare(ORDERS, CLAIMS),
                         compare(reversed(ORDERS), reversed(CLAIMS)))

    def test_duplicate_orders(self):
        with self.assertRaises(ValueError):
            compare(["001", "001"], [])

    def test_blank(self):
        with self.assertRaises(ValueError):
            compare(ORDERS, [("001", " ")])


if __name__ == "__main__":
    print("Store orders:", len(ORDERS))
    for label, value in compare(ORDERS, CLAIMS).items():
        print(label, value)
