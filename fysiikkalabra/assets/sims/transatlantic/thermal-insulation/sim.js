// Thermal insulation (Transatlantic Space Camp, lesson 2). A cup of 200 mL of warm water is wrapped in one layer of an
// insulating material; the layer's outer face stays at a constant temperature. The picture shows the heat leaving through
// the layer (arrows whose width follows the heat power P), the water's temperature as colour and as a number, and the
// temperature-time graph T(t) with the student's earlier runs kept as thin dashed lines. The physics is in model.js:
//   P = kA(T - T_out)/d,  Q = cm(T0 - T),  T(t) = T_out + (T0 - T_out)e^{-t/τ},  τ = C d/(kA).
// A run starts again whenever the material, the thickness or the surroundings change; the run left is kept as an earlier
// line if it had run for 10 simulated minutes (at most three, only for the same surroundings). The model stops at 0 °C
// (freezing is not modelled) and at 6 h. Speed: 1 h of simulated time in 8 / 4 / 2 s (slow / normal / fast).
// Every canvas text goes through lab(), which pushes its ink box (canvas coordinates) to simState.labels. On a narrow
// screen the two pictures stack. All words come from lang "sims.thermal-insulation" via __().
new p5((p) => {
  const M = window.ThermalModel;
  const CUPH = 130, AXIS = 6 * 3600, KEEP_AFTER = 600, KEEP = 3, BASE_RATE = 900;            // s of the time axis; s a run must last to be kept; lines kept; simulated s per real s at normal speed
  const INK = [31, 41, 51], MUTED = [90, 98, 110], HEAT = [196, 62, 28], CURVE = [24, 70, 140];
  const FILL = { air: [226, 238, 247], wool: [226, 204, 168], foam: [242, 242, 238], sand: [222, 196, 140] };
  const YAXIS = { room: [15, 50, [20, 30, 40, 50]], frost: [-25, 50, [-20, 0, 20, 40]], moon: [-180, 50, [-150, -100, -50, 0, 50]] };
  const STOPS = [[0, [43, 100, 200]], [22, [150, 200, 222]], [35, [240, 192, 120]], [50, [214, 70, 40]]];   // water colour against °C
  let selMat, slD, selEnv, selSpeed, btnPause, btnAgain, lD, readout;
  let labels = [], OX = 0, OY = 0, SC = 1;
  let run = { sig: '', t: 0 }, prev = [], running = true, phase = 0;

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '.'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  const num = (x) => {                                                             // three significant figures, a power of ten outside 0,01 … 10 000
    const a = Math.abs(x);
    if (!isFinite(x)) return '\\infty';
    if (a >= 1e4 || (a > 0 && a < 1e-2)) { const e = Math.floor(Math.log10(a)); return tx(x / Math.pow(10, e), 2) + '\\cdot10^{' + e + '}'; }
    return tx(x, Math.max(0, 2 - Math.floor(Math.log10(a || 1))));
  };
  const dur = (s) => (s < 60 ? `${num(s)}\\,\\text{s}` : s < 7200 ? `${num(s / 60)}\\,\\text{min}` : `${num(s / 3600)}\\,\\text{h}`);
  const temp = (x) => `${tx(x, 1)}\\,{}^\\circ\\text{C}`;
  const lerp = (a, b, u) => a.map((v, i) => v + (b[i] - v) * u);
  const water = (T) => {
    const t = Math.max(0, Math.min(50, T));
    for (let i = 1; i < STOPS.length; i++) if (t <= STOPS[i][0]) return lerp(STOPS[i - 1][1], STOPS[i][1], (t - STOPS[i - 1][0]) / (STOPS[i][0] - STOPS[i - 1][0]));
    return STOPS[STOPS.length - 1][1];
  };

  const setting = () => {
    const mat = selMat.value(), env = selEnv.value(), dmm = Number(slD.value()), k = M.MATERIALS[mat], Tout = M.SURROUNDINGS[env];
    return { mat, env, dmm, d: dmm / 1000, k, Tout, speed: Number(selSpeed.value()) };
  };
  const endOf = (s) => Math.min(AXIS, M.tStop(s.k, s.d, s.Tout));                  // the run's last simulated second

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btnPause = p.createButton(__('tauko')).parent(controls);
    btnPause.elt.addEventListener('click', () => { running = !running; });
    btnAgain = p.createButton(__('alusta')).parent(controls);
    btnAgain.elt.addEventListener('click', () => { run.t = 0; running = true; });
    const lm = p.createElement('label').parent(controls); p.createSpan(__('materiaali')).parent(lm); selMat = p.createSelect().parent(lm);
    for (const m of Object.keys(M.MATERIALS)) selMat.option(__('m_' + m), m);
    selMat.selected('foam');
    const ld = p.createElement('label').parent(controls); lD = p.createSpan('').parent(ld); slD = p.createSlider(1, 15, 10, 1).parent(ld);
    const le = p.createElement('label').parent(controls); p.createSpan(__('ymparisto')).parent(le); selEnv = p.createSelect().parent(le);
    for (const e of Object.keys(M.SURROUNDINGS)) selEnv.option(__('e_' + e), e);
    selEnv.selected('room');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('1');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { material: { input: selMat.elt, unit: '' }, d: { input: slD.elt, unit: 'mm' }, surroundings: { input: selEnv.elt, unit: '' }, speed: { input: selSpeed.elt, unit: '' } },
      reset: () => { selMat.selected('foam'); slD.value(10); selEnv.selected('room'); selSpeed.selected('1'); run.t = 0; running = true; prev = []; },
      step: () => p.redraw(), pause: () => { running = false; }, resume: () => { running = true; },
    });
  };

  p.draw = () => {
    const s = setting(), sig = [s.mat, s.dmm, s.env].join('|');
    if (sig !== run.sig) {                                                         // a new run; the one left stays as a thin line when it was long enough
      if (run.s && run.t >= KEEP_AFTER && run.s.env === s.env) prev = [...prev, run.s].slice(-KEEP);
      if (run.s && run.s.env !== s.env) prev = [];
      run = { sig, t: 0, s };
    }
    const dt = Math.min(p.deltaTime, 100) / 1000, end = endOf(s), done = run.t >= end;
    if (running && !done) { run.t = Math.min(end, run.t + dt * BASE_RATE * s.speed); phase = (phase + dt * (0.5 + 0.4 * s.speed)) % 1000; }
    const t = run.t, T = M.temp(t, s.k, s.d, s.Tout), P = M.power(s.k, s.d, T, s.Tout), tau = M.tau(s.k, s.d), Q = M.energy(T);
    const fin = t >= end;
    const bt = running ? __('tauko') : __('jatka'); if (btnPause.elt.textContent !== bt) btnPause.elt.textContent = bt;
    lD.html(__('paksuus', { d: tx(s.dmm, 0) }));
    readout.html(__('lukemat', { t: dur(t), T: temp(T), P: num(P), Q: num(Q / 1000), tau: dur(tau) }) + (fin && s.Tout < M.T_STOP && T <= M.T_STOP + 1e-9 ? '<br>' + __('jaatyy') : ''));
    window.simState = { material: s.mat, k: s.k, d: s.dmm, surroundings: s.env, Tout: s.Tout, speed: s.speed, t, T, P, tau, Q, running, done: fin, runs: prev.length, labels: null };

    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw), narrow = cw < 500;
    const H = narrow ? 1110 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }   // the resize clears the drawing state: draw again next frame
    const fhc = narrow ? Math.round(14 * k) : Math.round((k > 1.2 ? 14 : 13) * k);
    labels = [];
    p.background(250);
    if (narrow) {
      panel(0, 0, 1.5, () => cup(s, T, P, fhc / 1.5, 400, 440, fin));
      p.stroke(220); p.strokeWeight(1.5); p.line(0, 660, 600, 660);
      panel(0, 660, 1.5, () => graph(s, t, T, fhc / 1.5, 400, 300));
    } else {
      panel(0, 0, 1, () => cup(s, T, P, fhc, 250, 400, fin));
      p.stroke(220); p.strokeWeight(1); p.line(256, 10, 256, 390);
      panel(262, 0, 1, () => graph(s, t, T, fhc, 330, 400));
    }
    window.simState.labels = labels;
  };

  function panel(ox, oy, sc, fn) { OX = ox; OY = oy; SC = sc; p.push(); p.translate(ox, oy); p.scale(sc); fn(); p.pop(); OX = 0; OY = 0; SC = 1; }

  // --- the cup: surroundings tint, the layer (hatched), the water in its colour, heat arrows, the colour legend ---
  function cup(s, T, P, fh, w, h, fin) {
    const cx = w / 2, th = 3 + s.dmm * 0.5, inW = Math.min(0.36 * w, 120), cupH = CUPH;
    const wrapTop = 12 + fh * 1.3 * 4 + 14, top = wrapTop + th, bot = top + cupH, left = cx - inW / 2, right = cx + inW / 2;
    const tint = water(Math.max(0, s.Tout));                                        // the surroundings: the outside temperature's colour, pale
    p.noStroke(); p.fill(...lerp(tint, [250, 250, 250], 0.82)); p.rect(4, wrapTop - 8, w - 8, bot + th - wrapTop + 16, 10);
    lab(`$T_\\text{out} = ${tx(s.Tout, 0)}\\,{}^\\circ\\text{C}$`, 8, 4 + fh, 'l', fh, INK);
    lab(`$\\text{${__('m_' + s.mat)}}$`, cx, 4 + fh * 2.3, 'c', fh, INK);
    lab(`$k = ${s.k >= 1 ? tx(s.k, 0) : s.k >= 0.1 ? tx(s.k, 2) : tx(s.k, 3)}\\,\\text{W}/(\\text{m}\\cdot\\text{K})$`, cx, 4 + fh * 3.6, 'c', fh, MUTED);
    lab(`$d = ${tx(s.dmm, 0)}\\,\\text{mm}$`, cx, 4 + fh * 4.9, 'c', fh, MUTED);
    // the layer: four hatched strips round the cup
    const fillc = FILL[s.mat];
    const strip = (x, y, a, b) => hatch(x, y, a, b, fillc, s.mat !== 'air');
    strip(left - th, wrapTop, inW + 2 * th, th); strip(left - th, bot, inW + 2 * th, th); strip(left - th, top, th, cupH); strip(right, top, th, cupH);
    // the water and the cup
    p.stroke(...INK); p.strokeWeight(2); p.fill(...water(T)); p.rect(left, top, inW, cupH, 3);
    p.noFill(); p.rect(left - th, wrapTop, inW + 2 * th, cupH + 2 * th, 3);
    // heat arrows leaving through the layer: their width follows P (the unit of the picture is the width, the number is below)
    if (P > 0) {
      const wA = Math.max(1.6, Math.min(9, 1.5 + 1.1 * Math.log10(1 + P)));
      for (const sd of [-1, 1]) for (const row of [0.2, 0.5, 0.8]) for (let i = 0; i < 3; i++) {
        const u = ((running && !fin ? phase : 0) + i / 3) % 1, x = cx + sd * (inW / 2 + u * (th + 26)), y = top + cupH * row, al = fin ? 90 : 255 * Math.sin(Math.PI * u);
        p.stroke(...HEAT, al); p.strokeWeight(wA); p.line(x - sd * 10, y, x, y); p.line(x - sd * 6, y - 4 - wA * 0.5, x, y); p.line(x - sd * 6, y + 4 + wA * 0.5, x, y);
      }
    }
    lab(`$T = ${temp(T)}$`, cx, bot + th + fh * 1.5, 'c', fh, INK);
    lab(`$P = ${num(P)}\\,\\text{W}$`, cx, bot + th + fh * 2.8, 'c', fh, HEAT);
    // legend: the colour of the water against its temperature, with a marker at the present value
    const lx = 14, lw = w - 28, ly = bot + th + fh * 3.6;
    for (let i = 0; i < lw; i++) { p.stroke(...water(50 * i / (lw - 1))); p.strokeWeight(1.5); p.line(lx + i, ly, lx + i, ly + fh * 0.8); }
    p.stroke(...INK); p.strokeWeight(1.5); p.noFill(); p.rect(lx, ly, lw, fh * 0.8);
    const mx = lx + lw * Math.max(0, Math.min(50, T)) / 50; p.fill(...INK); p.noStroke(); p.triangle(mx - 5, ly + fh * 0.8 + 8, mx + 5, ly + fh * 0.8 + 8, mx, ly + fh * 0.8 + 1);
    lab('$0$', lx, ly + fh * 2.4, 'l', fh, INK); lab('$25$', lx + lw / 2, ly + fh * 2.4, 'c', fh, INK); lab('$50\\,{}^\\circ\\text{C}$', lx + lw, ly + fh * 2.4, 'r', fh, INK);
  }

  // --- the graph T(t): axes, grid, the asymptote T_out, earlier runs, this run and its present point ---
  function graph(s, t, T, fh, w, h) {
    const ml = fh * 3.4, mr = 14, mt = fh * 2.2, mb = fh * 3, x0 = ml, x1 = w - mr, y0 = mt, y1 = h - mb;
    const [lo, hi, ticks] = YAXIS[s.env], X = (sec) => x0 + (x1 - x0) * sec / AXIS, Y = (c) => y1 - (y1 - y0) * (c - lo) / (hi - lo);
    lab('$T\\,/\\,{}^\\circ\\text{C}$', 6, fh * 1.1, 'l', fh, INK);
    p.strokeWeight(1); p.stroke(226); for (const c of ticks) p.line(x0, Y(c), x1, Y(c)); for (let hh = 1; hh <= 6; hh++) p.line(X(hh * 3600), y0, X(hh * 3600), y1);
    p.stroke(...INK); p.strokeWeight(2); p.line(x0, y0, x0, y1); p.line(x0, y1, x1, y1);
    for (const c of ticks) lab(`$${tx(c, 0)}$`, x0 - 6, Y(c) + fh * 0.3, 'r', fh, INK);
    for (let hh = 0; hh <= 6; hh += 2) lab(`$${hh}$`, X(hh * 3600), y1 + fh * 1.3, 'c', fh, INK);
    lab('$t\\,/\\,\\text{h}$', x1, y1 + fh * 2.5, 'r', fh, INK);
    p.drawingContext.save(); p.drawingContext.beginPath(); p.drawingContext.rect(x0, y0 - 2, x1 - x0 + 2, y1 - y0 + 4); p.drawingContext.clip();
    p.drawingContext.setLineDash([5, 4]); p.stroke(...MUTED); p.strokeWeight(1.5); p.line(x0, Y(s.Tout), x1, Y(s.Tout));      // the surroundings' temperature
    p.stroke(...MUTED); p.strokeWeight(1.5);
    for (const r of prev) curve(r, endOf(r), X, Y);                                                                      // earlier runs: thin and dashed
    p.drawingContext.setLineDash([]); p.stroke(...CURVE); p.strokeWeight(3.2); curve(s, run.t, X, Y);
    p.drawingContext.restore();
    p.stroke(255); p.strokeWeight(2); p.fill(...CURVE); p.circle(X(run.t), Y(T), 11);
    const rows = [[s, false], ...prev.slice().reverse().map((r) => [r, true])];                 // the legend: this run solid, the earlier runs dashed, each by material and thickness
    rows.forEach(([r, dashed], i) => {
      const yy = y0 + fh * (1.3 + 1.35 * i), lw = 22, ctx = p.drawingContext;
      ctx.setLineDash(dashed ? [5, 4] : []); p.stroke(...(dashed ? MUTED : CURVE)); p.strokeWeight(dashed ? 1.5 : 3.2); p.line(x1 - 4 - lw, yy - fh * 0.3, x1 - 4, yy - fh * 0.3); ctx.setLineDash([]);
      lab(`$\\text{${__('m_' + r.mat)}},\\ ${tx(r.dmm, 0)}\\,\\text{mm}$`, x1 - 10 - lw, yy, 'r', fh, INK);
    });
    if (s.Tout < -5) lab('$T_\\text{out}$', x1, Y(s.Tout) - fh * 0.4, 'r', fh, MUTED);
    else lab('$T_\\text{out}$', x1, Y(s.Tout) + fh * 1.1, 'r', fh, MUTED);
  }
  function curve(r, upTo, X, Y) {
    const n = 90; p.noFill(); p.beginShape();
    for (let i = 0; i <= n; i++) { const sec = upTo * i / n; p.vertex(X(sec), Y(M.temp(sec, r.k, r.d, r.Tout))); }
    p.endShape();
  }
  function hatch(x, y, a, b, col, lines) {
    const c = p.drawingContext; p.noStroke(); p.fill(...col); p.rect(x, y, a, b);
    if (!lines) return;
    c.save(); c.beginPath(); c.rect(x, y, a, b); c.clip(); p.stroke(...lerp(col, [31, 41, 51], 0.45)); p.strokeWeight(1);
    for (let i = -b; i < a + b; i += 6) p.line(x + i, y + b, x + i + b, y);
    c.restore();
  }

  function lab(str, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(str), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INK)); p.text(str, x0, y);
    labels.push({ s: str, x0: OX + SC * x0, y0: OY + SC * (y - 0.75 * size), x1: OX + SC * (x0 + w), y1: OY + SC * (y + 0.25 * size) });
  }
});
