// fy3-6 Aineen lämpeneminen ja jäähtyminen: a hot or cold body is dropped into water in an insulated calorimeter.
// Physics: the heat the body gives off equals the heat the water takes in (energy is conserved, no losses):
//   c_B m_B (T_B0 − T) = c_W m_W (T − T_W0)  ⇒  T = (c_W m_W T_W0 + c_B m_B T_B0) / (c_W m_W + c_B m_B),
// with c_W = 4190 J/(kg·K). C = cm is the heat capacity of the whole body (J/K); Q = c_B m_B (T_B0 − T) is the heat
// the body gives off (negative when it takes heat in). The approach to T in the animation is ILLUSTRATION ONLY:
// both temperatures relax exponentially, T(t) = T + (T0 − T)·e^(−t/τ) with τ = 1,5 s, so they meet at T after a few
// seconds; the real rate depends on stirring, shape and contact. No phase changes: the body stays 0–100 °C.
// The (t, T) chart's T axis is scaled to the two starting temperatures (rounded to tens) and printed on the axis.
// p5.js 1.9 instance mode, 600×400 canvas inside #sim-root. The readout is DOM text: quantities and values only; the
// model's assumptions and the formulas behind the values are in the lesson's "Mallin oletukset" and "Laskennan selitys"
// boxes (inquiry.json). Exposes window.simState every frame.
// Speed control: the animation clock advances by (real frame time)·speed, so "Nopeus" changes only the pace;
// T, Q and the temperatures at a given point of the animation clock are the same at every speed.
new p5((p) => {
  const CW = 4190, TAU = 1.5, T_END = 10;                     // water c (J/(kg·K)), time constant (s), animation length (s)
  const MATERIALS = [[__('vesi'), 4190], [__('alumiini'), 900], [__('hiekka'), 800], [__('rauta'), 450], [__('kupari'), 385]];
  const VES = { x: 30, w: 210, top: 140, bottom: 370, wall: 14 };   // insulated vessel (outer box)
  const CH = { x0: 320, x1: 510, y0: 345, y1: 70 };           // chart area; right margin holds the T label
  let sMW, lMW, sTW, lTW, sel, lSel, sMB, lMB, sTB, lTB, sSp, readout;
  let tAnim = 0, running = false, key = '';                   // animation clock (s), state, inputs at last reset
  const inputKey = () => [sMW, sTW, sel, sMB, sTB].map((e) => e.value()).join();

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent);
    const span = p.createSpan('').parent(label).style('white-space', 'nowrap');   // value never wraps alone onto a second line
    const s = p.createSlider(min, max, val, step).parent(label);
    return [s, span];
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    // controls right under the canvas with Upota first, so canvas + button fit on one phone screen; the long readout follows
    const controls = p.createDiv('').parent('sim-root').class('controls');
    p.createButton(__('upota')).parent(controls).elt.addEventListener('click', () => { tAnim = 0; running = true; key = inputKey(); });
    [sMW, lMW] = slider(controls, 0.10, 1.00, 0.30, 0.01);    // veden massa (kg)
    [sTW, lTW] = slider(controls, 5, 60, 20, 0.5);            // veden alkulämpötila (°C)
    const ls = p.createElement('label').parent(controls);
    lSel = p.createSpan('').parent(ls).style('white-space', 'nowrap');
    sel = p.createSelect().parent(ls);
    for (const [name, c] of MATERIALS) sel.option(name, String(c));
    sel.selected('385');
    [sMB, lMB] = slider(controls, 0.05, 1.00, 0.20, 0.01);    // kappaleen massa (kg)
    [sTB, lTB] = slider(controls, 0, 100, 100, 0.5);          // kappaleen alkulämpötila (°C)
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                         // pace only: not part of inputKey, so it never resets the run
    readout = p.createDiv('').parent('sim-root').class('readout');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { mW: { input: sMW.elt, unit: 'kg' }, TW0: { input: sTW.elt, unit: '°C' }, cB: { input: sel.elt, unit: 'J/(kg·K)' },
                mB: { input: sMB.elt, unit: 'kg' }, TB0: { input: sTB.elt, unit: '°C' } },
      reset: () => { sMW.value(0.30); sTW.value(20); sel.selected('385'); sMB.value(0.20); sTB.value(100); tAnim = 0; running = false; key = inputKey(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const mW = Number(sMW.value()), TW0 = Number(sTW.value()), cB = Number(sel.value()), mB = Number(sMB.value()), TB0 = Number(sTB.value());
    const name = MATERIALS.find(([, c]) => c === cB)[0];
    const CWt = CW * mW, CB = cB * mB;                         // heat capacities C = cm (J/K)
    const Teq = (CWt * TW0 + CB * TB0) / (CWt + CB);           // equilibrium: heat given off = heat taken in
    const Q = CB * (TB0 - Teq);                                // heat given off by the body (J); equals CW·mW·(Teq − TW0)
    const QW = CWt * (Teq - TW0);                              // heat taken in by the water (J)
    if (inputKey() !== key) { key = inputKey(); tAnim = 0; running = false; }  // any change of the inputs takes the body out again
    if (running) { tAnim += Math.min(p.deltaTime, 100) / 1000 * Number(sSp.value());   // clamped: a resume after an off-screen pause cannot skip the motion
                  if (tAnim >= T_END) { tAnim = T_END; running = false; } }
    const immersed = running || tAnim > 0;
    const decay = tAnim >= T_END ? 0 : Math.exp(-tAnim / TAU); // illustrative exponential approach to Teq
    const TW = Teq + (TW0 - Teq) * decay, TB = Teq + (TB0 - Teq) * decay;
    let lo = Math.floor(Math.min(TW0, TB0) / 10) * 10, hi = Math.ceil(Math.max(TW0, TB0) / 10) * 10;
    if (hi - lo < 10) hi = lo + 10;
    const step = hi - lo > 60 ? 20 : 10;

    lMW.html(__(`veden_massa`, {mw: tx(mW, 2)})); lTW.html(__(`veden_alkulampotila`, {tw0: tx(TW0, 1)}));
    lSel.html(__(`kappaleen_aine`, {cb: cB}));
    lMB.html(__(`kappaleen_massa`, {mb: tx(mB, 2)})); lTB.html(__(`kappaleen_alkulampotila`, {tb0: tx(TB0, 1)}));
    const K = (x) => `$${tx(x, 1)}\\,\\text{K}$`, C = (x) => `$${tx(x, 1)}\\,{}^\\circ\\text{C}$`;
    let flow;
    if (Math.abs(TB0 - TW0) < 1e-9) flow = __('lampotilat_ovat_samat');
    else if (TB0 > TW0) flow = __(`kappale_luovuttaa_vesi`, {q: fq(Q), qw: fq(QW)}) +
                               __(`vesi_lampenee_ja`, {teq: K(Teq - TW0), tb0: K(TB0 - Teq)});
    else flow = __(`vesi_luovuttaa_kappale`, {qw: fq(-QW), q: fq(-Q)}) +
                __(`kappale_lampenee_ja`, {teq: K(Teq - TB0), tw0: K(TW0 - Teq)});
    readout.html(__(`tasapainolampotila`, {teq: tx(Teq, 1)}) +
                 __(`lampokapasiteetit_vesi_kappale`, {cwt: fc(CWt), name: name, cb: fc(CB)}) +
                 `<br>${flow}` +
                 __(`lampomittarit_nyt_vesi`, {tw: C(TW), tb: C(TB)}) +
                 __(`kuvaajan_asteikko_ja`, {lo: lo, hi: hi, t_end: T_END}));
    window.simState = { mW, TW0, cB, mB, TB0, Teq, CW: CWt, CB, Q, QW, running, TW, TB, t: tAnim, Tlo: lo, Thi: hi };

    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));   // keep canvas text legible when scaled
    const ts = (n) => Math.round(n * k);
    const c = p.drawingContext;
    // backdrop: a pale wall and the bench the vessel stands on (drawing only; every position is as before)
    grect(0, 0, 600, VES.bottom, [[246, 248, 251], [238, 242, 247]], false, 0);
    grect(0, VES.bottom, 600, 400 - VES.bottom, [[218, 209, 194], [192, 181, 163]], false, 0);
    p.stroke(255, 255, 255, 130); p.strokeWeight(1); p.line(0, VES.bottom + 0.5, 600, VES.bottom + 0.5);
    p.noStroke(); p.fill(0, 0, 0, 26); p.ellipse(VES.x + VES.w / 2, VES.bottom + 3, VES.w + 22, 9);   // the vessel's shadow on the bench

    // insulated vessel: grey walls, water coloured by its current temperature, level grows with the mass
    const inX = VES.x + VES.wall, inW = VES.w - 2 * VES.wall, inB = VES.bottom - VES.wall;
    const wH = 50 + 160 * (mW - 0.1) / 0.9, wTop = inB - wH;
    p.noStroke(); p.fill(255, 255, 255, 150); p.rect(inX, VES.top, inW, inB - VES.top);          // the inside of the vessel, above the water
    const wc = tempRGB(TW), mix = (q, to, f) => Math.round(q + (to - q) * f);
    c.save(); const wg = c.createLinearGradient(0, wTop, 0, inB);                                // water: the same colour, a little lighter at the surface, deeper at the bottom
    wg.addColorStop(0, `rgba(${wc.map((q) => mix(q, 255, 0.2)).join(',')},${170 / 255})`); wg.addColorStop(0.3, `rgba(${wc.join(',')},${170 / 255})`); wg.addColorStop(1, `rgba(${wc.map((q) => mix(q, 0, 0.12)).join(',')},${170 / 255})`);
    c.fillStyle = wg; c.fillRect(inX, wTop, inW, wH); c.restore();
    p.noStroke(); p.fill(255, 255, 255, 46); p.rect(inX + 7, wTop + 8, 5, Math.max(0, wH - 18), 3);   // a soft reflection in the water
    c.save(); const vg = c.createLinearGradient(VES.x, 0, VES.x + VES.w, 0);                     // the insulating walls: one U-shaped body, lit from the left
    for (const [o, g] of [[0, 228], [0.05, 214], [0.5, 200], [0.95, 190], [1, 172]]) vg.addColorStop(o, `rgb(${g},${g + 1},${g + 4})`);
    c.fillStyle = vg; c.strokeStyle = 'rgba(0,0,0,0.3)'; c.lineWidth = 1; c.beginPath();
    c.moveTo(VES.x + 3, VES.top); c.lineTo(inX, VES.top); c.lineTo(inX, inB); c.lineTo(inX + inW, inB); c.lineTo(inX + inW, VES.top); c.lineTo(VES.x + VES.w - 3, VES.top);
    c.quadraticCurveTo(VES.x + VES.w, VES.top, VES.x + VES.w, VES.top + 3); c.lineTo(VES.x + VES.w, VES.bottom - 6); c.quadraticCurveTo(VES.x + VES.w, VES.bottom, VES.x + VES.w - 6, VES.bottom);
    c.lineTo(VES.x + 6, VES.bottom); c.quadraticCurveTo(VES.x, VES.bottom, VES.x, VES.bottom - 6); c.lineTo(VES.x, VES.top + 3); c.quadraticCurveTo(VES.x, VES.top, VES.x + 3, VES.top);
    c.closePath(); c.fill(); c.stroke(); c.restore();
    p.stroke(255, 255, 255, 150); p.strokeWeight(1.5); p.line(VES.x + 3.5, VES.top + 6, VES.x + 3.5, VES.bottom - 10);   // light on the wall's left edge
    p.stroke(30, 80, 160); p.strokeWeight(2); p.line(inX, wTop, inX + inW, wTop);
    p.stroke(255, 255, 255, 120); p.strokeWeight(1); p.line(inX + 1, wTop + 2, inX + inW - 1, wTop + 2);
    // body: size grows with its mass; hangs on a string before "Upota", rests on the bottom after it
    const side = 16 + 28 * Math.sqrt(mB), bx = VES.x + VES.w / 2, by = immersed ? inB - side : VES.top - side - 8;
    const sy = Math.max(76, ts(18) + ts(19) + ts(7));         // the string starts below the "kappale … °C" label
    if (!immersed && sy < by - 4) { p.stroke(80); p.strokeWeight(1.5); p.line(bx, sy, bx, by); }
    if (immersed) { p.noStroke(); p.fill(0, 0, 0, 40); p.ellipse(bx, inB - 1, side + 10, 5); }   // the body's shadow on the bottom
    const bc = tempRGB(TB);
    c.save(); const bg = c.createLinearGradient(bx - side / 2, by, bx + side / 2, by + side);       // the body: its temperature colour, lit from the upper left
    bg.addColorStop(0, `rgb(${bc.map((q) => mix(q, 255, 0.38)).join(',')})`); bg.addColorStop(0.45, `rgb(${bc.join(',')})`); bg.addColorStop(1, `rgb(${bc.map((q) => mix(q, 0, 0.22)).join(',')})`);
    c.fillStyle = bg; c.strokeStyle = 'rgb(40,40,40)'; c.lineWidth = 2; c.beginPath(); c.roundRect(bx - side / 2, by, side, side, 3); c.fill(); c.stroke(); c.restore();
    p.stroke(255, 255, 255, 150); p.strokeWeight(1.5); p.line(bx - side / 2 + 4, by + 3.5, bx + side / 2 - 6, by + 3.5);
    if (immersed && Math.abs(TB - TW) > 0.5) {                 // heat-flow arrows, length ∝ temperature difference
      const out = TB > TW, L = 6 + 22 * Math.abs(TB - TW) / 100, cy = by + side / 2, r = side / 2 + 4;
      for (const dx of [-1, 1]) {
        const a = bx + dx * r, b = bx + dx * (r + L);
        arrow(out ? a : b, cy, out ? b : a, cy, [200, 40, 40]);
      }
      arrow(bx, out ? by - 4 : by - 4 - L, bx, out ? by - 4 - L : by - 4, [200, 40, 40]);
    }
    p.noStroke(); p.textSize(ts(13)); p.textAlign(p.LEFT);
    p.fill(30, 80, 160); p.text(__(`vesi_2`, {tw: tx(TW, 1)}), 20, ts(18));
    p.fill(170, 70, 20); p.text(__(`kappale`, {tb: tx(TB, 1)}), 20, ts(18) + ts(19));

    // (t, T) chart: both temperatures so far and the equilibrium line
    const X = (t) => CH.x0 + (CH.x1 - CH.x0) * t / T_END, Y = (T) => CH.y0 - (CH.y0 - CH.y1) * (T - lo) / (hi - lo);
    // the chart lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(274, 5, 324, 390, 10); }
    p.noStroke(); p.fill(255); p.rect(274, 4, 324, 390, 10);
    p.stroke(228); p.strokeWeight(1);
    for (let v = lo + step; v <= hi; v += step) p.line(CH.x0, Y(v), CH.x1, Y(v));
    p.stroke(60); p.strokeWeight(2); p.line(CH.x0, CH.y0, CH.x1, CH.y0); p.line(CH.x0, CH.y0, CH.x0, CH.y1 - 5);
    p.noStroke(); p.fill(60); p.textSize(ts(11)); p.textAlign(p.RIGHT);
    for (let v = lo; v <= hi; v += step) p.text(`$${v}$`, CH.x0 - 6, Y(v) + ts(4));
    p.textAlign(p.CENTER);
    for (let t = 0; t <= T_END; t += 2) p.text(`$${t}$`, X(t), CH.y0 + ts(16));
    p.textAlign(p.LEFT); p.text('$t\\ (\\text{s})$', CH.x1 + 22, CH.y0 + ts(16));
    p.textAlign(p.LEFT); p.textSize(ts(12)); p.text('$T\\ (^\\circ\\text{C})$', CH.x0 - 26, CH.y1 - ts(14));
    p.stroke(110); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 5]); p.line(CH.x0, Y(Teq), CH.x1, Y(Teq)); p.drawingContext.setLineDash([]);
    // T label in the right margin: name above and value below the line, kept above the t axis labels; near the top of the
    // axis both go below the line so the name does not touch the legend
    const nearTop = Y(Teq) < CH.y1 + 0.15 * (CH.y0 - CH.y1);
    const vy = nearTop ? Y(Teq) + ts(30) : Math.min(Y(Teq) + ts(12), CH.y0 - 4), ny = nearTop ? Y(Teq) + ts(14) : vy - ts(16);
    p.noStroke(); p.fill(60); p.textSize(ts(12)); p.text('$T$', CH.x1 + 6, ny); p.text(`$${tx(Teq, 1)}\\,{}^\\circ\\text{C}$`, CH.x1 + 6, vy);
    curve(TW0, Teq, tAnim, [30, 80, 160]); curve(TB0, Teq, tAnim, [200, 90, 20]);
    for (const [col, T] of [[[30, 80, 160], TW], [[200, 90, 20], TB]]) {                          // the present moment: a halo, and a ring that spreads while the clock runs
      const px = X(tAnim), py = Y(T);
      p.noStroke(); p.fill(...col, 46); p.circle(px, py, 22);
      if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...col, 150 * (1 - q)); p.strokeWeight(2); p.circle(px, py, 12 + 22 * q); }
      p.stroke(255); p.strokeWeight(1.5); p.fill(...col); p.circle(px, py, 10);
    }
    // legend above the chart
    p.strokeWeight(3); p.stroke(30, 80, 160); p.line(CH.x0 + 70, ts(14), CH.x0 + 94, ts(14)); p.stroke(200, 90, 20); p.line(CH.x0 + 70, ts(14) + ts(18), CH.x0 + 94, ts(14) + ts(18));
    p.noStroke(); p.fill(60); p.textSize(ts(12)); p.text(__('vesi_3'), CH.x0 + 100, ts(14) + ts(4)); p.text(__('kappale_2'), CH.x0 + 100, ts(14) + ts(22));

    function curve(T0, Te, tEnd, col) {                        // analytic curve T(t) from 0 to the current time
      p.noFill(); p.strokeJoin(p.ROUND);
      for (const [w, al] of [[9, 46], [3, 255]]) {             // a soft glow under the line, then the line
        p.stroke(...col, al); p.strokeWeight(w); p.beginShape();
        for (let i = 0; i <= 100; i++) { const t = tEnd * i / 100; p.vertex(X(t), Y(Te + (T0 - Te) * (t >= T_END ? 0 : Math.exp(-t / TAU)))); }
        p.endShape();
      }
    }
  };

  function tempRGB(T) {                                        // 0 °C blue, 50 °C yellow, 100 °C red; [r, g, b]
    const u = Math.min(1, Math.max(0, T / 100));
    const c = u < 0.5 ? p.lerpColor(p.color(50, 110, 230), p.color(245, 195, 70), u * 2) : p.lerpColor(p.color(245, 195, 70), p.color(215, 45, 35), u * 2 - 1);
    return [p.red(c), p.green(c), p.blue(c)].map(Math.round);
  }
  // heat-flow arrow from (x1, y1) to (x2, y2): a straight shaft and a sharp filled head on a white edge; the tip marks the
  // length (the head shrinks with a very short arrow)
  function arrow(x1, y1, x2, y2, col) {
    const c = p.drawingContext, L = Math.hypot(x2 - x1, y2 - y1), hl = Math.min(8, L * 0.7), hw = hl * 0.5, s = `rgb(${col.join(',')})`;
    c.save(); c.translate(x1, y1); c.rotate(Math.atan2(y2 - y1, x2 - x1)); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 5.5; c.beginPath(); c.moveTo(-1, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = s; c.lineWidth = 2.5; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = s; c.fill();
    c.restore();
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline when rounded
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  const SEP = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : ','; } catch (err) { return ','; } })();   // decimal sign of the page language
  const fi = (x, d) => x.toFixed(d).replace('.', SEP).replace('-', '−');   // page decimal sign and minus sign
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC).replace('-', '−');   // page language's decimal sign and the minus sign inside LaTeX
  const fc = (x) => tx(x, x >= 100 ? 0 : 1);                               // heat capacity (J/K), TeX number
  const fq = (x) => (Math.abs(x) >= 1000 ? `${tx(Number((x / 1000).toPrecision(3)), Math.max(0, 2 - Math.floor(Math.log10(Math.abs(x) / 1000))))}\\,\\text{kJ}` : `${tx(x, 0)}\\,\\text{J}`);   // three significant figures, TeX
});
