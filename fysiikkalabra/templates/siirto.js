/* Progress transfer core (work queue 80.1, teacher 2026-12-12, B 374): the parts that know nothing about whose data it is,
   so that the student's backup (edistyminen.js) and, later, the teacher's tools (work queue 79) read, check and write
   files the same way. Everything runs in this browser; nothing is sent anywhere, no library, no network.

   window.flTransfer:
     FORMAT, SCHEMA, MAX_BYTES          the student's file: { format: "ruukkilabra-edistyminen", schema: 1, created, scope, data, sha256 }
     parse(text)                        JSON.parse that refuses __proto__ / constructor / prototype keys, deep or huge trees
     is.id / is.iso / is.int / is.obj   shape tests every group uses (ids are [a-z0-9-], times are ISO UTC, plain objects)
     sha256(text), readFile(file, max), download(name, text), say(el, text, state)
     get(key) / set(key, value) / drop(key) / keys()   localStorage, every access wrapped; set throws when the store is full
     register(group) / groups           a group is one kind of progress: { name, collect(scope), check(part), plan(part, scope), apply(plan, ctx), purge(scope) }
                                        scope is null (everything) or a Set of course codes ("FY3")
     collect(scope) -> data | null      what this browser holds, by the registered groups only (never the whole localStorage)
     validate(text) -> { file, data }   throws an Error with .code ("broken", "newer", "wrong", "big") before anything is touched
     plan(data, scope) -> { groups, keys, counts, conflicts }   what applying would do; writes nothing
     snapshot(keys) / undo() / hasUndo()  the restore point (ruukkilabra:palautuspiste): the raw text of every key about to change
     apply(plan, { replace, choices }) -> counts   snapshot, then write; any failure puts the snapshot back
   The key names are made here and in the groups from validated ids, never read from a file, so a file cannot write another key. */
