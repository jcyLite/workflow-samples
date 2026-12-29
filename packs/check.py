"""Synthetic grocery feed comparison. Quantities only, no unit price inference."""
from decimal import Decimal
import re


def pack(label):
    match = re.fullmatch(r'(?:(\d+)\s*[x×]\s*)?(\d+(?:\.\d+)?)\s*(kg|g|ml|l)', label.lower().strip())
    if not match:
        return None
    count, size, unit = match.groups()
    count = int(count or 1)
    size = Decimal(size)
    if count <= 0 or size <= 0:
        return None
    base = 'g' if unit in {'kg', 'g'} else 'ml'
    return count, size * (1000 if unit in {'kg', 'l'} else 1), base


def classify(a, b):
    left, right = pack(a), pack(b)
    if left is None or right is None:
        return 'unparsed'
    if left[2] != right[2]:
        return 'unit family'
    if left[:2] == right[:2]:
        return 'same pack'
    if left[0]*left[1] == right[0]*right[1]:
        return 'same total, different pack'
    return 'net quantity'


if __name__ == '__main__':
    cases = [
        ('0.5 kg', '500g', 'same pack'),
        ('2 x 250 g', '2×0.25kg', 'same pack'),
        ('1 L', '1000 ml', 'same pack'),
        ('2 x 250g', '500 g', 'same total, different pack'),
        ('1 kg', '900 g', 'net quantity'),
        ('500 ml', '500 g', 'unit family'),
        ('family pack', '500g', 'unparsed'),
    ]
    for a, b, expected in cases:
        assert classify(a, b) == classify(b, a) == expected
        print(a, '|', b, '|', expected)
