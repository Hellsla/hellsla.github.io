/* Self-assessment (teacher's brief 2026-10-28, scripts/practice.py, NOTES.md §9). One component for every course:
   1. The rubric of a Sovella itsenäisesti task (.rubric): the student picks the points each criterion earns (partial
      credit allowed); the total is shown as self-assessed points, never as a grade. A competency scored at most half
      shows its links to the chapters where it is practised (the task's `links`, written into the page by build.py).
   (The chapter-level "Arvioi osaamistasi", Osaan / Tarvitsen vielä harjoitusta, was removed by the teacher on
   2026-10-28: a written answer is self-assessed against its model answer's criteria in inquiry.js instead.)
   2. A multiple-choice task of an Esimerkkikoe (.mc, scripts/practice.py render_exam): when its solution is opened the
      page marks each answer right or wrong and shows the points; no self-assessment after auto-graded choices. Under a
      wrong answer the chapter to revise it in appears (.mc-more, written by build.py; nothing new is stored).
   3. The exam's total (.exam-total): per section the points of its best `data-choose` tasks (self-assessed rubric
      points, or the page's multiple-choice points once checked), so the total never exceeds the exam's maximum.
   Selections are kept in this browser only (localStorage, as inquiry.js keeps predictions); nothing is sent. The page
   works without storage and without this script: the criteria and choices are plain radio buttons (a rasti criterion a checkbox). */
