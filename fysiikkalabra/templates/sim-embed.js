/* Embeds a lesson simulation. Loaded after p5 and before <id>-sim.js, it wraps window.p5 so that a sketch
   written for a fixed 600×400 canvas:
   - is resized to the width of its container and drawn with p.scale(), so text stays crisp on a phone
     (the sketch keeps drawing in 600×400 coordinates and never handles resizing itself),
   - pauses when it is scrolled out of view and resumes when it comes back (battery, and 80 bouncing
     particles need not run under the exercises),
   - runs at a low frame rate when the reader prefers reduced motion,
   - uses the page's own font inside the canvas,
   - folds a long explanation under the canvas (p.note, from a sim written before 2026-10-26) behind a closed
     "Mallin oletukset ja selitys" box, so the picture, the controls and the values come first; one legend line of
     at most 15 words stays visible. New sims put no explanation in the page: the lesson's inquiry.json carries
     Käyttöohje, Mallin oletukset and Laskennan selitys (NOTES.md §4).
   - draws every p.text() string that contains $…$ with KaTeX in a layer over the canvas, at the same place, size,
     alignment and fill colour as p.text would (teacher's rule 2026-10-26: every symbol and label is LaTeX, the
     simulation too); words outside the dollars stay text in the page font. A p5 element's .html() with $…$ (the
     readout, a legend) renders its maths the same way, and is re-rendered only when its string changes.
   Tests run at 1280 px, where the container is wider than 600 px, so the canvas keeps its native size there.
   - draws a static simulation only when something changes (2026-11-05, performance): a sim named in STATIC below has
     no motion of its own; its picture follows its controls, the pointer and its own events. It is drawn after setup,
     after any input, change, click, key or pointer event on it, a resize, a font load, a return into view and an
     adapter call, for a few frames until the picture and simState stop changing (an eased value settles), never in a
     60 fps loop. If it keeps changing for STATIC_MAX frames it is not static after all and loops as before.
     ?simloop=1 (or window.flSimLoop = true before the page loads) keeps the old continuous loop, for comparison tests.
   - "Suurenna" (teacher 2026-11-03, "simulaatiot saa klikattua isoksi") shows the whole simulation card full screen
     (the Fullscreen API, or a fixed layer where it is missing, as on an iPhone); the canvas then fills the window
     (teacher 2026-11-03: no empty margins; the Käyttöohje and model boxes are hidden there), the controls stay beside it on a wide screen, and Esc or "Pienennä" brings it back.
   It also defines window.defineSimAdapter (docs/inquiry.md, "Simulation interface"): a sim that calls it once
   from setup exposes a small adapter that guided investigations (inquiry.js) use to read the state, set
   parameters, lock controls, reset and pause. The physics stays in the sim; window.simState is untouched.
   Texts: the page's #fl-strings block (build.py, from lang/<lang>.json) carries the simulation's own block of
   "sims"; __('key') and __(`key`, {name: value}) give the sim its buttons, labels and readouts (scripts/i18n.py), and
   __v(value) shows an identifier the sim also uses as a value (a material, a body) from that block's "values". An
   option of a select whose label is such a value shows it the same way and keeps its value. */
(() => {
  let S = {};
  try { S = JSON.parse(document.getElementById('fl-strings').textContent) || {}; } catch (e) { S = {}; }
  const sim = S.sim || {}, values = sim.values || {}, own = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const fill = (s, v) => s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && own(v, n) ? String(v[n]) : m));
  window.__ = (key, v) => (typeof sim[key] === 'string' ? fill(sim[key], v) : key);
  window.__v = (x) => (own(values, x) ? values[x] : x);
  window.flMsg = (key) => { const s = (S.js || {})[key]; return typeof s === 'string' ? s : key; };
})();

/* window.flSimPanels({ onChange(view), names }) (work queue 53.2, B 278 table C): for a simulation with two panels, called
   once from setup after createCanvas. On a phone (site.css .sim-stick's width) only one panel is drawn, and a button right
   under the picture swaps them; on a wider window both show and the button is hidden. view() is 'both', 'picture' or
   'graph'; onChange(view) runs after a swap or a change of width (the sketch redraws and resizes its canvas there).
   names: [to the graph, to the picture] when the second panel is not a graph (then the lesson's own texts). */
