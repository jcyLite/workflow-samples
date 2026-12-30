# Which thumbnail gets focus after a preview closes?

Open [the two-print gallery](index.html) locally. Tab to Dusk, press Enter and close the preview with Escape. The focus outline should surround Dusk. Reopen it and activate Close with Enter. A gallery that always returns to Dawn forces keyboard users to repeat their navigation.

Run `node check.cjs` with Playwright and Google Chrome installed. The test injects a faulty close handler into a disposable page and expects a failure specifically on the second print. A fresh page relies on the native HTML dialog to restore focus. Each run checks the dialog name, initial focus, dismissal and resulting focus at 390, 768 and 1280 CSS pixels.

This independent local example uses two original CSS illustrations. It does not test a production plugin, a screen reader or physical mobile devices. Created with Codex assistance.
