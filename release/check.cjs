const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const {pathToFileURL} = require('node:url')
const {execFileSync} = require('node:child_process')
const path = require('node:path')
;(async () => {
  const browser = await chromium.launch({channel:'chrome'})
  try {
    for(const width of [390, 1280]){
      const p = await browser.newPage({viewport:{width,height:800}})
      for(const fixture of ['broken','fixed']){
        const url = pathToFileURL(path.join(__dirname,'index.html'))
        url.searchParams.set('fixture',fixture)
        await p.goto(url.href)
        for(const [status, ids] of [['Open','01,03'], ['Closed','02'], ['Paused',''], ['All','01,02,03']]){
          await p.getByRole('combobox').selectOption({label:status})
          const table = await p.locator('tbody tr').evaluateAll(rows=>rows.map(r=>Array.from(r.cells,c=>c.textContent)))
          assert.equal(table.map(r=>r[0]).join(','),ids)
          const button = p.getByRole('button')
          assert.equal(await button.isDisabled(),!ids)
          assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
          if (!ids){
            console.log(width,fixture,status,'export disabled')
            continue
          }
          const [file] = await Promise.all([p.waitForEvent('download'),button.click()])
          const csv = JSON.parse(execFileSync('python3',['-c',
            'import csv,sys,json;print(json.dumps(list(csv.reader(open(sys.argv[1],encoding="utf8",newline="")))))',
            await file.path()],{encoding:'utf8'}))
          assert.deepEqual(csv.shift(),['ID','Topic','Status'])
          const detected = fixture === 'broken' && status !== 'All'
          if(detected){
            assert.notDeepEqual(csv,table)
            assert.equal(csv.map(r=>r[0]).join(','),'01,02,03')
          } else assert.deepEqual(csv,table)
          console.log(width,fixture,status,'visible',ids,'exported',csv.map(r=>r[0]).join(','),detected?'BUG DETECTED':'PASS')
        }
      }
      await p.close()
    }
  } finally {await browser.close()}
})()
