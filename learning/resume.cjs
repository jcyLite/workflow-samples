// Replay a failed completion save across separate launches of the local course.
const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const path = require('node:path')
const { pathToFileURL } = require('node:url')

;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for (const width of [390, 1152]) {
      let saved = 'not attempted'
      for (const launch of [1,2,3]) {
        const page = await browser.newPage({viewport:{width,height:840}})
        await page.addInitScript(({saved,launch}) => {
          window.stored = saved
          window.writes = []
          let pending = saved
          window.API = {
            LMSInitialize: () => 'true',
            LMSGetValue: () => window.stored,
            LMSSetValue(key,val) {
              window.writes.push([key,val])
              pending = val
              return 'true'
            },
            LMSCommit() {
              if (launch === 1 && pending === 'completed') return 'false'
              window.stored = pending
              return 'true'
            },
            LMSFinish: () => 'true'
          }
        }, {saved,launch})
        await page.goto(pathToFileURL(path.join(__dirname,'course/index.html')).href)
        const verify = page.locator('#verify')
        if (launch < 3) {
          assert(await verify.isEnabled())
          await verify.focus()
          await page.keyboard.press('Enter')
        } else {
          assert(await verify.isDisabled())
          assert.deepEqual(await page.evaluate(() => window.writes), [])
        }
        await page.locator('#finish').click()
        const note = await page.innerText('#note')
        saved = await page.evaluate(() => window.stored)
        assert.equal(saved, launch === 1 ? 'incomplete' : 'completed')
        if (launch === 1) assert.match(note, /Unable to save/)
        else assert.match(note, /Lesson completed/)
        console.log(width, 'launch', launch, 'stored', saved, '|', note)
        await page.close()
      }
    }
  } finally { await browser.close() }
})()
