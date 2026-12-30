# Which spot did the first click mark?

[Open the fixture](index.html). A locker map sits inside a dark frame. On a narrow screen there are bands above and below the map. On a wide one the spare space moves to the sides. Coordinates measured against the outer frame put the mark in the wrong spot on the map.

Run `node check.cjs` with Playwright and Chrome installed. For each of 390 → 1280, 1280 → 390 and 768 → 390 CSS pixels, the test first substitutes frame bounds and expects a failure. On the corrected fixture it clicks the margin, then the locker, then a second map location. The margin is ignored. The first valid mark must remain within three CSS pixels of the target centre after the second click and the resize. The tolerance allows for integer click coordinates scaled up with the map.

Only a fixed-aspect drawing is covered. A responsive page that moves its controls needs a different rule. This is an independent synthetic exercise made with Codex assistance. No live product or participant data was used.
