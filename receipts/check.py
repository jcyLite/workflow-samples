"""Reconcile a synthetic invoice against deliveries using signed integer units."""
from collections import Counter
from itertools import permutations

invoice = {'A': 12, 'B': 8, 'C': 5}
# Receipt line ID, item code, units. Only the first four lines are distinct.
deliveries = [('R1-1', 'A', 6), ('R1-2', 'B', 10), ('R1-3', 'C', 5),
              ('R2-1', 'A', 4), ('R1-1', 'A', 6)]


def compare(expected, events):
    seen = {}
    actual = Counter()
    repeats = 0
    for key, sku, units in events:
        if key in seen:
            if seen[key] != (sku, units):
                raise ValueError('conflicting receipt line ' + key)
            repeats += 1
            continue
        seen[key] = (sku, units)
        actual[sku] += units
    differences = {k: actual[k] - expected.get(k, 0)
                   for k in sorted(set(expected) | set(actual))
                   if actual[k] != expected.get(k, 0)}
    return sum(actual.values()), repeats, differences


if __name__ == '__main__':
    orders = set(permutations(deliveries))
    assert len(orders) == 60
    for order in orders:
        assert compare(invoice, order) == (25, 1, {'A': -2, 'B': 2})
    assert compare(invoice, [('1','A',12), ('2','B',8), ('3','C',5)]) == (25, 0, {})
    try:
        compare(invoice, deliveries + [('R1-1', 'A', 7)])
    except ValueError as err:
        assert str(err) == 'conflicting receipt line R1-1'
    else:
        raise AssertionError('Changed line accepted under original ID')
    print('60 orders | 25 invoiced | 25 received | A -2 | B +2 | 1 exact repeat')
    print('Balanced control passed. Reused ID with changed quantity blocked.')
