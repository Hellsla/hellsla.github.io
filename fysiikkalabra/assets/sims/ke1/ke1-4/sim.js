// ke1-4 Jaksollinen järjestelmä, "Järjestelmä ja kuoret": slider z picks an element (Z = 1-20), the select k highlights
// its group, its period or the three classes (metal, nonmetal, metalloid). The table holds the main groups 1, 2 and
// 13-18; next to it the shell model of the chosen element (a MODEL: not to scale, shells are energy levels). Electrons
// fill K, L, M, N in the order 2, 8, 8, 2. The highlight is a thick frame and a named line under the table, not only a
// colour; the classes also carry a letter. A click on a cell picks that element (unless an experiment has locked z).
// No motion. On a narrow screen the atom stands under the table. Every canvas text goes through lab(), which pushes its
// box to simState.labels. p5.js 1.9 instance mode.
new p5((p) => {
  const SYM = ['H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca'];
  const MASS = [1.008, 4.003, 6.94, 9.012, 10.81, 12.01, 14.01, 16.00, 19.00, 20.18, 22.99, 24.31, 26.98, 28.09, 30.97, 32.06, 35.45, 39.95, 39.10, 40.08];
  const DIGITS = [3, 3, 2, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2];
  const GROUPS = [1, 2, 13, 14, 15, 16, 17, 18];
  const INK = [31, 41, 51], MUTED = [107, 116, 128], PAPER = [246, 241, 230], WHITE = [255, 255, 255], HOT = [201, 42, 42],
        COLD = [25, 113, 194], ELEC = [25, 113, 194], OUTER = [232, 89, 12], NUC = [241, 223, 181];
  const FILL = { 1: [196, 204, 212], 2: [178, 242, 187], 3: [241, 223, 181] };
  const CLASS = (z) => [3, 4, 11, 12, 13, 19, 20].includes(z) ? 1 : (z === 5 || z === 14) ? 3 : 2;   // 1 metal, 2 nonmetal, 3 metalloid
  const GROUP = (z) => z === 1 ? 1 : z === 2 ? 18 : z <= 4 ? z - 2 : z <= 10 ? z + 8 : z <= 12 ? z - 10 : z <= 18 ? z : z - 18;
  const PERIOD = (z) => z <= 2 ? 1 : z <= 10 ? 2 : z <= 18 ? 3 : 4;
  const shellsOf = (e) => { let left = e; return [2, 8, 8, 2].map((c) => { const k = Math.min(c, left); left -= k; return k; }); };
  const DEC = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).format.decimal === '.' ? '.' : '{,}'; } catch (e) { return '{,}'; } })();
  let slZ, selK, lZ, readout, labels = [], fh = 16, narrow = false, cells = [];

  p.setup = () => {
    p.createCanvas(600, 400).parent('sim-root');
    const controls = p.createDiv('').parent('sim-root').class('controls');
    readout = p.createDiv('').parent('sim-root').class('readout');
    const l1 = p.createElement('label').parent(controls); lZ = p.createSpan('').parent(l1); slZ = p.createSlider(1, 20, 11, 1).parent(l1);
    const l2 = p.createElement('label').parent(controls); p.createSpan(__('korostus')).parent(l2);
    selK = p.createSelect().parent(l2);
    [['ei', __('k_ei')], ['r', __('k_ryhma')], ['j', __('k_jakso')], ['l', __('k_luokka')]].forEach(([v, name]) => selK.option(name, v));
    selK.selected('ei');
    p.textFont('Arial');
    if (window.defineSimAdapter) window.defineSimAdapter({
      params: { z: { input: slZ.elt }, k: { input: selK.elt } },
      reset: () => { slZ.value(11); selK.selected('ei'); },
      step: () => p.redraw(), pause: () => p.noLoop(), resume: () => p.loop(),
    });
  };

  p.mousePressed = (ev) => {
    if (!slZ || slZ.elt.disabled || !ev || ev.target !== p.drawingContext.canvas) return;
    const c = cells.find((q) => p.mouseX >= q.x && p.mouseX < q.x + q.w && p.mouseY >= q.y && p.mouseY < q.y + q.h);
    if (!c) return;
    slZ.value(c.z); slZ.elt.dispatchEvent(new Event('input', { bubbles: true })); slZ.elt.dispatchEvent(new Event('change', { bubbles: true }));
    p.redraw();
  };

  p.draw = () => {
    const z = Number(slZ.value()), k = selK.value(), g = GROUP(z), per = PERIOD(z), cls = CLASS(z), sh = shellsOf(z);
    const outer = sh[per - 1];
    const cw = document.getElementById('sim-root').clientWidth || 600;
    narrow = cw < 500;
    fh = narrow ? Math.round(13.5 * 600 / cw) : 16;
    const colW = narrow ? 68 : 42, rowH = narrow ? Math.round(fh * 2.6) : 50, tx = narrow ? 36 : 30, ty = narrow ? Math.round(fh * 1.8) : 34;
    const tableBottom = ty + 4 * rowH;
    const atomX = narrow ? 300 : 488, atomY = narrow ? tableBottom + 130 : 135;
    const textTop = narrow ? Math.round(atomY + 130 + 1.7 * fh) : tableBottom + 30;
    const lineH = Math.round(fh * 1.55);
    const H = narrow ? textTop + 6 * lineH + 10 : 400;
    if (p.height !== H) p.resizeCanvas(600, H);
    lZ.html(__('z_label', { v: z }));
    labels = []; cells = [];
    p.background(...PAPER);
    GROUPS.forEach((gr, i) => lab('$' + gr + '$', tx + colW * i + colW / 2, ty - fh * 0.45, MUTED, fh));
    for (let j = 0; j < 4; j++) lab('$' + (j + 1) + '$', tx - 14, ty + rowH * j + rowH / 2 + fh * 0.3, MUTED, fh);
    let highlighted = 0;
    for (let e = 1; e <= 20; e++) {
      const col = GROUPS.indexOf(GROUP(e)), row = PERIOD(e) - 1;
      const x = tx + colW * col, y = ty + rowH * row;
      cells.push({ z: e, x, y, w: colW, h: rowH });
      const on = (k === 'r' && GROUP(e) === g) || (k === 'j' && PERIOD(e) === per);
      if (on) highlighted++;
      p.stroke(...INK); p.strokeWeight(1.5); p.fill(...(k === 'l' ? FILL[CLASS(e)] : on ? NUC : WHITE));
      p.rect(x + 2, y + 2, colW - 4, rowH - 4, 6);
      if (k === 'l') {
        lab('$\\mathrm{' + SYM[e - 1] + '}$', x + colW / 2, y + rowH * 0.45, INK, fh);
        lab('$\\text{' + __('lk_' + CLASS(e)) + '}$', x + colW / 2, y + rowH * 0.85, INK, narrow ? fh * 0.9 : 13);
      } else {
        lab('$\\mathrm{' + SYM[e - 1] + '}$', x + colW / 2, y + rowH / 2 + fh * 0.35, INK, fh);
      }
    }
    // frames last, so that a neighbouring cell never covers them
    for (const c of cells) {
      const e = c.z, on = (k === 'r' && GROUP(e) === g) || (k === 'j' && PERIOD(e) === per);
      p.noFill();
      if (on) { p.stroke(...COLD); p.strokeWeight(4); p.rect(c.x + 2, c.y + 2, c.w - 4, c.h - 4, 6); }
      if (e === z) { p.stroke(...HOT); p.strokeWeight(5); p.rect(c.x + 3, c.y + 3, c.w - 6, c.h - 6, 6); }
    }
    drawAtom(atomX, atomY, sh, SYM[z - 1]);
    const name = __('el_' + z), mass = MASS[z - 1].toFixed(DIGITS[z - 1]).replace('.', DEC);
    const group = g + (z > 1 && (g === 1 || g === 2) || g === 17 || g === 18 ? ' (' + __('g_' + g) + ')' : '');
    const lines = [
      '$Z = ' + z + '\\quad\\mathrm{' + SYM[z - 1] + '}\\ \\text{' + name + '}$',
      '$\\text{' + __('atomimassa') + ' } ' + mass + '$',
      '$\\text{' + __('jakso_ryhma', { j: per, r: g }) + '}$',
      '$\\text{' + __('ulko', { v: outer }) + '}$',
      '$\\text{' + __('luokka', { v: __('l_' + cls) }) + '}$',
      '$\\text{' + __('kor_' + k, { r: g, j: per }) + '}$',
    ];
    lines.forEach((s, i) => lab(s, narrow ? 300 : 200, textTop + lineH * i, INK, fh));
    lab('$\\text{' + __('mittakaava') + '}$', atomX, narrow ? atomY + 118 : 270, MUTED, narrow ? fh : 15);
    readout.html(__('lukemat', { sym: SYM[z - 1], nimi: name, Z: z, A: '$' + mass + '$', jakso: per, ryhma: group, ulko: outer,
      luokka: __('l_' + cls), K: sh[0], L: sh[1], M: sh[2], N: sh[3] }));
    window.simState = { z, k, sym: SYM[z - 1], ryhma: g, jakso: per, ulko: outer, luokka: cls, massa: MASS[z - 1],
      K: sh[0], L: sh[1], M: sh[2], N: sh[3], highlighted, labels };
  };

  function drawAtom(cx, cy, sh, sym) {
    const last = sh.reduce((a, n, i) => (n ? i : a), 0);
    for (let i = 0; i <= last; i++) {
      const r = 40 + 22 * i;
      p.noFill(); p.stroke(...MUTED); p.strokeWeight(1.5); p.drawingContext.setLineDash([6, 5]); p.circle(cx, cy, 2 * r); p.drawingContext.setLineDash([]);
      for (let n = 0; n < sh[i]; n++) {
        const a = -Math.PI / 2 + 2 * Math.PI * n / sh[i] + (i % 2 ? 0.4 : 0);
        p.stroke(...INK); p.strokeWeight(1.5); p.fill(...(i === last ? OUTER : ELEC));
        p.circle(cx + r * Math.cos(a), cy + r * Math.sin(a), 14);
      }
    }
    p.stroke(...INK); p.strokeWeight(2); p.fill(...NUC); p.circle(cx, cy, 44);
    lab('$\\mathrm{' + sym + '}$', cx, cy + fh * 0.35, INK, fh);
  }

  // every canvas text: centred on x, its box pushed to simState.labels (canvas coordinates)
  function lab(s, x, y, col, size) {
    p.textStyle(p.NORMAL); p.textAlign(p.LEFT, p.BASELINE); p.textSize(size);
    const w = p.textWidth(s), x0 = Math.min(Math.max(x - w / 2, 2), 600 - w - 2);
    p.noStroke(); p.fill(...col); p.text(s, x0, y);
    labels.push({ s, x0, y0: y - 0.75 * size, x1: x0 + w, y1: y + 0.25 * size });
  }
});
