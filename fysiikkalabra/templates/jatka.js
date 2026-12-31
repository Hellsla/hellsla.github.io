/* Jatka (design audit 2026-11-10, P0-3; teacher: "Suunta B toteutettuna A:n askelin"): the next thing to do, in view.
   - A module page (and every page with chapter tiles, ol.ch-cards): each tile whose chapter has been started says
     "3/7 vaihetta" (with a tick at 7/7), from the chapter's done stages (lesson.js part 2, localStorage ruukkilabra:<page>
     { done: [stage ids], of: number of stages }). Over the tiles one row, "Jatka: Luku 4 · <title>, vaihe 4/7 Teoria",
     for the chapter opened last if it is one of the page's and not finished, else the first unfinished chapter after
     a started one. Nothing shows before the reader has started a chapter.
   - The front page (restyle 1b, teacher 2026-12-06, B 287): no row; the large tile (div.tile-start#jatka, static:
     the first chapter and Aloita) becomes "Olet tässä:" with the chapter to go on with, its stage, Jatka and Tyhjennä:
     the chapter opened last in this language (ruukkilabra:viimeisin, lesson.js) while it is unfinished, else the next
     unfinished chapter after it in the tiles' order, else the first unfinished one; when all are done, the last one.
     Each course tile carries its published chapters (data-chapters: [file, number, title]); once at least one is
     finished (done = of, K6) the tile shows a bar and "n/n lukua" (never 0/n, K4), and when all are, a tick and
     "Tehty" (K2) — until a new chapter is published. Nothing is written by the front page.
   - The row (teacher 2026-11-13): the Jatka button first, then the chapter and its stage, and Tyhjennä at the other end,
     which clears the progress of this language after a confirmation.
   Read from this browser only; nothing is sent, and the page is the same without storage or this script. */