window.flSimPanels = ({ onChange, names } = {}) => {
  const narrow = window.matchMedia('(max-width:37.5rem)');
  const [toGraph, toPicture] = names || [window.flMsg('sim_panel_graph'), window.flMsg('sim_panel_picture')];
  const b = document.createElement('button'); b.type = 'button'; b.className = 'sim-panel-swap';
  let shown = 'picture';
  const view = () => (narrow.matches ? shown : 'both');
  const paint = () => { b.hidden = !narrow.matches; b.textContent = shown === 'picture' ? toGraph : toPicture; };
  const changed = () => { paint(); if (onChange) onChange(view()); if (window.flSimWake) window.flSimWake(); };
  b.addEventListener('click', () => { shown = shown === 'picture' ? 'graph' : 'picture'; changed(); });
  narrow.addEventListener('change', changed);
  paint();
  const root = document.getElementById('sim-root'), canvas = root && root.querySelector('canvas');
  if (canvas) (canvas.closest('.sim-canvas') || canvas).after(b); else if (root) root.append(b);   // wrapCanvas keeps it after the picture
  return { view };
};
(() => {
  const Base = window.p5;
  if (!Base || Base.__fysiikkalabra) return;
  const W = 600; let H = 400;
  const own = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const font = (getComputedStyle(document.body).fontFamily.split(',')[0] || '').replace(/["']/g, '').trim();
  const foldNotes = (root) => {
    let box = null;
    [...root.children].forEach((el) => {
      if (!(el.tagName === 'P' && el.classList.contains('note') && el.textContent.trim().split(/\s+/).length > 15)) { box = null; return; }
      if (!box) { box = document.createElement('details'); box.className = 'note'; box.innerHTML = '<summary>' + window.flMsg('sim_note') + '</summary>'; el.before(box); }
      box.appendChild(el);
    });
  };

  // a canvas label that states a value ("$v = 3\,\text{m/s}$", "$10\,\text{N}$"), not a bare tick or a symbol: the demo mode
  // hides these with the readout (part "demo mode" below)
  const VALUE = /=[^=$]*\d|\d[^$]*\\text\{/;
  const MATH = { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false };
  // the playback-speed choice gets class sim-speed on its label, so the card's playback row (site.css .sim-card2) can put it
  // at the row's end without a name row of its own; its name stays as the select's aria-label (work queue 10, PR 2-3).
  // It is the select of three ascending numbers that stands on its middle one and whose options are words (hidas · normaali ·
  // nopea), not quantities with a number first ("0,40 kg", "100 kierrosta"). Recognised here, in the shared code, never in a sim.js.
  function tagSpeed(root) {
    for (const sel of root.querySelectorAll('.controls > * > select')) {   // the select in its label (or, in FY3, in a box) in the controls row
      const o = [...sel.options], v = o.map((x) => parseFloat(x.value));
      if (o.length !== 3 || v.some((x) => !isFinite(x)) || !(v[0] < v[1] && v[1] < v[2]) || sel.selectedIndex !== 1) continue;
      if (o.some((x) => /^\s*[\d\u2212-]/.test(x.text))) continue;
      const lab = sel.parentElement, name = lab.querySelector(':scope > span');
      lab.classList.add('sim-speed');
      if (name && !sel.hasAttribute('aria-label')) sel.setAttribute('aria-label', name.textContent.trim());
    }
  }
  // The canvas is a picture to a screen reader: its name is the card's heading with the lesson's title (texts the page has
  // already, none new) and its description the live readout under it (work queue 10, PR 5). A sim.js that names its own
  // canvas keeps its name.
  function nameCanvas(c, root) {
    if (!c || c.hasAttribute('aria-label') || c.hasAttribute('aria-labelledby')) return;
    const sec = root && root.closest('#sim'), head = sec && sec.querySelector('h2,h3'), h1 = document.querySelector('h1');
    const name = [head, h1].map((e) => e && e.textContent.trim()).filter(Boolean).join(': ');
    if (name) { c.setAttribute('role', 'img'); c.setAttribute('aria-label', name); }
    const ro = root && root.querySelector('.readout');
    if (ro && name) { if (!ro.id) ro.id = 'sim-readout'; c.setAttribute('aria-describedby', ro.id); }
  }
  let fontGen = 0;                             // bumped when a web font (KaTeX's) finishes loading: label sizes measured before it are stale
  const onFont = new Set(), simWakers = new Set();   // the on-demand sims to draw again with new metrics, or after an adapter call
  window.flSimWake = () => simWakers.forEach((f) => f());
  const simKeepers = new Set();                       // each sim's switch: keep drawing off screen while its experiment is in view
  window.flSimKeep = (on) => simKeepers.forEach((f) => f(!!on));
  const fontLoaded = () => { fontGen++; onFont.forEach((f) => f()); };
  try { document.fonts.addEventListener('loadingdone', fontLoaded); document.fonts.ready.then(fontLoaded); } catch (e) { /* no FontFaceSet */ }
  // the sims without motion of their own (2026-11-05): checked by scripts/test_sims.py, which fails a listed sim that
  // changes while nothing happens or whose drawn result differs from the continuous loop's. Names: sims/<course>/<name>
  // as "fy6/fy6-9"; FY3's <id>-sim.js as "fy3-4".
  const STATIC = new Set([/*STATIC*/
    'fy1/fy1-4', 'fy2/fy2-2', 'fy5/fy5-2', 'fy5/fy5-5', 'fy5/fy5-8', 'fy6/fy6-2', 'fy6/fy6-5', 'fy6/fy6-9', 'fy6/fy6-10', 'fy6/fy6-11', 'fy6/fy6-13', 'fy6/fy6-14',
    'fy7/fy7-4', 'fy7/fy7-8', 'fy7/fy7-9', 'fy7/fy7-10', 'fy7/fy7-11', 'fy7/fy7-12', 'fy7/fy7-13', 'fy7/fy7-14', 'fy7/fy7-15', 'fy7/fy7-16', 'fy8/fy8-5', 'fy8/fy8-6', 'fy8/fy8-10',
  /*END*/]);
  const STATIC_MAX = 240;                      // frames of change after one event before a listed sim counts as animated
  const loopAlways = (() => { try { return window.flSimLoop === true || /[?&]simloop=1\b/.test(location.search); } catch (e) { return false; } })();
  const simName = (src) => {
    const m = /sims\/([^/]+\/[^/]+)\/sim\.js(?:[?#]|$)/.exec(src || '') || /(?:^|\/)([^/]+)-sim\.js(?:[?#]|$)/.exec(src || '');
    return m ? m[1] : '';
  };
  // the size of a $…$ label does not depend on which digits its formulas hold: KaTeX's upright fonts give every digit
  // the same advance (checked in Chromium over 1000 labels at five sizes, 2026-11-12). A label with a live value
  // ("$\theta = 296^\circ$") is therefore measured once per shape ("$\theta = 000^\circ$"), not at every frame:
  // each measurement made the browser lay the lesson page out again (fy7-7 and fy3-10 ran at 3–5 fps on a phone).
  // Bold, italic, sans, typewriter and the other font changes have digits of their own widths, and a dimension, a
  // colour or a character code is a number that is not drawn: such a formula is kept as it is.
  const OWN_DIGITS = /\\(?:bf|it|sf|tt|rm|sl|bm|pmb|boldsymbol|bold|emph|math[a-z]*|text(?!(?:rm)?\{)[a-z]+|color|colorbox|fcolorbox|[hvm]?space|[hvm]?skip|m?kern|rule|raisebox|char|html[A-Za-z]*|href|url|tiny|scriptsize|footnotesize|small|normalsize|large|Large|LARGE|huge|Huge|size\d|includegraphics)(?![A-Za-z])/;
  const shape = (str) => str.replace(/\$[^$]+\$/g, (m) => (/\d/.test(m) && !OWN_DIGITS.test(m.replace(/\\(?:mathrm|operatorname)\{/g, '{')) ? m.replace(/\d/g, '0') : m));
  // a sketch reads the width of its box at every frame (document.getElementById('sim-root').clientWidth, 98 sims, to
  // keep its text legible on a phone) right after writing its readout, and p.text below reads the canvas's size for
  // every $…$ label after placing the one before: each read made the browser lay the lesson page out again before the
  // frame was drawn (2026-11-12). These sizes are kept here and read again only after the element has changed size
  // (a ResizeObserver, made before the one that redraws the canvas, so a redraw sees the new size) or the canvas has
  // been resized (fit below). keep(el, 'clientWidth') for a box whose height follows its readout at every frame.
  const CLIENT = { clientWidth: 'width', clientHeight: 'height' };
  const keep = (el, ...props) => {
    if (!el || el.__flKept || !('ResizeObserver' in window)) return () => {};
    const got = {}, seen = {};
    for (const k of props) {
      const d = Object.getOwnPropertyDescriptor(Element.prototype, k);
      if (!d || !d.get) return () => {};
      got[k] = null;
      Object.defineProperty(el, k, { configurable: true, get() { if (got[k] === null) got[k] = d.get.call(el); return got[k]; } });
    }
    const reset = () => { for (const k of props) got[k] = null; };
    el.__flKept = true;
    new ResizeObserver((es) => {
      const r = es[es.length - 1].contentRect;
      for (const k of props) if (r[CLIENT[k]] !== seen[k]) { seen[k] = r[CLIENT[k]]; got[k] = null; }
    }).observe(el);
    return reset;
  };
  const mixed = (el, str) => {                 // "Massa $m = 10$ kg": text nodes and KaTeX spans
    el.textContent = '';
    str.split(/(\$[^$]+\$)/).forEach((part) => {
      if (!part) return;
      if (part.length > 2 && part[0] === '$' && part[part.length - 1] === '$') {
        const span = document.createElement('span');
        try { window.katex.render(part.slice(1, -1), span, { throwOnError: false }); } catch (e) { span.textContent = part; }
        el.appendChild(span);
      } else el.appendChild(document.createTextNode(part));
    });
  };
  // the page is written once per frame, after the sketch has drawn it (2026-11-12, performance): p5 sets the canvas
  // font at every textSize() and textAlign(), and the browser works out the styles of the whole lesson page before it
  // takes a canvas font whenever the page has changed since, so a readout or a label written in the middle of draw()
  // cost a restyle of the page at each following text call (fy3-10: about 70 ms a frame on a phone). While draw() runs,
  // a p5 element's .html(…) and the KaTeX labels below wait in `pend`; they are written in order when draw() returns.
  // Reading .html() flushes them first.
  let drawing = 0, pend = [];
  const later = (fn) => { if (drawing) pend.push(fn); else fn(); };
  const flush = () => { while (pend.length) { const q = pend; pend = []; q.forEach((fn) => fn()); } };
  if (Base.Element && !Base.Element.prototype.__tex) {
    const html = Base.Element.prototype.html;
    const write = (el, a) => {
      if (a[1] || typeof a[0] !== 'string' || !a[0].includes('$')) { el.__texLast = null; return html.apply(el, a); }
      if (el.__texLast === a[0]) return el;    // the readout is set every frame; KaTeX runs only on a change
      el.__texLast = a[0];
      const r = html.apply(el, a);
      if (window.renderMathInElement) window.renderMathInElement(el.elt, MATH);
      return r;
    };
    Base.Element.prototype.html = function (...a) {
      if (!a.length) { flush(); return html.apply(this, a); }
      if (drawing) { pend.push(() => write(this, a)); return this; }
      return write(this, a);
    };
    Base.Element.prototype.__tex = true;
  }

  // window.flSimDrag(canvas, spec): handles in the picture that a reader drags (work queue 58.1; docs/inquiry.md
  // "Dragging in the picture"). Each handle is a focusable element over the canvas at the handle's place, at least
  // 40 px across, so the pointer (mouse, touch, pen), the arrow keys, the focus ring and a screen reader all meet the
  // same element; the page still scrolls from everywhere else on the canvas (touch-action is none on the handle only).
  //   spec.handles(): [{ id, x, y, r, label, labelledby, value, params, keys, wrap, disabled }] in sketch coordinates
  //     (600 wide), read after every frame. r: the drawn radius, when the target should be larger than 40 px.
  //   Slider mode (the slider is the truth: experiments, locks, tests and the adapter see every move):
  //     params {name: input}, toParams(x, y, h) -> {name: value}, keys {ArrowLeft: {name: steps}, …}, wrap {name: true}.
  //     A value is clamped to the slider's range, snapped to its step, written to the input and announced with input
  //     and change; a locked (disabled) input is never written, and a handle whose inputs are all locked cannot move.
  //   Callback mode (no slider behind the handle: an arrow tip, a probe, a body moved by hand):
  //     onDrag(x, y, h, phase, e) with phase 'start' | 'move' | 'end', onKey(dx, dy, h, e) for an arrow key
  //     (dx, dy in −1, 0, 1 with y down as on the canvas; Shift is in e). Returning false from onKey leaves the key alone.
  //   spec.params, toParams, keys, wrap, onDrag and onKey are the defaults of every handle; a handle may carry its own.
  // The name a screen reader says is the handle's label (a text the sim has already), or the labels of its sliders.
  const drags = [];
  const dragInputs = (d, h) => Object.entries(h.params || d.spec.params || {}).map(([k, e]) => [k, e && e.elt ? e.elt : e]).filter(([, e]) => e);
  const dragLocked = (d, h) => { const I = dragInputs(d, h); return !!h.disabled || (I.length > 0 && I.every(([, e]) => e.disabled)); };
  const dragWrite = (d, h, vals) => {
    let moved = false;
    for (const [k, e] of dragInputs(d, h)) {
      if (e.disabled || !vals || !own(vals, k) || !Number.isFinite(+vals[k])) continue;   // a locked parameter stays (BUG 1 of the 2026-12-05 audit)
      const lo = +e.min, hi = +e.max, st = +e.step || 1;
      let v = +vals[k];
      if ((h.wrap || d.spec.wrap || {})[k]) { const n = hi - lo + st; v = lo + (((v - lo) % n) + n) % n; }
      v = Math.min(hi, Math.max(lo, lo + Math.round((v - lo) / st) * st));
      v = +v.toFixed(6);
      if (+e.value === v) continue;
      e.value = v; moved = true;
      e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true }));
    }
    return moved;
  };
  const dragPoint = (d, e) => { const b = d.cv.getBoundingClientRect(); return [(e.clientX - b.left) / (b.width || 1) * W, (e.clientY - b.top) / (b.height || 1) * H]; };
  const KEYS = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
  const dragElement = (d, id) => {
    const el = document.createElement('div'); el.className = 'sim-handle'; el.tabIndex = 0; el.setAttribute('role', 'slider'); el.dataset.handle = id;
    const cur = () => d.now.get(id);
    let grab = null;
    el.addEventListener('pointerdown', (e) => {
      const h = cur();
      if (!h || dragLocked(d, h) || (e.pointerType === 'mouse' && e.button !== 0)) return;
      const [x, y] = dragPoint(d, e);
      grab = { id: e.pointerId, dx: h.x - x, dy: h.y - y };          // the handle keeps its place under the finger: no jump on a press off its centre
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* a synthetic event */ }
      el.classList.add('dragging'); el.focus({ preventScroll: true }); e.preventDefault();
      const f = h.onDrag || d.spec.onDrag; if (f) f(h.x, h.y, h, 'start', e);
      window.flSimWake();
    });
    el.addEventListener('pointermove', (e) => {
      const h = cur();
      if (!grab || grab.id !== e.pointerId || !h) return;
      const [px, py] = dragPoint(d, e), x = px + grab.dx, y = py + grab.dy;
      const to = h.toParams || d.spec.toParams, f = h.onDrag || d.spec.onDrag;
      if (to) dragWrite(d, h, to(x, y, h));
      if (f) f(x, y, h, 'move', e);
      window.flSimWake();
    });
    const end = (e) => {
      if (!grab || grab.id !== e.pointerId) return;
      const h = cur(), [px, py] = dragPoint(d, e), x = px + grab.dx, y = py + grab.dy;
      grab = null; el.classList.remove('dragging');
      try { el.releasePointerCapture(e.pointerId); } catch (err) { /* released already */ }
      const f = h && (h.onDrag || d.spec.onDrag); if (f) f(x, y, h, 'end', e);
      window.flSimWake();
    };
    el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end);
    el.addEventListener('keydown', (e) => {
      const h = cur(), k = KEYS[e.key];
      if (!h || !k || e.altKey || e.ctrlKey || e.metaKey || dragLocked(d, h)) return;
      const keys = h.keys || d.spec.keys, f = h.onKey || d.spec.onKey;
      let used = false;
      if (keys && keys[e.key]) {
        const vals = {};
        for (const [n, inp] of dragInputs(d, h)) if (own(keys[e.key], n)) vals[n] = +inp.value + keys[e.key][n] * (+inp.step || 1) * (e.shiftKey ? 5 : 1);
        dragWrite(d, h, vals); used = true;
      }
      if (f && f(k[0], k[1], h, e) !== false) used = true;
      if (used) { e.preventDefault(); window.flSimWake(); }             // the page does not scroll under a handle that took the key
    });
    return el;
  };
  const dragSync = (d) => {
    const wrap = d.cv && d.cv.parentElement;
    if (!wrap || !wrap.classList.contains('sim-canvas')) return;
    if (!d.layer) { d.layer = document.createElement('div'); d.layer.className = 'sim-handles'; wrap.appendChild(d.layer); }
    const cw = d.cv.clientWidth || W, ch = d.cv.clientHeight || H, seen = new Set();
    let list = []; try { list = d.spec.handles() || []; } catch (e) { list = []; }
    d.now = new Map(list.map((h) => [String(h.id), h]));
    for (const h of list) {
      const id = String(h.id); seen.add(id);
      let el = d.els.get(id);
      if (!el) { el = dragElement(d, id); d.els.set(id, el); d.layer.appendChild(el); }
      const size = Math.max(40, 2 * (h.r || 0) * cw / W), inputs = dragInputs(d, h), locked = dragLocked(d, h);
      const first = inputs[0] && inputs[0][1];
      const by = h.labelledby || (!h.label && inputs.map(([, e]) => { const s = e.closest('label') && e.closest('label').querySelector('span'); if (s && !s.id) s.id = 'sim-drag-' + (++dragIds); return s ? s.id : ''; }).filter(Boolean).join(' ')) || '';
      const value = h.value != null ? String(h.value) : inputs.map(([, e]) => e.value).join(', ');
      const st = [(h.x / W * cw).toFixed(1), (h.y / H * ch).toFixed(1), size.toFixed(1), h.label || '', by, value, locked ? 1 : 0,
                  first ? [first.min, first.max, first.value].join('/') : ''].join('|');
      if (el.__st === st) continue;
      el.__st = st; el.hidden = false;
      el.style.left = (h.x / W * cw).toFixed(1) + 'px'; el.style.top = (h.y / H * ch).toFixed(1) + 'px'; el.style.width = el.style.height = size.toFixed(1) + 'px';
      if (h.label) el.setAttribute('aria-label', h.label); else el.removeAttribute('aria-label');
      if (by) el.setAttribute('aria-labelledby', by); else el.removeAttribute('aria-labelledby');
      el.setAttribute('aria-valuetext', value);
      el.setAttribute('aria-valuenow', first ? first.value : '0');
      if (first) { el.setAttribute('aria-valuemin', first.min); el.setAttribute('aria-valuemax', first.max); }
      el.setAttribute('aria-disabled', locked ? 'true' : 'false'); el.classList.toggle('locked', locked);
    }
    for (const [id, el] of d.els) if (!seen.has(id) && !el.hidden) { el.hidden = true; el.__st = null; }
  };
  let dragIds = 0;
  window.flSimDrag = (canvas, spec) => {
    const d = { cv: canvas && canvas.elt ? canvas.elt : canvas, spec: spec || {}, els: new Map(), now: new Map(), layer: null };
    drags.push(d);
    return { sync: () => dragSync(d), elements: () => [...d.els.values()] };
  };
  window.flSimDragSync = () => drags.forEach(dragSync);

  class Embedded extends Base {
    constructor(sketch, node) {
      const script = document.currentScript;     // the sim's own <script> runs `new p5(...)`
      const name = simName(script && script.src);
      const onDemand = !loopAlways && !!name && STATIC.has(name);
      super((p) => {
        const createSelect = p.createSelect;     // an option labelled with one of the sim's values: shown translated, value kept
        p.createSelect = function (...a) {
          const sel = createSelect.apply(this, a), option = sel && sel.option;
          if (option) sel.option = function (name, value) {
            const shown = typeof name === 'string' ? window.__v(name) : name;
            return shown === name ? option.apply(this, arguments) : option.call(this, shown, value === undefined ? name : value);
          };
          return sel;
        };
        sketch(p);
        const setup = p.setup, draw = p.draw;
        let s = 1, internal = false, canvasSize = () => {};
        let layer = null, labels = [], used = 0;
        const text = p.text;
        // the canvas and its KaTeX layer share a box (.sim-canvas); fit() sizes the canvas to that box, so the page can
        // narrow it (site.css: on a short screen the simulation beside the experiments keeps its controls in view)
        const wrapCanvas = () => {
          if (layer || !p.canvas) return;
          const wrap = document.createElement('div'); wrap.className = 'sim-canvas';
          p.canvas.before(wrap); wrap.appendChild(p.canvas);
          layer = document.createElement('div'); layer.className = 'sim-tex-layer'; layer.setAttribute('aria-hidden', 'true');
          wrap.appendChild(layer);
        };
        p.text = function (str, x, y, ...rest) {
          if (typeof str !== 'string' || !str.includes('$') || !window.katex || !p.canvas) return text.call(p, str, x, y, ...rest);
          if (!layer) wrapCanvas();
          const ctx = p.drawingContext, m = ctx.getTransform(), pd = p.pixelDensity();
          const k = (p.canvas.clientWidth || p.width) / p.width;        // CSS size of the canvas against its own size
          const al = p.textAlign();
          let el = labels[used];
          if (!el) { el = document.createElement('div'); el.className = 'sim-tex'; labels.push(el); }
          used++;
          const st = el.style;
          const lx = (m.a * x + m.c * y + m.e) / pd * k, ly = (m.b * x + m.d * y + m.f) / pd * k;
          const shown = Number.isFinite(lx) && Number.isFinite(ly) ? '' : 'none';   // a label at NaN (an empty average) is not drawn, as on the canvas
          const sz = p.textSize() * Math.hypot(m.a, m.b) / pd;   // in canvas pixels
          const fs = Math.max(sz * (k < 1 ? Math.sqrt(k) : k), Math.min(sz / s, 10)).toFixed(2) + 'px';   // a phone-sized canvas shrinks its labels less than its picture, never below 10 px (sz holds p.scale(s): the floor is 10 px or the label's own size at the picture's full width, so a narrowed picture, 384 px on a short laptop screen, keeps 10 px; 2026-11-14)
          const color = ctx.fillStyle;
          const put = () => {                    // the label's text, size and colour (written after draw(), above)
            if (!el.parentNode) layer.appendChild(el);
            if (el.__s !== str) { mixed(el, str); el.__s = str; el.classList.toggle('sim-tex-value', VALUE.test(str)); }
            st.display = shown; st.fontSize = fs; st.color = color;
          };
          const sh = shape(str);
          const measure = el.__fs !== fs || el.__ms !== sh || el.__fg !== fontGen || !el.__w;   // only when the label's shape (above) or its size changes
          if (measure) { put(); const r = el.getBoundingClientRect(); el.__w = r.width; el.__h = r.height; el.__fs = fs; el.__ms = sh; el.__fg = fontGen; }
          const fx = { left: 0, center: -0.5, right: -1 }[al.horizontal] || 0;
          const fy = { top: 0, center: -0.5, bottom: -1 }[al.vertical] ?? -0.78;   // alphabetic: baseline near 78 % of the line
          const cw = p.canvas.clientWidth || p.width * k, ch = p.canvas.clientHeight || p.height * k;
          // the larger phone labels are kept inside the canvas
          const left = Math.max(0, Math.min(lx + fx * el.__w, cw - el.__w)).toFixed(1) + 'px';
          const top = Math.max(0, Math.min(ly + fy * el.__h, ch - el.__h)).toFixed(1) + 'px';
          later(() => { if (!measure) put(); st.left = left; st.top = top; });
          return p;
        };
        // the widths of $…$ labels, measured once per text size and font state. A sim whose label carries a live value
        // ("$t = 1{,}23\,\text{s}$") asks for a new string every frame, so the cache is bounded (least recently used out)
        // and emptied when a font finishes loading, since every width measured before it is stale (2026-11-05).
        const textWidth = p.textWidth, widths = new Map(), WIDTHS_MAX = 400;
        let meter = null, widthsGen = fontGen;
        p.textWidth = function (str) {           // the width of a $…$ label as KaTeX draws it, in sketch units
          if (typeof str !== 'string' || !str.includes('$') || !window.katex) return textWidth.call(p, str);
          if (widthsGen !== fontGen) { widths.clear(); widthsGen = fontGen; }
          // measured at the size the label is drawn at (p.text above: the canvas scale, the phone rule and the 10 px floor)
          // and turned back into sketch units. A browser's glyph widths are not proportional to the font size: one that
          // rounds glyph advances to whole pixels (Chromium 158 on the CI machine) draws a label at 11,76 px about 5 %
          // wider than its width at 24 px scaled down, so a row laid out from the scaled width overlapped (fy1-1 at
          // 360 px: laid out 199,9 px, drawn 210 px; measured by .github/diag/sim_labels.py, 2026-11-11).
          let fsz = p.textSize(), per = 1;
          if (p.canvas && p.drawingContext && p.drawingContext.getTransform) {
            const m = p.drawingContext.getTransform(), u = Math.hypot(m.a, m.b) / p.pixelDensity(), k = (p.canvas.clientWidth || p.width) / p.width;
            if (u > 0 && k > 0) { const sz = p.textSize() * u; fsz = +Math.max(sz * (k < 1 ? Math.sqrt(k) : k), Math.min(sz / s, 10)).toFixed(2); per = u * k; }
          }
          const key = fsz + '|' + shape(str);   // one width per shape (above), so a live value needs no new measurement
          let w = widths.get(key);
          if (w === undefined) {
            if (!meter) { meter = document.createElement('div'); meter.className = 'sim-tex'; meter.style.cssText = 'position:absolute;visibility:hidden;left:-9999px;top:0'; document.body.appendChild(meter); }
            meter.style.fontSize = fsz + 'px'; mixed(meter, str);
            w = meter.getBoundingClientRect().width;
            if (widths.size >= WIDTHS_MAX) widths.delete(widths.keys().next().value);
          } else widths.delete(key);             // re-inserted below: the most recently used last
          widths.set(key, w);
          return w / per;
        };
        // p5 measures a font's ascent and descent by putting elements on the page and reading their position, which lays
        // the whole lesson out again at every call; a sim that records its label boxes (lab(): textAscent and textDescent
        // per label) then spends seconds on a frame of a long page. Both depend only on the font, its style and its
        // size, so each is measured once per such state and emptied when a font finishes loading (2026-11-11).
        const metrics = new Map(); let metricsGen = fontGen;
        for (const fn of ['textAscent', 'textDescent']) {
          const measure = p[fn];
          p[fn] = function () {
            if (metricsGen !== fontGen) { metrics.clear(); metricsGen = fontGen; }
            const r = p._renderer, f = r && r._textFont, key = fn + '|' + p.textSize() + '|' + (r && r._textStyle) + '|' + (f && typeof f === 'object' ? 'obj' : f);
            if (f && typeof f === 'object') return measure.call(p);      // a loaded font file: p5 reads its own table, no layout
            let v = metrics.get(key);
            if (v === undefined) { if (metrics.size >= 200) metrics.clear(); v = measure.call(p); metrics.set(key, v); }
            return v;
          };
        }
        // read by scripts/test_sims.py: how the sim is drawn, and the label-width cache
        window.flSimInfo = () => ({ name, onDemand: onDemand && !animated, animated, draws: p.__flDraws, looping: p.isLooping(),
                                    widths: widths.size, widthsMax: WIDTHS_MAX });
        window.flSimRedraw = () => p.redraw();
        window.flSimTextWidth = (str, size) => { p.push(); if (size) p.textSize(size); const w = p.textWidth(str); p.pop(); return w; };
        const root = () => (p.canvas && p.canvas.parentElement) || document.getElementById('sim-root');
        const fit = () => {
          const el = root();
          if (!el || !p.canvas) return;
          const big = el.closest && el.closest('#sim.sim-expanded');   // enlarged (part below): as large as the window allows (site.css keeps it on screen)
          const w = Math.min(big ? 5 * W : W, el.clientWidth || W);
          if (big) el.style.setProperty('--sim-ar-x', (W / H).toFixed(4));
          const ns = Math.max(0.3, w / W);
          if (Math.abs(ns - s) < 0.002 && p.height === Math.round(H * s)) return;
          s = ns;
          internal = true; p.resizeCanvas(Math.round(W * s), Math.round(H * s), true); internal = false; canvasSize();
          p.redraw();
        };
        const rc = p.resizeCanvas;           // a sketch that stacks its panels on a phone asks for p.resizeCanvas(600, taller): the box keeps its 600 width
        p.resizeCanvas = function (w, h, ...r) {
          if (internal) return rc.call(p, w, h, ...r);
          // asked from inside draw(), the resize drops that frame's scale: draw it again, or its labels stay full size and widen the page
          if (w === W && h !== H) { H = h; s = 0; fit(); requestAnimationFrame(() => p.redraw()); }
        };
        p.setup = () => {
          keep(document.getElementById('sim-root'), 'clientWidth');
          if (setup) setup();
          if (!p.canvas) return;
          const simRoot = document.getElementById('sim-root');
          if (simRoot) foldNotes(simRoot);
          if (simRoot && simRoot.closest('.sim-card2')) tagSpeed(simRoot);
          if (simRoot && window.renderMathInElement) window.renderMathInElement(simRoot, MATH);   // labels and legends set once
          wrapCanvas();
          nameCanvas(p.canvas, simRoot);
          keep(p.canvas.parentElement, 'clientWidth');
          canvasSize = keep(p.canvas, 'clientWidth', 'clientHeight');
          fit();
          const resized = () => { fit(); wake(); };
          if ('ResizeObserver' in window) new ResizeObserver(resized).observe(root());
          else window.addEventListener('resize', resized);
          if ('IntersectionObserver' in window) {
            // the sketch rests off screen, but not while the experiment that uses it is in view: on a phone Kirjaa is hundreds
            // of pixels below the picture, and a run left there has to reach its end (inquiry.js calls window.flSimKeep)
            let seen = false, kept = false;
            const sync = () => { if (onDemand && !animated) { if (seen || kept) wake(); } else if (seen || kept) loop.call(p); else p.noLoop(); };
            new IntersectionObserver((entries) => { seen = entries[entries.length - 1].isIntersecting; sync(); }, { rootMargin: '120px 0px' }).observe(p.canvas);
            simKeepers.add((on) => { if (on !== kept) { kept = on; sync(); } });
          }
          if (reduced) p.frameRate(12);
          if (font && document.fonts && document.fonts.load) {
            document.fonts.load('16px "' + font + '"').then(() => { p.textFont(font); wake(); }).catch(() => {});
          }
          if (onDemand) startOnDemand();
        };
        // on-demand drawing of a STATIC sim (header): p.redraw() in bursts that end when the picture and the state stop changing
        let burst = 0, frame = 0, still = 0, lastSig = null, thumb = null, animated = false;
        p.__flDraws = 0;                         // frames drawn, for scripts/test_sims.py
        const loop = p.loop;
        const signature = () => {
          let st = '';
          try { st = JSON.stringify(window.simState); } catch (e) { st = String(Math.random()); }
          try {
            if (!thumb) { thumb = document.createElement('canvas'); thumb.width = 48; thumb.height = 32; }
            const t = thumb.getContext('2d', { willReadFrequently: true });
            t.clearRect(0, 0, 48, 32); t.drawImage(p.canvas, 0, 0, 48, 32);
            const d = t.getImageData(0, 0, 48, 32).data; let h = 0;
            for (let i = 0; i < d.length; i++) h = (h * 31 + d[i]) | 0;
            st += '|' + h + '|' + p.width + 'x' + p.height;
          } catch (e) { /* a tainted or missing canvas: the state alone */ }
          return st;
        };
        const tick = () => {
          frame = 0;
          if (animated) return;
          p.redraw();
          const sig = signature();
          still = sig === lastSig ? still + 1 : 0; lastSig = sig;
          burst++;
          if (burst >= STATIC_MAX) { animated = true; onFont.delete(wake); simWakers.delete(wake); p.loop = loop; loop.call(p); return; }   // moving on its own: as before
          if (burst < 3 || still < 2) frame = requestAnimationFrame(tick);
          else burst = 0;
        };
        function wake() {
          if (!onDemand || animated || !p.canvas) return;
          still = 0; burst = Math.min(burst, 1);
          if (!frame) frame = requestAnimationFrame(tick);
        }
        const startOnDemand = () => {
          p.noLoop();
          p.loop = () => wake();                 // the adapter's resume() and a sketch's own loop(): one more burst
          onFont.add(wake); simWakers.add(wake);
          const box = document.getElementById('sim') || root();
          ['input', 'change', 'click', 'keydown', 'keyup'].forEach((t) => box.addEventListener(t, wake, true));
          let over = false, held = false;
          const near = (e) => {                  // p5 reads the pointer on the whole window: wake on it over the canvas, while a
            const pt = e.changedTouches && e.changedTouches[0] ? e.changedTouches[0] : e;   // press that began there lasts, and once on leaving
            const r = p.canvas.getBoundingClientRect();
            const now = pt.clientX >= r.left && pt.clientX <= r.right && pt.clientY >= r.top && pt.clientY <= r.bottom;
            if (/down|start/.test(e.type) && now) held = true;
            if (now || over || held) wake();
            if (/up|end|cancel/.test(e.type)) held = false;
            over = now;
          };
          ['pointermove', 'pointerdown', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'touchend', 'touchcancel'].forEach((t) => window.addEventListener(t, near, { passive: true }));
          p.canvas.addEventListener('wheel', wake, { passive: true });
          window.addEventListener('keydown', wake); window.addEventListener('keyup', wake);
          wake();
        };
        if (draw) p.draw = () => {
          used = 0; p.__flDraws++;
          drawing++;
          try { p.push(); p.scale(s); draw(); p.pop(); } finally { drawing--; if (!drawing) flush(); }   // the page's writes of this frame, at once
          for (let i = used; i < labels.length; i++) labels[i].style.display = 'none';   // a label not drawn this frame
          if (drags.length) drags.forEach(dragSync);                                       // the drag handles follow the picture (flSimDrag above)
        };
      }, node);
    }
  }
  Embedded.__fysiikkalabra = true;
  const expandable = (box) => {
    if (!box || box.querySelector(':scope > .sim-expand')) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'sim-expand';
    const ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="%" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    const OUT = 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5', IN = 'M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5';
    const label = (on) => {
      b.innerHTML = ICON.replace('%', on ? IN : OUT);   // the icon alone (teacher 2026-11-03); its name is the label and the tooltip
      b.setAttribute('aria-label', window.flMsg(on ? 'sim_shrink_aria' : 'sim_expand_aria')); b.title = window.flMsg(on ? 'sim_shrink_aria' : 'sim_expand_aria');
    };
    let back = 0;
    const fs = () => document.fullscreenElement || document.webkitFullscreenElement;
    const set = (on) => {
      if (box.classList.contains('sim-expanded') === on) return;
      if (on) back = window.scrollY;
      box.classList.toggle('sim-expanded', on);
      document.documentElement.classList.toggle('sim-open', on);
      label(on);
      if (!on) { setDemo(false); window.scrollTo(0, back); b.focus({ preventScroll: true }); }
    };
    const toggle = (on) => {
      set(on);
      const req = box.requestFullscreen || box.webkitRequestFullscreen, exit = document.exitFullscreen || document.webkitExitFullscreen;
      if (on && req) { try { const r = req.call(box); if (r && r.catch) r.catch(() => {}); } catch (e) { /* a fixed layer is enough */ } }
      if (!on && fs() && exit) { try { const r = exit.call(document); if (r && r.catch) r.catch(() => {}); } catch (e) { /* already left */ } }
    };
    b.addEventListener('click', () => toggle(!box.classList.contains('sim-expanded')));
    const left = () => { if (!fs() && box.classList.contains('sim-expanded')) set(false); };   // Esc ends full screen: the card returns too
    document.addEventListener('fullscreenchange', left); document.addEventListener('webkitfullscreenchange', left);
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && box.classList.contains('sim-expanded')) toggle(false); });
    label(false);
    box.prepend(b);
    // demo mode (work queue 111.5, B 1034): the enlarged card for a class's screen. Larger readings, the readout and the value
    // labels hideable for a prediction, keys Space (the sketch's first button, else pause), R (start state), H, Esc (above).
    // ?demo in the address opens it (the #tutki of the chapter link stays); nothing is stored.
    const root = box.querySelector('#sim-root');
    if (!root) return;
    const bar = document.createElement('div'); bar.className = 'sim-demo-bar';
    const toggleButton = (cls, key) => { const x = document.createElement('button'); x.type = 'button'; x.className = cls; x.textContent = window.flMsg(key); x.setAttribute('aria-pressed', 'false'); bar.appendChild(x); return x; };
    const demo = toggleButton('sim-demo-on', 'sim_demo'), hide = toggleButton('sim-demo-hide', 'sim_demo_hide');
    hide.removeAttribute('aria-pressed');
    const keys = document.createElement('p'); keys.className = 'sim-demo-keys'; bar.appendChild(keys);   // text only while demo mode is on
    root.before(bar);
    box.tabIndex = -1;
    const address = (on) => {
      const u = new URL(location.href);
      if (u.searchParams.has('demo') === on) return;
      if (on) u.searchParams.set('demo', '1'); else u.searchParams.delete('demo');
      try { history.replaceState(history.state, '', u); } catch (e) { /* a file page */ }
    };
    const setHidden = (on) => { box.classList.toggle('sim-hide', on); hide.textContent = window.flMsg(on ? 'sim_demo_show' : 'sim_demo_hide'); };   // the text says what a press does
    const setDemo = (on) => {
      box.classList.toggle('sim-demo', on); demo.setAttribute('aria-pressed', String(on));
      if (!on) setHidden(false);
      keys.textContent = on ? window.flMsg('sim_demo_keys') : '';
      address(on);
      if (on) box.focus({ preventScroll: true });   // the keys act at once, not on the button that was pressed
    };
    demo.addEventListener('click', () => setDemo(!box.classList.contains('sim-demo')));
    hide.addEventListener('click', () => { setHidden(!box.classList.contains('sim-hide')); box.focus({ preventScroll: true }); });
    let paused = false;
    document.addEventListener('keydown', (e) => {
      if (!box.classList.contains('sim-demo') || e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
      if (e.target.closest && e.target.closest('input, select, textarea, button, [contenteditable], .sim-handle')) return;   // the control takes its own key
      const k = e.key.toLowerCase(), A = window.simAdapter;
      if (k === ' ') {
        const go = root.querySelector('.controls button:not([disabled])');
        if (go) go.click(); else if (A) { paused = !paused; if (paused) A.pause(); else A.resume(); }
      } else if (k === 'r' && A) A.reset();
      else if (k === 'h') setHidden(!box.classList.contains('sim-hide'));
      else return;
      e.preventDefault();
      if (window.flSimWake) window.flSimWake();
    });
    if (new URLSearchParams(location.search).has('demo')) { toggle(true); setDemo(true); }
  };
  // a lesson page loads this file after the page (templates/sim-load.js), when DOMContentLoaded is already past
  const addExpand = () => expandable(document.getElementById('sim'));
  if (document.readyState === 'loading') window.addEventListener('DOMContentLoaded', addExpand); else addExpand();
  window.p5 = Embedded;
})();

