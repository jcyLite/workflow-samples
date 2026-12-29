const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { execFileSync } = require('node:child_process')
const { readFileSync } = require('node:fs')
const path = require('node:path')
const input = readFileSync(path.join(__dirname,'orders.csv'),'utf8')
function parse(text) {
  return JSON.parse(execFileSync('python3',['-c',
    'import sys,json,io,csv; print(json.dumps(list(csv.reader(io.StringIO(sys.stdin.buffer.read().decode("utf-8-sig"),newline=""),strict=True))))'
  ],{input:text,encoding:'utf8'}))
}
;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    const p = await browser.newPage()
    await p.addScriptTag({path:path.join(__dirname,'split.js')})
    const split = (text,limit) => p.evaluate(([t,n])=>splitCSV(t,n),[text,limit])
    for (const [label,source] of [
      ['LF',input],
      ['BOM+CRLF','\ufeff'+input.replaceAll('\n','\r\n')],
      ['no final newline',input.trimEnd()]
    ]) {
      const [header,...expected] = parse(source)
      for (const n of [1,2,5]) {
        const parts = await split(source,n)
        assert.equal(parts.length,Math.ceil(expected.length/n))
        const actual = []
        const counts = []
        for(const part of parts) {
          assert.equal(part.startsWith('\ufeff'),source.startsWith('\ufeff'))
          const [first,...rest] = parse(part)
          assert.deepEqual(first,header)
          assert(rest.length > 0 && rest.length <= n)
          actual.push(...rest)
          counts.push(rest.length)
        }
        assert.deepEqual(actual,expected)
        console.log(label,'limit',n,'parts',counts.join('+'),'PASS')
      }
    }
    assert.deepEqual(await split('id,city\n',2),[])
    await assert.rejects(split('id,note\n1,"open',1),/Unclosed quote/)
    await assert.rejects(split(input,0),/Invalid row limit/)
    console.log('Header only, unclosed quote and zero limit PASS')
  } finally {await browser.close()}
})()
