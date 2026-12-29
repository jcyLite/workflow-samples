"""Check literal JSON keys and the small {name} placeholder dialect below."""
import json
import re
from collections import Counter
from unittest import TestCase, main


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'duplicate JSON key: {key}')
        obj[key] = value
    return obj


def read(text):
    obj = json.loads(text, object_pairs_hook=unique)
    if not isinstance(obj, dict) or not all(isinstance(v, str) for v in obj.values()):
        raise ValueError('expected a flat object of message strings')
    return obj


def slots(message):
    pattern = r'\{([A-Za-z_][A-Za-z_0-9]*)\}'
    if re.search('[{}]', re.sub(pattern, '', message)):
        raise ValueError('unsupported brace syntax')
    return Counter(re.findall(pattern, message))


def compare(source, target):
    left, right = map(read, (source, target))
    if left.keys() != right.keys():
        raise ValueError('message keys differ')
    return sorted(k for k in left if slots(left[k]) != slots(right[k]))


EN = '{"pickup": "{name}, show {code} at the desk. Keep {code} for returns."}'
FR = '{"pickup": "Présentez {code} au guichet, {name}. Gardez {code} pour les retours."}'


class MessageTests(TestCase):
    def test_order(self):
        self.assertEqual(compare(EN, FR), [])

    def test_missing_copy(self):
        broken = FR.replace('{code}', 'ce numéro', 1)
        self.assertEqual(set(slots(read(EN)['pickup'])), set(slots(read(broken)['pickup'])))
        self.assertEqual(compare(EN, broken), ['pickup'])

    def test_rename(self):
        self.assertEqual(compare(EN, FR.replace('{name}', '{nom}')), ['pickup'])

    def test_invalid(self):
        for raw in [FR.replace('pickup', 'order'), '{"pickup": 42}', '[]',
                    '{"pickup":"A","pickup":"B"}', FR.replace('{name}', '{{name}}')]:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                compare(EN, raw)


if __name__ == '__main__':
    main(verbosity=2)
