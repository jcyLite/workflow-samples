const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path')
const {pathToFileURL}=require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome'})
 try{
 for (const [state,width] of [['not attempted',390],['completed',1024],['broken',390],['preview',920]]){
  const p=await b.newPage({viewport:{width,height:850}})
  await p.addInitScript(state=>{
    window.log=[]
    if(state!=='preview')window.API={
     LMSInitialize(){log.push('start');return 'true'},
     LMSGetValue(){return state==='broken'?'not attempted':state},
     LMSSetValue(k,v){log.push([k,v]);return 'true'},
     LMSCommit(){log.push('commit');return state==='broken'?'false':'true'},
     LMSFinish(){log.push('finish');return 'true'}
    }
  },state)
  await p.goto(pathToFileURL(path.join(__dirname,'course/index.html')).href)
  assert(await p.evaluate(()=>document.body.scrollWidth<=innerWidth))
  if(state==='preview')await p.screenshot({path:path.join(__dirname,'preview.png'),fullPage:true})
  if(state!=='completed'){
    await p.click('#accept')
    assert.match(await p.innerText('#result'),/Look again/)
    assert(!(await p.evaluate(()=>JSON.stringify(log))).includes('completed'))
    await p.click('#verify')
  }
  await p.click('#finish')
  await p.evaluate(()=>window.dispatchEvent(new Event('pagehide')))
  const log=await p.evaluate(()=>window.log)
  if(state==='not attempted')assert.deepEqual(log,['start',['cmi.core.lesson_status','incomplete'],'commit',['cmi.core.lesson_status','completed'],'commit','finish'])
  if(state==='completed')assert.deepEqual(log,['start','finish'])
  if(state==='broken')assert.match(await p.innerText('#note'),/Unable to save/)
  if(state==='preview')assert.deepEqual(log,[])
  console.log(state,width,'OK')
  await p.close()
 }
 }finally{await b.close()}
})()
