// fy2-8 Kasvihuoneilmiö: sunlight passes the atmosphere, the warm ground sends heat radiation up, and greenhouse gas
// molecules absorb part of it and send it on in a random direction, some of it back down to the ground.
// Qualitative FY2 model, no radiative balance (that is FY3, "Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos"):
// the four levels of the select carry the ground's mean temperature as rounded source values, the sim does not compute
// them. Without greenhouse gases about −18 °C; pre-industrial (CO2 280 ppm) about +14 °C; CO2 doubled (560 ppm) about
// +17 °C once settled (IPCC AR6 WG1 2021: equilibrium climate sensitivity best estimate 3 °C). Today (420 ppm) the mean
// is about +15 °C measured (IPCC AR6: 1,1 °C warmer in 2011–2020 than in 1850–1900) but not settled: with the same
// sensitivity 420 ppm settles at about 14 + 3 · log2(420 : 280) ≈ +16 °C, so the sim starts at +15 °C and still warms.
// towards the level's value gradually, to show that warming lags the change in the gases (in reality decades).
// The photons are a picture, not to scale: yellow short waves = sunlight, red long waves = heat radiation; the ground
// sends heat radiation the faster the warmer it is ((T/255 K)^4, so the picture brightens as it warms). The share
// absorbed grows with the level (0; 0,80; 0,84; 0,88) to make the change visible; the real atmosphere absorbs most of the
// ground's heat radiation at every level with greenhouse gases. The speed select changes the pace of the picture and of
// the warming, never the settled temperature. Every canvas text goes through lab(). p5.js 1.9 instance mode.
// Drawing (work queue 91, 2026-12-17): shaded atoms (sprites drawn once), soft glows, waves that fade towards their tail,
// stars in space, low hazy hills, shaded ground and a glass thermometer. Picture only: every position, size, colour
// meaning and label is as before, nothing moves by itself that did not move before, and step() is untouched.
new p5((p) => {
  const LEV = {
    0:   { T: -18, a: 0,    co2: 0, h2o: 0, ch4: 0, name: 'ei' },
    280: { T: 14,  a: 0.80, co2: 4, h2o: 6, ch4: 1, name: 'esi' },
    420: { T: 16,  a: 0.84, co2: 6, h2o: 6, ch4: 1, name: 'nyt' },
    560: { T: 17,  a: 0.88, co2: 8, h2o: 6, ch4: 1, name: 'tupla' },
  };
  const ORDER = ['0', '280', '420', '560'], INIT = '420', T_NOW = 15;   // today's measured mean, still rising towards the 420 ppm value
  const ATM0 = 92, ATM1 = 292, GROUND = 300, XR = 462;                    // atmosphere band, ground line, right edge of the scene
  const TT = 128, TB = 318, TMIN = -30, TMAX = 30, TX = 556;               // thermometer: top/bottom of the scale, tube x
  const SUN = { x: 50, y: 42 };
  const COL = { sun: [245, 159, 0], ir: [201, 42, 42], ink: [31, 41, 51], N: [116, 143, 252], O: [224, 49, 49], C: [73, 80, 87], H: [248, 249, 250] };
  let sel, selSp, readout, labels = [], T = 15, mols = [], ph = [], rings = [], sunAcc = 0, irAcc = 0;
  const stars = [], specks = [], SPR = {};                                // fixed decoration (seeded) and the atom sprites

  // --- fixed molecule positions (seeded), so the picture is the same on every load ---
  function seeded(seed) { return () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function place() {
    const r = seeded(7), kinds = [];
    for (let i = 0; i < 8; i++) kinds.push(['CO2', i]);
    for (let i = 0; i < 6; i++) kinds.push(['H2O', i]);
    kinds.push(['CH4', 0]);
    for (let i = 0; i < 12; i++) kinds.push(['N2', i]);
    for (let i = 0; i < 4; i++) kinds.push(['O2', i]);
    for (const [kind, i] of kinds) {
      for (let tries = 0; tries < 400; tries++) {
        const x = 26 + r() * (XR - 52), y = ATM0 + 34 + r() * (ATM1 - ATM0 - 52);
        if (x < 170 && y < ATM0 + 44) continue;                            // keep the word "ilmakehä" clear
        if (mols.every((m) => Math.hypot(m.x - x, m.y - y) > 38)) { mols.push({ kind, i, x, y, glow: 0, ang: r() * Math.PI }); break; }
      }
    }
  }
  // decoration with its own seeds (place() keeps seed 7 and so its molecule positions): stars only in the dark of space
  // and clear of the words "Aurinko" and "avaruus"; specks in the soil clear of the word "maanpinta"
  function decorate() {
    const r = seeded(11);
    for (let i = 0; i < 400 && stars.length < 40; i++) {
      const x = 6 + r() * 588, y = 4 + r() * 76, d = 0.8 + r() * 1.3, a = (0.3 + 0.5 * r()) * (1 - y / (ATM0 + 6));
      if (Math.hypot(x - SUN.x, y - SUN.y) < 70 || (x > 78 && x < 216 && y > 20 && y < 66) || (x > 226 && x < 374 && y > 10 && y < 58)) continue;
      stars.push({ x, y, d, a });
    }
    const q = seeded(23);
    for (let i = 0; i < 300 && specks.length < 34; i++) {
      const x = 4 + q() * 592, y = GROUND + 23 + q() * 33, w = 3 + q() * 7, dark = q() < 0.6;
      if (x < 160 && y > GROUND + 28) continue;
      specks.push({ x, y, w, dark });
    }
  }
  const shown = (m, L) => (m.kind === 'CO2' ? m.i < L.co2 : m.kind === 'H2O' ? m.i < L.h2o : m.kind === 'CH4' ? m.i < L.ch4 : true);
  const gh = (m) => m.kind === 'CO2' || m.kind === 'H2O' || m.kind === 'CH4';

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l = p.createElement('label').parent(controls); p.createSpan(__('kaasut')).parent(l); sel = p.createSelect().parent(l);
    for (const v of ORDER) sel.option(__('taso_' + LEV[v].name), v);
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSp = p.createSelect().parent(ls);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    place();
    decorate();
    reset();
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset the level
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { co2: { input: sel.elt, unit: 'ppm' } },
      reset, step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
    // an experiment's Alkutila sets the level only (adapter.set), so it also starts the temperature over; a change of level does not
    document.addEventListener('click', (e) => { if (e.target.closest && e.target.closest('.exp-start')) { T = T_NOW; ph = []; rings = []; } });
  };

  function reset() { sel.selected(INIT); selSp.selected('1'); T = T_NOW; ph = []; rings = []; }

  p.draw = () => {
    const key = sel.value(), L = LEV[key], speed = Number(selSp.value());
    const dt = Math.min(p.deltaTime, 100) / 1000 * speed;
    const Tprev = T;
    T += (L.T - T) * (1 - Math.exp(-dt / 3));                              // warming lags the change of the gases
    if (Math.abs(L.T - T) < 0.05) T = L.T;
    const trend = T === L.T ? 'asettunut' : T < L.T ? 'lampenee' : 'jaahtyy';
    step(L, dt);
    readout.html((key === '0' ? __('lukema_ei') : __('lukema_taso', { taso: __('taso_' + L.name), c: key })) +
      '<br>' + __('lukema_T', { T: fT(Math.round(T)), tila: __(trend) }) + '<br>' + __('lukema_Teq', { T: fT(L.T) }));
    window.simState = { co2: Number(key), a: L.a, T, Teq: L.T, tila: trend, nopeus: speed, kasvihuonekaasuja: L.co2 + L.h2o + L.ch4,
      fotoneja: ph.length, labels: null, dT: T - Tprev };

    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const fh = Math.round(Math.max(20, 14 * k));                          // about 18 px on a wide screen, 14 px on a phone
    labels = [];
    scene(L, fh);
    window.simState.labels = labels;
  };

  // --- the photons: sunlight in, heat radiation out, absorbed and sent on by greenhouse gas molecules ---
  function step(L, dt) {
    const v = 150 * dt;
    sunAcc += dt * 8;
    while (sunAcc >= 1) { sunAcc -= 1;                                     // sunlight towards a random point of the ground
      const gx = 110 + Math.random() * (XR - 130), d = Math.hypot(gx - SUN.x, GROUND - SUN.y);
      ph.push({ sun: true, x: SUN.x + 20, y: SUN.y + 16, dx: (gx - SUN.x) / d, dy: (GROUND - SUN.y) / d, to: null }); }
    irAcc += dt * 8 * Math.pow((T + 273) / 255, 4);
    const targets = mols.filter((m) => gh(m) && shown(m, L));
    while (irAcc >= 1) { irAcc -= 1;                                      // heat radiation from the ground
      if (targets.length && Math.random() < L.a) {
        const m = targets[Math.floor(Math.random() * targets.length)], x0 = Math.min(XR - 10, Math.max(10, m.x + (Math.random() - 0.5) * 140));
        aim({ sun: false, x: x0, y: GROUND, to: m }, m.x, m.y);
      } else {
        const ang = (Math.random() - 0.5) * 1.1, x0 = 20 + Math.random() * (XR - 40);
        ph.push({ sun: false, x: x0, y: GROUND, dx: Math.sin(ang), dy: -Math.cos(ang), to: null });
      }
    }
    for (const q of ph) {
      q.x += q.dx * v; q.y += q.dy * v;
      if (q.to && (q.y <= q.to.y || Math.hypot(q.x - q.to.x, q.y - q.to.y) < 6)) {   // absorbed by its molecule: sent on
        const m = q.to; m.glow = 1; rings.push({ x: m.x, y: m.y, r: 4 }); q.dead = true;
        const up = Math.random() < 0.5, ang = (Math.random() - 0.5) * 1.6, above = targets.filter((o) => o.y < m.y - 30 && Math.abs(o.x - m.x) < 120);
        const n = { sun: false, x: m.x, y: m.y, dx: Math.sin(ang), dy: up ? -Math.cos(ang) : Math.cos(ang), to: null, from: m };
        if (up && above.length && Math.random() < L.a * 0.45) { const o = above[Math.floor(Math.random() * above.length)]; aim(n, o.x, o.y); n.to = o; }
        else ph.push(n);
      }
      if (q.sun && q.y >= GROUND) { q.dead = true; rings.push({ x: q.x, y: GROUND, r: 3, sun: true }); }
      if (!q.sun && !q.to && q.dy > 0 && q.y >= GROUND) { q.dead = true; rings.push({ x: q.x, y: GROUND, r: 3 }); }
      if (q.y < -30 || q.x < -30 || q.x > XR + 30) q.dead = true;
    }
    ph = ph.filter((q) => !q.dead).slice(-220);
    for (const r of rings) r.r += 40 * dt;
    rings = rings.filter((r) => r.r < 16);
    for (const m of mols) m.glow = Math.max(0, m.glow - dt * 1.5);
  }
  function aim(q, tx, ty) { const d = Math.hypot(tx - q.x, ty - q.y) || 1; q.dx = (tx - q.x) / d; q.dy = (ty - q.y) / d; ph.push(q); }

  // --- the picture: space, the Sun, the atmosphere with its molecules, the ground, a thermometer, a key ---
  function scene(L, fh) {
    const c = p.drawingContext;
    let g = c.createLinearGradient(0, 0, 0, GROUND);
    g.addColorStop(0, '#0b1d3a'); g.addColorStop(ATM0 / GROUND, '#1c3d6e'); g.addColorStop((ATM0 + 30) / GROUND, '#a5d8ff'); g.addColorStop(1, '#e7f5ff');
    c.fillStyle = g; c.fillRect(0, 0, 600, GROUND);
    p.noStroke();
    for (const s of stars) { if (s.d > 1.6) { p.fill(255, 255, 255, 255 * s.a * 0.16); p.circle(s.x, s.y, s.d * 2.4); } p.fill(255, 255, 255, 255 * s.a); p.circle(s.x, s.y, s.d); }
    // low hills in the haze at the horizon, behind everything else
    const hills = (col, base, a1, f1, a2, f2, ph0) => { p.fill(...col); p.beginShape(); p.vertex(0, GROUND);
      for (let x = 0; x <= 600; x += 8) p.vertex(x, base - a1 * Math.sin(x * f1 + ph0) - a2 * Math.sin(x * f2 + 2 * ph0)); p.vertex(600, GROUND); p.endShape(p.CLOSE); };
    hills([186, 214, 240, 150], GROUND - 7, 5, 0.019, 2.5, 0.047, 0.6); hills([164, 198, 228, 150], GROUND - 3, 3, 0.027, 1.5, 0.063, 2.2);
    // the ground: snow and ice when cold, grass when warm; soil under it
    const w = Math.min(1, Math.max(0, (T + 10) / 20));
    const gc = p.lerpColor(p.color(233, 240, 246), p.color(116, 184, 22), w), gr = [p.red(gc), p.green(gc), p.blue(gc)];
    vgrad(0, GROUND, 600, 18, [gr.map((v) => v + 16), gr, gr.map((v) => v * 0.84)]);
    vgrad(0, GROUND + 18, 600, 42, [[122, 86, 52], [160, 115, 72], [150, 106, 66], [132, 92, 58]]);
    p.noStroke();
    for (const s of specks) { p.fill(...(s.dark ? [96, 66, 40, 70] : [206, 164, 118, 80])); p.ellipse(s.x, s.y, s.w, s.w * 0.42); }
    vgrad(0, 360, 600, 40, [[253, 253, 254], [243, 245, 247]]);            // the key's strip
    p.stroke(255, 255, 255, 120); p.strokeWeight(1); p.line(0, GROUND + 1.5, 600, GROUND + 1.5);
    p.stroke(...COL.ink); p.strokeWeight(1.5); p.line(0, GROUND, 600, GROUND); p.line(0, 360, 600, 360);
    // the Sun: a glow that fades out, a shaded disc with the same rim
    c.save();
    g = c.createRadialGradient(SUN.x, SUN.y, 22, SUN.x, SUN.y, 66);
    g.addColorStop(0, 'rgba(255,212,59,0.6)'); g.addColorStop(0.42, 'rgba(255,212,59,0.3)'); g.addColorStop(1, 'rgba(255,212,59,0)');
    c.fillStyle = g; c.beginPath(); c.arc(SUN.x, SUN.y, 66, 0, 2 * Math.PI); c.fill();
    g = c.createRadialGradient(SUN.x - 8, SUN.y - 9, 3, SUN.x, SUN.y, 26);
    g.addColorStop(0, '#fff6cf'); g.addColorStop(0.5, '#ffd43b'); g.addColorStop(1, '#fab005');
    c.fillStyle = g; c.strokeStyle = 'rgb(245,159,0)'; c.lineWidth = 2; c.beginPath(); c.arc(SUN.x, SUN.y, 26, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.restore();
    // molecules
    for (const m of mols) if (shown(m, L)) molecule(m.kind, m.x, m.y, m.ang, m.glow);
    // photons as short waves along their path
    for (const q of ph) wave(q);
    for (const r of rings) { p.noStroke(); p.fill(...(r.sun ? COL.sun : COL.ir), 60 * (1 - r.r / 16)); p.circle(r.x, r.y, 2 * r.r);
      p.noFill(); p.stroke(...(r.sun ? COL.sun : COL.ir), 200 * (1 - r.r / 16)); p.strokeWeight(2); p.circle(r.x, r.y, 2 * r.r); }
    thermometer(fh);
    // labels
    lab(`$\\text{${__('aurinko')}}$`, 92, 50, 'l', fh, [255, 212, 59]);
    lab(`$\\text{${__('avaruus')}}$`, 300, 40, 'c', fh, [233, 236, 239]);
    lab(`$\\text{${__('ilmakeha')}}$`, 14, ATM0 + 30, 'l', fh, [24, 64, 120]);
    lab(`$\\text{${__('maanpinta')}}$`, 14, GROUND + 50, 'l', fh, [255, 255, 255]);
    let x = 14;                                                             // the key: one of each molecule and its formula
    for (const [kind, tex] of [['N2', '\\text{N}_2'], ['O2', '\\text{O}_2'], ['CO2', '\\text{CO}_2'], ['H2O', '\\text{H}_2\\text{O}'], ['CH4', '\\text{CH}_4']]) {
      molecule(kind, x + 14, 381, 0, 0); x += 34;
      x = lab(`$${tex}$`, x, 381 + 0.35 * fh, 'l', fh, gh({ kind }) ? [24, 24, 24] : [90, 98, 106]) + 18;
    }
  }

  // one photon: a short wave along its path, brightest at the head and fading towards the tail, on a soft halo
  function wave(q) {
    const len = q.sun ? 26 : 34, lam = q.sun ? 7 : 15, amp = q.sun ? 3 : 4.5, nx = -q.dy, ny = q.dx;
    const c = p.drawingContext, rgb = (q.sun ? COL.sun : COL.ir).join(','), lw = q.sun ? 2 : 2.5;
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath();
    for (let s = 0; s <= len; s += 1.5) { const o = amp * Math.sin((s / lam) * p.TWO_PI), x = q.x - q.dx * s + nx * o, y = q.y - q.dy * s + ny * o; if (s) c.lineTo(x, y); else c.moveTo(x, y); }
    c.strokeStyle = `rgba(${rgb},0.2)`; c.lineWidth = lw + 4; c.stroke();
    const g = c.createLinearGradient(q.x, q.y, q.x - q.dx * len, q.y - q.dy * len);
    g.addColorStop(0, `rgba(${rgb},1)`); g.addColorStop(0.55, `rgba(${rgb},1)`); g.addColorStop(1, `rgba(${rgb},0.45)`);
    c.strokeStyle = g; c.lineWidth = lw; c.stroke();
    c.fillStyle = `rgba(${rgb},0.3)`; c.beginPath(); c.arc(q.x, q.y, 5, 0, 2 * Math.PI); c.fill();
    c.fillStyle = `rgb(${rgb})`; c.beginPath(); c.arc(q.x, q.y, 2.5, 0, 2 * Math.PI); c.fill();
    c.fillStyle = 'rgba(255,255,255,0.7)'; c.beginPath(); c.arc(q.x - 0.6, q.y - 0.6, 0.9, 0, 2 * Math.PI); c.fill();
    c.restore();
  }

  // an atom as a small shaded ball with the same colour, size and outline as before; each (colour, size) is drawn once
  // into a sprite at four times the size and then only copied
  function atom(x, y, d, col) {
    const key = col.join() + '|' + d, n = d + 4;
    let s = SPR[key];
    if (!s) {
      s = SPR[key] = document.createElement('canvas'); s.width = s.height = n * 4;
      const c = s.getContext('2d'), r = d / 2, m = n / 2, pale = col[0] + col[1] + col[2] > 660;
      c.scale(4, 4);
      const g = c.createRadialGradient(m - r * 0.36, m - r * 0.42, r * 0.08, m, m, r);
      g.addColorStop(0, `rgb(${col.map((v) => Math.min(255, v + (pale ? 8 : 95))).join(',')})`); g.addColorStop(0.5, `rgb(${col.join(',')})`);
      g.addColorStop(1, `rgb(${col.map((v) => Math.round(v * (pale ? 0.8 : 0.64))).join(',')})`);
      c.fillStyle = g; c.strokeStyle = `rgb(${COL.ink.join(',')})`; c.lineWidth = 1; c.beginPath(); c.arc(m, m, r, 0, 2 * Math.PI); c.fill(); c.stroke();
      c.fillStyle = 'rgba(255,255,255,0.75)'; c.beginPath(); c.ellipse(m - r * 0.36, m - r * 0.44, r * 0.26, r * 0.17, -0.6, 0, 2 * Math.PI); c.fill();
    }
    p.drawingContext.drawImage(s, x - n / 2, y - n / 2, n, n);
  }
  function molecule(kind, x, y, ang, glow) {
    if (glow > 0) { const c = p.drawingContext, R = (34 + 10 * glow) / 2 + 6, g = c.createRadialGradient(x, y, 2, x, y, R);   // the absorbing molecule glows
      g.addColorStop(0, `rgba(255,146,43,${0.85 * glow})`); g.addColorStop(0.62, `rgba(255,146,43,${0.6 * glow})`); g.addColorStop(1, 'rgba(255,146,43,0)');
      c.save(); c.fillStyle = g; c.beginPath(); c.arc(x, y, R, 0, 2 * Math.PI); c.fill(); c.restore(); }
    const ca = Math.cos(ang), sa = Math.sin(ang);
    if (kind === 'N2' || kind === 'O2') { const col = kind === 'N2' ? COL.N : COL.O; atom(x - 4.5 * ca, y - 4.5 * sa, 11, col); atom(x + 4.5 * ca, y + 4.5 * sa, 11, col); }
    else if (kind === 'CO2') { atom(x - 9 * ca, y - 9 * sa, 10, COL.O); atom(x + 9 * ca, y + 9 * sa, 10, COL.O); atom(x, y, 11, COL.C); }
    else if (kind === 'H2O') { for (const s of [-1, 1]) atom(x + 8 * Math.cos(ang + s * 0.9 + 1.57), y + 8 * Math.sin(ang + s * 0.9 + 1.57), 7, COL.H); atom(x, y, 12, COL.O); }
    else { for (const a of [0.3, 1.9, 3.5, 5.1]) atom(x + 8 * Math.cos(a + ang), y + 8 * Math.sin(a + ang), 6, COL.H); atom(x, y, 11, COL.C); }
  }

  // --- a thermometer from −30 °C to +30 °C with the reference values −18 °C, 0 °C and +15 °C ---
  function thermometer(fh) {
    const Y = (t) => TB - (TB - TT) * (t - TMIN) / (TMAX - TMIN);
    const c = p.drawingContext;
    p.noStroke(); for (let i = 1; i <= 3; i++) { p.fill(0, 0, 0, 14); p.rect(XR + 4 + i * 0.7, 74 + i * 1.4, 600 - XR - 8, 282, 10); }   // the card's soft shadow
    c.save();
    let g = c.createLinearGradient(0, 74, 0, 356); g.addColorStop(0, 'rgba(255,255,255,0.94)'); g.addColorStop(1, 'rgba(240,244,248,0.94)');
    c.fillStyle = g; c.strokeStyle = `rgb(${COL.ink.join(',')})`; c.lineWidth = 1.5; c.beginPath(); c.roundRect(XR + 4, 74, 600 - XR - 8, 282, 10); c.fill(); c.stroke();
    // the glass: tube and bulb shaded at the edges, the liquid with a lighter side, a reflection on the left
    g = c.createLinearGradient(TX - 8, 0, TX + 8, 0); g.addColorStop(0, '#d5dde5'); g.addColorStop(0.3, '#ffffff'); g.addColorStop(0.7, '#ffffff'); g.addColorStop(1, '#cbd4dd');
    c.fillStyle = g; c.lineWidth = 2; c.beginPath(); c.roundRect(TX - 8, TT - 12, 16, TB - TT + 20, 8); c.fill(); c.stroke();
    g = c.createRadialGradient(TX - 4, TB + 15, 2, TX, TB + 20, 13); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#d5dde5');
    c.fillStyle = g; c.beginPath(); c.arc(TX, TB + 20, 13, 0, 2 * Math.PI); c.fill(); c.stroke();
    g = c.createRadialGradient(TX - 3, TB + 17, 1, TX, TB + 20, 9); g.addColorStop(0, '#ff8787'); g.addColorStop(0.45, '#e03131'); g.addColorStop(1, '#b42525');
    c.fillStyle = g; c.beginPath(); c.arc(TX, TB + 20, 9, 0, 2 * Math.PI); c.fill();
    g = c.createLinearGradient(TX - 4, 0, TX + 4, 0); g.addColorStop(0, '#f25c5c'); g.addColorStop(0.4, '#e03131'); g.addColorStop(1, '#b42525');
    c.fillStyle = g; c.fillRect(TX - 4, Y(T), 8, TB + 14 - Y(T));
    c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 1.5; c.lineCap = 'round'; c.beginPath(); c.moveTo(TX - 5.5, TT - 6); c.lineTo(TX - 5.5, TB + 2); c.stroke();
    c.restore();
    p.stroke(...COL.ink); p.strokeWeight(1.5);
    for (let t = TMIN; t <= TMAX; t += 10) p.line(TX + 8, Y(t), TX + 16, Y(t));
    for (const t of [-18, 0, 15]) { p.stroke(...COL.ink); p.strokeWeight(2); p.line(TX - 16, Y(t), TX - 8, Y(t)); lab(`$${fT(t)}$`, TX - 20, Y(t) + 0.35 * fh, 'r', fh); }
    lab(`$${fT(Math.round(T))}$`, (XR + 600) / 2, 74 + 0.95 * fh, 'c', fh, [201, 42, 42]);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates); returns its right edge
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
    return x0 + w;
  }

  // a vertical gradient fill (raw canvas inside save/restore, so p5's own fill state is untouched)
  function vgrad(x, y, w, h, stops) {
    const c = p.drawingContext, g = c.createLinearGradient(0, y, 0, y + h);
    stops.forEach((s, i) => g.addColorStop(i / (stops.length - 1), `rgb(${s.map((v) => Math.max(0, Math.min(255, Math.round(v)))).join(',')})`));
    c.save(); c.fillStyle = g; c.fillRect(x, y, w, h); c.restore();
  }

  // a temperature in LaTeX with its sign: +15 °C, −18 °C, 0 °C
  const fT = (t) => `${t > 0 ? '+' : ''}${t}\\,{}^\\circ\\text{C}`;
});
