// fy4-5 Voimakuvio ja voimien yhteisvaikutus: a sled on ice pulled by a rope or pushed by a handle at an angle α, beside
// its force diagram. Model: friction on the ice is neglected; the force F of the rope (pull, up from the horizontal) or of
// the handle (push, down from the horizontal) acts at the angle α; weight G = mg is vertical; the ice's normal force N is
// perpendicular to the ice. Vertically the sled does not accelerate: N = G − F sin α (pull) or N = G + F sin α (push).
// Horizontally ΣF_x = F cos α = m a. F ≤ 150 N and m ≥ 20 kg keep F sin α below G, so the sled never leaves the ice.
// Left: the situation picture (tilannekuva) with the velocity v as a thin blue arrow beside the sled, never a force.
// Right: the force diagram (voimakuvio) drawn to one fixed scale for every setting, so lengths can be compared: solid red
// arrows are forces, dashed ones the components of F (checkbox). The sled is a plain rectangle and every force starts at
// its point of application on it (a push ends there, at the handle); no point-particle diagram (Finnish upper secondary).
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, S = 0.34;                                              // m/s², px per newton in the force diagram
  const GROUND = 262, SLED = { x: 150, w: 92, h: 30 };                   // situation: ice level, sled position and size
  const D = { x: 468, y: 228, w: 90, h: 34 };                            // force diagram: the sled's rectangle (centre, size)
  const RED = [201, 42, 42], BLUE = [25, 113, 194], INKC = [31, 41, 51];
  let btn, slF, slA, lF, lA, selTapa, selM, cbKomp, selSpeed, readout;
  let v = 0, scroll = 0, running = false, labels = [];

  const forces = () => {
    const F = Number(slF.value()), al = Number(slA.value()) * Math.PI / 180, m = Number(selM.value());
    const push = selTapa.value() === 'tyonto';
    const G = m * g, Fx = F * Math.cos(al), Fy = (push ? -1 : 1) * F * Math.sin(al);
    const N = G - Fy;                                                    // vertical: N + F_y − G = 0
    return { F, al, m, push, G, Fx, Fy, N, sumFx: Fx, a: Fx / m };
  };
  const restart = () => { v = 0; scroll = 0; running = false; };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (!running && v >= 12) v = 0; running = !running; });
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
    for (const e of [selTapa.elt, selM.elt, slF.elt, slA.elt]) { e.addEventListener('input', () => { v = 0; }); e.addEventListener('change', () => { v = 0; }); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { F: { input: slF.elt, unit: 'N' }, alpha: { input: slA.elt, unit: '°' }, m: { input: selM.elt, unit: 'kg' }, tapa: { input: selTapa.elt, unit: '' } },
      reset: () => { slF.value(100); slA.value(30); selM.selected('20'); selTapa.selected('veto'); cbKomp.checked(false); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const f = forces();
    if (running) { const dt = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value()); v += f.a * dt; if (v >= 12) { v = 12; running = false; } scroll = (scroll + v * dt * 40) % 60; }
    lF.html(__('voima', { F: tx(f.F, 0) })); lA.html(__('kulma', { a: tx(f.al * 180 / Math.PI, 0) }));
    const bt = running ? __('tauko') : __('kaynnista'); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    readout.html(__('lukemat', { G: tx(f.G, 0), N: tx(f.N, 0), Fx: tx(f.Fx, 0), Fy: tx(Math.abs(f.Fy), 0), sx: tx(f.sumFx, 0), a: tx(f.a, 2), v: tx(v, 1) }));
    window.simState = { F: f.F, alpha: f.al * 180 / Math.PI, m: f.m, tapa: selTapa.value(), komponentit: cbKomp.checked(),
                        G: f.G, N: f.N, Fx: f.Fx, Fy: f.Fy, sumFx: f.sumFx, sumFy: f.N + f.Fy - f.G, a: f.a, v, running, labels: null };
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
    grect(0, 0, 330, GROUND, [[168, 206, 242], [212, 232, 250], [242, 248, 255]], false, 0);
    p.noStroke();
    for (const [x, y, u] of [[226, 60, 0.8], [96, 92, 0.6]]) {              // clouds: a flat base and three lobes each
      p.fill(255, 255, 255, 210); p.ellipse(x, y, 54 * u, 13 * u); p.ellipse(x - 12 * u, y - 5 * u, 24 * u, 15 * u); p.ellipse(x + 5 * u, y - 8 * u, 30 * u, 19 * u); p.ellipse(x + 20 * u, y - 3 * u, 22 * u, 12 * u);
    }
    // the far shore: two ranges of snowy hills, paler far away, and a row of spruces
    const hills = (col, base, a1, f1, a2, f2, ph) => { p.fill(...col); p.beginShape(); p.vertex(0, GROUND);
      for (let x = 0; x <= 330; x += 10) p.vertex(x, GROUND - base - a1 * Math.sin(x * f1 + ph) - a2 * Math.sin(x * f2 + 2 * ph)); p.vertex(330, GROUND); p.endShape(p.CLOSE); };
    hills([196, 214, 236], 30, 9, 0.014, 4, 0.037, 0.5); hills([226, 236, 247], 15, 6, 0.019, 3, 0.047, 2.1);
    for (const [x, hh] of [[18, 20], [34, 15], [262, 22], [280, 16], [300, 19], [318, 13]]) {
      p.fill(92, 78, 62); p.rect(x - 1, GROUND - 14, 2, 6);
      for (const [q, col] of [[0, [58, 110, 92]], [1, [72, 128, 106]]]) { p.fill(...col); p.triangle(x, GROUND - 12 - hh + q * hh * 0.34, x - hh * (0.22 + q * 0.12), GROUND - 12 - (1 - q) * hh * 0.42, x + hh * (0.22 + q * 0.12), GROUND - 12 - (1 - q) * hh * 0.42); }
      p.fill(255, 255, 255, 200); p.triangle(x, GROUND - 12 - hh, x - hh * 0.09, GROUND - 12 - hh * 0.72, x + hh * 0.09, GROUND - 12 - hh * 0.72);
    }
    p.fill(236, 243, 250); p.rect(0, GROUND - 9, 330, 9);                   // the snowy shore line
    grect(0, GROUND, 330, 400 - GROUND, [[238, 246, 252], [214, 231, 246], [186, 212, 236]], false, 0);   // the ice
    c.save(); c.beginPath(); c.rect(0, GROUND, 330, 400 - GROUND); c.clip();                                // pale reflections of the sky on the ice
    p.fill(255, 255, 255, 70); p.quad(40, GROUND, 86, GROUND, 26, 400, -40, 400); p.quad(210, GROUND, 236, GROUND, 196, 400, 150, 400); c.restore();
    p.stroke(120, 150, 180); p.strokeWeight(2); p.line(0, GROUND, 330, GROUND);
    p.stroke(160, 185, 210); p.strokeWeight(1.5);
    for (let x = -scroll; x < 330; x += 60) p.line(x, GROUND + 14, x + 26, GROUND + 14);
    p.stroke(255, 255, 255, 170); p.strokeWeight(1);
    for (let x = -scroll; x < 330; x += 60) p.line(x + 34, GROUND + 30, x + 50, GROUND + 30);              // finer marks nearer the viewer, moving with the others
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
    p.noStroke(); p.fill(255); p.rect(338, 0, 262, 400);
    { const c = p.drawingContext; c.save(); const sg = c.createLinearGradient(338, 0, 346, 0); sg.addColorStop(0, 'rgba(31,41,51,0.12)'); sg.addColorStop(1, 'rgba(31,41,51,0)'); c.fillStyle = sg; c.fillRect(338, 0, 8, 400); c.restore(); }   // the panel's edge
    p.stroke(220); p.strokeWeight(1); p.line(338, 0, 338, 400);
    lab(__('voimakuvio'), 350, 22, 'l', fh, INKC);
    const w = D.w, h = D.h;
    grect(D.x - w / 2, D.y - h / 2, w, h, [[251, 248, 240], [240, 234, 220]], false, 0);
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2); p.rect(D.x - w / 2, D.y - h / 2, w, h);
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
  function arrow(at, vec, name, fh, k, atTail) {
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
    if (atTail) lab(name, at[0] - 16 * Math.cos(a), at[1] - 16 * Math.sin(a) + fh * 0.36, 'c', fh, RED);
    else lab(name, x2 + 16 * Math.cos(a), y2 + 16 * Math.sin(a) + fh * 0.36, 'c', fh, RED);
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
