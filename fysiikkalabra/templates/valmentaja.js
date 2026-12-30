/* FY9-valmentaja (docs/FY9_ADAPTIVE_PLAN.md sections 3, 4.4, 5, 6, 7.1). Part (a), the evidence log (work queue 11b PR 3), is invisible; parts (b) to (d), the competence model,
   the recommendations and the coach page with its row on FY9.html (PR 4), are at the end of this file.
   (a) Invisible: it adds nothing to a page. On a FY9 unit page it listens to what the page already says and writes one row per
   attempt into one key of this browser, ruukkilabra:fy9-valmentaja:
     - fl:attempt (lesson.js, inquiry.js): a checked number or a choice (automatic), a written solution (done)
     - fl:rubric (selfassess.js, inquiry.js): the points the student gave their own answer (self-assessed)
     - the opening of a hint (details.hint): counted, so an attempt after hints is told apart from one without
   The log is { v: 1, log: [[time, task, way, result, first, hints, mistake, mode], ...] }:
     time     "2026-11-20T18:04Z" (UTC, minutes)
     task     "<unit>#<activity id>" for a short task (the ids lt-1, tarkistus-2 repeat in every unit, so never bare), the task's own id
              "fy9-voimat-s1" for a long one
     way      "a" the page checked it · "s" the student's own assessment (or a written solution marked done: result null)
     result   "ok" | "close" | "no" for "a"; points got / max, 0 to 1, for "s"
     first    1 the first attempt at the task (the only one that counts as evidence, plan 5.1), 0 a later one
     hints    how many hints of the task had been opened on this page when the attempt was made
     mistake  the number of the option picked (a wrong choice) or of the common mistake matched (a number), else null
     mode     "p" practice · "k" exam mode (koetila.js, PR 6: the attempts and self-assessments made when an exam is checked at its end)
   No name, no device id, no text the student wrote, nothing sent anywhere: this file has no network call (scripts/test_valmentaja_log.py
   checks it). Other keys of this log (cells, steps, plan) belong to later pull requests and are kept as they are; "exams" (PR 6) holds one summary row per ended exam.
   Keeping it works without storage (a private window, a full or blocked store): the page is as before. The key name matches the
   module's work file (padstore.js work(): "…:fy9-…"), so Tallenna työ tiedostoon and Avaa tallennettu työ carry it. */
(() => {
  const KEY = 'ruukkilabra:fy9-valmentaja', MAX_LOG = 3000, MAX_CHARS = 1500000;
  const unit = (location.pathname.match(/(?:^|\/)(fy9-[a-z0-9]+(?:-[a-z0-9]+)*?)(?:\.html)?$/) || [])[1]?.replace(/-pankki$/, '');   // <unit>-pankki.html is the unit's task bank page (work queue 69.7): the same unit
  const TASK = '#exercises li[id], section.practice-task[id], .activity[id]';
  const LONG = /^fy9-[a-z0-9-]+-s\d+$/;
  const isRow = (r) => Array.isArray(r) && r.length === 8 && typeof r[0] === 'string' && typeof r[1] === 'string' && (r[2] === 'a' || r[2] === 's')
    && (r[3] === null || typeof r[3] === 'string' || (typeof r[3] === 'number' && r[3] >= 0 && r[3] <= 1)) && (r[4] === 0 || r[4] === 1)
    && Number.isInteger(r[5]) && r[5] >= 0 && (r[6] === null || Number.isInteger(r[6])) && (r[7] === 'p' || r[7] === 'k');
  // what this browser holds, checked against the format; null where it cannot be used and must not be overwritten (damaged, or a newer version)
  const read = () => {
    let raw = null;
    try { raw = localStorage.getItem(KEY); } catch (e) { return null; }
    if (raw === null) return { v: 1, log: [] };
    if (raw.length > MAX_CHARS) return null;
    let d; try { d = JSON.parse(raw); } catch (e) { return null; }
    if (!d || typeof d !== 'object' || Array.isArray(d) || d.v !== 1 || !Array.isArray(d.log)) return null;
    d.log = d.log.filter(isRow);
    return d;
  };
  let canStore = true;
  const write = (d) => {
    if (d.log.length > MAX_LOG) d.log = d.log.slice(d.log.length - MAX_LOG);   // the oldest go first (summarising them into cells comes with the coach's model)
    for (let tries = 0; tries < 2; tries++) {
      try { localStorage.setItem(KEY, JSON.stringify(d)); canStore = true; return true; }
      catch (e) { d.log = d.log.slice(Math.ceil(d.log.length / 10)); }   // a full store: drop the oldest tenth once and try again
    }
    canStore = false; return false;
  };
  const ko = () => window.flKoetila || null;   // the exam mode (koetila.js, PR 6): a minikoe page holds cards of many units, and an attempt checked at the end of an exam is logged with the mode k
  const taskKey = (id) => { const k = ko() && ko().key(id); return k || (LONG.test(id) ? id : unit + '#' + id); };
  const modeOf = (id, kind) => (ko() ? ko().mode(id, kind) : 'p');
  const now = () => new Date().toISOString().slice(0, 16) + 'Z';
  // hints opened on this page, per task (a toggle does not bubble, so it is heard in the capture phase)
  const hints = new Map();
  document.addEventListener('toggle', (e) => {
    if (!unit) return;
    const h = e.target;
    if (!h || !h.matches || !h.matches('details.hint') || !h.open) return;
    const t = h.closest(TASK); if (!t || !t.id) return;
    const s = hints.get(t.id) || new Set(); s.add(h.dataset.n || String(s.size + 1)); hints.set(t.id, s);
  }, true);
  const opened = (id) => (hints.get(id) || new Set()).size;
  const log = (row, replace) => {
    const d = read(); if (!d) { canStore = false; return; }
    const k = row[1];
    if (replace) { for (let i = d.log.length - 1; i >= 0; i--) if (d.log[i][1] === k && d.log[i][2] === 's' && d.log[i][3] !== null) { row[0] = d.log[i][0]; row[4] = d.log[i][4]; d.log[i] = row; write(d); return; } }
    d.log.push(row); write(d);
  };
  const firstOf = (d, k, way) => (d ? !d.log.some((r) => r[1] === k && r[2] === way && (way === 'a' || r[3] !== null)) : true);
  document.addEventListener('fl:attempt', (e) => {
    if (!unit) return;
    const det = e.detail || {}; if (!det.id) return;
    if (e.target && e.target.closest && e.target.closest('.long-check')) return;   // a long task's number field (work queue 26a, teacher 2026-11-30): feedback only, no evidence row
    setTimeout(() => {   // a moment later: inquiry.js has then said which common mistake the number was (detail.mistake)
      const k = taskKey(det.id), d = read();
      if (det.kind === 'done') {   // a written solution, done: no result, only that it was made (once)
        if (d && !d.log.some((r) => r[1] === k && r[2] === 's' && r[3] === null)) log([now(), k, 's', null, firstOf(d, k, 's') ? 1 : 0, opened(det.id), null, modeOf(det.id)]);
        return;
      }
      if (det.state !== 'ok' && det.state !== 'close' && det.state !== 'no') return;
      const miss = det.kind === 'choice' ? (det.state === 'no' && Number.isInteger(det.choice) ? det.choice : null) : (Number.isInteger(det.mistake) ? det.mistake : null);
      log([now(), k, 'a', det.state, firstOf(d, k, 'a') ? 1 : 0, opened(det.id), miss, modeOf(det.id)]);
    }, 0);
  });
  document.addEventListener('fl:rubric', (e) => {
    if (!unit) return;
    const det = e.detail || {}; if (!det.id || !det.complete || !(det.max > 0)) return;
    const k = taskKey(det.id), d = read();
    const result = Math.round(100 * Math.max(0, Math.min(1, det.got / det.max))) / 100;
    log([now(), k, 's', result, firstOf(d, k, 's') ? 1 : 0, opened(det.id), null, modeOf(det.id, 'rubric')], true);   // changing the points revises the same assessment
  });
  // "Mikä vaihe oli vaikein?" (PR 5, plan 6.3): once a number task's solution or a long task's model answer is open, an optional row of chips from a fixed
  // list; a chip pressed again is taken back. Kept in the same key as steps { "<task key>": ["sijoitus", ...] }, on this device only, never
  // in the teacher's view (palautus_tasks.py takes every details out of a task). The row is made when the solution first opens, so the page is as
  // before until then; where nothing can be stored (read gives null) there is no row.
  const SCRIPT = document.currentScript;
  const STEPS = ['tulkinta', 'annettu', 'periaate', 'kaava', 'muunnokset', 'sijoitus', 'vastaus', 'jarkevyys', 'kuvaaja'];
  const stepsOf = (d, k) => (d && d.steps && typeof d.steps === 'object' && Array.isArray(d.steps[k]) ? d.steps[k].filter((x) => STEPS.includes(x)) : []);
  const setStep = (k, id, on) => {
    const d = read(); if (!d) return false;
    const steps = d.steps && typeof d.steps === 'object' && !Array.isArray(d.steps) ? d.steps : {};
    const mine = new Set(stepsOf({ steps }, k)); on ? mine.add(id) : mine.delete(id);
    if (mine.size) steps[k] = STEPS.filter((x) => mine.has(x)); else delete steps[k];
    if (Object.keys(steps).length) d.steps = steps; else delete d.steps;
    return write(d);
  };
  let UI = null; try { UI = JSON.parse(SCRIPT && SCRIPT.dataset.t || 'null'); } catch (e) { UI = null; }
  if (UI && UI.steps) document.addEventListener('toggle', (e) => {
    const box = e.target;
    if (!unit || !box || !box.matches || !box.open || box.querySelector('.hardstep')) return;
    if (!box.matches('details.solution') && !box.matches('.practice-task > details.reveal')) return;
    if (box.matches('.johda-sol')) return;   // a theory derivation is not a task (76.5-G)
    const task = box.closest(TASK); if (!task || !task.id || !read()) return;
    const k = taskKey(task.id), row = document.createElement('div'), q = document.createElement('p'), chips = document.createElement('div');
    row.className = 'hardstep'; row.setAttribute('role', 'group'); q.className = 'hardstep-q'; q.id = 'hs-' + task.id; q.textContent = UI.q;
    row.setAttribute('aria-labelledby', q.id); chips.className = 'hardstep-chips';
    for (const id of STEPS) {
      const b = document.createElement('button'), on = stepsOf(read(), k).includes(id);
      b.type = 'button'; b.className = 'hardstep-chip'; b.dataset.step = id; b.textContent = UI.steps[id] || id; b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.addEventListener('click', () => {
        const want = b.getAttribute('aria-pressed') !== 'true';
        if (setStep(k, id, want)) b.setAttribute('aria-pressed', want ? 'true' : 'false');
      });
      chips.append(b);
    }
    row.append(q, chips);
    const into = box.querySelector(':scope > .reveal-body') || box, rub = into.querySelector(':scope > .rubric');   // a long task: before the points the student gives, after the solution
    rub ? into.insertBefore(row, rub) : into.append(row);
  }, true);
  window.flValmentaja = { KEY, unit, read, write, canStore: () => canStore, stepsOf, STEPS };
})();

/* (e) the goal and the courses taken (work queue 11b PR 4b, P13): the student's own two settings under the key ruukkilabra:fy9-tavoite
   { v: 1, goal: "LE" | "MC" | "BA" | null, courses: [1..8] }, this device only, carried by the whole-work file (the key names fy9-) and removed by
   Tyhjennä. The goal changes what is recommended, never a state word, and locks nothing; no grade is shown or predicted (R10). Courses: when any
   is ticked, a unit whose home course (index unit.course; the exam units have none) is not ticked is left out of the recommendations and the table.
   (b) the competence model, (c) the recommendations, (d) the views (work queue 11b PR 4; plan sections 5 and 6).
   The model and the recommendations are pure functions of the log, the task index and a day: window.flCoach.cells(log, index, today, summary)
   and window.flCoach.recommend(index, d, today, opts); the tests run them on fixed logs (scripts/test_valmentaja_coach.py). No
   randomness (a tie goes by the order of the course), no model at run time, nothing sent. The index is in the page itself
   (<script type="application/json" id="fy9-index">, the FY9 task index of this language), so the page works offline.
   Only the first attempt at a task is evidence (plan 5.1); later attempts are practice. A day is the student's own local day. */