(() => {
  const FORMAT = 'ruukkilabra-edistyminen', SCHEMA = 1, MAX_BYTES = 2 * 1024 * 1024, UNDO = 'ruukkilabra:palautuspiste';
  const OTHER = ['ruukkilabra-tyo', 'ruukkilabra-kaikki', 'ruukkilabra-palautus', 'ruukkilabra-ratkaisut'];
  const FORBID = new Set(['__proto__', 'constructor', 'prototype']);
  const err = (code) => { const e = new Error(code); e.code = code; return e; };
  const is = {
    obj: (x) => !!x && typeof x === 'object' && !Array.isArray(x),
    id: (x) => typeof x === 'string' && /^[a-z0-9][a-z0-9-]{0,60}$/.test(x),
    tid: (x) => typeof x === 'string' && /^[a-z0-9][A-Za-z0-9-]{0,80}$/.test(x),
    iso: (x) => typeof x === 'string' && /^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,3})?Z$/.test(x) && !Number.isNaN(Date.parse(x)),
    int: (x, lo, hi) => Number.isInteger(x) && x >= lo && x <= hi,
  };
  // a tree no deeper than 8 and with no more than 200 000 values; the keys that could reach a prototype are refused
  const parse = (text) => {
    let d;
    try { d = JSON.parse(text, (k, v) => { if (FORBID.has(k)) throw err('broken'); return v; }); } catch (e) { throw err('broken'); }
    let n = 0;
    const walk = (x, depth) => {
      if (depth > 8 || ++n > 200000) throw err('broken');
      if (x && typeof x === 'object') Object.keys(x).forEach((k) => walk(x[k], depth + 1));
    };
    walk(d, 0);
    return d;
  };
  const sha256 = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))].map((b) => b.toString(16).padStart(2, '0')).join('');
  const readFile = async (file, max) => { if (file.size > (max || MAX_BYTES)) throw err('big'); return file.text(); };
  const download = (name, text) => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([text], { type: 'application/json' }));
    a.download = name; document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  };
  const say = (el, text, state) => { el.textContent = text; if (state) el.dataset.state = state; else delete el.dataset.state; };
  const keys = () => { const out = []; try { for (let i = 0; i < localStorage.length; i++) out.push(localStorage.key(i)); } catch (e) { /* no storage */ } return out; };
  const get = (k) => { try { const v = localStorage.getItem(k); return v === null ? null : JSON.parse(v); } catch (e) { return null; } };
  const set = (k, v) => localStorage.setItem(k, JSON.stringify(v));
  const drop = (k) => { try { localStorage.removeItem(k); } catch (e) { /* none */ } };
  const courseOf = (id) => { const m = /^((?:fy|ke)\d+)-/.exec(id || ''); return m ? m[1].toUpperCase() : ''; };
  // kept: a replace from a file with no chemistry in it (every file saved before 121.10) leaves the chemistry data alone
  let keepChem = false;
  const inScope = (scope, id) => !(keepChem && courseOf(id).startsWith('KE')) && (!scope || scope.has(courseOf(id)));

  const groups = [];
  const register = (g) => { const i = groups.findIndex((x) => x.name === g.name); if (i >= 0) groups[i] = g; else groups.push(g); };

  const collect = (scope, compact) => {
    const data = {};
    groups.forEach((g) => { const p = g.collect(scope, compact); if (p && Object.keys(p).length) data[g.name] = p; });
    return Object.keys(data).length ? data : null;
  };
  const validate = (text) => {
    if (typeof text !== 'string' || text.length > MAX_BYTES) throw err('big');
    const f = parse(text);
    if (!is.obj(f)) throw err('broken');
    if (OTHER.includes(f.format)) throw err('wrong');
    if (f.format !== FORMAT || !Number.isInteger(f.schema) || f.schema < 1) throw err('broken');
    if (f.schema > SCHEMA) throw err('newer');
    if (!is.iso(f.created) || !is.obj(f.data) || typeof f.sha256 !== 'string') throw err('broken');
    if (!(f.scope === 'all' || (Array.isArray(f.scope) && f.scope.length <= 20 && f.scope.every((c) => /^(?:FY|KE)\d{1,2}$/.test(c))))) throw err('broken');
    const data = Object.create(null);
    groups.forEach((g) => { if (f.data[g.name] !== undefined) { try { data[g.name] = g.check(f.data[g.name]); } catch (e) { throw err('broken'); } } });
    return { file: f, data };
  };
  // the checksum is async, so the caller awaits it separately (a broken file is as good as a wrong one)
  const verify = async (file) => { if (await sha256(JSON.stringify(file.data)) !== file.sha256) throw err('broken'); };
  const plan = (data, scope) => {
    const out = { groups: {}, keys: new Set(), counts: { tasksNew: 0, tasksSame: 0, stagesNew: 0, selfNew: 0, conflicts: 0, cardsNew: 0, routinesNew: 0, coachNew: 0 }, conflicts: [] };
    groups.forEach((g) => {
      if (!data[g.name]) return;
      const p = g.plan(data[g.name], scope);
      out.groups[g.name] = p; (p.keys || []).forEach((k) => out.keys.add(k));
      Object.keys(p.counts || {}).forEach((c) => { out.counts[c] = (out.counts[c] || 0) + p.counts[c]; });
      (p.conflicts || []).forEach((c) => out.conflicts.push(c));
    });
    return out;
  };

  // the restore point: the raw text of every key a write may change, so that undo puts back exactly what was there
  const snapshot = (ks) => {
    const snap = { v: 1, created: new Date().toISOString(), keys: {} };
    ks.forEach((k) => { let raw = null; try { raw = localStorage.getItem(k); } catch (e) { /* none */ } snap.keys[k] = raw; });
    localStorage.setItem(UNDO, JSON.stringify(snap));
    return snap;
  };
  const restore = (snap) => {
    Object.keys(snap.keys).forEach((k) => { if (!/^ruukkilabra:/.test(k) || k === UNDO) return; if (snap.keys[k] === null) drop(k); else localStorage.setItem(k, snap.keys[k]); });
  };
  const hasUndo = () => { const s = get(UNDO); return !!(s && s.v === 1 && is.obj(s.keys)); };
  const undo = () => { const s = get(UNDO); if (!s || s.v !== 1 || !is.obj(s.keys)) return false; restore(s); drop(UNDO); return true; };

  // opts: { replace, scope, data, choices }. Replace first removes the progress marks of the file's modules (only the groups the file
  // has), then plans again against what is left, so that nothing the file holds is skipped as "already here".
  const apply = (pl, opts) => {
    const o = opts || {};
    let snap;
    try { snap = snapshot([...pl.keys]); } catch (e) { throw err('nostorage'); }
    try {
      let use = pl;
      if (o.replace) {
        keepChem = !o.scope && !/"ke\d+-/.test(JSON.stringify(o.data));
        try { groups.forEach((g) => { if (pl.groups[g.name] && g.purge) g.purge(o.scope || null); }); } finally { keepChem = false; }
        use = plan(o.data, o.scope || null); }
      groups.forEach((g) => { if (use.groups[g.name]) g.apply(use.groups[g.name], { choices: o.choices || {} }); });
    } catch (e) { try { restore(snap); drop(UNDO); } catch (e2) { /* nothing more to do */ } throw err('failed'); }
    return pl.counts;
  };

  window.flTransfer = { FORMAT, SCHEMA, MAX_BYTES, UNDO, parse, is, sha256, readFile, download, say, keys, get, set, drop, courseOf, inScope, register, groups, collect, validate, verify, plan, snapshot, undo, hasUndo, apply };
})();
