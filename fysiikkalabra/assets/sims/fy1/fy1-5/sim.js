// fy1-5 Tasainen liike ja (t,s)-kuvaaja: a car drives along a straight track at a constant speed and draws the (t,s) graph.
// Model: uniform motion, s = s0 + v t (constant v, no friction, no acceleration, the car starts at full speed). Controls:
// the starting position s0 (0…10 m), the speed v (0,5…5,0 m/s) and the clock t (0…10 s). Changing s0 or v restarts the run.
// The student reads positions off the track and the graph; the sim shows s and the distance travelled Δs = s − s0, never a
// ratio, so the pattern (s/t constant only when s0 = 0; Δs/t = v always) is for the student to find.
// Time: the slider "Hetki t" scrubs 0…10 s; the main button plays it in simulated time (dt·speed), so "Toistonopeus"
// changes only the pace. The graph is drawn for the times visited so far (tmax); dots mark whole seconds. Once t = 6 s has
// been visited, the slope triangle between t = 2 s and t = 6 s shows Δs / Δt = v on the graph.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode, 600×400.
new p5((p) => {
  const T = 10, SMAX = 60;                                               // run time (s), visible track and graph range (m)
  const VEL = [25, 113, 194];                                            // blue = velocity (the velocity arrow), as in every figure
  const COL = [232, 118, 28];                                            // orange = the car, on the track, the arrow and the graph
  const LANE = { y: 72, h: 48, x0: 36, x1: 496 };                        // road
  const RULER_Y = 144;
  const G = { x0: 74, x1: 520, y0: 350, y1: 216 };                       // graph box: t 0…10, s 0…60
  let btn, sS0, lS0, sV, lV, sT, lT, selSp, readout;
  let tau = 0, tmax = 0, running = false, k = 1, labels = [];

  const X = (s) => LANE.x0 + s / SMAX * (LANE.x1 - LANE.x0);             // track pixel of position s
  const GX = (t) => G.x0 + t / T * (G.x1 - G.x0), GY = (s) => G.y0 - s / SMAX * (G.y0 - G.y1);

  const restart = () => { tau = 0; tmax = 0; running = false; sT.value(0); };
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
    const slider = (min, max, val, step) => {
      const label = p.createElement('label').parent(controls);
      const span = p.createSpan('').parent(label).style('white-space', 'nowrap');
      return [p.createSlider(min, max, val, step).parent(label), span];
    };
    [sS0, lS0] = slider(0, 10, 0, 1);                                     // starting position s0 (m)
    [sV, lV] = slider(0.5, 5, 2, 0.5);                                    // speed v (m/s)
    [sT, lT] = slider(0, T, 0, 0.5);                                      // the clock t (s)
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus_toisto')).parent(lv); selSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    selSp.selected('1');                                                  // pace only; every quantity follows simulated time
    for (const e of [sS0.elt, sV.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    const scrub = () => { running = false; toTime(sT.value()); };         // the student drags the clock: playback stops
    sT.elt.addEventListener('input', scrub); sT.elt.addEventListener('change', scrub);
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { s0: { input: sS0.elt, unit: 'm' }, v: { input: sV.elt, unit: 'm/s' }, t: { input: sT.elt, unit: 's' } },
      reset: () => { sS0.value(0); sV.value(2); selSp.selected('1'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const s0 = Number(sS0.value()), v = Number(sV.value()), speed = Number(selSp.value());
    if (running) { toTime(tau + Math.min(p.deltaTime, 100) / 1000 * speed); sT.value(tau); if (tau >= T) running = false; }
    const pos = (t) => s0 + v * t;                                        // the model: s = s0 + v t
    const s = pos(tau), ds = v * tau;
    lS0.html(__('alkupaikka', {s0: tx(s0, 0)})); lV.html(__('kappaleen_nopeus', {v: tx(v, 1)})); lT.html(__('hetki', {t: tx(tau, 1)}));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const tri = tmax >= 6 - 1e-9;                                         // the slope triangle needs the graph up to 6 s
    readout.html(__('hetki_paikka', {t: tx(tau, 1), s: tx(s, 1)}) + __('matka_alusta', {ds: tx(ds, 1)}) +
      (tri ? __('kulmakerroin', {ds: tx(pos(6) - pos(2), 1), v: tx(v, 1)}) : ''));
    window.simState = { s0, v, t: tau, s, ds, tmax, running, speed, labels: null };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const ts = (x) => Math.round(x * k), fh = ts(11);
    labels = [];
    p.background(250);
    track(s0, v, pos, ts, fh);
    graph(s0, v, pos, tri, fh);
    window.simState.labels = labels;
  };

  // --- the track: sky with sun, clouds and two ranges of hills, trees, the road in depth (far edge, centre dashes, near edge,
  // kerb) with a marker post every 10 m, start flag, ruler, stroboscopic marks, the car with its shadow and velocity arrow.
  // Drawing only: every position is X(s) as before. ---
  function track(s0, v, pos, ts, fh) {
    const c = p.drawingContext, HZ = LANE.y - 6;                          // the horizon
    grect(0, 0, 600, HZ, [[150, 200, 245], [206, 230, 251], [240, 248, 255]], false, 0);
    // the sun and its glow
    c.save(); const sg = c.createRadialGradient(532, 24, 2, 532, 24, 62); sg.addColorStop(0, 'rgba(255,246,200,0.95)'); sg.addColorStop(0.16, 'rgba(255,236,170,0.75)'); sg.addColorStop(1, 'rgba(255,236,170,0)');
    c.fillStyle = sg; c.fillRect(440, 0, 160, HZ); c.restore();
    p.noStroke(); p.fill(255, 244, 196); p.circle(532, 24, 20);
    // clouds: a flat base and three lobes each
    for (const [x, y, q] of [[84, 22, 1], [298, 14, 1.25], [424, 34, 0.8]]) {
      p.fill(255, 255, 255, 215);
      p.ellipse(x, y, 54 * q, 13 * q); p.ellipse(x - 12 * q, y - 5 * q, 24 * q, 15 * q); p.ellipse(x + 5 * q, y - 8 * q, 30 * q, 19 * q); p.ellipse(x + 20 * q, y - 3 * q, 22 * q, 12 * q);
    }
    // two ranges of hills, paler far away
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(0, HZ + 1);
      for (let x = 0; x <= 600; x += 12) p.vertex(x, base - a1 * Math.sin(x * f1 + ph) - a2 * Math.sin(x * f2 + 2 * ph)); p.vertex(600, HZ + 1); p.endShape(p.CLOSE); };
    hills([168, 196, 226], HZ - 18, 9, 0.012, 4, 0.031, 0.5); hills([136, 176, 168], HZ - 8, 6, 0.017, 3, 0.043, 2.1);
    // the ground from the horizon down, fading into the page below; the road lies on it
    grect(0, HZ, 600, RULER_Y - 8 - HZ, [[176, 196, 150], [214, 214, 180], [236, 230, 212], [250, 250, 250]], false, 0);
    // trees beyond the road: trunk, shadow and a two-tone crown
    for (const [x, q] of [[18, 1], [150, 0.85], [262, 1.05], [382, 0.9], [470, 1], [578, 1.1]]) {
      const by = LANE.y - 3; p.noStroke(); p.fill(0, 0, 0, 30); p.ellipse(x + 5 * q, by, 20 * q, 4);
      p.fill(122, 92, 62); p.rect(x - 1.5, by - 12 * q, 3, 12 * q);
      p.fill(62, 140, 84); p.circle(x, by - 18 * q, 19 * q); p.fill(92, 168, 104); p.circle(x - 3 * q, by - 21 * q, 11 * q);
    }
    // the road: a kerb face under the near edge gives it thickness; the surface is lighter far away
    const rx = LANE.x0 - 8, rw = LANE.x1 - LANE.x0 + 16;
    grect(rx, LANE.y + 5, rw, LANE.h + 2, [[52, 56, 64], [36, 39, 46]], false, 5);
    grect(rx, LANE.y, rw, LANE.h, [[122, 126, 134], [84, 88, 96], [70, 74, 82]], false, 4);
    p.stroke(255, 255, 255, 120); p.strokeWeight(1); p.line(LANE.x0 - 4, LANE.y + 3, LANE.x1 + 4, LANE.y + 3);   // far edge line
    p.stroke(255, 255, 255, 170); p.strokeWeight(2); p.line(LANE.x0 - 4, LANE.y + LANE.h - 4, LANE.x1 + 4, LANE.y + LANE.h - 4);   // near edge line
    p.stroke(255, 255, 255, 140); p.strokeWeight(2); c.setLineDash([12, 10]); p.line(LANE.x0, LANE.y + 20, LANE.x1, LANE.y + 20); c.setLineDash([]);
    // a marker post every 10 m on the far verge, above the ruler's numbers
    for (let m = 0; m <= SMAX; m += 10) { const px = X(m); p.noStroke(); p.fill(0, 0, 0, 40); p.ellipse(px + 2, LANE.y - 1, 7, 2.5);
      p.fill(246, 246, 246); p.rect(px - 1.5, LANE.y - 11, 3, 10, 1); p.fill(...COL); p.rect(px - 1.5, LANE.y - 9, 3, 2.5); }
    // stroboscopic marks: where the car was at every whole second visited so far (a soft glow under each)
    p.strokeCap(p.ROUND);
    for (let t = 0; t <= Math.min(T, Math.floor(tmax + 1e-9)); t++) { const px = X(pos(t));
      p.stroke(...COL, 60); p.strokeWeight(6); p.line(px, LANE.y + 7, px, LANE.y + 15); p.stroke(255, 170, 80); p.strokeWeight(2); p.line(px, LANE.y + 6, px, LANE.y + 16); }
    // start flag at s0: pole with a foot and a green pennant
    const fx = X(s0);
    p.noStroke(); p.fill(0, 0, 0, 45); p.ellipse(fx + 2, LANE.y + 2, 10, 3);
    p.stroke(40); p.strokeWeight(2); p.line(fx, LANE.y - 28, fx, LANE.y + 2);
    c.save(); const fg = c.createLinearGradient(fx, 0, fx + 16, 0); fg.addColorStop(0, 'rgb(54,158,76)'); fg.addColorStop(1, 'rgb(36,120,54)');
    c.fillStyle = fg; c.beginPath(); c.moveTo(fx + 1, LANE.y - 28); c.lineTo(fx + 17, LANE.y - 21); c.lineTo(fx + 1, LANE.y - 14); c.closePath(); c.fill(); c.restore();
    const cx = X(pos(tau)), wy = LANE.y + 33;                             // car centre, wheel-axle height
    if (running) {                                                        // speed streaks while the car is driving: the longer, the faster
      p.strokeWeight(2);
      for (const [dy, f] of [[-17, 0.8], [-11, 1], [-5, 0.65], [1, 0.9]]) { p.stroke(255, 255, 255, 150 * f); p.line(cx - 36, wy + dy, cx - 36 - v * 7 * f, wy + dy); }
    }
    carShape(cx, wy, v * tau * (LANE.x1 - LANE.x0) / SMAX / 9);           // the wheels roll without slipping (radius 9 px)
    arrow(cx, LANE.y - 4, cx + v * 11, LANE.y - 4);
    // ruler
    p.strokeCap(p.SQUARE);
    p.stroke(60); p.strokeWeight(1.5); p.line(X(0), RULER_Y, X(SMAX), RULER_Y);
    for (let m = 0; m <= SMAX; m += 5) { p.strokeWeight(m % 10 === 0 ? 1.5 : 1); p.line(X(m), RULER_Y, X(m), RULER_Y + (m % 10 === 0 ? 7 : 4)); }
    p.strokeCap(p.ROUND);
    for (let m = 0; m <= SMAX; m += 10) lab(`$${m}$`, X(m), RULER_Y + 8 + fh, 'c', fh);
    lab('$s\\ (\\text{m})$', X(SMAX) + ts(16), RULER_Y + 8 + fh, 'l', fh);
  }

  // the car (it faces +s): a soft shadow on the road, a shaded body with a highlight, glass, lamps and two alloy wheels
  // (tyre, rim, five spokes, hub) that turn with the distance driven; cx is the car's middle, wy the height of the axles
  function carShape(cx, wy, rot) {
    const c = p.drawingContext, rgb = (q) => `rgb(${q.map((u) => Math.max(0, Math.min(255, Math.round(u)))).join(',')})`;
    c.save(); c.translate(cx, wy + 10); c.scale(1, 0.16); const sh = c.createRadialGradient(0, 0, 2, 0, 0, 42); sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = sh; c.beginPath(); c.arc(0, 0, 42, 0, 2 * Math.PI); c.fill(); c.restore();
    c.save(); c.translate(cx, wy);
    // body: bonnet, windscreen, roof, rear
    const body = new Path2D('M -33 2 L -33 -9 Q -33 -14 -27 -15 L -19 -16 Q -13 -29 -2 -29 L 6 -29 Q 14 -29 21 -16 L 30 -14 Q 34 -13 34 -7 L 34 2 Z');
    const bg = c.createLinearGradient(0, -29, 0, 2); bg.addColorStop(0, rgb(COL.map((q) => q + 70))); bg.addColorStop(0.45, rgb(COL)); bg.addColorStop(1, rgb(COL.map((q) => q * 0.7)));
    c.fillStyle = bg; c.strokeStyle = 'rgba(0,0,0,0.45)'; c.lineWidth = 1; c.lineJoin = 'round'; c.fill(body); c.stroke(body);
    // windows with a glint
    const gg = c.createLinearGradient(0, -27, 0, -15); gg.addColorStop(0, 'rgb(240,248,255)'); gg.addColorStop(1, 'rgb(150,190,226)');
    c.fillStyle = gg; c.strokeStyle = 'rgba(0,0,0,0.35)';
    for (const w of ['M -16 -16 Q -11 -26 -3 -26 L -3 -16 Z', 'M 0 -26 L 5 -26 Q 12 -26 17 -16 L 0 -16 Z']) { const q = new Path2D(w); c.fill(q); c.stroke(q); }
    c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(-12, -18); c.lineTo(-8, -24); c.moveTo(4, -18); c.lineTo(8, -24); c.stroke();
    // highlight along the shoulder, sill, door line, lamps
    c.strokeStyle = 'rgba(255,255,255,0.5)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(-29, -12); c.lineTo(30, -11); c.stroke();
    c.strokeStyle = 'rgba(0,0,0,0.28)'; c.lineWidth = 1; c.beginPath(); c.moveTo(-1.5, -15); c.lineTo(-1.5, 0); c.moveTo(-31, -1); c.lineTo(32, -1); c.stroke();
    c.fillStyle = 'rgb(255,246,204)'; c.beginPath(); c.roundRect(30, -11, 4, 5, 1.5); c.fill();
    c.fillStyle = 'rgb(201,42,42)'; c.beginPath(); c.roundRect(-33.5, -11, 3, 5, 1.2); c.fill();
    // wheels in their arches
    for (const wx of [-19, 19]) {
      c.fillStyle = 'rgb(30,32,36)'; c.beginPath(); c.arc(wx, 0, 11.5, Math.PI, 0); c.fill();                      // arch
      c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(12,12,14)'; c.lineWidth = 1; c.beginPath(); c.arc(wx, 0, 9, 0, 2 * Math.PI); c.fill(); c.stroke();
      const rg = c.createRadialGradient(wx - 1.5, -1.5, 0.5, wx, 0, 6); rg.addColorStop(0, 'rgb(236,240,244)'); rg.addColorStop(1, 'rgb(150,160,172)');
      c.fillStyle = rg; c.beginPath(); c.arc(wx, 0, 5.8, 0, 2 * Math.PI); c.fill();
      c.strokeStyle = 'rgb(70,78,88)'; c.lineWidth = 1.4; c.beginPath();
      for (let i = 0; i < 5; i++) { const a = rot + i * 1.2566; c.moveTo(wx, 0); c.lineTo(wx + 5.4 * Math.cos(a), 5.4 * Math.sin(a)); } c.stroke();
      c.fillStyle = 'rgb(52,58,66)'; c.beginPath(); c.arc(wx, 0, 1.8, 0, 2 * Math.PI); c.fill();
    }
    c.restore();
  }
  function arrow(x1, y1, x2, y2) {
    p.stroke(255, 255, 255, 220); p.strokeWeight(6); p.line(x1, y1, x2, y2);
    p.stroke(...VEL); p.strokeWeight(3.5); p.line(x1, y1, x2, y2);
    const a = Math.atan2(y2 - y1, x2 - x1), L = 8;
    p.fill(...VEL); p.stroke(255, 255, 255, 220); p.strokeWeight(1.5);
    p.triangle(x2 + 3 * Math.cos(a), y2 + 3 * Math.sin(a), x2 - L * Math.cos(a - 0.5), y2 - L * Math.sin(a - 0.5), x2 - L * Math.cos(a + 0.5), y2 - L * Math.sin(a + 0.5));
  }

  // --- the (t,s) graph: a white card, gridlines, the line drawn so far, whole-second dots, slope triangle, the present moment ---
  function graph(s0, v, pos, tri, fh) {
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(8, 187, 584, 208, 10); }
    p.noStroke(); p.fill(255); p.rect(8, 186, 584, 208, 10);
    p.stroke(228); p.strokeWeight(1);
    for (let t = 1; t <= T; t++) p.line(GX(t), G.y0, GX(t), G.y1);
    for (let m = 10; m <= SMAX; m += 10) p.line(G.x0, GY(m), G.x1, GY(m));
    if (tri) {                                                            // the slope triangle's area, faintly tinted
      p.noStroke(); p.fill(...COL, 26); p.triangle(GX(2), GY(pos(2)), GX(2), GY(pos(6)), GX(6), GY(pos(6)));
    }
    p.noFill(); p.strokeJoin(p.ROUND);
    if (tmax > 0) { p.stroke(...COL, 46); p.strokeWeight(9); p.line(GX(0), GY(pos(0)), GX(tmax), GY(pos(tmax))); }   // soft glow under the line
    p.stroke(...COL); p.strokeWeight(3.2);
    if (tmax > 0) { p.beginShape(); for (let t = 0; t < tmax - 1e-9; t += 0.1) p.vertex(GX(t), GY(pos(t))); p.vertex(GX(tmax), GY(pos(tmax))); p.endShape(); }
    p.stroke(255); p.strokeWeight(1.5); p.fill(...COL);
    for (let t = 0; t <= Math.min(T, Math.floor(tmax + 1e-9)); t++) p.circle(GX(t), GY(pos(t)), 8);
    if (tri) {                                                            // slope triangle: right angle above the line, t = 2 s … 6 s
      const xa = GX(2), xb = GX(6), ya = GY(pos(2)), yb = GY(pos(6));
      p.stroke(40); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 4]); p.noFill();
      p.line(xa, ya, xa, yb); p.line(xa, yb, xb, yb); p.drawingContext.setLineDash([]);
      lab('$\\Delta t$', (xa + xb) / 2, yb - 6, 'c', fh);
      lab('$\\Delta s$', xa - 8, ya - yb > 2.2 * fh ? (ya + yb) / 2 + fh * 0.36 : yb - 4, 'r', fh);
    }
    // the present moment: a dashed vertical line and a ring on the line
    p.stroke(90); p.strokeWeight(1.2); p.drawingContext.setLineDash([5, 5]); p.line(GX(tau), G.y0, GX(tau), G.y1); p.drawingContext.setLineDash([]);
    p.noStroke(); p.fill(...COL, 50); p.circle(GX(tau), GY(pos(tau)), 24);                                // halo: this is now
    if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...COL, 150 * (1 - q)); p.strokeWeight(2); p.circle(GX(tau), GY(pos(tau)), 14 + 26 * q); }   // a ring spreads from it while the clock runs
    p.fill(255); p.stroke(...COL); p.strokeWeight(3); p.circle(GX(tau), GY(pos(tau)), 12);
    if (s0 > 0) { p.fill(255); p.stroke(43, 138, 62); p.strokeWeight(3); p.circle(G.x0, GY(s0), 12); }   // the starting position on the s axis
    // axes
    p.stroke(60); p.strokeWeight(1.5); p.noFill(); p.line(G.x0, G.y0, G.x1 + 8, G.y0); p.line(G.x0, G.y0, G.x0, G.y1 - 8);
    p.noStroke(); p.fill(60);
    p.triangle(G.x1 + 14, G.y0, G.x1 + 6, G.y0 - 4, G.x1 + 6, G.y0 + 4); p.triangle(G.x0, G.y1 - 14, G.x0 - 4, G.y1 - 6, G.x0 + 4, G.y1 - 6);
    for (let t = 0; t <= T; t += 2) lab(`$${t}$`, GX(t), G.y0 + 4 + fh, 'c', fh);
    for (let m = 10; m <= SMAX; m += 10) lab(`$${m}$`, G.x0 - 8, GY(m) + fh * 0.36, 'r', fh);
    lab('$t\\ (\\text{s})$', G.x1 + 24, G.y0 + 4 + fh, 'l', fh);
    lab('$s\\ (\\text{m})$', G.x0 + 10, G.y1 + 4 + fh, 'l', fh);   // axis title inside the plot's top-left corner, clear of the tick numbers
  }

  // every canvas text: its ink box is pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), `rgb(${s.map((q) => Math.min(255, Math.round(q))).join(',')})`));
    c.fillStyle = g; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  const tx = (x, d) => x.toFixed(d).replace('.', '{,}');                  // Finnish decimal comma inside LaTeX
});
