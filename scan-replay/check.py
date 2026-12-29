"""Offline, synthetic tracking events. Each call covers one complete batch."""
import unittest


def notices(rows):
    """Return delivery notice keys, suppressing any parcel with conflicting scans."""
    seen, delivered, review = {}, set(), set()
    for account, parcel, scan, status in rows:
        if not all(isinstance(x, str) and x.strip() for x in (account, parcel, scan, status)):
            raise ValueError("Expected four non-empty strings")
        key = account, parcel
        event = key, scan
        if seen.setdefault(event, status) != status:
            review.add(key)
        if status == "delivered":
            delivered.add(key)
        elif status not in {"collected", "in_transit"}:
            review.add(key)
    return sorted(delivered - review), sorted(review)


A = ("seller-A", "007", "s2", "delivered")
B = ("seller-B", "007", "s2", "delivered")
LATE = ("seller-A", "007", "s1", "in_transit")


class TestNotices(unittest.TestCase):
    def test_retry(self):
        self.assertEqual(notices([A, A]), ([A[:2]], []))

    def test_distinct_scans(self):
        self.assertEqual(notices([A, A[:2] + ("s3", "delivered")]), ([A[:2]], []))

    def test_late(self):
        self.assertEqual(notices([A, LATE]), ([A[:2]], []))

    def test_accounts(self):
        self.assertEqual(notices([B, A, A, LATE]), ([A[:2], B[:2]], []))

    def test_conflict(self):
        changed = A[:3] + ("collected",)
        for pair in ([A, changed], [changed, A]):
            self.assertEqual(notices(pair + [B]), ([B[:2]], [A[:2]]))

    def test_unknown(self):
        self.assertEqual(notices([A, LATE[:3] + ("reversed",)]), ([], [A[:2]]))

    def test_no_delivery(self):
        self.assertEqual(notices([LATE]), ([], []))

    def test_missing(self):
        with self.assertRaises(ValueError):
            notices([("seller", "", "s2", "delivered")])


if __name__ == "__main__":
    print("Single seller:", notices([A, A, LATE]))
    print("Two sellers:", notices([A, A, LATE, B]))
    print("Conflict:", notices([A, A[:3] + ("collected",), B]))
