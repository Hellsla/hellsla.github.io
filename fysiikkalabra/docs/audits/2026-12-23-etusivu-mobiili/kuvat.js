const { chromium } = require('playwright');
const fs = require('fs');
const [,, outdir, cssfile, tag, jsfile] = process.argv;
const css = cssfile && cssfile !== '-' ? fs.readFileSync(cssfile, 'utf8') : '';
const seed = () => {
  localStorage.setItem('ruukkilabra:fy1-1', JSON.stringify({done:['a','b','c','d','e','f','g'],of:7}));
  localStorage.setItem('ruukkilabra:fy1-2', JSON.stringify({done:['a','b','c'],of:7}));
  localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify({file:'fy1-2.html',pre:'',num:'FY1 · Luku 2',title:'Suureet, yksiköt ja SI-järjestelmä',n:4,of:7,stage:'selita',label:'Teoria'}));
};
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[360, 740], [1280, 800]]) {
    for (const st of ['uusi', 'jatka']) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      const p = await ctx.newPage();
      if (st === 'jatka') await p.addInitScript(seed);
      await p.goto('http://localhost:8765/index.html'); await p.waitForTimeout(500);
      if (css) await p.addStyleTag({ content: css }); if (jsfile) await p.evaluate(fs.readFileSync(jsfile, 'utf8'));
      await p.waitForTimeout(200);
      const m = await p.evaluate(() => { const r = (s) => { const e = document.querySelector(s); if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.top + scrollY), Math.round(b.height)]; };
        return { header: r('header.top'), intro: r('.home-intro'), haku: r('.haku'), shortcuts: r('.shortcuts'), start: r('.tile-start'), firstTile: r('.tiles>li'), overflow: document.documentElement.scrollWidth - innerWidth,
          small: [...document.querySelectorAll('main a,main button,main input,header a,header summary')].filter(e => { const b = e.getBoundingClientRect(); return b.width && b.height < 40; }).map(e => e.className + ':' + Math.round(e.getBoundingClientRect().height)) }; });
      console.log(tag, w, st, JSON.stringify(m));
      await p.screenshot({ path: `${outdir}/${tag}-${w}-${st}.png` });
      if (w === 360 && st === 'jatka') {
        await p.click('.nav-menu summary'); await p.waitForTimeout(150); await p.screenshot({ path: `${outdir}/${tag}-360-valikko.png` });
        await p.click('.nav-menu summary'); await p.click('.lang-menu summary'); await p.waitForTimeout(150); await p.screenshot({ path: `${outdir}/${tag}-360-kieli.png` });
      }
      await ctx.close();
    }
  }
  await b.close();
})();
