# Five kits on paper. How many can ship today?

A gift set needs two cups and one box. Each kit must be packed at one warehouse. No transfers are planned.

| Warehouse | Available cups | Available boxes | Packable kits |
|---|---:|---:|---:|
| A | 8 | 1 | 1 |
| B | 2 | 4 | 1 |
| Total | 10 | 5 | 2 |

Pooling stock suggests five kits. Only two can ship under these rules. Moving three empty boxes from B to A would make five possible, assuming nothing else changes.

Run from this directory with Python 3.9 or newer.

    python3 check.py
    python3 -m unittest check

Use one snapshot of available units after holds and reservations. Supply one balance per warehouse and component, including explicit zeros. The check rejects missing and duplicate balances. Test each recipe in isolation. Summing results across recipes that share stock would double count it.

Synthetic data, no network calls or live stock changes. Created with Codex assistance.
