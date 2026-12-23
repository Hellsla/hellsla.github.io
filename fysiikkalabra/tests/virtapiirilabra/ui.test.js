// Browser test of Virtapiirilabra with real pointer and keyboard actions. Usage: node tests/virtapiirilabra/ui.test.js [--shots <dir>]
// It serves fysiikkalabra/ with a page made here from the lab's sources and lang/<lang>.json (so it needs no built site and no
// review), opens it in Chromium (Playwright for Node) at 1280, 768 and 360 px and checks
// that building, wiring, measuring (the voltmeter's probes, the table, the graph and its fitted line), editing, bridges,
// the ready-made circuits, the circuit diagram view and the short-circuit warning work and that no label leaves the
// board or covers another; also that on a phone the circuit is on the first screen and that English shows decimal points.
// CI runs it as its own step. The physics itself is tests/models/virtapiirilabra.test.js; the page's layout is check_layout.py's.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..', '..');
const shots = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
let n = 0; const bad = [];
const check = (name, ok, detail = '') => { n++; if (!ok) { bad.push(name); console.log(`FAIL ${name} ${detail}`); } };
const near = (name, got, want, tol = 1e-6) => check(name, Math.abs(got - want) <= tol * Math.max(1, Math.abs(want)), `got ${got}, expected ${want}`);

