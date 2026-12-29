const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const html = require('node:fs').readFileSync(__dirname + '/contact.html', 'utf8')

async function run(browser, width, broken) {
  const p = await browser.newPage({viewport:{width,height:800}})
  try {
    const requests = []
    const question = 'Can I collect parcel 0081?'
    const page = broken ? html.replace('!res.ok || !data.ticket', 'false') : html
    await p.route('**/*', async route => {
      const req = route.request()
      if (req.url() === 'https://shop.test/') return route.fulfill({contentType:'text/html',body:page})
      if (req.url() !== 'https://shop.test/ticket' || req.method() !== 'POST') return route.abort()
      requests.push(req.postData())
      if (requests.length === 1) return route.fulfill({status:503,json:{error:'Offline'}})
      if (requests.length === 2) return route.fulfill({status:200,json:{}})
      return route.fulfill({status:201,json:{ticket:'T-0081'}})
    })
    await p.goto('https://shop.test/')
    const field = p.getByRole('textbox',{name:'Question'})
    const button = p.getByRole('button',{name:'Send question'})
    await field.fill(question)
    for (let n = 1; n <= 3; n++) {
      await button.click()
      await p.waitForFunction(() => !document.querySelector('button').disabled)
      assert.deepEqual(requests,Array(n).fill(question))
      const status = await p.getByRole('status').textContent()
      const error = await p.getByRole('alert').textContent()
      if (n < 3) {
        if (status || await field.inputValue() !== question) throw new Error('False success or erased draft')
        assert.match(error,/No confirmation/)
      } else {
        assert.equal(status,'Received: T-0081')
        assert.equal(error,'')
        assert.equal(await field.inputValue(),'')
      }
    }
  } finally { await p.close() }
}

;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for (const width of [390,1280]) {
      await assert.rejects(run(browser,width,true),/False success or erased draft/)
      await run(browser,width,false)
      console.log(width,'px | injected defect caught | 503 kept | 200 without receipt kept | 201 confirmed')
    }
  } finally { await browser.close() }
})().catch(err=>{console.error(err);process.exitCode=1})
