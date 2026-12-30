"""Classify exported attempts for one build and one fixed test configuration."""
import unittest


def classify(expected, rows):
    groups = {}
    for case, browser in expected:
        key = case, browser
        if key in groups or not case or not browser:
            raise ValueError("invalid or duplicate plan key")
        groups[key] = {}
    for case, browser, attempt, result in rows:
        key = case, browser
        if key not in groups or type(attempt) is not int or attempt < 1:
            raise ValueError("unplanned key or invalid attempt")
        if result not in ("pass", "fail"):
            raise ValueError("unmapped result")
        if groups[key].setdefault(attempt, result) != result:
            raise ValueError("conflicting results for one attempt")

    report = {}
    for key, runs in groups.items():
        if not runs or max(runs) != len(runs):
            label = "incomplete"
        elif runs[len(runs)] == "fail":
            label = "failed"
        elif "fail" in runs.values():
            label = "recovered"
        else:
            label = "clean"
        report[key] = label
    return report


CHROME = ("checkout", "Chrome")
SAFARI = ("checkout", "Safari")
PLAN = [CHROME, SAFARI]
ROWS = [(*SAFARI, 1, "fail"), (*CHROME, 1, "fail"), (*CHROME, 2, "pass")]


class Tests(unittest.TestCase):
    def test_separate_browsers(self):
        self.assertEqual(classify(PLAN, ROWS), {CHROME: "recovered", SAFARI: "failed"})

    def test_order(self):
        self.assertEqual(classify(PLAN, reversed(ROWS)), classify(PLAN, ROWS))

    def test_identical_copy(self):
        self.assertEqual(classify(PLAN, ROWS * 2), classify(PLAN, ROWS))

    def test_clean_and_missing(self):
        self.assertEqual(classify(PLAN, [(*CHROME, 1, "pass")]),
                         {CHROME: "clean", SAFARI: "incomplete"})

    def test_gap(self):
        self.assertEqual(classify(PLAN, ROWS + [(*SAFARI, 3, "pass")])[SAFARI], "incomplete")

    def test_later_failure(self):
        self.assertEqual(classify(PLAN, ROWS + [(*CHROME, 3, "fail")])[CHROME], "failed")

    def test_conflict(self):
        with self.assertRaises(ValueError):
            classify(PLAN, ROWS + [(*SAFARI, 1, "pass")])

    def test_bad_inputs(self):
        for row in [(*SAFARI, 0, "pass"), (*SAFARI, 2, "skip"), ("other", "A", 1, "fail")]:
            with self.assertRaises(ValueError):
                classify(PLAN, [row])
        with self.assertRaises(ValueError):
            classify(PLAN * 2, [])


if __name__ == "__main__":
    for (case, browser), status in classify(PLAN, ROWS).items():
        print(case, browser, status)
