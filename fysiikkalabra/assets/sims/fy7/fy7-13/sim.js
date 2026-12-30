// fy7-13 Valon interferenssi ja diffraktio: a laser shines perpendicularly through a grating of N lines per millimetre
// (slider 100–1000) onto a screen at distance L (slider 0,50–2,00 m) that is perpendicular to the beam; the wavelength
// λ (slider 400–700 nm) sets the light's colour. Seen from above, to scale (160 px per metre in both directions): the
// screen is 1,80 m wide (±0,90 m). Model: d = 1 mm : N, maxima where d sin θ = k λ (θ from the beam's direction, the
// central maximum), k = 0, ±1, … while k λ < d; on the screen x = L tan θ. Maxima that would land beyond the screen's
// edge are drawn as faint rays only. The brightness of the higher orders is an illustration, not computed.
// Two slits (width b, separation d) and one slit (width b) are the other choices: the far-field intensity
// I(θ) = sinc²(π b sin θ / λ) [ × cos²(π d sin θ / λ) for two slits ], θ = atan(x / L), is computed and drawn as the
// screen's light and as a curve beside it. The picture is then 130 px per metre, to make room for the curve.
// Static: drawn again on every frame, no animation. Every canvas text goes through lab().
new p5((p) => {
  const ROOM = [31, 41, 51], PAPER = [246, 241, 230], MUTEDC = [150, 158, 168], SCREEN = [227, 220, 203];
  const SLIDE = [196, 204, 212], LASER = [108, 117, 125];
  const YC = 200, HALF = 0.9;                                  // beam axis, screen half-width (m)
  let XG = 128, S = 160, YT = YC - HALF * S, YB = YC + HALF * S;   // grating or slits, px per metre (per mode)
  const GX = 440, GW = 140;                                    // the intensity curve beside the screen (slit modes)
  let slN, slW, slL, slD, slB, selR, lN, lW, lL, lD, lB, readout, labels = [];

  const deg = (r) => r * 180 / Math.PI;
  const state = () => {
    const N = Number(slN.value()), lambda = Number(slW.value()), L = Number(slL.value());
    const d = 1000 / N;                                           // µm
    const lam = lambda / 1000;                                    // µm
    let kmax = Math.floor(d / lam); if (kmax * lam >= d) kmax -= 1;
    const orders = [];
    for (let k = 0; k <= kmax; k++) {
      const th = Math.asin(k * lam / d), x = L * Math.tan(th);    // x in metres
      orders.push({ k, th, x, on: x <= HALF + 1e-9 });
    }
    const onScreen = orders.reduce((n, o) => n + (o.on ? (o.k === 0 ? 1 : 2) : 0), 0);
    const raot = selR.value();
    if (raot === 'hila') return { raot, N, lambda, L, d, kmax, count: 2 * kmax + 1, onScreen, orders };
    // two slits or one: the same directions d sin θ = k λ (d = the slits' separation), the slit's width b in µm
    const ds = Number(slD.value()), b = Number(slB.value());
    const ko = [0, 1, 2].map((k) => { const th = Math.asin(k * lam / ds); return { k, th, x: L * Math.tan(th), on: L * Math.tan(th) <= HALF + 1e-9 }; });
    return { raot, N, lambda, L, d: ds, b, orders: ko };
  };
  // relative intensity at screen position x (m)
  function intensity(s, x) {
    const sin = x / Math.hypot(x, s.L), lam = s.lambda / 1000;
    const beta = Math.PI * s.b * sin / lam, env = Math.abs(beta) < 1e-9 ? 1 : (Math.sin(beta) / beta) ** 2;
    return s.raot === 'kaksi' ? env * Math.cos(Math.PI * s.d * sin / lam) ** 2 : env;
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l0 = p.createElement('label').parent(controls); p.createSpan(__('raot')).parent(l0); selR = p.createSelect().parent(l0);
    selR.option(__('hila'), 'hila'); selR.option(__('kaksi'), 'kaksi'); selR.option(__('yksi'), 'yksi'); selR.selected('hila');
    selR.elt.addEventListener('change', () => p.redraw());
    const l1 = p.createElement('label').parent(controls); lN = p.createSpan('').parent(l1); slN = p.createSlider(100, 1000, 300, 50).parent(l1);
    const l2 = p.createElement('label').parent(controls); lW = p.createSpan('').parent(l2); slW = p.createSlider(400, 700, 650, 1).parent(l2);
    const l3 = p.createElement('label').parent(controls); lL = p.createSpan('').parent(l3); slL = p.createSlider(0.5, 2, 1, 0.05).parent(l3);
    const l4 = p.createElement('label').parent(controls); lD = p.createSpan('').parent(l4); slD = p.createSlider(9, 20, 10, 1).parent(l4);
    const l5 = p.createElement('label').parent(controls); lB = p.createSpan('').parent(l5); slB = p.createSlider(1, 4, 2, 0.5).parent(l5);
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { raot: { input: selR.elt, unit: '' }, N: { input: slN.elt, unit: '1/mm' }, lambda: { input: slW.elt, unit: 'nm' },
        L: { input: slL.elt, unit: 'm' }, d: { input: slD.elt, unit: 'µm' }, b: { input: slB.elt, unit: 'µm' } },
      reset: () => { selR.selected('hila'); slN.value(300); slW.value(650); slL.value(1); slD.value(10); slB.value(2); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const s = state();
    const grating = s.raot === 'hila', single = s.raot === 'yksi';
    lN.html(__('N', { n: s.N })); lW.html(__('lambda', { l: s.lambda })); lL.html(__('L', { L: tx(s.L, 2) }));
    lD.html(__('d', { d: s.d })); lB.html(__('b', { b: tx(s.b || Number(slB.value()), 1) }));
    lN.elt.closest('label').style.display = grating ? '' : 'none';
    lD.elt.closest('label').style.display = s.raot === 'kaksi' ? '' : 'none';
    lB.elt.closest('label').style.display = grating ? 'none' : '';
    const o1 = s.orders[1], o2 = s.orders[2];
    const xMin1 = single && s.lambda / 1000 < s.b ? s.L * Math.tan(Math.asin(s.lambda / 1000 / s.b)) : null;   // the first dark spot, m
    let r = '';
    if (!single) {
      r = grating ? __('r_d', { d: tx(s.d, 3) }) + '<br>' : '';
      r += __('r_1', { t: tx(deg(o1.th), 2), x: tx(o1.x * 100, 1) }) + (o1.on ? '' : __('r_off'));
      r += '<br>' + (o2 ? __('r_2', { t: tx(deg(o2.th), 2), x: tx(o2.x * 100, 1) }) + (o2.on ? '' : __('r_off')) : __('r_2_none'));
      if (grating) r += '<br>' + __('r_count', { c: s.count, km: s.kmax, s: s.onScreen });
    }
    if (xMin1 !== null) r = __('r_min1', { x: tx(xMin1 * 100, 1) }) + (xMin1 <= HALF + 1e-9 ? '' : __('r_off'));
    readout.elt.style.display = r ? '' : 'none';
    readout.html(r);
    const cw = document.getElementById('sim-root').clientWidth || 600, k = Math.max(1, 600 / cw);
    const fh = Math.round((k > 1.2 ? 14 : 13) * k), H = k > 1.2 ? 450 : 400;
    if (p.__H !== H) { p.__H = H; p.resizeCanvas(600, H); setTimeout(() => p.redraw(), 0); return; }
    labels = [];
    p.background(...ROOM);
    { const c = p.drawingContext; c.save(); const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgb(31,41,51)'); g.addColorStop(1, 'rgb(44,54,66)'); c.fillStyle = g; c.fillRect(0, 0, 600, H);   // the darkened room, darker towards its corners
      const vg = c.createRadialGradient(300, H / 2, 130, 300, H / 2, 430); vg.addColorStop(0, 'rgba(10,14,20,0)'); vg.addColorStop(1, 'rgba(10,14,20,0.5)'); c.fillStyle = vg; c.fillRect(0, 0, 600, H); c.restore(); }
    scene(s, fh);
    // in the slit modes the grating's readings are null; the experiments lock the grating (inquiry.json)
    window.simState = grating ? {
      raot: s.raot, N: s.N, lambda: s.lambda, L: s.L, d: s.d, kmax: s.kmax, count: s.count, onScreen: s.onScreen,
      theta1: deg(o1.th), x1: o1.x * 100, sin1: Math.sin(o1.th),
      theta2: o2 ? deg(o2.th) : null, x2: o2 ? o2.x * 100 : null, labels,
    } : {
      raot: s.raot, N: s.N, lambda: s.lambda, L: s.L, d: s.raot === 'kaksi' ? s.d : null, b: s.b,
      kmax: null, count: null, onScreen: null, theta1: null, x1: null, sin1: null, theta2: null, x2: null,
      xOrder1: s.raot === 'kaksi' ? o1.x * 100 : null, xMin1: s.lambda / 1000 < s.b ? s.L * Math.tan(Math.asin(s.lambda / 1000 / s.b)) * 100 : null,   // the readout shows it in the single-slit mode
      labels,
    };
  };

  function scene(s, fh) {
    const slits = s.raot !== 'hila';
    XG = slits ? 100 : 128; S = slits ? 130 : 160; YT = YC - HALF * S; YB = YC + HALF * S;
    const XS = XG + s.L * S, col = wlColour(s.lambda);
    // the screen with its scale (x upward positive, cm)
    const c = p.drawingContext; c.save(); const sg = c.createLinearGradient(XS, 0, XS + 8, 0); sg.addColorStop(0, 'rgb(246,241,230)'); sg.addColorStop(1, 'rgb(196,188,170)');   // the screen: lit on the grating's side
    c.fillStyle = 'rgba(0,0,0,0.3)'; c.fillRect(XS + 2, YT + 3, 8, YB - YT); c.fillStyle = sg; c.fillRect(XS, YT, 8, YB - YT); c.restore();
    for (let c = -90; c <= 90; c += 10) {
      const y = YC - c / 100 * S, long = c % 30 === 0;
      p.stroke(...PAPER); p.strokeWeight(1.5);   // inside the loop: lab() below turns the stroke off
      p.line(XS + 8, y, XS + 8 + (long ? 10 : 5), y);
      if (long && (fh < 20 || c % 60 === 0)) lab(`$${c}$`, XS + 24, y + fh * 0.35, 'l', fh, PAPER);
    }
    lab('$x\\ (\\text{cm})$', XS + 24, YT - 14, 'l', fh, PAPER);
    lab(`$\\text{${__('varjostin')}}$`, XS - 6, YT - 14, 'r', fh, PAPER);
    // the laser and its beam up to the grating
    c.save(); const lg = c.createLinearGradient(0, YC - 11, 0, YC + 11);                         // the laser: a turned metal tube
    lg.addColorStop(0, 'rgb(150,158,166)'); lg.addColorStop(0.3, 'rgb(196,204,212)'); lg.addColorStop(0.55, `rgb(${LASER.join(',')})`); lg.addColorStop(1, 'rgb(66,74,82)');
    c.fillStyle = lg; c.strokeStyle = `rgb(${PAPER.join(',')})`; c.lineWidth = 2; c.beginPath(); c.roundRect(24, YC - 11, 66, 22, 4); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(20,26,32,0.5)'; c.lineWidth = 1; for (const xx of [36, 76]) { c.beginPath(); c.moveTo(xx, YC - 10); c.lineTo(xx, YC + 10); c.stroke(); } c.restore();
    p.noStroke(); p.fill(...col); p.rect(88, YC - 4, 4, 8); p.fill(255, 255, 255, 170); p.rect(88, YC - 1.2, 4, 2.4);
    lab(`$\\text{${__('laser')}}$`, 57, YC + 11 + fh * 1.0, 'c', fh, PAPER);
    beam(92, YC, XG, YC, 255, 3, col);
    if (slits) pattern(s, XS, col, fh);
    // the rays of every order, the spots on the screen
    (slits ? [] : s.orders).forEach((o) => {
      [1, -1].forEach((sg) => {
        if (o.k === 0 && sg < 0) return;
        const a = o.k === 0 ? 255 : Math.max(90, 220 - 40 * o.k);
        if (o.on) {
          const y = YC - sg * o.x * S;
          beam(XG, YC, XS, y, a, o.k === 0 ? 3 : 2, col);
          spot(XS + 2, y, col, o.k);
        } else {                                                 // beyond the screen: to the canvas's edge, faint
          const yEdge = sg > 0 ? 14 : (p.__H || 400) - 14, len = Math.abs(yEdge - YC) / Math.sin(o.th);
          const xEnd = Math.min(XS, XG + len * Math.cos(o.th));
          beam(XG, YC, xEnd, YC - sg * (xEnd - XG) * Math.tan(o.th), 70, 1.5, col);
        }
      });
    });
    // the grating: a slide in its frame
    c.save(); const gg = c.createLinearGradient(XG - 5, 0, XG + 5, 0); gg.addColorStop(0, 'rgb(226,232,238)'); gg.addColorStop(0.5, `rgb(${SLIDE.join(',')})`); gg.addColorStop(1, 'rgb(150,160,172)');
    c.fillStyle = gg; c.strokeStyle = `rgb(${PAPER.join(',')})`; c.lineWidth = 2; c.beginPath(); c.roundRect(XG - 5, YC - 46, 10, 92, 2); c.fill(); c.stroke(); c.restore();
    p.stroke(...ROOM); p.strokeWeight(1);
    if (!slits) for (let y = YC - 40; y <= YC + 40; y += 4) p.line(XG - 3, y, XG + 3, y);
    else {   // one or two openings in the slide (not to scale: micrometres)
      p.noStroke(); p.fill(...col);
      if (s.raot === 'yksi') p.rect(XG - 3, YC - 3, 6, 6); else { p.rect(XG - 3, YC - 10, 6, 4); p.rect(XG - 3, YC + 6, 6, 4); }
    }
    lab(`$\\text{${__(slits ? s.raot : 'hila')}}$`, XG, YC - 54, 'c', fh, PAPER);
    // the angle θ1 from the beam's direction
    if (s.raot === 'yksi') { distance(XS, fh); return; }
    const t1 = s.orders[1].th;
    dashed(XG, YC, XS - 2, YC);
    p.noFill(); p.stroke(...PAPER); p.strokeWeight(1.5); p.arc(XG, YC, 120, 120, -t1, 0);
    const rl = 56 + fh, b = Math.max(t1 / 2, 0.2);
    if (!slits || XG + rl + 0.6 * fh < XS) lab('$\\theta_1$', XG + rl * Math.cos(b), YC - rl * Math.sin(b) + fh * 0.35, 'c', fh, PAPER);
    if (slits && s.orders[1].on) beam(XG, YC, XS, YC - s.orders[1].x * S, 150, 1.5, col);
    distance(XS, fh);
  }
  // the distance L under the screen's foot
  function distance(XS, fh) {
    const s = { L: (XS - XG) / S };
    const yd = YB + 12;
    p.stroke(...PAPER); p.strokeWeight(1.5); p.line(XG, yd, XS, yd); p.line(XG, yd - 7, XG, yd + 7); p.line(XS, yd - 7, XS, yd + 7);
    arrowHead(XG, yd, -1); arrowHead(XS, yd, 1);
    lab(`$L = ${tx(s.L, 2)}\\,\\text{m}$`, (XG + XS) / 2, yd + fh * 1.25, 'c', fh, PAPER);
  }

  // the slit modes: the screen lit by the computed intensity and the same intensity as a curve beside it
  function pattern(s, XS, col, fh) {
    const c = p.drawingContext, H = YB - YT;
    beam(XG, YC, XS, YC, 110, 2, col);
    c.save();
    for (let y = 0; y < H; y += 0.5) {
      const I = intensity(s, (YC - (YT + y)) / S);
      c.fillStyle = `rgba(${col.join(',')},${Math.pow(I, 0.6).toFixed(3)})`; c.fillRect(XS, YT + y, 8, 0.6);
    }
    c.restore();
    p.stroke(...MUTEDC); p.strokeWeight(1); p.line(GX, YT, GX, YB); p.line(GX, YC, GX + GW, YC);
    p.noFill(); p.stroke(...col); p.strokeWeight(1.5); p.beginShape();
    for (let y = 0; y <= H; y += 0.25) p.vertex(GX + GW * intensity(s, (YC - (YT + y)) / S), YT + y);
    p.endShape();
    lab(`$\\text{${__('intensiteetti')}}$`, GX + GW / 2, YB + 12 + fh * 1.25, 'c', fh, PAPER);   // under the curve: the x (cm) label is at the top
  }

  function spot(x, y, col, k) {
    const r = k === 0 ? 7 : Math.max(4, 6 - k);
    p.noStroke();
    p.fill(...col, 26); p.ellipse(x - 3, y, r * 3.4, r * 2 + 34);                               // the spot's light spilling along the screen
    for (let i = 4; i >= 1; i--) { p.fill(...col, 40); p.circle(x, y, r * 2 + i * 5); }
    p.fill(...col); p.circle(x, y, r * 2);
    p.fill(255, 255, 255, 170); p.circle(x, y, r * 0.8);
  }
  function arrowHead(x, y, dir) {
    p.noStroke(); p.fill(...PAPER); p.triangle(x, y, x - dir * 9, y - 4.5, x - dir * 9, y + 4.5);
  }
  // a beam: its glow in the room's dust, the beam and a bright core, all as bright as the beam
  function beam(x1, y1, x2, y2, a, w, col) {
    p.stroke(...col, a * 0.16); p.strokeWeight(w + 7); p.line(x1, y1, x2, y2);
    p.stroke(...col, a); p.strokeWeight(w); p.line(x1, y1, x2, y2);
    p.stroke(255, 255, 255, a * 0.5); p.strokeWeight(w * 0.3); p.line(x1, y1, x2, y2);
  }
  function dashed(x1, y1, x2, y2) {
    p.stroke(...MUTEDC); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 5]); p.line(x1, y1, x2, y2); p.drawingContext.setLineDash([]);
  }
  // the colour of light of wavelength l (nm), an approximation of how it looks (after D. Bruton)
  function wlColour(l) {
    let r = 0, g = 0, b = 0;
    if (l < 440) { r = (440 - l) / 60; b = 1; } else if (l < 490) { g = (l - 440) / 50; b = 1; }
    else if (l < 510) { g = 1; b = (510 - l) / 20; } else if (l < 580) { r = (l - 510) / 70; g = 1; }
    else if (l < 645) { r = 1; g = (645 - l) / 65; } else { r = 1; }
    const f = l < 420 ? 0.55 + 0.45 * (l - 400) / 20 : l > 680 ? 0.55 + 0.45 * (700 - l) / 20 : 1;
    const c = (v) => Math.round(255 * Math.pow(Math.max(0.12, v * f), 0.8));
    return [c(r), c(g), c(b)];
  }

  // every canvas text: drawn and its ink box pushed to simState.labels (canvas coordinates)
  function lab(str, x, y, align, size, col) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(str), x0 = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    p.noStroke(); p.fill(...(col || PAPER)); p.text(str, x0, y);
    labels.push({ s: str, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
});
