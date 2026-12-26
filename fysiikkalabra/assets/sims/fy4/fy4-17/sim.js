// fy4-17 Noste: a cube of one of five materials (density 450, 650, 917, 2700 or 7800 kg/m³; volume 0,50, 1,0 or 2,0 dm³) is
// released or held in a wide tank of water, sea water or mercury (1000, 1020 or 13530 kg/m³). Model: the liquid pushes the cube up
// with the buoyancy F_noste = ρ_neste · A · h_u · g, where h_u is the submerged part of the cube's height (the tank is so wide
// that its level does not change), so the buoyancy is the weight of the displaced liquid, computed from the submerged volume
// and never from the cube's density. A free cube moves by m a = G − F_noste − c v (positive direction down), where
// c = 2 ζ √(m ρ_neste A g), ζ = 0,7, is a model of the liquid's resistance (drawn as F_v while the cube moves); steps of 1 ms of
// simulated time; a cube that reaches the bottom is supported there by the normal force N = G − F_noste. A held cube (a rod
// holds it at the chosen depth) is at rest and the holding force is F_p = G − F_noste (up when positive). g = 9,81 m/s².
// A run ends when the cube has settled (|v| < 0,5 mm/s and |G − F_noste| < 0,2 % of G, or at rest on the bottom) or after 8 s;
// a floating cube is then put exactly at its equilibrium depth ρ_kappale L / ρ_neste, so that F_noste = G in the settled values.
// Left: the situation picture (tilannekuva) with the tank; right: the force diagram (voimakuvio), the cube as a plain
// rectangle, all forces to one scale (G from the centre, F_noste and N pushing from below, F_p from the rod, F_v beside).
// On a phone the panels stack at the full 600 width. Every canvas text goes through lab(). p5.js 1.9 instance mode.
new p5((p) => {
  const g = 9.81, H = 0.32, TEND = 8, DT = 0.001, ZETA = 0.7;
  const RED = [201, 42, 42], BLUE = [25, 113, 194], ORANGE = [232, 89, 12], INKC = [31, 41, 51], MUTEDC = [107, 116, 128];
  const WOOD = [217, 178, 106], GRAINC = [169, 122, 53], ICEC = [165, 216, 255], ALU = [196, 204, 212], STEEL = [108, 117, 125];
  const HN = { tank: 420, dia: 520 };                                   // panel heights when stacked on a phone (canvas 600 wide)
  let laid = false, narrow = false, W = 406, TK = null, D = null, fit = (f) => f;
  let btn, lSyv, selAine, selNeste, selV, selTila, selSyv, selSpeed, readout, labels = [], OY = 0, U = 1;
  let t = 0, y = 0, v = 0, running = false, done = false, settled = false, FvDrag = 0, Nfl = 0, aDown = 0;

  const params = () => ({ aine: Number(selAine.value()), neste: Number(selNeste.value()), V: Number(selV.value()), tila: selTila.value(), syvyys: Number(selSyv.value()) });
  const geom = (P) => { const L = Math.cbrt(P.V * 1e-3); return { L, A: L * L, m: P.aine * P.V * 1e-3 }; };
  const buoy = (P, yy) => { const { L, A } = geom(P); const hs = Math.min(Math.max(yy, 0), L); return { hs, Vs: A * hs, Fn: P.neste * A * hs * g }; };
  const restart = () => {
    const P = params();
    t = 0; v = 0; running = false; done = false; FvDrag = 0; Nfl = 0; aDown = 0; settled = P.tila === 'pito';
    y = Math.min(P.syvyys / 100, H);
    update(P);
  };
  function update(P) {                                                   // forces at the current position, at rest or moving
    const { L, A, m } = geom(P), b = buoy(P, y), G = m * g;
    const c = 2 * ZETA * Math.sqrt(m * P.neste * A * g);
    FvDrag = P.tila === 'pito' || b.hs <= 0 ? 0 : c * v;                  // positive: down-moving cube, the resistance points up; none above the liquid
    Nfl = (y >= H - 1e-9 && G - b.Fn > 0) ? G - b.Fn : 0;
    aDown = P.tila === 'pito' || Nfl > 0 ? 0 : (G - b.Fn - FvDrag) / m;
  }
  const settle = (P) => {                                                // end of a run: a floating cube exactly at equilibrium
    const { L } = geom(P);
    if (Nfl === 0 && P.aine < P.neste) y = P.aine * L / P.neste;
    settled = true; done = true; running = false; v = 0; update(P);
  };
  const advance = (P, dt) => {
    if (P.tila === 'pito') return;
    const { m, A } = geom(P), G = m * g;
    let left = dt;
    while (left > 1e-9 && !done) {
      const h = Math.min(DT, left, TEND - t); if (h <= 0) break;
      update(P);
      if (Nfl > 0) { v = 0; y = H; } else { v += aDown * h; y += v * h; if (y >= H) { y = H; if (v > 0) v = 0; } }
      t += h; left -= h;
      update(P);
      const b = buoy(P, y);
      if (t > 0.3 && (Nfl > 0 || (Math.abs(v) < 5e-4 && Math.abs(G - b.Fn) < 0.002 * G))) settle(P);
    }
    if (t >= TEND - 1e-9 && !done) settle(P);
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.elt.addEventListener('click', () => { if (selTila.value() === 'pito') return; if (done) { restart(); running = true; } else running = !running; });
    const bR = p.createButton(__('alusta')).parent(controls); bR.elt.addEventListener('click', restart);
    const la = p.createElement('label').parent(controls); p.createSpan(__('aine')).parent(la); selAine = p.createSelect().parent(la);
    for (const [val, key] of [['450', 'manty'], ['650', 'koivu'], ['917', 'jaa'], ['2700', 'alumiini'], ['7800', 'teras']]) selAine.option(__(key), val);
    selAine.selected('650');
    const ln = p.createElement('label').parent(controls); p.createSpan(__('neste')).parent(ln); selNeste = p.createSelect().parent(ln);
    for (const [val, key] of [['1000', 'vesi'], ['1020', 'merivesi'], ['13530', 'elohopea']]) selNeste.option(__(key), val);
    const lv = p.createElement('label').parent(controls); p.createSpan(__('tilavuus')).parent(lv); selV = p.createSelect().parent(lv);
    for (const [x, key] of [['0.5', 'v05'], ['1', 'v1'], ['2', 'v2']]) selV.option(__(key), x);
    selV.selected('1');
    const lt = p.createElement('label').parent(controls); p.createSpan(__('kappale')).parent(lt); selTila = p.createSelect().parent(lt);
    selTila.option(__('vapaa'), 'vapaa'); selTila.option(__('pito'), 'pito');
    const ld = p.createElement('label').parent(controls); lSyv = p.createSpan('').parent(ld); selSyv = p.createSlider(0, 30, 0, 1).parent(ld);
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSpeed = p.createSelect().parent(ls);
    selSpeed.option(__('hidas'), '0.25'); selSpeed.option(__('normaali'), '0.5'); selSpeed.option(__('nopea'), '2'); selSpeed.selected('0.5');
    for (const e of [selAine.elt, selNeste.elt, selV.elt, selTila.elt, selSyv.elt]) { e.addEventListener('input', restart); e.addEventListener('change', restart); }
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    restart();
    window.addEventListener('resize', () => p.redraw());
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { aine: { input: selAine.elt, unit: 'kg/m³' }, neste: { input: selNeste.elt, unit: 'kg/m³' }, V: { input: selV.elt, unit: 'dm³' },
                tila: { input: selTila.elt, unit: '' }, syvyys: { input: selSyv.elt, unit: 'cm' } },
      reset: () => { selAine.selected('650'); selNeste.selected('1000'); selV.selected('1'); selTila.selected('vapaa'); selSyv.value(0); restart(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {   // the speed select scales simulated time, so it changes only the pace
    const P = params(), { L, A, m } = geom(P);
    if (running) advance(P, Math.min(p.deltaTime, 100) / 1000 * Number(selSpeed.value()));
    update(P);
    const b = buoy(P, y), G = m * g, held = P.tila === 'pito';
    const Fp = held ? G - b.Fn : null;                                      // positive: the rod pulls up
    const sumUp = b.Fn + Nfl + FvDrag - G + (held ? Fp : 0);                // net force, positive up (a held cube: 0)
    const frac = b.Vs / (P.V * 1e-3) * 100;
    const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
    const sh = __('syvyys', { h: tx(P.syvyys, 0) }); if (lSyv.elt.dataset.s !== sh) { lSyv.elt.dataset.s = sh; lSyv.html(sh); }
    const bt = running ? __('tauko') : (t > 0 && !done ? __('jatka') : __('kaynnista')); if (btn.elt.textContent !== bt) btn.elt.textContent = bt;
    const state = held ? 'tl_pito' : Nfl > 0 ? 'tl_pohjalla' : !settled && t > 0 ? (v > 0 ? 'tl_uppoaa' : 'tl_nousee') : settled && t > 0 ? (frac < 99.9 ? 'tl_kelluu' : 'tl_pohjalla') : 'tl_lepaa';
    readout.html(__('lukemat', { rk: tx(P.aine, 0), rn: tx(P.neste, 0), V: tx(P.V, 2), G: tx(G, 2), Fn: tx(b.Fn, 2), Vs: tx(b.Vs * 1000, 3), fr: tx(frac, 1),
                                 Fv: tx(Math.abs(FvDrag), 2), sF: tx(sumUp, 2), N: tx(Nfl, 2), Fp: tx(held ? Fp : 0, 2), st: __(state) }));
    window.simState = { aine: P.aine, neste: P.neste, V: P.V, tila: P.tila, syvyys: P.syvyys, t, y: y * 100, v, a: -aDown, G, Fn: b.Fn, Vs: b.Vs * 1000, frac,
                        N: Nfl, Fp, Fv: FvDrag, sumF: sumUp, running, done, settled,
                        FnS: settled ? b.Fn : null, VsS: settled ? b.Vs * 1000 : null, fracS: settled ? frac : null, NS: settled ? Nfl : null,
                        FpS: settled && held ? Fp : null, labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600, kk = Math.max(1, 600 / cw);
    setLayout(cw < 500);
    U = narrow ? 0.8 * kk : Math.max(1, kk * 0.8);
    const fh = Math.round((narrow ? 16 : 14) * kk * (!narrow && kk > 1.3 ? 1.12 : 1));
    labels = [];
    p.background(250);
    OY = 0; p.push(); situation(P, L, fh, held); p.pop();
    OY = narrow ? HN.tank : 0; p.push(); p.translate(0, OY); diagram(P, G, b, Fp, fh, held); p.pop();
    window.simState.labels = labels;
  };

  // wide screen: the 600×400 picture; phone (the sim's box under 500 px): the two panels stacked at the full 600 width
  function setLayout(nw) {
    if (nw === narrow && laid) return;
    laid = true; narrow = nw;
    if (nw) { W = 600; TK = { x0: 60, x1: 540, rim: 78, surf: 108, bot: 396, px: 9 }; D = { x: 300, y: 265, w: 104, h: 46, len: 195, room: 200 }; p.resizeCanvas(600, HN.tank + HN.dia); }
    else { W = 406; TK = { x0: 28, x1: 372, rim: 66, surf: 100, bot: 340, px: 7.5 }; D = { x: 508, y: 207, w: 76, h: 44, len: 150, room: 155 }; p.resizeCanvas(600, 400); }
  }

  // --- the situation picture: the tank on a lab bench, the liquid, the cube (a rod holds it when held), the level line.
  // Drawing only: the tank, the cube, the rod, the arrow and the labels are where they were. ---
  const rgb = (q) => `rgb(${q.map((u) => Math.max(0, Math.min(255, Math.round(u)))).join(',')})`;
  // the next shape is filled with a linear gradient (p5 keeps the context's fill until its next fill())
  const gfill = (x0, y0, x1, y1, stops) => { const c = p.drawingContext, gr = c.createLinearGradient(x0, y0, x1, y1);
    stops.forEach((q, i) => gr.addColorStop(i / (stops.length - 1), rgb(q))); p.fill(0); c.fillStyle = gr; };
  function situation(P, L, fh, held) {
    const PH = narrow ? HN.tank : 400, c = p.drawingContext, Lp = L * 100 * TK.px, cx = (TK.x0 + TK.x1) / 2, TW = TK.x1 - TK.x0;
    const merc = P.neste > 10000, bench = TK.bot + 2 * U;
    // the lab wall with a soft pool of light, and the bench the tank stands on
    p.noStroke(); gfill(0, 0, 0, bench, [[240, 244, 248], [232, 237, 243], [224, 231, 239]]); p.rect(0, 0, W, bench);
    c.save(); const lg = c.createRadialGradient(cx, TK.surf, 20, cx, TK.surf, W * 0.62); lg.addColorStop(0, 'rgba(255,255,255,0.65)'); lg.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = lg; c.fillRect(0, 0, W, bench); c.restore();
    gfill(0, bench, 0, PH, [[238, 208, 148], [224, 188, 118], [204, 166, 96]]); p.rect(0, bench, W, PH - bench);
    p.stroke(255, 255, 255, 140); p.strokeWeight(1); p.line(0, bench + 0.5, W, bench + 0.5);
    c.save(); const sg = c.createLinearGradient(0, bench, 0, bench + 9 * U); sg.addColorStop(0, 'rgba(60,40,10,0.3)'); sg.addColorStop(1, 'rgba(60,40,10,0)');
    c.fillStyle = sg; c.fillRect(TK.x0 - 6, bench, TW + 12, 9 * U); c.restore();                    // the tank's shadow on the bench
    // the glass above the liquid: a faint tint
    p.noStroke(); p.fill(214, 232, 246, 70); p.rect(TK.x0, TK.rim, TW, TK.surf - TK.rim);
    // the liquid: darker with depth; water has pale bands of light, mercury a metallic sheen
    c.save();
    const gr = c.createLinearGradient(0, TK.surf, 0, TK.bot);
    if (merc) { gr.addColorStop(0, 'rgb(232,236,240)'); gr.addColorStop(0.5, 'rgb(176,184,192)'); gr.addColorStop(1, 'rgb(124,134,144)'); }
    else { gr.addColorStop(0, 'rgb(176,216,244)'); gr.addColorStop(0.5, 'rgb(104,164,216)'); gr.addColorStop(1, 'rgb(40,106,172)'); }
    c.fillStyle = gr; c.fillRect(TK.x0, TK.surf, TW, TK.bot - TK.surf);
    c.beginPath(); c.rect(TK.x0, TK.surf, TW, TK.bot - TK.surf); c.clip();
    if (merc) { for (const [fy, al] of [[0.16, 0.5], [0.44, 0.28], [0.78, 0.16]]) { const yy = TK.surf + fy * (TK.bot - TK.surf); c.fillStyle = `rgba(255,255,255,${al})`; c.fillRect(TK.x0, yy, TW, 3 * U); } }
    else { for (const [fx, wd] of [[0.1, 0.1], [0.34, 0.06], [0.6, 0.12], [0.86, 0.05]]) {                   // light slanting down through the water
      const x0 = TK.x0 + fx * TW, lgr = c.createLinearGradient(0, TK.surf, 0, TK.bot); lgr.addColorStop(0, 'rgba(255,255,255,0.22)'); lgr.addColorStop(1, 'rgba(255,255,255,0)');
      c.fillStyle = lgr; c.beginPath(); c.moveTo(x0, TK.surf); c.lineTo(x0 + wd * TW, TK.surf); c.lineTo(x0 + wd * TW - 0.08 * TW, TK.bot); c.lineTo(x0 - 0.08 * TW, TK.bot); c.closePath(); c.fill(); } }
    c.restore();
    const bt = TK.surf + y * 100 * TK.px, tp = bt - Lp;                    // the cube's lower and upper edge in pixels
    if (held) {                                                            // the rod: steel with a glint, a grip on top
      p.strokeCap(p.SQUARE); p.stroke(...INKC); p.strokeWeight(2.5 * U); p.line(cx, tp, cx, TK.rim - 30);
      p.stroke(200, 206, 214); p.strokeWeight(0.8 * U); p.line(cx - 0.5 * U, tp, cx - 0.5 * U, TK.rim - 30);
      p.strokeCap(p.ROUND); p.stroke(...INKC); p.strokeWeight(2.5 * U); p.line(cx - 12, TK.rim - 30, cx + 12, TK.rim - 30);
    }
    cube(P, cx - Lp / 2, tp, Lp);
    const sub = Math.max(0, Math.min(bt, TK.bot) - Math.max(tp, TK.surf));  // the part of the cube under the surface is seen through the liquid
    if (sub > 0) { p.noStroke(); p.fill(...(merc ? [150, 160, 170, 105] : [70, 140, 204, 70])); p.rect(cx - Lp / 2, Math.max(tp, TK.surf), Lp, sub); }
    // the surface: the level line as before, a bright meniscus line under it
    p.noFill(); p.strokeCap(p.SQUARE);
    p.stroke(255, 255, 255, merc ? 200 : 150); p.strokeWeight(1.4 * U); p.line(TK.x0, TK.surf + 2 * U, TK.x1, TK.surf + 2 * U);
    p.stroke(...(merc ? [90, 100, 110] : [25, 113, 194])); p.strokeWeight(2 * U); p.line(TK.x0, TK.surf, TK.x1, TK.surf);
    // the glass walls over the liquid: the dark edges as before, a highlight inside each wall
    p.stroke(255, 255, 255, 170); p.strokeWeight(1.6 * U);
    p.line(TK.x0 + 3 * U, TK.rim + 4, TK.x0 + 3 * U, TK.bot - 3 * U); p.line(TK.x1 - 3 * U, TK.rim + 4, TK.x1 - 3 * U, TK.bot - 3 * U);
    p.strokeCap(p.ROUND);
    p.stroke(...INKC); p.strokeWeight(2.5 * U);
    p.line(TK.x0, TK.rim, TK.x0, TK.bot); p.line(TK.x1, TK.rim, TK.x1, TK.bot); p.line(TK.x0, TK.bot, TK.x1, TK.bot);
    const ty = fh + 4;
    lab(__('tilannekuva'), 10, ty, 'l', fh, INKC);
    if (t > 0 && !held && !done) {                                         // the velocity beside the cube, never a force
      const vv = v / 4.5 * 0.45 * (TK.bot - TK.rim);                          // length is proportional to v (4,5 m/s is more than any run reaches)
      const y0 = Math.min(Math.max(tp + Lp / 2, TK.rim - vv), TK.bot - 6 * U - vv);   // the arrow is moved, not shortened, to stay inside the tank
      if (Math.abs(vv) > 4) vArrow(cx + Lp / 2 + 26 * U, y0, vv, '$\\overline{v}$', fh);
    }
  }
  // the cube: lit from the upper left; wood with its grain, ice with a glint, aluminium and steel with a bright upper edge
  function cube(P, x, yy, s) {
    const col = P.aine < 700 ? WOOD : P.aine < 1000 ? ICEC : P.aine < 5000 ? ALU : STEEL;
    p.stroke(...INKC); p.strokeWeight(2.5 * U); p.strokeJoin(p.ROUND);
    gfill(x, yy, x + s, yy + s, [col.map((q) => q + 26), col, col.map((q) => q * 0.8)]); p.rect(x, yy, s, s, P.aine < 1000 && P.aine > 700 ? 4 : 1);
    p.strokeWeight(1.5 * U);
    if (P.aine < 700) { p.stroke(...GRAINC); for (let k = 1; k < 4; k++) p.line(x + 5, yy + k * s / 4, x + s - 5, yy + k * s / 4);
      p.stroke(...GRAINC, 110); p.strokeWeight(1 * U); for (let k = 0; k < 4; k++) p.line(x + 7, yy + (k + 0.5) * s / 4, x + s * (0.45 + 0.1 * (k % 2)), yy + (k + 0.5) * s / 4); }
    else if (P.aine < 1000) { p.stroke(255); p.line(x + 6, yy + 8, x + s * 0.4, yy + s * 0.3); p.stroke(255, 255, 255, 150); p.strokeWeight(1 * U); p.line(x + s * 0.55, yy + s * 0.62, x + s - 7, yy + s - 9); }
    else { p.stroke(255); p.line(x + 5, yy + 6, x + s - 5, yy + 6); p.stroke(255, 255, 255, 90); p.strokeWeight(1 * U); p.line(x + 5, yy + 6, x + 5, yy + s - 6); }
  }
  function vArrow(x, y0, len, name, fh) {                                  // a thin vertical velocity arrow with an open head (on a white edge over the liquid)
    const dir = Math.sign(len), y2 = y0 + len;
    p.noFill(); p.strokeJoin(p.ROUND);
    for (const [cc, w] of [[[255, 255, 255, 225], 5.2 * U], [BLUE, 2.5 * U]]) {
      p.stroke(...cc); p.strokeWeight(w); p.line(x, y0, x, y2);
      p.beginShape(); p.vertex(x - 5 * U, y2 - dir * 8 * U); p.vertex(x, y2); p.vertex(x + 5 * U, y2 - dir * 8 * U); p.endShape();
    }
    lab(name, x + 8 * U, y0 + len * 0.5 + fh * 0.36, 'l', fh, BLUE);
  }

  // Which drawn length each arrow gets (canvas units). The scale is chosen once for the material, liquid and volume, from the weight g1 and
  // the largest buoyant force top, so a growing force never gets a shorter arrow. Everything fits: true lengths. top over half of D.room
  // (mercury): forces up to half of D.room keep their true length (so a light cube's arrows stay visible), longer ones are squeezed into the
  // other half, and in equilibrium the third force is the difference of the drawn two. Otherwise only the weight does not fit: the buoyant force (fn) keeps its true length, the weight is D.room long and in
  // equilibrium the third force is what is left, so the arrows still add up. A shortened arrow gets a break mark.
  function fitArrows(g1, fn, top, equilibrium) {
    const room = D.room, M = Math.max(g1, top);
    if (M <= room) return (x) => Math.min(x, room);
    const a = room / 2;
    if (top > a) {
      const f = (x) => x <= a ? x : Math.min(a + (room - a) * (x - a) / (M - a), room), near = (x, y) => Math.abs(x - y) <= y * 1e-3 + 1e-6;
      return (x) => !equilibrium || near(x, g1) || near(x, fn) ? f(x) : Math.abs(f(fn) - f(g1));
    }
    return (x) => x >= g1 * 0.999 ? room : x <= fn * 1.001 ? x : equilibrium ? room - fn : Math.min(fn + (room - fn) * (x - fn) / (g1 - fn), room);
  }

  // --- the force diagram: the cube as a plain rectangle, every force to one scale ---
  function diagram(P, G, b, Fp, fh, held) {
    const PH = narrow ? HN.dia : 400;
    p.noStroke(); p.fill(255);
    if (narrow) { p.rect(0, 0, 600, PH); p.stroke(220); p.strokeWeight(1); p.line(0, 0, 600, 0); }
    else { p.rect(406, 0, 194, 400); p.stroke(220); p.strokeWeight(1); p.line(406, 0, 406, 400); }
    lab(__('voimakuvio'), narrow ? 10 : 414, fh + 4, 'l', fh, INKC);
    const S = D.len / (2700 * P.V * 1e-3 * g);                              // one scale for each volume, the same for every material and liquid (aluminium's weight is D.len long)
    fit = fitArrows(G * S, b.Fn * S, P.neste * P.V * 1e-3 * g * S, held || settled);
    p.fill(246, 241, 230); p.stroke(...INKC); p.strokeWeight(2); p.rect(D.x - D.w / 2, D.y - D.h / 2, D.w, D.h);
    const top = D.y - D.h / 2, bot = D.y + D.h / 2;
    arrow(D.x, D.y, G * S, 1, '$\\overline{G}$', fh, 'r', false, PH);
    arrow(D.x - 20, bot, b.Fn * S, -1, __('F_noste'), fh, 'l', true, PH);
    if (Nfl > 0) arrow(D.x + (narrow ? 48 : 30), bot, Nfl * S, -1, '$\\overline{N}$', fh, 'r', true, PH);
    if (held && Math.abs(Fp) * S >= 1) {                                    // the rod: pulls up from the top face or pushes down onto it
      if (Fp > 0) arrow(D.x + 16, top, Fp * S, -1, __('F_sauva'), fh, 'r', false, PH);
      else arrow(D.x + 16, top, -Fp * S, 1, __('F_sauva'), fh, 'r', true, PH);
    }
    if (!held && Math.abs(FvDrag) * S >= 1) {                               // the liquid's resistance, against the velocity
      if (FvDrag > 0) arrow(D.x + (narrow ? 48 : 30), bot, FvDrag * S, -1, __('F_vastus'), fh, 'r', true, PH);
      else arrow(D.x + 22, top, -FvDrag * S, 1, __('F_vastus'), fh, 'r', true, PH);
    }
  }
  function arrow(x, y0, len, dir, name, fh, side, push, PH) {              // dir 1 = down, −1 = up; push: the arrow ends at y0, coming from outside
    if (len < 1) return;
    const full = fit(len), broken = full < len - 0.5; len = full;
    const room = push ? (dir < 0 ? PH - 8 - y0 : y0 - 28) : (dir > 0 ? PH - 8 - y0 : y0 - 28), L = Math.min(len, room);
    const ya = push ? y0 - dir * L : y0, y2 = push ? y0 : y0 + dir * L;    // tail and tip
    const Hd = Math.min(11 * U, L * 0.7);
    p.stroke(...RED); p.strokeWeight(3.5 * U); p.line(x, ya, x, y2 - dir * Hd * 0.8);
    p.noStroke(); p.fill(...RED); p.triangle(x, y2, x - Hd * 0.42, y2 - dir * Hd, x + Hd * 0.42, y2 - dir * Hd);
    if (broken) {                                                           // two slanted lines across the middle of the shaft: not drawn to scale
      const ym = (ya + y2 - dir * Hd) / 2, w = 7 * U, gap = 3.5 * U;
      p.stroke(255); p.strokeWeight(5 * U); p.line(x - w, ym + 3 * U, x + w, ym - 3 * U);
      p.stroke(...RED); p.strokeWeight(2 * U); for (const o of [-gap, gap]) p.line(x - w, ym + o + 3 * U, x + w, ym + o - 3 * U);
    }
    const end = push ? ya : y2, below = push ? dir < 0 : dir > 0;           // the label at the free end, away from the body
    const bot = D.y + D.h / 2, inEdge = !push && dir > 0 && end + 0.15 * fh < bot + 2 && end + 1.15 * fh > bot - 2;   // a short G: its label would sit on the box's lower edge, so it goes beside the arrow, inside the box
    const lx = side === 'r' ? x + 10 * U : x - 10 * U, raw = inEdge ? D.y + fh * 0.25 : below ? end + fh * 0.9 : end - fh * 0.2;
    const ly = push && dir > 0 ? Math.min(raw, D.y - D.h / 2 - fh * 0.4) : raw;   // a short push from above: its label stays clear of the box's upper edge
    lab(name, lx, ly, side === 'r' ? 'l' : 'r', fh, RED);
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, yy, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, yy);
    labels.push({ s, x0, y0: OY + yy - 0.75 * size, x1: x0 + w, y1: OY + yy + 0.25 * size });
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
});
