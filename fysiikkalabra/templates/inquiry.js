/* Inquiry lesson behaviour (pages built from inquiry.json; see docs/inquiry.md). Runs after lesson.js, which
   already handles every form.check (numeric answers), the section nav and the staged example.
   Everything stays in the browser. Answers are kept in memory, and copied to localStorage only so that a
   reload on the same device does not lose a prediction; every access is wrapped, and the page works without it.
   1. Predictions (fieldset.choice with data-reveal): the student commits before any feedback; the feedback
      appears only after the linked experiment has recorded data-reveal-min measurements, or, for a prediction
      the simulation cannot test (an explanation), once the linked theory section has been on screen.
   2. Plain choices: feedback for the selected option after "Vastaa" (why it is wrong); one change of answer, then the
      correct option is shown with its reasoning (teacher 2026-11-03). 2b–2c: true-or-false lists and ordering tasks
      (teacher 2026-11-05) answered at once, the wrong items marked, one change, then the right answers; the marks are
      kept on this device (lesson.js 1b) and put back after a reload.
   3. Experiments (.experiment): drive window.simAdapter — set the initial conditions, lock the controlled
      parameters, record the varied parameter and the measured quantities into a table, reset. The table is kept in
      localStorage (ruukkilabra:<page>:koe<n>) until Nollaa, and copied with Kopioi taulukko (TSV) or downloaded with Lataa CSV (3c)
      with a decimal comma and the headings' data-plain text (teacher 2026-11-03).
   4. Numeric tasks: common-mistake feedback (data-mistakes) on top of lesson.js; every hint in view and open.
   5. Explanations: model answer and self-assessment criteria once the student has written an answer (a drawing task: ticked "Olen piirtänyt voimakuvion paperille"), then
      the unticked criteria as the reasoning to add and where to practise it; a
      conclusion (data-after) also waits for the measurements of its experiments and copies tables and text for notes.
   6. Reflection: shows the student's own predictions next to the evidence and asks whether to revise.
   7. The Ennusta box (details.fold, closed at first; the first prediction stands outside it, in view, 8h): its summary counts the answers of the questions inside; closing it keeps them.
   8. Guided self-assessment of Tarkista osaamisesi (fieldset.sa-rate, teacher 2026-11-06): every task and the chapter's
      goals get a level a-d or x; the chosen level's text shows under the row. Kept in localStorage
      ruukkilabra:itsearvio:<chapter> as { v: 1, items: { id: { level, history: [[level, ISO time], ...] } } } (the same
      chapter in every language), and palautus.js puts it into the submission file. A change of mind is a new history
      entry, so the teacher sees how the assessment moved; choosing the same level again adds nothing.
   9. Tutki (teacher 2026-11-06): one task in view, the rest in a closed box (details[data-fold=tutki-more]). Where the
      simulation sits beside the tasks and is taller than them, the box's first task comes out too, so two are in view
      and the simulation does not tower over a short column. Never more than two.
   Its messages come from the page's #fl-strings block (lang/<lang>.json "js", written in by build.py). */
