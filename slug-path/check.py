"""Compare a small, exact-path redirect plan with an approved destination map."""
from collections import defaultdict
import unittest


def trace(old, expected, rules, published):
    targets = defaultdict(set)
    for source, dest in rules:
        targets[source].add(dest)
    path = [old]
    seen = {old}
    while path[-1] in targets:
        choices = targets[path[-1]]
        if len(choices) != 1:
            return 'conflict', path
        nxt = next(iter(choices))
        path.append(nxt)
        if nxt in seen:
            return 'loop', path
        seen.add(nxt)
    end = path[-1]
    if end not in published:
        return 'missing', path
    if end != expected:
        return 'wrong page', path
    return ('chain' if len(path) > 2 else 'ok'), path


class MoveTests(unittest.TestCase):
    def test_routes(self):
        moves = [('/cup', '/mug'), ('/mug', '/shop/mug')]
        for label, rules in [
            ('chain', moves),
            ('ok', [('/cup', '/shop/mug')]),
            ('wrong page', [('/cup', '/')]),
            ('missing', moves[:1]),
            ('loop', [('/cup', '/mug'), ('/mug', '/cup')]),
            ('conflict', moves + [('/cup', '/')]),
            ('ok', [('/cup', '/shop/mug')] * 2)
        ]:
            with self.subTest(rules=rules):
                status, path = trace('/cup', '/shop/mug', rules, {'/', '/shop/mug'})
                self.assertEqual(status, label)
                print(status, '|', ' -> '.join(path))


if __name__ == '__main__':
    unittest.main()
