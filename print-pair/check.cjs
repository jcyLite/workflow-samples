const { chromium } = require('playwright')
const { execFileSync } = require('node:child_process')
const { mkdtempSync, rmSync } = require('node:fs')
const { tmpdir } = require('node:os')
const path = require('node:path')
const assert = require('node:assert/strict')

async function run() {
  const tmp = mkdtempSync(path.join(tmpdir(), 'print-pair-'))
  try {
    const browser = await chromium.launch({ channel: 'chrome' })
    const files = []
    try {
      const page = await browser.newPage()
      for (const avoid of [false, true]) {
        const file = path.join(tmp, avoid ? 'fixed.pdf' : 'split.pdf')
        await page.setContent(`<!doctype html><html lang="en"><style>
          @page { size: 6in 8in; margin: .5in }
          body { margin: 0; font: 12pt/1.4 sans-serif }
          header { height: 6.5in }
          section { break-inside: ${avoid ? 'avoid' : 'auto'} }
          section div { height: .35in }
        </style>
        <header>Example invoice 017</header>
        <section><div>AMOUNT DUE</div><div>USD 84.25</div></section></html>`)
        await page.pdf({ path: file, preferCSSPageSize: true })
        files.push(file)
      }
    } finally {
      await browser.close()
    }
    const pages = JSON.parse(execFileSync('swift', [path.join(__dirname, 'pages.swift'), ...files], {encoding: 'utf8'}))
    assert.equal(pages.length, 2)
    for (const [i, text] of pages.entries()) {
      assert.equal(text.length, 2)
      assert.ok(text[0].includes('Example invoice 017'))
      const pair = ['AMOUNT DUE', 'USD 84.25'].map(marker => {
        const hits = text.flatMap((s, n) => Array(s.split(marker).length - 1).fill(n + 1))
        assert.equal(hits.length, 1, marker)
        return hits[0]
      })
      assert.deepEqual(pair, i ? [2, 2] : [1, 2])
      console.log(i ? 'fixed' : 'split', '| 2 PDF pages | label on', pair[0], '| value on', pair[1])
    }
  } finally {
    rmSync(tmp, { recursive: true, force: true })
  }
}
run().catch(error => { console.error(error); process.exitCode = 1 })
