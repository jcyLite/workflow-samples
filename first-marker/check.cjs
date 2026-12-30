const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const source = require('node:fs').readFileSync(__dirname+'/index.html','utf8')
const center = async l => {
  const {x,y,width,height} = await l.boundingBox()
  return [x+width/2, y+height/2]
}
async function run(b,width,next,broken) {
  const page = await b.newPage({viewport:{width,height:800}})
  try {
    await page.setContent(broken ? source.replace('drawing.getBoundingClientRect()', "document.querySelector('#frame').getBoundingClientRect()") : source)
    const pin=page.locator('#pin'), target=page.locator('#place')
    const f=await page.locator('#frame').boundingBox()
    await page.mouse.click(f.x+3,f.y+3)
    assert(await pin.isHidden())
    await target.click()
    const check=async()=>{
      const [x,y]=await center(target), [px,py]=await center(pin)
      assert(Math.hypot(px-x,py-y)<3,'first mark drifted')
    }
    await check()
    await page.locator('#drawing').click({position:{x:12,y:12}})
    await check()
    await page.setViewportSize({width:next,height:800})
    await check()
  } finally { await page.close() }
}
;(async()=>{
  const browser=await chromium.launch({channel:'chrome'})
  try {
    for(const [width,next] of [[390,1280],[1280,390],[768,390]]) {
      await assert.rejects(run(browser,width,next,true), /first mark drifted/)
      await run(browser,width,next,false)
      console.log(width,'to',next,'| frame error caught | margin ignored | first click retained after second click and resize')
    }
  } finally { await browser.close() }
})().catch(e=>{console.error(e);process.exitCode=1})
