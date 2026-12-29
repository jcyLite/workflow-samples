// Local launch check. Reserved .test URLs are served by Playwright in memory.
const assert = require('node:assert/strict')
const {chromium} = require('playwright')
const html = `<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<style>main{max-width:44rem;margin:12vh auto;padding:1rem;font:18px system-ui}button,a{display:block;padding:1rem;color:#fff;background:#175147;border:0;border-radius:6px;text-align:center;font:inherit}</style>
<main><h1>Summer preview</h1><a href="/shop">Browse collection</a></main>
<script>
const target = new URL('/shop',location.href)
const source = new URLSearchParams(location.search)
for(const key of ['utm_source','utm_campaign']){
  if (source.has(key)) target.searchParams.set(key,source.get(key))
}
document.querySelector('a').href = target
</script>`
;(async()=>{
  const browser = await chromium.launch({channel:'chrome'})
  try{
    for (const width of [375,768,1280]){
      const p = await browser.newPage({viewport:{width,height:780}})
      let visits=0
      await p.route('**/*',route=>{
        const u=new URL(route.request().url())
        if(u.hostname!=='campaign.test') return route.abort()
        if(u.pathname==='/shop')visits++
        return route.fulfill({contentType:'text/html',body:u.pathname==='/shop'?'<h1>Shop</h1>':html})
      })
      for(const [query,expected] of [
        ['',{}],
        ['?utm_source=instagram&utm_campaign=blue%20%26%20gold&debug=1',{utm_source:'instagram',utm_campaign:'blue & gold'}],
        ['?utm_campaign=summer%2Bfall&note=sample',{utm_campaign:'summer+fall'}],
      ]){
        await p.goto('https://campaign.test/'+query)
        const cta=p.getByRole('link',{name:'Browse collection'})
        const box=await cta.boundingBox()
        assert(box.x>=0 && box.x+box.width<=width && box.height>=44 && box.y+box.height<=780)
        await cta.click()
        await p.waitForURL('https://campaign.test/shop**')
        const u=new URL(p.url())
        assert.equal(u.pathname,'/shop')
        assert.deepEqual([...u.searchParams],Object.entries(expected))
      }
      assert.equal(visits,3)
      console.log(width,'px | 3 CTA clicks | 3 expected destinations | 0 extra fields')
      await p.close()
    }
  }finally{await browser.close()}
})()