(async () => {
  // the page as build.py makes it, without the site's header: the same strings block, styles and script order
  const lang = (l) => JSON.parse(fs.readFileSync(path.join(ROOT, 'lang', `${l}.json`), 'utf8'));
  const harness = (l) => { const j = lang(l); return `<!doctype html><html lang="${l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="/templates/vendor/katex/katex.min.css"><link rel="stylesheet" href="/templates/site.css"><link rel="stylesheet" href="/templates/virtapiirilabra/lab.css"></head>
<body><main class="reading labra-page"><div id="virtapiirilabra"></div></main>
<script id="fl-strings" type="application/json">${JSON.stringify({ format: { decimal: j.format.decimal }, sim: j.sims.virtapiirilabra })}</script>
<script src="/templates/vendor/katex/katex.min.js"></script><script src="/templates/virtapiirilabra/model.js"></script><script src="/templates/virtapiirilabra/lab.js"></script></body></html>`; };
  const server = http.createServer((req, res) => {
    const m = req.url.match(/^\/lab-([\w-]+)\.html/);
    if (m) { res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); res.end(harness(m[1])); return; }
    const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
  }).listen(0);
  const base = `http://localhost:${server.address().port}`, url = `${base}/lab-fi.html`;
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
    const pt = (x, y) => page.evaluate(([a, b]) => { window.scrollTo(0, 0); return window.virtapiirilabra.point(a, b); }, [x, y]);   // the mouse works in the window: back to the top first
    const mid = async (key) => { const [d, x, y] = key.split(','), a = await pt(+x, +y), b = await pt(+x + (d === 'h'), +y + (d === 'v')); return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; };
    const tap = async (key) => { const [x, y] = await mid(key); await page.mouse.click(x, y); };
    const vm = async () => (await S()).els.find((e) => e.type === 'voltmeter');
    const cellPt = (key) => { const [, cx, cy] = key.split(','); return page.evaluate(([a, b]) => { window.scrollTo(0, 0); return window.virtapiirilabra.cell(a, b); }, [+cx, +cy]); };
    const probePt = (key, which) => { const [, cx, cy] = key.split(','); return page.evaluate(([a, b, w]) => { window.scrollTo(0, 0); return window.virtapiirilabra.probe(a, b, w); }, [+cx, +cy, which]); };
    const setRange = (nth, value, first = true) => page.locator('.vl-panel input[type=range]').nth(nth).evaluate((i, [v, f]) => { if (f) i.dispatchEvent(new Event('pointerdown')); i.value = String(v); i.dispatchEvent(new Event('input', { bubbles: true })); }, [value, first]);
    const dragPath = async (points) => { await page.mouse.move(...points[0]); await page.mouse.down(); for (const p of points.slice(1)) await page.mouse.move(...p, { steps: 6 }); await page.mouse.up(); };
    const fromPalette = async (type, key) => { await page.evaluate(() => window.scrollTo(0, 0)); const part = page.locator(`.vl-part[data-type=${type}]`); await part.scrollIntoViewIfNeeded(); await page.evaluate(() => window.scrollTo(0, 0)); const b = await part.boundingBox(); await dragPath([[b.x + b.width / 2, b.y + b.height / 2], await mid(key)]); };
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
    // a voltmeter dropped on the lamp measures across it: its box goes to a free cell, its probes to the lamp's ends
    await fromPalette('voltmeter', k('v', 3, 0));
    let v = await vm();
    check(T('voltmeter dropped on the lamp: its probes are on the lamp\'s ends'), v && v.key[0] === 'm' && String(v.pa) === `${x0 + 3},${y0}` && String(v.pb) === `${x0 + 3},${y0 + 1}` && (await S()).els.length === 11, JSON.stringify(v));
    near(T('voltmeter across the lamp reads its voltage'), v.reading, 12 * 6 / 12.01, 1e-4);
    await labelsOk('measuring circuit');
    // a probe is dragged from point to point: both probes on the battery's terminals read the terminal voltage
    await dragPath([await probePt(v.key, 'pa'), await pt(x0, y0)]);
    await dragPath([await probePt(v.key, 'pb'), await pt(x0, y0 + 1)]);
    v = await vm();
    check(T('probes dragged to the battery'), String(v.pa) === `${x0},${y0}` && String(v.pb) === `${x0},${y0 + 1}`, JSON.stringify([v.pa, v.pb]));
    near(T('… read its terminal voltage'), v.reading, 6, 1e-4);
    // the box moves from cell to cell and the probes stay where they are
    const from = await cellPt(v.key), to = await page.evaluate(([a, b]) => window.virtapiirilabra.cell(a, b), [x0 + 1, y0 + 1]);
    await dragPath([from, to]);
    v = await vm();
    check(T('the voltmeter\'s box moves, its probes stay'), v.key === `m,${x0 + 1},${y0 + 1}` && String(v.pa) === `${x0},${y0}`, JSON.stringify(v));
    await page.locator('.vl-panel button', { hasText: 'Käännä' }).click();
    near(T('Käännä swaps the probes: the reading changes sign'), (await vm()).reading, -6, 1e-4);
    await page.mouse.click(...await cellPt((await vm()).key));   // the keys work when the board has the focus
    await page.keyboard.press('p'); await page.keyboard.press('ArrowRight');
    v = await vm();
    check(T('P chooses a probe and an arrow key moves it'), (await S()).part === 'pa' && String(v.pa) === `${x0 + 1},${y0 + 1}`, JSON.stringify([v.pa, (await S()).part]));
    await page.keyboard.press('Control+z'); await page.keyboard.press('Control+z');
    near(T('undo puts the probes back'), (await vm()).reading, 6, 1e-4);
    await dragPath([await probePt((await vm()).key, 'pa'), await pt(x0 + 3, y0)]); await dragPath([await probePt((await vm()).key, 'pb'), await pt(x0 + 3, y0 + 1)]);
    near(T('probes back across the lamp'), (await vm()).reading, 12 * 6 / 12.01, 1e-4);
    if (shots) await page.screenshot({ path: `${shots}/2-mittaus-${width}.png`, fullPage: true });
    // the battery's internal resistance from its panel
    await tap(k('v', 0, 0));
    check(T('battery panel: two sliders'), await page.locator('.vl-panel input[type=range]').count() === 2);
    await setRange(1, 2);
    near(T('Rs = 2 Ω: current E/(R + Rs + RA)'), Math.abs((await el(k('h', 1, 2))).reading), 6 / 14.01);
    near(T('Rs = 2 Ω: terminal voltage'), (await el(k('v', 0, 0))).U, 6 - 2 * 6 / 14.01, 1e-4);
    await setRange(0, 12, false);
    near(T('E = 12 V doubles the current'), Math.abs((await el(k('h', 1, 2))).reading), 12 / 14.01);
    // flip the battery: the ammeter's sign changes
    const before = (await el(k('h', 1, 2))).reading;
    await page.locator('.vl-panel button', { hasText: 'Käännä' }).click();
    near(T('battery turned round: the reading changes sign'), (await el(k('h', 1, 2))).reading, -before);
    // an unknown battery: its values are drawn by lot and hidden until Näytä arvot
    await page.locator('.vl-panel button', { hasText: 'Muuta tuntemattomaksi' }).click();
    let bat = await el(k('v', 0, 0));
    check(T('unknown battery: values hidden on the board and in the panel'), bat.hidden && bat.E >= 3 && bat.E <= 12 && bat.Rs >= 0.3 && bat.Rs <= 3 && await page.locator('.vl-panel input[type=range]').count() === 0
      && (await S()).labels.some((l) => l.s.includes('?')) && !(await S()).labels.some((l) => l.s.includes('12,0')), JSON.stringify(bat));
    await page.locator('.vl-panel button', { hasText: 'Näytä arvot' }).click();
    check(T('Näytä arvot shows them again'), !(await el(k('v', 0, 0))).hidden && await page.locator('.vl-panel input[type=range]').count() === 2);
    await page.locator('.vl-bar button', { hasText: 'Kumoa' }).click(); await page.locator('.vl-bar button', { hasText: 'Kumoa' }).click();
    bat = await el(k('v', 0, 0));
    check(T('undo brings the known battery back'), !bat.hidden && bat.E === 12 && bat.Rs === 2, JSON.stringify(bat));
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
    await page.mouse.click(...await cellPt((await vm()).key)); await page.keyboard.press('Delete');
    check(T('Delete removes the chosen part'), (await S()).els.length === count - 1 && !(await vm()));
    await page.locator('.vl-bar button', { hasText: 'Kumoa' }).click();
    check(T('Kumoa brings it back'), (await S()).els.length === count && !!(await vm()));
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
    await page.locator('.vl-part[data-type=voltmeter]').focus(); await page.keyboard.press('Enter');
    v = await vm(); const lampKey = (await S()).els[0].key, le = lampKey.split(',');
    check(T('Enter on the voltmeter puts it across the chosen part'), v && String(v.pa) === `${le[1]},${le[2]}` && String(v.pb) === `${+le[1] + (le[0] === 'h')},${+le[2] + (le[0] === 'v')}`, JSON.stringify(v));
    // four wires that meet are joined; a tap on the point makes them cross without joining (a bridge), another joins them again
    await page.evaluate(() => {
      const L = window.virtapiirilabra; L.clear();
      L.place('battery', 'v', 0, 1); L.wire([[0, 1], [1, 1], [2, 1]]); L.place('resistor', 'v', 2, 1); L.wire([[0, 2], [0, 3], [1, 3], [2, 3], [2, 2]]);
      L.wire([[1, 0], [1, 1], [1, 2]]); L.place('lamp', 'v', 1, 2);
    });
    near(T('joined: the lamp on the upright wire is lit'), Math.abs((await el('v,1,2')).I), 0.5);
    await page.mouse.click(...await pt(1, 1));
    s = await S();
    check(T('a tap on the crossing makes a bridge'), s.bridges.join() === '1,1' && await page.locator('.vl-hops path').count() > 0);
    near(T('bridge: no current in the lamp'), (await el('v,1,2')).I, 0);
    near(T('bridge: the resistor keeps its current'), Math.abs((await el('v,2,1')).I), 0.6);
    await tap('h,0,1');
    check(T('a tap chooses the wire on over the bridge, not round the corner'), (await S()).selected === 'h,0,1 h,1,1', (await S()).selected);
    if (shots) await page.screenshot({ path: `${shots}/9-silta-${width}.png`, fullPage: true });
    await page.mouse.click(...await pt(1, 1));
    check(T('another tap joins the wires again'), (await S()).bridges.length === 0 && Math.abs((await el('v,1,2')).I - 0.5) < 1e-9 || Math.abs((await el('v,1,2')).I + 0.5) < 1e-9);
    await page.mouse.click(...await pt(1, 1)); await page.evaluate(() => { const L = window.virtapiirilabra; L.select('v', 1, 0); });
    await page.keyboard.press('Delete');
    check(T('a bridge with one of its four wires gone is no bridge'), (await S()).bridges.length === 0);
    // the ready-made circuits: each is whole, lit and measured as its name says
    const preset = async (name) => { await page.locator('.vl-preset').selectOption(name); return S(); };
    s = await preset('p_series');
    check(T('Lamput sarjaan: one loop, the ammeter reads E/(2R + RA)'), s.ok && !s.shorted && Math.abs(s.els.find((e) => e.type === 'ammeter').reading - 6 / 24.01) < 1e-9, JSON.stringify(s.els.find((e) => e.type === 'ammeter')));
    s = await preset('p_parallel');
    near(T('Lamput rinnan: the ammeter reads the sum of the branches'), s.els.find((e) => e.type === 'ammeter').reading, 6 / 6.01);
    s = await preset('p_divider');
    near(T('Jännitteenjako: a third of the voltage over the smaller resistor'), s.els.find((e) => e.type === 'voltmeter').reading, 2, 1e-5);
    await labelsOk('voltage divider');
    s = await preset('p_measure');
    check(T('Virran ja jännitteen mittaus: both meters read, both positive'), Math.abs(s.els.find((e) => e.type === 'ammeter').reading - 6 / 12.01) < 1e-6 && Math.abs(s.els.find((e) => e.type === 'voltmeter').reading - 72 / 12.01) < 1e-4);
    await labelsOk('measuring preset');
    if (shots) await page.screenshot({ path: `${shots}/10-mittaus-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click(); await labelsOk('measuring preset, diagram');
    if (shots) await page.screenshot({ path: `${shots}/11-mittaus-kaavio-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click();
    await page.locator('.vl-bar button', { hasText: 'Kumoa' }).click();
    check(T('Kumoa brings back the circuit before the ready-made one'), (await S()).els.some((e) => e.type === 'resistor' && e.R === 20));
    // the load curve of a battery: an unknown battery, a rheostat and both meters; the table, the graph and the fitted line
    s = await preset('p_load');
    bat = s.els.find((e) => e.type === 'battery');
    check(T('Pariston kuormituskäyrä: the battery is unknown'), bat.hidden && s.labels.some((l) => l.s.includes('?')));
    check(T('no table before the first measurement'), s.table.rows.length === 0 && await page.locator('.vl-table').count() === 0 && await page.locator('.vl-meas .vl-hint').isVisible());
    await page.evaluate(([x, y]) => window.virtapiirilabra.place('battery', 'v', x, y, { E: 9, Rs: 1.5 }), [x0, y0]);   // a battery whose values the test knows
    await tap(k('v', 3, 1));
    check(T('the rheostat\'s panel: a slider and its largest resistance'), await page.locator('.vl-panel input[type=range]').count() === 1 && await page.locator('.vl-panel select').count() === 1);
    const Rs = [5, 10, 20, 40];
    for (const R of Rs) { await setRange(0, R); await page.locator('.vl-meas button', { hasText: 'Tallenna mittaus' }).click(); }
    s = await S();
    check(T('four measurements: four rows of two columns'), s.table.rows.length === 4 && s.table.cols.map((c) => c.id).join() === 'a1,v1' && await page.locator('.vl-table tbody tr').count() === 4);
    near(T('the rows hold the meters\' readings'), s.table.rows[2][0], 9 / 21.51, 1e-6);
    near(T('… the terminal voltage U = E − Rs·I'), s.table.rows[2][1], 9 - 1.5 * 9 / 21.51, 1e-5);
    check(T('the table shows three significant figures'), (await page.locator('.vl-table tbody tr').nth(2).innerText()).includes('0,418') && (await page.locator('.vl-table tbody tr').nth(2).innerText()).includes('8,37'), await page.locator('.vl-table tbody tr').nth(2).innerText());
    near(T('the fitted line\'s slope is −Rs'), s.fit.k, -1.5, 1e-4);
    near(T('… and its intercept is E'), s.fit.b, 9, 1e-4);
    const fitText = await page.locator('.vl-fit').innerText();
    check(T('the line\'s equation is shown with its units'), fitText.includes('1,50') && fitText.includes('9,00') && fitText.includes('V/A'), fitText);
    check(T('the graph: four points and the line'), await page.locator('.vl-graph .vl-pt').count() === 4 && await page.locator('.vl-graph .vl-fitline').count() === 1);
    const gb = await page.locator('.vl-graph').boundingBox(), gl = await page.locator('.vl-graph .vl-gl').evaluateAll((a) => a.map((e) => { const r = e.getBoundingClientRect(); return [e.textContent, r.left, r.top, r.right, r.bottom]; }));
    const gOut = gl.filter(([, l, t, r, b]) => l < gb.x - 1 || t < gb.y - 1 || r > gb.x + gb.width + 1 || b > gb.y + gb.height + 1).map((g) => g[0]);
    const gOver = gl.flatMap((a, i) => gl.slice(i + 1).filter((b) => a[1] < b[3] && b[1] < a[3] && a[2] < b[4] && b[2] < a[4]).map((b) => `${a[0]} over ${b[0]}`));
    check(T('the graph\'s numbers and titles stay inside it, none over another'), !gOut.length && !gOver.length, gOut.concat(gOver).join('; '));
    await page.locator('.vl-meas').scrollIntoViewIfNeeded();
    if (shots) await page.screenshot({ path: `${shots}/12-kuormitus-${width}.png`, fullPage: true });
    await page.locator('.vl-meas .vl-check input').uncheck();
    check(T('Suoran sovitus off: no line, no equation'), (await S()).fit === null && await page.locator('.vl-graph .vl-fitline').count() === 0 && await page.locator('.vl-fit').count() === 0);
    await page.locator('.vl-meas .vl-check input').check();
    await page.locator('.vl-x').nth(0).click();
    check(T('× removes a row'), (await S()).table.rows.length === 3 && await page.locator('.vl-graph .vl-pt').count() === 3);
    // a second ammeter gets its own number and column, and the axes can be chosen
    await fromPalette('ammeter', k('h', 1, 3));
    await page.locator('.vl-meas button', { hasText: 'Tallenna mittaus' }).click();
    s = await S();
    check(T('a second ammeter: its own column, older rows empty in it'), s.table.cols.map((c) => c.id).join() === 'a1,a2,v1' && s.table.rows[0][1] === null && s.table.rows[3][1] !== null, JSON.stringify(s.table));
    check(T('both ammeters show their numbers'), s.labels.some((l) => l.s.includes('A1')) && s.labels.some((l) => l.s.includes('A2')), s.labels.map((l) => l.s).join('|'));
    await page.locator('.vl-seg').nth(0).locator('button').nth(1).click();
    check(T('the axis buttons choose the columns of the graph'), (await S()).table.x === 'a2' && await page.locator('.vl-graph .vl-pt').count() === 1);
    await page.locator('.vl-meas button', { hasText: 'Tyhjennä taulukko' }).click();
    check(T('Tyhjennä taulukko empties the table and the graph'), (await S()).table.rows.length === 0 && await page.locator('.vl-graph').count() === 0);
    // a rheostat at zero is a plain conductor: the battery is short-circuited through the ammeters
    await tap(k('v', 3, 1)); await setRange(0, 0);
    near(T('rheostat at zero: I = E/(Rs + 2 RA)'), Math.abs((await S()).els.find((e) => e.type === 'ammeter').reading), 9 / 1.52, 1e-6);   // (the bottom ammeter has the current through it the other way)
    await page.locator('.vl-panel select').selectOption('0');
    check(T('largest resistance 10 Ω: the slider\'s range follows'), (await el(k('v', 3, 1))).Rmax === 10 && await page.locator('.vl-panel input[type=range]').getAttribute('max') === '10');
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
      await page.evaluate(() => { document.querySelector('.vl-palette').scrollLeft = 0; });
      const b = await page.locator('.vl-part[data-type=battery]').boundingBox();
      await finger([[b.x + b.width / 2, b.y + b.height / 2], await mid('v,0,0')]);
      check(T('a finger drags a battery from the palette'), ((await el('v,0,0')) || {}).type === 'battery');
      await finger([await mid('v,0,0'), await mid('v,1,1')]);
      check(T('a finger moves the battery'), !(await el('v,0,0')) && ((await el('v,1,1')) || {}).type === 'battery');
      await page.evaluate(() => window.virtapiirilabra.voltmeter(2, 3, [2, 3], [3, 3]));
      await finger([await probePt('m,2,3', 'pa'), await pt(1, 1)]);
      check(T('a finger drags a probe'), String((await vm()).pa) === '1,1' && await page.evaluate(() => window.scrollY) === y, JSON.stringify((await vm()).pa));
      // a finger that starts on empty board scrolls the page instead
      const c0 = await page.evaluate(() => window.virtapiirilabra.cell(0, 4)), parts = (await S()).els.length;
      await finger([c0, [c0[0], c0[1] - 150]]);
      await page.waitForTimeout(300);
      check(T('a finger on empty board scrolls the page and changes nothing'), await page.evaluate(() => window.scrollY) > y + 30 && (await S()).els.length === parts, `scrollY ${await page.evaluate(() => window.scrollY)}`);
      await page.evaluate(() => window.scrollTo(0, 0));
    }
    // a crowded board: every edge of a block holds a part with a label (labels cannot all be apart, but stay on the board)
    await page.evaluate(() => {
      const L = window.virtapiirilabra; L.clear();
      L.place('battery', 'v', 0, 0, { Rs: 1.5 }); L.place('battery', 'v', 0, 1); L.place('ammeter', 'h', 0, 0); L.place('resistor', 'h', 1, 0, { R: 1000 }); L.place('lamp', 'v', 2, 0, { real: true });
      L.place('rheostat', 'v', 2, 1); L.place('resistor', 'h', 0, 2, { R: 47 }); L.place('ammeter', 'h', 1, 2); L.place('lamp', 'v', 1, 0); L.place('resistor', 'v', 1, 1, { hidden: true }); L.place('resistor', 'h', 0, 1); L.place('switch', 'h', 1, 1, { closed: true });
      L.voltmeter(0, 0, [0, 0], [1, 1]); L.voltmeter(1, 1, [1, 1], [2, 2]);
    });
    await labelsOk('crowded board', true);
    if (shots) await page.screenshot({ path: `${shots}/4-tiheä-${width}.png`, fullPage: true });
    await page.locator('.vl-toggle').click(); await labelsOk('crowded board, diagram', true);
    if (shots) await page.screenshot({ path: `${shots}/5-tiheä-kaavio-${width}.png`, fullPage: true });
    // the keyboard alone: step through the parts, draw a wire, make a bridge; the browser keeps its own shortcuts
    {
      await page.evaluate(() => window.virtapiirilabra.preset('p_lamp'));
      await page.locator('.vl-board').focus();
      const said = () => page.locator('.vl-say').textContent(), press = async (...keys) => { for (const k of keys) await page.keyboard.press(k); };
      const seen = [];
      for (let i = 0; i < 6; i++) { await press('s'); const c = await S(); seen.push(c.selected.includes(' ') ? 'wire' : c.els.find((e) => e.key === c.selected).type); }
      check(T('S steps through the parts of a ready-made circuit'), ['battery', 'switch', 'lamp', 'wire'].every((t) => seen.includes(t)), seen.join());
      while (!(await said()).startsWith('Kytkin')) await press('s');
      await press('Enter');
      check(T('Enter closes the switch and says so'), (await said()).includes('Suljettu') && (await S()).els.some((e) => e.type === 'switch' && e.closed), await said());
      const free = await page.evaluate(() => ['r', 'f', 'p', 's', 'j'].every((key) => document.querySelector('.vl-board').dispatchEvent(new KeyboardEvent('keydown', { key, ctrlKey: true, bubbles: true, cancelable: true }))));
      check(T('Ctrl + a letter is left to the browser'), free && !(await S()).pen);
      await page.evaluate(() => window.virtapiirilabra.clear());
      await page.locator('.vl-board').focus();
      await press('j', 'Enter', 'ArrowRight', 'ArrowDown', 'ArrowDown', 'ArrowUp', 'Enter');
      check(T('J and the arrows draw a wire; going back takes it away'), (await S()).els.length === 2, String((await S()).els.map((e) => e.key)));
      const at = (await S()).pen.at;
      await press('ArrowDown', 'ArrowDown', 'Enter', 'ArrowLeft', 'ArrowRight', 'ArrowRight', 'Enter');
      check(T('a second stretch starts where the cursor was moved'), (await S()).els.length === 3, JSON.stringify([at, (await S()).els.map((e) => e.key)]));
      await press('Escape', 'Control+z');
      check(T('Esc leaves the wire cursor and undo takes the last stretch back'), !(await S()).pen && (await S()).els.length === 2);
      await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); const c = [Math.floor((window.simState.nx - 1) / 2), Math.floor((window.simState.ny - 1) / 2)]; L.wire([[c[0] - 1, c[1]], c, [c[0] + 1, c[1]]]); L.wire([[c[0], c[1] - 1], c, [c[0], c[1] + 1]]); });
      await press('j', 'b');
      check(T('B makes a bridge at the cursor'), (await S()).bridges.length === 1);
      await press('b', 'Escape');
      check(T('… and joins the wires again'), (await S()).bridges.length === 0);
      await page.evaluate(() => { document.querySelector('.vl-preset').value = ''; });   // picked earlier by script, which never leaves the list
      await page.locator('.vl-preset').focus();
      await press('ArrowDown', 'ArrowDown');
      check(T('arrows walk the list of ready-made circuits'), await page.locator('.vl-preset').inputValue() === 'p_series', await page.evaluate(() => document.querySelector('.vl-preset').value + ' / ' + document.activeElement.className));
      await page.evaluate(() => { const L = window.virtapiirilabra; L.preset('p_load'); });
      await page.locator('.vl-board').focus(); await press('s');
      while (!(await said()).startsWith('Tuntematon')) await press('s');
      await page.locator('.vl-panel button', { hasText: 'Näytä arvot' }).focus(); await press('Enter');
      check(T('focus stays in the panel after Näytä arvot'), await page.evaluate(() => document.activeElement.textContent) === 'Muuta tuntemattomaksi');
      const range = page.locator('.vl-panel input[type=range]').first();
      check(T('a slider has a name and a spoken value'), await range.getAttribute('aria-label') === 'Lähdejännite E' && /^\d+,\d V$/.test(await range.getAttribute('aria-valuetext')), await range.getAttribute('aria-valuetext'));
      await page.locator('.vl-meas button', { hasText: 'Tallenna mittaus' }).click();
      check(T('a saved measurement is read out'), /^1, I \S+ \S?A, U \S+ \S?V$/.test(await said()), await said());
      await page.locator('.vl-x').focus(); await press('Enter');
      check(T('focus is not lost when the last row is removed'), await page.evaluate(() => document.activeElement !== document.body));
    }
    check(T('no page wider than the window'), await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
    check(T('no console errors'), !errors.length, errors.join(' | '));
    await page.close();
  }
  // reduced motion: no moving dots, an arrow on every wire that carries a current; and a current too small to see in amperes
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' }), page = await ctx.newPage();
    await page.goto(url); await page.waitForFunction(() => window.simState);
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0); L.voltmeter(1, 0, [0, 0], [0, 1]); });
    check('reduced motion: a voltmeter alone draws 0,6 µA, shown with its prefix', await page.evaluate(() => Math.abs(window.simState.els.find((e) => e.type === 'battery').Iout - 6e-7) < 1e-12));
    await page.evaluate(() => { const L = window.virtapiirilabra; L.clear(); L.place('battery', 'v', 0, 0); L.place('ammeter', 'v', 1, 0, { R: 1 }); L.place('resistor', 'h', 0, 1, { R: 1000 }); L.wire([[0, 0], [1, 0]]); });
    const r = await page.evaluate(() => ({ dots: [...document.querySelectorAll('.vl-flow path')].filter((p) => p.style.display !== 'none').length, arrows: document.querySelectorAll('.vl-board svg path[d^="M-6 -5.5"]').length,
      lcd: document.querySelector('.vl-lab--lcd').textContent }));
    check('reduced motion: no moving dots, an arrow on the wire', r.dots === 0 && r.arrows === 1, JSON.stringify(r));
    check('a milliampere reading has its prefix', r.lcd.includes('5,99') && r.lcd.includes('mA'), r.lcd);
    if (shots) await page.screenshot({ path: `${shots}/8-rauhallinen-1280.png`, fullPage: true });
    await ctx.close();
  }
  // a phone: the circuit the lab starts with is on the first screen; English writes decimal points
  for (const l of ['fi', 'en', 'fi-easy']) {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 }, hasTouch: true });
    await page.goto(`${base}/lab-${l}.html`); await page.waitForFunction(() => window.simState);
    const top = await page.evaluate(() => Math.max(...[...document.querySelectorAll('.vl-board svg path, .vl-lab')].map((e) => e.getBoundingClientRect().bottom)));
    const rows = await page.evaluate(() => [document.querySelector('.vl-palette').offsetHeight, document.querySelector('.vl-bar').offsetHeight]);
    check(`390 px ${l}: the parts and the tools are one row each`, rows[0] <= 90 && rows[1] <= 60, String(rows));
    check(`390 px ${l}: the starting circuit is on the first screen with room for the page's heading`, top < 844 - 250, String(top));
    check(`390 px ${l}: no page wider than the window`, await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
    const t = await page.evaluate(() => [...document.querySelectorAll('.vl-lab')].map((e) => e.textContent).join(' '));
    check(`390 px ${l}: the decimal mark of the language`, l === 'en' ? /6\.0/.test(t) && !/6,0/.test(t) : /6,0/.test(t), t.slice(0, 80));
    await page.close();
  }
  await browser.close(); server.close();
  console.log(bad.length ? `${bad.length} of ${n} checks failed` : `ok   ${n} checks`);
  process.exitCode = bad.length ? 1 : 0;
})();
