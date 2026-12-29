"""Screen a sample product CSV before publishing a catalog. No external dependencies."""
import csv
from collections import Counter
from decimal import Decimal
from io import StringIO
import re

sample = """sku,title,price,stock
0007,Blue cup,12.00,4
0008,Green cup,11.50,0
A9,Tea pot,31.00,1
 a9 ,Tea pot,32.00,1
B3,Tea tin,8.125,2
D4,Tray,16.00,-2
0010,Saucer,3.50,2
"""


def validate(text):
    rows = list(csv.DictReader(StringIO(text)))
    counts = Counter(row['sku'].strip().upper() for row in rows)
    ready, review = [], []
    for line, row in enumerate(rows, 2):
        sku = row['sku'].strip().upper()
        if not sku or not row['title'].strip():
            reason = 'missing identifier or name'
        elif counts[sku] > 1:
            reason = 'duplicate SKU'
        elif not re.fullmatch(r'[0-9]+(?:\.[0-9]{1,2})?', row['price']):
            reason = 'invalid price'
        elif not re.fullmatch('[0-9]+', row['stock']):
            reason = 'invalid stock'
        else:
            ready.append((sku, Decimal(row['price']), int(row['stock'])))
            continue
        review.append((line, reason))
    return ready, review


if __name__ == '__main__':
    ready, review = validate(sample)
    assert [sku for sku, _, _ in ready] == ['0007', '0008', '0010']
    assert ready[1][2] == 0
    assert review == [(4, 'duplicate SKU'), (5, 'duplicate SKU'),
                      (6, 'invalid price'), (7, 'invalid stock')]
    print('Ready:', [sku for sku, _, _ in ready])
    print('Review:', review)
