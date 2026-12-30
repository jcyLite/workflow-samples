"""Compare two complete synthetic lists of settled charges in a single currency."""
from collections import Counter, defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Charge:
    account: str
    payment: str
    plan: str
    cents: int

    @property
    def key(self):
        return self.account, self.payment


def reconcile(statement, notices):
    # In this exercise each statement row represents exactly one successful charge.
    expected = {c.key: c for c in statement}
    if len(expected) != len(statement):
        raise ValueError('ambiguous statement')
    observed = defaultdict(Counter)
    for c in notices:
        observed[c.key][c] += 1
    results = {}
    for key in sorted(expected.keys() | observed.keys()):
        copies = observed[key]
        if key not in expected:
            result = 'unmatched notice'
        elif not copies:
            result = 'missing notice'
        elif set(copies) != {expected[key]}:
            result = 'review conflict'
        else:
            result = 'matched' if sum(copies.values()) == 1 else 'repeated notice'
        results[key] = result
    return results


if __name__ == '__main__':
    first = Charge('shop', 'A', 'monthly', 2500)
    second = Charge('shop', 'B', 'monthly', 2500)
    other = Charge('club', 'A', 'monthly', 2500)
    changed = Charge('shop', 'A', 'monthly', 2600)
    statement = [first, second]
    notices = [first, first]
    assert sum(x.cents for x in statement) == sum(x.cents for x in notices) == 5000
    result = reconcile(statement, notices)
    assert result == {first.key: 'repeated notice', second.key: 'missing notice'}
    print('Statement and notice totals both USD 50.00:', result)
    assert reconcile(statement, notices + [second])[second.key] == 'matched'
    assert reconcile([first], [changed, first]) == reconcile([first], [first, changed]) == {first.key: 'review conflict'}
    assert reconcile([first], [other]) == {first.key: 'missing notice', other.key: 'unmatched notice'}
    try:
        reconcile([first, first], [])
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate statement key accepted')
    print('Late arrival, conflicting amounts, account isolation and duplicate statement checks passed.')
