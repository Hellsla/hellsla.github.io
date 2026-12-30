// Kuvamittari: measure lengths on a picture the student loads (nothing is stored or sent; the picture stays in the
// browser's memory until the page is closed). Two calibration points on a known length set the scale; every two points
// after them are one measurement; in the Rf mode no scale is needed (Rf is a ratio of two distances from the start line:
// substance, then solvent front). Reading precision is the uncertainty of one point (px); each result is shown as
// value ± uncertainty and the table copies as TSV. The physics is in model.js (window.KuvamittariModel, tested by
// tests/models/kuvamittari.test.js); this file draws and takes the points. No picture is in the package.
// The sketch draws only when something changes (noLoop + redraw): the picture does not move.
new p5((p) => {
  const MD = window.KuvamittariModel, W = 600, H = 400;
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : ','; } catch (e) { return ','; } })();
  const BLUE = '#1971c2', RED = '#c92a2a', INK = '#1f2933';
  let img = null, pts = [], selMode, selUnit, inK, selDelta, readout, tableDiv, note, fileIn, canvasEl, status = '';
  const mode = () => selMode.value, delta = () => Number(selDelta.value);
  const nCal = () => (mode() === 'rf' ? 0 : 2);
  const fit = () => { if (!img) return { k: 1, ox: 0, oy: 0 }; const k = Math.min(W / img.width, H / img.height); return { k, ox: (W - img.width * k) / 2, oy: (H - img.height * k) / 2 }; };
  const known = () => { const v = Number(String(inK.value).replace(',', '.')); return v > 0 ? v : 0; };
  const cal = () => (nCal() === 2 && pts.length >= 2 ? MD.calibrate(pts[0], pts[1], known(), delta()) : null);
  const rows = () => {
    const c = cal(), out = [];
    for (let i = nCal(); i + 1 < pts.length; i += 2) out.push(MD.measure(pts[i], pts[i + 1], c, delta()));
    return out;
  };
  const rfs = (R) => { const o = []; if (mode() === 'rf') for (let i = 0; i + 1 < R.length; i += 2) o.push(MD.rf(R[i], R[i + 1], delta())); return o; };
  const num = (v, d) => MD.fmt(v, d, DEC);
  const tsvRows = () => {
    const R = rows(), F = rfs(R), u = selUnit.value;
    return R.map((r, i) => ({ n: i + 1, label: mode() === 'rf' ? __(i % 2 === 0 ? 'rivi_aine' : 'rivi_rintama') : '', length: r.px, u: r.uPx, unit: 'px',
      rf: mode() === 'rf' && i % 2 === 1 && F[(i - 1) / 2] ? F[(i - 1) / 2].rf : null, urf: mode() === 'rf' && i % 2 === 1 && F[(i - 1) / 2] ? F[(i - 1) / 2].u : null,
      ...(r.length !== null ? { length: r.length, u: r.u, unit: u } : {}) }));
  };
  const toImg = (cx, cy) => { const f = fit(); return { x: (cx - f.ox) / f.k, y: (cy - f.oy) / f.k }; };
  const toCan = (q) => { const f = fit(); return { x: q.x * f.k + f.ox, y: q.y * f.k + f.oy }; };

  function update() {
    const R = rows(), F = rfs(R), c = cal();
    const need = !img ? 'ei_kuvaa' : (nCal() === 2 && pts.length < 2) ? 'kalibroi' : (nCal() === 2 && !c) ? 'tunnettu_pitkaa' : pts.length % 2 === 0 ? 'seuraava_alku' : 'seuraava_loppu';
    status = need;
    window.simState = { tila: mode(), yksikko: selUnit.value, tunnettu: known(), tarkkuus: delta(), kuva: img ? 1 : 0, pisteet: pts.length, kalibroitu: c ? 1 : 0,
      mittakaava: c ? c.scale : 0, mittaukset: R.length, pituudet: R.map((r) => (r.length === null ? r.px : r.length)), epavarmuudet: R.map((r) => (r.u === null ? r.uPx : r.u)),
      rf: F.map((r) => (r ? r.rf : 0)), vaihe: need, labels: null };
    readout.textContent = __(need);
    const t = document.createElement('table'), tr = (cells, th) => { const r = t.insertRow(); cells.forEach((x) => { const e = document.createElement(th ? 'th' : 'td'); e.textContent = x; r.appendChild(e); }); };
    tr(mode() === 'rf' ? ['#', __('th_pituus'), 'Rf'] : ['#', __('th_pituus')], true);
    R.forEach((r, i) => {
      const d = r.u === null ? MD.decimals(r.uPx) : MD.decimals(r.u), val = r.length === null ? r.px : r.length, u = r.u === null ? r.uPx : r.u, un = r.length === null ? 'px' : selUnit.value;
      const f = mode() === 'rf' && i % 2 === 1 ? F[(i - 1) / 2] : null;
      tr([String(i + 1), `${num(val, d)} ± ${num(u, d)} ${un}`, f ? `${num(f.rf, 2)} ± ${num(f.u, 2)}${f.plausible ? '' : ' ' + __('rf_yli')}` : ''].slice(0, mode() === 'rf' ? 3 : 2), false);
    });
    tableDiv.replaceChildren(R.length ? t : document.createTextNode(''));
    p.redraw();
  }

  function nudge(dx, dy) {   // the last point by one screen pixel (a finger hides the spot; no arrow keys on a phone)
    const q = pts[pts.length - 1]; if (!q || !img) return; const s = 1 / fit().k;
    q.x = Math.min(img.width, Math.max(0, q.x + dx * s)); q.y = Math.min(img.height, Math.max(0, q.y + dy * s)); update();
  }
  function place(cx, cy) {
    if (!img) return;
    const q = toImg(cx, cy);
    if (q.x < 0 || q.y < 0 || q.x > img.width || q.y > img.height) return;
    pts.push(q); update();
  }

  p.setup = () => {
    p.createCanvas(W, H).parent('sim-root'); canvasEl = p.canvas; canvasEl.setAttribute('tabindex', '0'); canvasEl.setAttribute('aria-label', __('canvas_selite')); canvasEl.style.touchAction = 'none';
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout'); readout.elt.setAttribute('role', 'status'); readout.elt.setAttribute('aria-live', 'polite');
    tableDiv = p.createDiv('').parent('sim-root').class('kuvamittari-taulu').elt;
    const lf = p.createElement('label').parent(controls); p.createSpan(__('avaa')).parent(lf);
    fileIn = document.createElement('input'); fileIn.type = 'file'; fileIn.accept = 'image/*'; lf.elt.appendChild(fileIn);
    const lm = p.createElement('label').parent(controls); p.createSpan(__('tila')).parent(lm); const sm = p.createSelect().parent(lm); selMode = sm.elt;
    sm.option(__('tila_pituus'), 'pituus'); sm.option(__('tila_rf'), 'rf'); sm.selected('pituus');
    const lu = p.createElement('label').parent(controls); p.createSpan(__('yksikko')).parent(lu); const su = p.createSelect().parent(lu); selUnit = su.elt;
    for (const u of ['µm', 'mm', 'cm']) su.option(u, u); su.selected('mm');
    const lk = p.createElement('label').parent(controls); p.createSpan(__('tunnettu')).parent(lk);
    inK = document.createElement('input'); inK.type = 'number'; inK.min = '0'; inK.step = 'any'; inK.value = '1'; inK.inputMode = 'decimal'; lk.elt.appendChild(inK);
    const ld = p.createElement('label').parent(controls); p.createSpan(__('tarkkuus')).parent(ld); const sd = p.createSelect().parent(ld); selDelta = sd.elt;
    for (const d of ['1', '2', '4']) sd.option(d + ' px', d); sd.selected('2');
    const bU = p.createButton(__('kumoa')).parent(controls), bC = p.createButton(__('tyhjenna')).parent(controls), bT = p.createButton(__('kopioi')).parent(controls);
    const nud = p.createDiv('').parent('sim-root').class('controls');
    for (const [g, dx, dy, key] of [['←', -1, 0, 'siirra_vas'], ['↑', 0, -1, 'siirra_ylos'], ['↓', 0, 1, 'siirra_alas'], ['→', 1, 0, 'siirra_oik']]) {
      const b = p.createButton(g).parent(nud); b.elt.setAttribute('aria-label', __(key)); b.elt.style.minWidth = '44px'; b.elt.style.minHeight = '44px';
      b.elt.addEventListener('click', () => nudge(dx, dy));
    }
    note = p.createP(__('turva')).parent('sim-root').class('note');
    const undo = () => { pts.pop(); update(); };
    bU.elt.addEventListener('click', undo); bC.elt.addEventListener('click', () => { pts = []; update(); });
    bT.elt.addEventListener('click', () => {
      const head = ['#', __('rivi_nimi'), __('th_pituus'), __('th_epavarmuus'), __('th_yksikko'), 'Rf', 'u(Rf)'], text = MD.tsv(tsvRows(), head, DEC);
      const done = () => { readout.textContent = __('kopioitu'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, () => { window.prompt(__('kopioi'), text); });
      else window.prompt(__('kopioi'), text);
    });
    for (const e of [selMode, selUnit, inK, selDelta]) { e.addEventListener('input', update); e.addEventListener('change', update); }
    selMode.addEventListener('change', () => { pts = []; update(); });
    fileIn.addEventListener('change', () => {
      const f = fileIn.files && fileIn.files[0]; if (!f) return;
      const url = URL.createObjectURL(f), im = new Image();
      im.onload = () => { img = im; pts = []; URL.revokeObjectURL(url); update(); };
      im.onerror = () => { URL.revokeObjectURL(url); img = null; pts = []; update(); readout.textContent = __('virhe_kuva'); };
      im.src = url;
    });
    canvasEl.addEventListener('pointerdown', (ev) => { const r = canvasEl.getBoundingClientRect(); ev.preventDefault(); canvasEl.focus(); place((ev.clientX - r.left) * W / r.width, (ev.clientY - r.top) * H / r.height); });
    canvasEl.addEventListener('keydown', (ev) => {   // fine adjustment of the last point by one screen pixel: arrow keys, and the four buttons for a phone
      const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[ev.key];
      if (ev.key === 'Backspace') { ev.preventDefault(); undo(); } else if (d && pts.length) { ev.preventDefault(); nudge(d[0], d[1]); }
    });
    p.textFont('Arial'); p.noLoop();
    if (window.defineSimAdapter) window.defineSimAdapter({   // sovitin: the inputs only; the points are set by pointing at the picture, so a script sets mode, unit, known length and precision and reads simState
      params: { tila: { input: selMode, unit: '' }, yksikko: { input: selUnit, unit: '' }, tunnettu: { input: inK, unit: '' }, tarkkuus: { input: selDelta, unit: 'px' } },
      reset: () => { selMode.value = 'pituus'; selUnit.value = 'mm'; inK.value = '1'; selDelta.value = '2'; pts = []; update(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.noLoop(),
    });
    update();
  };

  p.draw = () => {
    const c = p.drawingContext; c.clearRect(0, 0, W, H); c.fillStyle = '#f1f3f5'; c.fillRect(0, 0, W, H);
    if (img) { const f = fit(); c.drawImage(img, f.ox, f.oy, img.width * f.k, img.height * f.k); }
    else { c.fillStyle = '#5a6270'; c.font = '16px Arial'; c.textAlign = 'center'; c.fillText(__('ei_kuvaa'), W / 2, H / 2); c.textAlign = 'left'; }
    const P = pts.map(toCan);
    const line = (a, b, col, dash) => { c.save(); c.strokeStyle = '#fff'; c.lineWidth = 5; c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(b.x, b.y); c.stroke(); c.strokeStyle = col; c.lineWidth = 2; c.setLineDash(dash ? [6, 4] : []); c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(b.x, b.y); c.stroke(); c.restore(); };
    for (let i = 0; i + 1 < P.length; i += 2) line(P[i], P[i + 1], i < nCal() ? RED : BLUE, i < nCal());
    P.forEach((a, i) => {
      const col = i < nCal() ? RED : BLUE; c.save(); c.strokeStyle = col; c.fillStyle = '#fff'; c.lineWidth = 2;
      c.beginPath(); c.arc(a.x, a.y, 5, 0, 6.2832); c.fill(); c.stroke(); c.beginPath(); c.moveTo(a.x - 9, a.y); c.lineTo(a.x + 9, a.y); c.moveTo(a.x, a.y - 9); c.lineTo(a.x, a.y + 9); c.stroke();
      c.fillStyle = col; c.font = 'bold 13px Arial'; c.lineWidth = 3; c.strokeStyle = '#fff'; const lb = i < nCal() ? 'K' + (i + 1) : String(Math.floor((i - nCal()) / 2) + 1) + (((i - nCal()) % 2) ? 'b' : 'a'); c.strokeText(lb, a.x + 8, a.y - 8); c.fillText(lb, a.x + 8, a.y - 8); c.restore();
    });
  };
});
