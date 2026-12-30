// fy4-2 Kiihtyvyys ja tasaisesti kiihtyvä liike: a cart on a straight road with a constant acceleration, its
// stroboscopic places at whole seconds, and the (t,x) and (t,v) graphs the motion draws.
// Model: constant acceleration a from t = 0, initial velocity v0, x0 = 0: v = v0 + a t, x = v0 t + ½ a t².
// The (t,x) graph shows the tangent at the present moment (its slope is v); the (t,v) graph shades the area under
// the line from 0 to t (its signed area is x − x0). Velocity is blue and acceleration orange everywhere (arrows,
// curves, legend). Time: the slider "Hetki t" scrubs 0…6 s; the main button plays it in simulated time (dt·speed),
// so the speed select changes only the pace. The road ruler and the graph scales follow the chosen v0 and a.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const T = 6;                                                        // run time (s)
  const VEL = [25, 113, 194], ACC = [232, 89, 12], INKC = [31, 41, 51], MUT = [107, 116, 128];
  // wide layout 600 x 400; on a phone (#sim-root < 500 px) the panels stack at full width on a 600 x 700 canvas, with
  // labels and strokes multiplied by 600 / clientWidth (setLayout)
  let ROAD, RULER_Y, CS, G1, G2, curH = 400, H = 400, narrow = false, sk = 1;
  function setLayout() {
    narrow = (document.getElementById('sim-root').clientWidth || 600) < 500;
    H = narrow ? 785 : 400; sk = narrow ? k : 1;
    if (narrow) {
      ROAD = { x0: 40, x1: 500, y: 130, h: 26 }; RULER_Y = 180; CS = 1.7;
      G1 = { x0: 78, x1: 510, y0: 465, y1: 295 }; G2 = { x0: 78, x1: 510, y0: 735, y1: 585 };
    } else {
      ROAD = { x0: 30, x1: 492, y: 78, h: 22 }; RULER_Y = 116; CS = 1;
      G1 = { x0: 64, x1: 258, y0: 350, y1: 192 }; G2 = { x0: 372, x1: 540, y0: 350, y1: 192 };
    }
    if (H !== curH) { curH = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return false; }   // the resize clears the drawing state: draw again next frame
    return true;
  }
  let btn, slV0, slA, slT, lV0, lA, lT, selSp, readout;
  let tau = 0, tmax = 0, running = false, k = 1, labels = [], vmax = 6;

  const P = () => ({ v0: Number(slV0.value()), a: Number(slA.value()) });
  const xAt = (q, t) => q.v0 * t + 0.5 * q.a * t * t;
  const vAt = (q, t) => q.v0 + q.a * t;
  const restart = () => { tau = 0; tmax = 0; running = false; slT.value(0); };
  const toTime = (t) => { tau = Math.min(T, Math.max(0, Number(t))); tmax = Math.max(tmax, tau); };
  // a "nice" scale for [lo, hi] with about n steps: {lo, hi, step}, always containing 0
  function scale(lo, hi, n) {
    lo = Math.min(lo, 0); hi = Math.max(hi, 0); if (hi - lo < 1e-9) hi = lo + 1;
    let step = 1; for (const s of [1, 2, 5, 10, 20, 25, 50]) { step = s; if ((hi - lo) / s <= n) break; }
    return { lo: Math.floor(lo / step + 1e-9) * step, hi: Math.ceil(hi / step - 1e-9) * step, step };
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => {
      if (running) { running = false; return; }
      if (tau >= T) { tau = 0; tmax = 0; }                              // replay from the start
      running = true;
    });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const l1 = p.createElement('label').parent(controls); lV0 = p.createSpan('').parent(l1); slV0 = p.createSlider(-6, 6, 0, 1).parent(l1);
    const l2 = p.createElement('label').parent(controls); lA = p.createSpan('').parent(l2); slA = p.createSlider(-3, 3, 2, 0.5).parent(l2);
    const l3 = p.createElement('label').parent(controls); lT = p.createSpan('').parent(l3); slT = p.createSlider(0, T, 0, 0.5).parent(l3);
    const l4 = p.createElement('label').parent(controls); p.createSpan(__('nopeus_toisto')).parent(l4); selSp = p.createSelect().parent(l4);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    selSp.selected('1');                                                 // pace only; every quantity follows simulated time
    for (const e of [slV0.elt, slA.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    const scrub = () => { running = false; toTime(slT.value()); };        // the student drags the clock: playback stops
    slT.elt.addEventListener('input', scrub); slT.elt.addEventListener('change', scrub);
    p.createP(__('legend')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { v0: { input: slV0.elt, unit: 'm/s' }, a: { input: slA.elt, unit: 'm/s²' }, t: { input: slT.elt, unit: 's' } },
      reset: () => { slV0.value(0); slA.value(2); selSp.selected('1'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const speed = Number(selSp.value()), q = P();
    if (running) { toTime(tau + Math.min(p.deltaTime, 100) / 1000 * speed); slT.value(tau); if (tau >= T) running = false; }
    const x = xAt(q, tau), v = vAt(q, tau);
    lV0.html(__('alkunopeus', { v: tx(q.v0, 0) }));
    lA.html(__('kiihtyvyys', { a: tx(q.a, 1) }));
    lT.html(__('hetki', { t: tx(tau, 1) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat', { t: tx(tau, 1), x: tx(x, 1), v: tx(v, 1), a: tx(q.a, 1) }));
    window.simState = { v0: q.v0, a: q.a, t: tau, x, v, tmax, running, speed, labels: null };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    if (!setLayout()) return;
    const fh = Math.round((narrow ? 13 : 11) * k);
    labels = [];
    // scales follow the motion over the whole run (0…T): sample x and v
    let xl = 0, xh = 0; for (let s = 0; s <= T; s += 0.1) { const xx = xAt(q, s); xl = Math.min(xl, xx); xh = Math.max(xh, xx); }
    const sx = scale(xl, xh, 4), sv = scale(Math.min(q.v0, vAt(q, T)), Math.max(q.v0, vAt(q, T)), 4);
    vmax = Math.max(Math.abs(q.v0), Math.abs(vAt(q, T)), 6);            // the velocity arrow is drawn to this run's largest |v|
    p.background(250);
    road(q, sx, fh);
    graphX(q, sx, fh);
    graphV(q, sv, fh);
    window.simState.labels = labels;
  };

  // --- the road: sky with clouds, two ranges of hills, the road in depth (kerb face, far edge line, lane marks), the
  // verge fading into the page, ruler, ghost carts at whole seconds, the cart with v and a. Drawing only: every
  // position is X(x) as before. ---
  function road(q, sx, fh) {
    const X = (xx) => ROAD.x0 + (xx - sx.lo) / (sx.hi - sx.lo) * (ROAD.x1 - ROAD.x0);
    const c = p.drawingContext, pxm = (ROAD.x1 - ROAD.x0) / (sx.hi - sx.lo);          // canvas pixels per metre
    grect(0, 0, 600, ROAD.y, [[150, 200, 245], [206, 230, 251], [240, 248, 255]], false, 0);
    p.noStroke();
    for (const [x, fy, u] of [[70, 0.3, 0.55], [252, 0.2, 0.65], [432, 0.36, 0.5]]) {   // clouds: a flat base and three lobes each
      const y = ROAD.y * fy, w = u * CS; p.fill(255, 255, 255, 215);
      p.ellipse(x, y, 54 * w, 13 * w); p.ellipse(x - 12 * w, y - 5 * w, 24 * w, 15 * w); p.ellipse(x + 5 * w, y - 8 * w, 30 * w, 19 * w); p.ellipse(x + 20 * w, y - 3 * w, 22 * w, 12 * w);
    }
    // two ranges of hills, paler far away
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(0, ROAD.y);
      for (let x = 0; x <= 600; x += 12) p.vertex(x, ROAD.y - CS * (base + a1 * Math.sin(x * f1 + ph) + a2 * Math.sin(x * f2 + 2 * ph))); p.vertex(600, ROAD.y); p.endShape(p.CLOSE); };
    hills([168, 196, 226], 20, 7, 0.012, 3, 0.031, 0.5); hills([150, 200, 166], 11, 6, 0.017, 2.5, 0.043, 2.1);
    // the road: a kerb face under the near edge gives it thickness; the surface is lighter far away
    grect(0, ROAD.y + 3 * CS, 600, ROAD.h, [[52, 56, 64], [36, 39, 46]], false, 0);
    grect(0, ROAD.y, 600, ROAD.h, [[124, 129, 137], [92, 97, 105], [74, 79, 87]], false, 0);
    p.strokeCap(p.SQUARE);
    p.stroke(255, 255, 255, 80); p.strokeWeight(sk * 1); p.line(0, ROAD.y + 1.5 * sk, 600, ROAD.y + 1.5 * sk);      // far edge line
    p.stroke(255, 255, 255, 185); p.strokeWeight(sk * 2); c.setLineDash([14, 12]); p.line(0, ROAD.y + ROAD.h / 2, 600, ROAD.y + ROAD.h / 2); c.setLineDash([]);
    // the verge below the road fades into the page; the ruler stands on the page
    grect(0, ROAD.y + ROAD.h + 3 * CS, 600, RULER_Y - 3 - ROAD.y - ROAD.h - 3 * CS, [[224, 204, 152], [241, 226, 188], [250, 250, 250]], false, 0);
    // ruler
    p.stroke(...INKC); p.strokeWeight(sk * 1.5); p.line(ROAD.x0, RULER_Y, ROAD.x1, RULER_Y);
    let i = 0;
    for (let m = sx.lo; m <= sx.hi + 1e-9; m += sx.step, i++) {
      p.stroke(...INKC); p.strokeWeight(sk * 1.5); p.line(X(m), RULER_Y, X(m), RULER_Y + 6);
      if (k <= 1.5 || i % 2 === 0 || Math.abs(m) < 1e-9) lab(`$${tx(m, 0)}$`, X(m), RULER_Y + 8 + fh, 'c', fh);
    }
    lab('$x\\ (\\text{m})$', 598, RULER_Y + 8 + fh, 'r', fh);
    // the origin x = 0 on the road: a white line with a soft glow
    p.stroke(255, 255, 255, 70); p.strokeWeight(sk * 6); p.line(X(0), ROAD.y + 2 * sk, X(0), ROAD.y + ROAD.h - 2 * sk);
    p.stroke(255); p.strokeWeight(sk * 2); p.line(X(0), ROAD.y, X(0), ROAD.y + ROAD.h);
    p.strokeCap(p.ROUND);
    // ghost carts at the whole seconds visited so far
    for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) { if (Math.abs(s - tau) > 0.25) cart(X(xAt(q, s)), 0.3); }
    const cx = X(xAt(q, tau)), v = vAt(q, tau);
    if (running && Math.abs(v) > 0.05) {                                // speed streaks behind the moving cart: the longer, the faster
      const d = Math.sign(v), y = ROAD.y + 2; p.strokeWeight(sk * 1.5);
      for (const [dy, f] of [[-21, 0.7], [-16, 1], [-11, 0.55]]) { p.stroke(...MUT, 150 * f); p.line(cx - d * 22 * CS, y + dy * CS, cx - d * (22 + 26 * f * Math.abs(v) / vmax) * CS, y + dy * CS); }
    }
    cart(cx, 1, xAt(q, tau) * pxm / (5.5 * CS));                         // the wheels roll without slipping (radius 5,5·CS px)
    // velocity arrow (blue) above, acceleration arrow (orange) below it; their labels at the tips, inside the canvas
    const vy = narrow ? 16 : 14, ay = narrow ? 64 : 40;
    // near an edge the whole arrow slides inwards, with room for its label at the tip; its length never changes
    const tail = (L) => { const m = fh * 1.1 + 10; return L >= 0 ? Math.min(cx, 600 - m - L) : Math.max(cx, m - L); };
    if (Math.abs(v) > 0.05) { const L = v / vmax * (narrow ? 200 : 110), x1 = tail(L); arrow(x1, vy, x1 + L, vy, VEL); tipLabel('$\\overline{v}$', x1, L, vy, VEL, fh); }
    if (Math.abs(q.a) > 0.01) { const L = q.a * (narrow ? 28 : 14), x1 = tail(L); arrow(x1, ay, x1 + L, ay, ACC); tipLabel('$\\overline{a}$', x1, L, ay, ACC, fh); }
  }
  function tipLabel(s, cx, L, y, col, fh) {
    const w = fh * 1.1, right = L >= 0;
    let x = right ? cx + L + 6 : cx + L - 6, al = right ? 'l' : 'r';
    if (right && x + w > 596) { x = cx - 8; al = 'r'; }
    if (!right && x - w < 4) { x = cx + 8; al = 'l'; }
    lab(s, x, y + fh * 0.36, al, fh, col);
  }
  // a small cart (the same from both sides: it also drives towards −x): a soft shadow on the road, a glossy body, a glass
  // cabin, and two wheels whose hub marks turn with the distance driven (rot); alpha < 1 for a ghost (no shadow, no mark)
  function cart(cx, alpha, rot) {
    const c = p.drawingContext, y = ROAD.y + 2, lw = sk / CS, dark = rgb(INKC);
    if (rot !== undefined) { c.save(); c.translate(cx, y + 0.5 * CS); c.scale(1, 0.2); const sh = c.createRadialGradient(0, 0, 2, 0, 0, 26 * CS); sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = sh; c.beginPath(); c.arc(0, 0, 26 * CS, 0, 2 * Math.PI); c.fill(); c.restore(); }
    c.save(); c.globalAlpha = alpha; c.translate(cx, y); c.scale(CS, CS); c.lineJoin = 'round'; c.lineCap = 'round';
    // cabin: glass with a pale sky reflection
    const gg = c.createLinearGradient(0, -32, 0, -24); gg.addColorStop(0, 'rgb(244,250,255)'); gg.addColorStop(1, 'rgb(168,204,236)');
    c.fillStyle = gg; c.strokeStyle = dark; c.lineWidth = 1.5 * lw; c.beginPath(); c.roundRect(-8, -32, 16, 9, [3, 3, 0, 0]); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineWidth = 1.2 * lw; c.beginPath(); c.moveTo(-4, -26); c.lineTo(-1, -30); c.stroke();
    // body: lit from above, darker towards the road, a gloss line along the shoulder
    const bg = c.createLinearGradient(0, -24, 0, -9); bg.addColorStop(0, 'rgb(240,243,247)'); bg.addColorStop(0.45, 'rgb(196,204,212)'); bg.addColorStop(1, 'rgb(146,156,168)');
    c.fillStyle = bg; c.strokeStyle = dark; c.lineWidth = 1.5 * lw; c.beginPath(); c.roundRect(-18, -24, 36, 15, 4); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.75)'; c.lineWidth = 1.6 * lw; c.beginPath(); c.moveTo(-14, -20.5); c.lineTo(14, -20.5); c.stroke();
    // wheels: black tyre, bright hub, a mark that shows the turning
    for (const wx of [-10, 10]) {
      c.fillStyle = 'rgb(38,41,46)'; c.strokeStyle = 'rgb(12,13,16)'; c.lineWidth = 1 * lw; c.beginPath(); c.arc(wx, -6, 5.5, 0, 2 * Math.PI); c.fill(); c.stroke();
      const rg = c.createRadialGradient(wx - 1, -7, 0.3, wx, -6, 3.4); rg.addColorStop(0, 'rgb(255,255,255)'); rg.addColorStop(1, 'rgb(206,212,220)');
      c.fillStyle = rg; c.beginPath(); c.arc(wx, -6, 3.3, 0, 2 * Math.PI); c.fill();
      if (rot !== undefined) { c.strokeStyle = 'rgb(70,78,88)'; c.lineWidth = 1.3 * lw; c.beginPath(); c.moveTo(wx - 2.6 * Math.cos(rot), -6 - 2.6 * Math.sin(rot)); c.lineTo(wx + 2.6 * Math.cos(rot), -6 + 2.6 * Math.sin(rot)); c.stroke(); }
    }
    c.restore();
  }
  // a vector: a straight shaft and a sharp filled head in its colour on a white edge; the tip marks the length exactly
  // (the head shrinks with a short vector)
  function arrow(x1, y1, x2, y2, col) {
    const c = p.drawingContext, d = Math.sign(x2 - x1), L = Math.abs(x2 - x1), hl = Math.min(11 * sk, L * 0.75), hw = Math.max(hl * 0.42, Math.min(3.2 * sk, L)), ink = rgb(col);
    c.save(); c.translate(x1, y1); c.scale(d, 1); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 6.5 * sk; c.beginPath(); c.moveTo(-1.5 * sk, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3 * sk; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = ink; c.lineWidth = 3.5 * sk; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = ink; c.fill();
    c.restore();
  }

  // --- graph frame shared by both graphs: white plot, gridlines, axes with arrowheads, tick labels, titles ---
  function frame(G, sy, ylab, fh) {
    const GX = (t) => G.x0 + t / T * (G.x1 - G.x0), GY = (y) => G.y0 - (y - sy.lo) / (sy.hi - sy.lo) * (G.y0 - G.y1);
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    const cd = narrow ? [2, G.y1 - 66, 596, G.y0 - G.y1 + 112] : [G === G1 ? 6 : 304, 160, 290, 232];
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(sk * w); p.rect(cd[0], cd[1] + 1, cd[2], cd[3], 10 * sk); }
    p.noStroke(); p.fill(255); p.rect(...cd, 10 * sk);
    p.stroke(227, 220, 203); p.strokeWeight(sk * 1);
    for (let s = 1; s <= T; s++) p.line(GX(s), G.y0, GX(s), G.y1);
    for (let y = sy.lo; y <= sy.hi + 1e-9; y += sy.step) p.line(G.x0, GY(y), G.x1, GY(y));
    p.stroke(...MUT); p.strokeWeight(sk * 1.5); p.line(G.x0, GY(0), G.x1, GY(0));
    p.stroke(...INKC); p.strokeWeight(sk * 2); p.line(G.x0, G.y0, G.x1 + 8, G.y0); p.line(G.x0, G.y0, G.x0, G.y1 - 8);
    p.noStroke(); p.fill(...INKC);
    p.triangle(G.x1 + 14, G.y0, G.x1 + 6, G.y0 - 4, G.x1 + 6, G.y0 + 4); p.triangle(G.x0, G.y1 - 14, G.x0 - 4, G.y1 - 6, G.x0 + 4, G.y1 - 6);
    for (let s = narrow ? 2 : 0; s <= T; s += (k > 1.5 ? 2 : 1)) lab(`$${s}$`, GX(s), G.y0 + 4 + fh, 'c', fh);
    let i = 0;
    for (let y = sy.lo; y <= sy.hi + 1e-9; y += sy.step, i++) if (narrow ? Math.round(y / sy.step) % 2 === 0 : (k <= 1.5 || i % 2 === 0 || Math.abs(y) < 1e-9)) lab(`$${tx(y, 0)}$`, G.x0 - 7, GY(y) + fh * 0.36, 'r', fh);
    lab('$t\\ (\\text{s})$', G.x1 + 16, G.y0 + 4 + fh, 'l', fh);
    if (narrow) lab(ylab, 6, G.y1 - 36, 'l', fh); else lab(ylab, G.x0 - 4, G.y1 - 18, 'r', fh);
    return { GX, GY };
  }

  // --- (t,x): the curve so far (with a soft glow), ghost dots at whole seconds, the present point and its tangent (slope = v) ---
  function graphX(q, sx, fh) {
    const { GX, GY } = frame(G1, sx, '$x\\ (\\text{m})$', fh);
    const curve = () => { p.beginShape(); for (let s = 0; s < tmax - 1e-9; s += 0.05) p.vertex(GX(s), GY(xAt(q, s))); p.vertex(GX(tmax), GY(xAt(q, tmax))); p.endShape(); };
    p.noFill(); p.strokeJoin(p.ROUND);
    if (tmax > 0) { p.stroke(...INKC, 26); p.strokeWeight(sk * 9); curve(); p.stroke(...INKC); p.strokeWeight(sk * 3); curve(); }   // a soft glow under the curve
    p.stroke(255); p.strokeWeight(sk * 1.5); p.fill(...INKC);
    for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) p.circle(GX(s), GY(xAt(q, s)), 7 * sk);
    // tangent at the present moment, ±1,2 s, clipped to the plot
    const x = xAt(q, tau), v = vAt(q, tau), ta = Math.max(0, tau - 1.2), tb = Math.min(T, tau + 1.2);
    const c = p.drawingContext; c.save(); c.beginPath(); c.rect(G1.x0, G1.y1, G1.x1 - G1.x0, G1.y0 - G1.y1); c.clip();
    p.stroke(...VEL); p.strokeWeight(sk * 2.5); c.setLineDash([7, 5]); p.line(GX(ta), GY(x + v * (ta - tau)), GX(tb), GY(x + v * (tb - tau))); c.setLineDash([]);
    c.restore();
    now(GX(tau), GY(x), INKC);
  }

  // --- (t,v): the line so far, the area under it to the present moment (= displacement), the present point ---
  function graphV(q, sv, fh) {
    const { GX, GY } = frame(G2, sv, '$v\\ (\\text{m/s})$', fh);
    if (tau > 0) {
      // the area from 0 to now, in two tints: v > 0 light blue (counts +), v < 0 a darker tint (counts −);
      // each polygon follows max(v,0) or min(v,0), so the sign change at v = 0 is exact (the line is straight)
      p.noStroke();
      for (const [lo, col] of [[false, [208, 230, 251, 215]], [true, [150, 172, 214, 215]]]) {
        const f = (t) => lo ? Math.min(vAt(q, t), 0) : Math.max(vAt(q, t), 0);
        if (Math.abs(f(0)) < 1e-9 && Math.abs(f(tau)) < 1e-9) continue;
        p.fill(...col); p.beginShape(); p.vertex(GX(0), GY(0));
        for (let s = 0; s < tau - 1e-9; s += 0.05) p.vertex(GX(s), GY(f(s)));
        p.vertex(GX(tau), GY(f(tau))); p.vertex(GX(tau), GY(0)); p.endShape(p.CLOSE);
      }
    }
    p.noFill();
    if (tmax > 0) { p.stroke(...VEL, 34); p.strokeWeight(sk * 9); p.line(GX(0), GY(q.v0), GX(tmax), GY(vAt(q, tmax))); p.stroke(...VEL); p.strokeWeight(sk * 3); p.line(GX(0), GY(q.v0), GX(tmax), GY(vAt(q, tmax))); }
    p.stroke(255); p.strokeWeight(sk * 1.5); p.fill(...VEL);
    for (let s = 0; s <= Math.min(T, Math.floor(tmax + 1e-9)); s++) p.circle(GX(s), GY(vAt(q, s)), 7 * sk);
    now(GX(tau), GY(vAt(q, tau)), VEL);
  }
  // the present moment on a graph: a halo and a ring (a ring spreads from it while the clock runs)
  function now(px, py, col) {
    p.noStroke(); p.fill(...col, 40); p.circle(px, py, 24 * sk);
    if (running) { const u = (p.millis() % 900) / 900; p.noFill(); p.stroke(...col, 150 * (1 - u)); p.strokeWeight(sk * 2); p.circle(px, py, (14 + 22 * u) * sk); }
    p.fill(255); p.stroke(...col); p.strokeWeight(sk * 3); p.circle(px, py, 11 * sk);
  }

  // every canvas text: drawn, its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  // gradient fill (raw canvas, inside save/restore so p5's own fill state is untouched)
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const g = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = g; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.restore();
  }
  const rgb = (u) => `rgb(${u.map((w) => Math.max(0, Math.min(255, Math.round(w)))).join(',')})`;
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal"): a comma in Finnish, a point in English
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (v, d) => { const s = (Math.abs(v) < 0.5 * Math.pow(10, -d) ? 0 : v).toFixed(d).replace('.', DEC); return s.startsWith('-') ? '-' + s.slice(1) : s; };
});
