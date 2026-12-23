// fy8-1 Valosähköinen ilmiö ja fotoni: a lamp shines light of wavelength λ and relative intensity Iv (%) on a metal
// plate in a vacuum tube. The light arrives as photons of energy E = hf = hc/λ; the photon rate in the picture is
// 0,4 · Iv per second. One photon gives its whole energy to one electron: when E ≥ W (work function of the chosen
// metal) the electron leaves the plate with kinetic energy at most E_k,max = E − W (each electron in the picture
// gets a random share 0–1 of it), otherwise nothing leaves, however bright the light. The panel on the
// right (below on a phone) draws the energies to scale: the photon's hf beside the electron's W + E_k,max.
// A retarding voltage U (0–4 V) between the plate (+) and the collector (−) slows the electrons. The electrons'
// kinetic energies are spread evenly from 0 to E_k,max, so only those with E_k > eU reach the collector:
// I = I_sat (1 − eU/E_k,max), I_sat = 20 nA at 100 % intensity (as in FY14), and I = 0 at U_s = E_k,max/e.
// The speed select scales only the pace of the animation; every reading is a model value that does not depend on it.
// Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const h = 6.626e-34, c = 2.998e8, e = 1.602e-19;
  const WORK = { Na: 2.36, Mg: 3.66, Zn: 4.34 };                        // work functions, eV
  const METAL = { Na: [196, 204, 212], Mg: [170, 180, 190], Zn: [138, 150, 163] };
  const INKC = [31, 41, 51], MUTEDC = [107, 116, 128], GRID = [227, 220, 203], GLASSC = [238, 245, 249],
        BLUE = [25, 113, 194], COPPERC = [184, 98, 45], EDGE = [138, 150, 163], UVC = [112, 72, 232];
  // picture: a 400 × 330 box drawn at (PX, PY) with scale S; panel: the energy bars
  const WIDE = { H: 400, PX: 0, PY: 35, S: 1, ax: 432, base: 360, per: 40, A: 448, B: 498, bw: 30, lx: 534, axLab: 52, step: 1 };
  const NARROW = { H: 850, PX: 0, PY: 0, S: 1.5, ax: 170, base: 820, per: 40, A: 200, B: 300, bw: 60, lx: 372, axLab: 520, step: 2 };
  let G = WIDE, sk = 1, fh = 13, labels = [];
  let slL, slI, slU, lU, selM, selSpeed, lL, lI, readout, acc = 0;
  let photons = [], electrons = [];

  const params = () => ({ lam: Number(slL.value()), Iv: Number(slI.value()), m: selM.value(), U: Number(slU.value()) });
  const physics = (S) => {
    const EJ = h * c / (S.lam * 1e-9), E = EJ / e, W = WORK[S.m], emits = E >= W;
    const Ek = emits ? E - W : 0, I = Ek > 0 ? 20 * S.Iv / 100 * Math.max(0, 1 - S.U / Ek) : 0;   // nA
    return { EJ, E, W, emits, Ek, f: c / (S.lam * 1e-9), n: emits ? 0.4 * S.Iv : 0, I, Us: Ek };
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l1 = p.createElement('label').parent(controls); lL = p.createSpan('').parent(l1); slL = p.createSlider(200, 700, 405, 5).parent(l1);
    const l2 = p.createElement('label').parent(controls); lI = p.createSpan('').parent(l2); slI = p.createSlider(0, 100, 50, 10).parent(l2);
    const lu = p.createElement('label').parent(controls); lU = p.createSpan('').parent(lu); slU = p.createSlider(0, 4, 0, 0.05).parent(lu);
    const l3 = p.createElement('label').parent(controls); p.createSpan(__('metalli')).parent(l3); selM = p.createSelect().parent(l3);
    for (const k of ['Na', 'Mg', 'Zn']) selM.option(__('m' + k), k);
    selM.selected('Na');
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.5'); selSpeed.option(__('normaali'), '1'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('1');
    p.textFont('Arial');
    const clear = () => { photons = []; electrons = []; acc = 0; };
    for (const el of [slL, slI, selM]) el.elt.addEventListener('input', clear);
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { lambda: { input: slL.elt, unit: 'nm' }, I: { input: slI.elt, unit: '%' }, U: { input: slU.elt, unit: 'V' }, metal: { input: selM.elt, unit: '' } },
      reset: () => { slL.value(405); slI.value(50); slU.value(0); selM.selected('Na'); clear(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const S = params(), F = physics(S);
    const dt = Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value());
    lL.html(__('aallonpituus', { l: String(S.lam) }));
    lI.html(__('intensiteetti', { I: String(S.Iv) }));
    const ek = F.emits ? __('ek', { Ek: tx(F.Ek, 2) }) : __('eiirtoa');
    lU.html(__('jannite', { u: tx(S.U, 2) }));
    readout.html(__('lukemat', { f: sci(F.f), E: tx(F.E, 2), EJ: sci(F.EJ), W: tx(F.W, 2), ek: ek, n: String(Math.round(F.n)) })
      + '<br>' + __('virta', { I: tx(F.I, 1) }) + (F.emits ? '<br>' + __('pysaytys', { us: tx(F.Us, 2) }) : ''));
    window.simState = { lambda: S.lam, I: S.Iv, metal: S.m, W: F.W, f: F.f, E: F.E, EJ: F.EJ, Ek: F.Ek, n: F.n,
                        emits: F.emits ? 1 : 0, U: S.U, current: F.I, Us: F.Us, photons: photons.length, electrons: electrons.length, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600;
    const narrow = cw < 500, k = Math.max(1, 600 / cw);
    sk = narrow ? k : 1;
    fh = narrow ? Math.round(14 * k) : 13;
    G = narrow ? NARROW : WIDE;
    if (p.__H !== G.H) { p.__H = G.H; p.resizeCanvas(600, G.H); setTimeout(() => p.redraw(), 0); return; }
    labels = [];
    step(S, F, dt);
    p.background(255);
    picture(S, F);
    p.stroke(220); p.strokeWeight(1);
    if (narrow) p.line(0, 330 * G.S + 4, 600, 330 * G.S + 4); else p.line(404, 20, 404, 380);
    panel(F, S);
    window.simState.labels = labels;
    window.simState.photons = photons.length; window.simState.electrons = electrons.length;
  };

  // picture coordinates (400 × 330 box) to canvas
  const X = (x) => G.PX + x * G.S, Y = (y) => G.PY + y * G.S;
  const FACE = 78;                                        // the plate's lit face, x in the box

  function step(S, F, dt) {
    acc += 0.4 * S.Iv * dt;
    while (acc >= 1) {
      acc -= 1;
      photons.push({ x0: 160 + 50 * Math.random(), y0: 52, ty: 120 + 150 * Math.random(), s: 0 });
    }
    for (const ph of photons) {
      const L = Math.hypot(FACE - ph.x0, ph.ty - ph.y0);
      ph.s += 230 * dt / L;
      if (ph.s >= 1 && F.emits) {
        const ek = F.Ek * Math.random(), a = (Math.random() - 0.5) * 0.7, v = 40 + 150 * Math.sqrt(ek);
        electrons.push({ x: FACE + 4, y: ph.ty, vx: v * Math.cos(a), vy: v * Math.sin(a), ek, back: false });
      }
    }
    photons = photons.filter((ph) => ph.s < 1);
    for (const el of electrons) {
      if (S.U > 0) {   // the retarding field takes eU evenly over the gap; an electron out of energy turns back
        const left = el.ek - S.U * (el.x - FACE) / (356 - FACE), v = 40 + 150 * Math.sqrt(Math.max(0, left));
        if (left <= 0) el.back = true;
        el.vx = el.back ? -v : v * Math.cos(Math.atan2(el.vy, Math.abs(el.vx)));
      }
      el.x += el.vx * dt; el.y += el.vy * dt;
    }
    electrons = electrons.filter((el) => el.x < 356 && el.x > FACE && el.y > 76 && el.y < 296);
  }

  function lightColour(lam) {   // the colour of the light (approximate); ultraviolet as violet
    if (lam < 380) return UVC;
    let r, g, b;
    if (lam < 440) { r = (440 - lam) / 60; g = 0; b = 1; } else if (lam < 490) { r = 0; g = (lam - 440) / 50; b = 1; }
    else if (lam < 510) { r = 0; g = 1; b = (510 - lam) / 20; } else if (lam < 580) { r = (lam - 510) / 70; g = 1; b = 0; }
    else if (lam < 645) { r = 1; g = (645 - lam) / 65; b = 0; } else { r = 1; g = 0; b = 0; }
    const k = lam < 420 ? 0.3 + 0.7 * (lam - 380) / 40 : 1, to = (v) => (v > 0 ? 255 * Math.pow(v * k, 0.8) : 0);
    return [to(r) * 0.86, to(g) * 0.78, to(b) * 0.86];
  }

  function picture(S, F) {
    const col = lightColour(S.lam), s = G.S, cv = p.drawingContext, rgb = (c, a) => `rgba(${c.map(Math.round).join(',')},${a === undefined ? 1 : a})`;
    const lite = (c, k) => c.map((v) => v + (255 - v) * k), dark = (c, k) => c.map((v) => v * (1 - k));
    // the tube's soft shadow on the table under it
    cv.save(); cv.translate(X(215), Y(310)); cv.scale(1, 0.09);
    const sh = cv.createRadialGradient(0, 0, 10 * s, 0, 0, 190 * s); sh.addColorStop(0, 'rgba(31,41,51,0.20)'); sh.addColorStop(1, 'rgba(31,41,51,0)');
    cv.fillStyle = sh; cv.beginPath(); cv.arc(0, 0, 190 * s, 0, 2 * Math.PI); cv.fill(); cv.restore();
    // vacuum tube: glass lit from above
    const gl = cv.createLinearGradient(0, Y(70), 0, Y(300));
    gl.addColorStop(0, 'rgb(248,252,254)'); gl.addColorStop(0.35, rgb(GLASSC)); gl.addColorStop(1, 'rgb(220,232,240)');
    cv.save(); cv.fillStyle = gl; cv.beginPath(); cv.roundRect(X(40), Y(70), 350 * s, 230 * s, 30 * s); cv.fill(); cv.restore();
    // the light beam from the lamp's lens to the plate's lit face, faint, so the light visibly ends at the plate
    if (S.Iv > 0) {
      const a0 = (28 + 0.5 * S.Iv) / 255, bg = cv.createLinearGradient(X(190), Y(51), X(FACE), Y(180));
      bg.addColorStop(0, rgb(col, a0 * 1.25)); bg.addColorStop(1, rgb(col, a0 * 0.8));
      cv.save(); cv.fillStyle = bg; cv.beginPath(); cv.moveTo(X(158), Y(51)); cv.lineTo(X(222), Y(51)); cv.lineTo(X(FACE), Y(250)); cv.lineTo(X(FACE), Y(110)); cv.closePath(); cv.fill(); cv.restore();
    }
    // the glass: a highlight along the top, a faint reflection along the bottom, the outline
    cv.save(); cv.lineCap = 'round';
    cv.strokeStyle = 'rgba(255,255,255,0.85)'; cv.lineWidth = 5 * s; cv.beginPath(); cv.moveTo(X(66), Y(79)); cv.lineTo(X(92), Y(79)); cv.stroke();
    cv.lineWidth = 3 * s; cv.beginPath(); cv.moveTo(X(240), Y(80)); cv.lineTo(X(350), Y(80)); cv.stroke();
    cv.strokeStyle = 'rgba(255,255,255,0.5)'; cv.lineWidth = 2.5 * s; cv.beginPath(); cv.moveTo(X(130), Y(292)); cv.lineTo(X(330), Y(292)); cv.stroke(); cv.restore();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2 * sk); p.rect(X(40), Y(70), 350 * s, 230 * s, 30 * s);
    // emitter plate and collector: metal lit from the lamp's side
    const plate = (x, w, c0) => {
      const g = cv.createLinearGradient(X(x), 0, X(x + w), 0);
      g.addColorStop(0, rgb(dark(c0, 0.18))); g.addColorStop(0.45, rgb(lite(c0, 0.35))); g.addColorStop(1, rgb(c0));
      cv.save(); cv.fillStyle = g; cv.beginPath(); cv.roundRect(X(x), Y(110), w * s, 170 * s, 3 * s); cv.fill(); cv.restore();
      p.noFill(); p.stroke(...INKC); p.strokeWeight(2 * sk); p.rect(X(x), Y(110), w * s, 170 * s, 3 * s);
    };
    plate(60, 18, METAL[S.m]); plate(356, 14, COPPERC);
    // lamp: a glow in the light's colour under the lens, a dark housing with a highlight, the lens
    cv.save(); cv.translate(X(190), Y(46)); cv.scale(1, 1 / 3);
    const lg = cv.createRadialGradient(0, 0, 4 * s, 0, 0, 62 * s); lg.addColorStop(0, rgb(col, 0.42)); lg.addColorStop(1, rgb(col, 0));
    cv.fillStyle = lg; cv.beginPath(); cv.arc(0, 0, 62 * s, 0, 2 * Math.PI); cv.fill(); cv.restore();
    const hg = cv.createLinearGradient(0, Y(12), 0, Y(44)); hg.addColorStop(0, 'rgb(74,86,99)'); hg.addColorStop(0.3, rgb(INKC)); hg.addColorStop(1, 'rgb(20,27,34)');
    cv.save(); cv.fillStyle = hg; cv.beginPath(); cv.roundRect(X(150), Y(12), 80 * s, 32 * s, 6 * s); cv.fill();
    cv.strokeStyle = 'rgba(255,255,255,0.28)'; cv.lineWidth = 1.5 * s; cv.lineCap = 'round'; cv.beginPath(); cv.moveTo(X(158), Y(16)); cv.lineTo(X(222), Y(16)); cv.stroke(); cv.restore();
    const ln = cv.createLinearGradient(0, Y(42), 0, Y(51)); ln.addColorStop(0, rgb(lite(col, 0.45))); ln.addColorStop(1, rgb(col));
    cv.save(); cv.fillStyle = ln; cv.beginPath(); cv.roundRect(X(158), Y(42), 64 * s, 9 * s, 3 * s); cv.fill(); cv.restore();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(1.5 * sk); p.rect(X(158), Y(42), 64 * s, 9 * s, 3 * s);
    // photons: short wavy arrows travelling to the plate, wiggle period proportional to λ; on a white edge
    for (const ph of photons) {
      const x1 = ph.x0, y1 = ph.y0, L = Math.hypot(FACE - x1, ph.ty - y1), ux = (FACE - x1) / L, uy = (ph.ty - y1) / L;
      const tip = Math.min(1, ph.s) * L, len = Math.min(34, tip), per = S.lam / 40, amp = 4;
      const wave = () => {
        p.beginShape();
        for (let q = tip - len; q <= tip - 7; q += 1) {
          const a = amp * Math.sin(2 * Math.PI * q / per);
          p.vertex(X(x1 + ux * q - uy * a), Y(y1 + uy * q + ux * a));
        }
        p.endShape();
      };
      p.noFill(); p.stroke(255, 255, 255, 190); p.strokeWeight(4.6 * sk); wave();
      p.stroke(...col); p.strokeWeight(2.2 * sk); wave();
      const tx0 = x1 + ux * tip, ty0 = y1 + uy * tip;
      p.stroke(255, 255, 255, 190); p.strokeWeight(1.2 * sk); p.fill(...col);
      p.triangle(X(tx0), Y(ty0), X(tx0 - ux * 9 - uy * 5), Y(ty0 - uy * 9 + ux * 5), X(tx0 - ux * 9 + uy * 5), Y(ty0 - uy * 9 - ux * 5));
    }
    // electrons: blue spheres with a short fading trail
    for (const el of electrons) {
      const v = Math.hypot(el.vx, el.vy), ex = X(el.x), ey = Y(el.y), bx = X(el.x - el.vx / v * 14), by = Y(el.y - el.vy / v * 14);
      const tg = cv.createLinearGradient(ex, ey, bx, by); tg.addColorStop(0, rgb(BLUE, 0.7)); tg.addColorStop(1, rgb(BLUE, 0));
      cv.save(); cv.strokeStyle = tg; cv.lineWidth = 2.4 * sk; cv.lineCap = 'round'; cv.beginPath(); cv.moveTo(ex, ey); cv.lineTo(bx, by); cv.stroke();
      const r = 4.5 * s, eg = cv.createRadialGradient(ex - 0.35 * r, ey - 0.35 * r, 0.1 * r, ex, ey, r);
      eg.addColorStop(0, rgb(lite(BLUE, 0.6))); eg.addColorStop(0.55, rgb(BLUE)); eg.addColorStop(1, rgb(dark(BLUE, 0.25)));
      cv.fillStyle = eg; cv.strokeStyle = 'rgb(255,255,255)'; cv.lineWidth = 1.2 * sk; cv.beginPath(); cv.arc(ex, ey, r, 0, 2 * Math.PI); cv.fill(); cv.stroke(); cv.restore();
    }
    if (S.U > 0) { lab('$+$', X(69), Y(104), 'c', INKC); lab('$-$', X(363), Y(104), 'c', INKC); }   // retarding: plate +, collector −
    lab('$\\lambda = ' + S.lam + '\\,\\text{nm}$', X(240), Y(28) + 0.36 * fh, 'l', INKC);
    lab('$hf$', X(118), Y(84) + 0.36 * fh, 'r', col);
    if (F.emits && S.Iv > 0) lab('$e^-$', X(88), Y(288) + 0.36 * fh, 'l', BLUE);
    lab('$\\text{' + __('m' + S.m) + '}$', X(69), Y(318) + 0.36 * fh, 'c', INKC);
  }

  // the energies to scale: photon hf beside the electron's W + E_k,max
  function panel(F, S) {
    const { ax, base, per, A, B, bw, lx } = G, top = base - 7 * per, Ycol = (E) => base - E * per;
    p.stroke(...GRID); p.strokeWeight(1.5);
    for (let E = 1; E <= 7; E++) p.line(ax, Ycol(E), B + bw + 4, Ycol(E));
    p.stroke(...INKC); p.strokeWeight(2.5 * sk); p.line(ax, base, ax, top - 12 * sk); p.line(ax, base, B + bw + 8, base);
    p.noStroke(); p.fill(...INKC); p.triangle(ax, top - 24 * sk, ax - 6 * sk, top - 10 * sk, ax + 6 * sk, top - 10 * sk);
    for (let E = 0; E <= 7; E++) {
      p.stroke(...INKC); p.strokeWeight(2 * sk); p.line(ax - 6 * sk, Ycol(E), ax, Ycol(E));
      if (E % G.step === 0) lab('$' + E + '$', ax - 9 * sk, Ycol(E) + 0.36 * fh, 'r', INKC);
    }
    lab('$E\\ (\\text{eV})$', ax + 10 * sk, G.axLab, 'l', INKC);
    // photon bar
    const col = lightColour(S.lam);
    bar(A, Ycol(F.E), bw, F.E * per, col);
    lab('$hf$', A + bw / 2, Ycol(F.E) - 8 * sk, 'c', INKC);
    // electron column: W (metal), E_k,max (blue) on top when the photon frees an electron
    bar(B, Ycol(F.W), bw, F.W * per, METAL[S.m]);
    lab('$W$', lx, Ycol(F.W / 2) + 0.36 * fh, 'l', INKC);
    if (F.emits) {
      bar(B, Ycol(F.E), bw, F.Ek * per, BLUE);
      lab('$E_\\text{k,max}$', lx, Math.min(Ycol(F.W + F.Ek / 2), Ycol(F.W) - 0.2 * fh) + 0.36 * fh, 'l', BLUE);
    } else {
      lab('$hf < W$', B + bw / 2, Ycol(F.W) - 8 * sk, 'c', INKC);
    }
    p.stroke(...MUTEDC); p.strokeWeight(1.5 * sk); p.drawingContext.setLineDash([5 * sk, 4 * sk]);
    p.line(A + bw, Ycol(F.E), B, Ycol(F.E)); p.drawingContext.setLineDash([]);
  }

  // a bar of the energy panel: a soft shadow beside it, a sheen across it, the same outline as before
  function bar(x, y, w, hgt, c0) {
    const cv = p.drawingContext, to = (c, a) => `rgba(${c.map(Math.round).join(',')},${a})`;
    cv.save();
    if (hgt > 1) { cv.fillStyle = 'rgba(31,41,51,0.10)'; cv.fillRect(x + 3 * sk, y + 3 * sk, w, Math.max(0, hgt - 3 * sk)); }
    const g = cv.createLinearGradient(x, 0, x + w, 0);
    g.addColorStop(0, to(c0.map((v) => v + (255 - v) * 0.22), 1)); g.addColorStop(0.3, to(c0.map((v) => v + (255 - v) * 0.38), 1)); g.addColorStop(0.62, to(c0, 1)); g.addColorStop(1, to(c0.map((v) => v * 0.86), 1));
    cv.fillStyle = g; cv.fillRect(x, y, w, hgt); cv.restore();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(1.5 * sk); p.rect(x, y, w, hgt);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), xa = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    const x0 = Math.min(Math.max(xa, 2), 600 - w - 2);
    y = Math.min(Math.max(y, 0.8 * fh), G.H - 0.3 * fh);
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal")
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  function sci(x) {   // 4{,}91 \cdot 10^{-19}
    let ex = Math.floor(Math.log10(x)), m = x / 10 ** ex;
    if (Number(m.toFixed(2)) >= 10) { m /= 10; ex += 1; }
    return tx(m, 2) + ' \\cdot 10^{' + ex + '}';
  }
});
