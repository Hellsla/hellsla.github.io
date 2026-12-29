/* Learning guidance, step 4 (work queue 115, B 1152, B 1166), a pilot behind the trial switch of harjoittelu.js
   (?ohjaus=1; ?ohjaus=0 switches it off): on the module page of a goal map, a chapter's column of the Oma itsearvio grid
   opens its goals (own rating in words, what practice shows, one sentence of advice, links, the next task), and Oma
   eteneminen gets a closed box Harjoittelun tulokset. Without the switch the page is as before. Reads only what this
   browser holds (the self-assessment and harjoittelu records), writes nothing, sends nothing. build.py puts the goal map,
   the task numbers and the texts into #fl-ohjaus; the statements and level names are the page's own. */
(() => {
  const SWITCH = 'ruukkilabra:ohjaus-kokeilu', KEY = 'ruukkilabra:harjoittelu';
  try {
    const q = new URLSearchParams(location.search).get('ohjaus');
    if (q === '1') localStorage.setItem(SWITCH, '1');
    if (q === '0') localStorage.removeItem(SWITCH);
    if (localStorage.getItem(SWITCH) !== '1') return;
  } catch (e) { return; }
  const json = (id) => { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return null; } };
  const D = json('fl-ohjaus'), C = json('fl-course'), L = (json('fl-strings') || {}).js || {};
  const box = document.getElementById('oma-itsearvio');
  if (!D || !C || !box) return;
  // the limits of the advice (suunnitelma.md): several own tasks, repeated difficulties, a goal with too few tasks
  const SEVERAL = 3, REPEATED = 2, THIN = 3;
  const S = (k, v) => String(D.t[k] || '').replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m));
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const obj = (v) => !!v && typeof v === 'object' && !Array.isArray(v);
  const read = (k) => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  const records = () => { const v = read(KEY); return obj(v) && v.v === 1 && obj(v.tasks) ? v.tasks : {}; };
  const level = (ch, k) => { const v = read('ruukkilabra:itsearvio:' + ch), it = v && v.items && v.items['tavoite-' + k]; return it && /^[abcdx]$/.test(it.level) ? it.level : ''; };
  const pad = (n) => String(n).padStart(2, '0');
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  const outcome = (r) => (obj(r) && /^(own|hint|sol|todo|saved)$/.test(r.c) ? r.c : '');

  const count = (ids, all) => { const n = { own: 0, hint: 0, sol: 0, todo: 0, saved: 0 }; ids.forEach((id) => { const c = outcome(all[id]); if (c) n[c]++; }); return n; };
  const advice = (lv, goal, all) => {
    const n = count(goal.main, all), known = n.own + n.hint + n.sol + n.todo, hard = n.todo + n.sol >= REPEATED, knows = lv === 'a' || lv === 'b';
    if (!known) return 'rec_start';
    if (hard) return knows ? 'rec_check' : 'rec_revise';
    if (goal.main.length < THIN) return 'rec_thin';
    if (n.own >= SEVERAL) return knows ? 'rec_move_on' : 'rec_one_more';
    return 'rec_few';
  };
  // the next task of a goal: one to practise; after a solution looked at, a basic one; then a new one, one solved with a hint,
  // else the one practised longest ago. A choice missed today is not offered again the same day.
  const next = (goal, all) => {
    const now = today(), rec = (id) => (obj(all[id]) ? all[id] : null);
    const open = goal.main.filter((id) => { const r = rec(id); return !(r && obj(r.day) && r.day.d === now && Array.isArray(r.day.x) && r.day.x.length); });
    const ids = open.length ? open : goal.main, is = (c) => ids.find((id) => outcome(rec(id)) === c);
    const basic = is('sol') && ids.find((id) => /-L1-\d+$/.test(id) && !['own', 'sol'].includes(outcome(rec(id))));
    return is('todo') || basic || ids.find((id) => !outcome(rec(id))) || is('hint')
      || [...ids].sort((a, b) => String((rec(a) || {}).last).localeCompare(String((rec(b) || {}).last)))[0];
  };

  const chapters = () => C.chapters.filter((c) => Array.isArray(c.goals) && c.goals.length);
  let chosen = null; const opened = new Set();
  const panel = el('div', 'oh-panel'); panel.id = 'oh-paneeli'; panel.hidden = true;

  const goalRow = (ch, map, k, text, all) => {
    const goal = map.goals[k - 1], lv = level(ch.id, k), d = el('details', 'oh-goal'), id = ch.id + '-' + k;
    d.open = opened.has(id); d.addEventListener('toggle', () => { opened[d.open ? 'add' : 'delete'](id); });
    d.append(el('summary', null, text));
    const body = el('div', 'oh-body'); d.append(body);
    const line = (label, value) => { const p = el('p'); p.append(el('span', 'oh-lbl', label), ' ' + value); body.append(p); };
    line(S('mx_self'), lv ? String(L['sa_' + lv + '_short'] || '') : S('mx_none'));
    const n = count(goal.main, all), parts = ['own', 'hint', 'sol', 'todo'].filter((c) => n[c]).map((c) => S('mx_' + c + '_n', { n: n[c] }));
    line(S('mx_practice'), parts.join(', ') || S('mx_no_data'));
    body.append(el('p', 'oh-rec', S(advice(lv, goal, all))));
    const links = el('p', 'oh-links'), link = (key, hash, cls, v) => { const a = el('a', cls, S(key, v)); a.href = ch.id + '.html#' + hash; return a; };
    links.append(link('mx_theory', goal.theory ? 'teoria-t' + k : 'selita'));
    if (goal.sim) links.append(link('mx_sim', goal.sim));
    if (goal.example) links.append(link('mx_example', goal.example));
    body.append(links);
    const tid = next(goal, all);
    if (tid && D.nums[tid]) { const p = el('p'); p.append(link('mx_practise', tid, 'oh-go', { num: D.nums[tid] })); body.append(p); }
    return d;
  };

  const drawPanel = () => {
    const ch = chapters().find((c) => c.id === chosen), map = ch && D.chapters[ch.id];
    panel.hidden = !map;
    if (!map) { panel.replaceChildren(); return; }
    const all = records();
    panel.replaceChildren(el('h3', null, map.title), ...ch.goals.slice(0, map.goals.length).map((text, i) => goalRow(ch, map, i + 1, text, all)));
  };

  // the grid of omaarvio.js: every cell placed by hand, so that a button can lie over a chapter's whole column
  const upgrade = () => {
    const grid = box.querySelector('.sm-grid');
    if (!grid || grid.dataset.oh) return;
    grid.dataset.oh = '1'; grid.setAttribute('role', 'group');
    const chs = chapters(), cols = chs.length + 1, kids = [...grid.children];
    kids.forEach((c, i) => {
      c.style.gridColumn = String((i % cols) + 1); c.style.gridRow = String(Math.floor(i / cols) + 1);
      if (c.classList.contains('sm-cell') && !c.classList.contains('sm-gap')) { c.setAttribute('role', 'img'); c.setAttribute('aria-label', c.title); }
    });
    chs.forEach((ch, i) => {
      if (!D.chapters[ch.id]) return;
      const b = el('button', 'oh-col'); b.type = 'button'; b.style.gridColumn = String(i + 2); b.style.gridRow = '1 / span ' + Math.ceil(kids.length / cols);
      b.dataset.ch = ch.id; b.setAttribute('aria-label', S('mx_col', { ch: ch.n })); b.setAttribute('aria-controls', panel.id);
      b.setAttribute('aria-expanded', String(chosen === ch.id));
      b.addEventListener('click', () => {
        chosen = chosen === ch.id ? null : ch.id;
        grid.querySelectorAll('.oh-col').forEach((x) => x.setAttribute('aria-expanded', String(x.dataset.ch === chosen)));
        drawPanel();
      });
      grid.append(b);
    });
  };

  const drawResults = () => {
    const host = document.getElementById('oma-eteneminen');
    if (!host) return;
    const all = records(), ids = [...new Set(Object.values(D.chapters).flatMap((c) => c.goals.flatMap((g) => g.main.concat(g.secondary))))].filter((id) => D.nums[id]);
    const n = count(ids, all), old = host.querySelector('.oh-res'), open = !!old && old.open;
    if (old) old.remove();
    if (!Object.values(n).some(Boolean)) return;
    const d = el('details', 'oh-res'); d.open = open; d.append(el('summary', null, S('res_title')));
    const ul = el('ul'); d.append(ul);
    [['own', 'res_own'], ['hint', 'res_hint'], ['sol', 'res_sol'], ['todo', 'res_todo'], ['saved', 'res_none']].forEach(([c, key]) => {
      const li = el('li'); li.append(el('b', null, String(n[c])), ' ' + S(key)); ul.append(li);
    });
    const again = ids.find((id) => outcome(all[id]) === 'todo') || ids.find((id) => outcome(all[id]) === 'sol');
    if (again) { const p = el('p'), a = el('a', 'oh-go', S('res_again')); a.href = again.replace(/-L\d+-\d+$/, '') + '.html#' + again; p.append(a); d.append(p); }
    host.append(d);
  };

  const draw = () => { upgrade(); const map = box.querySelector('.sm-map'); if (map && panel.previousElementSibling !== map) map.after(panel); drawPanel(); drawResults(); };
  document.addEventListener('fl:selfmap', draw);
  window.addEventListener('storage', (e) => { if (!e.key || e.key === KEY) draw(); });
  window.addEventListener('pageshow', (e) => { if (e.persisted) draw(); });
})();
