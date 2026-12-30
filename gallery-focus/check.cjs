const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const { pathToFileURL } = require('node:url')

async function test(browser, width, broken) {
  const page = await browser.newPage({ viewport: {width, height: 820} })
  try {
    await page.goto(pathToFileURL(__dirname + '/index.html').href)
    if (broken) {
      await page.evaluate(() => {
        document.querySelector('dialog').addEventListener('close', () => {
          document.querySelector('main button').focus()
        })
      })
    }
    const press = key => page.keyboard.press(key)
    const buttons = page.locator('main button')
    for (const [index, name] of ['Dawn','Dusk'].entries()) {
      await press('Tab')
      const trigger = buttons.nth(index)
      assert.equal(await trigger.evaluate(el => el === document.activeElement), true)
      for (const key of ['Escape','Enter']) {
        await press('Enter')
        const modal = page.getByRole('dialog', {name})
        await modal.waitFor({state:'visible', timeout:2000})
        assert(await modal.getByRole('button', {name:'Close'}).evaluate(el => el === document.activeElement))
        await page.evaluate(() => {
          window.returnedTo = null
          document.querySelector('dialog').addEventListener('close', () => {
            window.returnedTo = document.activeElement.textContent
          }, {once:true})
        })
        await press(key)
        await page.waitForFunction(() => window.returnedTo !== null, null, {timeout:2000})
        const focus = await page.evaluate(() => window.returnedTo)
        await modal.waitFor({state:'hidden', timeout:2000})
        assert.equal(focus, name, 'Focus must return to ' + name)
      }
    }
  } finally { await page.close() }
}

;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for (const width of [390,768,1280]) {
      await assert.rejects(test(browser,width,true), /Focus must return to Dusk/)
      await test(browser,width,false)
      console.log(width, 'px | wrong thumbnail caught | 2 prints x 2 close paths passed')
    }
  } finally { await browser.close() }
})().catch(error => {console.error(error);process.exitCode=1})
