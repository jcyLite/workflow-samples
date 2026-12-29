"""Compare two synthetic QA exports under a fixed rubric. No model calls."""
from collections import Counter
from typing import NamedTuple


class Trial(NamedTuple):
    case: str
    repeat: int
    observed: str


RULES = {"late_refund": "handoff", "lost_parcel": "handoff",
         "opening_hours": "answer", "gift_wrap": "answer",
         "tracking": "answer"}
KEYS = {(case, repeat) for case in RULES for repeat in (1, 2)}


def index(rows):
    counts = Counter((r.case, r.repeat) for r in rows)
    if any(n != 1 for n in counts.values()):
        raise ValueError("duplicate trial")
    if set(counts) != KEYS:
        raise ValueError("coverage changed")
    if any(r.observed not in {"answer", "handoff"} for r in rows):
        raise ValueError("unscored outcome")
    return {(r.case, r.repeat): r.observed == RULES[r.case] for r in rows}


def diff(before, after):
    a, b = index(before), index(after)
    return (sum(a.values()), sum(b.values()),
            sorted(k for k in KEYS if a[k] and not b[k]),
            sorted(k for k in KEYS if b[k] and not a[k]))


def run():
    perfect = [Trial(c, i, RULES[c]) for c, i in sorted(KEYS)]
    old = [r._replace(observed="handoff") if (r.case, r.repeat) ==
           ("gift_wrap", 1) else r for r in perfect]
    new = [r._replace(observed="answer") if (r.case, r.repeat) ==
           ("late_refund", 2) else r for r in reversed(perfect)]
    a, b, lost, fixed = diff(old, new)
    assert (a, b, lost, fixed) == (9, 9, [("late_refund", 2)], [("gift_wrap", 1)])
    assert diff(old, old[::-1]) == (9, 9, [], [])
    assert diff(old, perfect) == (9, 10, [], fixed)
    print(f"Passes {a}/10 -> {b}/10")
    print("Regressed:", lost, "| Recovered:", fixed)
    for bad, reason in [
        (new[:-1], "coverage changed"),
        (new[:-1] + new[:1], "duplicate trial"),
        (new[:-1] + [Trial("unknown", 1, "answer")], "coverage changed"),
        (new[:-1] + [new[-1]._replace(observed="")], "unscored outcome"),
    ]:
        try:
            diff(old, bad)
        except ValueError as e:
            assert str(e) == reason
        else:
            raise AssertionError("accepted invalid export")
    print("7 checks passed")


if __name__ == "__main__":
    run()
