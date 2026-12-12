const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out=process.argv[2];
const jobs=[];
for(const w of [360,390,768,1440]) for(const st of ['new','ev','plan']) for(const tab of ['harjoittele','osaaminen','lukusuunnitelma']) jobs.push([w,st,tab,'light']);
for(const st of ['ev','plan']) for(const tab of ['harjoittele','lukusuunnitelma']) jobs.push([390,st,tab,'dark']);
for(const [w,st,tab,th] of jobs){const ctx=await b.newContext({viewport:{width:w,height:800},colorScheme:th});const pg=await ctx.newPage();
 await pg.goto('file://'+process.cwd()+'/mockup.html#'+tab);await pg.evaluate(([st,th])=>{document.documentElement.dataset.theme=th;document.querySelector('[data-s='+st+']').click()},[st,th]);
 await pg.evaluate(()=>document.querySelector('.demo').remove());
 if(tab==='osaaminen') await pg.evaluate(()=>{});
 const ov=await pg.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 await pg.screenshot({path:`${out}/${tab}-${st}-${w}${th==='dark'?'-tumma':''}.png`,fullPage:true});
 if(ov>0)console.log('OVERFLOW',w,st,tab,ov);await ctx.close();}
// open details, settings, course
for(const w of [390,1440]){const ctx=await b.newContext({viewport:{width:w,height:800}});const pg=await ctx.newPage();
 await pg.goto('file://'+process.cwd()+'/mockup.html#osaaminen');await pg.evaluate(()=>{document.querySelector('.demo').remove();document.querySelector('details').open=true});
 await pg.screenshot({path:`${out}/osaaminen-kartta-auki-${w}.png`,fullPage:true});
 await pg.evaluate(()=>document.querySelector('#open-set').click());await pg.waitForTimeout(200);await pg.screenshot({path:`${out}/asetukset-${w}.png`});
 await ctx.close();}
for(const w of [390,1440]){const ctx=await b.newContext({viewport:{width:w,height:800}});const pg=await ctx.newPage();
 await pg.goto('file://'+process.cwd()+'/mockup.html');await pg.evaluate(()=>{document.querySelector('[data-page=course]').click();document.querySelector('.demo').remove()});
 await pg.screenshot({path:`${out}/kurssisivu-${w}.png`,fullPage:true});await ctx.close();}
await b.close();})();
