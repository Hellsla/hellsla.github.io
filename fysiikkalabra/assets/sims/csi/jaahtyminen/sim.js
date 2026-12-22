// Jäähtymiskäyrä (Kiviruukki CSI): Newton's law of cooling, T(t) = T_a + (T0 - T_a)e^{-t/τ}. The student sets the start
// temperature T0 (at most 60 °C, the water experiment's limit), the surroundings T_a and the time constant τ, watches the
// water cool (colour, heat arrows whose width follows T - T_a) and reads the curve backwards: at what time was a reading
// T_m reached, and how much does that time change when T_a is known only to ±u? The uncertainty of T_a is drawn as a band
// and a bar on the time axis. A second view draws ln(ΔT), a straight line whose slope is -1/τ (the fit of the experiment).
// The physics is in model.js (window.JaahtymisModel, tests/models/jaahtyminen.test.js). General values only: no case data.
// Speed: 2 h of simulated time in 24 / 12 / 6 s (slow / normal / fast). Every canvas text goes through lab(), which pushes
// its ink box to simState.labels. On a narrow screen the two pictures stack. All words come from lang "sims.jaahtyminen".
new p5((p) => {
  const M = window.JaahtymisModel;
  const AXIS = 120, RATE = 10;                                                  // min on the time axis; simulated min per real s at normal speed
  const INK = [31, 41, 51], MUTED = [90, 98, 110], HEAT = [196, 62, 28], CURVE = [24, 70, 140], MARK = [201, 42, 42];
  const STOPS = [[0, [43, 100, 200]], [20, [150, 200, 222]], [40, [240, 192, 120]], [60, [214, 70, 40]]];
  let slT0, slTa, slTau, slTm, selU, selView, selSpeed, btnPause, btnAgain, readout;
  const vals = {};                                                              // the value labels of the sliders
  let labels = [], OX = 0, OY = 0, SC = 1;
  let run = { sig: '', t: 0 }, running = true, phase = 0;

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  const deg = (x, d = 0) => `${tx(x, d)}\\,{}^\\circ\\text{C}`;
  const min = (x) => `${tx(x, 0)}\\,\\text{min}`;
  const half = (x) => (Number.isInteger(x) ? 0 : 1);                             // decimals of a value on a 0,5 °C slider
  const lerp = (a, b, u) => a.map((v, i) => v + (b[i] - v) * u);
  const water = (T) => {
    const t = Math.max(0, Math.min(60, T));
    for (let i = 1; i < STOPS.length; i++) if (t <= STOPS[i][0]) return lerp(STOPS[i - 1][1], STOPS[i][1], (t - STOPS[i - 1][0]) / (STOPS[i][0] - STOPS[i - 1][0]));
    return STOPS[STOPS.length - 1][1];
  };
  const setting = () => ({ T0: Number(slT0.value()), Ta: Number(slTa.value()), tau: Number(slTau.value()), Tm: Number(slTm.value()), u: Number(selU.value()), view: selView.value(), speed: Number(selSpeed.value()) });

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    document.getElementById('sim-root').dataset.fill = '2';               // the drawing fills a box wider than 600 px (sim-embed.js)
    readout = p.createDiv('').parent('sim-root').class('readout');                 // above the controls: the result stays next to the picture on a phone
    const controls = p.createDiv('').parent('sim-root').class('controls');
    btnPause = p.createButton(__('tauko')).parent(controls);
    btnPause.elt.addEventListener('click', () => { running = !running; });
    btnAgain = p.createButton(__('alusta')).parent(controls);
    btnAgain.elt.addEventListener('click', () => { run.t = 0; running = true; });
    const slider = (key, lo, hi, v, step = 1) => { const l = p.createElement('label').parent(controls); vals[key] = p.createSpan('').parent(l); return p.createSlider(lo, hi, v, step).parent(l); };
    slT0 = slider('alku', 30, 60, 55); slTa = slider('ymp', 0, 28, 20, 0.5); slTau = slider('tau', 5, 60, 25); slTm = slider('lukema', 0, 60, 25, 0.5);
    const select = (key, opts, v) => { const l = p.createElement('label').parent(controls); p.createSpan(__(key)).parent(l); const s = p.createSelect().parent(l); for (const [text, value] of opts) s.option(text, value); s.selected(v); return s; };
    selU = select('epavarmuus', [['± 0 °C', '0'], ['± 1 °C', '1'], ['± 2 °C', '2']], '1');
    selView = select('kuvaaja', [[__('k_lampotila'), 'T'], [__('k_ln'), 'ln']], 'T');
    selSpeed = select('nopeus', [[__('hidas'), '0.5'], [__('normaali'), '1'], [__('nopea'), '2']], '1');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { T0: { input: slT0.elt, unit: '°C' }, Ta: { input: slTa.elt, unit: '°C' }, tau: { input: slTau.elt, unit: 'min' }, Tm: { input: slTm.elt, unit: '°C' },
        u: { input: selU.elt, unit: '°C' }, view: { input: selView.elt, unit: '' }, speed: { input: selSpeed.elt, unit: '' } },
      reset: () => { slT0.value(55); slTa.value(20); slTau.value(25); slTm.value(25); selU.selected('1'); selView.selected('T'); selSpeed.selected('1'); run.t = 0; running = true; },
      step: () => p.redraw(), pause: () => { running = false; }, resume: () => { running = true; },
    });
  };

  const reading = (s, b) => {                                                   // the sentences under the picture about the reading T_m
    const Tm = `$${deg(s.Tm, half(s.Tm))}$`;
    if (s.Tm > s.T0) return __('yli');
    if (b.lo === null) return __('ei_koskaan', { Tm });
    const rows = [];
    if (b.t !== null) rows.push(__('luettu', { Tm, t: `$t = ${min(b.t)}$` }));
    else rows.push(__('ei_keskella', { Ta: `$T_\\text{${__('ymp_ala')}} = ${deg(s.Ta, half(s.Ta))}$`, Tm }));
    if (s.u > 0) {
      const r = M.outward(b), Ta = `$T_\\text{${__('ymp_ala')}} = (${tx(s.Ta, half(s.Ta))} \\pm ${tx(s.u, 0)})\\,{}^\\circ\\text{C}$`;
      rows.push(__(b.hi === Infinity ? 'vahintaan' : 'vali', { Ta, Tm, lo: `$${min(r.lo)}$`, hi: `$${min(b.hi === Infinity ? 0 : r.hi)}$` }));
    }
    return rows.join('<br>');
  };
  // the bar of the time bracket on the time axis, in minutes: none before the axis ends when the whole bracket is past it,
  // an arrow whenever the bracket goes on past the axis (no upper end, or a later one)
  const barOf = (s, b) => (b.lo === null || s.u === 0 ? null : { from: b.lo > AXIS ? null : b.lo, to: Math.min(AXIS, b.hi), arrow: b.hi > AXIS ? 1 : 0 });

  p.draw = () => {
    const s = setting(), sig = [s.T0, s.Ta, s.tau].join('|');
    if (sig !== run.sig) run = { sig, t: 0 };                                   // a new body or surroundings: cooling starts again
    const dt = Math.min(p.deltaTime, 100) / 1000;
    if (running && run.t < AXIS) { run.t = Math.min(AXIS, run.t + dt * RATE * s.speed); phase = (phase + dt * (0.5 + 0.4 * s.speed)) % 1000; }
    const t = run.t, T = M.temp(t, s.T0, s.Ta, s.tau), b = M.bracket(s.Tm, s.T0, s.Ta, s.u, s.tau), done = t >= AXIS;
    const bt = running ? __('tauko') : __('jatka'); if (btnPause.elt.textContent !== bt) btnPause.elt.textContent = bt;
    vals.alku.html(__('alku', { v: `$T_0 = ${deg(s.T0)}$` }));
    vals.ymp.html(__('ymp', { v: `$T_\\text{${__('ymp_ala')}} = ${deg(s.Ta, half(s.Ta))}$` }));
    vals.tau.html(__('tau', { v: `$\\tau = ${min(s.tau)}$` }));
    vals.lukema.html(__('lukema', { v: `$T_\\text{m} = ${deg(s.Tm, half(s.Tm))}$` }));
    readout.html(__('lukemat', { t: `$t = ${min(t)}$`, T: `$T = ${deg(T, 1)}$` }) + '<br>' + reading(s, b));
    const open = b.hi === Infinity;
    window.simState = { T0: s.T0, Ta: s.Ta, tau: s.tau, Tm: s.Tm, u: s.u, view: s.view, speed: s.speed, t, T, tm: b.t, lo: b.lo, hi: open ? null : b.hi, open: open ? 1 : 0, bar: barOf(s, b), running, done, labels: null };

    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw), narrow = cw < 500;
    const H = narrow ? 965 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }   // the resize clears the drawing state: draw again next frame
    const fh = narrow ? Math.round(14 * k) : Math.round((k > 1.2 ? 14 : 13) * k);
    labels = [];
    p.background(250);
    if (narrow) {
      panel(0, 0, 1.5, () => cup(s, t, T, fh / 1.5, 400, 250));
      p.stroke(220); p.strokeWeight(1.5); p.line(0, 375, 600, 375);
      panel(0, 375, 1.5, () => graph(s, t, T, b, fh / 1.5, 400, 393));
    } else {
      panel(0, 0, 1, () => cup(s, t, T, fh, 210, 400));
      p.stroke(220); p.strokeWeight(1); p.line(216, 10, 216, 390);
      panel(222, 0, 1, () => graph(s, t, T, b, fh, 370, 400));
    }
    window.simState.labels = labels;
  };

  function panel(ox, oy, sc, fn) { OX = ox; OY = oy; SC = sc; p.push(); p.translate(ox, oy); p.scale(sc); fn(); p.pop(); OX = 0; OY = 0; SC = 1; }

  // --- the cup of water in surroundings of temperature T_a: heat leaving as arrows as wide as T - T_a is large ---
  function cup(s, t, T, fh, w, h) {
    const cx = w / 2, inW = Math.min(0.42 * w, 100), top = fh * 4, cupH = Math.min(h - top - fh * 4, inW * 1.3), left = cx - inW / 2, surf = top + cupH * 0.16;
    p.noStroke(); p.fill(...lerp(water(s.Ta), [250, 250, 250], 0.8)); p.rect(4, top - 10, w - 8, cupH + 20, 10);
    lab(`$t = ${min(t)}$`, cx, fh * 1.2, 'c', fh, INK);
    lab(`$T = ${deg(T, 1)}$`, cx, fh * 2.6, 'c', fh, INK);
    p.noStroke(); p.fill(...water(T)); p.rect(left, surf, inW, top + cupH - surf, 0, 0, 14, 14);
    p.stroke(...lerp(water(T), INK, 0.35)); p.strokeWeight(1.5); p.line(left, surf, left + inW, surf);   // the water's surface
    p.noFill(); p.stroke(...INK); p.strokeWeight(2.5); p.beginShape(); p.vertex(left, top); p.vertex(left, top + cupH - 14);   // an open cup
    p.quadraticVertex(left, top + cupH, left + 14, top + cupH); p.vertex(left + inW - 14, top + cupH); p.quadraticVertex(left + inW, top + cupH, left + inW, top + cupH - 14);
    p.vertex(left + inW, top); p.endShape();
    const flow = (T - s.Ta) / 60;
    if (flow > 0.005) for (const sd of [-1, 1]) for (const row of [0.25, 0.55, 0.85]) for (let i = 0; i < 2; i++) {
      const u = ((running ? phase : 0) + i / 2) % 1, x = cx + sd * (inW / 2 + 8 + u * 30), y = top + cupH * row, wA = 1 + 7 * flow;
      p.stroke(...HEAT, 255 * Math.sin(Math.PI * (0.15 + 0.7 * u))); p.strokeWeight(wA);
      p.line(x - sd * 10, y, x, y); p.line(x - sd * 6, y - 3 - wA * 0.5, x, y); p.line(x - sd * 6, y + 3 + wA * 0.5, x, y);
    }
    lab(`$\\rightarrow\\ \\text{${__('lampoa')}}$`, cx, top + cupH + fh * 2, 'c', fh, HEAT);
    lab(`$T_\\text{${__('ymp_ala')}} = ${deg(s.Ta, half(s.Ta))}$`, cx, top + cupH + fh * 3.5, 'c', fh, MUTED);
  }

  // --- the graph: T(t) or ln(ΔT), the surroundings' uncertainty as a band, the reading and the time bracket ---
  function graph(s, t, T, b, fh, w, h) {
    const ln = s.view === 'ln';
    const ml = fh * 2.8, mr = 14, mt = fh * 3.6, mb = fh * 3, x0 = ml, x1 = w - mr, y0 = mt, y1 = h - mb;
    const [lo, hi, ticks] = ln ? [-1, 4.5, [0, 1, 2, 3, 4]] : [0, 60, [0, 20, 40, 60]];
    const X = (min_) => x0 + (x1 - x0) * min_ / AXIS, Y = (v) => y1 - (y1 - y0) * (v - lo) / (hi - lo);
    const val = (temp) => (ln ? (temp > s.Ta ? M.lnDiff(temp, s.Ta) : null) : temp);
    lab(ln ? `$\\ln((T - T_\\text{${__('ymp_ala')}})\\,/\\,{}^\\circ\\text{C})$` : `$T\\,/\\,{}^\\circ\\text{C}$`, 6, fh * 1.1, 'l', fh, INK);
    const bar = barOf(s, b);
    if (bar) {                                                                  // the key: the band of T_a ± u and the bar of the time range
      const ky = fh * 2.5;
      p.noStroke();
      if (!ln) { p.fill(...CURVE, 60); p.rect(x0, ky - fh * 0.6, 22, fh * 0.7); lab(`$T_\\text{${__('ymp_ala')}} \\pm ${tx(s.u, 0)}\\,{}^\\circ\\text{C}$`, x0 + 28, ky, 'l', fh, INK); }
      p.stroke(...MARK); p.strokeWeight(6); p.line(x0 + w * 0.5, ky - fh * 0.3, x0 + w * 0.5 + 18, ky - fh * 0.3);
      lab(`$\\text{${__('aikavali')}}$`, x0 + w * 0.5 + 28, ky, 'l', fh, INK);
    }
    p.strokeWeight(1); p.stroke(226); for (const v of ticks) p.line(x0, Y(v), x1, Y(v)); for (let m = 30; m <= AXIS; m += 30) p.line(X(m), y0, X(m), y1);
    p.stroke(...INK); p.strokeWeight(2); p.line(x0, y0, x0, y1); p.line(x0, y1, x1, y1);
    for (const v of ticks) lab(`$${tx(v, 0)}$`, x0 - 6, Y(v) + fh * 0.3, 'r', fh, INK);
    for (let m = 0; m <= AXIS; m += 30) lab(`$${m}$`, X(m), y1 + fh * 1.3, 'c', fh, INK);
    lab('$t\\,/\\,\\text{min}$', x1, y1 + fh * 2.6, 'r', fh, INK);
    const ctx = p.drawingContext;
    ctx.save(); ctx.beginPath(); ctx.rect(x0, y0 - 2, x1 - x0 + 2, y1 - y0 + 4); ctx.clip();
    if (!ln && s.u > 0 && t > 0) {                                              // the band between the curves of T_a - u and T_a + u, as far as the run has come
      p.noStroke(); p.fill(...CURVE, 45); p.beginShape();
      for (let i = 0; i <= 60; i++) p.vertex(X(t * i / 60), Y(M.temp(t * i / 60, s.T0, s.Ta + s.u, s.tau)));
      for (let i = 60; i >= 0; i--) p.vertex(X(t * i / 60), Y(M.temp(t * i / 60, s.T0, s.Ta - s.u, s.tau)));
      p.endShape(p.CLOSE);
    }
    if (!ln) { ctx.setLineDash([5, 4]); p.stroke(...MUTED); p.strokeWeight(1.5); p.line(x0, Y(s.Ta), x1, Y(s.Ta)); ctx.setLineDash([]); }
    p.noFill(); p.stroke(...CURVE); p.strokeWeight(3.2); p.beginShape();
    for (let i = 0; i <= 90; i++) { const m = t * i / 90; p.vertex(X(m), Y(val(M.temp(m, s.T0, s.Ta, s.tau)))); }
    p.endShape();
    const mv = s.Tm <= s.T0 ? val(s.Tm) : null;
    if (mv !== null) {                                                          // the reading: a line across, and down where the curve meets it
      ctx.setLineDash([3, 3]); p.stroke(...MARK); p.strokeWeight(1.8); p.line(x0, Y(mv), x1, Y(mv));
      if (b.t !== null) p.line(X(b.t), Y(mv), X(b.t), y1);
      ctx.setLineDash([]);
    }
    if (bar) {                                                                  // the time range: a bar with end marks on the time axis and lines up to T_m
      p.stroke(...MARK);
      if (bar.from !== null) {
        p.strokeWeight(6); p.line(X(bar.from), y1 - 5, X(bar.to), y1 - 5);
        const ends = bar.arrow ? [bar.from] : [bar.from, bar.to];
        p.strokeWeight(2); for (const e of ends) { p.line(X(e), y1 - 13, X(e), y1 + 2); if (mv !== null) { ctx.setLineDash([2, 4]); p.line(X(e), Y(mv), X(e), y1 - 13); ctx.setLineDash([]); } }
      }
      if (bar.arrow) { p.strokeWeight(3); p.line(x1 - 10, y1 - 12, x1, y1 - 5); p.line(x1 - 10, y1 + 2, x1, y1 - 5); }
    }
    ctx.restore();
    p.stroke(255); p.strokeWeight(2); p.fill(...CURVE); const tv = val(T); if (tv !== null && tv >= lo) p.circle(X(t), Y(tv), 11);
    if (mv !== null) lab(ln ? '$T = T_\\text{m}$' : '$T_\\text{m}$', x0 + 8, Y(mv) - fh * 0.35, 'l', fh, MARK);
    if (!ln) {                                                                  // T_a's name under its line, above it when the reading's line or the axis is in the way
      const under = Y(s.Ta) + fh * 1.2 < y1 - 14 && !(mv !== null && Y(mv) > Y(s.Ta) - 2 && Y(mv) - Y(s.Ta) < fh * 1.5);
      lab(`$T_\\text{${__('ymp_ala')}}$`, x1, under ? Y(s.Ta) + fh * 1.05 : Y(s.Ta) - fh * 0.35, 'r', fh, MUTED);
    }
  }

  function lab(str, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(str), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || INK)); p.text(str, x0, y);
    labels.push({ s: str, x0: OX + SC * x0, y0: OY + SC * (y - 0.75 * size), x1: OX + SC * (x0 + w), y1: OY + SC * (y + 0.25 * size) });
  }
});
