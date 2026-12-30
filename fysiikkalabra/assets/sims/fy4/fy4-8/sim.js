// fy4-8 Mekaanisen energian säilyminen ja energiaperiaate: a roller-coaster car is released from rest at height h1 on
// the left side of a valley and rolls through it up the other side. The valley is a level floor of 6 m between two ramps,
// either circular arcs of radius 21 m ("kaari") or straight 45° slopes ("suora"), 20,5 m high. u is the distance along the
// track from the middle of the floor. Model: the weight and the track's normal force act on the car, and a constant
// resistive force F (rolling and air resistance together) points against the motion; the normal force is perpendicular to
// the motion and does no work. Newton's second law along the track, a = −g·dy/du − F/m, is integrated with RK4 steps of
// 2 ms of simulated time; the energies are computed from the state (E_k = ½mv², E_p = mgh) and the work of the resistive
// force from its definition (W_muut = −F s), so the energy principle ΔE_mek = W_muut is a result, not an input.
// The run ends at the car's first stop: h2 is the height there. v_pohja is the speed at the middle of the floor.
// Left (top on a phone): the situation picture with a measuring pole and the car's velocity (blue). Right (bottom on a
// phone): bars of E_p, E_k, E_mek and W_muut on one scale, with a dashed line at the initial mechanical energy.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, B = 3, R = 21, ANG = 45 * Math.PI / 180, YTOP = 20.5, DT = 0.002;
  const GREEN = [43, 138, 62], BLUE = [25, 113, 194], EKC = [232, 89, 12], EMC = [73, 80, 87], WC = [112, 56, 190],   // energy colours (B 1039): E_k orange, E_p green, E_mek grey; W its own purple
    INKC = [31, 41, 51], MUTEDC = [107, 116, 128], PURPLE = [112, 56, 190];
  let laid = false, narrow = false, OX = 0, OY = 0, U = 1;
  const SC = { w: 400, h: 400, S: 6, cx: 200, gy: 336 };                  // scene panel: width, height, px per metre, centre x, ground y
  const EN = { x: 400, w: 200, y0: 0, h: 400, top: 62, zero: 214, bot: 366, name: 390 };   // energy panel (canvas coordinates within the panel)
  const HN = { sc: 330, en: 360 };                                          // stacked panel heights on a phone
  let btn, slH, lH, slF, lF, selM, selR, selSpeed, readout;
  let u0 = 0, u = 0, w = 0, t = 0, running = false, done = false, vpohja = null, h2 = null, labels = [];

  const P = () => ({ h1: Number(slH.value()), F: Number(slF.value()), m: Number(selM.value()), rata: selR.value() });
  const rampLen = (h, rata) => rata === 'kaari' ? R * Math.acos(1 - h / R) : h / Math.sin(ANG);
  function geo(uu, rata) {                                                  // the track point at u: x, y (m) and slope dy/du, angle
    const q = Math.abs(uu) - B, sg = uu >= 0 ? 1 : -1;
    if (q <= 0) return { x: uu, y: 0, sl: 0, ang: 0 };
    if (rata === 'kaari') { const th = q / R; return { x: sg * (B + R * Math.sin(th)), y: R * (1 - Math.cos(th)), sl: sg * Math.sin(th), ang: sg * th }; }
    return { x: sg * (B + q * Math.cos(ANG)), y: q * Math.sin(ANG), sl: sg * Math.sin(ANG), ang: sg * ANG };
  }
  const restart = () => { const M = P(); u0 = -(B + rampLen(M.h1, M.rata)); u = u0; w = 0; t = 0; running = false; done = false; vpohja = null; h2 = null; };
  function stepStraight(M, dt) {                                            // straight ramps: a is constant on each piece, so exact,
    let rest = dt;                                                          // splitting the step at the bends and at the stop
    while (rest > 1e-12) {
      const seg = u < -B ? -1 : u < B ? 0 : 1, a = -g * seg * Math.sin(ANG) - M.F / M.m;
      const edge = seg < 0 ? -B : B, disc = w * w + 2 * a * (edge - u);
      const tEdge = seg > 0 || disc < 0 ? Infinity : Math.abs(a) < 1e-12 ? (edge - u) / w : (Math.sqrt(disc) - w) / a;
      const tStop = a < 0 ? w / -a : Infinity, h = Math.min(rest, tEdge, tStop), u1 = h === tEdge ? edge : u + w * h + a * h * h / 2;
      if (vpohja === null && u < 0 && u1 >= 0) vpohja = Math.sqrt(w * w + 2 * a * -u);
      u = u1; w = h === tStop ? 0 : w + a * h; rest -= h;
      if (h === tStop) { running = false; done = true; h2 = geo(u, M.rata).y; return; }
    }
  }
  function step(M, dt) {                                                    // one RK4 step; the car moves to the right during a run
    if (M.rata === 'suora') return stepStraight(M, dt);
    const acc = (uu) => -g * geo(uu, M.rata).sl - M.F / M.m;
    const k1u = w, k1w = acc(u), k2u = w + dt / 2 * k1w, k2w = acc(u + dt / 2 * k1u);
    const k3u = w + dt / 2 * k2w, k3w = acc(u + dt / 2 * k2u), k4u = w + dt * k3w, k4w = acc(u + dt * k3u);
    const un = u + dt / 6 * (k1u + 2 * k2u + 2 * k3u + k4u), wn = w + dt / 6 * (k1w + 2 * k2w + 2 * k3w + k4w);
    if (vpohja === null && u < 0 && un >= 0) vpohja = w + (wn - w) * (-u) / (un - u);
    if (wn <= 0 && u > u0 + 0.01) { const f = w / (w - wn); u = u + f * (un - u); w = 0; running = false; done = true; h2 = geo(u, M.rata).y; return; }
    u = un; w = wn;
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (done) { restart(); running = true; } else running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const l1 = p.createElement('label').parent(controls); lH = p.createSpan('').parent(l1); slH = p.createSlider(5, 20, 10, 2.5).parent(l1);
    const l2 = p.createElement('label').parent(controls); lF = p.createSpan('').parent(l2); slF = p.createSlider(0, 300, 0, 50).parent(l2);
    const lm = p.createElement('label').parent(controls); p.createSpan(__('massa')).parent(lm); selM = p.createSelect().parent(lm);
    for (const m of ['400', '600', '800']) selM.option(m + ' kg', m);
    selM.selected('400');
    const lr = p.createElement('label').parent(controls); p.createSpan(__('rata')).parent(lr); selR = p.createSelect().parent(lr);
    selR.option(__('kaari'), 'kaari'); selR.option(__('suora'), 'suora');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '3'); selSpeed.selected('1');
    for (const e of [slH.elt, slF.elt, selM.elt, selR.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    window.addEventListener('resize', () => p.redraw());
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { h1: { input: slH.elt, unit: 'm' }, F: { input: slF.elt, unit: 'N' }, m: { input: selM.elt, unit: 'kg' }, rata: { input: selR.elt, unit: '' } },
      reset: () => { slH.value(10); slF.value(0); selM.selected('400'); selR.selected('kaari'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const M = P();
    if (running) {
      let left = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value());
      while (left > 1e-9 && running) { const d = Math.min(DT, left); step(M, d); t += d; left -= d; }
    }
    const G = geo(u, M.rata), Ek = 0.5 * M.m * w * w, Ep = M.m * g * G.y, Em = Ek + Ep, Em0 = M.m * g * M.h1, s = u - u0, W = -M.F * s;
    lH.html(__('korkeus', { h: tx(M.h1, 1) }));
    lF.html(__('vastus', { F: tx(M.F, 0) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const kJ = (E) => tx(E / 1000, 2);
    readout.html(__('lukemat', { h: tx(G.y, 2), v: tx(Math.abs(w), 2), s: tx(s, 1), Ep: kJ(Ep), Ek: kJ(Ek), Em: kJ(Em), W: kJ(W), dE: kJ(Em - Em0),
                                 vp: vpohja === null ? '\\ldots' : tx(vpohja, 2), h2: h2 === null ? '\\ldots' : tx(h2, 2) }));
    window.simState = { h1: M.h1, F: M.F, m: M.m, rata: M.rata, t, h: G.y, v: Math.abs(w), s, Ek, Ep, Em, Em0, W, dEm: Em - Em0,
                        vpohja, h2, running, done, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    setLayout(cw < 500);
    U = narrow ? 0.8 * k : Math.max(1, k * 0.8);
    const fh = narrow ? Math.round(14 * k) : Math.round(13 * k);   // phone: about 14 CSS px on screen
    labels = [];
    p.background(250);
    OX = 0; OY = 0; p.push(); scene(M, G, fh); p.pop();
    OX = narrow ? 0 : EN.x; OY = narrow ? HN.sc : 0; p.push(); p.translate(OX, OY); energy(M, Ep, Ek, Em, Em0, W, fh); p.pop();
    window.simState.labels = labels;
    window.simState.energiavarit = [EKC, GREEN, EMC];   // [E_k, E_p, E_mek] as drawn (B 1039: orange, green, grey)
  };

  // wide screen: the scene left and the energy bars right in 600×400; phone (the sim's box under 500 px): stacked at full width
  function setLayout(n) {
    if (n === narrow && laid) return;
    laid = true; narrow = n;
    if (n) { Object.assign(SC, { w: 600, h: HN.sc, S: 11.6, cx: 300, gy: 304 }); Object.assign(EN, { x: 0, w: 600, h: HN.en, top: 74, zero: 194, bot: 314, name: 346 }); p.resizeCanvas(600, HN.sc + HN.en); }
    else { Object.assign(SC, { w: 400, h: 400, S: 7.5, cx: 200, gy: 352 }); Object.assign(EN, { x: 400, w: 200, h: 400, top: 62, zero: 214, bot: 366, name: 390 }); p.resizeCanvas(600, 400); }
  }
  const X = (x) => SC.cx + x * SC.S, Y = (y) => SC.gy - y * SC.S;

  // --- the scene: sky, the valley track on its supports, the measuring pole, the start height, the car and its velocity ---
  function scene(M, G, fh) {
    const c = p.drawingContext;
    grect(0, 0, SC.w, SC.gy, [[150, 200, 245], [206, 230, 251], [240, 248, 255]], 0);
    // two ranges of far hills on the horizon, paler far away
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.noStroke(); p.fill(...col); p.beginShape(); p.vertex(0, SC.gy);
      for (let x = 0; x <= SC.w; x += 12) p.vertex(x, SC.gy - SC.S * (base + a1 * Math.sin(x * f1 + ph) + a2 * Math.sin(x * f2 + 2 * ph))); p.vertex(SC.w, SC.gy); p.endShape(p.CLOSE); };
    hills([176, 202, 230], 2.6, 0.9, 0.012, 0.4, 0.031, 0.5); hills([150, 196, 170], 1.3, 0.6, 0.017, 0.3, 0.043, 2.1);
    grect(0, SC.gy, SC.w, SC.h - SC.gy, [[168, 210, 150], [140, 188, 124], [112, 164, 102]], 0);                              // the grass, lighter at the horizon
    p.stroke(255, 255, 255, 110); p.strokeWeight(1); p.line(0, SC.gy + 0.5, SC.w, SC.gy + 0.5);
    cloud(SC.w * 0.3, SC.gy - 23 * SC.S, SC.S * 0.8); cloud(SC.w * 0.8, SC.gy - 24 * SC.S, SC.S * 0.6);
    const uTop = B + rampLen(YTOP, M.rata);
    const pts = []; for (let k = 0; k <= 160; k++) { const uu = -uTop + 2 * uTop * k / 160; const q = geo(uu, M.rata); pts.push([X(q.x), Y(q.y)]); }
    // supports every 3 m under the track: steel posts lit from the left, each on a footing with a soft shadow
    for (let x = -24; x <= 24; x += 3) { const q = pts.reduce((b, d) => Math.abs(d[0] - X(x)) < Math.abs(b[0] - X(x)) ? d : b); if (q[1] < SC.gy - 2 && Math.abs(q[0] - X(x)) < 4) {
      p.strokeCap(p.SQUARE); p.stroke(150, 160, 172); p.strokeWeight(2.6 * U); p.line(q[0], q[1] + 3, q[0], SC.gy);
      p.stroke(226, 232, 238); p.strokeWeight(1 * U); p.line(q[0] - 0.6 * U, q[1] + 3, q[0] - 0.6 * U, SC.gy); p.strokeCap(p.ROUND);
      p.noStroke(); p.fill(40, 70, 40, 60); p.ellipse(q[0] + 2 * U, SC.gy + 1.5 * U, 12 * U, 3 * U); p.fill(128, 138, 150); p.rect(q[0] - 3 * U, SC.gy - 1.5 * U, 6 * U, 2.5 * U, 1); } }
    // the track: a steel rail with a dark underside and a highlight along its top
    p.noFill(); p.strokeJoin(p.ROUND);
    p.stroke(62, 70, 80); p.strokeWeight(5 * U); p.beginShape(); for (const q of pts) p.vertex(q[0], q[1] + 1.2 * U); p.endShape();
    p.stroke(...MUTEDC); p.strokeWeight(5 * U); p.beginShape(); for (const q of pts) p.vertex(q[0], q[1]); p.endShape();
    p.stroke(225); p.strokeWeight(1.5 * U); p.beginShape(); for (const q of pts) p.vertex(q[0], q[1] - 1); p.endShape();
    // measuring pole in the middle of the valley: ticks every 5 m, numbers on its left
    const px = X(0) - 1;
    p.stroke(...INKC); p.strokeWeight(1.5 * U); p.line(px, Y(0), px, Y(20) - 6);
    for (let hm = 5; hm <= 20; hm += 5) { p.line(px - 5 * U, Y(hm), px + 5 * U, Y(hm)); lab(`$${hm}\\,\\text{m}$`, px - 8 * U, Y(hm) + fh * 0.36, 'r', fh, MUTEDC); }
    // the start height h1 as a dashed line across the valley; after the run the reached height h2
    const xTop = geo(uTop, M.rata).x; p.textSize(fh); const gap = p.textWidth('$20\\,\\text{m}$') + 14 * U;   // the line stops short of the pole's numbers
    dashed(X(-xTop), Y(M.h1), px - gap, Y(M.h1), INKC); dashed(px, Y(M.h1), X(xTop), Y(M.h1), INKC);
    lab('$h_1$', px + 8 * U, Y(M.h1) - 6 * U, 'l', fh, INKC);
    if (done && h2 !== null && h2 > 0.05) dashed(px, Y(h2), X(geo(u, M.rata).x), Y(h2), INKC);
    // the car: a red body with a rider, tilted along the track
    const cx = X(G.x), cy = Y(G.y), L = 4.2 * SC.S, H = 1.5 * SC.S;
    p.push(); p.translate(cx, cy); p.rotate(-G.ang);
    // the riders (plain heads and shoulders behind the body's edge), then the glossy red body, then the wheels with bright hubs
    for (const hx of [-L * 0.12, L * 0.2]) {
      p.noStroke(); p.fill(52, 92, 142); p.rect(hx - H * 0.36, -H * 1.36, H * 0.72, H * 0.4, H * 0.16);
      c.save(); const hg = c.createRadialGradient(hx - H * 0.08, -H * 1.63, H * 0.04, hx, -H * 1.55, H * 0.32); hg.addColorStop(0, 'rgb(252,238,208)'); hg.addColorStop(1, 'rgb(226,200,150)');
      c.fillStyle = hg; c.strokeStyle = 'rgba(31,41,51,0.55)'; c.lineWidth = 0.8 * U; c.beginPath(); c.arc(hx, -H * 1.55, H * 0.3, 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();
    }
    grect(-L / 2, -H * 1.25, L, H, [[244, 112, 104], [214, 58, 58], [156, 28, 30]], 3);
    p.stroke(255, 255, 255, 170); p.strokeWeight(1.2 * U); p.line(-L / 2 + 4, -H * 1.25 + 2.5, L / 2 - 4, -H * 1.25 + 2.5);
    p.stroke(255, 255, 255, 215); p.strokeWeight(1.6 * U); p.line(-L / 2 + 3, -H * 0.62, L / 2 - 3, -H * 0.62);            // a white stripe along the side
    for (const wx of [-L * 0.3, L * 0.3]) {
      p.noStroke(); p.fill(31, 41, 51); p.circle(wx, -H * 0.18, H * 0.46);
      p.fill(206, 214, 224); p.circle(wx, -H * 0.18, H * 0.2);
    }
    p.pop();
    // velocity: blue arrow along the track from above the car (a straight shaft and a sharp filled head on a white edge)
    const v = Math.abs(w);
    if (v > 0.05) {
      const ca = Math.cos(G.ang), sa = Math.sin(G.ang), ox = cx - sa * (H * 2.3), oy = cy - ca * (H * 2.3);
      const Lv = Math.max(10, v * 2.6 * U * (narrow ? 1.4 : 1)), tx2 = ox + ca * Lv, ty2 = oy - sa * Lv;
      const a = Math.atan2(ty2 - oy, tx2 - ox), hl = Math.min(10 * U, Lv * 0.75), hw = hl * 0.45, ink = `rgb(${BLUE.join(',')})`;
      c.save(); c.translate(ox, oy); c.rotate(a); c.lineCap = 'butt';
      const head = () => { c.beginPath(); c.moveTo(Lv, 0); c.lineTo(Lv - hl, -hw); c.lineTo(Lv - hl * 0.8, 0); c.lineTo(Lv - hl, hw); c.closePath(); };
      c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 5.5 * U; c.beginPath(); c.moveTo(-1.5 * U, 0); c.lineTo(Lv - hl * 0.8, 0); c.stroke();
      head(); c.lineWidth = 3 * U; c.lineJoin = 'round'; c.stroke();
      c.strokeStyle = ink; c.lineWidth = 2.5 * U; c.beginPath(); c.moveTo(0, 0); c.lineTo(Lv - hl * 0.8, 0); c.stroke();
      head(); c.fillStyle = ink; c.fill(); c.restore();
    }
    lab(`$t = ${tx(t, 2)}\\,\\text{s}$`, 10, fh + 6, 'l', fh, INKC);
  }
  function cloud(x, y, k) {                                                // a flat white cloud, k px per metre of its size
    p.noStroke(); p.fill(255, 255, 255, 220);
    for (const [dx, dy, r] of [[-3, 0.6, 2.4], [0, -0.6, 3], [3.2, 0.4, 2.4], [6, 0.9, 1.8], [-5.6, 1, 1.6]]) p.circle(x + dx * k, y + dy * k, 2 * r * k);
    p.rect(x - 5.6 * k, y + 0.9 * k, 11.6 * k, 1.6 * k, 0.8 * k);
  }
  function dashed(x1, y1, x2, y2, col) {
    p.stroke(...col); p.strokeWeight(1.5 * U); const n = Math.max(1, Math.floor(Math.hypot(x2 - x1, y2 - y1) / (10 * U)));
    for (let i = 0; i < n; i += 2) p.line(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, x1 + (x2 - x1) * (i + 1) / n, y1 + (y2 - y1) * (i + 1) / n);
  }

  // --- the energy bars: E_p, E_k, E_mek (own colour) up from zero, W_muut down; all to one scale, E_mek,1 dashed ---
  function energy(M, Ep, Ek, Em, Em0, W, fh) {
    p.noStroke(); p.fill(255); p.rect(0, 0, EN.w, EN.h);
    { const c = p.drawingContext; c.save(); const sg = c.createLinearGradient(0, 0, narrow ? 0 : 7, narrow ? 7 : 0); sg.addColorStop(0, 'rgba(31,41,51,0.13)'); sg.addColorStop(1, 'rgba(31,41,51,0)');
      c.fillStyle = sg; c.fillRect(0, 0, narrow ? EN.w : 7, narrow ? 7 : EN.h); c.restore(); }                               // the panel's edge towards the scene
    p.stroke(220); p.strokeWeight(1); if (narrow) p.line(0, 0, EN.w, 0); else p.line(0, 0, 0, EN.h);
    lab(__('energia'), 10, narrow ? fh + 6 : fh + 8, 'l', fh, INKC);
    const k = (EN.zero - EN.top) / Em0, bw = narrow ? 70 : 30, xs = [0.14, 0.38, 0.62, 0.86].map((f) => EN.w * f);
    p.stroke(...INKC); p.strokeWeight(1.5 * U); p.line(8, EN.zero, EN.w - 8, EN.zero);
    dashed(8, EN.top, EN.w - 8, EN.top, MUTEDC);
    lab(__('emek1'), EN.w - 8, EN.top - 7 * U, 'r', fh, MUTEDC);
    // a bar in its colour, lit from the left, with a thin darker edge; its length is the value as before
    const bar = (x, y, hh, col) => { if (hh < 0.5) return; const c = p.drawingContext, bg = c.createLinearGradient(x, 0, x + bw, 0); c.save();
      bg.addColorStop(0, `rgb(${col.map((q) => Math.min(255, q + 46)).join(',')})`); bg.addColorStop(0.35, `rgb(${col.join(',')})`); bg.addColorStop(1, `rgb(${col.map((q) => Math.round(q * 0.8)).join(',')})`);
      c.fillStyle = bg; c.fillRect(x, y, bw, hh); c.strokeStyle = `rgba(${col.map((q) => Math.round(q * 0.6)).join(',')},0.9)`; c.lineWidth = 1 * U; c.strokeRect(x, y, bw, hh); c.restore(); };
    bar(xs[0] - bw / 2, EN.zero - Ep * k, Ep * k, GREEN);
    bar(xs[1] - bw / 2, EN.zero - Ek * k, Ek * k, EKC);
    bar(xs[2] - bw / 2, EN.zero - Em * k, Em * k, EMC);
    bar(xs[3] - bw / 2, EN.zero, Math.min(-W * k, EN.bot - EN.zero), WC);
    p.stroke(...INKC); p.strokeWeight(1.5 * U); p.line(8, EN.zero, EN.w - 8, EN.zero);                                       // the zero line over the bars' feet
    const names = ['$E_\\text{p}$', '$E_\\text{k}$', __('emek'), __('wmuut')];
    names.forEach((s, i) => lab(s, xs[i], EN.name, 'c', fh, i === 0 ? GREEN : i === 1 ? EKC : i === 3 ? WC : EMC));
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const tw = p.textWidth(s), x0 = align === 'r' ? x - tw : align === 'c' ? x - tw / 2 : x;
    p.noStroke(); p.fill(...(col === EKC ? [184, 71, 0] : col || INKC)); p.text(s, x0, y);   // orange as text only: #b84700, 4,5:1 on light (B 1032)
    labels.push({ s, x0: OX + x0, y0: OY + y - 0.75 * size, x1: OX + x0 + tw, y1: OY + y + 0.25 * size });
  }
  function grect(x, y, w_, h, stops, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, x, y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w_, h, r); c.fill(); c.stroke(); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
