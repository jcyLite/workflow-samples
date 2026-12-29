# A room or a serviced apartment?

A guest comparing one night sees ₹3,200 for the room and ₹3,400 for the flat. At two nights the flat costs ₹6,200, saving ₹200. Its ₹600 cleaning fee applies once.

![Two sample stays in Kochi for two guests](1152.png)

[Mobile preview](390.png) · [Download the self-contained page](https://raw.githubusercontent.com/jcyLite/workflow-samples/main/stays/index.html) · [Browser test](check.cjs)

Save the HTML and open it locally. Change the duration, then choose a property to preview the enquiry. All listings and figures are invented. Taxes, live inventory and message delivery are outside the example.

Run `node check.cjs` with Playwright and Chrome installed. The test checks four durations and both choices at each of three viewport widths, including whether a changed duration updates the enquiry. It verifies there is no horizontal overflow and no web request from the page.

For another example of checking money amounts, see [the CSV reconciliation tool](https://github.com/jcyLite/order-check-cn).
