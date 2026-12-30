# Does pickup still send the delivery address?

[Open the local fixture](index.html), enter a fictitious address, choose Pickup, and preview the submission. Only the order code and fulfilment method should appear. Select Delivery again and the draft returns. No request leaves the page.

Run `node check.cjs` with Playwright and Chrome installed. At each of three widths the test first removes the disabling rule. Merely hiding the field leaves the old value in the form data. The corrected version excludes it on pickup, checks that switching back restores the draft, and verifies an empty address blocks delivery but allows pickup.

This example models an explicit policy for one form. It covers native FormData, not a custom serializer or server. A server should independently decide which fields are applicable. Use synthetic inputs only. Made with Codex assistance.
