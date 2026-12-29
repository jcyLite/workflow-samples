"""Compare brand mentions for the same assistant and unchanged question."""
import csv
import sys


def index(rows):
    result = {}
    for engine, question, rank in rows:
        key = engine.strip(), question.strip()
        if not all(key) or key in result:
            raise ValueError(f"missing or duplicate key: {key}")
        if rank != "-" and not (rank.isascii() and rank.isdigit() and int(rank) > 0):
            raise ValueError(f"expected positive rank or '-' for an observed miss: {rank!r}")
        result[key] = None if rank == "-" else int(rank)
    return result


def compare(before, after):
    shared = sorted(before.keys() & after.keys())
    if not shared:
        raise ValueError("no comparable answers")
    def counts(data, keys):
        return f"{sum(data[k] is not None for k in keys)}/{len(keys)}"
    result = [("all observed", counts(before, before), counts(after, after)),
              ("same pairs", counts(before, shared), counts(after, shared))]
    for k in sorted(before.keys() | after.keys()):
        if k not in after:
            status = "before only"
        elif k not in before:
            status = "after only"
        elif before[k] == after[k]:
            continue
        elif after[k] is None:
            status = "lost"
        elif before[k] is None:
            status = "gained"
        else:
            status = "rank changed"
        result.append((status, *k))
    return result


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = csv.reader(f)
        if next(rows, None) != ["assistant", "question_id", "rank"]:
            raise ValueError("unexpected columns")
        return index(rows)


if __name__ == "__main__":
    paths = sys.argv[1:] or ["before.csv", "after.csv"]
    a, b = map(read, paths)
    csv.writer(sys.stdout, lineterminator="\n").writerows(compare(a, b))
