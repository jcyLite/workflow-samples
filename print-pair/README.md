# The invoice still has two pages. Where is the total?

A page count check passes twice. In the first PDF the label is on page one and the amount is on page two. In the second PDF the whole summary moves to page two.

This example uses Playwright to print two synthetic invoices in Chrome. Each page has seven inches of usable height. The header leaves half an inch free. Each row needs 0.35 inches. The only change is setting `break-inside: avoid` on the summary.

## Run locally

On macOS with Swift, PDFKit, Node.js, Google Chrome and Playwright installed, run `node check.cjs` in this directory. The script reads text from each PDF page with PDFKit. It requires both strings to appear exactly once and checks the expected page of each one. It deletes the temporary files at the end.

```
split | 2 PDF pages | label on 1 | value on 2
fixed | 2 PDF pages | label on 2 | value on 2
```

Use a small summary that fits on a page. A browser may have to split an oversized block. Text extraction does not tell you whether the text is visually clipped or overlaps another element. Check those properties separately.

Local example created with Codex assistance. It uses no customer records or external PDF service.
