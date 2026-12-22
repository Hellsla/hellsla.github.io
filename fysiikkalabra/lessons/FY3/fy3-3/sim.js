// fy3-3 Kaasun mikromalli: particles in a box, temperature sets their speed, volume sets the box width.
// Physics (2D model): the particles have different speeds, drawn once from the 2D Maxwell (Rayleigh)
// distribution and scaled so that the mean of the squared speeds is exactly V_REF² at 300 K; every speed grows with
// sqrt(T / 300 K) and the directions are random, so the mean kinetic energy is proportional to T. The histogram
// under the box shows the speeds in units of the mean speed at 300 K, with a mark at the mean speed. Pressure is measured from the momentum the particles give the
// walls over the last second and a half, as force per wall length, and shown relative to the state
// 300 K, 1,00 dm³ (= 100). In this model p is proportional to T / V, which the readout also states as
// "teoria" so the measured value can be compared with it.
// Effective box: a particle's centre bounces at distance R from each wall, so the centres move in a box of
// (W - 2R) × (BOX.h - 2R). Both the measured pressure and its 300 K / 1,00 dm³ reference use these effective
// lengths, and the drawn width is W = PX * V + 2R, so the effective width is exactly PX * V and the
// measured value has no systematic offset from the theory value (only statistical fluctuation).
// Speed control: each frame adds (real frame time)·speed to the simulated time, and the particles advance in fixed
// steps of DT = 1/60 s of it; the pressure window is the last 90 steps (1,5 s of simulated time), so "Nopeus"
// changes only the pace, never the measured pressure.
// A change of T or V empties the pressure window (the particles keep moving), so the reading never mixes wall hits of
// the old and the new state; until the window is full again the readout says the measurement is settling instead of
// showing a value. When the piston moves in, particles left outside are moved back inside (x scaled, as in the
// ideal gas lesson), so the move itself adds no wall hits.
// The readout is DOM text; the canvas only draws. p5.js 1.9 instance mode, 600×400. Exposes window.simState.
new p5((p) => {
  const N = 80, R = 4, DT = 1 / 60, V_REF = 120;              // particles, radius, fixed time step, speed at 300 K (px/s)
  const BOX = { x: 40, y: 80, h: 200 };                       // left wall and height; effective width = PX px per dm³
  const PX = 192;                                             // effective width in px per dm³ (= 200 - 2R at 1,00 dm³)
  const WINDOW = 90;                                          // frames in the pressure window (1,5 s)
  let sT, sV, lT, lV, sSp, readout, parts = [], hist = [], lastT = null, lastV = null, acc = 0, mf = 1;

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent);
    const span = p.createSpan('').parent(label);
    const s = p.createSlider(min, max, val, step).parent(label);
    return [s, span];
  };
  const speed = (T) => V_REF * Math.sqrt(T / 300);
  // one fixed physics step DT: move, bounce, and push the momentum given to the x walls and y walls to the window
  const step = (T, V) => {
    const v = speed(T), right = BOX.x + PX * V + 2 * R, top = BOX.y, bottom = BOX.y + BOX.h;
    let ix = 0, iy = 0;
    for (const q of parts) {
      q.x += q.vx * v * DT; q.y += q.vy * v * DT;
      if (q.x < BOX.x + R)   { q.x = BOX.x + R;   if (q.vx < 0) { q.vx = -q.vx; ix += 2 * Math.abs(q.vx) * v; } }
      if (q.x > right - R)   { q.x = right - R;   if (q.vx > 0) { q.vx = -q.vx; ix += 2 * Math.abs(q.vx) * v; } }
      if (q.y < top + R)     { q.y = top + R;     if (q.vy < 0) { q.vy = -q.vy; iy += 2 * Math.abs(q.vy) * v; } }
      if (q.y > bottom - R)  { q.y = bottom - R;  if (q.vy > 0) { q.vy = -q.vy; iy += 2 * Math.abs(q.vy) * v; } }
    }
    hist.push([ix, iy]); if (hist.length > WINDOW) hist.shift();
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    p.randomSeed(7);                                          // fixed seed: the start is the same every time
    // one Rayleigh speed factor f per particle from evenly spaced quantiles, shuffled; mean of f² made exactly 1
    let f = Array.from({ length: N }, (x, i) => Math.sqrt(-Math.log(1 - (i + 0.5) / N)));
    const rms = Math.sqrt(f.reduce((a, x) => a + x * x, 0) / N); f = f.map((x) => x / rms);
    for (let i = N - 1; i > 0; i--) { const j = Math.floor(p.random(i + 1)); [f[i], f[j]] = [f[j], f[i]]; }
    mf = f.reduce((a, x) => a + x, 0) / N;
    for (let i = 0; i < N; i++) {
      const a = p.random(p.TWO_PI);
      parts.push({ x: BOX.x + 20 + p.random(160), y: BOX.y + 20 + p.random(160), vx: f[i] * Math.cos(a), vy: f[i] * Math.sin(a), f: f[i] });   // velocity in units of speed(T)
    }
    readout = p.createDiv('').parent('sim-root').class('readout');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    [sT, lT] = slider(controls, 100, 600, 300, 10);           // lämpötila T (K)
    [sV, lV] = slider(controls, 0.5, 2, 1, 0.1);              // tilavuus V (dm³)
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                        // pace only: the physics runs in simulated time
    step(sT.value(), sV.value());                             // one step at once, so the pressure window is never empty
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { T: { input: sT.elt, unit: 'K' }, V: { input: sV.elt, unit: 'dm³' } },
      reset: () => { sT.value(300); sV.value(1); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const T = sT.value(), V = sV.value(), v = speed(T);
    const W = PX * V + 2 * R, right = BOX.x + W, top = BOX.y, bottom = BOX.y + BOX.h;
    if (lastT !== null && (T !== lastT || V !== lastV)) {    // a new state starts a new pressure window
      if (V < lastV) for (const q of parts) if (q.x > right - R) q.x = BOX.x + R + (q.x - BOX.x - R) * V / lastV;
      hist = [];
    }
    lastT = T; lastV = V;
    for (acc += Math.min(p.deltaTime, 100) / 1000 * Number(sSp.value()); acc >= DT; acc -= DT) step(T, V);   // simulated time = real time · speed
    const t = hist.length * DT;
    const sx = hist.reduce((a, h) => a + h[0], 0), sy = hist.reduce((a, h) => a + h[1], 0);
    const Wc = W - 2 * R, Hc = BOX.h - 2 * R;                              // effective box: where the particle centres can be
    const pMeas = t > 0 ? (sx / (t * 2 * Hc) + sy / (t * 2 * Wc)) / 2 : 0;   // 0 only in a frame without a step             // momentum per time per wall length, averaged over both axes
    const pRef = N * V_REF * V_REF / (2 * PX * Hc);                        // same model at 300 K and 1,00 dm³ (effective width PX)
    const pRel = 100 * pMeas / pRef, pTheory = 100 * (T / 300) / V;
    const theta = T - 273.15, settling = hist.length < WINDOW;               // a fresh window: not a full 1,5 s yet
    lT.html(__(`lampotila`, {t: T})); lV.html(__(`tilavuus`, {v: tx(V, 1)}));
    readout.html(`<strong>$T = ${T}\\,\\text{K} = ${tx(theta, 0)}\\,{}^\\circ\\text{C}$</strong>` +
                 __(`hiukkasten_keskinopeus`, {math: tx(Math.sqrt(T / 300), 2)}) +
                 __(settling ? `paine_tasaantuu` : `paine_suhteellinen_ja`, {prel: tx(pRel, 0), ptheory: tx(pTheory, 0)}));
    window.simState = { T, theta, V, vRel: v / V_REF, pRel, pTheory, settling, N, speedCheck: Math.hypot(parts[0].vx, parts[0].vy) / parts[0].f * v,
      meanSpeed: parts.reduce((a, q) => a + Math.hypot(q.vx, q.vy), 0) / N / mf * v / V_REF, msq: parts.reduce((a, q) => a + q.vx * q.vx + q.vy * q.vy, 0) / N };

    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const ts = (n) => Math.round(n * k);
    const H = k > 1.2 ? 600 : 550;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }
    scene(T, V, v, W, right, top, bottom, ts);
    speeds(T, ts, H);
  };

  // the speed distribution under the box: how many particles have each speed (in units of the mean speed at 300 K)
  function speeds(T, ts, H) {
    const X0 = 70, X1 = 470, Y1 = H - ts(52), Y0 = 356, BIN = 0.25, MAX = 4, YM = 30;
    const counts = new Array(MAX / BIN).fill(0), s = Math.sqrt(T / 300);
    for (const q of parts) counts[Math.min(counts.length - 1, Math.floor(q.f / mf * s / BIN))] += 1;
    const x = (u) => X0 + (X1 - X0) * u / MAX, y = (n) => Y1 - (Y1 - Y0) * Math.min(n, YM) / YM;
    p.noStroke(); p.fill(249, 250, 252); p.rect(0, 328, 600, H - 328);
    p.fill(26, 77, 46, 190);
    counts.forEach((n, i) => { if (n) p.rect(x(i * BIN) + 1, y(n), x(BIN) - x(0) - 2, Y1 - y(n)); });
    p.stroke(60); p.strokeWeight(1.5); p.line(X0, Y1, X1, Y1); p.line(X0, Y1, X0, Y0);
    for (let n = 10; n <= YM; n += 10) p.line(X0 - 5, y(n), X0, y(n));
    for (let u = 1; u <= MAX; u++) p.line(x(u), Y1, x(u), Y1 + 5);
    p.stroke(200, 60, 40); p.strokeWeight(2); p.drawingContext.setLineDash([6, 4]); p.line(x(s), Y1, x(s), Y0); p.drawingContext.setLineDash([]);
    p.noStroke(); p.fill(90); p.textSize(ts(12)); p.textAlign(p.RIGHT);
    for (let n = 0; n <= YM; n += 10) p.text(`$${n}$`, X0 - 8, y(n) + ts(4));
    p.textAlign(p.CENTER);
    for (let u = 1; u <= MAX; u++) p.text(u === 1 ? '$v_{300\\,\\text{K}}$' : `$${u}\\,v_{300\\,\\text{K}}$`, x(u), Y1 + ts(20));
    p.text(`$\\text{${__('akseli_v')}}$`, (X0 + X1) / 2, Y1 + ts(40));
    p.textAlign(p.LEFT); p.text(`$\\text{${__('akseli_n')}}$`, X0 - 20, Y0 - ts(10));
    p.fill(200, 60, 40); p.text(`$\\text{${__('keskinopeus')}}$`, x(s) + 6, Y0 + ts(10));
  }

  // --- the picture: lab wall, a glass cylinder with a metal end and a piston on a rod, glossy particles with
  // short speed streaks (length proportional to the speed), a glass thermometer. Only drawing: no state is changed. ---
  const END = BOX.x + PX * 2 + 2 * R + 14;                     // open end of the glass tube (just past the piston at 2,00 dm³)
  let dot = null;                                             // one glossy particle, drawn once and stamped 80 times
  function scene(T, V, v, W, right, top, bottom, ts) {
    const c = p.drawingContext, hot = (T - 100) / 500;        // 0 at 100 K … 1 at 600 K, only for the faint tint of the gas
    // wall with a window's light falling across it
    grect(0, 0, 600, 400, [[226, 234, 244], [240, 245, 250], [249, 250, 252]], false, 0);
    c.save(); const wl = c.createLinearGradient(120, 0, 520, 400); wl.addColorStop(0, 'rgba(255,255,255,0)'); wl.addColorStop(0.5, 'rgba(255,255,255,0.6)'); wl.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = wl; c.beginPath(); c.moveTo(300, 0); c.lineTo(470, 0); c.lineTo(250, 400); c.lineTo(80, 400); c.closePath(); c.fill(); c.restore();
    // shadows on the wall: the cylinder with its end block, the thermometer
    p.noStroke(); p.fill(60, 80, 110, 24); p.rect(BOX.x - 8, top - 2, END - BOX.x + 18, BOX.h + 12, 8);
    p.fill(60, 80, 110, 22); p.rect(538, 76, 16, 220, 8); p.circle(546, 310, 30);
    // the gas space behind the glass: a faint tint from cool to warm with the temperature, the empty part of the tube paler
    p.fill(232 + 20 * hot, 240 - 2 * hot, 250 - 26 * hot); p.rect(BOX.x, top, W, BOX.h);
    p.fill(244, 247, 250, 210); p.rect(right, top, END - right, BOX.h);
    // glare on the glass along the top of the tube (under the particles, so that none is washed out)
    c.save(); const gl = c.createLinearGradient(0, top, 0, top + 34); gl.addColorStop(0, 'rgba(255,255,255,0.75)'); gl.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = gl; c.fillRect(BOX.x, top + 4, END - BOX.x, 30); c.restore();
    // particles: a speed streak behind each (clipped to the gas space), then the glossy ball
    if (!dot) {
      dot = document.createElement('canvas'); dot.width = dot.height = 40; const d = dot.getContext('2d');
      const gr = d.createRadialGradient(15, 13, 1.5, 20, 20, 17); gr.addColorStop(0, 'rgb(150,214,170)'); gr.addColorStop(0.5, 'rgb(26,77,46)'); gr.addColorStop(1, 'rgb(14,46,27)');
      d.fillStyle = gr; d.beginPath(); d.arc(20, 20, 17, 0, 2 * Math.PI); d.fill();
      d.fillStyle = 'rgba(255,255,255,0.8)'; d.beginPath(); d.ellipse(14, 12.5, 4.4, 2.8, -0.6, 0, 2 * Math.PI); d.fill();
    }
    c.save(); c.beginPath(); c.rect(BOX.x, top, W, BOX.h); c.clip();
    c.strokeStyle = 'rgba(26,77,46,0.28)'; c.lineWidth = 3.2; c.lineCap = 'round'; c.beginPath();
    for (const q of parts) { c.moveTo(q.x - q.vx * v * 0.085, q.y - q.vy * v * 0.085); c.lineTo(q.x, q.y); }
    c.stroke(); c.restore();
    for (const q of parts) c.drawImage(dot, q.x - R - 0.7, q.y - R - 0.7, 2 * R + 1.4, 2 * R + 1.4);
    // piston (its left face is the moving wall at x = right), seal grooves, rod and handle
    grect(right + 10, (top + bottom) / 2 - 6, 40, 12, [[196, 202, 210], [236, 240, 244], [128, 136, 146]], false, 2);
    grect(right + 48, (top + bottom) / 2 - 30, 11, 60, [[96, 104, 114], [60, 66, 74], [38, 42, 48]], true, 4);
    grect(right, top, 11, BOX.h, [[112, 120, 130], [214, 220, 228], [150, 158, 168], [84, 92, 102]], true, 1.5);
    p.stroke(60, 66, 74, 150); p.strokeWeight(1); p.line(right + 3.5, top + 1, right + 3.5, bottom - 1); p.line(right + 7.5, top + 1, right + 7.5, bottom - 1);
    p.stroke(60); p.strokeWeight(3); p.line(right, top, right, bottom);
    // glass walls of the tube (above and below), their rim at the open end, the metal block that closes the left end
    for (const y of [top - 7, bottom]) { grect(BOX.x - 2, y, END - BOX.x + 2, 7, [[236, 244, 250], [196, 214, 230], [222, 234, 244]], false, 0); }
    p.stroke(60); p.strokeWeight(3); p.line(BOX.x, top, END, top); p.line(BOX.x, bottom, END, bottom);
    p.strokeWeight(1.2); p.stroke(60, 60, 60, 150); p.line(BOX.x, top - 7, END, top - 7); p.line(BOX.x, bottom + 7, END, bottom + 7);
    grect(END - 1, top - 9, 5, 11, [[170, 180, 192], [110, 120, 132]], false, 1.5); grect(END - 1, bottom - 2, 5, 11, [[170, 180, 192], [110, 120, 132]], false, 1.5);
    grect(BOX.x - 14, top - 11, 14, BOX.h + 22, [[104, 112, 122], [206, 212, 220], [140, 148, 158], [78, 86, 96]], true, 3);
    p.stroke(60); p.strokeWeight(3); p.line(BOX.x, top, BOX.x, bottom);
    p.noStroke(); p.fill(90); p.textAlign(p.CENTER); p.textSize(ts(12)); p.text(`$V = ${tx(V, 1)}\\,\\text{dm}^3$`, BOX.x + W / 2, bottom + ts(20));
    // thermometer on the right: glass tube with a glare, scale marks every 100 K, red liquid, glossy bulb
    const thx = 540, ty = 70, th = 220, level = th * (T - 100) / 500;
    p.stroke(60); p.strokeWeight(2); p.fill(255); p.rect(thx - 8, ty, 16, th, 8);
    grect(thx - 6, ty + th - level - 2, 12, level + 2, [[226, 96, 70], [200, 60, 40], [150, 38, 26]], true, 0);
    p.noStroke(); p.fill(255, 255, 255, 150); p.rect(thx - 4.5, ty + 6, 2.5, th - 12, 2);
    p.stroke(60); p.strokeWeight(1.2); for (let i = 0; i <= 5; i++) p.line(thx + 9, ty + th - th * i / 5, thx + (i % 5 ? 14 : 17), ty + th - th * i / 5);
    c.save(); const bg = c.createRadialGradient(thx - 5, ty + th + 7, 2, thx, ty + th + 12, 15); bg.addColorStop(0, 'rgb(255,150,120)'); bg.addColorStop(0.5, 'rgb(200,60,40)'); bg.addColorStop(1, 'rgb(138,34,22)');
    c.fillStyle = bg; c.strokeStyle = 'rgb(60,60,60)'; c.lineWidth = 2; c.beginPath(); c.arc(thx, ty + th + 12, 15, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.fillStyle = 'rgba(255,255,255,0.8)'; c.beginPath(); c.ellipse(thx - 6, ty + th + 6, 3.6, 2.2, -0.6, 0, 2 * Math.PI); c.fill(); c.restore();
    p.noStroke(); p.fill(90); p.textAlign(p.RIGHT); p.textSize(ts(11)); p.text('$600\\,\\text{K}$', thx - 14, ty + ts(8)); p.text('$100\\,\\text{K}$', thx - 14, ty + th);   // scale labels left of the tube, so they are not clipped
    p.textAlign(p.CENTER); p.text(`$${T}\\,\\text{K}$`, thx, ty + th + ts(46));
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.map((q) => Math.min(255, Math.round(q))).join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);
  const fi = (x, d) => x.toFixed(d).replace('.', ',').replace('-', '−');   // Finnish decimal comma and minus sign
});
