// fy5-4 Tasainen ympyräliike ja normaalikiihtyvyys: a car drives round a level circular track of radius r at the
// constant speed v; the student also chooses the car's mass and the road surface (model static-friction coefficients).
// Model: a_n = v²/r towards the centre; vertically N = mg; the only horizontal force is the road's static friction,
// which must be m v²/r towards the centre. The grip holds while m v²/r ≤ μ0 mg; then F_μ = m v²/r. Otherwise the road
// gives at most μ0 mg, still perpendicular to the velocity (the speed stays v), so the car turns on a wider circle of
// radius v²/(μ0 g): it turns more gently than the track (the straighter, the larger the speed) and runs off the outside
// edge of the asphalt when v²/(μ0 g) is clearly over r (e.g. 25 or 30 m/s on dry asphalt at r = 50 m; just over the limit
// the slide circle is only slightly wider than the track and the car stays on the asphalt). No air or rolling resistance.
// Left (wide) or top (phone): the track seen from above (not to scale: the track keeps its size in the picture, the car
// is drawn larger), the velocity a thin blue arrow outside the car, the acceleration a thin orange arrow inside it, both
// beside the car, never forces. Right or below: the force diagram of the car seen from behind, the car a plain
// rectangle on the road, G from its centre, N from its bottom face, friction from its bottom corner towards the centre,
// one scale per mass (G always the same length); under it a bar of the friction needed against the limit μ0 mg.
// On a narrow screen (#sim-root under 500 px) the panels stack at the full 600 width. simState.dmax is the largest
// distance of the sliding car from the centre (m) and simState.reuna the asphalt's outer edge (m) in the picture. Every canvas text goes through
// lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81;
  const SURF = { kuiva: 0.80, marka: 0.50, jaa: 0.10 };                  // model values μ0
  const HN = { top: 420, dia: 370 };                                     // panel heights when stacked on a phone
  const RED = [201, 42, 42], BLUE = [25, 113, 194], ORANGE = [232, 89, 12], INKC = [31, 41, 51], MUTEDC = [107, 116, 128];
  const GREEN = [43, 138, 62];
  let narrow = false, laid = false, OY = 0, U = 1;
  const TV = { cx: 180, cy: 212, R: 130, w: 360, h: 400 };               // top view: track centre, radius (px), panel size
  const D = { x0: 360, w: 240, bx: 500, by: 150, bw: 96, bh: 52, L: 95, barY: 334, barX: 372, barW: 216 };   // diagram panel
  let btn, slV, lV, slR, lR, selM, selP, selSpeed, readout;
  let mode = 'rata', running = false, done = false, th = 0, X = 0, Y = 0, psi = 0, dmax = 0, trail = [], labels = [];

  const model = () => {
    const v = Number(slV.value()), r = Number(slR.value()), m = Number(selM.value()), mu0 = SURF[selP.value()];
    const an = v * v / r, Ft = m * an, G = m * g, Fmax = mu0 * G, pito = Ft <= Fmax + 1e-9;
    const Fmu = pito ? Ft : Fmax;
    return { v, r, m, mu0, an, Ft, G, N: G, Fmax, pito, Fmu, a: Fmu / m };
  };
  const restart = () => { mode = 'rata'; running = false; done = false; th = 0; dmax = 0; trail = []; };
  const halfW = () => (narrow ? 24 : 19) * U;                            // half the asphalt's width in the picture (px)

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (done) { restart(); running = true; } else running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const l1 = p.createElement('label').parent(controls); lV = p.createSpan('').parent(l1); slV = p.createSlider(5, 30, 15, 1).parent(l1);
    const l2 = p.createElement('label').parent(controls); lR = p.createSpan('').parent(l2); slR = p.createSlider(20, 100, 50, 5).parent(l2);
    const lm = p.createElement('label').parent(controls); p.createSpan(__('massa')).parent(lm); selM = p.createSelect().parent(lm);
    for (const m of ['1000', '1500', '2000']) selM.option(m + ' kg', m);
    selM.selected('1500');
    const lp = p.createElement('label').parent(controls); p.createSpan(__('pinta')).parent(lp); selP = p.createSelect().parent(lp);
    selP.option(__('kuiva'), 'kuiva'); selP.option(__('marka'), 'marka'); selP.option(__('jaa'), 'jaa');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('1');
    for (const e of [slR.elt, selM.elt, selP.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    for (const e of [slV.elt]) { const f = () => { if (mode !== 'rata') restart(); }; e.addEventListener('input', f); e.addEventListener('change', f); }
    // two rows of controls: the buttons and the speed slider, then the radius, mass, surface and pace side by side, so
    // the card beside the experiments keeps its legend in view on a laptop screen
    controls.style('column-gap', '0.75rem');
    l1.style('flex', '1 1 14rem');
    for (const l of [l2, lm, lp, ls]) l.style('flex', '1 1 7.5rem');
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    window.addEventListener('resize', () => p.redraw());
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { v: { input: slV.elt, unit: 'm/s' }, r: { input: slR.elt, unit: 'm' }, m: { input: selM.elt, unit: 'kg' }, pinta: { input: selP.elt, unit: '' } },
      reset: () => { slV.value(15); slR.value(50); selM.selected('1500'); selP.selected('kuiva'); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const state = (M, labs) => ({ v: M.v, r: M.r, m: M.m, pinta: selP.value(), mu0: M.mu0, an: M.an, Ftarve: M.Ft, Fmax: M.Fmax,
    Fmu: M.Fmu, G: M.G, N: M.N, a: M.a, pito: M.pito ? 1 : 0, liukuu: mode === 'rata' ? 0 : 1, running, done,
    dmax, reuna: M.r * (TV.R + halfW()) / TV.R, labels: labs });

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const M = model();
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    if (setLayout(cw < 500)) { window.simState = state(M, []); p.redraw(); return; }
    advance(M);
    lV.html(__('ratanopeus', { v: tx(M.v, 0), kmh: tx(M.v * 3.6, 0) }));
    lR.html(__('sade', { r: tx(M.r, 0) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const tila = mode !== 'rata' ? __('liukuu') : M.pito ? __('pitaa') : __('eipida');
    // grip fails: v²/r is what the track would need, not the car's acceleration, and the readout says so (B 1041)
    readout.html(__(M.pito ? 'lukemat' : 'lukemat_eipida', { an: tx(M.an, 2), Ft: tx(M.Ft / 1000, 2), Fm: tx(M.Fmax / 1000, 2), F: tx(M.Fmu / 1000, 2), tila: tila }));
    window.simState = state(M, null);
    U = narrow ? 0.9 * k : Math.max(1, k * 0.8);
    const fh = Math.round((narrow ? 15 : 13) * k);
    labels = [];
    p.background(250);
    OY = 0; p.push(); topView(M, fh); p.pop();
    OY = narrow ? HN.top : 0; p.push(); p.translate(0, OY); diagram(M, fh); p.pop();
    window.simState.labels = labels;
  };

  // the motion in simulated time: on the track θ grows at v/r; sliding, the heading turns at μ0 g / v (metres, y up)
  function advance(M) {
    if (!running) return;
    let dt = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value());
    if (mode === 'rata' && !M.pito) {                                    // the grip fails: slide from where the car is
      mode = 'liuku'; X = M.r * Math.cos(th); Y = M.r * Math.sin(th); psi = th + Math.PI / 2; trail = [[X, Y]];
    }
    if (mode === 'rata') { th = (th + M.v / M.r * dt) % (2 * Math.PI); return; }
    const ppm = TV.R / M.r, w = M.mu0 * g / M.v;
    while (dt > 0) {
      const h = Math.min(dt, 0.02); dt -= h;
      X += M.v * Math.cos(psi) * h; Y += M.v * Math.sin(psi) * h; psi += w * h; dmax = Math.max(dmax, Math.hypot(X, Y));
      if (trail.length === 0 || Math.hypot(X - trail[trail.length - 1][0], Y - trail[trail.length - 1][1]) * ppm > 6) trail.push([X, Y]);
      const sx = TV.cx + X * ppm, sy = TV.cy - Y * ppm, out = Math.hypot(X, Y) * ppm;
      if (out > TV.R + 46 * U || sx < 16 || sx > TV.w - 16 || sy < 40 || sy > TV.h - 16) { running = false; done = true; mode = 'ulos'; break; }
    }
  }

  function setLayout(n) {
    if (n === narrow && laid) return false;
    laid = true; narrow = n;
    if (n) {
      Object.assign(TV, { cx: 300, cy: 225, R: 150, w: 600, h: HN.top });
      Object.assign(D, { x0: 0, w: 600, bx: 330, by: 130, bw: 130, bh: 64, L: 112, barY: 290, barX: 24, barW: 552 });
      p.resizeCanvas(600, HN.top + HN.dia);
    } else {
      Object.assign(TV, { cx: 180, cy: 212, R: 130, w: 360, h: 400 });
      Object.assign(D, { x0: 360, w: 240, bx: 500, by: 150, bw: 96, bh: 52, L: 95, barY: 334, barX: 372, barW: 216 });
      p.resizeCanvas(600, 400);
    }
    restart();
    return true;
  }

  // --- the track from above: grass, the asphalt ring, the centre marker, the car, its velocity and acceleration ---
  function topView(M, fh) {
    const { cx, cy, R, w, h } = TV, half = halfW(), ppm = R / M.r;
    grect(0, 0, w, h, [[222, 240, 208], [196, 226, 180]], 0);
    scenery(w, h);
    const A = ASPH[selP.value()] || ASPH.kuiva, c = p.drawingContext;
    p.noFill(); p.stroke(60, 80, 50, 40); p.strokeWeight(2 * half + 10 * U); p.circle(cx + 1.5 * U, cy + 2.5 * U, 2 * R);   // soft shadow on the grass
    p.stroke(...A.edge); p.strokeWeight(2 * half + 4 * U); p.circle(cx, cy, 2 * R);
    p.stroke(...A.fill); p.strokeWeight(2 * half); p.circle(cx, cy, 2 * R);
    p.stroke(...A.lane); p.strokeWeight(half * 0.9); p.circle(cx, cy, 2 * R);                              // the driven line, slightly worn
    p.strokeCap(p.SQUARE); p.stroke(...A.sheen); p.strokeWeight(half * 0.5);                               // sheen: the look of the surface
    for (const [a0, a1, dr] of A.arcs) p.arc(cx, cy, 2 * (R + dr * half), 2 * (R + dr * half), a0, a1);
    p.strokeCap(p.ROUND);
    p.stroke(255, 255, 255, 200); p.strokeWeight(1.2 * U); p.circle(cx, cy, 2 * (R - half + 2.5 * U)); p.circle(cx, cy, 2 * (R + half - 2.5 * U));   // edge lines
    p.stroke(255); p.strokeWeight(2 * U); c.setLineDash([10 * U, 10 * U]); p.circle(cx, cy, 2 * R); c.setLineDash([]);
    p.stroke(...INKC); p.strokeWeight(1.5 * U); p.fill(255); p.circle(cx, cy, 12 * U); p.fill(...INKC); p.circle(cx, cy, 4 * U);
    let sx, sy, head, nin;                                                // the car's place, heading (screen) and inward normal
    if (mode === 'rata') {
      sx = cx + R * Math.cos(th); sy = cy - R * Math.sin(th); head = [-Math.sin(th), -Math.cos(th)]; nin = [-Math.cos(th), Math.sin(th)];
      p.stroke(...INKC); p.strokeWeight(1.5 * U); p.drawingContext.setLineDash([5 * U, 5 * U]);
      p.line(cx, cy, sx + nin[0] * (half + 2), sy + nin[1] * (half + 2)); p.drawingContext.setLineDash([]);
    } else {
      sx = cx + X * ppm; sy = cy - Y * ppm; head = [Math.cos(psi), -Math.sin(psi)]; nin = [-Math.sin(psi), -Math.cos(psi)];
      p.noStroke(); p.fill(52, 58, 66, 70); for (const [a, b] of trail) p.circle(cx + a * ppm, cy - b * ppm, 7 * U);   // skid mark: soft edge, dark core
      p.fill(52, 58, 66, 210); for (const [a, b] of trail) p.circle(cx + a * ppm, cy - b * ppm, 4 * U);
    }
    car(sx, sy, head);
    const Lv = (narrow ? 3.0 : 2.4) * M.v * U * 0.8, out = 26 * U;          // velocity: outside the car, along the heading
    const vx = sx - nin[0] * out, vy = sy - nin[1] * out;
    thin(vx - head[0] * Lv / 2, vy - head[1] * Lv / 2, vx + head[0] * Lv / 2, vy + head[1] * Lv / 2, BLUE);
    lab('$\\overline{v}$', vx + head[0] * (Lv / 2 + 12 * U) - nin[0] * 8 * U, vy + head[1] * (Lv / 2 + 12 * U) - nin[1] * 8 * U + fh * 0.35, 'c', fh, BLUE);
    const La = Math.max(10, (narrow ? 10 : 8) * M.a * U * 0.8), a0 = 24 * U;  // acceleration: inside the car, towards the turn's centre
    const ax0 = sx + nin[0] * a0, ay0 = sy + nin[1] * a0, ax1 = ax0 + nin[0] * La, ay1 = ay0 + nin[1] * La;
    thin(ax0, ay0, ax1, ay1, ORANGE);
    lab('$\\overline{a}_\\text{n}$', ax1 + nin[0] * 12 * U + head[0] * 10 * U, ay1 + nin[1] * 12 * U + head[1] * 10 * U + fh * 0.35, 'c', fh, ORANGE);
    const ty = narrow ? fh + 6 : 20;
    lab(__('ylhaalta'), 8, ty, 'l', fh, INKC);
    lab(`$r = ${tx(M.r, 0)}\\,\\text{m}$`, w - 8, ty, 'r', fh, INKC);
  }
  // the asphalt's look by surface (picture only; the model reads SURF): dry grey, wet darker with a gloss, ice pale with a sheen
  const ASPH = {
    kuiva: { edge: [146, 154, 164], fill: [192, 200, 208], lane: [186, 194, 203], sheen: [255, 255, 255, 0], arcs: [] },
    marka: { edge: [112, 124, 140], fill: [150, 162, 178], lane: [144, 156, 172], sheen: [255, 255, 255, 60],
      arcs: [[3.5, 4.3, -0.45], [5.2, 5.7, 0.4], [0.5, 1.1, -0.35], [1.9, 2.6, 0.45]] },
    jaa: { edge: [150, 176, 200], fill: [206, 226, 240], lane: [198, 220, 236], sheen: [255, 255, 255, 150],
      arcs: [[3.4, 4.4, -0.4], [5.0, 5.9, 0.35], [0.3, 1.2, -0.3], [1.8, 2.7, 0.4], [2.9, 3.2, 0.1]] },
  };
  // decoration only, in the corners away from the track and the labels: mown stripes and trees seen from above
  function scenery(w, h) {
    p.noStroke(); p.fill(255, 255, 255, 22);
    const bw = 34 * U; for (let x = -h; x < w; x += 2 * bw) p.quad(x, h, x + bw, h, x + bw + h, 0, x + h, 0);
    const T = narrow ? [[40, h - 44, 15], [78, h - 22, 11], [w - 44, h - 40, 16], [w - 86, h - 20, 10], [34, 150, 12], [w - 30, 170, 13]]
      : [[20, h - 22, 11], [44, h - 10, 8], [w - 24, h - 22, 12], [w - 50, h - 9, 7]];
    for (const [x, y, r0] of T) {
      const r = r0 * (narrow ? 1.5 : U);
      p.fill(40, 70, 40, 50); p.circle(x + 0.25 * r, y + 0.35 * r, 2.1 * r);
      p.fill(74, 138, 84); p.circle(x, y, 2 * r);
      p.fill(104, 168, 104); p.circle(x - 0.22 * r, y - 0.24 * r, 1.3 * r);
      p.fill(150, 200, 140, 200); p.circle(x - 0.38 * r, y - 0.4 * r, 0.55 * r);
    }
  }
  function car(x, y, head) {                                              // a car seen from above, along its heading
    const L = (narrow ? 40 : 30) * U * 0.9, W = (narrow ? 22 : 17) * U * 0.9, a = Math.atan2(head[1], head[0]);
    p.push(); p.translate(x + 2 * U, y + 3 * U); p.rotate(a);                 // shadow on the road, light from the upper left
    p.noStroke(); p.fill(20, 28, 36, 60); p.rect(-L / 2 - U, -W / 2 - U, L + 2 * U, W + 2 * U, 5 * U); p.pop();
    p.push(); p.translate(x, y); p.rotate(a);
    p.noStroke(); p.fill(...INKC);
    for (const u of [-0.3, 0.3]) for (const s of [-1, 1]) p.rect(u * L - 4 * U, s * W / 2 - 2 * U, 8 * U, 4 * U, 1);
    p.fill(241, 223, 181); p.stroke(...INKC); p.strokeWeight(1.8 * U); p.rect(-L / 2, -W / 2, L, W, 4 * U);
    p.noStroke(); p.fill(255, 244, 214); p.rect(-L / 2 + 2 * U, -W / 2 + 1.6 * U, L - 4 * U, W * 0.3, 2 * U);   // light on the upper side
    p.fill(214, 190, 140); p.rect(-L / 2 + 2 * U, W / 2 - 1.6 * U - W * 0.16, L - 4 * U, W * 0.16, 2 * U);      // shade on the lower side
    p.fill(250, 236, 200); p.stroke(...INKC); p.strokeWeight(0.8 * U); p.rect(-L * 0.2, -W / 2 + 3 * U, L * 0.3, W - 6 * U, 2 * U);   // roof
    p.fill(196, 224, 240); p.strokeWeight(1 * U); p.rect(L * 0.1, -W / 2 + 3 * U, L * 0.18, W - 6 * U, 1); p.rect(-L * 0.32, -W / 2 + 3 * U, L * 0.12, W - 6 * U, 1);
    p.noStroke(); p.fill(255, 255, 255, 190); p.rect(L * 0.1 + 0.8 * U, -W / 2 + 3.8 * U, L * 0.05, W - 7.6 * U, 1);   // glint on the windscreen
    p.fill(255, 250, 220); p.stroke(...INKC); p.strokeWeight(0.7 * U);
    for (const s of [-1, 1]) p.rect(L / 2 - 3.2 * U, s * (W / 2 - 4 * U) - 1.5 * U, 2.4 * U, 3 * U, 1);          // headlights
    p.pop();
  }
  function thin(x1, y1, x2, y2, col) {                                    // velocity or acceleration: thin, open head
    const a = Math.atan2(y2 - y1, x2 - x1), H = 9 * U;
    for (const [c, wgt] of [[[255, 255, 255, 215], 5.2 * U], [col, 2.6 * U]]) {   // a white rim keeps it clear on the asphalt and the grass
      p.stroke(...c); p.strokeWeight(wgt); p.noFill(); p.line(x1, y1, x2, y2);
      p.line(x2, y2, x2 - H * Math.cos(a - 0.5), y2 - H * Math.sin(a - 0.5)); p.line(x2, y2, x2 - H * Math.cos(a + 0.5), y2 - H * Math.sin(a + 0.5));
    }
  }

  // --- the force diagram from behind: the car a rectangle on the road, the centre of the turn to the left ---
  function diagram(M, fh) {
    const H = narrow ? HN.dia : 400;
    grect(D.x0, 0, D.w, H, [[255, 255, 255], [246, 248, 251]], 0);
    const c = p.drawingContext, sh = narrow ? c.createLinearGradient(0, 0, 0, 9 * U) : c.createLinearGradient(360, 0, 360 + 9 * U, 0);   // the panel's edge: a soft shadow
    sh.addColorStop(0, 'rgba(31,41,51,0.13)'); sh.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sh;
    if (narrow) c.fillRect(0, 0, 600, 9 * U); else c.fillRect(360, 0, 9 * U, 400);
    p.stroke(220); p.strokeWeight(1); if (narrow) p.line(0, 0, 600, 0); else p.line(360, 0, 360, 400);
    lab(__('takaa'), D.x0 + 8, narrow ? fh + 6 : 20, 'l', fh, INKC);
    const S = D.L / M.G, top = D.by - D.bh / 2, bot = D.by + D.bh / 2, left = D.bx - D.bw / 2;
    grect(D.x0 + 12, bot, D.w - 22, 9 * U, [[226, 229, 233], [246, 248, 251]], 0);   // the road's body under its surface line
    p.stroke(...INKC); p.strokeWeight(2 * U); p.line(D.x0 + 12, bot, D.x0 + D.w - 10, bot);
    p.stroke(...MUTEDC); p.strokeWeight(1.2 * U); for (let x = D.x0 + 16; x < D.x0 + D.w - 14; x += 12 * U) p.line(x, bot + 1, x - 7 * U, bot + 8 * U);
    grect(left, top, D.bw, D.bh, [[251, 247, 238], [238, 230, 212]], 0);
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2 * U); p.rect(left, top, D.bw, D.bh);
    force(D.bx, D.by, 0, M.G * S);                                        // G from the centre, down
    lab('$\\overline{G}$', D.bx + 20 * U, D.by + M.G * S - 2, 'c', fh, RED);
    force(D.bx + 18 * U, bot, 0, -M.N * S);                               // N from the bottom face, up
    lab('$\\overline{N}$', D.bx + 40 * U, bot - M.N * S + fh * 0.6, 'c', fh, RED);
    const Lf = M.Fmu * S;
    if (Lf > 2) force(left, bot, -Lf, 0);                                 // friction from the bottom corner, towards the centre
    lab('$\\overline{F}_\\mu$', left - Math.max(Lf, 20) / 2, bot + fh * 1.4, 'c', fh, RED);
    const ax = left - 8 * U, ay = D.by - D.bh * 0.2;                     // the acceleration beside the body, left of it
    thin(ax, ay, ax - 46 * U, ay, ORANGE);
    lab('$\\overline{a}_\\text{n}$', ax - 23 * U, ay - fh * 0.45, 'c', fh, ORANGE);
    // the bar: friction needed (m v²/r) against the limit μ0 mg; the bar's full width is the weight G
    const bw = D.barW, X0 = D.barX, y = D.barY, bh = (narrow ? 20 : 14) * U, sc = bw / M.G;
    lab(__('tarve'), X0, y - bh / 2 - fh * 0.5, 'l', fh, INKC);
    grect(X0, y - bh / 2, bw, bh, [[226, 221, 209], [240, 237, 229]], 0);
    const wt = Math.min(bw, M.Ft * sc), bc = M.pito ? GREEN : RED;
    grect(X0, y - bh / 2, wt, bh, [bc.map((q) => Math.min(255, q + 34)), bc, bc.map((q) => Math.round(q * 0.9))], 0);
    p.noFill(); p.stroke(31, 41, 51, 60); p.strokeWeight(1); p.rect(X0, y - bh / 2, bw, bh);
    p.noStroke(); p.fill(...bc);
    if (M.Ft * sc > bw) { p.triangle(X0 + bw + 2, y - bh / 2 - 2, X0 + bw + 2, y + bh / 2 + 2, X0 + bw + 12 * U, y); }
    const xm = X0 + M.Fmax * sc;
    p.stroke(...INKC); p.strokeWeight(2.5 * U); p.line(xm, y - bh / 2 - 6 * U, xm, y + bh / 2 + 6 * U);
    lab('$\\mu_0 m g$', Math.max(X0 + 30 * U, Math.min(X0 + bw - 30 * U, xm)), y + bh / 2 + fh * 1.5, 'c', fh, INKC);
  }
  function force(x, y, dx, dy) {                                          // a force: a solid red arrow with a filled head
    const L = Math.hypot(dx, dy); if (L < 1) return;
    const a = Math.atan2(dy, dx), H = Math.min(12 * U, L * 0.7), x2 = x + dx, y2 = y + dy;
    p.strokeCap(p.SQUARE); p.stroke(255, 255, 255, 215); p.strokeWeight(5.6 * U); p.line(x, y, x2 - H * 0.8 * Math.cos(a), y2 - H * 0.8 * Math.sin(a));
    p.stroke(...RED); p.strokeWeight(3.2 * U); p.line(x, y, x2 - H * 0.8 * Math.cos(a), y2 - H * 0.8 * Math.sin(a)); p.strokeCap(p.ROUND);
    p.stroke(255, 255, 255, 215); p.strokeWeight(1.2 * U); p.strokeJoin(p.MITER); p.fill(...RED);    // a sharp filled head with a white rim, its tip at the force's end
    p.triangle(x2, y2, x2 - H * Math.cos(a - 0.4), y2 - H * Math.sin(a - 0.4), x2 - H * Math.cos(a + 0.4), y2 - H * Math.sin(a + 0.4));
    p.strokeJoin(p.ROUND); p.noStroke();
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col === ORANGE ? [168, 67, 0] : col || INKC)); p.text(s, x0, y);   // orange as text only: #a84300, 4,5:1 on this background (B 1037)
    labels.push({ s, x0, y0: OY + y - 0.75 * size, x1: x0 + w, y1: OY + y + 0.25 * size });
  }
  function grect(x, y, w, h, stops, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, x, y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
