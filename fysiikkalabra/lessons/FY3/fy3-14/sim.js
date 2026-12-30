// fy3-14 Lämpötasapaino olomuodon muuttuessa: ice is dropped into water in an insulated calorimeter.
// Physics (energy is conserved, no losses): the heat the water gives off cooling to 0 °C is Q_v = c_v m_v T_v. The ice needs
// Q_lämm = c_j m_j (0 − T_j) to warm to 0 °C and Q_sul = s m_j to melt completely (c_v = 4190, c_j = 2100 J/(kg·K), s = 334 kJ/kg).
//   Q_v ≥ Q_lämm + Q_sul : all ice melts, T = (Q_v − Q_lämm − Q_sul) / (c_v (m_v + m_j)) ≥ 0 °C.
//   Q_lämm ≤ Q_v < Q_lämm + Q_sul : ice remains, T = 0 °C, melted mass (Q_v − Q_lämm)/s.
//   Q_v < Q_lämm : the cold ice freezes part of the water, m_f = (Q_lämm − Q_v)/s; while m_f ≤ m_v the mixture stays at 0 °C,
//     otherwise all water freezes and T = (c_v m_v T_v + s m_v + c_j m_j T_j) / (c_j (m_j + m_v)) < 0 °C.
// Animation: the heat q that has flowed from the water to the ice grows as q = u(t)·Q_end, where Q_end is the heat moved by
// the end state and u(t) = (1 − e^(−t/τ)) / (1 − e^(−T_END/τ)), τ = 1,8 s, so the run lasts 8 s (the pace is ILLUSTRATION ONLY;
// the real rate depends on stirring and cube size). Every displayed state is derived from q in sequence, never interpolated:
//   water side (gives off q): cools to 0 °C (q ≤ Q_v), then freezes at 0 °C, then (all frozen) the new ice cools below 0 °C;
//   ice side (receives q): warms to 0 °C (q ≤ Q_lämm), then melts at 0 °C, then (all melted) the melt water warms.
// So liquid water is never shown below 0 °C and ice never above 0 °C, and ice melts only once it has reached 0 °C.
// The chart on the right is the energy budget, to scale: what the water gives off against what the ice needs. Its axis
// is the smallest of 0–50, 0–100 and 0–250 kJ that holds both bars, so the decisive comparison fills the chart.
// p5.js 1.9 instance mode, 600×400 canvas inside #sim-root. The readout is DOM text: quantities and values only; the model's
// assumptions and the formulas are in the lesson's "Mallin oletukset" and "Laskennan selitys" boxes (inquiry.json).
// Speed control: the animation clock advances by (real frame time)·speed, so "Nopeus" changes only the pace; the end state
// and every quantity at a given point of the animation clock are the same at every speed.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels (test_sims.py sweeps them).
new p5((p) => {
  const CV = 4190, CJ = 2100, S = 334000;                       // c water, c ice (J/(kg·K)), specific heat of fusion (J/kg)
  const FLOAT = 0.08;                                           // the part of a floating ice cube above the surface: 1 − ρ_ice/ρ_water = 1 − 917/1000
  const GONE = 5e-5;                                            // kg: below this the ice shows as 0,0 g, so it reads as used up
  const TAU = 1.8, T_END = 8, SCALES = [50, 100, 250];          // time constant (s), animation length (s), chart axis maxima (kJ)
  const VES = { x: 34, w: 210, top: 150, bottom: 358, wall: 14 };   // insulated vessel (outer box)
  const CH = { ax: 352, y0: 318, y1: 62, bw: 52, bx: [380, 478] };   // chart: axis x, bottom y, top y (axis max), bar width, bar x
  let sMW, lMW, sTW, lTW, sMI, lMI, sTI, lTI, sSp, readout;
  let tAnim = 0, running = false, key = '', labels = [], k = 1;
  const inputKey = () => [sMW, sTW, sMI, sTI].map((e) => e.value()).join();

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent);
    const span = p.createSpan('').parent(label).style('white-space', 'nowrap');   // value never wraps alone onto a second line
    const s = p.createSlider(min, max, val, step).parent(label);
    return [s, span];
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    // controls right under the canvas with Sekoita first, so canvas + button fit on one phone screen; the long readout follows
    const controls = p.createDiv('').parent('sim-root').class('controls');
    p.createButton(__('sekoita')).parent(controls).elt.addEventListener('click', () => { tAnim = 0; running = true; key = inputKey(); });
    [sMW, lMW] = slider(controls, 0.10, 0.50, 0.30, 0.01);    // veden massa (kg)
    [sTW, lTW] = slider(controls, 0, 80, 20, 0.5);            // veden alkulämpötila (°C)
    [sMI, lMI] = slider(controls, 0.05, 0.50, 0.10, 0.01);    // jään massa (kg)
    [sTI, lTI] = slider(controls, -40, 0, 0, 1);              // jään alkulämpötila (°C)
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                         // pace only: not part of inputKey, so it never resets the run
    readout = p.createDiv('').parent('sim-root').class('readout');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { mW: { input: sMW.elt, unit: 'kg' }, TW0: { input: sTW.elt, unit: '°C' }, mI: { input: sMI.elt, unit: 'kg' }, TI0: { input: sTI.elt, unit: '°C' } },
      reset: () => { sMW.value(0.30); sTW.value(20); sMI.value(0.10); sTI.value(0); sSp.selected('1'); tAnim = 0; running = false; key = inputKey(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  // the end state from the initial values (SI units): heats in J, masses in kg, temperatures in °C
  const solve = (mW, TW0, mI, TI0) => {
    const Qv = CV * mW * TW0, Qwarm = CJ * mI * (0 - TI0), Qmelt = S * mI;
    let Tf, iceLeft, tapaus;
    if (Qv >= Qwarm + Qmelt) { tapaus = 1; Tf = (Qv - Qwarm - Qmelt) / (CV * (mW + mI)); iceLeft = 0; }          // all ice melts
    else if (Qv >= Qwarm) { tapaus = 2; Tf = 0; iceLeft = mI - (Qv - Qwarm) / S; }                              // ice remains at 0 °C
    else {
      const mF = (Qwarm - Qv) / S;                                                                              // water frozen by the cold ice
      if (mF <= mW) { tapaus = 3; Tf = 0; iceLeft = mI + mF; }
      else { tapaus = 4; Tf = (Qv + S * mW + CJ * mI * TI0) / (CJ * (mI + mW)); iceLeft = mI + mW; }           // everything freezes, below 0 °C
    }
    // heat moved from the water to the ice by the end state (J)
    const Qend = [Qv - CV * mW * Tf, Qv, Qwarm, Qv + S * mW - CJ * mW * Tf][tapaus - 1];
    return { Qv, Qwarm, Qmelt, Tf, iceLeft, tapaus, Qend };
  };

  // the state after heat q (J) has flowed from the water to the ice, each side in sequence
  const stateAt = (mW, TW0, mI, TI0, R, q) => {
    let TW, frozen, TI, melted, Tmelt = 0;
    if (q <= R.Qv) { TW = TW0 - q / (CV * mW); frozen = 0; }                                  // water cools to 0 °C
    else if (q <= R.Qv + S * mW) { TW = 0; frozen = (q - R.Qv) / S; }                          // then freezes at 0 °C
    else { TW = -(q - R.Qv - S * mW) / (CJ * mW); frozen = mW; }                               // all frozen: the new ice cools
    if (q <= R.Qwarm) { TI = Math.min(0, TI0 + q / (CJ * mI)); melted = 0; }              // ice warms to 0 °C
    else if (q <= R.Qwarm + R.Qmelt) { TI = 0; melted = (q - R.Qwarm) / S; }                   // then melts at 0 °C
    else { TI = 0; melted = mI; Tmelt = (q - R.Qwarm - R.Qmelt) / (CV * mI); }                 // all melted: the melt water warms
    return { TW, TI, Tmelt, iceNow: mI - melted + frozen, waterNow: mW - frozen + melted };
  };

  p.draw = () => {
    const mW = Number(sMW.value()), TW0 = Number(sTW.value()), mI = Number(sMI.value()), TI0 = Number(sTI.value());
    const R = solve(mW, TW0, mI, TI0), { Qv, Qwarm, Qmelt, Tf, iceLeft, tapaus, Qend } = R, M = mW + mI;
    if (inputKey() !== key) { key = inputKey(); tAnim = 0; running = false; }   // any change of the inputs takes the ice out again
    if (running) { tAnim += Math.min(p.deltaTime, 100) / 1000 * Number(sSp.value());   // clamped: a resume after an off-screen pause cannot skip the motion
                  if (tAnim >= T_END) { tAnim = T_END; running = false; } }
    const immersed = running || tAnim > 0;
    const u = tAnim >= T_END ? 1 : (1 - Math.exp(-tAnim / TAU)) / (1 - Math.exp(-T_END / TAU));   // illustrative progress 0 → 1
    const q = u * Qend, { TW, TI, Tmelt, iceNow, waterNow } = stateAt(mW, TW0, mI, TI0, R, q);   // the state after heat q, in sequence
    // once all the ice has melted a stirred thermometer reads the mixed temperature, not the original water's
    const allMelted = tapaus === 1 && iceNow < GONE, TWd = allMelted ? (mW * TW + mI * Tmelt) / M : TW;
    const meltedG = (mI - iceLeft) * 1000;                      // net mass melted (g); negative when water freezes

    lMW.html(__(`veden_massa`, {mw: tx(mW, 2)})); lTW.html(__(`veden_alkulampotila`, {tw0: tx(TW0, 1), deg: DEG}));
    lMI.html(__(`jaan_massa`, {mi: tx(mI, 2)})); lTI.html(__(`jaan_alkulampotila`, {ti0: tx(TI0, 0), deg: DEG}));
    readout.html(__(`lopputila_jaata_jaljella`, {tf: tx(Tf, 1), deg: DEG, iceleft: tx(iceLeft * 1000, 1)}) +
                 __(`vesi_luovuttaa_jaahtyessaan`, {deg: DEG, qv: tk(Qv)}) +
                 __(`jaan_lammitys_seen`, {deg: DEG, qwarm: tk(Qwarm), qmelt: tk(Qmelt)}));
    const JMAX = SCALES.find((v) => v * 1000 >= Math.max(Qv, Qwarm + Qmelt)) || SCALES[SCALES.length - 1];   // chart axis max (kJ)
    window.simState = { mW, TW0, mI, TI0, Qv, Qwarm, Qmelt, Tf, iceLeftG: iceLeft * 1000, meltedG, tapaus, running, TW, TI, iceNowG: iceNow * 1000,
                        waterNowG: waterNow * 1000, q, Qend, JMAX, t: tAnim, labels: [] };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));   // keep canvas text legible when scaled
    const ts = (n) => Math.round(n * k);
    labels = [];
    backdrop();

    // insulated vessel: foam walls with a liner, water coloured by its temperature, one constant level (floating ice displaces its own weight)
    const inX = VES.x + VES.wall, inW = VES.w - 2 * VES.wall, inB = VES.bottom - VES.wall;
    const wH = 70 + 90 * ((immersed ? M : mW) - 0.15) / 0.85, wTop = inB - wH, bx = VES.x + VES.w / 2, c = p.drawingContext;
    window.simState.wTop = wTop;
    shadow(bx, VES.bottom + 0.5, VES.w * 0.6, 5, 0.26);                 // the vessel stands on the bench
    c.save(); const vg = c.createLinearGradient(0, VES.top, 0, VES.bottom); vg.addColorStop(0, 'rgb(216,218,222)'); vg.addColorStop(1, 'rgb(186,189,195)');
    c.fillStyle = vg; c.strokeStyle = 'rgba(0,0,0,0.28)'; c.lineWidth = 1; c.beginPath(); c.roundRect(VES.x, VES.top, VES.w, VES.bottom - VES.top, 6); c.fill(); c.stroke(); c.restore();
    p.noStroke();                                               // foam pores in the walls and the bottom: a fixed pattern
    const h01 = (n) => { const v = Math.sin(n * 127.1) * 43758.5453; return v - Math.floor(v); };
    for (let i = 0; i < 54; i++) { const d = 1.2 + h01(i + 0.5) * 1.3, fy = VES.top + 6 + h01(i) * (VES.bottom - VES.top - 12); p.fill(i % 2 ? 255 : 120, i % 2 ? 125 : 55);
      p.circle(VES.x + 3 + h01(i + 100) * 8, fy, d); p.circle(VES.x + VES.w - 11 + h01(i + 200) * 8, VES.top + 6 + h01(i + 300) * (VES.bottom - VES.top - 12), d);
      p.circle(inX + h01(i + 400) * inW, inB + 3 + h01(i + 500) * 8, d); }
    c.save(); const ag = c.createLinearGradient(0, VES.top, 0, inB); ag.addColorStop(0, 'rgb(247,249,251)'); ag.addColorStop(1, 'rgb(232,237,243)');   // the inside of the vessel
    c.fillStyle = ag; c.fillRect(inX, VES.top - 1, inW, inB - VES.top + 1); c.restore();
    if (waterNow > 0.0005) p.fill(tempColor(TW, 175)); else p.fill(190, 225, 250, 235);   // all frozen: the block is ice
    p.rect(inX, wTop, inW, wH);
    c.save(); const dg = c.createLinearGradient(0, wTop, 0, inB);       // light near the surface, depth below (over the temperature colour)
    dg.addColorStop(0, 'rgba(255,255,255,0.22)'); dg.addColorStop(0.35, 'rgba(255,255,255,0)'); dg.addColorStop(1, 'rgba(0,24,70,0.13)');
    c.fillStyle = dg; c.fillRect(inX, wTop, inW, wH);
    if (waterNow <= 0.0005) {                                   // the frozen block: pale facets
      c.beginPath(); c.rect(inX, wTop, inW, wH); c.clip(); c.strokeStyle = 'rgba(255,255,255,0.5)'; c.lineWidth = 1.5;
      for (const [fx, fl] of [[18, 46], [64, 30], [104, 58], [150, 36]]) { c.beginPath(); c.moveTo(inX + fx, wTop + 12 + fx % 23); c.lineTo(inX + fx + fl * 0.5, wTop + 12 + fx % 23 + fl); c.stroke(); }
    }
    c.restore();
    p.noFill(); p.stroke(122, 128, 138); p.strokeWeight(1.5); p.strokeJoin(p.ROUND);                    // the liner
    p.beginShape(); p.vertex(inX, VES.top); p.vertex(inX, inB); p.vertex(inX + inW, inB); p.vertex(inX + inW, VES.top); p.endShape();
    p.stroke(255, 255, 255, 120); p.strokeWeight(1); p.line(inX + 2, wTop + 2.5, inX + inW - 2, wTop + 2.5);
    p.stroke(30, 80, 160); p.strokeWeight(2); p.line(inX, wTop, inX + inW, wTop);
    // ice cubes: four, total area ∝ ice mass; on a plate above the vessel before Sekoita, floating after it
    const side = iceNow > GONE ? Math.min(40, Math.max(6, 36 * Math.sqrt(iceNow / 0.5))) : 0, offs = [-66, -22, 22, 66];
    if (!immersed) {
      const plateY = VES.top - 22;
      shadow(bx, plateY + 9, 100, 4, 0.2);
      grect(bx - 96, plateY, 192, 7, [[236, 238, 242], [190, 194, 200]], 3);
      for (const dx of offs) cube(bx + dx - side / 2, plateY - side, side);
    } else {
      if (Qend > 0 && iceNow > GONE && running && u < 0.97) {             // heat flows from the water up into the ice: arrows, orange
        const t = p.millis() / 1000;
        const cb = wTop + side * (1 - FLOAT), run = Math.max(8, Math.min(34, inB - cb - 12));   // the arrows end at the cubes' undersides and stay inside the water
        for (const dx of [-44, 0, 44]) { const ph = (t * 0.9 + (dx + 44) / 132) % 1, ya = cb - 4 + run * (1 - ph); arrow(bx + dx, ya + 14, ya, [232, 89, 12]); }
      }
      if (iceNow > GONE && waterNow > 0.0005) for (const dx of offs) cube(bx + dx - side / 2, wTop - side * FLOAT, side, wTop, tempColor(TW, 105));
    }
    // labels: temperatures top left, ice mass under the vessel
    p.noStroke();
    lab(waterNow > 0.0005 ? __(`vesi`, {twd: tx(TWd, 1), deg: DEG}) : __('vesi_jaatyi'), 14, ts(18), 'l', ts(13), [30, 80, 160], 320);
    lab(iceNow > GONE ? __(`jaa`, {ti: tx(TI, 1), deg: DEG}) : __('jaa_ei_jaljella'), 14, ts(18) + ts(19), 'l', ts(13), [60, 120, 150], 320);
    lab(__(`jaata`, {icenow: tx(iceNow * 1000, iceNow > GONE && iceNow < 0.01 ? 1 : 0)}), bx, VES.bottom + ts(15), 'c', ts(12));

    // energy budget chart: bars to scale, gridlines, axis in kJ
    CH.y0 = Math.min(318, 400 - ts(5) - 2 * ts(15) - ts(16));   // on a phone the chart ends higher: room for two legend rows
    const Y = (J) => CH.y0 - (CH.y0 - CH.y1) * (J / 1000) / JMAX;
    // the chart lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    const cy0 = Math.max(2, CH.y1 - ts(18) - ts(16) - 8), cy1 = CH.y0 + ts(16) + ts(6);
    p.noFill(); for (const [w, a] of [[6, 7], [3.5, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(306, cy0 + 1, 291, cy1 - cy0, 10); }
    p.noStroke(); p.fill(255); p.rect(306, cy0, 291, cy1 - cy0, 10);
    p.stroke(228); p.strokeWeight(1);
    const tick = JMAX / 5;                                      // five gridline steps on every scale
    for (let v = tick; v <= JMAX; v += tick) p.line(CH.ax, Y(v * 1000), 590, Y(v * 1000));
    const [xv, xj] = CH.bx, Qj = Qwarm + Qmelt;
    // the part of the ice stack above the water's heat is drawn pale: that heat is not available
    const part = (x, a, b, fill, edge) => {                    // segment from a to b (J), solid up to Qv, pale above it
      const lo = Math.min(b, Math.max(a, Qv));
      p.stroke(edge); p.strokeWeight(1.5);
      if (lo > a) { p.fill(...fill, 255); p.rect(x, Y(lo), CH.bw, Y(a) - Y(lo)); gloss(x, Y(lo), CH.bw, Y(a) - Y(lo)); }
      if (b > lo) { p.fill(...fill, 70); p.drawingContext.setLineDash([5, 4]); p.rect(x, Y(b), CH.bw, Y(lo) - Y(b)); p.drawingContext.setLineDash([]); }
    };
    p.stroke(150, 70, 10); p.strokeWeight(1.5); grad(xv, Y(Qv), CH.bw, Y(0) - Y(Qv), [255, 192, 120], [232, 89, 12]); gloss(xv, Y(Qv), CH.bw, Y(0) - Y(Qv));
    part(xj, 0, Qwarm, [25, 113, 194], [20, 80, 150]);
    part(xj, Qwarm, Qj, [165, 216, 255], [79, 143, 191]);
    p.stroke(110); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 5]); p.line(xv + CH.bw, Y(Qv), xj + CH.bw + 6, Y(Qv)); p.drawingContext.setLineDash([]);
    p.stroke(60); p.strokeWeight(2); p.line(CH.ax, CH.y0, 590, CH.y0); p.line(CH.ax, CH.y0, CH.ax, CH.y1 - 6);
    p.noStroke();
    for (let v = 0; v <= JMAX; v += tick) lab(`$${v}$`, CH.ax - 6, Y(v * 1000) + ts(4), 'r', ts(11), [60, 60, 60]);
    lab('$Q\\ (\\text{kJ})$', CH.ax - 6, CH.y1 - ts(18), 'l', ts(12), [60, 60, 60]);
    lab(`$${tk(Qv)}$`, xv + CH.bw / 2, Y(Qv) - 6, 'c', ts(11));
    // the ice's sum sits over its own bar; only where the dashed line (the water's heat) would cross it, over the line
    const yOwn = Y(Qj) - 8, yLine = Y(Qv), yj = yLine > yOwn - ts(11) - 2 && yLine < yOwn + 4 ? yLine - 8 : yOwn;
    lab(`$${tk(Qj)}$`, xj + CH.bw / 2, yj, 'c', ts(11));
    window.simState.ice = { yj, yTop: Y(Qj) };
    lab(__('vesi_2'), xv + CH.bw / 2, CH.y0 + ts(16), 'c', ts(12));
    lab(__('jaa_2'), xj + CH.bw / 2, CH.y0 + ts(16), 'c', ts(12));
    // legend on two rows, colour → what the bar says: the water's bar, then the two parts of the ice's bar
    let ly = CH.y0 + ts(16) + ts(15);
    for (const row of [[[__('luovuttaa'), [232, 89, 12]]], [[__('lammitys'), [25, 113, 194]], [__('sulatus'), [120, 185, 235]]]]) {
      let lx = 306;                                             // under the chart card, clear of the vessel
      for (const [txt, col] of row) {
        p.noStroke(); p.fill(...col); p.rect(lx, ly - ts(9), ts(9), ts(9), 2);
        lab(txt, lx + ts(12), ly, 'l', ts(12));
        const b = labels[labels.length - 1]; lx = b.x1 + ts(7);
      }
      ly += ts(15);
    }
    window.simState.labels = labels;
  };

  function tempColor(T, a) {                                   // cold blue at 0 °C, light cyan 25 °C, amber 50 °C, red 80 °C; pale cream between cyan and amber (a straight blend is grey-green near 37 °C)
    const stops = [[0, [45, 110, 215]], [25, [125, 200, 238]], [37.5, [240, 232, 204]], [50, [250, 205, 105]], [80, [220, 60, 40]]];
    const x = Math.min(80, Math.max(0, T));
    let i = 0; while (i < stops.length - 2 && x > stops[i + 1][0]) i++;
    const [t0, c0] = stops[i], [t1, c1] = stops[i + 1], f = (x - t0) / (t1 - t0);
    const c = p.lerpColor(p.color(...c0), p.color(...c1), f);
    c.setAlpha(a); return c;
  }
  // an ice cube: pale blue with light from the upper left, edge, a bright corner; the part under the waterline wl is
  // seen through the water (tint)
  function cube(x, y, s, wl, tint) {
    if (s < 1) return;
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, x + s, y + s);
    g.addColorStop(0, 'rgba(228,244,255,0.95)'); g.addColorStop(0.5, 'rgba(165,216,255,0.92)'); g.addColorStop(1, 'rgba(126,190,242,0.92)');
    c.fillStyle = g; c.beginPath(); c.roundRect(x, y, s, s, Math.min(4, s / 4)); c.fill();
    if (wl !== undefined && wl < y + s) { c.clip(); p.noStroke(); p.fill(tint); p.rect(x, wl, s, y + s - wl); }
    c.restore();
    p.stroke(79, 143, 191); p.strokeWeight(2); p.noFill(); p.rect(x, y, s, s, Math.min(4, s / 4));
    if (s >= 12) { p.stroke(255, 255, 255, 120); p.strokeWeight(1.2); p.line(x + s * 0.58, y + s * 0.82, x + s * 0.82, y + s * 0.58); }
    p.stroke(255, 255, 255, 220); p.strokeWeight(2); p.line(x + s * 0.2, y + s * 0.3, x + s * 0.2, y + s * 0.18); p.line(x + s * 0.2, y + s * 0.18, x + s * 0.32, y + s * 0.18);
  }
  // a heat arrow from (x, y1) to its tip (x, y2): a straight shaft and a sharp filled head on a white edge
  function arrow(x, y1, y2, col) {
    const c = p.drawingContext, L = Math.abs(y2 - y1), hl = 7, hw = 4.4, ink = `rgb(${col.join(',')})`;
    c.save(); c.translate(x, y1); c.rotate(y2 > y1 ? Math.PI / 2 : -Math.PI / 2); c.lineCap = 'butt'; c.lineJoin = 'round';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 5.5; c.beginPath(); c.moveTo(-1, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 2.5; c.stroke();
    c.strokeStyle = ink; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = ink; c.fill(); c.restore();
  }
  // the laboratory wall behind everything: a pale, cool gradient
  function backdrop() {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(0, 0, 0, 400);
    g.addColorStop(0, 'rgb(234,240,246)'); g.addColorStop(0.7, 'rgb(247,248,250)'); g.addColorStop(1, 'rgb(250,250,250)');
    c.fillStyle = g; c.fillRect(0, 0, 600, 400); c.restore();
  }
  // a soft elliptic shadow: a radial gradient, no canvas blur
  function shadow(x, y, rx, ry, a) {
    const c = p.drawingContext; c.save(); c.translate(x, y); c.scale(1, ry / rx);
    const gr = c.createRadialGradient(0, 0, rx * 0.15, 0, 0, rx); gr.addColorStop(0, `rgba(20,28,40,${a})`); gr.addColorStop(1, 'rgba(20,28,40,0)');
    c.fillStyle = gr; c.beginPath(); c.arc(0, 0, rx, 0, 2 * Math.PI); c.fill(); c.restore();
  }
  // a sheen across a bar (light from the left), inside its outline
  function gloss(x, y, w, h) {
    if (h < 2) return;
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, 0, x + w, 0);
    g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.2, 'rgba(255,255,255,0.24)'); g.addColorStop(0.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,0.1)');
    c.fillStyle = g; c.fillRect(x + 1, y + 1, w - 2, h - 2); c.restore();
  }
  // a rounded plate with a vertical gradient and a thin outline
  function grect(x, y, w, h, stops, r) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, x, y + h);
    stops.forEach((q, i) => g.addColorStop(i / (stops.length - 1), `rgb(${q.join(',')})`));
    c.fillStyle = g; c.strokeStyle = 'rgba(0,0,0,0.3)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  function grad(x, y, w, h, c1, c2) {                          // vertical gradient bar with the current stroke
    if (h < 0.5) return;
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, x, y + h);
    g.addColorStop(0, `rgb(${c1.join(',')})`); g.addColorStop(1, `rgb(${c2.join(',')})`);
    c.fillStyle = g; c.strokeStyle = 'rgb(150,70,10)'; c.lineWidth = 1.5; c.beginPath(); c.rect(x, y, w, h); c.fill(); c.stroke(); c.restore();
  }
  // every canvas text: drawn once as KaTeX (no halo), its ink box pushed to the labels list (simState.labels)
  function lab(s, x, y, align, size, col, maxW) {
    p.textStyle(p.NORMAL); p.textSize(size); p.textAlign(p.LEFT, p.BASELINE);
    if (maxW && p.textWidth(s) > maxW) { size *= maxW / p.textWidth(s); p.textSize(size); }   // shrunk to fit its room when the canvas is scaled down
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.8 * size, x1: x0 + w, y1: y + 0.3 * size });
  }
  const tx = (x, d) => { const t = x.toFixed(d); return (Number(t) === 0 ? t.replace('-', '') : t).replace('.', '{,}'); };   // decimal comma inside LaTeX, no -0,0
  const tk = (J) => tx(J / 1000, J / 1000 >= 100 ? 0 : 1);                 // heat in kJ
  const DEG = '{}^\\circ\\text{C}';
});
