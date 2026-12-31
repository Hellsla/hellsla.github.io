/* Siirrä edistyminen (work queue 80.1, teacher 2026-12-12, B 374): Lataa varmuuskopio and Tuo varmuuskopio for the student's
   own progress, on the module page (Näytä edistyminen, scope: this module or all) and on Tietosuoja (all). No login, no
   server: a JSON file made and opened in this browser (siirto.js is the core). It is not the work file: it holds no text the
   student wrote and no picture, only which things are done and the self-assessment levels.

   File (schema 1): { format: "ruukkilabra-edistyminen", schema: 1, created: ISO, scope: "all" | ["FY3", ...], sha256, data: {
     stages:   { fi|en|fi-easy: { <chapter id>: { done: [stage ids], of: n } } }           ruukkilabra:[<lang>/]<chapter>  (lesson.js)
     tasks:    { tasks: { <task id>: { t: ISO, how: "checked"|"saved"|"imported" } },       ruukkilabra:tarkistettu, :ratkaistu, :tuotu
                 ticks: { done: { <task id>: ISO }, log: [[task id, ISO, 1|0]] } }          ruukkilabra:tehty (tehty.js)
     self:     { <chapter id>: { "tavoite-n": { level: a-d|x, history: [[level, ISO]] } } } ruukkilabra:itsearvio:<chapter> (inquiry.js)
     cards:    { <card id>: { tila, osasinPutki, muokattu, porras?, era? } }                ruukkilabra:kortit (kortit.js; scope all only)
     routines: { <course>: { <template>: { n, ok, viimeiset } } }                           ruukkilabra:<course>-rutiinit (rutiini.js)
     coach:    { log, steps, exams, goal, courses, path }                                   ruukkilabra:fy9-* (valmentaja.js; FY9)
   } }
   Not in it: the saved solutions and answers, per-field inputs, the chapter opened last, settings, the teacher's tools,
   the exam in progress. ruukkilabra:tuotu = { v: 1, done: { <task id>: ISO } }: tasks done on another device and brought
   here; tehty.js and lesson.js count them done although the solution is not in this browser.
   Merging never undoes anything: a done stage or task stays done, the later of two different self-assessments wins unless the
   student picks the other in the preview, and a restore point is kept (Peruuta viimeisin tuonti). Replace is a separate,
   confirmed choice and changes only the progress marks of the file's modules, never a saved solution. */
