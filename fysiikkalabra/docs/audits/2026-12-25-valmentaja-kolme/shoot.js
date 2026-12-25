/* LUONNOS: kuvat. node shoot.js  (ensin: python scripts/build.py --all fysiikkalabra-hakemistossa). Keksitty esimerkkiloki. */
const path = require('path'); const { chromium } = require('playwright');
const HERE = __dirname, PAGE = 'file://' + path.resolve(HERE, '../../../preview/FY9-valmentaja.html');
const TODAY = '2026-12-25';
const row = (d, task, result, o = {}) => [d + 'T16:0' + (o.m || 0) + 'Z', task, o.way || 'a', result, o.first ?? 1, o.hints || 0, o.miss ?? null, 'p'];
const FULL = { v: 1, log: [
  row('2026-12-18', 'fy9-energia#pelletti', 'no', { miss: 1 }), row('2026-12-18', 'fy9-energia#hissi', 'no', { miss: 1 }),
  row('2026-12-18', 'fy9-energia#pelletti', 'no', { miss: 1, first: 0, m: 1 }),
  row('2026-12-19', 'fy9-energia#sauna', 'ok', { hints: 1 }), row('2026-12-19', 'fy9-energia#tarkistus-2', 'ok'),
  row('2026-12-20', 'fy9-voimat#lt-4', 'no', { miss: 0 }), row('2026-12-20', 'fy9-voimat#lt-6', 'no', { miss: 1 }),
  row('2026-12-20', 'fy9-voimat#tarkistus-1', 'no', { miss: 0 }), row('2026-12-20', 'fy9-voimat#lt-3', 'ok'),
  row('2026-12-22', 'fy9-tasavirta#keitin', 'no', { miss: 0 }), row('2026-12-22', 'fy9-tasavirta#kaynnistys', 'close'),
  row('2026-12-23', 'fy9-tasavirta#paahdin', 'ok'),
], steps: { 'fy9-tasavirta#keitin': ['muunnokset'], 'fy9-tasavirta#kaynnistys': ['muunnokset'] } };
const ONE = { v: 1, log: [row('2026-12-20', 'fy9-voimat#lt-4', 'no', { miss: 0 }), row('2026-12-20', 'fy9-voimat#lt-6', 'no', { miss: 1 }), row('2026-12-20', 'fy9-voimat#tarkistus-1', 'no', { miss: 0 }),
  row('2026-12-21', 'fy9-liike#lt-1', 'ok'), row('2026-12-21', 'fy9-liike#lt-2', 'ok'), row('2026-12-21', 'fy9-energia#tarkistus-2', 'no', { miss: 0 })] };
const CSS = `
.k3 .k3-h{margin:0;font-size:1.25rem} .k3-head{margin-bottom:.4rem} .k3-goal,.k3-note,.k3-meta,.k3-next{margin:.15rem 0;font-size:15px;color:var(--muted,#555)}
.k3-rows,.k3 .k3-tasks{list-style:none;margin:0;padding:0} .k3-row{border-top:1px solid var(--line,#ccc);padding:.45rem 0;margin:0}
.k3 .k3-name{margin:0;font-size:1.06rem} .k3 .k3-why{margin:.1rem 0 0;font-size:15px;line-height:1.4} .k3 .k3-meta{margin:0}
.k3 .k3-tasks li{display:flex;justify-content:space-between;gap:.75rem;align-items:center;min-height:40px;margin:0;padding:0;line-height:1.3} .k3 .k3-tasks .coach-min{white-space:nowrap}
.k3 details{margin:0;border:0;padding:0;background:none} .k3 details>summary{display:block;cursor:pointer;list-style:none;padding:0 1.6rem 0 0;position:relative;min-height:44px;font-weight:400}
.k3 details>summary::-webkit-details-marker{display:none} .k3 details>summary::before{content:none}
.k3 details>summary::after{content:"▸";position:absolute;right:.1rem;top:0;color:var(--ink-2)} .k3 details[open]>summary::after{content:"▾"}
#fy9-coach .coach-one-card>.k3-h{margin:0 0 .4rem} #fy9-coach .k3 .k3-tasks .coach-min{align-self:center;margin:0}
.k3-more{display:flex;flex-wrap:wrap;gap:0 1.2rem;margin:.8rem 0 0} .k3-more a{display:inline-flex;align-items:center;min-height:44px}
.k3-next{border-top:1px solid var(--line,#ccc);padding-top:.6rem}`;
(async () => {
  const b = await chromium.launch();
  for (const [vw, vp] of [['puhelin', { width: 390, height: 844 }], ['tietokone', { width: 1280, height: 800 }]]) {
    for (const [name, log, variant] of [['nyt', FULL, null], ['A', FULL, 'A'], ['B', FULL, 'B'], ['nyt-ei-tietoja', null, null], ['ei-tietoja', null, 'A'], ['yksi-taito-A', ONE, 'A'], ['yksi-taito-B', ONE, 'B']]) {
      const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, timezoneId: 'Europe/Helsinki' });
      await ctx.addInitScript(([l]) => { if (l) { localStorage.setItem('ruukkilabra:fy9-valmentaja', l); localStorage.setItem('ruukkilabra:fy9-tavoite', '{"v":1,"goal":"MC","courses":[]}'); } }, [log && JSON.stringify(log)]);
      await ctx.clock?.setFixedTime(new Date(TODAY + 'T12:00:00+02:00'));
      const p = await ctx.newPage(); await p.goto(PAGE); await p.waitForTimeout(500);
      if (variant) {
        await p.addStyleTag({ content: CSS }); await p.addScriptTag({ path: path.join(HERE, 'mock.js') });
        const r = await p.evaluate(([v, t]) => window.mockKolme(v, t), [variant, TODAY]);
        if (vw === 'puhelin') console.log(name, JSON.stringify(r));
      }
      const h = await p.evaluate(() => [document.documentElement.scrollHeight, document.documentElement.scrollWidth, Math.round(document.getElementById('coach-main').getBoundingClientRect().bottom)]);
      console.log(vw, name, 'korkeus', h[0], 'leveys', h[1], 'näkymän loppu', h[2]);
      await p.screenshot({ path: path.join(HERE, vw + '-' + name + '.png'), fullPage: true });
      await ctx.close();
    }
  }
  await b.close();
})();
