# Courtyard · A room planner

[Phone](390.png) · [Tablet](768.png) · [Desktop](1280.png) · [Single-file source](index.html)

![Floor plan with a centre dance floor](1280.png)

Open the downloaded HTML in a browser. Enter **81 guests**. The hall is one seat short. Uncheck “Leave space for dancing” to fit everyone and see 15 seats left. At 97 the room is too small in either layout.

This is an original design exercise with synthetic data. Tables seat eight. Reserving the centre removes two tables. The illustration is schematic, with no booking service, floor plan measurements or code compliance assumptions.

Run `node check.cjs` with Chrome and Playwright. Each of three viewport widths covers both room layouts, seven valid group sizes, four invalid entries, keyboard recovery from overflow and absence of external requests. Use `--capture` to refresh screenshots.
