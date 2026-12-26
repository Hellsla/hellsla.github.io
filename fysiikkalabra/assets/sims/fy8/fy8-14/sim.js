// fy8-14 Säteily lääketieteessä ja teknologiassa: how a PET scanner locates a tracer. A cross-section of a patient
// lies inside a ring of 48 detectors (ring radius 34 cm). The tracer (fluorine-18) is spread evenly in the body, and in
// the cases with a tumour a share of the annihilations comes from a small region (Gaussian, sigma 0,8 cm): 25 % from
// one tumour, or 20 % from each of two. Every annihilation sends two 511 keV photons in opposite directions along a
// random direction; in the coincidence mode the two detectors they hit define a line of response (LOR), and the image
// is built by back-projection: every pixel (41 x 41, 1 cm) whose centre lies within 0,6 cm of a line gets one count.
// The brightest pixel, its distance from the tumour and the share of lines passing within 1,0 cm of the tumour are
// read out. In the singles mode only one detector of each pair is recorded, so no line and no image arise.
// Model: no attenuation or scatter in the body, no random coincidences, no positron range, photons exactly opposite,
// a flat 2D ring that detects every pair. The events come from a seeded generator (seed 13 + 1000 case), so N events
// are always the same N; the slider N chooses how many have been collected, Käynnistä collects more.
// lessons/FY8/fy8-14/lesson-answers.py repeats the same model. Every canvas text goes through lab(). p5.js 1.9 instance mode.
new p5((p) => {
  const RR = 34, AB = 16, BB = 10.5, G = 41, HALF = 0.6, SIG = 0.8, ND = 48, NMAX = 2000;
  const TUM = { '1': [[5, -3]], '2': [[5, -3], [-7, 2]], '0': [] }, PT = { '1': 0.25, '2': 0.4, '0': 0 };
  const INKC = [31, 41, 51], MUTEDC = [107, 116, 128], RULEC = [201, 194, 178], GRID = [227, 220, 203], HEATC = [232, 89, 12],
        HEATL = [255, 192, 120], PAPER = [246, 241, 230], SKIN = [242, 166, 156], LUNG = [253, 226, 222], BONE = [241, 223, 181],
        ALU = [196, 204, 212], IRONC = [108, 117, 125], GLASSC = [238, 245, 249];
  const CX = 190, CY = 192, K = 4.8;                    // ring centre (px), px per cm
  let IX = 406, IY = 44, IC = 4.4;                      // image panel: left, top, px per pixel (narrow screen: further right, smaller)
  let sk = 1, fh = 13, labels = [];
  let btnRun, slN, selCase, selMode, selSpeed, lN, readout;
  let N = 0, running = false, acc = 0, ev = [], evCase = null, img = new Array(G * G).fill(0), imgN = 0, hits = new Array(ND).fill(0);
  let flights = [], pg = null, pgDirty = true;

  // the seeded generator (the same as lesson-answers.py): events of one case are always the same sequence
  function makeEvents(c) {
    let seed = 13 + 1000 * Number(c);
    const rand = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const T = TUM[c], out = [];
    for (let k = 0; k < NMAX; k++) {
      let x, y;
      if (T.length && rand() < PT[c]) {
        const t = T[Math.floor(rand() * T.length) % T.length];
        const u1 = Math.max(rand(), 1e-12), u2 = rand(), r = SIG * Math.sqrt(-2 * Math.log(u1));
        x = t[0] + r * Math.cos(2 * Math.PI * u2); y = t[1] + r * Math.sin(2 * Math.PI * u2);
      } else {
        do { x = (2 * rand() - 1) * AB; y = (2 * rand() - 1) * BB; } while ((x / AB) ** 2 + (y / BB) ** 2 > 1);
      }
      const th = rand() * Math.PI, ux = Math.cos(th), uy = Math.sin(th);
      const b = x * ux + y * uy, s = Math.sqrt(b * b - (x * x + y * y - RR * RR));
      const d1 = det(x + (-b + s) * ux, y + (-b + s) * uy), d2 = det(x + (-b - s) * ux, y + (-b - s) * uy);
      out.push({ x, y, ux, uy, s1: -b + s, s2: -b - s, d1, d2, one: rand() < 0.5 ? d1 : d2 });
    }
    return out;
  }
  function det(x, y) { return Math.floor((((Math.atan2(y, x) + 2 * Math.PI) % (2 * Math.PI)) / (2 * Math.PI)) * ND) % ND; }
  function addLine(e, sgn) {
    for (let j = 0; j < G; j++) { const cy = -20 + j;
      for (let i = 0; i < G; i++) { const cx = -20 + i;
        if (Math.abs((cx - e.x) * e.uy - (cy - e.y) * e.ux) < HALF) img[j * G + i] += sgn; } }
  }
  // bring the image and the detector counts to the first n events of the current case
  function sync(n) {
    const c = selCase.value();
    if (evCase !== c) { ev = makeEvents(c); evCase = c; img.fill(0); hits.fill(0); imgN = 0; flights = []; }
    if (n < imgN) { img.fill(0); hits.fill(0); imgN = 0; }
    for (let k = imgN; k < n; k++) { addLine(ev[k], 1); hits[ev[k].one]++; }
    if (n !== imgN) pgDirty = true;
    imgN = n;
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btnRun = p.createButton(__('kaynnista')).parent(controls);
    btnRun.elt.addEventListener('click', () => { if (running) running = false; else { if (N >= NMAX) { N = 0; slN.value(0); } running = true; } });
    const l1 = p.createElement('label').parent(controls); lN = p.createSpan('').parent(l1); slN = p.createSlider(0, NMAX, 0, 10).parent(l1);
    const l2 = p.createElement('label').parent(controls); p.createSpan(__('kohde')).parent(l2); selCase = p.createSelect().parent(l2);
    selCase.option(__('kohde_1'), '1'); selCase.option(__('kohde_2'), '2'); selCase.option(__('kohde_0'), '0'); selCase.selected('1');
    const l3 = p.createElement('label').parent(controls); p.createSpan(__('ilmaisu')).parent(l3); selMode = p.createSelect().parent(l3);
    selMode.option(__('ilmaisu_1'), '1'); selMode.option(__('ilmaisu_0'), '0'); selMode.selected('1');
    const l4 = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(l4); selSpeed = p.createSelect().parent(l4);
    selSpeed.option(__('hidas'), '2'); selSpeed.option(__('normaali'), '10'); selSpeed.option(__('nopea'), '50'); selSpeed.selected('10');
    for (const evn of ['input', 'change']) slN.elt.addEventListener(evn, () => { N = Number(slN.value()); running = false; flights = []; });
    for (const s of [selCase, selMode]) s.elt.addEventListener('change', () => { flights = []; pgDirty = true; });
    p.textFont('Arial');
    pg = p.createGraphics(G, G); pg.pixelDensity(1);
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { N: { input: slN.elt, unit: '' }, kohde: { input: selCase.elt, unit: '' }, ilmaisu: { input: selMode.elt, unit: '' } },
      reset: () => { N = 0; slN.value(0); selCase.selected('1'); selMode.selected('1'); running = false; flights = []; },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const dt = Math.min(p.deltaTime, 100) / 1000, rate = Number(selSpeed.value()), coin = selMode.value() === '1';
    if (running) {
      acc += dt * rate;
      while (acc >= 1 && N < NMAX) { acc -= 1; flights.push({ k: N, age: 0 }); N++; }
      if (N >= NMAX) running = false;
      slN.value(N);
    } else acc = 0;
    sync(N);
    const c = selCase.value(), T = TUM[c];
    // the brightest pixel, its distance from the nearest tumour, the share of lines within 1 cm of a tumour
    // pixels equally bright share the maximum: the reading is the one nearest to their centre of gravity (a real pixel
    // with the most hits), not the first in scan order
    let m = 0, ks = [];
    for (let k = 0; k < G * G; k++) {
      if (img[k] > m) { m = img[k]; ks = []; }
      if (img[k] === m) ks.push(k);
    }
    let cgx = 0, cgy = 0;
    for (const k of ks) { cgx += k % G; cgy += Math.floor(k / G); }
    cgx /= ks.length; cgy /= ks.length;
    let km = ks[0], kd = Infinity;
    for (const k of ks) { const d = (k % G - cgx) ** 2 + (Math.floor(k / G) - cgy) ** 2; if (d < kd) { kd = d; km = k; } }
    const xs = -20 + (km % G), ys = -20 + Math.floor(km / G);
    const ok = coin && N > 0;
    let err = -1, share = 0;
    if (ok && T.length) {
      err = Math.min(...T.map((t) => Math.hypot(xs - t[0], ys - t[1])));
      let nk = 0; for (let k = 0; k < N; k++) { const e = ev[k]; if (T.some((t) => Math.abs((t[0] - e.x) * e.uy - (t[1] - e.y) * e.ux) < 1.0)) nk++; }
      share = 100 * nk / N;
    }
    btnRun.html(running ? __('pysayta') : __('kaynnista'));
    lN.html(__('lkm', { n: String(N) }));
    if (!coin) readout.html(__('lukemat_yks', { n: String(N) }));
    else if (N === 0) readout.html(__('lukemat_0'));
    else if (!T.length) readout.html(__('lukemat_ei', { n: String(N), x: tx(xs), y: tx(-ys) }));
    else readout.html(__('lukemat', { n: String(N), x: tx(xs), y: tx(-ys), e: tx1(err), o: String(Math.round(share)) }));
    window.simState = { N, kohde: Number(c), ilmaisu: coin ? 1 : 0, xmax: ok ? xs : 0, ymax: ok ? -ys : 0, virhe: err,
                        osuus: share, pending: err < 0 ? ['virhe'] : [], running: running ? 1 : 0, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600;
    const kk = Math.max(1, 600 / cw);
    sk = cw < 500 ? kk : 1; fh = cw < 500 ? Math.round(14 * kk) : 15;
    IX = sk > 1 ? 441 : 406; IC = sk > 1 ? 3.8 : 4.4;   // the y tick labels stay clear of the detector ring
    labels = [];
    p.background(...PAPER);
    vfill(0, 0, 600, 400, [mix(PAPER, [255, 255, 255], 0.5), PAPER, PAPER.map((v) => v * 0.975)]);
    scanner(coin);
    lines(coin);
    photons(dt, coin);
    picture(coin, m);
    window.simState.labels = labels;
  };

  const PX = (x) => CX + x * K, PY = (y) => CY + y * K;

  // --- the gantry: the detector ring, the bed and the patient's cross-section (the tumour is not drawn) ---
  function scanner(coin) {
    const cx = p.drawingContext, R0 = RR * K;
    // the gantry: its soft shadow on the page, a brushed-metal housing lit from the upper left, the bore darkening towards its wall
    shadow(CX, CY + R0 + 17, R0 - 14, 6, 0.15);
    cx.save(); let g = cx.createLinearGradient(CX - R0, CY - R0, CX + R0, CY + R0);
    g.addColorStop(0, rgba(mix(ALU, [255, 255, 255], 0.55), 1)); g.addColorStop(0.5, rgba(ALU, 1)); g.addColorStop(1, rgba(ALU.map((v) => v * 0.8), 1));
    cx.fillStyle = g; cx.beginPath(); cx.arc(CX, CY, R0 + 16, 0, 2 * Math.PI); cx.fill();
    g = cx.createRadialGradient(CX, CY, R0 * 0.55, CX, CY, R0 - 4);
    g.addColorStop(0, rgba(mix(GLASSC, [255, 255, 255], 0.45), 1)); g.addColorStop(0.8, rgba(GLASSC, 1)); g.addColorStop(1, rgba(GLASSC.map((v) => v * 0.87), 1));
    cx.fillStyle = g; cx.beginPath(); cx.arc(CX, CY, R0 - 4, 0, 2 * Math.PI); cx.fill(); cx.restore();
    const hmax = Math.max(1, ...hits);
    for (let d = 0; d < ND; d++) {
      const a0 = (d / ND) * 2 * Math.PI, a1 = ((d + 1) / ND) * 2 * Math.PI;
      const fl = flights.some((f) => f.age >= 0.32 && f.age < 0.6 && (coin ? (ev[f.k].d1 === d || ev[f.k].d2 === d) : ev[f.k].one === d));
      const lvl = coin ? 0 : hits[d] / hmax;
      const col = fl ? HEATC : [IRONC[0] + (HEATC[0] - IRONC[0]) * lvl, IRONC[1] + (HEATC[1] - IRONC[1]) * lvl, IRONC[2] + (HEATC[2] - IRONC[2]) * lvl];
      if (fl) halo(CX + (R0 + 6) * Math.cos((a0 + a1) / 2), CY + (R0 + 6) * Math.sin((a0 + a1) / 2), 17, HEATL, 0.9);   // a detector that has just fired glows
      cx.save(); const dg = cx.createRadialGradient(CX, CY, R0, CX, CY, R0 + 12);                                    // a crystal block: its face towards the patient lighter
      dg.addColorStop(0, rgba(mix(col, [255, 255, 255], 0.35), 1)); dg.addColorStop(0.45, rgba(col, 1)); dg.addColorStop(1, rgba(col.map((v) => v * 0.78), 1));
      cx.fillStyle = dg; cx.strokeStyle = rgba(INKC, 1); cx.lineWidth = 1.5; cx.lineJoin = 'miter'; cx.beginPath();
      [[a0 + 0.01, R0], [a1 - 0.01, R0], [a1 - 0.01, R0 + 12], [a0 + 0.01, R0 + 12]].forEach(([a, r], i) => (i ? cx.lineTo(CX + r * Math.cos(a), CY + r * Math.sin(a)) : cx.moveTo(CX + r * Math.cos(a), CY + r * Math.sin(a))));
      cx.closePath(); cx.fill(); cx.stroke(); cx.restore();
    }
    // bed and body: soft shadows, the body's tissues shaded as rounded forms; outlines and places as before
    shadow(CX, PY(14) + 5, 19 * K, 5, 0.22);
    cx.save(); cx.beginPath(); cx.roundRect(PX(-19), PY(11), 38 * K, 3 * K, 4); cx.clip();
    vfill(PX(-19), PY(11), 38 * K, 3 * K, [mix(RULEC, [255, 255, 255], 0.45), RULEC, RULEC.map((v) => v * 0.82)]); cx.restore();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2); p.rect(PX(-19), PY(11), 38 * K, 3 * K, 4);
    organ(CX, CY, AB * K, BB * K, SKIN, 2.5, 0.3, 0.86);
    organ(PX(-6.5), PY(-1.5), 4.5 * K, 6 * K, LUNG, 1.5, 0.6, 0.9); organ(PX(6.5), PY(-1.5), 4.5 * K, 6 * K, LUNG, 1.5, 0.6, 0.9);
    organ(PX(0), PY(6.8), 2.2 * K, 2.2 * K, BONE, 1.5, 0.55, 0.84); organ(PX(0), PY(6.8), 0.8 * K, 0.8 * K, SKIN, 1.5, 0.1, 0.9);
    organ(PX(0), PY(-7.5), 2 * K, 1.2 * K, BONE, 1.5, 0.55, 0.84);
  }
  // an ellipse shaded from a highlight at the upper left to a darker rim, with the ink outline
  function organ(x, y, rx, ry, col, sw, hi, lo) {
    const cx = p.drawingContext; cx.save(); cx.translate(x, y); cx.scale(1, ry / rx);
    const g = cx.createRadialGradient(-0.3 * rx, -0.35 * rx, 0.05 * rx, 0, 0, rx);
    g.addColorStop(0, rgba(mix(col, [255, 255, 255], hi), 1)); g.addColorStop(0.6, rgba(col, 1)); g.addColorStop(1, rgba(col.map((v) => v * lo), 1));
    cx.fillStyle = g; cx.beginPath(); cx.arc(0, 0, rx, 0, 2 * Math.PI); cx.fill(); cx.restore();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(sw); p.ellipse(x, y, 2 * rx, 2 * ry);
  }
  const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), rgba = (c, a) => `rgba(${c.map(Math.round).join(',')},${a})`;
  function halo(x, y, r, col, a) {          // a soft glow that fades outwards
    const c = p.drawingContext, g = c.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, rgba(col, a)); g.addColorStop(0.5, rgba(col, 0.6 * a)); g.addColorStop(1, rgba(col, 0));
    c.save(); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 2 * Math.PI); c.fill(); c.restore();
  }
  function shadow(x, y, rx, ry, a) {        // a soft shadow on the page
    const c = p.drawingContext; c.save(); c.translate(x, y); c.scale(1, ry / rx);
    const g = c.createRadialGradient(0, 0, rx * 0.1, 0, 0, rx); g.addColorStop(0, rgba(INKC, a)); g.addColorStop(1, rgba(INKC, 0));
    c.fillStyle = g; c.beginPath(); c.arc(0, 0, rx, 0, 2 * Math.PI); c.fill(); c.restore();
  }
  function vfill(x, y, w, hh, stops) {      // a rectangle shaded from top to bottom
    const c = p.drawingContext, g = c.createLinearGradient(x, y, x, y + hh);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), rgba(s, 1))); c.fillStyle = g; c.fillRect(x, y, w, hh);
  }

  // --- lines of response: the last 120 recorded pairs, the newest brightest ---
  function lines(coin) {
    if (!coin) return;
    const k0 = Math.max(0, N - 120);
    p.strokeWeight(1.2);
    for (let k = k0; k < N; k++) {
      if (flights.some((f) => f.k === k && f.age < 0.32)) continue;
      const e = ev[k], a = 40 + 150 * Math.max(0, 1 - (N - 1 - k) / 12);
      p.stroke(HEATC[0], HEATC[1], HEATC[2], a);
      p.line(PX(e.x + e.s1 * e.ux), PY(e.y + e.s1 * e.uy), PX(e.x + e.s2 * e.ux), PY(e.y + e.s2 * e.uy));
    }
  }

  // --- photons in flight: two from each annihilation point in opposite directions (a picture of the model) ---
  function photons(dt, coin) {
    const keep = [];
    p.noStroke();
    for (const f of flights) {
      f.age += dt;
      if (f.age > 0.6) continue;
      keep.push(f);
      const e = ev[f.k];
      if (f.age < 0.08) { const r = 7 * (1 - f.age / 0.08) + 2; halo(PX(e.x), PY(e.y), 2.2 * r, HEATL, 0.7); p.noStroke(); p.fill(255, 255, 255, 230); p.circle(PX(e.x), PY(e.y), 2 * r); }   // the annihilation flash
      if (f.age < 0.32) {
        const q = f.age / 0.32;
        for (const [s, d] of [[e.s1, e.d1], [e.s2, e.d2]]) {
          if (!coin && d !== e.one && q > 0.9) continue;
          const x = e.x + s * q * e.ux, y = e.y + s * q * e.uy;
          const c = p.drawingContext, bk = Math.min(3.2, Math.abs(s) * q), xt = PX(x - bk * Math.sign(s) * e.ux), yt = PY(y - bk * Math.sign(s) * e.uy);
          if (bk > 0.05) { c.save(); const tg = c.createLinearGradient(PX(x), PY(y), xt, yt); tg.addColorStop(0, rgba(HEATL, 0.9)); tg.addColorStop(1, rgba(HEATL, 0));   // a fading trail behind the photon
            c.strokeStyle = tg; c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(PX(x), PY(y)); c.lineTo(xt, yt); c.stroke(); c.restore(); }
          halo(PX(x), PY(y), 8, HEATL, 0.8);
          c.save(); const bg = c.createRadialGradient(PX(x) - 1.2, PY(y) - 1.2, 0.3, PX(x), PY(y), 3.5); bg.addColorStop(0, rgba(mix(HEATC, [255, 255, 255], 0.6), 1)); bg.addColorStop(0.6, rgba(HEATC, 1)); bg.addColorStop(1, rgba(HEATC.map((v) => v * 0.85), 1));
          c.fillStyle = bg; c.beginPath(); c.arc(PX(x), PY(y), 3.5, 0, 2 * Math.PI); c.fill(); c.restore();
        }
      }
    }
    flights = keep.slice(-200);
    lab('$\\gamma\\!:\\ 511\\,\\text{keV}$', 14, 392, 'l', HEATC);
  }

  // --- the reconstructed image (back-projection), with its axes in cm ---
  function picture(coin, m) {
    if (pgDirty) {
      pg.loadPixels();
      for (let k = 0; k < G * G; k++) {
        const v = coin && m > 0 ? img[k] / m : 0, c = ramp(v);
        const i = 4 * k; pg.pixels[i] = c[0]; pg.pixels[i + 1] = c[1]; pg.pixels[i + 2] = c[2]; pg.pixels[i + 3] = 255;
      }
      pg.updatePixels(); pgDirty = false;
    }
    const sc = p.drawingContext; sc.save(); const sg = sc.createLinearGradient(0, IY + G * IC, 0, IY + G * IC + 7);                // the screen's soft shadow on the page
    sg.addColorStop(0, rgba(INKC, 0.22)); sg.addColorStop(1, rgba(INKC, 0)); sc.fillStyle = sg; sc.fillRect(IX + 4, IY + G * IC, G * IC - 8, 7); sc.restore();
    p.noSmooth(); p.image(pg, IX, IY, G * IC, G * IC); p.smooth();
    p.noFill(); p.stroke(...INKC); p.strokeWeight(2); p.rect(IX, IY, G * IC, G * IC);
    const XI = (x) => IX + (x + 20.5) * IC, YI = (y) => IY + (20.5 - y) * IC;      // y up in the image
    for (const v of [-15, 0, 15]) {
      p.stroke(...INKC); p.strokeWeight(1.5);                       // lab() turns the stroke off
      p.line(XI(v), IY + G * IC, XI(v), IY + G * IC + 6 * sk); p.line(IX, YI(v), IX - 6 * sk, YI(v));
      lab('$' + (v < 0 ? '-' : '') + String(Math.abs(v)) + '$', XI(v), IY + G * IC + 6 * sk + 1.1 * fh, 'c', INKC);
      lab('$' + (v < 0 ? '-' : '') + String(Math.abs(v)) + '$', IX - 9 * sk, YI(v) + 0.35 * fh, 'r', INKC);
    }
    lab('$x\\ (\\text{cm})$', IX + G * IC, IY + G * IC + 6 * sk + 2.4 * fh, 'r', INKC);
    lab('$y\\ (\\text{cm})$', IX - 4, IY - 0.55 * fh, 'l', INKC);
    if (!coin) lab(__('ei_kuvaa_kanvas'), IX + G * IC / 2, IY + G * IC / 2 + 0.35 * fh, 'c', PAPER);
    lab('$N = ' + String(N) + '$', IX + G * IC / 2, IY + G * IC + 6 * sk + 3.9 * fh, 'c', HEATC);
  }
  function ramp(v) {                                   // ink -> heat -> light heat -> white
    const st = [[0, INKC], [0.45, HEATC], [0.8, HEATL], [1, [255, 255, 255]]];
    for (let i = 1; i < st.length; i++) if (v <= st[i][0]) {
      const a = st[i - 1], b = st[i], q = (v - a[0]) / (b[0] - a[0]);
      return [0, 1, 2].map((j) => Math.round(a[1][j] + (b[1][j] - a[1][j]) * q));
    }
    return [255, 255, 255];
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), xa = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    const x0 = Math.min(Math.max(xa, 2), 600 - w - 2);
    y = Math.min(Math.max(y, 0.8 * fh), 400 - 0.3 * fh);
    p.noStroke(); p.fill(...(col === HEATC ? [168, 67, 0] : col || INKC)); p.text(s, x0, y);   // orange as text only: #a84300, 4,5:1 on this background (B 1037)
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (v) => (v < 0 ? '-' : '') + String(Math.abs(Math.round(v)));
  const tx1 = (v) => v.toFixed(1).replace('.', DEC);
});
