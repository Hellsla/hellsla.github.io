// Virtapiirilabra: a free DC circuit builder. The board is a grid of points; a component sits on the edge between two
// neighbouring points and a wire is drawn along the edges from point to point, so the same circuit is a picture of
// real parts in one view and a circuit diagram of IEC symbols in the other (the Kytkentäkaavio button). The physics is
// model.js (CircuitModel.solve), which is solved again after every change; this file only builds, draws and edits.
//   - drag a component from the palette to an edge (onto a wire: it takes the wire's place, as a meter put in series)
//   - drag from a point to draw a wire along the grid; going back over the wire just drawn takes it away
//   - drag a component to move it, tap it to choose it (a switch also opens or closes); the panel sets its values
//   - a meter shows its own reading beside it; nothing else is measured for the student
//   - the voltmeter stands in a cell of the grid and has two leads whose probes are dragged to any two points
//   - a tap on a point where four wires meet makes them cross without joining (a bridge), and joins them again
//   - Tallenna mittaus writes the meters' readings to a table; two of its columns make a graph with a fitted line
// Every text comes from the strings block (__('key')); every label on the board is LaTeX (KaTeX) in a layer over the
// SVG. window.simState carries the circuit, the solution and the label boxes for the tests.
(() => {
  'use strict';
  const M = window.CircuitModel, mount = document.getElementById('virtapiirilabra');
  if (!M || !mount) return;

  // ---------- texts and numbers ----------
  let page = {};
  try { page = JSON.parse(document.getElementById('fl-strings').textContent); } catch (e) { page = {}; }
  const STR = page.sim || {}, DEC = ((page.format || {}).decimal || ',') === ',' ? '{,}' : '.';
  const fillStr = (s, v) => s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && Object.prototype.hasOwnProperty.call(v, n) ? String(v[n]) : m));
  const __ = (k, v) => (typeof STR[k] === 'string' ? fillStr(STR[k], v) : k);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const texCache = new Map();
  function tex(src) {
    if (!texCache.has(src)) {
      let out;
      try { out = window.katex.renderToString(src, { throwOnError: false }); } catch (e) { out = esc(src); }
      if (texCache.size > 600) texCache.delete(texCache.keys().next().value);
      texCache.set(src, out);
    }
    return texCache.get(src);
  }
  const rich = (s) => s.split(/(\$[^$]*\$)/).map((part) => (part.length > 1 && part[0] === '$' ? tex(part.slice(1, -1)) : esc(part))).join('');
  const plain = (s) => s.replace(/\$[^$]*\$/g, '').replace(/\s+/g, ' ').trim();
  const num = (x, d) => x.toFixed(d).replace('.', DEC);
  const unitTex = (prefix, unit) => (unit === 'Ω' ? (prefix ? `\\text{${prefix}}\\Omega` : '\\Omega') : `\\text{${prefix}${unit}}`);
  // three significant figures with an SI prefix: 0,375 A is 375 mA, 4,5 V is 4,50 V
  function eng(x, unit) {
    if (!Number.isFinite(x)) return null;
    const ax = Math.abs(x);
    if (ax < 5e-10) return `0${DEC}00\\,${unitTex('', unit)}`;
    const P = [[1e6, 'M'], [1e3, 'k'], [1, ''], [1e-3, 'm'], [1e-6, 'µ'], [1e-9, 'n']];
    let i = P.findIndex(([f]) => ax >= f * 0.9995);
    if (i < 0) i = P.length - 1;
    const m = x / P[i][0], am = Math.abs(m);
    return `${num(m, am >= 99.95 ? 0 : am >= 9.995 ? 1 : 2)}\\,${unitTex(P[i][1], unit)}`;
  }

  // a plain number with n significant figures (the table and the fitted line): 0,500 · 12,3 · 5,99 · 10^{-3}
  function sig(x, n = 3) {
    if (!Number.isFinite(x)) return null;
    const ax = Math.abs(x);
    if (ax < 5e-13) return '0';
    let e = Math.floor(Math.log10(ax));
    if (e < -3 || e >= 6) {
      let m = (x / 10 ** e).toFixed(n - 1);
      if (Math.abs(+m) >= 10) { e++; m = (x / 10 ** e).toFixed(n - 1); }
      return `${m.replace('.', DEC)} \\cdot 10^{${e}}`;
    }
    let t = x.toFixed(Math.max(0, n - 1 - e));
    const e2 = Math.floor(Math.log10(Math.abs(+t)));
    if (e2 > e) t = x.toFixed(Math.max(0, n - 1 - e2));
    return t.replace('.', DEC);
  }

  // ---------- the parts ----------
  const TYPES = ['battery', 'resistor', 'rheostat', 'lamp', 'switch', 'ammeter', 'voltmeter'];
  const DEFAULTS = { battery: { E: 6, Rs: 0 }, resistor: { R: 10 }, rheostat: { R: 50, Rmax: 100 }, lamp: { R: 12, Un: 6, real: false }, switch: { closed: false },
                     ammeter: { R: 0.01 }, voltmeter: { R: 1e7 }, wire: {} };
  const R_STEPS = [];
  for (let r = 1; r <= 20; r++) R_STEPS.push(r);
  for (let r = 25; r <= 100; r += 5) R_STEPS.push(r);
  R_STEPS.push(120, 150, 180, 200, 250, 300, 400, 500, 600, 800, 1000);
  const RA_STEPS = [0.001, 0.01, 0.1, 1].map((r) => [r, `${String(r).replace('.', DEC)}\\,\\Omega`]);
  const RMAX_STEPS = [[10, '10\\,\\Omega'], [100, '100\\,\\Omega'], [1000, '1\\,\\text{k}\\Omega']];
  const RV_STEPS = [[1e4, '10\\,\\text{k}\\Omega'], [1e5, '100\\,\\text{k}\\Omega'], [1e6, '1\\,\\text{M}\\Omega'], [1e7, '10\\,\\text{M}\\Omega']];
  // figure palette (templates/site.css): one meaning per colour
  const INK = '#1f2933', MUTED = '#6b7480', LINE = '#c9c2b2', PAPER = '#fffdf8', METAL = '#8a96a3', STEEL = '#5b6675', CURR = '#7048e8',
        HOT = '#c92a2a', HEAT = '#e8590c', SAND = '#f1dfb5', SAND_D = '#a97a35', ACCENT = '#1a4d2e', DARK = '#2f3a47', DATA = '#1971c2';
  const BAND = [INK, '#7b4a23', HOT, HEAT, '#f2c200', '#2f9e44', '#1971c2', CURR, METAL, '#ffffff'];
  const mix = (c1, c2, t) => {
    const a = parseInt(c1.slice(1), 16), b = parseInt(c2.slice(1), 16), f = (s) => Math.round(((a >> s) & 255) + (((b >> s) & 255) - ((a >> s) & 255)) * t);
    return `rgb(${f(16)},${f(8)},${f(0)})`;
  };
  // half length and half width of a part's body in the picture [0] and in the diagram [1], in hundredths of a cell
  const HALF = [{ battery: [32, 15], resistor: [25, 10], rheostat: [28, 18], lamp: [18, 18], switch: [27, 16], ammeter: [40, 20], voltmeter: [40, 20] },
                { battery: [7, 16], resistor: [24, 10], rheostat: [24, 16], lamp: [15, 15], switch: [16, 14], ammeter: [16, 16], voltmeter: [16, 16] }];
  const BADGE = [-39, -19];        // the letter badge of a meter in the picture, from the middle of its box
  const isMeter = (el) => el.type === 'ammeter' || el.type === 'voltmeter';
  const multi = { ammeter: false, voltmeter: false };   // several meters of a kind: each shows its number (A_1, A_2)
  const idx = (el) => (multi[el.type] ? el.n || 1 : 0);
  const GROW = 1.2;                // a part is drawn this much larger than its frame, about the middle of its edge
  const grown = (t) => 50 + (t - 50) * GROW;
  // the stretches of the edge (0–100) that are plain wire; the rest is the part itself
  const leads = (el, kaavio) => (el.type === 'switch' ? (kaavio ? [[0, grown(36)], [grown(64), 100]] : [[0, grown(34)], [grown(66), 100]])
    : el.type === 'battery' && kaavio ? [[0, grown(45)], [grown(56.5), 100]] : [[0, 100]]);

  // a part's body in its own frame: terminal a at (0,0), terminal b at (100,0); ang is the frame's rotation on the board
  function body(el, r, kaavio, ang, icon) {
    const upright = (x, y, inner) => `<g transform="translate(${x} ${y}) rotate(${-ang})">${inner}</g>`;
    const warn = r.short ? `<rect x="10" y="-23" width="80" height="46" rx="9" fill="none" stroke="${HOT}" stroke-width="2.5" stroke-dasharray="6 4"/>` : '';
    if (kaavio) {
      const plus = (x) => `<path d="M${x - 3.5} -15h7M${x} -18.5v7" stroke="${INK}" stroke-width="1.5" fill="none"/>`;
      switch (el.type) {
        case 'battery': return `${warn}<rect x="46" y="-9" width="6" height="18" fill="${PAPER}"/><path d="M46 -15V15" stroke="${INK}" stroke-width="2"/><path d="M54 -8V8" stroke="${INK}" stroke-width="5"/>${plus(36)}`;
        case 'resistor': return `<rect x="27" y="-9" width="46" height="18" fill="${PAPER}" stroke="${INK}" stroke-width="2"/>`;
        case 'rheostat': return `<rect x="27" y="-9" width="46" height="18" fill="${PAPER}" stroke="${INK}" stroke-width="2"/><path d="M32 15L66 -12.5" stroke="${INK}" stroke-width="2"/><path d="M71 -16.5L67.4 -8.8L62.7 -14.6Z" fill="${INK}"/>`;
        case 'lamp': return `<circle cx="50" cy="0" r="14" fill="${PAPER}" stroke="${INK}" stroke-width="2"/><path d="M40.1 -9.9L59.9 9.9M40.1 9.9L59.9 -9.9" stroke="${INK}" stroke-width="2"/>`;
        case 'switch': return `<path d="${el.closed ? 'M36 0H64' : 'M36 0L61 -13'}" stroke="${INK}" stroke-width="2" stroke-linecap="round"/><circle cx="36" cy="0" r="2.8" fill="${INK}"/><circle cx="64" cy="0" r="2.8" fill="${INK}"/>`;
        default: return `<circle cx="50" cy="0" r="15" fill="${PAPER}" stroke="${INK}" stroke-width="2"/>${el.type === 'ammeter' ? plus(28) : ''}`;
      }
    }
    switch (el.type) {
      case 'battery':
        return `${warn}<rect x="18.5" y="-6" width="7" height="12" rx="1.5" fill="${METAL}" stroke="${STEEL}" stroke-width="1"/>`
          + `<rect x="24" y="-14" width="56" height="28" rx="5" fill="url(#vl-batt)" stroke="${INK}" stroke-width="1.2"/>`
          + `<path d="M30.5 0h8M34.5 -4v8" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`
          + upright(69, 0, `<path d="M-4 0h8" stroke="${PAPER}" stroke-width="2.2" stroke-linecap="round"/>`);
      case 'resistor': {
        const [m, e] = el.R.toExponential(1).split('e'), d1 = +m[0], d2 = +m[2], k = +e - 1;
        const bands = [BAND[d1], BAND[d2], k === -1 ? '#c9a227' : BAND[k]];
        return `<rect x="26" y="-9" width="48" height="18" rx="6" fill="${SAND}" stroke="${SAND_D}" stroke-width="1.2"/>`
          + (el.hidden ? '' : bands.map((c, i) => `<rect x="${34 + 7 * i}" y="-8.4" width="4" height="16.8" fill="${c}"/>`).join('')
          + `<rect x="63" y="-8.4" width="4" height="16.8" fill="#c9a227"/>`);
      }
      case 'rheostat': {
        // a wound resistor with a sliding contact on a rail: the contact's place shows the share of the winding in use
        const kx = 31 + 38 * (el.Rmax ? Math.max(0, Math.min(1, el.R / el.Rmax)) : 0);
        let turns = '';
        for (let x = 30; x <= 70; x += 4) turns += `M${x} -5V9`;
        return `<rect x="22" y="-15" width="4" height="26" rx="1" fill="${STEEL}"/><rect x="74" y="-15" width="4" height="26" rx="1" fill="${STEEL}"/>`
          + `<path d="M24 -12H76" stroke="${METAL}" stroke-width="2.4"/>`
          + `<rect x="27" y="-6" width="46" height="16" rx="3" fill="${SAND}" stroke="${SAND_D}" stroke-width="1.2"/><path d="${turns}" stroke="${SAND_D}" stroke-width="1"/>`
          + `<path d="M${kx} -11V-5" stroke="${INK}" stroke-width="2"/><rect x="${kx - 4.5}" y="-17.5" width="9" height="9" rx="2" fill="${INK}"/>`;
      }
      case 'lamp': {
        const b = Number.isFinite(r.bright) ? Math.max(0, r.bright) : 0, v = Math.min(1.3, Math.sqrt(b)), lit = b > 0.004;
        return (lit ? `<circle cx="50" cy="0" r="${(18 + 24 * v).toFixed(1)}" fill="#ffc94d" opacity="${(0.12 + 0.3 * Math.min(1, v)).toFixed(2)}"/>` : '')
          + `<circle cx="50" cy="0" r="17" fill="${mix('#eef5f9', '#ffe08a', Math.min(1, v))}" stroke="${METAL}" stroke-width="1.3"/>`
          + `<path d="M33 0H42L45 -6L48 5L52 -5L55 6L58 0H67" fill="none" stroke="${lit ? mix('#b8622d', HEAT, Math.min(1, v)) : INK}" stroke-width="1.8" stroke-linejoin="round"/>`;
      }
      case 'switch':
        return `<rect x="24" y="-8" width="52" height="16" rx="5" fill="#ece6d6" stroke="${LINE}" stroke-width="1.2"/>`
          + `<path d="${el.closed ? 'M34 0H66' : 'M34 0L60 -15'}" stroke="${STEEL}" stroke-width="5" stroke-linecap="round"/>`
          + `<circle cx="34" cy="0" r="5" fill="${METAL}" stroke="${STEEL}" stroke-width="1.2"/><circle cx="66" cy="0" r="5" fill="${METAL}" stroke="${STEEL}" stroke-width="1.2"/>`;
      default: {
        // a meter always lies level, so that its display holds the reading; the red plus terminal is where the wire of
        // terminal a meets the box, and the letter of the meter is on the dark badge at its corner
        const rad = ang * Math.PI / 180, ux = -Math.round(Math.cos(rad)), uy = -Math.round(Math.sin(rad)), tx = ux * 39 + 0, ty = uy * 19 + 0;
        return upright(50, 0, `<rect x="-39" y="-19" width="78" height="38" rx="7" fill="#c4ccd4" stroke="${MUTED}" stroke-width="1.2"/>`
          + `<rect x="-33" y="-12" width="66" height="24" rx="4" fill="${PAPER}" stroke="${METAL}" stroke-width="1"/>`
          + (el.type === 'voltmeter'   // its two sockets side by side on the lower edge, the red one on the side of the red probe
            ? `<circle cx="${r.swap ? 13 : -13}" cy="19" r="4.2" fill="${HOT}"/><circle cx="${r.swap ? -13 : 13}" cy="19" r="4.2" fill="${INK}"/>`
            : `<circle cx="${tx}" cy="${ty}" r="4.2" fill="${HOT}"/><path d="M${tx - 2.3} ${ty}h4.6M${tx} ${ty - 2.3}v4.6" stroke="${PAPER}" stroke-width="1.1"/><circle cx="${-tx}" cy="${-ty}" r="4.2" fill="${INK}"/>`)
          + (icon ? '' : idx(el) ? `<rect x="${BADGE[0] - 8.5}" y="${BADGE[1] - 8.5}" width="29" height="17" rx="8.5" fill="${INK}"/>` : `<circle cx="${BADGE[0]}" cy="${BADGE[1]}" r="8.5" fill="${INK}"/>`));
      }
    }
  }

  // ---------- the page ----------
  const h = (tag, attrs = {}, ...kids) => {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) { if (k === 'class') el.className = v; else if (k === 'html') el.innerHTML = v; else el.setAttribute(k, v); }
    el.append(...kids);
    return el;
  };
  mount.classList.add('vl');
  const palette = h('div', { class: 'vl-palette', role: 'group', 'aria-label': __('palette') });
  const bar = h('div', { class: 'vl-bar' });
  const board = h('div', { class: 'vl-board', tabindex: '0', role: 'application', 'aria-label': __('board'), 'aria-keyshortcuts': 'S J B R F P Delete Escape Control+Z' });
  const wrap = h('div', { class: 'vl-boardwrap' }, board);
  const panel = h('div', { class: 'vl-panel' });
  const status = h('p', { class: 'vl-status', role: 'status' });
  const say = h('p', { class: 'vl-say', role: 'status' });   // for a screen reader: what the keys just did
  const meas = h('div', { class: 'vl-meas' });
  mount.append(palette, bar, h('div', { class: 'vl-stage' }, h('div', { class: 'vl-main' }, wrap, status), panel, meas), say);
  const SVGNS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(SVGNS, 'svg');
  svg.setAttribute('aria-hidden', 'true');
  const labelLayer = h('div', { class: 'vl-labels', 'aria-hidden': 'true' });
  board.append(svg, labelLayer);

  const btnView = h('button', { type: 'button', class: 'vl-btn vl-toggle', 'aria-pressed': 'false' }, __('schematic'));
  const check = (key, on) => { const c = h('input', { type: 'checkbox' }); c.checked = on; return [h('label', { class: 'vl-check' }, c, h('span', {}, __(key))), c]; };
  const [labCurrent, chkCurrent] = check('current', true), [labValues, chkValues] = check('values', true);
  const selSpeed = h('select', {}, ...[['0.5', 'slow'], ['1', 'normal'], ['2', 'fast']].map(([v, k]) => h('option', { value: v }, __(k))));
  selSpeed.value = '1';
  selSpeed.setAttribute('aria-label', __('speed'));   // no name row of its own, as the site's simulations (sim-embed.js tagSpeed)
  const PRESETS = ['p_lamp', 'p_series', 'p_parallel', 'p_divider', 'p_measure', 'p_load'];
  const selPreset = h('select', { class: 'vl-preset' }, h('option', { value: '' }, __('presets')), ...PRESETS.map((k) => h('option', { value: k }, __(k))));
  selPreset.setAttribute('aria-label', __('presets'));
  const btnUndo = h('button', { type: 'button', class: 'vl-btn' }, __('undo')), btnClear = h('button', { type: 'button', class: 'vl-btn' }, __('clear'));
  bar.append(btnView, labCurrent, selSpeed, labValues, selPreset, h('span', { class: 'vl-bar-end' }, btnUndo, btnClear));

  // the measurements: a button that writes the meters' readings down, the table and the graph of two of its columns
  const btnRecord = h('button', { type: 'button', class: 'vl-btn vl-btn--main' }, __('record'));
  const [labFit, chkFit] = check('fit', true);
  const btnWipe = h('button', { type: 'button', class: 'vl-btn' }, __('wipe'));
  const measBody = h('div', { class: 'vl-meas-body' });
  meas.append(h('p', { class: 'vl-panel-title' }, __('measurements')), h('div', { class: 'vl-meas-bar' }, btnRecord, labFit, btnWipe), measBody);

  // ---------- state ----------
  let PAD = 44, NX = 0, NY = 0, C = 80, view = 'kuva';   // PAD: the margin round the grid, room for a label above the top row
  const els = new Map();           // edge key "h,x,y" / "v,x,y" -> element; cell key "m,cx,cy" -> a voltmeter with its probes pa, pb
  const bridges = new Set();       // points "x,y" where the level wire crosses the upright one without joining it
  let nextId = 1, sol = { els: {}, shorted: [], ok: true }, sel = null, drag = null, hover = null, ghost = null, pen = null;   // pen: the keyboard's wire drawing, {head, path, steps, down, before}
  const hist = [], phase = new Map();
  let flows = [], labelBoxes = [];
  const table = { cols: [], rows: [], x: null, y: null };   // cols: {id: 'a1' | 'v2' …, type, n}; rows: {column id: reading}
  let fit = null;
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const ekey = (d, x, y) => `${d},${x},${y}`;
  const isCell = (key) => key[0] === 'm';
  const ends = (key) => { const [d, xs, ys] = key.split(','), x = +xs, y = +ys; return d === 'h' ? [[x, y], [x + 1, y]] : [[x, y], [x, y + 1]]; };
  const validEdge = (d, x, y) => x >= 0 && y >= 0 && (d === 'h' ? x < NX - 1 && y < NY : x < NX && y < NY - 1);
  const validCell = (cx, cy) => cx >= 0 && cy >= 0 && cx < NX - 1 && cy < NY - 1;
  const between = (p, q) => (p[1] === q[1] ? ekey('h', Math.min(p[0], q[0]), p[1]) : ekey('v', p[0], Math.min(p[1], q[1])));
  const px = (x) => PAD + x * C, py = (y) => PAD + y * C;
  const cellMid = (key) => { const [, cx, cy] = key.split(','); return [px(+cx + 0.5), py(+cy + 0.5)]; };
  const nkey = (n) => `${n[0]},${n[1]}`;
  const same = (p, q) => p[0] === q[0] && p[1] === q[1];
  const terminals = (key, el) => { const [p, q] = ends(key); return el.flip ? [q, p] : [p, q]; };
  const freeFor = (key, own) => { const e = els.get(key); return !e || key === own || e.type === 'wire'; };
  const incident = (x, y) => [ekey('h', x - 1, y), ekey('h', x, y), ekey('v', x, y - 1), ekey('v', x, y)].filter((k) => els.has(k));
  const probed = (n) => [...els].some(([k, e]) => isCell(k) && (same(e.pa, n) || same(e.pb, n)));
  const make = (type, params) => ({ id: `e${nextId++}`, type, flip: false, ...DEFAULTS[type], ...params });
  // a meter's number: the smallest one no meter of its kind on the board has. A table column belongs to the number, so
  // a new meter A_1 goes on filling the column of the A_1 before it.
  function commit(key, el) {
    if (isMeter(el) && !el.n) {
      const used = new Set([...els.values()].filter((e) => e.type === el.type).map((e) => e.n));
      el.n = 1; while (used.has(el.n)) el.n++;
    }
    els.set(key, el);
    return el;
  }
  function countMeters() {
    for (const t of ['ammeter', 'voltmeter']) {
      const ns = [...els.values()].filter((e) => e.type === t).map((e) => e.n).concat(table.cols.filter((c) => c.type === t).map((c) => c.n));
      multi[t] = new Set(ns).size > 1 || ns.some((n) => n > 1);
    }
  }
  const meterTex = (type, n) => `${__(type === 'ammeter' ? 'sym_A' : 'sym_V')}${multi[type] ? `_{${n}}` : ''}`;
  const quantityTex = (type, n) => `${__(type === 'ammeter' ? 'q_I' : 'q_U')}${multi[type] ? `_{${n}}` : ''}`;

  function snapshot(withTable) { return JSON.stringify({ e: [...els], b: [...bridges], t: withTable ? table : undefined }); }
  function pushHistory(withTable) { const s = snapshot(withTable); if (hist[hist.length - 1] !== s) { hist.push(s); if (hist.length > 200) hist.shift(); } }
  function restore(s) { const o = JSON.parse(s); els.clear(); bridges.clear(); for (const [k, e] of o.e) els.set(k, e); for (const b of o.b) bridges.add(b); if (o.t) Object.assign(table, o.t); }
  function undo() {
    const now = snapshot();
    while (hist.length && hist[hist.length - 1] === now) hist.pop();
    if (!hist.length) return;
    restore(hist.pop()); sel = null; buildPanel(); update(true);
  }

  // ---------- solving ----------
  // at a bridge the level edges and the upright edges meet in two separate nodes
  const nid = (n, d) => (bridges.has(nkey(n)) ? `${nkey(n)}${d}` : nkey(n));
  function solveNow() {
    const list = [], loose = [];
    for (const [key, el] of els) {
      if (isCell(key)) {
        if (same(el.pa, el.pb)) loose.push(el.id);   // both probes on one point: nothing to solve, the reading is zero
        else list.push({ id: el.id, type: 'voltmeter', R: el.R, a: nkey(el.pa), b: nkey(el.pb) });
        continue;
      }
      const [a, b] = terminals(key, el);
      list.push({ ...el, type: el.type === 'rheostat' ? 'resistor' : el.type, a: nid(a, key[0]), b: nid(b, key[0]), len: 1 });
    }
    sol = M.solve(list);
    for (const id of loose) sol.els[id] = { I: 0, U: 0, reading: 0, bad: false };
  }
  // a bridge needs four edges to cross and no probe on it (a probe could not say which of the two wires it touches)
  function pruneBridges() {
    for (const b of [...bridges]) { const n = b.split(',').map(Number); if (incident(n[0], n[1]).length < 4 || probed(n)) bridges.delete(b); }
  }

  // ---------- drawing ----------
  function measure(first) {
    const W = wrap.clientWidth || 600;
    if (first) { const [cx, cy] = W >= 900 ? [10, 5] : W >= 620 ? [7, 5] : W >= 440 ? [5, 6] : [4, 6]; NX = cx + 1; NY = cy + 1; }
    PAD = W < 560 ? 36 : 44;                // never less than half a meter's box
    C = Math.max(48, Math.min(96, Math.floor((W - 2 * PAD) / (NX - 1) / 4) * 4));   // a multiple of 4: the current dots are a quarter of a cell apart
  }

  const ohms = (el) => `${num(el.R, el.Rmax <= 10 ? 1 : 0)}\\,\\Omega`;
  function labelOf(el) {
    switch (el.type) {
      case 'battery': return el.hidden ? ['E = \\text{?}', 'R_\\text{s} = \\text{?}'] : [`${num(el.E, 1)}\\,\\text{V}`].concat(el.Rs > 0 ? [`R_\\text{s} = ${num(el.Rs, 1)}\\,\\Omega`] : []);
      case 'resistor': return [el.hidden ? 'R = \\text{?}' : `${el.R}\\,\\Omega`];
      case 'rheostat': return [ohms(el)];
      case 'lamp': return el.real ? [`${num(el.Un, 1)}\\,\\text{V}`, eng(el.Un / el.R, 'A')] : [`${el.R}\\,\\Omega`];
      default: return null;
    }
  }

  function partIcon(type, kaavio) {
    const el = make(type, {}); nextId--;
    let wire;
    if (type === 'voltmeter') {   // no wire runs through a voltmeter: two leads hang from it
      wire = kaavio ? `<path d="M50 0L25 21M50 0L75 21" stroke="${INK}" stroke-width="1.6" fill="none"/><circle cx="25" cy="21" r="2.6" fill="${INK}"/><circle cx="75" cy="21" r="2.6" fill="${INK}"/>`
        : `<path d="M37 19C36 24 27 24 20 21" stroke="${HOT}" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M63 19C64 24 73 24 80 21" stroke="${DARK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
    } else {
      const wires = leads(el, kaavio).map(([a, b]) => `M${a ? 50 + (a - 50) / GROW : 6} 0H${b < 100 ? 50 + (b - 50) / GROW : 94}`).join('');
      wire = kaavio ? `<path d="${wires}" stroke="${INK}" stroke-width="2" fill="none"/>`
        : `<path d="${wires}" stroke="${STEEL}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="${wires}" stroke="#c9d1da" stroke-width="2.6" stroke-linecap="round" fill="none"/>`;
    }
    const letter = isMeter(el) ? `<span class="vl-icon-sym">${tex(__(type === 'ammeter' ? 'sym_A' : 'sym_V'))}</span>` : '';
    return `<span class="vl-icon" aria-hidden="true"><svg viewBox="4 -24 92 48" width="69" height="36" aria-hidden="true">${wire}${body(el, {}, kaavio, 0, true)}</svg>${letter}</span>`;
  }

  function buildPalette() {
    palette.textContent = '';
    for (const type of TYPES) {
      const b = h('button', { type: 'button', class: 'vl-part', 'data-type': type, html: `${partIcon(type, view === 'kaavio')}<span class="vl-part-name">${esc(__(type))}</span>` });
      palette.append(b);
    }
  }

  // a probe: its tip on the point, its handle (what the pointer takes hold of) a little way off. In the picture the
  // handle lies on the diagonal into the meter's quarter, so that it never lies along a wire; in the diagram it is
  // the first stretch of the straight lead.
  function probeGeo(key, el, which) {
    const [mx, my] = cellMid(key), n = el[which], tx = px(n[0]), ty = py(n[1]);
    let ux, uy;
    if (view === 'kaavio') { const L = Math.hypot(mx - tx, my - ty); ux = (mx - tx) / L; uy = (my - ty) / L; }
    else { ux = Math.sign(mx - tx) * Math.SQRT1_2; uy = Math.sign(my - ty) * Math.SQRT1_2; }
    if (which === 'pb' && same(el.pa, el.pb)) { const c = Math.cos(0.7), s = Math.sin(0.7); [ux, uy] = [ux * c - uy * s, ux * s + uy * c]; }   // two probes on one point: side by side
    const a = Math.max(6, 0.1 * C), b = a + Math.max(18, 0.3 * C);
    return { tip: [tx, ty], h0: [tx + ux * a, ty + uy * a], h1: [tx + ux * b, ty + uy * b], mid: [tx + ux * (a + b) / 2, ty + uy * (a + b) / 2], u: [ux, uy] };
  }
  const f1 = (v) => +v.toFixed(1);
  const plusSign = (key, el, k) => { const [mx, my] = cellMid(key), g = probeGeo(key, el, 'pa'), d = 15 * k + 8; return [mx - g.u[0] * d + g.u[1] * 7, my - g.u[1] * d - g.u[0] * 7]; };
  function drawMeter(key, el, r, kaavio, s) {
    const [mx, my] = cellMid(key), k = s * GROW, swap = el.pa[0] > el.pb[0];   // the red socket on the side of the red probe: the leads do not cross
    let leadsSvg = '';
    ['pa', 'pb'].forEach((w, i) => {
      const g = probeGeo(key, el, w), col = i ? DARK : HOT;
      if (kaavio) {
        leadsSvg += `<path d="M${f1(g.tip[0])} ${f1(g.tip[1])}L${f1(mx)} ${f1(my)}" stroke="${INK}" stroke-width="1.6" fill="none"/><circle cx="${f1(g.tip[0])}" cy="${f1(g.tip[1])}" r="3.4" fill="${INK}"/>`
          + (sel && sel.kind === 'el' && sel.key === key ? `<circle cx="${f1(g.mid[0])}" cy="${f1(g.mid[1])}" r="4.6" fill="${PAPER}" stroke="${INK}" stroke-width="1.6"/>` : '');
      } else {
        // the lead leaves its socket downwards and comes to the probe along the probe's own line
        const ex = mx + ((i === 0) === swap ? 13 : -13) * k, ey = my + 19 * k;
        const xs = mx + Math.sign(ex - mx) * (HALF[0].voltmeter[0] * s * GROW + 9), to = `${f1(g.h1[0] + g.u[0] * 0.35 * C)} ${f1(g.h1[1] + g.u[1] * 0.35 * C)} ${f1(g.h1[0])} ${f1(g.h1[1])}`;
        // a probe above the meter: the lead goes round the meter's own side, so that it is not seen to leave its top
        const way = g.h1[1] < my - 10 * k && (g.h1[0] - mx) * Math.sign(ex - mx) > 0 ? `C${f1(ex)} ${f1(ey + 0.3 * C)} ${f1(xs)} ${f1(ey + 0.2 * C)} ${f1(xs)} ${f1(my)}C${f1(xs)} ${f1(my - 0.35 * C)} ` : `C${f1(ex)} ${f1(ey + 0.3 * C)} `;
        leadsSvg += `<path d="M${f1(ex)} ${f1(ey)}${way}${to}" stroke="${col}" stroke-width="2.6" fill="none" stroke-linecap="round"/>`
          + `<path d="M${f1(g.tip[0])} ${f1(g.tip[1])}L${f1(g.h0[0])} ${f1(g.h0[1])}" stroke="${METAL}" stroke-width="3.2" stroke-linecap="round"/>`
          + `<path d="M${f1(g.h0[0])} ${f1(g.h0[1])}L${f1(g.h1[0])} ${f1(g.h1[1])}" stroke="${col}" stroke-width="7" stroke-linecap="round"/>`;
      }
    });
    let mark = '';
    if (kaavio) {   // the plus sign beside the lead of the plus probe
      const [qx, qy] = plusSign(key, el, k);
      mark = `<path d="M${f1(qx - 3.5)} ${f1(qy)}h7M${f1(qx)} ${f1(qy - 3.5)}v7" stroke="${INK}" stroke-width="1.5" fill="none"/>`;
    }
    return { leads: leadsSvg, body: `<g transform="translate(${mx} ${my}) scale(${k}) translate(-50 0)">${body(el, { ...r, swap }, kaavio, 0)}</g>${mark}` };
  }

  function render() {
    const W = (NX - 1) * C + 2 * PAD, H = (NY - 1) * C + 2 * PAD, s = C / 100, kaavio = view === 'kaavio';
    countMeters();
    board.style.width = `${W}px`; board.style.height = `${H}px`;
    board.style.setProperty('--vl-fs', C >= 80 ? '15px' : '14px'); board.style.setProperty('--vl-lcd', `${Math.min(13, Math.max(11, C * 0.186)).toFixed(1)}px`);
    svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const degree = new Map(), segs = [], boxes = [], labs = [];
    let bodies = '', flow = '', top = '', arrows = '', cables = '', meters = '', hops = '';
    const hop = Math.max(7, Math.round(0.13 * C)), hopT = hop / C * 100, bridged = (n) => bridges.has(nkey(n));
    const at = (ax, ay, bx, by, t) => [ax + (bx - ax) * t / 100, ay + (by - ay) * t / 100];
    const drawPart = (key, el, r) => {
      const [a, b] = terminals(key, el), ax = px(a[0]), ay = py(a[1]), bx = px(b[0]), by = py(b[1]);
      const ang = bx > ax ? 0 : by > ay ? 90 : bx < ax ? 180 : 270;
      return [ax, ay, bx, by, ang, `<g transform="translate(${(ax + bx) / 2} ${(ay + by) / 2}) rotate(${ang}) scale(${s * GROW}) translate(-50 0)">${body(el, r, kaavio, ang)}</g>`];
    };
    const meterLabels = (key, el, r, mx, my, bw, bh, horiz) => {
      const t = eng(r.reading, el.type === 'ammeter' ? 'A' : 'V'), letter = tex(meterTex(el.type, el.n)), reading = t ? tex(t) : rich(__('none'));
      if (kaavio) {
        labs.push({ key, cls: 'vl-lab--sym', html: letter, fixed: [mx, my] });
        labs.push({ key, cls: 'vl-lab--read', html: reading, mx, my, bw, bh, horiz, first: true });
      } else {
        const wide = idx(el) ? 6 : 0, bx0 = mx + (BADGE[0] + wide) * s * GROW, by0 = my + BADGE[1] * s * GROW, br = 9 * s * GROW;
        boxes.push({ key, x0: bx0 - br - wide * s * GROW, y0: by0 - br, x1: bx0 + br + wide * s * GROW, y1: by0 + br });
        labs.push({ key, cls: 'vl-lab--badge', html: letter, fixed: [bx0, by0] });
        labs.push({ key, cls: 'vl-lab--lcd', html: reading, fixed: [mx, my] });
      }
    };
    for (const [key, el] of els) {
      const r = sol.els[el.id] || {};
      if (isCell(key)) {
        const [mx, my] = cellMid(key), g = drawMeter(key, el, r, kaavio, s);
        cables += g.leads; meters += g.body;
        const [hl, hw] = HALF[kaavio ? 1 : 0].voltmeter, bw = hl * s * GROW, bh = hw * s * GROW;
        boxes.push({ key, x0: mx - bw, y0: my - bh, x1: mx + bw, y1: my + bh });
        for (const w of ['pa', 'pb']) { const q = probeGeo(key, el, w); boxes.push({ key: `${key}|${w}`, x0: Math.min(q.tip[0], q.h1[0]) - 4, y0: Math.min(q.tip[1], q.h1[1]) - 4, x1: Math.max(q.tip[0], q.h1[0]) + 4, y1: Math.max(q.tip[1], q.h1[1]) + 4 }); }
        if (kaavio) { const [qx, qy] = plusSign(key, el, s * GROW); boxes.push({ key: `${key}|plus`, x0: qx - 6, y0: qy - 6, x1: qx + 6, y1: qy + 6 }); }
        // the leads count too, so that a part's label does not lie on one
        for (const w of ['pa', 'pb']) {
          const q = probeGeo(key, el, w), from = kaavio ? [mx, my] : q.h1;
          for (let t = 0.2; t < 1; t += 0.2) { const x = from[0] + (kaavio ? q.tip[0] - from[0] : mx - from[0]) * t, y = from[1] + (kaavio ? q.tip[1] - from[1] : my - from[1]) * t; boxes.push({ key: `${key}|lead`, x0: x - 3, y0: y - 3, x1: x + 3, y1: y + 3 }); }
        }
        meterLabels(key, el, r, mx, my, bw, bh, true);
        continue;
      }
      const [p, q] = ends(key), d = key[0];
      for (const n of [p, q]) degree.set(nkey(n), (degree.get(nkey(n)) || 0) + 1);
      const [a, b] = terminals(key, el), [ax, ay, bx, by, , g] = drawPart(key, el, r);
      // the level wire stops short of a bridge; the arc of the bridge carries it over
      const ta = d === 'h' && bridged(a) ? hopT : 0, tb = d === 'h' && bridged(b) ? hopT : 0;
      for (const [t0, t1] of leads(el, kaavio)) segs.push([...at(ax, ay, bx, by, Math.max(t0, ta)), ...at(ax, ay, bx, by, Math.min(t1, 100 - tb))]);
      const Ipq = Number.isFinite(r.I) ? (el.flip ? -r.I : r.I) : 0;
      const x1 = px(p[0]), y1 = py(p[1]), x2 = px(q[0]), y2 = py(q[1]);
      flow += d === 'h' && (bridged(p) || bridged(q))
        ? `<path data-key="${key}" d="${bridged(p) ? `M${x1} ${y1 - hop}A${hop} ${hop} 0 0 1 ${x1 + hop} ${y1}` : `M${x1} ${y1}`}${bridged(q) ? `L${x2 - hop} ${y2}A${hop} ${hop} 0 0 1 ${x2} ${y2 - hop}` : `L${x2} ${y2}`}"/>`
        : `<path data-key="${key}" d="M${x1} ${y1}L${x2} ${y2}"/>`;
      const mx = (ax + bx) / 2, my = (ay + by) / 2, horiz = ay === by;
      if (el.type === 'wire') {
        if (reduced && chkCurrent.checked && Math.abs(Ipq) >= 1e-4) {
          const dir = (horiz ? 0 : 90) + (Ipq < 0 ? 180 : 0);
          arrows += `<path d="M-6 -5.5L6 0L-6 5.5Z" transform="translate(${mx} ${my}) rotate(${dir})" fill="${CURR}"/>`;
        }
        continue;
      }
      bodies += g;
      const meter = el.type === 'ammeter', level = horiz || (meter && !kaavio);
      const [hl, hw] = HALF[kaavio ? 1 : 0][el.type], bw = (level ? hl : hw) * s * GROW, bh = (level ? hw : hl) * s * GROW;
      boxes.push({ key, x0: mx - bw, y0: my - bh, x1: mx + bw, y1: my + bh });
      if (meter) meterLabels(key, el, r, mx, my, bw, bh, horiz);
      else if (chkValues.checked) {
        const lines = labelOf(el);
        if (lines) labs.push({ key, cls: 'vl-lab--val', html: lines.map((l) => `<span>${tex(l)}</span>`).join(''), mx, my, bw, bh, horiz });
      }
    }
    // wires: every outline first, then every core, so that joints read as one conductor
    const d = segs.map(([x1, y1, x2, y2]) => `M${x1} ${y1}L${x2} ${y2}`).join('');
    const ww = Math.max(6, Math.round(C * 0.085));
    const wires = kaavio ? `<path d="${d}" stroke="${INK}" stroke-width="2" stroke-linecap="round" fill="none"/>`
      : `<path d="${d}" stroke="${STEEL}" stroke-width="${ww}" stroke-linecap="round" fill="none"/><path d="${d}" stroke="#c9d1da" stroke-width="${ww - 3.4}" stroke-linecap="round" fill="none"/>`;
    // bridges: the level wire arcs over the upright one, which shows through a gap under the arc
    const hd = [...bridges].map((b) => { const [x, y] = b.split(',').map(Number); return `M${px(x) - hop} ${py(y)}A${hop} ${hop} 0 0 1 ${px(x) + hop} ${py(y)}`; }).join('');
    if (hd) {
      hops = kaavio ? `<path d="${hd}" stroke="${PAPER}" stroke-width="7" fill="none"/><path d="${hd}" stroke="${INK}" stroke-width="2" stroke-linecap="round" fill="none"/>`
        : `<path d="${hd}" stroke="${PAPER}" stroke-width="${ww + 5}" fill="none"/><path d="${hd}" stroke="${STEEL}" stroke-width="${ww}" stroke-linecap="round" fill="none"/><path d="${hd}" stroke="#c9d1da" stroke-width="${ww - 3.4}" stroke-linecap="round" fill="none"/>`;
    }
    let grid = '';
    for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) {
      const n = degree.get(`${x},${y}`) || 0;
      if (!n) grid += `<circle cx="${px(x)}" cy="${py(y)}" r="2.6" fill="${LINE}"/>`;
      else if (n >= 3 && !bridges.has(`${x},${y}`)) top += `<circle cx="${px(x)}" cy="${py(y)}" r="${kaavio ? 4 : ww * 0.72}" fill="${kaavio ? INK : STEEL}"/>`;
    }
    // what is chosen, what is being dragged, where a wire can start
    const chosen = sel && sel.kind === 'el' && boxes.find((b) => b.key === sel.key);
    if (chosen && sel.part) {
      const g = probeGeo(sel.key, els.get(sel.key), sel.part);
      top += `<circle cx="${f1(g.mid[0])}" cy="${f1(g.mid[1])}" r="15" fill="none" stroke="${ACCENT}" stroke-width="2" stroke-dasharray="5 4"/>`;
    } else if (chosen) {
      const m = 9, plus = boxes.find((b) => b.key === `${sel.key}|plus`), box = plus ? { x0: Math.min(chosen.x0, plus.x0), y0: Math.min(chosen.y0, plus.y0), x1: Math.max(chosen.x1, plus.x1), y1: Math.max(chosen.y1, plus.y1) } : chosen;
      top += `<rect x="${box.x0 - m}" y="${box.y0 - m}" width="${box.x1 - box.x0 + 2 * m}" height="${box.y1 - box.y0 + 2 * m}" rx="10" fill="none" stroke="${ACCENT}" stroke-width="2" stroke-dasharray="5 4"/>`;
    } else if (sel && sel.kind === 'run') {
      const dd = sel.keys.filter((k) => els.has(k)).map((k) => { const [p, q] = ends(k); return `M${px(p[0])} ${py(p[1])}L${px(q[0])} ${py(q[1])}`; }).join('');
      top += `<path d="${dd}" stroke="${ACCENT}" stroke-width="${ww + 9}" stroke-linecap="round" fill="none" opacity="0.28"/>`;
    }
    if (ghost && ghost.key) {
      if (isCell(ghost.key)) { const g = drawMeter(ghost.key, ghost.el, {}, kaavio, s); top += `<g opacity="0.6">${g.leads}${g.body}</g>`; }
      else top += `<g opacity="0.6">${drawPart(ghost.key, ghost.el, {})[5]}</g>`;
    }
    if (hover) top += `<circle cx="${px(hover[0])}" cy="${py(hover[1])}" r="8" fill="none" stroke="${ACCENT}" stroke-width="2"/>`;
    if (pen) top += `<circle class="vl-pen" cx="${px(pen.head[0])}" cy="${py(pen.head[1])}" r="11" fill="${pen.down ? ACCENT : 'none'}" fill-opacity="0.35" stroke="${ACCENT}" stroke-width="3"/>`;
    svg.innerHTML = `<defs><linearGradient id="vl-batt"><stop offset="0.36" stop-color="#e0b35a"/><stop offset="0.36" stop-color="#2f3a47"/></linearGradient></defs>`
      + `<g>${grid}</g><g>${wires}</g><g class="vl-hops">${hops}</g><g class="vl-flow" stroke="${CURR}" stroke-width="${Math.max(5, ww - 1)}" stroke-linecap="round" stroke-dasharray="0.01 ${C / 4 - 0.01}" fill="none">${flow}</g>`
      + `<g>${arrows}</g><g>${bodies}</g><g class="vl-leads">${cables}</g><g>${meters}</g><g>${top}</g>`;
    flows = [...svg.querySelectorAll('.vl-flow path')].map((node) => {
      const key = node.getAttribute('data-key'), el = els.get(key), r = sol.els[el.id] || {};
      return { node, key, I: Number.isFinite(r.I) ? (el.flip ? -r.I : r.I) : 0 };
    });
    applyFlow(0);

    // labels: measured, then put beside their part where nothing else is
    labelLayer.innerHTML = labs.map((l) => `<span class="vl-lab ${l.cls}">${l.html}</span>`).join('');
    const spans = [...labelLayer.children], size = spans.map((sp) => [sp.offsetWidth, sp.offsetHeight]), placed = [];
    // a place costs what it covers: another part most, then a label, then a wire; outside the board is never chosen
    const area = (r, b) => Math.max(0, Math.min(r.x1, b.x1) - Math.max(r.x0, b.x0)) * Math.max(0, Math.min(r.y1, b.y1) - Math.max(r.y0, b.y0));
    const wireBoxes = segs.map(([x1, y1, x2, y2]) => ({ x0: Math.min(x1, x2) - ww / 2, y0: Math.min(y1, y2) - ww / 2, x1: Math.max(x1, x2) + ww / 2, y1: Math.max(y1, y2) + ww / 2 }));
    const cost = (r, own) => (r.x0 < 1 || r.y0 < 1 || r.x1 > W - 1 || r.y1 > H - 1 ? 1e9 : 0)
      + 4 * boxes.reduce((a, b) => a + (b.key !== own ? area(r, b) : 0), 0) + 3 * placed.reduce((a, p) => a + area(r, p), 0) + wireBoxes.reduce((a, b) => a + area(r, b), 0);
    labelBoxes = [];
    const order = labs.map((l, i) => i).sort((i, j) => (labs[j].fixed ? 2 : labs[j].first ? 1 : 0) - (labs[i].fixed ? 2 : labs[i].first ? 1 : 0));
    for (const i of order) {
      const l = labs[i], [w, hh] = size[i]; let r;
      if (l.fixed) r = { x0: l.fixed[0] - w / 2, y0: l.fixed[1] - hh / 2 };
      else {
        // beside the part: above or below a lying one, right or left of a standing one, then a little along it
        const gap = 5, sh = 0.22 * C, far = 0.42 * C, up = l.my - l.bh - gap - hh, dn = l.my + l.bh + gap, rt = l.mx + l.bw + gap, lf = l.mx - l.bw - gap - w;
        const cand = l.horiz
          ? [0, -sh, sh, -far, far].flatMap((dx) => [[l.mx - w / 2 + dx, up], [l.mx - w / 2 + dx, dn]])
          : [0, -sh, sh, -far, far].flatMap((dy) => [[rt, l.my - hh / 2 + dy], [lf, l.my - hh / 2 + dy]]);
        let best = Infinity;
        cand.forEach(([x0, y0], j) => { const c = { x0, y0, x1: x0 + w, y1: y0 + hh }, k = cost(c, l.key) + j * 0.5; if (k < best) { best = k; r = c; } });
        if (best >= 1e9) r = { x0: Math.max(1, Math.min(W - 1 - w, r.x0)), y0: Math.max(1, Math.min(H - 1 - hh, r.y0)) };   // no place inside: pushed in
        r.x1 = r.x0 + w; r.y1 = r.y0 + hh;
        placed.push(r);
      }
      r.x1 = r.x0 + w; r.y1 = r.y0 + hh;
      spans[i].style.left = `${r.x0}px`; spans[i].style.top = `${r.y0}px`;
      labelBoxes.push({ s: spans[i].textContent, x0: r.x0, y0: r.y0, x1: r.x1, y1: r.y1 });
    }
  }

  // the dots of the current: a quarter of a cell apart, moving the way the conventional current runs, at a speed in
  // proportion to the current (60 px/s for one ampere at normal speed, never slower than 3 or faster than 300 px/s)
  function applyFlow(dt) {
    const show = chkCurrent.checked && !reduced, k = Number(selSpeed.value), gap = C / 4;
    let moving = false;
    for (const f of flows) {
      const a = Math.abs(f.I);
      if (!show || a < 1e-4) { f.node.style.display = 'none'; continue; }
      f.node.style.display = '';
      const v = Math.min(Math.min(300, Math.max(3, 60 * a)) * k, 15 * gap), ph = ((phase.get(f.key) || 0) + v * dt) % gap;
      phase.set(f.key, ph);
      f.node.setAttribute('stroke-dashoffset', (f.I > 0 ? -ph : ph).toFixed(2));
      moving = true;
    }
    return moving;
  }
  let raf = 0, last = 0, visible = true;
  function tick(t) {
    raf = 0;
    const dt = Math.max(0, Math.min(100, t - last)) / 1000; last = t;   // the first frame's stamp can be older than run()'s
    if (applyFlow(dt) && visible && !document.hidden) raf = requestAnimationFrame(tick);
  }
  function run() { if (!raf && !reduced) { last = performance.now(); raf = requestAnimationFrame(tick); } }
  if ('IntersectionObserver' in window) new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) run(); }).observe(board);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) run(); });

  function showStatus() {
    let text = '';
    const bats = [...els.values()].filter((e) => e.type === 'battery' && sol.els[e.id] && sol.els[e.id].short);
    if (bats.some((e) => sol.els[e.id].bad)) text = __('short_ideal');
    else if (bats.length) text = __('short', { I: eng(Math.max(...bats.map((e) => sol.els[e.id].Iout)), 'A') });
    const html = rich(text);
    if (status.innerHTML !== html) status.innerHTML = html;
  }

  function publish() {
    window.simState = {
      nx: NX, ny: NY, cell: C, view, ok: sol.ok, shorted: sol.shorted.length,
      els: [...els].map(([key, el]) => ({ key, ...el, ...(sol.els[el.id] || {}) })),
      bridges: [...bridges],
      selected: sel ? (sel.kind === 'el' ? sel.key : sel.keys.join(' ')) : null,
      part: sel && sel.part ? sel.part : null,
      pen: pen ? { at: pen.head, down: pen.down } : null,
      labels: labelBoxes,
      table: { cols: table.cols.map((c) => ({ ...c })), rows: table.rows.map((r) => table.cols.map((c) => (c.id in r ? r[c.id] : null))), x: table.x, y: table.y },
      fit,
    };
  }

  function update(structural) {
    if (structural) { phase.clear(); pruneBridges(); }
    solveNow(); render(); showStatus();
    if (structural) renderMeas();
    publish(); run();
  }

  // ---------- the measurements ----------
  const metersNow = () => [...els.values()].filter(isMeter).sort((a, b) => (a.type === b.type ? a.n - b.n : a.type === 'ammeter' ? -1 : 1));
  function record() {
    const ms = metersNow();
    if (!ms.length) return;
    const row = {};
    for (const m of ms) {
      const id = `${m.type[0]}${m.n}`, v = (sol.els[m.id] || {}).reading;
      if (!table.cols.some((c) => c.id === id)) table.cols.push({ id, type: m.type, n: m.n });
      row[id] = Number.isFinite(v) ? v : null;
    }
    table.cols.sort((a, b) => (a.type === b.type ? a.n - b.n : a.type === 'ammeter' ? -1 : 1));
    table.rows.push(row);
    update(true);
    announce([`${table.rows.length}`].concat(table.cols.map((c) => `${plainStep(quantityTex(c.type, c.n)).replace(/[_{}]/g, ' ')} ${Number.isFinite(row[c.id]) ? plainStep(`${sig(row[c.id])}\\,\\text{${unitOf(c)}}`) : ''}`)).join(', '));
  }
  const unitOf = (c) => (c.type === 'ammeter' ? 'A' : 'V');
  const headTex = (c) => `${quantityTex(c.type, c.n)}\\ (\\text{${unitOf(c)}})`;
  function axes() {
    const C0 = table.cols, byId = (id) => C0.find((c) => c.id === id);
    const x = byId(table.x) || C0.find((c) => c.type === 'ammeter') || C0[0];
    const y = (byId(table.y) && table.y !== x.id ? byId(table.y) : null) || C0.find((c) => c.type === 'voltmeter' && c.id !== x.id) || C0.find((c) => c.id !== x.id);
    return [x, y];
  }
  // equal steps of 1, 2 or 5 times a power of ten, about five of them
  function scale(lo, hi) {
    if (hi - lo < 1e-12) { const m = Math.abs(hi) || 1; lo -= m; hi += m; }
    const raw = (hi - lo) / 5, p = 10 ** Math.floor(Math.log10(raw)), m = raw / p, step = (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * p;
    const a = Math.floor(lo / step + 1e-9), b = Math.ceil(hi / step - 1e-9), ticks = [];
    for (let i = a; i <= b; i++) ticks.push(i * step);
    return { lo: a * step, hi: b * step, step, ticks, dec: Math.max(0, -Math.floor(Math.log10(step) + 1e-9)) };
  }
  function graph(xc, yc) {
    const pts = table.rows.map((r) => [r[xc.id], r[yc.id]]).filter(([x, y]) => Number.isFinite(x) && Number.isFinite(y));
    fit = null;
    if (!pts.length) return null;
    const n = pts.length, sx = pts.reduce((a, p) => a + p[0], 0), sy = pts.reduce((a, p) => a + p[1], 0);
    const sxx = pts.reduce((a, p) => a + (p[0] - sx / n) ** 2, 0), sxy = pts.reduce((a, p) => a + (p[0] - sx / n) * (p[1] - sy / n), 0);
    const xmax = Math.max(...pts.map((p) => Math.abs(p[0])));
    if (chkFit.checked && n >= 2 && sxx > 1e-12 * Math.max(1e-12, xmax * xmax)) { const k = sxy / sxx; fit = { k, b: sy / n - k * sx / n, x: xc.id, y: yc.id }; }
    const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]), yAll = ys.slice();
    // the line is drawn to the axis, so that its intercept can be read (unless two points close together throw it far off)
    if (fit && Math.abs(fit.b) <= 3 * Math.max(...ys.map(Math.abs), 1e-9)) yAll.push(fit.b);
    const X = scale(Math.min(0, ...xs), Math.max(0, ...xs)), Y = scale(Math.min(0, ...yAll), Math.max(0, ...yAll));
    const W = 440, H = 320, L = 58, R = 50, T = 40, B = 40, pw = W - L - R, ph = H - T - B;
    const fx = (v) => L + (v - X.lo) / (X.hi - X.lo) * pw, fy = (v) => T + ph - (v - Y.lo) / (Y.hi - Y.lo) * ph;
    const lab = [], zero = (v) => Math.abs(v) < 1e-12, tick = (v, dec) => (zero(v) ? '0' : num(v, dec));
    let g = `<defs><clipPath id="vl-plot"><rect x="${L}" y="${T}" width="${pw}" height="${ph}"/></clipPath></defs>`;
    for (const v of X.ticks) { g += `<path d="M${f1(fx(v))} ${T}V${T + ph}" stroke="#e3dccb" stroke-width="1"/>`; lab.push({ x: fx(v), y: T + ph + 16, t: tick(v, X.dec), a: 'c' }); }
    for (const v of Y.ticks) {
      g += `<path d="M${L} ${f1(fy(v))}H${L + pw}" stroke="#e3dccb" stroke-width="1"/>`;
      if (!(zero(v) && zero(X.lo) && zero(Y.lo))) lab.push({ x: L - 10, y: fy(v), t: tick(v, Y.dec), a: 'r' });   // the origin's 0 once
    }
    const x0 = fx(0), y0 = fy(0);
    g += X.ticks.map((v) => `<path d="M${f1(fx(v))} ${f1(y0 - 3)}v6" stroke="${INK}" stroke-width="1.5"/>`).join('') + Y.ticks.map((v) => `<path d="M${f1(x0 - 3)} ${f1(fy(v))}h6" stroke="${INK}" stroke-width="1.5"/>`).join('');
    g += `<path d="M${L} ${f1(y0)}H${L + pw + 22}" stroke="${INK}" stroke-width="2.5"/><path d="M${L + pw + 32} ${f1(y0)}l-12 -5.5v11Z" fill="${INK}"/>`
      + `<path d="M${f1(x0)} ${T + ph}V${T - 22}" stroke="${INK}" stroke-width="2.5"/><path d="M${f1(x0)} ${T - 32}l-5.5 12h11Z" fill="${INK}"/>`;
    lab.push({ x: W - 2, y: y0 + (y0 > T + ph - 30 ? -16 : 18), t: headTex(xc), a: 'r' }, { x: x0 + 12, y: T - 26, t: headTex(yc), a: 'l' });
    if (fit) g += `<path class="vl-fitline" d="M${f1(fx(X.lo))} ${f1(fy(fit.k * X.lo + fit.b))}L${f1(fx(X.hi))} ${f1(fy(fit.k * X.hi + fit.b))}" stroke="${DATA}" stroke-width="3" clip-path="url(#vl-plot)"/>`;
    g += pts.map(([x, y]) => `<circle class="vl-pt" cx="${f1(fx(x))}" cy="${f1(fy(y))}" r="6" fill="${DATA}" stroke="#fff" stroke-width="2"/>`).join('');
    const spans = lab.map((l) => `<span class="vl-gl vl-gl--${l.a}" style="left:${(l.x / W * 100).toFixed(2)}%;top:${(l.y / H * 100).toFixed(2)}%">${tex(l.t)}</span>`).join('');
    return `<div class="vl-graph" aria-hidden="true"><svg viewBox="0 0 ${W} ${H}" aria-hidden="true">${g}</svg>${spans}</div>`;
  }
  function fitTex(xc, yc) {
    const ux = unitOf(xc), uy = unitOf(yc), slope = ux === uy ? '' : `\\,\\text{${uy}/${ux}}`;
    return `${quantityTex(yc.type, yc.n)} = ${sig(fit.k)}${slope} \\cdot ${quantityTex(xc.type, xc.n)} ${fit.b < 0 ? '-' : '+'} ${sig(Math.abs(fit.b))}\\,\\text{${uy}}`;
  }
  // a row of buttons that choose one of a few things named in LaTeX (the columns of the graph's axes)
  function seg(name, options, current, set) {
    const row = h('div', { class: 'vl-seg', role: 'group', 'aria-label': __(name) }, h('span', { class: 'vl-seg-name' }, __(name)));
    for (const o of options) {
      const b = h('button', { type: 'button', class: 'vl-btn vl-toggle', 'aria-pressed': String(o.id === current), html: tex(o.tex), 'data-focus': `${name}-${o.id}` });
      b.addEventListener('click', () => set(o.id));
      row.append(b);
    }
    return row;
  }
  // a redraw replaces the buttons: the keyboard's place is found again by what the button does
  function keepFocus(box, redraw) {
    const a = document.activeElement;
    if (!a || !box.contains(a)) { redraw(); return; }
    const id = a.getAttribute('data-focus'), row = a.getAttribute('data-row');
    redraw();
    if (a.isConnected) return;
    const xs = box.querySelectorAll('.vl-x');
    const to = (id && box.querySelector(`[data-focus="${id}"]`)) || (row !== null && xs[Math.min(+row, xs.length - 1)]) || box.querySelector('button:not(:disabled), input, select');
    (to || board).focus({ preventScroll: true });
  }
  function renderMeas() { keepFocus(meas, drawMeas); }
  function drawMeas() {
    countMeters();
    btnRecord.disabled = !metersNow().length;
    btnWipe.hidden = labFit.hidden = !table.rows.length;
    measBody.textContent = '';
    fit = null;
    if (!table.rows.length) { measBody.append(h('p', { class: 'vl-hint' }, `${metersNow().length ? '' : `${__('meas_connect')} `}${__('meas_hint')}`)); return; }
    const head = `<tr><td></td>${table.cols.map((c) => `<th scope="col">${tex(headTex(c))}</th>`).join('')}<td></td></tr>`;
    const rows = table.rows.map((r, i) => `<tr><th scope="row">${tex(String(i + 1))}</th>${table.cols.map((c) => `<td>${c.id in r && r[c.id] !== null ? tex(sig(r[c.id])) : rich(__('none'))}</td>`).join('')}`
      + `<td><button type="button" class="vl-x" data-row="${i}" aria-label="${esc(__('drop_row', { n: i + 1 }))}">×</button></td></tr>`).join('');
    const tw = h('div', { class: 'vl-tablewrap', html: `<table class="vl-table"><thead>${head}</thead><tbody>${rows}</tbody></table>` });
    measBody.append(tw);
    if (table.cols.length < 2) { measBody.append(h('p', { class: 'vl-hint' }, __('meas_two'))); return; }
    const [xc, yc] = axes(), side = h('div', { class: 'vl-graphside' });
    if (table.cols.length > 2) {
      const opts = table.cols.map((c) => ({ id: c.id, tex: quantityTex(c.type, c.n) }));
      side.append(seg('axis_x', opts, xc.id, (id) => { if (id === yc.id) table.y = xc.id; table.x = id; update(true); }),
        seg('axis_y', opts, yc.id, (id) => { if (id === xc.id) table.x = yc.id; table.y = id; update(true); }));
    }
    const gr = graph(xc, yc);
    if (gr) side.insertAdjacentHTML('beforeend', gr);
    if (fit) side.append(h('p', { class: 'vl-fit', html: tex(fitTex(xc, yc)) }));
    else if (chkFit.checked && table.rows.length > 1) side.append(h('p', { class: 'vl-hint' }, __('meas_same')));
    measBody.append(side);
  }
  btnRecord.addEventListener('click', record);
  chkFit.addEventListener('change', () => update(true));
  const emptyTable = () => { table.cols = []; table.rows = []; table.x = table.y = null; };
  btnWipe.addEventListener('click', () => { pushHistory(true); emptyTable(); update(true); });
  measBody.addEventListener('click', (e) => {
    const b = e.target.closest('.vl-x');
    if (!b) return;
    table.rows.splice(+b.getAttribute('data-row'), 1);
    if (!table.rows.length) { table.cols.length = 0; table.x = table.y = null; }
    update(true);
  });

  // ---------- the panel of the chosen part ----------
  function slider(name, min, max, step, value, show, set) {
    const inp = h('input', { type: 'range', min, max, step, value, 'aria-label': plainName(__(name)) }), out = h('output', { html: tex(show(value)), 'aria-live': 'off' });
    inp.setAttribute('aria-valuetext', plainStep(show(value)));
    const start = () => pushHistory();
    inp.addEventListener('pointerdown', start); inp.addEventListener('keydown', start);
    inp.addEventListener('input', () => { const v = Number(inp.value); set(v); out.innerHTML = tex(show(v)); inp.setAttribute('aria-valuetext', plainStep(show(v))); update(false); });
    return h('label', { class: 'vl-field' }, h('span', { class: 'vl-field-name', html: rich(__(name)) }), inp, out);
  }
  function choice(name, steps, value, set) {
    const s = h('select', { 'data-focus': name, 'aria-label': plainName(__(name)) });
    steps.forEach((step, i) => s.append(h('option', { value: String(i) }, plainStep(step[1]))));
    s.value = String(Math.max(0, steps.findIndex(([v]) => v === value)));
    s.addEventListener('change', () => { pushHistory(); set(steps[+s.value][0]); update(false); });
    return h('label', { class: 'vl-field vl-field--select' }, h('span', { class: 'vl-field-name', html: rich(__(name)) }), s);
  }
  // an option of a select cannot hold KaTeX: the same value in plain characters
  const plainStep = (t) => t.replace(/\{,\}/g, ',').replace(/\\,/g, ' ').replace(/\\text\{([^}]*)\}/g, '$1').replace(/\\Omega/g, 'Ω');
  const plainName = (t) => t.replace(/\$/g, '').replace(/_\\text\{(\w+)\}/g, ' $1');
  // what is chosen, in words: its name, its values or its reading, and a switch's state
  function describe(key, el, part) {
    if (part) return `${__(el.type)}, ${__(part === 'pa' ? 'probe_plus' : 'probe_minus')} ${el[part][0] + 1}, ${el[part][1] + 1}`;
    const out = [__(el.hidden ? `unknown_${el.type}` : el.type)];
    if (isMeter(el)) { const t = eng((sol.els[el.id] || {}).reading, el.type === 'ammeter' ? 'A' : 'V'); if (t) out.push(plainStep(t)); }
    else if (!el.hidden) for (const l of labelOf(el) || []) out.push(plainName(plainStep(l)));
    if (el.type === 'switch' && el.closed) out.push(__('closed'));
    return out.join(', ');
  }
  function announce(t) { if (say.textContent !== t) say.textContent = t; }
  function announceSel() { if (sel && sel.kind === 'el' && els.has(sel.key)) announce(describe(sel.key, els.get(sel.key), sel.part)); else announce(sel ? __('wire') : ''); }

  // an unknown part: its values are drawn by lot and hidden, to be found by measuring
  function hide(el) {
    if (el.type === 'battery') { el.E = Math.round((3 + 9 * Math.random()) * 10) / 10; el.Rs = Math.round((0.3 + 2.7 * Math.random()) * 10) / 10; }
    else { const pool = R_STEPS.filter((r) => r >= 5 && r <= 500); el.R = pool[Math.floor(Math.random() * pool.length)]; }
    el.hidden = true;
  }

  function buildPanel() { keepFocus(panel, drawPanel); }
  function drawPanel() {
    panel.textContent = '';
    const key = sel && sel.kind === 'el' ? sel.key : null, el = key ? els.get(key) : null;
    if (!sel || (key && !el)) { panel.append(h('p', { class: 'vl-hint' }, __('hint'))); return; }   // the column keeps its place, so the board never jumps
    panel.append(h('p', { class: 'vl-panel-title' }, __(el ? (el.hidden ? `unknown_${el.type}` : el.type) : 'wire')));
    const row = h('div', { class: 'vl-panel-row' });
    const button = (name, act, cls = '') => { const b = h('button', { type: 'button', class: `vl-btn ${cls}`, 'data-focus': name === 'reveal' || name === 'to_unknown' ? 'unknown' : name }, __(name)); b.addEventListener('click', act); row.append(b); };
    if (el) {
      if (el.hidden) button('reveal', () => { pushHistory(); el.hidden = false; buildPanel(); update(false); });
      else if (el.type === 'battery') {
        panel.append(slider('E', 0.5, 24, 0.1, el.E, (v) => `${num(v, 1)}\\,\\text{V}`, (v) => { el.E = v; }));
        panel.append(slider('Rs', 0, 10, 0.1, el.Rs, (v) => `${num(v, 1)}\\,\\Omega`, (v) => { el.Rs = v; }));
      } else if (el.type === 'resistor') {
        panel.append(slider('R', 0, R_STEPS.length - 1, 1, Math.max(0, R_STEPS.indexOf(el.R)), (i) => `${R_STEPS[i]}\\,\\Omega`, (i) => { el.R = R_STEPS[i]; }));
      } else if (el.type === 'rheostat') {
        panel.append(slider('R', 0, el.Rmax, el.Rmax / 100, el.R, (v) => ohms({ R: v, Rmax: el.Rmax }), (v) => { el.R = v; }));
        panel.append(choice('Rmax', RMAX_STEPS, el.Rmax, (v) => { el.R = Math.round(el.R / el.Rmax * 100) * v / 100; el.Rmax = v; buildPanel(); }));
      } else if (el.type === 'lamp') {
        panel.append(slider('Un', 1.5, 24, 0.5, el.Un, (v) => `${num(v, 1)}\\,\\text{V}`, (v) => { el.Un = v; }));
        panel.append(slider('Rn', 1, 100, 1, el.R, (v) => `${v}\\,\\Omega`, (v) => { el.R = v; }));
        const c = h('input', { type: 'checkbox' }); c.checked = el.real;
        c.addEventListener('change', () => { pushHistory(); el.real = c.checked; update(false); });
        panel.append(h('label', { class: 'vl-check vl-check--wide' }, c, h('span', {}, __('real'))));
      } else if (el.type === 'switch') {
        const c = h('input', { type: 'checkbox' }); c.checked = el.closed;
        c.addEventListener('change', () => { pushHistory(); el.closed = c.checked; update(true); });
        panel.append(h('label', { class: 'vl-check' }, c, h('span', {}, __('closed'))));
      } else if (el.type === 'ammeter') panel.append(choice('RA', RA_STEPS, el.R, (v) => { el.R = v; }));
      else if (el.type === 'voltmeter') panel.append(choice('RV', RV_STEPS, el.R, (v) => { el.R = v; }));
      if (!el.hidden && (el.type === 'battery' || el.type === 'resistor')) button('to_unknown', () => { pushHistory(); hide(el); buildPanel(); update(false); });
      if (el.type === 'battery' || isMeter(el)) button('flip', () => { pushHistory(); flip(key, el); update(true); });
    }
    button('remove', removeSelected, 'vl-btn--danger');
    panel.append(row);
  }

  // ---------- editing ----------
  function select(s) { sel = s; buildPanel(); }
  function flip(key, el) { if (isCell(key)) [el.pa, el.pb] = [el.pb, el.pa]; else el.flip = !el.flip; }
  function removeSelected() {
    if (!sel) return;
    pushHistory();
    for (const k of sel.kind === 'el' ? [sel.key] : sel.keys) els.delete(k);
    select(null); update(true); board.focus({ preventScroll: true });
  }
  function runOf(key) {                      // the whole wire: on through every point where it is the only way on (straight on over a bridge)
    const keys = [key];
    for (const end of ends(key)) {
      let node = end, prev = key;
      for (;;) {
        let inc = incident(node[0], node[1]).filter((k) => k !== prev);
        if (bridges.has(nkey(node))) inc = inc.filter((k) => k[0] === prev[0]);
        if (inc.length !== 1 || els.get(inc[0]).type !== 'wire' || keys.includes(inc[0])) break;
        keys.push(inc[0]);
        const [p, q] = ends(inc[0]); node = same(p, node) ? q : p; prev = inc[0];
      }
    }
    return keys;
  }
  const place = (type, key, params) => commit(key, make(type, params || {}));   // a new part on an edge (a wire there gives way)
  // where a voltmeter's box goes when it is to measure across the part on an edge: a free cell near the edge whose own
  // sides hold no part that the box would cover
  function cellFor(mid) {
    let best = null, bc = Infinity;
    for (let cy = 0; cy < NY - 1; cy++) for (let cx = 0; cx < NX - 1; cx++) {
      if (els.has(`m,${cx},${cy}`)) continue;
      const part = (k) => (els.has(k) && els.get(k).type !== 'wire' ? 1 : 0), any = (k) => (els.has(k) ? 1 : 0);
      const sides = [ekey('v', cx, cy), ekey('v', cx + 1, cy)], caps = [ekey('h', cx, cy), ekey('h', cx, cy + 1)];
      const c = Math.hypot(cx + 0.5 - mid[0], cy + 0.5 - mid[1]) + 10 * (part(sides[0]) + part(sides[1])) + 0.3 * (part(caps[0]) + part(caps[1]))
        + 0.05 * sides.concat(caps).reduce((a, k) => a + any(k), 0) + 0.001 * (cy + cx / 10);
      if (c < bc) { bc = c; best = [cx, cy]; }
    }
    return best;
  }
  function meterAcross(edgeKey) {            // key and probes of a voltmeter across an edge; the plus probe on terminal a (a battery's plus)
    const e = els.get(edgeKey), [a, b] = e ? terminals(edgeKey, e) : ends(edgeKey), cell = cellFor([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]);
    return cell ? { key: `m,${cell[0]},${cell[1]}`, pa: a, pb: b } : null;
  }
  function meterDrop(x, y) {                 // a voltmeter let go at (x, y): across the part under it, or in the cell under it
    const ed = nearEdge(x, y), e = els.get(ed.key);
    if (e && e.type !== 'wire' && ed.dist < 0.3 * C) return meterAcross(ed.key);
    const cx = Math.floor((x - PAD) / C), cy = Math.floor((y - PAD) / C);
    if (!validCell(cx, cy) || els.has(`m,${cx},${cy}`)) return null;
    const [a, b] = e ? terminals(ed.key, e) : ends(ed.key);
    return { key: `m,${cx},${cy}`, pa: a, pb: b };
  }
  function placeAuto(type) {                 // the free edge nearest to the middle of the board
    const cx = (NX - 1) / 2, cy = (NY - 1) / 2;
    if (type === 'voltmeter') {              // across the chosen part, or in the middle with its probes on the cell's top corners
      const on = sel && sel.kind === 'el' && !isCell(sel.key) && els.has(sel.key) ? sel.key : null, cell = on ? null : cellFor([cx, cy]);
      const m = on ? meterAcross(on) : cell && { key: `m,${cell[0]},${cell[1]}`, pa: [cell[0], cell[1]], pb: [cell[0] + 1, cell[1]] };
      if (!m) return;
      pushHistory(); commit(m.key, make(type, { pa: m.pa, pb: m.pb })); select({ kind: 'el', key: m.key }); update(true);
      return;
    }
    let best = null, bd = Infinity;
    for (const d of ['h', 'v']) for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) {
      const key = ekey(d, x, y);
      if (!validEdge(d, x, y) || els.has(key)) continue;
      const [p, q] = ends(key), dist = Math.hypot((p[0] + q[0]) / 2 - cx, (p[1] + q[1]) / 2 - cy) + (d === 'v' ? 0.01 : 0);
      if (dist < bd) { bd = dist; best = key; }
    }
    if (!best) return;
    pushHistory(); place(type, best); select({ kind: 'el', key: best }); update(true);
  }
  function moveSelected(dx, dy, rotate) {
    if (!sel || sel.kind !== 'el') return;
    const [d, xs, ys] = sel.key.split(','), el = els.get(sel.key);
    if (d === 'm') {                         // a voltmeter: its box from cell to cell, or the chosen probe from point to point
      if (rotate) return;
      if (sel.part) {
        const n = [el[sel.part][0] + dx, el[sel.part][1] + dy];
        if (n[0] < 0 || n[1] < 0 || n[0] >= NX || n[1] >= NY || bridges.has(nkey(n))) return;
        pushHistory(); el[sel.part] = n; update(true);
        return;
      }
      const nk = `m,${+xs + dx},${+ys + dy}`;
      if (!validCell(+xs + dx, +ys + dy) || els.has(nk)) return;
      pushHistory(); els.delete(sel.key); els.set(nk, el); sel = { kind: 'el', key: nk }; update(true);
      return;
    }
    const nd = rotate ? (d === 'h' ? 'v' : 'h') : d, nk = ekey(nd, +xs + dx, +ys + dy);
    if (!validEdge(nd, +xs + dx, +ys + dy) || !freeFor(nk, sel.key)) return;
    pushHistory();
    els.delete(sel.key); els.set(nk, el);
    sel = { kind: 'el', key: nk }; update(true);
  }
  function toggleBridge(n) {                 // four wires that meet: crossing without joining, or joined again
    if (incident(n[0], n[1]).length < 4 || probed(n)) return false;
    pushHistory();
    if (!bridges.delete(nkey(n))) bridges.add(nkey(n));
    return true;
  }

  // ---------- pointer ----------
  const localXY = (cx, cy) => { const r = svg.getBoundingClientRect(); return [cx - r.left, cy - r.top]; };
  const local = (e) => localXY(e.clientX, e.clientY);
  function nearNode(x, y) {
    const gx = Math.max(0, Math.min(NX - 1, Math.round((x - PAD) / C))), gy = Math.max(0, Math.min(NY - 1, Math.round((y - PAD) / C)));
    return { n: [gx, gy], dist: Math.hypot(x - px(gx), y - py(gy)) };
  }
  function nearEdge(x, y) {
    const fx = (x - PAD) / C, fy = (y - PAD) / C;
    const hx = Math.max(0, Math.min(NX - 2, Math.floor(fx))), hy = Math.max(0, Math.min(NY - 1, Math.round(fy)));
    const vx = Math.max(0, Math.min(NX - 1, Math.round(fx))), vy = Math.max(0, Math.min(NY - 2, Math.floor(fy)));
    const dh = Math.hypot(Math.max(0, hx - fx, fx - hx - 1), fy - hy) * C, dv = Math.hypot(fx - vx, Math.max(0, vy - fy, fy - vy - 1)) * C;
    return dh <= dv ? { key: ekey('h', hx, hy), dist: dh } : { key: ekey('v', vx, vy), dist: dv };
  }
  const segDist = (x, y, p, q) => {
    const dx = q[0] - p[0], dy = q[1] - p[1], t = Math.max(0, Math.min(1, ((x - p[0]) * dx + (y - p[1]) * dy) / (dx * dx + dy * dy)));
    return Math.hypot(x - p[0] - t * dx, y - p[1] - t * dy);
  };
  // what is under the pointer: a probe's handle, a voltmeter's box, a point (a wire starts there), a part or a wire on
  // an edge, or nothing (a finger that starts on nothing scrolls the page)
  function hitAt(x, y) {
    let probe = null;
    for (const [key, el] of els) {
      if (!isCell(key)) continue;
      for (const which of ['pa', 'pb']) {
        const g = probeGeo(key, el, which), d = segDist(x, y, g.h0, g.h1);
        if (d < 12 && (!probe || d < probe.d)) probe = { kind: 'probe', key, which, d, m: Math.hypot(x - g.mid[0], y - g.mid[1]) };
      }
    }
    const n = nearNode(x, y);
    if (probe && probe.m < n.dist) return probe;
    const [hl, hw] = HALF[view === 'kaavio' ? 1 : 0].voltmeter, bw = hl * C / 100 * GROW, bh = hw * C / 100 * GROW;
    for (const key of els.keys()) {
      if (!isCell(key)) continue;
      const [mx, my] = cellMid(key);
      if (Math.abs(x - mx) <= bw && Math.abs(y - my) <= bh) return { kind: 'meter', key };
    }
    if (n.dist < 0.3 * C) return { kind: 'node', n: n.n };
    if (probe) return probe;
    const ed = nearEdge(x, y);
    if (ed.dist < 0.36 * C && els.has(ed.key)) return { kind: 'edge', key: ed.key };
    return null;
  }
  function extendWire(drag, target) {        // one grid step at a time from the wire's head (a drag's or the pen's) towards the target
    let guard = 0;
    while ((drag.head[0] !== target[0] || drag.head[1] !== target[1]) && guard++ < 40) {
      const dx = target[0] - drag.head[0], dy = target[1] - drag.head[1];
      const next = Math.abs(dx) >= Math.abs(dy) ? [drag.head[0] + Math.sign(dx), drag.head[1]] : [drag.head[0], drag.head[1] + Math.sign(dy)];
      const key = between(drag.head, next), back = drag.path.length > 1 && drag.path[drag.path.length - 2].join() === next.join();
      if (back) {
        const step = drag.steps.pop(); drag.path.pop();
        if (step.added) els.delete(step.key);
      } else {
        const added = !els.has(key);
        if (added) place('wire', key);
        drag.steps.push({ key, added }); drag.path.push(next);
      }
      drag.head = next;
    }
  }
  // a finger that starts on a part, a point or a probe works the board; one that starts on empty board scrolls the page
  board.addEventListener('touchstart', (e) => {
    if (e.touches.length !== 1) return;
    const [x, y] = localXY(e.touches[0].clientX, e.touches[0].clientY);
    if (hitAt(x, y) && e.cancelable) e.preventDefault();
  }, { passive: false });
  board.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    if (pen) penEnd();
    const [x, y] = local(e), hit = hitAt(x, y);
    hover = null;
    if (!hit) { drag = { mode: 'empty' }; return; }
    board.setPointerCapture(e.pointerId);
    if (hit.kind === 'node') drag = { mode: 'wire', head: hit.n, path: [hit.n], steps: [], before: snapshot() };
    else if (hit.kind === 'probe') {
      // drawn a moment later: a drawing here would take away the element under the finger before its touchstart is
      // sent, the touchstart would never reach the board, and the page would scroll
      drag = { mode: 'probe', key: hit.key, which: hit.which, before: snapshot(), moved: false }; select({ kind: 'el', key: hit.key, part: hit.which }); setTimeout(() => update(false), 0);
    }
    else drag = { mode: 'press', key: hit.key, x, y };
    e.preventDefault(); board.focus({ preventScroll: true });
  });
  board.addEventListener('pointermove', (e) => {
    const [x, y] = local(e);
    if (drag && drag.mode === 'empty' && !e.buttons) drag = null;   // let go outside the board
    if (!drag || drag.mode === 'empty') {
      if (e.pointerType !== 'mouse' || drag) return;
      const hit = hitAt(x, y), was = hover;
      hover = hit && hit.kind === 'node' ? hit.n : null;
      board.style.cursor = !hit ? '' : hit.kind === 'node' ? 'crosshair' : hit.kind === 'edge' && els.get(hit.key).type === 'wire' ? 'pointer' : 'grab';
      if (String(was) !== String(hover)) render();
      return;
    }
    if (drag.mode === 'wire') {
      const n = nearNode(x, y);
      if (n.dist < 0.45 * C && (n.n[0] !== drag.head[0] || n.n[1] !== drag.head[1])) { extendWire(drag, n.n); update(true); }
    } else if (drag.mode === 'probe') {
      const n = nearNode(x, y), el = els.get(drag.key);
      if (n.dist < 0.6 * C && !same(n.n, el[drag.which]) && !bridges.has(nkey(n.n))) { el[drag.which] = n.n; drag.moved = true; update(true); }
    } else if (drag.mode === 'press') {
      if (Math.hypot(x - drag.x, y - drag.y) > 8 && els.get(drag.key).type !== 'wire') { drag = { mode: 'move', key: drag.key }; board.style.cursor = 'grabbing'; }
    }
    if (drag.mode === 'move') {
      let key;
      if (isCell(drag.key)) { const cx = Math.floor((x - PAD) / C), cy = Math.floor((y - PAD) / C), k = `m,${cx},${cy}`; key = validCell(cx, cy) && (k === drag.key || !els.has(k)) ? k : null; }
      else { const ed = nearEdge(x, y); key = ed.dist < 0.6 * C && freeFor(ed.key, drag.key) ? ed.key : null; }
      if (!ghost || ghost.key !== key) { ghost = { key: key === drag.key ? null : key, el: els.get(drag.key) }; render(); }
    }
  });
  const endDrag = (e) => {
    if (!drag) return;
    const d = drag, up = e.type === 'pointerup'; drag = null; board.style.cursor = '';
    if (d.mode === 'empty') { if (up && sel) { select(null); update(false); } if (up) board.focus({ preventScroll: true }); return; }
    if (d.mode === 'wire') {
      if (d.steps.some((s) => s.added)) { if (hist[hist.length - 1] !== d.before) hist.push(d.before); select(null); }
      else { if (sel) select(null); if (up && d.path.length === 1 && !d.steps.length) toggleBridge(d.head); }
      update(true);
    } else if (d.mode === 'probe') {
      if (d.moved && hist[hist.length - 1] !== d.before) hist.push(d.before);
      update(true);
    } else if (d.mode === 'press' && up) {
      const el = els.get(d.key);
      if (el.type === 'wire') select({ kind: 'run', keys: runOf(d.key) });
      else { if (el.type === 'switch') { pushHistory(); el.closed = !el.closed; } select({ kind: 'el', key: d.key }); }
      update(true);
      if (el.type !== 'wire' && window.matchMedia('(max-width:67.99rem)').matches) panel.scrollIntoView({ block: 'nearest' });   // the panel is under the board there
    } else if (d.mode === 'move') {
      const target = ghost && ghost.key; ghost = null;
      if (target && up) { pushHistory(); const el = els.get(d.key); els.delete(d.key); els.set(target, el); select({ kind: 'el', key: target }); }
      update(true);
    }
  };
  board.addEventListener('pointerup', endDrag);
  board.addEventListener('pointercancel', endDrag);
  board.addEventListener('pointerleave', () => { if (!drag && hover) { hover = null; render(); } });
  board.addEventListener('contextmenu', (e) => e.preventDefault());   // a long press is the start of a drag, not a menu

  // a new part: dragged from the palette to an edge, or (a click, the keyboard) put on the free edge nearest to the middle
  palette.addEventListener('pointerdown', (e) => {
    const b = e.target.closest('.vl-part');
    if (!b || e.button) return;
    const type = b.getAttribute('data-type'), x0 = e.clientX, y0 = e.clientY;
    let moved = false;
    b.setPointerCapture(e.pointerId);
    const move = (ev) => {
      if (!moved && Math.hypot(ev.clientX - x0, ev.clientY - y0) < 8) return;
      moved = true;
      const [x, y] = local(ev), ed = nearEdge(x, y), inside = x > -0.3 * C && y > -0.3 * C && x < svg.clientWidth + 0.3 * C && y < svg.clientHeight + 0.3 * C;
      const el = ghost ? ghost.el : make(type, {});
      let key = null;
      if (type === 'voltmeter') { const m = inside ? meterDrop(x, y) : null; if (m) { key = m.key; el.pa = m.pa; el.pb = m.pb; } }
      else key = inside && ed.dist < 0.7 * C && freeFor(ed.key) ? ed.key : null;
      const sig0 = `${key}|${el.pa}|${el.pb}`;
      if (!ghost || ghost.sig !== sig0) { ghost = { key, el, sig: sig0 }; render(); }
    };
    const up = (ev) => {
      b.removeEventListener('pointermove', move); b.removeEventListener('pointerup', up); b.removeEventListener('pointercancel', up);
      const g = ghost; ghost = null;
      if (moved && g && g.key && ev.type === 'pointerup') { pushHistory(); commit(g.key, g.el); select({ kind: 'el', key: g.key }); update(true); }
      else if (moved) render();
      b.dataset.dragged = moved && ev.type === 'pointerup' ? '1' : '';
    };
    b.addEventListener('pointermove', move); b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up);
  });
  palette.addEventListener('click', (e) => {
    const b = e.target.closest('.vl-part');
    if (!b) return;
    if (b.dataset.dragged) { b.dataset.dragged = ''; return; }
    placeAuto(b.getAttribute('data-type'));
  });

  // ---------- keyboard ----------
  // every part, voltmeter and whole wire on the board, row by row, for stepping through them
  function things() {
    const seen = new Set(), out = [];
    const at = (k) => { const [d, x, y] = k.split(','); return +y * 100 + +x + (d === 'h' ? 0 : d === 'v' ? 0.5 : 0.75); };
    for (const k of [...els.keys()].sort((p, q) => at(p) - at(q))) {
      if (seen.has(k)) continue;
      if (els.get(k).type !== 'wire') out.push({ kind: 'el', key: k });
      else { const keys = runOf(k); for (const w of keys) seen.add(w); out.push({ kind: 'run', keys }); }
    }
    return out;
  }
  function step(dir) {
    const list = things();
    if (!list.length) return;
    const i = sel ? list.findIndex((t) => (sel.kind === 'el' ? t.key === sel.key : t.kind === 'run' && t.keys.includes(sel.keys[0]))) : -1;
    select(list[i < 0 ? (dir > 0 ? 0 : list.length - 1) : (i + dir + list.length) % list.length]); update(false); announceSel();
  }
  function penSay() { announce(`${__('wire')} ${pen.head[0] + 1}, ${pen.head[1] + 1}${pen.down ? `, ${__('pen_down')}` : ''}`); }
  function penUp() {
    if (pen.down && pen.steps.some((s) => s.added) && hist[hist.length - 1] !== pen.before) hist.push(pen.before);
    pen.down = false; pen.steps = []; pen.path = [pen.head];
  }
  function penStart() {                      // from the chosen part's plus end, or the middle of the board
    const from = sel && sel.kind === 'el' && !isCell(sel.key) ? terminals(sel.key, els.get(sel.key))[0] : [Math.floor((NX - 1) / 2), Math.floor((NY - 1) / 2)];
    pen = { head: from, path: [from], steps: [], down: false, before: null };
    select(null); update(false); penSay();
  }
  function penEnd() { penUp(); pen = null; update(true); }
  function penKey(k) {
    const move = { arrowleft: [-1, 0], arrowright: [1, 0], arrowup: [0, -1], arrowdown: [0, 1] }[k];
    if (move) {
      const n = [pen.head[0] + move[0], pen.head[1] + move[1]];
      if (n[0] >= 0 && n[1] >= 0 && n[0] < NX && n[1] < NY) { if (pen.down) { extendWire(pen, n); update(true); } else { pen.head = n; pen.path = [n]; update(false); } }
      penSay();
    } else if (k === 'enter' || k === ' ') {
      if (pen.down) { penUp(); update(true); } else { pen.down = true; pen.before = snapshot(); pen.path = [pen.head]; pen.steps = []; update(false); }
      penSay();
    } else if (k === 'b') { penUp(); toggleBridge(pen.head); update(true); penSay(); }
    else if (k === 'escape' || k === 'j') { penEnd(); announce(''); }
    else return false;
    return true;
  }
  board.addEventListener('keydown', (e) => {
    const k = e.key;
    if ((e.ctrlKey || e.metaKey) && k.toLowerCase() === 'z') { if (pen) penEnd(); undo(); e.preventDefault(); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;   // the browser's own shortcuts (reload, find, print)
    if (pen) { if (penKey(k.toLowerCase())) e.preventDefault(); return; }
    if (k.toLowerCase() === 's') { step(e.shiftKey ? -1 : 1); e.preventDefault(); return; }
    if (k.toLowerCase() === 'j') { penStart(); e.preventDefault(); return; }
    if (!sel) return;
    const el = sel.kind === 'el' ? els.get(sel.key) : null;
    if (k === 'Delete' || k === 'Backspace') removeSelected();
    else if (k === 'Escape') { select(null); update(false); }
    else if (k === 'ArrowLeft') moveSelected(-1, 0);
    else if (k === 'ArrowRight') moveSelected(1, 0);
    else if (k === 'ArrowUp') moveSelected(0, -1);
    else if (k === 'ArrowDown') moveSelected(0, 1);
    else if (k.toLowerCase() === 'r') moveSelected(0, 0, true);
    else if (el && k.toLowerCase() === 'f') { pushHistory(); flip(sel.key, el); update(true); }
    else if (el && isCell(sel.key) && k.toLowerCase() === 'p') { sel = { kind: 'el', key: sel.key, part: !sel.part ? 'pa' : sel.part === 'pa' ? 'pb' : undefined }; update(false); }   // box, plus probe, minus probe
    else if (el && el.type === 'switch' && (k === ' ' || k === 'Enter')) { pushHistory(); el.closed = !el.closed; buildPanel(); update(true); }
    else return;
    e.preventDefault();
    announceSel();
  });
  board.addEventListener('blur', () => { if (pen) penEnd(); });

  // ---------- the bar ----------
  btnView.addEventListener('click', () => {
    view = view === 'kaavio' ? 'kuva' : 'kaavio';
    btnView.setAttribute('aria-pressed', String(view === 'kaavio'));
    mount.classList.toggle('vl--kaavio', view === 'kaavio');
    buildPalette(); update(false);
  });
  chkCurrent.addEventListener('change', () => update(false));
  chkValues.addEventListener('change', () => update(false));
  selSpeed.addEventListener('change', run);
  btnUndo.addEventListener('click', undo);
  btnClear.addEventListener('click', () => { if (!els.size) return; pushHistory(); els.clear(); bridges.clear(); select(null); update(true); });
  selPreset.addEventListener('change', () => { const k = selPreset.value; if (k) { pushHistory(table.rows.length > 0); emptyTable(); preset(k); select(null); update(true); } });   // (rows of another circuit would join the fitted line; Kumoa brings them back)

  selPreset.addEventListener('blur', () => { selPreset.value = ''; });

  // ---------- ready-made circuits ----------
  // each is drawn in a block of three cells by two (the smallest board is four by six), from the same corner as the
  // circuit the lab starts with
  function preset(name) {
    const x0 = Math.floor((NX - 4) / 2), y0 = Math.floor((NY - 3) / 2);
    const P = (type, d, x, y, params) => place(type, ekey(d, x0 + x, y0 + y), params);
    const W = (...edges) => edges.forEach(([d, x, y]) => P('wire', d, x, y));
    const V = (cx, cy, pa, pb) => commit(`m,${x0 + cx},${y0 + cy}`, make('voltmeter', { pa: [x0 + pa[0], y0 + pa[1]], pb: [x0 + pb[0], y0 + pb[1]] }));
    els.clear(); bridges.clear();
    const frame = () => W(['v', 0, 1], ['h', 0, 0], ['h', 0, 2], ['h', 2, 2], ['v', 3, 1]);   // the loop without its top right, right and bottom middle
    if (name === 'p_lamp') {
      P('battery', 'v', 0, 0); frame(); P('switch', 'h', 1, 0); W(['h', 2, 0], ['h', 1, 2]); P('lamp', 'v', 3, 0);
    } else if (name === 'p_series') {
      P('battery', 'v', 0, 0); frame(); P('lamp', 'h', 1, 0); P('lamp', 'h', 2, 0); W(['v', 3, 0]); P('ammeter', 'h', 1, 2, { flip: true });
    } else if (name === 'p_parallel') {
      P('battery', 'v', 0, 0); W(['v', 0, 1], ['h', 0, 0], ['h', 1, 0], ['h', 2, 0], ['h', 1, 2], ['h', 2, 2], ['v', 2, 1], ['v', 3, 1]);
      P('lamp', 'v', 2, 0); P('lamp', 'v', 3, 0); P('ammeter', 'h', 0, 2, { flip: true });
    } else if (name === 'p_divider') {
      P('battery', 'v', 0, 0); frame(); W(['h', 1, 0], ['h', 2, 0], ['h', 1, 2]); P('resistor', 'v', 3, 0, { R: 20 }); P('resistor', 'v', 3, 1, { R: 10 });
      V(1, 1, [3, 1], [3, 2]);
    } else if (name === 'p_measure') {
      P('battery', 'v', 0, 0); frame(); P('switch', 'h', 1, 0, { closed: true }); W(['h', 2, 0]); P('lamp', 'v', 3, 0); P('ammeter', 'h', 1, 2, { flip: true });
      V(1, 0, [3, 0], [3, 1]);
    } else if (name === 'p_load') {   // three rows tall: the voltmeter's leads stand clear of each other and of the ammeter
      const b = P('battery', 'v', 0, 0); hide(b);
      W(['v', 0, 1], ['v', 0, 2], ['h', 0, 0], ['h', 1, 0], ['h', 0, 3], ['h', 1, 3], ['h', 2, 3], ['v', 3, 0], ['v', 3, 2]); P('ammeter', 'h', 2, 0); P('rheostat', 'v', 3, 1, { R: 20, Rmax: 100 });
      V(1, 1, [1, 0], [1, 3]);   // (the battery's two sides, clear of its label)
    }
  }

  // ---------- start: one loop of a battery, an open switch and a lamp ----------
  measure(true); preset('p_lamp'); buildPalette(); buildPanel(); update(true);
  let lastW = wrap.clientWidth;
  window.addEventListener('resize', () => { if (wrap.clientWidth !== lastW) { lastW = wrap.clientWidth; measure(false); update(true); } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => render());

  // for the tests and, later, a guided investigation: build and read a circuit without the pointer
  const screen = (p) => { const r = svg.getBoundingClientRect(); return [r.left + p[0], r.top + p[1]]; };
  window.virtapiirilabra = {
    clear() { els.clear(); bridges.clear(); select(null); update(true); },
    place(type, d, x, y, params) { const el = place(type, ekey(d, x, y), params); update(true); return el.id; },
    voltmeter(cx, cy, pa, pb, params) { const el = commit(`m,${cx},${cy}`, make('voltmeter', { pa, pb, ...params })); update(true); return el.id; },
    wire(points) { for (let i = 1; i < points.length; i++) place('wire', between(points[i - 1], points[i])); update(true); },
    bridge(x, y) { const ok = toggleBridge([x, y]); update(true); return ok; },
    preset(name) { preset(name); select(null); update(true); },
    select(d, x, y) { select({ kind: 'el', key: ekey(d, x, y) }); update(false); },
    record,
    point(x, y) { return screen([px(x), py(y)]); },
    cell(cx, cy) { return screen(cellMid(`m,${cx},${cy}`)); },
    probe(cx, cy, which) { return screen(probeGeo(`m,${cx},${cy}`, els.get(`m,${cx},${cy}`), which).mid); },
    undo,
  };
})();