(() => {
  const V = window.flValmentaja;
  if (!V) return;
  const DAY = 86400000, STEPS = [1, 2, 5, 10, 20], LAST = 6, FADE = 0.8;
  const pad = (n) => String(n).padStart(2, '0');
  const ymd = (d) => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const num = (s) => { const [y, m, d] = s.split('-').map(Number); return Math.round(Date.UTC(y, m - 1, d) / DAY); };
  const str = (n) => new Date(n * DAY).toISOString().slice(0, 10);
  const dayOf = (iso) => { const d = new Date(iso); return isNaN(d) ? null : ymd(d); };
  const today = () => ymd(new Date());
  const nowAt = () => new Date().toISOString().slice(0, 16) + 'Z';   // minutes, UTC, as the log's own rows
  const COMPS = ['concept', 'math', 'graph', 'experiment', 'communication', 'transfer'];
  const compsOf = (t) => (Array.isArray(t.comp) ? t.comp : Object.keys(t.comp || {})).filter((c) => COMPS.includes(c));

  // the weight of one attempt (plan 5.1): its result r and how far it can be trusted w. A choice can be guessed (0.7), an opened hint
  // lowers a right answer (0.6), a self-assessed rubric counts 0.6 and an explanation's own ticks 0.4, an exam-mode result 1.2 times
  const attempt = (row, task) => {
    let r, w;
    if (row[2] === 'a') {
      r = row[3] === 'ok' ? (row[5] > 0 ? 0.6 : 1) : row[3] === 'close' ? 0.5 : row[3] === 'no' ? 0 : null;
      w = task.kind === 'numeric' ? 1 : 0.7;
    } else {
      r = typeof row[3] === 'number' ? row[3] : null;
      w = task.kind === 'explain' ? 0.4 : 0.6;
    }
    if (r === null) return null;
    return { r, w: row[7] === 'k' ? w * 1.2 : w, auto: row[2] === 'a' || row[7] === 'k' };
  };

  // [{cell: "<unit>|<competency>", task, t, day, r, w, auto}] in time order: the first attempts of the tasks this index knows
  const evidence = (log, index) => {
    const by = new Map(index.tasks.map((t) => [t.id, t]));
    const out = [];
    log.forEach((row, i) => {
      if (row[4] !== 1) return;
      const task = by.get(row[1]), day = dayOf(row[0]);
      if (!task || !day) return;
      const a = attempt(row, task); if (!a) return;
      for (const c of compsOf(task)) out.push({ cell: task.unit + '|' + c, task: task.id, t: row[0], i, day, ...a });
    });
    return out.sort((x, y) => (x.t < y.t ? -1 : x.t > y.t ? 1 : x.i - y.i));
  };

  // the revisit schedule of one cell (plan 5.3): a day's result is its weighted mean; a result of 0.8 or more moves the interval up
  // 1 -> 2 -> 5 -> 10 -> 20 days, under 0.5 it is 1 day again, else it stays; next = that day + the interval
  const schedule = (days, from) => {
    let k = from && Number.isInteger(from.step) ? Math.max(0, Math.min(STEPS.length - 1, from.step)) : 0, next = from && from.next || null;
    for (const [day, r] of days) {
      k = r >= 0.8 ? Math.min(k + 1, STEPS.length - 1) : r < 0.5 ? 0 : k;
      next = str(num(day) + STEPS[k]);
    }
    return { step: k, next };
  };
  const perDay = (evs) => {
    const m = new Map();
    for (const e of evs) { const a = m.get(e.day) || [0, 0]; a[0] += e.r * e.w; a[1] += e.w; m.set(e.day, a); }
    return [...m].map(([d, [s, w]]) => [d, s / w]).sort((x, y) => (x[0] < y[0] ? -1 : 1));
  };
  // a cell summary kept when old log rows are folded away: { next, step, ev: [[day, r, w, auto], ...] } (the last six attempts)
  const fromSummary = (c) => (c && Array.isArray(c.ev) ? c.ev.filter((e) => Array.isArray(e) && typeof e[0] === 'string' && e[1] >= 0 && e[1] <= 1 && e[2] > 0).map((e) => ({ day: e[0], r: e[1], w: e[2], auto: !!e[3], task: '' })) : []);

  // the state of every cell that has a task: { "<unit>|<comp>": { state, M, W, n, days, own, next, due, last } }
  const cells = (log, index, todayStr, summary) => {
    const evs = evidence(log, index), mine = {};
    for (const e of evs) (mine[e.cell] = mine[e.cell] || []).push(e);
    const out = {};
    for (const t of index.tasks) for (const c of compsOf(t)) {
      const k = t.unit + '|' + c; if (out[k]) continue;
      const sum = summary && summary[k], old = fromSummary(sum), all = old.concat(mine[k] || []), last = all.slice(-LAST);
      let W = 0, S = 0, R = 0;
      last.forEach((e, j) => { const rec = Math.pow(FADE, last.length - 1 - j); W += e.w; S += rec * e.w * e.r; R += rec * e.w; });
      const M = R ? S / R : 0, days = new Set(last.map((e) => e.day)).size, auto = last.some((e) => e.auto);
      const sch = schedule(perDay(mine[k] || []), old.length ? sum : null);   // a summary already holds its own days' steps
      const due = !!(sch.next && num(sch.next) <= num(todayStr));
      let state = W === 0 ? 'none' : W < 2 ? (M < 0.5 ? 'practise' : 'few') : M < 0.5 ? 'practise' : M < 0.8 ? 'growing' : (W >= 3 && days >= 2 && auto) ? (due ? 'strongdue' : 'strong') : 'growing';
      out[k] = { state, M, W, n: new Set(last.map((e) => e.task || e.day)).size, days, own: all.length > 0 && !auto, next: sch.next, step: sch.step, due, last: all.length ? all[all.length - 1] : null };
    }
    return out;
  };

  // the three tasks to do next (plan 5.4). Candidates: tasks not touched in the last 7 days that fit the minutes left (opts.budget, none = any).
  // score = 3 need + 2 due + 2 follow-up + 1 new (the day's path, 1.5, comes with the revisit path); at most one task per cell, two per unit, and one
  // the page checks when some cell needs work (need 0.5 or more); a tie goes by the order of the course, then of the page.
  const recommend = (index, d, todayStr, opts) => {
    opts = opts || {};
    const log = d.log || [], goal = GOALS.includes(opts.goal) ? opts.goal : null, t0 = num(todayStr);
    const have = evidence(log, index);   // the diagnostic is offered on the evidence of the whole index, whatever the courses
    index = within(index, opts.courses);
    const cs = cells(log, index, todayStr, d.cells);
    if (!have.length && !Object.keys(d.cells || {}).length) return { diag: true, recs: [], cells: cs };
    const touched = new Map();
    for (const r of log) { const day = dayOf(r[0]); if (day && (!touched.has(r[1]) || touched.get(r[1]) < day)) touched.set(r[1], day); }
    const wrong = new Set();
    for (const e of have) if (e.r < 0.5 && t0 - num(e.day) <= 3) wrong.add(e.task);
    const follow = new Set(index.tasks.filter((t) => wrong.has(t.id)).flatMap((t) => t.followups || []));
    const order = new Map(index.units.map((u, i) => [u.id, i]));
    const cand = [];
    index.tasks.forEach((t, i) => {
      const seen = touched.get(t.id);
      if (seen && t0 - num(seen) < 7) return;
      if (opts.budget != null && t.min > opts.budget) return;
      if (opts.skip && opts.skip.includes(t.id)) return;   // 69.3: "Ohita" in the one-at-a-time view; kept in the page's memory only
      let best = null;
      for (const c of compsOf(t)) {
        const cell = cs[t.unit + '|' + c], need = cell.W === 0 ? 0.6 : goal && sufficient(goal, c) && cell.W >= 2 && cell.M >= 0.5 ? 0 : 1 - cell.M, pull = 3 * need + (cell.due ? 2 : 0);   // the cell that needs the task most: of a task of several competencies
        if (!best || pull > best.pull) best = { key: t.unit + '|' + c, cell, need, pull };
      }
      if (!best) return;
      const terms = { need: 3 * best.need, due: best.cell.due ? 2 : 0, wrong: follow.has(t.id) ? 2 : 0, fresh: seen ? 0.3 : 1 };
      const score = terms.need + terms.due + terms.wrong + terms.fresh + (goal && fits(goal, t) ? 1.5 : 0);
      cand.push({ task: t, i, score, key: best.key, cell: best.cell, need: best.need, terms });
    });
    cand.sort((a, b) => b.score - a.score || (order.get(a.task.unit) - order.get(b.task.unit)) || a.i - b.i);
    const ok = (set, c) => !set.some((x) => x.key === c.key) && set.filter((x) => x.task.unit === c.task.unit).length < 2;
    let pick = [];
    const lim = goal ? LIMIT_OF[goal] : {}, within_ = (set, c) => Object.keys(lim).every((k) => set.filter((x) => klass(x.task).includes(k)).length + (klass(c.task).includes(k) ? 1 : 0) <= lim[k]);
    for (const c of cand) { if (pick.length >= 3) break; if (ok(pick, c) && within_(pick, c)) pick.push(c); }
    for (const c of cand) { if (pick.length >= 3) break; if (!pick.includes(c) && ok(pick, c)) pick.push(c); }   // the mix is a wish: a short list is filled
    pick.sort((a, b) => cand.indexOf(a) - cand.indexOf(b));
    if (pick.some((c) => c.need >= 0.5) && !pick.some((c) => c.task.check === 'auto')) {
      const rest = pick.slice(0, -1), a = cand.find((c) => c.task.check === 'auto' && ok(rest, c));
      if (a) pick = rest.concat(a);
    }
    const recs = pick.map((c) => {
      const t = c.terms; let key = 'more', days = 0;
      if (t.wrong && t.wrong >= t.due && t.wrong >= t.need) key = 'wrong';
      else if (t.due && t.due >= t.need) { key = 'stale'; days = c.cell.last ? Math.max(1, t0 - num(c.cell.last.day)) : 1; }
      else if (c.cell.W === 0) key = 'new';
      return { id: c.task.id, task: c.task, cell: c.key, reason: { key, days }, score: Math.round(c.score * 100) / 100 };
    });
    return { diag: false, recs, cells: cs };
  };

  // "Kolme tärkeintä ensin" (work queue 110, teacher 2026-12-25 "Toteuta A"; docs/audits/2026-12-25-valmentaja-kolme/LUONNOS.md): the skills (unit x competency)
  // the revision should start from, at most three and one per unit. A skill is listed when its state is Harjoittele, or Kehittyy and the goal does not take that
  // as enough, AND there is evidence of it: two or more misses among its last six first attempts (an automatic result under 1, an own assessment under 0.8), or
  // the same mistake hit twice. The reason is the first that the log supports: the same mistake, the step the student marked hardest, first attempts wrong,
  // own points under half, not yet right without help. The log holds no automatic mistake kind, so no reason names one. Links: the skill's tasks not touched in
  // 7 days (no task of the diagnostic test), follow-ups of the misses first, then the easiest tier and the checked ones; the third only within 12 minutes.
  // A skill with nothing to link is left out. Pure; nothing is stored.
  const focus = (index, d, todayStr, opts) => {
    opts = opts || {};
    const log = d.log || [], goal = GOALS.includes(opts.goal) ? opts.goal : null, t0 = num(todayStr);
    const view = within(index, opts.courses), cs = cells(log, view, todayStr, d.cells), ev = evidence(log, view), rep = repeated(log, view);
    const byId = new Map(view.tasks.map((t) => [t.id, t])), order = new Map(view.units.map((u, i) => [u.id, i]));
    const touched = new Map();
    for (const r of log) { const day = dayOf(r[0]); if (day && (!touched.has(r[1]) || touched.get(r[1]) < day)) touched.set(r[1], day); }
    const links = (unit, comp, missed) => {
      const follow = new Set(missed.flatMap((e) => (byId.get(e.task) || {}).followups || []));
      let pool = view.tasks.filter((t) => t.unit === unit && compsOf(t).includes(comp) && !t.id.startsWith(DIAG + '#testi-') && !(touched.has(t.id) && t0 - num(touched.get(t.id)) < 7));
      if (goal === 'BA' && pool.some((t) => t.kind !== 'long')) pool = pool.filter((t) => t.kind !== 'long');
      pool.sort((a, b) => follow.has(b.id) - follow.has(a.id) || tierOf(a) - tierOf(b) || (b.check === 'auto') - (a.check === 'auto'));
      const tasks = []; let min = 0;
      for (const t of pool) { if (tasks.length >= 3 || (tasks.length === 2 && min + t.min > 12)) break; tasks.push(t); min += t.min; }
      return { tasks, min };
    };
    const cand = [];
    for (const [cell, c] of Object.entries(cs)) {
      const [unit, comp] = cell.split('|');
      if (!(c.state === 'practise' || (c.state === 'growing' && !(goal && sufficient(goal, comp))))) continue;
      const mine = ev.filter((e) => e.cell === cell).slice(-LAST), missed = mine.filter((e) => e.r < (e.auto ? 1 : 0.8));
      const same = rep.find((h) => mine.some((e) => e.task === h.task));
      if (missed.length < 2 && !same) continue;
      cand.push({ cell, unit, comp, c, mine, missed, same });
    }
    cand.sort((a, b) => (b.c.state === 'practise') - (a.c.state === 'practise') || b.missed.length - a.missed.length || a.c.M - b.c.M || b.c.due - a.c.due || order.get(a.unit) - order.get(b.unit));
    const reason = (x) => {
      if (x.same) return { key: 'same', n: x.same.n, task: x.same.task };
      const marked = hardSteps(d, view).map(([step, ids]) => [step, ids.filter((i) => byId.get(i).unit === x.unit).length]).find((s) => s[1] >= 2);
      if (marked) return { key: 'step', step: marked[0], n: marked[1] };
      const wrong = x.mine.filter((e) => e.r === 0).length;
      if (wrong >= 2) return { key: 'wrong', n: wrong, m: x.mine.length };
      const low = x.mine.filter((e) => !e.auto && e.r < 0.5).length;
      if (low >= 2) return { key: 'low', n: low };
      return { key: 'help', n: x.missed.length, m: x.mine.length };
    };
    const top = [];
    for (const x of cand) {
      if (top.length >= 3) break;
      if (top.some((y) => y.unit === x.unit)) continue;
      const L = links(x.unit, x.comp, x.missed);
      if (L.tasks.length) top.push({ cell: x.cell, unit: x.unit, comp: x.comp, reason: reason(x), tasks: L.tasks, min: L.min });
    }
    return { top };
  };

  // (69.3) difficulty ladders and one task at a time. Both are pure functions of the log, the index and a day; nothing here is stored and no key is new.
  // The tier of a task is 1 Rutiini, 2 Perus, 3 YO-tyyli (index field tier; a task with none is 2). A rung is five tasks of the tier answered right at the
  // first attempt (the log's first-attempt rows of an automatically checked task with the result ok); the ladder only says which tier is next, it locks nothing.
  const RUNG = 5;
  const tierOf = (t) => ([1, 2, 3].includes(t.tier) ? t.tier : 2);
  const ladder = (log, index, unitId) => {
    const mine = index.tasks.map((t, i) => [t, i]).filter(([t]) => t.unit === unitId), right = new Set(), tried = new Set();
    const ids = new Set(mine.map(([t]) => t.id));
    for (const r of log) {
      if (!ids.has(r[1])) continue;
      tried.add(r[1]);
      if (r[4] === 1 && r[2] === 'a' && r[3] === 'ok') right.add(r[1]);
    }
    const tiers = [1, 2, 3].map((n) => {
      const list = mine.filter(([t]) => tierOf(t) === n).sort((a, b) => a[0].min - b[0].min || a[1] - b[1]).map(([t]) => t);
      if (!list.length) return null;
      const r = list.filter((t) => right.has(t.id)).length;
      return { tier: n, total: list.length, right: r, dots: Math.min(r, RUNG), tasks: list, next: list.find((t) => !tried.has(t.id)) || list.find((t) => !right.has(t.id)) || list[0] };
    }).filter(Boolean);
    const cur = (tiers.find((x) => x.right < RUNG) || tiers[tiers.length - 1] || {}).tier || null;
    return { unit: unitId, tiers, cur };
  };
  // the next task of the one-at-a-time view: the first of the recommendations (the ones named in opts.skip left out), and how many tasks were
  // started today (a task's first attempt of the student's own day), for the counter
  const nextOne = (index, d, todayStr, opts) => {
    const res = recommend(index, d, todayStr, opts), by = new Set(index.tasks.map((t) => t.id)), seen = new Set(), tried = new Set();
    for (const r of d.log || []) { if (by.has(r[1])) tried.add(r[1]); if (r[4] === 1 && by.has(r[1]) && dayOf(r[0]) === todayStr) seen.add(r[1]); }
    let rec = res.recs[0] || null;
    if (rec) {   // the ladder decides the tier: a task above the topic's current rung is replaced by an untried task of the current tier (the student can still open any tier from the ladder)
      const lad = ladder(d.log || [], index, rec.task.unit), cur = lad.tiers.find((x) => x.tier === lad.cur);
      if (cur && tierOf(rec.task) > cur.tier) {
        const skip = (opts && opts.skip) || [], alt = cur.tasks.find((t) => !tried.has(t.id) && !skip.includes(t.id));
        if (alt) rec = { id: alt.id, task: alt, cell: alt.unit + '|' + (compsOf(alt)[0] || ''), reason: rec.reason, score: rec.score };
      }
    }
    return { diag: res.diag, rec, done: seen.size };
  };

  // old log rows folded into the cells' summaries (the page that holds the index does it: a unit page has none): the oldest rows go, what the
  // model needs of them stays (the last six attempts of each cell and its revisit schedule, plan 4.4)
  const LIMIT = 2000, KEEP = 1500;
  const compact = (d, index) => {
    if (d.log.length <= LIMIT) return false;
    const gone = d.log.slice(0, d.log.length - KEEP), by = {};
    d.cells = d.cells && typeof d.cells === 'object' && !Array.isArray(d.cells) ? d.cells : {};
    for (const e of evidence(gone, index)) (by[e.cell] = by[e.cell] || []).push(e);
    for (const k of Object.keys(by)) {
      const old = d.cells[k], all = fromSummary(old).concat(by[k]), sch = schedule(perDay(by[k]), old);
      d.cells[k] = { next: sch.next, step: sch.step, ev: all.slice(-LAST).map((e) => [e.day, Math.round(e.r * 100) / 100, Math.round(e.w * 100) / 100, e.auto ? 1 : 0]) };
    }
    d.log = d.log.slice(d.log.length - KEEP);
    return true;
  };
  // the settings (PR 4b): read leniently, written only by the student's own choice
  const EXAM_KEY = 'ruukkilabra:fy9-koetila', SET_KEY = 'ruukkilabra:fy9-tavoite', GOALS = ['LE', 'MC', 'BA'], CORE = ['concept', 'math', 'graph'];
  const readSet = () => {
    try {
      const o = JSON.parse(localStorage.getItem(SET_KEY));
      if (o && o.v === 1) return { goal: GOALS.includes(o.goal) ? o.goal : null, courses: [...new Set((Array.isArray(o.courses) ? o.courses : []).filter((c) => Number.isInteger(c) && c >= 1 && c <= 8))].sort((a, b) => a - b) };
    } catch (e) { /* none or damaged: no settings */ }
    return { goal: null, courses: [] };
  };
  const writeSet = (st) => {
    try {
      if (!st.goal && !st.courses.length) localStorage.removeItem(SET_KEY); else localStorage.setItem(SET_KEY, JSON.stringify({ v: 1, goal: st.goal || null, courses: st.courses }));
      return true;
    } catch (e) { return false; }
  };
  // the index of the courses taken: no courses ticked is the whole index
  const within = (index, courses) => {
    if (!courses || !courses.length) return index;
    const units = index.units.filter((u) => !u.course || courses.includes(u.course)), ids = new Set(units.map((u) => u.id));
    return Object.assign({}, index, { units, tasks: index.tasks.filter((t) => ids.has(t.unit)) });
  };
  // what each goal asks of a cell and of the three (plan PR 4b): a state that is enough for the goal stops pulling, a task kind that fits adds
  // 1.5, and a limit keeps the mix (B-A no long task while short ones are left, M-C at most two long and two short, L-E at most one task the page checks by itself)
  const sufficient = (goal, comp) => goal === 'BA' || (goal === 'MC' && !CORE.includes(comp));
  const fits = (goal, t) => (goal === 'BA' ? t.check === 'auto' && t.kind !== 'long' : goal === 'LE' ? ['long', 'explain', 'interpret'].includes(t.kind) : false);
  const LIMIT_OF = { BA: { long: 0 }, MC: { long: 2, short: 2 }, LE: { plain: 1 } };
  const klass = (t) => [t.kind === 'long' ? 'long' : 'short', t.kind === 'choice' || t.kind === 'numeric' ? 'plain' : ''];
  // the mistakes that came back (PR 5, plan 6.2.3): a wrong option or a common mistake counts when the same one was hit at least twice, in any attempt;
  // options that the side file groups as one misconception (index.misconceptions, "<task>/<number>") count together. [{task, n, mistake, grp}] most
  // often first, a tie by the latest hit; the page shows the existing feedback of that option, nothing new
  const repeated = (log, index) => {
    const by = new Map(index.tasks.map((t) => [t.id, t])), grp = new Map();
    for (const [name, g] of Object.entries(index.misconceptions || {})) for (const it of (g && g.items) || []) grp.set(it, name);
    const hit = new Map();
    log.forEach((r, i) => {
      if (!Number.isInteger(r[6]) || !by.has(r[1])) return;
      const pair = r[1] + '/' + r[6], key = grp.get(pair) || pair, h = hit.get(key) || { n: 0 };
      h.n++; h.last = i; h.task = r[1]; h.mistake = r[6]; hit.set(key, h);
    });
    return [...hit.values()].filter((h) => h.n >= 2).sort((a, b) => b.n - a.n || b.last - a.last);
  };
  // the steps the student marked as the hardest, in the order of the list: [[step, [task id, ...]], ...] (a task the index no longer knows is left out)
  const hardSteps = (d, index) => {
    const known = new Set(index.tasks.map((t) => t.id)), s = d && d.steps && typeof d.steps === 'object' ? d.steps : {};
    return V.STEPS.map((id) => [id, Object.keys(s).filter((k) => known.has(k) && Array.isArray(s[k]) && s[k].includes(id))]).filter((x) => x[1].length);
  };
  // the minikokeet and the practice exam in the order the goal suggests (PR 6, P8, P13): B-A the 30 minute sets first, L-E the 60 minute sets
  // and the practice exam earlier; no goal and M-C the plain order. A pure function of the index and the goal; it hides and locks nothing.
  const MINI_ORDER = { BA: ['osa1', 'aihe', 'osa2', 'aineisto', 'exam'], MC: ['osa1', 'osa2', 'aihe', 'aineisto', 'exam'], LE: ['osa2', 'aineisto', 'exam', 'osa1', 'aihe'] };
  const miniOrder = (index, goal) => {
    const order = MINI_ORDER[goal] || MINI_ORDER.MC;
    const items = (index.minikokeet || []).map((m) => ({ id: m.id, kind: m.kind, minutes: m.minutes, points: m.points, href: 'fy9-minikoe-' + m.id + '.html' }));
    const ex = (index.koetila || {})['fy9-harjoituskoe'];
    if (ex && index.units.some((u) => u.id === 'fy9-harjoituskoe')) items.push({ id: 'fy9-harjoituskoe', kind: 'exam', minutes: ex.minutes, points: ex.points, href: 'fy9-harjoituskoe.html' });
    return items.map((x, i) => [x, i]).sort((a, b) => order.indexOf(a[0].kind) - order.indexOf(b[0].kind) || a[1] - b[1]).map((x) => x[0]);
  };
  // ---- (f) the revision path (PR 7, plan 5.5 and 6.2.4): 14 or 28 days (or up to an exam day), 3-7 days a week, 20/40/60 minutes a day ----
  // The student's own setting, one key on this device: { v: 1, start: "YYYY-MM-DD", days: 14 | 28 | null, exam: "YYYY-MM-DD" | null, per: 3..7, min: 20 | 40 | 60 }.
  // path() is a pure function of the setting, the log, the index and the day; nothing is stored of the path itself, so a day that was missed
  // piles up nothing: the days left are filled from what is still untouched. All dates are calendar days counted in whole days (UTC arithmetic
  // on the date, never on hours), so a leap day and the change of the clock to summer or winter time cannot move a day.
  const PATH_KEY = 'ruukkilabra:fy9-polku', PER = [3, 4, 5, 6, 7], MINS = [20, 40, 60], LENGTHS = [14, 28], DIAG = 'fy9-koe', DIAG_MIN = 30, NOT_LESSON = ['fy9-koe', 'fy9-harjoituskoe'], EXAM_MIN = 7, EXAM_MAX = 120;
  const isDay = (x) => typeof x === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(x) && str(num(x)) === x;
  const isAt = (x) => typeof x === 'string' && /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z$/.test(x);   // when the plan was made (minutes, UTC; optional): what was done before it counts for the plan of the same day (76.5-A)
  const validPath = (o) => !!o && o.v === 1 && isDay(o.start) && (o.at == null || isAt(o.at)) && PER.includes(o.per) && MINS.includes(o.min)
    && (o.exam ? (o.days == null && isDay(o.exam) && num(o.exam) - num(o.start) >= EXAM_MIN && num(o.exam) - num(o.start) <= EXAM_MAX) : LENGTHS.includes(o.days));
  const readPath = () => {
    try { const o = JSON.parse(localStorage.getItem(PATH_KEY)); if (validPath(o)) return Object.assign({ v: 1, start: o.start, days: o.exam ? null : o.days, exam: o.exam || null, per: o.per, min: o.min }, o.at ? { at: o.at } : {}); } catch (e) { /* none or damaged: no path */ }
    return null;
  };
  const writePath = (o) => {
    try { if (!o) localStorage.removeItem(PATH_KEY); else if (validPath(o)) localStorage.setItem(PATH_KEY, JSON.stringify(o)); else return false; return true; } catch (e) { return false; }
  };
  const pathEnd = (p) => (p.exam ? num(p.exam) - 1 : num(p.start) + p.days - 1);   // the last day of the path (an exam path ends the day before the exam)
  // the practice days as day numbers: weekdays (76.5-A, B 375): 3 a week Mon, Wed, Fri; 4 Mon, Tue, Thu, Fri; 5 Mon-Fri; 6 Mon-Sat; 7 every day. A path that starts on another
  // day has its first practice day on the next of those weekdays.
  const WEEKDAYS = { 3: [1, 3, 5], 4: [1, 2, 4, 5], 5: [1, 2, 3, 4, 5], 6: [1, 2, 3, 4, 5, 6], 7: [0, 1, 2, 3, 4, 5, 6] };
  const trainDays = (p) => {
    const s = num(p.start), e = pathEnd(p), out = [];
    for (let n = s; n <= e; n++) if (WEEKDAYS[p.per].includes(new Date(n * DAY).getUTCDay())) out.push(n);
    return out;
  };
  // the minikokeet that suit the day (not longer than the minutes, and of a course taken when courses are ticked), in the order the goal suggests
  const miniFor = (index, idx, goal, minutes) => {
    const have = new Set(idx.tasks.map((t) => t.id)), byId = new Map((index.minikokeet || []).map((m) => [m.id, m]));
    return miniOrder(index, goal).filter((m) => {
      if (m.kind === 'exam' || m.minutes > minutes) return false;
      const src = byId.get(m.id), ids = src ? (src.short || []).concat(src.long || []) : [];
      return !ids.length || ids.filter((i) => have.has(i)).length * 2 >= ids.length;
    });
  };
  const path = (index, d, p, todayStr, opts) => {
    opts = opts || {};
    const goal = GOALS.includes(opts.goal) ? opts.goal : null, t0 = num(todayStr), B = p.min, e = pathEnd(p), lastWeek = e - 6;
    const idx0 = within(index, opts.courses), none = { days: [], ended: t0 > e, end: str(e), start: p.start };
    const idx = Object.assign({}, idx0, { tasks: idx0.tasks.filter((t) => t.unit !== 'fy9-harjoituskoe') });   // the practice exam is in the minikokeet box only, never a row of the path (76.5-A)
    // what the path knows is the log up to the end of yesterday: today's own list stays as it was when the day began. A plan made today also knows what was done today before it was made
    // (the diagnostic done in the morning is not given again); what is done after that never changes today's list
    const made = p.at && p.start === todayStr && dayOf(p.at) === todayStr ? p.at : null;
    const past = (d.log || []).filter((r) => { const x = dayOf(r[0]); return x && (num(x) < t0 || (made && x === todayStr && r[0] <= made)); });
    const touched = new Set(past.map((r) => r[1])), synth = past.slice();
    const planned = new Map();
    const mark = (n, t) => { planned.set(t.id, n); synth.push([str(n) + 'T10:00Z', t.id, 'a', 'ok', 0, 0, null, 'p']); };   // a planned task counts as touched for the days after it, never as evidence
    const days = trainDays(p).filter((n) => n >= t0);
    if (!days.length) return none;
    const cs = cells(past, idx, todayStr, d.cells);
    const needOf = (c, comp) => (c.W === 0 ? 0.6 : goal && sufficient(goal, comp) && c.W >= 2 && c.M >= 0.5 ? 0 : 1 - c.M);
    // the unit's need: the mean over its cells that have evidence; a unit with none is "the rest", in the order of the course
    const unitNeed = (u) => { const v = []; for (const c of COMPS) { const k = cs[u.id + '|' + c]; if (k && k.W > 0) v.push(needOf(k, c)); } return v.length ? v.reduce((x, y) => x + y, 0) / v.length : null; };
    const lessons = idx.units.filter((u) => !NOT_LESSON.includes(u.id)).map((u, i) => ({ u, i, need: unitNeed(u) }));
    const weak = lessons.filter((x) => x.need !== null && x.need >= 0.2).sort((a, b) => b.need - a.need || a.i - b.i), rest = lessons.filter((x) => !weak.includes(x));
    const order = weak.concat(rest).map((x) => x.u);
    const fit = (t) => t.min <= B;
    // the diagnostic: the diagnostic's own short tasks not yet done, up to 30 minutes in all (the minutes of those already done count)
    const isDiag = (t) => t.id.startsWith(DIAG + '#') && t.check === 'auto';
    let diagLeft = DIAG_MIN - idx.tasks.filter((t) => isDiag(t) && touched.has(t.id)).reduce((a, t) => a + t.min, 0);
    const queue = [];
    for (const t of idx.tasks) if (isDiag(t) && !touched.has(t.id) && fit(t) && t.min <= diagLeft) { queue.push({ task: t, diag: true }); diagLeft -= t.min; }
    const lessonDays = days.filter((n) => n < lastWeek);
    const open = order.filter((u) => idx.tasks.some((t) => t.unit === u.id && !touched.has(t.id) && !t.id.startsWith(DIAG + '#') && fit(t)));
    const capacity = lessonDays.length * B - queue.reduce((a, q) => a + q.task.min, 0);
    const quota = Math.max(10, Math.floor(Math.max(0, capacity) / Math.max(1, open.length) / 5) * 5);
    for (const u of open) {
      const mine = idx.tasks.map((t, i) => ({ t, i })).filter((x) => x.t.unit === u.id && !touched.has(x.t.id) && !x.t.id.startsWith(DIAG + '#') && fit(x.t));
      const want = (x) => Math.max(0, ...compsOf(x.t).map((c) => (cs[u.id + '|' + c] ? needOf(cs[u.id + '|' + c], c) : 0)));
      mine.sort((a, b) => (goal && fits(goal, b.t) ? 1 : 0) - (goal && fits(goal, a.t) ? 1 : 0) || want(b) - want(a) || a.i - b.i);
      const got = [];
      let sum = 0;
      for (const x of mine) {
        if (sum + x.t.min > quota) continue;
        if (goal === 'BA' && x.t.kind === 'long' && mine.some((y) => y.t.kind !== 'long')) continue;   // B-A: no long task while short ones are left
        got.push(x); sum += x.t.min;
      }
      got.sort((a, b) => (a.t.kind === 'long') - (b.t.kind === 'long') || mine.indexOf(a) - mine.indexOf(b));   // the short tasks first, a long one last
      for (const x of got) queue.push({ task: x.t });
    }
    const minis = miniFor(index, idx, goal, B);
    const rq = idx.tasks.filter((t) => !t.id.startsWith(DIAG + '#') && fit(t)).sort((a, b) => order.findIndex((u) => u.id === a.unit) - order.findIndex((u) => u.id === b.unit));
    // a day of revisions: the tasks the recommendations would give (due cells first, weakest cells), one after another while the minutes allow
    const review = (n, left, items) => {
      for (let round = 0; round < 4 && left >= 2; round++) {
        const res = recommend(idx, { log: synth, cells: d.cells }, str(n), { goal, courses: [], budget: left });
        let added = 0;
        for (const r of res.recs) if (!(goal === 'BA' && r.task.kind === 'long') && r.task.min <= left && !items.some((x) => x.task && x.task.id === r.task.id)) { items.push({ task: r.task, why: r.reason.key }); mark(n, r.task); left -= r.task.min; added++; }
        if (!added) break;
      }
      for (const t of rq) { if (left < 2) break; if (!(goal === 'BA' && t.kind === 'long') && t.min <= left && !touched.has(t.id) && !synth.some((r) => r[1] === t.id) && !items.some((x) => x.task && x.task.id === t.id)) { items.push({ task: t }); mark(n, t); left -= t.min; } }   // nothing to revise yet: the tasks of the course in order
      for (const t of rq) {   // the course is used up: what was done at least three days ago is done again, the chapters in the order of the path
        if (left < 2) break;
        const was = planned.get(t.id);
        if (!(goal === 'BA' && t.kind === 'long') && t.min <= left && (was === undefined || n - was >= 3) && !items.some((x) => x.task && x.task.id === t.id)) { items.push({ task: t }); mark(n, t); left -= t.min; }
      }
      return left;
    };
    const out = []; let miniAt = 0, lastIdx = 0;
    for (const n of days) {
      const items = []; let left = B;
      if (n >= lastWeek) {
        // the last week: revisions and minikokeet only (a minikoe on the first and the third practice day when it fits the minutes)
        if (lastIdx % 2 === 0 && lastIdx < 4 && miniAt < minis.length) { const m = minis[miniAt++]; items.push({ mini: m }); left -= m.minutes; }
        lastIdx++;
        left = review(n, left, items);
      } else {
        // the first task that still fits the minutes left, the diagnostic's first; a task that does not fit waits for a longer day (the day is never left half empty for it)
        const takeFrom = (diag) => { for (let i = queue.findIndex((q) => !!q.diag === diag && q.task.min <= left); i >= 0; i = queue.findIndex((q) => !!q.diag === diag && q.task.min <= left)) { const q = queue.splice(i, 1)[0]; if (synth.some((r) => r[1] === q.task.id)) continue; items.push(q); left -= q.task.min; mark(n, q.task); } };
        takeFrom(true);
        if (!queue.some((q) => q.diag)) {
          const due = recommend(idx, { log: synth, cells: d.cells }, str(n), { goal, courses: [], budget: Math.floor(left / 2) }).recs.find((r) => r.reason.key === 'stale');   // a revisit that has come due goes first
          if (due && due.task.min <= left) { items.push({ task: due.task, why: 'stale' }); left -= due.task.min; mark(n, due.task); }
          takeFrom(false);
        }
        if (left >= 2 && !queue.some((q) => q.task.min <= left)) left = review(n, left, items);   // the lessons are through, or what is left is longer than the day has minutes left: revisions fill it
      }
      out.push({ date: str(n), n, items, minutes: B - left, last: n >= lastWeek });
    }
    return { days: out, ended: false, end: str(e), start: p.start };
  };
  window.flCoach = { cells, recommend, focus, ladder, nextOne, tierOf, RUNG, compact, evidence, today, COMPS, readSet, writeSet, within, SET_KEY, GOALS, repeated, hardSteps, miniOrder, path, readPath, writePath, trainDays, pathEnd, PATH_KEY, validPath };

  // ---- (d) the views ----
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const fmt = (s, v) => String(s || '').replace(/\{(\w+)\}/g, (m, k) => (v && k in v ? v[k] : m));
  const json = (id) => { const e = document.getElementById(id); try { return e ? JSON.parse(e.textContent) : null; } catch (x) { return null; } };
  const json2 = (t) => { try { return JSON.parse(t); } catch (x) { return null; } };
  const index = json('fy9-index');
  const page = document.getElementById('fy9-coach'), row = document.getElementById('fy9-coach-row');
  if (!index || !Array.isArray(index.tasks) || !(page || row)) return;
  const host = page || row, T = (() => { try { return JSON.parse(host.dataset.t || '{}'); } catch (e) { return {}; } })();
  const data = () => V.read() || { v: 1, log: [] };
  const rank = (d) => { const e = evidence(d.log, index); return e.length || Object.keys(d.cells || {}).length; };
  const minutes = (recs) => recs.reduce((s, r) => s + (r.task.min || 0), 0);
  // a title the same in several chapters ("1. Käsite") gets the chapter's name in front of it (PR 7c)
  const spread = new Map();
  for (const t of index.tasks) { if (!spread.has(t.title)) spread.set(t.title, new Set()); spread.get(t.title).add(t.unit); }
  const named = (t) => { const u = index.units.find((x) => x.id === t.unit); return u && spread.get(t.title).size >= 3 ? u.title + ': ' + t.title : t.title; };
  const where = (t) => { const u = index.units.find((x) => x.id === t.unit); return u ? (u.n ? fmt(T.chapter, { n: u.n }) + ' ' : '') + u.title : ''; };
  const reason = (r) => (r.key === 'stale' ? fmt(T.why_stale, { n: r.days }) : T['why_' + r.key] || '');
  const SYMBOL = { none: '○', few: '◔', practise: '▲', growing: '◑', strong: '●', strongdue: '●' };

  if (row) {   // the start block of the course page (33.1): the main button and the line under it
    const main = document.getElementById('fy9-main'), st = readSet(), d = data(), p = readPath();
    const coach = row.dataset.href || 'FY9-valmentaja.html';
    const mine = p ? path(index, d, p, today(), { goal: st.goal, courses: st.courses }).days.find((x) => x.date === today()) : null;
    let live = null;   // an exam in progress on this device (its clock is running: koetila.js)
    try { const o = JSON.parse(localStorage.getItem('ruukkilabra:fy9-koetila')); if (o && o.exams) live = miniOrder(index, st.goal).find((m) => o.exams[m.id] && o.exams[m.id].state === 'run') || null; } catch (e) { /* none */ }
    const res = recommend(index, d, today(), { goal: st.goal, courses: st.courses });
    const items = mine ? mine.items : [], pick = items.find((x) => x.task);
    const lead = focus(index, d, today(), { goal: st.goal, courses: st.courses }).top[0];   // work queue 110: when the coach shows the three skills, the button goes to the first task of the first one
    const first = lead ? lead.tasks[0] : pick ? pick.task : !res.diag && res.recs.length ? res.recs[0].task : null;
    if (!live && !first) return;   // a first visit: the diagnostic stays the main button
    let n = 0, m = 0;
    if (items.length) { n = items.length; m = mine.minutes; } else if (!res.diag && res.recs.length) { n = res.recs.length; m = Math.round(minutes(res.recs) / 5) * 5 || minutes(res.recs); }
    const nodes = [];
    if (live) { main.href = live.href; nodes.push(el('span', 'fy9-next-task', live.kind === 'exam' ? T.mini_exam : fmt(T.mini_item, { min: live.minutes, pts: live.points }))); }
    else { main.href = first.href; nodes.push(el('span', 'fy9-next-task', named(first)), el('span', 'fy9-next-where', where(first) + ' · ' + fmt(T.min, { n: first.min }))); }
    main.textContent = T.resume;
    if (n) { const a = el('a', 'fy9-next-day', fmt(n === 1 ? T.row_one : T.row_n, { n, m })); a.href = coach + '#lukusuunnitelma'; nodes.push(a); }
    row.replaceChildren(...nodes);
    row.hidden = false;
    return;
  }

  // the coach page
  const d = data(), t = today();
  if (compact(d, index)) V.write(d);   // (a damaged or newer log is not compacted: data() is then empty and is never written)
  let st = readSet();
  const areas = document.getElementById('coach-areas');
  let showToday = () => {};
  // 78.2: "Aloita päivän harjoittelu" goes to the first task of the day; the rest of the day travels in the address (?pv=, the tasks still to do; ?pk=, ?pm= the place and the count),
  // so a unit page can show one "Seuraava tehtävä" link without anything stored
  const dayLink = (hrefs) => {
    const [first, ...rest] = hrefs, [u, h] = first.split('#');
    return u + '?pv=' + rest.map(encodeURIComponent).join(',') + '&pk=1&pm=' + hrefs.length + (h ? '#' + h : '');
  };
  const render = () => {
    const res = recommend(index, d, t, { goal: st.goal, courses: st.courses });
    if (areas && !res.diag) {
      const names = T.comp || {}, unitName = (id) => { const u = index.units.find((x) => x.id === id); return u ? (u.n ? u.n + ' ' : '') + u.title : id; };
      const box = document.createDocumentFragment(), shown = within(index, st.courses).units;
      for (const c of COMPS) {
        const mine = shown.map((u) => [u.id, res.cells[u.id + '|' + c]]).filter((x) => x[1]);
        if (!mine.length) continue;
        const count = {}; mine.forEach(([, s]) => { count[s.state] = (count[s.state] || 0) + 1; });
        const det = el('div', 'coach-comp'), sum = el('p', 'coach-comp-head'), tab = el('table', 'coach-table');   // flat: no opening box inside the box (78.2)
        sum.append(el('span', 'coach-comp-name', names[c] || c));
        const strong = (count.strong || 0) + (count.strongdue || 0);
        sum.append(el('span', 'coach-comp-sum', [strong && T.state_strong + ' ' + strong, count.growing && T.state_growing + ' ' + count.growing, count.practise && T.state_practise + ' ' + count.practise].filter(Boolean).join(' · ') || T.state_none));
        const body = el('tbody');
        for (const [id, s] of mine) {
          const tr = el('tr'), th = el('th', '', unitName(id)); th.scope = 'row';
          const td = el('td', 'coach-state s-' + s.state), word = el('span', 'coach-word', T['state_' + s.state]);
          td.append(el('span', 'coach-mark', SYMBOL[s.state]), word);
          if (s.W > 0) td.append(el('span', 'coach-basis', fmt(T.basis, { n: s.n, d: s.days }) + (s.own ? ' · ' + T.own : '')));
          td.querySelector('.coach-mark').setAttribute('aria-hidden', 'true');
          tr.append(th, td); body.append(tr);
        }
        tab.append(body); det.append(sum, tab); box.append(det);
      }
      const holder = areas.querySelector('.coach-areas-body');
      holder.replaceChildren(box, el('p', 'coach-note', T.note));
      areas.hidden = false;
    }
    showOne();
    showHeat(res);
    showSum(res);
    showToday();
  };
  // (69.3) one task at a time: the first recommendation as a card, Ohita takes the next one; the skipped ones live in this page's memory only
  const one = document.getElementById('coach-one');
  const skipped = [];
  const unitLabel = (id) => { const u = index.units.find((x) => x.id === id); return u ? (u.n ? u.n + ' ' : '') + u.title : id; };
  const showOne = () => {   // 78.2: the one recommendation of the Harjoittele view (nextOne): the topic and level, the minutes, the reason, one main button, Ohita as a quiet one
    if (!one) return;
    const body = one.querySelector('.coach-one-body'), res = nextOne(index, d, t, { goal: st.goal, courses: st.courses, skip: skipped });
    const top = res.diag ? [] : focus(index, d, t, { goal: st.goal, courses: st.courses }).top;
    const listed = res.diag || top.length > 0, plain = document.getElementById('coach-one-h');
    one.classList.toggle('is-focus', top.length > 0); plain.hidden = listed; one.setAttribute('aria-labelledby', listed ? 'coach-focus-h' : 'coach-one-h');
    if (top.length) { showFocus(body, top); one.hidden = false; return; }
    if (res.diag) {   // no evidence yet: the diagnostic is the one thing to do
      const card = el('div', 'coach-one-card'), go = el('a', 'coach-go', T.diag); go.href = page.dataset.diag || 'fy9-koe.html#testi-ohje';
      const acts = el('div', 'coach-one-acts'); acts.append(go);
      const h = el('h2', 'coach-focus-h', T.focus_h3); h.id = 'coach-focus-h'; card.append(h, el('p', 'coach-focus-goal', T.focus_empty), acts);
      body.replaceChildren(card); one.hidden = false; return;
    }
    if (!res.rec) { plain.hidden = false; one.hidden = true; body.replaceChildren(); return; }
    const r = res.rec, tk = r.task;
    const head = el('p', 'coach-one-head'), lab = el('span', 'coach-one-label', unitLabel(tk.unit) + ' · ' + T['tier_' + tierOf(tk)]);
    head.append(lab, el('span', 'coach-min', fmt(T.min, { n: tk.min })));
    const card = el('div', 'coach-one-card');
    card.append(head, el('h3', '', named(tk)), el('p', 'coach-why', reason(r.reason)));
    const acts = el('div', 'coach-one-acts'), skip = el('button', 'coach-skip', T.skip); skip.type = 'button';
    const go = el('a', 'coach-go', T.one_start); go.href = tk.href;
    skip.addEventListener('click', () => { skipped.push(tk.id); showOne(); const f = one.querySelector('.coach-skip') || one.querySelector('.coach-go'); if (f) f.focus(); });
    acts.append(skip, go);
    card.append(acts);
    body.replaceChildren(card);
    one.hidden = false;
  };
  // work queue 110: the list of the skills to start from, in place of the one card; the first row is open and holds the one main button
  const shown = (x) => {   // in this list only, a starting-level task is named by what it is about: "Lähtötaso 3: hissi pysähtyy" -> "Hissi pysähtyy"
    if (!/#lt-\d+$/.test(x.id)) return named(x);
    const s = x.title.replace(/^[^:]{0,40}?\d+\s*:\s*/, '');
    return s ? s[0].toUpperCase() + s.slice(1) : x.title;
  };
  const skillName = (s) => ((T.heat_unit || {})[s.unit] || unitLabel(s.unit)) + ': ' + String((T.heat_comp || {})[s.comp] || s.comp).toLowerCase();
  const why = (r) => fmt(T['focus_' + (r.key === 'same' && r.n === 2 ? 'same2' : r.key)], { n: r.n, m: r.m, step: (T.steps || {})[r.step] || r.step, task: r.task ? shown(taskById(r.task)) : '' });
  const taskById = (id) => index.tasks.find((x) => x.id === id);
  const showFocus = (body, top) => {
    const card = el('div', 'coach-one-card coach-focus'), h = el('h2', 'coach-focus-h', T['focus_h' + top.length]); h.id = 'coach-focus-h';
    const goal = el('p', 'coach-focus-goal', st.goal ? T['focus_goal_' + st.goal] + ' ' : ''), set_ = el('a', '', st.goal ? T.path_change : T.focus_set_goal);
    set_.href = '#asetukset'; goal.append(set_);
    const rows = el('ol', 'coach-focus-rows');
    top.forEach((s, i) => {
      const li = el('li'), det = el('details'), sum = el('summary'), u = index.units.find((x) => x.id === s.unit), tasks = el('ol', 'coach-focus-tasks');
      det.open = i === 0;
      sum.append(el('span', 'coach-focus-name', (i + 1) + '. ' + skillName(s)), el('span', 'coach-focus-why', why(s.reason)),
        el('span', 'coach-focus-meta', (u && u.n ? fmt(T.chapter, { n: u.n }) + ' · ' : '') + fmt(T.min, { n: s.min })));
      for (const x of s.tasks) { const q = el('li'), a = el('a', '', shown(x)); a.href = x.href; q.append(a, el('span', 'coach-min', fmt(T.min, { n: x.min }))); tasks.append(q); }
      det.append(sum, tasks);
      if (i === 0) { const go = el('a', 'coach-go', T.one_start); go.href = s.tasks[0].href; det.append(go); }
      li.append(det); rows.append(li);
    });
    card.append(h, goal, rows);
    if (top.length < 3) {   // fewer than three: the coach's one recommendation stays as a quiet row
      const rec = nextOne(index, d, t, { goal: st.goal, courses: st.courses, skip: top.flatMap((s) => s.tasks.map((x) => x.id)) }).rec;
      if (rec) { const p = el('p', 'coach-focus-next', T.focus_next + ' '), a = el('a', '', shown(rec.task)); a.href = rec.task.href; p.append(a, document.createTextNode(' · ' + fmt(T.min, { n: rec.task.min }))); card.append(p); }
    }
    body.replaceChildren(card);
  };
  // (69.3) the difficulty ladder of one topic: three tiers, a rung is five right at the first attempt; every tier can be opened at any time
  let ladderUnit = null;
  const showLadder = (view, holder) => {
    const units = view.units; if (!units.length) return;
    if (!ladderUnit || !units.some((u) => u.id === ladderUnit)) ladderUnit = (nextOne(index, d, t, { goal: st.goal, courses: st.courses }).rec || { task: { unit: units[0].id } }).task.unit;
    if (!units.some((u) => u.id === ladderUnit)) ladderUnit = units[0].id;
    const box = el('div', 'coach-ladder'), sel2 = el('select', 'coach-ladder-unit'), list = el('ol', 'coach-ladder-list');
    sel2.id = 'coach-ladder-unit'; sel2.setAttribute('aria-label', T.ladder_h);
    for (const u of units) { const o = el('option', '', unitLabel(u.id)); o.value = u.id; if (u.id === ladderUnit) o.selected = true; sel2.append(o); }
    const draw = () => {
      const lad = ladder(d.log, index, ladderUnit), rows = [];
      for (const x of lad.tiers) {
        const li = el('li', 'coach-rung' + (x.tier === lad.cur ? ' cur' : '')), h = el('h3', '', T['tier_' + x.tier]);
        const dots = el('span', 'coach-dots'); dots.setAttribute('aria-hidden', 'true');
        for (let i = 0; i < RUNG; i++) dots.append(el('b', i < x.dots ? 'f' : ''));
        const txt = fmt(T.right_n, { n: x.dots, m: RUNG }), cnt = el('span', 'coach-rung-n', txt);
        const a = el('a', 'coach-go', x.tier === lad.cur ? T.cont : T.one_go); a.href = x.next.href;
        a.setAttribute('aria-label', a.textContent + ' · ' + unitLabel(ladderUnit) + ' · ' + T['tier_' + x.tier]);
        if (x.tier === lad.cur) li.setAttribute('aria-current', 'true');
        li.append(h, dots, cnt, el('span', 'coach-rung-t', count(x.total)), a); rows.push(li);
      }
      list.replaceChildren(...rows);
    };
    sel2.addEventListener('change', () => { ladderUnit = sel2.value; draw(); });
    const h2 = el('div', 'visually-hidden'); h2.append(el('h2', '', T.ladder_h));   // the view's summary is no heading: the rungs' h3 need an h2 (76.5-G)
    draw(); box.append(h2, sel2, list); holder.append(box);
  };
  // (69.2) the heat map: the units (rows) by the six competencies (columns), the cells' states of flCoach.cells as a mark, a word and a colour; a cell opens its pack
  // (the tasks with that unit and competency, by tier) beside no new state: nothing here is stored, the open cell is only on the page
  const heat = document.getElementById('coach-heat');
  const MARK = { none: '·', few: '~', practise: '→', growing: '↗', strong: '✓', strongdue: '✓' };
  const abbr = (x) => (x.length > 6 ? x.slice(0, 4) + '.' : x);
  const count = (n) => fmt(n === 1 ? T.heat_one : T.heat_n, { n });
  let sel = null;   // 'unit|comp' of the open cell
  const showHeat = (res) => {
    if (!heat) return;
    const view = within(index, st.courses), sc = T.heat_comp || {}, su = T.heat_unit || {}, cn = T.comp || {};
    const unitName = (u) => (u.n ? u.n + ' ' : '') + u.title, shortU = (u) => su[u.id] || u.title, shortC = (c) => sc[c] || cn[c] || c;
    const pool = new Map();
    for (const tk of view.tasks) for (const c of compsOf(tk)) { const k = tk.unit + '|' + c; if (!pool.has(k)) pool.set(k, []); pool.get(k).push(tk); }
    const seen = new Set(evidence(d.log, index).map((e) => e.task));
    const table = el('table', 'coach-heat-table'), head = el('thead'), hr = el('tr'), tb = el('tbody');
    table.setAttribute('role', 'grid');
    hr.append(el('td'));
    for (const c of COMPS) {
      const th = el('th'); th.scope = 'col';
      const full = el('span', 'hm-full', shortC(c)), short = el('span', 'hm-short', abbr(shortC(c)));
      short.setAttribute('aria-hidden', 'true'); th.append(full, short); hr.append(th);
    }
    head.append(hr); table.append(head);
    view.units.forEach((u, r) => {
      const tr = el('tr'), th = el('th'); th.scope = 'row';
      const full = el('span', 'hm-full', unitName(u)), short = el('span', 'hm-short', shortU(u));
      short.setAttribute('aria-hidden', 'true'); th.append(full, short); tr.append(th);
      COMPS.forEach((c, j) => {
        const k = u.id + '|' + c, td = el('td'), list = pool.get(k) || [], cell = res.cells[k];
        td.setAttribute('role', 'gridcell');
        if (!list.length || !cell) { td.append(el('span', 'hm-empty', '–')); td.firstChild.setAttribute('aria-hidden', 'true'); tr.append(td); return; }
        const b = el('button', 'hm s-' + cell.state); b.type = 'button'; b.dataset.k = k; b.dataset.r = r; b.dataset.c = j;
        b.append(el('span', 'hm-mark', MARK[cell.state]), el('span', 'hm-n', String(list.length)));
        b.firstChild.setAttribute('aria-hidden', 'true'); b.lastChild.setAttribute('aria-hidden', 'true');
        b.setAttribute('aria-label', shortU(u) + ', ' + shortC(c) + ': ' + T['state_' + cell.state] + ', ' + count(list.length));
        b.setAttribute('aria-pressed', k === sel ? 'true' : 'false');
        b.tabIndex = -1; td.append(b); tr.append(td);
      });
      tb.append(tr);
    });
    table.append(tb);
    const flat = [...tb.querySelectorAll('button.hm')];
    const stop = flat.find((b) => b.dataset.k === sel) || flat[0];
    if (stop) stop.tabIndex = 0;
    // one tab stop in the grid, the arrow keys move between the cells (96 buttons are not 96 tab stops)
    table.addEventListener('keydown', (e) => {
      const b = e.target.closest && e.target.closest('button.hm'); if (!b) return;
      const dr = e.key === 'ArrowDown' ? 1 : e.key === 'ArrowUp' ? -1 : 0, dc = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!dr && !dc && e.key !== 'Home' && e.key !== 'End') return;
      e.preventDefault();
      let r = Number(b.dataset.r), c = Number(b.dataset.c), to = null;
      if (e.key === 'Home') c = 0; else if (e.key === 'End') c = COMPS.length - 1; else { r += dr; c += dc; }
      while (r >= 0 && r < view.units.length && c >= 0 && c < COMPS.length) {
        to = tb.querySelector('button.hm[data-r="' + r + '"][data-c="' + c + '"]');
        if (to || !dr) break;   // a gap (a cell with no task) is passed over only upward and downward
        r += dr;
      }
      if (to) { flat.forEach((x) => { x.tabIndex = -1; }); to.tabIndex = 0; to.focus(); }
    });
    const cur = el('p', 'coach-heat-cur', ' '); cur.setAttribute('aria-hidden', 'true');   // the full names of the cell in focus or open (the grid's headers are short on a phone)
    const say = (b) => { const k = b && b.dataset.k; if (!k) return; const [uid, c] = k.split('|'), u = view.units.find((x) => x.id === uid); cur.textContent = u ? unitName(u) + ' × ' + shortC(c) : ' '; };
    table.addEventListener('focusin', (e) => say(e.target.closest && e.target.closest('button.hm')));
    table.addEventListener('mouseover', (e) => say(e.target.closest && e.target.closest('button.hm')));
    const legend = el('ul', 'coach-heat-legend');
    for (const s of ['none', 'few', 'practise', 'growing', 'strong']) {
      const li = el('li'), sw = el('i', 'hm-sw s-' + s); sw.setAttribute('aria-hidden', 'true');
      li.append(sw, el('span', '', MARK[s] + ' ' + T['state_' + s])); legend.append(li);
    }
    const pack = el('div', 'coach-pack'); pack.setAttribute('aria-live', 'polite');
    const open = (k) => {
      sel = k; say(flat.find((x) => x.dataset.k === k));
      flat.forEach((x) => { x.setAttribute('aria-pressed', x.dataset.k === k ? 'true' : 'false'); if (k && flat.some((y) => y.dataset.k === k)) x.tabIndex = x.dataset.k === k ? 0 : -1; });
      const [uid, c] = k.split('|'), u = view.units.find((x) => x.id === uid), list = pool.get(k) || [], cell = res.cells[k];
      if (!u || !list.length || !cell) { pack.replaceChildren(); pack.hidden = true; return; }
      const box = el('section', 'coach-packbox');
      const h = el('h3', '', unitName(u) + ' × ' + shortC(c)); h.id = 'coach-pack-h'; box.setAttribute('aria-labelledby', 'coach-pack-h');
      box.append(h, el('p', 'coach-pack-state', T['state_' + cell.state] + ' · ' + count(list.length)));
      const tiers0 = [1, 2, 3].map((n) => list.filter((x) => (x.tier || 2) === n).sort((a, b) => a.min - b.min)).flat();
      const first = tiers0.find((x) => !seen.has(x.id)) || tiers0[0];   // the easiest task not yet tried
      const go = el('a', 'coach-go', T.open_pack); go.href = first.href;
      box.append(el('p', 'coach-pack-go'), el('p', 'coach-pack-first', named(first) + ' · ' + fmt(T.min, { n: first.min })));
      box.firstChild; box.querySelector('.coach-pack-go').append(go);
      const tiers = [1, 2, 3].map((n) => [n, list.filter((x) => (x.tier || 2) === n).sort((a, b) => a.min - b.min)]).filter((x) => x[1].length);
      for (const [n, items] of tiers) {
        const g = el('section', 'coach-tier'), ol = el('ol', 'coach-tierlist');
        g.append(el('h4', '', T['tier_' + n] + ' · ' + count(items.length)));
        for (const x of items) {
          const li = el('li'), a = el('a', 'coach-task', named(x)); a.href = x.href;
          li.append(a, el('span', 'coach-min', fmt(T.min, { n: x.min })));
          if (seen.has(x.id)) { li.classList.add('done'); const dn = el('span', 'coach-done'); dn.append(el('span', '', '✓ '), el('span', 'visually-hidden', T.path_done)); dn.firstChild.setAttribute('aria-hidden', 'true'); li.insertBefore(dn, li.lastChild); }
          ol.append(li);
        }
        g.append(ol); box.append(g);
      }
      pack.replaceChildren(box); pack.hidden = false;
    };
    table.addEventListener('click', (e) => {
      const b = e.target.closest && e.target.closest('button.hm'); if (!b) return;
      open(b.dataset.k);
      const r = pack.getBoundingClientRect();
      if (r.bottom > innerHeight || r.top < 0) pack.scrollIntoView({ block: 'nearest' });   // on a phone the pack is under the grid
    });
    heat.querySelector('.coach-heat-body').replaceChildren(cur, el('div', 'coach-heat-scroll', null), legend, pack);
    heat.querySelector('.coach-heat-scroll').append(table);
    const ladderBox = document.getElementById('coach-ladder');   // the difficulty levels are a view of their own, closed (78.2)
    if (ladderBox) { const lh = ladderBox.querySelector('.coach-ladder-holder'); lh.replaceChildren(); showLadder(view, lh); ladderBox.hidden = !lh.firstChild; }
    open(sel && pool.has(sel) ? sel : '');
    heat.hidden = false;
  };
  // 78.2: the Osaaminen view starts with one short list by topic (chapter), one state each, from the cells of the competency model and nothing else (no number is made up):
  // Ei vielä = no area of the topic has evidence ("few" counts as none); otherwise the weakest state with evidence: Harjoittele, else Kehittyy, else Vahva ("strongdue" is Vahva).
  // Harjoittele is a link to the easiest task of the topic not yet tried. The practice exam is not a topic: it is in the minikokeet row of Harjoittele.
  const sum = document.getElementById('coach-sum');
  function showSum(res) {
    if (!sum) return;
    const view = within(index, st.courses), topics = json2(sum.dataset.topics) || {}, order = [], exam = new Set(Object.keys(index.koetila || {}));
    const tasksOf = new Map();
    for (const tk of view.tasks) for (const c of compsOf(tk)) tasksOf.set(tk.unit + '|' + c, true);
    const seen = new Set(evidence(d.log, index).map((e) => e.task)), by = new Map();
    for (const u of view.units) {
      if (exam.has(u.id)) continue;
      if (!by.has(u.chapter)) { by.set(u.chapter, { strong: 0, growing: 0, practise: 0, units: new Set() }); order.push(u.chapter); }
      const n = by.get(u.chapter); n.units.add(u.id);
      for (const c of COMPS) {
        const cell = res.cells[u.id + '|' + c];
        if (!tasksOf.has(u.id + '|' + c) || !cell) continue;
        const s = cell.state === 'strongdue' ? 'strong' : cell.state;
        if (s in n) n[s]++;
      }
    }
    const ul = el('ul'); let any = false;
    for (const ch of order) {
      const n = by.get(ch), li = el('li'), name = topics[ch] || fmt(T.chapter, { n: ch });
      const state = n.practise ? 'practise' : n.growing ? 'growing' : n.strong ? 'strong' : 'none';
      if (state !== 'none') any = true;
      li.append(el('span', '', name));
      if (state === 'practise') {
        const pool = view.tasks.filter((x) => n.units.has(x.unit)).sort((x, y) => (x.tier || 2) - (y.tier || 2) || x.min - y.min);
        const go = pool.find((x) => !seen.has(x.id)) || pool[0], a = el('a', 'coach-st', T.state_practise);
        if (go) { a.href = go.href; a.setAttribute('aria-label', T.state_practise + ': ' + name); li.append(a); } else li.append(el('span', 'coach-st', T.state_practise));
      } else li.append(el('span', 'coach-st', state === 'none' ? T.sum_none : T['state_' + state]));
      ul.append(li);
    }
    const parts = [];
    if (!any) {   // nothing measured yet: one line and the way to start
      const a = el('a', '', T.start); a.href = page.dataset.diag || 'fy9-koe.html#testi-ohje';
      const p = el('p', 'coach-sum-none', T.state_none + '. '); p.append(a); parts.push(p);
    } else parts.push(ul, el('p', 'coach-note', T.note));
    sum.replaceChildren(...parts);
  }
  const todayRow = document.getElementById('coach-todayrow');
  showToday = () => {   // with a plan, one line about today under the next task; it is a link to the Lukusuunnitelma view
    if (!todayRow) return;
    const p = readPath(), mine = p ? path(index, d, p, today(), { goal: st.goal, courses: st.courses }).days.find((x) => x.date === today()) : null;
    if (!mine || !mine.items.length) { todayRow.hidden = true; return; }
    const a = el('a', '', fmt(mine.items.length === 1 ? T.row_one : T.row_n, { n: mine.items.length, m: mine.minutes })); a.href = '#lukusuunnitelma';
    todayRow.replaceChildren(a); todayRow.hidden = false;
  };
  const miniBox = document.getElementById('coach-mini');
  const showMini = () => {   // the minikokeet and the practice exam, in the order the goal suggests; closed until opened
    if (!miniBox) return;
    const names = json2(miniBox.dataset.mini) || {}, holder = el('div', 'coach-minigroups'), groups = [];
    for (const m of miniOrder(index, st.goal)) {   // 30 min, 60 min and the whole exam, each group in the goal's order (existing texts only)
      const key = m.kind === 'exam' ? 'exam' : String(m.minutes);
      let g = groups.find((x) => x.key === key);
      if (!g) { g = { key, minutes: m.minutes, items: [] }; groups.push(g); }
      g.items.push(m);
    }
    for (const g of groups) {
      const sec = el('section', 'coach-minigroup'), ol = el('ol', 'coach-minilist');
      if (g.key !== 'exam') sec.append(el('h3', 'coach-minigroup-h', fmt(T.path_mins, { n: g.minutes })));
      for (const m of g.items) {
        const li = el('li', 'coach-mini-item'), a = el('a', 'coach-task', m.kind === 'exam' ? T.mini_exam : names[m.id] || m.id); a.href = m.href;
        li.append(a, el('span', 'coach-min', fmt(T.mini_item, { min: m.minutes, pts: m.points })));
        ol.append(li);
      }
      sec.append(ol); holder.append(sec);
    }
    miniBox.querySelector('.coach-mini-body').replaceChildren(holder);
  };
  render(); showMini();

  // the two settings (PR 4b): saved the moment they change, on this device only
  const set = document.getElementById('coach-set');
  if (set) {
    const save = () => { const ok = writeSet(st); if (!ok) note.hidden = false; render(); showMini(); showClear(); showPath(); };
    const goals = el('fieldset', 'coach-opts'), gl = el('legend', '', T.goal_lead);
    goals.append(gl);
    for (const g of [''].concat(GOALS)) {
      const lab = el('label', 'coach-opt'), r = el('input'); r.type = 'radio'; r.name = 'coach-goal'; r.value = g; r.checked = (st.goal || '') === g;
      r.addEventListener('change', () => { st.goal = g || null; save(); });
      lab.append(r, el('span', '', g ? T['goal_' + g] : T.goal_none)); goals.append(lab);
    }
    const cs = el('fieldset', 'coach-opts coach-courses'), cl = el('legend', '', T.courses_h);
    cs.append(cl, el('p', 'coach-set-lead', T.courses_lead + ' ' + T.courses_none));
    const grid = el('div', 'coach-course-grid');
    for (let n = 1; n <= 8; n++) {
      const lab = el('label', 'coach-opt'), c = el('input'); c.type = 'checkbox'; c.value = String(n); c.checked = st.courses.includes(n);
      c.addEventListener('change', () => { st.courses = [...grid.querySelectorAll('input:checked')].map((x) => Number(x.value)); save(); });
      lab.append(c, el('span', '', 'FY' + n)); grid.append(lab);
    }
    cs.append(grid);
    const note = el('p', 'notice', T.nostore); note.hidden = true;
    set.replaceChildren(goals, cs, el('p', 'coach-note', T.set_note), note);
  }

  let showClear = () => {};
  // the revision path (PR 7): three choices, then the days of this week as a list; changeable and removable, kept on this device only
  const pathBox = document.getElementById('coach-path');   // the Lukusuunnitelma view (78.2): the summary, today, the next days; the choices sit behind Muuta and Muokkaa
  let showPath = () => {};
  if (pathBox) {
    const body = pathBox.querySelector('.coach-path-body'), lang = document.documentElement.lang || 'fi';
    const DEFAULT = { days: 14, exam: null, per: 5, min: 40 };
    let formOpen = false;
    const radios = (name, legend, opts, cur) => {
      const f = el('fieldset', 'coach-opts'); f.append(el('legend', '', legend));
      const row = el('div', 'coach-optrow');
      for (const [v, label] of opts) {
        const lab = el('label', 'coach-opt'), r = el('input'); r.type = 'radio'; r.name = name; r.value = String(v); r.checked = String(cur) === String(v);
        lab.append(r, el('span', '', label)); row.append(lab);
      }
      f.append(row); return f;
    };
    const names = () => json2(document.getElementById('coach-mini') && document.getElementById('coach-mini').dataset.mini) || {};
    const form = (p) => {
      const cur = p || DEFAULT, f = el('form', 'coach-pathform'), t0 = today();
      const len = radios('path-len', T.path_len, [[14, T.path_14], [28, T.path_28], ['exam', T.path_exam]], cur.exam ? 'exam' : cur.days);
      const dl = el('label', 'coach-date'), date = el('input'); date.type = 'date'; date.value = cur.exam || '';
      date.min = str(num(t0) + EXAM_MIN); date.max = str(num(t0) + EXAM_MAX); date.setAttribute('aria-label', T.path_exam);
      dl.append(date); len.append(dl);
      const showDate = () => { dl.hidden = (f.querySelector('input[name="path-len"]:checked') || {}).value !== 'exam'; };   // the date of the exam is asked only when the exam day is the choice
      len.addEventListener('change', showDate);
      const per = radios('path-per', T.path_per, PER.map((n) => [n, String(n)]), cur.per), min = radios('path-min', T.path_min, MINS.map((n) => [n, fmt(T.path_mins, { n })]), cur.min);
      const save = el('button', 'coach-save', T.path_save); save.type = 'submit';
      const warn = el('p', 'notice', T.nostore); warn.hidden = true;
      const acts = el('div', 'coach-pathacts', null); acts.append(save);
      if (p) {   // removing the plan is asked first
        const del = el('button', 'coach-pathdel', T.path_del); del.type = 'button';
        del.addEventListener('click', () => { if (!window.confirm(T.path_del_confirm)) return; writePath(null); formOpen = false; showPath(); });
        acts.append(del);
      }
      f.append(len, per, min, acts, warn);
      showDate();
      f.addEventListener('submit', (e) => {
        e.preventDefault();
        const v = (n) => (f.querySelector('input[name="' + n + '"]:checked') || {}).value, mode = v('path-len');
        const next = { v: 1, start: t0, days: mode === 'exam' ? null : Number(mode), exam: mode === 'exam' ? date.value || null : null, per: Number(v('path-per')), min: Number(v('path-min')) };
        if (p && p.days === next.days && p.exam === next.exam) { next.start = p.start; if (p.at) next.at = p.at; }   // a change of the days or the minutes keeps the start (and the moment the plan was made); a new length starts today
        if (!next.at && next.start === t0) next.at = nowAt();
        if (!validPath(next)) { date.setCustomValidity(' '); date.reportValidity(); date.setCustomValidity(''); return; }
        if (!writePath(next)) { warn.hidden = false; return; }
        formOpen = false; showPath();
      });
      return f;
    };
    const toggle = (text, id) => {   // the button that opens and closes the choices
      const b = el('button', 'coach-pathedit', text); b.type = 'button'; b.setAttribute('aria-expanded', String(formOpen)); b.setAttribute('aria-controls', id);
      b.addEventListener('click', () => { formOpen = !formOpen; showPath(); const n = body.querySelector('.coach-pathedit'); if (n) n.focus(); });
      return b;
    };
    // the tasks of one day, grouped by chapter
    const groupsOf = (x, done) => {
      const ul = el('ul', 'coach-pathitems'), groups = new Map(), nm = names();
      for (const it of x.items) {
        const key = it.task ? it.task.unit : '';
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push(it);
      }
      for (const [unitId, its] of groups) {
        const g = el('li', 'coach-pathgroup'), u = index.units.find((y) => y.id === unitId), gl = el('ul', 'coach-pathtasks');
        if (its[0].task && u) g.append(el('p', 'coach-where', (u.n ? fmt(T.chapter, { n: u.n }) + ' ' : '') + u.title));
        for (const it of its) {
          const q = el('li');
          if (it.mini) { const a = el('a', 'coach-task', it.mini.kind === 'exam' ? T.mini_exam : nm[it.mini.id] || it.mini.id); a.href = it.mini.href; q.append(a, el('span', 'coach-min', fmt(T.mini_item, { min: it.mini.minutes, pts: it.mini.points }))); }
          else {
            const a = el('a', 'coach-task', named(it.task)); a.href = it.task.href; q.append(a, el('span', 'coach-min', fmt(T.min, { n: it.task.min })));
            if (done.has(it.task.id)) q.append(el('span', 'coach-done', T.path_done));
          }
          gl.append(q);
        }
        g.append(gl); ul.append(g);
      }
      return ul;
    };
    const dateOf = (x) => new Date(x.n * DAY).toLocaleDateString(lang, { weekday: 'short', day: 'numeric', month: 'numeric', timeZone: 'UTC' });
    const chaptersOf = (x) => { const c = []; for (const it of x.items) { const u = it.task && index.units.find((y) => y.id === it.task.unit); if (u && u.n && !c.includes(u.n)) c.push(u.n); } return c; };
    const headOf = (parent, x, t0) => {
      parent.append(el('strong', '', dateOf(x)));
      if (x.date === t0) parent.append(el('span', 'coach-today', T.path_today));
      parent.append(el('span', 'coach-min', fmt(T.min, { n: x.minutes })));
      const ch = chaptersOf(x);
      if (ch.length) parent.append(el('span', 'coach-chapters', ch.length === 1 ? fmt(T.chapter, { n: ch[0] }) : fmt(T.path_chapters, { list: ch.join(', ') })));
    };
    let allOpen = false;
    showPath = () => {
      const p = readPath(), t0 = today(), parts = [];
      if (!p) {   // no plan yet: the defaults on one line, one button to make it, the choices behind Muuta
        parts.push(el('p', 'coach-pathsum', fmt(T.path_sum, { days: DEFAULT.days, per: DEFAULT.per, min: DEFAULT.min })));
        const acts = el('div', 'coach-pathacts'), go = el('button', 'coach-go coach-create', T.path_create); go.type = 'button';
        const warn = el('p', 'notice', T.nostore); warn.hidden = true;
        go.addEventListener('click', () => { if (!writePath({ v: 1, start: t0, days: DEFAULT.days, exam: null, per: DEFAULT.per, min: DEFAULT.min, at: nowAt() })) { warn.hidden = false; return; } formOpen = false; showPath(); render(); });
        acts.append(go, toggle(T.path_change, 'coach-pathform'));
        parts.push(acts, warn);
        if (formOpen) { const f = form(null); f.id = 'coach-pathform'; parts.push(f); }
      } else {
        const res = path(index, d, p, t0, { goal: st.goal, courses: st.courses });
        const total = (p.days || num(p.exam) - num(p.start));
        parts.push(el('p', 'coach-pathsum', fmt(T.path_sum, { days: total, per: p.per, min: p.min })));
        const doneOn = (date) => new Set((d.log || []).filter((r) => dayOf(r[0]) === date).map((r) => r[1]));   // what the log already holds for that day: nothing new is stored
        const mine = res.days.find((x) => x.date === t0);
        if (!res.days.length) parts.push(el('p', 'coach-note', T.path_over));
        if (mine) {
          const done = doneOn(t0), h = el('h2', 'coach-pathtoday', T.path_today + ' · ' + fmt(T.min, { n: mine.minutes }));
          parts.push(h, groupsOf(mine, done));
          const left = mine.items.filter((it) => it.mini || !done.has(it.task.id)).map((it) => (it.mini || it.task).href);
          if (left.length) { const go = el('a', 'coach-go coach-daygo', T.day_go); go.href = dayLink(left); parts.push(el('p', 'coach-pathacts', null)); parts[parts.length - 1].append(go); }
        }
        const later = res.days.filter((x) => x.n > num(t0)), shown = allOpen ? later : later.slice(0, 4);
        if (later.length) {
          const ol = el('ol', 'coach-pathdays');
          for (const x of shown) {
            const li = el('li', 'coach-pathday');
            if (allOpen) {   // the whole plan: every day opens to its tasks
              const det = el('details'), sum = el('summary'); headOf(sum, x, t0); det.append(sum, groupsOf(x, doneOn(x.date))); li.append(det);
            } else { const row = el('p', 'coach-pathrow'); headOf(row, x, t0); li.append(row); }
            ol.append(li);
          }
          parts.push(ol);
          if (later.length > 4) {
            const all = el('button', 'coach-pathall', allOpen ? T.path_one : T.path_all); all.type = 'button'; all.setAttribute('aria-expanded', String(allOpen));
            all.addEventListener('click', () => { allOpen = !allOpen; showPath(); const n = body.querySelector('.coach-pathall'); if (n) n.focus(); });
            parts.push(all);
          }
        }
        const acts = el('div', 'coach-pathacts'); acts.append(toggle(T.path_edit, 'coach-pathform')); parts.push(acts);
        if (formOpen) { const f = form(p); f.id = 'coach-pathform'; parts.push(f); }
      }
      parts.push(el('p', 'coach-note', T.path_note));
      body.replaceChildren(...parts);
      showClear();
      showToday();
    };
    showPath();
  }

  // the hard steps and the repeated mistakes: shown only when there is something, and only what the student did or chose; the feedback is the page's own
  const taskOf = (id) => index.tasks.find((x) => x.id === id);
  const stepBox = document.getElementById('coach-steps');
  if (stepBox) {
    const hs = hardSteps(d, index);
    if (hs.length) {
      const ul = el('ul', 'coach-steplist');
      for (const [id, ids] of hs) {
        const li = el('li'), names = el('span', 'coach-step', (T.steps || {})[id] || id);
        li.append(names, document.createTextNode(': '));
        ids.forEach((tid, i) => { const t = taskOf(tid), a = el('a', '', t.title); a.href = t.href; if (i) li.append(document.createTextNode(', ')); li.append(a); });
        ul.append(li);
      }
      stepBox.querySelector('.coach-steps-body').replaceChildren(ul);
      stepBox.hidden = false;
    }
  }
  const missBox = document.getElementById('coach-mistakes');
  if (missBox) {
    const feedback = json('fy9-mistakes') || {}, plain = (x) => String(x).replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/\*/g, '');
    const list = repeated(d.log, index).filter((h) => feedback[h.task] && feedback[h.task][h.mistake]);
    if (list.length) {
      const ul = el('ul', 'coach-misslist');
      for (const h of list) {
        const t = taskOf(h.task), li = el('li'), a = el('a', 'coach-task', t.title); a.href = t.href;
        li.append(a, el('span', 'coach-where', where(t)), el('span', 'coach-min', fmt(T.mistakes_n, { n: h.n })), el('p', 'coach-feedback', plain(feedback[h.task][h.mistake])));
        ul.append(li);
      }
      missBox.querySelector('.coach-mistakes-body').replaceChildren(ul);
      missBox.hidden = false;
    }
  }

  const keep = document.getElementById('coach-data');
  if (keep) {
    let store = true;
    try { localStorage.getItem(V.KEY); } catch (e) { store = false; }   // anything under our keys, a damaged log too, can be cleared; no storage at all is said
    if (!store) keep.append(el('p', 'notice', T.nostore));
    const has = () => { try { return localStorage.getItem(V.KEY) !== null || localStorage.getItem(SET_KEY) !== null || localStorage.getItem(EXAM_KEY) !== null || localStorage.getItem(PATH_KEY) !== null; } catch (e) { return false; } };
    let b = null;
    showClear = () => {
      if (!b && has()) {
        b = el('button', 'coach-clear', T.clear); b.type = 'button';
        b.addEventListener('click', () => {
          if (!window.confirm(T.clear_confirm)) return;
          try { localStorage.removeItem(V.KEY); localStorage.removeItem(SET_KEY); localStorage.removeItem(EXAM_KEY); localStorage.removeItem(PATH_KEY); } catch (e) { /* no storage */ }
          location.reload();
        });
        keep.append(b);
      }
    };
    showClear();
  }
  // 78.2: three views in tabs, one panel shows at a time (all were filled above, so a change of tab resets nothing), and the settings as a view of their own.
  // The address says where we are: #harjoittele, #osaaminen, #lukusuunnitelma, #asetukset; the former anchors still lead to their view (#coach-path, #coach-mini and the boxes of Osaaminen)
  const main = document.getElementById('coach-main'), setBox = document.getElementById('coach-settings');
  if (main) {
    const TAB = ['train', 'know', 'plan'], NAME = { train: 'harjoittele', know: 'osaaminen', plan: 'lukusuunnitelma' };
    const tabs = TAB.map((k) => document.getElementById('coach-tab-' + k)), panels = TAB.map((k) => document.getElementById(k === 'plan' ? 'coach-path' : 'coach-p-' + k));
    const ANCHOR = { harjoittele: 'train', osaaminen: 'know', lukusuunnitelma: 'plan', 'coach-path': 'plan', 'coach-mini': 'train', 'coach-heat': 'know', 'coach-ladder': 'know', 'coach-areas': 'know', 'coach-steps': 'know', 'coach-mistakes': 'know' };
    let cur = 'train';
    const show = (k) => {
      cur = k; main.hidden = false; if (setBox) setBox.hidden = true;
      TAB.forEach((x, i) => { const on = x === k; tabs[i].setAttribute('aria-selected', String(on)); tabs[i].tabIndex = on ? 0 : -1; panels[i].hidden = !on; });
      const back = document.getElementById('coach-setback'); if (back) back.href = '#' + NAME[k];
    };
    const route = (fromUser) => {
      const h = decodeURIComponent(location.hash.slice(1));
      if (h === 'asetukset' && setBox) { main.hidden = true; setBox.hidden = false; const hh = setBox.querySelector('h2'); if (fromUser && hh) { hh.tabIndex = -1; hh.focus(); } return; }
      const to = ANCHOR[h];
      show(to || cur);
      if (to && /^coach-(mini|heat|ladder|areas|steps|mistakes)$/.test(h)) { const e = document.getElementById(h); if (e && e.tagName === 'DETAILS' && !e.hidden) { e.open = true; if (fromUser) e.scrollIntoView(); } }
      else if (fromUser && to) tabs[TAB.indexOf(to)].focus();
    };
    tabs.forEach((b, i) => b.addEventListener('click', () => { show(TAB[i]); try { history.replaceState(null, '', '#' + NAME[TAB[i]]); } catch (e) { /* none */ } }));
    document.querySelector('.coach-tabs').addEventListener('keydown', (e) => {
      const i = TAB.indexOf(cur), go = e.key === 'ArrowRight' ? i + 1 : e.key === 'ArrowLeft' ? i - 1 : e.key === 'Home' ? 0 : e.key === 'End' ? TAB.length - 1 : null;
      if (go === null) return;
      e.preventDefault(); const n = (go + TAB.length) % TAB.length; show(TAB[n]); tabs[n].focus();
      try { history.replaceState(null, '', '#' + NAME[TAB[n]]); } catch (x) { /* none */ }
    });
    window.addEventListener('hashchange', () => route(true));
    route(false);
  }
})();

