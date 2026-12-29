"""Review one-to-one sales order mappings across two fictional stores."""
import csv
import sys
import unittest
from collections import defaultdict


def review(orders, postings):
    """Rows are (store, order, cents) and (store, order, ERP document, cents)."""
    expected = {}
    docs = defaultdict(dict)
    owners = {}

    def validate(store, order, cents):
        if any(type(v) is not str or not v or v != v.strip() for v in (store, order)):
            raise ValueError('Expected nonempty, trimmed source IDs')
        if type(cents) is not int or cents < 0:
            raise ValueError('Use nonnegative integer cents')

    for store, order, cents in orders:
        validate(store, order, cents)
        key = store, order
        if key in expected:
            raise ValueError('Duplicate input order')
        expected[key] = cents
    for store, order, doc, cents in postings:
        validate(store, order, cents)
        if type(doc) is not str or not doc or doc.strip() != doc:
            raise ValueError('Invalid document ID')
        key = store, order
        if doc in owners and owners[doc] != (key, cents):
            raise ValueError('Conflicting copies of one ERP document')
        owners[doc] = key, cents
        docs[key][doc] = cents

    for key in sorted(expected.keys() | docs.keys()):
        linked = docs[key]
        if key not in expected:
            reason = 'unknown source'
        elif not linked:
            reason = 'missing'
        elif len(linked) > 1:
            reason = 'multiple documents'
        elif sum(linked.values()) != expected[key]:
            reason = 'amount mismatch'
        else:
            continue
        yield (*key, reason, '|'.join(sorted(linked)), expected.get(key, ''), sum(linked.values()))


ORDERS = [('North', '1001', 4800), ('South', '1001', 4800)]
POSTINGS = [('North', '1001', 'E7', 4800), ('North', '1001', 'E8', 4800)]
GOOD = [POSTINGS[0], ('South', '1001', 'E8', 4800)]


class MappingTests(unittest.TestCase):
    def test_equal_totals(self):
        self.assertEqual(sum(x[-1] for x in ORDERS), sum(x[-1] for x in POSTINGS))
        self.assertEqual(list(review(ORDERS, POSTINGS)), [
            ('North', '1001', 'multiple documents', 'E7|E8', 4800, 9600),
            ('South', '1001', 'missing', '', 4800, 0)])

    def test_reused_reference(self):
        self.assertEqual(list(review(ORDERS, GOOD)), [])

    def test_repeated_export_row(self):
        self.assertEqual(list(review(ORDERS, GOOD + GOOD)), [])

    def test_document_conflict(self):
        with self.assertRaises(ValueError):
            list(review(ORDERS, GOOD + POSTINGS))

    def test_amount(self):
        self.assertEqual(list(review(ORDERS, [GOOD[0], ('South','1001','E8',4700)])),
                         [('South', '1001', 'amount mismatch', 'E8', 4800, 4700)])

    def test_orphan(self):
        self.assertEqual(list(review([], GOOD[:1]))[0][2], 'unknown source')

    def test_bad_source(self):
        for rows in (ORDERS * 2, [('North', '', 0)], [('North', '1001', 48.0)]):
            with self.assertRaises(ValueError):
                list(review(rows, []))


if __name__ == '__main__':
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(('store', 'order_ref', 'issue', 'erp_docs', 'expected_cents', 'posted_cents'))
    out.writerows(review(ORDERS, POSTINGS))
