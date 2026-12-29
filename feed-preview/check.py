"""Compare a partial feed preview against the current single-channel catalog."""
import csv
import sys
import unittest
from collections import defaultdict


def index(rows):
    out = {}
    for sku, listing in rows:
        for value in (sku, listing):
            if not isinstance(value, str) or not value or value != value.strip():
                raise ValueError("Identifiers must be nonempty, trimmed text")
        if sku in out:
            raise ValueError("Duplicate source SKU")
        out[sku] = listing
    return out


def conflicts(live, preview):
    current, changes = index(live), index(preview)
    owners = defaultdict(list)
    for sku, listing in {**current, **changes}.items():
        owners[listing].append(sku)
    for listing, skus in sorted(owners.items()):
        if len(skus) > 1 and any(current.get(s) != listing for s in skus):
            for sku in sorted(skus):
                status = "unchanged" if current.get(sku) == listing else "incoming"
                yield listing, sku, status


LIVE = [('J1', 'COAT-07'), ('J2', 'COAT-07-UK'), ('J3', 'COAT-09-UK'),
        ('S1', 'OLD'), ('S2', 'OLD')]
PREVIEW = [('J2', 'COAT-07'), ('J3', 'COAT-09')]


class PreviewTest(unittest.TestCase):
    def test_collision_with_unchanged_row(self):
        self.assertEqual(len(set(dict(PREVIEW).values())), 2)
        self.assertEqual(list(conflicts(LIVE, PREVIEW)),
                         [('COAT-07', 'J1', 'unchanged'), ('COAT-07', 'J2', 'incoming')])

    def test_prior_collision_alone(self):
        self.assertEqual(list(conflicts(LIVE, [('S1', 'OLD')])), [])

    def test_swap_is_atomic(self):
        self.assertEqual(list(conflicts([('a', '1'), ('b', '2')],
                                        [('b', '1'), ('a', '2')])), [])

    def test_incoming_pair(self):
        self.assertEqual(list(conflicts([], [('B', '01'), ('A', '01')])),
                         [('01', 'A', 'incoming'), ('01', 'B', 'incoming')])

    def test_exact_text(self):
        self.assertEqual(list(conflicts([('A', '01')], [('B', '1')])), [])

    def test_ambiguous_input(self):
        for rows in [[('A', 'x'), ('A', 'y')], [('A', '')], [(None, 'x')], [('A ', 'x')]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                list(conflicts(LIVE, rows))


if __name__ == '__main__':
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('listing_id', 'source_sku', 'status'))
    writer.writerows(conflicts(LIVE, PREVIEW))
