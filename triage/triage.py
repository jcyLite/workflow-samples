"""Replay synthetic inbox events in arrival order. No network or messaging."""
import csv
from pathlib import Path
from collections import Counter

LABELS = {
    "pricing": {"报价", "需要报价", "hello, can i get a quote?"},
    "human": {"转人工", "agent please"},
    "support": {"没收到货", "退款"},
    "opt_out": {"请勿联系", "please stop"},
    "greeting": {"你好"},
}


def replay(rows):
    seen, paused = {}, set()
    for row in rows:
        key, thread, text = (row[name] for name in ("event", "thread", "text"))
        payload = thread, text
        if key in seen:
            label = "retry" if seen[key] == payload else "conflict"
        else:
            seen[key] = payload
            label = next((name for name, examples in LABELS.items()
                          if text.strip().casefold() in examples), "review")
        if label in {"human", "support", "opt_out", "conflict", "review"}:
            paused.add(thread)
        if label == "retry":
            action = "skip"
        elif label in {"review", "conflict"}:
            action = "manual_review"
        elif label == "opt_out":
            action = "suppress"
        elif label in {"support", "human"}:
            action = "handoff"
        elif thread in paused:
            action = "hold"
        else:
            action = "draft_only"
        yield dict(row, label=label, action=action)


if __name__ == "__main__":
    root = Path(__file__).parent
    with (root / "messages.csv").open(encoding="utf8", newline="") as source:
        rows = list(csv.DictReader(source))
    results = list(replay(rows))
    assert [r["action"] for r in results] == (
        "draft_only handoff hold skip suppress hold handoff hold suppress "
        "draft_only handoff draft_only manual_review manual_review draft_only manual_review"
    ).split()
    assert [r["label"] for r in results] == (
        "pricing human pricing retry opt_out pricing support pricing opt_out "
        "pricing human greeting review review pricing conflict"
    ).split()
    assert all(all(r[k] == v for k, v in raw.items()) for raw, r in zip(rows, results))
    with (root / "review.csv").open("w", encoding="utf8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=results[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
    print("Verified", len(results), "rows including original IDs and text")
    print(dict(Counter(r["label"] for r in results)))
    print(dict(Counter(r["action"] for r in results)))
