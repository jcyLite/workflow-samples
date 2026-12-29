"""One ordinary Pod, two resource requests, and three fictional nodes."""
import unittest
from itertools import product


def fit(remaining, request):
    """Return the indices of nodes with room for both requested resources."""
    cpu, mem = request
    return [i for i, (mcpu, mib) in enumerate(remaining)
            if mcpu >= cpu and mib >= mem]


class CapacityTest(unittest.TestCase):
    def test_same_totals(self):
        for name, nodes, expected in [
            ('split', [(800, 256), (400, 1024), (300, 768)], []),
            ('aligned', [(800, 1024), (400, 256), (300, 768)], [0])
        ]:
            self.assertEqual(tuple(map(sum, zip(*nodes))), (1500, 2048))
            eligible = fit(nodes, (600, 768))
            self.assertEqual(eligible, expected)
            print(f'{name}: 1500m + 2048Mi remaining, {len(eligible)} fitting node(s)')

    def test_boundary(self):
        for cpu, mem in product((599, 600, 601), (767, 768, 769)):
            with self.subTest(cpu=cpu, mem=mem):
                actual = fit([(cpu, mem)], (600, 768))
                expected = [] if cpu == 599 or mem == 767 else [0]
                self.assertEqual(actual, expected)
        self.assertEqual(fit([], (600, 768)), [])
        print('Nine boundary cases and an empty pool passed.')


if __name__ == '__main__':
    unittest.main()
