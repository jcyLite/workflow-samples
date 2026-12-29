# Two delivery events, one box still unaccounted for

A support agent sees two delivery scans for a two-box shipment. Both reference BOX-01. Compare the distinct parts with the packing manifest before closing the ticket.

From this directory run `python3 check.py` and `python3 -m unittest check`. No packages or network access are needed.

| Evidence | Result |
|---|---|
| BOX-01 delivered twice | Incomplete. Check BOX-02 |
| Add BOX-02 delivered | Both covered. Keep the repeated scan flag |
| A delivery with an unknown or missing part ID | Review the mapping |

The example uses synthetic rows shaped like the [public shipment response](https://api-docs.gosweetspot.com/docs/shipments/get.html). It assumes a single consignment, a separate complete manifest, stable part IDs and a carrier that uses DEL for delivery. Keep IDs as strings. Group by consignment before calling this check. A repeated scan may be legitimate.

This measures evidence coverage only. It does not infer loss, correct reversals, or update a live shipment. Confirm carrier codes and exception rules before applying it to a real export. Created with Codex assistance.