(() => {
  const L10N = (() => { try { return JSON.parse(document.getElementById('fl-strings').textContent); } catch (e) { return {}; } })();
  const msg = (k, v) => { const s = (L10N.js || {})[k]; return typeof s === 'string' ? s.replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m)) : k; };
  const key = (id) => 'fl:' + (location.pathname.split('/').pop().replace(/^([\w-]+)$/, '$1.html')) + ':' + id;
  const store = { get(id) { try { return JSON.parse(localStorage.getItem(key(id))) || {}; } catch (e) { return {}; } },
                  set(id, v) { try { localStorage.setItem(key(id), JSON.stringify(v)); } catch (e) { /* private mode, blocked storage */ } } };
  const restore = (groups, saved) => groups.forEach((g, i) => {
    if (saved[i] == null) return;
    const input = g.querySelector(`input[value="${saved[i]}"]`); if (input) input.checked = true;
  });

  // 1. rubric: points per criterion, the self-assessed total, links for a weak competency. A rasti rubric (data-rasti, work queue
  // 50.1, B 247) has one checkbox per criterion: all or nothing, value = its points; an unticked item is 0 points, there is no "not assessed" state.
  document.querySelectorAll('.rubric').forEach((rubric) => {
    const rasti = rubric.dataset.rasti === '1';
    const crits = [...rubric.querySelectorAll(rasti ? 'label.crit' : 'fieldset.crit')], total = rubric.querySelector('.rubric-total'), more = rubric.querySelector('.rubric-more');
    const max = Number(rubric.dataset.max);
    const update = (save) => {
      let got = 0, left = 0, ticked = 0; const state = {}, weak = new Set();
      crits.forEach((c, i) => {
        const sel = c.querySelector('input:checked');
        if (!sel && !rasti) { left += 1; return; }
        const v = sel ? Number(sel.value) : 0; got += v; state[i] = v; if (sel) ticked += 1;
        if (2 * v <= Number(c.dataset.max)) weak.add(c.dataset.tag);
      });
      if (rasti) left = ticked ? 0 : crits.length;   // before the first tick nothing is assessed: no 0 / 15 and no weak competency
      if (save) {
        store.set(rubric.dataset.id, state);
        // the student's own points, for the FY9 coach's evidence log (valmentaja.js, work queue 11b PR 3): complete when every criterion has its points (rasti: at least one tick)
        rubric.dispatchEvent(new CustomEvent('fl:rubric', { bubbles: true, detail: { id: rubric.dataset.id, kind: 'rubric', got, max, crit: crits.map((c, i) => (i in state ? state[i] : null)), complete: rasti ? ticked > 0 : left === 0 } }));
      }
      // nothing assessed yet: no points are shown (a 0 / 15 would look like a score); a 0 the student chose is an assessed item and counts as one (33.4)
      total.textContent = left === crits.length ? msg('rubric_start', { max }) : left ? msg('rubric_partial', { got, max, left }) : msg('rubric_total', { got, max });
      if (!more) return;
      let any = false;
      more.querySelectorAll('li[data-tag]').forEach((li) => { li.hidden = !(weak.has(li.dataset.tag) && !(rasti && !ticked)); any = any || !li.hidden; });
      more.hidden = !any;
    };
    if (rasti) {   // a saved partial value (an old 1 of 2) is not a tick: the box stays empty
      const saved = store.get(rubric.dataset.id);
      crits.forEach((c, i) => { const box = c.querySelector('input'); if (saved[i] != null && Number(saved[i]) === Number(box.value)) box.checked = true; });
    } else restore(crits, store.get(rubric.dataset.id));
    rubric.addEventListener('change', () => update(true));
    update(false);
  });
  // 2. multiple choice of an exam: scored when the solution is opened
  const mcScore = (task) => {
    let got = 0;
    task.querySelectorAll('.mc').forEach((g) => { const sel = g.querySelector('input:checked'); if (sel && sel.value === g.dataset.correct) got += Number(g.dataset.points); });
    return got;
  };
  document.querySelectorAll('.mc').forEach((g) => {
    const saved = store.get(g.dataset.id).v;
    if (saved != null) { const i = g.querySelector(`input[value="${saved}"]`); if (i) i.checked = true; }
    g.addEventListener('change', () => { const sel = g.querySelector('input:checked'); store.set(g.dataset.id, { v: sel ? sel.value : null }); });
  });
  document.querySelectorAll('.mc-score').forEach((line) => {
    const task = line.closest('.task-card'), details = line.closest('details');
    const show = () => {
      if (!details.open) return;
      task.querySelectorAll('.mc').forEach((g) => {
        const sel = g.querySelector('input:checked');
        g.querySelectorAll('.mc-opt').forEach((o) => { o.classList.remove('mc-right', 'mc-wrong'); });
        g.querySelector(`input[value="${g.dataset.correct}"]`).closest('.mc-opt').classList.add('mc-right');
        if (sel && sel.value !== g.dataset.correct) sel.closest('.mc-opt').classList.add('mc-wrong');
        const more = g.nextElementSibling;   // the chapter to revise, only under a wrong answer (work queue 117.6, KOE-10)
        if (more && more.classList.contains('mc-more')) more.hidden = !(sel && sel.value !== g.dataset.correct);
      });
      line.textContent = msg('mc_score', { got: mcScore(task), max: Number(line.dataset.max) });
      task.dataset.checked = '1';
      document.dispatchEvent(new Event('fl-exam'));
    };
    details.addEventListener('toggle', show);
    task.addEventListener('change', () => { if (details.open) show(); });
  });

  // 3. the exam's total under its selection rules
  const total = document.querySelector('.exam-total');
  if (total) {
    const taskPoints = (card) => {
      if (card.querySelector('.mc-score')) return card.dataset.checked ? mcScore(card) : 0;
      let got = 0; card.querySelectorAll('.rubric input:checked').forEach((i) => { got += Number(i.value); });
      return got;
    };
    const update = () => {
      let sum = 0;
      document.querySelectorAll('.exam-section').forEach((sec) => {
        const pts = [...sec.querySelectorAll('.exam-task')].map(taskPoints).sort((a, b) => b - a).slice(0, Number(sec.dataset.choose));
        const s = pts.reduce((a, b) => a + b, 0); sum += s;
        const line = total.querySelector(`[data-sec="${sec.id}"] span`); if (line) line.textContent = s;
      });
      total.querySelector('.exam-total-line').textContent = msg('exam_total', { got: sum, max: Number(total.dataset.max) });
    };
    document.addEventListener('change', update); document.addEventListener('fl-exam', update); update();
  }
})();
