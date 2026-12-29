# A carrier can lead on both lanes and trail overall

The two carriers handled different work. Here are on-time shipments over eligible shipments for one fictional service level and period.

| Carrier | Metro | Regional | Observed | 50% each lane |
|---|---|---|---|---|
| A | 9/10 | 60/100 | 62.7% | 75.0% |
| B | 85/100 | 5/10 | 81.8% | 67.5% |

A led within each lane, yet 100 of its 110 shipments were regional. The observed rate answers how often the actual shipments arrived on time. The last column uses the same lane weights for both carriers. Equal weights happen to match the combined shipment mix here.

Run from this directory with Python 3.9 or newer.

    python3 check.py
    python3 -m unittest check

For a real comparison, agree on the delivery window, exclusions and target lane weights first. Use one row per carrier and lane. Missing coverage stops the calculation. The smallest cells have only ten shipments. Inspect sample sizes and uncertainty before making any allocation decision.

Synthetic data, no live systems or customer records. Created with Codex assistance.
