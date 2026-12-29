const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for(const width of [390,768,1280]) {
      const p = await browser.newPage({viewport:{width,height:850}})
      const requests = []
      p.on('request',r=>{if(!r.url().startsWith('file:')) requests.push(r.url())})
      await p.goto(pathToFileURL(path.join(__dirname,'index.html')).href)
      const fits = () => p.evaluate(()=>document.documentElement.scrollWidth <= innerWidth)
      assert(await fits())
      const a = await p.locator('article').boundingBox()
      const art = await p.locator('figure').boundingBox()
      assert(width < 701 ? a.y+a.height < art.y : a.x+a.width < art.x)
      if(process.argv.includes('--capture')) await p.screenshot({path:path.join(__dirname,width+'.png'),fullPage:true})
      await p.keyboard.press('Tab')
      for (const key of ['Escape','Enter']) {
        assert(await p.locator('#open:focus').count())
        await p.keyboard.press('Enter')
        assert(await p.getByRole('dialog').isVisible())
        assert(await fits())
        assert(await p.locator('dialog button:focus').count())
        await p.keyboard.press(key)
        assert(await p.locator('dialog').isHidden())
        assert(await p.locator('#open:focus').count())
      }
      assert.deepEqual(requests,[])
      console.log(width,'px | no overlap or horizontal scroll | Escape and Close restored focus | no external requests')
      await p.close()
    }
  } finally {await browser.close()}
})()
