/* Luokkahuonetyökalut, PR 3 (work queue 79.3, BRIEF 4 D): the lucky wheel for group numbers, tasks and concepts.
   No names are needed or asked for: the wheel takes numbers 1..N or a list of lines the teacher types (tasks, concepts,
   questions). Draw, remove the drawn one, restore all, a calm turn of about three seconds, skip the animation, a large view.
   Nothing is stored (no localStorage, cookie, IndexedDB) and nothing is sent. What Ruukkitaulu's wheel does with names,
   marks and sounds stays in Ruukkitaulu (tyokalut/luokkanaytto.html), which this page links to and does not copy. */
(() => {
  'use strict';
  const { LANG, el, esc, say, big, keepWork } = window.LuokkaUI, R = window.LuokkaRandom;
  const T = {
    fi: { h1: 'Onnenpyörä', mode: 'Pyörän sisältö', nums: 'Numerot', list: 'Oma lista', count: 'Numeroita', count_u: '1 – N',
      listLabel: 'Yksi vaihtoehto per rivi', ph: 'Esimerkiksi:\nTehtävä 3\nEnergia\nVoima', spin: 'Pyöräytä', skip: 'Ohita animaatio',
      drop: 'Poista arvottu', restore: 'Palauta kaikki', redo: 'Uudelleen', undo: 'Kumoa', bigOpen: 'Suuri näyttö', bigClose: 'Sulje', drawn: 'Arvotut', none: '–',
      empty: 'Lisää vaihtoehtoja', allDone: 'Kaikki arvottu', more: 'Pyörässä on enintään {n} vaihtoehtoa',
      got: 'Arvottiin: {x}', wheel: 'Onnenpyörä: {n} vaihtoehtoa', names: 'Nimillä ja pisteillä: Ruukkitaulu', left: '{n} jäljellä' },
    en: { h1: 'Lucky wheel', mode: 'Wheel contents', nums: 'Numbers', list: 'Own list', count: 'Numbers', count_u: '1 – N',
      listLabel: 'One option per line', ph: 'For example:\nTask 3\nEnergy\nForce', spin: 'Spin', skip: 'Skip animation',
      drop: 'Remove the drawn one', restore: 'Restore all', redo: 'Start over', undo: 'Undo', bigOpen: 'Large view', bigClose: 'Close', drawn: 'Drawn', none: '–',
      empty: 'Add options', allDone: 'All drawn', more: 'The wheel takes at most {n} options',
      got: 'Drawn: {x}', wheel: 'Lucky wheel: {n} options', names: 'With names and marks: Ruukkitaulu', left: '{n} left' },
  }[LANG];
  const f = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
  const MAX = 40;
  // segment fills with the text colour that reads on them (navy on pale, white on dark; every pair is at least 4.5:1)
  const FILLS = [['#012169', '#ffffff'], ['#fde4ee', '#012169'], ['#3b5bb5', '#ffffff'], ['#fca5c7', '#0b1638'], ['#dbe3f5', '#012169'], ['#8a1d52', '#ffffff']];

  const mount = document.getElementById('tool');
  mount.innerHTML =
    `<div class="tool-head"><h1>${esc(T.h1)}</h1><button type="button" class="btn ghost" id="bigOpen" aria-expanded="false">${esc(T.bigOpen)}</button><button type="button" class="btn bigonly" id="bigAgain">${esc(T.redo)}</button><button type="button" class="btn bigonly" id="bigUndo" disabled>${esc(T.undo)}</button><button type="button" class="btn ghost bigonly" id="bigClose">${esc(T.bigClose)}</button></div>` +
    `<div class="tool-grid">` +
    `<section class="stage" aria-label="${esc(T.h1)}"><div class="wheel-box"><svg id="wheel" viewBox="-110 -110 220 220" role="img" aria-label=""></svg><svg class="pointer" viewBox="0 0 40 40" aria-hidden="true" focusable="false"><path d="M20 38 L6 6 Q20 -2 34 6 Z" fill="#012169" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><circle cx="20" cy="13" r="4" fill="#fca5c7"/></svg></div>` +
    `<p class="result" id="result" aria-hidden="true">${esc(T.none)}</p>` +
    `<div class="row"><button type="button" class="btn primary" id="spin">${esc(T.spin)}</button><button type="button" class="btn" id="skip" hidden>${esc(T.skip)}</button></div>` +
    `<p class="muted" id="drawn"></p></section>` +
    `<section class="panel" aria-label="${esc(T.mode)}"><div class="seg" role="group" aria-label="${esc(T.mode)}"><button type="button" id="m-nums" aria-pressed="true">${esc(T.nums)}</button><button type="button" id="m-list" aria-pressed="false">${esc(T.list)}</button></div>` +
    `<div id="p-nums" class="field"><label for="n">${esc(T.count)} <span class="muted">${esc(T.count_u)}</span></label><input id="n" type="number" inputmode="numeric" min="2" max="${MAX}" value="6"></div>` +
    `<div id="p-list" class="field" hidden><label for="lines">${esc(T.listLabel)}</label><textarea id="lines" rows="7" placeholder="${esc(T.ph)}"></textarea></div>` +
    `<label class="check"><input type="checkbox" id="drop" checked><span>${esc(T.drop)}</span></label>` +
    `<div class="row"><button type="button" class="btn" id="restore">${esc(T.restore)}</button></div>` +
    `<p class="muted note" id="msg"></p><p class="muted"><a href="../luokkanaytto.html">${esc(T.names)}</a></p></section></div>`;
  if (LANG === 'en') mount.querySelector('a[href="../luokkanaytto.html"]').setAttribute('href', '../../luokkanaytto.html');

  const $ = (id) => document.getElementById(id);
  const svg = $('wheel'), reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  let mode = 'nums', items = [], out = new Set(), angle = 0, drawnList = [], spinning = null, shown = null;   // shown: the drawn option that has been removed but stays under the pointer until the next turn

  // ---- options -------------------------------------------------------------------------------
  function readItems() {
    let labels;
    if (mode === 'nums') {
      const n = Math.max(2, Math.min(MAX, parseInt($('n').value, 10) || 2));
      labels = Array.from({ length: n }, (_, i) => String(i + 1));
    } else {
      labels = $('lines').value.split('\n').map((s) => s.trim()).filter(Boolean).slice(0, MAX);
    }
    const seen = {};
    return labels.map((t) => { seen[t] = (seen[t] || 0) + 1; return { key: t + '#' + seen[t], text: t }; });
  }
  const active = () => items.filter((x) => !out.has(x.key));

  // ---- drawing the wheel ---------------------------------------------------------------------
  const pt = (r, a) => [r * Math.sin(a * Math.PI / 180), -r * Math.cos(a * Math.PI / 180)];
  function draw() {
    const act = items.filter((x) => !out.has(x.key) || x.key === shown), n = act.length;
    let h = '', ring = '';
    if (n === 0) {
      h = `<circle r="100" fill="#f3f5f9" stroke="#012169" stroke-width="3"/>`;
    } else if (n === 1) {
      h = `<circle r="100" fill="${FILLS[0][0]}" stroke="#fff" stroke-width="1.5"/>` + label(act[0].text, 0, 360, FILLS[0][1], n);
    } else {
      const seg = 360 / n;
      act.forEach((x, i) => {
        let c = i % FILLS.length; if (i === n - 1 && c === 0) c = 3;
        const [a0, a1] = [i * seg, (i + 1) * seg], [x0, y0] = pt(100, a0), [x1, y1] = pt(100, a1);
        h += `<path d="M0 0 L${x0.toFixed(2)} ${y0.toFixed(2)} A100 100 0 ${seg > 180 ? 1 : 0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)} Z" fill="${FILLS[c][0]}" stroke="#fff" stroke-width="1.5"/>`;
        if (x.key === shown) ring = `<path class="hit" d="M0 0 L${x0.toFixed(2)} ${y0.toFixed(2)} A100 100 0 ${seg > 180 ? 1 : 0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)} Z" fill="none" stroke="#e0679f" stroke-width="4"/>`;
        h += label(x.text, a0 + seg / 2, seg, FILLS[c][1], n);
      });
    }
    h += ring + `<circle r="9" fill="#fff" stroke="#012169" stroke-width="2.5"/><circle r="100" fill="none" stroke="#012169" stroke-width="3"/>`;
    svg.innerHTML = `<g id="rot" transform="rotate(${angle})">${h}</g>`;
    svg.setAttribute('aria-label', f(T.wheel, { n }));
  }
  function label(text, mid, seg, color, n) {
    const short = text.length > 16 ? text.slice(0, 15) + '…' : text;
    const font = 'font-family="Lato,Arial,sans-serif" font-weight="900"';
    if (text.length <= 3) {                                  // a number or a short mark: upright, easy to read from afar
      const r = n > 24 ? 84 : 68, [x, y] = seg >= 360 ? [0, -55] : pt(r, mid);   // many options: further out, where the segment is wider
      const size = Math.max(7, Math.min(24, n > 12 ? 2 * Math.PI * r / n * 0.55 : 24));
      return `<text class="up" data-x="${x.toFixed(1)}" data-y="${y.toFixed(1)}" transform="rotate(${(-angle).toFixed(2)} ${x.toFixed(1)} ${y.toFixed(1)})" x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle" dominant-baseline="central" ${font} font-size="${size.toFixed(1)}" fill="${color}">${esc(short)}</text>`;
    }
    const arc = seg >= 360 ? 60 : 2 * 62 * Math.sin(Math.min(seg, 170) * Math.PI / 360);
    const size = Math.max(5.5, Math.min(15, arc * 0.62, 150 / Math.max(short.length, 5) * 1.3));
    const left = mid > 180 && mid < 360;                    // the left half is turned so the text is not upside down
    const t = left ? `rotate(${mid + 90}) translate(-93 0)` : `rotate(${mid - 90}) translate(93 0)`;
    return `<text transform="${t}" text-anchor="${left ? 'start' : 'end'}" dominant-baseline="central" ${font} font-size="${size.toFixed(1)}" fill="${color}">${esc(short)}</text>`;
  }
  const rot = () => svg.querySelector('#rot');

  // ---- result, state -------------------------------------------------------------------------
  // Kumoa: the states before each draw or restore
  const past = [];
  const keep = () => { past.push({ out: new Set(out), drawn: drawnList.slice(), result: $('result').textContent }); };
  function status() {
    $('bigUndo').disabled = !past.length || !!spinning;
    const act = active();
    const msg = $('msg');
    if (mode === 'list' && items.length === 0) msg.textContent = T.empty;
    else if (act.length === 0) msg.textContent = T.allDone;
    else if (out.size) msg.textContent = f(T.left, { n: act.length });
    else msg.textContent = '';
    if (mode === 'list' && $('lines').value.split('\n').filter((s) => s.trim()).length > MAX) msg.textContent = f(T.more, { n: MAX });
    $('spin').disabled = act.length < 1 || !!spinning;
    $('drawn').textContent = drawnList.length ? T.drawn + ': ' + drawnList.join(', ') : '';
  }
  function showResult(x) {
    const r = $('result');
    r.textContent = x;
    r.classList.toggle('long', x.length > 10);
    say(f(T.got, { x }));
    drawnList.push(x);
  }

  // ---- spinning ------------------------------------------------------------------------------
  function finish(stop, act) {
    spinning = null;
    $('skip').hidden = true;
    angle = stop.angle % 360;
    draw();
    const x = act[stop.index];
    showResult(x.text);
    if ($('drop').checked) { out.add(x.key); shown = x.key; draw(); }
    status();
    $('spin').focus();
  }
  function spin() {
    if (spinning) return;
    const act = active(); if (!act.length) return;
    keep();
    if (shown !== null) { shown = null; draw(); }
    $('result').textContent = T.none;
    const stop = R.wheelStop(act.length, angle, 4 + R.int(3));
    if (reduce()) { angle = stop.angle; finish(stop, act); return; }
    const from = angle, dur = 3200, t0 = performance.now();
    spinning = { stop, act };
    $('skip').hidden = false; $('spin').disabled = true; $('bigUndo').disabled = true;
    const tick = (t) => {
      if (!spinning) return;
      const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      const a = from + (stop.angle - from) * e;
      const g = rot();
      if (g) { g.setAttribute('transform', `rotate(${a})`); g.querySelectorAll('.up').forEach((t) => t.setAttribute('transform', `rotate(${(-a).toFixed(2)} ${t.dataset.x} ${t.dataset.y})`)); }   // numbers stay upright
      if (p < 1) requestAnimationFrame(tick); else finish(stop, act);
    };
    requestAnimationFrame(tick);
  }
  const skip = () => { if (spinning) finish(spinning.stop, spinning.act); };

  // ---- wiring --------------------------------------------------------------------------------
  function rebuild() {
    const was = new Set(out);
    shown = null; past.length = 0;
    items = readItems();
    out = new Set(items.filter((x) => was.has(x.key)).map((x) => x.key));
    draw(); status();
  }
  function setMode(m) {
    mode = m;
    $('m-nums').setAttribute('aria-pressed', m === 'nums'); $('m-list').setAttribute('aria-pressed', m === 'list');
    $('p-nums').hidden = m !== 'nums'; $('p-list').hidden = m !== 'list';
    out = new Set(); drawnList = []; $('result').textContent = T.none;
    rebuild();
  }
  $('m-nums').addEventListener('click', () => setMode('nums'));
  $('m-list').addEventListener('click', () => { setMode('list'); $('lines').focus(); });
  $('n').addEventListener('input', () => { out = new Set(); drawnList = []; rebuild(); });
  $('lines').addEventListener('input', rebuild);
  $('spin').addEventListener('click', spin);
  $('skip').addEventListener('click', skip);
  $('restore').addEventListener('click', () => { skip(); if (out.size || drawnList.length) keep(); out = new Set(); shown = null; drawnList = []; $('result').textContent = T.none; draw(); status(); say(f(T.wheel, { n: items.length })); });
  $('drop').addEventListener('change', status);
  $('bigAgain').addEventListener('click', () => $('restore').click());
  $('bigUndo').addEventListener('click', () => {
    const p = past.pop(); if (!p || spinning) return;
    out = p.out; drawnList = p.drawn; shown = null; $('result').textContent = p.result;
    draw(); status(); say(T.undo);
  });
  document.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { if (spinning && !(e.target.closest && e.target.closest('textarea, input'))) { e.preventDefault(); skip(); } } });
  big(mount, $('bigOpen'), $('bigClose'));
  keepWork(() => !!spinning || drawnList.length > 0 || $('lines').value.trim() !== '');
  setMode('nums');
  window.LuokkaWheel = { state: () => ({ mode, items: items.map((x) => x.text), out: [...out], angle, drawn: drawnList.slice(), spinning: !!spinning }) };
})();
