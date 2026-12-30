// ke1-8 Pitoisuus: "Liuos astiassa". Two views that are never converted into one another (that would need the density of
// the solution). View "massa": solute mass m and water mass mv on a scale, m(solution) = m + mv, mass percent m/m(solution).
// View "tilavuus": solute mass m in a volumetric flask filled to the mark V, n = m / M, c = n / V. The particles are a
// MODEL, scattered evenly: one circle stands for 0,01 mol of sucrose or glucose; NaCl is drawn as separate Na+ and Cl-
// circles, one of each for 0,01 mol of NaCl; at least one (of each). The amounts
// are capped below the solubility of each substance (at most 30 g in at least 90 g of water or 100 ml of solution).
// No motion. On a narrow screen the values stand under the picture. p5.js 1.9 instance mode.
new p5((p) => {
  const SUB = { NaCl: { M: 58.44, key: 'suola', f: '\\ce{NaCl}' }, sak: { M: 342.296, key: 'sakkaroosi', f: '\\ce{C12H22O11}' }, glu: { M: 180.156, key: 'glukoosi', f: '\\ce{C6H12O6}' } };
  const PER = 0.01, NECK = 95, FLASK_R = { 100: 62, 250: 80, 500: 100 };
  const INK = [31, 41, 51], MUTED = [107, 116, 128], ALU = [196, 204, 212], EDGE = [138, 150, 163], GLASS = [238, 245, 249],
        WATERL = [169, 209, 240], WATER = [47, 116, 181], PAPER = [246, 241, 230], HOT = [201, 42, 42], HEAT = [232, 89, 12],
        GREEN = [43, 138, 62], GRAIN = [169, 122, 53];
  let selView, selSub, selV, slM, slW, lM, lW, lV, readout, labels = [], fh = 16, narrow = false;

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const field = (text) => { const l = p.createElement('label').parent(controls); p.createSpan(text).parent(l); return l; };
    const select = (l, opts, value) => { const s = p.createSelect().parent(l); opts.forEach(([v, name]) => s.option(name, v)); s.selected(value); return s; };
    selView = select(field(__('nakyma')), [['massa', __('nakyma_massa')], ['tilavuus', __('nakyma_tilavuus')]], 'massa');
    selSub = select(field(__('aine')), [['NaCl', __('suola')], ['sak', __('sakkaroosi')], ['glu', __('glukoosi')]], 'sak');
    const lm = p.createElement('label').parent(controls); lM = p.createSpan('').parent(lm); slM = p.createSlider(1, 30, 10, 1).parent(lm);
    lW = p.createElement('label').parent(controls); const lWs = p.createSpan('').parent(lW); slW = p.createSlider(90, 500, 90, 5).parent(lW);
    lW.span = lWs;
    lV = field(__('pullo')); selV = select(lV, [['100', '100 ml'], ['250', '250 ml'], ['500', '500 ml']], '250');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { view: { input: selView.elt }, aine: { input: selSub.elt }, m: { input: slM.elt, unit: 'g' }, mv: { input: slW.elt, unit: 'g' }, V: { input: selV.elt, unit: 'ml' } },
      reset: () => { selView.selected('massa'); selSub.selected('sak'); slM.value(10); slW.value(90); selV.selected('250'); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (v, d) => v.toFixed(d).replace('.', DEC);
  const sig = (v) => tx(v, v >= 99.95 ? 0 : v >= 9.995 ? 1 : v >= 0.9995 ? 2 : 3);

  p.draw = () => {
    const view = selView.value(), key = selSub.value(), S = SUB[key];
    const m = Number(slM.value()), mv = Number(slW.value()), V = Number(selV.value());
    const mliuos = m + mv, mp = 100 * m / mliuos, n = m / S.M, c = n / (V / 1000);
    const dots = Math.max(1, Math.round(n / PER));
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    const k = narrow ? 600 / cw : 1;
    fh = narrow ? Math.round(13 * k) : 16;
    const H = narrow ? 960 : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    const mass = view === 'massa';
    lW.elt.style.display = mass ? '' : 'none';
    lV.elt.style.display = mass ? 'none' : '';
    lM.html(__('aineen_massa', { m: m }));
    lW.span.html(__('veden_massa', { m: mv }));
    labels = [];
    p.background(...PAPER);
    const cx = narrow ? 300 : 165, bottom = narrow ? 420 : 300;
    if (mass) beaker(cx, bottom, mliuos, dots, key);
    else flask(cx, bottom, V, dots, key);
    // the values
    const rows = mass
      ? [[__('m_aine', { f: S.f, m: m }), INK], [__('m_vesi', { m: mv }), INK], [__('m_liuos', { m: mliuos }), INK], [__('mp', { f: S.f, v: tx(mp, 1) }), HOT]]
      : [[__('m_aine', { f: S.f, m: m }), INK], [__('moolimassa', { f: S.f, M: tx(S.M, key === 'NaCl' ? 2 : 3) }), INK], [__('ainemaara', { f: S.f, n: sig(n) }), INK],
         [__('tilavuus', { V: V }), INK], [__('konsentraatio', { f: S.f, c: sig(c) }), HOT]];
    const vx = narrow ? 300 : 455, vy = narrow ? 540 : 80, gap = narrow ? 2.4 * fh : 2.5 * fh;
    rows.forEach(([s, col], i) => lab(s, vx, vy + i * gap, 'c', col));
    if (mass) bar(narrow ? 100 : 360, narrow ? 540 + 3.7 * gap : 260, narrow ? 400 : 190, mp);
    legend(narrow ? 300 : vx, narrow ? H - 8 - 1.7 * fh : 352, key);
    lab(__(key === 'NaCl' ? 'ympyra_ionit' : 'ympyra'), 300, H - 8, 'c', MUTED);
    readout.html(mass
      ? __('lukemat_massa', { aine: __(S.key), f: S.f, m: m, mv: mv, ml: mliuos, mp: tx(mp, 1) })
      : __('lukemat_tilavuus', { aine: __(S.key), f: S.f, m: m, M: tx(S.M, key === 'NaCl' ? 2 : 3), n: sig(n), V: V, c: sig(c) }));
    window.simState = { view, aine: key, m, mv, mliuos: mass ? mliuos : null, mp: mass ? mp : null, V, M: S.M,
      n: mass ? null : n, c: mass ? null : c, dots, circles: key === 'NaCl' ? 2 * dots : dots, labels };
  };

  // --- the bar of the solution's mass, the solute part drawn to scale ---
  function bar(x, y, w, mp) {
    p.stroke(...INK); p.strokeWeight(2); p.fill(...WATERL); p.rect(x, y, w, 26);
    p.fill(...GRAIN); p.rect(x, y, w * mp / 100, 26);
    lab(__('palkki'), x + w / 2, y + 26 + 1.3 * fh, 'c', MUTED);
  }

  function beaker(cx, bottom, mliuos, dots, key) {
    const bw = narrow ? 300 : 220, top = bottom - 250, level = 70 + 160 * Math.min(1, mliuos / 530);
    const x0 = cx - bw / 2;
    p.noStroke(); p.fill(...GLASS); p.rect(x0, top, bw, bottom - top, 0, 0, 14, 14);
    p.fill(...WATERL); p.rect(x0 + 2, bottom - level, bw - 4, level - 2, 0, 0, 12, 12);
    p.stroke(...WATER); p.strokeWeight(2); p.line(x0 + 2, bottom - level, x0 + bw - 2, bottom - level);
    particles(dots, key, bottom - level + 6, bottom - 6, () => [x0 + 10, x0 + bw - 10]);
    p.noFill(); p.stroke(...INK); p.strokeWeight(3.5);
    p.beginShape(); p.vertex(x0, top); p.vertex(x0, bottom - 12); p.vertex(x0 + 12, bottom); p.vertex(x0 + bw - 12, bottom); p.vertex(x0 + bw, bottom - 12); p.vertex(x0 + bw, top); p.endShape();
    // the scale under the glass; it shows only grams
    const st = bottom + 4;
    p.strokeWeight(2.5); p.fill(...ALU); p.rect(x0 - 8, st, bw + 16, 12, 6);
    p.fill(...EDGE); p.rect(cx - 36, st + 12, 72, 8);
    p.fill(...ALU); p.quad(x0 + 10, st + 20, x0 + bw - 10, st + 20, x0 + bw + 4, st + 72, x0 - 4, st + 72);
    p.fill(...GLASS); p.rect(cx - 70, st + 26, 140, 40, 6);
    lab('$m = ' + (Math.round(mliuos)) + '\\,\\text{g}$', cx, st + 46 + 0.3 * fh, 'c', INK);
  }

  // a volumetric flask: a long narrow neck and a pear-shaped body with a flat base. The left side of the body as points
  // (x offset from the axis, height y) from the foot of the neck down to the base.
  function body(bottom, r, hw) {
    const jy = bottom - 1.75 * r, pts = [];
    const bez = (a, b, c, d, t) => [0, 1].map((i) => (1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t ** 3 * d[i]);
    for (let i = 0; i <= 16; i++) pts.push(bez([hw, jy], [hw, jy + 0.35 * r], [r, bottom - r], [r, bottom - 0.5 * r], i / 16));
    for (let i = 1; i <= 12; i++) pts.push(bez([r, bottom - 0.5 * r], [r, bottom - 0.2 * r], [0.85 * r, bottom], [0.65 * r, bottom], i / 12));
    return pts;
  }

  function flask(cx, bottom, V, dots, key) {
    const r = FLASK_R[V], hw = Math.max(13, r * 0.17), jy = bottom - 1.75 * r, top = jy - NECK, mark = top + NECK * 0.55;
    const pts = body(bottom, r, hw), c = p.drawingContext;
    const shape = () => { c.beginPath(); c.moveTo(cx - hw, top);
      pts.forEach(([w, y]) => c.lineTo(cx - w, y));
      pts.slice().reverse().forEach(([w, y]) => c.lineTo(cx + w, y));
      c.lineTo(cx + hw, top); };
    c.save(); shape(); c.fillStyle = 'rgb(' + GLASS.join(',') + ')'; c.fill(); c.clip();
    c.fillStyle = 'rgb(' + WATERL.join(',') + ')'; c.fillRect(cx - r - 4, mark, 2 * r + 8, bottom - mark + 4); c.restore();
    p.stroke(...WATER); p.strokeWeight(2); p.line(cx - hw, mark, cx + hw, mark);
    particles(dots, key, jy + 0.3 * r, bottom - 6, (y) => { let i = 1; while (i < pts.length - 1 && pts[i][1] < y) i++; return [cx - pts[i - 1][0] + 4, cx + pts[i - 1][0] - 4]; });
    c.save(); shape(); c.lineWidth = 3.5; c.lineJoin = 'round'; c.strokeStyle = 'rgb(' + INK.join(',') + ')'; c.stroke(); c.restore();
    p.stroke(...INK); p.strokeWeight(4); p.line(cx - hw - 4, top, cx + hw + 4, top);
    p.stroke(...HOT); p.strokeWeight(3); p.line(cx - hw - 12, mark, cx + hw + 12, mark);
    lab(__('viiva'), cx - hw - 20, mark + 0.3 * fh, 'r', HOT);
    lab('$' + V + '\\,\\textsf{ml}$', cx, bottom + 1.8 * fh, 'c', INK);
  }

  // one particle: Na+ (small, a plus), Cl- (larger, a minus) or a molecule
  function particle(kind, x, y, r) {
    p.stroke(...INK); p.strokeWeight(1.2);
    p.fill(...(kind === 'Na' ? HEAT : kind === 'Cl' ? GREEN : GRAIN));
    p.circle(x, y, (kind === 'Na' ? 1.8 : kind === 'Cl' ? 2.4 : 2.2) * r);
    if (kind === 'mol') return;
    p.stroke(255); p.strokeWeight(1.4); p.line(x - 0.5 * r, y, x + 0.5 * r, y);
    if (kind === 'Na') p.line(x, y - 0.5 * r, x, y + 0.5 * r);
  }

  // particles scattered evenly between the heights y0 and y1, inside the walls span(y): positions are a fixed
  // pseudo-random sequence, a new one is kept only if it is far enough from the earlier ones
  function particles(dots, key, y0, y1, span) {
    const n = key === 'NaCl' ? 2 * dots : dots;
    const rnd = (i, s) => { const v = Math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return v - Math.floor(v); };
    let area = 0, lo = 600, hi = 0;
    for (let y = y0; y < y1; y += 4) { const [a, b] = span(y); area += 4 * (b - a); lo = Math.min(lo, a); hi = Math.max(hi, b); }
    const cell = Math.sqrt(area / n), r = Math.min(6.5, Math.max(3, cell * 0.24)), placed = [];
    let gap = cell * 0.8, fails = 0;
    for (let i = 1; placed.length < n && i < 60000; i++) {
      const y = y0 + r + rnd(i, 1) * (y1 - y0 - 2 * r), x = lo + rnd(i, 2) * (hi - lo), [a, b] = span(y);
      if (x < a + 1.3 * r || x > b - 1.3 * r || placed.some(([u, v]) => Math.hypot(u - x, v - y) < gap)) {
        if (++fails > 150) { gap *= 0.92; fails = 0; }
        continue;
      }
      placed.push([x, y]); fails = 0;
    }
    placed.forEach(([x, y], i) => particle(key === 'NaCl' ? (i % 2 ? 'Cl' : 'Na') : 'mol', x, y, r));
  }

  // which circle is which
  function legend(x, y, key) {
    const items = key === 'NaCl' ? [['Na', '$\\ce{Na+}$'], ['Cl', '$\\ce{Cl-}$']] : [['mol', '$' + SUB[key].f + '$']];
    const step = 5 * fh;
    items.forEach(([kind, s], i) => {
      const cx = x + (i - (items.length - 1) / 2) * step;
      particle(kind, cx - 1.4 * fh, y - 0.25 * fh, 0.4 * fh);
      lab(s, cx - 0.6 * fh, y, 'l', INK);
    });
  }

  // every canvas text: its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), x0 = Math.min(Math.max(align === 'c' ? x - w / 2 : align === 'r' ? x - w : x, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
});
