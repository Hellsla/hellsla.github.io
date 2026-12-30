// fy5-12 Aaltojen interferenssi: two in-phase point sources of the same frequency in a ripple tank, seen from above.
// Sources S1, S2 at (−d/2, 0) and (d/2, 0) in cm; each sends a circular wave y_i = A sin(2π(f t − s_i/λ)), A = 1,0 mm,
// with no decay with distance (stated in the lesson's Mallin oletukset); f = v/λ with v = 20 cm/s. The water surface is
// the superposition y1 + y2, drawn as a colour map (light = crest, dark = trough). The point P moves on the line y = L =
// 8,0 cm; the readout gives s1, s2, the path difference Δs = |s1 − s2|, Δs/λ and the amplitude at P, which the sim finds
// by adding the two waves at P over one period (largest |y1 + y2| of 360 samples), so the result emerges from the sum.
// The right (or lower) panel draws y1, y2 and y1 + y2 at P against time. Nodal lines Δs = (n + ½)λ on request.
// Work queue 58.2: P is free in the plane: its distance L from the line of the sources is a slider (2–10 cm, 8 at the
// start), and P is dragged in the picture (sim-embed.js flSimDrag, slider mode: the sliders x and L stay the truth) or
// moved with the arrow keys (0,5 cm a press). The sources may have a phase difference k (0…1 period in steps of ⅛): S2
// lags, y_2 = A sin(2π(f t − s_2/λ − k)). At P the waves cancel when (s_2 − s_1)/λ + k = n + ½, so the nodal lines are the
// hyperbola branches s_2 − s_1 = (n + ½ − k)λ for every integer n with |s_2 − s_1| < d: with k = 0 the old symmetric
// lines, with k = ½ the centre line x = 0 itself. The amplitude at P still comes from the summed waves. While an
// experiment has locked a control, L is 8,0 cm and k is 0 as its texts assume.
// Time is slowed: the speed select scales simulated time (hidas 0,05 ×, normaali 0,1 ×, nopea 0,25 ×).
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const A = 1.0, V = 20.0, NS = 360;
  let L = 8.0;                                                           // cm, P's distance from the line of the sources (slider)
  const BLUE = [47, 116, 181], VIOLET = [112, 72, 232], INKC = [31, 41, 51], MUTEDC = [107, 116, 128], RULEC = [201, 194, 178], GRID = [227, 220, 203];
  const DARK = [22, 78, 132], LIGHT = [238, 247, 253];
  // geometry: wide 600 x 400 (tank left, signals right); narrow (sim-root < 500 px) 600 x 790, stacked
  const WIDE = { H: 400, fw: 360, fh: 400, sc: 15, ox: 180, oy: 372, cell: 4, gx0: 392, gx1: 566, rows: [86, 186, 308], amp: 24, gy: 0 };
  const NARROW = { H: 790, fw: 600, fh: 400, sc: 25, ox: 300, oy: 380, cell: 5, gx0: 96, gx1: 520, rows: [500, 600, 720], amp: 24, gy: 400 };
  let G = WIDE, narrow = false, sk = 1, fs = 13, labels = [];
  let btn, selSpeed, slD, slL, slX, slY, slK, lD, lL, lX, lY, lK, cbNodal, readout;
  let t = 0, running = true, off = null, offCtx = null, img = null, r1 = null, r2 = null, cacheKey = '';

  const params = () => ({ d: Number(slD.value()), lam: Number(slL.value()), x: Number(slX.value()), L: Number(slY.value()), k: Number(slK.value()) });
  const wave = (s, lam, f, tt, k = 0) => A * Math.sin(2 * Math.PI * (f * tt - s / lam - k));   // k: the source's lag in periods

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('pysayta')).parent(controls);
    btn.elt.addEventListener('click', () => { running = !running; });
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.05'); selSpeed.option(__('normaali'), '0.1'); selSpeed.option(__('nopea'), '0.25'); selSpeed.selected('0.1');
    const l1 = p.createElement('label').parent(controls); lD = p.createSpan('').parent(l1); slD = p.createSlider(2, 10, 6, 0.5).parent(l1);
    const l2 = p.createElement('label').parent(controls); lL = p.createSpan('').parent(l2); slL = p.createSlider(1, 4, 2, 0.5).parent(l2);
    const l3 = p.createElement('label').parent(controls); lX = p.createSpan('').parent(l3); slX = p.createSlider(-11, 11, 0, 0.1).parent(l3);
    const l4 = p.createElement('label').parent(controls); lY = p.createSpan('').parent(l4); slY = p.createSlider(2, 10, 8, 0.1).parent(l4);
    const l5 = p.createElement('label').parent(controls); lK = p.createSpan('').parent(l5); slK = p.createSlider(0, 1, 0, 0.125).parent(l5);
    const lk = p.createElement('label').parent(controls); cbNodal = p.createCheckbox('', false).parent(lk); p.createSpan(__('solmuviivat')).parent(lk);
    p.textFont('Arial');
    // P is dragged in the tank or moved with the arrow keys: both write the sliders x and L (a locked one stays)
    if (window.flSimDrag) window.flSimDrag(p.canvas, {
      handles: () => [{ id: 'P', x: G.ox + Number(slX.value()) * G.sc, y: G.oy - Number(slY.value()) * G.sc, r: 10 * sk }],
      params: { x: slX.elt, L: slY.elt },
      toParams: (x, y) => ({ x: (x - G.ox) / G.sc, L: (G.oy - y) / G.sc }),
      keys: { ArrowLeft: { x: -5 }, ArrowRight: { x: 5 }, ArrowUp: { L: 5 }, ArrowDown: { L: -5 } },
    });
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { d: { input: slD.elt, unit: 'cm' }, lam: { input: slL.elt, unit: 'cm' }, x: { input: slX.elt, unit: 'cm' }, L: { input: slY.elt, unit: 'cm' }, vaihe: { input: slK.elt, unit: '' } },
      reset: () => { slD.value(6); slL.value(2); slX.value(0); slY.value(8); slK.value(0); cbNodal.checked(false); t = 0; running = true; },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    // an experiment (it locks d, λ or x) is written for L = 8,0 cm and sources in phase
    const exp = [slD, slL, slX].some((q) => q.elt.disabled);
    if (exp) { if (Number(slY.value()) !== 8) slY.value(8); if (Number(slK.value()) !== 0) slK.value(0); }
    for (const q of [slY, slK]) if (exp && !q.elt.disabled) { q.elt.disabled = true; q.elt.dataset.exp = '1'; } else if (!exp && q.elt.dataset.exp) { q.elt.disabled = false; delete q.elt.dataset.exp; }
    const P = params(), f = V / P.lam;
    L = P.L;
    if (running) t += Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value());
    const s1 = Math.hypot(P.x + P.d / 2, L), s2 = Math.hypot(P.x - P.d / 2, L), ds = Math.abs(s1 - s2);
    let AP = 0;                                                        // the amplitude at P from the sum of the two waves
    for (let k = 0; k < NS; k++) { const tt = k / NS / f; AP = Math.max(AP, Math.abs(wave(s1, P.lam, f, tt) + wave(s2, P.lam, f, tt, P.k))); }
    lD.html(__('vali', { d: tx(P.d, 1) }));
    lL.html(__('aallonpituus', { l: tx(P.lam, 1) }));
    lX.html(__('paikka', { x: tx(P.x, 1) }));
    lY.html(__('etaisyys', { L: tx(P.L, 1) }));
    lK.html(__('vaihe', { f: '$' + String(P.k).replace('.', DEC) + '$' }));
    const bt = running ? __('pysayta') : __('kaynnista');
    if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat', { s1: tx(s1, 2), s2: tx(s2, 2), ds: tx(ds, 2), r: tx(ds / P.lam, 2), ap: tx(AP, 1), f: sig2(f) }));
    window.simState = { d: P.d, lam: P.lam, x: P.x, L, vaihe: P.k, A, v: V, f, s1, s2, ds, ratio: ds / P.lam, AP, t, running, nodal: cbNodal.checked(), solmut: nodalDiffs(P), narrow, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    const k = Math.max(1, 600 / cw);
    sk = narrow ? k : 1;                                               // strokes grow with the label size on a phone
    fs = narrow ? Math.round(14 * k) : 13;
    G = narrow ? NARROW : WIDE;
    window.simState.narrow = narrow;
    if (p.__H !== G.H) { p.__H = G.H; p.resizeCanvas(600, G.H); cacheKey = ''; setTimeout(() => p.redraw(), 0); return; }   // the resize clears the drawing state: draw again next frame
    labels = [];
    p.background(255);
    tank(P, f, s1, s2);
    signals(P, f, s1, s2, AP);
    window.simState.labels = labels;
  };

  // the nodal lines: the signed path differences s2 − s1 = (n + ½ − k)λ that fit between the sources (|s2 − s1| < d)
  function nodalDiffs(P) {
    const out = [];
    for (let n = -Math.ceil(P.d / P.lam) - 2; n <= Math.ceil(P.d / P.lam) + 2; n++) { const dl = (n + 0.5 - P.k) * P.lam; if (Math.abs(dl) < P.d - 1e-9) out.push(dl); }
    return out;
  }

  // --- the ripple tank from above: the summed surface as a colour map, the sources, the line and P ---
  function tank(P, f, s1, s2) {
    const { fw, fh, sc, ox, oy, cell } = G, cols = Math.ceil(fw / cell), rows = Math.ceil(fh / cell);
    const key = [narrow, P.d].join(',');
    if (key !== cacheKey || !off) {                                    // the distances of every cell from both sources
      cacheKey = key; off = document.createElement('canvas'); off.width = cols; off.height = rows;
      offCtx = off.getContext('2d'); img = offCtx.createImageData(cols, rows);
      r1 = new Float32Array(cols * rows); r2 = new Float32Array(cols * rows);
      for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
        const X = ((i + 0.5) * cell - ox) / sc, Y = (oy - (j + 0.5) * cell) / sc;
        r1[j * cols + i] = Math.hypot(X + P.d / 2, Y); r2[j * cols + i] = Math.hypot(X - P.d / 2, Y);
      }
    }
    const ph = 2 * Math.PI * f * t, kk = 2 * Math.PI / P.lam, D = img.data;
    for (let q = 0; q < cols * rows; q++) {
      const u = (Math.sin(ph - kk * r1[q]) + Math.sin(ph - kk * r2[q] - 2 * Math.PI * P.k) + 2) / 4;
      D[4 * q] = DARK[0] + (LIGHT[0] - DARK[0]) * u; D[4 * q + 1] = DARK[1] + (LIGHT[1] - DARK[1]) * u;
      D[4 * q + 2] = DARK[2] + (LIGHT[2] - DARK[2]) * u; D[4 * q + 3] = 255;
    }
    offCtx.putImageData(img, 0, 0);
    const c = p.drawingContext; c.save(); c.imageSmoothingEnabled = true; c.drawImage(off, 0, 0, cols * cell, rows * cell); c.restore();
    c.save();                                                          // the tank's rim: the water darkens a little towards its edges
    for (const [x0, y0, x1, y1, rx, ry, rw, rh] of [[0, 0, 0, 16, 0, 0, fw, 16], [0, fh, 0, fh - 16, 0, fh - 16, fw, 16], [0, 0, 16, 0, 0, 0, 16, fh], [fw, 0, fw - 16, 0, fw - 16, 0, 16, fh]]) {
      const gr = c.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, 'rgba(10,40,80,0.28)'); gr.addColorStop(1, 'rgba(10,40,80,0)');
      c.fillStyle = gr; c.fillRect(rx, ry, rw, rh);
    }
    c.restore();
    const X = (x) => ox + x * sc, Y = (y) => oy - y * sc;
    // nodal lines Δs = (n + ½)λ: hyperbolas with the sources as foci
    if (cbNodal.checked()) {
      c.save(); c.beginPath(); c.rect(0, 0, fw, fh); c.clip();
      p.noFill(); p.stroke(255, 255, 255); p.strokeWeight(2 * sk); p.drawingContext.setLineDash([7 * sk, 5 * sk]);
      for (const dl of nodalDiffs(P)) {                                 // each line: s2 − s1 = dl, the branch on the side of the nearer source
        const a = Math.abs(dl) / 2, cc = P.d / 2, b = Math.sqrt(cc * cc - a * a), sgn = dl > 0 ? -1 : 1;
        p.beginShape();
        for (let y = (oy - fh) / sc - 1; y <= oy / sc + 1; y += 0.2) p.vertex(X(sgn * a * Math.sqrt(1 + y * y / (b * b))), Y(y));
        p.endShape();
      }
      p.drawingContext.setLineDash([]); c.restore();
    }
    // the measurement line y = L and the paths S1 -> P, S2 -> P
    p.stroke(255); p.strokeWeight(2 * sk); p.drawingContext.setLineDash([9 * sk, 7 * sk]); p.line(6, Y(L), fw - 6, Y(L)); p.drawingContext.setLineDash([]);
    for (const [col, wgt] of [[[255, 255, 255, 170], 4.6 * sk], [INKC, 2 * sk]]) {   // the paths: ink on a pale rim, clear on dark and light water
      p.stroke(...col); p.strokeWeight(wgt);
      p.line(X(-P.d / 2), Y(0), X(P.x), Y(L)); p.line(X(P.d / 2), Y(0), X(P.x), Y(L));
    }
    // the sources: dippers touching the water, lit from the upper left
    for (const xs of [-P.d / 2, P.d / 2]) {
      p.noStroke(); p.fill(10, 30, 60, 70); p.circle(X(xs) + 2 * sk, Y(0) + 2.5 * sk, 14 * sk);
      p.fill(...INKC); p.stroke(255); p.strokeWeight(2 * sk); p.circle(X(xs), Y(0), 12 * sk);
      p.noStroke(); p.fill(255, 255, 255, 150); p.circle(X(xs) - 1.8 * sk, Y(0) - 1.8 * sk, 3.4 * sk);
    }
    // P
    p.noStroke(); p.fill(10, 30, 60, 70); p.circle(X(P.x) + 2 * sk, Y(L) + 2.5 * sk, 18 * sk);
    p.fill(255); p.stroke(...INKC); p.strokeWeight(3 * sk); p.circle(X(P.x), Y(L), 16 * sk);
    lab(__('lbl_s1'), X(-P.d / 2) - 10 * sk, Y(0) + fs * 0.35, 'r', INKC, true);
    lab(__('lbl_s2'), X(P.d / 2) + 10 * sk, Y(0) + fs * 0.35, 'l', INKC, true);
    lab(__('lbl_p'), X(P.x) + 12 * sk, Y(L) - 12 * sk, 'l', INKC, true);
    lab(__('lbl_ds1'), (X(-P.d / 2) + X(P.x)) / 2 - 8 * sk, (Y(0) + Y(L)) / 2, 'r', INKC, true);
    lab(__('lbl_ds2'), (X(P.d / 2) + X(P.x)) / 2 + 8 * sk, (Y(0) + Y(L)) / 2, 'l', INKC, true);
    if (P.x < 0) lab(__('lbl_line_l', { L: tx(L, 1) }), fw - 10, Y(L) - 8 * sk, 'r', INKC, true);   // above the line on the side P is not on: clear of P, the paths and the sources
    else lab(__('lbl_line_l', { L: tx(L, 1) }), 10, Y(L) - 8 * sk, 'l', INKC, true);
    c.save(); const pg = c.createLinearGradient(0, narrow ? G.gy : 0, 0, G.H);   // the signal panel: paper, with a soft shadow at its edge
    pg.addColorStop(0, 'rgb(255,255,255)'); pg.addColorStop(1, 'rgb(246,248,251)'); c.fillStyle = pg;
    if (narrow) c.fillRect(0, G.gy, 600, G.H - G.gy); else c.fillRect(fw, 0, 600 - fw, 400);
    const sh = narrow ? c.createLinearGradient(0, G.gy, 0, G.gy + 9 * sk) : c.createLinearGradient(fw, 0, fw + 9, 0);
    sh.addColorStop(0, 'rgba(31,41,51,0.14)'); sh.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sh;
    if (narrow) c.fillRect(0, G.gy, 600, 9 * sk); else c.fillRect(fw, 0, 9, 400);
    c.restore();
    p.stroke(220); p.strokeWeight(1);
    if (narrow) p.line(0, G.gy, 600, G.gy); else p.line(fw, 0, fw, 400);
  }

  // --- the two waves and their sum at P against time (the last two periods, now at the right end) ---
  function signals(P, f, s1, s2, AP) {
    const { gx0, gx1, rows, amp } = G, T = 1 / f, win = 2 * T;
    const X = (tt) => gx0 + (tt - (t - win)) / win * (gx1 - gx0);
    const traces = [[rows[0], 1, (tt) => wave(s1, P.lam, f, tt), BLUE, __('lbl_y1')],
                    [rows[1], 1, (tt) => wave(s2, P.lam, f, tt, P.k), VIOLET, __('lbl_y2')],
                    [rows[2], 2, (tt) => wave(s1, P.lam, f, tt) + wave(s2, P.lam, f, tt, P.k), INKC, __('lbl_sum')]];
    lab(__('lbl_otsikko'), (gx0 + gx1) / 2, rows[0] - 2 * amp - 14 * sk, 'c', INKC);
    for (const [yc, span, fn, col, name] of traces) {
      const top = yc - span * amp - 4 * sk, bot = yc + span * amp + 4 * sk;
      p.noStroke(); p.fill(250, 248, 242); p.rect(gx0, yc - span * amp, gx1 - gx0, 2 * span * amp);   // the plot area, like graph paper
      p.stroke(...GRID); p.strokeWeight(1.5);
      for (const v of [-2, -1, 1, 2]) if (Math.abs(v) <= span) p.line(gx0, yc - v * amp, gx1, yc - v * amp);
      p.stroke(...INKC); p.strokeWeight(2 * sk); p.line(gx0, bot, gx0, top - 8 * sk); p.line(gx0, yc, gx1 + 8 * sk, yc);
      p.noStroke(); p.fill(...INKC);
      p.triangle(gx1 + 18 * sk, yc, gx1 + 6 * sk, yc - 5 * sk, gx1 + 6 * sk, yc + 5 * sk);
      p.triangle(gx0, top - 18 * sk, gx0 - 5 * sk, top - 6 * sk, gx0 + 5 * sk, top - 6 * sk);
      for (const [c2, w2] of [[[255, 255, 255, 190], 6 * sk], [col, 3 * sk]]) {                         // a pale rim under the curve
        p.noFill(); p.stroke(...c2); p.strokeWeight(w2); p.beginShape();
        for (let j = 0; j <= 160; j++) { const tt = t - win + win * j / 160; p.vertex(X(tt), yc - fn(tt) * amp); }
        p.endShape();
      }
      p.stroke(255); p.strokeWeight(1.5 * sk); p.fill(...col); p.circle(gx1, yc - fn(t) * amp, 9 * sk);
      lab(name, gx0 + 12 * sk, top - 6 * sk, 'l', col);
      lab(__('lbl_t'), gx1 + 22 * sk, yc + fs * 0.35, 'l', INKC);
    }
    // the sum's amplitude, read off as dashed guides
    if (AP > 0.05) {
      p.stroke(...MUTEDC); p.strokeWeight(1.5 * sk); p.drawingContext.setLineDash([6 * sk, 5 * sk]);
      p.line(gx0, rows[2] - AP * amp, gx1, rows[2] - AP * amp); p.line(gx0, rows[2] + AP * amp, gx1, rows[2] + AP * amp);
      p.drawingContext.setLineDash([]);
      if (AP > 0.3) lab(__('lbl_ap'), gx1 - 6 * sk, rows[2] - AP * amp - 8 * sk, 'r', INKC, true);
    }
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates); bg puts a white box under it
  function lab(s, x, y, align, col, bg) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fs);
    const w = p.textWidth(s), xa = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    const x0 = Math.min(Math.max(xa, 2), 600 - w - 2);                 // never past the canvas edge
    y = Math.min(Math.max(y, 0.8 * fs), G.H - 0.3 * fs);
    if (bg) { p.noStroke(); p.fill(255, 255, 255, 225); p.rect(x0 - 3, y - 0.85 * fs, w + 6, 1.15 * fs, 3); }
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fs, x1: x0 + w, y1: y + 0.25 * fs });
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  const sig2 = (x) => tx(x, Math.max(0, 1 - Math.floor(Math.log10(Math.abs(x)) + 1e-9)));
});