(() => {
  const box = document.getElementById('jatka');
  if (!box) return;
  const T = (() => { try { return JSON.parse(box.dataset.t || '{}'); } catch (e) { return {}; } })();
  const fmt = (s, v) => String(s || '').replace(/%(\w+)/g, (m, k) => (v && k in v ? String(v[k]) : m));
  const PRE = (location.pathname.match(/(?:^|\/)((?:en|fi-easy|fr|sv)\/)(?:ke\/)?[^/]*$/) || [])[1] || '';
  // Jatka goes to the stage where the reader was (82.1): file#stage-id from the chapter opened last (ruukkilabra:viimeisin.stage).
  // Stage 1 has no anchor, so that the chapter's opening (question, picture, goals) stays in view; an id that is not a plain id gives none.
  const withStage = (file, v) => file + (v && v.n > 1 && typeof v.stage === 'string' && /^[\w-]+$/.test(v.stage) ? '#' + v.stage : '');
  const read = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
  const state = (file) => {
    const v = read('ruukkilabra:' + PRE + file.replace(/\.html$/, ''));
    const done = v && Array.isArray(v.done) ? v.done.length : 0, of = v && v.of > 0 ? v.of : 0;
    return { done, of, finished: of > 0 && done >= of, started: done > 0 };   // opened but nothing done: not started
  };
  // physics and chemistry each have their own record of the chapter opened last and clear only their own (121.10)
  const LAST = T.last || 'ruukkilabra:viimeisin', CHEM = !!T.last;
  const last = (() => { const v = read(LAST); return v && typeof v.file === 'string' && /^[\w.-]+\.html$/.test(v.file) && (v.pre || '') === PRE && /^ke\d/.test(v.file) === CHEM ? v : null; })();
  // A title is text with its formulas as $TeX$. A record written before 2026-11-13 holds KaTeX's whole text, the formula
  // three times ("Q=cmΔTQ = cm\Delta TQ=cmΔT"): read as P + X + TeX + X it is mended to P + $TeX$ (never rewritten).
  const mend = (t) => {
    t = String(t || '');
    if (t.includes('$') || !t.includes('\\')) return t;
    for (let k = Math.floor(t.length / 2); k >= 1; k--) {
      const x = t.slice(-k), head = t.slice(0, -k), i = head.indexOf(x);
      if (i < 0) continue;
      const tex = head.slice(i + k);
      if (tex.includes('\\') && tex.trim()) return head.slice(0, i) + '$' + tex.trim() + '$';
    }
    const c = t.indexOf(':'); return c > 0 ? t.slice(0, c).trim() : t;
  };
  const GREEK = { Delta: 'Δ', delta: 'δ', rho: 'ρ', lambda: 'λ', mu: 'μ', alpha: 'α', beta: 'β', omega: 'ω', Omega: 'Ω', pi: 'π', theta: 'θ', varphi: 'φ', sigma: 'σ', eta: 'η', tau: 'τ', cdot: '·', times: '×' };
  const plain = (t) => t.replace(/\$([^$]*)\$/g, (m, x) => x.replace(/\\([A-Za-z]+)/g, (q, n) => GREEK[n] || n).replace(/(Δ|δ|ρ|λ|μ|α|β|ω|Ω|π|θ|φ|σ|η|τ) (?=[A-Za-z])/g, '$1').replace(/\\[,;: ]/g, ' ').replace(/[{}]/g, '').replace(/[_^]/g, '')).replace(/\s+/g, ' ');
  // the formulas set in KaTeX where the page has it (module pages), plain text where it has not (the front page)
  // (jatka.js runs before the KaTeX scripts at the end of a module page, which then set the $TeX$ in <main>; the front page has none)
  const setTitle = (node) => {
    const tex = () => { try { window.renderMathInElement(node, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false }); } catch (e) { /* the $TeX$ stays */ } };
    if (window.renderMathInElement) return tex();
    if (!document.querySelector('ol.ch-cards')) { node.textContent = plain(node.textContent); return; }
    const late = () => { if (!node.textContent.includes('$')) return; if (window.renderMathInElement) tex(); else node.textContent = plain(node.textContent); };
    if (document.readyState === 'complete') late(); else window.addEventListener('load', late);
  };
  // a tile's title as $TeX$: its rendered formulas back to their TeX
  const tileTitle = (a) => { const c = a.cloneNode(true); c.querySelectorAll('.katex').forEach((k) => { const n = k.querySelector('annotation'); k.replaceWith(n ? '$' + n.textContent.trim() + '$' : (k.querySelector('.katex-html') || k).textContent); }); return c.textContent.replace(/\s+/g, ' ').trim(); };
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  // Tyhjennä (teacher 2026-11-13): clears this language's progress from this browser after a confirmation: the
  // chapters' stage records (ruukkilabra:<page>, { done, of }) and the chapter opened last (ruukkilabra:viimeisin).
  // The reader's answers, solutions, self-assessment and cards (their own keys) are kept.
  const clear = () => {
    if (!window.confirm(T.clear_confirm || 'Tyhjennä eteneminen?')) return;
    try {
      const keys = [];
      for (let i = 0; i < localStorage.length; i++) keys.push(localStorage.key(i));
      keys.forEach((k) => {
        if (!k || !k.startsWith('ruukkilabra:' + PRE)) return;
        const rest = k.slice(('ruukkilabra:' + PRE).length);
        if (!/^[\w.-]+$/.test(rest) || /^(en|fi-easy|fr|sv)$/.test(rest) || /^ke\d/.test(rest) !== CHEM) return;   // a page's own record, never a key with ':'
        const v = read(k);
        if (v && typeof v === 'object' && Array.isArray(v.done)) localStorage.removeItem(k);
      });
      if (last) localStorage.removeItem(LAST);
    } catch (e) { /* no storage */ }
    location.reload();
  };
  // the row: the Jatka button where the label was, the chapter and its stage, Tyhjennä at the other end
  const show = (href, num, title, stage) => {
    const go = el('a', 'resume-go', T.resume || 'Jatka'); go.href = href;
    if (T.go) go.setAttribute('aria-label', T.go + ': ' + (num ? num + ' · ' : '') + plain(title));
    const text = el('p', 'resume-text');
    const strong = el('strong', '', (num ? num + ' · ' : '') + title); text.append(strong); setTitle(strong);
    if (stage) text.append(el('span', 'resume-stage', stage));
    const del = el('button', 'resume-clear', T.clear || 'Tyhjennä'); del.type = 'button';
    if (T.clear_label) del.title = T.clear_label;
    del.addEventListener('click', clear);
    box.replaceChildren(go, text, del); box.hidden = false;
  };
  const stageText = (v) => (v && v.n && v.of ? fmt(T.stage, { n: v.n, of: v.of }) + (v.label ? ' ' + v.label : '') : '');

  const tiles = [...document.querySelectorAll('ol.ch-cards li.live:not(.me-tile) .ch-box > a[href]')   /* the module's end tiles (exam, challenge tasks) are not chapters */].map((a) => ({ a, file: a.getAttribute('href').replace(/^([\w-]+)$/, '$1.html'), box: a.closest('.ch-box') }))
    .filter((t) => /^[\w.-]+\.html$/.test(t.file));
  if (box.classList.contains('tile-start')) {   // the front page: the large tile and the course tiles' progress
    const all = [];                          // every chapter of every tile, in the page's order
    let any = false;
    const listed = new Set();                // the courses whose chapters the tiles list (a course without a list, as FY10, has its record trusted)
    document.querySelectorAll('a.tile[data-chapters]').forEach((a) => {
      let list = []; try { list = JSON.parse(a.dataset.chapters) || []; } catch (e) { /* no progress for this tile */ }
      list = list.filter((c) => Array.isArray(c) && /^[\w.-]+\.html$/.test(c[0]));
      if (!list.length) return;
      const code = ((a.querySelector('.mod-code') || {}).textContent || '').trim(); listed.add(code);
      let n = 0;
      list.forEach((c) => { const s = state(c[0]); if (s.finished) n++; if (s.started) any = true;
        all.push({ file: c[0], s, num: code + (c[1] ? ' · ' + fmt(T.chapter_n, { n: c[1] }) : ''), title: String(c[2] || '') }); });
      if (!n) return;                        // K4: nothing before the first finished chapter
      const p = el('span', 'tile-prog' + (n >= list.length ? ' is-done' : ''));
      if (n >= list.length) p.append(el('span', 'tile-prog-text', T.done || 'Tehty'));
      else {
        const bar = el('span', 'tile-bar'); bar.setAttribute('aria-hidden', 'true'); bar.style.setProperty('--p', String(n / list.length));
        p.append(bar, el('span', 'tile-prog-text', fmt(list.length === 1 ? T.chapters_one : T.chapters, { n, of: list.length })));
      }
      a.append(p); a.dataset.state = n >= list.length ? 'done' : 'doing';
    });
    const mine = last && all.findIndex((c) => c.file === last.file);
    const stale = last && mine < 0 && listed.has(String(last.num || '').split(' · ')[0].trim());
    const live = last && !stale ? last : null;   // 82.1: a record of a chapter that is no longer published (not in the tiles) is not followed (it led to a missing page)
    if (live) any = true;
    if (!any) return;                        // nothing started: the static tile, Aloita
    let pick = null;
    if (live && live.title && !(mine >= 0 && all[mine].s.finished)) pick = { file: live.file, href: withStage(live.file, live), num: live.num || '', title: mend(live.title), stage: stageText(live), s: mine >= 0 ? all[mine].s : null };
    else {
      const from = live && mine >= 0 ? mine : all.reduce((k, c, i) => (c.s.started ? i : k), -1);
      const open = (c) => !c.s.finished;
      const c = (live && mine >= 0 ? null : all.slice(0, from + 1).find((x) => x.s.started && open(x))) || all.slice(from + 1).find(open) || all.find(open) || all[from] || (live && live.title ? { file: live.file, num: live.num || '', title: mend(live.title), s: { done: 0, of: 0 } } : null);
      if (c) pick = { file: c.file, num: c.num, title: c.title, s: c.s, stage: c.s.of ? fmt(T.stage, { n: Math.min(c.s.done + 1, c.s.of), of: c.s.of }) : '' };
    }
    if (!pick) return;
    const text = el('p', 'tile-start-text');
    const head = el('span', 'mod-code'); head.append(el('span', 'tile-here', T.here || 'Olet tässä:'), ' ' + pick.num);
    const title = el('span', 'tile-start-title', pick.title); title.id = 'jatka-title'; setTitle(title);
    text.append(head, title);
    if (pick.stage) {
      const st = el('span', 'tile-stage');
      if (pick.s && pick.s.of) { const bar = el('span', 'tile-bar'); bar.setAttribute('aria-hidden', 'true'); bar.style.setProperty('--p', String(Math.min(pick.s.done, pick.s.of) / pick.s.of)); st.append(bar); }
      st.append(el('span', 'tile-stage-text', pick.stage)); text.append(st);
    }
    const go = el('a', 'button', T.resume || 'Jatka'); go.href = pick.href || pick.file; go.setAttribute('aria-describedby', 'jatka-title');
    const del = el('button', 'resume-clear', T.clear || 'Tyhjennä'); del.type = 'button';
    if (T.clear_label) del.title = T.clear_label;
    del.addEventListener('click', clear);
    box.replaceChildren(text, go, del); box.dataset.state = 'doing';
    return;
  }
  if (!tiles.length) return;
  let pick = null, any = false;
  tiles.forEach((t, i) => {
    const s = state(t.file); t.s = s;
    if (!s.started) return;
    any = true;
    const num = t.box.querySelector('.l-num'); t.num = num ? num.textContent.trim() : '';
    // what the mark says is the count of worked stages, never "learned": a stage counts once its required answers are
    // given (lesson.js), a visit alone marks nothing; a record from before 2026-11-10 has no stage count: "Aloitettu"
    const mark = el('span', 'ch-state' + (s.finished ? ' is-done' : ''), s.of ? fmt(T.stages || '%n/%of', { n: Math.min(s.done, s.of), of: s.of }) : (T.started || 'Aloitettu'));
    if (num) num.append(' · ', mark); else t.box.append(mark);
    t.box.closest('li').dataset.state = s.finished ? 'done' : 'doing';
  });
  const mine = last && tiles.find((t) => t.file === last.file);
  if (!any && !mine) return;
  if (mine && !mine.s.finished) pick = { t: mine, href: withStage(mine.file, last), stage: stageText(last) };
  else {
    const from = tiles.reduce((k, t, i) => (t.s.started ? i : k), -1);                 // the last chapter that was opened
    const next = tiles.slice(0, from + 1).find((t) => t.s.started && !t.s.finished) || tiles[from + 1];
    if (next) pick = { t: next, stage: next.s.of ? fmt(T.stage, { n: Math.min(next.s.done + 1, next.s.of), of: next.s.of }) : '' };
  }
  if (pick) show(pick.href || pick.t.file, pick.t.num != null ? pick.t.num : ((pick.t.box.querySelector('.l-num') || {}).textContent || '').trim(), tileTitle(pick.t.a), pick.stage);
})();
