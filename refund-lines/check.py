"""Match synthetic shop refunds to ERP credit lines. Python 3.9+, no I/O."""
from collections import Counter
from typing import NamedTuple


class Row(NamedTuple):
    order: str
    refund: str
    line: str
    sku: str
    qty: int
    cents: int


def totals(rows, fields):
    result = Counter()
    for row in rows:
        key = tuple(getattr(row, field) for field in fields)
        result[key, 'qty'] += row.qty
        result[key, 'cents'] += row.cents
    return result


def compare(shop, ledger):
    """Report the signed ledger excess for each key and measure."""
    fields = ('order', 'refund', 'line', 'sku')
    delta = totals(ledger, fields)
    delta.subtract(totals(shop, fields))
    return {key: value for key, value in sorted(delta.items()) if value}


if __name__ == '__main__':
    # Two units at $12 on one order line, one promotional unit at $9 on another.
    a = Row('O7', 'R2', 'L1', 'MUG', 2, 2400)
    b = Row('O7', 'R2', 'L2', 'MUG', 1, 900)
    shop = [a, b]
    unit = a._replace(qty=1, cents=1200)
    assert not compare(shop, [b, unit, unit])
    swapped = [a._replace(cents=900), b._replace(cents=2400)]
    assert totals(shop, ['sku']) == totals(swapped, ['sku'])
    delta = compare(shop, swapped)
    assert delta == {(('O7', 'R2', 'L1', 'MUG'), 'cents'): -1500,
                     (('O7', 'R2', 'L2', 'MUG'), 'cents'): 1500}
    print('Both reports show 3 MUG units and USD 33.00')
    for (key, measure), excess in delta.items():
        print('/'.join(key), measure, f'{excess:+d}')
    assert len(compare(shop, [a, b, b])) == 2  # repeated credit
    assert len(compare(shop, [a])) == 2  # missing line
    assert len(compare(shop, [a, b._replace(order='O8')])) == 4
    assert len(compare(shop, [a, b._replace(refund='R3')])) == 4
    assert list(compare(shop, [a, b._replace(qty=2)]).values()) == [1]
    print('7 cases passed')
