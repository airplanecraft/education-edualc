const fs=require('fs'), path=require('path'),{chromium}=require(process.cwd()+'/books/tools/node_modules/@playwright/test');
(async()=>{
let browser=await chromium.launch({channel:'chrome',headless:true}),page=await browser.newPage({viewport:{width:320,height:740}})
try {
let dir=path.resolve(process.env.MEDIA_DIR || __dirname+'/mobile','OEBPS/text')
let totals=[0,0,0,0]
for(let f of fs.readdirSync(dir).filter(f=>f.endsWith('xhtml')).sort()){
await page.goto('file://'+dir+'/'+f)
await page.evaluate(()=>document.fonts.ready)
let v=await page.evaluate(()=>[document.querySelectorAll("figure svg").length,Array.from(document.querySelectorAll("figure svg")).filter(x=>!x.getBoundingClientRect().height).length,document.querySelectorAll('pre').length,Math.max(0,document.documentElement.scrollWidth-320)])
console.log(f,v.join(' ')); totals=totals.map((x,i)=>x+v[i])
if(f.startsWith('ch-11')){await page.locator("figure svg").first().scrollIntoViewIfNeeded();await page.screenshot({path:process.env.MEDIA_DIR+'/phone.png'})}
}
console.log('images broken pre overflow_px',totals)
}finally{await browser.close()}
})()
