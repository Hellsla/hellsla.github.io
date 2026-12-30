// ke1-6 Erotusmenetelmät: "Erota seos". A mixture of sand, table salt, iron filings and water stands in the vessel; the
// student chooses up to three methods in order (magnet, filtration, evaporation, distillation). Each method moves a part
// of what is in the vessel into its own place (magnet, filter paper, receiver, air). Separation is ideal (a model) and
// a method that has nothing to act on does nothing: a wrong order shows as a result, never as a message. No motion.
// On a narrow screen the places stand under the vessel. Every canvas text goes through lab() into simState.labels.
// p5.js 1.9 instance mode.
new p5((p) => {
  const INK = [31, 41, 51], MUTED = [107, 116, 128], ALU = [196, 204, 212], EDGE = [138, 150, 163], GLASS = [238, 245, 249],
        WATER = [169, 209, 240], WATERD = [47, 116, 181], SAND = [217, 178, 106], GRAIN = [169, 122, 53], IRON = [108, 117, 125],
        HOT = [201, 42, 42], PAPER = [246, 241, 230], WHITE = [255, 255, 255];
  const PARTS = ['hiekka', 'suola', 'rauta', 'vesi'];
  const PLACES = ['astia', 'magneetti', 'suodatin', 'vastaanotin', 'ilma'];
  let sel = [], readout, labels = [], fh = 16, narrow = false;

  // what each part ends up in, after the chosen methods in order
  function run(methods) {
    const where = { hiekka: 'astia', suola: 'astia', rauta: 'astia', vesi: 'astia' };
    const inVessel = (k) => where[k] === 'astia';
    methods.forEach((m) => {
      if (m === 'magnet' && inVessel('rauta')) where.rauta = 'magneetti';
      if (m === 'filter' && inVessel('vesi')) ['hiekka', 'rauta'].forEach((k) => { if (inVessel(k)) where[k] = 'suodatin'; });
      if (m === 'evap' && inVessel('vesi')) where.vesi = 'ilma';
      if (m === 'distil' && inVessel('vesi')) where.vesi = 'vastaanotin';
    });
    return where;
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    const mark = (css) => '<span aria-hidden="true" style="display:inline-block;margin-right:6px;box-sizing:border-box;' + css + '"></span>';
    p.createDiv([['hiekka', 'width:12px;height:12px;border-radius:50%;background:#d9b26a;border:1.5px solid #a97a35'],
      ['suola', 'width:12px;height:12px;border-radius:50%;background:#ffffff;border:1.5px solid #1f2933'],
      ['rauta', 'width:14px;height:4px;vertical-align:middle;background:#6c757d;transform:rotate(-30deg)'],
      ['vesi', 'width:12px;height:12px;background:#a9d1f0;border:1.5px solid #2f74b5']]
      .map(([key, css]) => '<span style="white-space:nowrap">' + mark(css) + __(key) + '</span>').join(' '))
      .parent('sim-root').class('legend').style('display', 'flex').style('flex-wrap', 'wrap').style('gap', '4px 16px').style('justify-content', 'center');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const field = (text) => { const l = p.createElement('label').parent(controls); p.createSpan(text).parent(l); return l; };
    const opts = [['none', __('ei')], ['magnet', __('magneetti')], ['filter', __('suodatus')], ['evap', __('haihdutus')], ['distil', __('tislaus')]];
    for (let i = 1; i <= 3; i++) {
      const s = p.createSelect().parent(field(__('menetelma', { n: i })));
      opts.forEach(([v, name]) => s.option(name, v));
      sel.push(s);
    }
    const reset = () => sel.forEach((s) => s.selected('none'));
    const btn = p.createButton(__('alusta')).parent(controls);
    btn.mousePressed(() => { reset(); sel.forEach((s) => s.elt.dispatchEvent(new Event('change', { bubbles: true }))); });
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { m1: { input: sel[0].elt }, m2: { input: sel[1].elt }, m3: { input: sel[2].elt } },
      reset, step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const list = (where, place) => PARTS.filter((k) => where[k] === place);
  const names = (keys) => keys.length ? keys.map((k) => __(k)).join(', ') : __('tyhja');

  p.draw = () => {
    const methods = sel.map((s) => s.value());
    const where = run(methods);
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    const k = narrow ? 600 / cw : 1;
    fh = narrow ? Math.round(13 * k) : 16;
    const H = narrow ? 760 : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    labels = [];
    p.background(...PAPER);
    if (narrow) {
      vessel(150, 20, 300, 270, where);
      lab('$\\text{' + __('astiassa') + '}$', 300, 318, INK);
      place('magneetti', 0, 330, 300, 215, where); place('suodatin', 300, 330, 300, 215, where);
      place('vastaanotin', 0, 545, 300, 215, where); place('ilma', 300, 545, 300, 215, where);
    } else {
      vessel(20, 60, 230, 270, where);
      lab('$\\text{' + __('astiassa') + '}$', 135, 360, INK);
      p.stroke(...EDGE); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 6]); p.line(262, 14, 262, 386); p.drawingContext.setLineDash([]);
      place('magneetti', 270, 0, 165, 200, where); place('suodatin', 435, 0, 165, 200, where);
      place('vastaanotin', 270, 200, 165, 200, where); place('ilma', 435, 200, 165, 200, where);
    }
    const state = { m1: methods[0], m2: methods[1], m3: methods[2], labels };
    PLACES.forEach((q) => { const l = list(where, q); state[q] = names(l); state['n_' + q] = l.length; });
    readout.html(PLACES.map((q) => '<strong>' + __(q === 'astia' ? 'astiassa' : 'paikka_' + q) + ':</strong> ' + state[q]).join('<br>'));
    window.simState = state;
  };

  function beakerShape(x, y, w, h) {
    p.noStroke(); p.fill(...GLASS); p.rect(x, y, w, h, 0, 0, 14, 14);
  }
  function outline(x, y, w, h) {
    p.noFill(); p.stroke(...INK); p.strokeWeight(3);
    p.beginShape(); p.vertex(x, y); p.vertex(x, y + h - 10); p.vertex(x + 10, y + h); p.vertex(x + w - 10, y + h); p.vertex(x + w, y + h - 10); p.vertex(x + w, y); p.endShape();
  }
  // deterministic scatter
  const rnd = (i, s) => { const v = Math.sin(i * 12.9898 + s * 78.233) * 43758.5453; return v - Math.floor(v); };

  // the solids and liquid that are in a box; keys: what it holds
  function fill(x, y, w, h, keys) {
    const water = keys.includes('vesi');
    if (water) {
      p.noStroke(); p.fill(...WATER); p.rect(x + 2, y + h * 0.3, w - 4, h * 0.7 - 2, 0, 0, 10, 10);
      p.stroke(...WATERD); p.strokeWeight(2); p.line(x + 2, y + h * 0.3, x + w - 2, y + h * 0.3);
    }
    if (keys.includes('hiekka')) {
      p.stroke(...GRAIN); p.strokeWeight(1.2); p.fill(...SAND);
      for (let i = 0; i < 46; i++) p.circle(x + 8 + rnd(i, 1) * (w - 16), y + h - 8 - rnd(i, 2) * h * 0.18, 9);
    }
    if (keys.includes('rauta')) {
      p.stroke(...IRON); p.strokeWeight(3.5);
      for (let i = 0; i < 30; i++) {
        const cx = x + 10 + rnd(i, 3) * (w - 20), cy = y + h - 8 - rnd(i, 4) * h * 0.22, a = rnd(i, 5) * Math.PI;
        p.line(cx - 5 * Math.cos(a), cy - 5 * Math.sin(a), cx + 5 * Math.cos(a), cy + 5 * Math.sin(a));
      }
    }
    if (keys.includes('suola')) {
      if (water) { p.stroke(...EDGE); p.strokeWeight(1); p.fill(...WHITE); for (let i = 0; i < 40; i++) p.circle(x + 10 + rnd(i, 6) * (w - 20), y + h * 0.34 + rnd(i, 7) * (h * 0.55), 7); }
      else {
        p.stroke(...EDGE); p.strokeWeight(1); p.fill(...WHITE);
        for (let i = 0; i < 40; i++) p.rect(x + 8 + rnd(i, 8) * (w - 22), y + h - 14 - rnd(i, 9) * h * 0.14, 8, 8);
      }
    }
  }

  function vessel(x, y, w, h, where) {
    beakerShape(x, y, w, h);
    fill(x, y, w, h, list(where, 'astia'));
    outline(x, y, w, h);
  }

  // one destination: a title and its picture
  function place(q, x, y, w, h, where) {
    const cx = x + w / 2, keys = list(where, q), top = y + 2.6 * fh, pw = Math.min(w * 0.62, 150), ph = h - 3.8 * fh;
    lab('$\\text{' + __('paikka_' + q) + '}$', cx, y + 1.5 * fh, INK);
    if (q === 'magneetti') {
      // a horseshoe magnet with the poles down; the iron hangs from the pole ends
      const bw = pw * 0.7, pb = top + 20 + ph * 0.7, mid = pb - ph * 0.35;
      p.stroke(...INK); p.strokeWeight(3); p.fill(...HOT);
      p.beginShape(); p.vertex(cx - bw / 2, pb); p.vertex(cx - bw / 2, mid);
      p.bezierVertex(cx - bw / 2, pb - ph * 1.0, cx + bw / 2, pb - ph * 1.0, cx + bw / 2, mid);
      p.vertex(cx + bw / 2, pb); p.vertex(cx + bw / 6, pb); p.vertex(cx + bw / 6, mid);
      p.bezierVertex(cx + bw / 6, pb - ph * 0.55, cx - bw / 6, pb - ph * 0.55, cx - bw / 6, mid);
      p.vertex(cx - bw / 6, pb); p.endShape(p.CLOSE);
      p.fill(...ALU); p.rect(cx - bw / 2, pb - 14, bw / 3, 14); p.rect(cx + bw / 6, pb - 14, bw / 3, 14);
      if (keys.includes('rauta')) {
        p.stroke(...IRON); p.strokeWeight(3.5);
        for (let i = 0; i < 18; i++) { const px = cx - bw / 2 + rnd(i, 10) * (bw / 3 - 6) + (i % 2 ? bw * 2 / 3 : 0), py = pb + 6 + rnd(i, 11) * 10; p.line(px, py, px + 6, py - 4); }
      }
    } else if (q === 'suodatin') {
      p.fill(...GLASS); p.stroke(...INK); p.strokeWeight(3);
      p.triangle(cx - pw / 2, top, cx + pw / 2, top, cx, top + ph * 0.75);
      p.line(cx, top + ph * 0.75, cx, top + ph);
      p.fill(...WHITE); p.strokeWeight(1.5);
      p.triangle(cx - pw / 2 + 10, top + 2, cx + pw / 2 - 10, top + 2, cx, top + ph * 0.6);
      if (keys.includes('hiekka')) { p.stroke(...GRAIN); p.strokeWeight(1.2); p.fill(...SAND); for (let i = 0; i < 22; i++) { const t = rnd(i, 12); p.circle(cx + (rnd(i, 13) - 0.5) * pw * 0.45 * (0.4 + t), top + ph * 0.42 - t * ph * 0.25, 9); } }
      if (keys.includes('rauta')) { p.stroke(...IRON); p.strokeWeight(3.5); for (let i = 0; i < 16; i++) { const px = cx + (rnd(i, 14) - 0.5) * pw * 0.45, py = top + ph * 0.3 + rnd(i, 15) * ph * 0.1; p.line(px - 4, py + 2, px + 4, py - 2); } }
    } else if (q === 'vastaanotin') {
      beakerShape(cx - pw / 2, top, pw, ph);
      fill(cx - pw / 2, top, pw, ph, keys);
      outline(cx - pw / 2, top, pw, ph);
    } else {
      p.noStroke(); p.fill(...ALU);
      [[-0.22, 0.55, 0.45], [0.05, 0.4, 0.55], [0.28, 0.58, 0.42]].forEach(([dx, dy, s]) => p.circle(cx + dx * pw, top + dy * ph, keys.includes('vesi') ? s * pw : 0));
      if (keys.includes('vesi')) {
        p.noFill(); p.stroke(...WATERD); p.strokeWeight(3);
        for (let j = -1; j <= 1; j++) { p.beginShape(); for (let t = 0; t <= 8; t++) p.vertex(cx + j * pw * 0.25 + 6 * Math.sin(t * 1.4), top + ph - t * ph * 0.07); p.endShape(); }
      }
    }
  }

  // every canvas text: its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(fh);
    const w = p.textWidth(s), x0 = Math.min(Math.max(x - w / 2, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * fh, x1: x0 + w, y1: y + 0.25 * fh });
  }
});
