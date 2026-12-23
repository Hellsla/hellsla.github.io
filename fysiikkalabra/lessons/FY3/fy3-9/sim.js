// fy3-9 Kaasujen tilanmuutokset: a fixed amount of ideal gas in a cylinder with a piston.
// Physics: for a fixed amount of gas pV/T stays constant. The initial state is V₀ = 50 ml, p₀ = 100 kPa, T₀ = 293,15 K, so
//   isoterminen (T = T₀):  p = p₀V₀/V        → pV = p₀V₀ (Boylen laki), and p is proportional to 1/V
//   isobaarinen (p = p₀):  V = V₀ T/T₀       → V/T = V₀/T₀   (a weight on a free piston keeps p constant)
//   isokoorinen (V = V₀):  p = p₀ T/T₀       → p/T = p₀/T₀   (the piston is locked)
// The pressure comes from these formulas, not from counting hits. The micro model only illustrates them: 40 particles
// (start positions from a fixed seed) move with a speed ∝ √T, the mean speed of gas particles at the kelvin temperature T,
// and bounce off the walls and the moving piston; every bounce flashes. The flash rate per wall length is ∝ √T/V and the
// flash size ∝ speed, so "how often × how hard" grows with p = (const)·T/V in every mode.
// Speed control: the particles advance in fixed steps of 1/240 s of simulated time, which runs at (real frame time)·speed
// ("Nopeus"); p, V, T and the table come from the formulas, so the speed changes only the pace of the picture.
// The chart axes start from zero, so a proportionality is a line through the origin. The readout and table are DOM text.
// Graphics (work queue 91, 2026-12-20; drawing only, no place, label, value or state changed): a lab wall with a
// window's light, the chart on a white card, a pale inside for the cut-open cylinder with shaded edges, outlined metal
// parts with soft shadows (cylinder, piston, weight, pins, pipe, gauge, thermometer), a glow under the theory curve and
// lit measurement points. No new canvas blur, no image files.
// p5.js 1.9 instance mode, 600×400 canvas inside #sim-root. Exposes window.simState every frame.
new p5((p) => {
  const V0 = 50, P0 = 100, T0 = 293.15, TC0 = 20, MAX_ROWS = 10, N = 40, SEED = 9;   // ml, kPa, K, °C
  const CYL = { l: 24, r: 124, bot: 330, top: 60, w: 8, px: 2.5 };      // gas region (px), wall, px per ml
  const GA = { x: 215, y: 318, r: 46, max: 300 };                       // pressure gauge, full scale 300 kPa
  const TH = { x: 270, y0: 192, y1: 72 };                               // thermometer: −50 °C at y0, 150 °C at y1
  const CH = { x0: 345, x1: 575, y0: 320, y1: 50 };                     // chart area (axes at x0 and y0)
  const AX = {                                                          // axis maximum, tick step, name
    isoterminen: { x: [100, 20, 'V', '\\text{ml}'], y: [300, 50, 'p', '\\text{kPa}'] }, kaanteinen: { x: [0.05, 0.01, '1/V', '1/\\text{ml}'], y: [300, 50, 'p', '\\text{kPa}'] },
    isobaarinen: { x: [500, 100, 'T', '\\text{K}'], y: [80, 20, 'V', '\\text{ml}'] }, isokoorinen: { x: [500, 100, 'T', '\\text{K}'], y: [160, 40, 'p', '\\text{kPa}'] } };   // name, unit in TeX
  const CONST = { isoterminen: ['pV', '\\text{kPa}\\cdot\\text{ml}', (V, pp) => pp * V, 0],   // name, unit, value from (V ml, p kPa, T K), decimals
    isobaarinen: ['V/T', '\\text{ml/K}', (V, pp, T) => V / T, 4], isokoorinen: ['p/T', '\\text{kPa/K}', (V, pp, T) => pp / T, 4] };
  const COLD = [40, 105, 215], ROOM = [150, 140, 180], HOT = [240, 120, 25];   // −50 °C, 20 °C, 150 °C
  let sel, sV, lV, sT, lT, chk, lChk, sSp, readout, table, mode = 'isoterminen', rows = [], parts = [], flashes = [], hits = 0, full = false, acc = 0;

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent), span = p.createSpan('').parent(label);
    return [p.createSlider(min, max, val, step).parent(label), span];
  };
  const button = (parent, text, fn) => { const b = p.createButton(text).parent(parent); b.elt.addEventListener('click', fn); return b; };
  // seeded PRNG (mulberry32), so the particles start the same way every time
  const mulberry32 = (a) => () => {
    a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const reset = () => {                                                 // back to the initial state, table cleared
    mode = sel.value(); rows = []; full = false; flashes = [];
    sV.value(V0); sT.value(TC0); chk.elt.checked = false;
    const rnd = mulberry32(SEED), yTop = CYL.bot - V0 * CYL.px;
    parts = Array.from({ length: N }, (_, a) => (a = 2 * Math.PI * rnd(),
      { x: CYL.l + 5 + rnd() * (CYL.r - CYL.l - 10), y: yTop + 5 + rnd() * (CYL.bot - yTop - 10), dx: Math.cos(a), dy: Math.sin(a) }));
  };
  // current state from the mode and the slider (V in ml, p in kPa, T in K)
  const state = () => {
    if (mode === 'isoterminen') { const V = Number(sV.value()); return [V, P0 * V0 / V, T0]; }   // pV = p₀V₀
    const T = Number(sT.value()) + 273.15;
    if (mode === 'isobaarinen') return [V0 * T / T0, P0, T];             // V/T = V₀/T₀
    return [V0, P0 * T / T0, T];                                          // p/T = p₀/T₀
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    table = p.createDiv('').parent('sim-root').class('sim-table');
    const btns = p.createDiv('').parent(controls).style('display', 'flex').style('flex-wrap', 'wrap').style('gap', '.5rem');
    button(btns, __('tallenna_mittaus'), () => {
      if (rows.length >= MAX_ROWS) { full = true; return; }
      const [V, pp, T] = state(); rows.push({ V: V * 1e-6, p: pp * 1000, T });   // SI units
    });
    button(btns, __('tyhjenna'), () => { rows = []; full = false; });
    const ls = p.createElement('label').parent(controls);
    p.createSpan(__('tilanmuutos')).parent(ls); sel = p.createSelect().parent(ls);
    sel.option(__('isoterminen_lampotila_vakio'), 'isoterminen'); sel.option(__('isobaarinen_paine_vakio'), 'isobaarinen');
    sel.option(__('isokoorinen_tilavuus_vakio'), 'isokoorinen'); sel.elt.addEventListener('change', reset);
    [sV, lV] = slider(controls, 20, 100, V0, 1);                          // tilavuus V (ml)
    [sT, lT] = slider(controls, -50, 150, TC0, 1);                        // lämpötila T (°C)
    lChk = p.createElement('label').parent(controls).style('flex-direction', 'row').style('align-items', 'center').style('gap', '.5rem').style('min-height', '40px');
    chk = p.createElement('input').attribute('type', 'checkbox').parent(lChk).style('width', '22px').style('height', '22px');
    p.createSpan(__('piirra_funktiona')).parent(lChk);
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                                    // pace of the particles only
    reset(); p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { mode: { input: sel.elt, unit: '' }, Vml: { input: sV.elt, unit: 'ml' }, Tc: { input: sT.elt, unit: '°C' } },
      get: () => ({ ...window.simState, Vml: Number(sV.value()), Tc: Number(sT.value()),   // slider readings beside the SI values of simState
                     Vgas: window.simState.V * 1e6, VperT: window.simState.V * 1e6 / window.simState.T }),   // gas volume (ml) and V/T (ml/K) for the tables
      reset: () => { sel.selected('isoterminen'); reset(); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    if (sel.value() !== mode) reset();                                    // mode changed without a change event
    const iso = mode === 'isoterminen', inv = iso && chk.elt.checked;
    lV.elt.parentElement.style.display = iso ? '' : 'none'; lT.elt.parentElement.style.display = iso ? 'none' : ''; lChk.elt.style.display = iso ? '' : 'none';
    const [V, pk, T] = state();
    const [cName, cUnit, cFn, cDec] = CONST[mode], c = cFn(V, pk, T);
    const ax = AX[inv ? 'kaanteinen' : mode], DT = 1 / 240;
    const speed = 120 * Math.sqrt(T / T0);                                // px/s, ∝ √T
    const yP = CYL.bot - V * CYL.px;                                      // piston bottom
    const needle = Math.min(pk, GA.max);                                  // gauge needle value (kPa), full scale 300 kPa
    const hit = (x, y) => { hits++; if (flashes.length < 80) flashes.push({ x, y, age: 0 }); };
    for (acc += Math.min(p.deltaTime, 100) / 1000 * Number(sSp.value()); acc >= DT; acc -= DT) {   // fixed steps of simulated time
      for (const q of parts) {                                            // straight lines, elastic bounces
        q.x += q.dx * speed * DT; q.y += q.dy * speed * DT;
        if (q.x < CYL.l + 4) { q.x = CYL.l + 4; if (q.dx < 0) hit(CYL.l, q.y); q.dx = Math.abs(q.dx); }
        if (q.x > CYL.r - 4) { q.x = CYL.r - 4; if (q.dx > 0) hit(CYL.r, q.y); q.dx = -Math.abs(q.dx); }
        if (q.y > CYL.bot - 4) { q.y = CYL.bot - 4; if (q.dy > 0) hit(q.x, CYL.bot); q.dy = -Math.abs(q.dy); }
        if (q.y < yP + 4) { q.y = yP + 4; if (q.dy < 0) hit(q.x, yP); q.dy = Math.abs(q.dy); }
      }
      flashes = flashes.filter((f) => (f.age += DT) < 0.25);
    }

    lV.html(__(`tilavuus`, {v: tx(V, 0)}));
    lT.html(__(`lampotila`, {t: tx(T - 273.15, 0), t2: tx(T, 2)}));
    const cText = iso ? `pV = ${tx(pk, 1)}\\,\\text{kPa}\\cdot ${tx(V, 1)}\\,\\text{ml}` : mode === 'isobaarinen' ? `V/T = ${tx(V, 1)}\\,\\text{ml} / ${tx(T, 2)}\\,\\text{K}` : `p/T = ${tx(pk, 1)}\\,\\text{kPa} / ${tx(T, 2)}\\,\\text{K}`;
    const axText = (a) => `$${a[2]}$: $0\\text{–}${tx(a[0], inv && a === ax.x ? 2 : 0)}\\,${a[3]}$`;
    readout.html(__(`tilanmuutos_on_vakio`, {mode: __v(mode), iso: iso ? __('lampotila_2') : mode === 'isobaarinen' ? __('paine') : __('tilavuus_2')}) +
                 __(`paine_tilavuus`, {pk: tx(pk, 1), v: tx(V, 1)}) +
                 __(`lampotila_3`, {t: tx(T - 273.15, 0), t2: tx(T, 2)}) +
                 __(`vakio`, {ctext: cText, c: tx(c, cDec), cunit: cUnit}) +
                 __(`kuvaajan_akselit`, {ax: axText(ax.x), ax2: axText(ax.y)}) +
                 __(`taulukossa_mittausta`, {rows: rows.length, max_rows: MAX_ROWS, full: full ? __('taulukko_on_taynna') : ''}));
    const td = '<td style="padding:.4rem .25rem">', th = '<th style="padding:.4rem .25rem;letter-spacing:0">';   // narrow cells, five columns fit a phone
    let h = `<table><thead><tr>${th}$V$<br>$(\\text{ml})$</th>${th}$1/V$<br>$(1/\\text{ml})$</th>${th}$p$<br>$(\\text{kPa})$</th>${th}$T$<br>$(\\text{K})$</th>${th}$${cName}$<br>$(${cUnit})$</th></tr></thead><tbody>`;
    for (const r of rows) { const Vm = r.V * 1e6, pr = r.p / 1000;
      h += `<tr>${td}$${tx(Vm, 1)}$</td>${td}$${txs(1 / Vm)}$</td>${td}$${tx(pr, 1)}$</td>${td}$${tx(r.T, 2)}$</td>${td}$${tx(cFn(Vm, pr, r.T), cDec)}$</td></tr>`; }
    if (!rows.length) h += __('ei_mittauksia_paina');
    h += '</tbody></table>'; table.html(h);                          // re-rendered only when the string changes
    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));   // keep canvas text legible when scaled
    const ts = (n) => Math.round(n * k), labels = [];
    const lab = (s, x, y, align) => {                                     // draw a text label and remember its box for the sweep
      p.textAlign(align); p.text(s, x, y);
      const w = p.textWidth(s), x0 = align === p.RIGHT ? x - w : align === p.CENTER ? x - w / 2 : x;
      labels.push({ s, x0, y0: y - p.textAscent(), x1: x0 + w, y1: y + p.textDescent() });
    };
    const col = tempRGB(T), mid = (CYL.l + CYL.r) / 2, piece = iso ? 'kahva' : mode === 'isobaarinen' ? 'punnus' : 'lukittu';
    backdrop();
    const edge = (path, c = 'rgba(30,36,44,0.6)', w = 1) => { const g = p.drawingContext; g.save(); g.strokeStyle = c; g.lineWidth = w; g.beginPath(); path(g); g.stroke(); g.restore(); };
    p.noStroke(); for (const [d, al] of [[6, 5], [4, 8], [2, 12]]) { p.fill(31, 41, 51, al); p.rect(CYL.l - CYL.w + 3 - d / 2, CYL.top + 4 - d / 2, CYL.r - CYL.l + 2 * CYL.w + d, CYL.bot - CYL.top + CYL.w + d, 3); }   // soft shadow of the cylinder
    paint(grad(0, CYL.top, 0, CYL.bot, [[0, '#eef2f7'], [1, '#f9fafc']]), (g) => g.rect(CYL.l, CYL.top, CYL.r - CYL.l, CYL.bot - CYL.top));   // inside of the cut-open cylinder
    // gas: tinted by temperature, slightly denser colour at the bottom
    paint(grad(0, yP, 0, CYL.bot, [[0, rgba(col, 0.18)], [1, rgba(col, 0.38)]]), (g) => g.rect(CYL.l, yP, CYL.r - CYL.l, CYL.bot - yP));
    paint(grad(CYL.l, 0, CYL.l + 9, 0, [[0, 'rgba(50,66,92,0.20)'], [1, 'rgba(50,66,92,0)']]), (g) => g.rect(CYL.l, CYL.top, 9, CYL.bot - CYL.top));   // the walls shade the inside
    paint(grad(CYL.r - 9, 0, CYL.r, 0, [[0, 'rgba(50,66,92,0)'], [1, 'rgba(50,66,92,0.20)']]), (g) => g.rect(CYL.r - 9, CYL.top, 9, CYL.bot - CYL.top));
    paint(grad(0, CYL.bot - 7, 0, CYL.bot, [[0, 'rgba(50,66,92,0)'], [1, 'rgba(50,66,92,0.16)']]), (g) => g.rect(CYL.l, CYL.bot - 7, CYL.r - CYL.l, 7));
    // particles: a motion trail (length ∝ speed, kept inside the gas), then a small shaded sphere
    const L = speed * 0.09, cx = (x) => Math.min(CYL.r - 2, Math.max(CYL.l + 2, x)), cy = (y) => Math.min(CYL.bot - 2, Math.max(yP + 2, y));
    for (const q of parts) for (let j = 0; j < 3; j++) {
      p.stroke(col[0], col[1], col[2], 110 - 35 * j); p.strokeWeight(5 - 1.3 * j);
      p.line(cx(q.x - q.dx * L * j / 3), cy(q.y - q.dy * L * j / 3), cx(q.x - q.dx * L * (j + 1) / 3), cy(q.y - q.dy * L * (j + 1) / 3));
    }
    p.noStroke();
    for (const q of parts) { p.fill(col[0] * 0.55, col[1] * 0.55, col[2] * 0.55); p.circle(q.x, q.y, 9);
      p.fill(col[0], col[1], col[2]); p.circle(q.x - 0.7, q.y - 0.7, 7); p.fill(255, 255, 255, 200); p.circle(q.x - 1.8, q.y - 1.8, 2.8); }
    // metal cylinder (cut open): shaded walls and bottom with a highlight stripe
    for (const x of [CYL.l - CYL.w, CYL.r]) paint(metal(x, 0, x + CYL.w, 0), (g) => g.rect(x, CYL.top, CYL.w, CYL.bot - CYL.top + CYL.w));
    paint(grad(0, CYL.bot, 0, CYL.bot + CYL.w, [[0, '#c9ced4'], [1, '#5f656c']]), (g) => g.rect(CYL.l - CYL.w, CYL.bot, CYL.r - CYL.l + 2 * CYL.w, CYL.w));
    for (const x of [CYL.l - CYL.w, CYL.r]) edge((g) => g.rect(x + 0.5, CYL.top + 0.5, CYL.w - 1, CYL.bot - CYL.top + CYL.w - 1));
    edge((g) => g.rect(CYL.l - CYL.w + 0.5, CYL.bot + 0.5, CYL.r - CYL.l + 2 * CYL.w - 1, CYL.w - 1));
    edge((g) => { g.moveTo(CYL.l - CYL.w + 2, CYL.bot + 2); g.lineTo(CYL.r + CYL.w - 2, CYL.bot + 2); }, 'rgba(255,255,255,0.6)');
    // piston with seal rings; isoterminen: rod and handle, isobaarinen: a weight, isokoorinen: locking pins
    paint(grad(0, yP - 14, 0, yP, [[0, '#9aa1a8'], [0.4, '#e2e5e9'], [1, '#6a7078']]), (g) => g.rect(CYL.l, yP - 14, CYL.r - CYL.l, 14));
    p.fill(40, 44, 50); p.rect(CYL.l, yP - 10, CYL.r - CYL.l, 2); p.rect(CYL.l, yP - 5, CYL.r - CYL.l, 2);
    edge((g) => g.rect(CYL.l + 0.5, yP - 13.5, CYL.r - CYL.l - 1, 13)); edge((g) => { g.moveTo(CYL.l + 2, yP - 12); g.lineTo(CYL.r - 2, yP - 12); }, 'rgba(255,255,255,0.7)');
    if (piece === 'kahva') {
      paint(metal(mid - 4, 0, mid + 4, 0), (g) => g.rect(mid - 4, 16, 8, yP - 30));
      paint(grad(0, 6, 0, 18, [[0, '#4a4f56'], [0.4, '#8b929a'], [1, '#33373c']]), (g) => g.roundRect(mid - 26, 6, 52, 11, 5));
      edge((g) => { g.moveTo(mid - 4, 17); g.lineTo(mid - 4, yP - 14); g.moveTo(mid + 4, 17); g.lineTo(mid + 4, yP - 14); }, 'rgba(30,36,44,0.5)'); edge((g) => g.roundRect(mid - 26, 6, 52, 11, 5), 'rgba(20,24,30,0.75)');
      edge((g) => { g.moveTo(mid - 20, 8.5); g.lineTo(mid + 20, 8.5); }, 'rgba(255,255,255,0.45)');
    } else if (piece === 'punnus') {
      paint(grad(mid - 40, 0, mid + 40, 0, [[0, '#3a3e44'], [0.3, '#7c838b'], [1, '#2c3035']]), (g) => g.roundRect(mid - 40, yP - 50, 80, 36, 4));
      p.fill(70, 75, 82); p.rect(mid - 8, yP - 58, 16, 9, 3);
      edge((g) => g.roundRect(mid - 40, yP - 50, 80, 36, 4), 'rgba(20,24,30,0.8)'); edge((g) => g.roundRect(mid - 8, yP - 58, 16, 9, 3), 'rgba(20,24,30,0.7)');
      edge((g) => { g.moveTo(mid - 36, yP - 47.5); g.lineTo(mid + 36, yP - 47.5); }, 'rgba(255,255,255,0.35)');
      p.textSize(ts(10)); p.fill(255); lab(__('punnus'), mid, yP - 27, p.CENTER);
    } else for (const x of [CYL.l - CYL.w - 10, CYL.r - 8]) {          // pins through both walls lock the piston
      paint(metal(0, yP - 27, 0, yP - 17), (g) => g.roundRect(x, yP - 27, 26, 10, 2)); edge((g) => g.roundRect(x, yP - 27, 26, 10, 2), 'rgba(20,24,30,0.7)'); p.fill(30); p.circle(x + (x < mid ? 5 : 21), yP - 22, 5);
    }
    for (const f of flashes) { const a = 1 - f.age / 0.25; p.fill(255, 245, 190, 230 * a); p.circle(f.x, f.y, (6 + 6 * (1 - a)) * speed / 120); }   // wall hits, size ∝ speed
    if (!iso) {                                                           // heater / cooler plate under the cylinder
      const g = p.drawingContext; g.shadowColor = rgba(col, 0.9); g.shadowBlur = 6 + 14 * Math.abs(T - T0) / 130;
      paint(grad(0, CYL.bot + 9, 0, CYL.bot + 17, [[0, rgba(col, 1)], [1, rgba(col.map((v) => v * 0.6), 1)]]), (gg) => gg.roundRect(CYL.l - 10, CYL.bot + 9, CYL.r - CYL.l + 20, 8, 3));
      g.shadowBlur = 0;
    }
    // pressure gauge on a pipe from the bottom of the gas, needle 0…300 kPa over 270°
    paint(metal(0, CYL.bot - 16, 0, CYL.bot - 8), (g) => g.rect(CYL.r + CYL.w, CYL.bot - 16, GA.x - GA.r - CYL.r, 8));
    edge((g) => { g.moveTo(CYL.r + CYL.w, CYL.bot - 16); g.lineTo(GA.x - GA.r + CYL.w, CYL.bot - 16); g.moveTo(CYL.r + CYL.w, CYL.bot - 8); g.lineTo(GA.x - GA.r + CYL.w, CYL.bot - 8); }, 'rgba(30,36,44,0.5)');
    p.noStroke(); for (const [d, al] of [[5, 8], [3, 12], [1, 18]]) { p.fill(31, 41, 51, al); p.circle(GA.x + 2, GA.y + 3, 2 * GA.r + d); }   // the gauge's soft shadow
    paint(grad(GA.x - GA.r, GA.y - GA.r, GA.x + GA.r, GA.y + GA.r, [[0, '#eef0f2'], [0.5, '#8d949c'], [1, '#41464c']]), (g) => g.arc(GA.x, GA.y, GA.r, 0, 7));
    paint(grad(GA.x, GA.y - GA.r, GA.x, GA.y + GA.r, [[0, '#ffffff'], [1, '#dfe3e7']]), (g) => g.arc(GA.x, GA.y, GA.r - 5, 0, 7));
    edge((g) => g.arc(GA.x, GA.y, GA.r - 0.5, 0, 7), 'rgba(24,28,34,0.75)'); edge((g) => g.arc(GA.x, GA.y, GA.r - 5, 0, 7), 'rgba(24,28,34,0.35)');
    edge((g) => g.arc(GA.x, GA.y, GA.r - 2.5, 3.5, 4.6), 'rgba(255,255,255,0.75)', 1.5);
    const ang = (v) => p.radians(135 + 270 * v / GA.max), rim = GA.r - 7, ray = (v, r0, r1) => p.line(GA.x + r0 * Math.cos(ang(v)), GA.y + r0 * Math.sin(ang(v)), GA.x + r1 * Math.cos(ang(v)), GA.y + r1 * Math.sin(ang(v)));
    p.stroke(60);
    for (let v = 0; v <= GA.max; v += 10) { p.strokeWeight(v % 50 ? 1 : 2); ray(v, rim - (v % 50 ? 4 : 8), rim); }
    p.noStroke(); p.fill(50); p.textSize(ts(9));
    // no numbers on the dial: the needle would cross them; the reading with its unit stands above the gauge
    p.stroke(200, 50, 40); p.strokeWeight(3); ray(needle, -6, rim - 6);  // needle
    p.noStroke(); p.fill(40); p.circle(GA.x, GA.y, 8); p.fill(255, 255, 255, 120); p.circle(GA.x - 1, GA.y - 1, 3);
    // thermometer: glass tube, liquid up to T, a colour strip that is the legend of the gas colour, scale in °C
    const yT = (tc) => TH.y0 - (TH.y0 - TH.y1) * (tc + 50) / 200;
    p.noStroke(); p.fill(31, 41, 51, 22); p.rect(TH.x - 3.5, TH.y1 - 8, 10, TH.y0 - TH.y1 + 16, 5); p.circle(TH.x + 1.5, TH.y0 + 15, 21);   // the thermometer's shadow
    p.stroke(120, 128, 138); p.strokeWeight(1); p.fill(255); p.rect(TH.x - 5, TH.y1 - 10, 10, TH.y0 - TH.y1 + 16, 5); p.circle(TH.x, TH.y0 + 13, 20);
    paint(grad(TH.x - 4, 0, TH.x + 4, 0, [[0, '#ffffff'], [1, '#e6ebf1']]), (g) => { g.roundRect(TH.x - 4, TH.y1 - 9, 8, TH.y0 - TH.y1 + 14, 4); g.arc(TH.x, TH.y0 + 13, 9, 0, 7); });   // glass
    p.noStroke(); p.fill(col[0], col[1], col[2]); p.circle(TH.x, TH.y0 + 13, 14); p.rect(TH.x - 2.5, yT(T - 273.15), 5, TH.y0 + 13 - yT(T - 273.15));
    p.fill(255, 255, 255, 170); p.circle(TH.x - 3, TH.y0 + 10, 4);
    paint(grad(0, TH.y0, 0, TH.y1, [[0, rgba(COLD, 1)], [0.35, rgba(ROOM, 1)], [1, rgba(HOT, 1)]]), (g) => g.rect(TH.x + 8, TH.y1, 6, TH.y0 - TH.y1));
    edge((g) => g.rect(TH.x + 7.5, TH.y1 - 0.5, 7, TH.y0 - TH.y1 + 1), 'rgba(30,36,44,0.45)');
    edge((g) => { g.moveTo(TH.x - 3.2, TH.y1 - 5); g.lineTo(TH.x - 3.2, TH.y0 + 2); }, 'rgba(255,255,255,0.9)');
    p.stroke(90); p.strokeWeight(1);
    for (let tc = -50; tc <= 150; tc += 25) p.line(TH.x - 9, yT(tc), TH.x - (tc % 50 ? 6 : 3), yT(tc));
    p.noStroke(); p.fill(60); p.textSize(ts(9));
    for (let tc = -50; tc <= 150; tc += k > 1.5 ? 100 : 50) lab(`$${tx(tc, 0)}\\,{}^\\circ\\text{C}$`, TH.x - 12, yT(tc) + ts(3), p.RIGHT);

    p.fill(40); p.textSize(ts(13));
    lab(`$${tx(pk, 1)}\\,\\text{kPa}$`, GA.x, GA.y - GA.r - 8, p.CENTER); const vs = `$V = ${tx(V, 1)}\\,\\text{ml}$`;
    lab(vs, Math.max(mid, p.textWidth(vs) / 2 + 3), CYL.bot + 22 + ts(13), p.CENTER);   // kept inside the left edge on a phone
    p.fill(col[0] * 0.8, col[1] * 0.8, col[2] * 0.8); lab(`$T = ${tx(T, 0)}\\,\\text{K}$`, 222, 20 + ts(13), p.CENTER);
    // chart from zero: panel, grid, axes with arrows, tick labels (every second one on a narrow screen)
    const X = (v) => CH.x0 + (CH.x1 - CH.x0) * v / ax.x[0], Y = (v) => CH.y0 - (CH.y0 - CH.y1) * v / ax.y[0];
    const nx = Math.round(ax.x[0] / ax.x[1]), ny = Math.round(ax.y[0] / ax.y[1]), every = k > 1.5 ? 2 : 1;
    p.noStroke(); p.fill(255); p.rect(CH.x0, CH.y1, CH.x1 - CH.x0, CH.y0 - CH.y1);
    p.strokeWeight(1);                                                    // minor (half-step) and major gridlines
    for (let i = 1; i <= 2 * nx; i++) { p.stroke(i % 2 ? 240 : 215); p.line(X(i * ax.x[1] / 2), CH.y0, X(i * ax.x[1] / 2), CH.y1); }
    for (let j = 1; j <= 2 * ny; j++) { p.stroke(j % 2 ? 240 : 215); p.line(CH.x0, Y(j * ax.y[1] / 2), CH.x1, Y(j * ax.y[1] / 2)); }
    p.stroke(60); p.strokeWeight(2); p.line(CH.x0, CH.y0, CH.x1 + 8, CH.y0); p.line(CH.x0, CH.y0, CH.x0, CH.y1 - 8);
    p.noStroke(); p.fill(60); p.triangle(CH.x1 + 14, CH.y0, CH.x1 + 6, CH.y0 - 4, CH.x1 + 6, CH.y0 + 4); p.triangle(CH.x0, CH.y1 - 14, CH.x0 - 4, CH.y1 - 6, CH.x0 + 4, CH.y1 - 6);
    p.textSize(ts(11));
    for (let j = 0; j <= ny; j += every) lab(`$${j * ax.y[1]}$`, CH.x0 - 6, Y(j * ax.y[1]) + ts(4), p.RIGHT);
    for (let i = every; i <= nx; i += every) lab(`$${tx(i * ax.x[1], inv ? 2 : 0)}$`, X(i * ax.x[1]), CH.y0 + ts(16), p.CENTER);
    p.textSize(ts(12)); lab(`$${ax.x[2]}\\ (${ax.x[3]})$`, CH.x1, CH.y0 - 8, p.RIGHT); lab(`$${ax.y[2]}\\ (${ax.y[3]})$`, CH.x0 + 10, CH.y1 - 10, p.LEFT);   // lower right of the plot is always empty
    // theory (faint): the state along the whole slider range; a dashed line continues a proportionality to the origin
    const pt = (Vm, pp, TT) => inv ? [X(1 / Vm), Y(pp)] : iso ? [X(Vm), Y(pp)] : [X(TT), Y(mode === 'isobaarinen' ? Vm : pp)];
    const curve = Array.from({ length: 81 }, (_, i) => { const Vm = 20 + i, TT = 223.15 + 2.5 * i;
      return iso ? pt(Vm, P0 * V0 / Vm, T0) : pt(mode === 'isobaarinen' ? V0 * TT / T0 : V0, mode === 'isobaarinen' ? P0 : P0 * TT / T0, TT); });
    p.noFill(); p.stroke(60, 90, 150, 26); p.strokeWeight(8);         // a faint glow under the theory curve
    p.beginShape(); for (const [x, y] of curve) p.vertex(x, y); p.endShape();
    p.stroke(60, 90, 150, 110); p.strokeWeight(2.5);
    p.beginShape(); for (const [x, y] of curve) p.vertex(x, y); p.endShape();
    if (!iso || inv) {
      const e = inv ? curve[curve.length - 1] : curve[0];                // end nearest the origin
      p.strokeWeight(1.5); p.drawingContext.setLineDash([5, 5]); p.line(CH.x0, CH.y0, e[0], e[1]); p.drawingContext.setLineDash([]);
    }
    p.stroke(255); p.strokeWeight(1.5); p.fill(60, 90, 150);
    for (const r of rows) { const [x, y] = pt(r.V * 1e6, r.p / 1000, r.T); p.circle(x, y, 10); }
    p.noStroke(); p.fill(255, 255, 255, 150); for (const r of rows) { const [x, y] = pt(r.V * 1e6, r.p / 1000, r.T); p.circle(x - 1.3, y - 1.3, 3); }
    const [qx, qy] = pt(V, pk, T);                                        // current state: guides to both axes and a halo
    p.stroke(200, 50, 40, 120); p.strokeWeight(1); p.drawingContext.setLineDash([3, 4]);
    p.line(qx, qy, qx, CH.y0); p.line(qx, qy, CH.x0, qy); p.drawingContext.setLineDash([]);
    p.noStroke(); p.fill(200, 50, 40, 45); p.circle(qx, qy, 28);
    p.stroke(255); p.strokeWeight(2); p.fill(200, 50, 40); p.circle(qx, qy, 13);
    p.noStroke(); p.fill(255, 255, 255, 150); p.circle(qx - 1.8, qy - 1.8, 4);
    window.simState = { mode, V: V * 1e-6, p: pk * 1000, T, constant: c * (iso ? 1e-3 : mode === 'isobaarinen' ? 1e-6 : 1e3),
                        rows: rows.map((r) => ({ ...r })), plotInv: inv, speed, nParticles: parts.length,
                        inside: parts.every((q) => q.x >= CYL.l && q.x <= CYL.r && q.y >= yP && q.y <= CYL.bot) ? 1 : 0,
                        xMax: ax.x[0], yMax: ax.y[0], pistonY: yP, needleKPa: needle,
                        gasRGB: col, piece, hits, flashes: flashes.length, thermoY: yT(T - 273.15), labels, k };
  };

  // --- the picture's background (drawing only) ---
  // a lab wall with a window's light on the left and the chart's white card (it holds the plot, its tick numbers and
  // axis names); the card's soft shadow is three pale outlines
  function backdrop() {
    const c = p.drawingContext; c.save();
    const g = c.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, 'rgb(226,234,244)'); g.addColorStop(0.5, 'rgb(240,245,250)'); g.addColorStop(1, 'rgb(249,250,252)');
    c.fillStyle = g; c.fillRect(0, 0, 600, 400);
    const wl = c.createLinearGradient(0, 0, 260, 400); wl.addColorStop(0, 'rgba(255,255,255,0)'); wl.addColorStop(0.5, 'rgba(255,255,255,0.6)'); wl.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = wl; c.beginPath(); c.moveTo(150, 0); c.lineTo(262, 0); c.lineTo(110, 400); c.lineTo(0, 400); c.closePath(); c.fill(); c.restore();
    p.noFill(); for (const [w, a] of [[7, 7], [4, 10], [1.5, 16]]) { p.stroke(31, 41, 51, a); p.strokeWeight(w); p.rect(298, 10, 298, 352, 10); }
    p.noStroke(); p.fill(255); p.rect(298, 10, 298, 352, 10);
  }

  // gas colour: −50 °C blue, 20 °C (room) greyish violet, 150 °C orange
  const tempRGB = (T) => { const u = Math.min(1, Math.max(0, (T - 223.15) / 200)), [a, b, f] = u < 0.35 ? [COLD, ROOM, u / 0.35] : [ROOM, HOT, (u - 0.35) / 0.65];
    return a.map((v, i) => Math.round(v + (b[i] - v) * f)); };
  const rgba = (c, a) => `rgba(${c.map(Math.round).join(',')},${a})`;
  const grad = (x0, y0, x1, y1, stops) => { const g = p.drawingContext.createLinearGradient(x0, y0, x1, y1); for (const [o, s] of stops) g.addColorStop(o, s); return g; };
  const metal = (x0, y0, x1, y1) => grad(x0, y0, x1, y1, [[0, '#5f656c'], [0.3, '#dde1e5'], [0.55, '#a9afb6'], [1, '#575d64']]);   // shaded metal bar
  // fill a path with a canvas gradient, then give p5 its own fill style back (p5 caches it)
  const paint = (style, path) => { const g = p.drawingContext, prev = g.fillStyle; g.fillStyle = style; g.beginPath(); path(g); g.fill(); g.fillStyle = prev; };
  const SEP = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : ','; } catch (err) { return ','; } })();   // decimal sign of the page language
  const fi = (x, d) => x.toFixed(d).replace('.', SEP).replace('-', '−');                   // page decimal sign and minus sign
  // the page language's decimal sign (lang "format.decimal"): a comma on the Finnish pages, a point on the English one
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const txs = (x) => x.toPrecision(3).replace('.', DEC);                                   // three significant figures, inside LaTeX
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);                                      // decimal comma inside LaTeX                                      // three significant figures
});
