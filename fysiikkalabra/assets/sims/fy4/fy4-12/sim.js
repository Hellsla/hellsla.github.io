// fy4-12 Kahden kappaleen liike: kohtaaminen ja ohitus: a car (A) and a cyclist (B) on one straight road, their positions on
// one shared ruler (the x axis) and their (t,x) graphs in one coordinate system.
// Model: each body moves with a constant acceleration, x = x0 + v0 t + a t²/2, v = v0 + a t (a = 0 for a uniform motion);
// no friction, no air drag, bodies are points on the x axis (they pass through each other without touching).
// Five cases: 1 head-on, uniform; 2 chase, uniform; 3 the car starts from rest and catches the cyclist; 4 the cyclist
// ahead is faster, so they never meet; 5 a bus starts from rest in front of a runner, which gives two meetings.
// Colours (teacher 2026-10-29): velocity arrows blue, acceleration arrows orange, never a body's colour; body A green, body B brown.
// Time: the slider "Hetki t" scrubs 0…12 s; the main button plays it in simulated time (dt·speed), so the speed select
// changes only the pace. The graph is drawn for the times visited so far (tmax); a ring marks each meeting once it is reached.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const T = 12;                                                          // run time (s)
  const CASES = {                                                        // A: the car, B: the cyclist; x0 (m), v0 (m/s), a (m/s²)
    '1': { A: { x0: 10, v0: 4, a: 0 }, B: { x0: 70, v0: -2, a: 0 }, xmin: -5, xmax: 85, tick: 20 },
    '2': { A: { x0: 0, v0: 7, a: 0 }, B: { x0: 20, v0: 3, a: 0 }, xmin: -5, xmax: 105, tick: 20 },
    '3': { A: { x0: 0, v0: 0, a: 2 }, B: { x0: 16, v0: 6, a: 0 }, xmin: -5, xmax: 155, tick: 30 },
    '4': { A: { x0: 0, v0: 3, a: 0 }, B: { x0: 20, v0: 5, a: 0 }, xmin: -5, xmax: 85, tick: 20 },
    '5': { A: { x0: 0, v0: 0, a: 1 }, B: { x0: -5, v0: 4, a: 0 }, xmin: -10, xmax: 85, tick: 20 },
  };
  const COL = { A: [43, 138, 62], B: [138, 95, 34] }, BLUE = [25, 113, 194], ORANGE = [232, 89, 12], INKC = [31, 41, 51];
  // Two layouts (NOTES.md §4 "Readable on a phone"): 600×400 side by side on a wide screen; on a phone (#sim-root narrower
  // than 500 px) the canvas is 600×575, the road and the (t,x) graph each at the full width, one under the other.
  const WIDE = { lane: { x0: 24, x1: 520, yA: 8, yB: 122, h: 56 }, ruler: 84, g: { x0: 78, x1: 470, y0: 356, y1: 204 }, H: 400 };
  const NARROW = { lane: { x0: 24, x1: 505, yA: 8, yB: 126, h: 56 }, ruler: 84, g: { x0: 62, x1: 490, y0: 476, y1: 252 }, H: 575 };
  let LANE = WIDE.lane, RULER_Y = WIDE.ruler, G = WIDE.g, narrow = false, CH = 400;   // road lanes, ruler row, graph box (t 0…12, x xmin…xmax), layout, canvas height
  let btn, sl, lSl, selCase, selSp, readout;
  let fixing = false, curH = 400, tau = 0, tmax = 0, running = false, k = 1, K = 1, labels = [];   // k: canvas px per CSS px; K: stroke/marker scale on a narrow screen

  // --- the physics: position and velocity of a body at time t ---
  const pos = (c, t) => c.x0 + c.v0 * t + 0.5 * c.a * t * t;
  const vel = (c, t) => c.v0 + c.a * t;
  const meetings = (cs) => {                                             // the times 0 < t ≤ T with x_A = x_B: a t²/2 + b t + c = 0
    const q = 0.5 * (cs.A.a - cs.B.a), b = cs.A.v0 - cs.B.v0, c = cs.A.x0 - cs.B.x0, out = [];
    if (Math.abs(q) < 1e-12) { if (Math.abs(b) > 1e-12) out.push(-c / b); }
    else { const d = b * b - 4 * q * c; if (d >= 0) { out.push((-b - Math.sqrt(d)) / (2 * q), (-b + Math.sqrt(d)) / (2 * q)); } }
    return out.filter((t) => t > 1e-9 && t <= T + 1e-9).sort((u, w) => u - w);
  };
  let cs = CASES['1'];
  const X = (x) => LANE.x0 + (x - cs.xmin) / (cs.xmax - cs.xmin) * (LANE.x1 - LANE.x0);
  const GX = (t) => G.x0 + t / T * (G.x1 - G.x0), GY = (x) => G.y0 - (x - cs.xmin) / (cs.xmax - cs.xmin) * (G.y0 - G.y1);

  const restart = () => { tau = 0; tmax = 0; running = false; sl.value(0); };
  const toTime = (t) => { tau = Math.min(T, Math.max(0, Number(t))); tmax = Math.max(tmax, tau); };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => {
      if (running) { running = false; return; }
      if (tau >= T) { tau = 0; tmax = 0; }                                // replay from the start
      running = true;
    });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const lc = p.createElement('label').parent(controls); p.createSpan(__('tapaus')).parent(lc); selCase = p.createSelect().parent(lc);
    selCase.option(__('1_kohtaaminen'), '1'); selCase.option(__('2_ohitus_tasaisesti'), '2'); selCase.option(__('3_auto_lahtee_levosta'), '3');
    selCase.option(__('4_ei_ohitusta'), '4'); selCase.option(__('5_juoksija_ja_bussi'), '5');
    const lt = p.createElement('label').parent(controls); lSl = p.createSpan('').parent(lt);
    sl = p.createSlider(0, T, 0, 0.5).parent(lt);
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus_toisto')).parent(lv); selSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    selSp.selected('1');                                                  // pace only; every quantity follows simulated time
    for (const e of [selCase.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    const scrub = () => { running = false; toTime(sl.value()); };         // the student drags the clock: playback stops
    sl.elt.addEventListener('input', scrub); sl.elt.addEventListener('change', scrub);
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { t: { input: sl.elt, unit: 's' }, tapaus: { input: selCase.elt, unit: '' } },
      reset: () => { selCase.selected('1'); selSp.selected('1'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const speed = Number(selSp.value()); cs = CASES[selCase.value()];
    if (running) { toTime(tau + Math.min(p.deltaTime, 100) / 1000 * speed); sl.value(tau); if (tau >= T) running = false; }
    const A = cs.A, B = cs.B, xA = pos(A, tau), xB = pos(B, tau), vA = vel(A, tau), vB = vel(B, tau), mt = meetings(cs);
    lSl.html(__('hetki', { tau: tx(tau, 1) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat_t', { tau: tx(tau, 1) }) +
      __('lukemat_a', { xa: tx(xA, 1), va: tx(vA, 1), aa: tx(A.a, 1) }) +
      __('lukemat_b', { xb: tx(xB, 1), vb: tx(vB, 1), ab: tx(B.a, 1) }) +
      __('lukemat_ero', { gap: tx(xB - xA, 1) }));
    window.simState = { tapaus: selCase.value(), t: tau, xA, xB, vA, vB, aA: A.a, aB: B.a, gap: xB - xA,
      meetings: mt.filter((m) => m <= tmax + 1e-9).length, tmax, running, speed, labels: null };

    narrow = document.getElementById('sim-root').clientWidth < 500;
    ({ lane: LANE, ruler: RULER_Y, g: G, H: CH } = narrow ? NARROW : WIDE);
    if (curH !== CH && !fixing) { fixing = true; setTimeout(() => { fixing = false; curH = CH; p.resizeCanvas(600, CH, true); p.redraw(); }, 0); }   // sim-embed.js keeps the 600 width and scales the box
    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    K = Math.min(k, 1.6);
    const ts = (x) => Math.round(x * k), fh = ts(14);                    // 14 CSS px labels at every width
    labels = [];
    p.background(250);
    track(A, B, ts, fh);
    graph(A, B, mt, ts, fh);
    window.simState.labels = labels;
  };

  // --- the road: two lanes above and below one shared ruler, vehicles with velocity (blue) and acceleration (orange) arrows.
  // Drawing only: every position is X(x) as before. The lanes lie on open ground that fades into the page; each has a
  // kerb face (thickness), a lighter far edge and the near dashes. ---
  function track(A, B, ts, fh) {
    const c = p.drawingContext;
    grect(0, 0, 600, 192, [[206, 228, 196], [222, 236, 208], [236, 242, 226], [250, 250, 250]], false, 0);
    p.noStroke();
    p.fill(255, 255, 255, 150); p.rect(LANE.x0 - 10, RULER_Y - 15, 600 - LANE.x0 + 10, 30 + fh, 6);   // a pale band under the ruler keeps its numbers clear
    for (const [y, col, cart, who] of [[LANE.yA, COL.A, A, 'A'], [LANE.yB, COL.B, B, 'B']]) {
      const rx = LANE.x0 - 6, rw = LANE.x1 - LANE.x0 + 12;
      grect(rx, y + 3, rw, LANE.h, [[52, 56, 64], [36, 39, 46]], false, 4);
      grect(rx, y, rw, LANE.h, [[118, 122, 130], [86, 90, 98], [70, 74, 82]], false, 4);
      p.strokeCap(p.SQUARE);
      p.stroke(255, 255, 255, 70); p.strokeWeight(1); p.line(LANE.x0 - 3, y + 1.5, LANE.x1 + 3, y + 1.5);
      p.stroke(255, 255, 255, 135); p.strokeWeight(1.5); c.setLineDash([8, 8]); p.line(LANE.x0, y + LANE.h - 3, LANE.x1, y + LANE.h - 3); c.setLineDash([]);
      p.strokeCap(p.ROUND);
      const x = pos(cart, tau), v = vel(cart, tau), cx = X(x), dir = v < 0 || (v === 0 && cart.v0 < 0) ? -1 : 1;
      const roll = (r) => (X(x) - X(0)) / r;                              // rolling without slipping on the picture's scale
      const draw = selCase.value() === '5' ? (who === 'A' ? [busShape, 5] : [runnerShape, 7]) : (who === 'A' ? [carShape, 5.5] : [cycleShape, 8]);
      draw[0](cx, y + LANE.h - 6, dir, col, roll(draw[1]));   // case 5 is a bus (A) and a runner (B)
      const vy = y + (draw[0] === runnerShape ? 5 : draw[0] === cycleShape ? 3 : 11);   // over the runner's and the cyclist's head
      if (Math.abs(v) > 0.05) arrow(cx, vy, cx + Math.sign(v) * (Math.abs(v) * 3.6), vy, BLUE);
      if (Math.abs(cart.a) > 0.05) arrow(cx, y + 25, cx + Math.sign(cart.a) * (Math.abs(cart.a) * 19), y + 25, ORANGE);
      // lane badge: the body's letter in its colour (a lit disc with a thin dark rim)
      c.save(); const bx = 11 * K, byy = y + 14, bg = c.createRadialGradient(bx - 3 * K, byy - 4 * K, 1, bx, byy, 9.5 * K);
      bg.addColorStop(0, rgb(col.map((q) => q + 38))); bg.addColorStop(0.7, rgb(col)); bg.addColorStop(1, rgb(col.map((q) => q * 0.82)));
      c.fillStyle = bg; c.strokeStyle = 'rgba(0,0,0,0.28)'; c.lineWidth = 1; c.beginPath(); c.arc(bx, byy, 9 * K, 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();
      lab(`$\\text{${who}}$`, 11 * K, y + 14 + fh * 0.36, 'c', fh, [255, 255, 255], true);
    }
    // the shared ruler (the x axis) with a marker for each body: A points down at it from above, B up at it from below
    p.strokeCap(p.SQUARE);
    p.stroke(60); p.strokeWeight(1.5); p.line(X(cs.xmin), RULER_Y, X(cs.xmax), RULER_Y);
    for (let m = 0; m <= cs.xmax; m += cs.tick / 2) { p.strokeWeight(m % cs.tick === 0 ? 1.5 : 1); p.line(X(m), RULER_Y, X(m), RULER_Y + (m % cs.tick === 0 ? 7 : 4)); }
    p.strokeCap(p.ROUND);
    for (let m = Math.ceil(cs.xmin / cs.tick) * cs.tick; m <= cs.xmax; m += cs.tick) lab(`$${m}$`, X(m), RULER_Y + 10 + fh, 'c', fh);
    lab('$x\\ (\\text{m})$', 598, RULER_Y + 10 + fh, 'r', fh);
    for (const [cart, col, d] of [[A, COL.A, -1], [B, COL.B, 1]]) {      // the same triangles as before, on a white edge
      const mx = X(pos(cart, tau)), tri = () => p.triangle(mx - 6, RULER_Y + d * 12, mx + 6, RULER_Y + d * 12, mx, RULER_Y + d);
      p.strokeJoin(p.ROUND); p.stroke(255, 255, 255, 230); p.strokeWeight(3); p.fill(255); tri(); p.noStroke(); p.fill(...col); tri();
    }
  }
  const shadow = (cx, cy, r) => { const c = p.drawingContext; c.save(); c.translate(cx, cy); c.scale(1, 0.2); const sh = c.createRadialGradient(0, 0, 2, 0, 0, r);
    sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sh; c.beginPath(); c.arc(0, 0, r, 0, 2 * Math.PI); c.fill(); c.restore(); };

  // a car: a soft shadow on the lane, a glossy body with a dark outline in its own hue, a glass cabin, a lamp at its front,
  // two wheels whose hub marks turn with the distance driven; dir mirrors it
  function carShape(cx, base, dir, col, rot) {
    const c = p.drawingContext, dark = rgb(col.map((q) => q * 0.48));
    shadow(cx, base + 1, 25);
    c.save(); c.translate(cx, base); c.scale(dir, 1); c.lineJoin = 'round'; c.lineCap = 'round';
    const gg = c.createLinearGradient(0, -26, 0, -17); gg.addColorStop(0, 'rgb(244,250,255)'); gg.addColorStop(1, 'rgb(160,198,232)');
    c.fillStyle = gg; c.strokeStyle = dark; c.lineWidth = 1.2; c.beginPath(); c.roundRect(-9, -26, 18, 9, [4, 4, 0, 0]); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(-5, -20); c.lineTo(-2, -24); c.stroke();
    const bg = c.createLinearGradient(0, -18, 0, -6); bg.addColorStop(0, rgb(col.map((q) => q + 70))); bg.addColorStop(0.45, rgb(col)); bg.addColorStop(1, rgb(col.map((q) => q * 0.72)));
    c.fillStyle = bg; c.strokeStyle = dark; c.lineWidth = 1.4; c.beginPath(); c.roundRect(-19, -18, 38, 12, 3.5); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.6)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(-15, -15); c.lineTo(13, -15); c.stroke();
    c.fillStyle = 'rgb(255,226,150)'; c.strokeStyle = dark; c.lineWidth = 0.8; c.beginPath(); c.roundRect(15.5, -15.5, 3, 4, 1); c.fill(); c.stroke();   // the front lamp
    for (const wx of [-11, 11]) {
      c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(10,10,12)'; c.lineWidth = 1; c.beginPath(); c.arc(wx, -5, 5.5, 0, 2 * Math.PI); c.fill(); c.stroke();
      const rg = c.createRadialGradient(wx - 1, -6, 0.3, wx, -5, 3.4); rg.addColorStop(0, 'rgb(255,255,255)'); rg.addColorStop(1, 'rgb(206,212,220)');
      c.fillStyle = rg; c.beginPath(); c.arc(wx, -5, 3.3, 0, 2 * Math.PI); c.fill();
      const a = rot * dir; c.strokeStyle = 'rgb(70,78,88)'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(wx - 2.6 * Math.cos(a), -5 - 2.6 * Math.sin(a)); c.lineTo(wx + 2.6 * Math.cos(a), -5 + 2.6 * Math.sin(a)); c.stroke();
    }
    c.restore();
  }
  // a cyclist: a soft shadow, two spoked wheels that turn with the distance, a frame in the body's colour, a rider with a
  // helmet whose leg follows the pedal
  function busShape(cx, base, dir, col, rot) {
    const c = p.drawingContext, dark = rgb(col.map((q) => q * 0.48));
    shadow(cx, base + 1, 29);
    c.save(); c.translate(cx, base); c.scale(dir, 1); c.lineJoin = 'round'; c.lineCap = 'round';
    const bg = c.createLinearGradient(0, -30, 0, -6); bg.addColorStop(0, rgb(col.map((q) => q + 70))); bg.addColorStop(0.45, rgb(col)); bg.addColorStop(1, rgb(col.map((q) => q * 0.72)));
    c.fillStyle = bg; c.strokeStyle = dark; c.lineWidth = 1.4; c.beginPath(); c.roundRect(-23, -30, 46, 24, [6, 6, 3, 3]); c.fill(); c.stroke();
    c.fillStyle = 'rgb(214,234,250)'; c.strokeStyle = dark; c.lineWidth = 0.9;
    for (const x of [-20, -11, -2, 7]) { c.beginPath(); c.roundRect(x, -26, 7.5, 9, 1.5); c.fill(); c.stroke(); }
    c.beginPath(); c.roundRect(16, -26, 6, 14, 1.5); c.fill(); c.stroke();                                                        // the windscreen and door
    c.fillStyle = 'rgb(255,226,150)'; c.beginPath(); c.roundRect(20, -10.5, 3, 3.5, 1); c.fill(); c.stroke();                      // the front lamp
    for (const wx of [-13, 13]) {
      c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(10,10,12)'; c.lineWidth = 1; c.beginPath(); c.arc(wx, -5, 5, 0, 2 * Math.PI); c.fill(); c.stroke();
      c.fillStyle = 'rgb(214,220,228)'; c.beginPath(); c.arc(wx, -5, 2.8, 0, 2 * Math.PI); c.fill();
      const a = rot * dir; c.strokeStyle = 'rgb(70,78,88)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(wx - 2.2 * Math.cos(a), -5 - 2.2 * Math.sin(a)); c.lineTo(wx + 2.2 * Math.cos(a), -5 + 2.2 * Math.sin(a)); c.stroke();
    }
    c.restore();
  }
  function runnerShape(cx, base, dir, col, rot) {
    const c = p.drawingContext, s = Math.sin(rot);                                    // the legs and arms swing with the distance run
    shadow(cx, base + 1, 13);
    c.save(); c.translate(cx, base); c.scale(dir, 1); c.lineJoin = 'round'; c.lineCap = 'round';
    const limb = (color, w, pts) => { c.strokeStyle = color; c.lineWidth = w; c.beginPath(); c.moveTo(pts[0], pts[1]); for (let i = 2; i < pts.length; i += 2) c.lineTo(pts[i], pts[i + 1]); c.stroke(); };
    limb('rgb(70,80,94)', 3, [0, -15, -6 * s - 2, -8, -9 * s - 4, -1]);                 // the far leg
    limb('rgb(70,80,94)', 2.2, [3, -26, -3 + 5 * s, -20, 3 * s, -17]);                  // the far arm
    limb(rgb(col), 6, [0, -15, 4, -28]);                                                // the body
    limb('rgb(52,60,72)', 3.4, [0, -15, 7 * s + 2, -9, 9 * s + 3, -1]);                 // the near leg
    limb(rgb(col.map((q) => q * 0.6)), 2.4, [3, -26, 9 - 5 * s, -21, 10 - 6 * s, -26]); // the near arm
    c.fillStyle = 'rgb(242,214,170)'; c.strokeStyle = 'rgba(0,0,0,0.35)'; c.lineWidth = 0.8; c.beginPath(); c.arc(6, -33.5, 4.2, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.restore();
  }
  function cycleShape(cx, base, dir, col, rot) {
    const c = p.drawingContext, a = rot * dir;
    shadow(cx, base + 1, 22);
    c.save(); c.translate(cx, base); c.scale(dir, 1); c.lineJoin = 'round'; c.lineCap = 'round';
    for (const wx of [-11, 11]) {
      c.strokeStyle = 'rgb(24,26,30)'; c.lineWidth = 2.2; c.beginPath(); c.arc(wx, -8, 8, 0, 2 * Math.PI); c.stroke();
      c.strokeStyle = 'rgba(214,220,228,0.9)'; c.lineWidth = 0.9;
      for (const q of [0, Math.PI / 3, 2 * Math.PI / 3]) { c.beginPath(); c.moveTo(wx - 6.8 * Math.cos(a + q), -8 - 6.8 * Math.sin(a + q)); c.lineTo(wx + 6.8 * Math.cos(a + q), -8 + 6.8 * Math.sin(a + q)); c.stroke(); }
      c.fillStyle = 'rgb(206,212,220)'; c.beginPath(); c.arc(wx, -8, 1.5, 0, 2 * Math.PI); c.fill();
    }
    const frame = () => { c.beginPath(); c.moveTo(-11, -8); c.lineTo(-2, -18); c.lineTo(8, -18); c.lineTo(11, -8); c.moveTo(-2, -18); c.lineTo(0, -8); c.lineTo(-11, -8); c.moveTo(8, -18); c.lineTo(7, -23); c.stroke(); };
    c.strokeStyle = rgb(col.map((q) => q * 0.5)); c.lineWidth = 3.6; frame(); c.strokeStyle = rgb(col.map((q) => q + 30)); c.lineWidth = 2.2; frame();
    const px = 3.2 * Math.cos(a), py = -8 + 3.2 * Math.sin(a);            // the pedal, and the leg from the hip to it
    c.strokeStyle = 'rgb(52,60,72)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-3, -20); c.lineTo(1.5 + px * 0.4, -13 + (py + 8) * 0.4); c.lineTo(px, py); c.stroke();
    c.strokeStyle = 'rgb(44,52,64)'; c.lineWidth = 4.4; c.beginPath(); c.moveTo(-3, -20); c.lineTo(4, -30); c.stroke();          // the rider's body
    c.strokeStyle = 'rgb(70,80,94)'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(3.4, -28.5); c.lineTo(7, -23); c.stroke();         // the arm to the handlebar
    c.fillStyle = 'rgb(242,214,170)'; c.strokeStyle = 'rgba(0,0,0,0.35)'; c.lineWidth = 0.8; c.beginPath(); c.arc(6, -34, 4, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.fillStyle = 'rgb(201,42,42)'; c.beginPath(); c.arc(6, -35, 4.6, Math.PI, 2 * Math.PI); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(255,255,255,0.7)'; c.lineWidth = 1; c.beginPath(); c.arc(6, -35, 3, 1.15 * Math.PI, 1.5 * Math.PI); c.stroke();
    c.restore();
  }
  // a vector: a straight shaft and a sharp filled head on a white edge; the tip marks the length (the head shrinks with a short vector)
  function arrow(x1, y1, x2, y2, col) {
    const c = p.drawingContext, d = Math.sign(x2 - x1) || 1, L = Math.abs(x2 - x1), hl = Math.min(11 * K, L * 0.7), hw = hl * 0.42, ink = rgb(col);
    c.save(); c.translate(x1, y1); c.scale(d, 1); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 6.5 * K; c.beginPath(); c.moveTo(-1.5, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3.5; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = ink; c.lineWidth = 3.5 * K; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = ink; c.fill();
    c.restore();
  }

  // --- the (t,x) graph: gridlines, the lines drawn so far, whole-second dots, the present moment, a ring at each meeting ---
  function graph(A, B, mt, ts, fh) {
    // on a phone the plot and its legend lie on a white card; its soft shadow is three pale outlines (no canvas blur)
    if (narrow) { p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(6, 198, 588, CH - 203, 10); } }
    p.noStroke(); p.fill(255); if (narrow) p.rect(6, 197, 588, CH - 203, 10); else p.rect(G.x0, G.y1, G.x1 - G.x0, G.y0 - G.y1);
    p.stroke(228); p.strokeWeight(1);
    for (let s = 2; s <= T; s += 2) p.line(GX(s), G.y0, GX(s), G.y1);
    for (let m = Math.ceil(cs.xmin / cs.tick) * cs.tick; m <= cs.xmax; m += cs.tick) p.line(G.x0, GY(m), G.x1, GY(m));
    p.stroke(150); p.strokeWeight(1.5 * K); p.line(G.x0, GY(0), G.x1, GY(0));            // x = 0
    const curve = (cart) => { p.beginShape(); for (let s = 0; s < tmax - 1e-9; s += 0.1) p.vertex(GX(s), GY(pos(cart, s))); p.vertex(GX(tmax), GY(pos(cart, tmax))); p.endShape(); };
    p.noFill(); p.strokeJoin(p.ROUND);
    if (tmax > 0) for (const [c, cart] of [[COL.A, A], [COL.B, B]]) { p.stroke(...c, 34); p.strokeWeight(9 * K); curve(cart); }   // a soft glow under each line
    for (const [c, cart] of [[COL.A, A], [COL.B, B]]) {
      p.noFill(); p.stroke(...c); p.strokeWeight(3.2 * K);
      if (tmax > 0) curve(cart);
      p.stroke(255); p.strokeWeight(1.5); p.fill(...c);
      for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { if (cart === A) p.circle(GX(s), GY(pos(cart, s)), 8 * K); else p.rect(GX(s) - 4 * K, GY(pos(cart, s)) - 4 * K, 8 * K, 8 * K, 1.5); }
    }
    // the present moment: a dashed vertical line and, on each line, a halo and a ring (a ring spreads from it while the clock runs)
    p.stroke(90); p.strokeWeight(1.2); p.drawingContext.setLineDash([5, 5]); p.line(GX(tau), G.y0, GX(tau), G.y1); p.drawingContext.setLineDash([]);
    for (const [c, cart] of [[COL.A, A], [COL.B, B]]) {
      const px = GX(tau), py = GY(pos(cart, tau));
      p.noStroke(); p.fill(...c, 46); p.circle(px, py, 24 * K);
      if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...c, 150 * (1 - q)); p.strokeWeight(2 * K); p.circle(px, py, (14 + 22 * q) * K); }
    }
    for (const [c, cart] of [[COL.A, A], [COL.B, B]]) { p.fill(255); p.stroke(...c); p.strokeWeight(3 * K); p.circle(GX(tau), GY(pos(cart, tau)), 12 * K); }
    // each meeting reached so far: a black ring where the two lines cross
    for (const m of mt) if (m <= tmax + 1e-9) { p.noFill(); p.stroke(255, 255, 255, 200); p.strokeWeight(5.5 * K); p.circle(GX(m), GY(pos(A, m)), 20 * K); p.stroke(...INKC); p.strokeWeight(2.5 * K); p.circle(GX(m), GY(pos(A, m)), 20 * K); }
    // axes (sharp heads, the tips where they were)
    p.strokeCap(p.SQUARE); p.stroke(60); p.strokeWeight(1.5 * K); p.noFill(); p.line(G.x0, G.y0, G.x1 + 8, G.y0); p.line(G.x0, G.y0, G.x0, G.y1 - 8); p.strokeCap(p.ROUND);
    p.noStroke(); p.fill(60);
    p.quad(G.x1 + 14, G.y0, G.x1 + 5, G.y0 - 4, G.x1 + 7, G.y0, G.x1 + 5, G.y0 + 4); p.quad(G.x0, G.y1 - 14, G.x0 - 4, G.y1 - 5, G.x0, G.y1 - 7, G.x0 + 4, G.y1 - 5);
    for (let s = 0; s <= T; s += 2) lab(`$${s}$`, GX(s), G.y0 + (narrow ? 10 : 4) + fh, 'c', fh);
    const ystep = Math.max(1, Math.ceil(1.3 * fh / ((G.y0 - G.y1) * cs.tick / (cs.xmax - cs.xmin))));   // thin the x ticks when 14 px labels would touch
    for (let m = Math.ceil(cs.xmin / cs.tick) * cs.tick, i = 0; m <= cs.xmax; m += cs.tick, i++) if (i % ystep === 0) lab(`$${m}$`, G.x0 - 8, GY(m) + fh * 0.36, 'r', fh);
    lab('$t\\ (\\text{s})$', G.x1 + (narrow ? 26 : 20), G.y0 + (narrow ? 10 : 4) + fh, 'l', fh);
    lab('$x\\ (\\text{m})$', G.x0 + 8, G.y1 - (narrow ? 16 : 10), 'l', fh);
    // legend: bodies (graph colours and markers) and the two arrows
    const ll = 24 * K, dy = ts(20);
    const slot = (i) => narrow ? [60 + i * 135, G.y0 + 10 + fh + 40] : [490, 208 + 4 * K + i * dy];   // a row under the graph on a phone, a column beside it otherwise
    let [lx, ly] = slot(0);
    p.stroke(...COL.A); p.strokeWeight(3.2 * K); p.line(lx, ly, lx + ll, ly); p.fill(...COL.A); p.stroke(255); p.strokeWeight(1.5); p.circle(lx + ll / 2, ly, 8 * K);
    [lx, ly] = slot(1);
    p.stroke(...COL.B); p.strokeWeight(3.2 * K); p.line(lx, ly, lx + ll, ly); p.fill(...COL.B); p.stroke(255); p.strokeWeight(1.5); p.rect(lx + ll / 2 - 4 * K, ly - 4 * K, 8 * K, 8 * K, 1.5);
    [lx, ly] = slot(2); arrow(lx, ly, lx + ll, ly, BLUE);
    [lx, ly] = slot(3); arrow(lx, ly, lx + ll, ly, ORANGE);
    [['$\\text{A}$', 0], ['$\\text{B}$', 1], ['$\\overline{v}$', 2], ['$\\overline{a}$', 3]].forEach(([s, i]) => { const [x, y] = slot(i); lab(s, x + ll + 10, y + fh * 0.36, 'l', fh); });
  }

  // every canvas text: drawn at its place, its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col, plain) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), `rgb(${s.map((v) => Math.min(255, Math.round(v))).join(',')})`));
    c.fillStyle = g; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  const rgb = (q) => `rgb(${q.map((u) => Math.max(0, Math.min(255, Math.round(u)))).join(',')})`;
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal"): a comma in Finnish, a point in English
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);
});
