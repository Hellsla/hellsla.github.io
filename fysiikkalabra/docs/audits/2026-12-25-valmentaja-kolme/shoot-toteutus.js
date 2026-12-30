/* Kuvat valmiista toteutuksesta (ei mock.js:ää). node shoot-toteutus.js, ensin python scripts/build.py --all. Keksitty esimerkkiloki. */
const path = require('path'); const { chromium } = require('playwright');
const ROOT = 'file://' + path.resolve(__dirname, '../../../preview') + '/';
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
(async () => {
  const b = await chromium.launch();
  for (const [name, dir, vp] of [['fi-puhelin', '', { width: 390, height: 844 }], ['en-puhelin', 'en/', { width: 390, height: 844 }], ['fi-easy-puhelin', 'fi-easy/', { width: 390, height: 844 }], ['fi-tietokone', '', { width: 1280, height: 800 }]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, timezoneId: 'Europe/Helsinki' });
    await ctx.addInitScript((l) => { localStorage.setItem('ruukkilabra:fy9-valmentaja', l); localStorage.setItem('ruukkilabra:fy9-tavoite', '{"v":1,"goal":"MC","courses":[]}'); }, JSON.stringify(FULL));
    await ctx.clock.setFixedTime(new Date('2026-12-25T12:00:00+02:00'));
    const p = await ctx.newPage(); await p.goto(ROOT + dir + 'FY9-valmentaja.html'); await p.waitForTimeout(600);
    console.log(name, await p.evaluate(() => [document.documentElement.scrollWidth, Math.round(document.getElementById('coach-main').getBoundingClientRect().bottom)]));
    await p.screenshot({ path: path.join(__dirname, 'toteutus-' + name + '.png'), fullPage: true });
    await ctx.close();
  }
  await b.close();
})();
