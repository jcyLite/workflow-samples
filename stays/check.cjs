const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')
const path = require('node:path')
;(async () => {
  const browser = await chromium.launch({ channel: 'chrome' })
  try {
    for (const width of [390, 768, 1152]) {
      const p = await browser.newPage({ viewport: { width, height: 850 } })
      const requests = []
      p.on('request', req => { if (!req.url().startsWith('file:')) requests.push(req.url()) })
      await p.goto(pathToFileURL(path.join(__dirname, 'index.html')).href)
      if (width !== 768) await p.screenshot({ path: path.join(__dirname, width + '.png'), fullPage: true })
      for (const [n, room, flat] of [['1','₹3,200','₹3,400'],['2','₹6,400','₹6,200'],['3','₹9,600','₹9,000'],['7','₹22,400','₹20,200']]) {
        await p.selectOption('select', n)
        assert.deepEqual(await p.locator('b').allTextContents(), [room, flat])
        assert((await p.innerText('output')).includes(flat))
        for (const [i, name, amount] of [[0,'Courtyard room',room],[1,'Harbour flat',flat]]) {
          await p.locator('button').nth(i).click()
          const message = await p.innerText('output')
          assert(message.includes(name) && message.includes(amount) && message.includes(n + ' night'))
          assert(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
        }
      }
      assert.deepEqual(requests, [])
      console.log(width, 'px | 4 durations | 8 enquiry checks | 0 web requests')
      await p.close()
    }
  } finally { await browser.close() }
})()
