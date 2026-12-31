/* Lesson page behaviour. Everything runs in the browser and nothing is sent anywhere; the student's own answers are
   kept on this device only (part 1b, the solution editor's padstore.js), until the student downloads them (palautus.js).
   1. Answer check: compares the typed number with data-answer (±2 %, half a unit in the last digit data-step, or the
      wider data-tol; 2–5 % away is "Lähellä") and tells other parts of the attempt (event fl:attempt).
   1b. Answers kept on this device: a typed number, a true-or-false list, an ordering (window.flAnswers).
   2. Progress bar: the stage navigation marks the stage on screen and the stages whose answers are all given.
   3. Worked example in stages: reveals the solution one stage at a time.
   4. Print: opens every collapsed block and every hidden stage while printing.
   5. A link to something inside a closed box (the Ennusta box, a hint) opens the box, so the target shows.
   5b. Exercise head: Vastaus and Näytä ratkaisu as buttons beside the Ydintehtävä tag (the boxes open in place).
   6. Solution editor: "Kirjoita ratkaisu" under every exercise opens Abitti's own editor (Digabi rich-text-editor) and
      "Kopioi ratkaisu" copies the solution for L'Math or Abitti. The editor is loaded on the first click only.
   7. Enlarge a figure (teacher 2026-11-03): a click on a figure or a photo, or its "Suurenna kuva" button, shows it
      larger in a dialog, never over the image's own pixels nor about 90 % of the window (sim-embed.js enlarges a simulation).
   8. Try first (teacher 2026-11-03): Vastaus, Näytä ratkaisu and a model answer open only after the student's own
      attempt (one Tarkista, or a solution written in the editor); ?ratkaisut=1 opens them all for the teacher.
   Its messages come from the page's #fl-strings block (lang/<lang>.json "js", written in by build.py). */
