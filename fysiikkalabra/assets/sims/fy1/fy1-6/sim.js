// fy1-6 Putoamiskiihtyvyys: v = gt. Two equally big balls A and B are released from rest and fall past a 0-80 m scale; the (t,v) graph draws itself.
// Model: environment "tyhjiö" (no air): v = g t for every mass, g = 9,81 m/s². Environment "ilma": the air slows the ball by the quadratic
// drag K v² (ball of diameter 0,20 m, drag coefficient 0,47, air density 1,2 kg/m³, K = ½·1,2·0,47·π·0,10² kg/m), so dv/dt = g − (K/m) v².
// Its exact solution is v = vt·tanh(g t / vt) with the terminal speed vt = √(m g / K); the fallen distance is (vt²/g)·ln cosh(g t / vt).
// Time: the slider "Hetki t" scrubs 0…4 s; the main button plays it in simulated time (dt·speed), so the "Nopeus (toisto)" select changes
// only the pace. The graph is drawn for the times visited so far (tmax); dots mark whole seconds; the faint dashed line is v = g t.
// Colour carries meaning: orange = ball A, blue = ball B, on the ball, its trail dots, its graph line and the legend. Both velocity arrows are
// velocity blue (VEL, the book's colour for velocity); they are told apart by their position beside ball A or B.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, KDRAG = 0.5 * 1.2 * 0.47 * Math.PI * 0.1 * 0.1, T = 4, H = 80;      // g (m/s²), drag constant (kg/m), run time (s), scale height (m)
  const COL = { A: [232, 118, 28], B: [38, 110, 214] }, VEL = [25, 113, 194];   // ball identity colours; velocity arrows #1971c2
  const SC = { x0: 8, x1: 240, top: 46, ppm: 3.75, ground: 360, ax: 110, bx: 184, ruler: 50 };    // scene: pixels per metre, ball columns, ruler x
  const G = { x0: 316, x1: 500, y0: 350, y1: 70 };                         // graph box: t 0…4 s, v 0…40 m/s
  let btn, sl, slA, slB, lSl, lA, lB, selEnv, selSp, readout;
  let tau = 0, tmax = 0, running = false, k = 1, labels = [];

  // --- the physics: speed and fallen distance of a ball of mass m at time t, with or without air ---
  const vt = (m) => Math.sqrt(m * g / KDRAG);
  const speed = (m, t, air) => (air ? vt(m) * Math.tanh(g * t / vt(m)) : g * t);
  const fallen = (m, t, air) => (air ? vt(m) * vt(m) / g * Math.log(Math.cosh(g * t / vt(m))) : 0.5 * g * t * t);
  const SY = (m) => SC.top + m * SC.ppm;                                     // scene pixel of a fallen distance m
  const GX = (t) => G.x0 + t / T * (G.x1 - G.x0), GY = (v) => G.y0 - v / 40 * (G.y0 - G.y1);

  const restart = () => { tau = 0; tmax = 0; running = false; sl.value(0); };
  let stop = null;                                                          // an investigation's locked clock: Pudota replays the fall up to it, not past it
  const end = () => (stop === null ? T : stop);
  const toTime = (t) => { tau = Math.min(T, Math.max(0, Number(t))); tmax = Math.max(tmax, tau); };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('pudota')).parent(controls);
    btn.elt.addEventListener('click', () => {
      if (running) { running = false; toTime(Math.round(tau * 10) / 10); return; }   // stop on a shown tenth, so that v : t = g
      if (tau >= end()) { tau = 0; tmax = 0; }                             // replay from the start
      running = true;
    });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const le = p.createElement('label').parent(controls); p.createSpan(__('ymparisto')).parent(le); selEnv = p.createSelect().parent(le);
    selEnv.option(__('tyhjio'), '0'); selEnv.option(__('ilma'), '1');
    lA = p.createElement('label').parent(controls); const sA = p.createSpan('').parent(lA); slA = p.createSlider(0.1, 10, 1, 0.1).parent(lA);
    lB = p.createElement('label').parent(controls); const sB = p.createSpan('').parent(lB); slB = p.createSlider(0.1, 10, 1, 0.1).parent(lB);
    lA.sp = sA; lB.sp = sB;
    const lt = p.createElement('label').parent(controls); lSl = p.createSpan('').parent(lt);
    sl = p.createSlider(0, T, 0, 0.5).parent(lt);
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus_toisto')).parent(lv); selSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    selSp.selected('1');                                                  // pace only; every quantity follows simulated time
    const scrub = () => { running = false; stop = sl.elt.disabled ? Number(sl.value()) : null; toTime(sl.value()); };         // the student drags the clock: playback stops
    sl.elt.addEventListener('input', scrub); sl.elt.addEventListener('change', scrub);
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { t: { input: sl.elt, unit: 's' }, ilma: { input: selEnv.elt, unit: '' }, mA: { input: slA.elt, unit: 'kg' }, mB: { input: slB.elt, unit: 'kg' } },
      reset: () => { selEnv.selected('0'); selSp.selected('1'); slA.value(1); slB.value(1); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const sp = Number(selSp.value()), air = selEnv.value() === '1', mA = Number(slA.value()), mB = Number(slB.value());
    if (!sl.elt.disabled) stop = null; else if (stop === null) stop = Number(sl.value());
    if (running) { toTime(Math.min(end(), tau + Math.min(p.deltaTime, 100) / 1000 * sp)); sl.value(Math.floor(tau * 2) / 2); if (tau >= end()) running = false; }
    const vA = speed(mA, tau, air), vB = speed(mB, tau, air), yA = fallen(mA, tau, air), yB = fallen(mB, tau, air);
    const qA = tau > 0 ? vA / tau : null, qB = tau > 0 ? vB / tau : null;      // v/t: the speed gained per second (starting from rest)
    lSl.html(__('hetki', { tau: tx(tau, 1) }));
    lA.sp.html(__('massa_a', { m: tx(mA, 1) })); lB.sp.html(__('massa_b', { m: tx(mB, 1) }));
    const bt = running ? __('tauko') : __('pudota'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const row = (name, v, q) => (tau > 0
      ? __('rivi', { n: name, v: tx(v, 1), q: tx(q, 2) })
      : __('rivi_alku', { n: name }));
    readout.html(__('rivi_t', { tau: tx(tau, 1) }) + row('A', vA, qA) + row('B', vB, qB));
    window.simState = { ilma: air ? 1 : 0, mA, mB, t: tau, vA, vB, yA, yB, qA, qB, tmax, running, speed: sp, labels: null };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const ts = (x) => Math.round(x * k), fh = ts(11);
    labels = [];
    p.background(250);
    scene(air, mA, mB, vA, vB, yA, yB, ts, fh);
    graph(air, mA, mB, ts, fh);
    window.simState.labels = labels;
  };

  // --- the scene: sky with sun, clouds and hills (air) or a dim laboratory wall (vacuum), the 0-80 m scale, the glass tube with
  // its metal end caps when there is no air, the ground, the two balls with their shadows, trail dots and velocity arrows.
  // Drawing only: every position is SY(fallen distance) as before. ---
  function scene(air, mA, mB, vA, vB, yA, yB, ts, fh) {
    const c = p.drawingContext, W = SC.x1 - SC.x0;
    if (air) {
      grect(SC.x0, 30, W, SC.ground - 30, [[150, 200, 245], [206, 230, 251], [240, 248, 255]], false, 0);
      c.save(); c.beginPath(); c.rect(SC.x0, 30, W, SC.ground - 30); c.clip();
      const sg = c.createRadialGradient(212, 58, 2, 212, 58, 58); sg.addColorStop(0, 'rgba(255,246,200,0.95)'); sg.addColorStop(0.16, 'rgba(255,236,170,0.7)'); sg.addColorStop(1, 'rgba(255,236,170,0)');
      c.fillStyle = sg; c.fillRect(SC.x0, 30, W, 130); p.noStroke(); p.fill(255, 244, 196); p.circle(212, 58, 18);
      for (const [x, y, q] of [[78, 86, 0.9], [196, 150, 1.1], [92, 232, 0.8]]) { p.fill(255, 255, 255, 190);
        p.ellipse(x, y, 54 * q, 13 * q); p.ellipse(x - 12 * q, y - 5 * q, 24 * q, 15 * q); p.ellipse(x + 5 * q, y - 8 * q, 30 * q, 19 * q); p.ellipse(x + 20 * q, y - 3 * q, 22 * q, 12 * q); }
      const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(SC.x0, SC.ground);
        for (let x = SC.x0; x <= SC.x1; x += 8) p.vertex(x, base - a1 * Math.sin(x * f1 + ph) - a2 * Math.sin(x * f2 + 2 * ph)); p.vertex(SC.x1, SC.ground); p.endShape(p.CLOSE); };
      hills([168, 196, 226], SC.ground - 22, 9, 0.022, 4, 0.051, 0.5); hills([136, 176, 168], SC.ground - 9, 6, 0.031, 3, 0.07, 2.1);
      c.restore();
    } else {
      grect(SC.x0, 30, W, SC.ground - 30, [[214, 212, 232], [236, 235, 246], [246, 245, 252]], false, 0);
    }
    // metre scale: ticks every 10 m, numbers every 20 m, light guide lines across the scene
    p.stroke(60); p.strokeWeight(1.5); p.line(SC.ruler, SY(0), SC.ruler, SY(H));
    for (let m = 0; m <= H; m += 10) {
      p.stroke(255, 255, 255, 150); p.strokeWeight(1); p.line(SC.ruler, SY(m), SC.x1, SY(m));
      p.stroke(60); p.strokeWeight(m % 20 === 0 ? 1.5 : 1); p.line(SC.ruler - (m % 20 === 0 ? 7 : 4), SY(m), SC.ruler, SY(m));
    }
    for (let m = 0; m <= H; m += 20) lab(`$${m}$`, SC.ruler - 10, SY(m) + fh * 0.36, 'r', fh);
    lab('$\\text{m}$', SC.ruler - 10, 22, 'r', fh);
    // ground: grass outdoors, a laboratory floor under the tube; a light top edge
    grect(SC.x0, SC.ground, W, 14, air ? [[104, 168, 96], [128, 104, 62], [104, 80, 48]] : [[176, 150, 112], [128, 100, 66]], false, 0);
    p.stroke(255, 255, 255, 110); p.strokeWeight(1); p.line(SC.x0, SC.ground + 0.5, SC.x1, SC.ground + 0.5);
    const tx0 = SC.ruler + 14, tw = SC.x1 - SC.ruler - 22;
    // glass tube, back: only the vacuum has one. A faint tint, then the balls, then the reflections in front
    if (!air) { c.save(); const tg = c.createLinearGradient(tx0, 0, tx0 + tw, 0); tg.addColorStop(0, 'rgba(180,205,228,0.38)'); tg.addColorStop(0.25, 'rgba(238,245,249,0.16)'); tg.addColorStop(0.8, 'rgba(238,245,249,0.12)'); tg.addColorStop(1, 'rgba(150,180,208,0.4)');
      c.fillStyle = tg; c.beginPath(); c.roundRect(tx0, 34, tw, SC.ground - 34, 12); c.fill(); c.restore(); }
    for (const [bx, m, col, letter, v, y] of [[SC.ax, mA, COL.A, 'A', vA, yA], [SC.bx, mB, COL.B, 'B', vB, yB]]) {
      // the ball's shadow on the ground: sharper and darker as the ball comes down
      const near = Math.min(1, y / H); p.noStroke(); p.fill(0, 0, 0, 22 + 70 * near); p.ellipse(bx, SC.ground + 3, 30 - 8 * near, 5);
      // trail dots at every whole second visited so far, each with a soft glow
      for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { const dy = SY(fallen(m, s, air)); p.noStroke(); p.fill(...col, 55); p.circle(bx - 20, dy, 10); p.fill(...col, 220); p.circle(bx - 20, dy, 5); }
      if (running && v > 1) {                                             // speed streaks above a falling ball: the longer, the faster
        p.strokeWeight(2); for (const [dx, f] of [[-7, 0.7], [0, 1], [7, 0.8]]) { p.stroke(255, 255, 255, 170 * f); p.line(bx + dx, SY(y) - 15, bx + dx, SY(y) - 15 - v * 0.9 * f); }
      }
      ball(bx, SY(y), col);
      if (v > 0.01) arrow(bx + 20, SY(y), bx + 20, SY(y) + v * 1.4, VEL);
      lab(`$\\text{${letter}}$`, bx, 24 + fh * 0.36, 'c', fh, col);
    }
    if (!air) {                                                           // the tube's wall, reflections and metal end caps, in front of the balls
      p.noFill(); p.stroke(120, 150, 180); p.strokeWeight(3); p.rect(tx0, 34, tw, SC.ground - 34, 12);
      p.stroke(255, 255, 255, 200); p.strokeWeight(3); p.line(tx0 + 8, 52, tx0 + 8, SC.ground - 20);
      p.stroke(255, 255, 255, 110); p.strokeWeight(1.5); p.line(tx0 + 14, 60, tx0 + 14, SC.ground - 60); p.line(tx0 + tw - 7, 70, tx0 + tw - 7, SC.ground - 30);
      grect(tx0 - 5, 32, tw + 10, 8, [[226, 231, 236], [196, 204, 212], [140, 150, 162]], false, 3);
      grect(tx0 - 5, SC.ground - 7, tw + 10, 9, [[226, 231, 236], [196, 204, 212], [140, 150, 162]], false, 3);
    }
  }
  // a glossy ball: shaded body, darker rim below, a bright highlight
  function ball(cx, cy, c) {
    const r = 13, ctx = p.drawingContext; ctx.save();
    const gr = ctx.createRadialGradient(cx - 4, cy - 5, 1.5, cx, cy, r);
    gr.addColorStop(0, `rgb(${c.map((q) => Math.min(255, q + 110)).join(',')})`); gr.addColorStop(0.55, `rgb(${c.join(',')})`); gr.addColorStop(1, `rgb(${c.map((q) => Math.round(q * 0.62)).join(',')})`);
    ctx.fillStyle = gr; ctx.strokeStyle = 'rgba(0,0,0,0.45)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 2 * Math.PI); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.beginPath(); ctx.ellipse(cx - 4.5, cy - 6, 3.2, 2, -0.6, 0, 2 * Math.PI); ctx.fill(); ctx.restore();
  }
  // the velocity vector: a straight shaft and a sharp filled head, velocity blue on a white edge, pointing down;
  // its length is v · 1,4 px (the head shrinks with a very short vector so that the tip always marks the length)
  function arrow(x1, y1, x2, y2, col) {
    const c = p.drawingContext, L = y2 - y1, hl = Math.min(15, L * 0.7), hw = hl * 0.42, blue = `rgb(${col.join(',')})`;
    c.save(); c.translate(x1, y1); c.rotate(Math.PI / 2); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 7.5; c.beginPath(); c.moveTo(-1.5, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 4; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = blue; c.lineWidth = 4; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = blue; c.fill();
    c.restore();
  }

  // --- the (t,v) graph: gridlines, the faint law v = g t, both lines drawn so far, whole-second dots, the present moment ---
  function graph(air, mA, mB, ts, fh) {
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(246, 9, 346, 384, 10); }
    p.noStroke(); p.fill(255); p.rect(246, 8, 346, 384, 10);
    p.stroke(228); p.strokeWeight(1);
    for (let s = 1; s <= T; s++) p.line(GX(s), G.y0, GX(s), G.y1);
    for (let v = 10; v <= 40; v += 10) p.line(G.x0, GY(v), G.x1, GY(v));
    // the law v = g t, faint and dashed
    p.stroke(120); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 6]); p.line(GX(0), GY(0), GX(T), GY(g * T)); p.drawingContext.setLineDash([]);
    // A is drawn wider and with larger dots underneath B, so both stay visible when the curves coincide (vacuum)
    p.noFill(); p.strokeJoin(p.ROUND);
    const curve = (m) => { if (tmax > 0) { p.beginShape(); for (let s = 0; s < tmax - 1e-9; s += 0.05) p.vertex(GX(s), GY(speed(m, s, air))); p.vertex(GX(tmax), GY(speed(m, tmax, air))); p.endShape(); } };
    for (const [c, m, w] of [[COL.A, mA, 13], [COL.B, mB, 9]]) { p.stroke(...c, 46); p.strokeWeight(w); curve(m); }   // soft glows under both lines
    for (const [c, m, w, circle] of [[COL.A, mA, 7, true], [COL.B, mB, 3.2, false]]) {
      p.noFill(); p.stroke(...c); p.strokeWeight(w); curve(m);
      p.stroke(255); p.strokeWeight(1.5); p.fill(...c);
      for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { if (circle) p.circle(GX(s), GY(speed(m, s, air)), 14); else p.rect(GX(s) - 4, GY(speed(m, s, air)) - 4, 8, 8, 1.5); }
    }
    // the present moment: a dashed vertical line and a ring on each line
    p.stroke(90); p.strokeWeight(1.2); p.drawingContext.setLineDash([5, 5]); p.line(GX(tau), G.y0, GX(tau), G.y1); p.drawingContext.setLineDash([]);
    for (const [c, m, d] of [[COL.A, mA, 20], [COL.B, mB, 12]]) { const px = GX(tau), py = GY(speed(m, tau, air));
      p.noStroke(); p.fill(...c, 50); p.circle(px, py, 24);                                                // halo: this is now
      if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...c, 150 * (1 - q)); p.strokeWeight(2); p.circle(px, py, 14 + 26 * q); }   // a ring spreads from it while the clock runs
      p.fill(255); p.stroke(...c); p.strokeWeight(3); p.circle(px, py, d); }
    // axes
    p.stroke(60); p.strokeWeight(1.5); p.noFill(); p.line(G.x0, G.y0, G.x1 + 8, G.y0); p.line(G.x0, G.y0, G.x0, G.y1 - 8);
    p.noStroke(); p.fill(60);
    p.triangle(G.x1 + 14, G.y0, G.x1 + 6, G.y0 - 4, G.x1 + 6, G.y0 + 4); p.triangle(G.x0, G.y1 - 14, G.x0 - 4, G.y1 - 6, G.x0 + 4, G.y1 - 6);
    for (let s = 0; s <= T; s++) lab(`$${s}$`, GX(s), G.y0 + 4 + fh, 'c', fh);
    for (let v = 10; v <= 40; v += 10) lab(`$${v}$`, G.x0 - 8, GY(v) + fh * 0.36, 'r', fh);
    lab('$t\\ (\\text{s})$', G.x1 + 22, G.y0 + 4 + fh, 'l', fh);
    lab('$v\\ (\\text{m/s})$', G.x0 - 8, G.y1 - 24, 'r', fh);
    // legend: the same colours and markers as in the scene and the graph
    const lx = G.x0 + 14, ly = G.y1 + 18;
    p.stroke(...COL.A); p.strokeWeight(7); p.line(lx, ly, lx + 26, ly); p.fill(...COL.A); p.stroke(255); p.strokeWeight(1.5); p.circle(lx + 13, ly, 14);
    p.stroke(...COL.B); p.strokeWeight(3.2); p.line(lx, ly + ts(24), lx + 26, ly + ts(24)); p.fill(...COL.B); p.stroke(255); p.strokeWeight(1.5); p.rect(lx + 9, ly + ts(24) - 4, 8, 8, 1.5);
    lab('$\\text{A}$', lx + 34, ly + fh * 0.36, 'l', fh);
    lab('$\\text{B}$', lx + 34, ly + ts(24) + fh * 0.36, 'l', fh);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col === COL.A ? [179, 84, 0] : col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched) with a thin outline
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.map((v) => Math.min(255, Math.round(v))).join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);   // page language's decimal sign inside LaTeX
});