/* (g) the Lähtötasotesti on fy9-koe.html (work queue 33.2): the 24 diagnostic tasks as one test, a closed box per module. Behaviour only; the markup and its
   texts come from scripts/lahtotaso.py, the answers stay where they were (the page's own keys, the coach's log). What a task is answered with is read from the
   coach's log (the first attempt, ruukkilabra:fy9-valmentaja) and from fl:attempt in this visit: no new key.
   On arrival the first module that is not finished is open with its first unanswered task; a task answered gets "Seuraava tehtävä" (and, answered wrong,
   "Kertaa tämä asia" with the page of the feedback's own link); a module with its three tasks answered shows what to revise and where to go on. */
(() => {
  const sec = document.getElementById('lahtotasotesti');
  if (!sec) return;
  const SEL = '.activity[id^="testi-"]:not(#testi-ohje)';   // the 24 tasks, not the instruction above them
  const mods = [...sec.querySelectorAll('details.lt-mod')];
  const cards = [...sec.querySelectorAll(SEL)];
  const box = (card) => card.closest('details.opt');
  const mod = (card) => card.closest('details.lt-mod');
  const result = new Map();   // card id -> 'ok' | 'close' | 'no' (the first attempt)
  const V = window.flValmentaja;
  const d = V && V.read ? V.read() : null;
  if (d && Array.isArray(d.log)) for (const r of d.log) if (r[2] === 'a' && r[4] === 1 && typeof r[1] === 'string' && r[1].startsWith('fy9-koe#testi-')) result.set(r[1].slice(8), r[3]);
  const link = (card) => { const b = box(card); if (b && b.dataset.review) return { href: b.dataset.review, text: b.dataset.reviewT || b.dataset.review }; return find(card); };
  const find = (card) => { const a = [...card.querySelectorAll('a[href]')].find((x) => /^[\w-]+(?:\.html)?(#.*)?$/.test(x.getAttribute('href'))); return a ? { href: a.getAttribute('href'), text: a.textContent.trim() } : null; };
  const state = (card) => result.get(card.id) || null;
  const mk = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const unanswered = (m) => [...m.querySelectorAll(SEL)].find((c) => !state(c));
  const go = (card) => {   // open the module and the task, close the one before it, bring the task into view
    const m = mod(card), b = box(card);
    mods.forEach((x) => { if (x !== m) x.open = false; });
    m.open = true;
    cards.forEach((c) => { if (c !== card && box(c)) box(c).open = false; });
    if (b) b.open = true;
    (b ? b.querySelector('summary') : card).scrollIntoView({ block: 'start' });
    if (b) b.querySelector('summary').focus({ preventScroll: true });
  };
  const refresh = () => {
    for (const m of mods) {
      const mine = [...m.querySelectorAll(SEL)], done = mine.filter(state);
      m.querySelector('.lt-count').textContent = (sec.dataset.right || '{n}/{m}').replace('{n}', mine.filter((c) => state(c) === 'ok').length).replace('{m}', mine.length);   // how many were right (the existing text n/m oikein), not how many were answered (76.5-B)
      const sum = m.querySelector('.lt-sum'), last = mine[mine.length - 1];
      for (const c of mine) {
        const st = state(c); let act = c.querySelector(':scope > .lt-actions');
        if (!st) { if (act) act.remove(); continue; }
        if (!act) { act = mk('p', 'lt-actions'); c.append(act); }
        const nextCard = cards[cards.indexOf(c) + 1];
        const wantNext = c !== last && nextCard;
        const l = st === 'no' ? link(c) : null;
        act.replaceChildren();
        if (l) { const a = mk('a', 'lt-revise', sec.dataset.revise); a.href = l.href; act.append(a); }
        if (wantNext) { const b = mk('button', 'lt-next', sec.dataset.next); b.type = 'button'; b.addEventListener('click', () => go(nextCard)); act.append(b); }
        if (!act.childNodes.length) act.remove();
      }
      sum.replaceChildren(); sum.hidden = done.length < mine.length;
      if (done.length < mine.length) continue;
      const seen = new Set(), wrong = mine.filter((c) => state(c) === 'no').map((c) => link(c)).filter((x) => x && !seen.has(x.href) && seen.add(x.href));
      if (wrong.length) {
        sum.append(mk('p', 'lt-sum-h', sec.dataset.review));
        const ul = mk('ul', 'lt-sum-list');
        for (const w of wrong) { const li = mk('li'), a = mk('a', '', w.text); a.href = w.href; li.append(a); ul.append(li); }
        sum.append(ul);
      }
      const nextMod = mods[mods.indexOf(m) + 1], tgt = nextMod && unanswered(nextMod);
      const row = mk('p', 'lt-actions');
      if (tgt) { const b = mk('button', 'lt-next', sec.dataset.next); b.type = 'button'; b.addEventListener('click', () => go(tgt)); row.append(b); }
      else if (cards.every(state)) { const a = mk('a', 'lt-revise', sec.dataset.coachT); a.href = sec.dataset.coach; row.append(a); }   // the whole test answered: on to the coach
      else { const left = cards.find((c) => !state(c)), b = mk('button', 'lt-next', sec.dataset.next); b.type = 'button'; b.addEventListener('click', () => go(left)); row.append(b); }
      sum.append(row);
    }
  };
  document.addEventListener('fl:attempt', (e) => {
    const det = e.detail || {};
    if (!/^testi-\d+$/.test(det.id || '') || !(det.state === 'ok' || det.state === 'close' || det.state === 'no')) return;
    if (!result.has(det.id)) result.set(det.id, det.state);
    setTimeout(refresh, 20);   // after the page has written its feedback (the link is read from it)
  });
  refresh();
  // arriving (a link or a change of the address): the first module not finished, with its first task open (a link to one task, #testi-N, opens that one)
  const arrive = (target) => {
    if (!target) return;
    const card = target.closest && target.closest(SEL);
    if (card) { mod(card).open = true; if (box(card)) box(card).open = true; return; }
    if (target !== sec && !sec.contains(target)) return;
    const m = mods.find((x) => unanswered(x)) || mods[0], c = m && (unanswered(m) || m.querySelector(SEL));
    if (m && c) { m.open = true; if (box(c)) box(c).open = true; }
  };
  const hashTarget = () => (location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null);
  arrive(hashTarget());
  window.addEventListener('hashchange', () => arrive(hashTarget()));
})();

/* (h) the day's practice on a unit or task bank page (work queue 78.2): "Aloita päivän harjoittelu" on the coach page opens the first task of the day with the rest of the day in the
   address (?pv= the tasks still to do, ?pk= the place, ?pm= the count). Nothing is stored and nothing is sent; this page only shows one "Seuraava tehtävä" link, and at the end of the
   day one link back to the coach. Without those parameters nothing happens. */
(() => {
  const q = new URLSearchParams(location.search);
  if (!q.has('pv') && !q.has('pk')) return;
  const sc = document.currentScript;
  let T = {}; try { T = JSON.parse((sc && sc.dataset.t) || '{}'); } catch (e) { return; }
  if (!T.day_h) return;
  const rest = (q.get('pv') || '').split(',').filter((x) => x && /^[A-Za-z0-9_.\-]+(#[A-Za-z0-9_\-]+)?$/.test(x));   // only the names of this site's pages
  const k = Math.max(1, Number(q.get('pk')) || 1), m = Math.max(k, Number(q.get('pm')) || k);
  const mount = () => {
    const nav = document.createElement('nav'), label = document.createElement('span'), a = document.createElement('a');
    nav.className = 'coach-daybar'; nav.setAttribute('aria-label', T.day_h);
    if (rest.length) {
      const [first, ...more] = rest, [u, h] = first.split('#');
      a.href = u + '?pv=' + more.map(encodeURIComponent).join(',') + '&pk=' + (k + 1) + '&pm=' + m + (h ? '#' + h : '');
      a.textContent = T.day_next; label.textContent = T.day_h + ' ' + k + '/' + m;
    } else { a.href = 'FY9-valmentaja.html#lukusuunnitelma'; a.textContent = T.day_back; label.textContent = T.day_end; }
    nav.append(label, a); document.body.append(nav); document.body.classList.add('has-daybar');
  };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
