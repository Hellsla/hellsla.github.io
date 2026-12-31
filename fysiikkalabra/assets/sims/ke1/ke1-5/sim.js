// ke1-5 Puhtaat aineet ja seokset, "Jäähtymiskäyrä": water or dilute salt water (0-6 g NaCl per 100 g water) in a
// cold bath at -20 °C. MODEL: heat flows out in proportion to the temperature difference; no supercooling; salt is
// taken to split into two ions that stay in the liquid, so the freezing point of the remaining solution is
// -dTf0 / (1 - f), where f is the frozen fraction of the water and dTf0 = 2 * 1.86 K·kg/mol * b. Particles are not to
// scale and their number is symbolic. Controls: salt, time, run/pause, reset, speed. p5.js 1.9 instance mode.
new p5((p) => {
  const INK = [31, 41, 51], MUTED = [107, 116, 128], RULE = [227, 220, 203], PAPER = [246, 241, 230],
        BLUE = [25, 113, 194], ORANGE = [232, 89, 12], GLASS = [238, 245, 249], WATER = [208, 230, 251], ICE = [165, 216, 255];
  const TB = -20, T0 = 10, K = 0.2, KICE = 0.4, C = 4.19, L = 334, TMAX = 30, DT = 0.01, N = 48;
  const SPEED = { hidas: 0.75, normaali: 1.5, nopea: 3 };
  let slS, slT, btn, spd, lS, lT, readout, labels = [], fh = 17, narrow = false, running = false, cache = {}, clock = 0;

  const dTf = (s) => 2 * 1.86 * (s / 58.44) / 0.1;               // K, s grams of NaCl in 100 g water
  function curve(s) {
    if (cache[s]) return cache[s];
    const d = dTf(s), out = [];
    let T = T0, f = 0;
    for (let i = 0; i <= TMAX / DT + 0.5; i++) {
      out.push([T, f]);
      const tf = -d / (1 - f);
      if (f < 1 && T <= tf + 1e-9) {                             // freezing: heat goes to ice and to cooling the solution
        const dfdt = K * C * (T - TB) / (L + (d > 0 ? C * d / ((1 - f) * (1 - f)) : 0));
        f = Math.min(1, f + dfdt * DT);
        T = f < 1 ? -d / (1 - f) : T;
        if (d > 0) T = Math.max(TB, T);
      } else if (f >= 1) T += -KICE * (T - TB) * DT;
      else T = Math.max(tf, T - K * (T - TB) * DT);
    }
    return (cache[s] = out);
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const slider = (min, max, value, step) => {
      const l = p.createElement('label').parent(controls), s = p.createSpan('').parent(l);
      return [s, p.createSlider(min, max, value, step).parent(l)];
    };
    [lS, slS] = slider(0, 6, 0, 0.5); [lT, slT] = slider(0, TMAX, 0, 0.5);
    btn = p.createButton(__('kaynnista')).parent(controls);
    btn.mousePressed(() => { if (!running && Number(slT.value()) >= TMAX) slT.value(0); running = !running; clock = Number(slT.value()); p.loop(); });
    p.createButton(__('alusta')).parent(controls).mousePressed(() => { running = false; slT.value(0); p.redraw(); });
    const sl = p.createElement('label').parent(controls);
    p.createSpan(__('nopeus')).parent(sl);
    spd = p.createSelect().parent(sl);
    for (const k of Object.keys(SPEED)) spd.option(__(k), k);
    spd.selected('normaali');
    slS.input(() => { running = false; p.redraw(); });
    slT.input(() => { running = false; p.redraw(); });
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { suola: { input: slS.elt, unit: 'g' }, aika: { input: slT.elt, unit: 'min' } },
      reset: () => { running = false; slS.value(0); slT.value(0); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const fmt = (v, d) => { const r = Number(v.toFixed(d)); return (r === 0 ? 0 : r).toFixed(d).replace('.', DEC); };
  const plain = (v, d) => { const r = Number(v.toFixed(d)); return r === 0 ? 0 : r; };

  p.draw = () => {
    const s = Number(slS.value());
    if (running) {
      clock = Math.min(TMAX, clock + Math.min(p.deltaTime, 100) / 1000 * SPEED[spd.value()]);
      slT.value(Math.round(clock * 2) / 2);
      if (clock >= TMAX) running = false;
    }
    const t = running ? clock : Number(slT.value());
    const data = curve(s), i = Math.round(t / DT), T = data[i][0], f = data[i][1], tAlku = -dTf(s);
    btn.html(running ? __('tauko') : __('kaynnista'));
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    fh = narrow ? Math.round(13 * 600 / cw) : 17;
    const H = narrow ? 610 + Math.round(fh * 4) : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    lS.html(__('suolaa', { v: fmt(s, 1) })); lT.html(__('aika', { v: fmt(t, 1) }));
    labels = [];
    p.background(...PAPER);
    chart(data, i);
    if (narrow) beaker(150, 400 + Math.round(fh * 1.5), 300, 210, s, T, f, t);
    else beaker(432, 70, 148, 240, s, T, f, t);
    readout.html(__('lukemat', { T: fmt(T, 1), alku: fmt(tAlku, 1), j: fmt(100 * f, 0) }));
    window.simState = { suola: s, aika: plain(t, 2), T: plain(T, 2), tAlku: plain(tAlku, 2), jaa: plain(100 * f, 1), running, labels };
  };

  function chart(data, idx) {
    const x0 = narrow ? 84 : 72, x1 = narrow ? 570 : 395, y0 = narrow ? 340 : 342, y1 = narrow ? 30 + fh * 1.6 : 46;
    const X = (t) => x0 + (x1 - x0) * t / TMAX, Y = (T) => y0 - (y0 - y1) * (T + 20) / 30;
    p.strokeWeight(1.5);
    for (const T of [-20, -10, 0, 10]) { p.stroke(...RULE); p.line(x0, Y(T), x1, Y(T)); lab('$' + T + '$', x0 - fh * 1.3, Y(T) + fh * 0.35, MUTED, fh); }
    for (const t of [0, 10, 20, 30]) { p.stroke(...RULE); p.line(X(t), y0, X(t), y1); lab('$' + t + '$', X(t), y0 + fh * 1.4, MUTED, fh); }
    p.stroke(...INK); p.strokeWeight(2.5); p.line(x0, y0, x1 + 8, y0); p.line(x0, y0, x0, y1 - 8);
    lab(__('akseliT'), x0 + fh * 2, y1 - fh * 0.9, INK, fh);
    lab(__('akselit'), (x0 + x1) / 2, y0 + fh * 2.9, INK, fh);
    p.noFill(); p.stroke(...MUTED); p.strokeWeight(1.5); p.drawingContext.setLineDash([5, 5]);
    p.line(x0, Y(0), x1, Y(0)); p.drawingContext.setLineDash([]);
    p.stroke(...BLUE); p.strokeWeight(3.5); p.beginShape();
    for (let k = 0; k <= idx; k += 10) p.vertex(X(k * DT), Y(data[k][0]));
    p.vertex(X(idx * DT), Y(data[idx][0]));
    p.endShape();
    p.stroke(255); p.strokeWeight(2); p.fill(...ORANGE); p.circle(X(idx * DT), Y(data[idx][0]), 13);
  }

  // the particle picture: water particles (circles) freeze into a lattice at the top; salt particles (squares) stay
  // in the liquid. They move only while the clock runs.
  function beaker(x, y, w, h, s, T, f, t) {
    const top = y + fh * 1.6, bottom = y + h;
    p.stroke(...INK); p.strokeWeight(2); p.fill(...GLASS); p.rect(x, top, w, bottom - top, 0, 0, 14, 14);
    const iceH = (bottom - top - 8) * f * 0.75;
    p.noStroke(); p.fill(...WATER); p.rect(x + 3, top + 3, w - 6, bottom - top - 6, 0, 0, 11, 11);
    if (f > 0) { p.fill(...ICE); p.rect(x + 3, top + 3, w - 6, iceH + 6); }
    const nIce = Math.round(N * f), cols = 6, wig = running ? 4 : 0;
    const rows = Math.ceil(N / cols), dx = (w - 24) / (cols - 1);
    for (let k = 0; k < nIce; k++) {
      const cx = x + 12 + dx * (k % cols), cy = top + 14 + Math.floor(k / cols) * ((iceH - 10) / Math.max(1, Math.ceil(nIce / cols) - 0.5));
      p.stroke(...INK); p.strokeWeight(1); p.fill(255); p.circle(cx, cy, 11);
    }
    const liqTop = top + (nIce ? iceH + 16 : 14), liqH = bottom - 14 - liqTop;
    const rnd = (k, a) => { const v = Math.sin(k * 12.9898 + a * 78.233) * 43758.5453; return v - Math.floor(v); };
    const move = (k, a) => wig * Math.sin(t * 40 + k * 2.1 + a);
    for (let k = nIce; k < N; k++) {
      p.stroke(...INK); p.strokeWeight(1); p.fill(...BLUE);
      p.circle(x + 12 + (w - 24) * rnd(k, 1) + move(k, 0), liqTop + liqH * rnd(k, 2) + move(k, 1.7), 11);
    }
    for (let k = 0; k < Math.round(s * 2); k++) {
      p.stroke(...INK); p.strokeWeight(1); p.fill(...ORANGE);
      p.rect(x + 8 + (w - 26) * rnd(k, 5) + move(k, 2), liqTop + (liqH - 6) * rnd(k, 6) + move(k, 3), 11, 11, 2);
    }
    lab(__('malli'), x + w / 2, y + fh * 0.9, MUTED, fh);
    const ly = bottom + fh * 1.5;
    if (narrow) {
      p.stroke(...INK); p.strokeWeight(1); p.fill(...BLUE); p.circle(x - 90, ly - fh * 0.3, 13); lab(__('vesi'), x - 50, ly, INK, fh);
      iceKey(x + 110, ly); lab(__('jaa_leg'), x + 170, ly, INK, fh);
      p.fill(...ORANGE); p.rect(x + w - 10, ly - fh * 0.3 - 6, 12, 12, 2); lab(__('suolaa_leg'), x + w + 60, ly, INK, fh);
    } else {
      p.stroke(...INK); p.strokeWeight(1); p.fill(...BLUE); p.circle(x + 14, ly - fh * 0.3, 12); lab(__('vesi'), x + 55, ly, INK, fh);
      iceKey(x + 100, ly); lab(__('jaa_leg'), x + 138, ly, INK, fh);
      p.fill(...ORANGE); p.rect(x + 8, ly + fh * 1.1, 12, 12, 2); lab(__('suolaa_leg'), x + 74, ly + fh * 1.7, INK, fh);
    }
  }

  // the ice symbol of the picture: a white particle on the ice band
  function iceKey(x, y) {
    p.noStroke(); p.fill(...ICE); p.rect(x - 11, y - fh * 0.3 - 10, 22, 20, 4);
    p.stroke(...INK); p.strokeWeight(1); p.fill(255); p.circle(x, y - fh * 0.3, 11);
  }

  function lab(s, x, y, col, size) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = Math.min(Math.max(x - w / 2, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
});
