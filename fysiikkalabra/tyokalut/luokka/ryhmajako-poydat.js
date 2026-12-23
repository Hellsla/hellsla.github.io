/* Luokkahuonetyökalut, PR 3 (work queue 79.3b, teacher's wish via the coordinator): the group maker as a table map.
   Tables on a free area, 2, 3 or 4 seats each, a name and a colour for each table; the students are numbers by default (an own
   list only in memory, like the list view). A table is moved by dragging (mouse or touch), with the arrow keys on its Siirrä
   button, or with the four arrow buttons of the selected table (dragging is never the only way). Random split, split again,
   lock a table so it keeps its seats, a large view for the projector, and a picture of the whole map as PNG or SVG made here
   with canvas / plain SVG text. Nothing is stored (not even the names) and nothing is sent: a download is a local file. */
(() => {
  'use strict';
  const mount = document.getElementById('tool');
  if (!mount || !window.LuokkaGroups) return;
  const { LANG, el, esc, say, keepWork, COLOURS } = window.LuokkaUI, R = window.LuokkaRandom, G = window.LuokkaGroups;
  const T = {
    fi: { view: 'Näkymä', lists: 'Ryhmät', tables: 'Pöydät', tcount: 'Pöytiä', seats: 'Paikkoja pöydässä', place: 'Jaa pöytiin', again: 'Jaa uudelleen',
      png: 'Lataa PNG', svg: 'Lataa SVG', sel: 'Valittu pöytä', table: 'Pöytä {n}', tname: 'Pöydän {n} nimi', move: 'Siirrä', moveLbl: 'Siirrä pöytää: {t}',
      left: 'Vasemmalle', right: 'Oikealle', up: 'Ylös', down: 'Alas', lock: 'Lukitse pöytä', locked: 'Lukittu', colour: 'Väri', seatsOf: 'Paikkoja', free: 'vapaa',
      few: 'Paikkoja {s}, jaettavia {n}', add: 'Lisää pöytä', del: 'Poista viimeinen pöytä', map: 'Pöytäkartta', done: 'Jaettu {t} pöytään', empty: 'Tyhjä paikka', unseated: 'Ilman paikkaa: {n}' },
    en: { view: 'View', lists: 'Groups', tables: 'Tables', tcount: 'Tables', seats: 'Seats per table', place: 'Seat at tables', again: 'Seat again',
      png: 'Download PNG', svg: 'Download SVG', sel: 'Selected table', table: 'Table {n}', tname: 'Name of table {n}', move: 'Move', moveLbl: 'Move the table: {t}',
      left: 'Left', right: 'Right', up: 'Up', down: 'Down', lock: 'Lock the table', locked: 'Locked', colour: 'Colour', seatsOf: 'Seats', free: 'free',
      few: 'Seats {s}, people {n}', add: 'Add a table', del: 'Remove the last table', map: 'Table map', done: 'Seated at {t} tables', empty: 'Empty seat', unseated: 'Without a seat: {n}' },
  }[LANG];
  const f = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
  const $ = (id) => document.getElementById(id);
  const cn = (i) => COLOURS[i][LANG === 'en' ? 1 : 0];
  const MAXT = 24;

  // ---- the extra controls -----------------------------------------------------------------------------------
  const head = mount.querySelector('.tool-head');
  head.insertBefore(el('div', { class: 'seg', role: 'group', 'aria-label': T.view, id: 'viewseg' },
    `<button type="button" id="v-lists" aria-pressed="true">${esc(T.lists)}</button><button type="button" id="v-tables" aria-pressed="false">${esc(T.tables)}</button>`), $('bigOpen'));
  const panel = mount.querySelector('.panel');
  const tpanel = el('div', { class: 'table-only tpanel' },
    `<div class="field"><span class="lbl" id="tcl">${esc(T.tcount)}</span><div class="row"><button type="button" class="btn sq" id="tdel" aria-label="${esc(T.del)}">−</button><output class="count" id="tcount" aria-labelledby="tcl"></output><button type="button" class="btn sq" id="tadd" aria-label="${esc(T.add)}">+</button></div></div>` +
    `<div class="field"><span class="lbl" id="sl">${esc(T.seats)}</span><div class="seg" role="group" aria-labelledby="sl" id="allseats">${[2, 3, 4].map((n) => `<button type="button" data-n="${n}" aria-pressed="${n === 4}">${n}</button>`).join('')}</div></div>` +
    `<div class="row"><button type="button" class="btn primary" id="place">${esc(T.place)}</button></div>` +
    `<div class="row"><button type="button" class="btn" id="png">${esc(T.png)}</button><button type="button" class="btn" id="svg">${esc(T.svg)}</button></div>` +
    `<div class="editor" role="group" aria-labelledby="edh"><b id="edh"></b>` +
    `<div class="seg" role="group" aria-label="${esc(T.seatsOf)}" id="myseats">${[2, 3, 4].map((n) => `<button type="button" data-n="${n}" aria-pressed="false">${n}</button>`).join('')}</div>` +
    `<div class="swatches" role="group" aria-label="${esc(T.colour)}" id="mycol">${COLOURS.map((c, i) => `<button type="button" class="sw" data-c="${i}" style="--c:${c[2]};--ink:${c[3]}" aria-pressed="false" aria-label="${esc(cn(i))}" title="${esc(cn(i))}"></button>`).join('')}</div>` +
    `<button type="button" class="btn" id="lock" aria-pressed="false">${esc(T.lock)}</button>` +
    `<div class="dpad" role="group" aria-label="${esc(T.move)}"><button type="button" class="btn sq" data-d="u" aria-label="${esc(T.up)}">↑</button><button type="button" class="btn sq" data-d="l" aria-label="${esc(T.left)}">←</button><button type="button" class="btn sq" data-d="d" aria-label="${esc(T.down)}">↓</button><button type="button" class="btn sq" data-d="r" aria-label="${esc(T.right)}">→</button></div></div>`);
  panel.insertBefore(tpanel, $('msg'));
  const mapSec = el('section', { class: 'table-only mapsec', 'aria-label': T.map },
    '<div class="mapwrap"><div class="maparea" id="maparea"></div></div>');
  mount.querySelector('.tool-grid').appendChild(mapSec);
  const area = $('maparea');

  // ---- state ------------------------------------------------------------------------------------------------
  let tables = [], sel = 0, seatsAll = 4, nextId = 1, placed = false, drag = null;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function gridDims(n) { const cols = Math.max(1, Math.min(n, Math.ceil(Math.sqrt(n * 1.2)))); return [cols, Math.ceil(n / cols)]; }
  function slot(i, n) { const [c, r] = gridDims(n); return { x: ((i % c) + 0.5) / c * 100, y: (Math.floor(i / c) + 0.5) / r * 100 }; }
  function mk(i, n) {
    const p = slot(i, n);
    return { id: nextId++, name: f(T.table, { n: i + 1 }), colour: i % COLOURS.length, seats: seatsAll, x: p.x, y: p.y, locked: false, people: [] };
  }
  function relayout() { tables.forEach((t, i) => { if (!t.moved) { const p = slot(i, tables.length); t.x = p.x; t.y = p.y; } }); }
  const cur = () => tables[sel] || tables[0];

  // ---- the map ----------------------------------------------------------------------------------------------
  function render() {
    const [c, r] = gridDims(tables.length);
    area.style.setProperty('--cols', c); area.style.setProperty('--rows', r);
    area.innerHTML = tables.map((t, i) => {
      const chips = Array.from({ length: t.seats }, (_, k) => t.people[k] != null
        ? `<li>${esc(t.people[k])}</li>` : `<li class="empty" aria-label="${esc(T.empty)}"><span aria-hidden="true">–</span></li>`).join('');
      return `<div class="tbl${G.who() === 'list' ? ' names' : ''}${i === sel ? ' sel' : ''}${t.locked ? ' lk' : ''}" data-id="${t.id}" style="left:${t.x.toFixed(2)}%;top:${t.y.toFixed(2)}%;--c:${COLOURS[t.colour][2]};--tink:${COLOURS[t.colour][3]}">` +
        `<div class="thead"><input class="tn" type="text" maxlength="20" value="${esc(t.name)}" aria-label="${esc(f(T.tname, { n: i + 1 }))}" data-i="${i}" autocomplete="off">` +
        `<button type="button" class="thandle" data-i="${i}" aria-label="${esc(f(T.moveLbl, { t: t.name }))}" aria-pressed="${i === sel}"><span aria-hidden="true">✥</span> ${esc(T.move)}</button></div>` +
        `<ul class="tseats">${chips}</ul>${t.locked ? `<p class="tlock">${esc(T.locked)}</p>` : ''}</div>`;
    }).join('');
    $('tcount').textContent = tables.length; $('tadd').disabled = tables.length >= MAXT; $('tdel').disabled = tables.length <= 1;
    editor();
    area.classList.toggle('names', G.who() === 'list');
    unseated();
  }
  // after a seat or a table has been taken away, say at once how many are left without a seat
  function unseated() {
    if (!placed || mount.dataset.view !== 'tables') return;
    const seated = new Set(tables.flatMap((t) => t.people)), n = G.people().filter((p) => !seated.has(p)).length, msg = $('msg');
    const text = n ? f(T.unseated, { n }) : '';
    if (msg.textContent !== text) msg.textContent = text;
  }
  function editor() {
    const t = cur(); if (!t) return;
    $('edh').textContent = T.sel + ': ' + (t.name.trim() || f(T.table, { n: tables.indexOf(t) + 1 }));
    $('myseats').querySelectorAll('button').forEach((b) => { b.setAttribute('aria-pressed', +b.dataset.n === t.seats); b.disabled = t.locked; });
    $('mycol').querySelectorAll('.sw').forEach((b) => { const on = +b.dataset.c === t.colour; b.setAttribute('aria-pressed', on); b.textContent = on ? '✓' : ''; });
    const lk = $('lock'); lk.setAttribute('aria-pressed', t.locked); lk.textContent = T.lock;
    $('allseats').querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.n === seatsAll));
  }
  function select(i) { if (i === sel) return; sel = i; area.querySelectorAll('.tbl').forEach((n, k) => { n.classList.toggle('sel', k === i); n.querySelector('.thandle').setAttribute('aria-pressed', k === i); }); editor(); }

  // ---- the split --------------------------------------------------------------------------------------------
  function place() {
    const ppl = G.people(), msg = $('msg'); msg.textContent = '';
    const keep = new Set(); tables.forEach((t) => { t.people = t.people.filter((p) => ppl.includes(p)); if (t.locked) t.people.forEach((p) => keep.add(p)); });
    const pool = ppl.filter((p) => !keep.has(p)), free = tables.filter((t) => !t.locked);
    const sz = R.spread(pool.length, free.map((t) => t.seats));
    if (!sz) { msg.textContent = f(T.few, { s: free.reduce((a, t) => a + t.seats, 0), n: pool.length }); return; }
    past.push({ placed, people: new Map(tables.map((t) => [t.id, t.people.slice()])) });
    const mixed = R.shuffle(pool); let k = 0;
    free.forEach((t, i) => { t.people = mixed.slice(k, k + sz[i]); k += sz[i]; });
    placed = true; $('place').textContent = T.again; render();
    say(f(T.done, { t: tables.length }));
  }

  // Kumoa in the large view: who sat where before the last seating
  const past = [];
  function undo() {
    const p = past.pop(); if (!p) return;
    tables.forEach((t) => { t.people = (p.people.get(t.id) || []).slice(0, t.seats); });
    placed = p.placed; $('place').textContent = placed ? T.again : T.place; render();
  }

  // ---- dragging, keys, arrow buttons ------------------------------------------------------------------------
  function put(t, x, y) {
    const n = area.querySelector(`.tbl[data-id="${t.id}"]`), ar = area.getBoundingClientRect();
    const hx = n ? n.offsetWidth / 2 / ar.width * 100 : 5, hy = n ? n.offsetHeight / 2 / ar.height * 100 : 5;
    t.x = clamp(x, hx, 100 - hx); t.y = clamp(y, hy, 100 - hy); t.moved = true;
    if (n) { n.style.left = t.x.toFixed(2) + '%'; n.style.top = t.y.toFixed(2) + '%'; }
  }
  area.addEventListener('pointerdown', (e) => {
    const h = e.target.closest('.thandle'); if (!h || (e.button != null && e.button > 0)) return;
    const i = +h.dataset.i, t = tables[i], ar = area.getBoundingClientRect();
    select(i);
    drag = { t, dx: t.x - (e.clientX - ar.left) / ar.width * 100, dy: t.y - (e.clientY - ar.top) / ar.height * 100 };
    try { h.setPointerCapture(e.pointerId); } catch (x) { /* ignore */ }
    e.preventDefault();
  });
  area.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const ar = area.getBoundingClientRect();
    put(drag.t, (e.clientX - ar.left) / ar.width * 100 + drag.dx, (e.clientY - ar.top) / ar.height * 100 + drag.dy);
  });
  const end = () => { drag = null; };
  area.addEventListener('pointerup', end); area.addEventListener('pointercancel', end);
  const DIR = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
  area.addEventListener('keydown', (e) => {
    const h = e.target.closest('.thandle'); if (!h || !DIR[e.key]) return;
    e.preventDefault();
    const t = tables[+h.dataset.i], st = e.shiftKey ? 10 : 2;
    put(t, t.x + DIR[e.key][0] * st, t.y + DIR[e.key][1] * st);
  });
  area.addEventListener('focusin', (e) => { const n = e.target.closest('.tbl'); if (n) select([...area.children].indexOf(n)); });
  area.addEventListener('input', (e) => {
    if (!e.target.classList.contains('tn')) return;
    const i = +e.target.dataset.i; tables[i].name = e.target.value;
    const hd = area.children[i].querySelector('.thandle'); hd.setAttribute('aria-label', f(T.moveLbl, { t: tables[i].name || f(T.table, { n: i + 1 }) })); if (i === sel) editor();
  });
  tpanel.querySelector('.dpad').addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return; const t = cur(), d = { l: [-3, 0], r: [3, 0], u: [0, -3], d: [0, 3] }[b.dataset.d];
    put(t, t.x + d[0], t.y + d[1]);
  });

  // ---- settings ---------------------------------------------------------------------------------------------
  $('allseats').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; seatsAll = +b.dataset.n; tables.forEach((t) => { if (!t.locked) { t.seats = seatsAll; t.people = t.people.slice(0, t.seats); } }); render(); });
  $('myseats').addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b || b.disabled) return; const t = cur(); t.seats = +b.dataset.n; t.people = t.people.slice(0, t.seats); render(); });
  $('mycol').addEventListener('click', (e) => { const b = e.target.closest('.sw'); if (!b) return; cur().colour = +b.dataset.c; render(); });
  $('lock').addEventListener('click', () => { const t = cur(); t.locked = !t.locked; render(); });
  $('tadd').addEventListener('click', () => { if (tables.length >= MAXT) return; tables.push(mk(tables.length, tables.length + 1)); relayout(); render(); });
  $('tdel').addEventListener('click', () => { if (tables.length <= 1) return; tables.pop(); sel = Math.min(sel, tables.length - 1); relayout(); render(); });
  $('place').addEventListener('click', place);

  // ---- views ------------------------------------------------------------------------------------------------
  function view(v) {
    mount.dataset.view = v;
    $('v-lists').setAttribute('aria-pressed', v === 'lists'); $('v-tables').setAttribute('aria-pressed', v === 'tables');
    if (v === 'tables' && !tables.length) {
      const n = Math.max(1, Math.ceil(G.people().length / seatsAll));
      for (let i = 0; i < n; i++) tables.push(mk(i, n));
      render(); place();
    }
    $('msg').textContent = '';
    unseated();
  }
  $('v-lists').addEventListener('click', () => view('lists'));
  $('v-tables').addEventListener('click', () => view('tables'));
  mount.dataset.view = 'lists';
  keepWork(() => tables.some((t) => t.locked || t.moved));

  // ---- the picture of the map (PNG, SVG) --------------------------------------------------------------------
  // one list of shapes and texts, drawn by canvas for the PNG and written as SVG text for the SVG: the same picture
  const fit = (t, size, max) => { const cap = Math.max(1, Math.floor(max / (size * 0.62))); return t.length > cap ? t.slice(0, Math.max(1, cap - 1)) + '…' : t; };
  function scene() {
    const ar = area.getBoundingClientRect(), W = 1920, S = W / ar.width, H = Math.round(ar.height * S), out = [{ k: 'rect', x: 0, y: 0, w: W, h: H, fill: '#ffffff' }];
    tables.forEach((t, i) => {
      const n = area.children[i], r = n.getBoundingClientRect(), hd = n.querySelector('.thead').getBoundingClientRect();
      const x = (r.left - ar.left) * S, y = (r.top - ar.top) * S, w = r.width * S, h = r.height * S, hh = hd.height * S, c = COLOURS[t.colour];
      out.push({ k: 'rect', x, y, w, h, rx: 18 * S / 1.4, fill: '#ffffff', stroke: c[2], sw: 4 * S / 1.4 });
      out.push({ k: 'rect', x, y, w, h: hh, rx: 16 * S / 1.4, fill: c[2] });
      out.push({ k: 'text', x: x + w / 2, y: y + hh / 2, size: 22 * S / 1.4, weight: 900, anchor: 'middle', fill: c[3], t: fit(t.name.trim() || f(T.table, { n: i + 1 }), 22 * S / 1.4, w - 24 * S), max: w - 12 * S });
      [...n.querySelectorAll('.tseats li')].forEach((li) => {
        const b = li.getBoundingClientRect(), bx = (b.left - ar.left) * S, by = (b.top - ar.top) * S, bw = b.width * S, bh = b.height * S, empty = li.classList.contains('empty');
        out.push({ k: 'rect', x: bx, y: by, w: bw, h: bh, rx: 10 * S / 1.4, fill: empty ? '#ffffff' : '#fde4ee', stroke: empty ? '#8895b3' : null, sw: 2 * S / 1.4, dash: empty });
        if (!empty) out.push({ k: 'text', x: bx + bw / 2, y: by + bh / 2, size: 20 * S / 1.4, weight: 900, anchor: 'middle', fill: '#012169', t: fit(li.textContent, 20 * S / 1.4, bw - 10 * S), max: bw - 6 * S });
      });
      if (t.locked) out.push({ k: 'text', x: x + w / 2, y: y + h - 14 * S / 1.4, size: 15 * S / 1.4, weight: 700, anchor: 'middle', fill: '#3c4563', t: T.locked, max: w });
    });
    return { W, H, shapes: out };
  }
  function save(blob, name) {
    const u = URL.createObjectURL(blob), a = el('a', { href: u, download: name });
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 2000);
  }
  async function exportPng() {
    try { await Promise.all(['900 20px Lato', '700 20px "Work Sans"'].map((s) => document.fonts.load(s))); } catch (x) { /* system font */ }
    const sc = scene(), cv = document.createElement('canvas'); cv.width = sc.W; cv.height = sc.H;
    const g = cv.getContext('2d');
    const rr = (s) => { g.beginPath(); if (g.roundRect) g.roundRect(s.x, s.y, s.w, s.h, s.rx || 0); else g.rect(s.x, s.y, s.w, s.h); };
    for (const s of sc.shapes) {
      if (s.k === 'rect') { rr(s); g.fillStyle = s.fill; g.fill(); if (s.stroke) { g.setLineDash(s.dash ? [8, 6] : []); g.lineWidth = s.sw; g.strokeStyle = s.stroke; g.stroke(); g.setLineDash([]); } }
      else { g.font = `${s.weight} ${s.size}px Lato, Arial, sans-serif`; g.fillStyle = s.fill; g.textAlign = s.anchor === 'middle' ? 'center' : 'left'; g.textBaseline = 'middle'; g.fillText(s.t, s.x, s.y, s.max); }
    }
    cv.toBlob((b) => save(b, 'luokka-poytakartta.png'), 'image/png');
  }
  function exportSvg() {
    const sc = scene(), n2 = (v) => (+v).toFixed(1);
    const body = sc.shapes.map((s) => s.k === 'rect'
      ? `<rect x="${n2(s.x)}" y="${n2(s.y)}" width="${n2(s.w)}" height="${n2(s.h)}" rx="${n2(s.rx || 0)}" fill="${s.fill}"${s.stroke ? ` stroke="${s.stroke}" stroke-width="${n2(s.sw)}"${s.dash ? ' stroke-dasharray="8 6"' : ''}` : ''}/>`
      : `<text x="${n2(s.x)}" y="${n2(s.y)}" font-family="Lato, Arial, sans-serif" font-weight="${s.weight}" font-size="${n2(s.size)}" text-anchor="${s.anchor}" dominant-baseline="central" fill="${s.fill}">${esc(s.t)}</text>`).join('\n');
    save(new Blob([`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${sc.W} ${sc.H}" width="${sc.W}" height="${sc.H}">\n${body}\n</svg>\n`], { type: 'image/svg+xml' }), 'luokka-poytakartta.svg');
  }
  $('png').addEventListener('click', exportPng);
  $('svg').addEventListener('click', exportSvg);

  window.LuokkaTables = { undo, canUndo: () => past.length > 0, state: () => ({ view: mount.dataset.view, sel, seatsAll, tables: tables.map((t) => ({ name: t.name, colour: t.colour, seats: t.seats, x: t.x, y: t.y, locked: t.locked, people: t.people.slice() })) }) };
})();
