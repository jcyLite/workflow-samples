const {chromium}=require('playwright'),assert=require('node:assert/strict')
const {pathToFileURL}=require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
  for(const width of [390,768,1280]){
   const p=await b.newPage({viewport:{width,height:900}})
   const requests=[]
   p.on('request',r=>{if(!r.url().startsWith('file:'))requests.push(r.url())})
   await p.goto(pathToFileURL(__dirname+'/index.html').href)
   const check=async(i)=>{
    const name=['Clay','Moss','Tide'][i],sku='CV-0'+(i+1)
    assert(await p.getByRole('radio',{name}).isChecked())
    assert.equal(await p.locator('output').innerText(),'Cove / '+name+' / '+sku)
    assert.equal(await p.locator('#code').innerText(),sku)
    assert.equal(await p.locator('svg').getAttribute('aria-label'),'Cove chair in '+name)
    assert.equal(await p.locator('svg > use').first().evaluate(el=>getComputedStyle(el).fill),
      ['rgb(181, 85, 57)','rgb(98, 110, 71)','rgb(52, 91, 112)'][i])
    assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
   }
   await check(0)
   await p.keyboard.press('Tab')
   for(const i of [1,2,0]){await p.keyboard.press('ArrowRight');await check(i)}
   await p.getByText('Moss',{exact:true}).click()
   await check(1)
   if(process.argv.includes('--capture'))await p.screenshot({path:__dirname+'/'+width+'.png',fullPage:true})
   assert.deepEqual(requests,[])
   console.log(width,'px | Clay > Moss > Tide > Clay by keyboard, Moss by label | color, code, text, image label and width passed | no external requests')
   await p.close()
  }
 }finally{await b.close()}
})()
