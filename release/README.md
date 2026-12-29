# Release check · Filtered CSV export

A browser can download a perfectly valid CSV containing the wrong rows. This test parses the actual file and compares its contents with the visible table.

[Browser fixture](index.html) · [Test](check.cjs) · [Run log](results.txt)

## QA-01 · Closed tickets included in Open export

**Reproduction.** Open the local HTML with `?fixture=broken`, choose Open, then Export visible rows. Open the CSV as text to preserve leading zeros.

**Expected.** Rows 01 and 03, in display order. **Observed.** Rows 01, 02 and 03. Ticket 02 was closed. The export action used the full list while the screen applied the status filter.

**Impact.** A team importing the file into a callback queue could contact someone about a resolved ticket. Hold release of this export until the file matches the selected view.

## Retest

Open the file without the query string. The fixed export shares the table's filter. Run `node check.cjs` with Playwright, Chrome and Python 3 installed. The test runs against both variants. It fails if the deliberately seeded defect goes undetected.

| Selection | Required behaviour | Broken build | Fixed build |
|---|---|---|---|
| Open | 01 and 03, including quoted text and a comma | Extra 02 | Pass |
| Closed | 02 only | Extra 01 and 03 | Pass |
| Paused | Empty view, export disabled | Pass | Pass |
| All | All three rows in order | Pass | Pass |

All four cases were run at 390 and 1280 CSS pixels in Chrome. Both widths passed on the corrected fixture. This is an AI-assisted exercise on synthetic tickets. Server-side pagination, permissions, physical devices and a live customer system are outside this check.