/* window.simText(el): the text of a sim element with each KaTeX formula as its TeX source between dollars
   ("Massa $m = 10\,\text{kg}$ (sama kaikkialla)"), for tests that read the readout. */
window.simText = (el) => {
  if (typeof el === 'string') el = document.querySelector(el);
  if (!el) return '';
  const c = el.cloneNode(true);
  c.querySelectorAll('.katex').forEach((k) => { const a = k.querySelector('annotation'); k.replaceWith('$' + (a ? a.textContent : k.textContent) + '$'); });
  return c.textContent;
};

/* window.defineSimAdapter({ params, reset, pause, resume, get })
   params: { name: { input: <input or select element>, unit: 'N' } } — every parameter an investigation may set
   or lock. set() writes the value and fires input + change, so a sketch that reads its controls each frame
   (p5 slider.value()) or on events sees the change at once; lock() disables the control and marks its label.
   reset(): the sim's own function that returns every control to its default and stops any motion.
   step(): draws one frame (p.redraw()), so that get() after set() returns fresh values even while the sketch is
   paused off-screen. get(): defaults to window.simState. pause()/resume(): optional, the sketch's own noLoop()/loop().
   hide(keys, on, label): optional (work queue 53.1). A sim that can keep a reading out of sight until the student has
   locked a prediction of it (an experiment's "predict" with "hide": true) shows "?" for those simState keys in its
   readout and canvas while on, and may show `label` (lang js.predict_hidden) in the reading's place. window.simState is
   never changed, so tests/sims/*.json hold. adapter.hidden is {key: label} for a sim that reads it each frame. */
