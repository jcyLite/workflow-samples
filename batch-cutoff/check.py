"""Generate a deterministic sensitivity table. All times and rates are synthetic."""
import csv
import sys


def replay(deadline, count=1000):
    # One batch item completes per second. A fallback takes two seconds.
    trigger = deadline - 2
    # Each charged batch item costs 1 unit and a synchronous call costs 2.
    # At the cutoff process all observed completions before starting fallbacks.
    batch = set(range(1, count + 1))
    arrived = {item for item in batch if item <= trigger}
    fallbacks = batch - arrived
    published = {item: "batch" for item in arrived}
    published.update({item: "sync" for item in fallbacks})
    for item in sorted(fallbacks):
        published.setdefault(item, "late batch")
    assert set(published) == batch and "late batch" not in published.values()
    assert all(item <= trigger for item in arrived)
    return len(arrived), len(fallbacks), len(batch) + 2 * len(fallbacks), len(published)


if __name__ == "__main__":
    expected = {402: 2200, 501: 2002, 502: 2000, 503: 1998, 602: 1800}
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(["deadline_s", "batch_used", "fallback_calls", "units", "outputs"])
    for deadline, units in expected.items():
        row = replay(deadline)
        assert row[2] == units and row[3] == 1000
        table.writerow([deadline, *row])
