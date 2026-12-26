// fy3-8 Lämpölaajeneminen: a micro-model lattice and a rod of the chosen material, heated or cooled from 20 °C.
// Physics: the length L₀ is measured at the reference temperature 20 °C. At temperature T the change is
//   ΔT = T − 20 °C (in kelvins),  ΔL = α L₀ ΔT,  L = L₀ + ΔL,
// so the relative change ΔL/L₀ = αΔT is the same for every bond in the solid as for the whole rod.
// Micro model: particles vibrate about their equilibrium positions with an amplitude ∝ √T (T in kelvins, the
// thermal energy of a vibration is proportional to T). The mean spacing grows by the same factor 1 + αΔT as the rod.
// Real changes are under 0,3 %, so both the spacing change and the rod change are drawn E = 100 times larger;
// the particles themselves keep their size. The vibration phase is fixed by the particle index and time (no randomness).
// Speed control: the vibration clock advances by (real frame time)·speed ("Nopeus"), a pace for the picture only;
// ΔL, L and every value depend on T, L₀ and the material, never on time.
// Under them a qualitative bond between two particles: an asymmetric (Morse-shaped) potential energy E_p(r), the
// energy level rising in proportion to T in kelvins, the turning points and the time average of the distance,
// computed numerically. No scale: it shows only that the mean distance grows because the curve is asymmetric.
// The chart's ΔL axis is scaled to the steepest line (aluminium) at the current L₀ and printed. The readout is DOM text.
// p5.js 1.9 instance mode, 600×400 canvas inside #sim-root. Exposes window.simState every frame.
new p5((p) => {
  const T_REF = 20, E = 100, T_MIN = -40, T_MAX = 120;          // reference temperature (°C), exaggeration, slider range
  const MATERIALS = [                                            // name, α (1/K), line colour
    ['teräs', 12e-6, [60, 90, 150]], ['alumiini', 23e-6, [150, 100, 200]], ['kupari', 17e-6, [200, 110, 40]],
    ['tavallinen lasi', 9e-6, [30, 150, 140]], ['borosilikaattilasi', 3.3e-6, [110, 160, 50]]];
  const A_MAX = 23e-6;                                           // largest α, sets the chart scale
  const CH = { x0: 335, x1: 575, y0: 330, y1: 160 };             // chart area (axes at x0 and y0)
  const ROD = { x: 280, y: 90, h: 22, w: 220 };                  // rod at 20 °C: 220 px
  const LAT = { cx: 125, cy: 210, n: 5, d0: 36, r: 7, a0: 6.5 }; // lattice: spacing at 20 °C, particle radius, amplitude at 20 °C (px)
  const WELL = { x0: 60, x1: 560, y0: 590, y1: 440, rMin: -0.9, rMax: 2.6 };   // the bond's graph (r − r₀ in model units)
  let sL, lL, sT, lT, sel, sSp, btn, readout, tAnim = 0, running = true;

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent);
    const span = p.createSpan('').parent(label);
    const s = p.createSlider(min, max, val, step).parent(label);
    return [s, span];
  };
  // chart range for ΔL in mm: steps of 1, 2, 2,5 or 5 · 10ⁿ, at most 6 steps from the coldest to the hottest aluminium value
  const chartRange = (L0) => {
    const hi = A_MAX * L0 * (T_MAX - T_REF) * 1000, lo = A_MAX * L0 * (T_REF - T_MIN) * 1000;
    for (let e = -2; e <= 3; e++) for (const m of [1, 2, 2.5, 5]) {
      const st = m * 10 ** e, nUp = Math.ceil(hi / st - 1e-9), nDown = Math.ceil(lo / st - 1e-9);
      if (nUp + nDown <= 6) return [-nDown * st, nUp * st, st, nDown, nUp];
    }
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const ls = p.createElement('label').parent(controls);
    p.createSpan(__('aine')).parent(ls);
    sel = p.createSelect().parent(ls);
    for (const [name, a] of MATERIALS) sel.option(name, name);
    sel.selected('teräs');
    [sL, lL] = slider(controls, 1, 100, 10, 1);                 // alkupituus L₀ (m)
    [sT, lT] = slider(controls, T_MIN, T_MAX, T_REF, 1);         // lämpötila T (°C)
    btn = p.createButton(__('pysayta_varahtely')).parent(controls);
    btn.elt.addEventListener('click', () => { running = !running; btn.html(running ? __('pysayta_varahtely') : __('jatka_varahtelya')); });
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                           // pace of the vibration only
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { material: { input: sel.elt, unit: '' }, L0: { input: sL.elt, unit: 'm' }, T: { input: sT.elt, unit: '°C' } },
      reset: () => { sel.selected('teräs'); sL.value(10); sT.value(T_REF); tAnim = 0; running = true; btn.html(__('pysayta_varahtely')); },
      get: () => Object.assign({}, window.simState, { dLmm: window.simState.dL * 1000, relPct: window.simState.rel * 100 }),   // the table's units are the readout's (mm, %)
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  // the bond: E_p = D((1 − e^(−x))² − 1) with D = 1, x = r − r₀; the energy above the bottom is 0,3 · T/293 K
  const bond = (TK) => {
    const eps = 0.3 * TK / (T_REF + 273.15), q = Math.sqrt(eps);
    const a = -Math.log(1 + q), b = -Math.log(1 - q), n = 200, c = (a + b) / 2, h = (b - a) / 2;
    let t = 0, m = 0; const cum = [0], xs = [];
    for (let i = 0; i < n; i++) {                                // midpoint rule in x = c − h cos θ: no singularity at the ends
      const th = Math.PI * (i + 0.5) / n, x = c - h * Math.cos(th), u = (1 - Math.exp(-x)) ** 2;
      const dt = h * Math.sin(th) / Math.sqrt(Math.max(1e-12, eps - u));
      t += dt; m += x * dt; cum.push(t); xs.push(x);
    }
    return { eps, a, b, mean: m / t, cum, xs };
  };
  // where the particle is at phase 0…1 of a whole vibration (out and back), by the time spent at each distance
  const posAt = (B, phase) => {
    const f = phase % 1, half = f < 0.5 ? f * 2 : 2 - f * 2, target = half * B.cum[B.cum.length - 1];
    let lo = 0; while (lo < B.xs.length - 1 && B.cum[lo + 1] < target) lo++;
    return B.xs[lo];
  };
  function well(T, col, ts) {
    const B = bond(T + 273.15);
    const X = (x) => WELL.x0 + (WELL.x1 - WELL.x0) * (x - WELL.rMin) / (WELL.rMax - WELL.rMin);
    const U = (x) => (1 - Math.exp(-x)) ** 2 - 1;
    const Y = (u) => WELL.y0 - (WELL.y0 - WELL.y1) * (u + 1) / 1.1;
    p.stroke(60); p.strokeWeight(2); p.line(WELL.x0, WELL.y0, WELL.x1, WELL.y0); p.line(WELL.x0, WELL.y0, WELL.x0, WELL.y1 - 10);
    p.noFill(); p.stroke(31, 41, 51); p.strokeWeight(2.5); p.beginShape();
    for (let x = WELL.rMin; x <= WELL.rMax; x += 0.02) if (U(x) < 0.12) p.vertex(X(x), Y(U(x)));
    p.endShape();
    p.stroke(col); p.strokeWeight(2.5); p.line(X(B.a), Y(-1 + B.eps), X(B.b), Y(-1 + B.eps));       // the energy level, between the turning points
    p.strokeWeight(1.5); p.drawingContext.setLineDash([5, 4]);
    p.stroke(200, 50, 40); p.line(X(B.mean), WELL.y0, X(B.mean), Y(-1 + B.eps) - 60);               // the mean distance
    p.drawingContext.setLineDash([]);
    const c = [p.red(col), p.green(col), p.blue(col)], yb = Y(-1 + B.eps);
    ball(X(posAt(B, 0.7 * tAnim)), yb, LAT.r, c);                                                    // the particle moving in the well
    p.noStroke(); p.fill(200, 50, 40); p.textSize(ts(12)); p.textAlign(p.LEFT);
    p.text(__('keskietaisyys'), X(B.mean) + 6, yb - 54);
    p.fill(60); p.text(__('akseli_ep'), WELL.x0 + 8, WELL.y1 - 4);
    p.textAlign(p.CENTER); p.text(__('akseli_r'), (WELL.x0 + WELL.x1) / 2, WELL.y0 + ts(20));
    return B;
  }

  p.draw = () => {
    const material = sel.value(), alpha = MATERIALS.find((m) => m[0] === material)[1];
    const L0 = Number(sL.value()), T = Number(sT.value());
    const dT = T - T_REF;                                        // temperature change from 20 °C, K
    const dL = alpha * L0 * dT;                                  // ΔL = αL₀ΔT, m
    const L = L0 + dL;                                           // new length, m
    const rel = alpha * dT;                                      // relative change ΔL/L₀
    const spacing = 1 + E * rel;                                 // drawn spacing and rod length relative to 20 °C
    const amp = LAT.a0 * Math.sqrt((T + 273.15) / (T_REF + 273.15));   // vibration amplitude ∝ √T (px)
    const [yMin, yMax, yStep, nDown, nUp] = chartRange(L0);
    const dec = (String(+yStep.toFixed(4)).split('.')[1] || '').length;   // decimals of the ΔL scale
    if (running) tAnim += Math.min(p.deltaTime, 100) / 1000 * Number(sSp.value());
    const decL = dL === 0 ? 4 : Math.min(8, Math.max(4, Math.ceil(-Math.log10(Math.abs(dL))) + 1));   // show the change in L

    lL.html(__(`alkupituus`, {l0: L0})); lT.html(__(`lampotila`, {t: tx(T, 0)}));
    readout.html(__(`aine_alkupituus_ssa`, {material: __v(material), alpha: fa(alpha), l0: L0, circ: '$20\\,{}^\\circ\\text{C}$'}) +
                 __(`lampotilan_muutos`, {t: tx(T, 0), dt: tx(dT, 0)}) +
                 __(`pituuden_muutos`, {dl: sgn(dL * 1000)}) +
                 __(`uusi_pituus`, {l: tx(L, decL)}) +
                 __(`suhteellinen_muutos`, {rel: sgn(rel * 100)}) +
                 __(`kuvaajan_akseli_kun`, {ymin: tx(yMin, dec), ymax: tx(yMax, dec), l0: L0}));
    window.simState = { material, alpha, L0, T, dT, dL, L, rel, E, spacing, amp, chartMin: yMin, chartMax: yMax, running, t: tAnim };

    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));   // keep canvas text legible when scaled
    const ts = (n) => Math.round(n * k);
    const H = k > 1.2 ? 640 : 620;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }
    WELL.y1 = k > 1.2 ? 464 : 440;                               // on a phone the bond graph starts lower: clear of the spacing text above it
    backdrop();
    const col = tempColor(T);
    p.noStroke(); p.fill(40); p.textAlign(p.CENTER); p.textSize(ts(13));
    p.text(__(`pituuden_muutokset_liioiteltu`, {e: E}), 300, 4 + ts(13));

    // micro model: 5 × 5 particles, mean spacing d₀(1 + EαΔT), each vibrating with amplitude ∝ √T
    const d = LAT.d0 * spacing, half = (LAT.n - 1) / 2, ref = 2 * half * LAT.d0;
    p.textSize(ts(14)); p.text(__('mikromalli'), LAT.cx, 46 + ts(14));
    p.noFill(); p.stroke(150); p.strokeWeight(1.5); p.drawingContext.setLineDash([5, 4]);
    p.rect(LAT.cx - ref / 2, LAT.cy - ref / 2, ref, ref); p.drawingContext.setLineDash([]);
    const rgbT = [p.red(col), p.green(col), p.blue(col)];
    for (let r = 0; r < LAT.n; r++) for (let c = 0; c < LAT.n; c++) {
      const i = r * LAT.n + c;                                   // phases from the index: golden-angle spread, no randomness
      const x = LAT.cx + (c - half) * d + amp * Math.sin(2 * Math.PI * 1.3 * tAnim + i * 2.39996);
      const y = LAT.cy + (r - half) * d + amp * Math.sin(2 * Math.PI * 1.1 * tAnim + i * 1.7 + 0.5);
      ball(x, y, LAT.r, rgbT);
    }
    p.noStroke(); p.fill(60); p.textSize(ts(12));
    p.text(__('katkoviiva'), LAT.cx, 308 + ts(12));
    p.text('$20\\,{}^\\circ\\text{C}$', LAT.cx, 308 + ts(12) + ts(15));
    p.text(__(`valit`, {rel: sgn(rel * 100)}), LAT.cx, 308 + ts(12) + 2 * ts(15));

    // rod with its left end fixed; dashed outline = length at 20 °C, solid = length now (change ×E)
    const wNow = ROD.w * spacing, xRef = ROD.x + ROD.w, xNow = ROD.x + wNow;
    p.fill(40); p.textAlign(p.LEFT); p.textSize(ts(14)); p.text(__(`sauva`, {l0: L0}), ROD.x - 10, 46 + ts(14));
    shade(ROD.x, ROD.y + ROD.h + 1, wNow, 8, 'rgba(31,41,51,0.2)', 'rgba(31,41,51,0)', false);   // the rod's soft shadow
    shade(ROD.x - 10, ROD.y - 10, 10, ROD.h + 20, 'rgb(142,146,152)', 'rgb(92,96,102)', true);    // the fixed support
    p.stroke(70); p.strokeWeight(1); p.line(ROD.x, ROD.y - 10, ROD.x, ROD.y + ROD.h + 10);
    p.noStroke(); p.fill(col); p.rect(ROD.x, ROD.y, wNow, ROD.h);
    shade(ROD.x, ROD.y, wNow, ROD.h * 0.45, 'rgba(255,255,255,0.42)', 'rgba(255,255,255,0)', false);   // light from above
    shade(ROD.x, ROD.y + ROD.h * 0.5, wNow, ROD.h * 0.5, 'rgba(0,0,0,0)', 'rgba(0,0,0,0.24)', false);
    p.noFill(); p.stroke(60); p.strokeWeight(1.5); p.rect(ROD.x, ROD.y, wNow, ROD.h);
    p.noFill(); p.stroke(60); p.drawingContext.setLineDash([5, 4]); p.rect(ROD.x, ROD.y, ROD.w, ROD.h); p.drawingContext.setLineDash([]);
    if (Math.abs(xNow - xRef) > 1) {                             // ΔL marker between the two ends
      const yA = ROD.y + ROD.h + 12, s = Math.sign(xNow - xRef);
      p.stroke(200, 50, 40); p.strokeWeight(2); p.line(xRef, yA, xNow, yA); p.line(xRef, yA - 5, xRef, yA + 5);
      p.fill(200, 50, 40); p.triangle(xNow, yA, xNow - 7 * s, yA - 4, xNow - 7 * s, yA + 4);
      p.noStroke(); p.textAlign(p.CENTER); p.textSize(ts(13));
      p.text('$\\Delta l$', Math.min((xRef + xNow) / 2, 590 - p.textWidth('$\\Delta l$') / 2), yA + 4 + ts(13));
    }

    // (T, ΔL) chart: thin lines for every material, thick for the chosen one, the current point
    const X = (TT) => CH.x0 + (CH.x1 - CH.x0) * (TT - T_MIN) / (T_MAX - T_MIN);
    const Y = (v) => CH.y0 - (CH.y0 - CH.y1) * (v - yMin) / (yMax - yMin);
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(CH.x0, CH.y1 - 4, CH.x1 - CH.x0, CH.y0 - CH.y1 + 4, 3); }
    p.noStroke(); p.fill(255); p.rect(CH.x0, CH.y1 - 5, CH.x1 - CH.x0, CH.y0 - CH.y1 + 5, 3);
    p.stroke(228); p.strokeWeight(1);
    for (let TT = T_MIN; TT <= T_MAX; TT += 20) p.line(X(TT), CH.y0, X(TT), CH.y1);
    for (let j = -nDown; j <= nUp; j++) p.line(CH.x0, Y(j * yStep), CH.x1, Y(j * yStep));
    p.stroke(60); p.strokeWeight(2); p.line(CH.x0, CH.y0, CH.x1, CH.y0); p.line(CH.x0, CH.y0, CH.x0, CH.y1 - 5);
    p.stroke(120); p.strokeWeight(1.5); p.line(CH.x0, Y(0), CH.x1, Y(0));
    p.noStroke(); p.fill(60); p.textSize(ts(11)); p.textAlign(p.RIGHT);
    for (let j = -nDown; j <= nUp; j++) p.text(`$${tx(j * yStep, dec)}$`, CH.x0 - 6, Y(j * yStep) + ts(4));
    p.textAlign(p.CENTER);
    for (let TT = T_MIN; TT <= T_MAX; TT += 40) p.text(`$${tx(TT, 0)}$`, X(TT), CH.y0 + ts(16));
    p.textAlign(p.RIGHT); p.textSize(ts(12)); p.text('$T\\ (^\\circ\\text{C})$', CH.x1 + 10, CH.y0 + ts(32));
    p.textAlign(p.LEFT); p.text('$\\Delta l\\ (\\text{mm})$', CH.x0 + 8, CH.y1 + ts(8));
    for (const [name, a, c] of MATERIALS) {
      if (name === material) continue;
      p.stroke(...c, 150); p.strokeWeight(1.5); p.line(X(T_MIN), Y(a * L0 * (T_MIN - T_REF) * 1000), X(T_MAX), Y(a * L0 * (T_MAX - T_REF) * 1000));
    }
    const cs = MATERIALS.find((m) => m[0] === material)[2];
    const c = p.drawingContext; c.save(); c.beginPath(); c.rect(CH.x0, CH.y1 - 5, CH.x1 - CH.x0, CH.y0 - CH.y1 + 5); c.clip();   // soft glow under the chosen line
    p.stroke(...cs, 46); p.strokeWeight(11); p.line(X(T_MIN), Y(alpha * L0 * (T_MIN - T_REF) * 1000), X(T_MAX), Y(alpha * L0 * (T_MAX - T_REF) * 1000)); c.restore();
    p.stroke(...cs); p.strokeWeight(4); p.line(X(T_MIN), Y(alpha * L0 * (T_MIN - T_REF) * 1000), X(T_MAX), Y(alpha * L0 * (T_MAX - T_REF) * 1000));
    p.noStroke(); p.fill(200, 50, 40, 46); p.circle(X(T), Y(dL * 1000), 24);                    // halo of the present point
    p.stroke(255); p.strokeWeight(2); p.fill(200, 50, 40); p.circle(X(T), Y(dL * 1000), 12);
    p.noStroke(); p.fill(255, 255, 255, 150); p.circle(X(T) - 1.6, Y(dL * 1000) - 1.8, 3.4);
    const B = well(T, col, ts);
    Object.assign(window.simState, { bondEps: B.eps, bondMean: B.mean, bondLow: B.a, bondHigh: B.b });
  };

  // --- drawing only (work queue 91): raw canvas gradients inside save/restore, so p5's own state is untouched ---
  // pale backdrop: light from the top left, a shade darker towards the bottom
  function backdrop() {
    const c = p.drawingContext; c.save();
    const g = c.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, 'rgb(253,253,254)'); g.addColorStop(1, 'rgb(240,243,247)');
    c.fillStyle = g; c.fillRect(0, 0, 600, p.__H || 400);
    const l = c.createRadialGradient(90, 40, 10, 90, 40, 380); l.addColorStop(0, 'rgba(255,255,255,0.9)'); l.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = l; c.fillRect(0, 0, 600, p.__H || 400); c.restore();
  }
  // a particle as a small lit sphere in the temperature colour, with a soft shadow and the old white rim
  function ball(x, y, r, col) {
    const c = p.drawingContext, k = (f, add) => `rgb(${col.map((q) => Math.max(0, Math.min(255, Math.round(q * f + add)))).join(',')})`;
    c.save();
    const sh = c.createRadialGradient(x + 1.5, y + 3, r * 0.3, x + 1.5, y + 3, r + 4); sh.addColorStop(0, 'rgba(31,41,51,0.28)'); sh.addColorStop(1, 'rgba(31,41,51,0)');
    c.fillStyle = sh; c.beginPath(); c.arc(x + 1.5, y + 3, r + 4, 0, 2 * Math.PI); c.fill();
    const g = c.createRadialGradient(x - r * 0.38, y - r * 0.42, r * 0.1, x, y, r);
    g.addColorStop(0, k(1, 105)); g.addColorStop(0.45, k(1, 0)); g.addColorStop(1, k(0.68, 0));
    c.fillStyle = g; c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 1.5; c.beginPath(); c.arc(x, y, r, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.restore();
  }
  // a rectangle filled with a two-stop gradient (top to bottom, or left to right)
  function shade(x, y, w, h, a, b, horiz) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    g.addColorStop(0, a); g.addColorStop(1, b); c.fillStyle = g; c.fillRect(x, y, w, h); c.restore();
  }

  // −40 °C blue, 120 °C red
  function tempColor(T) { return p.lerpColor(p.color(40, 100, 210), p.color(215, 50, 40), (T - T_MIN) / (T_MAX - T_MIN)); }
  const fi = (x, d) => x.toFixed(d).replace('.', ',').replace('-', '−');                   // Finnish decimal comma and minus sign
  const tx = (x, d) => x.toFixed(d).replace('.', '{,}');
  const fa = (a) => String(+(a * 1e6).toFixed(1)).replace('.', '{,}');                       // α in units of 10⁻⁶ 1/K
  // three significant figures with an explicit sign
  const sgn = (x) => {
    if (x === 0) return '0';
    const s = tx(Math.abs(x), Math.max(0, 2 - Math.floor(Math.log10(Math.abs(x)))));
    return (x > 0 ? '+' : '-') + s;
  };
});