window.defineSimAdapter = (spec) => {
  const params = spec.params || {};
  const wake = () => { if (window.flSimWake) window.flSimWake(); };   // a static sim drawn on demand (sim-embed.js above) settles after the call
  const fire = (el) => { el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); };
  const el = (k) => { const p = params[k]; return p && (typeof p.input === 'string' ? document.querySelector(p.input) : p.input); };
  const adapter = {
    params,
    capabilities: { set: Object.keys(params), lock: true, reset: typeof spec.reset === 'function', pause: typeof spec.pause === 'function', hide: typeof spec.hide === 'function' },
    hidden: {},
    hide(keys, on, label) {
      if (typeof spec.hide !== 'function') return false;
      keys.forEach((k) => { if (on) adapter.hidden[k] = label || '?'; else delete adapter.hidden[k]; });
      spec.hide(keys, !!on, label || '?'); if (spec.step) spec.step(); wake(); return true;
    },
    get() { if (spec.step) spec.step(); return (spec.get || (() => window.simState))(); },
    set(values) { Object.entries(values).forEach(([k, v]) => { const e = el(k); if (!e) return; if (e.tagName === 'SELECT') e.value = String(v); else e.value = v; fire(e); }); if (spec.step) spec.step(); wake(); },
    lock(k, on) { const e = el(k); if (!e) return; e.disabled = !!on; e.setAttribute('aria-disabled', on ? 'true' : 'false'); e.closest('label')?.classList.toggle('locked', !!on); if (window.flSimDragSync) window.flSimDragSync(); },
    reset() { Object.keys(params).forEach((k) => adapter.lock(k, false)); if (spec.reset) spec.reset(); if (spec.step) spec.step(); wake(); },
    pause() { if (spec.pause) spec.pause(); }, resume() { if (spec.resume) spec.resume(); wake(); },
  };
  window.simAdapter = adapter;
  return adapter;
};
