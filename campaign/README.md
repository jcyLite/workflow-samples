# Where did the campaign name go?

Run `node check.cjs` with Playwright and Chrome installed. It clicks a sample shop link at three viewport widths for each input below. All pages are served in memory. No analytics or real campaign data is used.

| Incoming query | Expected shop link after decoding |
|---|---|
| No query | No added fields |
| Instagram with a campaign named blue & gold and a debug flag | Source and full campaign name only |
| Campaign named summer+fall plus an internal note | Literal plus sign preserved, note dropped |

The check also requires the link to be fully within the initial viewport and at least 44 CSS pixels tall. Field rules vary between campaigns. This fixture covers a same-site link, with no cookies, redirects or external checkout.
