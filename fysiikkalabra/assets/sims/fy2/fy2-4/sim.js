// fy2-4 Hyötysuhde: one device drawn as an energy-flow (Sankey) arrow split into useful power and losses.
// Model: the device has a constant efficiency eta (a typical, rounded value per device type, not a measurement of one
// particular device). Of the power P_o taken in, P_a = eta P_o is useful and P_h = P_o − P_a ends up mostly as heat;
// over a time t the energies are E = P t, so E_a / E_o = P_a / P_o = eta. The arrow's thickness is drawn to scale:
// the input arrow is always 100 px thick, the useful arrow eta · 100 px and the loss arrow (1 − eta) · 100 px.
// Colour carries meaning: warm grey = energy taken in, green = useful, orange = losses (heat); the same in the picture,
// the readout and the legend line. The chevrons moving along the arrows show the direction of the flow only, and the
// small motions in the device pictures (pistons, the key on the shaft, bubbles) are decoration; the speed select changes
// the pace of that motion and nothing else. Every canvas text goes through lab(), which pushes its ink
// box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  // typical efficiencies (rounded), slider range of the input power in W, form of the input and of the useful energy
  const DEV = {
    lamppu:   { eta: 0.05, lo: 10,    hi: 100,    step: 5,    def: 60,    inn: 'sahko',    out: 'valo',   loss: 'lampo' },
    ledi:     { eta: 0.30, lo: 2,     hi: 40,     step: 1,    def: 10,    inn: 'sahko',    out: 'valo',   loss: 'lampo' },
    keitin:   { eta: 0.90, lo: 500,   hi: 3000,   step: 100,  def: 2000,  inn: 'sahko',    out: 'vesi',   loss: 'lampo' },
    moottori: { eta: 0.90, lo: 100,   hi: 5000,   step: 100,  def: 1000,  inn: 'sahko',    out: 'liike',  loss: 'lampo' },
    auto:     { eta: 0.25, lo: 10000, hi: 100000, step: 5000, def: 60000, inn: 'bensiini', out: 'liike',  loss: 'lampo' },
    paneeli:  { eta: 0.20, lo: 100,   hi: 2000,   step: 100,  def: 1000,  inn: 'valo',     out: 'sahko',  loss: 'lampo_ym' },
  };
  const ORDER = ['lamppu', 'ledi', 'keitin', 'moottori', 'auto', 'paneeli'];
  const T_DEF = 10;
  const COL = { inA: [227, 220, 203], inB: [201, 194, 178], okA: [178, 242, 187], okB: [43, 138, 62], lossA: [255, 192, 120], lossB: [232, 89, 12], ink: [31, 41, 51] };
  const H = 100, XI = 24, XB0 = 170, XB1 = 270, XEND = 540, XTIP = 574, YT = 105, YL = 250;   // geometry (canvas units)
  let selDev, slPo, slT, selSp, lPo, lT, readout, k = 1, labels = [], phase = 0;

  // --- the physics: the split of the power and of the energy over the time t ---
  const split = (dev, Po, t) => {
    const Pa = dev.eta * Po, Ph = Po - Pa, Eo = Po * t;
    return { Pa, Ph, Eo, Ea: dev.eta * Eo, Eh: Eo - dev.eta * Eo };
  };

  const setRange = (dev) => {
    slPo.elt.min = dev.lo; slPo.elt.max = dev.hi; slPo.elt.step = dev.step; slPo.value(dev.def);
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const ld = p.createElement('label').parent(controls); p.createSpan(__('laite')).parent(ld); selDev = p.createSelect().parent(ld);
    for (const key of ORDER) selDev.option(__('laite_' + key), key);
    const lp = p.createElement('label').parent(controls); lPo = p.createSpan('').parent(lp); slPo = p.createSlider(0, 1, 0, 1).parent(lp);
    const lt = p.createElement('label').parent(controls); lT = p.createSpan('').parent(lt); slT = p.createSlider(1, 600, T_DEF, 1).parent(lt);
    const ls = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(ls); selSp = p.createSelect().parent(ls);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) selSp.option(txt, v);
    selSp.selected('1');                                                  // pace of the flow stripes only
    for (const e of [selDev.elt]) { const f = () => setRange(DEV[selDev.value()]); e.addEventListener('input', f); e.addEventListener('change', f); }
    p.createP(__('nuolet')).parent('sim-root').class('note');
    p.textFont('Arial');
    setRange(DEV.lamppu);
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { laite: { input: selDev.elt, unit: '' }, Po: { input: slPo.elt, unit: 'W' }, t: { input: slT.elt, unit: 's' } },
      reset: () => { selDev.selected('lamppu'); selSp.selected('1'); setRange(DEV.lamppu); slT.value(T_DEF); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const key = selDev.value(), dev = DEV[key], speed = Number(selSp.value());
    const Po = Number(slPo.value()), t = Number(slT.value()), r = split(dev, Po, t);
    phase = (phase + Math.min(p.deltaTime, 100) / 1000 * speed * 60) % 36;
    lPo.html(__('otettu_teho', { P: fP(Po) }));
    lT.html(__('aika', { t: sig(t) }));
    readout.html(__('hyotysuhde', { eta: sig(dev.eta * 100) }) +
      '<br>' + __('tehot', { po: fP(Po), pa: fP(r.Pa), ph: fP(r.Ph) }) +
      '<br>' + __('energiat', { t: sig(t), eo: fE(r.Eo), ea: fE(r.Ea), eh: fE(r.Eh) }));
    window.simState = { laite: key, Po, t, eta: dev.eta, Pa: r.Pa, Ph: r.Ph, Eo: r.Eo, Ea: r.Ea, Eh: r.Eh,
      etaP: r.Pa / Po * 100, etaE: r.Ea / r.Eo * 100, nopeus: speed, labels: null };

    k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const fh = Math.round(Math.max(20, 14 * k));                       // 20 canvas px or more: about 18 px on a wide screen, 14 px on a phone
    labels = [];
    picture(dev, key, Po, r, fh);
    window.simState.labels = labels;
  };

  // --- the picture: three arrows to scale, the device between them, labels ---
  function picture(dev, key, Po, r, fh) {
    const c = p.drawingContext, Ta = H * dev.eta, Th = H - Ta;
    const ok = `M${XB1},${YT} L${XEND},${YT} L${XEND},${YT - 9} L${XTIP},${YT + Ta / 2} L${XEND},${YT + Ta + 9} L${XEND},${YT + Ta} L${XB1},${YT + Ta} Z`;
    const loss = `M${XB1},${YT + Ta} C${XB1 + 70},${YT + Ta} ${XB1 + 70},${YL} ${XB1 + 140},${YL} L${XEND},${YL} L${XEND},${YL - 9} L${XTIP},${YL + Th / 2} ` +
                 `L${XEND},${YL + Th + 9} L${XEND},${YL + Th} L${XB1 + 140},${YL + Th} C${XB1 + 70},${YL + Th} ${XB1 + 70},${YT + H} ${XB1},${YT + H} Z`;
    const inn = `M${XI},${YT} L${XB0 - 22},${YT} L${XB0 - 22},${YT - 9} L${XB0},${YT + H / 2} L${XB0 - 22},${YT + H + 9} L${XB0 - 22},${YT + H} L${XI},${YT + H} Z`;
    // the mid-line of each arrow at x (the loss arrow bends down over 140 px), for the flow marks
    const bend = (x) => { const s = Math.min(1, Math.max(0, (x - XB1) / 140)); return s * s * (3 - 2 * s); };
    const A = [
      { d: inn, x0: XI, x1: XB0, a: COL.inA, b: COL.inB, T: H, mid: () => YT + H / 2 },
      { d: ok, x0: XB1, x1: XTIP, a: COL.okA, b: COL.okB, T: Ta, mid: () => YT + Ta / 2 },
      { d: loss, x0: XB1, x1: XTIP, a: COL.lossA, b: COL.lossB, T: Th, mid: (x) => YT + Ta + Th / 2 + (YL - YT - Ta) * bend(x) },
    ];
    c.fillStyle = lg(0, 0, 0, 400, [[0, '#fcfcfd'], [1, '#f1f3f6']]); c.fillRect(0, 0, 600, 400);     // the card: a soft light from above
    for (const q of A) {                                                  // soft shadows under the arrows, light from the upper left
      const P = new Path2D(q.d);
      for (const [dx, dy, al] of [[1.5, 3, 0.07], [3, 6, 0.05]]) { c.save(); c.translate(dx, dy); c.fillStyle = `rgba(31,41,51,${al})`; c.fill(P); c.restore(); }
    }
    for (const q of A) arrowFill(q);
    // the marks that show the direction of the flow: chevrons moving along each arrow, clipped to it
    for (const q of A) {
      const P = new Path2D(q.d), h = q.T / 2 + 60, d = Math.min(13, 3 + q.T * 0.14);
      c.save(); c.clip(P); c.strokeStyle = 'rgba(255,255,255,0.36)'; c.lineWidth = 8; c.lineJoin = 'miter'; c.lineCap = 'butt';
      for (let x = q.x0 - 36 + phase; x < q.x1 + 20; x += 36) {
        const y = q.mid(x - d / 2), sl = d / Math.max(4, q.T / 2);       // the same slant whatever the arrow's thickness
        c.beginPath(); c.moveTo(x - sl * h, y - h); c.lineTo(x, y); c.lineTo(x - sl * h, y + h); c.stroke();
      }
      c.restore();
    }
    for (const q of A) { c.save(); c.strokeStyle = 'rgba(31,41,51,0.55)'; c.lineWidth = 1.5; c.lineJoin = 'round'; c.stroke(new Path2D(q.d)); c.restore(); }

    // the device: a box with its picture
    for (const [dx, dy, al] of [[1.5, 3, 0.08], [3, 6, 0.06], [5, 10, 0.04]]) { p.noStroke(); p.fill(31, 41, 51, al * 255); p.rect(XB0 + dx, 85 + dy, XB1 - XB0, 140, 10); }
    c.save(); c.fillStyle = lg(0, 85, 0, 225, [[0, '#ffffff'], [0.6, '#fbfcfd'], [1, '#eef1f5']]);
    c.beginPath(); c.roundRect(XB0, 85, XB1 - XB0, 140, 10); c.fill(); c.restore();
    p.noFill(); p.stroke(...COL.ink); p.strokeWeight(2); p.rect(XB0, 85, XB1 - XB0, 140, 10);
    icon(key, 220, 155);

    // labels: name, input, useful, losses, efficiency
    lab(`$\\text{${__('laite_' + key)}}$`, 220, 38, 'c', fh);
    const poTex = `$P_\\text{o} = ${fP(Po)}$`; p.textSize(fh);          // on a phone the label is wider than the room left of the device: it then stands above it
    lab(poTex, XI, p.textWidth(poTex) > XB0 - XI - 6 ? 75 : 90, 'l', fh);
    lab(`$\\text{${__('sisaan_' + dev.inn)}}$`, XI, YT + H + 26, 'l', fh);
    lab(`$P_\\text{a} = ${fP(r.Pa)}\\ (\\text{${__('ulos_' + dev.out)}})$`, XTIP, YT - 30, 'r', fh, COL.okB);
    lab(`$P_\\text{h} = ${fP(r.Ph)}\\ (\\text{${__(dev.loss)}})$`, 395, YL + Th + 34, 'c', fh, [190, 66, 8]);
    lab(`$\\eta = ${sig(dev.eta * 100)}\\,\\%$`, 200, 270, 'c', fh);
  }

  // canvas gradients: linear and radial, stops as [offset, css colour]
  function lg(x0, y0, x1, y1, stops) { const g = p.drawingContext.createLinearGradient(x0, y0, x1, y1); for (const [o, s] of stops) g.addColorStop(o, s); return g; }
  function rg(x, y, r0, r1, stops) { const g = p.drawingContext.createRadialGradient(x, y, r0, x, y, r1); for (const [o, s] of stops) g.addColorStop(o, s); return g; }

  // a filled arrow with its horizontal gradient (the colour carries the meaning), a light rim and a shaded lower edge,
  // both scaled down on a thin arrow; no outline yet (it is drawn after the flow marks)
  function arrowFill(q) {
    const c = p.drawingContext, P = new Path2D(q.d), f = Math.min(1, q.T / 40);
    c.save(); c.fillStyle = lg(q.x0, 0, q.x1, 0, [[0, `rgb(${q.a.join(',')})`], [1, `rgb(${q.b.join(',')})`]]); c.fill(P);
    c.clip(P); c.lineJoin = 'round';
    c.strokeStyle = `rgba(255,255,255,${0.3 * f})`; c.lineWidth = 12 * f; c.stroke(P);              // light rim inside the edge
    c.translate(0, -5 * f); c.strokeStyle = `rgba(31,41,51,${0.11 * f})`; c.lineWidth = 9 * f; c.stroke(P);   // shade along the lower edge
    c.restore();
  }

  // --- the six device pictures (about 70 px, centred on cx, cy); light from the upper left ---
  const METAL = [[0, '#e3e8ee'], [0.45, '#c4ccd4'], [1, '#9aa5b1']], DARK = [[0, '#8a939c'], [0.5, '#6c757d'], [1, '#555d65']];
  function icon(key, cx, cy) {
    const c = p.drawingContext, a = phase / 36 * p.TWO_PI;
    p.strokeJoin(p.ROUND);
    c.save();                                                           // contact shadow under the device
    c.translate(cx, cy + 44); c.scale(1, 0.22); c.beginPath(); c.arc(0, 0, 34, 0, p.TWO_PI); c.fillStyle = rg(0, 0, 0, 34, [[0, 'rgba(31,41,51,0.2)'], [1, 'rgba(31,41,51,0)']]); c.fill(); c.restore();
    if (key === 'lamppu' || key === 'ledi') {
      const warm = key === 'lamppu', by = cy - 12;
      c.fillStyle = rg(cx, by, 18, 46, warm ? [[0, 'rgba(255,200,90,0.5)'], [1, 'rgba(255,200,90,0)']] : [[0, 'rgba(255,240,170,0.55)'], [1, 'rgba(255,240,170,0)']]);
      c.beginPath(); c.arc(cx, by, 46, 0, p.TWO_PI); c.fill();                                       // the light around the bulb
      c.fillStyle = rg(cx - 6, by - 8, 2, 30, warm ? [[0, '#fffdf3'], [0.55, '#fdf3d4'], [1, '#e6eef4']] : [[0, '#ffffff'], [0.6, '#fbf8e2'], [1, '#e3ecf3']]);
      p.stroke(...COL.ink); p.strokeWeight(2); p.circle(cx, by, 52);
      if (warm) {                                                         // glowing filament on its two supports
        p.stroke(108, 117, 125); p.strokeWeight(1.2); p.line(cx - 12, by - 2, cx - 6, cy + 14); p.line(cx + 12, by - 2, cx + 6, cy + 14);
        const fil = () => { p.beginShape(); for (let i = 0; i <= 6; i++) p.vertex(cx - 12 + i * 4, cy - 14 + (i % 2 ? 7 : -7)); p.endShape(); };
        p.noFill(); p.stroke(255, 170, 60, 90); p.strokeWeight(7); fil();
        p.stroke(232, 89, 12); p.strokeWeight(2.5); fil();
        p.stroke(255, 226, 150); p.strokeWeight(0.9); fil();
      } else {                                                          // three LED chips on a plate
        p.stroke(...COL.ink); p.strokeWeight(1.2); p.fill(226, 232, 238); p.rect(cx - 22, cy - 11, 44, 5, 2);
        for (const dx of [-14, 0, 14]) {
          p.noStroke(); p.fill(255, 236, 150, 120); p.circle(cx + dx, cy - 15, 19);
          p.stroke(...COL.ink); p.strokeWeight(1.5); c.fillStyle = lg(0, cy - 20, 0, cy - 8, [[0, '#fff3b8'], [1, '#ffd45e']]); p.rect(cx + dx - 5, cy - 20, 10, 12, 2);
          p.noStroke(); p.fill(255, 255, 255, 220); p.rect(cx + dx - 3, cy - 18, 3, 4, 1);
        }
      }
      p.noFill(); p.stroke(255, 255, 255, 230); p.strokeWeight(2.2); p.arc(cx, by, 40, 40, p.PI + 0.35, p.PI + 1.25);   // glint on the glass
      p.stroke(...COL.ink); p.strokeWeight(2); p.fill(196, 204, 212); c.fillStyle = lg(cx - 13, 0, cx + 13, 0, METAL); p.rect(cx - 13, cy + 14, 26, 22, 3);
      p.strokeWeight(1.5); p.line(cx - 13, cy + 22, cx + 13, cy + 22); p.line(cx - 13, cy + 29, cx + 13, cy + 29);
      p.noStroke(); p.fill(255, 255, 255, 150); p.rect(cx - 9, cy + 16, 3, 18, 1);
    } else if (key === 'keitin') {                                      // kettle with a spout, a handle and a water window
      p.stroke(...COL.ink); p.strokeWeight(2); p.fill(73, 80, 87); p.rect(cx - 25, cy + 25, 50, 6, 2);       // base plate
      c.fillStyle = lg(cx - 22, 0, cx + 22, 0, METAL);
      p.triangle(cx - 22, cy - 14, cx - 36, cy - 24, cx - 20, cy - 4);
      p.quad(cx - 22, cy + 26, cx + 22, cy + 26, cx + 17, cy - 22, cx - 17, cy - 22);
      p.noFill(); p.strokeWeight(5.5); p.arc(cx + 20, cy + 2, 26, 36, -p.HALF_PI, p.HALF_PI);
      p.stroke(134, 142, 150); p.strokeWeight(2); p.arc(cx + 20, cy + 2, 26, 36, -p.HALF_PI, p.HALF_PI);     // handle: dark with a lighter core
      p.noStroke(); p.fill(255, 255, 255, 150); p.quad(cx - 15, cy - 19, cx - 11, cy - 19, cx - 14, cy + 23, cx - 19, cy + 23);   // glint on the steel
      p.stroke(...COL.ink); p.strokeWeight(1.3); p.fill(238, 245, 249); p.rect(cx - 2, cy - 14, 10, 34, 4);  // water window
      c.save(); c.beginPath(); c.roundRect(cx - 2, cy - 14, 10, 34, 4); c.clip();
      p.noStroke(); c.fillStyle = lg(0, cy - 6, 0, cy + 20, [[0, '#a9d1f0'], [1, '#5b9bd5']]); p.rect(cx - 2, cy - 6, 10, 26);
      p.fill(255, 255, 255, 210);
      for (const [dx, j] of [[1, 0], [5, 0.5]]) { const u = (phase / 36 + j) % 1; p.circle(cx + dx, cy + 18 - u * 22, 2.4); }   // bubbles in the warming water
      c.restore();
      p.stroke(...COL.ink); p.strokeWeight(1.5); c.fillStyle = lg(0, cy - 30, 0, cy - 22, [[0, '#cfe4f5'], [1, '#8fbfe6']]); p.rect(cx - 12, cy - 30, 24, 8, 3);
    } else if (key === 'moottori') {                                    // electric motor: housing, windings, shaft with a turning key
      p.stroke(...COL.ink); p.strokeWeight(2); p.fill(73, 80, 87); p.rect(cx - 30, cy + 24, 12, 6, 1); p.rect(cx + 2, cy + 24, 12, 6, 1);   // feet
      c.fillStyle = lg(0, cy - 4, 0, cy + 4, METAL); p.rect(cx + 20, cy - 4, 22, 8);
      c.fillStyle = lg(0, cy - 24, 0, cy + 24, DARK); p.rect(cx - 36, cy - 24, 56, 48, 6);
      p.strokeWeight(1.5); c.fillStyle = lg(0, cy - 31, 0, cy - 24, METAL); p.rect(cx - 20, cy - 31, 20, 7, 2);                             // terminal box
      for (const dy of [-14, -4, 6]) { c.fillStyle = lg(0, cy + dy, 0, cy + dy + 6, [[0, '#e0965a'], [0.5, '#b8622d'], [1, '#8f4a20']]); p.rect(cx - 30, cy + dy, 44, 6, 2); }
      p.noStroke(); p.fill(255, 255, 255, 60); p.rect(cx - 33, cy - 21, 50, 4, 2);
      p.fill(255, 255, 255, 170); p.rect(cx + 21, cy - 3, 20, 1.6);
      const ky = Math.sin(a), vis = Math.cos(a);                        // the key on the shaft goes round: seen only on the near side
      if (vis > 0) { p.stroke(31, 41, 51, 255 * Math.min(1, vis * 2.5)); p.strokeWeight(1.8); p.line(cx + 25, cy + 3 * ky, cx + 38, cy + 3 * ky); }
    } else if (key === 'auto') {                                        // engine block with three cylinders, the pistons going
      p.stroke(...COL.ink); p.strokeWeight(2);
      for (const [i, dx] of [[0, -24], [1, -6], [2, 12]]) {
        const off = 4 * (1 - Math.cos(a + i * p.TWO_PI / 3));           // piston 0…8 px below its top position
        p.stroke(...COL.ink); p.strokeWeight(2); c.fillStyle = lg(cx + dx, 0, cx + dx + 14, 0, [[0, '#eef1f5'], [1, '#c4ccd4']]); p.rect(cx + dx, cy - 26, 14, 22, 2);
        p.noStroke(); p.fill(255, 140, 40, 235 - 22 * off); p.rect(cx + dx + 2, cy - 24, 10, 2 + off, 1);                 // hot gas over the piston
        p.stroke(73, 80, 87); p.strokeWeight(2); p.line(cx + dx + 7, cy - 16 + off, cx + dx + 7, cy - 5);                 // connecting rod
        p.stroke(...COL.ink); p.strokeWeight(1.3); c.fillStyle = lg(0, cy - 22 + off, 0, cy - 16 + off, METAL); p.rect(cx + dx + 2, cy - 22 + off, 10, 6, 1);
      }
      p.stroke(...COL.ink); p.strokeWeight(2); c.fillStyle = lg(0, cy - 6, 0, cy + 26, DARK); p.rect(cx - 34, cy - 6, 68, 32, 4);
      p.noStroke(); p.fill(255, 255, 255, 60); p.rect(cx - 31, cy - 3, 62, 4, 2);
      p.stroke(...COL.ink); p.strokeWeight(1.5); c.fillStyle = rg(cx + 18, cy + 8, 1, 10, [[0, '#eef1f5'], [1, '#aab3bd']]); p.circle(cx + 20, cy + 10, 18);   // crank pulley
      p.strokeWeight(1.8); p.line(cx + 20, cy + 10, cx + 20 + 7 * Math.cos(a), cy + 10 + 7 * Math.sin(a)); p.fill(...COL.ink); p.noStroke(); p.circle(cx + 20, cy + 10, 4);
      p.fill(52, 58, 64); for (const dx of [-28, -14]) p.circle(cx + dx, cy + 19, 3.5);                                    // bolts
    } else {                                                            // solar panel on a stand
      p.stroke(...COL.ink); p.strokeWeight(2.5); p.line(cx, cy + 14, cx, cy + 30); p.line(cx - 14, cy + 30, cx + 14, cy + 30);
      const quad = () => { c.beginPath(); c.moveTo(cx - 30, cy + 14); c.lineTo(cx + 30, cy + 14); c.lineTo(cx + 40, cy - 22); c.lineTo(cx - 20, cy - 22); c.closePath(); };
      c.fillStyle = lg(cx - 30, cy - 22, cx + 40, cy + 14, [[0, '#3f86cf'], [0.5, '#1c5fa8'], [1, '#174e8c']]); quad(); c.fill();
      c.save(); quad(); c.clip(); c.fillStyle = 'rgba(255,255,255,0.22)';                                              // sheen across the glass
      c.beginPath(); c.moveTo(cx - 14, cy - 24); c.lineTo(cx - 2, cy - 24); c.lineTo(cx - 20, cy + 16); c.lineTo(cx - 32, cy + 16); c.closePath(); c.fill(); c.restore();
      p.stroke(255, 255, 255, 235); p.strokeWeight(1.2);
      for (let i = 1; i < 4; i++) p.line(cx - 30 + i * 15, cy + 14, cx - 20 + i * 15, cy - 22);
      p.line(cx - 25, cy - 4, cx + 35, cy - 4);
      p.noFill(); p.stroke(...COL.ink); p.strokeWeight(2); p.quad(cx - 30, cy + 14, cx + 30, cy + 14, cx + 40, cy - 22, cx - 20, cy - 22);
    }
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || [35, 35, 35])); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }

  // numbers inside LaTeX: three significant figures with the page language's decimal sign (lang "format.decimal": {,} in
  // Finnish, . in English); powers and energies with a fitting unit
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const sig = (x) => String(parseFloat(Number(x).toPrecision(3))).replace('.', DEC);
  const fP = (w) => (w >= 1000 ? `${sig(w / 1000)}\\,\\text{kW}` : `${sig(w)}\\,\\text{W}`);
  const fE = (j) => (j >= 1e6 ? `${sig(j / 1e6)}\\,\\text{MJ}` : j >= 1000 ? `${sig(j / 1000)}\\,\\text{kJ}` : `${sig(j)}\\,\\text{J}`);
});