(() => {
  const L10N = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent); } catch (e) { return {}; } })();
  const msg = (k, v) => { const s = (L10N.js || {})[k]; return typeof s === 'string' ? s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m)) : k; };   // lang/<lang>.json "js"
  const key = (id) => 'fl:' + (location.pathname.split('/').pop().replace(/^([\w-]+)$/, '$1.html')) + ':' + id;
  const store = { get(id) { try { return JSON.parse(localStorage.getItem(key(id))); } catch (e) { return null; } },
                  set(id, v) { try { localStorage.setItem(key(id), JSON.stringify(v)); } catch (e) { /* private mode, blocked storage */ } } };
  // d: decimals of the experiment's own ("decimals" of a measured key), else three significant digits. A reading under a
  // millionth is a calculation's rounding noise (3,91e−7 m/s after a collision), so it is written as 0.
  const fi = (x, d) => {
    if (typeof x !== 'number' || !Number.isFinite(x)) return String(x);
    if (Math.abs(x) < 1e-6) x = 0;
    const a = Math.abs(x), s = d != null ? x.toFixed(d).replace(/^-(0(?:\.0+)?)$/, '$1') : a >= 100 ? x.toFixed(0) : a >= 10 ? x.toFixed(1) : a >= 1 ? x.toFixed(2) : x.toPrecision(3);
    return s.replace('.', (L10N.format || {}).decimal || ',').replace('-', '−');
  };
  // a value with its unit as maths (teacher 2026-10-28, "kaikki LaTeXilla"): 1,0 s -> $1{,}0\,\text{s}$
  const fiTex = (x, u, d) => {
    if (typeof x !== 'number' || !Number.isFinite(x)) return String(x);
    const n = fi(x, d).replace(/,/g, '{,}').replace('−', '-');
    return '$' + n + (u ? '\\,' + unitTex(u) : '') + '$';
  };
  const unitTex = (u) => (u === '%' ? '\\%' : '\\text{' + u.replace(/·/g, '}\\cdot\\text{') + '}');   // J/(kg·K): KaTeX has no · inside \text
  const typeset = (el) => { if (window.renderMathInElement) window.renderMathInElement(el, { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false }); if (window.flGlueMath) window.flGlueMath(el); };
  // an element's content without its form controls, as HTML: rendered formulas stay formulas (textContent would read
  // KaTeX's hidden MathML copy as well and repeat every formula as plain letters)
  const asHtml = (n) => { const c = n.cloneNode(true); c.querySelectorAll('input, .feedback').forEach((x) => x.remove()); c.querySelectorAll('.scenario').forEach((x) => x.after(' ')); return c.innerHTML.trim(); };
  const measured = {};              // experiment id -> number of recorded measurements
  // 3b. the exported table (teacher 2026-11-03): headings without LaTeX (th[data-plain]), numbers with a decimal comma in
  // every language (a Finnish spreadsheet reads them as numbers), TSV for the clipboard (Lataa CSV dropped, teacher 2026-11-04).
  const pageId = (location.pathname.split('/').pop() || 'index').replace(/\.html?$/, '');
  const attr = (t) => String(t).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
  const cell = (raw, shownAs, d) => {     // a measured value as a spreadsheet takes it: 1,25 and -0,500, a word as a word
    if (raw == null && shownAs == null) return '';
    if (typeof raw === 'number') return fi(raw, d).replace('.', ',').replace('−', '-');
    if (/^-?\d+(?:\.\d+)?$/.test(String(raw))) return String(raw).replace('.', ',');   // a select's number ("0.5")
    return String(shownAs).replace(/\\text\{([^{}]*)\}/g, '$1').replace(/\{,\}/g, ',').replace(/\\[,;: ]/g, ' ').replace(/[${}]/g, '').trim();   // a name in words, maths unwrapped
  };
  const tableRows = (tb) => {
    if (!tb) return [];
    const head = [...tb.querySelectorAll('thead th')].map((th) => (th.dataset.plain || th.textContent).trim());
    const body = [...tb.querySelectorAll('tbody tr')].map((tr) => [...tr.children].map((td) => (td.dataset.value ?? td.dataset.plain ?? td.textContent).trim()));
    return body.length ? [head, ...body] : [];
  };
  const asTsv = (rows) => rows.map((r) => r.map((c) => c.replace(/\u00ad/g, '').replace(/[\t\r\n]+/g, ' ')).join('\t')).join('\n');   // without the soft hyphens of a table cell (tablefit.py)
  const copyText = (text, done) => {   // the clipboard API, then a hidden textarea and execCommand('copy')
    const fallback = () => { const t = document.createElement('textarea'); t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (e) { ok = false; } t.remove(); done(ok); };
    try { navigator.clipboard.writeText(text).then(() => done(true), fallback); } catch (e) { fallback(); }
  };
  const showText = (after, text) => {  // neither worked: the text in a field of its own, selected, to copy by hand
    let t = after.nextElementSibling;
    if (!t || !t.classList.contains('exp-export-text')) {
      t = document.createElement('textarea'); t.className = 'exp-export-text'; t.readOnly = true; t.setAttribute('aria-label', msg('exp_copy_text')); after.after(t);
    }
    t.value = text; t.rows = Math.min(12, text.split('\n').length + 1); t.hidden = false; t.focus(); t.select();
  };
  // 3c. the CSV export of an experiment with an `export` key (work queue 52.1, teacher 2026-12-05 B 245/B 255/B 276, tested 2026-12-13):
  // one icon button next to Kopioi taulukko, no text; it downloads the recorded rows as a CSV that Graphical Analysis Pro opens
  // (header "h (m),p (kPa)", comma separator, decimal point, UTF-8, LF, no meta row). A column with `noise` (sigma) carries the built-in
  // scatter: a function of the experiment's state (FNV-1a of the key -> mulberry32 -> Box-Muller, clamped to +-2 sigma), never a random
  // number, so the same state gives the same file on every device. scripts/export_noise.py is the Python mirror and test_export_noise.py
  // checks both on every state. The file is made in the browser; nothing is sent. window.flExport is the pure part.
  const flExport = (() => {
    const fnv = (t) => { let h = 0x811c9dc5; new TextEncoder().encode(t).forEach((b) => { h = Math.imul(h ^ b, 0x01000193) >>> 0; }); return h >>> 0; };
    const mulberry = (a) => () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
    const short = (v) => String(Math.round(Number(v) * 1e6) / 1e6);
    const keyOf = (page, id, column, locked, vary, value) =>
      [page, id, column, Object.keys(locked).sort().map((k) => k + '=' + short(locked[k])).join(','), vary + '=' + short(value)].join('|');
    const z = (key) => { const next = mulberry(fnv(key)); const u1 = next() || 1 / 4294967296, u2 = next(); return Math.max(-2, Math.min(2, Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2))); };
    const noise = (key, sigma) => sigma * z(key);
    const num = (x, d) => { let t = Number(x).toFixed(d); if (t.includes('.')) t = t.replace(/0+$/, '').replace(/\.$/, ''); return t === '-0' ? '0' : t; };
    const header = (cols) => cols.map((c) => (c.unit ? c.name + ' (' + c.unit + ')' : c.name)).join(',');
    const has = (v) => v !== null && v !== undefined && v !== '' && typeof v !== 'boolean' && Number.isFinite(Number(v));   // a NaN comes back from localStorage as null
    const csv = (page, id, cols, locked, vary, data) => [header(cols)].concat(data
      .filter((r) => cols.every((c) => has(c.key === vary ? r.vary : r[c.key])))   // never 0, NaN or an empty line in the file
      .map((r) => cols.map((c) => {
        let v = Number(c.key === vary ? r.vary : r[c.key]);
        if (c.noise && c.key !== vary) v += noise(keyOf(page, id, c.key, locked, vary, r.vary), c.noise);
        return num(v, c.decimals == null ? 1 : c.decimals);
      }).join(','))).join('\n') + '\n';
    return { fnv, short, keyOf, z, noise, num, csv };
  })();
  // 3c'. every other experiment (work queue 111.5, B 1034): the table as it stands, for a spreadsheet of the page's language.
  // First row: the data come from a simulation. Columns as the headings say ("h (m)": quantity and unit), a decimal comma
  // with ";" between columns in Finnish, a point with "," in English. UTF-8 with a BOM (Excel reads ä, ρ and ² right).
  flExport.table = (rows, note, decimal) => {
    const sep = decimal === ',' ? ';' : ',';
    const field = (c, i) => {
      let t = String(c).replace(/\u00ad/g, '').replace(/[\t\r\n]+/g, ' ');
      if (i && decimal !== ',' && /^-?\d+,\d+$/.test(t)) t = t.replace(',', '.');   // the table's numbers are written with a comma (3b)
      return t.includes(sep) || t.includes('"') ? '"' + t.replace(/"/g, '""') + '"' : t;
    };
    return '\ufeff' + [[note], ...rows].map((r, i) => r.map((c) => field(c, i)).join(sep)).join('\r\n') + '\r\n';
  };
  window.flExport = flExport;
  const ICON_OK = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12.5 10 17.5 19 7"/></svg>';
  const bus = new EventTarget();

  // 1. a prediction linked to a theory section is revealed once that section has been on screen
  const seen = new Set();
  document.querySelectorAll('fieldset.choice[data-reveal]').forEach((fs) => {
    const t = document.getElementById(fs.dataset.reveal);
    if (!t || t.dataset.type !== 'theory') return;
    const pending = fs.querySelector('.pending');
    if (pending) pending.textContent = pending.dataset.theory;   // the language's 'read the theory section' text
    if (!('IntersectionObserver' in window)) { measured[t.id] = Infinity; return; }
    if (seen.has(t.id)) return;
    seen.add(t.id);
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) {
      io.disconnect(); measured[t.id] = Infinity; bus.dispatchEvent(new CustomEvent('fl:measured', { detail: { id: t.id, count: Infinity } })); } },
      { rootMargin: '0px 0px -40% 0px' });   // read, not glimpsed: the section must reach the upper 60 % of the window
    io.observe(t);
  });

  // 1–2. choices
  document.querySelectorAll('fieldset.choice').forEach((fs) => {
    // its key: an exercise's choice (and a two-stage task's reason, "-why") by its radio name, the task's own id, since all
    // exercises sit in one activity (before 2026-11-06 they shared one key); a lesson task's first choice by its activity
    const act = fs.closest('.activity'), name = fs.querySelector('input')?.name || '';
    const id = fs.closest('#exercises li[id], .practice-task[id]') ? name : (act && act.querySelector('fieldset.choice') === fs && act.id) || name;
    const radios = [...fs.querySelectorAll('input[type=radio]')], out = fs.querySelector('output');
    const btn = fs.querySelector('button.commit'), pending = fs.querySelector('.pending'), justify = fs.querySelector('.justify textarea');
    const reveal = fs.dataset.reveal, min = Number(fs.dataset.revealMin || 1);
    const feedbacks = [...fs.querySelectorAll('.feedback')];
    const show = (i) => {
      feedbacks.forEach((f) => { f.hidden = f.dataset.for !== String(i); });
      const ok = radios[i].dataset.correct === '1';
      out.textContent = ok ? msg('correct') : msg('not_quite'); out.dataset.state = ok ? 'ok' : 'no';
      fs.dataset.state = ok ? 'ok' : 'no';
    };
    const commit = (i, silent) => {
      fs.dataset.committed = '1';
      store.set(id, { choice: i, text: radios[i].parentElement.textContent.trim(), html: asHtml(radios[i].parentElement), why: justify ? justify.value : '' });
      if (reveal) {
        radios.forEach((r) => { r.disabled = true; });
        btn.hidden = true;
        out.textContent = ''; delete out.dataset.state;                 // "Valitse ensin vaihtoehto." of an earlier press
        if ((measured[reveal] || 0) >= min) { show(i); if (pending) pending.hidden = true; }
        else if (pending) { pending.hidden = false; if (!silent) pending.focus?.(); }
      } else show(i);
      if (!silent) bus.dispatchEvent(new CustomEvent('fl:answered', { detail: { id } }));
    };
    // a plain choice (teacher 2026-11-03): the feedback says why the chosen option is wrong; the answer may be changed
    // once, and after the second try the correct option is shown with its reasoning. A prediction is committed once.
    let tries = 0;
    const finish = () => { radios.forEach((r) => { r.disabled = true; }); btn.hidden = true; };
    btn.addEventListener('click', () => {
      const i = radios.findIndex((r) => r.checked);
      if (i < 0) { out.textContent = msg('choose_first'); out.dataset.state = 'hint'; return; }
      commit(i, false);
      if (window.flAttempt) window.flAttempt(fs, 'choice', radios[i].dataset.correct === '1' ? 'ok' : 'no', { choice: i, first: tries === 0 });
      if (reveal) return;
      tries += 1;
      if (radios[i].dataset.correct === '1') { finish(); return; }
      if (tries < 2) { out.textContent = msg('not_quite') + ' ' + msg('choice_one_more'); return; }
      const c = radios.findIndex((r) => r.dataset.correct === '1');
      if (c >= 0) {
        const li = radios[c].closest('li'); li.classList.add('is-answer');
        const mark = document.createElement('strong'); mark.className = 'answer-mark'; mark.textContent = msg('choice_correct_mark') + ': ';
        const fb = feedbacks.find((f) => f.dataset.for === String(c));
        if (fb) { fb.hidden = false; fb.classList.add('is-answer');
          const first = fb.firstElementChild || fb, t = first.firstChild, ok = msg('correct');   // "Oikein. …" would read oddly after "Oikea vastaus:"
          if (t && t.nodeType === 3 && t.textContent.trimStart().startsWith(ok)) t.textContent = t.textContent.trimStart().slice(ok.length).trimStart();
          first.prepend(mark); }
      }
      out.textContent = msg('choice_reveal'); finish();
    });
    radios.forEach((r) => r.addEventListener('change', () => { if (!reveal) { feedbacks.forEach((f) => { f.hidden = true; }); out.textContent = ''; delete out.dataset.state; delete fs.dataset.state; } }));
    if (justify) justify.addEventListener('input', () => { const s = store.get(id); if (s) { s.why = justify.value; store.set(id, s); } });
    if (reveal) bus.addEventListener('fl:measured', (e) => {
      if (e.detail.id !== reveal || e.detail.count < min) return;
      const i = radios.findIndex((r) => r.checked);
      if (fs.dataset.committed && i >= 0) { show(i); if (pending) pending.hidden = true; }
    });
    const saved = store.get(id);
    if (saved && radios[saved.choice]) { radios[saved.choice].checked = true; if (justify && saved.why) justify.value = saved.why; if (reveal) commit(saved.choice, true); }
  });

  // 2b–2c. A list answered at once (teacher 2026-11-05): true-or-false statements (fieldset.tf) and putting items in
  // order (fieldset.order). "Vastaa" needs every item; the first answer marks the wrong items, they may be changed
  // once, and then every item shows its right answer and (a statement) its reasoning. The marks are kept (lesson.js 1b);
  // the tries are not, so after a reload the list is answered again from the kept marks.
  document.querySelectorAll('fieldset.tf, fieldset.order').forEach((fs) => {
    const tf = fs.classList.contains('tf'), rows = [...fs.querySelectorAll(tf ? '.tf-list > li' : '.order-list > li')];
    const out = fs.querySelector('output'), btn = fs.querySelector('button.commit');
    const given = (li) => tf ? li.querySelector('input:checked')?.value : li.querySelector('select').value;
    // the student's marks kept on this device (lesson.js 1b) and put back after a reload, unchecked: "Vastaa" again
    const A = window.flAnswers, k = A ? A.key(fs, tf ? 'tf' : 'ord', 'fieldset.tf, fieldset.order') : null;
    const saved = A ? A.get(k) : null;
    if (Array.isArray(saved)) rows.forEach((li, i) => {
      const v = saved[i]; if (typeof v !== 'string' || !v) return;
      if (tf) { const r = li.querySelector(`input[value="${CSS.escape(v)}"]`); if (r) r.checked = true; }
      else { const sel = li.querySelector('select'); if ([...sel.options].some((o) => o.value === v)) sel.value = v; }
    });
    const keep = () => { if (A) A.set(k, rows.some((li) => given(li)) ? rows.map((li) => given(li) || '') : ''); };
    const right = (li) => given(li) === (tf ? li.dataset.true : li.dataset.rank);
    const say = (text, state) => { out.textContent = text; out.dataset.state = state; fs.dataset.state = state === 'hint' ? '' : state; };
    let tries = 0;
    const finish = () => { fs.querySelectorAll('input, select').forEach((x) => { x.disabled = true; }); btn.hidden = true; };
    const reveal = () => rows.forEach((li) => {
      li.dataset.state = right(li) ? 'ok' : 'no';
      if (tf) { const fb = li.querySelector('.feedback'); if (fb) { fb.hidden = false;
          const mark = document.createElement('strong'); mark.className = 'answer-mark';
          mark.textContent = msg(li.dataset.true === '1' ? 'tf_is_true' : 'tf_is_false') + '. ';
          (fb.firstElementChild || fb).prepend(mark); } }
      else { const r = li.querySelector('.ord-right'); r.textContent = msg('order_right_place', { n: li.dataset.rank }); r.hidden = false; }
    });
    btn.addEventListener('click', () => {
      if (rows.some((li) => !given(li))) { say(msg(tf ? 'tf_all_first' : 'order_all_first'), 'hint'); return; }
      if (!tf && new Set(rows.map(given)).size !== rows.length) { say(msg('order_distinct'), 'hint'); return; }
      tries += 1;
      const wrong = rows.filter((li) => !right(li));
      if (window.flAttempt) window.flAttempt(fs, 'choice', wrong.length ? 'no' : 'ok', { first: tries === 1 });
      bus.dispatchEvent(new CustomEvent('fl:answered', { detail: { id: fs.dataset.id } }));
      rows.forEach((li) => { delete li.dataset.state; });
      if (!wrong.length) { say(msg('list_all_right'), 'ok'); reveal(); finish(); return; }
      if (tries < 2) { wrong.forEach((li) => { li.dataset.state = 'no'; }); say(msg('list_wrong', { n: wrong.length, total: rows.length }), 'no'); return; }
      say(msg('list_reveal'), 'no'); reveal(); finish();
    });
    fs.addEventListener('change', (ev) => { keep(); const li = ev.target.closest('li'); if (li && tries < 2) delete li.dataset.state; });
  });

  // 7. the Ennusta box: "2 kysymystä", then "vastattu 1/2", then "vastattu 2/2 · palaute 2/2"
  document.querySelectorAll('details.fold').forEach((fold) => {
    const status = fold.querySelector('.fold-status'), sets = [...fold.querySelectorAll('fieldset.choice')], n = sets.length;
    if (!status || !n) return;
    const update = () => {
      const done = sets.filter((f) => f.dataset.committed).length, shown = sets.filter((f) => f.dataset.state).length;
      status.textContent = done ? msg('fold_answered', { done, n }) + (shown ? msg('fold_feedback', { shown, n }) : '') : msg(n === 1 ? 'fold_question_one' : 'fold_question_many', { n });
    };
    bus.addEventListener('fl:answered', update); bus.addEventListener('fl:measured', update); update();
  });

  // 3. experiments: the physics stays in the simulation; this only sets, locks, reads and resets it.
  // p5 runs the sketch's setup (which defines the adapter) after the window load event, so bind lazily.
  const whenAdapter = (cb) => {
    const wait = () => {
      const t0 = Date.now();
      const tick = () => { if (window.simAdapter) cb(window.simAdapter); else if (Date.now() - t0 < 4000) setTimeout(tick, 100); else cb(null); };
      tick();
    };
    if (window.flSimLoaded) window.flSimLoaded.then(wait); else wait();   // the simulation's files may come later (sim-load.js)
  };
  // The page has one simulation. On a wide screen it stays in its column beside the experiments (.lab, site.css), which
  // sticks in view while the student works down through them. On a phone and a tablet an experiment that starts brings
  // it next to its own buttons and table, so the picture, the control being varied and "Kirjaa mittaus" fit one screen;
  // its first place keeps a link. A resize puts it right again. Either way the experiment that drives the simulation is
  // marked (.is-active), and the simulation card names it (.sim-context), so the picture and its task stay linked.
  const simEl = document.getElementById('sim');
  const simHome = simEl ? document.createElement('p') : null;
  if (simHome) { simHome.className = 'sim-moved'; simHome.hidden = true; simEl.before(simHome); }
  const simContext = simEl && simEl.querySelector('.sim-context');
  let activeExp = null;
  const besideLab = () => { const lab = simHome && simHome.closest('.lab'); return !!lab && getComputedStyle(lab).getPropertyValue('--wide').trim() === '1'; };
  const markActive = () => {
    document.querySelectorAll('.activity.is-active').forEach((a) => a.classList.remove('is-active'));
    if (!activeExp) { if (simContext) simContext.textContent = ''; return; }
    const act = activeExp.ex.closest('.activity'); act.classList.add('is-active');
    if (simContext) {
      const sum = act.parentElement.closest('details')?.querySelector(':scope > summary');   // an optional experiment's title is its box's summary
      const shown = (n) => { if (n.nodeType !== 1) return n.textContent; const c = n.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach((m) => m.remove()); return c.textContent; };   // visible text only: KaTeX also carries hidden MathML
      const h3 = act.querySelector('h3');
      const title = (h3 ? shown(h3).trim() : '') || (sum ? [...sum.childNodes].filter((n) => !n.classList?.contains('opt-tag')).map(shown).join('').trim() : '');
      simContext.innerHTML = msg('sim_in_use'); const a = simContext.querySelector('a'); a.href = '#' + activeExp.id; a.textContent = title;
    }
  };
  const placeSim = () => {
    if (!simEl) return;
    simEl.style.marginTop = '';
    if (!activeExp || besideLab()) {
      if (simHome.nextElementSibling !== simEl) simHome.after(simEl);
      simHome.hidden = true;
      return;
    }
    const { ex, id } = activeExp;
    if (!ex.contains(simEl)) ex.querySelector('.exp-controls').before(simEl);
    const title = ex.closest('.activity').querySelector('h3')?.textContent || msg('sim_moved_default');
    simHome.innerHTML = msg('sim_moved');
    const link = simHome.querySelector('a'); link.href = '#' + id; link.textContent = title;
    simHome.hidden = false;
  };
  // The sticky column (.lab-side) never scrolls inside itself (Lauri 2026-11-04). When it is taller than the window it
  // moves with the page until its far edge is in view and sticks there: scrolling down shows its lower part (the
  // controls), scrolling back up brings the picture back, so the page scroll alone reaches all of it.
  const labSide = simEl && simEl.closest('.lab-side');
  if (labSide) {
    let lastY = window.scrollY, lastTop = null, frame = 0;
    const fit = () => {
      frame = 0;
      const dy = window.scrollY - lastY; lastY = window.scrollY;
      labSide.style.top = '';
      const cs = getComputedStyle(labSide);
      if (cs.position !== 'sticky') { lastTop = null; return; }
      const maxTop = parseFloat(cs.top) || 0, minTop = Math.min(maxTop, window.innerHeight - 12 - labSide.offsetHeight);
      if (minTop === maxTop) { lastTop = maxTop; return; }
      const t = Math.max(minTop, Math.min(maxTop, (lastTop === null ? maxTop : lastTop - dy)));
      labSide.style.top = Math.round(t) + 'px';
      lastTop = Math.max(t, labSide.getBoundingClientRect().top);   // where it really is (not stuck yet: its own place)
      lastTop = Math.min(lastTop, maxTop);
    };
    const queue = () => { if (!frame) frame = requestAnimationFrame(fit); };
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue);
    if (window.ResizeObserver) new ResizeObserver(queue).observe(labSide);
    fit();
  }
  // the sim keeps running while the experiment in use is in view (sim-embed.js rests it off screen): Kirjaa stands far below the picture on a phone
  const inView = new Set();
  const keepSim = () => { if (window.flSimKeep) window.flSimKeep(!!activeExp && inView.has(activeExp.id)); };
  const bringSim = (ex, id) => { activeExp = { ex, id }; markActive(); placeSim(); keepSim(); };
  let resizing = false;
  window.addEventListener('resize', () => { if (!resizing) { resizing = true; requestAnimationFrame(() => { resizing = false; placeSim(); }); } });
  document.querySelectorAll('.experiment').forEach((ex) => {
    const id = ex.closest('.activity').id;
    const initial = JSON.parse(ex.dataset.initial), locked = JSON.parse(ex.dataset.locked), vary = ex.dataset.vary, measure = JSON.parse(ex.dataset.measure), min = Number(ex.dataset.min || 2);
    const varyName = ex.dataset.varyName || vary, lockedNames = ex.dataset.lockedNames ? JSON.parse(ex.dataset.lockedNames) : locked;
    const start = ex.querySelector('.exp-start'), rec = ex.querySelector('.exp-record'), reset = ex.querySelector('.exp-reset');
    const tbody = ex.querySelector('tbody'), status = ex.querySelector('.exp-status'), question = ex.querySelector('.exp-question');
    const copyBtn = ex.querySelector('.exp-copy'), expStatus = ex.querySelector('.exp-export-status'), csvBtn = ex.querySelector('.exp-export');
    const n = [...document.querySelectorAll('.experiment')].indexOf(ex) + 1;   // Koe 1, Koe 2, … in page order
    ex.dataset.koe = n;   // the number in the key, fixed here: the box moved in front of it later (promote) changes the DOM order, never the key
    const skey = 'ruukkilabra:' + pageId + ':koe' + n;
    let savedText = null; try { savedText = localStorage.getItem(skey); } catch (e) { savedText = null; }
    const saved = (() => { try { const v = JSON.parse(savedText); return v && v.vary === vary && JSON.stringify(v.measure) === JSON.stringify(measure) && Array.isArray(v.rows) ? v.rows : null; } catch (e) { return null; } })();
    // the table is written at once after every change (a closed tab keeps the last measurement), but only when it changed:
    // a restored table is not written back (2026-11-05)
    let kept;
    const keep = (rs) => {
      const text = rs.length ? JSON.stringify({ vary, measure, rows: rs }) : null;
      if (text !== null && text === kept) return;
      try { if (text) localStorage.setItem(skey, text); else localStorage.removeItem(skey); kept = text; } catch (e) { kept = undefined; /* private mode, blocked storage */ }
    };
    let rows = [], armed = false;
    let places = {}; try { places = JSON.parse(ex.dataset.decimals || '{}'); } catch (e) { places = {}; }   // {key: decimals}
    // 3d. the numeric prediction (work queue 53.1, form.exp-predict): one number for one measured key, written and locked
    // before the first measurement. "Kirjaa mittaus" waits for it; the measurement made at the predicted setting (data-at,
    // else the first one) is compared with it under the table. Locked once, kept in localStorage like a committed choice;
    // Nollaa clears the table and the comparison, never the prediction. Nothing is scored or sent.
    const pform = ex.querySelector('form.exp-predict'), presult = ex.querySelector('.exp-predict-result');
    const P = pform ? { key: pform.dataset.key, unit: pform.dataset.unit || '', tol: Number(pform.dataset.tol), abs: Number(pform.dataset.abs) || 0,
      at: pform.dataset.at ? JSON.parse(pform.dataset.at) : null, hide: pform.dataset.hide === '1',
      input: pform.querySelector('input'), out: pform.querySelector('output'), btn: pform.querySelector('button'), value: null, text: '' } : null;
    const dec = (L10N.format || {}).decimal || ',';
    const decimals = (t) => { const m = /[.,](\d+)$/.exec(t); return m ? m[1].length : 0; };
    const numTex = (t, u) => '$' + t.replace('−', '-').replace(/[.,]/, '{' + dec + '}') + (u ? '\\,' + unitTex(u) : '') + '$';
    const predicted = () => !P || P.value !== null;
    const compare = () => {        // a pure function of the locked prediction and the table
      if (!P || !presult) return;
      const row = P.value === null ? null : rows.find((r) => typeof r[P.key] === 'number' && Number.isFinite(r[P.key]) && (!P.at || String(r.vary) === String(P.at[vary])));
      if (!row) { presult.hidden = true; presult.textContent = ''; delete presult.dataset.state; return; }
      const shown = fi(row[P.key], places[P.key]), sNum = Number(shown.replace(dec, '.').replace('−', '-')), dp = Math.max(decimals(P.text), decimals(shown));
      const close = Math.abs(P.value - row[P.key]) <= Math.max(P.tol * Math.abs(row[P.key]), P.abs);
      presult.textContent = msg('predict_result', { p: numTex(P.text, P.unit), s: numTex(shown, P.unit), d: numTex(Math.abs(P.value - sNum).toFixed(dp).replace('.', dec), P.unit) }) + ' ' + msg(close ? 'predict_close' : 'predict_far');
      presult.dataset.state = close ? 'close' : 'far'; presult.hidden = false; typeset(presult);
    };
    const lockPrediction = (value, text, silent) => {
      P.value = value; P.text = text; P.input.value = text; P.input.readOnly = true; P.input.removeAttribute('aria-invalid'); P.btn.hidden = true; P.out.textContent = '';
      pform.dataset.committed = '1';
      if (!silent) { store.set(id + '-predict', { value, text }); bus.dispatchEvent(new CustomEvent('fl:answered', { detail: { id } })); }
    };
    if (P) {
      const kept = store.get(id + '-predict');
      if (kept && typeof kept.value === 'number' && Number.isFinite(kept.value) && typeof kept.text === 'string') lockPrediction(kept.value, kept.text, true);
    }
    let words = {}; try { words = JSON.parse(ex.dataset.words || '{}'); } catch (e) { words = {}; }
    const say = (t) => { status.textContent = t; if (t.includes('$')) typeset(status); };
    [start, rec].forEach((b) => { b.disabled = true; });
    if (question) question.hidden = true;
    const announce = () => {
      measured[id] = rows.length;
      bus.dispatchEvent(new CustomEvent('fl:measured', { detail: { id, count: rows.length } }));
      if (question) question.hidden = rows.length < min;
    };
    whenAdapter((A) => {
      const unit = (k) => (A && A.params && A.params[k] && A.params[k].unit ? A.params[k].unit : '');
      const td = (x, u, k, raw, d) => (x == null ? '<td data-plain="–" data-value="">–</td>'   // no value to measure (the ray does not leave the prism, fy7-11): a dash, never the word "null"
        : words[k] && String(x) in words[k] ? `<td data-plain="${attr(cell('', words[k][String(x)]))}" data-value="${attr(cell(x, words[k][String(x)]))}">${words[k][String(x)]}</td>`   // a select's value or a switch in words ("values" of the experiment)
        : `<td data-plain="${fi(x, d)}${u ? ' ' + u : ''}" data-value="${attr(cell(raw === undefined ? x : raw, x, d))}">${fiTex(x, u, d)}</td>`);   // plain text for the notes, the bare number for the export
      const shown = (x) => (typeof x === 'string' && !(words[vary] && x in words[vary]) && typeof window.__v === 'function' ? window.__v(x) : x);   // a body or material named in the page's language (sim "values")
      const rowEl = (r) => { const tr = document.createElement('tr'); tr.innerHTML = td(shown(r.vary), unit(vary), vary, r.vary, places[vary]) + measure.map((k) => td(r[k], unit(k), k, undefined, places[k])).join(''); return tr; };
      const changed = () => {
        if (copyBtn) copyBtn.disabled = !rows.length;
        if (csvBtn) csvBtn.disabled = !rows.length;
        if (expStatus) expStatus.textContent = '';
        keep(rows);
      };
      // the whole table (a restored visit, Nollaa); a new measurement adds and typesets its own row only (2026-11-05:
      // the table used to be rebuilt and every formula in it typeset again after each measurement)
      const render = () => {
        tbody.textContent = '';
        const all = document.createDocumentFragment();
        rows.forEach((r) => all.appendChild(rowEl(r)));
        tbody.appendChild(all);
        typeset(tbody);
        changed(); compare();
      };
      const append = (r) => { const tr = rowEl(r); tbody.appendChild(tr); typeset(tr); changed(); compare(); };
      if (P) {
        const veil = (on) => { if (P.hide && A && typeof A.hide === 'function') A.hide([P.key], on, msg('predict_hidden')); };
        veil(!predicted());
        pform.addEventListener('submit', (e) => {
          e.preventDefault();
          if (predicted()) return;
          const v = window.flParse ? window.flParse(P.input.value) : Number(P.input.value.trim().replace(',', '.'));   // the same reading as the answer check
          if (!Number.isFinite(v)) { P.out.textContent = msg('check_number'); P.out.dataset.state = 'hint'; P.input.setAttribute('aria-invalid', 'true'); P.input.focus(); return; }
          const typed = P.input.value.trim().replace(/^-/, '−');   // shown as written (7,5 stays 7,5) when it is a plain decimal number
          lockPrediction(v, /^−?\d+(?:[.,]\d+)?$/.test(typed) ? typed.replace(/[.,]/, dec) : fi(v), false);
          veil(false); rec.disabled = !armed; compare();
          if (armed) say(msg('exp_started', { locked: lockedNames.length ? msg('exp_started_locked', { names: lockedNames.join(', ') }) : '', vary: varyName }));
        });
      }
      if (saved && saved.length) { rows = saved; kept = savedText; render(); announce(); }   // the measurements of an earlier visit, already stored as they are
      if (csvBtn) {   // 3c: the download; a failure leaves the button as it was (Kopioi taulukko is the fallback), no text either way
        const cfg = ex.dataset.export ? JSON.parse(ex.dataset.export) : null, lockedValues = {};
        locked.forEach((k) => { lockedValues[k] = initial[k]; });
        const idle = csvBtn.innerHTML;
        csvBtn.addEventListener('click', () => {
          if (!rows.length) return;
          try {
            const scatter = !!cfg && cfg.columns.some((c) => c.noise && c.key !== vary);
            const text = cfg ? flExport.csv(pageId, id, cfg.columns, lockedValues, vary, rows)
              : flExport.table(tableRows(ex.querySelector('table.exp-table')), msg('csv_note', { page: pageId, n }), dec);
            const url = URL.createObjectURL(new Blob([text], { type: 'text/csv;charset=utf-8' }));
            const a = document.createElement('a');
            a.href = url; a.download = 'ruukkilabra-' + pageId + '-koe' + n + '-' + msg(scatter ? 'export_tag_noise' : 'export_tag') + '.csv';
            a.style.display = 'none'; document.body.appendChild(a); a.click(); a.remove();
            setTimeout(() => URL.revokeObjectURL(url), 4000);
            csvBtn.innerHTML = ICON_OK; csvBtn.dataset.done = '1';
            setTimeout(() => { csvBtn.innerHTML = idle; delete csvBtn.dataset.done; }, 1500);
          } catch (e) { /* the button stays as it was */ }
        });
      }
      if (copyBtn) copyBtn.addEventListener('click', () => {
        const text = asTsv(tableRows(ex.querySelector('table.exp-table')));
        if (!text) return;
        copyText(text, (ok) => { if (ok) { expStatus.textContent = msg('exp_copied'); setTimeout(() => { if (expStatus.textContent === msg('exp_copied')) expStatus.textContent = ''; }, 4000); }
          else { expStatus.textContent = msg('exp_copy_failed'); showText(ex.querySelector('.exp-controls'), text); } });
      });
      if (!A) {
        say(msg('exp_no_sim'));
        if (question) question.hidden = false;
        measured[id] = Infinity; bus.dispatchEvent(new CustomEvent('fl:measured', { detail: { id, count: Infinity } }));   // nothing to wait for
        return;
      }
      const missing = Object.keys(initial).concat(locked, [vary]).filter((k) => !A.params || !A.params[k]);
      if (missing.length) { say(msg('exp_unsupported', { params: missing.join(', ') })); return; }
      start.disabled = false;
      // the locked quantities as the initial state left them. A row is recorded only in this state: another koe's Alkutila,
      // or the sim's own buttons (Alusta, playback), can change a locked control although the student cannot
      if ('IntersectionObserver' in window) new IntersectionObserver((es) => { if (es[es.length - 1].isIntersecting) inView.add(id); else inView.delete(id); keepSim(); }).observe(ex);
      let held = {};
      const now = (k) => { const e = A.params[k].input, el = typeof e === 'string' ? document.querySelector(e) : e; return el ? String(el.value) : ''; };
      const moved = () => locked.filter((k) => now(k) !== held[k]);
      const mine = () => armed && activeExp && activeExp.id === id;
      const alusta = typeof window.__ === 'function' ? window.__('alusta') : null;
      document.getElementById('sim-root')?.addEventListener('click', (e) => {   // bubbles here after the sim's own handler: its Alusta keeps the locked quantities
        const b = e.target.closest('button');
        if (!mine() || !b || b.textContent.trim() !== alusta) return;
        const back = {}; moved().forEach((k) => { back[k] = held[k]; });
        if (Object.keys(back).length) A.set(back);
      });
      start.addEventListener('click', () => {
        A.set(initial); if (P && P.at) A.set(P.at); Object.keys(A.params || {}).forEach((k) => A.lock(k, locked.includes(k))); A.lock(vary, false);   // a lock of an earlier koe (koe-2's A) is released: only this koe's own locked list stays locked
        locked.forEach((k) => { held[k] = now(k); });
        armed = true; rec.disabled = !predicted();
        if (!predicted()) say(msg('predict_first'));
        else say(msg('exp_started', { locked: lockedNames.length ? msg('exp_started_locked', { names: lockedNames.join(', ') }) : '', vary: varyName }));
        bringSim(ex, id);
        if (besideLab()) ex.closest('.activity').scrollIntoView({ behavior: 'smooth', block: 'start' });   // the sim is level with it
        else rec.scrollIntoView({ behavior: 'smooth', block: 'end' });
      });
      rec.addEventListener('click', () => {
        if (!armed || !mine() || moved().length) { say(msg('exp_start_first')); return; }
        if (!predicted()) { say(msg('predict_first')); return; }
        const S = A.get() || {};
        if (!(vary in S) || measure.some((k) => !(k in S))) { say(msg('exp_no_value')); return; }
        // a measurement not made yet, by what the sims already say: a moving average still filling (settling), a run that has
        // not reached its end (arrived, done: false), a run's end result that is null. A sim can also name the readings
        // that wait (pending). In a sim without a run null is itself a result (fy7-11), and 0 always is.
        const waits = S.settling === true || S.arrived === false || (S.done === false && !('running' in S));
        if (waits || measure.some((k) => (S.pending || []).includes(k) || (S[k] == null && 'running' in S && !S.done))) { say(msg('exp_no_value')); return; }
        if (P && !(typeof S[P.key] === 'number' && Number.isFinite(S[P.key]))) { say(msg('exp_no_value')); return; }   // the predicted reading does not exist yet (the run has not ended)
        const row = { vary: S[vary] };
        measure.forEach((k) => { row[k] = S[k]; });
        if (rows.length && rows[rows.length - 1].vary === row.vary) { say(msg('exp_same_value', { vary: varyName })); return; }
        rows.push(row); append(row); announce();
        say(rows.length < min ? msg('exp_recorded_more', { n: rows.length, vary: varyName, left: min - rows.length }) : msg('exp_recorded_enough', { n: rows.length }));
      });
      // an optional open task after the experiments asks the student to adjust freely (B 1038): opening its box releases
      // every lock. The koe is disarmed, so its row is recorded again only after its own Alkutila; the table stays.
      document.querySelectorAll('#tutki details.opt[data-type="explain"]').forEach((box) => box.addEventListener('toggle', () => {
        if (!box.open) return;
        Object.keys(A.params || {}).forEach((k) => A.lock(k, false));
        if (armed) { armed = false; rec.disabled = true; status.textContent = ''; }
      }));
      reset.addEventListener('click', () => {
        locked.forEach((k) => A.lock(k, false)); A.reset(); rows = []; armed = false; rec.disabled = true; render(); announce();   // render() also clears the stored table
        const t = ex.querySelector('.exp-export-text'); if (t) t.hidden = true;
        say(msg('exp_reset'));
      });
    });
  });

  // 4. numeric tasks: common-mistake feedback
  document.querySelectorAll('.act-numeric form.check, .exp-question form.check, .interpret form.check, #exercises form.check').forEach((form) => {
    let mistakes = [];
    try { mistakes = JSON.parse(form.dataset.mistakes || '[]'); } catch (e) { mistakes = []; }
    if (!mistakes.length) return;
    const input = form.querySelector('input'), out = form.querySelector('output'), tol = form.dataset.exact === '1' ? 0 : Number(form.dataset.tol);   // an exact task's feedback value is matched exactly
    form.addEventListener('submit', () => {
      const v = window.flParse ? window.flParse(input.value) : NaN;   // the same reading as the answer check (lesson.js part 1)
      if (!Number.isFinite(v) || out.dataset.state === 'ok') return;
      const m = mistakes.find((x) => Math.abs(v - x.value) <= (x.value === 0 ? tol : tol * Math.abs(x.value)));
      // a listed mistake 2-5 % from the answer keeps its own feedback in the "Lähellä" band when the input is nearer to it than to the answer (work queue 117.2)
      const ans = Number(form.dataset.answer);   // never a listed value that is itself accepted (within 2 % or the task's own tolerance)
      if (m && (out.dataset.state !== 'close' || (Math.abs(m.value - ans) > Math.max(0.02, tol) * Math.abs(ans) && Math.abs(v - m.value) < Math.abs(v - ans)))) { if (form.flLast) form.flLast.mistake = mistakes.indexOf(m);   // for the evidence log (valmentaja.js)
        if (m.html) out.innerHTML = m.html; else out.textContent = m.feedback; out.dataset.state = 'no'; if (m.feedback.includes('$')) typeset(out); }
    });
  });
  // hints: no lock between them; lesson.js puts them behind one button that opens the next one (work queue 40.1, teacher 2026-11-29; before it every hint was a row in view, teacher 2026-11-04)

  // 5. explanations
  const expMin = (eid) => Number(document.querySelector(`#${CSS.escape(eid)} .experiment`)?.dataset.min || 2);
  const tableText = (eid) => {        // an experiment's table as in its own export (TSV), under its title
    const act = document.getElementById(eid), tb = act && act.querySelector('table.exp-table');
    if (!tb) return '';
    const sum = act.parentElement.closest('details')?.querySelector(':scope > summary');   // an optional experiment's title is its box's summary
    const title = act.querySelector('h3')?.textContent.trim() || [...(sum?.childNodes || [])].filter((x) => !x.classList?.contains('opt-tag')).map((x) => x.textContent).join('').trim() || eid;
    const rows = tableRows(tb);
    return [title, rows.length ? asTsv(rows) : [...tb.querySelectorAll('thead th')].map((th) => (th.dataset.plain || th.textContent).trim()).join('\t') + '\n' + msg('copy_no_rows')].join('\n');
  };
  const allExperiments = [...document.querySelectorAll('.experiment')].map((x) => x.closest('.activity')?.id).filter(Boolean);
  document.querySelectorAll('.explain').forEach((ex) => {
    const btn = ex.querySelector('.show-model'), model = ex.querySelector('.model'), ta = ex.querySelector('textarea');
    const copy = ex.querySelector('.copy-notes'), status = ex.querySelector('.explain-status');
    const id = ex.closest('.activity')?.id || '';
    let after = []; try { after = JSON.parse(ex.dataset.after || '[]'); } catch (e) { after = []; }
    const saved = store.get(id); if (saved && saved.text) ta.value = saved.text;
    const say = (t) => { if (status) status.textContent = t; };
    const missing = () => after.filter((eid) => (measured[eid] || 0) < expMin(eid));
    // the model answer and the criteria open once the student has written an answer in the text field (the tick "Olen
    // tehnyt ratkaisun" removed, teacher 2026-11-06); a drawing task's model diagram after the tick "Olen piirtänyt
    // voimakuvion paperille" (teacher 2026-11-03). The button stays in view, marked unavailable until then; a
    // conclusion still waits for its measurements.
    const tick = ex.querySelector('.drew input'), draw = ex.classList.contains('draw');
    const OPEN = !!window.flSolutionsOpen;
    const ready = () => OPEN || (tick ? tick.checked : !!ta.value.trim());
    const lockText = msg(draw ? 'locked_drawn' : 'locked_done');
    const lockNote = window.flLockNote ? window.flLockNote(lockText) : Object.assign(document.createElement('span'), { className: 'lock-note', textContent: lockText });
    const mark = () => {
      if (ready()) { btn.removeAttribute('aria-disabled'); lockNote.remove(); }
      else { btn.setAttribute('aria-disabled', 'true'); btn.after(lockNote); }
    };
    if (OPEN && tick) tick.checked = true;
    mark();
    let wrote = ready();
    ta.addEventListener('input', () => {
      store.set(id, { text: ta.value });
      if (tick) return;
      mark();
      if (!wrote && ready()) { wrote = true; if (status && status.textContent && !missing().length) say(''); if (window.flAttempt) window.flAttempt(ex, 'done', 'done'); }
    });
    if (tick) tick.addEventListener('change', () => { mark(); if (tick.checked) { if (status && status.textContent && !missing().length) say(''); if (window.flAttempt) window.flAttempt(ex, 'done', 'done'); } });
    btn.addEventListener('click', () => {
      const m = OPEN ? [] : missing();
      if (m.length) { say(msg('explain_measure_first', { experiments: m.map((eid) => document.getElementById(eid)?.querySelector('h3')?.textContent.trim() || eid).join(', ') })); return; }
      if (!ready()) { say(msg(draw ? 'explain_draw_first' : 'explain_tick_first')); (tick || ta).focus(); return; }
      say(''); model.hidden = false; btn.hidden = true; model.querySelector('h4')?.focus?.();
    });
    // own answer → model answer → observable criteria → what is missing → where to practise (teacher 2026-10-28)
    const critBtn = ex.querySelector('.check-criteria'), result = ex.querySelector('.crit-result');
    if (critBtn && result) critBtn.addEventListener('click', () => {
      const boxes = [...ex.querySelectorAll('ul.criteria input[type=checkbox]')];
      const missingCrit = boxes.filter((b) => !b.checked).map((b) => b.closest('label').querySelector('span').innerHTML);
      result.querySelector('.crit-msg').textContent = msg(missingCrit.length ? 'criteria_missing' : 'criteria_all');
      result.querySelector('.crit-missing').innerHTML = missingCrit.map((h) => '<li>' + h + '</li>').join('');
      result.querySelector('.crit-practice').hidden = !missingCrit.length;
      result.hidden = false;
      ex.dispatchEvent(new CustomEvent('fl:rubric', { bubbles: true, detail: { id, kind: 'explain', got: boxes.length - missingCrit.length, max: boxes.length, crit: boxes.map((b) => (b.checked ? 1 : 0)), complete: true } }));   // the student's own ticks (valmentaja.js)
      if (missingCrit.length) ta.focus();
    });
    if (copy) copy.addEventListener('click', () => {
      const title = ex.closest('.activity')?.querySelector('h3')?.textContent.trim() || msg('copy_conclusion');
      const text = [document.title, '', ...allExperiments.map(tableText).filter(Boolean).flatMap((t) => [t, '']), title + ':', ta.value.trim() || msg('copy_not_written')].join('\n');   // every experiment's table (teacher 2026-11-03)
      copyText(text, (ok) => { say(ok ? msg('copy_done') : msg('copy_failed')); if (!ok) showText(copy.parentElement, text); });
    });
  });

  // 5b. the prediction at its experiment (teacher 2026-11-10, the stage memo's "Ennusta" and "Tutki"): learning happens
  // where the prediction meets the observation, so the experiment a prediction waits for (fieldset[data-reveal]) shows
  // it under its heading: "Ennustit: …", then "tee vielä mittaukset" until the experiment's measurements are in, then
  // whether they supported it, in the same words as Palaa ennusteisiisi. Without a prediction: a link to make it.
  // Nothing new is stored; the box reads the answers the page already keeps.
  const predAt = {};
  document.querySelectorAll('fieldset.choice[data-reveal]').forEach((fs) => { (predAt[fs.dataset.reveal] = predAt[fs.dataset.reveal] || []).push(fs); });
  Object.keys(predAt).forEach((expId) => {
    const exp = document.getElementById(expId), h = exp && exp.querySelector(':scope > h3');
    if (!exp) return;
    const box = document.createElement('div'); box.className = 'exp-pred';
    if (h) h.after(box); else exp.prepend(box);      // an optional experiment has no heading of its own (its box's summary names it)
    const fill = () => {
      box.innerHTML = '';
      predAt[expId].forEach((fs) => {
        const act = fs.closest('.activity'), saved = act && store.get(act.id), p = document.createElement('p');
        const name = act && act.querySelector(':scope > h3');      // "Ennuste 2: kun pito pettää", when two predictions wait for one experiment
        if (name && predAt[expId].length > 1) { const n = document.createElement('span'); n.className = 'exp-pred-name'; n.textContent = name.textContent.trim(); box.appendChild(n); }
        if (saved) {
          const ok = fs.querySelectorAll('input[type=radio]')[saved.choice]?.dataset.correct === '1', revealed = fs.dataset.state !== undefined;
          p.innerHTML = msg('reflect_you_predicted', { text: saved.html || saved.text }) + (revealed ? ` — ${ok ? msg('reflect_supported') : msg('reflect_not_supported')}` : msg('reflect_measure_first'));
        } else if (act) p.innerHTML = msg('reflect_not_answered', { href: '#' + act.id });
        box.appendChild(p);
      });
      if (window.flMath) window.flMath(box);
    };
    fill(); bus.addEventListener('fl:answered', fill); bus.addEventListener('fl:measured', fill);
  });

  // 6. reflection: the student's own predictions beside the evidence
  document.querySelectorAll('.reflect').forEach((r) => {
    const ids = JSON.parse(r.dataset.predictions), list = r.querySelector('.my-predictions');
    const fill = () => {
      list.innerHTML = '';
      ids.forEach((pid) => {
        const act = document.getElementById(pid), fs = act && act.querySelector('fieldset.choice');
        const pf = act && act.querySelector('form.exp-predict');        // an experiment's numeric prediction (3d), listed by the experiment's id
        const legend = pf ? (pf.querySelector('.exp-predict-q p') || pf.querySelector('.exp-predict-q')).innerHTML : fs ? asHtml(fs.querySelector('legend')) : pid;
        const saved = pf ? (pf.dataset.committed ? {} : null) : store.get(pid);
        const li = document.createElement('li');
        const q = document.createElement('p'); q.className = 'rq'; q.innerHTML = legend; li.appendChild(q);
        const a = document.createElement('p');
        if (pf && saved) {
          const res = act.querySelector('.exp-predict-result'), u = pf.querySelector('.unit');
          if (res && !res.hidden) a.innerHTML = res.innerHTML;
          else { a.innerHTML = msg('reflect_you_predicted', { text: pf.querySelector('input').value + (u ? ' ' + u.textContent : '') }) + msg('reflect_measure_first'); }
        } else if (saved && fs) {
          const ok = fs.querySelectorAll('input[type=radio]')[saved.choice]?.dataset.correct === '1';
          const revealed = fs.dataset.state !== undefined;
          a.innerHTML = msg('reflect_you_predicted', { text: saved.html || saved.text }) + (saved.why ? ` <em>(${saved.why})</em>` : '') +
            (revealed ? ` — ${ok ? msg('reflect_supported') : msg('reflect_not_supported')}` : msg('reflect_measure_first'));
        } else { a.innerHTML = msg('reflect_not_answered', { href: '#' + pid }); }
        li.appendChild(a); list.appendChild(li);
        if (pf) typeset(li);   // its box may still be closed and its formulas untypeset
      });
    };
    fill(); bus.addEventListener('fl:answered', fill); bus.addEventListener('fl:measured', fill);
    const ta = r.querySelector('textarea'), id = r.closest('.activity').id;
    const saved = store.get(id); if (saved && saved.text) ta.value = saved.text;
    ta.addEventListener('input', () => { const s = store.get(id) || {}; s.text = ta.value; store.set(id, s); });
    // "Haluatko muuttaa ennustettasi?" kept with the text (teacher 2026-11-06 evening: every answer stays on the device)
    const rev = [...r.querySelectorAll('.revise input[type=radio]')];
    if (saved && saved.revise) { const x = rev.find((i) => i.value === saved.revise); if (x) x.checked = true; }
    rev.forEach((i) => i.addEventListener('change', () => { const s = store.get(id) || {}; s.revise = i.value; store.set(id, s); }));
  });

  // 9. Tutki: a second task in view beside a tall simulation
  const more = document.querySelector('#tutki details[data-fold="tutki-more"]');
  const lab = more && more.closest('.lab'), side = lab && lab.querySelector('.lab-side'), main = lab && lab.querySelector('.lab-main');
  let promoted = false;
  const promote = () => {
    if (promoted || !side || !more.isConnected || getComputedStyle(lab).getPropertyValue('--wide').trim() !== '1') return;
    if (side.getBoundingClientRect().height <= main.getBoundingClientRect().height + 8) return;
    const body = more.querySelector(':scope > .fold-body'), first = body && [...body.children].find((c) => !c.matches('details.opt'));   // never an optional investigation (teacher 2026-11-13: it stays inside Lisää tutkittavaa)
    if (!first) return;
    promoted = true;
    more.before(first);
    if (window.flMath) window.flMath(first);   // its formulas were waiting for the box to open (lesson.html)
    if (window.flFitMath) window.flFitMath();
    const left = body.children.length, c = more.querySelector('.more-count');
    if (!left) more.remove();
    else if (c) c.textContent = (left === 1 ? c.dataset.one : c.dataset.many).replace('{{n}}', left);
  };
  if (more) {
    if (document.readyState === 'complete') setTimeout(promote, 300); else window.addEventListener('load', () => setTimeout(promote, 300));
    setTimeout(promote, 1500);   // the simulation's canvas and the formulas may still be settling
    window.addEventListener('resize', promote);
  }

  // 8. self-assessment: a level a-d or x per task and per goal, with its history
  const SA_MAX = 50;
  const saKey = (ch) => 'ruukkilabra:itsearvio:' + ch;
  const saRead = (ch) => { try { const v = JSON.parse(localStorage.getItem(saKey(ch))); return v && v.v === 1 && v.items && typeof v.items === 'object' ? v : { v: 1, items: {} }; } catch (e) { return { v: 1, items: {} }; } };
  document.querySelectorAll('fieldset.sa-rate').forEach((fs) => {
    const ch = fs.dataset.chapter, id = fs.dataset.sa, desc = fs.querySelector('.sa-desc');
    const show = () => {
      const sel = fs.querySelector('input:checked');
      desc.textContent = sel ? sel.closest('label').querySelector('.sa-text').textContent : '';
      fs.dataset.level = sel ? sel.value : '';
      if (sel) desc.dataset.short = sel.closest('label').querySelector('.sa-short').textContent; else delete desc.dataset.short;   // the phone row has no names: the chosen one's name shows under it (work queue 40.4)
    };
    const it = saRead(ch).items[id];
    if (it && it.level) { const r = fs.querySelector(`input[value="${it.level}"]`); if (r) r.checked = true; }
    show();
    fs.addEventListener('change', () => {
      const sel = fs.querySelector('input:checked'); if (!sel) return;
      const all = saRead(ch), cur = all.items[id] || { level: null, history: [] };
      if (cur.level !== sel.value) {
        cur.level = sel.value; cur.history = (Array.isArray(cur.history) ? cur.history : []).concat([[sel.value, new Date().toISOString()]]).slice(-SA_MAX);
        all.items[id] = cur;
        try { localStorage.setItem(saKey(ch), JSON.stringify(all)); } catch (e) { /* private mode: the level stays on the page only */ }
      }
      show();
    });
  });
})();
