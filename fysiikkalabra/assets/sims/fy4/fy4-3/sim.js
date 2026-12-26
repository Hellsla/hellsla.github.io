// fy4-3 Vuorovaikutus ja voima: a hand pushes a 10 kg box along a 0,50 m run-up until it moves at v0, lets go, and the box
// slides on a chosen surface. Model: during the push the box speeds up evenly (a_p = v0² / (2 · 0,50 m)), so the hand's
// force is F = m·a_p + F_μ (computed for the picture only); after the release nothing pushes the box: on its force diagram
// remain the weight G = mg, the floor's normal force N = G and the constant sliding friction F_μ backwards (matto 40 N,
// puulattia 20 N, jää 10 N, kitkaton 0 N), so the box slows down evenly (F_μ / m) until it stops, or with no friction keeps
// its speed until the end of the 12 m lane. When the box rests, no friction acts. The result of a run (sliding distance s,
// sliding time t and the speed at the end) appears in simState once the run has ended.
// Top: the situation picture (tilannekuva) with the velocity as a thin blue arrow above the box, never a force. Bottom
// left: the (t, v) graph of the run. Bottom right: the box's force diagram (voimakuvio), the box a plain rectangle, every
// force a red arrow from its point of application drawn to one scale (a push ends at the box's rear side; friction starts
// at the rear bottom corner); no point-particle diagram (Finnish upper secondary). Every canvas text goes through lab(),
// which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, M = 10, RUNUP = 0.5, LANE = 12, S0 = 0.7;           // m/s², kg, m, m, px per newton in the diagram (wide)
  const FRICTION = { matto: 40, puu: 20, jaa: 10, kitkaton: 0 };     // N, model values of the sliding friction
  const FLOOR = 132, X0 = 46, PXM = 42;                               // situation: floor level, x = −0,5 m at X0, px per metre
  const GRW = { x0: 56, y0: 362, x1: 300, y1: 224, tmax: 6, vmax: 3.5 }; // the (t, v) graph's plot area and ranges (wide)
  const DW = { x: 482, y: 300, w: 72, h: 44 };                         // force diagram: the box (centre, size) (wide)
  // narrow screens (sim-root < 500 px wide): the three panels stack at full width, 600 x 740
  const GRN = { x0: 74, y0: 424, x1: 520, y1: 246, tmax: 6, vmax: 3.5 }, DN = { x: 400, y: 600, w: 94, h: 57 };
  let GR = GRW, D = DW, S = S0, narrow = false, sk = 1, OY = 0;
  const RED = [201, 42, 42], BLUE = [25, 113, 194], INKC = [31, 41, 51], MUTEDC = [107, 116, 128];
  let btn, selPinta, slV0, lV0, selSpeed, readout;
  let x, v, t, tRel, phase, running, trace, result, labels = [];

  const X = (xm) => X0 + (xm + RUNUP) * PXM;
  const params = () => ({ pinta: selPinta.value(), v0: Number(slV0.value()), Fmu: FRICTION[selPinta.value()] });
  const restart = () => { x = -RUNUP; v = 0; t = 0; tRel = 0; phase = 'valmis'; running = false; trace = [[0, 0]]; result = null; };

  // the box's motion over a simulated time step (exact for constant acceleration within a phase)
  function advance(dt) {
    const P = params();
    while (dt > 1e-9 && phase !== 'loppu') {
      if (phase === 'valmis') phase = 'tyonto';
      if (phase === 'tyonto') {
        const a = P.v0 * P.v0 / (2 * RUNUP), tLeft = (P.v0 - v) / a, h = Math.min(dt, tLeft);
        x += v * h + a * h * h / 2; v += a * h; t += h; dt -= h;
        if (h >= tLeft - 1e-12) { v = P.v0; x = 0; phase = 'liuku'; }
      } else {
        const dec = P.Fmu / M, tStop = dec > 0 ? v / dec : Infinity, tEnd = v > 0 ? solveEnd(v, dec) : Infinity;
        const h = Math.min(dt, tStop, tEnd);
        x += v * h - dec * h * h / 2; v = Math.max(0, v - dec * h); t += h; tRel += h; dt -= h;
        if (h >= tStop - 1e-12 && tStop <= tEnd) { v = 0; finish(); }
        else if (h >= tEnd - 1e-12) { x = LANE; finish(); }
      }
      trace.push([t, v]);
    }
  }
  function solveEnd(v0, dec) {                                        // time to reach the lane's end, if the box gets there
    const d = LANE - x;
    if (dec === 0) return d / v0;
    const disc = v0 * v0 - 2 * dec * d;
    return disc < 0 ? Infinity : (v0 - Math.sqrt(disc)) / dec;
  }
  // the run's length (s): only the frictionless box can outlast the 6 s axis (run-up 1/v0 s, lane 12/v0 s)
  const tEndRun = () => { const P = params(); return P.Fmu === 0 ? (2 * RUNUP + LANE) / P.v0 : 0; };
  function finish() { phase = 'loppu'; running = false; result = { s: x, tl: tRel, vl: v }; }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (phase === 'loppu') restart(); running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const lp = p.createElement('label').parent(controls); p.createSpan(__('pinta')).parent(lp); selPinta = p.createSelect().parent(lp);
    for (const k of ['matto', 'puu', 'jaa', 'kitkaton']) selPinta.option(__(k), k);
    selPinta.selected('puu');
    const l1 = p.createElement('label').parent(controls); lV0 = p.createSpan('').parent(l1); slV0 = p.createSlider(1, 3, 2, 0.5).parent(l1);
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('1');
    for (const e of [selPinta.elt, slV0.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { pinta: { input: selPinta.elt, unit: '' }, v0: { input: slV0.elt, unit: 'm/s' } },
      reset: () => { selPinta.selected('puu'); slV0.value(2); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    if (running) advance(Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value()));
    const P = params(), G = M * g;
    const pushing = phase === 'tyonto', sliding = phase === 'liuku' && v > 0;
    const F = pushing ? M * P.v0 * P.v0 / (2 * RUNUP) + P.Fmu : 0;   // the hand's force during the push
    const Fmu = (pushing || sliding) ? P.Fmu : 0;                       // sliding friction while the box moves
    const sumFx = F - Fmu;
    lV0.html(__('lahtonopeus', { v: tx(P.v0, 1) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat', { F: tx(F, 0), Fmu: tx(Fmu, 0), sx: tx(sumFx, 0), G: tx(G, 1), N: tx(G, 1),
      v: tx(v, 2), s: tx(Math.max(0, x), 2), t: tx(tRel, 2) }));
    window.simState = { pinta: P.pinta, v0: P.v0, m: M, F, Fmu, sumFx, G, N: G, v, x, t, tRel, phase, running,
      s: result ? result.s : null, tl: result ? result.tl : null, vl: result ? result.vl : null, gtmax: GRW.tmax, vTip: null, vArrow: null, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    const k = Math.max(1, 600 / cw);
    sk = narrow ? k : 1;                                                // strokes grow with the label size on a phone
    const fh = narrow ? Math.round(14 * k) : Math.round(11 * k);
    const H = narrow ? 740 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }   // the resize clears the drawing state: draw again next frame             // sim-embed.js keeps the box 600 wide and sizes it to the page
    GR = narrow ? GRN : GRW; D = narrow ? DN : DW; S = narrow ? 0.8 : S0;
    labels = [];
    p.background(250);
    situation(P, fh, narrow ? 1.2 : k, pushing);
    graph(fh, narrow ? 1 : k);
    diagram(F, Fmu, G, fh);
    window.simState.labels = labels;
  };

  // --- the situation picture: wall, the chosen floor with metre marks, the box, the hand, the velocity above the box ---
  function situation(P, fh, k, pushing) {
    backdrop(P.pinta);
    floor(P.pinta);
    p.stroke(...INKC); p.strokeWeight(2); p.line(0, FLOOR, 600, FLOOR);
    for (let m = 0; m <= LANE; m++) {
      p.stroke(...MUTEDC); p.strokeWeight(1.5); p.line(X(m), FLOOR + 22, X(m), FLOOR + 28);
      if (m % (k > 1.5 ? 4 : 2) === 0) lab(m === LANE ? `$${m}\\,\\text{m}$` : `$${m}$`, X(m), FLOOR + 26 + fh * 0.95, m === LANE ? 'r' : 'c', fh, MUTEDC);
    }
    p.stroke(...MUTEDC); p.strokeWeight(1.5); p.line(X(0), FLOOR + 25, X(LANE), FLOOR + 25);
    // the box: a wooden crate, its centre at x; a soft shadow lies under it on the floor
    const bw = 40, bh = 30, bx = X(Math.min(x, LANE)) - bw / 2, by = FLOOR - bh, c = p.drawingContext;
    c.save(); c.translate(bx + bw / 2, FLOOR + 1.5); c.scale(1, 0.16); const sh = c.createRadialGradient(0, 0, 3, 0, 0, 30); sh.addColorStop(0, 'rgba(0,0,0,0.42)'); sh.addColorStop(1, 'rgba(0,0,0,0)');
    c.fillStyle = sh; c.beginPath(); c.arc(0, 0, 30, 0, 2 * Math.PI); c.fill(); c.restore();
    // the hand: pushes the rear of the box during the run-up, then stays at the release point (a sleeve, a cuff, a fist)
    const hx = pushing || phase === 'valmis' ? bx : X(0) - bw / 2;
    c.save(); c.globalAlpha = 0.9; const sg = c.createLinearGradient(0, FLOOR - 22, 0, FLOOR - 8); sg.addColorStop(0, 'rgb(116,176,232)'); sg.addColorStop(0.5, 'rgb(62,138,208)'); sg.addColorStop(1, 'rgb(25,98,172)');
    c.fillStyle = sg; c.strokeStyle = 'rgba(18,70,124,0.9)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(-4, FLOOR - 23); c.lineTo(hx - 17, FLOOR - 20.5); c.lineTo(hx - 17, FLOOR - 8.5); c.lineTo(-4, FLOOR - 10); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = 'rgb(232,242,252)'; c.beginPath(); c.roundRect(hx - 19, FLOOR - 21.5, 5, 14, 1.5); c.fill(); c.stroke(); c.restore();
    c.save(); const hg = c.createRadialGradient(hx - 8, FLOOR - 17, 1, hx - 6, FLOOR - 14, 8); hg.addColorStop(0, 'rgb(252,238,208)'); hg.addColorStop(1, 'rgb(226,200,150)');
    c.fillStyle = hg; c.strokeStyle = rgb(INKC); c.lineWidth = 1.5; c.beginPath(); c.arc(hx - 6, FLOOR - 14, 7, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(31,41,51,0.45)'; c.lineWidth = 1; c.beginPath(); c.moveTo(hx - 3, FLOOR - 17.5); c.lineTo(hx - 7.5, FLOOR - 17.5); c.moveTo(hx - 2, FLOOR - 14); c.lineTo(hx - 7.5, FLOOR - 14); c.moveTo(hx - 3, FLOOR - 10.5); c.lineTo(hx - 7.5, FLOOR - 10.5); c.stroke(); c.restore();
    crate(bx, by, bw, bh);
    // the velocity: beside (above) the box, thin, blue, open head on a white edge; not a force
    if (v > 0.02) {
      const len = Math.max(8, 22 * v), cx = Math.min(bx + bw / 2, 596 - len / 2 - fh - 8), yv = by - 22;   // proportional to v; shifted in, never cut at the lane's end
      const shaft = () => { p.line(cx - len / 2, yv, cx + len / 2, yv); p.line(cx + len / 2, yv, cx + len / 2 - 8, yv - 5); p.line(cx + len / 2, yv, cx + len / 2 - 8, yv + 5); };
      p.stroke(255, 255, 255, 215); p.strokeWeight(5.5); shaft(); p.stroke(...BLUE); p.strokeWeight(2.5); shaft();
      lab('$\\overline{v}$', Math.min(cx + len / 2 + 6, 590 - fh), yv + fh * 0.36, 'l', fh, BLUE);
      window.simState.vTip = cx + len / 2; window.simState.vArrow = len;
    }
    lab(__('tilannekuva'), 10, narrow ? 12 + fh : 20, 'l', fh, INKC);
  }
  // a wooden crate: a frame of boards lit from above, a darker inset panel with a brace, nails in the corners
  function crate(bx, by, bw, bh) {
    const c = p.drawingContext, edge = 'rgb(128,88,36)';
    c.save(); c.lineJoin = 'round';
    const fg = c.createLinearGradient(0, by, 0, by + bh); fg.addColorStop(0, 'rgb(244,218,160)'); fg.addColorStop(0.5, 'rgb(228,192,124)'); fg.addColorStop(1, 'rgb(198,158,90)');
    c.fillStyle = fg; c.strokeStyle = edge; c.lineWidth = 1.5; c.beginPath(); c.roundRect(bx, by, bw, bh, 2); c.fill(); c.stroke();
    const ig = c.createLinearGradient(0, by + 5, 0, by + bh - 5); ig.addColorStop(0, 'rgb(206,166,98)'); ig.addColorStop(1, 'rgb(222,186,118)');
    c.fillStyle = ig; c.lineWidth = 1; c.beginPath(); c.rect(bx + 5, by + 5, bw - 10, bh - 10); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(128,88,36,0.55)'; c.beginPath(); c.moveTo(bx + 5, by + bh / 2); c.lineTo(bx + bw - 5, by + bh / 2); c.stroke();
    c.strokeStyle = fg; c.lineWidth = 4.5; c.beginPath(); c.moveTo(bx + 6.5, by + 6.5); c.lineTo(bx + bw - 6.5, by + bh - 6.5); c.stroke();          // the brace
    c.strokeStyle = edge; c.lineWidth = 0.9; c.beginPath(); c.moveTo(bx + 8.5, by + 5); c.lineTo(bx + bw - 5, by + bh - 8); c.moveTo(bx + 5, by + 8); c.lineTo(bx + bw - 8.5, by + bh - 5); c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.7)'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(bx + 3, by + 2.2); c.lineTo(bx + bw - 3, by + 2.2); c.stroke();   // light on the top board
    c.fillStyle = 'rgb(108,74,30)'; for (const [nx, ny] of [[2.8, 2.8], [bw - 2.8, 2.8], [2.8, bh - 2.8], [bw - 2.8, bh - 2.8]]) { c.beginPath(); c.arc(bx + nx, by + ny, 0.9, 0, 2 * Math.PI); c.fill(); }
    c.restore();
  }
  // the surroundings: a room for the mat and the wooden floor, a rink for the ice, an empty grid for the thought experiment
  function backdrop(kind) {
    const c = p.drawingContext;
    if (kind === 'jaa') {
      grect(0, 0, 600, 26, [[176, 208, 240], [222, 238, 251]], false, 0);
      for (let i = 0; i < 6; i++) { p.noStroke(); p.fill(255, 255, 255, 120); p.ellipse(60 + i * 100, 13, 86, 16); p.fill(255, 255, 255, 190); p.ellipse(60 + i * 100, 13, 52, 8); }   // the lights of the hall
      grect(0, 26, 600, 36, [[255, 255, 255], [232, 240, 246]], false, 0);   // the boards on the far side of the rink
      grect(0, 62, 600, FLOOR - 62, [[248, 251, 253], [208, 230, 251]], false, 0);   // the ice between the boards and the lane
      const cols = [[25, 113, 194], [201, 42, 42], [43, 138, 62], [232, 89, 12]];
      for (let i = 0; i < 8; i++) {                                    // plain colour panels on the boards, with a gloss
        const col = cols[i % 4]; grect(12 + i * 75, 32, 56, 22, [col.map((u) => u + 46), col, col.map((u) => u * 0.8)], false, 3);
        p.noStroke(); p.fill(255, 255, 255, 215); p.rect(20 + i * 75, 40, 30, 6, 1.5);
        c.save(); const rf = c.createLinearGradient(0, 62, 0, 104); rf.addColorStop(0, `rgba(${col.join(',')},0.2)`); rf.addColorStop(1, `rgba(${col.join(',')},0)`); c.fillStyle = rf; c.fillRect(12 + i * 75, 62, 56, 42); c.restore();
      }
      p.noStroke(); p.fill(245, 200, 66); p.rect(0, 57, 600, 5);        // the kick plate
      p.stroke(...INKC); p.strokeWeight(2); p.line(0, 26, 600, 26); p.line(0, 62, 600, 62);
      p.stroke(255, 255, 255, 200); p.strokeWeight(1); p.line(0, 28, 600, 28);
      p.noFill(); p.stroke(165, 216, 255); p.strokeWeight(2); for (let xx = 40; xx < 600; xx += 110) p.line(xx, 80, xx + 40, 80);
      p.stroke(255, 255, 255, 190); p.strokeWeight(1.2); for (let xx = 96; xx < 600; xx += 150) p.arc(xx, 126, 90, 34, Math.PI * 1.12, Math.PI * 1.5);   // skate marks
    } else if (kind === 'kitkaton') {
      grect(0, 0, 600, FLOOR, [[246, 241, 230], [255, 255, 255]], false, 0);
      p.stroke(227, 220, 203); p.strokeWeight(1);
      for (let xx = 0; xx <= 600; xx += 30) p.line(xx, 0, xx, FLOOR);
      for (let yy = FLOOR; yy >= 0; yy -= 30) p.line(0, yy, 600, yy);
      c.save(); const vg = c.createLinearGradient(0, FLOOR - 26, 0, FLOOR); vg.addColorStop(0, 'rgba(255,255,255,0)'); vg.addColorStop(1, 'rgba(255,255,255,0.85)'); c.fillStyle = vg; c.fillRect(0, FLOOR - 26, 600, 26); c.restore();
    } else {
      grect(0, 0, 600, FLOOR, [[246, 231, 196], [238, 214, 164], [226, 194, 134]], false, 0);
      for (const wx of [150, 420]) {                                   // two windows with sky and a cloud, light falling on the wall below
        c.save(); const lg = c.createLinearGradient(0, 94, 0, FLOOR - 10); lg.addColorStop(0, 'rgba(255,250,226,0.5)'); lg.addColorStop(1, 'rgba(255,250,226,0)');
        c.fillStyle = lg; c.beginPath(); c.moveTo(wx, 94); c.lineTo(wx + 96, 94); c.lineTo(wx + 122, FLOOR - 10); c.lineTo(wx + 16, FLOOR - 10); c.closePath(); c.fill(); c.restore();
        grect(wx, 22, 96, 66, [[140, 198, 250], [198, 228, 252], [236, 246, 252]], false, 3);
        p.noStroke(); p.fill(255, 255, 255, 235); p.ellipse(wx + 34, 48, 34, 13); p.ellipse(wx + 28, 44, 18, 12); p.ellipse(wx + 44, 42, 24, 15);
        p.noFill(); p.stroke(255, 255, 255, 235); p.strokeWeight(4.5); p.rect(wx, 22, 96, 66, 3); p.line(wx + 48, 22, wx + 48, 88); p.line(wx, 55, wx + 96, 55);   // white frame
        p.stroke(...INKC); p.strokeWeight(1.5); p.rect(wx - 2.5, 19.5, 101, 71, 4);
        p.stroke(31, 41, 51, 90); p.strokeWeight(1); p.rect(wx + 2.5, 24.5, 43, 28); p.rect(wx + 50.5, 24.5, 43, 28); p.rect(wx + 2.5, 57.5, 43, 28); p.rect(wx + 50.5, 57.5, 43, 28);
        grect(wx - 8, 90, 112, 6, [[236, 230, 216], [196, 188, 170]], false, 2);                                    // the sill
        p.noStroke(); p.fill(31, 41, 51, 26); p.rect(wx - 5, 97, 106, 3);
      }
      grect(0, FLOOR - 10, 600, 10, [[255, 255, 255], [232, 232, 228]], false, 0);                                    // the skirting board
      p.stroke(...INKC); p.strokeWeight(1.5); p.line(0, FLOOR - 10, 600, FLOOR - 10);
    }
  }
  function floor(kind) {
    const y = FLOOR, h = 14;
    if (kind === 'matto') {
      grect(X(-RUNUP) - 30, y, 600, h, [[196, 108, 52], [166, 80, 40], [132, 60, 30]], false, 0);
      p.stroke(242, 166, 156, 150); p.strokeWeight(1); for (let xx = 0; xx < 600; xx += 6) p.line(xx, y + 2, xx + 3, y + h - 2);
      p.stroke(255, 214, 190, 120); for (let xx = 3; xx < 600; xx += 6) p.line(xx, y + 1.5, xx + 1.5, y + 5);                 // the pile catches the light
    } else if (kind === 'puu') {
      grect(0, y, 600, h, [[246, 228, 188], [226, 192, 124], [204, 164, 94]], false, 0);
      p.stroke(169, 122, 53, 160); p.strokeWeight(1); for (let xx = 18; xx < 600; xx += 64) p.line(xx, y, xx, y + h);
      p.stroke(169, 122, 53, 70); for (let xx = 18; xx < 600; xx += 64) { p.line(xx + 8, y + 5, xx + 40, y + 5); p.line(xx + 22, y + 9.5, xx + 58, y + 9.5); }   // grain
      p.stroke(255, 255, 255, 150); p.line(0, y + 1.5, 600, y + 1.5);
    } else if (kind === 'jaa') {
      grect(0, y, 600, h, [[244, 250, 253], [200, 230, 252], [150, 204, 250]], false, 0);
      p.stroke(255, 255, 255, 220); p.strokeWeight(2); for (let xx = 30; xx < 600; xx += 90) p.line(xx, y + 4, xx + 26, y + 4);
      p.stroke(255, 255, 255, 150); p.strokeWeight(1); for (let xx = 62; xx < 600; xx += 90) p.line(xx, y + 9, xx + 14, y + 9);
    } else {
      grect(0, y, 600, h, [[255, 255, 255], [227, 220, 203]], false, 0);
      p.stroke(...MUTEDC); p.strokeWeight(1); p.drawingContext.setLineDash([4, 4]); p.line(0, y + h, 600, y + h); p.drawingContext.setLineDash([]);
    }
    if (kind !== 'kitkaton') { const c = p.drawingContext; c.save(); const sg = c.createLinearGradient(0, y + h, 0, y + h + 5); sg.addColorStop(0, 'rgba(31,41,51,0.22)'); sg.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sg; c.fillRect(0, y + h, 600, 5); c.restore(); }
  }

  // --- the (t, v) graph of the run so far ---
  function graph(fh, k) {
    // the graph and the force diagram lie on white cards (one card with a divider on a phone); the soft shadow is three
    // pale outlines (no canvas blur: light on a phone)
    for (const cd of narrow ? [[2, 184, 596, 552]] : [[4, 184, 328, 212], [340, 184, 256, 212]]) {
      p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w * sk); p.rect(cd[0], cd[1] + 1, cd[2], cd[3], 10 * sk); }
      p.noStroke(); p.fill(255); p.rect(...cd, 10 * sk);
    }
    if (narrow) { p.stroke(220); p.strokeWeight(1 * sk); p.line(14, 462, 586, 462); }
    const tm = tEndRun() > GR.tmax ? 14 : GR.tmax; window.simState.gtmax = tm;
    const TX = (tt) => GR.x0 + tt / tm * (GR.x1 - GR.x0), VY = (vv) => GR.y0 - vv / GR.vmax * (GR.y0 - GR.y1);
    p.stroke(227, 220, 203); p.strokeWeight(1);
    for (let i = 1; i <= tm; i++) p.line(TX(i), GR.y0, TX(i), GR.y1);
    for (let j = 1; j <= 3; j++) p.line(GR.x0, VY(j), GR.x1, VY(j));
    p.stroke(...INKC); p.strokeWeight(2 * sk); p.line(GR.x0, GR.y0, GR.x1 + 14, GR.y0); p.line(GR.x0, GR.y0, GR.x0, GR.y1 - 14);
    p.noStroke(); p.fill(...INKC);
    p.triangle(GR.x1 + 20, GR.y0, GR.x1 + 10, GR.y0 - 4 * sk, GR.x1 + 10, GR.y0 + 4 * sk);
    p.triangle(GR.x0, GR.y1 - 20, GR.x0 - 4 * sk, GR.y1 - 10, GR.x0 + 4 * sk, GR.y1 - 10);
    for (let i = 1; i <= tm; i++) if ((k <= 1.5 && tm === GR.tmax) || i % (tm > GR.tmax && k > 1.5 ? 4 : 2) === 0) lab(`$${i}$`, TX(i), GR.y0 + 6 + fh, 'c', fh, MUTEDC);
    for (let j = 1; j <= 3; j++) lab(`$${j}$`, GR.x0 - 6, VY(j) + fh * 0.36, 'r', fh, MUTEDC);
    lab('$0$', GR.x0 - 6, GR.y0 + 6 + fh * 0.6, 'r', fh, MUTEDC);
    lab('$v\\ (\\text{m/s})$', GR.x0 + 8, GR.y1 - 14, 'l', fh, INKC);
    lab('$t\\ (\\text{s})$', GR.x1 + 24, GR.y0 - fh * 0.9, 'r', fh, INKC);
    const curve = () => { p.beginShape(); for (const [tt, vv] of trace) { if (tt > tm) break; p.vertex(TX(tt), VY(vv)); } p.endShape(); };
    p.noFill(); p.strokeJoin(p.ROUND); p.stroke(...BLUE, 34); p.strokeWeight(9 * sk); curve();          // a soft glow under the line
    p.stroke(...BLUE); p.strokeWeight(3 * sk); curve();
    if (t <= tm) {                                                 // the present moment: a halo, and a ring that spreads while the clock runs
      const px = TX(t), py = VY(v);
      p.noStroke(); p.fill(...BLUE, 44); p.circle(px, py, 22 * sk);
      if (running) { const u = (p.millis() % 900) / 900; p.noFill(); p.stroke(...BLUE, 150 * (1 - u)); p.strokeWeight(2 * sk); p.circle(px, py, (12 + 22 * u) * sk); }
      p.stroke(255); p.strokeWeight(1.5 * sk); p.fill(...BLUE); p.circle(px, py, 10 * sk);
    }
  }

  // --- the force diagram: the box a plain rectangle; G from the centre, N from the bottom face, the push ending at the
  //     rear side, friction from the rear bottom corner; one scale for every setting ---
  function diagram(F, Fmu, G, fh) {
    lab(__('voimakuvio'), narrow ? 10 : 348, narrow ? 450 + fh * 1.5 : 214, 'l', fh, INKC);
    grect(D.x - D.w / 2, D.y - D.h / 2, D.w, D.h, [[251, 248, 240], [240, 234, 220]], false, 0);
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2 * sk); p.rect(D.x - D.w / 2, D.y - D.h / 2, D.w, D.h);
    const left = D.x - D.w / 2, bottom = D.y + D.h / 2;
    arrow([D.x, D.y], [0, -G], '$\\overline{G}$', [10 * sk, 4], fh, 'l');
    arrow([D.x - 18, bottom], [0, G], '$\\overline{N}$', [-10 * sk, -4], fh, 'r');
    if (F > 0) {
      const tail = [left - F * S, D.y - 8];
      arrow(tail, [F, 0], '$\\overline{F}$', [F * S / 2, -14 * sk], fh, 'c', true);
    }
    if (Fmu > 0) arrow([left, bottom], [-Fmu, 0], '$\\overline{F}_\\mu$', [0, 0], fh, 'c', false, true);
  }
  // an arrow from `at` along vec (newtons, y up), at least 12 px long so that a small force still shows; the label at
  // the tip plus off (or at its middle for a push, under it for friction)
  function arrow(at, vec, name, off, fh, align, mid, below) {
    let L = Math.hypot(vec[0], vec[1]) * S; if (L < 0.5) return; L = Math.max(L, 12 * sk);
    const ux = vec[0] / Math.hypot(vec[0], vec[1]), uy = -vec[1] / Math.hypot(vec[0], vec[1]);
    const x2 = at[0] + ux * L, y2 = at[1] + uy * L, a = Math.atan2(uy, ux), H = Math.min(11 * sk, L * 0.6);
    // a straight shaft and a sharp filled head on a white edge; the tip marks the length
    const c = p.drawingContext, hw = H * 0.45;
    c.save(); c.translate(at[0], at[1]); c.rotate(a); c.lineCap = 'butt';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - H, -hw); c.lineTo(L - H * 0.8, 0); c.lineTo(L - H, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 6.5 * sk; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - H * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3 * sk; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = rgb(RED); c.lineWidth = 3.5 * sk; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - H * 0.8, 0); c.stroke();
    head(); c.fillStyle = rgb(RED); c.fill(); c.restore();
    if (mid) lab(name, at[0] + off[0], at[1] + off[1], 'c', fh, RED);
    else if (below) lab(name, (at[0] + x2) / 2, y2 + fh * 1.5, 'c', fh, RED);
    else lab(name, x2 + off[0], y2 + off[1] + (uy > 0 ? fh * 0.9 : 0), align, fh, RED);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  function grect(x, y, w, h, stops, horiz, r = 4) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, horiz ? x + w : x, horiz ? y : y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.map((q) => Math.min(255, Math.round(q))).join(',')})`));
    c.fillStyle = gr; c.strokeStyle = r ? 'rgba(0,0,0,0.35)' : 'rgba(0,0,0,0)'; c.lineWidth = 1; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.stroke(); c.restore();
  }
  const rgb = (q) => `rgb(${q.map((u) => Math.max(0, Math.min(255, Math.round(u)))).join(',')})`;
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
