"""Review candidate manufacturer part numbers. Fictional data, no fitment decisions."""
from collections import defaultdict
import re


def key(code):
    value = code.strip().upper()
    if not re.fullmatch(r'[A-Z0-9]+(?:[ -][A-Z0-9]+)*', value):
        return None
    return re.sub('[ -]', '', value)


def index(rows):
    result = defaultdict(set)
    for brand, code, sku in rows:
        value = key(code)
        if value is None:
            raise ValueError(code)
        result[(brand, value)].add(sku)
    return result


def review(catalog, brand, code):
    value = key(code)
    if value is None:
        return 'check format'
    matches = catalog.get((brand, value), set())
    if len(matches) > 1:
        return 'ambiguous'
    if not matches:
        return 'no match'
    return 'candidate ' + next(iter(matches))


if __name__ == '__main__':
    items = [('North', '00-614-20', 'F01'), ('South', '0061420', 'F02'),
             ('North', 'B421R', 'A01'), ('North', 'B421L', 'A02'),
             ('North', 'Q-002', 'X01'), ('North', 'Q0 02', 'X02')]
    catalog = index(items)
    tests = [('North','00 614 20','candidate F01'),
             ('South','0061420','candidate F02'),
             ('North','61420','no match'),
             ('North','B421R','candidate A01'),
             ('North','B421','no match'),
             ('North','Q002','ambiguous'),
             ('North','Q/002','check format')]
    for brand, code, expected in tests:
        result = review(catalog, brand, code)
        assert result == expected
        print(brand, code, '|', result)
