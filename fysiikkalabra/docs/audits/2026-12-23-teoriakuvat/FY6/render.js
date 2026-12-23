// Luonnosten kaappaukset sivuston tyyleillä ja KaTeXilla. node FY6/render.js [FY6 FY7 FY8] (ajetaan missä tahansa).
// Kirjoittaa <kurssi>/<nimi>-360.png ja -1280.png, tarkistaa nimiöiden päällekkäisyydet ja tekee kontaktiarkki-<kurssi>.png:n.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), os = require('os');
const root = path.resolve(__dirname, '..'), tpl = path.resolve(__dirname, '../../../../templates');
const courses = process.argv.slice(2).length ? process.argv.slice(2) : ['FY6', 'FY7', 'FY8'];
const page = body => `<!doctype html><html lang="fi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="file://${tpl}/vendor/katex/katex.min.css"><link rel="stylesheet" href="file://${tpl}/site.css">
<style>article{max-width:38rem;margin:auto}main{padding:0 16px}</style><main class="lesson reading"><article>${body}</article></main><script src="file://${tpl}/vendor/katex/katex.min.js"></script><script src="file://${tpl}/vendor/katex/contrib/auto-render.min.js"></script>
<script>renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:true})</script></html>`;
// nimiöt: päällekkäin, kuvan ulkopuolella; pienin kirjasinkoko ruudulla
const check = () => [...document.querySelectorAll('article svg[viewBox]')].filter(s => s.getAttribute('aria-label')).map(svg => {
  const box = svg.getBoundingClientRect(), k = box.width / svg.viewBox.baseVal.width;
  const L = [...svg.querySelectorAll('.fig-tex')].map(d => { const e = d.querySelector('.katex'); const r = e.getBoundingClientRect(); return { t: e.querySelector('annotation').textContent, r }; });
  const out = [];
  L.forEach((a, i) => { if (a.r.left < box.left - 1 || a.r.right > box.right + 1 || a.r.top < box.top - 1 || a.r.bottom > box.bottom + 1) out.push('ulkona: ' + a.t);
    L.slice(i + 1).forEach(b => { const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (w > 1 && h > 3) out.push('päällekkäin: ' + a.t + ' / ' + b.t); }); });
  const px = Math.min(...[...svg.querySelectorAll('.fig-tex .katex')].map(e => parseFloat(getComputedStyle(e).fontSize) * k));
  return { px: px.toFixed(1), width: Math.round(box.width), out };
});
(async () => {
  const b = await chromium.launch(); const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tk-'));
  const data = f => 'data:image/png;base64,' + fs.readFileSync(f).toString('base64');
  for (const c of courses) {
    const figs = JSON.parse(fs.readFileSync(path.join(root, c, 'kuvat.json')));  // [{nimi, luku, paikka}]
    for (const g of figs) {
      const svg = fs.readFileSync(path.join(root, c, g.nimi + '.svg'), 'utf8');
      for (const w of [360, 1280]) {
        const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 2 });
        const f = path.join(tmp, 'p.html'); fs.writeFileSync(f, page(svg)); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
        console.log(c, g.nimi, w, JSON.stringify((await p.evaluate(check))[0]));
        await p.locator('article svg[viewBox][aria-label]').first().screenshot({ path: path.join(root, c, `${g.nimi}-${w}.png`) }); await p.close();
      }
    }
    // kontaktiarkki opettajalle: kaksi palstaa, 1280 px -kuvat, alla luku ja paikka
    const cells = figs.map((g, i) => `<figure><img src="${data(path.join(root, c, g.nimi + '-1280.png'))}"><figcaption><b>${c}-${i + 1}. ${/^(Esimerkkikoe|Sovella)/.test(g.luku) ? g.luku : 'Luku ”' + g.luku + '”'}</b><br>${g.paikka}</figcaption></figure>`).join('');
    const p = await b.newPage({ viewport: { width: 1320, height: 800 }, deviceScaleFactor: 1.25 });
    await p.setContent(`<body style="font:19px/1.45 sans-serif;margin:24px;background:#fff"><style>.g{display:grid;grid-template-columns:1fr 1fr;gap:28px 24px;align-items:start}figure{margin:0}img{width:100%;border:1px solid #ccc}figcaption{margin-top:6px}</style><h1>${c}: uudet teoriakuvat (luonnokset, eivät vielä sivuilla)</h1><div class="g">${cells}</div>`);
    await p.screenshot({ path: path.join(root, c, `kontaktiarkki-${c}.png`), fullPage: true }); await p.close();
  }
  await b.close();
})();