(() => {
  const L10N = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent); } catch (e) { return {}; } })();
  const msg = (k, v) => { const s = (L10N.js || {})[k]; return typeof s === 'string' ? s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m)) : k; };   // lang/<lang>.json "js"
  // A real attempt (teacher 2026-11-03, "opiskelija yrittää ensin itse"): Tarkista with a number, Vastaa with a choice,
  // or a solution written in the editor (part 6). It opens what part 8 keeps locked; other scripts may listen too (the progress bar).
  // detail: id (the task: exercise li, activity or Sovella task), kind check | choice | done, state ok | close | no | done.
  const taskId = (el) => (el.closest('#exercises li[id], section.practice-task[id], .activity[id]') || {}).id || '';
  // Since work queue 11b PR 3 (the FY9 coach's evidence log, valmentaja.js) the detail may carry more, the old fields unchanged:
  // first (the first attempt at this control on this page), choice (the option picked, its index) and mistake (the index of the
  // matched common mistake, filled in by inquiry.js a moment later, so a listener reads it after a tick). The same object is kept on the element (flLast).
  const attempt = (el, kind, state, extra) => { const detail = Object.assign({ id: taskId(el), kind, state }, extra || {}); el.flLast = detail; el.dispatchEvent(new CustomEvent('fl:attempt', { bubbles: true, detail })); };
  window.flAttempt = attempt;
  // A task answered by checking (teacher 2026-11-07, "Tee molemmat"): every Tarkista number and every Vastaa choice of
  // the task checked once, right or wrong, counts it done on the module page's counter (tehty.js), beside a saved
  // solution. Kept on this device only: ruukkilabra:tarkistettu {taskId: {parts: [part numbers], of: n, done: ISO}}.
  const PARTS = 'form.check, fieldset.choice, fieldset.tf, fieldset.order', CHECKED = 'ruukkilabra:tarkistettu';
  document.addEventListener('fl:attempt', (e) => {
    const d = e.detail || {}, task = d.id && document.getElementById(d.id), part = e.target && e.target.closest && e.target.closest(PARTS);
    if (!task || !part || part.classList.contains('long-check') || (d.kind !== 'check' && d.kind !== 'choice')) return;   // a long task's number field (work queue 26a) is feedback only: it never counts the task done
    const all = [...task.querySelectorAll(PARTS)], k = all.indexOf(part);
    if (k < 0) return;
    try {
      const m = JSON.parse(localStorage.getItem(CHECKED) || '{}') || {}, r = m[d.id] || { parts: [] };
      if (!r.parts.includes(k)) r.parts.push(k);
      r.of = all.length;
      if (!r.done && r.parts.length >= r.of) r.done = new Date().toISOString();
      m[d.id] = r; localStorage.setItem(CHECKED, JSON.stringify(m));
    } catch (err) { /* no storage here */ }
  });
  // Where the exercises stand (teacher 2026-11-10, work queue E "opiskelijan etenemisen selkeys"): Tehtävät opens with
  // each level's heading says how many of its tasks are done ("3/8 tehty"), so the 21 tasks behind three closed levels
  // show their state before a level is opened (the line "Ydintehtävät 2/4 tehty" over them was removed, teacher 2026-11-13). A task counts as on the module page (tehty.js): every
  // Tarkista and Vastaa of it checked once (ruukkilabra:tarkistettu, above), or a solution saved in its editor
  // (ruukkilabra:ratkaistu, padstore.js). Read only; nothing new is stored. A chapter with assigned tasks keeps its own
  // line "3/5 annettua tehtävää tehty" (tehty.js).
  (() => {
    const box = document.querySelector('#exercises .act-exercises'); if (!box) return;
    const levels = [...box.querySelectorAll('details.level')]; if (!levels.length) return;
    const map = (k) => { try { return JSON.parse(localStorage.getItem(k) || '{}') || {}; } catch (e) { return {}; } };
    const marks = levels.map((d) => { const m = document.createElement('span'); m.className = 'level-done'; m.hidden = true; d.querySelector('summary').append(' ', m); return m; });
    const draw = () => {
      const checked = map(CHECKED), saved = map('ruukkilabra:ratkaistu'), brought = (map('ruukkilabra:tuotu').done || {});   // brought: done on another device (edistyminen.js)
      const done = (li) => !!(checked[li.id] && checked[li.id].done) || typeof saved[li.id] === 'string' || typeof brought[li.id] === 'string';
      levels.forEach((d, k) => { const all = [...d.querySelectorAll('ol > li[id]')], n = all.filter(done).length;
        marks[k].hidden = n === 0; marks[k].textContent = msg('ex_level_done', { n, total: all.length }); marks[k].classList.toggle('is-all', n === all.length && n > 0); });
    };
    draw();
    document.addEventListener('fl:attempt', () => setTimeout(draw, 0));
    document.addEventListener('fl:pad-change', () => setTimeout(draw, 0));
    window.addEventListener('storage', draw);
  })();
  // The answer check (the rule and the number reading are in virhe.js: window.flJudge, window.flParse; work queue 17e).
  // A multi-part task whose box checks one part (data-part, data-compare from scripts/subpart.py; work queue 29.9): the
  // feedback names the part that was accepted and sends the student to the model solution for the parts without a check.
  const partFeedback = (form) => {
    if (!form.dataset.part || !form.dataset.compare) return '';
    const cmp = form.dataset.compare.split(',').map((x) => x.split(':')), head = msg('correct_part', { part: form.dataset.part.toUpperCase() });
    if (cmp.length === 1) return head + ' ' + msg('compare_' + cmp[0][1], { part: cmp[0][0] });
    const l = cmp.map((x) => x[0]), list = l.length > 1 ? l.slice(0, -1).join(', ') + msg('list_and') + l[l.length - 1] : l[0];
    return head + ' ' + msg('compare_parts', { parts: list });
  };
  document.querySelectorAll('form.check').forEach((form) => {
    const input = form.querySelector('input'), out = form.querySelector('output');
    const ans = Number(form.dataset.answer), tol = Number(form.dataset.tol), step = Number(form.dataset.step) || 0, exact = form.dataset.exact === '1';
    form.hidden = false;   // a long task's field (class long-check, practice.py; work queue 26a) is hidden in the source: without this script there is no empty Tarkista
    let tries = 0;
    // Misconception hints (work queue 86.8, B 409): data-wrong from scripts/virhe_saannot.py; the texts are lang js `virhe_<id>_<1|2|3>`.
    // Without a text the general message stays (the engine is silent until the teacher approves the texts). Stage 1: the first
    // recognised wrong number (a question), stage 2: the next (more specific, names the solution below), stage 3: only when the
    // student opens the answer or the solution. Never a number. A task's own `mistakes` (inquiry.js) still wins.
    let wrong = []; try { wrong = JSON.parse(form.dataset.wrong || '[]'); } catch (e) { wrong = []; }
    const dHits = {}; let dLast = null;
    const hasText = (k) => typeof (L10N.js || {})[k] === 'string';
    const dBox = form.closest('#exercises li[id]');
    if (wrong.length && dBox) dBox.querySelectorAll(':scope > details.answer, :scope > details.solution').forEach((d) => d.addEventListener('toggle', () => {
      if (d.open && dLast && out.dataset.state === 'no' && hasText('virhe_' + dLast + '_3')) out.textContent = msg('virhe_' + dLast + '_3');
    }));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const j = window.flJudge(input.value, ans, tol, form.dataset.unit, step, exact);   // virhe.js: the one rule of the check, also used by the grading page (17e)
      if (!j) { out.textContent = msg('check_number'); out.dataset.state = 'hint'; return; }
      if (j.state === 'hint') { out.textContent = msg('check_unit_unknown'); out.dataset.state = 'hint'; return; }   // a unit virhe.js cannot read (88.1b): no attempt
      tries += 1;
      const { value: v, state, mistake } = j;
      let diag = null;
      if (state === 'ok') {
        out.textContent = partFeedback(form) || msg('correct'); form.classList.add('is-ok'); input.setAttribute('aria-invalid', 'false');
      } else if (state === 'close') {
        out.textContent = msg('check_near'); input.setAttribute('aria-invalid', 'false');
      } else {
        input.setAttribute('aria-invalid', 'true');   // mistake: says what to check, never that the numbers are right
        if (mistake) out.textContent = msg('check_mistake_' + mistake);
        else if (Math.abs(v) > 0 && ans !== 0 && (Math.abs(v / ans) > 900 || Math.abs(ans / v) > 900)) out.textContent = msg('check_magnitude');
        else out.textContent = tries >= 2 && !form.classList.contains('long-check') ? msg('check_give_up') : msg('check_retry');   // a long task's model answer opens by its own rule (part 8), so no promise of it
        if (!mistake && wrong.length && window.flDiagnose) {
          diag = window.flDiagnose(v, wrong, ans, tol, step);
          if (diag) {
            dHits[diag.id] = (dHits[diag.id] || 0) + 1; dLast = diag.id;
            const stage = Math.min(2, dHits[diag.id] - diag.need + 1), key = 'virhe_' + diag.id + '_' + stage;
            if (stage >= 1 && hasText(key)) out.textContent = msg(key);
          }
        }
      }
      out.dataset.state = state;
      attempt(form, 'check', state, Object.assign({ first: tries === 1 }, mistake ? { mistake } : {}, diag ? { diag: diag.id } : {}));   // mistake: a string for a general kind (virhe.js), an index for the task's own (inquiry.js)
    });
  });

  // 1b. The answers of the page's own controls kept on this device (teacher 2026-11-06 evening: "varmista vastausten
  // paikallinen säilyminen sivun päivityksessä"): a typed number (form.check), a true-or-false list and an ordering task
  // (inquiry.js 2b–2c) and the reflection's "revise" choice, in localStorage ruukkilabra:vastaukset:<page> as
  // { v: 1, items: { "<task id>:<kind><n>": value } }. A choice, a written explanation and a reflection keep their own
  // keys (inquiry.js store), the solution editor its IndexedDB (padstore.js). Restored before the other scripts wire the
  // controls; nothing is checked or revealed again, the values are only back where the student left them.
  const ANS_KEY = 'ruukkilabra:vastaukset:' + ((location.pathname.match(/(?:^|\/)((?:en|fi-easy|fr|sv)\/)?(?:ke\/)?([^/]+?)(?:\.html)?$/) || []).slice(1).join('').replace(/\/$/, '') || 'index');
  const ansRead = (key = ANS_KEY) => { try { const v = JSON.parse(localStorage.getItem(key)); return v && v.v === 1 && v.items && typeof v.items === 'object' ? v : { v: 1, items: {} }; } catch (e) { return { v: 1, items: {} }; } };
  const ANS_TASK = '#exercises li[id], .practice-task[id], .activity[id]';
  // a control's key: its task's id, its kind and its place among the same kind in that task ("fy3-1-L1-02:num0")
  const ansKey = (el, kind, sel) => { const host = el.closest(ANS_TASK); if (!host) return null; return host.id + ':' + kind + [...host.querySelectorAll(sel)].filter((x) => x.closest(ANS_TASK) === host).indexOf(el); };
  window.flAnswers = {
    key: ansKey,
    get(k) {
      if (!k) return undefined;
      const own = ansRead().items[k];
      if (own !== undefined || !/:num\d+$/.test(k)) return own;
      // a typed number with nothing in this language: the one typed in another language version (88.3; read only)
      const page = ANS_KEY.slice('ruukkilabra:vastaukset:'.length).replace(/^(en|fi-easy|fr|sv)\//, '');
      for (const pre of ['', 'en/', 'fi-easy/']) { const v = ansRead('ruukkilabra:vastaukset:' + pre + page).items[k]; if (v !== undefined) return v; }
      return undefined;
    },
    set(k, value) {
      if (!k) return;
      const all = ansRead();
      if (value === null || value === undefined || value === '') delete all.items[k]; else all.items[k] = value;
      try { localStorage.setItem(ANS_KEY, JSON.stringify(all)); } catch (e) { /* private mode, blocked storage: the answer stays on the page only */ }
    }
  };
  document.querySelectorAll('form.check').forEach((form) => {
    const input = form.querySelector('input'), k = ansKey(form, 'num', 'form.check');
    if (!input || !k) return;
    const saved = window.flAnswers.get(k);
    if (typeof saved === 'string' && !input.value) input.value = saved;
    input.addEventListener('input', () => window.flAnswers.set(k, input.value.trim() ? input.value : ''));
  });

  /* 2. The progress bar (teacher 2026-11-03): the stage navigation sticks under the top edge at every width.
     - The stage on screen is marked (aria-current), seen with an IntersectionObserver on a line at 35 % of the window;
       a tap pins its target until the reader scrolls on, so a short last section can still be marked. While the page
       is read aloud (readaloud.js, event fl:reading) the stage being read is marked instead.
     - A stage is marked done once every required answer in it is given: each choice committed with Vastaa, each number
       checked with Tarkista, each written explanation compared with the model answer. Optional tasks (details.opt) and
       the exercises that are not core tasks do not count. A stage with no required answer (Pohdinta,
       Teoriatiivistelmä) is done once the reader has scrolled to its end. The done stages are kept on this device in localStorage
       (key ruukkilabra:<page>), every access wrapped, and the page works without it.
     - On a narrow window the bar scrolls sideways inside itself and keeps the current stage in view.
     Without JavaScript the bar is a plain list of links. */
  const toc = document.querySelector('nav.toc');
  if (toc) {
    // A simulation's picture sticks under the bar on a phone (site.css .sim-stick, work queue 10 PR 4): the bar's height
    // as --toc-h, and class sim-fits on #sim only while the picture takes at most STICK_SHARE of the window under the
    // bar, so a tall picture (fy7-4) stays in the flow and never covers the controls (inquiry.SIM_STICK_SHARE).
    const stickSim = document.querySelector('.sim-stick #sim');
    if (stickSim && 'ResizeObserver' in window) {
      const STICK_SHARE = 0.45;
      const fit = () => {
        const bar = toc.getBoundingClientRect().height, box = stickSim.querySelector('#sim-root > .sim-canvas');
        const c = box && (box.querySelector('canvas') || box);   // the drawing itself: the sticky box's own padding must not tip it over
        document.documentElement.style.setProperty('--toc-h', bar + 'px');
        stickSim.classList.toggle('sim-fits', !!c && c.offsetHeight > 0 && c.offsetHeight <= STICK_SHARE * (window.innerHeight - bar));
      };
      const ro = new ResizeObserver(fit); ro.observe(toc); ro.observe(stickSim);
      window.addEventListener('resize', fit);
    }
    const links = [...toc.querySelectorAll('a[href^="#"]')];
    const pairs = links.map((a) => [a, document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))]).filter((p) => p[1]);
    const targets = pairs.map((p) => p[1]);
    let pinned = null, reading = null, current = null, onMark = null, panel = false, panelY = 0;   // panel: the reader is in the exercises' side panel (part 9), not in the lesson on the left
    // The bar on a phone (design audit 2026-11-10, step 2 of docs/audits/2026-11-10-vaiheiden-kayttoliittyma.md): under
    // 700 px only three of the seven chips fitted, with no sign that the bar scrolled. There the bar is now one button,
    // "3/7 Tutki", that opens the whole list with its ticks under the bar (site.css nav.toc.has-now); the thin line
    // under the bar is the share of done stages (--p). The one button goes up to 1023 px (B 740: between 700 and 1023 px
    // the last chips went under Kuuntele); from 1024 px the chips show. Without JavaScript the
    // bar stays the list of links that scrolls sideways.
    let now = null;
    if (pairs.length >= 3) {
      now = document.createElement('button'); now.type = 'button'; now.className = 'toc-now'; now.setAttribute('aria-expanded', 'false');
      now.innerHTML = '<span class="visually-hidden"></span><span class="toc-now-n"></span><span class="toc-now-l"></span>';
      now.firstChild.textContent = msg('toc_stage') + ' ';
      toc.insertBefore(now, toc.firstChild); toc.classList.add('has-now');
      const open = (on) => { toc.classList.toggle('is-open', on); now.setAttribute('aria-expanded', String(on)); };
      now.addEventListener('click', () => open(!toc.classList.contains('is-open')));
      toc.addEventListener('click', (e) => { if (e.target.closest('a[href^="#"]')) open(false); });
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && toc.classList.contains('is-open')) { open(false); now.focus(); } });
      document.addEventListener('click', (e) => { if (!toc.contains(e.target)) open(false); });
    }
    const showNow = (a) => {
      if (!now || !a) return;
      const k = pairs.findIndex((p) => p[0] === a);
      now.querySelector('.toc-now-n').textContent = (k + 1) + '/' + pairs.length;
      now.querySelector('.toc-now-l').textContent = ((a.querySelector('.toc-label') || a).textContent || '').replace(/\s*\(.*\)\s*$/, '').trim();
    };
    // No "Seuraavaksi" link between the stages (teacher 2026-11-12: the next stage begins right under it, so the link
    // only scrolled one row; it stood here from 2026-11-10). The stage bar and the stage's own heading mark the change.
    const keepInView = (a) => {
      if (toc.scrollWidth <= toc.clientWidth + 1 || getComputedStyle(toc).flexDirection === 'column') return;
      const tools = toc.querySelector('.toc-tools'), right = toc.clientWidth - (tools ? tools.offsetWidth : 0);
      const l = a.offsetLeft - toc.scrollLeft, r = l + a.offsetWidth;
      if (l < 8) toc.scrollTo({ left: Math.max(0, a.offsetLeft - 16) });
      else if (r > right - 8) toc.scrollTo({ left: a.offsetLeft + a.offsetWidth - right + 16 });
    };
    const mark = (id) => {
      if (!id || id === current) return;
      current = id;
      if (onMark) onMark(id);
      links.forEach((a) => {
        const on = a.getAttribute('href') === '#' + id;
        if (on) { a.setAttribute('aria-current', 'step'); keepInView(a); showNow(a); } else a.removeAttribute('aria-current');
      });
    };
    const inView = new Set();
    const update = () => {
      if (reading) return mark(reading);
      if (pinned) return mark(pinned);
      let last = null;
      const side = document.documentElement.classList.contains('tasks-split');   // the exercises in their side panel (part 9) are always on screen
      if (!side) panel = false;
      else if (panel && targets.some((t) => t.id === 'exercises')) return mark('exercises');   // the reader works in the panel: Tehtävät is the stage (stage bar fix 2026-12-05)
      const live = side ? targets.filter((t) => t.id !== 'exercises') : targets;
      if ([...inView].some((t) => live.includes(t))) live.forEach((t) => { if (inView.has(t)) last = t; });    // a sub-section (Exit ticket) wins over its stage
      else {
        const line = window.innerHeight * 0.35;
        live.forEach((t) => { if (t.getBoundingClientRect().top <= line) last = t; });
        if (!last) last = live[0];
      }
      if (last) mark(last.id);
    };
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((es) => { es.forEach((e) => { if (e.isIntersecting) inView.add(e.target); else inView.delete(e.target); }); update(); },
        { rootMargin: '-35% 0px -64% 0px' });
      targets.forEach((t) => io.observe(t));
    }
    let ticking = false;     // the gaps between sections and old browsers: the last section whose top passed the line
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { ticking = false; if (!inView.size || document.documentElement.classList.contains('tasks-split')) update(); }); } }, { passive: true });
    // beside the panel the page's own scroll means the reader is back in the lesson; the panel's scroll or focus means Tehtävät
    window.addEventListener('scroll', () => { if (panel && Math.abs(window.scrollY - panelY) > 4) { panel = false; update(); } }, { passive: true });   // a scroll event that moves the page; opening the panel fires some that do not
    const exPanel = document.getElementById('exercises');
    if (exPanel) {
      const inPanel = () => { if (document.documentElement.classList.contains('tasks-split') && !panel) { panel = true; panelY = window.scrollY; update(); } };
      exPanel.addEventListener('scroll', inPanel, { passive: true }); exPanel.addEventListener('focusin', inPanel);
    }
    const reView = () => { const a = links.find((x) => x.hasAttribute('aria-current')); if (a) keepInView(a); };
    window.addEventListener('resize', reView);
    // the Kuuntele tools (readaloud.js) appear in the bar only once a voice is found, after the stage may be marked
    if ('MutationObserver' in window) new MutationObserver(reView).observe(toc, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] });
    links.forEach((a) => a.addEventListener('click', () => {
      const id = a.getAttribute('href').slice(1);
      pinned = id; mark(pinned);
      // the click on Tehtävät beside the panel scrolls only the panel: no page scroll follows, so the mark is re-read when the pin ends
      setTimeout(() => { if (id === 'exercises' && document.documentElement.classList.contains('tasks-split')) { panel = true; panelY = window.scrollY; } }, 0);
      setTimeout(() => { pinned = null; update(); }, 900);
    }));
    document.addEventListener('fl:reading', (e) => { reading = (e.detail && e.detail.id) || null; if (reading) mark(reading); else update(); });
    window.flStageOf = (el) => { let id = null; pairs.forEach(([, t]) => { if (t.contains(el)) id = t.id; }); return id; };
    update();

    // done stages
    const page = (location.pathname.match(/(?:^|\/)((?:en|fi-easy|fr|sv)\/)?(?:ke\/)?([^/]+?)(?:\.html)?$/) || []).slice(1).join('').replace(/\/$/, '') || 'index';
    const KEY = 'ruukkilabra:' + page;
    let saved = { done: [], answered: [] };
    try { const v = JSON.parse(localStorage.getItem(KEY)); if (v && Array.isArray(v.done)) saved = { done: v.done, answered: Array.isArray(v.answered) ? v.answered : [] }; } catch (e) { /* no storage */ }
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) { /* private mode, blocked storage */ } };
    const REQUIRED = 'fieldset.choice, form.check:not(.long-check), .explain .show-model';
    const required = (sec) => [...sec.querySelectorAll(REQUIRED)].filter((u) => !u.closest('details.opt, #exercises li:not(.core), [hidden]:not(.show-model)'));
    const answered = (u) => (u.dataset.flTried ? true : u.matches('fieldset') ? !!u.dataset.committed
      : u.matches('form') ? /^(ok|no|close)$/.test((u.querySelector('output') || {}).dataset?.state || '') : u.hidden);
    const unitKey = (u) => { const host = u.closest('[id]'); const all = [...host.querySelectorAll(REQUIRED)]; return host.id + ':' + all.indexOf(u); };
    const stages = pairs.filter(([, t]) => t.matches('section.stage')).map(([a, t]) => ({ a, t, units: required(t) }));
    // Jatka (design audit 2026-11-10, P0-3; templates/jatka.js): the number of stages is kept beside the done ones, and
    // the chapter opened last with the stage on screen in ruukkilabra:viimeisin { pre, file, title, num ("FY5 · Luku 4"), stage, label,
    // n, of, t }, so that the module page and the front page can say where to go on. This browser only, nothing sent.
    if (stages.length) {
      saved.of = stages.length;
      const pre = (location.pathname.match(/(?:^|\/)((?:en|fi-easy|fr|sv)\/)(?:ke\/)?[^/]*$/) || [])[1] || '';   // chemistry pages are one folder deeper (ke/)
      const file = location.pathname.split('/').pop().replace(/^([\w-]+)$/, '$1.html');   // an address without .html (72.1) is the same page
      const LAST_KEY = /^ke\d/.test(file) ? 'ruukkilabra:viimeisin-ke' : 'ruukkilabra:viimeisin';   // chemistry keeps its own (121.10)
      const h1 = document.querySelector('main h1'), num = document.querySelector('.crumbs .ch-menu > summary .t');
      const mod = ((toc.querySelector('.toc-head span') || {}).textContent || '').trim();
      // the title as text with its formulas as $TeX$ (KaTeX's text also holds its MathML and annotation: the formula three times)
      const titleTex = () => {
        if (!h1) return document.title;
        const c = h1.cloneNode(true);
        c.querySelectorAll('.katex').forEach((k) => { const a = k.querySelector('annotation'); k.replaceWith(a ? '$' + a.textContent.trim() + '$' : (k.querySelector('.katex-html') || k).textContent); });
        return c.textContent.replace(/\s+/g, ' ').trim();
      };
      const visit = (id) => {
        const k = stages.findIndex((s) => s.t.id === id || s.t.contains(document.getElementById(id)));
        if (k < 0 || !/\.html$/.test(file)) return;
        const label = ((stages[k].a.querySelector('.toc-label') || {}).textContent || '').trim();
        try { localStorage.setItem(LAST_KEY, JSON.stringify({ pre, file, title: titleTex(),
          num: [mod, num ? (num.firstChild.textContent || '').trim() : ''].filter(Boolean).join(' · '), stage: stages[k].t.id, label, n: k + 1, of: stages.length, t: Date.now() })); } catch (e) { /* no storage */ }
      };
      onMark = visit; if (current) visit(current);
    }
    const DONE = msg('stage_done');
    // (no reminder row after Ennusta, teacher 2026-11-13: "turha nappi"; the prediction box itself stays)
    const show = (s) => {
      if (s.a.classList.contains('is-done')) return;
      s.a.classList.add('is-done');
      toc.style.setProperty('--p', String(toc.querySelectorAll('a.is-done').length / Math.max(1, stages.length)));
      const sr = document.createElement('span'); sr.className = 'visually-hidden'; sr.textContent = ' (' + DONE + ')'; s.a.append(sr);
    };
    // a stage with no required answer is done when its end has been on screen (scrolled to, not jumped over) and has then passed the 35 % line of the window, or at the page's end; not as soon as its end enters the window
    const reached = new Set();
    const inside = (r) => r.height > 0 && r.bottom >= 0 && r.bottom <= window.innerHeight;
    const passed = (r) => r.height > 0 && (r.bottom <= window.innerHeight * 0.35 ||
      (r.bottom <= window.innerHeight && window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2));
    const check = (scrolled) => {
      let changed = false;
      stages.forEach((s) => {
        s.units.forEach((u) => { const k = unitKey(u); if (answered(u) && !saved.answered.includes(k)) { saved.answered.push(k); changed = true; } });
        const done = s.units.length ? s.units.every((u) => saved.answered.includes(unitKey(u)))
          : scrolled === true && (() => { const r = s.t.getBoundingClientRect(); if (inside(r)) reached.add(s.t.id); return reached.has(s.t.id) && passed(r); })();
        if (done && !saved.done.includes(s.t.id)) { saved.done.push(s.t.id); changed = true; }
        if (saved.done.includes(s.t.id)) show(s);
      });
      if (changed) save();
    };
    if (stages.length) {
      const later = () => setTimeout(check, 0);       // after the page's own handlers (inquiry.js) have run
      document.addEventListener('click', later); document.addEventListener('submit', later);
      document.addEventListener('fl:attempt', (e) => {   // a real attempt reported by the page's scripts ({id, kind, state})
        const el = e.detail && e.detail.id ? document.getElementById(e.detail.id) : null;
        if (el) (el.matches(REQUIRED) ? [el] : [...el.querySelectorAll(REQUIRED)]).forEach((u) => { u.dataset.flTried = '1'; });
        later();
      });
      let read = 0;
      window.addEventListener('scroll', () => { if (!read) read = setTimeout(() => { read = 0; check(true); }, 250); }, { passive: true });
      if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', later); else later();
    }
  }

  // Worked example in stages: stage 1 is shown, "Näytä seuraava vaihe" reveals one more, "Näytä kaikki" the rest.
  document.querySelectorAll('.worked').forEach((w) => {
    const steps = [...w.querySelectorAll('.step')];
    const next = w.querySelector('.next-step'), all = w.querySelector('.all-steps');
    let shown = 1;
    const show = () => {
      steps.forEach((s, i) => { s.hidden = i >= shown; });
      const done = shown >= steps.length;
      next.hidden = done; all.hidden = done;
    };
    w.classList.add('js');
    next.addEventListener('click', () => { shown += 1; show(); steps[shown - 1].focus?.(); });
    all.addEventListener('click', () => { shown = steps.length; show(); });
    steps.forEach((s) => s.setAttribute('tabindex', '-1'));
    show();
  });

  const openTo = (id) => {
    const t = id && document.getElementById(id);
    for (let d = t && t.closest('details:not([open])'); d; d = d.parentElement && d.parentElement.closest('details:not([open])')) d.open = true;
  };
  const hashId = (h) => { try { return decodeURIComponent(h.slice(1)); } catch (e) { return ''; } };
  document.addEventListener('click', (e) => { const a = e.target.closest && e.target.closest('a[href^="#"]'); if (a) openTo(hashId(a.getAttribute('href'))); });
  window.addEventListener('hashchange', () => openTo(hashId(location.hash)));
  if (location.hash) openTo(hashId(location.hash));

  // 5b. Exercise head row (teacher 2026-11-01): "Vastaus" and "Näytä ratkaisu" sit beside the Ydintehtävä tag at the
  // top of the exercise, as buttons; what they open stays where it is, after the answer box and the editor. Without
  // scripts the boxes keep their own summaries (site.css hides them only under li.ex-js).
  document.querySelectorAll('#exercises li[id]').forEach((li) => {
    const boxes = [...li.querySelectorAll(':scope > details.answer, :scope > details.solution')];
    if (!boxes.length || !li.querySelector(':scope > .task')) return;
    const head = document.createElement('div'); head.className = 'ex-head';
    const num = li.querySelector(':scope > .ex-num'); if (num) head.append(num);   // the running number "6-3" first (build.py number_label)
    li.querySelectorAll(':scope > .ex-core').forEach((tag) => head.append(tag));   // Annettu (an assigned task, tehty.js), Ydintehtävä, Syventävä
    // U2 (teacher 2026-11-14, work queue 11): the number and the marks stay on top; the things the student opens
    // (Vihjeet, Vastaus, Näytä ratkaisu, the lock) go below a rule at the end of the card, after the answer controls.
    const foot = document.createElement('div'); foot.className = 'ex-foot';
    const hints = li.querySelector(':scope > .hints'); if (hints) foot.append(hints);
    boxes.forEach((d, i) => {
      d.id = d.id || `${li.id}-${d.classList.contains('answer') ? 'answer' : 'solution'}`;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'ex-toggle';
      b.textContent = d.querySelector(':scope > summary').textContent; b.setAttribute('aria-controls', d.id);
      const sync = () => b.setAttribute('aria-expanded', String(d.open));
      b.addEventListener('click', () => { d.open = !d.open; });
      d.addEventListener('toggle', sync); sync();
      foot.append(b);
    });
    boxes[0].before(foot);
    li.prepend(head); li.classList.add('ex-js');
  });

  // Work queue 40.1 (teacher 2026-11-29): a task's hints sit behind one light-bulb button with a dot per hint, and each
  // press opens the next hint in order (this replaces "every hint in view", teacher 2026-11-04). The boxes stay
  // details.hint: valmentaja.js counts their toggle, koetila.js drops them, and without this script they are the rows
  // they were. An open hint keeps its summary, which names it and closes it; the button is named by the hint it opens.
  const ICON = (d) => `<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="${d}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  const BULB = ICON('M9.5 19h5M10.5 21.5h3M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z');
  const PENCIL = ICON('M4 20l1.2-4.4L16.5 4.3l3.2 3.2L8.4 18.8 4 20zM14.2 6.6l3.2 3.2');
  document.querySelectorAll('.hints').forEach((box) => {
    const hs = [...box.querySelectorAll(':scope > details.hint')];
    if (!hs.length) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'hint-next';
    b.innerHTML = BULB + '<span class="hint-dots" aria-hidden="true">' + hs.map(() => '<i></i>').join('') + '</span>';
    const dots = [...b.querySelectorAll('i')];
    const sync = () => {
      const next = hs.find((h) => !h.open);
      hs.forEach((h, i) => dots[i].classList.toggle('on', h.open));
      b.disabled = !next;
      const name = (next || hs[hs.length - 1]).querySelector(':scope > summary').textContent.trim();
      b.setAttribute('aria-label', name); b.title = name;
    };
    b.addEventListener('click', () => { const next = hs.find((h) => !h.open); if (next) next.open = true; });
    hs.forEach((h) => h.addEventListener('toggle', sync));
    box.classList.add('hints-step'); box.prepend(b); sync();
  });

  // 6. Solution editor (teacher 2026-11-01). Every exercise the build writes (build.py exercise_html: an <li id> with a
  // p.task, in #exercises) and every Sovella itsenäisesti task (practice.py: section.practice-task > .task-card) gets
  // the button, so every page, now and later, has it without a change to a lesson or task. The answer box, the
  // check, the answer, the model solution and the rubric are left as they are; the editor goes before them (in an
  // exercise before the answer box too: the student writes the solution first, then checks the number).
  // Phase 2 (teacher 2026-11-01): each solution is kept in this browser on this device, keyed by the task's id
  // (padstore.js, IndexedDB, loaded with the editor): saved a moment after each change, restored when the editor
  // opens, with export/import of a backup file and deletion. Nothing is sent anywhere.
  const PAD_TASKS = [   // [the task, its part the editor goes in, what it goes before]
    ['#exercises li[id]', (t) => t.querySelector(':scope > .task') && t, (box) => box.querySelector(':scope > form.check, :scope > .ex-foot, :scope > details.answer')],   // Kirjoita ratkaisu first, then the answer field and Tarkista (U2); the foot (Vihjeet, Vastaus, ...) after both
    ['section.practice-task[id]', (t) => t.querySelector(':scope > .task-card'), (box) => box.querySelector(':scope > details.reveal')],
    // an exam task and a review (FY9) task are their own card (practice.py exam_task); one with only choices gets none (teacher 2026-11-06, "lisää kaikkiin materiaaleihin")
    ['div.practice-task[id]', (t) => (!t.querySelector(':scope > ol.parts') || t.querySelector(':scope > ol.parts > li:not(:has(.choices))')) && t, (box) => box.querySelector(':scope > details.reveal')],
  ];
  const HERE = document.currentScript ? document.currentScript.src : location.href;
  const VENDOR = new URL('vendor/digabi/', HERE).href;
  let padLib = null;
  const load = (src, base = VENDOR) => new Promise((ok, fail) => { const s = document.createElement('script'); s.src = new URL(src, base).href; s.onload = ok; s.onerror = fail; document.head.appendChild(s); });
  const loadPad = () => padLib || (padLib = (() => {
    const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = VENDOR + 'mathquill.css'; document.head.appendChild(css);
    window.MathJax = { startup: { typeset: false }, options: { enableMenu: false }, svg: { fontCache: 'local' } };   // never touches the KaTeX page
    return Promise.all([load('tex-svg.js'), load('rich-text-editor-bundle.js'), load('padstore.js', HERE)]).then(() => window.MathJax.startup.promise);
  })().catch((e) => { padLib = null; throw e; }));
  // Abitti draws a formula on its server; here MathJax draws it into a self-contained SVG with the LaTeX in alt,
  // which the editor (and Abitti, on paste) reads back as an editable formula.
  const drawLatex = (img, latex) => {
    const svg = window.MathJax.tex2svg(latex, { display: false }).querySelector('svg');
    svg.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
    img.setAttribute('src', 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg.outerHTML))));
    img.setAttribute('alt', latex);
  };
  // The clipboard gets the editor's own HTML (text, line breaks, formulas as images with LaTeX in alt, pictures) and
  // a plain-text copy with each formula as \( LaTeX \), for a program that only takes text.
  const plainOf = (html) => {
    const d = document.createElement('div'); d.innerHTML = html;
    d.querySelectorAll('img').forEach((i) => i.replaceWith(i.alt && !/^data:image\/(png|jpe?g)/.test(i.src) ? `\\(${i.alt}\\)` : ''));
    d.querySelectorAll('br').forEach((b) => b.replaceWith('\n'));
    d.querySelectorAll('div,p').forEach((b) => b.prepend('\n'));
    return d.textContent.replace(/ /g, ' ').replace(/^\n+/, '').replace(/\n{3,}/g, '\n\n').trim();
  };
  const copyHtml = (html) => {
    const text = plainOf(html);
    const viaEvent = () => {   // the older route, for a browser without navigator.clipboard.write
      let done = false;
      const on = (e) => { e.preventDefault(); e.clipboardData.setData('text/html', html); e.clipboardData.setData('text/plain', text); done = true; };
      document.addEventListener('copy', on, { once: true });
      try { document.execCommand('copy'); } catch (e) { /* done stays false */ }
      document.removeEventListener('copy', on);
      return done ? Promise.resolve() : Promise.reject(new Error('copy'));
    };
    if (navigator.clipboard && window.ClipboardItem) {
      return navigator.clipboard.write([new ClipboardItem({ 'text/html': new Blob([html], { type: 'text/html' }), 'text/plain': new Blob([text], { type: 'text/plain' }) })]).catch(viaEvent);
    }
    return viaEvent();
  };
  // A pasted picture (teacher 2026-11-07, the size of the module's file): a small one is kept exactly as it was pasted
  // (never blurred, never compressed again). A big one is drawn once at most PASTE.side px on its long side (a
  // screenshot, a graph: PNG, sharp text) or, when PNG would be much larger (a photo, a photographed handwritten
  // solution), as JPEG at most PASTE.photo px. The aspect ratio stays; the editor and the file get only the result.
  const PASTE = { keep: 350000, side: 2000, photo: 1600, q: 0.8 };
  const fileUrl = (b) => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = () => no(r.error); r.readAsDataURL(b); });
  const pasteImage = async (file) => {
    let bmp = null;
    try { bmp = await createImageBitmap(file); } catch (e) { return fileUrl(file); }   // the browser cannot decode it: as it is (palautus.js checks it)
    try {
      const w0 = bmp.width, h0 = bmp.height, long = Math.max(w0, h0);
      if (!long || file.size <= PASTE.keep && long <= PASTE.side) return fileUrl(file);
      const draw = (side, white) => {
        const k = Math.min(1, side / long), c = document.createElement('canvas');
        c.width = Math.max(1, Math.round(w0 * k)); c.height = Math.max(1, Math.round(h0 * k));
        const g = c.getContext('2d'); g.imageSmoothingQuality = 'high';
        if (white) { g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); }   // JPEG has no transparency
        g.drawImage(bmp, 0, 0, c.width, c.height);
        return c;
      };
      const blob = (c, type, q) => new Promise((ok) => c.toBlob(ok, type, q));
      const png = await blob(draw(PASTE.side), 'image/png');
      const jpg = await blob(draw(PASTE.photo, true), 'image/jpeg', PASTE.q);
      let best = png && (!jpg || png.size <= Math.max(PASTE.keep, 1.5 * jpg.size)) ? png : jpg;
      if (!best || best.size >= file.size && long <= PASTE.side) best = file;   // nothing gained: the original
      return fileUrl(best);
    } finally { if (bmp.close) bmp.close(); }
  };
  // A pasted picture's size (teacher 2026-11-06, "haluan pienentää kuvaa"): a click on a picture (not a formula) in the
  // editor shows a bar under it, Pieni / Keskikoko / Iso (a quarter, half or all of the editor's width) and
  // Alkuperäinen, and a handle at its corner to drag any size. The size is the picture's width attribute in CSS
  // pixels (the vendored editor keeps it, vendor/digabi/README.md), never more than the picture's own pixels, so it is
  // saved with the solution and goes in the submission file (palautus.js dw). The picture's own pixels are kept.
  const imageSizer = (box, root) => {
    const ed = () => root.querySelector('.rich-text-editor');
    const bar = document.createElement('div'); bar.className = 'pad-img-bar'; bar.hidden = true;
    bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', msg('pad_img_size'));
    const handle = document.createElement('span'); handle.className = 'pad-img-handle'; handle.hidden = true; handle.title = msg('pad_img_drag');
    const SIZES = [['pad_img_small', 0.25], ['pad_img_medium', 0.5], ['pad_img_large', 1], ['pad_img_original', 0]];
    const btns = SIZES.map(([key, f]) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pad-btn'; b.textContent = msg(key); b.dataset.f = f; bar.append(b); return b; });
    box.append(bar, handle);
    let img = null;
    const room = () => { const e = ed(), cs = getComputedStyle(e); return Math.max(40, e.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)); };
    const fit = (w) => Math.round(Math.max(Math.min(40, img.naturalWidth), Math.min(w, img.naturalWidth || w, room())));
    const place = () => {
      if (!img || !img.isConnected) return hide();
      const b = box.getBoundingClientRect(), r = img.getBoundingClientRect();
      handle.style.left = (r.right - b.left - 13) + 'px'; handle.style.top = (r.bottom - b.top - 13) + 'px';
      bar.style.left = Math.max(0, Math.min(r.left - b.left, b.width - bar.offsetWidth)) + 'px'; bar.style.top = (r.bottom - b.top + 6) + 'px';
    };
    const hide = () => { if (img) img.classList.remove('pad-img-on'); img = null; bar.hidden = handle.hidden = true; };
    const show = (i) => { if (img && img !== i) img.classList.remove('pad-img-on'); img = i; i.classList.add('pad-img-on'); bar.hidden = handle.hidden = false; place(); };
    // the editor reads its content on an input event: its value, the autosave and its own undo then have the new size
    const commit = () => { const e = ed(); if (e) e.dispatchEvent(new Event('input', { bubbles: true })); place(); };
    const size = (w) => { if (w) img.setAttribute('width', String(fit(w))); else img.removeAttribute('width'); };
    root.addEventListener('click', (e) => {
      const i = e.target.closest && e.target.closest('.rich-text-editor img');
      if (i && !i.hasAttribute('data-math-image') && !/^data:image\/svg/.test(i.getAttribute('src') || '')) show(i); else hide();
    });
    root.addEventListener('input', () => { if (img) requestAnimationFrame(place); });
    root.addEventListener('keydown', (e) => { if (e.key === 'Escape') hide(); });
    document.addEventListener('pointerdown', (e) => { if (img && !box.contains(e.target)) hide(); });
    window.addEventListener('resize', () => { if (img) place(); });
    // the bar keeps the editor's focus (a blur would hide Abitti's toolbar and move the bar, as in part 10)
    bar.addEventListener('mousedown', (e) => e.preventDefault());
    btns.forEach((b) => b.addEventListener('click', () => { if (!img) return; size(Number(b.dataset.f) * room()); commit(); }));
    handle.addEventListener('pointerdown', (e) => {
      if (!img) return;
      e.preventDefault(); handle.setPointerCapture(e.pointerId);
      const x0 = e.clientX, w0 = img.getBoundingClientRect().width;
      const move = (m) => { size(w0 + m.clientX - x0); place(); };
      const up = () => { handle.removeEventListener('pointermove', move); handle.removeEventListener('pointerup', up); handle.removeEventListener('pointercancel', up); commit(); };
      handle.addEventListener('pointermove', move); handle.addEventListener('pointerup', up); handle.addEventListener('pointercancel', up);
    });
  };
  // The open editors by task id (to refresh them after an import or "Poista kaikki") and their pending saves.
  const editors = new Map();
  const saveError = (e) => msg({ quota: 'pad_save_quota', unavailable: 'pad_save_unavailable', corrupt: 'pad_save_corrupt' }[e && e.code] || 'pad_save_failed');
  const say = (el, text, state) => { el.textContent = text; if (state) el.dataset.state = state; else delete el.dataset.state; };
  const flushAll = () => Promise.all([...editors.values()].map((ed) => ed.flush()));
  const unsaved = () => [...editors.values()].some((ed) => ed.busy());
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') flushAll(); });
  window.addEventListener('pagehide', flushAll);
  window.addEventListener('beforeunload', (e) => { if (unsaved()) { flushAll(); e.preventDefault(); e.returnValue = ''; } });   // a change still on its way asks before leaving
  // for the submission trial (palautus.js, FY3-1 only): write every open editor now; rejects when a write failed
  window.flPads = { flush: () => flushAll().then(() => { if (unsaved()) { const e = new Error('unsaved'); e.code = 'unsaved'; throw e; } }), image: pasteImage };
  // "Tallennetut ratkaisut": a backup file of every saved solution, bringing one back, and deleting all (one panel
  // per open editor; all act on the whole store of this device).
  const backupPanel = (status) => {
    const d = document.createElement('details'); d.className = 'pad-saved';
    const sum = document.createElement('summary'); sum.textContent = msg('pad_saved_title');
    const row = document.createElement('div'); row.className = 'pad-tools';
    const mk = (key) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pad-btn'; b.textContent = msg(key); row.append(b); return b; };
    const exp = mk('pad_export'), imp = mk('pad_import'), del = mk('pad_delete_all');
    const file = document.createElement('input'); file.type = 'file'; file.accept = 'application/json,.json'; file.hidden = true;
    const note = document.createElement('p'); note.className = 'pad-note'; note.textContent = msg('pad_backup_note');
    d.append(sum, note, row, file);
    // on a module's pages (FY1-FY8) the backup is the module's work file (palautus.js flWork, teacher 2026-11-07: one
    // work per module, no second way of saving)
    exp.addEventListener('click', () => (window.flWork ? flushAll().then(() => window.flWork.save()).then((r) => say(status, msg('palautus_saved', { name: r.name, mb: r.mb }), 'ok'), (e) => say(status, e && e.user ? e.message : saveError(e), 'no')) : flushAll().then(() => window.flPadStore.backup()).then((text) => {
      const n = JSON.parse(text).solutions.length;
      const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'application/json' }));
      a.download = `ruukkilabra-ratkaisut-${new Date().toISOString().slice(0, 10)}.json`; document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      say(status, msg('pad_exported', { n }), 'ok');
    }, (e) => say(status, saveError(e), 'no'))));
    imp.addEventListener('click', () => file.click());
    file.addEventListener('change', () => {
      const f = file.files && file.files[0]; file.value = '';
      if (!f) return;
      if (window.flWork) {
        f.text().then((text) => window.flWork.open(text)).then((r) => {
          try { sessionStorage.setItem('ruukkilabra:avattu', r.n || r.m ? msg('palautus_opened', { n: r.n, m: r.m }) : msg('palautus_nothing')); } catch (e) { /* none */ }
          location.reload();
        }, (e) => say(status, e && e.user ? e.message : saveError(e), 'no'));
        return;
      }
      f.text().then((text) => window.flPadStore.restore(text)).then(({ restored }) => {
        restored.forEach((r) => { const ed = editors.get(r.id); if (ed) ed.set(r.html); });
        say(status, msg('pad_imported', { n: restored.length }), 'ok');
      }, (e) => say(status, e && e.code === 'format' ? msg('pad_import_failed') : saveError(e), 'no'));
    });
    del.addEventListener('click', () => {
      if (!window.confirm(msg('pad_delete_all_confirm'))) return;
      editors.forEach((ed) => ed.cancel());
      window.flPadStore.clear().then(() => { editors.forEach((ed) => ed.set('', true)); say(status, msg('pad_deleted_all'), 'ok'); },
        (e) => say(status, saveError(e), 'no'));
    });
    return d;
  };
  PAD_TASKS.forEach(([sel, partOf, beforeOf]) => document.querySelectorAll(sel).forEach((task) => {
    const li = partOf(task);
    if (!li) return;
    const id = task.id + '-pad';
    const open = document.createElement('button');
    open.type = 'button'; open.className = 'pad-open'; open.innerHTML = PENCIL;   // the pencil alone; its name is the text it had (work queue 40.1)
    open.setAttribute('aria-label', msg('pad_write')); open.title = msg('pad_write');
    open.setAttribute('aria-expanded', 'false'); open.setAttribute('aria-controls', id);
    const box = document.createElement('div'); box.className = 'pad'; box.id = id; box.hidden = true;
    const before = beforeOf(li);
    li.insertBefore(open, before);
    open.after(box);
    // "Kirjoita ratkaisu" and the number's answer box (input, unit, Tarkista) on one row (teacher 2026-11-06); the
    // editor, when open, takes a row of its own between them, and the row wraps on a narrow phone. Kopioi ratkaisu
    // and Poista ratkaisu sit beside Piilota editori while the editor is open (teacher 2026-11-06).
    {
      const row = document.createElement('div'); row.className = 'ex-row';
      li.insertBefore(row, open);
      const acts = [...li.querySelectorAll(':scope > fieldset .choice-actions')].pop();   // a task of choices, true/false or ordering: Kirjoita ratkaisu on the row of the last Vastaa, before it; the editor below the choices
      if (before && before.matches('form.check')) row.append(open, box, before);   // write first, then the field and Tarkista (teacher 2026-11-18)
      else { if (acts) acts.prepend(open); else row.append(open); row.append(box); }
    }
    // a written solution in the editor opens the task's answer (part 8; it replaced the tick "Olen tehnyt ratkaisun")
    let told = false;
    const wrote = (html) => {
      if (told || !html || !(plainOf(html) || /<img/i.test(html))) return;
      told = true; li.dispatchEvent(new CustomEvent('fl:written'));
    };
    let answer = { answerHtml: '' }, made = false;
    const status = document.createElement('p'); status.className = 'pad-status'; status.setAttribute('aria-live', 'polite');
    open.addEventListener('click', () => {
      const show = box.hidden;
      box.hidden = !show; open.setAttribute('aria-expanded', String(show)); open.setAttribute('aria-label', msg(show ? 'pad_hide' : 'pad_write')); open.title = msg(show ? 'pad_hide' : 'pad_write');
      const head = document.getElementById(id + '-tools'); if (head) head.hidden = !show;
      if (!show || made) { if (show) box.querySelector('.rich-text-editor')?.focus(); return; }
      made = true;
      box.append(status); status.textContent = msg('pad_loading');
      loadPad().then(() => window.flPadStore.get(task.id).then((html) => ({ html }), (e) => ({ html: '', error: e }))).then((saved) => {
        const label = document.createElement('span'); label.id = id + '-label'; label.hidden = true; label.textContent = msg('pad_label');
        const root = document.createElement('div'); root.className = 'pad-editor';
        const tools = document.createElement('div'); tools.className = 'pad-tools pad-head'; tools.id = id + '-tools';
        const copy = document.createElement('button'); copy.type = 'button'; copy.className = 'pad-copy'; copy.textContent = msg('pad_copy');
        const note = document.createElement('p'); note.className = 'pad-note'; note.textContent = msg('pad_note');
        const del = document.createElement('button'); del.type = 'button'; del.className = 'pad-btn pad-delete'; del.textContent = msg('pad_delete');
        const saveState = document.createElement('p'); saveState.className = 'pad-save'; saveState.setAttribute('aria-live', 'polite');
        tools.append(copy, del, status);
        // "Tallennetut ratkaisut" beside the save state (teacher 2026-11-06)
        const saveRow = document.createElement('div'); saveRow.className = 'pad-saverow'; saveRow.append(saveState, backupPanel(status));
        box.replaceChildren(label, root, saveRow, note);
        // the tools beside the open button; in the large view (part 10) the editor stands alone, so they go in it
        if (open.nextElementSibling === box) open.after(tools); else box.prepend(tools);
        status.textContent = '';
        // autosave: a change marks the solution dirty and is written 0,8 s after the last keystroke; leaving the page
        // writes at once (flushAll). "Tallennettu" is shown only after the write has committed.
        let timer = 0, dirty = false, writing = null, last = saved.html, quiet = false;
        const flush = () => {
          clearTimeout(timer);
          if (!dirty) return writing || Promise.resolve();
          dirty = false; const html = answer.answerHtml || '';
          const w = (writing || Promise.resolve()).catch(() => {}).then(() => window.flPadStore.put(task.id, html, location.pathname.split('/').pop().replace(/^([\w-]+)$/, '$1.html')))
            .then(() => { last = html; if (!dirty) say(saveState, msg('pad_saved'), 'ok'); },
              (e) => { dirty = true; say(saveState, saveError(e), 'no'); })
            .finally(() => { if (writing === w) writing = null; });
          return (writing = w);
        };
        const changed = (a) => {
          answer = a; wrote(a.answerHtml);
          if (quiet || (a.answerHtml || '') === last && !dirty) return;   // the editor reporting the value it was given
          dirty = true; say(saveState, msg('pad_saving'));
          clearTimeout(timer); timer = setTimeout(flush, 800);
        };
        answer = { answerHtml: saved.html };
        const ref = window.makeRichText({ container: root, language: 'FI', onLatexUpdate: drawLatex, onValueChange: changed, initialValue: saved.html, getPasteSource: pasteImage,
          textAreaProps: { ariaLabelledBy: label.id, lang: document.documentElement.lang } });
        imageSizer(box, root);
        if (saved.error) say(saveState, saveError(saved.error), 'no');
        else if (saved.html) { say(saveState, msg('pad_restored'), 'ok'); wrote(saved.html); }
        editors.set(task.id, {
          flush, busy: () => dirty || !!writing,
          cancel: () => { clearTimeout(timer); dirty = false; },
          // set the editor's content from outside (import, delete): stored already, so it is not saved again
          set: (html, gone) => { quiet = true; last = html; answer = { answerHtml: html }; try { ref.current && ref.current.setValue(html); } finally { setTimeout(() => { quiet = false; }, 0); }
            say(saveState, gone ? '' : msg('pad_restored'), gone ? null : 'ok'); },
        });
        del.addEventListener('click', () => {
          if (!window.confirm(msg('pad_delete_confirm'))) return;
          editors.get(task.id).cancel();
          window.flPadStore.remove(task.id).then(() => { editors.get(task.id).set('', true); say(status, msg('pad_deleted'), 'ok'); },
            (e) => say(status, saveError(e), 'no'));
        });
        copy.addEventListener('click', () => {
          if (!answer.answerHtml) { status.textContent = msg('pad_empty'); status.dataset.state = 'hint'; return; }
          copyHtml(answer.answerHtml).then(() => { status.textContent = msg('pad_copied'); status.dataset.state = 'ok'; },
            () => { status.textContent = msg('pad_copy_failed'); status.dataset.state = 'no'; });
        });
        setTimeout(() => root.querySelector('.rich-text-editor')?.focus(), 0);
      }, () => { made = false; status.textContent = msg('pad_failed'); status.dataset.state = 'no'; });
    });
  }));

  // 7. Enlarge a figure (teacher 2026-11-03, "kuvat aukeaa klikkaamalla isoksi, ei kuitenkaan liian isoksi"). Every
  // figure (svg role="img") and every photo or screenshot (figure > img) in the page opens larger in a modal dialog:
  // as large as fits in about 92 % of the window, but a photo never over its own pixels and a drawing never over
  // 1,6 times its drawn size (at most 1200 px). On a phone, where the window is no wider than the figure already is,
  // it opens 1,6 times larger in a box that scrolls. A button (shown on hover and keyboard focus) gives the same to
  // the keyboard; Esc, the close button or a click closes it, and the focus returns to where it was. Figures inside
  // controls, the simulation and the interactive course components are left as they are.
  const ZOOM_SKIP = '#sim, .fx, button, a, label, summary, [contenteditable], .pad, .zoom-dlg, [data-nozoom]';
  const zoomable = (el) => el && el.matches('main svg[role="img"], main figure > img') && !el.parentElement.closest(ZOOM_SKIP + ', svg');
  const ZOOM_ICON = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  let zdlg = null, zstage = null, zcap = null, zfrom = null;
  const zoomDialog = () => {
    if (zdlg) return zdlg;
    zdlg = document.createElement('dialog'); zdlg.className = 'zoom-dlg'; zdlg.setAttribute('aria-label', msg('zoom_dialog'));
    zdlg.innerHTML = '<button type="button" class="zoom-close"><span aria-hidden="true">×</span> </button><div class="zoom-stage"></div><div class="zoom-cap"></div>';
    const close = zdlg.querySelector('.zoom-close'); close.append(msg('zoom_close'));
    zstage = zdlg.querySelector('.zoom-stage'); zcap = zdlg.querySelector('.zoom-cap');
    close.addEventListener('click', () => zdlg.close());
    zdlg.addEventListener('click', (e) => { if (!zcap.contains(e.target) && !close.contains(e.target)) zdlg.close(); });   // a click on the picture or around it closes
    zdlg.addEventListener('close', () => {
      zstage.textContent = ''; zcap.textContent = ''; document.documentElement.classList.remove('zoom-open');
      if (zfrom && zfrom.isConnected) zfrom.focus({ preventScroll: true }); zfrom = null;
    });
    document.body.appendChild(zdlg);
    return zdlg;
  };
  const openZoom = (el, from) => {
    const d = zoomDialog(), r = el.getBoundingClientRect();
    let node, w0, h0, cap;
    if (el.tagName === 'IMG') {
      node = new Image(); node.src = el.currentSrc || el.src; node.alt = el.alt; node.decoding = 'async';
      w0 = el.naturalWidth || r.width; h0 = el.naturalHeight || r.height; cap = w0;
    } else {
      node = el.cloneNode(true);
      [node, ...node.querySelectorAll('[id]')].forEach((n) => n.removeAttribute('id'));   // its markers and gradients still resolve to the figure on the page
      const vb = el.viewBox && el.viewBox.baseVal;
      w0 = vb && vb.width ? vb.width : r.width; h0 = vb && vb.height ? vb.height : r.height;
      cap = Math.min(1200, Math.max(720, r.width * 1.6));
      node.removeAttribute('width'); node.removeAttribute('height'); node.classList.remove('zoomable', 'is-playing');   // an animated figure opens as its still (part 7b)
    }
    const fig = el.closest('figure'), fc = fig && fig.querySelector(':scope > figcaption');
    if (fc) zcap.innerHTML = fc.innerHTML;
    zstage.textContent = ''; zstage.appendChild(node);
    document.documentElement.classList.add('zoom-open');
    zfrom = from || document.activeElement;
    d.showModal();
    const ar = h0 / w0 || 0.6;
    const roomW = Math.min(window.innerWidth * 0.92, 1200), roomH = window.innerHeight * 0.92 - zcap.offsetHeight - d.querySelector('.zoom-close').offsetHeight - 24;
    let w = Math.min(roomW, roomH / ar, cap);
    if (w < r.width * 1.1) w = Math.min(cap, Math.max(w, r.width * 1.6));   // a phone: larger than the window, the box scrolls
    node.style.width = Math.round(w) + 'px'; node.style.height = Math.round(w * ar) + 'px'; node.style.maxWidth = 'none';
    zstage.classList.toggle('zoom-pan', w > roomW + 1 || w * ar > roomH + 1);
    zstage.scrollLeft = 0; zstage.scrollTop = 0;
    d.querySelector('.zoom-close').focus({ preventScroll: true });
  };
  const wire = (el) => {
    if (el.classList.contains('zoomable')) return;
    el.classList.add('zoomable');
    const host = el.parentElement; host.classList.add('zoom-host');
    const b = document.createElement('button'); b.type = 'button'; b.className = 'zoom-btn';
    b.setAttribute('aria-label', msg('zoom_open')); b.title = msg('zoom_open'); b.innerHTML = ZOOM_ICON;
    b.addEventListener('click', (e) => { e.stopPropagation(); openZoom(el, b); });
    el.after(b);
  };
  document.querySelectorAll('main svg[role="img"], main figure > img').forEach((el) => {
    if (!zoomable(el)) return;
    if (el.tagName !== 'IMG') { wire(el); return; }
    // a photo only when it has more pixels than the page shows (a screenshot at its own size would not grow)
    const check = () => { const w = el.getBoundingClientRect().width; if (el.naturalWidth > (w || el.width || 0) * 1.15) wire(el); };
    if (el.complete && el.naturalWidth) check(); else el.addEventListener('load', check, { once: true });
  });
  document.addEventListener('click', (e) => {
    const el = e.target.closest && e.target.closest('svg.zoomable, img.zoomable');
    if (!el || !zoomable(el) || e.defaultPrevented || (window.getSelection && String(window.getSelection()).length)) return;
    openZoom(el, el.parentElement.querySelector(':scope > .zoom-btn'));
  });

  // 7b. Animated figures (work queue 8f, pilot fy3-8; figlib Fig(anim=True), site.css "Animated figures"). The figure
  // is drawn as its still and moves by CSS only while it is marked .is-playing: while some of it is on screen and the
  // reader has not paused it with the button under it (▶ / ❚❚, WCAG 2.2.2), never under prefers-reduced-motion (the
  // button is hidden then, the still stays). No script loop: the browser runs the CSS animation. Without JavaScript,
  // in print and in the enlarged view the still.
  const RM = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false, addEventListener() {} };
  document.querySelectorAll('main svg.fig-anim').forEach((svg) => {
    let paused = false, seen = false;
    const ctl = document.createElement('div'); ctl.className = 'fa-ctl';
    const b = document.createElement('button'); b.type = 'button'; b.className = 'fa-play';
    b.innerHTML = '<span class="fa-ico" aria-hidden="true"></span><span class="fa-txt"></span>';
    ctl.append(b);
    svg.parentElement.append(ctl);   // inside the figure's own box (.fig), under the drawing, also where the figure stands beside its text
    const sync = () => {
      const play = !paused && seen && !RM.matches;
      svg.classList.toggle('is-playing', play);
      b.querySelector('.fa-ico').textContent = paused ? '▶' : '❚❚';
      b.querySelector('.fa-txt').textContent = msg(paused ? 'anim_play' : 'anim_pause');
    };
    b.addEventListener('click', () => { paused = !paused; sync(); });
    if ('IntersectionObserver' in window) new IntersectionObserver((es) => { es.forEach((e) => { seen = e.isIntersecting; }); sync(); }).observe(svg);
    else seen = true;
    if (RM.addEventListener) RM.addEventListener('change', sync);
    sync();
  });

  // 8. Try first (teacher 2026-11-03, "opiskelija yrittää ensin itse, ja ratkaisu avautuu vasta sen jälkeen"). A numeric
  // task's Vastaus and Näytä ratkaisu open after one Tarkista with a number (part 1); a written task's answer, an
  // exercise drawn on paper and a Sovella itsenäisesti task's model answer and rubric (build.py and practice.py mark
  // them data-written) once the student has written something in the solution editor (part 6, event fl:written; the
  // tick "Olen tehnyt ratkaisun" was removed 2026-11-06 and came back 2026-12-05 for a paper solution of a Sovella or exam task only (B 247 (4), .paper-done); an inquiry explanation's is in inquiry.js). A locked control stays in view,
  // dimmed, with a lock symbol beside it (the reason as hover and screen-reader text), so the student knows the solution is there. A reload locks
  // again, except a chapter exercise already counted done (every Tarkista checked once, ruukkilabra:tarkistettu above;
  // teacher B 740: the lock is for the first attempt only). Nothing new is stored. ?ratkaisut=1 (the teacher) opens every lock on the page.
  const OPEN_ALL = (() => { try { return new URLSearchParams(location.search).get('ratkaisut') === '1'; } catch (e) { return false; } })();
  window.flSolutionsOpen = OPEN_ALL;
  if (OPEN_ALL) {
    const main = document.querySelector('main');
  const theory = document.getElementById('selita') || document.getElementById('teoria');
    if (main) { const p = document.createElement('p'); p.className = 'teacher-note'; p.setAttribute('role', 'note'); p.textContent = msg('teacher_mode'); main.prepend(p); }
  }
  // a locked box's summary does not open it (a click, Enter or Space all arrive as a click); a script may still open it
  document.addEventListener('click', (e) => {
    const sum = e.target.closest && e.target.closest('summary');
    const locked = sum && sum.parentElement.dataset.locked && sum.parentElement.firstElementChild === sum;
    if (locked) e.preventDefault();
    // a tap on a locked row or on the lock says why it is locked, for a few seconds (a phone has no hover; work queue 40.1)
    const note = locked ? sum.querySelector('.lock-note') : e.target.closest && e.target.closest('.lock-note');
    if (note) { note.classList.add('lock-say'); clearTimeout(note.flSay); note.flSay = setTimeout(() => note.classList.remove('lock-say'), 5000); }
  }, true);
  // Only the lock symbol shows; the reason stays as hover text (title) and as hidden text for screen readers (teacher 2026-11-04).
  const lockNote = window.flLockNote = (text, n) => {
    n = n || document.createElement('span'); n.className = 'lock-note'; n.title = text;
    const t = document.createElement('span'); t.className = 'visually-hidden'; t.textContent = text; n.replaceChildren(t);
    return n;
  };
  const lockBoxes = (boxes, why) => {
    if (OPEN_ALL || !boxes.length) return () => {};
    const notes = [], buttons = [];
    const note = () => { const n = lockNote(msg(why)); notes.push(n); return n; };
    const head = boxes[0].parentElement.querySelector(':scope > .ex-foot');
    boxes.forEach((d) => {
      d.open = false; d.dataset.locked = '1';
      const sum = d.querySelector(':scope > summary'); sum.setAttribute('aria-disabled', 'true');
      const b = head && d.id ? head.querySelector(`button.ex-toggle[aria-controls="${CSS.escape(d.id)}"]`) : null;
      if (b) { b.disabled = true; b.setAttribute('aria-disabled', 'true'); buttons.push(b); }
      else sum.append(note());
    });
    if (buttons.length) { const n = note(); n.id = boxes[0].parentElement.id + '-lock'; head.append(n); buttons.forEach((b) => b.setAttribute('aria-describedby', n.id)); }
    let open = false;
    return () => {
      if (open) return; open = true;
      boxes.forEach((d) => { delete d.dataset.locked; d.querySelector(':scope > summary').removeAttribute('aria-disabled'); });
      buttons.forEach((b) => { b.disabled = false; b.removeAttribute('aria-disabled'); b.removeAttribute('aria-describedby'); });
      notes.forEach((n) => n.remove());
    };
  };
  const boxesIn = (el) => [...el.querySelectorAll(':scope > details.answer, :scope > details.solution, :scope > details.reveal')];
  // only the chapter's exercises: their ids are unique on the site, an activity's (exp-1-q) repeats in every chapter
  const doneBefore = (() => { try { return JSON.parse(localStorage.getItem(CHECKED) || '{}') || {}; } catch (e) { return {}; } })();
  document.querySelectorAll('form.check:not(.long-check)').forEach((form) => {
    const box = form.closest('#exercises li[id]') || form.closest('.numeric');
    if (!box || (box.matches('#exercises li[id]') && doneBefore[box.id] && doneBefore[box.id].done)) return;
    const unlock = lockBoxes(boxesIn(box), 'locked_try');
    form.addEventListener('fl:attempt', unlock);
  });
  document.querySelectorAll('.activity.bank-choice').forEach((task) => {   // a bank task of choices (work queue 69.7): its solution opens after Vastaa, like a number task's after Tarkista
    const unlock = lockBoxes(boxesIn(task), 'locked_try');
    task.addEventListener('fl:attempt', unlock);
  });
  document.querySelectorAll('[data-written]').forEach((task) => {
    const unlock = lockBoxes(boxesIn(task), 'locked_done');
    task.addEventListener('fl:written', () => { unlock(); attempt(task, 'done', 'done'); }, { once: true });
    // a solution done on paper: the trust tick "Olen tehnyt ratkaisun" beside the lock (B 247 (4)); it only opens the box, nothing is stored or sent, no attempt is logged
    const tick = task.querySelector(':scope > .paper-done input');
    if (tick) tick.addEventListener('change', () => { if (tick.checked) unlock(); });
    // a task of choices: its Vastaa is the attempt too. A task with number fields (class long-check, work queue 26a, teacher 2026-11-30): the model answer
    // opens once every field has been checked once, right or wrong ("Yritä ensin": one attempt each), never from one field of several.
    const fields = [...task.querySelectorAll('form.long-check')], checked = new Set();
    task.addEventListener('fl:attempt', (e) => {
      if (e.target === task) return;
      const f = e.target.closest && e.target.closest('form.long-check');
      if (!f) { unlock(); return; }
      checked.add(f); if (checked.size >= fields.length) unlock();
    });
  });

  let opened = [];
  window.addEventListener('beforeprint', () => {
    opened = [...document.querySelectorAll('details:not([open])')];
    opened.forEach((d) => { d.open = true; });
    document.querySelectorAll('.worked .step[hidden]').forEach((s) => { s.hidden = false; s.dataset.printOpened = '1'; });
  });
  window.addEventListener('afterprint', () => {
    opened.forEach((d) => { d.open = false; }); opened = [];
    document.querySelectorAll('.worked .step[data-print-opened]').forEach((s) => { s.hidden = true; delete s.dataset.printOpened; });
  });
})();

/* Inline formulas never break onto two lines (Lauri 2026-11-04; site.css .katex nowrap). An inline formula wider
   than its text column (a long calculation on a 360 px phone) is moved onto its own line and scrolls sideways,
   like display maths, instead of overflowing the page. Re-checked on resize and when a <details> opens. */
(function () {
  const SKIP = '.katex-display,.eq-chain,svg,.sim-tex-layer,.fig-tex,#sim-root';
  // The punctuation glued after a formula (lesson.html flGlueMath: "⁠." or inside a .math-glue span) cannot start
  // a line, so it counts in the formula's width; when the formula goes onto its own line, the mark goes with it.
  const host = k => { const h = k.parentNode; return h && h.nodeName === 'SPAN' && !h.className && h.childNodes.length === 1 ? h : k; };
  const PUNCT = /^⁠?[,.;:!?)\]]+/;
  function fit(root) {
    const ks = [...(root || document).querySelectorAll('.katex')].filter(k => !k.closest(SKIP));
    ks.forEach(k => {
      k.classList.remove('kx-wide');
      const m = k.querySelector(':scope>.kx-punct');
      if (m) { const h = host(k), n = h.nextSibling; if (n && n.nodeType === 3) n.data = m.dataset.text + n.data; else h.after(m.dataset.text); m.remove(); }
    });
    const W = document.documentElement.clientWidth;
    ks.forEach(k => {
      if (!k.offsetParent) return;
      let box = k.parentElement.closest('p,li,td,th,dd,dt,div,summary,figcaption,blockquote,label,.steps,.stage');
      while (box && box.parentElement && getComputedStyle(box).display === 'inline-block') box = box.parentElement;   // an inline-block box grows with the formula (fy5-15 answer)
      const r = k.getBoundingClientRect();
      const n = host(k).nextSibling, p = n && n.nodeType === 3 && n.data.match(PUNCT);
      let end = r.right;
      if (p) { const g = document.createRange(); g.setStart(n, 0); g.setEnd(n, p[0].length); end = Math.max(end, g.getBoundingClientRect().right); }
      const right = Math.min(W, box ? box.getBoundingClientRect().right : W);
      if (end > right + 1 || (box && r.width > box.clientWidth + 1)) {
        k.classList.add('kx-wide');
        if (p) { const s = document.createElement('span'); s.className = 'kx-punct'; s.dataset.text = p[0]; s.textContent = p[0].replace('⁠', ''); k.append(s); n.data = n.data.slice(p[0].length); }
      }
    });
  }
  // Display maths wider than its box (an aligned block with its equals signs in one column on a 390 px phone, fy4-6 and
  // fy4-12, 2026-11-14) is drawn just small enough to fit, never under the text size (1em of the box, 17 px); only when
  // it still does not fit at that size does the block scroll sideways. Maths that fits keeps its size.
  function fitDisplay(root) {
    [...(root || document).querySelectorAll('.katex-display')].forEach(d => { const k = d.querySelector(':scope>.katex'); if (k) k.style.fontSize = ''; });
    [...(root || document).querySelectorAll('.katex-display')].forEach(d => {
      const k = d.querySelector(':scope>.katex');
      if (!k || !d.offsetParent) return;
      for (let i = 0; i < 4 && d.scrollWidth > d.clientWidth + 1; i++) {
        const cur = parseFloat(getComputedStyle(k).fontSize) / parseFloat(getComputedStyle(d).fontSize);
        const next = Math.max(1, cur * (d.clientWidth - 1) / d.scrollWidth);
        if (next >= cur - 0.001) break;
        k.style.fontSize = next.toFixed(3) + 'em';
      }
    });
  }
  // A formula box that still scrolls sideways is reachable with the keyboard (76.5-G; Chromium does this by itself,
  // Safari does not). Only a box that overflows gets a tab stop, and loses it when it no longer does.
  function keys(root) {
    [...(root || document).querySelectorAll('.katex-display,.eq-chain,.katex.kx-wide,[data-kbscroll]')].forEach(b => {
      if (b.offsetParent && b.scrollWidth > b.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(b).overflowX)) { b.tabIndex = 0; b.dataset.kbscroll = ''; }
      else if ('kbscroll' in b.dataset) { b.removeAttribute('tabindex'); delete b.dataset.kbscroll; }
    });
  }
  const fitAll = root => { fit(root); fitDisplay(root); keys(root); };
  let t; const later = () => { clearTimeout(t); t = setTimeout(() => fitAll(), 150); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => fitAll()); else fitAll();
  window.addEventListener('load', () => fitAll()); window.addEventListener('resize', later);
  document.addEventListener('toggle', e => { fitAll(e.target); later(); }, true);   // later: maths auto-rendered on open
  new MutationObserver(later).observe(document.body, {subtree: true, attributes: true, attributeFilter: ['hidden']});   // a solution unlocked (try-first) or revealed
  window.flFitMath = fitAll;
})();

/* 9. Tasks beside the theory (teacher 2026-11-05: "Oikealla puolella näkyisi tehtävät ja vasemmalla puolella teoria";
   not the default, opened when the student starts on the exercises). From 1100 px a button under the Tehtävät heading,
   and the Tehtävät link of the stage bar (or any link to #exercises), open the exercises as a panel on the right that
   scrolls on its own, while the lesson stays on the left, where it was (or, opened from the exercises themselves at
   the end of the page, at the theory stage), and scrolls with the page. "Sulje
   sivunäkymä" (or Esc inside the panel) puts the exercises back at the end of the page; the lesson stays put. Below 1100 px there is no button and nothing changes (site.css keeps the
   panel's rules inside the same media query, so a window made narrower falls back to the one column by itself).
   The choice is not stored: every page opens in the one reading column. */
(() => {
  const ex = document.getElementById('exercises');
  const h2 = ex && ex.querySelector(':scope > h2');
  if (!ex || !h2 || !window.matchMedia) return;
  const L10N = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).js || {}; } catch (e) { return {}; } })();
  const say = (k, d) => (typeof L10N[k] === 'string' ? L10N[k] : d);
  const WIDE = window.matchMedia('(min-width:1100px)');
  const root = document.documentElement;
  const isOpen = () => root.classList.contains('tasks-split');
  const head = document.createElement('div'); head.className = 'split-head';
  h2.before(head); head.append(h2);
  const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'split-toggle';
  btn.setAttribute('aria-controls', 'exercises');
  const status = document.createElement('p'); status.className = 'visually-hidden'; status.setAttribute('aria-live', 'polite');
  head.append(btn, status);
  const label = () => { const o = isOpen(); btn.textContent = say(o ? 'split_close' : 'split_open', o ? 'Sulje sivunäkymä' : 'Avaa tehtävät teorian viereen'); btn.setAttribute('aria-expanded', String(o)); };
  const items = () => [...ex.querySelectorAll('li[id], details.level, .core-card')];
  const firstVisible = (top) => items().find((el) => el.offsetParent && el.getBoundingClientRect().bottom > top + 8);
  // The lesson on the left does not move when the panel opens or closes (teacher 2026-11-05, "en halua että
  // vasemmanpuoleinen näkymä liikkuu"): the reading column keeps its left edge (--split-l, the panel takes the room to
  // its right) and the block at the top of the window stays at the same height, however the narrower page reflows.
  const main = document.querySelector('main');
  const theory = document.getElementById('selita') || document.getElementById('teoria');
  const barBottom = () => { const t = document.querySelector('nav.toc'); return t ? Math.max(0, t.getBoundingClientRect().bottom) : 0; };
  const anchor = () => {
    if (window.scrollY < 2) return null;                // at the top of the page it stays at the top
    const y = barBottom() + 6, x0 = main.getBoundingClientRect().left;   // what is seen just under the bar, in the reading column
    for (const dx of [40, 120, 240]) for (const dy of [0, 24, 60, 120]) {
      const hit = document.elementFromPoint(x0 + dx, y + dy);
      if (!hit || !main.contains(hit) || ex.contains(hit) || hit.closest('.lab-side, #sim')) continue;
      let el = hit.closest('p, li, h1, h2, h3, h4, figure, table, summary, .katex-display, .eq-chain') || hit;
      if (el.getBoundingClientRect().height > window.innerHeight) el = hit;
      // a container taller than the window is not a place in the text (82.3b): at the start of a stage the point under the
      // bar is empty and hits the whole lesson, whose top says nothing once the column is narrower
      if (el.getBoundingClientRect().height > window.innerHeight) continue;
      return [el, el.getBoundingClientRect().top];
    }
    return null;
  };
  const keepAt = (a) => { if (a && a[0].isConnected) window.scrollBy(0, a[0].getBoundingClientRect().top - a[1]); };
  const open = () => {
    if (isOpen() || !WIDE.matches) return;
    const r = ex.getBoundingClientRect(), keep = r.top < window.innerHeight * 0.5 ? firstVisible(0) : null;
    const atEnd = r.top < window.innerHeight - 40;      // the exercises already on screen: the left side goes to the theory (teacher 2026-11-05)
    const at = atEnd ? null : anchor(), m = main.getBoundingClientRect().left, rem = parseFloat(getComputedStyle(root).fontSize) || 16;
    const room = window.innerWidth - (38 + 2 + 30) * rem;   // the reading column, the gap and a panel at least 30rem wide
    root.style.setProperty('--split-l', Math.round(Math.max(2 * rem, Math.min(m, room))) + 'px');
    root.classList.add('tasks-split'); label();
    ex.setAttribute('role', 'region'); ex.setAttribute('aria-label', h2.textContent);
    if (!ex.querySelector('details.level[open]')) { const d = ex.querySelector('details.level'); if (d) d.open = true; }   // the first level open, ready to start
    ex.scrollTop = keep ? Math.max(0, keep.offsetTop - head.offsetHeight - 16) : 0;
    if (atEnd && theory) window.scrollTo({ top: theory.getBoundingClientRect().top + window.scrollY - barBottom() - 8, behavior: 'instant' });
    else keepAt(at);
    status.textContent = say('split_status', '');
    btn.focus({ preventScroll: true });
    window.dispatchEvent(new Event('resize'));          // the formulas and the stage bar measure their new widths
    if (at) [0, 200, 450].forEach((t) => setTimeout(() => keepAt(at), t));   // again after the formulas are re-fitted and inquiry.js has moved the simulation
    setTimeout(() => window.dispatchEvent(new Event('scroll')), 1000);   // after the bar's tap pin: mark the stage on the left
  };
  const close = () => {
    if (!isOpen()) return;
    const at = anchor();
    root.classList.remove('tasks-split'); label();
    ex.removeAttribute('role'); ex.removeAttribute('aria-label'); status.textContent = '';
    keepAt(at);
    window.dispatchEvent(new Event('resize'));
    [0, 200, 450].forEach((t) => setTimeout(() => keepAt(at), t));
    btn.focus({ preventScroll: true });
  };
  btn.addEventListener('click', () => (isOpen() ? close() : open()));
  label();
  // a link to the exercises (the stage bar's Tehtävät, "harjoittele tehtävillä") opens the panel on a wide screen
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href="#exercises"]');
    if (!a || !WIDE.matches || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    if (isOpen()) { ex.scrollTo({ top: 0 }); btn.focus({ preventScroll: true }); } else open();
    window.dispatchEvent(new Event('scroll'));          // the stage bar marks the stage on the left again
  });
  ex.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen() && !e.target.closest('dialog, .rich-text-editor, [contenteditable="true"]')) close(); });
  WIDE.addEventListener ? WIDE.addEventListener('change', () => { if (!WIDE.matches) close(); }) : null;
})();

/* 10. A task full screen (teacher 2026-11-06, "tehtävä täyttää koko näytön, samoin ratkaisukenttä, koska jotkut
   tehtävät ovat todella pitkiä"; piloted in FY3-1, then "lisää kaikkiin materiaaleihin"). "Avaa isoksi" on every task
   that has a solution editor or a long text: a chapter's exercises (in the head row), the Haastetehtävät, the
   Esimerkkikoe and the FY9 review tasks (in the task's heading). It opens the task in a dialog over the whole window:
   the task (its text, figures, answer box, Vastaus, model answer, rubric) on the left and the solution editor, open
   and tall, on the right from 1100 px; under each other, the whole dialog scrolling, on a narrower screen. Edellinen /
   Seuraava go through the page's tasks of the same kind in order, Sulje or Esc puts the task back where it was and
   shows it on the page. The task's own elements are moved, not copied, so the check, the try-first locks, the saved
   solution, the self-assessment and the progress bar work as on the page; the exercises' dialog sits inside
   #exercises for the same reason. */
(() => {
  if (!window.HTMLDialogElement) return;
  const L10N = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent).js || {}; } catch (e) { return {}; } })();
  const say = (k, d, v) => (typeof L10N[k] === 'string' ? L10N[k] : d).replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m));
  const mk = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
  const padOf = (task) => { const o = task.querySelector('.pad-open'); return [o, o && document.getElementById(o.getAttribute('aria-controls'))]; };
  const headOf = (task) => task.querySelector(':scope > .ex-head') || task.querySelector(':scope > h2, :scope > h3');
  const nameOf = (task, i) => {
    if (task.matches('li')) return say('big_title', 'Tehtävä {{num}}', { num: task.dataset.num || i + 1 });
    const h = headOf(task).cloneNode(true); h.querySelectorAll('.ex-big, .pts, .stage-no').forEach((e) => e.remove());
    const no = !task.dataset.num && headOf(task).querySelector(':scope > .stage-no');   // a Sovella page's own task: its number is in the circle, which the big view hides
    const t = (no ? no.textContent.trim() + '. ' : '') + h.textContent.replace(/\s+/g, ' ').trim();
    return task.dataset.num && !t.includes(task.dataset.num) ? say('big_title', 'Tehtävä {{num}}', { num: task.dataset.num }) + (t ? ' · ' + t : '') : t;
  };
  let n = 0;
  const build = (tasks, host) => {
    if (!tasks.length || !host) return;
    const id = 'ex-focus-title-' + (n++);
    const dlg = mk('dialog', 'ex-focus'); dlg.setAttribute('aria-labelledby', id);
    const bar = mk('div', 'ex-focus-bar');
    const title = mk('p', 'ex-focus-title'); title.id = id; title.tabIndex = -1;   // not a heading: the dialog is named by it, and the stage keeps its one h2 (screenshot.py, palautus.js)
    const pos = mk('span', 'ex-focus-pos');
    const nav = mk('div', 'ex-focus-nav');
    const btn = (cls, key, def) => { const b = mk('button', 'ex-focus-btn ' + cls, say(key, def)); b.type = 'button'; return b; };
    const prev = btn('ex-focus-prev', 'big_prev', 'Edellinen'), next = btn('ex-focus-next', 'big_next', 'Seuraava'), shut = btn('ex-focus-close', 'big_close', 'Sulje');
    shut.setAttribute('aria-keyshortcuts', 'Escape');
    if (tasks.length > 1) nav.append(prev, next);
    nav.append(shut); bar.append(title, pos, nav);
    // A press on the bar keeps the focus in the editor until the click: otherwise the editor blurs on mousedown,
    // Abitti's toolbar goes, the bar moves up under the pointer and the click misses (teacher 2026-11-06, "pitää klikata 2x")
    bar.addEventListener('mousedown', (e) => { if (e.target.closest('button')) e.preventDefault(); });
    const body = mk('div', 'ex-focus-body');
    const taskCol = mk(tasks[0].matches('li') ? 'ol' : 'div', 'ex-focus-task'), padCol = mk('div', 'ex-focus-pad');
    body.append(taskCol, padCol); dlg.append(bar, body); host.append(dlg);
    // Abitti's toolbar is fixed to the top edge while the editor is in use (two or three rows on a phone): the bar moves under it
    const fitBar = () => { const t = padCol.querySelector('.rich-text-editor-toolbar-root>div'); dlg.style.setProperty('--tb', (t ? Math.ceil(t.getBoundingClientRect().height) : 0) + 'px'); };
    if (window.MutationObserver) new MutationObserver(fitBar).observe(padCol, { childList: true, subtree: true });
    window.addEventListener('resize', fitBar);
    // From 1100 px a task at least half the view's height gets the editor beside it; a shorter one has it underneath,
    // filling the rest of the window (teacher 2026-11-06, "liikaa tyhjää jos tehtävä on kovin lyhyt"). Measured when a
    // task opens and when the window changes, not while the student works, so the editor does not jump.
    const WIDE = window.matchMedia('(min-width:1100px)');
    const layout = () => {
      const t = taskCol.firstElementChild;
      if (!t) return;
      body.classList.remove('stack');
      const h = t.getBoundingClientRect().height;
      dlg.style.setProperty('--th', Math.ceil(h) + 'px');
      body.classList.toggle('stack', WIDE.matches && h < 0.5 * body.clientHeight);
    };
    window.addEventListener('resize', () => { if (cur >= 0 && !layout.busy) { layout.busy = true; requestAnimationFrame(() => { layout.busy = false; layout(); }); } });
    let cur = -1, first = -1, home = null;
    const put = (i) => {
      const task = tasks[i]; cur = i;
      home = document.createComment('ex-focus'); task.before(home); taskCol.append(task);
      const [o, pad] = padOf(task);
      if (pad) { if (pad.hidden) o.click(); padCol.append(pad); const t = document.getElementById(pad.id + '-tools'); if (t) pad.prepend(t); }   // the editor open from the start (part 6 loads it), its tools with it
      body.classList.toggle('no-pad', !pad);                        // a task of choices only: the task alone
      layout();
      title.textContent = nameOf(task, i);
      pos.textContent = tasks.length > 1 ? say('big_pos', '{{i}} / {{n}}', { i: i + 1, n: tasks.length }) : '';
      prev.disabled = i === 0; next.disabled = i === tasks.length - 1;
      taskCol.scrollTop = 0; padCol.scrollTop = 0; body.scrollTop = 0;
      window.dispatchEvent(new Event('resize'));           // the formulas measure their new width
    };
    const back = () => {
      if (cur < 0) return;
      const [o, pad] = padOf(tasks[cur]);
      if (pad && o) { o.after(pad); const t = document.getElementById(pad.id + '-tools'); if (t) o.after(t); }
      home.replaceWith(tasks[cur]); home = null;
    };
    const go = (i) => { if (i < 0 || i >= tasks.length || i === cur) return; back(); put(i); title.focus({ preventScroll: true }); };
    const open = (i) => { first = i; put(i); dlg.showModal(); title.focus({ preventScroll: true }); document.documentElement.classList.add('ex-focus-on'); };
    dlg.addEventListener('close', () => {
      const task = tasks[cur], moved = cur !== first;
      back(); cur = -1; document.documentElement.classList.remove('ex-focus-on');
      window.dispatchEvent(new Event('resize'));
      document.dispatchEvent(new Event('fl-exam'));        // the exam's total counts the task again (selfassess.js)
      const lvl = task.closest('details.level'); if (lvl && !lvl.open) lvl.open = true;
      if (moved) task.scrollIntoView({ block: 'start' });
      const b = task.querySelector('.ex-big'); if (b) b.focus({ preventScroll: !moved });
    });
    prev.addEventListener('click', () => go(cur - 1));
    next.addEventListener('click', () => go(cur + 1));
    shut.addEventListener('click', () => dlg.close());
    // Esc closes, except inside the formula editor, where Esc ends the formula (Abitti's own behaviour)
    let escInMath = false;
    dlg.addEventListener('keydown', (e) => { if (e.key === 'Escape') escInMath = !!(e.target.closest && e.target.closest('.math-editor, .math-editor-wrapper, .math-editor-latex-field, .math-editor-equation-field')); }, true);
    dlg.addEventListener('cancel', (e) => { if (escInMath) e.preventDefault(); escInMath = false; });
    tasks.forEach((task, i) => {
      const b = mk('button', 'ex-big'); b.type = 'button';   // the icon alone (teacher 2026-11-06, "riittäisikö pelkkä logo"); its name for screen readers and on hover
      b.setAttribute('aria-label', say('big_open', 'Avaa isoksi')); b.title = say('big_open', 'Avaa isoksi');
      b.setAttribute('aria-haspopup', 'dialog');
      b.addEventListener('click', () => open(i));
      headOf(task).append(b);
      // a heading's number written as text ("3. Title") gets a span of its own, so the big view can hide it: the bar says it
      const lead = !task.matches('li') && headOf(task).firstChild, m = lead && lead.nodeType === 3 && /^\s*\d+\.\s+/.exec(lead.data);
      if (m) { const no = mk('span', 'task-no', m[0]); lead.data = lead.data.slice(m[0].length); lead.before(no); }
    });
  };
  const ex = document.getElementById('exercises');
  if (ex) build([...ex.querySelectorAll('li[id]')].filter((li) => li.querySelector(':scope > .ex-head')), ex);
  build([...document.querySelectorAll('.practice-task[id]')].filter((t) => headOf(t)), document.querySelector('main') || document.body);
})();

/* The language menu keeps the reader's place (work queue 88.3, B 416). The header with the menu scrolls away, so at the
   click the page is usually at its top: the place is the last one where the page stood still with the header out of view,
   the task at the reading line, else the stage. The ids are the same in every language; nothing is stored. A link with an
   anchor of its own or to another page (a language that lacks this one) is left as it is. */
(() => {
  const links = [...document.querySelectorAll('.lang-menu a.lang')];
  const header = document.querySelector('header.top'), bar = document.querySelector('nav.toc');
  if (!links.length || !header) return;
  const page = (u) => (u.split(/[?#]/)[0].split('/').pop() || 'index').replace(/\.html$/, '');
  const atTop = () => header.getBoundingClientRect().bottom > 0;
  const placeNow = () => {
    const line = (bar ? Math.max(0, bar.getBoundingClientRect().bottom) : 0) + 24;
    let cross = null, below = null;
    for (const t of document.querySelectorAll('#exercises li[id], .practice-task[id], .activity[id]')) {
      const r = t.getBoundingClientRect();
      if (!r.height || (t.checkVisibility && !t.checkVisibility())) continue;
      if (r.top <= line && r.bottom > line) cross = t;                       // the innermost one at the line
      else if (!below && r.top > line && r.top < window.innerHeight * 0.5) below = t;
    }
    if (cross || below) return (cross || below).id;
    let stage = '', k = 0;
    if (bar) bar.querySelectorAll('a[href^="#"]').forEach((a, i) => {
      const t = document.getElementById(a.getAttribute('href').slice(1));
      if (t && t.getBoundingClientRect().top <= window.innerHeight * 0.35) { stage = t.id; k = i; }
    });
    return k > 0 || window.scrollY > window.innerHeight ? stage : '';          // the opening stays in view near the top (as Jatka, 82.1)
  };
  let last = '', wait;
  const note = () => { clearTimeout(wait); wait = setTimeout(() => { if (!atTop()) last = placeNow(); }, 700); };
  window.addEventListener('scroll', note, { passive: true });
  window.addEventListener('load', note);
  links.forEach((a) => {
    const href = a.getAttribute('href');
    if (href.includes('#') || page(href) !== page(location.pathname)) return;
    const aim = () => { const id = atTop() ? last : placeNow(); a.setAttribute('href', id ? href + '#' + encodeURIComponent(id) : href); };
    ['click', 'auxclick', 'contextmenu'].forEach((e) => a.addEventListener(e, aim));
  });
})();

/* The chapter menu in the path (teacher 2026-11-08, build.py chapter_crumbs): opening it shows the current chapter in the
   middle of the list; Escape, a click outside it or a link inside closes it. Without scripts the <details> still opens. */
(() => {
  const menu = document.querySelector('nav.crumbs details.ch-menu');
  if (!menu) return;
  const panel = menu.querySelector('.ch-menu-panel');
  menu.addEventListener('toggle', () => {
    if (!menu.open) return;
    const cur = panel.querySelector('[aria-current]');
    if (cur) panel.scrollTop = cur.offsetTop - panel.clientHeight / 2 + cur.offsetHeight / 2;
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
  });
  document.addEventListener('click', (e) => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
})();

/* No table scrolls sideways (teacher 2026-11-08, "en halua että taulukkoja täytyy scrollata"). The cells wrap their
   words (site.css; soft hyphens in Finnish, scripts/tablefit.py). A table that is still wider than its box (many
   columns on a phone) is shown stacked: each row a block of its own, each cell with its column's heading beside it
   (table.tbl-stack). A simulation's reading table (exp-table, filled while the student works) and a table with merged cells keep their columns.
   window.flFitTables() measures again (check_layout.py). */
(() => {
  const MATH = { delimiters: [{ left: '$', right: '$', display: false }], throwOnError: false };
  const ok = (t) => !t.closest('#sim-root') && !t.matches('.exp-table:not(.ex-data)') && t.tHead && t.tHead.rows.length === 1
    && ![...t.querySelectorAll('th,td')].some((c) => c.colSpan > 1 || c.rowSpan > 1);
  const labels = (t) => {
    if (t.dataset.stackReady) return;
    if (![...t.tBodies].some((tb) => tb.textContent.trim())) t.classList.add('tbl-blank');   // a blank measurement table: its columns once, a line to fill beside each
    const heads = [...t.tHead.rows[0].cells];
    for (const tb of t.tBodies) for (const tr of tb.rows) [...tr.cells].forEach((c, i) => {
      const h = heads[i]; if (!h) return;
      const l = document.createElement('span'); l.className = 'tbl-lab'; l.setAttribute('aria-hidden', 'true');
      l.innerHTML = h.innerHTML;
      const v = document.createElement('span'); v.className = 'tbl-val';
      while (c.firstChild) v.append(c.firstChild);
      c.append(l, v);
      if (/\$/.test(l.textContent) && window.renderMathInElement) window.renderMathInElement(l, MATH);
    });
    t.dataset.stackReady = '1';
  };
  const fitOne = (t) => {
    if (!t.checkVisibility()) return;
    t.classList.remove('tbl-stack');
    const p = t.parentElement, cs = getComputedStyle(p), room = p.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const scrolls = [...t.querySelectorAll('th, td, th .katex, td .katex')].some((c) => c.scrollWidth > c.clientWidth + 3);   // a cell or a formula in it that would scroll (a heading's formula
    if (scrolls || t.scrollWidth > t.clientWidth + 1 || t.getBoundingClientRect().width > room + 1) {   // given its own scrolling line, kx-wide, en/fy3-15 2026-11-16), or wider than itself or than its box
      labels(t); t.classList.add('tbl-stack');
    }
  };
  const tables = [...document.querySelectorAll('main table')].filter(ok);
  if (!tables.length) return;
  const fitAll = () => tables.forEach(fitOne);
  window.flFitTables = fitAll;
  if ('ResizeObserver' in window) {
    const ro = new ResizeObserver((es) => es.forEach((e) => tables.forEach((t) => { if (t.parentElement === e.target) fitOne(t); })));
    new Set(tables.map((t) => t.parentElement)).forEach((p) => ro.observe(p));
  }
  window.addEventListener('load', fitAll);
  if (document.fonts) document.fonts.ready.then(fitAll);
  // A box opened later is measured as it opens, before its maths is typeset (lesson.html typesets it on the toggle event)
  // and before KaTeX's fonts for it have loaded: the raw TeX made a table that fits look too wide, and it stayed stacked
  // (en/fy3-15 at 390 px, 2026-11-16). So it is measured again after the box's maths and once a font has loaded.
  let again; document.addEventListener('toggle', (e) => { if (e.target.open) { clearTimeout(again); again = setTimeout(fitAll, 150); } }, true);
  if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', fitAll);
})();

/* Long tasks as closed rows (work queue 40.2, teacher 2026-11-29). A review unit's Tehtävät stage holds six or more
   long tasks (practice.py: div.practice-task in #exercises), each a screen or more on a phone. With this script each
   shows its heading only (number, title, points) and opens from it; opening one closes the others, so the set can be
   seen and one chosen. No text is added and nothing opens them all at once (work queue 11, "Ei tehdä"). The markup is
   untouched: without the script, in print, with ?ratkaisut=1 and on a page with the exam mode every task is open as
   before. A link to a task or into one opens it; check_layout.py opens them for its open states. */
(function () {
  let all = false; try { all = new URLSearchParams(location.search).get('ratkaisut') === '1'; } catch (e) { /* no URL */ }
  const tasks = [...document.querySelectorAll('#exercises div.practice-task.task-card[id]')].filter((t) => t.querySelector(':scope > h3'));
  if (all || tasks.length < 2 || document.querySelector('[data-koetila], .koetila')) return;
  const closed = (t) => t.classList.contains('task-closed');
  const set = (t, open) => { t.classList.toggle('task-closed', !open); t.querySelector(':scope > h3 > .task-toggle').setAttribute('aria-expanded', String(open)); };
  const show = (t, to) => {
    tasks.forEach((x) => set(x, x === t));
    if (window.flFitMath) window.flFitMath(t);
    window.dispatchEvent(new Event('resize'));             // formulas and figures measure the width they now have
    (to || t).scrollIntoView({ block: 'start' });          // the task above may have closed and moved this one
  };
  tasks.forEach((t) => {
    const h = t.querySelector(':scope > h3');
    const b = document.createElement('button'); b.type = 'button'; b.className = 'task-toggle';
    b.setAttribute('aria-label', h.textContent.replace(/\s+/g, ' ').trim());
    h.prepend(b); h.classList.add('task-head');
    h.addEventListener('click', (e) => {
      const other = e.target.closest('button, a');
      if (other && other !== b) { if (closed(t)) show(t); return; }   // Avaa isoksi on a closed task opens it too
      if (closed(t)) show(t); else set(t, false);
    });
    set(t, false);
  });
  const toHash = () => {
    let el = null; try { el = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) { /* not an id */ }
    const t = el && el.closest('.practice-task');
    if (t && tasks.includes(t) && closed(t)) show(t, el);
  };
  window.addEventListener('hashchange', toHash); toHash();
  window.flOpenTasks = () => tasks.forEach((t) => set(t, true));   // check_layout.py: its open states see every task
})();

