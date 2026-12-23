/* Luokkahuonetyökalut, PR 3 (work queue 79.3, BRIEF 4 E): the group maker.
   The number of students and either the number of groups or the size of a group; random; the groups are as even as they
   can be (sizes differ by at most one). The default is numbers 1..N: temporary labels, no names. An own list (names,
   if the teacher wants) is read from the box, used for the split and kept only in this page's memory: nothing is stored
   and nothing is sent. A large view shows the groups for the whole room. */
(() => {
  'use strict';
  const { LANG, el, esc, say, big, keepWork } = window.LuokkaUI, R = window.LuokkaRandom;
  const T = {
    fi: { h1: 'Ryhmäjako', who: 'Jaettavat', nums: 'Numerot', list: 'Oma lista', students: 'Oppilaita', by: 'Jako', groups: 'Ryhmien määrä', size: 'Ryhmän koko',
      value: 'Määrä', listLabel: 'Yksi per rivi', ph: 'Esimerkiksi:\nA\nB\nC', split: 'Jaa', again: 'Jaa uudelleen', bigOpen: 'Suuri näyttö', bigClose: 'Sulje',
      group: 'Ryhmä {n}', people: '{n} henkilöä', one: '1 henkilö', sizes: '{g} ryhmää: {s}', bad: 'Ryhmiä ei voi olla enemmän kuin jaettavia', badSize: 'Ryhmän koko ei voi olla suurempi kuin jaettavien määrä',
      done: 'Jaettu {g} ryhmään', tmp: 'Tilapäinen jako, ei tallenneta', short: 'Lyhennä: etunimi ja sukunimen alkukirjain', listCount: 'Rivejä: {n}', empty: 'Kirjoita vähintään kaksi riviä', redo: 'Uudelleen', undoBtn: 'Kumoa' },
    en: { h1: 'Group maker', who: 'People', nums: 'Numbers', list: 'Own list', students: 'Students', by: 'Split by', groups: 'Number of groups', size: 'Group size',
      value: 'Value', listLabel: 'One per line', ph: 'For example:\nA\nB\nC', split: 'Split', again: 'Split again', bigOpen: 'Large view', bigClose: 'Close',
      group: 'Group {n}', people: '{n} people', one: '1 person', sizes: '{g} groups: {s}', bad: 'There cannot be more groups than people', badSize: 'A group cannot be larger than the number of people',
      done: 'Split into {g} groups', tmp: 'Temporary split, not saved', short: 'Shorten: first name and initial', listCount: 'Lines: {n}', empty: 'Write at least two lines', redo: 'Again', undoBtn: 'Undo' },
  }[LANG];
  const f = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
  const MAXN = 200;

  const mount = document.getElementById('tool');
  mount.innerHTML =
    `<div class="tool-head"><h1>${esc(T.h1)}</h1><button type="button" class="btn ghost" id="bigOpen" aria-expanded="false">${esc(T.bigOpen)}</button><button type="button" class="btn bigonly" id="bigAgain">${esc(T.redo)}</button><button type="button" class="btn bigonly" id="bigUndo" disabled>${esc(T.undoBtn)}</button><button type="button" class="btn ghost bigonly" id="bigClose">${esc(T.bigClose)}</button></div>` +
    `<div class="tool-grid groups-grid"><section class="panel" aria-label="${esc(T.h1)}">` +
    `<div class="seg" role="group" aria-label="${esc(T.who)}"><button type="button" id="w-nums" aria-pressed="true">${esc(T.nums)}</button><button type="button" id="w-list" aria-pressed="false">${esc(T.list)}</button></div>` +
    `<div id="p-nums" class="field"><label for="n">${esc(T.students)}</label><input id="n" type="number" inputmode="numeric" min="2" max="${MAXN}" value="24"></div>` +
    `<div id="p-list" class="field" hidden><label for="lines">${esc(T.listLabel)}</label><textarea id="lines" rows="7" placeholder="${esc(T.ph)}"></textarea><label class="check"><input type="checkbox" id="short" checked><span>${esc(T.short)}</span></label><p class="muted" id="lc"></p></div>` +
    `<div class="seg list-only" role="group" aria-label="${esc(T.by)}"><button type="button" id="b-groups" aria-pressed="true">${esc(T.groups)}</button><button type="button" id="b-size" aria-pressed="false">${esc(T.size)}</button></div>` +
    `<div class="field list-only"><label for="v" id="vl">${esc(T.groups)}</label><input id="v" type="number" inputmode="numeric" min="1" max="${MAXN}" value="6"></div>` +
    `<div class="row list-only"><button type="button" class="btn primary" id="split">${esc(T.split)}</button></div>` +
    `<p class="muted note" id="msg" role="alert"></p><p class="muted">${esc(T.tmp)}</p></section>` +
    `<section class="result-area list-only" aria-live="off"><p class="sizes" id="sizes"></p><ol class="groups" id="out"></ol></section></div>`;

  const $ = (id) => document.getElementById(id);
  let who = 'nums', by = 'groups', done = false, asked = false;   // asked: the teacher has made a split (the first one is made by the page)

  function people() {
    if (who === 'nums') {
      const n = Math.max(0, Math.min(MAXN, parseInt($('n').value, 10) || 0));
      return Array.from({ length: n }, (_, i) => String(i + 1));
    }
    return distinct($('lines').value.split('\n').map((s) => s.trim()).filter(Boolean).slice(0, MAXN));
  }
  // two people never get the same label (the table map tells people apart by it): "Aino T" twice becomes "Aino Te" and "Aino Tu",
  // and lines that are the same all the way are numbered
  function distinct(lines) {
    const names = lines.map((l) => shortName(l, 1));
    const twice = (a) => a.filter((n) => a.indexOf(n) !== a.lastIndexOf(n));
    for (let len = 2; len <= 40; len++) {
      const same = new Set(twice(names)); if (!same.size) break;
      names.forEach((n, i) => { if (same.has(n)) names[i] = shortName(lines[i], len); });
    }
    const used = new Set();
    return names.map((n) => { let out = n; for (let k = 2; used.has(out); k++) out = `${n} (${k})`; used.add(out); return out; });
  }
  // "Aino Maria Virtanen" -> "Aino V" (first name and the initial of the last name), like Ruukkitaulu's names; one word stays
  function shortName(line, len) {
    if (!$('short').checked) return line;
    const w = line.split(/\s+/);
    return w.length < 2 ? line : w[0] + ' ' + Array.from(w[w.length - 1]).slice(0, len).map((c, i) => (i ? c : c.toUpperCase())).join('');
  }
  function doSplit() {
    const ppl = people(), msg = $('msg');
    $('lc').textContent = who === 'list' ? f(T.listCount, { n: ppl.length }) : '';
    msg.textContent = '';
    const v = parseInt($('v').value, 10);
    if (ppl.length < 2) { msg.textContent = who === 'list' ? T.empty : ''; $('out').innerHTML = ''; $('sizes').textContent = ''; return; }
    const sz = R.sizes(ppl.length, by === 'groups' ? { groups: v } : { size: v });
    if (!sz) { msg.textContent = by === 'groups' ? T.bad : T.badSize; return; }
    const g = R.deal(ppl, sz);
    if (done) past.push([$('sizes').textContent, $('out').innerHTML]);
    $('sizes').textContent = f(T.sizes, { g: sz.length, s: sz.join(', ') });
    $('out').innerHTML = g.map((members, i) =>
      `<li class="gcard"><h2>${esc(f(T.group, { n: i + 1 }))}</h2><p class="muted gcount">${esc(members.length === 1 ? T.one : f(T.people, { n: members.length }))}</p>` +
      `<ul class="chips ${who === 'nums' ? 'nums' : 'names'}">${members.map((m) => `<li>${esc(m)}</li>`).join('')}</ul></li>`).join('');
    $('split').textContent = T.again;
    done = true;
    say(f(T.done, { g: sz.length }));
  }
  // Kumoa: the earlier splits of the list view; the table map keeps its own (ryhmajako-poydat.js)
  const past = [];
  const onTables = () => mount.dataset.view === 'tables';
  function undoState() { $('bigUndo').disabled = onTables() ? !window.LuokkaTables.canUndo() : !past.length; }
  $('bigAgain').addEventListener('click', () => { if (onTables()) $('place').click(); else $('split').click(); undoState(); });
  $('bigUndo').addEventListener('click', () => {
    if (onTables()) window.LuokkaTables.undo();
    else { const p = past.pop(); if (p) { $('sizes').textContent = p[0]; $('out').innerHTML = p[1]; } }
    undoState(); say(T.undoBtn);
  });
  $('bigOpen').addEventListener('click', undoState);
  function setWho(w) {
    who = w; $('w-nums').setAttribute('aria-pressed', w === 'nums'); $('w-list').setAttribute('aria-pressed', w === 'list');
    $('p-nums').hidden = w !== 'nums'; $('p-list').hidden = w !== 'list';
    $('lc').textContent = '';
  }
  function setBy(b) {
    by = b; $('b-groups').setAttribute('aria-pressed', b === 'groups'); $('b-size').setAttribute('aria-pressed', b === 'size');
    $('vl').textContent = b === 'groups' ? T.groups : T.size;
    $('v').value = b === 'groups' ? 6 : 4;
  }
  $('w-nums').addEventListener('click', () => setWho('nums'));
  $('w-list').addEventListener('click', () => { setWho('list'); $('lines').focus(); });
  $('b-groups').addEventListener('click', () => setBy('groups'));
  $('b-size').addEventListener('click', () => setBy('size'));
  $('split').addEventListener('click', () => { asked = true; doSplit(); });
  $('short').addEventListener('change', () => { $('lc').textContent = f(T.listCount, { n: people().length }); });
  $('lines').addEventListener('input', () => { $('lc').textContent = f(T.listCount, { n: people().length }); });
  mount.addEventListener('keydown', (e) => { if (e.key === 'Enter' && e.target.tagName === 'INPUT') { e.preventDefault(); asked = true; doSplit(); } });
  big(mount, $('bigOpen'), $('bigClose'));
  doSplit();
  keepWork(() => asked || $('lines').value.trim() !== '');
  window.LuokkaGroups = { people, who: () => who, mount, groups: () => [...document.querySelectorAll('#out > li')].map((li) => [...li.querySelectorAll('.chips li')].map((x) => x.textContent)) };
})();
