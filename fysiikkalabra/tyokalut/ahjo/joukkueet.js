/* Ahjo – opettajan työkalut, PR 3 (work queue 79.3, BRIEF 4 G): team scores.
   2–8 teams with editable names and a colour each, + and − for every team, undo, a large scoreboard. A team is told apart
   by its symbol, its name and its place in the list, never by colour alone; the colours are only a help.
   The teams are groups, not people: no student's name or score is kept. Nothing is stored (no localStorage, cookie,
   IndexedDB) and nothing is sent; closing the page clears everything. */
(() => {
  'use strict';
  const { LANG, el, esc, say, big } = window.AhjoUI;
  const T = {
    fi: { h1: 'Joukkueiden pisteet', teams: 'Joukkueita', add: 'Lisää joukkue', del: 'Poista viimeinen joukkue', step: 'Askel', undo: 'Kumoa', reset: 'Nollaa pisteet',
      bigOpen: 'Koko näyttö', bigClose: 'Sulje', name: 'Joukkueen {n} nimi', colour: 'Väri', team: 'Joukkue {n}', plus: '+{s}: {t}', minus: '−{s}: {t}',
      pts: '{t}: {p} pistettä', undone: 'Kumottu: {t} {d}', nothing: 'Ei kumottavaa', rank: 'Sija {r}', zero: 'Pisteet nollattu', removed: 'Joukkue poistettu', added: 'Joukkue lisätty',
      tmp: 'Joukkueet ja pisteet ovat vain tällä sivulla', sel: 'valittu' },
    en: { h1: 'Team scores', teams: 'Teams', add: 'Add a team', del: 'Remove the last team', step: 'Step', undo: 'Undo', reset: 'Reset scores',
      bigOpen: 'Full screen', bigClose: 'Close', name: 'Name of team {n}', colour: 'Colour', team: 'Team {n}', plus: '+{s}: {t}', minus: '−{s}: {t}',
      pts: '{t}: {p} points', undone: 'Undone: {t} {d}', nothing: 'Nothing to undo', rank: 'Rank {r}', zero: 'Scores reset', removed: 'Team removed', added: 'Team added',
      tmp: 'Teams and scores are on this page only', sel: 'selected' },
  }[LANG];
  const f = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k]);
  // eight colours (name fi/en, fill, the text colour that reads on it) and eight symbols; the symbol belongs to the team's place
  const COLOURS = [
    ['punainen', 'red', '#c62d4a', '#ffffff'], ['oranssi', 'orange', '#f28c28', '#0b1638'], ['keltainen', 'yellow', '#f2c94c', '#0b1638'], ['vihreä', 'green', '#1f7a45', '#ffffff'],
    ['turkoosi', 'teal', '#0e7c86', '#ffffff'], ['sininen', 'blue', '#1d4fd8', '#ffffff'], ['violetti', 'purple', '#6b3fa0', '#ffffff'], ['vaaleanpunainen', 'pink', '#fca5c7', '#0b1638'],
  ];
  const SYMBOLS = ['●', '▲', '■', '◆', '★', '✚', '⬢', '▼'];
  const cname = (i) => COLOURS[i][LANG === 'en' ? 1 : 0];
  const MIN = 2, MAX = 8;

  const mount = document.getElementById('tool');
  mount.innerHTML =
    `<div class="tool-head"><h1>${esc(T.h1)}</h1><button type="button" class="btn ghost" id="bigOpen" aria-expanded="false">${esc(T.bigOpen)}</button><button type="button" class="btn ghost bigonly" id="bigClose">${esc(T.bigClose)}</button></div>` +
    `<section class="bar-panel" aria-label="${esc(T.teams)}"><div class="row">` +
    `<span class="lbl cfg" id="tl">${esc(T.teams)}</span><button type="button" class="btn sq cfg" id="del" aria-label="${esc(T.del)}">−</button><output class="count cfg" id="count" aria-labelledby="tl"></output><button type="button" class="btn sq cfg" id="add" aria-label="${esc(T.add)}">+</button>` +
    `<span class="lbl" id="sl">${esc(T.step)}</span><div class="seg" role="group" aria-labelledby="sl" id="steps"></div>` +
    `<button type="button" class="btn" id="undo">${esc(T.undo)}</button><button type="button" class="btn cfg" id="reset">${esc(T.reset)}</button></div></section>` +
    `<ol class="teams" id="teams"></ol><p class="muted note panel">${esc(T.tmp)}</p>`;

  const $ = (id) => document.getElementById(id);
  let teams = [], step = 1, history = [], nextId = 1;
  const newTeam = (i) => ({ id: nextId++, name: f(T.team, { n: i + 1 }), colour: i % COLOURS.length, score: 0 });
  for (let i = 0; i < 4; i++) teams.push(newTeam(i));
  $('steps').innerHTML = [1, 5, 10].map((s) => `<button type="button" data-step="${s}" aria-pressed="${s === 1}">${s}</button>`).join('');

  const tname = (t, i) => (t.name.trim() || f(T.team, { n: i + 1 }));
  // competition ranking: equal scores share a place
  const rankOf = (t) => 1 + teams.filter((o) => o.score > t.score).length;

  function render(keepFocus) {
    const act = document.activeElement, focusKey = keepFocus && act && act.dataset ? act.dataset.k : null;
    $('count').textContent = teams.length;
    $('teams').style.setProperty('--rows', teams.length > 4 ? 2 : 1);
    $('add').disabled = teams.length >= MAX; $('del').disabled = teams.length <= MIN;
    $('undo').disabled = history.length === 0;
    $('teams').innerHTML = teams.map((t, i) => {
      const [, , fill, ink] = COLOURS[t.colour], nm = tname(t, i);
      const sw = COLOURS.map((c, ci) => `<button type="button" class="sw" data-k="c${t.id}-${ci}" data-c="${ci}" data-t="${t.id}" style="--c:${c[2]};--ink:${c[3]}" aria-pressed="${ci === t.colour}" aria-label="${esc(c[LANG === 'en' ? 1 : 0])}" title="${esc(c[LANG === 'en' ? 1 : 0])}">${ci === t.colour ? '✓' : ''}</button>`).join('');
      return `<li class="team" data-t="${t.id}" style="--c:${fill};--tink:${ink}">` +
        `<div class="tag"><span class="sym" aria-hidden="true">${SYMBOLS[i]}</span><span class="rank">${esc(f(T.rank, { r: rankOf(t) }))}</span></div>` +
        `<label class="sr" for="nm${t.id}">${esc(f(T.name, { n: i + 1 }))}</label><input class="tname" id="nm${t.id}" data-k="n${t.id}" data-t="${t.id}" type="text" maxlength="24" value="${esc(t.name)}" autocomplete="off">` +
        `<div class="score" aria-hidden="true">${t.score}</div>` +
        `<div class="pm"><button type="button" class="btn sq" data-k="m${t.id}" data-m="${t.id}" aria-label="${esc(f(T.minus, { s: step, t: nm }))}">−${step}</button><button type="button" class="btn sq plus" data-k="p${t.id}" data-p="${t.id}" aria-label="${esc(f(T.plus, { s: step, t: nm }))}">+${step}</button></div>` +
        `<div class="swatches panel" role="group" aria-label="${esc(T.colour + ': ' + cname(t.colour))}">${sw}</div></li>`;
    }).join('');
    if (focusKey) { const n = document.querySelector(`[data-k="${focusKey}"]`); if (n) n.focus(); }
  }

  const find = (id) => teams.findIndex((t) => t.id === +id);
  function change(id, d) {
    const i = find(id); if (i < 0) return;
    teams[i].score += d; history.push({ type: 'score', id: teams[i].id, d });
    render(true); say(f(T.pts, { t: tname(teams[i], i), p: teams[i].score }));
  }
  function undo() {
    const h = history.pop(); if (!h) { say(T.nothing); return; }
    if (h.type === 'score') { const i = find(h.id); if (i >= 0) { teams[i].score -= h.d; say(f(T.undone, { t: tname(teams[i], i), d: (h.d > 0 ? '+' : '−') + Math.abs(h.d) })); } }
    else if (h.type === 'reset') { h.prev.forEach(([id, s]) => { const i = find(id); if (i >= 0) teams[i].score = s; }); say(T.undo + ': ' + T.reset); }
    else if (h.type === 'add') { teams = teams.filter((t) => t.id !== h.id); say(T.removed); }
    else if (h.type === 'remove') { teams.push(h.team); say(T.added); }
    render(true);
  }
  $('teams').addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.p) change(b.dataset.p, step);
    else if (b.dataset.m) change(b.dataset.m, -step);
    else if (b.dataset.c != null) { const i = find(b.dataset.t); if (i >= 0) { teams[i].colour = +b.dataset.c; render(true); } }
  });
  $('teams').addEventListener('input', (e) => {
    if (!e.target.classList.contains('tname')) return;
    const i = find(e.target.dataset.t); if (i < 0) return;
    teams[i].name = e.target.value;
    const nm = tname(teams[i], i), li = e.target.closest('li');
    li.querySelector('[data-p]').setAttribute('aria-label', f(T.plus, { s: step, t: nm }));
    li.querySelector('[data-m]').setAttribute('aria-label', f(T.minus, { s: step, t: nm }));
  });
  $('add').addEventListener('click', () => { if (teams.length >= MAX) return; const t = newTeam(teams.length); teams.push(t); history.push({ type: 'add', id: t.id }); render(); say(T.added); });
  $('del').addEventListener('click', () => { if (teams.length <= MIN) return; const t = teams.pop(); history.push({ type: 'remove', team: t }); render(); say(T.removed); });
  $('undo').addEventListener('click', undo);
  $('reset').addEventListener('click', () => {
    if (!teams.some((t) => t.score)) return;
    history.push({ type: 'reset', prev: teams.map((t) => [t.id, t.score]) }); teams.forEach((t) => { t.score = 0; }); render(true); say(T.zero);
  });
  $('steps').addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return;
    step = +b.dataset.step; $('steps').querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', +x.dataset.step === step)); render(false); b.focus();
  });
  big(mount, $('bigOpen'), $('bigClose'));
  render();
  window.AhjoTeams = { state: () => ({ teams: teams.map((t) => ({ name: t.name, score: t.score, colour: t.colour })), history: history.length, step }) };
})();
