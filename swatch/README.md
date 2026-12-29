# Cove · upholstery selector

[Phone](390.png) · [Tablet](768.png) · [Desktop](1280.png) · [Single-file page](index.html) · [Browser test](check.cjs)

![Moss upholstery and matching product reference](768.png)

Save the HTML file and open it locally. Pick a fabric, or tab to the controls and use the arrow keys. The illustration, fabric name, product code and image label should all describe the same choice. The native radio group exposes the selected option without relying on color.

Run `node check.cjs` with Playwright and Chrome installed. Add `--capture` to refresh the previews. The test compares all three fills against expected colors, checks the product information and tests wraparound, label clicks, page width and absence of external requests. These are simulated viewport widths in Chrome.

This AI-assisted study uses a fictional collection and an original vector drawing. There is no checkout, inventory feed or color accuracy guarantee.
