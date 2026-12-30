// fy4-5 Voimakuvio ja voimien yhteisvaikutus: a sled on ice pulled by a rope or pushed by a handle at an angle α, beside
// its force diagram. Model: friction on the ice is neglected; the force F of the rope (pull, up from the horizontal) or of
// the handle (push, down from the horizontal) acts at the angle α; weight G = mg is vertical; the ice's normal force N is
// perpendicular to the ice. Vertically the sled does not accelerate: N = G − F sin α (pull) or N = G + F sin α (push).
// Horizontally ΣF_x = F cos α = m a. F ≤ 150 N and m ≥ 20 kg keep F sin α below G, so the sled never leaves the ice.
// Left: the situation picture (tilannekuva) with the velocity v as a thin blue arrow beside the sled, never a force.
// Right: the force diagram (voimakuvio) drawn to one fixed scale for every setting, so lengths can be compared: solid red
// arrows are forces, dashed ones the components of F (checkbox). The sled is a plain rectangle and every force starts at
// its point of application on it (a push ends there, at the handle); no point-particle diagram (Finnish upper secondary).
// Build mode (work queue 58.4, "Voimakuvio: rakenna itse"): the diagram starts empty; the reader adds forces from a palette
// (weight, normal force, the force of the rope or handle, and two that do not belong here: friction, which the model
// leaves out, and the "force of motion" of a common misconception), turns each arrow in 15° steps and sets its length in
// 10 N steps by dragging its free end (sim-embed.js flSimDrag) or with the arrow keys, and presses Tarkista. The check
// compares the reader's vectors with the model's: the set of forces, each direction (the angle between the two vectors at
// most 10°) and the order of the lengths. It answers with three shared criteria ticked or crossed, never with the diagram;
// the ready-made diagram is one choice away. While an experiment has locked a control the diagram is the ready-made one.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, GROUND = 262, SLED = { x: 150, w: 92, h: 30 };         // m/s²; situation: ice level, sled position and size
  // two layouts in sketch coordinates (canvas 600 wide): side by side, and on a narrow screen the situation above the force
  // diagram, which then has the full width and longer arrows, so the labels and the five grips stay apart.
  // sw, sh: the situation picture; panel: the diagram's sheet; d: the sled's rectangle in it (centre, size); s: px per newton
  const WIDE = { h: 400, sw: 330, sh: 400, sled: 150, s: 0.34, panel: { x: 338, y: 0, w: 262, h: 400 }, d: { x: 468, y: 228, w: 90, h: 34 }, nx: 14, fx: 26, ly: 0 };
  const STACK = { h: 830, sw: 600, sh: 330, sled: 300, s: 0.5, panel: { x: 0, y: 330, w: 600, h: 500 }, d: { x: 300, y: 630, w: 130, h: 48 }, nx: 28, fx: 36, ly: 14 };
  let G_ = WIDE, S = G_.s, D = G_.d;
  const RED = [201, 42, 42], BLUE = [25, 113, 194], INKC = [31, 41, 51];
  let btn, slF, slA, lF, lA, selTapa, selM, cbKomp, selSpeed, readout;
  let selKuvio, btnCheck, result, built = [], verdict = null, shown = null;
  // the palette of the build mode: where each arrow starts on the sled, and the direction it has when it is added (never the right one)
  const free = () => ({ x0: G_.panel.x + 12, x1: G_.panel.x + G_.panel.w - 8, y0: G_.panel.y + 40, y1: G_.panel.y + G_.panel.h - 8 });   // where a grip may be
  const STEP_A = 15, STEP_F = 10, MIN_F = 30, NEW_F = 150;
  const PALETTE = [
    { id: 'G', key: 'p_paino', sym: '$\\overline{G}$', at: () => [D.x, D.y], a0: () => 180 },
    { id: 'N', key: 'p_tuki', sym: '$\\overline{N}$', at: () => [D.x - G_.nx, D.y + D.h / 2], a0: () => 240 },
    { id: 'F', key: 'p_naru', sym: '$\\overline{F}$', at: (push) => [D.x + (push ? -1 : 1) * D.w / 2, D.y - D.h / 2], a0: (push) => (push ? 270 : 90) },
    { id: 'Fmu', key: 'p_kitka', sym: '$\\overline{F}_\\mu$', at: () => [D.x + G_.fx, D.y + D.h / 2], a0: () => 300 },
    { id: 'L', key: 'p_liike', sym: null, at: () => [D.x + D.w / 2, D.y + G_.ly], a0: () => 0 },
  ];
  const plain = (t) => t.replace(/\$[^$]*\$/g, '').replace(/\s+/g, ' ').trim();   // a palette text without its symbol: a handle's name for a screen reader
  const building = () => selKuvio && selKuvio.value() === 'itse';
  const pushing = () => selTapa.value() === 'tyonto';
  const vecOf = (b) => [b.F * Math.cos(b.ang * Math.PI / 180), b.F * Math.sin(b.ang * Math.PI / 180)];   // newtons, x right, y up
  // the free end of a built arrow on the canvas: its tip, or its tail when the arrow ends at its point of application (a push)
  const freeEnd = (b) => { const [x, y] = b.def.at(pushing()), v = vecOf(b), s = b.id === 'F' && pushing() ? -S : S; return [x + v[0] * s, y - v[1] * s]; };
  const inPanel = (b) => { const [x, y] = freeEnd(b); const P = free(); return x >= P.x0 && x <= P.x1 && y >= P.y0 && y <= P.y1; };
  const setArrow = (b, ang, F) => {
    b.ang = ((Math.round(ang / STEP_A) * STEP_A) % 360 + 360) % 360;
    b.F = Math.max(MIN_F, Math.round(F / STEP_F) * STEP_F);
    while (b.F > MIN_F && !inPanel(b)) b.F -= STEP_F;                       // the free end stays on the diagram's panel
    verdict = null;
  };
  // the check, with vectors: the model's forces against the reader's arrows
  const check = () => {
    const f = forces(), want = { G: [0, -f.G], N: [0, f.N] };
    if (f.F > 0) want.F = [f.Fx, f.Fy];
    const on = built.filter((b) => b.on), need = Object.keys(want), have = on.filter((b) => want[b.id]);
    const len = (u) => Math.hypot(u[0], u[1]);
    const between = (u, w) => Math.acos(Math.max(-1, Math.min(1, (u[0] * w[0] + u[1] * w[1]) / (len(u) * len(w))))) * 180 / Math.PI;
    const voimat = have.length === need.length && on.length === need.length;
    const suunnat = have.length > 0 && have.every((b) => between(vecOf(b), want[b.id]) <= 10.001);
    let suuruudet = have.length === need.length;
    for (let i = 0; i < have.length; i++) for (let j = i + 1; j < have.length; j++) {
      const a = len(want[have[i].id]), c = len(want[have[j].id]), A = have[i].F, C = have[j].F;
      if (Math.abs(a - c) <= 0.1 * Math.max(a, c)) { if (Math.abs(A - C) > 0.25 * Math.max(A, C)) suuruudet = false; }   // about equal in the model: about equal in the drawing
      else if ((a - c) * (A - C) <= 0) suuruudet = false;                                                                   // otherwise the same order
    }
    verdict = { voimat, suunnat, suuruudet };
  };
  let v = 0, scroll = 0, running = false, labels = [];

  const forces = () => {
    const F = Number(slF.value()), al = Number(slA.value()) * Math.PI / 180, m = Number(selM.value());
    const push = selTapa.value() === 'tyonto';
    const G = m * g, Fx = F * Math.cos(al), Fy = (push ? -1 : 1) * F * Math.sin(al);
    const N = G - Fy;                                                    // vertical: N + F_y − G = 0
    return { F, al, m, push, G, Fx, Fy, N, sumFx: Fx, a: Fx / m };
  };
  const VMAX = 12;
  const restart = () => { v = 0; scroll = 0; running = false; };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (v >= VMAX) restart(); running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const lt = p.createElement('label').parent(controls); p.createSpan(__('tapa')).parent(lt); selTapa = p.createSelect().parent(lt);
    selTapa.option(__('veto'), 'veto'); selTapa.option(__('tyonto'), 'tyonto');
    const l1 = p.createElement('label').parent(controls); lF = p.createSpan('').parent(l1); slF = p.createSlider(0, 150, 100, 10).parent(l1);
    const l2 = p.createElement('label').parent(controls); lA = p.createSpan('').parent(l2); slA = p.createSlider(0, 80, 30, 5).parent(l2);
    const lm = p.createElement('label').parent(controls); p.createSpan(__('massa')).parent(lm); selM = p.createSelect().parent(lm);
    for (const m of [20, 30, 40]) selM.option(`${m} kg`, String(m));
    selM.selected('20');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('1');
    const lk = p.createElement('label').parent(controls); cbKomp = p.createCheckbox('', false).parent(lk); p.createSpan(__('komponentit')).parent(lk);
    for (const e of [selTapa.elt, selM.elt, slF.elt, slA.elt]) { e.addEventListener('input', () => { v = 0; verdict = null; }); e.addEventListener('change', () => { v = 0; verdict = null; }); }
    // build mode: the choice, the palette (shown in build mode only) and the check
    const lq = p.createElement('label').parent(controls); p.createSpan(__('kuvio_valinta')).parent(lq); selKuvio = p.createSelect().parent(lq);
    selKuvio.option(__('valmis'), 'valmis'); selKuvio.option(__('rakenna'), 'itse'); selKuvio.selected('valmis');
    selKuvio.elt.addEventListener('change', () => { verdict = null; });
    built = PALETTE.map((def) => {
      const lab_ = p.createElement('label').parent(controls), cb = p.createCheckbox('', false).parent(lab_); p.createSpan(__(def.key)).parent(lab_);
      const b = { id: def.id, def, on: false, ang: 0, F: NEW_F, cb, row: lab_ };
      cb.elt.addEventListener('change', () => { b.on = cb.checked(); if (b.on) setArrow(b, def.a0(pushing()), NEW_F); verdict = null; });
      return b;
    });
    btnCheck = p.createButton(__('tarkista')).parent(controls); btnCheck.elt.addEventListener('click', check);
    result = p.createDiv('').parent('sim-root').class('readout'); result.elt.setAttribute('aria-live', 'polite');
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    // the free ends of the built arrows are dragged or moved with the arrow keys (← → turn by 15°, ↑ ↓ change the length by 10 N)
    if (window.flSimDrag) window.flSimDrag(p.canvas, {
      handles: () => (building() ? built.filter((b) => b.on).map((b) => { const [x, y] = freeEnd(b); return { id: b.id, x, y, label: plain(__(b.def.key)), value: `${b.ang}°, ${b.F} N` }; }) : []),
      onDrag: (x, y, h) => {
        const b = built.find((q) => q.id === h.id), [ax, ay] = b.def.at(pushing()), sgn = b.id === 'F' && pushing() ? -1 : 1;
        const dx = sgn * (x - ax), dy = sgn * (ay - y);
        if (Math.hypot(dx, dy) > 4) setArrow(b, Math.atan2(dy, dx) * 180 / Math.PI, Math.hypot(dx, dy) / S);
      },
      onKey: (dx, dy, h) => { const b = built.find((q) => q.id === h.id); setArrow(b, b.ang - dx * STEP_A, b.F - dy * STEP_F); },
    });
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { F: { input: slF.elt, unit: 'N' }, alpha: { input: slA.elt, unit: '°' }, m: { input: selM.elt, unit: 'kg' }, tapa: { input: selTapa.elt, unit: '' } },
      reset: () => { slF.value(100); slA.value(30); selM.selected('20'); selTapa.selected('veto'); cbKomp.checked(false); selKuvio.selected('valmis');
                     for (const b of built) { b.on = false; b.cb.checked(false); } verdict = null; restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  // an experiment's numeric question asks for F_y: while the experiment locks the controls the readout keeps |F_y| back, until a number is checked (B 685)
  let answered = false;
  document.addEventListener('submit', (e) => {
    const form = e.target.closest && e.target.closest('.exp-question form.check');
    const input = form && form.querySelector('input');
    if (input && window.flParse && Number.isFinite(window.flParse(input.value))) { answered = true; p.redraw(); }
  }, true);

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const want = (document.getElementById('sim-root').clientWidth || 600) < 520 ? STACK : WIDE;
    if (want !== G_) { G_ = want; S = G_.s; D = G_.d; SLED.x = G_.sled; p.resizeCanvas(600, G_.h); }
    const f = forces();
    if (running) { const dt = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value()); v = Math.min(VMAX, v + f.a * dt); scroll = (scroll + v * dt * 40) % 60; if (v >= VMAX) running = false; }   // the run ends at VMAX: the picture's arrow and ground stop growing there
    lF.html(__('voima', { F: tx(f.F, 0) })); lA.html(__('kulma', { a: tx(f.al * 180 / Math.PI, 0) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat', { G: tx(f.G, 0), N: tx(f.N, 0), Fx: tx(f.Fx, 0), Fy: !answered && [slF, slA, selM, selTapa].some((e) => e.elt.disabled) ? '?' : tx(Math.abs(f.Fy), 0), sx: tx(f.sumFx, 0), a: tx(f.a, 2), v: tx(v, 1) }));
    // an experiment that has locked a control reads the ready-made diagram: build mode waits until it ends
    const locked = [slF, slA, selM, selTapa].some((e) => e.elt.disabled);
    if (locked && building()) { selKuvio.selected('valmis'); verdict = null; }
    if (selKuvio.elt.disabled !== locked) selKuvio.elt.disabled = locked;
    const itse = building(), on = built.filter((b) => b.on);
    for (const b of built) { const d = itse ? '' : 'none'; if (b.row.elt.style.display !== d) b.row.elt.style.display = d; }
    if (btnCheck.elt.hidden === itse) btnCheck.elt.hidden = !itse;
    for (const b of on) if (!inPanel(b)) setArrow(b, b.ang, b.F);            // pull ↔ push moves the rope's arrow: keep it on the panel
    const rows = itse && verdict ? [['voimat', 'k_voimat'], ['suunnat', 'k_suunnat'], ['suuruudet', 'k_suuruudet']].map(([q, key]) => `${verdict[q] ? '✓' : '✗'} ${__(key)}`).join('<br>') : '';
    if (rows !== shown) { shown = rows; result.html(rows); }
    const sum = on.reduce((a, b) => { const u = vecOf(b); return [a[0] + u[0], a[1] + u[1]]; }, [0, 0]);
    window.simState = { F: f.F, alpha: f.al * 180 / Math.PI, m: f.m, tapa: selTapa.value(), komponentit: cbKomp.checked(),
                        G: f.G, N: f.N, Fx: f.Fx, Fy: f.Fy, sumFx: f.sumFx, sumFy: f.N + f.Fy - f.G, a: f.a, v, running,
                        kuvio: itse ? 'itse' : 'valmis', oma: on.map((b) => ({ id: b.id, kulma: b.ang, F: b.F })), omaSumma: sum,
                        tarkistus: itse && verdict ? { voimat: verdict.voimat ? 1 : 0, suunnat: verdict.suunnat ? 1 : 0, suuruudet: verdict.suuruudet ? 1 : 0 } : null, labels: null };
    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const fh = Math.round((k > 1.2 ? 14 : 12) * k);                         // 14 CSS px on a phone, 12 on a wide screen (visual audit 2026-11-01)
    labels = [];
    p.background(250);
    situation(f, fh);
    diagram(f, fh, k);
    window.simState.labels = labels;
  };

  // --- the situation picture: sky, ice with moving marks, the sled, the rope or handle, the velocity beside the sled ---
  function situation(f, fh) {
    const c = p.drawingContext;
    const sw = G_.sw, fx = sw / 330;
    grect(0, 0, sw, GROUND, [[168, 206, 242], [212, 232, 250], [242, 248, 255]], false, 0);
    p.noStroke();
    for (const [x, y, u] of [[226, 60, 0.8], [96, 92, 0.6]]) {              // clouds: a flat base and three lobes each
      p.push(); p.translate(x * (fx - 1), 0);
      p.fill(255, 255, 255, 210); p.ellipse(x, y, 54 * u, 13 * u); p.ellipse(x - 12 * u, y - 5 * u, 24 * u, 15 * u); p.ellipse(x + 5 * u, y - 8 * u, 30 * u, 19 * u); p.ellipse(x + 20 * u, y - 3 * u, 22 * u, 12 * u);
      p.pop();
    }
    // the far shore: two ranges of snowy hills, paler far away, and a row of spruces
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(0, GROUND);
      for (let x = 0; x <= sw; x += 10) p.vertex(x, GROUND - base - a1 * Math.sin(x * f1 + ph) - a2 * Math.sin(x * f2 + 2 * ph)); p.vertex(sw, GROUND); p.endShape(p.CLOSE); };
    hills([196, 214, 236], 30, 9, 0.014, 4, 0.037, 0.5); hills([226, 236, 247], 15, 6, 0.019, 3, 0.047, 2.1);
    for (const [x, hh] of [[18, 20], [34, 15], [262, 22], [280, 16], [300, 19], [318, 13]]) {
      p.push(); p.translate(x * (fx - 1), 0);
      p.fill(92, 78, 62); p.rect(x - 1, GROUND - 14, 2, 6);
      for (const [q, col] of [[0, [58, 110, 92]], [1, [72, 128, 106]]]) { p.fill(...col); p.triangle(x, GROUND - 12 - hh + q * hh * 0.34, x - hh * (0.22 + q * 0.12), GROUND - 12 - (1 - q) * hh * 0.42, x + hh * (0.22 + q * 0.12), GROUND - 12 - (1 - q) * hh * 0.42); }
      p.fill(255, 255, 255, 200); p.triangle(x, GROUND - 12 - hh, x - hh * 0.09, GROUND - 12 - hh * 0.72, x + hh * 0.09, GROUND - 12 - hh * 0.72);
      p.pop();
    }
    p.fill(236, 243, 250); p.rect(0, GROUND - 9, sw, 9);                   // the snowy shore line
    grect(0, GROUND, sw, G_.sh - GROUND, [[238, 246, 252], [214, 231, 246], [186, 212, 236]], false, 0);   // the ice
    c.save(); c.beginPath(); c.rect(0, GROUND, sw, G_.sh - GROUND); c.clip();                                // pale reflections of the sky on the ice
    p.fill(255, 255, 255, 70); p.quad(40, GROUND, 86, GROUND, 26, 400, -40, 400); p.quad(210, GROUND, 236, GROUND, 196, 400, 150, 400); c.restore();
    p.stroke(120, 150, 180); p.strokeWeight(2); p.line(0, GROUND, sw, GROUND);
    p.stroke(160, 185, 210); p.strokeWeight(1.5);
    for (let x = -scroll; x < sw; x += 60) p.line(x, GROUND + 14, x + 26, GROUND + 14);
    p.stroke(255, 255, 255, 170); p.strokeWeight(1);
    for (let x = -scroll; x < sw; x += 60) p.line(x + 34, GROUND + 30, x + 50, GROUND + 30);              // finer marks nearer the viewer, moving with the others
    const x0 = SLED.x - SLED.w / 2, y0 = GROUND - SLED.h;
    c.save(); c.translate(SLED.x + 2, GROUND + 3); c.scale(1, 0.12); const sh = c.createRadialGradient(0, 0, 4, 0, 0, 62); sh.addColorStop(0, 'rgba(30,60,90,0.42)'); sh.addColorStop(1, 'rgba(30,60,90,0)');
    c.fillStyle = sh; c.beginPath(); c.arc(0, 0, 62, 0, 2 * Math.PI); c.fill(); c.restore();               // the sled's shadow on the ice
    // runners (steel, with a highlight), their posts, and the box of boards
    p.noFill(); p.stroke(70, 80, 95); p.strokeWeight(3); p.line(x0 - 4, GROUND - 2, x0 + SLED.w, GROUND - 2);
    p.arc(x0 + SLED.w, GROUND - 12, 20, 20, -p.HALF_PI, p.HALF_PI);
    p.stroke(206, 216, 228); p.strokeWeight(1); p.line(x0 - 3, GROUND - 2.8, x0 + SLED.w, GROUND - 2.8);
    p.stroke(70, 80, 95); p.strokeWeight(2.5); p.line(x0 + 14, GROUND - 6, x0 + 14, GROUND - 2); p.line(x0 + SLED.w - 16, GROUND - 6, x0 + SLED.w - 16, GROUND - 2);
    grect(x0 + 4, y0, SLED.w - 8, SLED.h - 6, [[236, 150, 84], [208, 112, 54], [164, 78, 34]], false, 4);
    p.stroke(128, 58, 24, 150); p.strokeWeight(1); p.line(x0 + 7, y0 + 8, x0 + SLED.w - 7, y0 + 8); p.line(x0 + 7, y0 + 16, x0 + SLED.w - 7, y0 + 16);   // boards
    p.stroke(255, 255, 255, 150); p.strokeWeight(1.4); p.line(x0 + 9, y0 + 2.5, x0 + SLED.w - 9, y0 + 2.5);
    p.noStroke(); p.fill(108, 48, 20); for (const nx of [x0 + 9, x0 + SLED.w - 9]) for (const ny of [y0 + 4.5, y0 + 12, y0 + 20]) p.circle(nx, ny, 1.8);
    // rope (pull: from the front, up at α) or handle (push: from behind, down at α into the sled)
    const L = 120, ax = f.push ? x0 + 4 : x0 + SLED.w - 4, ay = y0 + 6;
    const ex = f.push ? ax - L * Math.cos(f.al) : ax + L * Math.cos(f.al), ey = ay - L * Math.sin(f.al);
    if (f.push) { p.stroke(62, 64, 74); p.strokeWeight(5); p.line(ax, ay, ex, ey); const nx = Math.sin(f.al) * 1.2, ny = Math.cos(f.al) * 1.2; p.stroke(176, 182, 194); p.strokeWeight(1.2); p.line(ax + nx, ay - ny, ex + nx, ey - ny); }   // a steel handle
    else { p.stroke(150, 110, 60); p.strokeWeight(2.5); p.line(ax, ay, ex, ey); p.stroke(214, 180, 126); p.strokeWeight(1); c.setLineDash([3, 3]); p.line(ax, ay, ex, ey); c.setLineDash([]); }   // a twisted rope
    c.save(); const mg = c.createRadialGradient(ex - 1.5, ey - 1.5, 0.5, ex, ey, 6); mg.addColorStop(0, 'rgb(132,138,148)'); mg.addColorStop(1, 'rgb(58,62,70)');
    c.fillStyle = mg; c.strokeStyle = 'rgb(31,41,51)'; c.lineWidth = 1; c.beginPath(); c.arc(ex, ey, 5.5, 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();   // the hand (a mitten)
    // the velocity: beside the sled, thin, blue, open head; not a force
    if (v > 0.02) {
      const len = Math.min(80, 14 + v * 12), yv = y0 - 40;
      const shaft = () => { p.line(SLED.x - len / 2, yv, SLED.x + len / 2, yv); p.line(SLED.x + len / 2, yv, SLED.x + len / 2 - 9, yv - 5); p.line(SLED.x + len / 2, yv, SLED.x + len / 2 - 9, yv + 5); };
      p.stroke(255, 255, 255, 215); p.strokeWeight(5.5); shaft(); p.stroke(...BLUE); p.strokeWeight(2.5); shaft();   // on a white edge
      lab('$\\overline{v}$', SLED.x + len / 2 + 8, yv + fh * 0.36, 'l', fh, BLUE);
    }
    lab(__('tilannekuva'), 10, 22, 'l', fh, INKC);
    lab(`$v = ${tx(v, 1)}\\,\\text{m/s}$`, 10, 22 + fh * 1.5, 'l', fh, BLUE);
  }

  // --- the force diagram: one scale for every setting; the sled a plain rectangle with the points of application ---
  function diagram(f, fh, k) {
    const P = G_.panel, side = G_ === WIDE;
    p.noStroke(); p.fill(255); p.rect(P.x, P.y, P.w, P.h);
    { const c = p.drawingContext; c.save(); const sg = side ? c.createLinearGradient(P.x, 0, P.x + 8, 0) : c.createLinearGradient(0, P.y, 0, P.y + 8);
      sg.addColorStop(0, 'rgba(31,41,51,0.12)'); sg.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sg; c.fillRect(P.x, P.y, side ? 8 : P.w, side ? P.h : 8); c.restore(); }   // the panel's edge
    p.stroke(220); p.strokeWeight(1); p.line(P.x, P.y, side ? P.x : P.x + P.w, side ? P.y + P.h : P.y);
    lab(__('voimakuvio'), P.x + 12, P.y + 22, 'l', fh, INKC);
    const w = D.w, h = D.h;
    grect(D.x - w / 2, D.y - h / 2, w, h, [[251, 248, 240], [240, 234, 220]], false, 0);
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2); p.rect(D.x - w / 2, D.y - h / 2, w, h);
    if (building()) {                                       // the reader's own arrows, each with a grip at its free end
      const push = f.push;
      for (const b of built) {
        if (!b.on) continue;
        const at = b.def.at(push), u = vecOf(b), atTip = b.id === 'F' && push, name = b.def.sym || `$\\text{${__(b.def.key)}}$`;
        arrow(atTip ? [at[0] - u[0] * S, at[1] + u[1] * S] : at, u, name, fh, k, atTip, true);
        const [gx, gy] = freeEnd(b);
        p.stroke(...RED); p.strokeWeight(2); p.fill(255); p.circle(gx, gy, atTip ? 11 : 9);
      }
      return;
    }
    const pG = [D.x, D.y], pN = [D.x - 14, D.y + h / 2];   // N left of G, clear of the F_y label
    const pF = f.push ? [D.x - w / 2, D.y - h / 2] : [D.x + w / 2, D.y - h / 2];   // the handle's or the rope's corner
    const F = [f.Fx, f.Fy];
    arrow(pG, [0, -f.G], '$\\overline{G}$', fh, k);
    arrow(pN, [0, f.N], '$\\overline{N}$', fh, k);
    if (f.F > 0) {
      // a pull starts at the rope's corner; a push ends at the handle's corner, so the arrow stays off the sled
      const tail = f.push ? [pF[0] - F[0] * S, pF[1] + F[1] * S] : pF;
      arrow(tail, F, '$\\overline{F}$', fh, k, f.push);
      if (cbKomp.checked() && f.al > 0.01) {
        dashed(tail, [F[0], 0], '$\\overline{F}_x$', fh, k); dashed(tail, [0, F[1]], '$\\overline{F}_y$', fh, k);
      }
    }
  }
  function arrow(at, vec, name, fh, k, atTail, inside) {
    const x2 = at[0] + vec[0] * S, y2 = at[1] - vec[1] * S, L = Math.hypot(x2 - at[0], y2 - at[1]);
    if (L < 1) return;
    const a = Math.atan2(y2 - at[1], x2 - at[0]), H = 12;
    // a straight shaft and a sharp filled head on a white edge; the tip marks the length (the head shrinks with a short force)
    const c = p.drawingContext, hl = Math.min(H, L * 0.7), hw = hl * 0.43, red = `rgb(${RED.join(',')})`;
    c.save(); c.translate(at[0], at[1]); c.rotate(a); c.lineCap = 'butt';
    const head = () => { c.beginPath(); c.moveTo(L, 0); c.lineTo(L - hl, -hw); c.lineTo(L - hl * 0.8, 0); c.lineTo(L - hl, hw); c.closePath(); };
    c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 6.5; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.lineWidth = 3; c.lineJoin = 'round'; c.stroke();
    c.strokeStyle = red; c.lineWidth = 3.5; c.beginPath(); c.moveTo(0, 0); c.lineTo(L - hl * 0.8, 0); c.stroke();
    head(); c.fillStyle = red; c.fill(); c.restore();
    const [lx, ly] = atTail ? [at[0] - 16 * Math.cos(a), at[1] - 16 * Math.sin(a)] : [x2 + 16 * Math.cos(a), y2 + 16 * Math.sin(a)];
    if (inside) {                                           // a built arrow: its name (a word for the force of motion) clears the grip and stays on the panel
      p.textSize(fh); const w = p.textWidth(name), q = atTail ? -1 : 1, far = 4 + Math.abs(Math.cos(a)) * w / 2 + Math.abs(Math.sin(a)) * fh / 2;
      const P = G_.panel, wx = lx + q * far * Math.cos(a), cx = Math.max(P.x + 6 + w / 2, Math.min(P.x + P.w - 4 - w / 2, wx));
      let cy = ly + q * far * Math.sin(a);
      if (Math.abs(cx - wx) > 2) cy -= fh * 1.2;            // no room beyond the free end: above the arrow
      lab(name, cx, Math.max(P.y + fh, Math.min(P.y + P.h - 6, cy + fh * 0.36)), 'c', fh, RED);
    } else lab(name, lx, ly + fh * 0.36, 'c', fh, RED);
  }
  function dashed(at, vec, name, fh, k) {
    const x2 = at[0] + vec[0] * S, y2 = at[1] - vec[1] * S, L = Math.hypot(x2 - at[0], y2 - at[1]);
    if (L < 6) return;
    const a = Math.atan2(y2 - at[1], x2 - at[0]);
    p.stroke(...RED, 200); p.strokeWeight(2); p.drawingContext.setLineDash([6, 5]); p.line(at[0], at[1], x2, y2); p.drawingContext.setLineDash([]);
    p.noFill(); p.line(x2, y2, x2 - 10 * Math.cos(a - 0.5), y2 - 10 * Math.sin(a - 0.5)); p.line(x2, y2, x2 - 10 * Math.cos(a + 0.5), y2 - 10 * Math.sin(a + 0.5));
    const off = vec[0] !== 0 ? [0, 16] : [-18, 0];   // F_y labelled on its left, away from the label of F
    lab(name, x2 + off[0] + 10 * Math.cos(a), y2 + off[1] + 10 * Math.sin(a) + fh * 0.36, 'c', fh, RED);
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
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
