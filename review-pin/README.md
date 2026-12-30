# Two identical buttons, one review note

Open [the local fixture](index.html) in a browser. A reviewer has asked to show the evening start time on a button. After a reorder the second button still says “View time”, but it now belongs to Morning.

The fixture recreates the cards on each edit. A note needs exactly one matching session key. Missing and duplicated keys leave it unplaced for review. Reset restores the original pair. The example assumes stable keys in a single list. It cannot match arbitrary pages without identifiers.

With Playwright and Chrome installed, run `node check.cjs`. The test verifies the visible heading independently of the key, checks the pin geometry and demonstrates the positional mismatch at three viewport widths. It uses synthetic content on a local file. No live feedback tool or customer site was tested. Created with Codex assistance.
