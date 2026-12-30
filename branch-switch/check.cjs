const { chromium } = require('playwright')
const assert = require('node:assert/strict')
const source = require('node:fs').readFileSync(__dirname+'/index.html','utf8')
async function test(browser,width,broken){
  const page = await browser.newPage({viewport:{width,height:810}})
  try{
    await page.setContent(broken ? source.replace('address.disabled = pickup','address.disabled = false') : source)
    const address=page.getByLabel('Address'), method=page.getByLabel('Fulfilment')
    const submit=async()=>{
      await page.getByRole('button').click()
      return JSON.parse(await page.locator('output').textContent())
    }
    await address.fill('Example 7')
    await method.selectOption('Pickup')
    assert(await address.isHidden())
    const pickup=await submit()
    assert(!('address' in pickup),'hidden address included')
    assert.deepEqual(pickup,{order:'0081',method:'Pickup'})
    await method.selectOption('Delivery')
    assert.equal(await address.inputValue(),'Example 7')
    assert.deepEqual(await submit(),{order:'0081',method:'Delivery',address:'Example 7'})
    await address.clear()
    assert.equal(await page.locator('form').evaluate(f=>f.checkValidity()),false)
    await method.selectOption('Pickup')
    assert.deepEqual(await submit(),pickup)
  }finally{await page.close()}
}
;(async()=>{
  const browser=await chromium.launch({channel:'chrome'})
  try{
    for(const width of [390,768,1280]){
      await assert.rejects(test(browser,width,true),/hidden address included/)
      await test(browser,width,false)
      console.log(width,'px | stale address detected | pickup omitted address | delivery restored draft | required rule passed')
    }
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
