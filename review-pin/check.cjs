const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')

async function checkPin(page) {
  const pin = page.locator('#pin')
  assert.equal(await pin.count(), 1)
  assert.equal(await pin.evaluate(el => el.closest('article').querySelector('h2').textContent), 'Evening')
  const fits = await pin.evaluate(el => {
    const p = el.getBoundingClientRect()
    const b = el.parentElement.getBoundingClientRect()
    return Math.abs(p.right - b.right - 10) < 1 && Math.abs(p.top - b.top + 10) < 1 &&
      p.left >= 0 && p.right <= innerWidth && p.top >= 0 && p.bottom <= innerHeight
  })
  assert(fits, 'Pin should remain visible on the intended button')
}

;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    const page = await browser.newPage()
    await page.goto(pathToFileURL(__dirname + '/index.html').href)
    for (const width of [1280,390,768]) {
      await page.setViewportSize({width, height:900})
      await checkPin(page)
      const byPosition = page.locator('article').nth(1).locator('h2')
      assert.equal(await byPosition.textContent(), 'Evening')
      await page.click('#swap')
      assert.equal(await byPosition.textContent(), 'Morning')
      await checkPin(page)
      await page.click('#copy')
      assert.equal(await page.locator('#pin').count(),0)
      assert.match(await page.locator('output').textContent(), /duplicate target/)
      await page.click('#drop')
      assert.equal(await page.locator('#pin').count(),0)
      assert.match(await page.locator('output').textContent(), /target missing/)
      await page.click('#reset')
      await checkPin(page)
      console.log(width, 'px | positional match drifted | evening retained | duplicate and missing held | reset passed')
    }
  } finally {await browser.close()}
})().catch(e => {console.error(e); process.exitCode = 1})
