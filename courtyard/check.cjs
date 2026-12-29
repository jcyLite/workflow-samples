const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try {
  for(const width of [390,768,1280]){
   const p=await b.newPage({viewport:{width,height:800}})
   const external=[]
   p.on('request',r=>{if(!r.url().startsWith('file:'))external.push(r.url())})
   await p.goto(pathToFileURL(path.join(__dirname,'index.html')).href)
   if(process.argv.includes('--capture'))await p.screenshot({path:path.join(__dirname,width+'.png'),fullPage:true})
   await p.fill('#count','80')
   await p.getByRole('button',{name:'One more guest'}).click()
   assert.match(await p.innerText('output'),/1 over capacity.*Remove/)
   await p.locator('#floor').focus()
   await p.keyboard.press('Space')
   assert.match(await p.innerText('output'),/81 guests fit.*15 seats/)
   for(const dancing of [true,false]){
    await p.locator('#floor').setChecked(dancing)
    const cap=dancing?80:96
    for(const n of [1,8,9,80,81,96,97]){
     await p.fill('#count',String(n))
     assert.equal(await p.locator('.taken').count(),Math.min(n,cap))
     assert.equal(await p.locator('.free').count(),Math.max(0,cap-n))
     assert.equal(await p.locator('#dance').isVisible(),dancing)
     const text=await p.innerText('output')
     assert(text.includes(n>cap?(n-cap)+' over capacity':n+(n===1?' guest fits at ':' guests fit at ')+Math.ceil(n/8)))
     assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
    }
   }
   for(const v of ['','0','2.5','1000']){
    await p.fill('#count',v)
    assert.match(await p.innerText('output'),/whole number/)
    assert.equal(await p.locator('.taken').count(),0)
   }
   assert.deepEqual(external,[])
   console.log(width,'px | 14 seating checks, 4 invalid inputs, 81-guest keyboard recovery, no external requests')
   await p.close()
  }
 } finally {await b.close()}
})()
