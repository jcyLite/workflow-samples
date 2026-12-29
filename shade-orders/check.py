"""Synthetic bulk-order reconciliation. Standard library only."""
from collections import Counter
import unittest


def quantities(rows):
    result = Counter()
    for order, shade, units in rows:
        if not all(isinstance(s, str) and s and s.strip() == s for s in (order, shade)):
            raise ValueError("Expected exact, non-empty order and shade strings")
        if type(units) is not int or units <= 0:
            raise ValueError("Expected positive whole units")
        result[order, shade] += units
    return result


def compare(cart, erp):
    left, right = quantities(cart), quantities(erp)
    return [(order, shade, left[order, shade], right[order, shade])
            for order, shade in sorted(left.keys() | right.keys())
            if left[order, shade] != right[order, shade]]


CART = [('A', '07', 3), ('A', '08', 1), ('B', '07', 1), ('B', '08', 3)]
ERP = [('A', '07', 1), ('A', '08', 3), ('B', '07', 3), ('B', '08', 1)]


class Check(unittest.TestCase):
    def test_balanced_swap(self):
        for key in [0, 1]:
            def rollup(rows):
                totals = Counter()
                for row in rows:
                    totals[row[key]] += row[2]
                return totals
            self.assertEqual(rollup(CART), rollup(ERP))
        self.assertEqual(compare(CART, ERP), [
            ('A', '07', 3, 1), ('A', '08', 1, 3),
            ('B', '07', 1, 3), ('B', '08', 3, 1)])

    def test_split_lines(self):
        split = CART[1:] + [('A', '07', 1), ('A', '07', 2)]
        self.assertEqual(compare(CART, reversed(split)), [])

    def test_leading_zero(self):
        self.assertEqual(compare([('A', '07', 2)], [('A', '7', 2)]),
                         [('A', '07', 2, 0), ('A', '7', 0, 2)])

    def test_missing_order(self):
        self.assertEqual(compare([('A', '08', 3)], []), [('A', '08', 3, 0)])

    def test_invalid_inputs(self):
        for row in [('A', '', 1), (' B', '08', 1), ('A', 7, 1),
                    ('A', '07', True), ('B', '07', 0), ('A', '07', 1.5)]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                quantities([row])


if __name__ == '__main__':
    print('order,shade,basket_units,erp_units')
    for mismatch in compare(CART, ERP):
        print(*mismatch, sep=',')
