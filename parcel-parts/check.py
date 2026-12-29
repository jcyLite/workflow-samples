"""Check evidence of delivery against the expected parts for one consignment."""
import unittest


def reconcile(expected, events):
    parts = set(expected)
    if not parts or len(parts) != len(expected) or any(
        not isinstance(p, str) or not p.strip() for p in parts
    ):
        raise ValueError("expected unique non-empty part IDs")
    seen, extras, repeated = set(), set(), set()
    missing_id = False
    for event in events:
        if event["Code"] != "DEL":
            continue
        part = event.get("Part")
        if not isinstance(part, str) or not part.strip():
            missing_id = True
        elif part not in parts:
            extras.add(part)
        elif part in seen:
            repeated.add(part)
        else:
            seen.add(part)
    missing = sorted(parts - seen)
    state = "review" if extras or missing_id else "incomplete" if missing else "covered"
    return dict(state=state, missing=missing, repeated=sorted(repeated),
                unexpected=sorted(extras), unkeyed=missing_id)


A = {"Code": "DEL", "Part": "BOX-01"}
B = {"Code": "DEL", "Part": "BOX-02"}
manifest = ["BOX-01", "BOX-02"]


class Tests(unittest.TestCase):
    def test_repeat(self):
        result = reconcile(manifest, [A, A, dict(B, Code="COUR")])
        self.assertEqual((result["state"], result["missing"], result["repeated"]),
                         ("incomplete", ["BOX-02"], ["BOX-01"]))

    def test_order(self):
        self.assertEqual(reconcile(manifest, [B, A, A]), reconcile(manifest, [A, A, B]))
        self.assertEqual(reconcile(manifest, [A, B])["state"], "covered")

    def test_unknown(self):
        for part in ("BOX-03", None, ""):
            with self.subTest(part=part):
                self.assertEqual(reconcile(manifest, [A, B, dict(A, Part=part)])["state"], "review")

    def test_bad_manifest(self):
        for ids in ([], ["x", "x"], [""]):
            with self.assertRaises(ValueError):
                reconcile(ids, [A])


if __name__ == "__main__":
    print(reconcile(manifest, [A, A]))
    print(reconcile(manifest, [A, A, B]))
