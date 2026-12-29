// ke1-7 Ainemäärä ja moolimassa: two kitchen scales, "Punnitse ja laske". The left pan holds the chosen substance, the
// right pan a comparison substance. In the mode "same mass" the slider m sets the mass of both, in the mode "same amount"
// the slider n sets the amount of substance of both. n = m / M, N = n N_A. The particles are a MODEL: one dot stands for
// the same number of particles (1e22) in both pans (atoms, molecules or formula units). No motion. On a narrow screen
// the pans stand one under another. Every canvas text goes through lab(), which pushes its box to simState.labels.
// p5.js 1.9 instance mode.
new p5((p) => {
  const NA = 6.022e23, PER = 1e22;
  const SUB = { Al: { M: 26.98, kind: 'atom', col: [196, 204, 212] }, Fe: { M: 55.85, kind: 'atom', col: [108, 117, 125] },
    H2O: { M: 18.016, kind: 'mol', col: [201, 42, 42] }, NaCl: { M: 58.44, kind: 'unit', col: [232, 89, 12] } };
  const INK = [31, 41, 51], MUTED = [107, 116, 128], ALU = [196, 204, 212], EDGE = [138, 150, 163], GLASS = [238, 245, 249],
        GREEN = [43, 138, 62], PAPER = [246, 241, 230];
  let selMode, selA, selB, slM, slN, lM, lN, readout, labels = [], fh = 16, narrow = false;

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const field = (text) => { const l = p.createElement('label').parent(controls); p.createSpan(text).parent(l); return l; };
    const select = (l, opts, value) => { const s = p.createSelect().parent(l); opts.forEach(([v, name]) => s.option(name, v)); s.selected(value); return s; };
    const names = [['Al', __('alumiini')], ['Fe', __('rauta')], ['H2O', __('vesi')], ['NaCl', __('suola')]];
    selA = select(field(__('aine_vasen')), names, 'H2O');
    selB = select(field(__('aine_oikea')), names, 'NaCl');
    selMode = select(field(__('vertailu')), [['m', __('sama_massa')], ['n', __('sama_maara')]], 'm');
    const lm = p.createElement('label').parent(controls); lM = p.createSpan('').parent(lm); slM = p.createSlider(5, 50, 20, 1).parent(lm);
    const ln = p.createElement('label').parent(controls); lN = p.createSpan('').parent(ln); slN = p.createSlider(0.1, 1, 0.5, 0.05).parent(ln);
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { tila: { input: selMode.elt }, aine: { input: selA.elt }, aine2: { input: selB.elt }, m: { input: slM.elt, unit: 'g' }, n: { input: slN.elt, unit: 'mol' } },
      reset: () => { selMode.selected('m'); selA.selected('H2O'); selB.selected('NaCl'); slM.value(20); slN.value(0.5); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (v, d) => v.toFixed(d).replace('.', DEC);
  const sig = (v) => tx(v, v >= 99.95 ? 0 : v >= 9.995 ? 1 : v >= 0.9995 ? 2 : 3);
  const sci = (N) => { const e = Math.floor(Math.log10(N)); let c = N / 10 ** e, x = e; if (c >= 9.995) { c /= 10; x += 1; } return tx(c, 2) + ' \\cdot 10^{' + x + '}'; };

  const pan = (key, mode) => {
    const S = SUB[key];
    const n = mode === 'm' ? Number(slM.value()) / S.M : Number(slN.value());
    const m = mode === 'm' ? Number(slM.value()) : n * S.M;
    return { key, S, n, m, N: n * NA, dots: Math.round(n * NA / PER) };
  };
  const kindWord = (k) => __(k === 'atom' ? 'atomia' : k === 'mol' ? 'molekyylia' : 'yksikkoa');
  const nameOf = (k) => __(k === 'Al' ? 'alumiini' : k === 'Fe' ? 'rauta' : k === 'H2O' ? 'vesi' : 'suola');

  p.draw = () => {
    const mode = selMode.value(), A = pan(selA.value(), mode), B = pan(selB.value(), mode);
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    const k = narrow ? 600 / cw : 1;
    fh = narrow ? Math.round(13 * k) : 16;
    const H = narrow ? 770 : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    slM.elt.parentElement.style.display = mode === 'm' ? '' : 'none';
    slN.elt.parentElement.style.display = mode === 'n' ? '' : 'none';
    lM.html(__('massa', { m: slM.value() }));
    lN.html(__('maara', { n: tx(Number(slN.value()), 2) }));
    labels = [];
    p.background(...PAPER);
    if (narrow) { drawPan(A, 0, 0, 600, 360); drawPan(B, 0, 375, 600, 360); lab(__('piste'), 300, 755, 'c', MUTED); }
    else {
      drawPan(A, 0, 0, 300, 370); drawPan(B, 300, 0, 300, 370);
      p.stroke(...EDGE); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 6]); p.line(300, 14, 300, 360); p.drawingContext.setLineDash([]);
      lab(__('piste'), 300, 392, 'c', MUTED);
    }
    readout.html([A, B].map((q) => __('lukemat', { aine: nameOf(q.key), M: tx(q.S.M, q.key === 'H2O' ? 3 : 2), m: sig(q.m), n: sig(q.n), N: sci(q.N), lajit: kindWord(q.S.kind) })).join('<br>'));
    window.simState = { tila: mode, aine: A.key, aine2: B.key, M: A.S.M, m: A.m, n: A.n, N23: A.N / 1e23, dots: A.dots,
      M2: B.S.M, m2: B.m, n2: B.n, N23_2: B.N / 1e23, dots2: B.dots, labels };
  };

  // --- one scale with its container of particle dots; x0..x0+w, y0..y0+h ---
  function drawPan(q, x0, y0, w, h) {
    const cx = x0 + w / 2, bw = narrow ? 340 : 232, bt = y0 + 2.1 * fh, bb = y0 + h - 2.1 * fh - 104;
    lab('$\\text{' + nameOf(q.key) + '}$', cx, y0 + 1.3 * fh, 'c', INK);
    const c = p.drawingContext;
    p.noStroke(); p.fill(...GLASS); p.rect(cx - bw / 2, bt, bw, bb - bt, 0, 0, 14, 14);
    p.noFill(); p.stroke(...INK); p.strokeWeight(3);
    p.beginShape(); p.vertex(cx - bw / 2, bt); p.vertex(cx - bw / 2, bb - 10); p.vertex(cx - bw / 2 + 10, bb); p.vertex(cx + bw / 2 - 10, bb); p.vertex(cx + bw / 2, bb - 10); p.vertex(cx + bw / 2, bt); p.endShape();
    const step = narrow ? 14.5 : 11.5, cols = Math.floor((bw - 12) / step), r = step * 0.42;
    for (let i = 0; i < q.dots; i++) {
      const x = cx - (cols * step) / 2 + step * (i % cols + 0.5), y = bb - 8 - step * (Math.floor(i / cols) + 0.5);
      dot(x, y, r, q);
    }
    // the scale: pan, neck, body with the display
    const st = bb + 4;
    p.stroke(...INK); p.strokeWeight(2.5); p.fill(...ALU); p.rect(cx - bw / 2 - 8, st, bw + 16, 12, 6);
    p.fill(...EDGE); p.rect(cx - 36, st + 12, 72, 10);
    const g = c.createLinearGradient(0, st + 22, 0, st + 92);
    g.addColorStop(0, 'rgb(232,236,240)'); g.addColorStop(1, 'rgb(' + ALU.join(',') + ')');
    c.save(); c.fillStyle = g; c.beginPath(); c.moveTo(cx - bw / 2 + 14, st + 22); c.lineTo(cx + bw / 2 - 14, st + 22); c.lineTo(cx + bw / 2 + 2, st + 92); c.lineTo(cx - bw / 2 - 2, st + 92); c.closePath(); c.fill(); c.restore();
    p.noFill(); p.beginShape(); p.vertex(cx - bw / 2 + 14, st + 22); p.vertex(cx + bw / 2 - 14, st + 22); p.vertex(cx + bw / 2 + 2, st + 92); p.vertex(cx - bw / 2 - 2, st + 92); p.endShape(p.CLOSE);
    p.fill(...GLASS); p.rect(cx - 80, st + 32, 160, 50, 6);
    lab('$m = ' + sig(q.m) + '\\,\\text{g}$', cx, st + 57 + 0.3 * fh, 'c', INK);
    lab('$N = ' + sci(q.N) + '$', cx, y0 + h - 0.5 * fh, 'c', INK);
  }

  function dot(x, y, r, q) {
    p.strokeWeight(1.2); p.stroke(...INK);
    if (q.S.kind === 'unit') { p.fill(...q.S.col); p.arc(x, y, 2 * r, 2 * r, p.HALF_PI, p.PI + p.HALF_PI, p.PIE); p.fill(...GREEN); p.arc(x, y, 2 * r, 2 * r, -p.HALF_PI, p.HALF_PI, p.PIE); return; }
    p.fill(...q.S.col); p.circle(x, y, 2 * r);
    if (q.S.kind === 'mol') { p.fill(255); p.circle(x - r * 0.75, y + r * 0.65, r * 0.9); p.circle(x + r * 0.75, y + r * 0.65, r * 0.9); }
  }

  // every canvas text: its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), x0 = Math.min(Math.max(align === 'c' ? x - w / 2 : x, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
});
