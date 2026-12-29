/* Learning guidance, step 2 (work queue 115, B 1152): what happened at each chapter exercise, and a mark that says it:
   solved alone, solved with a hint, the solution looked at, to practise, own solution saved. A pilot: build.py adds this
   file to the chapters of the goal map (tavoitteet/<course>.json) only, and it does nothing until the trial is switched
   on in this browser (?ohjaus=1; ?ohjaus=0 switches it off). Under a chapter-end goal rated c or d: a link to a task of it.
   "Done" (lesson.js, tehty.js) is not read or changed, and
   nothing is concluded from work done before the trial.
   Kept on this device only, nothing sent: ruukkilabra:harjoittelu
     { v: 1, tasks: { <task id>: { c: own|hint|sol|todo|saved, w: wrong answers, last: day,
         d: [[day, c], ...] (the last 8 days), day: { d, h: highest hint, s: answer or solution seen,
         a: answered, r: [right parts], done: all right, x: [choices missed], t: written } } } }
   A day is the student's own calendar day: hints and solutions seen are remembered for it, so a reload changes nothing. */
(() => {
  const SWITCH = 'ruukkilabra:ohjaus-kokeilu', KEY = 'ruukkilabra:harjoittelu';
  const script = document.currentScript;
  try {
    const q = new URLSearchParams(location.search).get('ohjaus');
    if (q === '1') localStorage.setItem(SWITCH, '1');
    if (q === '0') localStorage.removeItem(SWITCH);
    if (localStorage.getItem(SWITCH) !== '1') return;
  } catch (e) { return; }
  const T = (() => { try { return JSON.parse(script.dataset.t); } catch (e) { return {}; } })();
  const LABEL = { own: 'pr_own', hint: 'pr_hint', sol: 'pr_solution', todo: 'pr_practise', saved: 'pr_saved' };
  const PARTS = 'form.check, fieldset.choice, fieldset.tf, fieldset.order';
  const pad = (n) => String(n).padStart(2, '0');
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); };
  const obj = (v) => !!v && typeof v === 'object' && !Array.isArray(v);
  // a damaged store or one of a newer version is left as it is: this page then records and marks nothing
  const read = () => {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw === null) return { v: 1, tasks: {} };
      const v = JSON.parse(raw);
      return obj(v) && v.v === 1 && obj(v.tasks) ? v : null;
    } catch (e) { return null; }
  };
  const saved = (id) => { try { return typeof (JSON.parse(localStorage.getItem('ruukkilabra:ratkaistu')) || {})[id] === 'string'; } catch (e) { return false; } };
  const tasks = [...document.querySelectorAll('#exercises li[id]')].filter((li) => li.querySelector(':scope > .task'));

  const draw = () => {
    const store = read();
    tasks.forEach((li) => {
      const r = store && obj(store.tasks[li.id]) ? store.tasks[li.id] : null;
      const c = r && LABEL[r.c] && (r.c !== 'saved' || saved(li.id)) ? r.c : '';
      let mark = li.querySelector('.pr-chip');
      if (!c) { if (mark) mark.remove(); return; }
      if (!mark) {
        mark = document.createElement('span');
        const head = li.querySelector(':scope > .ex-head');
        if (head) head.append(mark); else li.querySelector(':scope > .task').before(mark);
      }
      mark.className = 'pr-chip pr-' + c;
      mark.textContent = T[LABEL[c]] || '';
    });
  };

  // one change to a task's record: today's part is started afresh on a new day; the day's outcome goes into the history
  const record = (id, change) => {
    const store = read(); if (!store) return;
    const now = today(), r = obj(store.tasks[id]) ? store.tasks[id] : {};
    if (!obj(r.day) || r.day.d !== now) r.day = { d: now };
    const earned = change(r, r.day);                  // false: nothing to keep; true: an outcome was earned today
    if (earned === false) return;
    // only work done moves the day last practised and the history: looking, or opening a saved solution again, does not
    if (earned && r.c) { r.last = now; r.d = (Array.isArray(r.d) ? r.d : []).filter((e) => Array.isArray(e) && e[0] !== now).concat([[now, r.c]]).slice(-8); }
    store.tasks[id] = r;
    try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { /* full or blocked storage: the page works without the mark */ }
    draw();
  };

  const solved = (day) => !!day.done;
  // printing opens every box (lesson.js): that is not looking at a hint or a solution
  let printing = false;
  window.addEventListener('beforeprint', () => { printing = true; });
  window.addEventListener('afterprint', () => setTimeout(() => { printing = false; }, 500));
  tasks.forEach((li) => {
    [...li.querySelectorAll('details.hint')].forEach((h, i) => h.addEventListener('toggle', () => {
      if (h.open && !printing) record(li.id, (r, day) => { day.h = Math.max(day.h || 0, i + 1); });
    }));
    li.querySelectorAll('details.answer, details.solution').forEach((box) => box.addEventListener('toggle', () => {
      if (!box.open || printing) return;
      record(li.id, (r, day) => {
        if (solved(day)) return false;            // looking after a right answer takes nothing away
        day.s = 1;                                // a later right answer today is "with the solution"
        if (day.t || (r.c && !day.a)) return;     // an own solution keeps its mark; a look alone does not undo an earlier success
        r.c = 'sol';
        return true;
      });
    }));
    li.addEventListener('fl:written', () => record(li.id, (r, day) => {
      day.t = 1;
      if (r.c) return;
      r.c = 'saved';
      return true;
    }));
  });

  document.addEventListener('fl:attempt', (e) => {
    const d = e.detail || {}, part = e.target && e.target.closest && e.target.closest(PARTS);
    const li = tasks.find((x) => x.id === d.id);
    if (!li || !part || part.classList.contains('long-check') || (d.kind !== 'check' && d.kind !== 'choice')) return;
    const all = [...li.querySelectorAll(PARTS)].filter((p) => !p.classList.contains('long-check')), k = all.indexOf(part);
    if (k < 0) return;
    record(li.id, (r, day) => {
      if (solved(day)) return false;              // the same day's repeat of a solved task is no new evidence
      const guessed = d.kind === 'choice' && Array.isArray(day.x) && day.x.includes(k);   // a choice already missed today: the next pick is no evidence
      day.a = 1;
      day.r = (Array.isArray(day.r) ? day.r : []).filter((n) => n !== k);
      if (d.state === 'ok' && !guessed) {
        day.r.push(k);
        if (day.r.length >= all.length) { day.done = 1; r.c = day.s ? 'sol' : day.h ? 'hint' : 'own'; return true; }
        return;
      }
      if (d.state === 'no') {
        r.w = (r.w || 0) + 1;
        if (d.kind === 'choice') day.x = (Array.isArray(day.x) ? day.x : []).concat([k]);
      }
      r.c = day.s ? 'sol' : 'todo';
      return true;
    });
  });

  // under a chapter-end statement rated "osaan osittain" or "harjoittelen vielä": one link to a task of that goal
  const G = (() => { try { return JSON.parse(script.dataset.g); } catch (e) { return {}; } })();
  const offer = (fs) => {
    const ids = (G[String(fs.dataset.sa).replace('tavoite-', '')] || []).filter((id) => tasks.some((li) => li.id === id));
    const on = fs.querySelector('input:checked'), old = fs.querySelector('.pr-go');
    if (old) old.remove();
    if (!on || !/^[cd]$/.test(on.value) || !ids.length) return;
    const all = (read() || { tasks: {} }).tasks, is = (c) => ids.find((id) => obj(all[id]) && all[id].c === c);
    const li = document.getElementById(is('todo') || is('sol') || ids.find((id) => !(obj(all[id]) && all[id].c)) || ids[0]);
    if (!li.dataset.num) return;
    const a = document.createElement('a');
    a.className = 'pr-go'; a.href = '#' + li.id; a.textContent = String(T.mx_practise || '').replace('{{num}}', li.dataset.num);
    fs.append(a);
  };
  const rated = [...document.querySelectorAll('#itsearvio-tavoitteet fieldset.sa-rate')];
  rated.forEach((fs) => fs.addEventListener('change', () => offer(fs)));
  window.addEventListener('load', () => rated.forEach(offer));   // after inquiry.js has put back the chosen levels

  window.addEventListener('storage', (e) => { if (!e.key || e.key === KEY) draw(); });
  document.addEventListener('fl:pad-change', () => setTimeout(draw, 0));
  draw();
})();
