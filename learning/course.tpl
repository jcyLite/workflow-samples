<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Count what matters</title>
<style>
*{box-sizing:border-box}body{font:17px/1.5 system-ui;margin:0;color:#123337;background:#f7f6ef}main{margin:3vh auto;max-width:700px;padding:16px}section{background:white;padding:clamp(16px,4vw,32px);border:1px solid #d7e6df}small{font:bold 13px monospace;color:#0d6157;letter-spacing:1.2px}h1{margin:10px 0 0;font-size:clamp(27px,5vw,40px);line-height:1.15;letter-spacing:-1.3px}p{margin:8px 0 18px}table{border-collapse:collapse;width:100%;font-size:clamp(14px,3.8vw,17px)}td,th{padding:10px 6px;text-align:right;border-bottom:1px solid #dededc}th{color:white;background:#123337}td:first-child,th:first-child{text-align:left;padding-left:12px}tr:last-child{background:#ccf2dc;font-weight:bold}h2{font-size:19px;margin:26px 0 12px}button{display:block;width:100%;font:inherit;text-align:left;color:#123337;padding:11px 14px;margin:9px 0;border:1px solid #6c8682;border-radius:6px;background:white;cursor:pointer}button:hover,button:focus-visible{background:#deeee7}button:disabled{cursor:default;opacity:.64}#note{font-size:14px;color:#526964}#result{font-weight:600;color:#0d6157}#finish{background:#123337;color:white;text-align:center}
</style><main><section><small>@s0@</small><h1>@s1@</h1><p>@s2@</p><table>@table</table>
<h2>Which action should you take?</h2><button id="accept">Accept the shipment of 20 mugs.</button>
<button id="verify">Flag both lines and request a recount.</button><div role="status" id="result"></div>
<button hidden style="display:none" id="finish">Finish lesson</button></section><p id="note"></p></main>
<script>
const el=id=>document.getElementById(id)
function findAPI(w){
 for(let i=0;i<10&&w;i++){
  try{if(w.API)return w.API;if(w===w.parent)break;w=w.parent}catch{return null}
 }
 return null
}
const api=findAPI(window)||findAPI(window.opener)
let ready=false,done=false,finished=false
function ok(x){if(String(x)!=='true')throw Error('LMS failed')}
function set(key,value){ok(api.LMSSetValue('cmi.core.'+key,value))}
function problem(){ready=false;el('note').textContent='Unable to save progress. Please contact the course administrator.'}
function reveal(){
 done=true
 el('accept').disabled=el('verify').disabled=true
 el('result').textContent='Correct. Two blue mugs are missing and two red mugs are extra. @action'
 el('finish').hidden=false;el('finish').style.display='block'
}
if(api)try{
 ok(api.LMSInitialize(''));ready=true
 const status=api.LMSGetValue('cmi.core.lesson_status')
 if(['completed','passed'].includes(status))reveal()
 else if(['not attempted',''].includes(status)){set('lesson_status','incomplete');ok(api.LMSCommit(''))}
 el('note').textContent='Learning platform connected'
}catch{problem()}
else el('note').textContent='Preview mode · Progress stays in this tab.'
el('accept').onclick=()=>{el('result').textContent='Look again. The total matches, but compare the blue mugs line with the order.'}
el('verify').onclick=()=>{
 reveal()
 if(ready)try{set('lesson_status','completed');ok(api.LMSCommit(''))}catch{problem()}
}
function finish(){
 if(finished)return
 finished=true
 if(ready)try{ok(api.LMSFinish(''));if(done)el('note').textContent='Lesson completed. You can close this window.'}catch{problem()}
 else if(!api&&done)el('note').textContent='Preview completed.'
 el('finish').disabled=true
}
el('finish').onclick=finish
window.addEventListener('pagehide',finish)
</script></html>
