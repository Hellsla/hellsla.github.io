// fy3-2 Työ ja energia: a box pulled along a horizontal floor by a constant force along the motion.
// Physics: W = F s (force along the displacement), P = W / t.
// Work is also the area under the (s,F) graph; the right-hand plot fills that area as the box moves.
// The numeric readout (W, P, work so far) is plain DOM text, so it stays readable on a phone;
// the canvas only draws the picture, and its text is scaled up when the canvas is shrunk by CSS.
// Speed control: the box advances by simulated time (real frame time)·speed, so "Nopeus" changes only the pace;
// W, P and the work done at a given fraction of s are the same at every speed.
// Depth (work queue 91, drawing only): a wall and a lit floor strip behind the scene, the box drawn as a wooden crate with a soft
// shadow and a faint drag track behind it, the plot area on a white card with the area under the force shaded and the current
// point marked, the progress bar with an inset track. No position, size, label, value or colour meaning changed.
// p5.js 1.9 instance mode, 600×400 canvas inside #sim-root. Exposes window.simState every frame.
new p5((p) => {
  const FLOOR_Y = 250, FLOOR_END = 346, X0 = 40, BOX = 40, PX_PER_M = 13;   // 20 m + box fits left of x = 346
  const G = { x: 380, y: 70, w: 200, h: 180 };                              // (s,F) graph box
  let sF, sS, sT, lF, lS, lT, btn, sSp, readout;
  let u = 0;                                                  // fraction of s covered so far, 0…1
  let running = false;
  let pulled = '';                                            // F|s|t of the pull in progress; a change empties the pull
  const key = () => `${sF.value()}|${sS.value()}|${sT.value()}`;

  const slider = (parent, min, max, val, step) => {
    const label = p.createElement('label').parent(parent);
    const span = p.createSpan('').parent(label);
    const s = p.createSlider(min, max, val, step).parent(label);
    return [s, span];
  };

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    [sF, lF] = slider(controls, 0, 100, 60, 1);      // voima F (N)
    [sS, lS] = slider(controls, 1, 20, 10, 0.5);     // matka s (m)
    [sT, lT] = slider(controls, 1, 20, 5, 0.5);      // aika t (s)
    btn = p.createButton(__('veda')).parent(controls);
    btn.elt.addEventListener('click', () => { u = 0; pulled = key(); running = sF.value() > 0; });   // F = 0: the box stays
    const lv = p.createElement('label').parent(controls); p.createSpan(__('nopeus')).parent(lv); sSp = p.createSelect().parent(lv);
    for (const [txt, v] of [[__('hidas'), 0.5], [__('normaali'), 1], [__('nopea'), 2]]) sSp.option(txt, v);
    sSp.selected('1');                                         // pace only: the box covers s in the simulated time t
    p.textFont('Arial');
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset the three sliders
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { F: { input: sF.elt, unit: 'N' }, s: { input: sS.elt, unit: 'm' }, t: { input: sT.elt, unit: 's' } },
      reset: () => { sF.value(60); sS.value(10); sT.value(5); u = 0; running = false; },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const F = sF.value(), s = sS.value(), t = sT.value();
    const W = F * s;                       // work over the whole distance
    const P = W / t;                       // average power
    const speed = Number(sSp.value());
    if ((u > 0 || running) && key() !== pulled) { u = 0; running = false; }   // work done with other values is not this pull's work
    if (running) { u += Math.min(p.deltaTime, 100) / 1000 * speed / t; if (u >= 1) { u = 1; running = false; } }
    const Wdone = W * u;                   // constant force: work grows linearly with distance

    lF.html(__(`voima`, {f: F})); lS.html(__(`matka`, {s: tx(s, 1)})); lT.html(__(`aika`, {t: tx(t, 1)}));
    readout.html(__(`fs_p_t`, {w: tj(W), p: tx(P, 1)}) +
                 __(`tehty_tyo_tahan`, {wdone: tj(Wdone), u: tx(u * t, 1)}));
    window.simState = { F, s, t, W, P, u, Wdone, running, tElapsed: u * t, speed };

    // The canvas is scaled down by CSS on narrow screens; enlarge canvas text so it stays near 11 px or more.
    const k = Math.max(1, 600 / (document.getElementById('sim-root').clientWidth || 600));
    const ts = (n) => Math.round(n * k);

    p.background(250);
    const c = p.drawingContext, bx = X0 + u * s * PX_PER_M, by = FLOOR_Y - BOX;
    backdrop(bx);
    // floor with a metre scale
    p.stroke(60); p.strokeWeight(2); p.line(0, FLOOR_Y, FLOOR_END, FLOOR_Y);
    p.strokeWeight(1); p.textSize(ts(11)); p.textAlign(p.CENTER);
    for (let m = 0; m <= 20; m += 5) { const x = X0 + m * PX_PER_M; p.stroke(150); p.line(x, FLOOR_Y, x, FLOOR_Y + 5); p.noStroke(); p.fill(90); p.text(`$${m}\\,\\text{m}$`, x, FLOOR_Y + 5 + ts(13)); }
    const xEnd = X0 + s * PX_PER_M;
    p.stroke(26, 77, 46); p.drawingContext.setLineDash([4, 4]); p.line(xEnd, FLOOR_Y - 90, xEnd, FLOOR_Y); p.drawingContext.setLineDash([]);

    // box and force arrow (100 N = 50 px, so the tip stays left of the graph even at s = 20 m)
    crate(bx - BOX / 2, by);
    const ax = bx + BOX / 2, ay = by + BOX / 2, tipX = ax + F * 0.5;
    if (F > 0) { c.shadowColor = 'rgba(0,0,0,0.25)'; c.shadowBlur = 4; c.shadowOffsetY = 1; arrow(ax, ay, tipX, ay, p.color(200, 40, 40)); c.shadowColor = 'rgba(0,0,0,0)'; c.shadowBlur = 0; c.shadowOffsetY = 0; p.noStroke(); p.fill(200, 40, 40); p.textAlign(p.LEFT); p.textSize(ts(13)); p.text(`$F = ${F}\\,\\text{N}$`, ax + 6, ay - 12); }

    // (s,F) graph: the work done so far is the shaded area under the constant force
    c.save(); c.shadowColor = 'rgba(40,50,60,0.22)'; c.shadowBlur = 10; c.shadowOffsetY = 2;                 // white card under the plot area
    c.fillStyle = 'rgba(255,255,255,0.95)'; c.beginPath(); c.roundRect(G.x, G.y, G.w, G.h, 3); c.fill(); c.restore();
    p.stroke(60); p.strokeWeight(2); p.noFill();
    p.line(G.x, G.y + G.h, G.x + G.w, G.y + G.h); p.line(G.x, G.y + G.h, G.x, G.y);
    const yF = G.y + G.h - (F / 100) * (G.h - 20), xS = G.x + (s / 20) * (G.w - 20);
    p.noStroke(); p.fill(26, 77, 46, 90); if (F > 0) p.rect(G.x, yF, (xS - G.x) * u, G.y + G.h - yF);
    if (F > 0 && u > 0) {                                                                                    // the shaded area is a little deeper towards the force line
      const g = c.createLinearGradient(0, yF, 0, G.y + G.h); g.addColorStop(0, 'rgba(26,77,46,0.16)'); g.addColorStop(1, 'rgba(26,77,46,0)');
      c.fillStyle = g; c.fillRect(G.x, yF, (xS - G.x) * u, G.y + G.h - yF);
    }
    if (F > 0) { p.stroke(26, 77, 46, 40); p.strokeWeight(7); p.line(G.x, yF, xS, yF); }                       // soft glow under the force line
    p.stroke(26, 77, 46); p.strokeWeight(3); if (F > 0) p.line(G.x, yF, xS, yF);
    if (F > 0 && u > 0) { const xc = G.x + (xS - G.x) * u; p.noStroke(); p.fill(26, 77, 46, 60); p.circle(xc, yF, 13); p.fill(255); p.circle(xc, yF, 7); p.fill(26, 77, 46); p.circle(xc, yF, 4.5); }   // the point reached so far
    p.strokeWeight(1); p.stroke(150); p.drawingContext.setLineDash([4, 4]); p.line(xS, yF, xS, G.y + G.h); p.drawingContext.setLineDash([]);
    p.noStroke(); p.fill(90); p.textSize(ts(12)); p.textAlign(p.CENTER);
    p.text('$s\\ (\\text{m})$', G.x + G.w - 10, G.y + G.h + ts(30)); p.text(`$${tx(s, 1)}$`, xS, G.y + G.h + ts(15));
    p.textAlign(p.RIGHT); p.text('$F\\ (\\text{N})$', G.x + ts(20), G.y - 8); p.text(`$${F}$`, G.x - 6, yF + 4);
    p.textAlign(p.RIGHT); p.fill(26, 77, 46); p.textSize(ts(13)); p.text(__('pinta_ala'), G.x + G.w + 10, Math.max(G.y - 8 - ts(14), ts(13) + 6));   // clear of the canvas top on a phone

    // progress bar: filled fraction of the total work
    const barX = 20, barY = 330, barW = 560, barH = 16;
    p.noStroke(); p.fill(0); c.fillStyle = vgrad(barY, barY + barH, [[0, '#dfe3e6'], [1, '#f6f7f8']]); p.rect(barX, barY, barW, barH, 4);   // inset track
    p.noFill(); p.stroke(120); p.strokeWeight(1); p.rect(barX, barY, barW, barH, 4);
    p.noStroke(); p.fill(26, 77, 46); if (W > 0) p.rect(barX, barY, barW * u, barH, 4);
    if (W > 0 && barW * u > 6) { p.fill(255, 255, 255, 55); p.rect(barX + 2, barY + 2, barW * u - 4, 4, 2); }   // light on the filled part
    p.fill(90); p.textSize(ts(12)); p.textAlign(p.LEFT); p.text('$0\\,\\text{J}$', barX, barY + barH + ts(14)); p.textAlign(p.RIGHT); p.text(`$${tj(W)}\\,\\text{J}$`, barX + barW, barY + barH + ts(14));
  };

  const vgrad = (y0, y1, stops) => { const g = p.drawingContext.createLinearGradient(0, y0, 0, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; };

  function backdrop(bx) {                                      // wall, lit floor strip under the metre scale, drag track and the box's shadow
    const c = p.drawingContext;
    c.save();
    c.fillStyle = vgrad(0, FLOOR_Y, [[0, '#fbfcfd'], [1, '#e9eef3']]); c.fillRect(0, 0, FLOOR_END + 14, FLOOR_Y);   // wall of the room, left of the graph
    c.fillStyle = 'rgba(120,135,150,0.10)'; for (let x = 58; x < FLOOR_END; x += 96) c.fillRect(x, 0, 1, FLOOR_Y - 14);   // panel seams
    c.fillStyle = vgrad(FLOOR_Y - 14, FLOOR_Y, [[0, '#dde3e9'], [1, '#cdd5dd']]); c.fillRect(0, FLOOR_Y - 14, FLOOR_END, 14);   // skirting board
    c.fillStyle = 'rgba(255,255,255,0.7)'; c.fillRect(0, FLOOR_Y - 14, FLOOR_END, 1);
    const fl = c.createLinearGradient(0, FLOOR_Y, 0, FLOOR_Y + 52); fl.addColorStop(0, '#efe9dd'); fl.addColorStop(1, 'rgba(239,233,221,0)');
    c.fillStyle = fl; c.fillRect(0, FLOOR_Y, FLOOR_END, 52);                                                    // floor, fading out below the scale
    const fade = c.createLinearGradient(FLOOR_END - 26, 0, FLOOR_END + 14, 0); fade.addColorStop(0, 'rgba(250,250,250,0)'); fade.addColorStop(1, 'rgba(250,250,250,1)');
    c.fillStyle = fade; c.fillRect(FLOOR_END - 26, 0, 40, FLOOR_Y + 52);                                       // the room ends softly before the graph
    if (bx > X0 + 1) { c.fillStyle = 'rgba(110,90,60,0.16)'; c.fillRect(X0 - BOX / 2 + 6, FLOOR_Y + 1.5, bx - X0, 1.5); c.fillRect(X0 + BOX / 2 - 9, FLOOR_Y + 1.5, bx - X0, 1.5); }   // drag track
    c.shadowColor = 'rgba(0,0,0,0.3)'; c.shadowBlur = 6; c.fillStyle = 'rgba(0,0,0,0.22)';
    c.beginPath(); c.ellipse(bx + 2, FLOOR_Y + 3, BOX / 2 + 4, 3, 0, 0, 2 * Math.PI); c.fill();                // shadow of the box
    c.restore();
  }

  function crate(x, y) {                                       // the box as a wooden crate, same place, size and colour family
    const c = p.drawingContext;
    c.save();
    const g = c.createLinearGradient(x, y, x + BOX, y + BOX); g.addColorStop(0, '#dc9450'); g.addColorStop(0.55, '#c8783c'); g.addColorStop(1, '#a85f2c');
    c.fillStyle = g; c.beginPath(); c.roundRect(x, y, BOX, BOX, 4); c.fill();
    c.strokeStyle = 'rgba(110,58,22,0.55)'; c.lineWidth = 1;
    for (const f of [0.34, 0.66]) { c.beginPath(); c.moveTo(x + 6, y + f * BOX); c.lineTo(x + BOX - 6, y + f * BOX); c.stroke(); }   // board seams
    c.strokeStyle = '#9a5526'; c.lineWidth = 5; c.beginPath(); c.roundRect(x + 2.5, y + 2.5, BOX - 5, BOX - 5, 3); c.stroke();        // frame
    c.strokeStyle = 'rgba(255,225,185,0.6)'; c.lineWidth = 1; c.beginPath(); c.moveTo(x + 5, y + 5.5); c.lineTo(x + BOX - 5, y + 5.5); c.moveTo(x + 5.5, y + 5); c.lineTo(x + 5.5, y + BOX - 5); c.stroke();   // light from the upper left
    c.strokeStyle = 'rgba(70,35,10,0.6)'; c.lineWidth = 1.2; c.beginPath(); c.roundRect(x + 0.6, y + 0.6, BOX - 1.2, BOX - 1.2, 4); c.stroke();
    c.fillStyle = '#5a5f68'; c.beginPath(); c.arc(x + BOX - 1, y + BOX / 2, 3.2, 0, 2 * Math.PI); c.fill();                             // eye bolt where the force acts
    c.fillStyle = '#d5d9de'; c.beginPath(); c.arc(x + BOX - 1.6, y + BOX / 2 - 0.7, 1.1, 0, 2 * Math.PI); c.fill();
    c.restore();
  }

  function arrow(x1, y1, x2, y2, col) {
    p.stroke(col); p.strokeWeight(3); p.line(x1, y1, x2, y2);
    const a = Math.atan2(y2 - y1, x2 - x1), L = Math.min(10, 0.5 * Math.hypot(x2 - x1, y2 - y1));   // a short arrow keeps its shaft
    p.fill(col); p.noStroke();
    p.triangle(x2, y2, x2 - L * Math.cos(a - 0.4), y2 - L * Math.sin(a - 0.4), x2 - L * Math.cos(a + 0.4), y2 - L * Math.sin(a + 0.4));
  }
  const fi = (x, d) => x.toFixed(d).replace('.', ',');         // Finnish decimal comma
  // the page language's decimal sign (lang "format.decimal"): a comma on the Finnish pages, a point on the English one
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (err) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace('.', DEC);         // a number inside LaTeX
  const fj = (x) => fi(x, Number.isInteger(x) ? 0 : 1);
  const tj = (x) => tx(x, Number.isInteger(x) ? 0 : 1);        // joules: show a half joule when s has a .5 step
});
