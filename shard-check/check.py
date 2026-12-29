"""Read small, trusted synthetic JUnit fixtures. No cluster access required."""
import unittest
from xml.etree import ElementTree as ET


def verdict(expected, reports):
    """Each entry is (shard, XML) from a single execution and attempt."""
    expected = set(expected)
    if not expected:
        raise ValueError('Specify at least one expected shard')
    seen, failing = set(), []
    for shard, xml in reports:
        if shard not in expected or shard in seen:
            raise ValueError('Unexpected or repeated report: ' + shard)
        seen.add(shard)
        suite = ET.fromstring(xml)
        if suite.tag not in ('testsuite', 'testsuites'):
            raise ValueError('Unknown root')
        cases = list(suite.iter('testcase'))
        if not any(case.find('skipped') is None for case in cases):
            raise ValueError('No executed test cases: ' + shard)
        for case in cases:
            for tag in ('failure', 'error'):
                if case.find(tag) is not None:
                    failing.append((shard, case.get('classname', ''), case.get('name', ''), tag))
    missing = sorted(expected - seen)
    status = 'FAIL' if failing else 'INCOMPLETE' if missing else 'PASS'
    return status, missing, sorted(failing)


def report(body=''):
    return ('<testsuite><testcase classname="Checkout" name="submit">'
            + body + '</testcase></testsuite>')


PLAN = ['east', 'west']
EAST = ('east', report('<failure message="Wrong total"/>'))
WEST = ('west', report())


class ReportTests(unittest.TestCase):
    def test_same_name_both_orders(self):
        for data in ([EAST, WEST], [WEST, EAST]):
            self.assertEqual(verdict(PLAN, data),
                             ('FAIL', [], [('east', 'Checkout', 'submit', 'failure')]))

    def test_missing_shard(self):
        self.assertEqual(verdict(PLAN, [WEST]), ('INCOMPLETE', ['east'], []))

    def test_known_failure_and_missing(self):
        self.assertEqual(verdict(PLAN, [EAST])[:2], ('FAIL', ['west']))

    def test_duplicate_or_unexpected_shard(self):
        for data in ([WEST, WEST], [('north', report())]):
            with self.assertRaises(ValueError):
                verdict(PLAN, data)

    def test_skipped_or_empty(self):
        for xml in (report('<skipped/>'), '<testsuite/>'):
            with self.assertRaises(ValueError):
                verdict(PLAN, [('east', xml), WEST])

    def test_nested_error(self):
        xml = '<testsuites>' + report('<error/>') + '</testsuites>'
        self.assertEqual(verdict(PLAN, [('east', xml), WEST])[-1][0][-1], 'error')

    def test_complete_run(self):
        self.assertEqual(verdict(PLAN, [('east', report()), WEST]), ('PASS', [], []))


if __name__ == '__main__':
    for label, reports in [('collision', [EAST, WEST]), ('missing', [WEST]),
                           ('complete', [('east', report()), WEST])]:
        status, missing, failures = verdict(PLAN, reports)
        print(label, status, 'missing:', missing, 'failures:', failures)
