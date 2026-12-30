// fy7-8 Muuntaja ja sähköenergian siirto: a power plant sends the power P to a town along a transmission line.
// The generator gives 20 kV; an ideal step-up transformer raises it to the transmission voltage U (ratio N2 : N1 =
// U : 20 kV), and an ideal step-down transformer in the town lowers it again. Model: the line is treated as one
// two-conductor line whose conductors have the total resistance R = r l with r = 0,040 Ω/km. The line current is
// I = P / U and the power turned into heat in the line is P_h = R I²; the town receives P − P_h. When R I ≥ U the
// loss would be at least the sent power: the transfer is impossible and the sim says so (simState.mahdoton).
// The picture: plant, step-up transformer, pylons with the line (redder as the loss share grows, heat shimmer
// above it), step-down transformer and the town with lit windows; under it two bars to one scale: the delivered
// power (green) and the loss (orange). On a narrow screen the canvas grows taller and the labels larger (NOTES §4).
// The other view (Näkymä) is an ideal transformer: U1 = 230 V, U2 = U1 N2 / N1, I2 = U2 / R (resistive load),
// P = U2 I2, I1 = P / U1. The flux drawn in the core is an illustration.
// Static: drawn again on every frame, no animation. Every canvas text goes through lab() (simState.labels).
new p5((p) => {
  const UG = 20, RKM = 0.040;                                    // generator voltage (kV), line resistance (Ω/km)
  const INKC = [31, 41, 51], MUTEDC = [107, 116, 128], HOT = [201, 42, 42], HEATC = [232, 89, 12], HEATL = [255, 192, 120];
  const GREEN = [43, 138, 62], GREENL = [178, 242, 187], IRONC = [108, 117, 125], ALU = [196, 204, 212], SANDL = [241, 223, 181];
  const SKY = [238, 245, 249], COPPERC = [184, 98, 45];
  const U1 = 230;                                                // primary voltage of the transformer view (V)
  let slU, slP, slL, lU, lP, lL, selV, slN1, slN2, slR, lN1, lN2, lR, note, readout, labels = [];

  const state = () => {
    const U = Number(slU.value()), P = Number(slP.value()), l = Number(slL.value());
    const R = RKM * l, I = P * 1e6 / (U * 1e3), Ph = R * I * I / 1e6;
    const mahdoton = R * I >= U * 1e3;
    return { U, P, l, R, I, Ph, osuus: Ph / P * 100, perille: mahdoton ? 0 : P - Ph, N21: U / UG, mahdoton };
  };

  const trafoState = () => {
    const N1 = Number(slN1.value()), N2 = Number(slN2.value()), R = Number(slR.value());
    const U2 = U1 * N2 / N1, I2 = U2 / R, P = U2 * I2;
    return { N1, N2, R, U1, U2, I2, P, I1: P / U1 };
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l0 = p.createElement('label').parent(controls); p.createSpan(__('nakyma')).parent(l0); selV = p.createSelect().parent(l0);
    selV.option(__('muuntaja'), 'muuntaja'); selV.option(__('linja'), 'linja'); selV.selected('linja');
    selV.elt.addEventListener('change', () => p.redraw());
    const l1 = p.createElement('label').parent(controls); lU = p.createSpan('').parent(l1); slU = p.createSlider(20, 400, 400, 10).parent(l1);
    const l2 = p.createElement('label').parent(controls); lP = p.createSpan('').parent(l2); slP = p.createSlider(50, 500, 200, 50).parent(l2);
    const l3 = p.createElement('label').parent(controls); lL = p.createSpan('').parent(l3); slL = p.createSlider(10, 300, 150, 10).parent(l3);
    const l4 = p.createElement('label').parent(controls); lN1 = p.createSpan('').parent(l4); slN1 = p.createSlider(200, 1000, 500, 50).parent(l4);
    const l5 = p.createElement('label').parent(controls); lN2 = p.createSpan('').parent(l5); slN2 = p.createSlider(50, 500, 100, 50).parent(l5);
    const l6 = p.createElement('label').parent(controls); lR = p.createSpan('').parent(l6); slR = p.createSlider(20, 200, 50, 10).parent(l6);
    note = p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { nakyma: { input: selV.elt, unit: '' }, U: { input: slU.elt, unit: 'kV' }, P: { input: slP.elt, unit: 'MW' },
        l: { input: slL.elt, unit: 'km' }, N1: { input: slN1.elt, unit: '' }, N2: { input: slN2.elt, unit: '' }, R: { input: slR.elt, unit: 'Ω' } },
      reset: () => { selV.selected('linja'); slU.value(400); slP.value(200); slL.value(150); slN1.value(500); slN2.value(100); slR.value(50); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const trafoView = selV.value() === 'muuntaja';
    for (const [el, on] of [[slU, !trafoView], [slP, !trafoView], [slL, !trafoView], [slN1, trafoView], [slN2, trafoView], [slR, trafoView]])
      el.elt.closest('label').style.display = on ? '' : 'none';
    note.elt.style.display = trafoView ? 'none' : '';
    if (trafoView) { drawTrafo(); return; }
    const s = state();
    lU.html(__('jannite', { U: tx(s.U, 0) })); lP.html(__('teho', { P: tx(s.P, 0) })); lL.html(__('pituus', { l: tx(s.l, 0) }));
    readout.html(s.mahdoton
      ? __('lukemat_mahdoton', { I: tx(s.I, 0), R: tx(s.R, 1), n: nr(s.N21) })
      : __('lukemat', { Ph: mw(s.Ph), o: tx(s.osuus, s.osuus < 10 ? 2 : 1), I: tx(s.I, 0), R: tx(s.R, 1), Pp: mw(s.perille), n: nr(s.N21) }));
    window.simState = { U: s.U, P: s.P, l: s.l, R: s.R, I: s.I, Ph: s.mahdoton ? null : s.Ph, osuus: s.mahdoton ? null : s.osuus, perille: s.perille, N21: s.N21, mahdoton: s.mahdoton, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    const narrow = cw < 500, H = narrow ? 600 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }
    const fh = narrow ? Math.round(14 * k) : Math.round((k > 1.2 ? 14 : 13) * k);
    labels = [];
    { const c = p.drawingContext; c.save(); const bg = c.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, 'rgb(253,253,254)'); bg.addColorStop(1, 'rgb(243,245,248)'); c.fillStyle = bg; c.fillRect(0, 0, 600, H); c.restore(); }
    const yg = narrow ? 300 : 236, yl = yg + 16 + fh * 1.15;   // ground line; the labels under it
    scene(s, fh, yg, yl);
    bars(s, fh, yl + fh * 0.4, H - 10);
    window.simState.labels = labels;
  };

  // --- the transformer view: an AC source, the primary coil, the iron core with its flux, the secondary coil, a load ---
  // three significant figures (a small current must not read as 0,00 A)
  const sig = (x) => { const d = 2 - Math.floor(Math.log10(Math.abs(x) || 1)); return d >= 0 ? tx(x, d) : tx(Math.round(x * 10 ** d) / 10 ** d, 0); };
  function drawTrafo() {
    const t = trafoState();
    lN1.html(__('n1', { n: t.N1 })); lN2.html(__('n2', { n: t.N2 })); lR.html(__('r', { R: t.R }));
    readout.html(__('lukemat_muuntaja', { u1: tx(t.U1, 0), u2: tx(t.U2, t.U2 < 100 ? 1 : 0), i1: sig(t.I1), i2: sig(t.I2), p: sig(t.P) }));
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw), narrow = cw < 500;
    const H = narrow ? 450 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }
    const fh = narrow ? Math.round(14 * k) : Math.round((k > 1.2 ? 14 : 13) * k);
    labels = [];
    const c = p.drawingContext, cy = H / 2;
    c.save(); const bg = c.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, 'rgb(253,253,254)'); bg.addColorStop(1, 'rgb(243,245,248)'); c.fillStyle = bg; c.fillRect(0, 0, 600, H); c.restore();
    const X0 = 190, X1 = 410, Y0 = cy - 120, Y1 = cy + 120, T = 40;   // the core's outer edges and leg width
    // the iron core: a rectangular ring with a lamination shade
    c.save(); const cg = c.createLinearGradient(X0, Y0, X1, Y1); cg.addColorStop(0, 'rgb(170,178,188)'); cg.addColorStop(1, 'rgb(112,120,130)');
    c.fillStyle = cg; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 2;
    c.beginPath(); c.rect(X0, Y0, X1 - X0, Y1 - Y0); c.rect(X0 + T, Y0 + T, X1 - X0 - 2 * T, Y1 - Y0 - 2 * T); c.fill('evenodd'); c.stroke(); c.restore();
    // the flux inside the core: a dashed loop with arrowheads (illustration)
    p.noFill(); p.stroke(...GREEN); p.strokeWeight(2.5); c.setLineDash([9, 6]);
    p.rect(X0 + T / 2, Y0 + T / 2, X1 - X0 - T, Y1 - Y0 - T, 12); c.setLineDash([]);
    p.noStroke(); p.fill(...GREEN);
    p.triangle(306, Y0 + T / 2, 294, Y0 + T / 2 - 7, 294, Y0 + T / 2 + 7); p.triangle(294, Y1 - T / 2, 306, Y1 - T / 2 - 7, 306, Y1 - T / 2 + 7);
    const top = cy - 66, bot = cy + 66;
    const a = coil(X0, T, top, bot, t.N1, COPPERC), b = coil(X1 - T, T, top, bot, t.N2, [25, 113, 194]);
    // primary circuit: the AC source on the left
    wire([[X0 - 5, a.first - 2], [90, a.first - 2], [90, cy - 22]]); wire([[X0 + T + 5, a.last + 2], [X0 + T + 5, bot + 4], [90, bot + 4], [90, cy + 22]]);
    p.stroke(...INKC); p.strokeWeight(2); p.fill(255); p.circle(90, cy, 44);
    p.noFill(); p.beginShape(); for (let i = 0; i <= 24; i++) p.vertex(76 + i * 28 / 24, cy - 9 * Math.sin(i / 24 * 2 * Math.PI)); p.endShape();
    // secondary circuit: the load resistor on the right
    wire([[X1 + 5, b.first + 2], [510, b.first + 2], [510, cy - 34]]); wire([[X1 - T - 5, b.last - 2], [X1 - T - 5, bot + 4], [510, bot + 4], [510, cy + 34]]);
    p.stroke(...INKC); p.strokeWeight(2); p.fill(255); p.rect(498, cy - 34, 24, 68, 3);
    lab(`$U_1$`, 60, cy + fh * 0.35, 'r', fh, INKC);
    lab(`$U_2$`, 455, top - 10, 'c', fh, INKC);
    lab(`$R$`, 534, cy + fh * 0.35, 'l', fh, INKC);
    lab(`$N_1 = ${t.N1}$`, X0 + T / 2, Y1 + fh * 1.25, 'c', fh, COPPERC);
    lab(`$N_2 = ${t.N2}$`, X1 - T / 2, Y1 + fh * 1.25, 'c', fh, [25, 113, 194]);
    window.simState = { nakyma: 'muuntaja', N1: t.N1, N2: t.N2, R_load: t.R, U1: t.U1, U2: t.U2, I1: t.I1, I2: t.I2, Pl: t.P,
      U: null, P: null, l: null, I: null, Ph: null, osuus: null, perille: null, N21: null, mahdoton: false, labels };
  }
  // a winding round one leg of the core: turns drawn in proportion to N (one loop for every 50)
  function coil(x, T, y0, y1, N, col) {                     // returns the heights of the first and last turn
    const n = Math.round(N / 50), step = (y1 - y0) / Math.max(n, 1);
    p.noFill();
    for (let i = 0; i < n; i++) {
      const y = y0 + (i + 0.5) * step;
      p.stroke(...INKC); p.strokeWeight(5); p.line(x - 5, y - 2, x + T + 5, y + 2);
      p.stroke(...col); p.strokeWeight(3); p.line(x - 5, y - 2, x + T + 5, y + 2);
    }
    return { first: y0 + 0.5 * step, last: y0 + (n - 0.5) * step };
  }
  function wire(pts) {
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2.5);
    for (let i = 0; i < pts.length - 1; i++) p.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1]);
  }

  // --- the scene: sky, ground, plant, transformers, pylons, line, town; ground line at y = yg ---
  function scene(s, fh, yg, yl) {
    const c = p.drawingContext, gr = c.createLinearGradient(0, 0, 0, yg);
    gr.addColorStop(0, 'rgb(176,212,247)'); gr.addColorStop(0.6, 'rgb(214,234,251)'); gr.addColorStop(1, `rgb(${SKY.join(',')})`);
    c.fillStyle = gr; c.fillRect(0, 0, 600, yg);
    p.noStroke();
    for (const [cx, cy, q] of [[70, yg - 176, 0.8], [520, yg - 190, 1], [436, yg - 128, 0.55]]) {   // clouds: a flat base and three lobes each
      p.fill(255, 255, 255, 205);
      p.ellipse(cx, cy, 58 * q, 14 * q); p.ellipse(cx - 13 * q, cy - 6 * q, 26 * q, 17 * q); p.ellipse(cx + 5 * q, cy - 9 * q, 32 * q, 21 * q); p.ellipse(cx + 21 * q, cy - 4 * q, 24 * q, 13 * q);
    }
    for (const [col, amp, ph] of [[[186, 210, 228], 26, 0.4], [[168, 204, 190], 15, 2.1]]) {     // far hills in two layers
      p.fill(...col); p.beginShape(); p.vertex(0, yg);
      for (let x = 0; x <= 600; x += 12) p.vertex(x, yg - amp * (0.62 + 0.38 * Math.sin(x * 0.011 + ph) + 0.16 * Math.sin(x * 0.031 + 2 * ph)));
      p.vertex(600, yg); p.endShape(p.CLOSE);
    }
    const vg = (y, h, a, b) => { const g2 = c.createLinearGradient(0, y, 0, y + h); g2.addColorStop(0, `rgb(${a.join(',')})`); g2.addColorStop(1, `rgb(${b.join(',')})`); c.fillStyle = g2; c.fillRect(0, y, 600, h); };
    vg(yg, 6, [150, 222, 164], GREENL); vg(yg + 6, 10, SANDL, [226, 204, 156]);
    p.stroke(220); p.strokeWeight(1.5); p.line(0, yg + 16, 600, yg + 16);
    const top = yg - 150;                                          // the conductors' height at the pylons
    // power plant: hall, roof, generator
    shadow(49, yg, 46); shadow(120, yg, 24); shadow(480, yg, 24); shadow(551, yg, 46);
    box(14, yg - 70, 70, 70, SANDL, 0);
    c.save(); const rg = c.createLinearGradient(8, yg - 96, 90, yg - 70); rg.addColorStop(0, 'rgb(150,160,170)'); rg.addColorStop(1, 'rgb(84,92,100)');
    c.fillStyle = rg; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 2; c.lineJoin = 'round'; c.beginPath(); c.moveTo(8, yg - 70); c.lineTo(49, yg - 96); c.lineTo(90, yg - 70); c.closePath(); c.fill(); c.stroke();
    const gg = c.createRadialGradient(44, yg - 40, 2, 49, yg - 34, 15); gg.addColorStop(0, 'rgb(250,251,252)'); gg.addColorStop(0.6, `rgb(${ALU.join(',')})`); gg.addColorStop(1, 'rgb(140,150,162)');   // the generator: a polished housing
    c.fillStyle = gg; c.beginPath(); c.arc(49, yg - 34, 15, 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();
    p.noStroke(); p.fill(...INKC); p.circle(49, yg - 34, 8); p.fill(255, 255, 255, 150); p.circle(47.8, yg - 35.2, 2.4);
    // step-up transformer (two overlapping circles on a box) and step-down transformer
    trafo(120, yg - 40); trafo(480, yg - 40);
    p.stroke(...INKC); p.strokeWeight(2.5); p.line(84, yg - 40, 104, yg - 40);
    // pylons
    const px = [190, 300, 410];
    for (const x of px) pylon(x, yg, top);
    // the line: colour from ink to red with the loss share, thicker when the current is large
    const f = s.mahdoton ? 1 : Math.min(1, s.osuus / 25);
    const col = INKC.map((v, i) => v + (HOT[i] - v) * f);
    const w = 2 + Math.min(3, s.I / 2500);
    const pts = [[136, yg - 40], [px[0], top], [px[1], top], [px[2], top], [464, yg - 40]];
    for (const [cc, ww] of [[[...HOT, 70 * f], w + 7], [[255, 255, 255, 150], w + 2.2], [col, w]]) {   // a warm glow that grows with the loss share, a pale edge, the conductor
      if (cc[3] === 0) continue;
      p.noFill(); p.stroke(...cc); p.strokeWeight(ww);
      for (let i = 0; i < pts.length - 1; i++) {
        const [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
        p.beginShape(); p.vertex(x1, y1); p.quadraticVertex((x1 + x2) / 2, Math.max(y1, y2) + 18, x2, y2); p.endShape();
      }
    }
    // heat shimmer above the line: as many waves as the loss share asks (none below 0,5 %)
    const nh = s.mahdoton ? 6 : Math.min(6, Math.floor(s.osuus / 2 + (s.osuus >= 0.5 ? 1 : 0)));
    p.noFill(); p.strokeCap(p.ROUND);
    for (let i = 0; i < nh; i++) {                                 // each wave fades and thins as it rises
      const x = 215 + i * 34, y0 = top - 4, wx = (t) => x + 5 * Math.sin(t * 2 * Math.PI);
      for (const [r, g, b, al, extra] of [[255, 255, 255, 150, 2.4], [...HEATC, 215, 0]])
        for (let t = 0; t < 0.999; t += 0.1) { p.stroke(r, g, b, al * (1 - 0.55 * t)); p.strokeWeight(3.2 - 1.4 * t + extra); p.line(wx(t), y0 - 34 * t, wx(t + 0.1), y0 - 34 * (t + 0.1)); }
    }
    p.strokeCap(p.SQUARE);
    // the town: houses with windows lit by the delivered share
    const lit = s.mahdoton ? 0 : s.perille / s.P;
    p.stroke(...INKC); p.strokeWeight(2); p.line(496, yg - 40, 512, yg - 40);
    for (const [x, w2, h] of [[512, 36, 56], [550, 40, 80]]) {
      box(x, yg - h, w2, h, SANDL, 0);
      const wc = SKY.map((v, i) => v + (HEATL[i] - v) * lit);
      for (const wx of [x + 7, x + w2 - 17]) {                     // the windows: a warm glow round each, as strong as the delivered share
        if (lit > 0.02) { c.save(); const wg = c.createRadialGradient(wx + 5, yg - h + 15, 3, wx + 5, yg - h + 15, 15);
          wg.addColorStop(0, `rgba(255,200,110,${0.55 * lit})`); wg.addColorStop(1, 'rgba(255,200,110,0)'); c.fillStyle = wg; c.beginPath(); c.arc(wx + 5, yg - h + 15, 15, 0, 2 * Math.PI); c.fill(); c.restore(); }
        p.stroke(...INKC); p.fill(...wc); p.strokeWeight(1.5); p.rect(wx, yg - h + 10, 10, 10);
        p.noStroke(); p.fill(255, 255, 255, 110); p.triangle(wx + 1, yg - h + 11, wx + 6, yg - h + 11, wx + 1, yg - h + 16);
      }
      p.stroke(...INKC); p.strokeWeight(2);
    }
    // labels: generator voltage, transmission voltage and current, town side voltage
    lab(`$U = ${tx(s.U, 0)}\\,\\text{kV}$`, 300, top - 46 - fh * 0.4, 'c', fh, INKC);
    // under the ground line: the generator side and town side voltages and the line current
    lab(`$${UG}\\,\\text{kV}$`, 120, yl, 'c', fh, INKC);
    lab(`$I = ${tx(s.I, 0)}\\,\\text{A}$`, 300, yl, 'c', fh, s.mahdoton ? HOT : INKC);
    // the town transformer's ratio is fixed, so the line's voltage drop R I shows on the town side too
    const Ut = s.mahdoton ? 0 : UG * (1 - s.R * s.I / (s.U * 1e3));
    lab(`$${tx(Ut, Ut < UG - 0.05 ? 1 : 0)}\\,\\text{kV}$`, 480, yl, 'c', fh, INKC);
  }

  function trafo(x, y) {
    box(x - 16, y - 16, 32, 56, ALU, 3);
    p.stroke(31, 41, 51, 60); p.strokeWeight(1); for (let i = 0; i < 4; i++) p.line(x - 11 + i * 7.4, y + 16, x - 11 + i * 7.4, y + 36);   // cooling fins
    p.stroke(...INKC); p.strokeWeight(2); p.fill(255); p.circle(x - 5, y, 18); p.noFill(); p.circle(x + 5, y, 18);
  }
  // a wall: its colour lit on the left and darker to the right, an ink edge
  function box(x, y, w, h, col, r) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, 0, x + w, 0);
    g.addColorStop(0, `rgb(${col.map((q) => Math.min(255, q + 12)).join(',')})`); g.addColorStop(0.55, `rgb(${col.join(',')})`); g.addColorStop(1, `rgb(${col.map((q) => Math.round(q * 0.84)).join(',')})`);
    c.fillStyle = g; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 2; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  // a soft shadow on the ground under a building
  function shadow(x, yg, w) {
    const c = p.drawingContext; c.save(); c.translate(x, yg + 2); c.scale(1, 0.1); const sh = c.createRadialGradient(0, 0, 2, 0, 0, w);
    sh.addColorStop(0, 'rgba(31,41,51,0.4)'); sh.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sh; c.beginPath(); c.arc(0, 0, w, 0, 2 * Math.PI); c.fill(); c.restore();
  }
  function pylon(x, yg, top) {
    shadow(x, yg, 22);
    p.stroke(255, 255, 255, 120); p.strokeWeight(4.4); p.noFill();
    p.line(x - 16, yg, x - 3, top - 10); p.line(x + 16, yg, x + 3, top - 10);
    p.stroke(...IRONC); p.strokeWeight(2.5);
    p.line(x - 16, yg, x - 3, top - 10); p.line(x + 16, yg, x + 3, top - 10);
    p.strokeWeight(1.2);
    for (let k = 0; k < 4; k++) {
      const y1 = yg - (yg - top) * k / 4, y2 = yg - (yg - top) * (k + 1) / 4;
      const h1 = 16 - 13 * k / 4, h2 = 16 - 13 * (k + 1) / 4;
      p.line(x - h1, y1, x + h2, y2); p.line(x + h1, y1, x - h2, y2);
    }
    p.strokeWeight(2.5); p.line(x - 24, top - 6, x + 24, top - 6);
    p.stroke(...INKC); p.strokeWeight(1.5); p.line(x, top - 6, x, top);
  }

  // --- the bars: delivered power (green) and loss (orange) to one scale, 500 MW = the full width ---
  function bars(s, fh, y0, y1) {
    const xb = 16 + fh * 5.2, wmax = 600 - xb - 16 - fh * 6.2, bh = Math.max(16, fh * 1.1);
    const sc = wmax / 500, gap = (y1 - y0 - 2 * bh) / 3;
    const ya = y0 + gap, yb = ya + bh + gap;
    p.noStroke(); p.fill(...MUTEDC); p.rect(xb, ya - 4, 1.5, yb - ya + bh + 8);
    lab(__('palkki_perille'), 16, ya + bh * 0.5 + fh * 0.35, 'l', fh, GREEN);
    lab('$P_\\text{h}$', 16, yb + bh * 0.5 + fh * 0.35, 'l', fh, HEATC);
    p.stroke(...INKC); p.strokeWeight(1.5);
    const wa = s.perille * sc, wb = Math.min(s.Ph, 500) * sc;
    for (const [col, yy, ww] of [[GREEN, ya, Math.max(wa, 1)], [HEATC, yb, Math.max(wb, 1)]]) {   // each bar lighter on top, a line of light along it
      const c = p.drawingContext; c.save(); const g = c.createLinearGradient(0, yy, 0, yy + bh);
      g.addColorStop(0, `rgb(${col.map((q) => Math.min(255, q + 46)).join(',')})`); g.addColorStop(0.45, `rgb(${col.join(',')})`); g.addColorStop(1, `rgb(${col.map((q) => Math.round(q * 0.82)).join(',')})`);
      c.fillStyle = g; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 1.5; c.beginPath(); c.roundRect(xb, yy, ww, bh, 2); c.fill(); c.stroke();
      if (ww > 10) { c.strokeStyle = 'rgba(255,255,255,0.5)'; c.lineWidth = 1.4; c.lineCap = 'round'; c.beginPath(); c.moveTo(xb + 4, yy + 3.6); c.lineTo(xb + ww - 4, yy + 3.6); c.stroke(); }
      c.restore();
    }
    // the sent power P as a dashed outline behind the delivered bar
    p.noFill(); p.stroke(...MUTEDC); p.strokeWeight(1.5); p.drawingContext.setLineDash([5, 4]); p.rect(xb, ya - 3, s.P * sc, bh + 6, 2); p.drawingContext.setLineDash([]);
    lab(s.mahdoton ? '$0\\,\\text{MW}$' : `$${mw(s.perille)}\\,\\text{MW}$`, xb + Math.max(wa, s.P * sc) + 8, ya + bh * 0.5 + fh * 0.35, 'l', fh, INKC);
    lab(s.mahdoton ? '$P_\\text{h} \\ge P$' : `$${mw(s.Ph)}\\,\\text{MW}$`, xb + Math.min(wb, wmax) + 8, yb + bh * 0.5 + fh * 0.35, 'l', fh, s.mahdoton ? HOT : INKC);
  }

  // every canvas text: drawn and its ink box pushed to simState.labels (canvas coordinates)
  function lab(str, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(str), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col === HEATC ? [184, 71, 0] : col || INKC)); p.text(str, x0, y);   // orange as text only: #b84700, 4,5:1 on light (B 1032)
    labels.push({ s: str, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  const mw = (x) => tx(x, x < 10 ? 2 : 1);                       // MW with two decimals below 10 MW, one above
  const nr = (x) => tx(x, Math.abs(x - Math.round(x)) < 1e-9 ? 0 : 1);   // a ratio: whole numbers without decimals
});
