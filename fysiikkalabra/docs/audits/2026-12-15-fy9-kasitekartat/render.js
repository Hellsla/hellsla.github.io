// node render.js measure <html>              -> JSON list of [width, ink height] of the .m spans
// node render.js shot <html> <png> <width>   -> writes the png of the figure, prints JSON {problems, px}: what does not fit, and the smallest text sizes in screen pixels
// node render.js pdf <html> <pdf>            -> prints the page to an A4 pdf (vector graphics, text that can be selected)
const { chromium } = require('playwright');
(async () => {
  const [mode, html, out, vw] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +(vw || 1200), height: 900 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html); await p.waitForFunction(() => document.fonts.ready.then(() => true)); await p.waitForTimeout(250);
  if (mode === 'measure') {
    console.log(JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('.m')].map(e => {
      const bs = [...e.querySelectorAll('.katex-html .base')].map(x => x.getBoundingClientRect());
      const h = bs.length ? Math.max(...bs.map(r => r.bottom)) - Math.min(...bs.map(r => r.top)) : e.getBoundingClientRect().height;
      return [Math.ceil(e.getBoundingClientRect().width * 10) / 10, Math.ceil(h * 10) / 10]; }))));
  } else if (mode === 'sheet') {
    await (await p.$('svg')).screenshot({ path: out }); console.log('[]');
  } else if (mode === 'pdf') {
    await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  } else {
    const svg = await p.$('svg'); await svg.screenshot({ path: out });
    console.log(JSON.stringify(await p.evaluate(() => {
      const out = [], svg = document.querySelector('svg'), k = svg.viewBox.baseVal.width / svg.getBoundingClientRect().width;
      const R = e => { const r = e.getBoundingClientRect(); return { l: r.left * k, r: r.right * k, t: r.top * k, b: r.bottom * k }; };
      const ink = fo => { const bs = [...fo.querySelectorAll('.katex-html .base')]; if (!bs.length) return R(fo.querySelector('.katex') || fo);
        const rs = bs.map(R); return { l: Math.min(...rs.map(r => r.l)), r: Math.max(...rs.map(r => r.r)), t: Math.min(...rs.map(r => r.t)), b: Math.max(...rs.map(r => r.b)) }; };
      const txt = fo => (fo.querySelector('annotation') || fo).textContent.replace('\\displaystyle ', '').slice(0, 44);
      const hit = (a, c, m = 0) => a.l < c.r - m && c.l < a.r - m && a.t < c.b - m && c.t < a.b - m;
      const f1 = v => Math.round(v * 10) / 10, px = { teksti: 99, ehto: 99, kuva: 99 };
      const fs = fo => parseFloat(fo.querySelector('div').style.fontSize);
      const rects = [];
      for (const box of svg.querySelectorAll('g.kk-box')) {
        const B = R(box.querySelector(':scope > rect')), P = R(box.querySelector('rect.kk-frame')), name = box.dataset.name; rects.push(B);
        const ts = [...box.querySelectorAll('g.kk-text foreignObject')].map(fo => [txt(fo), ink(fo)]);
        for (const fo of box.querySelectorAll('g.kk-text foreignObject')) { const s = fs(fo) / k; if (fs(fo) <= 14) px.ehto = Math.min(px.ehto, s); else px.teksti = Math.min(px.teksti, s); }
        for (const [s, r] of ts) {
          const d = Math.max(B.l + 4 - r.l, r.r - B.r + 4, B.t + 2 - r.t, r.b - B.b + 2);
          if (d > 0) out.push(`laatikon '${name}' teksti ${s} menee laatikon yli (${f1(d)})`);
          if (hit(r, P, 1)) out.push(`laatikon '${name}' teksti ${s} on kuvan päällä`); }
        for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) if (hit(ts[i][1], ts[j][1], 1.5)) out.push(`laatikon '${name}' rivit ${ts[i][0]} ja ${ts[j][0]} ovat päällekkäin`);
        const sc = parseFloat((box.querySelector('g.kk-pic').getAttribute('transform').match(/scale\(([\d.]+)\)/) || [0, 1])[1]);
        const labs = [...box.querySelectorAll('g.kk-pic foreignObject')].map(fo => [txt(fo), ink(fo)]);
        for (const fo of box.querySelectorAll('g.kk-pic foreignObject')) px.kuva = Math.min(px.kuva, fs(fo) * sc / k);
        for (const [s, r] of labs) { const d = Math.max(P.l + 1.5 - r.l, r.r - P.r + 1.5, P.t - 1 - r.t, r.b - P.b - 1);
          if (d > 0) out.push(`kuvan '${name}' nimiö ${s} menee kehyksen yli (${f1(d)})`); }
        for (let i = 0; i < labs.length; i++) for (let j = i + 1; j < labs.length; j++)
          if (hit(labs[i][1], labs[j][1])) out.push(`kuvan '${name}' nimiöt ${labs[i][0]} ja ${labs[j][0]} ovat päällekkäin`);
      }
      for (const m of svg.querySelectorAll('g.kk-main')) { const B = R(m.querySelector('rect')); rects.push(B);
        for (const fo of m.querySelectorAll('foreignObject')) { const r = ink(fo); if (r.l < B.l + 5 || r.r > B.r - 5 || r.t < B.t + 2 || r.b > B.b - 2) out.push(`pääkäsitteen teksti ${txt(fo)} ei mahdu`); } }
      const W = svg.viewBox.baseVal.width, S = R(svg);
      for (const fo of svg.querySelectorAll('g.kk-link foreignObject, g.kk-legend foreignObject')) { const r = ink(fo);
        if (r.r - S.l > W - 4 || r.l - S.l < 2) out.push(`rivi ${txt(fo)} menee reunan yli`);
        if (rects.some(q => hit(r, q))) out.push(`kytkentärivi ${txt(fo)} on laatikon päällä`); }
      for (const key in px) px[key] = f1(px[key]);
      return { problems: out, px };
    })));
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
