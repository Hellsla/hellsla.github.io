// node render.js measure <html>              -> JSON list of the widths of the .m spans
// node render.js shot <html> <png> <width>   -> writes the png of the figure, prints a JSON list of what does not fit
const { chromium } = require('playwright');
(async () => {
  const [mode, html, png, vw] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +(vw || 1200), height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html); await p.waitForFunction(() => document.fonts.ready.then(() => true)); await p.waitForTimeout(250);
  if (mode === 'measure') {
    console.log(JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('.m')].map(e => Math.ceil(e.getBoundingClientRect().width * 10) / 10))));
  } else {
    const svg = await p.$('svg'); await svg.screenshot({ path: png });
    console.log(JSON.stringify(await p.evaluate(() => {
      const out = [], svg = document.querySelector('svg'), k = svg.viewBox.baseVal.width / svg.getBoundingClientRect().width;
      const R = e => { const r = e.getBoundingClientRect(); return { l: r.left * k, r: r.right * k, t: r.top * k, b: r.bottom * k }; };
      const ink = fo => { const bs = [...fo.querySelectorAll('.katex-html .base')]; if (!bs.length) return R(fo.querySelector('.katex') || fo);
        const rs = bs.map(R); return { l: Math.min(...rs.map(r => r.l)), r: Math.max(...rs.map(r => r.r)), t: Math.min(...rs.map(r => r.t)), b: Math.max(...rs.map(r => r.b)) }; };
      const txt = fo => (fo.querySelector('annotation') || fo).textContent.slice(0, 40);
      const f1 = v => Math.round(v * 10) / 10;
      for (const box of svg.querySelectorAll('g.kk-box')) {
        const rects = box.querySelectorAll(':scope > rect'), B = R(rects[0]), P = R(rects[1]);
        const name = txt(box.querySelector(':scope > foreignObject'));
        for (const fo of box.querySelectorAll(':scope > foreignObject')) { const r = ink(fo);
          if (r.l < P.r + 3 || r.r > B.r - 5) out.push(`laatikon '${name}' teksti ${txt(fo)} ei mahdu (${f1(Math.max(P.r + 3 - r.l, r.r - B.r + 5))})`); }
        const labs = [...box.querySelectorAll('g.kk-pic foreignObject')].map(fo => [txt(fo), ink(fo)]);
        for (const [s, r] of labs) { const d = Math.max(P.l + 1.5 - r.l, r.r - P.r + 1.5, P.t - 1 - r.t, r.b - P.b - 1);
          if (d > 0) out.push(`kuvan '${name}' nimiö ${s} menee kehyksen yli (${f1(d)})`); }
        for (let i = 0; i < labs.length; i++) for (let j = i + 1; j < labs.length; j++) { const a = labs[i][1], c = labs[j][1];
          if (a.l < c.r && c.l < a.r && a.t < c.b && c.t < a.b) out.push(`kuvan '${name}' nimiöt ${labs[i][0]} ja ${labs[j][0]} ovat päällekkäin`); }
      }
      for (const m of svg.querySelectorAll('g.kk-main')) { const B = R(m.querySelector('rect'));
        for (const fo of m.querySelectorAll('foreignObject')) { const r = ink(fo); if (r.l < B.l + 5 || r.r > B.r - 5) out.push(`pääkäsitteen teksti ${txt(fo)} ei mahdu`); } }
      const W = svg.viewBox.baseVal.width, S = R(svg);
      for (const fo of svg.querySelectorAll('g.kk-link foreignObject')) { const r = ink(fo); if (r.r - S.l > W - 6) out.push(`kytkentärivi ${txt(fo)} menee reunan yli`); }
      return out;
    })));
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
