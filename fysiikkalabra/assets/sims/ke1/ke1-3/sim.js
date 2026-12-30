// ke1-3 Atomin rakenne ja elektronikuorimalli, "Rakenna atomi": sliders set the protons p (1-20), neutrons n (0-24) and
// electrons e (0-20). Z = p, A = p + n, q = Z - e. Electrons fill the shells K, L, M, N in the order 2, 8, 8, 2
// (Z = 1-20). The picture is a MODEL: not to scale, shells are energy levels, not orbits. No motion. On a narrow
// screen the readings stand under the atom. Every canvas text goes through lab(), which pushes its box to
// simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const SYM = ['H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca'];
  const CAP = [2, 8, 8, 2], RAD = [70, 105, 140, 175], NAMES = ['K', 'L', 'M', 'N'];
  const INK = [31, 41, 51], MUTED = [107, 116, 128], PROT = [201, 42, 42], NEUT = [196, 204, 212], ELEC = [25, 113, 194],
        OUTER = [232, 89, 12], PAPER = [246, 241, 230];
  let slP, slN, slE, lP, lN, lE, readout, labels = [], fh = 17, narrow = false;

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const slider = (min, max, value) => {
      const l = p.createElement('label').parent(controls), s = p.createSpan('').parent(l);
      return [s, p.createSlider(min, max, value, 1).parent(l)];
    };
    [lP, slP] = slider(1, 20, 6); [lN, slN] = slider(0, 24, 6); [lE, slE] = slider(0, 20, 6);
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { p: { input: slP.elt }, n: { input: slN.elt }, e: { input: slE.elt } },
      reset: () => { slP.value(6); slN.value(6); slE.value(6); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  const shellsOf = (e) => { let left = e; return CAP.map((c) => { const k = Math.min(c, left); left -= k; return k; }); };
  const chargeTex = (q) => q === 0 ? '' : '^{' + (Math.abs(q) > 1 ? Math.abs(q) : '') + (q > 0 ? '+' : '-') + '}';

  p.draw = () => {
    const np = Number(slP.value()), nn = Number(slN.value()), ne = Number(slE.value());
    const Z = np, A = np + nn, q = np - ne, sh = shellsOf(ne), sym = SYM[Z - 1];
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    fh = narrow ? Math.round(14 * 600 / cw) : 17;
    const H = narrow ? Math.round(420 + 13 * fh + 24) : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    lP.html(__('protonit', { v: np })); lN.html(__('neutronit', { v: nn })); lE.html(__('elektronit', { v: ne }));
    labels = [];
    p.background(...PAPER);
    const cx = narrow ? 300 : 195, cy = 200;
    drawAtom(cx, cy, np, nn, sh);
    const symTex = '${}^{' + A + '}_{' + Z + '}\\mathrm{' + sym + '}' + chargeTex(q) + '$';
    const lines = ['$Z = ' + Z + '$', '$A = ' + A + '$', __('varaus', { v: q > 0 ? '+' + q : String(q) }),
      __('kuoret', { k: sh[0], l: sh[1] }), __('kuoret2', { m: sh[2], n: sh[3] }), '$\\text{' + __('el_' + Z) + '}$'];
    const x = narrow ? 300 : 490;
    let y = narrow ? 420 : 56;
    lab(symTex, x, y, INK, fh * 2);
    y += fh * 2.5;
    for (const s of lines) { lab(s, x, y, INK, fh); y += fh * 1.7; }
    lab(__('mittakaava'), narrow ? 300 : 195, narrow ? H - 12 : 392, MUTED, fh);
    readout.html(__('lukemat', { sym: symTex, nimi: __('el_' + Z), Z: Z, A: A, q: q > 0 ? '+' + q : String(q), K: sh[0], L: sh[1], M: sh[2], N: sh[3] }));
    window.simState = { p: np, n: nn, e: ne, Z, A, q, K: sh[0], L: sh[1], M: sh[2], N: sh[3], sym, labels };
  };

  function drawAtom(cx, cy, np, nn, sh) {
    const last = sh.reduce((a, k, i) => (k ? i : a), -1);
    for (let i = 0; i < 4; i++) {
      p.noFill(); p.stroke(...MUTED); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 5]);
      p.circle(cx, cy, 2 * RAD[i]); p.drawingContext.setLineDash([]);
      lab('$\\mathrm{' + NAMES[i] + '}$', cx + RAD[i] * 0.707 + 9, cy - RAD[i] * 0.707 - 4, MUTED, narrow ? fh : 14);
      for (let k = 0; k < sh[i]; k++) {
        const a = -Math.PI / 2 + 2 * Math.PI * k / sh[i] + (i % 2 ? 0.4 : 0);
        p.stroke(...INK); p.strokeWeight(1.5); p.fill(...(i === last ? OUTER : ELEC));
        p.circle(cx + RAD[i] * Math.cos(a), cy + RAD[i] * Math.sin(a), 16);
      }
    }
    const total = np + nn;
    const kind = (i) => Math.floor((i + 1) * np / total) > Math.floor(i * np / total);
    for (let i = total - 1; i >= 0; i--) {
      const rad = 7.2 * Math.sqrt(i), a = i * 2.39996;
      p.stroke(...INK); p.strokeWeight(1); p.fill(...(kind(i) ? PROT : NEUT));
      p.circle(cx + rad * Math.cos(a), cy + rad * Math.sin(a), 11);
    }
  }

  // every canvas text: centred on x, its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, col, size) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = Math.min(Math.max(x - w / 2, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
});
