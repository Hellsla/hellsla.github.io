// fy4-1 Paikka, nopeus ja tasainen liike kuvaajina: two carts on a straight track and the (t,x) graph their motion draws.
// Model: a cart moves with a constant velocity v (it starts at full speed, no friction, no acceleration), x = x₀ + v t.
// Case 4 is the exception: cart E drives out at v for 4 s, stands still for 2 s and returns at −v for 4 s, so it ends
// where it started (Δx = 0, path 16 m). The student reads positions off the track, the clock slider or the graph and
// finds the velocities from them: the velocities are not shown as numbers, only as arrows (direction and length).
// Time: the slider "Hetki t" scrubs 0…10 s; the main button plays it in simulated time (dt·speed), so the "Nopeus (toisto)"
// select changes only the pace. The graph is drawn for the times visited so far (tmax), dots mark whole seconds.
// Colour carries meaning: orange = cart A, blue = the other cart, in the track, the arrows, the graph and the legend.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const T = 10, XMIN = -5, XMAX = 45;                                    // run time (s), visible x range (m)
  const CASES = {                                                        // cart A is the same in every case
    '1': { name: 'B', B: { x0: 0, v: 4 } },
    '2': { name: 'C', B: { x0: 20, v: 2 } },
    '3': { name: 'D', B: { x0: 30, v: -3 } },
    '4': { name: 'E', B: { x0: 0, v: 2, back: true } },
  };
  const CART_A = { x0: 0, v: 2 };
  const COL = { A: [232, 118, 28], B: [38, 110, 214] };
  const LANE = { y: [34, 78], h: 40, x0: 30, x1: 570 };                  // road lanes of A and the other cart
  const RULER_Y = 126;
  const G = { x0: 74, x1: 520, y0: 350, y1: 190 };                       // graph box: t 0…10, x −5…45
  let btn, sl, lSl, selCase, lCase, selSp, readout;
  let tau = 0, tmax = 0, running = false, k = 1, labels = [];

  // --- the physics: position, velocity and path of a cart at time t ---
  const vel = (c, t) => (c.back ? (t < 4 ? c.v : t < 6 ? 0 : -c.v) : c.v);
  const pos = (c, t) => (c.back ? (t < 4 ? c.x0 + c.v * t : t < 6 ? c.x0 + 4 * c.v : c.x0 + 4 * c.v - c.v * (t - 6)) : c.x0 + c.v * t);
  const path = (c, t) => (c.back ? (t < 4 ? c.v * t : t < 6 ? 4 * c.v : 4 * c.v + c.v * (t - 6)) : Math.abs(c.v) * t);
  const X = (x) => LANE.x0 + (x - XMIN) / (XMAX - XMIN) * (LANE.x1 - LANE.x0);          // track pixel of position x
  const GX = (t) => G.x0 + t / T * (G.x1 - G.x0), GY = (x) => G.y0 - (x - XMIN) / (XMAX - XMIN) * (G.y0 - G.y1);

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
    lCase = p.createElement('label').parent(controls); p.createSpan(__('tapaus')).parent(lCase); selCase = p.createSelect().parent(lCase);
    selCase.option(__('1_sama_lahtopaikka'), '1'); selCase.option(__('2_eri_lahtopaikka'), '2');
    selCase.option(__('3_vastakkaiset_suunnat'), '3'); selCase.option(__('4_edestakainen_liike'), '4');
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
    const speed = Number(selSp.value()), cs = CASES[selCase.value()], B = cs.B;
    if (running) { toTime(tau + Math.min(p.deltaTime, 100) / 1000 * speed); sl.value(tau); if (tau >= T) running = false; }
    const xA = pos(CART_A, tau), xB = pos(B, tau), sA = path(CART_A, tau), sB = path(B, tau);
    lSl.html(__(`hetki`, {tau: tx(tau, 1)}));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__(`paikka_matka`, {tau: tx(tau, 1), xa: tx(xA, 1), sa: tx(sA, 1)}) +
      __(`paikka_matka_2`, {cs: cs.name, xb: tx(xB, 1), sb: tx(sB, 1)}));
    window.simState = { tapaus: selCase.value(), t: tau, xA, x2: xB, sA, s2: sB, vA: vel(CART_A, tau), v2: vel(B, tau), tmax, running, speed, labels: null };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const ts = (x) => Math.round(x * k), fh = ts(11);
    labels = [];
    p.background(250);
    track(CART_A, B, cs.name, ts, fh);
    graph(CART_A, B, cs.name, ts, fh);
    window.simState.labels = labels;
  };

  // --- the track: sky with clouds and far hills, the ground, two lanes in depth (kerb face, far edge, near dashes), ruler,
  // stroboscopic marks, carts with shadow and velocity arrows. Drawing only: every position is X(x) as before. ---
  function track(A, B, name, ts, fh) {
    const c = p.drawingContext, HZ = LANE.y[0] - 8;                       // the horizon
    grect(0, 0, 600, HZ, [[150, 200, 245], [206, 230, 251], [240, 248, 255]], false, 0);
    p.noStroke();
    for (const [x, y, q] of [[96, 13, 0.5], [318, 12, 0.6], [486, 14, 0.45]]) {   // clouds: a flat base and three lobes each
      p.fill(255, 255, 255, 215);
      p.ellipse(x, y, 54 * q, 13 * q); p.ellipse(x - 12 * q, y - 5 * q, 24 * q, 15 * q); p.ellipse(x + 5 * q, y - 8 * q, 30 * q, 19 * q); p.ellipse(x + 20 * q, y - 3 * q, 22 * q, 12 * q);
    }
    // two ranges of hills, paler far away
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(0, HZ + 1);
      for (let x = 0; x <= 600; x += 12) p.vertex(x, base - a1 * Math.sin(x * f1 + ph) - a2 * Math.sin(x * f2 + 2 * ph)); p.vertex(600, HZ + 1); p.endShape(p.CLOSE); };
    hills([168, 196, 226], HZ - 7, 4, 0.012, 2, 0.031, 0.5); hills([136, 176, 168], HZ - 3, 3, 0.017, 1.5, 0.043, 2.1);
    // the ground from the horizon down, fading into the page below; the lanes lie on it
    grect(0, HZ, 600, RULER_Y - 4 - HZ, [[176, 196, 150], [206, 210, 172], [226, 224, 198], [250, 250, 250]], false, 0);
    for (const [i, col, cart, letter] of [[0, COL.A, A, 'A'], [1, COL.B, B, name]]) {
      const ly = LANE.y[i], rx = LANE.x0 - 6, rw = LANE.x1 - LANE.x0 + 12;
      // the lane: a kerb face under the near edge gives it thickness; the surface is lighter far away
      grect(rx, ly + 3, rw, LANE.h, [[52, 56, 64], [36, 39, 46]], false, 4);
      grect(rx, ly, rw, LANE.h, [[118, 122, 130], [86, 90, 98], [70, 74, 82]], false, 4);
      p.strokeCap(p.SQUARE);
      p.stroke(255, 255, 255, 70); p.strokeWeight(1); p.line(LANE.x0 - 3, ly + 1.5, LANE.x1 + 3, ly + 1.5);   // far edge line
      p.stroke(255, 255, 255, 135); p.strokeWeight(1.5); c.setLineDash([8, 8]); p.line(LANE.x0, ly + LANE.h - 4, LANE.x1, ly + LANE.h - 4); c.setLineDash([]);
      // stroboscopic marks: where the cart was at every whole second visited so far (a soft glow under each)
      p.strokeCap(p.ROUND);
      for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { const px = X(pos(cart, s));
        p.stroke(...col, 70); p.strokeWeight(6); p.line(px, ly + 4, px, ly + 10); p.stroke(...col.map((q) => Math.min(255, q + 40))); p.strokeWeight(2); p.line(px, ly + 3, px, ly + 11); }
      const cx = X(pos(cart, tau)), v = vel(cart, tau);
      if (running && v !== 0) {                                           // speed streaks behind a moving cart: the longer, the faster
        const d = Math.sign(v); p.strokeWeight(1.5);
        for (const [dy, f] of [[-7, 0.75], [-3, 1], [1, 0.6]]) { p.stroke(255, 255, 255, 150 * f); p.line(cx - d * 21, ly + 28 + dy, cx - d * (21 + Math.abs(v) * 5 * f), ly + 28 + dy); }
      }
      cartShape(cx, ly + 28, col, pos(cart, tau) * (LANE.x1 - LANE.x0) / (XMAX - XMIN) / 5.5);   // the wheels roll without slipping (radius 5,5 px)
      if (v !== 0) arrow(cx, ly + 14, cx + v * 14, ly + 14, col);
      // lane badge on the left: the cart's letter in its colour (a lit disc with a thin dark rim)
      c.save(); const bg = c.createRadialGradient(14 - 4, ly + LANE.h / 2 - 5, 1, 14, ly + LANE.h / 2, 13);
      bg.addColorStop(0, rgb(col.map((q) => q + 38))); bg.addColorStop(0.7, rgb(col)); bg.addColorStop(1, rgb(col.map((q) => q * 0.82)));
      c.fillStyle = bg; c.strokeStyle = 'rgba(0,0,0,0.28)'; c.lineWidth = 1; c.beginPath(); c.arc(14, ly + LANE.h / 2, 12, 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();
      lab(`$\\text{${letter}}$`, 14, ly + LANE.h / 2 + fh * 0.36, 'c', fh, [255, 255, 255], true);
    }
    // ruler
    p.strokeCap(p.SQUARE);
    p.stroke(60); p.strokeWeight(1.5); p.line(X(XMIN), RULER_Y, X(XMAX), RULER_Y);
    for (let m = XMIN; m <= XMAX; m += 5) { p.strokeWeight(m % 10 === 0 ? 1.5 : 1); p.line(X(m), RULER_Y, X(m), RULER_Y + (m % 10 === 0 ? 7 : 4)); }
    p.strokeCap(p.ROUND);
    for (let m = 0; m <= 40; m += 10) lab(`$${m}$`, X(m), RULER_Y + 8 + fh, 'c', fh);
    lab('$x\\ (\\text{m})$', 598, RULER_Y + 8 + fh, 'r', fh);   // right-aligned at the edge: room for the larger phone label
  }

  // a cart (the same from both sides: it also drives towards −x): a soft shadow on the lane, a glossy body with a dark
  // outline in its own hue, a glass cabin, and two wheels whose hub marks turn with the distance driven
  function cartShape(cx, cy, col, rot) {
    const c = p.drawingContext, dark = rgb(col.map((q) => q * 0.48));
    c.save(); c.translate(cx, cy + 9); c.scale(1, 0.2); const sh = c.createRadialGradient(0, 0, 2, 0, 0, 24); sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = sh; c.beginPath(); c.arc(0, 0, 24, 0, 2 * Math.PI); c.fill(); c.restore();
    c.save(); c.translate(cx, cy); c.lineJoin = 'round'; c.lineCap = 'round';
    // cabin: glass with a pale sky reflection
    const gg = c.createLinearGradient(0, -17, 0, -9); gg.addColorStop(0, 'rgb(244,250,255)'); gg.addColorStop(1, 'rgb(160,198,232)');
    c.fillStyle = gg; c.strokeStyle = dark; c.lineWidth = 1.2; c.beginPath(); c.roundRect(-8, -17, 16, 9, [4, 4, 0, 0]); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(-4, -11.5); c.lineTo(-1, -15); c.stroke();
    // body: lit from above, darker towards the lane, a gloss line along the shoulder
    const bg = c.createLinearGradient(0, -10, 0, 2); bg.addColorStop(0, rgb(col.map((q) => q + 70))); bg.addColorStop(0.45, rgb(col)); bg.addColorStop(1, rgb(col.map((q) => q * 0.72)));
    c.fillStyle = bg; c.strokeStyle = dark; c.lineWidth = 1.4; c.beginPath(); c.roundRect(-17, -10, 34, 12, 3.5); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.6)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(-13, -7); c.lineTo(13, -7); c.stroke();
    // wheels: black tyre, bright hub, two marks that show the turning
    for (const wx of [-10, 10]) {
      c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(10,10,12)'; c.lineWidth = 1; c.beginPath(); c.arc(wx, 4, 5.5, 0, 2 * Math.PI); c.fill(); c.stroke();
      const rg = c.createRadialGradient(wx - 1, 3, 0.3, wx, 4, 3.4); rg.addColorStop(0, 'rgb(255,255,255)'); rg.addColorStop(1, 'rgb(206,212,220)');
      c.fillStyle = rg; c.beginPath(); c.arc(wx, 4, 3.3, 0, 2 * Math.PI); c.fill();
      c.strokeStyle = 'rgb(70,78,88)'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(wx - 2.6 * Math.cos(rot), 4 - 2.6 * Math.sin(rot)); c.lineTo(wx + 2.6 * Math.cos(rot), 4 + 2.6 * Math.sin(rot)); c.stroke();
    }
    c.restore();
  }
  // the velocity vector: a straight shaft and a sharp filled head in the cart's colour on a white edge; its length is
  // |v| · 14 px (the head shrinks with a short vector so that the tip always marks the length)
  function arrow(x1, y1, x2, y2, col) {
    const c = p.drawingContext, d = Math.sign(x2 - x1), L = Math.abs(x2 - x1), hl = Math.min(11, L * 0.7), hw = hl * 0.42, ink = rgb(col);
    c.save(); c.translate(x1, y1); c.scale(d, 1); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 6.5; c.beginPath(); c.moveTo(-1.5, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3.5; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = ink; c.lineWidth = 3.5; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = ink; c.fill();
    c.restore();
  }

  // --- the (t,x) graph: a white card, gridlines, the lines drawn so far, whole-second dots, the present moment ---
  function graph(A, B, name, ts, fh) {
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(8, 162, 584, 234, 10); }
    p.noStroke(); p.fill(255); p.rect(8, 161, 584, 234, 10);
    p.stroke(228); p.strokeWeight(1);
    for (let s = 1; s <= T; s++) p.line(GX(s), G.y0, GX(s), G.y1);
    for (let m = 0; m <= 40; m += 10) p.line(G.x0, GY(m), G.x1, GY(m));
    p.stroke(150); p.strokeWeight(1.5); p.line(G.x0, GY(0), G.x1, GY(0));            // x = 0
    const curve = (cart) => { p.beginShape(); for (let s = 0; s < tmax - 1e-9; s += 0.1) p.vertex(GX(s), GY(pos(cart, s))); p.vertex(GX(tmax), GY(pos(cart, tmax))); p.endShape(); };
    p.noFill(); p.strokeJoin(p.ROUND);
    if (tmax > 0) for (const [col, cart] of [[COL.A, A], [COL.B, B]]) { p.stroke(...col, 34); p.strokeWeight(9); curve(cart); }   // soft glow under each line
    for (const [col, cart] of [[COL.A, A], [COL.B, B]]) {
      p.noFill(); p.stroke(...col); p.strokeWeight(3.2);
      if (tmax > 0) curve(cart);
      p.stroke(255); p.strokeWeight(1.5); p.fill(...col);
      for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { if (cart === A) p.circle(GX(s), GY(pos(cart, s)), 8); else p.rect(GX(s) - 4, GY(pos(cart, s)) - 4, 8, 8, 1.5); }
    }
    // the present moment: a dashed vertical line and, on each line, a halo and a ring (a ring spreads from it while the clock runs)
    p.stroke(90); p.strokeWeight(1.2); p.drawingContext.setLineDash([5, 5]); p.line(GX(tau), G.y0, GX(tau), G.y1); p.drawingContext.setLineDash([]);
    for (const [col, cart] of [[COL.A, A], [COL.B, B]]) {
      const px = GX(tau), py = GY(pos(cart, tau));
      p.noStroke(); p.fill(...col, 46); p.circle(px, py, 24);
      if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...col, 150 * (1 - q)); p.strokeWeight(2); p.circle(px, py, 14 + 22 * q); }
    }
    for (const [col, cart] of [[COL.A, A], [COL.B, B]]) { p.fill(255); p.stroke(...col); p.strokeWeight(3); p.circle(GX(tau), GY(pos(cart, tau)), 12); }
    // axes
    p.stroke(60); p.strokeWeight(1.5); p.noFill(); p.line(G.x0, G.y0, G.x1 + 8, G.y0); p.line(G.x0, G.y0 + 0, G.x0, G.y1 - 8);
    p.noStroke(); p.fill(60);
    p.triangle(G.x1 + 14, G.y0, G.x1 + 6, G.y0 - 4, G.x1 + 6, G.y0 + 4); p.triangle(G.x0, G.y1 - 14, G.x0 - 4, G.y1 - 6, G.x0 + 4, G.y1 - 6);
    for (let s = 0; s <= T; s += 2) lab(`$${s}$`, GX(s), G.y0 + 4 + fh, 'c', fh);
    for (let m = 0; m <= 40; m += 10) lab(`$${m}$`, G.x0 - 8, GY(m) + fh * 0.36, 'r', fh);
    lab('$t\\ (\\text{s})$', G.x1 + 24, G.y0 + 4 + fh, 'l', fh);
    lab('$x\\ (\\text{m})$', G.x0 - 8, G.y1 - 12, 'r', fh);
    // legend: the same colours and markers as in the track and the graph
    p.stroke(...COL.A); p.strokeWeight(3.2); p.line(G.x1 + 20, 212, G.x1 + 46, 212); p.fill(...COL.A); p.stroke(255); p.strokeWeight(1.5); p.circle(G.x1 + 33, 212, 8);
    p.stroke(...COL.B); p.strokeWeight(3.2); p.line(G.x1 + 20, 212 + ts(26), G.x1 + 46, 212 + ts(26)); p.fill(...COL.B); p.stroke(255); p.strokeWeight(1.5); p.rect(G.x1 + 29, 208 + ts(26), 8, 8, 1.5);
    lab('$\\text{A}$', G.x1 + 52, 212 + fh * 0.36, 'l', fh);
    lab(`$\\text{${name}}$`, G.x1 + 52, 212 + ts(26) + fh * 0.36, 'l', fh);
  }

  // every canvas text: drawn with a halo, its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col, plain) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  const rgb = (q) => `rgb(${q.map((u) => Math.max(0, Math.min(255, Math.round(u)))).join(',')})`;
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), `rgb(${s.map((v) => Math.min(255, Math.round(v))).join(',')})`));
    c.fillStyle = g; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal"): a comma in Finnish, a point in English
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);
});
