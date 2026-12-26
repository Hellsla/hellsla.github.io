// fy4-9 Liikemäärä ja impulssi: a laboratory cart runs to the right (+x) and hits a bumper at the wall. The physics is in
// model.js (window.FY49Model, tested by tests/models/fy4-9.test.js): the bumper's force F_x = −k c points to the left, a
// crushable bumper ("pysahtyy") gives a whole smooth pulse and the cart stays at rest, a spring bumper ("kimpoaa") turns the
// cart back. This file only draws the model's state and records the earlier runs.
// Top: the situation picture with the cart's velocity (blue), momentum (purple) and the bumper's force on it (red), each
// drawn from its signed x-component. Bottom: the (t, F_x) graph. The force on the cart points to the left, so its curve
// lies below the time axis, and the signed area between the curve and the axis (shaded) is the impulse I_x = Δp_x. The
// scale follows the largest force of the shown runs, so no curve is cut. Up to three earlier runs are grey.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const MD = window.FY49Model, DT = 1e-4, XW = 1.50, LC = 0.25;              // the model; wall (m); cart length (m)
  const RED = [201, 42, 42], BLUE = [25, 113, 194], PURPLE = [112, 72, 232], INKC = [31, 41, 51], MUTEDC = [107, 116, 128];
  const HN = { sc: 280, gr: 390 };                                              // stacked panel heights on a phone
  let laid = false, narrow = false, OY = 0, U = 1;
  const SC = { h: 150, x0: 26, S: 340, gy: 122 };                               // scene: height, x px of 0 m, px per metre, track top
  const GR = { h: 250, x0: 74, x1: 494, y0: 40, y1: 222 };                      // graph: plot area in panel coordinates (y0 the top, y1 the bottom)
  let btn, slV, lV, selM, selB, selT, selSpeed, readout;
  let S = null, running = false, old = [], labels = [], recorded = false;

  const P = () => ({ m: Number(selM.value()), v1: Number(slV.value()), b: selB.value(), ty: selT.value() });
  function restart() { const M = P(); S = MD.create(M.m, M.v1, M.b, M.ty); running = false; recorded = false; }
  function step(dt) {
    MD.step(S, dt);
    if (S.ended && !recorded) { recorded = true; old.push({ curve: S.curve.slice(), peak: Math.abs(S.Fmin) }); if (old.length > 4) old.shift(); }   // the run itself plus three earlier ones
    if (S.done) running = false;
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (S.done) { restart(); running = true; } else running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const l1 = p.createElement('label').parent(controls); lV = p.createSpan('').parent(l1); slV = p.createSlider(0.5, 2, 2, 0.5).parent(l1);
    const lm = p.createElement('label').parent(controls); p.createSpan(__('massa')).parent(lm); selM = p.createSelect().parent(lm);
    for (const [v, d] of [[0.5, 2], [1, 1], [2, 1]]) selM.option(`${v.toFixed(d).replace('.', DEC === '.' ? '.' : ',')} kg`, String(v)); selM.selected('1');
    const lb = p.createElement('label').parent(controls); p.createSpan(__('puskuri')).parent(lb); selB = p.createSelect().parent(lb);
    for (const b of ['kova', 'keski', 'pehmea']) selB.option(__(b), b);
    selB.selected('kova');
    const lt = p.createElement('label').parent(controls); p.createSpan(__('tormays')).parent(lt); selT = p.createSelect().parent(lt);
    selT.option(__('pysahtyy'), 'pysahtyy'); selT.option(__('kimpoaa'), 'kimpoaa'); selT.selected('pysahtyy');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.1'); selSpeed.option(__('normaali'), '0.25'); selSpeed.option(__('nopea'), '1'); selSpeed.selected('0.25');
    for (const e of [slV.elt, selM.elt, selB.elt, selT.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    window.addEventListener('resize', () => p.redraw());
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { m: { input: selM.elt, unit: 'kg' }, v1: { input: slV.elt, unit: 'm/s' }, puskuri: { input: selB.elt, unit: '' }, tormays: { input: selT.elt, unit: '' } },
      reset: () => { slV.value(2); selM.selected('1'); selB.selected('kova'); selT.selected('pysahtyy'); old = []; restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    if (setLayout(cw < 500)) setTimeout(() => p.redraw(), 0);                     // the canvas was resized: draw it again once it has settled
    if (running) {
      let left = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value());
      while (left > 1e-12 && running) { const d = Math.min(DT, left); step(d); left -= d; }
    }
    const F = MD.Fx(S), p1 = S.m * S.v1, done = S.done, kesto = S.kesto, v2 = S.v2;
    const Fmax = kesto === null ? null : Math.abs(S.Fmin);
    lV.html(__('alkunopeus', { v: tx(S.v1, 1) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const q = (val, d) => val === null ? '\\ldots' : tx(val, d);
    readout.html(__('lukemat', { dt: q(kesto, 4), Fm: q(Fmax, 1), I: q(S.imp, 2), v1: tx(S.v1, 2), v2: q(v2, 2),
                                 p1: tx(p1, 2), p2: q(v2 === null ? null : S.m * v2, 2), dp: q(v2 === null ? null : S.m * v2 - p1, 2) }));
    const E = MD.energy(S);
    window.simState = { m: S.m, v1: S.v1, puskuri: S.b, k: S.k, tormays: S.ty, t: S.t, x: S.x, v: S.v, p: S.m * S.v, F, Fx: F, running, done,
                        dt: kesto, Fmax, I: S.imp, v2, p1, p2: v2 === null ? null : S.m * v2, dp: v2 === null ? null : S.m * v2 - p1,
                        Ek: E.Ek, Eb: E.Eb, crush: S.crush, scale: null, labels: null };
    U = narrow ? 0.8 * k : Math.max(1, k * 0.8);
    const fh = narrow ? Math.round(14 * k) : Math.round(13 * k);                  // phone: about 14 CSS px on screen
    labels = [];
    p.background(250);
    OY = 0; p.push(); scene(F, fh); p.pop();
    OY = SC.h; p.push(); p.translate(0, OY); graph(fh); p.pop();
    window.simState.labels = labels;
  };

  // wide screen: the scene above the graph in 600×400; phone (the sim's box under 500 px): both panels taller, larger text
  function setLayout(n) {
    if (n === narrow && laid) return false;
    laid = true; narrow = n;
    if (n) { Object.assign(SC, { h: HN.sc, x0: 26, S: 340, gy: 244 }); Object.assign(GR, { h: HN.gr, x0: 112, x1: 470, y0: 70, y1: 350 }); p.resizeCanvas(600, HN.sc + HN.gr); }
    else { Object.assign(SC, { h: 150, x0: 26, S: 340, gy: 122 }); Object.assign(GR, { h: 250, x0: 74, x1: 494, y0: 40, y1: 222 }); p.resizeCanvas(600, 400); }
    return true;
  }
  const X = (xm) => SC.x0 + xm * SC.S;

  // --- the scene: the lab wall and bench, the track, the wall with its bumper, the cart and its arrows. Drawing only:
  // every position is X(x) and the sizes are as before. ---
  function scene(F, fh) {
    const c = p.drawingContext, tb = SC.gy + 10 * U;                               // tb: the bench top (the track's foot)
    // the lab wall, lit from above, with a soft pool of light behind the track
    grect(0, 0, 600, tb, [[224, 235, 244], [240, 242, 238], [247, 242, 231]], 0);
    c.save(); const lg = c.createRadialGradient(300, SC.gy - 30 * U, 10, 300, SC.gy - 30 * U, 330);
    lg.addColorStop(0, 'rgba(255,255,255,0.6)'); lg.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = lg; c.fillRect(0, 0, 600, tb); c.restore();
    // the bench: wood, lighter at its front edge line, and the track's soft shadow on it
    grect(0, tb, 600, SC.h - tb, [[240, 212, 154], [228, 194, 128], [208, 172, 108]], 0);
    p.stroke(255, 255, 255, 150); p.strokeWeight(1); p.line(0, tb + 0.5, 600, tb + 0.5);
    c.save(); const sg = c.createLinearGradient(0, tb, 0, tb + 5 * U); sg.addColorStop(0, 'rgba(60,40,10,0.28)'); sg.addColorStop(1, 'rgba(60,40,10,0)');
    c.fillStyle = sg; c.fillRect(X(0) - 10, tb, X(XW) - X(0) + 10, 5 * U); c.restore();
    // the aluminium track: a bright top face, a groove and a darker foot
    grect(X(0) - 10, SC.gy, X(XW) - X(0) + 10, 10 * U, [[230, 235, 240], [190, 198, 207], [146, 156, 168]], 0);
    p.strokeCap(p.SQUARE);
    p.stroke(255, 255, 255, 190); p.strokeWeight(1.2 * U); p.line(X(0) - 10, SC.gy + 1.8 * U, X(XW), SC.gy + 1.8 * U);
    p.stroke(31, 41, 51, 60); p.strokeWeight(1 * U); p.line(X(0) - 10, SC.gy + 6 * U, X(XW), SC.gy + 6 * U);
    p.noStroke(); p.fill(31, 41, 51, 70); p.rect(X(0) - 10, SC.gy, 3 * U, 10 * U);
    p.stroke(...MUTEDC); p.strokeWeight(1.5 * U); p.line(X(0) - 10, SC.gy, X(XW), SC.gy);
    p.strokeCap(p.ROUND);
    // the wall, hatched: a block that is darker away from its face
    const wx = X(XW), wt = SC.gy - 70 * U, M = { ty: S.ty, b: S.b, m: S.m };
    c.save(); const wg = c.createLinearGradient(wx, 0, 588, 0); wg.addColorStop(0, 'rgb(218,211,196)'); wg.addColorStop(1, 'rgb(184,176,158)');
    c.fillStyle = wg; c.fillRect(wx, wt, 600 - wx - 12, tb - wt); c.restore();
    p.stroke(255, 255, 255, 160); p.strokeWeight(1); p.line(wx, wt + 0.5, 588, wt + 0.5);
    p.stroke(...INKC); p.strokeWeight(2 * U); p.line(wx, wt, wx, SC.gy + 10 * U);
    p.strokeWeight(1.2 * U); for (let yy = wt + 8 * U; yy < SC.gy + 10 * U; yy += 12 * U) p.line(wx + 2, yy + 10 * U, Math.min(wx + 14 * U, 588), yy);
    // the bumper: a spring (kimpoaa) or a crushable block (pysahtyy) between the wall and its plate
    const cc = M.ty === 'pysahtyy' && S.ended ? S.crush : Math.max(S.x - MD.XB, 0), pxp = X(MD.XB + cc), by = SC.gy - 18 * U, bh = 22 * U;
    const sw = { kova: 4, keski: 2.6, pehmea: 1.6 }[M.b] * U;
    if (M.ty === 'kimpoaa') {                                                       // a steel coil: dark edge, metal, a glint on its upper side
      const coil = (dy) => { p.beginShape(); const nz = 9;
        for (let i = 0; i <= nz * 2; i++) { const xx = pxp + (wx - pxp) * i / (nz * 2); p.vertex(xx, by + dy + (i === 0 || i === nz * 2 ? 0 : (i % 2 ? -bh / 2 : bh / 2))); } p.endShape(); };
      p.noFill(); p.strokeJoin(p.ROUND);
      p.stroke(62, 70, 80); p.strokeWeight(sw + 1.4 * U); coil(0);
      p.stroke(150, 158, 168); p.strokeWeight(sw); coil(0);
      p.stroke(255, 255, 255, 170); p.strokeWeight(Math.max(0.8, sw * 0.3)); coil(-sw * 0.22);
    } else {                                                                        // foam: lit from above, the same seven folds
      grect(pxp, by - bh / 2, wx - pxp, bh, [[250, 236, 204], [241, 223, 181], [222, 196, 142]], 0);
      p.noFill(); p.stroke(...INKC); p.strokeWeight(1.5 * U); p.rect(pxp, by - bh / 2, wx - pxp, bh);
      p.stroke(169, 122, 53); p.strokeWeight(sw * 0.6); const nh = 7;
      for (let i = 1; i < nh; i++) { const xx = pxp + (wx - pxp) * i / nh; p.line(xx, by - bh / 2 + 2, xx, by + bh / 2 - 2); }
    }
    p.noStroke(); p.fill(...INKC); p.rect(pxp - 4 * U, by - bh * 0.75, 4 * U, bh * 1.5, 1);
    p.fill(255, 255, 255, 70); p.rect(pxp - 4 * U, by - bh * 0.75, 1.2 * U, bh * 1.5, 1);
    // the cart: a soft shadow on the track, wheels whose hub marks turn with the distance (rolling without slipping),
    // a glossy blue body and a steel load block (taller for a larger mass, as before)
    const xf = X(S.x), xb = X(S.x - LC), cy = SC.gy - 9 * U, ch = 26 * U, cw = xf - xb;
    c.save(); c.translate((xf + xb) / 2, SC.gy + 0.8 * U); c.scale(1, 0.09); const sh = c.createRadialGradient(0, 0, 2, 0, 0, cw * 0.6);
    sh.addColorStop(0, 'rgba(0,0,0,0.5)'); sh.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sh; c.beginPath(); c.arc(0, 0, cw * 0.6, 0, 2 * Math.PI); c.fill(); c.restore();
    const rot = S.x * SC.S / (5.5 * U);
    for (const wxc of [xb + 0.22 * cw, xb + 0.78 * cw]) {
      const wy = SC.gy - 5 * U; c.save();
      c.fillStyle = 'rgb(34,36,40)'; c.strokeStyle = 'rgb(10,10,12)'; c.lineWidth = 1; c.beginPath(); c.arc(wxc, wy, 5.5 * U, 0, 2 * Math.PI); c.fill(); c.stroke();
      const rg = c.createRadialGradient(wxc - U, wy - U, 0.3, wxc, wy, 3.4 * U); rg.addColorStop(0, 'rgb(255,255,255)'); rg.addColorStop(1, 'rgb(200,207,216)');
      c.fillStyle = rg; c.beginPath(); c.arc(wxc, wy, 3 * U, 0, 2 * Math.PI); c.fill();
      c.strokeStyle = 'rgb(40,46,54)'; c.lineWidth = 1.4 * U; c.lineCap = 'round'; c.beginPath();
      c.moveTo(wxc - 2.5 * U * Math.cos(rot), wy - 2.5 * U * Math.sin(rot)); c.lineTo(wxc + 2.5 * U * Math.cos(rot), wy + 2.5 * U * Math.sin(rot)); c.stroke(); c.restore();
    }
    const lh = 10 * U * (0.5 + M.m / 2);
    c.save(); c.lineJoin = 'round';
    const lgd = c.createLinearGradient(0, cy - ch - lh, 0, cy - ch); lgd.addColorStop(0, 'rgb(168,176,186)'); lgd.addColorStop(0.5, 'rgb(112,120,130)'); lgd.addColorStop(1, 'rgb(74,82,92)');
    c.fillStyle = lgd; c.strokeStyle = 'rgb(40,46,54)'; c.lineWidth = 1.2 * U; c.beginPath(); c.roundRect(xb + 0.2 * cw, cy - ch - lh, 0.6 * cw, lh, 2 * U); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.5)'; c.lineWidth = 1.2 * U; c.lineCap = 'round'; c.beginPath(); c.moveTo(xb + 0.2 * cw + 4 * U, cy - ch - lh + 2.4 * U); c.lineTo(xb + 0.8 * cw - 4 * U, cy - ch - lh + 2.4 * U); c.stroke();
    const bgd = c.createLinearGradient(0, cy - ch, 0, cy); bgd.addColorStop(0, 'rgb(202,224,244)'); bgd.addColorStop(0.45, 'rgb(118,170,214)'); bgd.addColorStop(1, 'rgb(60,122,176)');
    c.fillStyle = bgd; c.strokeStyle = 'rgb(30,74,116)'; c.lineWidth = 1.4 * U; c.beginPath(); c.roundRect(xb, cy - ch, cw, ch, 4 * U); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.65)'; c.lineWidth = 1.6 * U; c.beginPath(); c.moveTo(xb + 6 * U, cy - ch + 4.5 * U); c.lineTo(xf - 6 * U, cy - ch + 4.5 * U); c.stroke();
    c.strokeStyle = 'rgba(20,60,100,0.35)'; c.lineWidth = 1 * U; c.beginPath(); c.moveTo(xb + 3 * U, cy - 6 * U); c.lineTo(xf - 3 * U, cy - 6 * U); c.stroke();
    c.restore();
    // arrows above the cart: velocity (blue, 34 px per m/s, 24 on a phone) and momentum (purple, 20 px per kg·m/s, 13 on a phone), small enough to stay in the picture; the bumper's force (red, 1 px per N)
    const xm = (xf + xb) / 2, loadTop = cy - ch - 10 * U * (0.5 + M.m / 2), yv = loadTop - 14 * U, yp = yv - (narrow ? 34 : 24) * U;
    arrowH(xm, yv, S.v * (narrow ? 24 : 34) * U, BLUE, '$\\overline{v}$', fh);                  // from the signed v_x and p_x: they point left after a bounce
    arrowH(xm, yp, S.m * S.v * (narrow ? 13 : 20) * U, PURPLE, '$\\overline{p}$', fh);
    if (F < -0.05) arrowH(xf, cy - ch / 2, F * U, RED, '$\\overline{F}$', fh, true);  // F_x < 0: the bumper pushes the cart to the left
    // the positive direction and the clock
    const ax = narrow ? 470 : 500, ay = fh + 4;
    vec(ax, ay - fh * 0.3, 58 * U, INKC, 2 * U, false);
    lab('$+x$', ax - 6 * U, ay, 'r', fh, INKC);
    lab(`$t = ${tx(S.t, 2)}\\,\\text{s}$`, 10, ay, 'l', fh, INKC);
  }
  // a vector from (x0, y) of signed length L: a straight shaft and a sharp filled head whose tip marks the length (the head
  // shrinks with a short vector); on a white edge when it lies over the picture
  function vec(x0, y, L, col, w, edge) {
    const c = p.drawingContext, d = Math.sign(L), A = Math.abs(L), hl = Math.min(2.4 * w + 4 * U, A * 0.7), hw = hl * 0.45, ink = `rgb(${col.join(',')})`;
    c.save(); c.translate(x0, y); c.scale(d, 1); c.lineCap = 'butt'; c.lineJoin = 'miter';
    const head = () => { c.beginPath(); c.moveTo(A, 0); c.lineTo(A - hl, -hw); c.lineTo(A - hl * 0.8, 0); c.lineTo(A - hl, hw); c.closePath(); };
    if (edge) { c.strokeStyle = 'rgba(255,255,255,0.92)'; c.lineWidth = w + 2.6 * U; c.beginPath(); c.moveTo(-1.3 * U, 0); c.lineTo(A - hl * 0.8, 0); c.stroke();
      head(); c.lineWidth = 2.6 * U; c.lineJoin = 'round'; c.stroke(); }
    c.strokeStyle = ink; c.lineWidth = w; c.beginPath(); c.moveTo(0, 0); c.lineTo(A - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = ink; c.fill();
    c.restore();
  }
  // a horizontal arrow from (x0, y) of signed length L; its label beyond the tail (or below the tip for the force)
  function arrowH(x0, y, L, col, s, fh, below) {
    if (Math.abs(L) < 3) return;
    if (!below) window.simState.tipMin = Math.min(window.simState.tipMin ?? 600, x0 + L);
    const sg = Math.sign(L), x1 = x0 + L;
    vec(x0, y, L, col, 3 * U, true);
    if (below) lab(s, x1 + 4 * U, y - 8 * U, 'r', fh, col);
    else lab(s, x0 - sg * 6 * U, y + fh * 0.35, sg > 0 ? 'r' : 'l', fh, col);
  }

  // --- the (t, F) graph of the signed force F (its x-component, the lesson's convention): the force on the cart is to the left, so its curve lies below the time axis; earlier runs grey ---
  // The scale fits the largest force of the shown runs (the current one known before it starts, MD.peak), in nice steps.
  function graph(fh) {
    // the plot lies on a white card; its soft shadow is three pale outlines (no canvas blur: light on a phone)
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(6, 7, 588, GR.h - 12, 10); }
    p.noStroke(); p.fill(255); p.rect(6, 6, 588, GR.h - 12, 10);
    const shown = (S.ended ? old.slice(0, -1) : old).slice(-3);
    const big = Math.max(MD.peak(S.m, S.v1, S.b), ...shown.map((o) => o.peak));
    const st = [5, 10, 20, 25, 50, 100].find((d) => big / d <= (narrow ? 3.2 : 5.5)) || 100;   // a tick step that gives 3–5 ticks
    const Fbot = -Math.ceil(big * 1.04 / st) * st, Ftop = -0.12 * Fbot;                        // the axis F_x = 0 near the top
    window.simState.scale = { Fbot, step: st };
    const TX = (tt) => GR.x0 + tt / 0.5 * (GR.x1 - GR.x0), FY = (F) => GR.y0 + (Ftop - F) / (Ftop - Fbot) * (GR.y1 - GR.y0), Z = FY(0);
    p.stroke(227, 220, 203); p.strokeWeight(1.2);
    for (let i = 1; i <= 5; i++) p.line(TX(i / 10), GR.y0, TX(i / 10), GR.y1);
    for (let F = -st; F >= Fbot; F -= st) p.line(GR.x0, FY(F), GR.x1, FY(F));
    p.strokeCap(p.SQUARE);
    p.stroke(...INKC); p.strokeWeight(2 * U); p.line(GR.x0, Z, GR.x1 + 16 * U, Z); p.line(GR.x0, GR.y1, GR.x0, GR.y0 - 16 * U);
    p.strokeCap(p.ROUND);
    p.noStroke(); p.fill(...INKC);                                                 // sharp axis heads, the tips where they were
    p.quad(GR.x1 + 24 * U, Z, GR.x1 + 13 * U, Z - 4.6 * U, GR.x1 + 15.4 * U, Z, GR.x1 + 13 * U, Z + 4.6 * U);
    p.quad(GR.x0, GR.y0 - 24 * U, GR.x0 - 4.6 * U, GR.y0 - 13 * U, GR.x0, GR.y0 - 15.4 * U, GR.x0 + 4.6 * U, GR.y0 - 13 * U);
    for (let i = 1; i <= 5; i++) if (!narrow || i % 2 === 0) lab(`$${tx(i / 10, 1)}$`, TX(i / 10), Z - fh * 0.45, 'c', fh, MUTEDC);   // time labels above the axis
    const every = narrow && (-Fbot / st) > 3 ? 2 : 1;
    for (let F = -st, n = 1; F >= Fbot; F -= st, n++) if (n % every === 0) lab(`$${tx(F, 0)}$`, GR.x0 - 8 * U, FY(F) + fh * 0.35, 'r', fh, MUTEDC);
    lab('$0$', GR.x0 - 8 * U, Z + fh * 0.35, 'r', fh, MUTEDC);
    lab('$t\\ (\\text{s})$', GR.x1 + 30 * U, Z + fh * 0.35, 'l', fh, INKC);
    lab('$F_x\\ (\\text{N})$', GR.x0 + 10 * U, GR.y0 - 18 * U, 'l', fh, INKC);
    const draw = (cv, col, w, fill) => {
      if (cv.length < 2) return;
      if (fill) { p.noStroke(); p.fill(201, 42, 42, 60); p.beginShape(); p.vertex(TX(cv[0][0]), Z); for (const [a, b] of cv) p.vertex(TX(Math.min(a, 0.5)), FY(b)); p.vertex(TX(Math.min(cv[cv.length - 1][0], 0.5)), Z); p.endShape(p.CLOSE); }
      const line = () => { p.beginShape(); for (const [a, b] of cv) p.vertex(TX(Math.min(a, 0.5)), FY(b)); p.endShape(); };
      p.noFill(); p.strokeJoin(p.ROUND);
      if (fill) { p.stroke(...col, 32); p.strokeWeight(w * 3); line(); }           // a soft glow under the present curve
      p.stroke(...col); p.strokeWeight(w); line();
    };
    for (const o of shown) draw(o.curve, [160, 166, 174], 2 * U, false);
    if (S.contact || S.ended) draw(S.curve, RED, 3 * U, true);
    if (S.contact && !S.ended && S.curve.length) {                                 // the present moment on the curve while the bumper pushes: a halo and a ring (a ring spreads from it while the clock runs)
      const [a, b] = S.curve[S.curve.length - 1], px = TX(Math.min(a, 0.5)), py = FY(b);
      p.noStroke(); p.fill(...RED, 46); p.circle(px, py, 22 * U);
      if (running) { const q = (p.millis() % 900) / 900; p.noFill(); p.stroke(...RED, 150 * (1 - q)); p.strokeWeight(2 * U); p.circle(px, py, (12 + 20 * q) * U); }
      p.fill(255); p.stroke(...RED); p.strokeWeight(2.6 * U); p.circle(px, py, 10 * U);
    }
    if (S.imp !== null) lab(`$I = ${tx(S.imp, 2)}\\,\\text{N}\\cdot\\text{s}$`, GR.x1, GR.y1 - fh * 0.5, 'r', fh, RED);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x0, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const tw = p.textWidth(s), xl = align === 'r' ? x0 - tw : align === 'c' ? x0 - tw / 2 : x0;
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, xl, y);
    labels.push({ s, x0: xl, y0: OY + y - 0.75 * size, x1: xl + tw, y1: OY + y + 0.25 * size });
  }
  function grect(x0, y, w_, h, stops, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x0, y, x0, y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x0, y, w_, h, r); c.fill(); c.stroke(); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (val, d) => val.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
