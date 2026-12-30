// ke1-8 Pitoisuus: "Liuos astiassa". Two views that are never converted into one another (that would need the density of
// the solution). View "massa": solute mass m and water mass mv on a scale, m(solution) = m + mv, mass percent m/m(solution).
// View "tilavuus": solute mass m in a volumetric flask filled to the mark V, n = m / M, c = n / V. The particles are a
// MODEL: one dot stands for 0,01 mol of solute (ions of one formula unit, or one molecule); at least one dot. The amounts
// are capped below the solubility of each substance (at most 30 g in at least 90 g of water or 100 ml of solution).
// No motion. On a narrow screen the values stand under the picture. p5.js 1.9 instance mode.
new p5((p) => {
  const SUB = { NaCl: { M: 58.44, key: 'suola', f: '\\ce{NaCl}' }, sak: { M: 342.296, key: 'sakkaroosi', f: '\\ce{C12H22O11}' }, glu: { M: 180.156, key: 'glukoosi', f: '\\ce{C6H12O6}' } };
  const PER = 0.01;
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
    const H = narrow ? 900 : 400;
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
    lab(__('piste'), 300, H - 8, 'c', MUTED);
    readout.html(mass
      ? __('lukemat_massa', { aine: __(S.key), f: S.f, m: m, mv: mv, ml: mliuos, mp: tx(mp, 1) })
      : __('lukemat_tilavuus', { aine: __(S.key), f: S.f, m: m, M: tx(S.M, key === 'NaCl' ? 2 : 3), n: sig(n), V: V, c: sig(c) }));
    window.simState = { view, aine: key, m, mv, mliuos: mass ? mliuos : null, mp: mass ? mp : null, V, M: S.M,
      n: mass ? null : n, c: mass ? null : c, dots, labels };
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
    particles(x0 + 12, bottom - level + 8, bw - 24, level - 18, dots, key);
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

  function flask(cx, bottom, V, dots, key) {
    const r = V === 100 ? 72 : V === 250 ? 90 : 110, cy = bottom - r, nw = Math.max(26, r * 0.36), hw = nw / 2;
    const jy = cy - Math.sqrt(r * r - hw * hw), top = cy - r - 90, mark = top + (jy - top) * 0.55;
    const c = p.drawingContext;
    const shape = () => { c.beginPath(); c.moveTo(cx - hw, top); c.lineTo(cx - hw, jy);
      c.arc(cx, cy, r, Math.atan2(jy - cy, -hw), Math.atan2(jy - cy, hw), true); c.lineTo(cx + hw, top); };
    c.save(); shape(); c.fillStyle = 'rgb(' + GLASS.join(',') + ')'; c.fill(); c.clip();
    c.fillStyle = 'rgb(' + WATERL.join(',') + ')'; c.fillRect(cx - r - 4, mark, 2 * r + 8, bottom - mark + 4); c.restore();
    p.stroke(...WATER); p.strokeWeight(2); p.line(cx - hw, mark, cx + hw, mark);
    particles(cx - r * 0.72, cy - r * 0.7, r * 1.44, r * 1.42, dots, key);
    c.save(); shape(); c.lineWidth = 3.5; c.strokeStyle = 'rgb(' + INK.join(',') + ')'; c.stroke(); c.restore();
    p.stroke(...INK); p.strokeWeight(4); p.line(cx - hw - 4, top, cx + hw + 4, top);
    p.stroke(...HOT); p.strokeWeight(3); p.line(cx - hw - 12, mark, cx + hw + 12, mark);
    lab(__('viiva'), cx - hw - 20, mark + 0.3 * fh, 'r', HOT);
    lab('$' + V + '\\,\\textsf{ml}$', cx, bottom + 1.8 * fh, 'c', INK);
  }

  // particles on a jittered grid inside a box; the jitter is a fixed function of the index
  function particles(x, y, w, h, dots, key) {
    const cols = Math.max(1, Math.round(Math.sqrt(dots * w / h))), rows = Math.ceil(dots / cols);
    const dx = w / cols, dy = h / rows;
    const rnd = (k, s) => { const v = Math.sin(k * 12.9898 + s * 78.233) * 43758.5453; return v - Math.floor(v); };
    const r = Math.min(6, Math.max(3.5, Math.min(dx, dy) * 0.26));
    for (let i = 0; i < dots; i++) {
      const px = x + dx * (i % cols + 0.5) + (rnd(i, 1) - 0.5) * Math.max(0, dx - 4 * r - 2);
      const py = y + dy * (Math.floor(i / cols) + 0.5) + (rnd(i, 2) - 0.5) * Math.max(0, dy - 2 * r - 2);
      p.stroke(...INK); p.strokeWeight(1.2);
      if (key === 'NaCl') { p.fill(...HEAT); p.circle(px - r, py, 1.7 * r); p.fill(...GREEN); p.circle(px + r, py, 2 * r); }
      else if (key === 'glu') { p.fill(...GRAIN); p.circle(px, py, 2.4 * r); }
      else { p.fill(...GRAIN); p.circle(px - r * 0.8, py, 2 * r); p.circle(px + r * 0.8, py, 2 * r); }
    }
  }

  // every canvas text: its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), x0 = Math.min(Math.max(align === 'c' ? x - w / 2 : align === 'r' ? x - w : x, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
});
