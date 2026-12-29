const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path')
const {pathToFileURL}=require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 const p=await b.newPage({viewport:{width:1152,height:648}})
 await p.goto(pathToFileURL(path.join(__dirname,'index.html')).href)
 for (const [step,queued,stopped] of [[0,0,0],[1,0,1],[2,0,2],[3,1,2],[4,1,2],[5,1,3]]){
  if(step)await p.click('#run')
  await p.mouse.move(10,10)
  const actual=await p.innerText('#counts')
  assert.equal(actual,queued+' QUEUED / '+stopped+' STOPPED / 0 SENT')
  if(step>=3)assert.deepEqual(await p.evaluate(()=>Array.from(outbox)),['2-reminder-1'])
  assert(await p.evaluate(()=>document.documentElement.scrollHeight<=innerHeight))
  console.log(step,actual)
  await p.screenshot({path:'step'+step+'.png'})
 }
 await p.click('#reset')
 assert(await p.evaluate(()=>index===0&&outbox.size===0))
 }finally{await b.close()}
})()
