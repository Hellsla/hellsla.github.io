// Virtapiirilabra: a free DC circuit builder. The board is a grid of points; a component sits on the edge between two
// neighbouring points and a wire is drawn along the edges from point to point, so the same circuit is a picture of
// real parts in one view and a circuit diagram of IEC symbols in the other (the Kytkentäkaavio button). The physics is
// model.js (CircuitModel.solve), which is solved again after every change; this file only builds, draws and edits.
//   - drag a component from the palette to an edge (onto a wire: it takes the wire's place, as a meter put in series)
//   - drag from a point to draw a wire along the grid; going back over the wire just drawn takes it away
//   - drag a component to move it, tap it to choose it (a switch also opens or closes); the panel sets its values
//   - a meter shows its own reading beside it; nothing else is measured for the student
// Every text comes from the strings block (__('key')); every label on the board is LaTeX (KaTeX) in a layer over the
// SVG. window.simState carries the circuit, the solution and the label boxes for the tests.
(() => {
  'use strict';
  const M = window.CircuitModel, mount = document.getElementById('virtapiirilabra');
  if (!M || !mount) return;

  // ---------- texts and numbers ----------
  const STR = window.flLabStrings;
  const fillStr = (s, v) => s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && Object.prototype.hasOwnProperty.call(v, n) ? String(v[n]) : m));
  const __ = STR ? (k, v) => (typeof STR[k] === 'string' ? fillStr(STR[k], v) : k) : window.__;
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
  const num = (x, d) => x.toFixed(d).replace('.', '{,}');
  const unitTex = (prefix, unit) => (unit === 'Ω' ? (prefix ? `\\text{${prefix}}\\Omega` : '\\Omega') : `\\text{${prefix}${unit}}`);
  // three significant figures with an SI prefix: 0,375 A is 375 mA, 4,5 V is 4,50 V
  function eng(x, unit) {
    if (!Number.isFinite(x)) return null;
    const ax = Math.abs(x);
    if (ax < 5e-10) return `0{,}00\\,${unitTex('', unit)}`;
    const P = [[1e6, 'M'], [1e3, 'k'], [1, ''], [1e-3, 'm'], [1e-6, 'µ'], [1e-9, 'n']];
    let i = P.findIndex(([f]) => ax >= f * 0.9995);
    if (i < 0) i = P.length - 1;
    const m = x / P[i][0], am = Math.abs(m);
    return `${num(m, am >= 99.95 ? 0 : am >= 9.995 ? 1 : 2)}\\,${unitTex(P[i][1], unit)}`;
  }

  // ---------- the parts ----------
  const TYPES = ['battery', 'resistor', 'lamp', 'switch', 'ammeter', 'voltmeter'];
  const DEFAULTS = { battery: { E: 6, Rs: 0 }, resistor: { R: 10 }, lamp: { R: 12, Un: 6, real: false }, switch: { closed: false },
                     ammeter: { R: 0.01 }, voltmeter: { R: 1e7 }, wire: {} };
  const R_STEPS = [];
  for (let r = 1; r <= 20; r++) R_STEPS.push(r);
  for (let r = 25; r <= 100; r += 5) R_STEPS.push(r);
  R_STEPS.push(120, 150, 180, 200, 250, 300, 400, 500, 600, 800, 1000);
  const RA_STEPS = [[0.001, '0{,}001\\,\\Omega'], [0.01, '0{,}01\\,\\Omega'], [0.1, '0{,}1\\,\\Omega'], [1, '1\\,\\Omega']];
  const RV_STEPS = [[1e4, '10\\,\\text{k}\\Omega'], [1e5, '100\\,\\text{k}\\Omega'], [1e6, '1\\,\\text{M}\\Omega'], [1e7, '10\\,\\text{M}\\Omega']];
  // figure palette (templates/site.css): one meaning per colour
  const INK = '#1f2933', MUTED = '#6b7480', LINE = '#c9c2b2', PAPER = '#fffdf8', METAL = '#8a96a3', STEEL = '#5b6675', CURR = '#7048e8',
        HOT = '#c92a2a', HEAT = '#e8590c', SAND = '#f1dfb5', SAND_D = '#a97a35', ACCENT = '#1a4d2e';
  const BAND = [INK, '#7b4a23', HOT, HEAT, '#f2c200', '#2f9e44', '#1971c2', CURR, METAL, '#ffffff'];
  const mix = (c1, c2, t) => {
    const a = parseInt(c1.slice(1), 16), b = parseInt(c2.slice(1), 16), f = (s) => Math.round(((a >> s) & 255) + (((b >> s) & 255) - ((a >> s) & 255)) * t);
    return `rgb(${f(16)},${f(8)},${f(0)})`;
  };
  // half length and half width of a part's body in the picture [0] and in the diagram [1], in hundredths of a cell
  const HALF = [{ battery: [32, 15], resistor: [25, 10], lamp: [18, 18], switch: [27, 16], ammeter: [40, 20], voltmeter: [40, 20] },
                { battery: [7, 16], resistor: [24, 10], lamp: [15, 15], switch: [16, 14], ammeter: [16, 16], voltmeter: [16, 16] }];
  const BADGE = [-39, -19];        // the letter badge of a meter in the picture, from the middle of its box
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
        case 'lamp': return `<circle cx="50" cy="0" r="14" fill="${PAPER}" stroke="${INK}" stroke-width="2"/><path d="M40.1 -9.9L59.9 9.9M40.1 9.9L59.9 -9.9" stroke="${INK}" stroke-width="2"/>`;
        case 'switch': return `<path d="${el.closed ? 'M36 0H64' : 'M36 0L61 -13'}" stroke="${INK}" stroke-width="2" stroke-linecap="round"/><circle cx="36" cy="0" r="2.8" fill="${INK}"/><circle cx="64" cy="0" r="2.8" fill="${INK}"/>`;
        default: return `<circle cx="50" cy="0" r="15" fill="${PAPER}" stroke="${INK}" stroke-width="2"/>${plus(28)}`;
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
          + bands.map((c, i) => `<rect x="${34 + 7 * i}" y="-8.4" width="4" height="16.8" fill="${c}"/>`).join('')
          + `<rect x="63" y="-8.4" width="4" height="16.8" fill="#c9a227"/>`;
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
          + `<circle cx="${tx}" cy="${ty}" r="4.2" fill="${HOT}"/><path d="M${tx - 2.3} ${ty}h4.6M${tx} ${ty - 2.3}v4.6" stroke="${PAPER}" stroke-width="1.1"/><circle cx="${-tx}" cy="${-ty}" r="4.2" fill="${INK}"/>`
          + (icon ? '' : `<circle cx="${BADGE[0]}" cy="${BADGE[1]}" r="8.5" fill="${INK}"/>`));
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
  const palette = h('div', { class: 'vl-palette', role: 'toolbar', 'aria-label': __('palette') });
  const bar = h('div', { class: 'vl-bar' });
  const board = h('div', { class: 'vl-board', tabindex: '0', role: 'application', 'aria-label': __('board') });
  const wrap = h('div', { class: 'vl-boardwrap' }, board);
  const panel = h('div', { class: 'vl-panel' });
  const status = h('p', { class: 'vl-status', role: 'status' });
  mount.append(palette, bar, h('div', { class: 'vl-stage' }, h('div', { class: 'vl-main' }, wrap, status), panel));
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
  const btnUndo = h('button', { type: 'button', class: 'vl-btn' }, __('undo')), btnClear = h('button', { type: 'button', class: 'vl-btn' }, __('clear'));
  bar.append(btnView, labCurrent, selSpeed, labValues, h('span', { class: 'vl-bar-end' }, btnUndo, btnClear));

  // ---------- state ----------
  let PAD = 44, NX = 0, NY = 0, C = 80, view = 'kuva';   // PAD: the margin round the grid, room for a label above the top row
  const els = new Map();           // edge key -> element
  let nextId = 1, sol = { els: {}, shorted: [], ok: true }, sel = null, drag = null, hover = null, ghost = null;
  const hist = [], phase = new Map();
  let flows = [], labelBoxes = [];
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const ekey = (d, x, y) => `${d},${x},${y}`;
  const ends = (key) => { const [d, xs, ys] = key.split(','), x = +xs, y = +ys; return d === 'h' ? [[x, y], [x + 1, y]] : [[x, y], [x, y + 1]]; };
  const validEdge = (d, x, y) => x >= 0 && y >= 0 && (d === 'h' ? x < NX - 1 && y < NY : x < NX && y < NY - 1);
  const between = (p, q) => (p[1] === q[1] ? ekey('h', Math.min(p[0], q[0]), p[1]) : ekey('v', p[0], Math.min(p[1], q[1])));
  const px = (x) => PAD + x * C, py = (y) => PAD + y * C;
  const terminals = (key, el) => { const [p, q] = ends(key); return el.flip ? [q, p] : [p, q]; };
  const freeFor = (key, own) => { const e = els.get(key); return !e || key === own || e.type === 'wire'; };
  const incident = (x, y) => [ekey('h', x - 1, y), ekey('h', x, y), ekey('v', x, y - 1), ekey('v', x, y)].filter((k) => els.has(k));
  const make = (type, params) => ({ id: `e${nextId++}`, type, flip: false, ...DEFAULTS[type], ...params });

  function snapshot() { return JSON.stringify([...els]); }
  function pushHistory() { const s = snapshot(); if (hist[hist.length - 1] !== s) { hist.push(s); if (hist.length > 200) hist.shift(); } }
  function restore(s) { els.clear(); for (const [k, e] of JSON.parse(s)) els.set(k, e); }
  function undo() {
    const now = snapshot();
    while (hist.length && hist[hist.length - 1] === now) hist.pop();
    if (!hist.length) return;
    restore(hist.pop()); sel = null; buildPanel(); update(true);
  }

  // ---------- solving ----------
  function solveNow() {
    const list = [];
    for (const [key, el] of els) {
      const [a, b] = terminals(key, el);
      list.push({ ...el, a: a.join(','), b: b.join(','), len: 1 });
    }
    sol = M.solve(list);
  }

  // ---------- drawing ----------
  function measure(first) {
    const W = wrap.clientWidth || 600;
    if (first) { const [cx, cy] = W >= 900 ? [10, 5] : W >= 620 ? [7, 5] : W >= 440 ? [5, 6] : [4, 6]; NX = cx + 1; NY = cy + 1; }
    PAD = W < 560 ? 36 : 44;                // never less than half a meter's box
    C = Math.max(48, Math.min(96, Math.floor((W - 2 * PAD) / (NX - 1) / 4) * 4));   // a multiple of 4: the current dots are a quarter of a cell apart
  }

  function labelOf(el, r) {
    switch (el.type) {
      case 'battery': return [`${num(el.E, 1)}\\,\\text{V}`].concat(el.Rs > 0 ? [`R_\\text{s} = ${num(el.Rs, 1)}\\,\\Omega`] : []);
      case 'resistor': return [`${el.R}\\,\\Omega`];
      case 'lamp': return el.real ? [`${num(el.Un, 1)}\\,\\text{V}`, `${num(el.Un / el.R, 2)}\\,\\text{A}`] : [`${el.R}\\,\\Omega`];
      default: return null;
    }
  }

  function partIcon(type, kaavio) {
    const el = make(type, {}); nextId--;
    const wires = leads(el, kaavio).map(([a, b]) => `M${a ? 50 + (a - 50) / GROW : 6} 0H${b < 100 ? 50 + (b - 50) / GROW : 94}`).join('');
    const wire = kaavio ? `<path d="${wires}" stroke="${INK}" stroke-width="2" fill="none"/>`
      : `<path d="${wires}" stroke="${STEEL}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="${wires}" stroke="#c9d1da" stroke-width="2.6" stroke-linecap="round" fill="none"/>`;
    const letter = type === 'ammeter' || type === 'voltmeter' ? `<span class="vl-icon-sym">${rich(__(type === 'ammeter' ? 'sym_A' : 'sym_V'))}</span>` : '';
    return `<span class="vl-icon"><svg viewBox="4 -24 92 48" width="69" height="36" aria-hidden="true">${wire}${body(el, {}, kaavio, 0, true)}</svg>${letter}</span>`;
  }

  function buildPalette() {
    palette.textContent = '';
    for (const type of TYPES) {
      const b = h('button', { type: 'button', class: 'vl-part', 'data-type': type, html: `${partIcon(type, view === 'kaavio')}<span class="vl-part-name">${esc(__(type))}</span>` });
      palette.append(b);
    }
  }

  function render() {
    const W = (NX - 1) * C + 2 * PAD, H = (NY - 1) * C + 2 * PAD, s = C / 100, kaavio = view === 'kaavio';
    board.style.width = `${W}px`; board.style.height = `${H}px`;
    board.style.setProperty('--vl-fs', C >= 80 ? '15px' : '14px'); board.style.setProperty('--vl-lcd', `${Math.min(13, Math.max(11, C * 0.186)).toFixed(1)}px`);
    svg.setAttribute('width', W); svg.setAttribute('height', H); svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const degree = new Map(), segs = [], boxes = [], labs = [];
    let bodies = '', flow = '', top = '', arrows = '';
    const at = (ax, ay, bx, by, t) => [ax + (bx - ax) * t / 100, ay + (by - ay) * t / 100];
    const drawPart = (key, el, r) => {
      const [a, b] = terminals(key, el), ax = px(a[0]), ay = py(a[1]), bx = px(b[0]), by = py(b[1]);
      const ang = bx > ax ? 0 : by > ay ? 90 : bx < ax ? 180 : 270;
      return [ax, ay, bx, by, ang, `<g transform="translate(${(ax + bx) / 2} ${(ay + by) / 2}) rotate(${ang}) scale(${s * GROW}) translate(-50 0)">${body(el, r, kaavio, ang)}</g>`];
    };
    for (const [key, el] of els) {
      const [p, q] = ends(key), r = sol.els[el.id] || {};
      for (const n of [p, q]) degree.set(n.join(','), (degree.get(n.join(',')) || 0) + 1);
      const [ax, ay, bx, by, , g] = drawPart(key, el, r);
      for (const [t0, t1] of leads(el, kaavio)) segs.push([...at(ax, ay, bx, by, t0), ...at(ax, ay, bx, by, t1)]);
      const Ipq = Number.isFinite(r.I) ? (el.flip ? -r.I : r.I) : 0;
      flow += `<path data-key="${key}" d="M${px(p[0])} ${py(p[1])}L${px(q[0])} ${py(q[1])}"/>`;
      const mx = (ax + bx) / 2, my = (ay + by) / 2, horiz = ay === by;
      if (el.type === 'wire') {
        if (reduced && chkCurrent.checked && Math.abs(Ipq) >= 1e-4) {
          const dir = (horiz ? 0 : 90) + (Ipq < 0 ? 180 : 0);
          arrows += `<path d="M-6 -5.5L6 0L-6 5.5Z" transform="translate(${mx} ${my}) rotate(${dir})" fill="${CURR}"/>`;
        }
        continue;
      }
      bodies += g;
      const meter = el.type === 'ammeter' || el.type === 'voltmeter', level = horiz || (meter && !kaavio);
      const [hl, hw] = HALF[kaavio ? 1 : 0][el.type], bw = (level ? hl : hw) * s * GROW, bh = (level ? hw : hl) * s * GROW;
      boxes.push({ key, x0: mx - bw, y0: my - bh, x1: mx + bw, y1: my + bh });
      if (meter && !kaavio) { const bx0 = mx + BADGE[0] * s * GROW, by0 = my + BADGE[1] * s * GROW, br = 9 * s * GROW; boxes.push({ key, x0: bx0 - br, y0: by0 - br, x1: bx0 + br, y1: by0 + br }); }
      if (meter) {
        const t = eng(r.reading, el.type === 'ammeter' ? 'A' : 'V'), letter = rich(__(el.type === 'ammeter' ? 'sym_A' : 'sym_V')), reading = t ? tex(t) : rich(__('none'));
        if (kaavio) {
          labs.push({ key, cls: 'vl-lab--sym', html: letter, fixed: [mx, my] });
          labs.push({ key, cls: 'vl-lab--read', html: reading, mx, my, bw, bh, horiz, first: true });
        } else {
          labs.push({ key, cls: 'vl-lab--badge', html: letter, fixed: [mx + BADGE[0] * s * GROW, my + BADGE[1] * s * GROW] });
          labs.push({ key, cls: 'vl-lab--lcd', html: reading, fixed: [mx, my] });
        }
      } else if (chkValues.checked) {
        const lines = labelOf(el, r);
        if (lines) labs.push({ key, cls: 'vl-lab--val', html: lines.map((l) => `<span>${tex(l)}</span>`).join(''), mx, my, bw, bh, horiz });
      }
    }
    // wires: every outline first, then every core, so that joints read as one conductor
    const d = segs.map(([x1, y1, x2, y2]) => `M${x1} ${y1}L${x2} ${y2}`).join('');
    const ww = Math.max(6, Math.round(C * 0.085));
    const wires = kaavio ? `<path d="${d}" stroke="${INK}" stroke-width="2" stroke-linecap="round" fill="none"/>`
      : `<path d="${d}" stroke="${STEEL}" stroke-width="${ww}" stroke-linecap="round" fill="none"/><path d="${d}" stroke="#c9d1da" stroke-width="${ww - 3.4}" stroke-linecap="round" fill="none"/>`;
    let grid = '';
    for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) {
      const n = degree.get(`${x},${y}`) || 0;
      if (!n) grid += `<circle cx="${px(x)}" cy="${py(y)}" r="2.6" fill="${LINE}"/>`;
      else if (n >= 3) top += `<circle cx="${px(x)}" cy="${py(y)}" r="${kaavio ? 4 : ww * 0.72}" fill="${kaavio ? INK : STEEL}"/>`;
    }
    // what is chosen, what is being dragged, where a wire can start
    const chosen = sel && sel.kind === 'el' && boxes.find((b) => b.key === sel.key);
    if (chosen) {
      const m = 9;
      top += `<rect x="${chosen.x0 - m}" y="${chosen.y0 - m}" width="${chosen.x1 - chosen.x0 + 2 * m}" height="${chosen.y1 - chosen.y0 + 2 * m}" rx="10" fill="none" stroke="${ACCENT}" stroke-width="2" stroke-dasharray="5 4"/>`;
    } else if (sel && sel.kind === 'run') {
      const dd = sel.keys.filter((k) => els.has(k)).map((k) => { const [p, q] = ends(k); return `M${px(p[0])} ${py(p[1])}L${px(q[0])} ${py(q[1])}`; }).join('');
      top += `<path d="${dd}" stroke="${ACCENT}" stroke-width="${ww + 9}" stroke-linecap="round" fill="none" opacity="0.28"/>`;
    }
    if (ghost && ghost.key) top += `<g opacity="0.6">${drawPart(ghost.key, ghost.el, {})[5]}</g>`;
    if (hover) top += `<circle cx="${px(hover[0])}" cy="${py(hover[1])}" r="8" fill="none" stroke="${ACCENT}" stroke-width="2"/>`;
    svg.innerHTML = `<defs><linearGradient id="vl-batt"><stop offset="0.36" stop-color="#e0b35a"/><stop offset="0.36" stop-color="#2f3a47"/></linearGradient></defs>`
      + `<g>${grid}</g><g>${wires}</g><g class="vl-flow" stroke="${CURR}" stroke-width="${Math.max(5, ww - 1)}" stroke-linecap="round" stroke-dasharray="0.01 ${C / 4 - 0.01}" fill="none">${flow}</g>`
      + `<g>${arrows}</g><g>${bodies}</g><g>${top}</g>`;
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
      const v = Math.min(300, Math.max(3, 60 * a)) * k, ph = ((phase.get(f.key) || 0) + v * dt) % gap;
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
    status.hidden = !text;
  }

  function publish() {
    window.simState = {
      nx: NX, ny: NY, cell: C, view, ok: sol.ok, shorted: sol.shorted.length,
      els: [...els].map(([key, el]) => ({ key, ...el, ...(sol.els[el.id] || {}) })),
      selected: sel ? (sel.kind === 'el' ? sel.key : sel.keys.join(' ')) : null,
      labels: labelBoxes,
    };
  }

  function update(structural) {
    if (structural) phase.clear();
    solveNow(); render(); showStatus(); publish(); run();
  }

  // ---------- the panel of the chosen part ----------
  function slider(name, min, max, step, value, show, set) {
    const inp = h('input', { type: 'range', min, max, step, value }), out = h('output', { html: tex(show(value)) });
    const start = () => pushHistory();
    inp.addEventListener('pointerdown', start); inp.addEventListener('keydown', start);
    inp.addEventListener('input', () => { const v = Number(inp.value); set(v); out.innerHTML = tex(show(v)); update(false); });
    return h('label', { class: 'vl-field' }, h('span', { class: 'vl-field-name', html: rich(__(name)) }), inp, out);
  }
  function choice(name, steps, value, set) {
    const s = h('select', {});
    steps.forEach((step, i) => s.append(h('option', { value: String(i) }, plainStep(step[1]))));
    s.value = String(Math.max(0, steps.findIndex(([v]) => v === value)));
    s.addEventListener('change', () => { pushHistory(); set(steps[+s.value][0]); update(false); });
    return h('label', { class: 'vl-field vl-field--select' }, h('span', { class: 'vl-field-name', html: rich(__(name)) }), s);
  }
  // an option of a select cannot hold KaTeX: the same value in plain characters
  const plainStep = (t) => t.replace(/\{,\}/g, ',').replace(/\\,/g, ' ').replace(/\\text\{([^}]*)\}/g, '$1').replace(/\\Omega/g, 'Ω');

  function buildPanel() {
    panel.textContent = '';
    const key = sel && sel.kind === 'el' ? sel.key : null, el = key ? els.get(key) : null;
    if (!sel || (key && !el)) { panel.append(h('p', { class: 'vl-hint' }, __('hint'))); return; }   // the column keeps its place, so the board never jumps
    panel.append(h('p', { class: 'vl-panel-title' }, __(el ? el.type : 'wire')));
    if (el) {
      if (el.type === 'battery') {
        panel.append(slider('E', 0.5, 24, 0.5, el.E, (v) => `${num(v, 1)}\\,\\text{V}`, (v) => { el.E = v; }));
        panel.append(slider('Rs', 0, 10, 0.1, el.Rs, (v) => `${num(v, 1)}\\,\\Omega`, (v) => { el.Rs = v; }));
      } else if (el.type === 'resistor') {
        panel.append(slider('R', 0, R_STEPS.length - 1, 1, Math.max(0, R_STEPS.indexOf(el.R)), (i) => `${R_STEPS[i]}\\,\\Omega`, (i) => { el.R = R_STEPS[i]; }));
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
    }
    const row = h('div', { class: 'vl-panel-row' });
    if (el && (el.type === 'battery' || el.type === 'ammeter' || el.type === 'voltmeter')) {
      const f = h('button', { type: 'button', class: 'vl-btn' }, __('flip'));
      f.addEventListener('click', () => { pushHistory(); el.flip = !el.flip; update(true); });
      row.append(f);
    }
    const del = h('button', { type: 'button', class: 'vl-btn vl-btn--danger' }, __('remove'));
    del.addEventListener('click', removeSelected);
    row.append(del); panel.append(row);
  }

  // ---------- editing ----------
  function select(s) { sel = s; buildPanel(); }
  function removeSelected() {
    if (!sel) return;
    pushHistory();
    for (const k of sel.kind === 'el' ? [sel.key] : sel.keys) els.delete(k);
    select(null); update(true); board.focus({ preventScroll: true });
  }
  function runOf(key) {                      // the whole wire: on through every point where it is the only way on
    const keys = [key];
    for (const end of ends(key)) {
      let node = end, prev = key;
      for (;;) {
        const inc = incident(node[0], node[1]).filter((k) => k !== prev);
        if (inc.length !== 1 || els.get(inc[0]).type !== 'wire' || keys.includes(inc[0])) break;
        keys.push(inc[0]);
        const [p, q] = ends(inc[0]); node = p[0] === node[0] && p[1] === node[1] ? q : p; prev = inc[0];
      }
    }
    return keys;
  }
  function place(type, key, params) {        // a new part on an edge (a wire there gives way)
    const el = make(type, params || {});
    els.set(key, el);
    return el;
  }
  function placeAuto(type) {                 // the free edge nearest to the middle of the board
    let best = null, bd = Infinity;
    const cx = (NX - 1) / 2, cy = (NY - 1) / 2;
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
    const [d, xs, ys] = sel.key.split(','), nd = rotate ? (d === 'h' ? 'v' : 'h') : d, nk = ekey(nd, +xs + dx, +ys + dy);
    if (!validEdge(nd, +xs + dx, +ys + dy) || !freeFor(nk, sel.key)) return;
    pushHistory();
    const el = els.get(sel.key); els.delete(sel.key); els.set(nk, el);
    sel = { kind: 'el', key: nk }; update(true);
  }

  // ---------- pointer ----------
  const local = (e) => { const r = svg.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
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
  function extendWire(target) {              // one grid step at a time from the wire's head towards the point under the pointer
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
  board.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    const [x, y] = local(e), n = nearNode(x, y), ed = nearEdge(x, y);
    board.setPointerCapture(e.pointerId);
    hover = null;
    if (n.dist < 0.3 * C) drag = { mode: 'wire', head: n.n, path: [n.n], steps: [], before: snapshot() };
    else if (ed.dist < 0.36 * C && els.has(ed.key)) drag = { mode: 'press', key: ed.key, x, y };
    else { drag = null; if (sel) { select(null); update(false); } }
    e.preventDefault(); board.focus({ preventScroll: true });
  });
  board.addEventListener('pointermove', (e) => {
    const [x, y] = local(e);
    if (!drag) {
      if (e.pointerType !== 'mouse') return;
      const n = nearNode(x, y), ed = nearEdge(x, y), was = hover;
      hover = n.dist < 0.3 * C ? n.n : null;
      board.style.cursor = hover ? 'crosshair' : ed.dist < 0.36 * C && els.has(ed.key) ? (els.get(ed.key).type === 'wire' ? 'pointer' : 'grab') : '';
      if (String(was) !== String(hover)) render();
      return;
    }
    if (drag.mode === 'wire') {
      const n = nearNode(x, y);
      if (n.dist < 0.45 * C && (n.n[0] !== drag.head[0] || n.n[1] !== drag.head[1])) { extendWire(n.n); update(true); }
    } else if (drag.mode === 'press') {
      if (Math.hypot(x - drag.x, y - drag.y) > 8 && els.get(drag.key).type !== 'wire') { drag = { mode: 'move', key: drag.key }; board.style.cursor = 'grabbing'; }
    }
    if (drag.mode === 'move') {
      const ed = nearEdge(x, y), key = ed.dist < 0.6 * C && freeFor(ed.key, drag.key) ? ed.key : null;
      if (!ghost || ghost.key !== key) { ghost = { key: key === drag.key ? null : key, el: els.get(drag.key) }; render(); }
    }
  });
  const endDrag = (e) => {
    if (!drag) return;
    const d = drag; drag = null; board.style.cursor = '';
    if (d.mode === 'wire') {
      if (d.steps.some((s) => s.added)) { if (hist[hist.length - 1] !== d.before) hist.push(d.before); select(null); }
      else if (sel) select(null);
      update(true);
    } else if (d.mode === 'press' && e.type === 'pointerup') {
      const el = els.get(d.key);
      if (el.type === 'wire') select({ kind: 'run', keys: runOf(d.key) });
      else { if (el.type === 'switch') { pushHistory(); el.closed = !el.closed; } select({ kind: 'el', key: d.key }); }
      update(true);
    } else if (d.mode === 'move') {
      const target = ghost && ghost.key; ghost = null;
      if (target && e.type === 'pointerup') { pushHistory(); const el = els.get(d.key); els.delete(d.key); els.set(target, el); select({ kind: 'el', key: target }); }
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
      const key = inside && ed.dist < 0.7 * C && freeFor(ed.key) ? ed.key : null;
      if (!ghost || ghost.key !== key) { ghost = { key, el: ghost ? ghost.el : make(type, {}) }; render(); }
    };
    const up = (ev) => {
      b.removeEventListener('pointermove', move); b.removeEventListener('pointerup', up); b.removeEventListener('pointercancel', up);
      const g = ghost; ghost = null;
      if (moved && g && g.key && ev.type === 'pointerup') { pushHistory(); els.set(g.key, g.el); select({ kind: 'el', key: g.key }); update(true); }
      else if (moved) render();
      b.dataset.dragged = moved ? '1' : '';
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
  board.addEventListener('keydown', (e) => {
    const k = e.key;
    if ((e.ctrlKey || e.metaKey) && k.toLowerCase() === 'z') { undo(); e.preventDefault(); return; }
    if (!sel) return;
    const el = sel.kind === 'el' ? els.get(sel.key) : null;
    if (k === 'Delete' || k === 'Backspace') removeSelected();
    else if (k === 'Escape') { select(null); update(false); }
    else if (k === 'ArrowLeft') moveSelected(-1, 0);
    else if (k === 'ArrowRight') moveSelected(1, 0);
    else if (k === 'ArrowUp') moveSelected(0, -1);
    else if (k === 'ArrowDown') moveSelected(0, 1);
    else if (k.toLowerCase() === 'r') moveSelected(0, 0, true);
    else if (el && k.toLowerCase() === 'f') { pushHistory(); el.flip = !el.flip; update(true); }
    else if (el && el.type === 'switch' && (k === ' ' || k === 'Enter')) { pushHistory(); el.closed = !el.closed; buildPanel(); update(true); }
    else return;
    e.preventDefault();
  });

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
  btnClear.addEventListener('click', () => { if (!els.size) return; pushHistory(); els.clear(); select(null); update(true); });

  // ---------- start: one loop of a battery, an open switch and a lamp ----------
  function starter() {
    const x0 = Math.floor((NX - 4) / 2), y0 = Math.floor((NY - 3) / 2);
    place('battery', ekey('v', x0, y0)); place('wire', ekey('v', x0, y0 + 1));
    place('wire', ekey('h', x0, y0)); place('switch', ekey('h', x0 + 1, y0)); place('wire', ekey('h', x0 + 2, y0));
    place('lamp', ekey('v', x0 + 3, y0)); place('wire', ekey('v', x0 + 3, y0 + 1));
    for (let i = 0; i < 3; i++) place('wire', ekey('h', x0 + i, y0 + 2));
  }
  measure(true); starter(); buildPalette(); buildPanel(); update(true);
  let lastW = wrap.clientWidth;
  window.addEventListener('resize', () => { if (wrap.clientWidth !== lastW) { lastW = wrap.clientWidth; measure(false); update(true); } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => render());

  // for the tests and, later, a guided investigation: build and read a circuit without the pointer
  window.virtapiirilabra = {
    clear() { els.clear(); select(null); update(true); },
    place(type, d, x, y, params) { const el = place(type, ekey(d, x, y), params); update(true); return el.id; },
    wire(points) { for (let i = 1; i < points.length; i++) place('wire', between(points[i - 1], points[i])); update(true); },
    select(d, x, y) { select({ kind: 'el', key: ekey(d, x, y) }); update(false); },
    point(x, y) { const r = svg.getBoundingClientRect(); return [r.left + px(x), r.top + py(y)]; },
    undo,
  };
})();
