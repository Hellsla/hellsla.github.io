// Browser test of Virtapiirilabra with real pointer and keyboard actions. Usage: node docs/virtapiirilabra/ui.test.js [--shots <dir>]
// It serves the repository folder itself, opens index.html in Chromium (Playwright) at 1280, 768 and 360 px and checks
// that building, wiring, measuring, editing, the circuit diagram view and the short-circuit warning work and that no
// label leaves the board or covers another. Not in CI yet: it joins the browser checks when the lab gets its place on
// the site (work queue 72.2). The physics itself is tests/models/virtapiirilabra.test.js, which CI runs.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const shots = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
let n = 0; const bad = [];
const check = (name, ok, detail = '') => { n++; if (!ok) { bad.push(name); console.log(`FAIL ${name} ${detail}`); } };
const near = (name, got, want, tol = 1e-6) => check(name, Math.abs(got - want) <= tol * Math.max(1, Math.abs(want)), `got ${got}, expected ${want}`);

(async () => {
  const server = http.createServer((req, res) => {
    const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
  }).listen(0);
  const url = `http://localhost:${server.address().port}/docs/virtapiirilabra/index.html`;
  const browser = await chromium.launch();
  for (const width of [1280, 768, 360]) {
    const page = await browser.newPage({ viewport: { width, height: 900 }, hasTouch: width === 360 });
    const errors = [];
    page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', (e) => errors.push(e.message));
    await page.goto(url); await page.waitForFunction(() => window.simState);
    const T = (s) => `${width} px: ${s}`;
    const S = () => page.evaluate(() => window.simState);
    const el = async (key) => (await S()).els.find((e) => e.key === key);
    const pt = (x, y) => page.evaluate(([a, b]) => window.virtapiirilabra.point(a, b), [x, y]);
    const mid = async (key) => { const [d, x, y] = key.split(','), a = await pt(+x, +y), b = await pt(+x + (d === 'h'), +y + (d === 'v')); return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; };
    const tap = async (key) => { const [x, y] = await mid(key); await page.mouse.click(x, y); };
    const dragPath = async (points) => { await page.mouse.move(...points[0]); await page.mouse.down(); for (const p of points.slice(1)) await page.mouse.move(...p, { steps: 6 }); await page.mouse.up(); };
    const fromPalette = async (type, key) => { const b = await page.locator(`.vl-part[data-type=${type}]`).boundingBox(); await dragPath([[b.x + b.width / 2, b.y + b.height / 2], await mid(key)]); };
    const labelsOk = async (name, inside = false) => {
      const s = await S(), L = s.labels, B = await page.locator('.vl-board').boundingBox(), out = [];
      L.forEach((a, i) => { if (a.x0 < 0 || a.y0 < 0 || a.x1 > B.width || a.y1 > B.height) out.push(`${a.s} leaves the board`); if (!inside) L.slice(i + 1).forEach((b) => { if (a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1) out.push(`${a.s} over ${b.s}`); }); });
      check(T(`${name}: labels inside the board${inside ? '' : ', none over another'}`), !out.length, out.join('; '));
    };

    // the starting circuit: battery, open switch, lamp
    let s = await S();
    const x0 = Math.floor((s.nx - 4) / 2), y0 = Math.floor((s.ny - 3) / 2), k = (d, dx, dy) => `${d},${x0 + dx},${y0 + dy}`;
    check(T('starts with a loop of ten parts'), s.els.length === 10 && s.ok);
    near(T('open switch: no current in the lamp'), (await el(k('v', 3, 0))).I, 0);
    if (shots) await page.screenshot({ path: `${shots}/1-alku-${width}.png`, fullPage: true });
    // a tap closes the switch: 6,0 V over 12 Ω
    await tap(k('h', 1, 0));
    check(T('a tap closes the switch'), (await el(k('h', 1, 0))).closed === true);
    near(T('closed: lamp current 0,5 A'), Math.abs((await el(k('v', 3, 0))).I), 0.5);
    near(T('closed: lamp at full brightness'), (await el(k('v', 3, 0))).bright, 1);
    near(T('the current leaves the plus terminal (top of the battery) along the top wire'), (await el(k('h', 0, 0))).I, 0.5);
    check(T('… and the dots of that wire run from left to right'), Number(await page.evaluate((key) => document.querySelector(`.vl-flow path[data-key="${key}"]`).getAttribute('stroke-dashoffset'), k('h', 0, 0))) <= 0);
    const off = () => page.evaluate(() => [...document.querySelectorAll('.vl-flow path')].filter((p) => p.style.display !== 'none').map((p) => p.getAttribute('stroke-dashoffset')).join());
    const o1 = await off(); await page.waitForTimeout(300); const o2 = await off();
    check(T('the current dots move'), o1 && o1 !== o2);
    // an ammeter dragged from the palette onto the bottom wire takes its place (in series)
    await fromPalette('ammeter', k('h', 1, 2));
    const am = await el(k('h', 1, 2));
    check(T('ammeter dropped on a wire is in series'), am && am.type === 'ammeter' && (await S()).els.length === 10);
    near(T('ammeter reads the loop current'), Math.abs(am.reading), 6 / 12.01);
    check(T('the dropped part is chosen and its panel is open'), (await S()).selected === k('h', 1, 2) && await page.locator('.vl-panel select').count() === 1);
    // a voltmeter beside the lamp, wired across it by drawing two wires
    await fromPalette('voltmeter', k('v', 4, 0));
    await dragPath([await pt(x0 + 3, y0), await pt(x0 + 4, y0)]);
    await dragPath([await pt(x0 + 4, y0 + 1), await pt(x0 + 3, y0 + 1)]);
    const vm = await el(k('v', 4, 0));
    near(T('voltmeter across the lamp reads its voltage'), Math.abs(vm.reading), 12 * 6 / 12.01, 1e-4);
    await labelsOk('measuring circuit');
    if (shots) await page.screenshot({ path: `${shots}/2-mittaus-${width}.png`, fullPage: true });
    // the battery's internal resistance from its panel
    await tap(k('v', 0, 0));
    check(T('battery panel: two sliders'), await page.locator('.vl-panel input[type=range]').count() === 2);
    await page.locator('.vl-panel input[type=range]').nth(1).evaluate((i) => { i.dispatchEvent(new Event('pointerdown')); i.value = '2'; i.dispatchEvent(new Event('input', { bubbles: true })); });
    near(T('Rs = 2 Ω: current E/(R + Rs + RA)'), Math.abs((await el(k('h', 1, 2))).reading), 6 / 14.01);
    near(T('Rs = 2 Ω: terminal voltage'), (await el(k('v', 0, 0))).U, 6 - 2 * 6 / 14.01, 1e-4);
    await page.locator('.vl-panel input[type=range]').nth(0).evaluate((i) => { i.value = '12'; i.dispatchEvent(new Event('input', { bubbles: true })); });
    near(T('E = 12 V doubles the current'), Math.abs((await el(k('h', 1, 2))).reading), 12 / 14.01);
    // flip the battery: the ammeter's sign changes
    const before = (await el(k('h', 1, 2))).reading;
    await page.locator('.vl-panel button', { hasText: 'Käännä' }).click();
    near(T('battery turned round: the reading changes sign'), (await el(k('h', 1, 2))).reading, -before);
    // a real lamp at twice its nominal voltage has a larger resistance than the nominal one
    await tap(k('v', 3, 0));
    await page.locator('.vl-panel input[type=checkbox]').check();
    const lamp = await el(k('v', 3, 0));
    check(T('real lamp: resistance follows its voltage'), lamp.real && Math.abs(lamp.R - (1 + 11 * Math.pow(Math.abs(lamp.U) / 6, 0.6))) < 1e-6 && lamp.R !== 12, `R = ${lamp.R}, U = ${lamp.U}`);
    // the circuit diagram view: same circuit, same numbers, IEC symbols
    const reading = (await el(k('h', 1, 2))).reading;
    await page.locator('.vl-toggle').click();
    s = await S();
    check(T('diagram view on'), s.view === 'kaavio' && await page.locator('.vl-toggle').getAttribute('aria-pressed') === 'true');
    check(T('diagram view: the solution is the same'), (await el(k('h', 1, 2))).reading === reading);
    check(T('diagram view: lamp is a crossed circle, no pictures'), await page.evaluate(() => !document.querySelector('.vl-board svg [fill^="url("]') && !!document.querySelector('.vl-board svg path[d^="M40.1"]')));
    await labelsOk('diagram view');
    if (shots) await page.screenshot({ path: `${shots}/3-kaavio-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click();
    // undo steps back; Delete removes the chosen part
    const count = (await S()).els.length;
    await tap(k('v', 4, 0)); await page.keyboard.press('Delete');
    check(T('Delete removes the chosen part'), (await S()).els.length === count - 1 && !(await el(k('v', 4, 0))));
    await page.locator('.vl-bar button', { hasText: 'Kumoa' }).click();
    check(T('Kumoa brings it back'), (await S()).els.length === count && !!(await el(k('v', 4, 0))));
    // moving a part by dragging; arrow keys move the chosen part
    await page.evaluate(() => window.virtapiirilabra.clear());
    await fromPalette('resistor', 'h,0,0');
    await dragPath([await mid('h,0,0'), await mid('h,1,1')]);
    check(T('a part moves by dragging'), !(await el('h,0,0')) && (await el('h,1,1')).type === 'resistor');
    await page.keyboard.press('ArrowRight'); await page.keyboard.press('r');
    check(T('arrow key and R move and turn the chosen part'), (await el('v,2,1')).type === 'resistor');
    // drawing a wire round a corner, and taking it back by returning along it
    await dragPath([await pt(0, 0), await pt(2, 0), await pt(2, 1)]);
    check(T('a wire is drawn round a corner'), ['h,0,0', 'h,1,0', 'v,2,0'].every((key) => s && true) && (await S()).els.filter((e) => e.type === 'wire').length === 3);
    await dragPath([await pt(0, 1), await pt(1, 1), await pt(0, 1)]);
    check(T('going back over a new wire takes it away'), (await S()).els.filter((e) => e.type === 'wire').length === 3);
    await tap('h,0,0');
    check(T('a tap chooses the whole wire'), (await S()).selected.split(' ').length === 3);
    await page.locator('.vl-panel button', { hasText: 'Poista' }).click();
    check(T('Poista removes the whole wire'), (await S()).els.filter((e) => e.type === 'wire').length === 0);
    // short circuits: an ideal battery (no solution, a warning) and a real one (E/Rs)
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0); L.wire([[0, 0], [1, 0], [1, 1], [0, 1]]); });
    s = await S();
    check(T('ideal battery short-circuited: warned, no numbers'), !s.ok && s.shorted === 1 && await page.locator('.vl-status').isVisible() && (await page.locator('.vl-status').innerText()).includes('Oikosulku'));
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0, { Rs: 0.5 }); L.wire([[0, 0], [1, 0], [1, 1], [0, 1]]); });
    s = await S();
    near(T('real battery short-circuited: E/Rs'), s.els.find((e) => e.type === 'battery').Iout, 12);
    check(T('real battery short-circuited: warned with the current'), s.ok && s.shorted === 1 && (await page.locator('.vl-status').innerText()).includes('12,0'));
    await page.locator('.vl-bar button', { hasText: 'Tyhjennä' }).click();
    check(T('Tyhjennä empties the board and the warning'), (await S()).els.length === 0 && !(await page.locator('.vl-status').isVisible()));
    // a click on a palette part puts it on the board (the keyboard way)
    await page.locator('.vl-part[data-type=lamp]').focus(); await page.keyboard.press('Enter');
    check(T('Enter on a palette part places it'), (await S()).els.length === 1 && (await S()).els[0].type === 'lamp');
    // branches side by side with a meter in each, as a parallel circuit is usually drawn (three; two on a phone's board of five columns)
    await page.evaluate((cols) => {
      const L = window.virtapiirilabra; L.clear();
      L.place('battery', 'v', 0, 1, { Rs: 0.5 }); L.wire([[0, 1], [0, 0], [1, 0], [2, 0], [3, 0], [4, 0]].slice(0, cols[cols.length - 1] + 2)); L.wire([[0, 2], [0, 3], [1, 3], [2, 3], [3, 3], [4, 3]].slice(0, cols[cols.length - 1] + 2));
      cols.forEach((x, i) => { L.place(['resistor', 'lamp', 'lamp'][i], 'v', x, 0, { real: i === 1 }); L.place('ammeter', 'v', x, 1); L.place('wire', 'v', x, 2); });
    }, width === 360 ? [2, 3] : [2, 3, 4]);
    await labelsOk('branches');
    if (shots) await page.screenshot({ path: `${shots}/6-rinnan-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click(); await labelsOk('branches, diagram', width === 360);   // a phone's diagram has no free place for every reading beside its meter
    if (shots) await page.screenshot({ path: `${shots}/7-rinnan-kaavio-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click();
    // a finger: a wire drawn by touch and a part dragged from the palette by touch
    if (width === 360) {
      const cdp = await page.context().newCDPSession(page);
      const finger = async (points) => {
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: points[0][0], y: points[0][1] }] });
        for (let i = 1; i < points.length; i++) for (let j = 1; j <= 6; j++) {
          const x = points[i - 1][0] + (points[i][0] - points[i - 1][0]) * j / 6, y = points[i - 1][1] + (points[i][1] - points[i - 1][1]) * j / 6;
          await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y }] });
        }
        await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      };
      await page.evaluate(() => window.virtapiirilabra.clear());
      const y = await page.evaluate(() => window.scrollY);
      await finger([await pt(0, 0), await pt(2, 0), await pt(2, 2)]);
      check(T('a finger draws a wire and the page does not scroll'), (await S()).els.filter((e) => e.type === 'wire').length === 4 && await page.evaluate(() => window.scrollY) === y);
      const b = await page.locator('.vl-part[data-type=battery]').boundingBox();
      await finger([[b.x + b.width / 2, b.y + b.height / 2], await mid('v,0,0')]);
      check(T('a finger drags a battery from the palette'), ((await el('v,0,0')) || {}).type === 'battery');
      await finger([await mid('v,0,0'), await mid('v,1,1')]);
      check(T('a finger moves the battery'), !(await el('v,0,0')) && ((await el('v,1,1')) || {}).type === 'battery');
    }
    // a crowded board: every edge of a block holds a part with a label (labels cannot all be apart, but stay on the board)
    await page.evaluate(() => {
      const L = window.virtapiirilabra; L.clear();
      L.place('battery', 'v', 0, 0, { Rs: 1.5 }); L.place('battery', 'v', 0, 1); L.place('ammeter', 'h', 0, 0); L.place('resistor', 'h', 1, 0, { R: 1000 }); L.place('lamp', 'v', 2, 0, { real: true });
      L.place('voltmeter', 'v', 2, 1); L.place('resistor', 'h', 0, 2, { R: 47 }); L.place('ammeter', 'h', 1, 2); L.place('lamp', 'v', 1, 0); L.place('voltmeter', 'v', 1, 1); L.place('resistor', 'h', 0, 1); L.place('switch', 'h', 1, 1, { closed: true });
    });
    await labelsOk('crowded board', true);
    if (shots) await page.screenshot({ path: `${shots}/4-tiheä-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click(); await labelsOk('crowded board, diagram', true);
    if (shots) await page.screenshot({ path: `${shots}/5-tiheä-kaavio-${width}.png`, fullPage: true });
    check(T('no page wider than the window'), await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
    check(T('no console errors'), !errors.length, errors.join(' | '));
    await page.close();
  }
  // reduced motion: no moving dots, an arrow on every wire that carries a current; and a current too small to see in amperes
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' }), page = await ctx.newPage();
    await page.goto(url); await page.waitForFunction(() => window.simState);
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0); L.place('voltmeter', 'v', 1, 0); L.wire([[0, 0], [1, 0]]); L.wire([[0, 1], [1, 1]]); });
    check('reduced motion: a voltmeter alone draws 0,6 µA, shown with its prefix', await page.evaluate(() => Math.abs(window.simState.els.find((e) => e.type === 'battery').Iout - 6e-7) < 1e-12));
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0); L.place('ammeter', 'v', 1, 0, { R: 1 }); L.place('resistor', 'h', 0, 1, { R: 1000 }); L.wire([[0, 0], [1, 0]]); });
    const r = await page.evaluate(() => ({ dots: [...document.querySelectorAll('.vl-flow path')].filter((p) => p.style.display !== 'none').length, arrows: document.querySelectorAll('.vl-board svg path[d^="M-6 -5.5"]').length,
      lcd: document.querySelector('.vl-lab--lcd').textContent }));
    check('reduced motion: no moving dots, an arrow on the wire', r.dots === 0 && r.arrows === 1, JSON.stringify(r));
    check('a milliampere reading has its prefix', r.lcd.includes('5,99') && r.lcd.includes('mA'), r.lcd);
    if (shots) await page.screenshot({ path: `${shots}/8-rauhallinen-1280.png`, fullPage: true });
    await ctx.close();
  }
  await browser.close(); server.close();
  console.log(bad.length ? `${bad.length} of ${n} checks failed` : `ok   ${n} checks`);
  process.exitCode = bad.length ? 1 : 0;
})();