(() => {
  const X = window.flTransfer;
  if (!X) return;
  const { is, get, set, drop, keys, courseOf, inScope } = X;
  const LEVEL = /^[a-dx]$/, GOAL = /^tavoite-\d{1,2}$/, LANGS = ['fi', 'en', 'fi-easy'], MAX_LOG = 3000, MAX_HIST = 50;
  const STEPS = ['tulkinta', 'annettu', 'periaate', 'kaava', 'muunnokset', 'sijoitus', 'vastaus', 'jarkevyys', 'kuvaaja'];
  const K = { checked: 'ruukkilabra:tarkistettu', saved: 'ruukkilabra:ratkaistu', done: 'ruukkilabra:tehty', imported: 'ruukkilabra:tuotu', cards: 'ruukkilabra:kortit', coach: 'ruukkilabra:fy9-valmentaja', goal: 'ruukkilabra:fy9-tavoite', path: 'ruukkilabra:fy9-polku' };
  const bad = () => { throw new Error('check'); };
  const need = (ok) => { if (!ok) bad(); };
  const obj = (x, max) => { need(is.obj(x) && Object.keys(x).length <= max); return x; };
  const map = (k) => { const v = get(k); return is.obj(v) ? v : {}; };
  const earlier = (a, b) => (!a ? b : !b ? a : a < b ? a : b);
  const idOk = (x) => { need(is.id(x)); return x; };
  const tidOk = (x) => { need(is.tid(x)); return x; };   // a task id is the <li id> of the page: lower and upper case (fy3-4-L1-01)

  // ---- stages: the done stages of a chapter page, per language ----
  const STAGE_KEY = /^ruukkilabra:((?:en|fi-easy)\/)?((?:fy|ke)\d+-[a-z0-9-]+)$/;
  const stageKeys = (scope) => keys().map((k) => { const m = STAGE_KEY.exec(k); if (!m) return null; const v = get(k);
    return v && Array.isArray(v.done) && inScope(scope, m[2]) ? { k, lang: m[1] ? m[1].slice(0, -1) : 'fi', ch: m[2], v } : null; }).filter(Boolean);
  const stageKey = (lang, ch) => 'ruukkilabra:' + (lang === 'fi' ? '' : lang + '/') + ch;
  X.register({
    name: 'stages',
    collect: (scope) => { const out = {}; stageKeys(scope).forEach(({ lang, ch, v }) => { const done = v.done.filter((s) => typeof s === 'string' && /^[a-z0-9-]{1,40}$/.test(s)).slice(0, 30);
      if (done.length) { (out[lang] = out[lang] || {})[ch] = { done, of: is.int(v.of, 0, 30) ? v.of : 0 }; } }); return out; },
    check: (p) => { obj(p, 3); const out = {};
      Object.keys(p).forEach((lang) => { need(LANGS.includes(lang)); out[lang] = {}; const chs = obj(p[lang], 500);
        Object.keys(chs).forEach((ch) => { idOk(ch); need(courseOf(ch)); const c = chs[ch]; need(is.obj(c) && Array.isArray(c.done) && c.done.length <= 30 && c.done.every((s) => typeof s === 'string' && /^[a-z0-9-]{1,40}$/.test(s)) && is.int(c.of, 0, 30));
          out[lang][ch] = { done: [...new Set(c.done)], of: c.of }; }); });
      return out; },
    plan: (p, scope) => { let n = 0; const ks = new Set(); const items = [];
      Object.keys(p).forEach((lang) => Object.keys(p[lang]).forEach((ch) => { if (!inScope(scope, ch)) return; const k = stageKey(lang, ch), have = get(k), had = new Set(have && Array.isArray(have.done) ? have.done : []);
        const add = p[lang][ch].done.filter((s) => !had.has(s)); n += add.length; ks.add(k); items.push({ k, add, of: p[lang][ch].of }); }));
      stageKeys(scope).forEach((s) => ks.add(s.k));
      return { items, keys: [...ks], counts: { stagesNew: n } }; },
    apply: (pl) => pl.items.forEach(({ k, add, of }) => { const have = get(k), cur = is.obj(have) ? have : {}; if (!add.length && Array.isArray(cur.done)) return;
      set(k, Object.assign({}, cur, { done: (Array.isArray(cur.done) ? cur.done : []).concat(add), of: Math.max(is.int(cur.of, 0, 30) ? cur.of : 0, of), answered: Array.isArray(cur.answered) ? cur.answered : [] })); }),
    purge: (scope) => stageKeys(scope).forEach((s) => drop(s.k)),
  });

  // ---- tasks: done tasks (checked, solution saved, or brought here) and the Tehty ticks ----
  const doneTimes = () => { const out = {};
    const put = (id, t, how) => { if (is.tid(id) && is.iso(t) && (!out[id] || t < out[id].t)) out[id] = { t, how: out[id] && out[id].how !== 'imported' ? out[id].how : how }; };
    const ch = map(K.checked); Object.keys(ch).forEach((id) => { if (is.obj(ch[id]) && ch[id].done) put(id, ch[id].done, 'checked'); });
    const sv = map(K.saved); Object.keys(sv).forEach((id) => put(id, sv[id], 'saved'));
    const im = get(K.imported); if (is.obj(im) && is.obj(im.done)) Object.keys(im.done).forEach((id) => put(id, im.done[id], 'imported'));
    return out; };
  const tickState = () => { const v = get(K.done); return is.obj(v) && is.obj(v.done) && Array.isArray(v.log) ? v : { v: 1, done: {}, log: [] }; };
  X.register({
    name: 'tasks',
    collect: (scope) => { const t = {}, d = doneTimes(); Object.keys(d).forEach((id) => { if (inScope(scope, id)) t[id] = d[id]; });
      const st = tickState(), done = {}; Object.keys(st.done).forEach((id) => { if (is.tid(id) && is.iso(st.done[id]) && inScope(scope, id)) done[id] = st.done[id]; });
      const log = st.log.filter((r) => Array.isArray(r) && r.length === 3 && is.tid(r[0]) && is.iso(r[1]) && (r[2] === 0 || r[2] === 1) && inScope(scope, r[0])).slice(-MAX_LOG);
      const out = {}; if (Object.keys(t).length) out.tasks = t; if (Object.keys(done).length || log.length) out.ticks = { done, log }; return out; },
    check: (p) => { obj(p, 2); const out = { tasks: {}, ticks: { done: {}, log: [] } };
      if (p.tasks !== undefined) { const t = obj(p.tasks, 20000); Object.keys(t).forEach((id) => { tidOk(id); need(courseOf(id) && is.obj(t[id]) && is.iso(t[id].t) && ['checked', 'saved', 'imported'].includes(t[id].how)); out.tasks[id] = { t: t[id].t, how: t[id].how }; }); }
      if (p.ticks !== undefined) { need(is.obj(p.ticks)); const d = obj(p.ticks.done || {}, 20000); Object.keys(d).forEach((id) => { tidOk(id); need(courseOf(id) && is.iso(d[id])); out.ticks.done[id] = d[id]; });
        const log = p.ticks.log || []; need(Array.isArray(log) && log.length <= MAX_LOG && log.every((r) => Array.isArray(r) && r.length === 3 && is.tid(r[0]) && courseOf(r[0]) && is.iso(r[1]) && (r[2] === 0 || r[2] === 1))); out.ticks.log = log.map((r) => [r[0], r[1], r[2]]); }
      return out; },
    plan: (p, scope) => { const have = doneTimes(), tick = tickState(), imp = {}; let nw = 0, same = 0;
      const ids = new Set([...Object.keys(p.tasks), ...Object.keys(p.ticks.done)].filter((id) => inScope(scope, id)));
      ids.forEach((id) => { if (have[id] || tick.done[id]) same++; else nw++; if (!have[id]) imp[id] = earlier(p.tasks[id] && p.tasks[id].t, p.ticks.done[id]); });
      return { imp, ticks: p.ticks, scope, keys: [K.checked, K.imported, K.done], counts: { tasksNew: nw, tasksSame: same } }; },
    apply: (pl) => {
      const im = get(K.imported), cur = is.obj(im) && is.obj(im.done) ? im.done : {};
      Object.keys(pl.imp).forEach((id) => { cur[id] = earlier(cur[id], pl.imp[id]); }); if (Object.keys(cur).length) set(K.imported, { v: 1, done: cur });
      const st = tickState(), seen = new Set(st.log.map((r) => r.join('|')));
      Object.keys(pl.ticks.done).forEach((id) => { if (inScope(pl.scope, id)) st.done[id] = earlier(st.done[id], pl.ticks.done[id]); });
      pl.ticks.log.forEach((r) => { if (inScope(pl.scope, r[0]) && !seen.has(r.join('|'))) { seen.add(r.join('|')); st.log.push(r); } });
      st.log.sort((a, b) => (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0)); st.log = st.log.slice(-MAX_LOG);
      if (Object.keys(st.done).length || st.log.length) set(K.done, { v: 1, done: st.done, log: st.log }); },
    purge: (scope) => { const ch = map(K.checked); Object.keys(ch).forEach((id) => { if (inScope(scope, id)) delete ch[id]; }); if (Object.keys(ch).length) set(K.checked, ch); else drop(K.checked);
      const im = get(K.imported), d = is.obj(im) && is.obj(im.done) ? im.done : {}; Object.keys(d).forEach((id) => { if (inScope(scope, id)) delete d[id]; }); if (Object.keys(d).length) set(K.imported, { v: 1, done: d }); else drop(K.imported);
      const st = tickState(); Object.keys(st.done).forEach((id) => { if (inScope(scope, id)) delete st.done[id]; }); st.log = st.log.filter((r) => !inScope(scope, r[0])); if (Object.keys(st.done).length || st.log.length) set(K.done, st); else drop(K.done); },
  });

  // ---- learning guidance trial (work queue 115): the practice records of harjoittelu.js, only where the trial is on ----
  // A backup carries each task's outcome, days and history; a QR packet (compact) only the outcome and the day last practised.
  // Today's notes of hints and solutions seen (day) stay on the device they were made on.
  const PK = 'ruukkilabra:harjoittelu', OUTCOME = /^(own|hint|sol|todo|saved)$/, DAY = /^\d{4}-\d\d-\d\d$/;
  const trial = () => { try { return localStorage.getItem('ruukkilabra:ohjaus-kokeilu') === '1'; } catch (e) { return false; } };
  document.querySelectorAll('.ohjaus-vain').forEach((n) => { n.hidden = !trial(); });   // the privacy page's sentences about it
  // null where the trial is off, or where the store is damaged or newer: then nothing is read, written or removed
  const practice = () => { if (!trial()) return null; try { const raw = localStorage.getItem(PK); if (raw === null) return { v: 1, tasks: {} };
    const v = JSON.parse(raw); return is.obj(v) && v.v === 1 && is.obj(v.tasks) ? v : null; } catch (e) { return null; } };
  const rec = (r) => { if (!is.obj(r) || !OUTCOME.test(r.c) || !DAY.test(r.last)) return null; const o = { c: r.c, last: r.last };
    if (is.int(r.w, 1, 1e6)) o.w = r.w;
    const d = (Array.isArray(r.d) ? r.d : []).filter((e) => Array.isArray(e) && e.length === 2 && DAY.test(e[0]) && OUTCOME.test(e[1])).slice(-8);
    if (d.length) o.d = d.map((e) => [e[0], e[1]]); return o; };
  X.register({
    name: 'practice',
    collect: (scope, compact) => { const s = practice(), out = {}; if (!s) return out;
      Object.keys(s.tasks).forEach((id) => { const r = rec(s.tasks[id]); if (r && is.tid(id) && inScope(scope, id)) out[id] = compact ? { c: r.c, last: r.last } : r; });
      return Object.keys(out).length ? { tasks: out } : {}; },
    check: (p) => { obj(p, 1); const t = obj(p.tasks, 20000), tasks = {};
      Object.keys(t).forEach((id) => { tidOk(id); const r = rec(t[id]); need(courseOf(id) && r); tasks[id] = r; }); return { tasks }; },
    plan: (p, scope) => { const s = practice(), items = []; if (!s) return { items, keys: [], counts: {} };
      Object.keys(p.tasks).forEach((id) => { if (!inScope(scope, id)) return; const f = p.tasks[id], l = rec(s.tasks[id]);
        if (!l || f.last > l.last) items.push({ id, f }); });
      return { items, keys: [PK], counts: { practiceNew: items.length } }; },
    apply: (pl) => { const s = practice(); if (!s || !pl.items.length) return;
      pl.items.forEach(({ id, f }) => { const have = is.obj(s.tasks[id]) ? s.tasks[id] : {}, l = rec(have), days = new Map((l && l.d) || []);
        (f.d || [[f.last, f.c]]).forEach(([d, c]) => days.set(d, c));
        const d = [...days].sort((a, b) => (a[0] < b[0] ? -1 : 1)).slice(-8), w = Math.max((l && l.w) || 0, f.w || 0);
        s.tasks[id] = Object.assign({}, have, { c: f.c, last: f.last }, w ? { w } : {}, d.length ? { d } : {}); });
      set(PK, s); },
    purge: (scope) => { const s = practice(); if (!s) return; Object.keys(s.tasks).forEach((id) => { if (inScope(scope, id)) delete s.tasks[id]; });
      if (Object.keys(s.tasks).length) set(PK, s); else drop(PK); },
  });

  // ---- self-assessment of the chapter goals ----
  const selfKeys = (scope) => keys().filter((k) => /^ruukkilabra:itsearvio:(?:fy|ke)\d+-[a-z0-9-]+$/.test(k) && inScope(scope, k.slice(22)));
  const lastT = (it) => { const h = it && Array.isArray(it.history) ? it.history : []; const t = h.length ? h[h.length - 1][1] : ''; return is.iso(t) ? t : ''; };
  const hist = (it) => (it && Array.isArray(it.history) ? it.history.filter((r) => Array.isArray(r) && LEVEL.test(r[0]) && is.iso(r[1])) : []);
  X.register({
    name: 'self',
    collect: (scope) => { const out = {}; selfKeys(scope).forEach((k) => { const v = get(k), items = is.obj(v) && is.obj(v.items) ? v.items : {}, ch = k.slice(22), o = {};
      Object.keys(items).forEach((g) => { const it = items[g]; if (GOAL.test(g) && is.obj(it) && LEVEL.test(it.level)) o[g] = { level: it.level, history: hist(it).slice(-MAX_HIST) }; });
      if (Object.keys(o).length) out[ch] = o; }); return out; },
    check: (p) => { obj(p, 500); const out = {}; Object.keys(p).forEach((ch) => { idOk(ch); need(courseOf(ch)); const gs = obj(p[ch], 40); out[ch] = {};
      Object.keys(gs).forEach((g) => { const it = gs[g]; need(GOAL.test(g) && is.obj(it) && LEVEL.test(it.level) && Array.isArray(it.history) && it.history.length <= MAX_HIST && it.history.every((r) => Array.isArray(r) && r.length === 2 && LEVEL.test(r[0]) && is.iso(r[1])));
        out[ch][g] = { level: it.level, history: it.history.map((r) => [r[0], r[1]]) }; }); }); return out; },
    plan: (p, scope) => { let nw = 0; const conflicts = [], ks = new Set(selfKeys(scope)), items = [];
      Object.keys(p).forEach((ch) => { if (!inScope(scope, ch)) return; const k = 'ruukkilabra:itsearvio:' + ch; ks.add(k); const v = get(k), have = is.obj(v) && is.obj(v.items) ? v.items : {};
        Object.keys(p[ch]).forEach((g) => { const f = p[ch][g], l = have[g]; const ft = lastT(f);
          if (!is.obj(l) || !LEVEL.test(l.level)) { nw++; items.push({ ch, g, f, pick: 'file' }); return; }
          if (l.level === f.level) { items.push({ ch, g, f, pick: 'local' }); return; }
          const lt = lastT(l); conflicts.push({ id: ch + '/' + g, ch, g, local: { level: l.level, t: lt }, file: { level: f.level, t: ft }, pick: ft > lt ? 'file' : 'local' });
          items.push({ ch, g, f, pick: ft > lt ? 'file' : 'local', id: ch + '/' + g }); }); });
      return { items, keys: [...ks], conflicts, counts: { selfNew: nw, conflicts: conflicts.length } }; },
    apply: (pl, ctx) => { const byCh = {}; pl.items.forEach((x) => { (byCh[x.ch] = byCh[x.ch] || []).push(x); });
      Object.keys(byCh).forEach((ch) => { const k = 'ruukkilabra:itsearvio:' + ch, v = get(k), all = is.obj(v) && v.v === 1 && is.obj(v.items) ? v : { v: 1, items: {} };
        byCh[ch].forEach((x) => { const l = all.items[x.g], pick = x.id && ctx.choices[x.id] ? ctx.choices[x.id] : x.pick, base = is.obj(l) && LEVEL.test(l.level) ? l : null;
          const seen = new Set(), merged = [...hist(base), ...x.f.history].filter((r) => { const s = r.join('|'); if (seen.has(s)) return false; seen.add(s); return true; }).sort((a, b) => (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0)).slice(-MAX_HIST);
          all.items[x.g] = { level: !base || pick === 'file' ? x.f.level : base.level, history: merged }; });
        set(k, all); }); },
    purge: (scope) => selfKeys(scope).forEach((k) => drop(k)),
  });

  // ---- concept cards (all modules together, so only when the scope is all) ----
  const CARD = /^[A-Za-z0-9_.:-]{1,80}$/;
  const cardOk = (c) => is.obj(c) && ['osasin', 'kertaa'].includes(c.tila) && is.int(c.osasinPutki === undefined ? 0 : c.osasinPutki, 0, 99) && (c.muokattu === undefined || (Number.isFinite(c.muokattu) && c.muokattu >= 0 && c.muokattu < 4e12))
    && (c.porras === undefined || is.int(c.porras, 0, 2)) && (c.era === undefined || (Number.isFinite(c.era) && c.era >= 0 && c.era < 4e12));
  const pickCard = (c) => { const o = { tila: c.tila }; ['osasinPutki', 'muokattu', 'porras', 'era'].forEach((f) => { if (c[f] !== undefined) o[f] = c[f]; }); return o; };
  X.register({
    name: 'cards',
    collect: (scope) => { if (scope) return {}; const m = map(K.cards), out = {}; Object.keys(m).slice(0, 5000).forEach((id) => { if (CARD.test(id) && cardOk(m[id])) out[id] = pickCard(m[id]); }); return out; },
    check: (p) => { obj(p, 5000); const out = {}; Object.keys(p).forEach((id) => { need(CARD.test(id) && cardOk(p[id])); out[id] = pickCard(p[id]); }); return out; },
    plan: (p, scope) => { if (scope) return { items: [], keys: [], counts: {} }; const have = map(K.cards); let nw = 0; const items = [];
      Object.keys(p).forEach((id) => { if (!have[id]) { nw++; items.push(id); } else if ((p[id].muokattu || 0) > (have[id].muokattu || 0)) items.push(id); });
      return { p, items, keys: [K.cards], counts: { cardsNew: nw } }; },
    apply: (pl) => { if (!pl.items.length) return; const m = map(K.cards); pl.items.forEach((id) => { m[id] = pl.p[id]; }); set(K.cards, m); },
    purge: (scope) => { if (!scope) drop(K.cards); },
  });

  // ---- routine counters (rutiini.js): one key per module ----
  const routKey = (code) => 'ruukkilabra:' + code.toLowerCase() + '-rutiinit';
  const routOk = (e) => is.obj(e) && is.int(e.n, 0, 1e6) && is.int(e.ok, 0, 1e6) && Array.isArray(e.viimeiset) && e.viimeiset.length <= 20 && e.viimeiset.every((x) => x === 0 || x === 1);
  X.register({
    name: 'routines',
    collect: (scope) => { const out = {}; keys().forEach((k) => { const m = /^ruukkilabra:((?:fy|ke)\d+)-rutiinit$/.exec(k); if (!m || !inScope(scope, m[1] + '-')) return; const v = get(k);
      if (is.obj(v) && v.v === 1 && is.obj(v.t)) { const o = {}; Object.keys(v.t).forEach((t) => { if (is.id(t) && routOk(v.t[t])) o[t] = { n: v.t[t].n, ok: v.t[t].ok, viimeiset: v.t[t].viimeiset }; }); if (Object.keys(o).length) out[m[1]] = o; } }); return out; },
    check: (p) => { obj(p, 20); const out = {}; Object.keys(p).forEach((c) => { need(/^(?:fy|ke)\d{1,2}$/.test(c)); const ts = obj(p[c], 500); out[c] = {}; Object.keys(ts).forEach((t) => { idOk(t); need(routOk(ts[t])); out[c][t] = { n: ts[t].n, ok: ts[t].ok, viimeiset: ts[t].viimeiset }; }); }); return out; },
    plan: (p, scope) => { let nw = 0; const items = [], ks = keys().filter((k) => /^ruukkilabra:(?:fy|ke)\d+-rutiinit$/.test(k) && inScope(scope, k.slice(12))); Object.keys(p).forEach((c) => { if (!inScope(scope, c + '-')) return; if (!ks.includes(routKey(c))) ks.push(routKey(c)); const v = get(routKey(c)), have = is.obj(v) && is.obj(v.t) ? v.t : {};
      Object.keys(p[c]).forEach((t) => { if (!have[t]) { nw++; items.push({ c, t }); } else if (p[c][t].n > (have[t].n || 0)) items.push({ c, t }); }); });
      return { p, items, keys: ks, counts: { routinesNew: nw } }; },
    apply: (pl) => { const by = {}; pl.items.forEach(({ c, t }) => { (by[c] = by[c] || []).push(t); });
      Object.keys(by).forEach((c) => { const v = get(routKey(c)), all = is.obj(v) && v.v === 1 && is.obj(v.t) ? v : { v: 1, t: {} }; by[c].forEach((t) => { all.t[t] = pl.p[c][t]; }); set(routKey(c), all); }); },
    purge: (scope) => keys().forEach((k) => { const m = /^ruukkilabra:((?:fy|ke)\d+)-rutiinit$/.exec(k); if (m && inScope(scope, m[1] + '-')) drop(k); }),
  });

  // ---- FY9 coach (valmentaja.js): the attempt log, the hardest steps, exam summaries, the goal and the revision path ----
  // The row format is the one of valmentaja.js isRow; a change there is a change here (test_edistyminen.py runs a golden file).
  const isRow = (r) => Array.isArray(r) && r.length === 8 && typeof r[0] === 'string' && r[0].length <= 120 && typeof r[1] === 'string' && r[1].length <= 40 && (r[2] === 'a' || r[2] === 's')
    && (r[3] === null || (typeof r[3] === 'string' && r[3].length <= 40) || (typeof r[3] === 'number' && r[3] >= 0 && r[3] <= 1)) && (r[4] === 0 || r[4] === 1) && is.int(r[5], 0, 1000) && (r[6] === null || is.int(r[6], 0, 1000)) && (r[7] === 'p' || r[7] === 'k');
  const flat = (o) => is.obj(o) && Object.keys(o).length <= 20 && Object.keys(o).every((k) => /^[a-z0-9_-]{1,30}$/.test(k) && (o[k] === null || ['string', 'number', 'boolean'].includes(typeof o[k])) && (typeof o[k] !== 'string' || o[k].length <= 40));
  const exOk = (m) => is.obj(m) && Object.keys(m).length <= 300 && Object.keys(m).every((k) => /^[A-Za-z0-9_#.:-]{1,60}$/.test(k) && flat(m[k]));
  const stepsOk = (m) => is.obj(m) && Object.keys(m).length <= 3000 && Object.keys(m).every((k) => k.length <= 120 && Array.isArray(m[k]) && m[k].length <= 9 && m[k].every((s) => STEPS.includes(s)));
  const settingsOk = (g, c, p) => (g === null || ['LE', 'MC', 'BA'].includes(g)) && (c === null || (Array.isArray(c) && c.length <= 8 && c.every((x) => is.int(x, 1, 8)))) && (p === null || flat(p));
  const coachLocal = () => { const v = get(K.coach), g = get(K.goal), p = get(K.path);
    return { v: is.obj(v) && v.v === 1 && Array.isArray(v.log) ? v : null, goal: is.obj(g) && g.v === 1 ? g : null, path: is.obj(p) && p.v === 1 ? p : null }; };
  const has9 = (scope) => !scope || scope.has('FY9');
  X.register({
    name: 'coach',
    collect: (scope) => { if (!has9(scope)) return {}; const c = coachLocal(), out = {};
      if (c.v) { const log = c.v.log.filter(isRow).slice(-MAX_LOG); if (log.length) out.log = log; if (stepsOk(c.v.steps) && Object.keys(c.v.steps).length) out.steps = c.v.steps; if (exOk(c.v.exams) && Object.keys(c.v.exams).length) out.exams = c.v.exams; }
      if (c.goal && settingsOk(c.goal.goal === undefined ? null : c.goal.goal, c.goal.courses === undefined ? null : c.goal.courses, null)) { out.goal = c.goal.goal || null; out.courses = Array.isArray(c.goal.courses) ? c.goal.courses : []; }
      if (c.path) { const p = Object.assign({}, c.path); delete p.v; if (flat(p)) out.path = p; }
      return out; },
    check: (p) => { need(is.obj(p)); const out = {};
      if (p.log !== undefined) { need(Array.isArray(p.log) && p.log.length <= MAX_LOG && p.log.every(isRow)); out.log = p.log; }
      if (p.steps !== undefined) { need(stepsOk(p.steps)); out.steps = p.steps; }
      if (p.exams !== undefined) { need(exOk(p.exams)); out.exams = p.exams; }
      if (p.goal !== undefined || p.courses !== undefined) { need(settingsOk(p.goal === undefined ? null : p.goal, p.courses === undefined ? null : p.courses, null)); out.goal = p.goal || null; out.courses = p.courses || []; }
      if (p.path !== undefined) { need(flat(p.path)); out.path = p.path; }
      return out; },
    plan: (p, scope) => { if (!has9(scope)) return { p, keys: [], counts: {} }; const c = coachLocal(), seen = new Set(c.v ? c.v.log.map((r) => JSON.stringify(r)) : []);
      const nw = (p.log || []).filter((r) => !seen.has(JSON.stringify(r))).length; return { p, keys: [K.coach, K.goal, K.path], counts: { coachNew: nw } }; },
    apply: (pl) => { const p = pl.p, c = coachLocal();
      if (p.log || p.steps || p.exams) { const d = c.v || { v: 1, log: [] }, seen = new Set(d.log.map((r) => JSON.stringify(r)));
        (p.log || []).forEach((r) => { const s = JSON.stringify(r); if (!seen.has(s)) { seen.add(s); d.log.push(r); } }); d.log = d.log.slice(-MAX_LOG);
        if (p.steps) { const m = is.obj(d.steps) ? d.steps : {}; Object.keys(p.steps).forEach((k) => { m[k] = STEPS.filter((s) => (m[k] || []).includes(s) || p.steps[k].includes(s)); }); d.steps = m; }
        if (p.exams) { const m = is.obj(d.exams) ? d.exams : {}; Object.keys(p.exams).forEach((k) => { if (!(k in m)) m[k] = p.exams[k]; }); d.exams = m; }
        set(K.coach, d); }
      if (p.goal !== undefined && !c.goal) set(K.goal, { v: 1, goal: p.goal, courses: p.courses || [] });
      if (p.path && !c.path) set(K.path, Object.assign({ v: 1 }, p.path)); },
    purge: (scope) => { if (has9(scope)) [K.coach, K.goal, K.path].forEach(drop); },
  });
})();

// ---- the student's panel: Siirrä edistyminen ----
(() => {
  const X = window.flTransfer;
  if (!X) return;
  const L10N = (() => { for (const id of ['fl-strings', 'fl-kaikki']) { const n = document.getElementById(id); if (n) { try { const j = JSON.parse(n.textContent); return j.js || j; } catch (e) { /* next */ } } } return {}; })();
  const S = (k, v) => String(L10N[k] || '').replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m));
  const C = (() => { try { return JSON.parse(document.getElementById('fl-course').textContent); } catch (e) { return null; } })();
  const host = document.getElementById('siirto-host') || document.getElementById('omat-tiedot');
  if (!host || !L10N.siirto_save) return;
  const own = host.id === 'omat-tiedot';
  const COURSE = own && C && typeof C.course === 'string' ? C.course : null;
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const pad2 = (n) => String(n).padStart(2, '0');
  const dayName = (d) => `ruukkilabra-edistyminen-${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())}.json`;
  const when = (t) => { const d = new Date(t); return Number.isNaN(d.getTime()) ? '' : d.toLocaleDateString(document.documentElement.lang || 'fi'); };

  const root = el('details', 'siirto'); if (!own) root.open = true;
  root.append(el('summary', null, S('siirto_title')));
  const body = el('div', 'siirto-body'); root.append(body);
  body.append(el('p', 'siirto-lead', S('siirto_lead')));
  let scopeAll = null;
  if (COURSE) {
    const fs = el('fieldset', 'siirto-scope'), mk = (val, text, on) => { const l = el('label'), r = el('input'); r.type = 'radio'; r.name = 'siirto-scope'; r.value = val; r.checked = on; l.append(r, ' ', text); fs.append(l); return r; };
    fs.append(el('legend', 'visually-hidden', S('siirto_scope')));
    mk('course', S('siirto_scope_course', { c: COURSE }), true); scopeAll = mk('all', S('siirto_scope_all'), false);
    body.append(fs);
  }
  const row = el('div', 'work-row'), btn = (t) => { const b = el('button', 'pad-btn palautus-btn', t); b.type = 'button'; return b; };
  const saveB = btn(S('siirto_save')), openB = btn(S('siirto_open'));
  const file = el('input'); file.type = 'file'; file.accept = 'application/json,.json'; file.hidden = true;
  row.append(saveB, openB, file); body.append(row, el('p', 'siirto-note', S('siirto_note')));
  const status = el('p', 'pad-status palautus-status'); status.setAttribute('aria-live', 'polite'); body.append(status);
  const view = el('div', 'siirto-preview'); view.hidden = true; body.append(view);
  const undoP = el('p'), undoB = btn(S('siirto_undo')); undoP.append(undoB); undoP.hidden = !X.hasUndo(); body.append(undoP);
  const say = (t, st) => X.say(status, t, st);
  const fail = (e) => say(S(({ broken: 'siirto_broken', newer: 'siirto_newer', wrong: 'siirto_wrong', big: 'siirto_big', nostorage: 'siirto_nostorage' })[e && e.code] || 'siirto_failed'), 'no');
  const reload = (msg) => { try { sessionStorage.setItem('ruukkilabra:siirto-viesti', msg); } catch (e) { /* the page says nothing after the reload */ } location.reload(); };

  let busy = false;
  saveB.addEventListener('click', async () => {
    if (busy) return; busy = true;
    try {
      const scope = scopeAll && !scopeAll.checked ? new Set([COURSE]) : null, data = X.collect(scope);
      if (!data) { say(S('siirto_empty'), 'no'); return; }
      const now = new Date();
      X.download(dayName(now), JSON.stringify({ format: X.FORMAT, schema: X.SCHEMA, created: now.toISOString(), scope: scope ? [...scope] : 'all', sha256: await X.sha256(JSON.stringify(data)), data }, null, 1));
      say(S('siirto_saved'), 'ok');
    } catch (e) { fail(e); } finally { busy = false; }
  });
  openB.addEventListener('click', () => file.click());
  undoB.addEventListener('click', () => { if (X.undo()) reload(S('siirto_undone')); else say(S('siirto_failed'), 'no'); });
  const clear = () => { view.hidden = true; view.replaceChildren(); };

  // the preview of a backup text, from a file or from the QR codes (qr-siirto.js): the same checks, the same approval
  const show = async (readText, name) => {
    clear();
    if (busy) return; busy = true;
    try {
      const { file: doc, data } = X.validate(await readText()); await X.verify(doc);
      const scope = doc.scope === 'all' ? null : new Set(doc.scope), pl = X.plan(data, scope), c = pl.counts;
      say('');
      view.append(el('h3', null, S('siirto_prev_title', { name: String(name).slice(0, 80) })));
      const ul = el('ul'); view.append(ul);
      const li = (t) => ul.append(el('li', null, t));
      li(S('siirto_prev_courses', { list: doc.scope === 'all' ? S('siirto_scope_all') : doc.scope.join(', ') }));
      if (c.tasksNew || c.tasksSame) li(S('siirto_prev_tasks', { n: c.tasksNew + c.tasksSame, new: c.tasksNew, same: c.tasksSame }));
      if (c.stagesNew) li(S('siirto_prev_stages', { n: c.stagesNew }));
      if (c.selfNew || c.conflicts) li(S('siirto_prev_self', { n: c.selfNew, c: c.conflicts }));
      if (c.practiceNew) li(S('siirto_prev_practice', { n: c.practiceNew }));
      const other = (c.cardsNew || 0) + (c.routinesNew || 0) + (c.coachNew || 0);
      if (other) li(S('siirto_prev_other', { cards: c.cardsNew || 0, rout: c.routinesNew || 0, coach: c.coachNew || 0 }));
      const nothing = !(c.tasksNew || c.stagesNew || c.selfNew || c.conflicts || c.practiceNew || other);
      if (nothing) li(S('siirto_prev_none'));
      const choices = {};
      if (pl.conflicts.length) {
        const fs = el('fieldset', 'siirto-conflicts'); fs.append(el('legend', null, S('siirto_conflicts')));
        pl.conflicts.forEach((x, i) => { const p = el('p'), name = 'c' + i; choices[x.id] = x.pick;
          p.append(el('span', null, S('siirto_conflict_row', { ch: x.ch.replace(/^(?:fy|ke)\d+-/, ''), goal: x.g.replace('tavoite-', '') })), el('br'));
          [['local', 'siirto_here', x.local], ['file', 'siirto_file', x.file]].forEach(([val, key, v]) => { const l = el('label'), r = el('input'); r.type = 'radio'; r.name = name; r.value = val; r.checked = x.pick === val;
            r.addEventListener('change', () => { choices[x.id] = val; }); l.append(r, ' ', S(key, { level: v.level.toUpperCase(), t: when(v.t) })); p.append(l, el('br')); });
          fs.append(p); });
        view.append(fs);
      }
      const act = el('div', 'work-row'), go = btn(S('siirto_merge')), no = btn(S('siirto_cancel')); go.disabled = nothing && !pl.conflicts.length; act.append(go, no); view.append(act);
      const rep = el('details', 'siirto-replace'); rep.append(el('summary', null, S('siirto_replace')), el('p', null, S('siirto_replace_text')));
      const lab = el('label'), chk = el('input'); chk.type = 'checkbox'; lab.append(chk, ' ', S('siirto_replace_ok'));
      const rb = btn(S('siirto_replace_go')); rb.disabled = true; chk.addEventListener('change', () => { rb.disabled = !chk.checked; });
      rep.append(lab, el('br'), rb); view.append(rep); view.hidden = false;
      no.addEventListener('click', clear);
      const run = (replace) => { try { const done = X.apply(pl, { replace, scope, data, choices }); reload(S('siirto_done', { n: done.tasksNew + done.stagesNew + done.selfNew + (done.practiceNew || 0) + (done.cardsNew || 0) + (done.routinesNew || 0) + (done.coachNew || 0) })); } catch (e) { fail(e); } };
      go.addEventListener('click', () => run(false));
      rb.addEventListener('click', () => { if (chk.checked) run(true); });
    } catch (e) { fail(e); } finally { busy = false; }
  };
  file.addEventListener('change', () => { const f = file.files && file.files[0]; file.value = ''; if (f) show(() => X.readFile(f), f.name); });
  // the QR transfer (qr-siirto.js, loaded before this script): two more buttons on the same row, the same preview
  if (window.flQR) window.flQR.mount({ X, S, el, btn, row, body, say, fail, status, getScope: () => (scopeAll && !scopeAll.checked ? new Set([COURSE]) : null), show,
    busy: () => busy });

  try { const m = sessionStorage.getItem('ruukkilabra:siirto-viesti'); if (m) { sessionStorage.removeItem('ruukkilabra:siirto-viesti'); root.open = true; setTimeout(() => say(m, 'ok'), 0); } } catch (e) { /* none */ }
  host.append(root);
})();
