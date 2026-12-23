// Kaappaa luonnokset sivuston tyyleillä ja KaTeXilla: node render.js (360 ja 1280 px) sekä kontaktiarkki kurssia kohti.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const here = __dirname, tpl = path.resolve(here, '../../../templates');
const NAMES = { FY4: ['noste', 'ohitus', 'heitto', 'rinne', 'pulkat'], FY5: ['tikkaat', 'huojunta', 'matkaero', 'tsunami-ranta', 'pulssit'] };
const page = body => `<!doctype html><html lang="fi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="file://${tpl}/vendor/katex/katex.min.css"><link rel="stylesheet" href="file://${tpl}/site.css">
<style>article{max-width:38rem;margin:auto}main{padding:0 16px}</style><main class="lesson reading"><article>${body}</article></main><script src="file://${tpl}/vendor/katex/katex.min.js"></script><script src="file://${tpl}/vendor/katex/contrib/auto-render.min.js"></script>
<script>renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:true})</script></html>`;
// päällekkäiset tai kuvan ulkopuolelle jäävät nimiöt
const check = () => [...document.querySelectorAll('article svg[viewBox]')].filter(s => s.getAttribute('aria-label')).map(svg => {
  const box = svg.getBoundingClientRect(), k = box.width / svg.viewBox.baseVal.width;
  const L = [...svg.querySelectorAll('.fig-tex')].map(d => { const e = d.querySelector('.katex'); const r = e.getBoundingClientRect(); return { t: e.querySelector('annotation').textContent, r }; });
  const out = [];
  L.forEach((a, i) => { if (a.r.left < box.left - 1 || a.r.right > box.right + 1 || a.r.top < box.top - 1 || a.r.bottom > box.bottom + 1) out.push('ulkona: ' + a.t);
    L.slice(i + 1).forEach(b => { const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (w > 1 && h > 3) out.push('päällekkäin: ' + a.t + ' / ' + b.t); }); });
  const fs_ = Math.min(...[...svg.querySelectorAll('.fig-tex .katex')].map(e => parseFloat(getComputedStyle(e).fontSize) * k));
  return { px: fs_.toFixed(1), width: Math.round(box.width), out };
});
(async () => {
  const b = await chromium.launch(); const tmp = process.argv[2];
  for (const [c, names] of Object.entries(NAMES)) {
    const svgs = names.map(nm => fs.readFileSync(path.join(here, c, nm + '.svg'), 'utf8'));
    for (const [i, nm] of names.entries()) for (const w of [360, 1280]) {
      const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
      const f = path.join(tmp, 'p.html'); fs.writeFileSync(f, page(svgs[i])); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
      console.log(c, nm, w, JSON.stringify((await p.evaluate(check))[0]));
      await p.locator('article svg[viewBox][aria-label]').first().screenshot({ path: path.join(here, c, `${nm}-${w}.png`) }); await p.close();
    }
    // kontaktiarkki: numero, nimi, puhelin- ja läppärikaappaus vierekkäin
    const data = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
    const rows = names.map((nm, i) => `<h2>${c}-${i + 1} ${nm}</h2><div class="r"><figure><img width="330" src="${data(path.join(here, c, nm + '-360.png'))}"><figcaption>360 px</figcaption></figure><figure><img width="600" src="${data(path.join(here, c, nm + '-1280.png'))}"><figcaption>1280 px</figcaption></figure></div>`).join('');
    const p = await b.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 1.5 });
    await p.setContent(`<body style="font:16px sans-serif;margin:20px;background:#fff"><h1>${c}: teoriakuvien luonnokset (ei sivuilla)</h1><style>.r{display:flex;gap:20px;align-items:flex-start}figure{margin:0}img{border:1px solid #ccc}figcaption{color:#666}h2{margin:28px 0 8px}</style>${rows}`);
    await p.screenshot({ path: path.join(here, c, `kontaktiarkki-${c}.png`), fullPage: true }); await p.close();
  }
  await b.close();
})();
