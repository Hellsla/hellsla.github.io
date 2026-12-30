// fy6-2 Mittaukset virtapiirissä: a series circuit of a battery (1–3 cells of 1,5 V, ideal), a lamp (constant 15 Ω) and
// a resistor (30 Ω), and a digital multimeter whose probes the student puts into the circuit. The meter is either in
// series (in one of two gaps of the top wire) or across the lamp, the resistor or the battery; its selector sets the
// function and range: voltage 2 V / 20 V (internal resistance 10 MΩ) or current 200 mA (1,0 Ω) / 10 A (0,010 Ω).
// The circuit is solved with these resistances, so a voltmeter in series makes the current practically zero (the
// lamp goes out, the meter shows about the battery voltage) and an ammeter across a component short-circuits it;
// a current above the range blows the meter's fuse (the meter then leaves the circuit and reads 0). The 3½-digit
// display shows the reading rounded to the range's resolution, or OL above the range. Conventional current arrows in
// their own colour. Every canvas text goes through lab(), which pushes its ink box to simState.labels. p5.js 1.9.
// The probes (work queue 58.3): the red and the black probe are dragged (sim-embed.js flSimDrag) or stepped with the arrow
// keys to ten points of the circuit, where they snap. The wires are ideal, so the points fall into three zones of equal
// potential (battery + to the lamp, lamp to the resistor, resistor to battery −): probes in two zones measure across the
// lamp, the resistor or the battery; probes on the two ends of a gap are in series; anything else (a probe in the air, or
// both on the same wire) is "not connected" and the meter reads zero. The connection found is written to the select
// "Mittarin kytkentä", which stays the truth for experiments. Red on the lower potential (or current entering the black
// lead) gives the same reading with a minus sign.
new p5((p) => {
  const INKC = [31, 41, 51], MUTEDC = [107, 116, 128], RULEC = [201, 194, 178], LCDC = [227, 220, 203], BODY = [196, 204, 212], HILITE = [255, 192, 120],
        FACE = [108, 117, 125], EDGE = [138, 150, 163], LEADR = [201, 42, 42], CURR = [112, 72, 232], GLOW = [255, 192, 120],
        GLOWD = [232, 89, 12], WHITE = [255, 255, 255], RESC = [241, 223, 181];
  const RL = 15, RR = 30, RV = 10e6, CELL = 1.5;
  const RANGE = {      // function, the meter's own resistance (Ω), the largest value the display shows, resolution, unit
    V2: { mode: 'V', R: RV, max: 1.999, res: 0.001, unit: 'V', dec: 3, name: '2\\,\\text{V}' },
    V20: { mode: 'V', R: RV, max: 19.99, res: 0.01, unit: 'V', dec: 2, name: '20\\,\\text{V}' },
    mA200: { mode: 'A', R: 1.0, max: 0.1999, res: 0.0001, unit: 'mA', dec: 1, k: 1000, name: '200\\,\\text{mA}' },
    A10: { mode: 'A', R: 0.01, max: 9.99, res: 0.01, unit: 'A', dec: 2, k: 1, name: '10\\,\\text{A}' },
  };
  const DIAL = ['V2', 'V20', 'mA200', 'A10'];
  // circuit geometry in circuit units (wide layout = canvas pixels); nodes where the probes can touch
  const TOP = 96, BOT = 300, LEFT = 48, RIGHT = 340, LAMPX = 176, LAMPR = 20, RES = [148, 248], BATX = 194;
  const GAP1 = [84, 124], GAP2 = [236, 276];
  // the leads run in lanes round the circuit: right of it (circuit x), above it (circuit y) and between the circuit and
  // the jacks (canvas y); index 0 is the black lead's lane, 1 the red one's
  const LANE_R = [368, 384], LANE_T = [56, 36];
  const WIDE = { H: 400, s: 1, ox: 0, oy: 0, body: [404, 20, 176, 360], lcd: [418, 36, 148, 84], dial: [492, 222, 34, 58],
                 ang: [-70, -25, 25, 70], jacks: [[436, 330], [492, 330], [548, 330]], jackLab: 358, laneB: [380, 392] };
  const NARROW = { H: 800, s: 1.5, ox: 6, oy: -40, body: [20, 528, 560, 262], lcd: [40, 606, 270, 128], dial: [450, 690, 46, 84],
                   ang: [-75, -30, 30, 75], jacks: [[90, 556], [190, 556], [290, 556]], jackLab: 586, laneB: [517, 505] };
  let G = WIDE, sk = 1, fh = 13, labels = [];
  let selN, selPos, selRange, readout;
  const NODES = { g1a: [GAP1[0], TOP], g1b: [GAP1[1], TOP], lampA: [144, TOP], lampB: [208, TOP], g2a: [GAP2[0], TOP], g2b: [GAP2[1], TOP],
                  resA: [RIGHT, RES[0] - 16], resB: [RIGHT, RES[1] + 16], batB: [238, BOT], batA: [150, BOT] };
  const ORDER = ['g1a', 'g1b', 'lampA', 'lampB', 'g2a', 'g2b', 'resA', 'resB', 'batB', 'batA'];          // round the loop, along the current
  const ZONE = { batA: 0, g1a: 0, g1b: 0, lampA: 0, lampB: 1, g2a: 1, g2b: 1, resA: 1, resB: 2, batB: 2 };   // equal potential: the wires are ideal
  const CANON = { sarja1: ['g1a', 'g1b'], sarja2: ['g2a', 'g2b'], lamppu: ['lampA', 'lampB'], vastus: ['resA', 'resB'], paristo: ['batA', 'batB'] };   // red, black
  const PARK = { red: [304, 180], black: [128, 180] }, SNAP = 26;
  const probes = { red: { node: 'g1a', at: null }, black: { node: 'g1b', at: null } };
  let pol = 1, internal = false;
  const ptOf = (w) => (probes[w].node ? NODES[probes[w].node] : probes[w].at);
  // the connection the probes make and its polarity (+1: red on the higher potential, or the current enters the red lead)
  const classify = () => {
    const a = probes.red.node, b = probes.black.node;
    if (!a || !b) return ['ei', 1];
    for (const k of ['sarja1', 'sarja2']) { const [u, v] = CANON[k]; if (a === u && b === v) return [k, 1]; if (a === v && b === u) return [k, -1]; }
    const za = ZONE[a], zb = ZONE[b], lo = Math.min(za, zb), hi = Math.max(za, zb);
    if (za === zb) return ['ei', 1];                                       // both on one wire: nothing between the probes
    return [lo === 0 && hi === 1 ? 'lamppu' : lo === 1 ? 'vastus' : 'paristo', za < zb ? 1 : -1];
  };
  const sameWire = () => !!probes.red.node && !!probes.black.node && ZONE[probes.red.node] === ZONE[probes.black.node];   // both probes touch one wire: connected, but no voltage between them
  const place = (pos) => {                                                 // the select's choice puts the probes in their usual places, the right way round
    for (const [i, w] of ['red', 'black'].entries()) probes[w] = pos === 'ei' ? { node: null, at: PARK[w].slice() } : { node: CANON[pos][i], at: null };
    pol = 1;
  };
  const apply = () => {                                                    // the probes were moved: the select follows
    const [k, s] = classify(); pol = s;
    if (selPos.value() === k) return;
    internal = true; selPos.selected(k);
    selPos.elt.dispatchEvent(new Event('input', { bubbles: true })); selPos.elt.dispatchEvent(new Event('change', { bubbles: true }));
    internal = false;
  };

  const X = (x) => G.ox + G.s * x, Y = (y) => G.oy + G.s * y, S = (d) => G.s * d;

  // the circuit with the meter of resistance Rm at pos (null: no meter); returns lamp, resistor and meter values
  function solve(U0, pos, Rm) {
    const par = (a, b) => a * b / (a + b);
    if (Rm === null) {
      const series = pos === 'sarja1' || pos === 'sarja2';
      const I = series ? 0 : U0 / (RL + RR);                       // a meter that left a gap open breaks the loop
      return { IL: I, IR: I, Im: 0, Um: series ? U0 : 0 };
    }
    if (pos === 'sarja1' || pos === 'sarja2') { const I = U0 / (RL + RR + Rm); return { IL: I, IR: I, Im: I, Um: I * Rm }; }
    if (pos === 'paristo') { const I = U0 / (RL + RR); return { IL: I, IR: I, Im: U0 / Rm, Um: U0 }; }
    if (pos === 'lamppu') { const Rp = par(RL, Rm), I = U0 / (Rp + RR), Up = I * Rp; return { IL: Up / RL, IR: I, Im: Up / Rm, Um: Up }; }
    const Rp = par(RR, Rm), I = U0 / (Rp + RL), Up = I * Rp;           // across the resistor
    return { IL: I, IR: Up / RR, Im: Up / Rm, Um: Up };
  }

  function state() {
    const N = Number(selN.value()), pos = selPos.value(), key = selRange.value(), R = RANGE[key], U0 = N * CELL, off = pos === 'ei';
    let c = solve(U0, pos, off ? null : R.R), fuse = false;                         // not connected: the circuit without the meter
    if (!off && R.mode === 'A' && c.Im > R.max) { fuse = true; c = solve(U0, pos, null); }   // the fuse blows: the meter is open
    const raw = off ? 0 : R.mode === 'V' ? c.Um : c.Im, sign = off ? 1 : pol;
    const ol = !fuse && raw > R.max + R.res / 2;
    const shown = fuse ? 0 : Math.round(raw / R.res) * R.res;           // the display's last digit
    const PL = c.IL * c.IL * RL, Pnom = Math.pow(3 * CELL / (RL + RR), 2) * RL;
    const mag = Number((R.mode === 'A' ? shown * R.k : shown).toFixed(R.dec));
    const reading = fuse ? 'sulake' : ol ? 'OL' : mag === 0 ? 0 : sign * mag;        // the probes the wrong way round: a minus sign
    return { N, U0, pos, key, R, ...c, fuse, ol, raw, reading, off, pol: sign, PL, bright: Math.min(1, Math.sqrt(PL / Pnom)), on: PL >= 0.004 };
  }

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l1 = p.createElement('label').parent(controls); p.createSpan(__('kytkenta')).parent(l1); selPos = p.createSelect().parent(l1);
    for (const k of ['sarja1', 'sarja2', 'lamppu', 'vastus', 'paristo', 'ei']) selPos.option(__('pos_' + k), k);
    selPos.selected('sarja1');
    for (const ev of ['input', 'change']) selPos.elt.addEventListener(ev, () => { if (!internal) place(selPos.value()); });
    const l2 = p.createElement('label').parent(controls); p.createSpan(__('valitsin')).parent(l2); selRange = p.createSelect().parent(l2);
    for (const k of DIAL) selRange.option(__('alue_' + k), k);
    selRange.selected('mA200');
    const l3 = p.createElement('label').parent(controls); p.createSpan(__('paristoja')).parent(l3); selN = p.createSelect().parent(l3);
    for (const k of ['1', '2', '3']) selN.option(__('n' + k), k);
    selN.selected('3');
    p.createP(__('selite')).parent('sim-root').class('note');
    p.textFont('Arial');
    // the probes: dragged to a point of the circuit (they snap within SNAP units), or stepped from point to point with the arrow keys
    const other = (w) => (w === 'red' ? 'black' : 'red');
    if (window.flSimDrag) window.flSimDrag(p.canvas, {
      handles: () => ['black', 'red'].map((w) => { const q = ptOf(w); return { id: w, x: X(q[0]), y: Y(q[1]), disabled: selPos.elt.disabled,
        label: __(w === 'black' ? 'musta_paa' : 'punainen_paa'), value: selPos.elt.options[selPos.elt.selectedIndex].text }; }),
      onDrag: (x, y, h, phase) => {
        const cx = Math.max(8, Math.min(392, (x - G.ox) / G.s)), cy = Math.max(34, Math.min(372, (y - G.oy) / G.s));
        probes[h.id] = { node: null, at: [cx, cy] };
        if (phase === 'end') {
          const near = ORDER.filter((n) => n !== probes[other(h.id)].node).map((n) => [Math.hypot(NODES[n][0] - cx, NODES[n][1] - cy), n]).sort((a, b) => a[0] - b[0])[0];
          if (near && near[0] <= SNAP) probes[h.id] = { node: near[1], at: null };
        }
        apply();
      },
      onKey: (dx, dy, h) => {
        const stops = ORDER.filter((n) => n !== probes[other(h.id)].node).concat([null]), i = stops.indexOf(probes[h.id].node);
        const n = stops[(i + (dx + dy > 0 ? 1 : -1) + stops.length) % stops.length];
        probes[h.id] = n ? { node: n, at: null } : { node: null, at: PARK[h.id].slice() };
        apply();
      },
    });
    // adapter for guided investigations (sim-embed.js): the page may set, lock and reset these parameters
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { kytkenta: { input: selPos.elt, unit: '' }, alue: { input: selRange.elt, unit: '' }, N: { input: selN.elt, unit: '' } },
      reset: () => { selPos.selected('sarja1'); place('sarja1'); selRange.selected('mA200'); selN.selected('3'); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.draw = () => {
    const st = state(), R = st.R;
    const unitTex = '\\,\\text{' + R.unit + '}', q = R.mode === 'V' ? 'U' : 'I';
    const val = st.off ? __(sameWire() ? 'sama_johdin_rivi' : 'ei_kytketty_rivi') : st.fuse ? __('lukema_sulake') : st.ol ? __('lukema_ol')
      : __('lukema', { q: q, v: tx(typeof st.reading === 'number' ? st.reading : 0, R.dec) + unitTex });
    readout.html(__('lukemat', { alue: R.name, lukema: val, lamppu: st.on ? __('palaa') : __('ei_pala') }));
    window.simState = { N: st.N, U0: st.U0, kytkenta: st.pos, alue: st.key, mode: R.mode, IL: st.IL, IR: st.IR, Im: st.Im, Um: st.Um,
      UL: st.IL * RL, UR: st.IR * RR, napaisuus: st.pol, mittapaat: { punainen: probes.red.node || 'irti', musta: probes.black.node || 'irti' }, fuse: st.fuse, ol: st.ol, reading: st.reading, PL: st.PL, lamppu: st.on ? 'palaa' : 'ei',
      // ImA and UV go into the experiment tables: as the display shows them (the range's own decimals, the page's decimal sign), so a table row keeps the digits the range gives
      ImA: R.mode === 'A' ? (typeof st.reading === 'number' ? shownAs(st.reading * (R.unit === 'A' ? 1000 : 1), R.unit === 'A' ? 0 : 1) : st.reading) : '–',
      UV: R.mode === 'V' ? (typeof st.reading === 'number' ? shownAs(st.reading, R.dec) : st.reading) : '–', labels: null };
    const cw = document.getElementById('sim-root').clientWidth || 600;
    const narrow = cw < 500, k = Math.max(1, 600 / cw);
    G = narrow ? NARROW : WIDE;
    sk = narrow ? Math.min(k, 1.5) : 1;
    fh = narrow ? Math.round(14 * k) : 13;
    if (p.__H !== G.H) { p.__H = G.H; p.resizeCanvas(600, G.H); setTimeout(() => p.redraw(), 0); return; }
    labels = [];
    p.background(255);
    grect(0, 0, 600, G.H, [[246, 241, 230], [255, 255, 255]]);
    { const c = p.drawingContext; c.save(); const vg = c.createRadialGradient(300, G.H * 0.42, 60, 300, G.H * 0.5, Math.max(420, G.H * 0.8));   // darker towards the edges
      vg.addColorStop(0, 'rgba(255,255,255,0)'); vg.addColorStop(1, 'rgba(126,104,66,0.13)'); c.fillStyle = vg; c.fillRect(0, 0, 600, G.H); c.restore(); }
    circuit(st);
    meter(st);
    leads(st);
    window.simState.labels = labels;
  };

  // --- the circuit: battery on the bottom wire, lamp on the top wire, resistor on the right side ---
  function circuit(st) {
    const series = st.pos === 'sarja1' || st.pos === 'sarja2', gap = series ? (st.pos === 'sarja1' ? GAP1 : GAP2) : null;
    const bw = 18 * st.N, bx0 = BATX - bw / 2, bx1 = BATX + bw / 2;
    // wires: the loop, broken at the gap the meter is in and at the components; a soft shadow lies under them
    const segs = [[LEFT, BOT, bx0, BOT], [bx1, BOT, RIGHT, BOT], [LEFT, TOP, LEFT, BOT], [RIGHT, TOP, RIGHT, RES[0]], [RIGHT, RES[1], RIGHT, BOT]];
    const topCuts = [[LAMPX - LAMPR, LAMPX + LAMPR]].concat(gap ? [gap] : []).sort((a, b) => a[0] - b[0]);
    let x = LEFT;
    for (const [a, b] of topCuts) { segs.push([x, TOP, a, TOP]); x = b; }
    segs.push([x, TOP, RIGHT, TOP]);
    p.noFill();
    for (const [w, al, d] of [[8, 9, 3], [5, 16, 2.2]]) { p.stroke(31, 41, 51, al); p.strokeWeight(w * sk); for (const [x1, y1, x2, y2] of segs) p.line(X(x1) + d * sk, Y(y1) + d * sk, X(x2) + d * sk, Y(y2) + d * sk); }
    p.stroke(...INKC); p.strokeWeight(3 * sk);
    for (const [x1, y1, x2, y2] of segs) p.line(X(x1), Y(y1), X(x2), Y(y2));
    for (const [cx, cy] of [[LEFT, TOP], [LEFT, BOT], [RIGHT, TOP], [RIGHT, BOT]]) { p.noStroke(); p.fill(...INKC); p.circle(X(cx), Y(cy), 3 * sk); p.noFill(); p.stroke(...INKC); }   // clean corners
    for (const n of ORDER) {                                                // the points a probe can touch: a small metal dot on the wire
      if (gap && NODES[n][1] === TOP && gap.includes(NODES[n][0])) continue;
      p.stroke(...INKC); p.strokeWeight(1.5 * sk); p.fill(236, 239, 243); p.circle(X(NODES[n][0]), Y(NODES[n][1]), S(6));
    }
    p.noFill(); p.stroke(...INKC);
    if (gap) for (const gx of gap) {
      const c = p.drawingContext, tg = c.createRadialGradient(X(gx) - S(1.2), Y(TOP) - S(1.2), S(0.5), X(gx), Y(TOP), S(4.5));
      tg.addColorStop(0, 'rgb(255,255,255)'); tg.addColorStop(1, 'rgb(222,226,231)');
      c.save(); c.fillStyle = tg; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 2.5 * sk; c.beginPath(); c.arc(X(gx), Y(TOP), S(4.5), 0, 2 * Math.PI); c.fill(); c.stroke(); c.restore();
    }
    // battery: N cells, long thin plate +, short thick plate −; the + side on the left
    for (let i = 0; i < st.N; i++) {
      const cx = bx0 + 18 * i;
      p.stroke(...INKC); p.strokeWeight(2.5 * sk); p.line(X(cx + 4), Y(BOT - 22), X(cx + 4), Y(BOT + 22));
      p.strokeWeight(6 * sk); p.line(X(cx + 13), Y(BOT - 11), X(cx + 13), Y(BOT + 11));
      if (i < st.N - 1) { p.strokeWeight(3 * sk); p.line(X(cx + 13), Y(BOT), X(cx + 22), Y(BOT)); }
    }
    lab('$+$', X(bx0 - 6), Y(BOT - 30), 'r', INKC);
    lab('$-$', X(bx1 + 6), Y(BOT - 30), 'l', INKC);
    lab('$' + tx(st.U0, 1) + '\\,\\text{V}$', X(BATX), Y(BOT + 50), 'c', INKC);
    // lamp: a circle with a cross, its glow follows its power
    if (st.bright > 0.02) {
      const c = p.drawingContext, gr = c.createRadialGradient(X(LAMPX), Y(TOP), 0, X(LAMPX), Y(TOP), S(20 + 34 * st.bright));
      gr.addColorStop(0, `rgba(255,214,140,${0.95 * st.bright})`); gr.addColorStop(0.5, `rgba(${GLOW.join(',')},${0.5 * st.bright})`); gr.addColorStop(1, `rgba(${GLOW.join(',')},0)`);
      c.save(); c.fillStyle = gr; c.beginPath(); c.arc(X(LAMPX), Y(TOP), S(20 + 34 * st.bright), 0, 2 * Math.PI); c.fill(); c.restore();
    }
    { const c = p.drawingContext, bg = c.createRadialGradient(X(LAMPX) - S(6), Y(TOP) - S(7), S(1), X(LAMPX), Y(TOP), S(LAMPR));   // the glass: lit from the upper left, warm when the lamp is on
      bg.addColorStop(0, 'rgb(255,255,255)'); bg.addColorStop(0.55, st.on ? 'rgb(255,238,204)' : 'rgb(250,251,252)'); bg.addColorStop(1, st.on ? 'rgb(255,214,150)' : 'rgb(224,229,234)');
      c.save(); c.fillStyle = bg; c.beginPath(); c.arc(X(LAMPX), Y(TOP), S(LAMPR), 0, 2 * Math.PI); c.fill(); c.restore(); }
    p.noFill(); p.stroke(...INKC); p.strokeWeight(3 * sk); p.circle(X(LAMPX), Y(TOP), S(2 * LAMPR));
    const d = LAMPR * 0.7;
    p.stroke(...(st.on ? GLOWD : INKC)); p.strokeWeight(2.5 * sk); p.strokeCap(p.ROUND);
    p.line(X(LAMPX - d), Y(TOP - d), X(LAMPX + d), Y(TOP + d)); p.line(X(LAMPX - d), Y(TOP + d), X(LAMPX + d), Y(TOP - d)); p.strokeCap(p.ROUND);
    lab(__('lamppu'), X(LAMPX), Y(TOP + 46), 'c', INKC);
    // resistor: a rectangle
    { const c = p.drawingContext, rg = c.createLinearGradient(X(RIGHT - 12), 0, X(RIGHT + 12), 0);     // a ceramic body lit from the left
      rg.addColorStop(0, 'rgb(250,238,206)'); rg.addColorStop(0.35, `rgb(${RESC.join(',')})`); rg.addColorStop(1, 'rgb(214,190,138)');
      c.save(); c.fillStyle = 'rgba(31,41,51,0.12)'; c.fillRect(X(RIGHT - 12) + 3 * sk, Y(RES[0]) + 3 * sk, S(24), S(RES[1] - RES[0]));
      c.fillStyle = rg; c.fillRect(X(RIGHT - 12), Y(RES[0]), S(24), S(RES[1] - RES[0])); c.restore(); }
    p.stroke(255, 255, 255, 150); p.strokeWeight(1.5 * sk); p.line(X(RIGHT - 7), Y(RES[0] + 6), X(RIGHT - 7), Y(RES[1] - 6));
    p.noFill(); p.stroke(...INKC); p.strokeWeight(3 * sk); p.rect(X(RIGHT - 12), Y(RES[0]), S(24), S(RES[1] - RES[0]));
    lab(__('vastus'), X(RIGHT - 24), Y((RES[0] + RES[1]) / 2 + 5), 'r', INKC);
    // conventional current arrows from + to −, in their own colour, where a current flows
    const arrowUp = (ax, ay, dx, dy) => {
      const L = 16, w = 7;                                              // a sharp filled head on a white edge; tip and tail as before
      const head = () => p.quad(X(ax + dx * L), Y(ay + dy * L), X(ax - dy * w - dx * 3), Y(ay + dx * w - dy * 3), X(ax + dx * 1), Y(ay + dy * 1), X(ax + dy * w - dx * 3), Y(ay - dx * w - dy * 3));
      const shaft = () => p.line(X(ax - dx * 14), Y(ay - dy * 14), X(ax + dx * 1), Y(ay + dy * 1));
      p.strokeJoin(p.ROUND); p.stroke(255, 255, 255, 240); p.strokeWeight(6 * sk); shaft(); p.strokeWeight(3 * sk); p.fill(255); head();
      p.stroke(...CURR); p.strokeWeight(3 * sk); shaft(); p.noStroke(); p.fill(...CURR); head(); p.strokeJoin(p.MITER);
    };
    if (st.IR > 1e-3) {
      arrowUp(LEFT, 210, 0, -1);
      arrowUp(292, BOT, -1, 0);
      lab('$I$', X(LEFT + 14), Y(212), 'l', CURR);
    }
  }

  // --- the multimeter: display, selector dial, jacks ---
  function meter(st) {
    const [bx, by, bw, bh] = G.body, [lx, ly, lw, lh] = G.lcd, [dx, dy, dr, drl] = G.dial, R = st.R;
    const c = p.drawingContext, rr = (x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };
    c.save();
    for (const [d, al] of [[9, 0.05], [6, 0.07], [3, 0.1]]) { c.fillStyle = `rgba(31,41,51,${al})`; rr(bx + d * 0.6 * sk, by + d * sk, bw, bh, 18 * sk); c.fill(); }   // the meter's shadow on the bench
    const hg = c.createLinearGradient(bx, by, bx + bw, by + bh); hg.addColorStop(0, 'rgb(226,232,238)'); hg.addColorStop(0.5, `rgb(${BODY.join(',')})`); hg.addColorStop(1, 'rgb(150,162,175)');
    c.fillStyle = hg; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 3 * sk; rr(bx, by, bw, bh, 18 * sk); c.fill(); c.stroke();      // the holster
    const fg = c.createLinearGradient(0, by, 0, by + bh); fg.addColorStop(0, 'rgb(124,133,141)'); fg.addColorStop(0.5, `rgb(${FACE.join(',')})`); fg.addColorStop(1, 'rgb(90,99,107)');
    c.fillStyle = fg; rr(bx + 8 * sk, by + 8 * sk, bw - 16 * sk, bh - 16 * sk, 12 * sk); c.fill();                                           // the face
    c.strokeStyle = 'rgba(31,41,51,0.45)'; c.lineWidth = 1.2 * sk; c.stroke();
    c.strokeStyle = 'rgba(255,255,255,0.28)'; c.lineWidth = 1.2 * sk; c.beginPath(); c.moveTo(bx + 22 * sk, by + 9.8 * sk); c.lineTo(bx + bw - 22 * sk, by + 9.8 * sk); c.stroke();
    c.fillStyle = 'rgba(31,41,51,0.5)'; rr(lx - 3 * sk, ly - 3 * sk, lw + 6 * sk, lh + 6 * sk, 8 * sk); c.fill();                            // the display's bezel
    const dg = c.createLinearGradient(0, ly, 0, ly + lh); dg.addColorStop(0, 'rgb(216,209,190)'); dg.addColorStop(0.16, `rgb(${LCDC.join(',')})`); dg.addColorStop(1, 'rgb(234,228,213)');
    c.fillStyle = dg; c.lineWidth = 2 * sk; c.strokeStyle = `rgb(${INKC.join(',')})`; rr(lx, ly, lw, lh, 6 * sk); c.fill(); c.stroke();
    c.save(); rr(lx, ly, lw, lh, 6 * sk); c.clip(); c.fillStyle = 'rgba(255,255,255,0.16)';                                                   // a faint reflection on the glass
    c.beginPath(); c.moveTo(lx + lw * 0.62, ly); c.lineTo(lx + lw * 0.78, ly); c.lineTo(lx + lw * 0.6, ly + lh); c.lineTo(lx + lw * 0.44, ly + lh); c.closePath(); c.fill(); c.restore();
    c.restore();
    const big = Math.round(fh * 2.1), digits = st.fuse ? tx(0, R.dec) : st.ol ? '' : tx(st.reading, R.dec);
    if (st.ol) lab(__('ol'), lx + lw * 0.5, ly + lh * 0.52, 'c', INKC, big);
    else {
      lab('$' + digits + '$', lx + lw - fh * 3.2, ly + lh * 0.52, 'r', INKC, big);
      lab('$\\text{' + R.unit + '}$', lx + lw - fh * 2.8, ly + lh * 0.52, 'l', INKC);
    }
    if (st.fuse) lab(__('sulake'), lx + lw / 2, ly + lh - 0.5 * fh, 'c', LEADR);
    // the selector: a knob whose pointer shows the chosen range, the ranges round its top
    c.save();
    c.fillStyle = 'rgba(31,41,51,0.28)'; c.beginPath(); c.arc(dx + 2 * sk, dy + 3.5 * sk, dr + 1.5 * sk, 0, 2 * Math.PI); c.fill();          // the knob's shadow on the face
    const kg = c.createRadialGradient(dx - dr * 0.35, dy - dr * 0.4, dr * 0.1, dx, dy, dr); kg.addColorStop(0, 'rgb(206,214,222)'); kg.addColorStop(0.6, `rgb(${EDGE.join(',')})`); kg.addColorStop(1, 'rgb(104,116,130)');
    c.fillStyle = kg; c.strokeStyle = `rgb(${INKC.join(',')})`; c.lineWidth = 2.5 * sk; c.beginPath(); c.arc(dx, dy, dr, 0, 2 * Math.PI); c.fill(); c.stroke();
    c.strokeStyle = 'rgba(31,41,51,0.3)'; c.lineWidth = 1.4 * sk;                                                                           // the grip
    for (let i = 0; i < 24; i++) { const a = i * Math.PI / 12; c.beginPath(); c.moveTo(dx + dr * 0.78 * Math.cos(a), dy + dr * 0.78 * Math.sin(a)); c.lineTo(dx + dr * 0.93 * Math.cos(a), dy + dr * 0.93 * Math.sin(a)); c.stroke(); }
    const cg = c.createRadialGradient(dx - dr * 0.12, dy - dr * 0.14, dr * 0.04, dx, dy, dr * 0.45); cg.addColorStop(0, 'rgb(84,96,108)'); cg.addColorStop(1, `rgb(${INKC.join(',')})`);
    c.fillStyle = cg; c.beginPath(); c.arc(dx, dy, dr * 0.45, 0, 2 * Math.PI); c.fill(); c.restore();
    DIAL.forEach((key, i) => {
      const a = G.ang[i] * Math.PI / 180, on = key === st.key;
      p.stroke(...WHITE); p.strokeWeight(2 * sk);
      p.line(dx + (dr + 3 * sk) * Math.sin(a), dy - (dr + 3 * sk) * Math.cos(a), dx + (dr + 10 * sk) * Math.sin(a), dy - (dr + 10 * sk) * Math.cos(a));
      const rl = Math.abs(G.ang[i]) > 50 ? drl * 1.08 : drl;
      lab('$' + RANGE[key].name + '$', dx + rl * Math.sin(a), dy - rl * Math.cos(a) + 0.35 * fh, 'c', on ? HILITE : WHITE);
      if (on) {
        p.strokeCap(p.ROUND); p.stroke(31, 41, 51, 90); p.strokeWeight(5 * sk); p.line(dx + 1.2 * sk, dy + 1.8 * sk, dx + (dr - 4 * sk) * Math.sin(a) + 1.2 * sk, dy - (dr - 4 * sk) * Math.cos(a) + 1.8 * sk);
        p.stroke(...WHITE); p.line(dx, dy, dx + (dr - 4 * sk) * Math.sin(a), dy - (dr - 4 * sk) * Math.cos(a)); p.strokeCap(p.ROUND);
      }
    });
    // jacks: COM (black lead), V mA and 10 A (red lead)
    const names = [__('com'), __('vma'), __('a10')];
    G.jacks.forEach(([jx, jy], i) => {
      p.noStroke(); p.fill(31, 41, 51, 70); p.circle(jx + 1 * sk, jy + 2 * sk, 23 * sk);
      p.fill(...INKC); p.stroke(i === 0 ? WHITE : LEADR); p.strokeWeight(3 * sk); p.circle(jx, jy, 18 * sk);
      p.noFill(); p.stroke(255, 255, 255, 70); p.strokeWeight(1.4 * sk); p.arc(jx, jy, 10 * sk, 10 * sk, Math.PI * 0.1, Math.PI * 0.75);   // light on the socket's inner rim
      lab(names[i], jx, G.jackLab + 0.35 * fh, 'c', WHITE);
    });
  }

  // --- the leads: red from V mA (or 10 A on that range) and black from COM, along their lanes to the probe points ---
  function leads(st) {
    const pa = ptOf('red'), pb = ptOf('black'), red = G.jacks[st.key === 'A10' ? 2 : 1], black = G.jacks[0];
    const lead = (j, pt, k, col, onNode) => {
      const px = X(pt[0]), py = Y(pt[1]), yb = G.laneB[k], xr = X(LANE_R[k]);
      let pts;
      if (!onNode) pts = [[j[0], j[1]], [j[0], yb], [xr, yb], [xr, Y(LANE_T[k])], [px, Y(LANE_T[k])], [px, py]];   // a probe in the air: down from the top lane
      else if (pt[1] === BOT) pts = [[j[0], j[1]], [j[0], yb], [px, yb], [px, py]];
      else if (pt[0] === RIGHT) pts = [[j[0], j[1]], [j[0], yb], [xr, yb], [xr, py], [px, py]];
      else pts = [[j[0], j[1]], [j[0], yb], [xr, yb], [xr, Y(LANE_T[k])], [px, Y(LANE_T[k])], [px, py]];
      // the lead: a soft shadow on the bench, the cable, light along its upper side; a plug in the jack, a metal tip at the probe point
      const sh = (d) => pts.map(([u, v]) => [u + d * sk, v + d * sk]);
      p.noFill(); p.strokeJoin(p.ROUND);
      p.stroke(31, 41, 51, 12); p.strokeWeight(8 * sk); rounded(sh(3), 12 * sk); p.stroke(31, 41, 51, 22); p.strokeWeight(5 * sk); rounded(sh(2.2), 12 * sk);
      p.stroke(...col); p.strokeWeight(3.5 * sk); rounded(pts, 12 * sk);
      p.stroke(255, 255, 255, col === INKC ? 70 : 105); p.strokeWeight(1 * sk); rounded(pts.map(([u, v]) => [u - 0.8 * sk, v - 0.8 * sk]), 12 * sk);
      p.noStroke(); p.fill(...col); p.circle(j[0], j[1], 11 * sk); p.fill(255, 255, 255, col === INKC ? 60 : 95); p.circle(j[0] - 1.6 * sk, j[1] - 1.8 * sk, 3.6 * sk);
      p.fill(31, 41, 51, 40); p.circle(px + 1.2 * sk, py + 1.8 * sk, 12 * sk);
      p.fill(...col); p.circle(px, py, 11 * sk);
      p.fill(...WHITE); p.circle(px, py, 4 * sk);
    };
    lead(black, pb, 0, INKC, !!probes.black.node);
    lead(red, pa, 1, LEADR, !!probes.red.node);
  }
  // a polyline with rounded corners (a lead lying on the bench)
  function rounded(pts, r) {
    p.beginShape(); p.vertex(...pts[0]);
    for (let i = 1; i < pts.length - 1; i++) {
      const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], [x2, y2] = pts[i + 1];
      const d1 = Math.hypot(x1 - x0, y1 - y0) || 1, d2 = Math.hypot(x2 - x1, y2 - y1) || 1, q = Math.min(r, d1 / 2, d2 / 2);
      p.vertex(x1 - (x1 - x0) / d1 * q, y1 - (y1 - y0) / d1 * q);
      p.quadraticVertex(x1, y1, x1 + (x2 - x1) / d2 * q, y1 + (y2 - y1) / d2 * q);
    }
    p.vertex(...pts[pts.length - 1]); p.endShape();
  }

  // every canvas text: its ink box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, align, col, size) {
    const z = size || fh;
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(z);
    const w = p.textWidth(s), xa = align === 'r' ? x - w : align === 'c' ? x - w / 2 : x;
    const x0 = Math.min(Math.max(xa, 2), 600 - w - 2);
    y = Math.min(Math.max(y, 0.8 * z), G.H - 0.3 * z);
    p.noStroke(); p.fill(...(col || INKC)); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * z, x1: x0 + w, y1: y + 0.25 * z });
  }
  function grect(x, y, w, h, stops) {
    const c = p.drawingContext; c.save(); const gr = c.createLinearGradient(x, y, x, y + h);
    stops.forEach((s, i) => gr.addColorStop(i / (stops.length - 1), `rgb(${s.join(',')})`));
    c.fillStyle = gr; c.fillRect(x, y, w, h); c.restore();
  }
  // a number in LaTeX with the page language's decimal sign (lang "format.decimal": {,} in Finnish, . in English)
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  const tx = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC);
  const shownAs = (x, d) => x.toFixed(d).replace(/^-(0(\.0+)?)$/, '$1').replace('.', DEC === '.' ? '.' : ',').replace('-', '\u2212');   // plain text for a table cell
});
