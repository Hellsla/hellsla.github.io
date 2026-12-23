// fy4-13 Liikeyhtälö kytketyille kappaleille: two bodies joined by a light, inextensible string over a light, frictionless pulley.
// Situation 1 (karry): a cart m1 on a level table (no friction) is pulled by a hanging weight m2. Each body has its own equation:
// cart T = m1 a, weight m2 g − T = m2 a, so a = m2 g/(m1 + m2) and T = m1 m2 g/(m1 + m2) < m2 g.
// Situation 2 (kaksi): two bodies hang from the string; the heavier one falls, the lighter one rises, with the same acceleration:
// a = |m2 − m1| g/(m1 + m2) and T = 2 m1 m2 g/(m1 + m2), between the two weights. Air resistance and the pulley's mass are neglected.
// The run lasts until the bodies have moved 0,60 m (or never, if the masses in the second situation are equal). The speed select
// scales the simulated time only. The values (a, T, forces) are the model's, shown before the run too.
// Left (or top on a phone): the situation picture (tilannekuva) with the velocity (blue) and the acceleration (orange) beside the
// bodies, never forces. Right (or below): the force diagram (voimakuvio) of each body, a plain rectangle with every force from its
// point of application, all to one scale. On a phone (the sim's box under 500 px) the panels stack at the full 600 width.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, SMAX = 0.60, PX = 150;                                   // m/s²; the run length (m); px per metre in the situation picture
  const WHITE = [255, 255, 255], RED = [201, 42, 42], BLUE = [25, 113, 194], ORANGE = [232, 89, 12], INKC = [31, 41, 51], MUTEDC = [107, 116, 128];
  const M1 = ['0.3', '0.5', '1', '1.5'], M2 = ['0.3', '0.5', '0.6', '1'];
  let laid = false, narrow = false, S = 5, SW = 380, OX = 0, OY = 0, U = 1, HD = 200, SC = 1, HS = 400;   // px per newton; scene width; offsets of the panel being drawn
  let btn, selTapa, selM1, selM2, selSpeed, readout;
  let t = 0, running = false, done = false, labels = [], SCL = 1;                 // SCL: the scale of the panel being drawn (the situation picture is enlarged on a phone)

  const model = () => physics(selTapa.value() === 'kaksi', Number(selM1.value()), Number(selM2.value()));
  function physics(kaksi, m1, m2) {
    const M = m1 + m2, G1 = m1 * g, G2 = m2 * g;
    let a, T, sum1, sum2, dir;                                             // dir: +1 when the body on the right (m2) goes down, −1 when m1 does (second situation)
    if (!kaksi) { a = G2 / M; T = m1 * a; sum1 = T; sum2 = G2 - T; dir = 1; }
    else { dir = m2 >= m1 ? 1 : -1; a = Math.abs(m2 - m1) * g / M; T = 2 * m1 * m2 * g / M; sum1 = dir > 0 ? T - G1 : G1 - T; sum2 = dir > 0 ? G2 - T : T - G2; }
    return { kaksi, m1, m2, G1, G2, a, T, sum1, sum2, dir };
  }
  const restart = () => { t = 0; running = false; done = false; };
  const tEnd = (M) => (M.a > 1e-9 ? Math.sqrt(2 * SMAX / M.a) : 0);
  const fmtM = (m) => (m < 1 ? m.toFixed(2) : m.toFixed(1)).replace('.', DECP);

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { const M = model(); if (M.a < 1e-9) return; if (done) { restart(); running = true; } else running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const lt = p.createElement('label').parent(controls); p.createSpan(__('tapa')).parent(lt); selTapa = p.createSelect().parent(lt);
    selTapa.option(__('karry'), 'karry'); selTapa.option(__('kaksi'), 'kaksi');
    const l1 = p.createElement('label').parent(controls); p.createSpan('').parent(l1).html(__('m1')); selM1 = p.createSelect().parent(l1);
    for (const m of M1) selM1.option(fmtM(Number(m)) + ' kg', m);
    selM1.selected('1');
    const l2 = p.createElement('label').parent(controls); p.createSpan('').parent(l2).html(__('m2')); selM2 = p.createSelect().parent(l2);
    for (const m of M2) selM2.option(fmtM(Number(m)) + ' kg', m);
    selM2.selected('0.5');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.2'); selSpeed.option(__('normaali'), '0.4'); selSpeed.option(__('nopea'), '1'); selSpeed.selected('0.4');
    for (const e of [selTapa.elt, selM1.elt, selM2.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    window.addEventListener('resize', () => p.redraw());
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { tapa: { input: selTapa.elt, unit: '' }, m1: { input: selM1.elt, unit: 'kg' }, m2: { input: selM2.elt, unit: 'kg' } },
      reset: () => { selTapa.selected('karry'); selM1.selected('1'); selM2.selected('0.5'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const M = model(), te = tEnd(M);
    if (running) {
      t = Math.min(t + Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value()), te);
      if (t >= te - 1e-9) { running = false; done = true; }
    }
    const s = M.a * t * t / 2, v = M.a * t;
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__(M.kaksi ? 'lukemat2' : 'lukemat1', { G1: tx(M.G1, 2), G2: tx(M.G2, 2), T: tx(M.T, 2), s1: tx(M.sum1, 2), s2: tx(M.sum2, 2), a: tx(M.a, 2), v: tx(v, 2), t: tx(t, 2) }));
    window.simState = { tapa: selTapa.value(), m1: M.m1, m2: M.m2, G1: M.G1, G2: M.G2, N: M.kaksi ? null : M.G1, T: M.T, a: M.a, sumF1: M.sum1, sumF2: M.sum2,
                        s, v, t, running, done, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    setLayout(cw < 500);
    U = narrow ? 0.8 * k : Math.max(1, k * 0.8);
    const fh = narrow ? Math.round(14 * k) : Math.round(14 * k);                        // about 14 CSS px on screen
    labels = [];
    p.background(250);
    const U0 = U;
    OX = narrow ? (600 - SW * SC) / 2 : 0; OY = 0; U = U0 / SC; SCL = SC; p.push(); p.translate(OX, OY); p.scale(SC); situation(M, s, v, fh / SC); p.pop();
    U = U0; OX = 0; SCL = 1; diagrams(M, fh);
    window.simState.labels = labels;
  };

  // wide screen: the 600×400 picture; phone (the sim's box under 500 px): the panels stacked at the full 600 width, so labels stay readable
  function setLayout(n) {
    if (n === narrow && laid) return;
    laid = true; narrow = n;
    if (n) { HD = 400; SC = 1.35; HS = Math.round(400 * SC); p.resizeCanvas(600, HS + 2 * HD); }
    else { HD = 200; SC = 1; HS = 400; p.resizeCanvas(600, 400); }
  }

  // --- the situation picture: lab wall, floor, table (or ceiling bracket), pulley, string, cart and weights; v and a beside
  // the moving bodies. Drawing only: every position, size and label is where it was. ---
  const STEEL = [[176, 182, 188], [132, 138, 146], [96, 102, 110]], WOOD = [[236, 204, 144], [217, 178, 106], [192, 152, 84]];
  function situation(M, s, v, fh) {
    const c = p.drawingContext;
    grect(0, 0, SW, 372, [[236, 242, 248], [228, 234, 241], [220, 228, 237]], 0);                 // the wall, with a soft pool of light
    c.save(); const lg = c.createRadialGradient(SW / 2, 150, 20, SW / 2, 150, 260); lg.addColorStop(0, 'rgba(255,255,255,0.6)'); lg.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = lg; c.fillRect(0, 0, SW, 372); c.restore();
    grect(0, 364, SW, 8, [[206, 214, 224], [190, 199, 210]], 0);                                  // the skirting board
    grect(0, 372, SW, 28, [[238, 208, 148], [224, 188, 118], [206, 168, 98]], 0);                 // the floor
    p.stroke(255, 255, 255, 120); p.strokeWeight(1); p.line(0, 373.5, SW, 373.5);
    const sp = s * PX;
    if (!M.kaksi) {
      const TOP = 200, PXC = 304, PYC = 184, PR = 13;
      shadow(155, 373, 150, 0.06, 0.3);                                                          // the table's shadow on the floor
      grect(30, TOP + 14, 16, 158, [[205, 165, 92], [180, 140, 72]], 2); grect(236, TOP + 14, 16, 158, [[205, 165, 92], [180, 140, 72]], 2);
      for (const lx of [30, 236]) { p.noStroke(); p.fill(255, 255, 255, 60); p.rect(lx + 2, TOP + 15, 3, 156); p.fill(80, 50, 10, 50); p.rect(lx + 1, TOP + 14, 14, 6); }
      grect(14, TOP, 284, 14, WOOD, 2);                                                          // the table top: a lit upper edge, a darker lower one
      p.stroke(255, 255, 255, 170); p.strokeWeight(1.2); p.line(17, TOP + 1.6, 295, TOP + 1.6);
      p.stroke(120, 84, 30, 120); p.strokeWeight(1); p.line(17, TOP + 10.5, 295, TOP + 10.5);
      p.stroke(...INKC); p.strokeWeight(1.5 * U); p.line(0, 372, SW, 372);
      p.strokeCap(p.SQUARE);                                                                     // the clamp rod: steel with a glint
      p.stroke(92, 98, 106); p.strokeWeight(5 * U); p.line(PXC - 8, TOP + 3, PXC - 8, PYC + 4);
      p.stroke(190, 196, 204); p.strokeWeight(1.6 * U); p.line(PXC - 9, TOP + 3, PXC - 9, PYC + 4);
      p.strokeCap(p.ROUND);
      const cx = 56 + sp, cr = cx + 64;                                                          // the cart: left end and right end
      const hh = 20 + 22 * M.m2, hy = 232 + sp;                                                  // the hanging weight
      pulley(PXC, PYC, PR, sp / PR);
      string(() => { p.line(cr, TOP - 29, PXC, TOP - 29); p.arc(PXC, PYC, 2 * PR, 2 * PR, -p.HALF_PI, 0); p.line(PXC + PR, PYC, PXC + PR, hy); });
      shadow(cx + 32, TOP + 0.5, 40, 0.09, 0.45);
      const nb = { 0.3: 0, 0.5: 1, 1: 2, 1.5: 3 }[M.m1];
      for (let i = 0; i < nb; i++) { const bx = cx + 10 + (i % 2) * 22, by = TOP - 47 - Math.floor(i / 2) * 12;
        grect(bx, by, 20, 12, STEEL, 1.5); p.stroke(255, 255, 255, 150); p.strokeWeight(1); p.line(bx + 3, by + 2.5, bx + 17, by + 2.5); }
      for (const wx of [cx + 14, cx + 50]) wheel(wx, TOP - 8, 8, sp / 8);
      c.save(); c.lineJoin = 'round'; c.lineCap = 'round';                                       // the cart's body: glossy blue, a dark outline in its own hue
      const bg = c.createLinearGradient(0, TOP - 35, 0, TOP - 14); bg.addColorStop(0, 'rgb(170,206,238)'); bg.addColorStop(0.45, 'rgb(104,154,204)'); bg.addColorStop(1, 'rgb(60,108,160)');
      c.fillStyle = bg; c.strokeStyle = 'rgb(30,70,112)'; c.lineWidth = 1.4; c.beginPath(); c.roundRect(cx, TOP - 35, 64, 21, 3.5); c.fill(); c.stroke();
      c.strokeStyle = 'rgba(255,255,255,0.6)'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(cx + 5, TOP - 31.5); c.lineTo(cx + 59, TOP - 31.5); c.stroke();
      c.fillStyle = 'rgb(60,66,74)'; c.beginPath(); c.arc(cr, TOP - 29, 2.2, 0, 2 * Math.PI); c.fill(); c.restore();   // where the string is tied
      weight(PXC + PR - 18, hy, 36, hh);
      lab('$m_1$', cx + 32, TOP - 21 + fh * 0.36, 'c', fh, WHITE); lab('$m_2$', PXC + PR, hy + hh / 2 + fh * 0.36, 'c', fh, WHITE);
      motion(cx + 32, 112, v, 14, BLUE, '$\\overline{v}$', fh);
      if (t > 0) motion(cx + 32, 84, M.a, 5.8, ORANGE, '$\\overline{a}$', fh);
      if (t > 0) fallArrows(PXC + PR + 24, hy, hh, v, M.a, fh, 1, true);
    } else {
      const PCX = 190, PCY = 66, PR = 28, X1 = PCX - PR, X2 = PCX + PR;
      p.stroke(...INKC); p.strokeWeight(1.5 * U); p.line(0, 372, SW, 372);
      grect(120, 8, 140, 12, [[176, 182, 188], [132, 138, 146], [100, 106, 114]], 2);         // the ceiling bracket, bolted at both ends
      p.stroke(255, 255, 255, 150); p.strokeWeight(1); p.line(123, 10.2, 257, 10.2);
      p.noStroke(); for (const bx of [130, 250]) { p.fill(70, 76, 84); p.circle(bx, 14, 5); p.fill(214, 220, 226); p.circle(bx - 0.6, 13.4, 2); }
      p.strokeCap(p.SQUARE);
      p.stroke(92, 98, 106); p.strokeWeight(5 * U); p.line(PCX, 20, PCX, PCY);
      p.stroke(190, 196, 204); p.strokeWeight(1.6 * U); p.line(PCX - 1, 20, PCX - 1, PCY);
      p.strokeCap(p.ROUND);
      const h1 = 18 + 22 * M.m1, h2 = 18 + 22 * M.m2;
      const y1 = 200 - M.dir * sp, y2 = 200 + M.dir * sp;                                      // tops of the bodies: m2 down for dir = +1
      pulley(PCX, PCY, PR, M.dir * sp / PR);
      string(() => { p.line(X1, PCY, X1, y1); p.line(X2, PCY, X2, y2); p.arc(PCX, PCY, 2 * PR, 2 * PR, p.PI, 2 * p.PI); });
      weight(X1 - 18, y1, 36, h1); weight(X2 - 18, y2, 36, h2);
      lab('$m_1$', X1, y1 + h1 / 2 + fh * 0.36, 'c', fh, WHITE); lab('$m_2$', X2, y2 + h2 / 2 + fh * 0.36, 'c', fh, WHITE);
      if (t > 0 && M.a > 1e-9) { fallArrows(X1 - 32, y1, h1, M.dir > 0 ? -v : v, M.dir > 0 ? -M.a : M.a, fh, -1); fallArrows(X2 + 32, y2, h2, M.dir > 0 ? v : -v, M.dir > 0 ? M.a : -M.a, fh, 1); }
    }
    const ty = (narrow ? fh + 2 : 22) + (M.kaksi ? 3 * fh : 0);                              // below the ceiling bracket in the second situation
    lab(__('tilannekuva'), 10, ty, 'l', fh, INKC);
    lab(`$t = ${tx(t, 2)}\\,\\text{s}$`, SW - 8, ty, 'r', fh, INKC);
  }
  // a soft flat shadow: centre, half-width, flattening and strength
  function shadow(cx, cy, r, flat, al) {
    const c = p.drawingContext; c.save(); c.translate(cx, cy); c.scale(1, flat); const sh = c.createRadialGradient(0, 0, 2, 0, 0, r);
    sh.addColorStop(0, `rgba(0,0,0,${al})`); sh.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sh; c.beginPath(); c.arc(0, 0, r, 0, 2 * Math.PI); c.fill(); c.restore();
  }
  // the string: a dark edge and a lighter core, along the same path as before
  function string(path) {
    p.noFill(); p.strokeCap(p.SQUARE);
    p.stroke(88, 62, 30); p.strokeWeight(2.6 * U); path();
    p.stroke(176, 136, 84); p.strokeWeight(1.1 * U); path();
    p.strokeCap(p.ROUND);
  }
  // a wheel of the cart: tyre, bright hub and a mark that turns by rot
  function wheel(x, y, r, rot) {
    const c = p.drawingContext; c.save(); c.lineCap = 'round';
    c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(10,10,12)'; c.lineWidth = 1; c.beginPath(); c.arc(x, y, r, 0, 2 * Math.PI); c.fill(); c.stroke();
    const rg = c.createRadialGradient(x - 0.2 * r, y - 0.2 * r, 0.3, x, y, 0.6 * r); rg.addColorStop(0, 'rgb(255,255,255)'); rg.addColorStop(1, 'rgb(196,204,212)');
    c.fillStyle = rg; c.beginPath(); c.arc(x, y, 0.56 * r, 0, 2 * Math.PI); c.fill();
    c.strokeStyle = 'rgb(40,46,54)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(x - 0.46 * r * Math.cos(rot), y - 0.46 * r * Math.sin(rot)); c.lineTo(x + 0.46 * r * Math.cos(rot), y + 0.46 * r * Math.sin(rot)); c.stroke();
    c.restore();
  }
  // a hanging weight: steel lit from above, a glint down its left side, a small eye for the string on top
  function weight(x, y, w, h) {
    p.noFill(); p.stroke(70, 76, 84); p.strokeWeight(1.6); p.circle(x + w / 2, y - 1.5, 5);
    grect(x, y, w, h, [[170, 176, 182], [128, 134, 142], [96, 102, 110]], 3);
    p.noStroke(); p.fill(255, 255, 255, 70); p.rect(x + 3, y + 3, 3, h - 6, 1.5);
    p.stroke(255, 255, 255, 130); p.strokeWeight(1); p.line(x + 4, y + 2, x + w - 4, y + 2);
  }
  // a thin arrow with an open head (a velocity or an acceleration, never a force), on a white edge over the picture
  function openArrow(x1, y1, x2, y2, col) {
    const a = Math.atan2(y2 - y1, x2 - x1), hx = (q) => x2 - 9.4 * U * Math.cos(a + q), hy = (q) => y2 - 9.4 * U * Math.sin(a + q);
    p.noFill(); p.strokeJoin(p.ROUND);
    for (const [cc, w] of [[[255, 255, 255, 225], 5.2 * U], [col, 2.5 * U]]) {
      p.stroke(...cc); p.strokeWeight(w); p.line(x1, y1, x2, y2);
      p.beginShape(); p.vertex(hx(0.56), hy(0.56)); p.vertex(x2, y2); p.vertex(hx(-0.56), hy(-0.56)); p.endShape();
    }
  }
  // a horizontal thin arrow with an open head, in the situation picture (positive = right)
  function motion(x0, y, val, scale, col, name, fh) {
    if (Math.abs(val) < 0.02) return;
    const L = Math.max(10, Math.min(Math.abs(val) * scale, 120)), x2 = x0 + Math.sign(val) * L;
    openArrow(x0, y, x2, y, col);
    lab(name, x2 + Math.sign(val) * 6, y + fh * 0.36, val > 0 ? 'l' : 'r', fh, col);
  }
  // vertical thin arrows beside a hanging body: velocity (blue, nearer the body) and acceleration (orange); val > 0 downward
  function fallArrows(x, y, h, v, a, fh, side, vBeside) {      // vBeside: under its tip the label v would meet the floor
    const yc = y + h / 2;
    const arr = (xx, val, scale, col, name) => {
      if (Math.abs(val) < 0.02) return;
      const L = Math.max(10, Math.min(Math.abs(val) * scale, 44)), d = Math.sign(val), y2 = yc + d * L;
      openArrow(xx, yc, xx, y2, col);
      if (col === ORANGE) lab(name, xx + side * 7, (yc + y2) / 2 + fh * 0.36, side > 0 ? 'l' : 'r', fh, col);
      else if (vBeside) lab(name, xx + side * 5, (yc + y2) / 2 + fh * 0.36, side > 0 ? 'l' : 'r', fh, col);
      else lab(name, xx, d > 0 ? y2 + 6 + fh * 0.8 : y2 - 6, 'c', fh, col);
    };
    arr(x, v, 14, BLUE, '$\\overline{v}$'); arr(x + side * 24, a, 5.8, ORANGE, '$\\overline{a}$');
  }
  // the pulley: a steel rim with the string's groove, a pale disc with three spokes that turn with the string, an axle
  function pulley(x, y, r, rot) {
    const c = p.drawingContext; c.save();
    const rg = c.createRadialGradient(x - 0.35 * r, y - 0.4 * r, 1, x, y, r); rg.addColorStop(0, 'rgb(232,236,240)'); rg.addColorStop(1, 'rgb(160,170,182)');
    c.fillStyle = rg; c.strokeStyle = 'rgb(31,41,51)'; c.lineWidth = 2 * U; c.beginPath(); c.arc(x, y, r, 0, 2 * Math.PI); c.fill(); c.stroke();
    const ri = r - 5; c.fillStyle = 'rgb(250,251,252)'; c.strokeStyle = 'rgb(138,150,163)'; c.lineWidth = 1.5 * U; c.beginPath(); c.arc(x, y, ri, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.strokeStyle = 'rgb(150,160,172)'; c.lineWidth = Math.max(1.2, r * 0.09); c.lineCap = 'round';
    for (const q of [0, 2 * Math.PI / 3, 4 * Math.PI / 3]) { c.beginPath(); c.moveTo(x, y); c.lineTo(x + (ri - 1.5) * Math.cos(rot + q), y + (ri - 1.5) * Math.sin(rot + q)); c.stroke(); }
    c.fillStyle = 'rgb(31,41,51)'; c.beginPath(); c.arc(x, y, 2.5, 0, 2 * Math.PI); c.fill();
    c.fillStyle = 'rgba(255,255,255,0.8)'; c.beginPath(); c.arc(x - 0.7, y - 0.7, 0.9, 0, 2 * Math.PI); c.fill(); c.restore();
  }

  // --- the force diagrams: each body a plain rectangle, every force from its point of application, one scale for both ---
  function diagrams(M, fh) {
    const x0 = narrow ? 0 : 380, w = narrow ? 600 : 220, cx = x0 + (narrow ? 340 : 75), y0 = narrow ? HS : 0;
    const tM = fh * 2.4, bM = fh * 2.1, avail = HD - tM - bM, hc = narrow ? 64 : 40, hh = hc;
    // one scale for both bodies of the situation, chosen so that the longest arrows fill the panel: T1 and G2 compare directly
    let Smin = 1e9;
    const P = M;
    if (!M.kaksi) Smin = Math.min((avail + hc / 2) / (2 * P.G1), (avail - hh / 2) / (P.T + P.G2));
    else Smin = Math.min((avail - hh / 2) / (P.T + P.G1), (avail - hh / 2) / (P.T + P.G2));
    S = Smin;
    for (const [i, top] of [[1, y0], [2, y0 + HD]]) {
      OX = 0; OY = top;
      p.push(); p.translate(0, top);
      p.noStroke(); p.fill(255); p.rect(x0, 0, w, HD);
      p.stroke(220); p.strokeWeight(1); p.line(x0, 0, x0 + w, 0); if (!narrow) p.line(x0, 0, x0, HD);
      const title = i === 1 ? (M.kaksi ? __('vk1_kaksi') : __('vk1')) : (M.kaksi ? __('vk2_kaksi') : __('vk2'));
      lab(title, x0 + 10, fh + 2, 'l', fh, INKC);
      if (i === 1 && !M.kaksi) cartDiagram(M, cx, tM + S * M.G1 - hc / 2, fh, hc);
      else { const T = M.T; hangDiagram(M, i, cx, tM + hh / 2 + S * T, fh, hh); }
      p.pop();
    }
    OX = 0; OY = 0;
  }
  function cartDiagram(M, cx, cy, fh, h) {
    const w = Math.round(h * 2.2), lo = 8 + fh * 0.8;
    p.fill(246, 241, 230); p.stroke(...INKC); p.strokeWeight(2.5 * U); p.rect(cx - w / 2, cy - h / 2, w, h);
    arrow([cx, cy], [0, -M.G1], '$\\overline{G}_1$', fh, [0, fh * 1.0 + 2]);
    arrow([cx - w / 4, cy + h / 2], [0, M.G1], '$\\overline{N}$', fh, [-lo, 0]);
    arrow([cx + w / 2, cy], [M.T, 0], '$\\overline{T}_1$', fh, [0, fh * 1.2]);
  }
  function hangDiagram(M, i, cx, cy, fh, h) {
    const w = Math.round(h * 1.5), lo = 10 + fh * 0.9, G = i === 1 ? M.G1 : M.G2, sub = i === 1 ? '1' : '2';
    p.fill(246, 241, 230); p.stroke(...INKC); p.strokeWeight(2.5 * U); p.rect(cx - w / 2, cy - h / 2, w, h);
    arrow([cx, cy], [0, -G], `$\\overline{G}_${sub}$`, fh, [lo, fh * 0.3]);
    arrow([cx, cy - h / 2], [0, M.T], `$\\overline{T}_${sub}$`, fh, [lo, fh * 0.3]);
  }
  function arrow(at, vec, name, fh, off) {
    const x2 = at[0] + vec[0] * S, y2 = at[1] - vec[1] * S, L = Math.hypot(x2 - at[0], y2 - at[1]);
    if (L < 1) return;
    const a = Math.atan2(y2 - at[1], x2 - at[0]), H = Math.min(11 * U, L * 0.7);
    p.stroke(...RED); p.strokeWeight(3.5 * U); p.line(at[0], at[1], x2 - H * 0.8 * Math.cos(a), y2 - H * 0.8 * Math.sin(a));
    p.noStroke(); p.fill(...RED);
    p.triangle(x2, y2, x2 - H * Math.cos(a - 0.4), y2 - H * Math.sin(a - 0.4), x2 - H * Math.cos(a + 0.4), y2 - H * Math.sin(a + 0.4));
    lab(name, x2 + off[0], y2 + off[1] + fh * 0.36, 'c', fh, RED);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0: OX + x0 * SCL, y0: OY + (y - 0.75 * size) * SCL, x1: OX + (x0 + w) * SCL, y1: OY + (y + 0.25 * size) * SCL });
  }
  function grect(x, y, w, h, stops, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, x, y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const DECP = DEC === '.' ? '.' : ',';
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
