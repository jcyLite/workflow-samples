# Does a failed contact form throw away the question?

A customer types a delivery question on a phone. The form gets a JSON error. A page that treats every completed fetch as a success can thank the customer and erase a message the shop never received.

Run `node check.cjs` with Playwright and Google Chrome installed. The browser test reads [the fixture](contact.html) from disk. All page requests are intercepted locally. No mail is sent.

| Simulated reply | Expected visible result |
|---|---|
| 503 with JSON error | An alert appears. The question remains editable. |
| 200 without a ticket | Keep the draft. Do not show a receipt. |
| 201 with T-0081 | Clear the alert and draft. Show the ticket. |

The test injects a broken success check first to prove the regression is detectable. It then runs all three responses against the corrected page, checking the exact message and request count on each click. The synthetic server creates a ticket only on the last attempt. A real service should check for an existing ticket before retrying an ambiguous response.

Tested at 390 and 1280 CSS pixels in desktop Chrome. Physical devices, live sites and inbox delivery are outside this demo. Created with Codex assistance.
