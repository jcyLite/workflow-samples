# Five records, six physical lines of data

[Input](orders.csv) · [Splitter](split.js) · [Test](check.cjs) · [Results](run.txt)

The delivery instruction for order **0002** has a line break inside a quoted cell. With a two-record limit it belongs entirely in part one. A line-based split would put the rest of the instruction at the start of part two.

| Part | Expected IDs | Watch for |
|---|---|---|
| 1 | 0001, 0002 | Quoted comma and embedded newline |
| 2 | 0003, 0004 | Escaped quotes, non-ASCII text and zero quantity |
| 3 | 0005 | Empty middle field and final partial batch |

Run `node check.cjs` with Playwright, Chrome and Python 3. The browser executes the local JavaScript. Python parses the source and every output using its standard CSV reader. The check compares each header, batch size, row order and every cell. It also checks that the byte order mark, when present, starts each part.

Try one, two and five records per part, each with LF, BOM plus CRLF and a missing final newline. The three additional cases cover header-only input, an unclosed quote and a zero limit.

This independent exercise uses synthetic records and no external service. It tests small comma-delimited examples in memory. It does not validate a production website, stress-test large files or implement full CSV validation.
