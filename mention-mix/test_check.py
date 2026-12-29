import unittest
from check import index, compare, read


class Tests(unittest.TestCase):
    def test_example(self):
        rows = compare(read("before.csv"), read("after.csv"))
        self.assertEqual(rows[:3], [("all observed", "5/10", "3/4"),
                                    ("same pairs", "4/4", "3/4"),
                                    ("lost", "daily-B", "boots")])
        self.assertEqual(sum(r[0] == "before only" for r in rows), 6)

    def test_bad_input(self):
        for rank in ("", "0", "-1", "1.2"):
            with self.assertRaises(ValueError):
                index([("A", "x", rank)])
        with self.assertRaises(ValueError):
            index([("A", "x", "1")] * 2)
        with self.assertRaises(ValueError):
            compare({}, {})

    def test_gain_rank_and_new_coverage(self):
        a = index([("A", "x", "-"), ("A", "y", "1")])
        b = index([("A", "y", "2"), ("B", "x", "3"), ("A", "x", "1")])
        self.assertEqual(compare(a, b)[2:], [("gained", "A", "x"),
                         ("rank changed", "A", "y"), ("after only", "B", "x")])
