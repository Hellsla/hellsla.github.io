/* Learning guidance, step 4 (work queue 115, B 1152, B 1166) (open to students since B 1243): on the module page of a goal map, a chapter's column of the Oma itsearvio grid
   opens its goals (own rating in words, what practice shows, one sentence of advice, links, the next task), and Oma
   eteneminen gets a closed box Harjoittelun tulokset.
   Step 5, only inside Näytä edistyminen: Tänään sinulle (goals with difficulties, and ones rated unsure) and the closed box
   Muistatko vielä? (goals whose revision is due), together at most three tasks a day, one per goal, no backlog. Reads only what this
   browser holds (the self-assessment and harjoittelu records) and writes only the day's choice and skips into the latter
   (plan: {d, g: [goal ids]}, skip: {d, g: [goal ids]}); nothing is sent. build.py puts the goal map,
   the task numbers and the texts into #fl-ohjaus; the statements and level names are the page's own. */
(() => {
  const KEY = 'ruukkilabra:harjoittelu';
  try { localStorage.removeItem('ruukkilabra:ohjaus-kokeilu'); } catch (e) { /* the trial's old switch */ }
  const json = (id) => { try { return JSON.parse(document.getElementById(id).textContent); } catch (e) { return null; } };
  const D = json('fl-ohjaus'), C = json('fl-course'), L = (json('fl-strings') || {}).js || {};
  const box = document.getElementById('oma-itsearvio');
  if (!D || !C || !box) return;
  // the limits of the advice (suunnitelma.md): several own tasks, repeated difficulties, a goal with too few tasks
  const SEVERAL = 3, REPEATED = 2, THIN = 3;
  // revision: days to the next one by step, and the most tasks offered in a day
  const INTERVALS = [1, 3, 7, 14, 30, 60], DAILY = 3;
  // a count never ends a line apart from its word, and a "·" goes to the next line with the words after it
  const S = (k, v) => String(D.t[k] || '').replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m)).replace(/(\d) /g, '$1\u00a0').replace(/: (?=\d+$)/, ':\u00a0').replace(/ · /g, ' ·\u00a0');
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const obj = (v) => !!v && typeof v === 'object' && !Array.isArray(v);
  const read = (k) => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  const records = () => { const v = read(KEY); return obj(v) && v.v === 1 && obj(v.tasks) ? v.tasks : {}; };
  const level = (ch, k) => { const v = read('ruukkilabra:itsearvio:' + ch), it = v && v.items && v.items['tavoite-' + k]; return it && /^[abcdx]$/.test(it.level) ? it.level : ''; };
  const pad = (n) => String(n).padStart(2, '0');
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  const outcome = (r) => (obj(r) && /^(own|hint|sol|todo|saved)$/.test(r.c) ? r.c : '');

  const count = (ids, all) => { const n = { own: 0, hint: 0, sol: 0, todo: 0, saved: 0 }; ids.forEach((id) => { const c = outcome(all[id]); if (c) n[c]++; }); return n; };
  // anything saved of a chapter: a rating, a task counted done or imported as done, a saved solution, a practice record
  const started = (ch, all) => {
    const mine = (v) => obj(v) && Object.keys(v).some((id) => id.startsWith(ch + '-'));
    const rated = read('ruukkilabra:itsearvio:' + ch), items = rated && obj(rated.items) ? Object.values(rated.items) : [], im = read('ruukkilabra:tuotu');
    return items.some((it) => it && /^[abcdx]$/.test(it.level)) || mine(all) || mine(read('ruukkilabra:tarkistettu')) || mine(read('ruukkilabra:ratkaistu')) || mine(im && im.done);
  };
  const advice = (lv, goal, all, ch) => {
    const n = count(goal.main, all), known = n.own + n.hint + n.sol + n.todo, hard = n.todo + n.sol >= REPEATED, knows = lv === 'a' || lv === 'b';
    if (!goal.main.length) return 'rec_thin';          // no task measures this goal yet
    if (!known) return started(ch, all) ? 'rec_few' : 'rec_start';   // never "start with the lesson" to one who has begun it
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
    d.append(Object.assign(el('summary', null, text), { id: 'oh-goal-' + id }));
    const body = el('div', 'oh-body'); d.append(body);
    const line = (label, value) => { const p = el('p'); p.append(el('span', 'oh-lbl', label), ' ' + value); body.append(p); };
    line(S('mx_self'), lv ? String(L['sa_' + lv + '_short'] || '') : S('mx_none'));
    const n = count(goal.main, all);   // the first part carries the verb the later ones share ("1 ratkaistu vihjeen avulla", then "1 ratkaisun avulla")
    const parts = ['own', 'hint', 'sol', 'todo'].filter((c) => n[c]).map((c, i) => S('mx_' + c + (!i && (c === 'hint' || c === 'sol') ? '_first' : '_n'), { n: n[c] }));
    line(S('mx_practice'), parts.join(', ') || S('mx_no_data'));
    body.append(el('p', 'oh-rec', S(advice(lv, goal, all, ch.id))));
    const links = el('p', 'oh-links'), link = (key, hash, cls, v) => { const a = el('a', cls, S(key, v)); a.href = ch.id + '.html#' + hash; return a; };
    links.append(link('mx_theory', goal.theory ? 'teoria-t' + k : 'selita'));
    if (goal.sim) links.append(link('mx_sim', goal.sim));
    if (goal.example) links.append(link('mx_example', goal.example.id, undefined, { n: goal.example.n }));
    body.append(links);
    const tid = next(goal, all);
    if (tid && D.nums[tid]) { const p = el('p'); p.append(link('mx_practise', tid, 'oh-go', { num: D.nums[tid] })); body.append(p); p.className = 'oh-act'; }
    return d;
  };

  // Closing gives back the place: the column's button has the focus again and the page is where it was at the opening
  let back = 0;
  const mark = () => box.querySelectorAll('.oh-col').forEach((x) => x.setAttribute('aria-expanded', String(x.dataset.ch === chosen)));
  const close = () => {
    const col = document.getElementById('oh-col-' + chosen);
    chosen = null; mark(); drawPanel();
    window.scrollTo({ top: back, behavior: 'instant' });
    if (col) col.focus({ preventScroll: true });
  };
  // Opening shows the panel: the focus to its heading, and the page moves only as far as is needed, the heading never past the top
  const show = () => {
    const head = panel.querySelector('h3');
    if (!head) return;
    head.focus({ preventScroll: true });
    const r = panel.getBoundingClientRect(), top = parseFloat(getComputedStyle(panel).scrollMarginTop) || 0;
    const by = Math.min(r.bottom - window.innerHeight, r.top - top);
    if (by > 0) window.scrollBy({ top: by, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  };
  panel.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); close(); } });
  const drawPanel = () => {
    const ch = chapters().find((c) => c.id === chosen), map = ch && D.chapters[ch.id];
    panel.hidden = !map;
    if (!map) { panel.replaceChildren(); return; }
    const all = records();
    const head = el('div', 'oh-head'), h = el('h3', null, map.title), x = el('button', 'oh-close'), goals = el('div', 'oh-goals');
    x.innerHTML = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
    h.id = 'oh-goal-h'; h.tabIndex = -1; x.id = 'oh-goal-close'; x.type = 'button';   // an id on both: a redraw gives the focus back (focusin below)
    x.setAttribute('aria-label', String(L.siirto_qr_close || '')); x.addEventListener('click', close);
    panel.setAttribute('role', 'region'); panel.setAttribute('aria-labelledby', h.id);
    head.append(h, x); goals.append(...ch.goals.slice(0, map.goals.length).map((text, i) => goalRow(ch, map, i + 1, text, all)));
    panel.replaceChildren(head, goals);
    // a chapter title may have a formula ("$pV = nRT$"): the page's KaTeX rendered only what was there on load
    if (map.title.includes('$') && window.renderMathInElement) window.renderMathInElement(h, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false });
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
      b.dataset.ch = ch.id; b.id = 'oh-col-' + ch.id; b.setAttribute('aria-label', S('mx_col', { ch: ch.n })); b.setAttribute('aria-controls', panel.id);
      b.setAttribute('aria-expanded', String(chosen === ch.id));
      b.addEventListener('click', () => {
        if (chosen === null) back = window.scrollY;
        chosen = chosen === ch.id ? null : ch.id;
        mark(); drawPanel();
        if (chosen) show();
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
      // the symbol in a column of its own, so the texts line up whether a row has one or not
      const li = el('li'), m = /^([^\p{L}\s])\s+(.*)$/u.exec(S(key)), sym = el('span', 'oh-sym', m ? m[1] : ''); sym.setAttribute('aria-hidden', 'true');
      li.append(el('b', null, String(n[c])), ' ', sym, m ? m[2] : S(key)); ul.append(li);
    });
    const again = ids.find((id) => outcome(all[id]) === 'todo') || ids.find((id) => outcome(all[id]) === 'sol');
    if (again) { const p = el('p'), a = el('a', 'oh-go', S('res_again')); a.href = again.replace(/-L\d+-\d+$/, '') + '.html#' + again; p.append(a); d.append(p); }
    host.append(d);
  };

  const dayNo = (d) => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(d || ''); return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / 864e5 : NaN; };
  // A goal's revision day, from the history of its tasks, one day at a time: an own success a step up, only hints a step
  // down, something wrong or only the solution: the next day.
  const dueDay = (goal, all) => {
    const days = {};
    goal.main.forEach((id) => { const r = all[id]; if (obj(r) && Array.isArray(r.d)) r.d.filter(Array.isArray).forEach(([d, c]) => { (days[d] = days[d] || new Set()).add(c); }); });
    let step = 0, due = NaN;
    Object.keys(days).sort().forEach((d) => {
      const c = days[d]; let wait = 1;
      if (!c.has('todo') && (c.has('own') || c.has('hint'))) { step = c.has('own') ? Math.min(step + 1, INTERVALS.length) : Math.max(step - 1, 1); wait = INTERVALS[step - 1]; }
      due = dayNo(d) + wait;
    });
    return due;
  };
  const goalsNow = (all) => {
    const now = today(), out = [];
    chapters().forEach((ch) => (D.chapters[ch.id] ? D.chapters[ch.id].goals : []).forEach((goal, i) => {
      const recs = goal.main.map((id) => all[id]).filter(obj);
      if (recs.some((r) => r.last === now)) return;                    // practised today: enough
      const hard = goal.main.filter((id) => ['todo', 'sol'].includes(outcome(all[id]))).length, lv = level(ch.id, i + 1), due = dueDay(goal, all);
      const last = recs.map((r) => String(r.last || '')).sort().pop() || '';
      const kind = hard && due <= dayNo(now) ? 'hard' : !hard && due <= dayNo(now) ? 'due' : !hard && (lv === 'c' || lv === 'd') && !recs.length ? 'self' : '';
      if (kind) out.push({ id: goal.id, goal, ch, k: i + 1, kind, hard, lv, last });
    }));
    return out;
  };
  // the day's choice: difficulties, then the revisions longest unpractised, then the unsure; one place of the three is kept
  // for something that is not a difficulty. Fixed for the day once made, so finishing a task brings no new one.
  const choose = (items) => {
    const order = { hard: 0, due: 1, self: 2 }, sorted = [...items].sort((a, b) => order[a.kind] - order[b.kind] || a.last.localeCompare(b.last));
    const hard = sorted.filter((x) => x.kind === 'hard'), rest = sorted.filter((x) => x.kind !== 'hard');
    return hard.slice(0, rest.length ? DAILY - 1 : DAILY).concat(rest).slice(0, DAILY);
  };
  const store = () => { try { const raw = localStorage.getItem(KEY); if (raw === null) return { v: 1, tasks: {} }; const v = JSON.parse(raw); return obj(v) && v.v === 1 && obj(v.tasks) ? v : null; } catch (e) { return null; } };
  const save = (s) => { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* full or blocked: the choice is made again */ } };
  const todays = () => {
    const s = store(); if (!s) return [];
    const now = today(), items = goalsNow(s.tasks), skip = obj(s.skip) && s.skip.d === now && Array.isArray(s.skip.g) ? s.skip.g : [];
    let ids = obj(s.plan) && s.plan.d === now && Array.isArray(s.plan.g) ? s.plan.g : null;
    if (!ids) { ids = choose(items).map((x) => x.id); if (ids.length) { s.plan = { d: now, g: ids }; save(s); } }
    return ids.filter((id) => !skip.includes(id)).map((id) => items.find((x) => x.id === id)).filter(Boolean).map((x) => {
      const latest = x.goal.main.filter((id) => obj(s.tasks[id]) && s.tasks[id].last === x.last);    // another task than the last one
      const others = x.goal.main.filter((id) => !latest.includes(id));
      return Object.assign(x, { task: next(Object.assign({}, x.goal, { main: others.length ? others : x.goal.main }), s.tasks) });
    }).filter((x) => D.nums[x.task]);
  };
  const skipToday = (ids) => {
    const s = store(); if (!s) return;
    const now = today(); s.skip = { d: now, g: [...new Set([...(obj(s.skip) && s.skip.d === now && Array.isArray(s.skip.g) ? s.skip.g : []), ...ids])] };
    save(s); drawToday();
    const next = document.querySelector('#oh-tanaan .oh-go, #oh-tanaan summary') || document.querySelector('.my-toggle');
    if (next) next.focus();                           // the pressed button is gone: focus stays by it
  };
  const taskLink = (x, cls, text) => { const a = el('a', cls, text); a.href = x.ch.id + '.html#' + x.task; return a; };
  const skipButton = (ids) => { const b = el('button', 'oh-skip', S('rv_skip')); b.type = 'button'; b.addEventListener('click', () => skipToday(ids)); return b; };
  const drawToday = () => {
    const row = document.querySelector('#omat-tiedot > .my-row');
    if (!row) return;
    let host = document.getElementById('oh-tanaan');
    if (!host) { host = el('div'); host.id = 'oh-tanaan'; row.before(host); }
    const open = !!host.querySelector('.oh-recall[open]'), items = todays();
    host.replaceChildren();
    const fresh = items.filter((x) => x.kind !== 'due'), due = items.filter((x) => x.kind === 'due');
    if (fresh.length) {
      const sec = el('section', 'oh-today'); sec.append(el('h2', null, S('td_title')));
      const ul = el('ul'); sec.append(ul);
      fresh.forEach((x) => {
        const li = el('li'); li.append(taskLink(x, 'oh-what', S('td_practise', { goal: S('g_' + x.id) })),
          el('span', 'oh-why', x.kind === 'hard' ? S('td_why_hard', { ch: x.ch.n, n: x.hard }) : S('rv_why_self', { ch: x.ch.n, level: String(L['sa_' + x.lv + '_short'] || '') })));
        ul.append(li);
      });
      const p = el('p', 'oh-acts'); p.append(taskLink(fresh[0], 'oh-go', S('td_start')), skipButton(fresh.map((x) => x.id))); sec.append(p); host.append(sec);
    }
    if (due.length) {
      const d = el('details', 'oh-recall'); d.open = open;
      d.append(el('summary', null, S('rv_title') + ' · ' + S(due.length === 1 ? 'rv_count_one' : 'rv_count_many', { n: due.length })));
      const ul = el('ul'); d.append(ul);
      due.forEach((x) => {
        const li = el('li'), p = el('p', 'oh-acts'); p.append(taskLink(x, 'oh-go', S('rv_do', { num: D.nums[x.task] })), skipButton([x.id]));
        li.append(el('span', 'oh-why', S('rv_why_due', { ch: x.ch.n, goal: S('g_' + x.id) })), p); ul.append(li);
      });
      host.append(d);
    }
  };

  let focused = '';
  document.addEventListener('focusin', (e) => { focused = /^oh-(col|goal)-/.test(e.target.id || '') ? e.target.id : ''; });
  // the panel is a row of its own under the two cards (class oh-on lays them out, site.css)
  const draw = () => { upgrade(); const row = document.querySelector('#omat-tiedot > .my-row');
    if (row) { row.parentElement.classList.add('oh-on'); if (panel.previousElementSibling !== row) row.after(panel); }
    drawPanel(); drawResults(); drawToday();
    const back = focused && document.activeElement === document.body && document.getElementById(focused);
    if (back) back.focus({ preventScroll: true });
  };
  document.addEventListener('fl:selfmap', draw);
  window.addEventListener('storage', (e) => { if (!e.key || e.key === KEY) draw(); });
  window.addEventListener('pageshow', (e) => { if (e.persisted) draw(); });
})();
