/* Randomised routine exercises (work queue 46.2, PR 2; plan docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md parts 5-7).
   The page carries one card per template, the instance table the generator made (scripts/rutiini.py; the answer is computed there and only
   there) and the texts of the language (<script id="rutiini-data">). This script draws a row from a shuffled bag (no repeat until the bag is
   empty), writes the task from the language's text with the numbers formatted for the language, and checks the typed answer with the
   one rule of every other task (virhe.js: window.flJudge, window.flParse, window.flMistake). Feedback order: right; the instance's own error value
   (the template's feedback); the general rules of virhe.js; "Lähellä". The solution opens after the first check (Yritä ensin; ?ratkaisut=1 opens it).
   Nothing is sent anywhere. Kept on this device in one key ruukkilabra:<course>-rutiinit: { v: 1, t: { <template>: { n, ok, viimeiset: [0|1 x 20] } } }
   (counts only: no answer, no instance, no time); the page works without storage. window.flRutiini.format is the one number formatter
   (golden strings in scripts/test_rutiini_selain.py). */
(() => {
  const node = document.getElementById('rutiini-data');
  const SEP = { fi: '{,}', 'fi-easy': '{,}', en: '.' };
  const fmt = (s, lang) => {   // "1.39" -> "1{,}39"; "0.00250" -> "0{,}00250"; "25000" -> "25\,000"; "1.5e4" -> "1{,}5\cdot10^{4}"
    const m = /^(-?)(\d+)(?:\.(\d+))?(?:[eE]([+-]?\d+))?$/.exec(String(s).trim());
    if (!m) return String(s);
    const sep = SEP[lang] || SEP.fi;
    const ip = m[2].length >= 5 ? m[2].replace(/\B(?=(\d{3})+(?!\d))/g, '\\,') : m[2];
    return (m[1] ? '-' : '') + ip + (m[3] !== undefined ? sep + m[3] : '') + (m[4] !== undefined ? '\\cdot10^{' + Number(m[4]) + '}' : '');
  };
  const stepOf = (s) => {   // one unit of the last shown digit
    const m = /^-?\d+(?:\.(\d+))?(?:[eE]([+-]?\d+))?$/.exec(String(s).trim());
    return m ? Math.pow(10, (m[2] ? Number(m[2]) : 0) - (m[1] ? m[1].length : 0)) : 0;
  };
  const litres = (tex) => tex.replace(/\\text\{([^{}]*)\}/g, (all, t) => /\bm?l\b/.test(t) ? '\\text{' + t.replace(/\bm?l\b/g, (x) => '}\\textsf{' + x + '}\\text{') + '}' : all).replace(/\\text\{\}/g, '');   // the litre is a sans-serif l, never mistaken for 1 or I (125.3)
  const unitTex = (u) => litres(unitTex0(u));
  const unitTex0 = (u) => u === '%' ? '\\%' : u === '1' ? '' : u === '\u00b0' ? '^\\circ' : u === '\u00b0C' ? '{}^\\circ\\text{C}' : ('\\text{' + String(u).replace(/\^(-?\d+)/g, '}^{$1}\\text{').replace(/[*\u00b7\u22c5]/g, '}\\cdot\\text{').replace(/[\u03a9\u2126]/g, '}\\Omega\\text{') + '}').replace(/\\text\{\}/g, '');
  const digits = (text) => {   // the significant digits the student wrote, or 0 when the reading is ambiguous (a whole number ending in zeros)
    let t = String(text).trim().replace(/[   \s]/g, '').replace(/^[^\d+\-.,]*=/, '');
    t = t.replace(/(?:[eE]|[·⋅×x*]10\^?|\\cdot10\^?).*$/, '').replace(/^[+-]/, '').replace(',', '.');
    const m = /^(\d*)\.?(\d*)/.exec(t);
    if (!m || !(m[1] + m[2])) return 0;
    const all = (m[1] + m[2]).replace(/^0+/, '');
    if (!all) return 0;
    if (t.includes('.')) return all.length;
    return /0$/.test(all) ? 0 : all.length;
  };
  window.flRutiini = { format: fmt, step: stepOf, unit: unitTex, digits };
  if (!node) return;
  let D;
  try { D = JSON.parse(node.textContent); } catch (e) { return; }
  const T = D.t, J = D.js || {};
  const say = (s, v) => String(s).replace(/\{\{(\w+)\}\}/g, (m, n) => (v && n in v ? String(v[n]) : m));
  // inline maths is never parted from the punctuation beside it, as on a lesson page (lesson.html flGlueMath, 101.1a): an unbreakable formula goes into one nowrap span with it, a longer one gets word joiners
  const glue = (el) => el.querySelectorAll('.katex').forEach((k) => {
    if (k.dataset.glued || k.closest('.eq-chain')) return; k.dataset.glued = '1';   // a calculation row must stay free to wrap
    const bs = k.querySelectorAll(':scope>.katex-html>.base');   // a short formula is not broken after "=" or a multiplication dot
    for (let i = bs.length - 2; i >= 0; i--) {
      let last = bs[i].lastElementChild; while (last && last.classList.contains('mspace')) last = last.previousElementSibling;
      if (last && (last.classList.contains('mrel') || (last.classList.contains('mbin') && /[\u22c5\u00d7]/.test(last.textContent))) && (bs[i].textContent + bs[i + 1].textContent).length <= 14) { while (bs[i + 1].firstChild) bs[i].appendChild(bs[i + 1].firstChild); bs[i + 1].remove(); }
    }
    let h = k.parentNode; if (!(h.nodeName === 'SPAN' && !h.className && h.childNodes.length === 1)) h = k;   // auto-render's own span around the formula
    const n = h.nextSibling, p = h.previousSibling, a = n && n.nodeType === 3 && n.data.match(/^[,.;:!?)\]]+/), b = p && p.nodeType === 3 && p.data.match(/[(\[]$/);
    if (!a && !b) return;
    if (k.querySelectorAll(':scope>.katex-html>.base').length === 1) {
      const w = document.createElement('span'); w.className = 'math-glue'; h.parentNode.insertBefore(w, h);
      if (b) { p.data = p.data.slice(0, -1); w.append(b[0]); }
      w.append(h); if (a) { n.data = n.data.slice(a[0].length); w.append(a[0]); }
    } else { if (a) n.data = '\u2060' + n.data; if (b) p.data += '\u2060'; }
  });
  const typeset = (el) => { if (window.renderMathInElement) window.renderMathInElement(el, { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false }); el.querySelectorAll('.eq-chain>.eq-row .mfrac').forEach((f) => f.closest('.eq-row').classList.add('eq-frac')); glue(el); };   // a fraction row of a chain gets room (site.css .eq-frac); lesson pages do it in lesson.html's flGlueMath, which this page does not load (101.1a)
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const fitMath = (el) => { if (window.flFitMath) window.flFitMath(el); };   // lesson.js: a formula wider than its box gets its own scrolling line (FY9's long chains at 390 px, 46.9)
  const rich = (s) => esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  // a solution step: a text, or a list of texts and {h: html} calculation rows (rutiini_sivu.step_parts); the values are filled in the browser
  const stepHtml = (p, fill) => {
    if (!Array.isArray(p)) return '<p>' + rich(fill(p)) + '</p>';
    let out = '', cur = '';
    p.forEach((x) => { if (typeof x === 'string') cur += x; else { if (cur) out += '<p>' + rich(fill(cur)) + '</p>'; cur = ''; out += fill(x.h); } });
    return out + (cur.trim() ? '<p>' + rich(fill(cur)) + '</p>' : '');
  };
  const OPEN = /(?:^|[?&])ratkaisut=1(?:&|$)/.test(location.search);

  // ---- the counters (decision 6) ----
  const read = () => { try { const v = JSON.parse(localStorage.getItem(D.key)); return v && v.v === 1 && v.t && typeof v.t === 'object' ? v : { v: 1, t: {} }; } catch (e) { return { v: 1, t: {} }; } };
  const write = (v) => { try { if (Object.keys(v.t).length) localStorage.setItem(D.key, JSON.stringify(v)); else localStorage.removeItem(D.key); } catch (e) { /* no storage: the page works without */ } };
  const record = (id, first) => {
    const all = read(), c = all.t[id] || { n: 0, ok: 0, viimeiset: [] };
    c.n += 1; c.ok += first ? 1 : 0; c.viimeiset = c.viimeiset.concat(first ? 1 : 0).slice(-D.keep);
    all.t[id] = c; write(all);
  };
  const clearBtn = document.getElementById('rutiini-tyhjenna');
  const showClear = () => { if (!clearBtn) return; let has = false; try { has = localStorage.getItem(D.key) !== null; } catch (e) { has = false; } clearBtn.parentElement.hidden = !has; };

  // ---- a card ----
  const cards = [...document.querySelectorAll('.rutiini-kortti')];
  const draws = [];
  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  cards.forEach((card) => {
    const C = D.cards.find((x) => x.id === card.dataset.id);
    if (!C) return;
    const host = card.querySelector('.rutiini-tehtava'), bags = {};
    const pick = () => {
      const total = C.varianttia.reduce((s, v) => s + v.paino, 0);
      let r = Math.random() * total, v = C.varianttia[0];
      for (const x of C.varianttia) { if (r < x.paino) { v = x; break; } r -= x.paino; }
      if (!bags[v.id] || !bags[v.id].length) bags[v.id] = shuffle(v.rivit.map((_, i) => i));
      return { v, row: v.rivit[bags[v.id].pop()] };
    };
    const counter = card.querySelector('.rutiini-laskuri') || Object.assign(document.createElement('p'), { className: 'rutiini-laskuri' });
    const drawCounter = () => {
      const c = read().t[C.id], l = c ? c.viimeiset : [];
      counter.hidden = !l.length;
      if (l.length) counter.textContent = say(T.counter, { ok: l.reduce((a, b) => a + b, 0), n: l.length });
    };
    const task = () => {
      const { v, row } = pick(), [ctx, vals, ans, sn, errs] = row, tx = (C.tekstit[v.id] || {});
      const choice = Array.isArray(v.vaihtoehdot), labels = tx.vaihtoehdot || {};   // a choice variant: the row's answer is the id of the right option (46.8)
      const here = (x) => x && typeof x === 'object' && !Array.isArray(x) ? (x[ctx] || x['*']) : x;   // a text may differ by context (125.3)
      const nums = Object.fromEntries(Object.entries(vals).map(([k, x]) => [k, fmt(x, D.lang)]));
      const fill = (s) => say(s, Object.assign({}, nums, { a: choice ? say(labels[ans] || '', nums) : fmt(ans, D.lang), sn }));
      const sit = typeof tx.tilanne === 'string' ? tx.tilanne : (tx.tilanne[ctx] || tx.tilanne['*'] || '');
      host.textContent = '';
      const q = document.createElement('div'); q.className = 'rutiini-teksti'; q.tabIndex = -1;
      const pic = v.kuva && tx.kuva_alt ? '<img class="rutiini-kuva" src="' + esc((D.up || '') + v.kuva[0]) + '" width="' + Number(v.kuva[1]) + '" height="' + Number(v.kuva[2]) + '" alt="' + esc(tx.kuva_alt).replace(/"/g, '&quot;') + '">' : '';
      q.innerHTML = '<p>' + rich(fill(sit)) + '</p>' + pic + '<p class="rutiini-kysymys">' + rich(fill(here(tx.kysymys) || '')) + '</p>';
      const qid = card.dataset.id + '-q'; q.id = qid;
      const exact = v.tarkistus === 'tarka' || v.tarkistus === 'tarkka';
      const form = document.createElement('form');
      form.className = 'check'; form.noValidate = true;
      if (choice) {   // radio buttons in a fresh order; the button waits for a choice (no new interface text)
        const order = shuffle(v.vaihtoehdot.map((o) => o[0])), gid = card.dataset.id + '-v';
        form.classList.add('rutiini-valinta');
        form.innerHTML = '<div class="rutiini-vaihtoehdot" role="radiogroup" aria-labelledby="' + qid + '">' + order.map((id, i) => '<label class="rutiini-vaihtoehto"><input type="radio" name="' + gid + '" value="' + esc(id) + '"><span>'
          + rich(fill(labels[id] || id)) + '</span></label>').join('') + '</div><button type="submit" disabled></button><output aria-live="polite"></output>';
        form.addEventListener('change', () => { form.querySelector('button').disabled = false; });
      } else form.innerHTML = '<input type="text" inputmode="' + (v.nappaimisto === 'teksti' ? 'text' : 'decimal') + '" autocomplete="off" enterkeyhint="done" placeholder="?" aria-describedby="' + qid + '">'
        + '<span class="unit">' + (unitTex(v.yksikko) && '$' + unitTex(v.yksikko) + '$') + '</span><button type="submit"></button><output aria-live="polite"></output>';
      form.querySelector('button').textContent = T.check;
      if (!choice) form.querySelector('input').setAttribute('aria-label', say(T.check));
      const input = form.querySelector('input'), out = form.querySelector('output');
      const sol = document.createElement('details'); sol.className = 'solution'; sol.hidden = !OPEN;
      sol.innerHTML = '<summary>' + esc(T.solution) + '</summary><div class="steps">' + (here(tx.ratkaisu) || []).map((p) => stepHtml(p, fill)).join('') + '</div>';
      const again = document.createElement('button'); again.type = 'button'; again.className = 'rutiini-uusi'; again.textContent = T.new;
      host.append(q, form, sol, again, counter);
      typeset(host);
      drawCounter();
      const A = Number(ans), step = choice ? 0 : stepOf(ans), tol = exact ? 0 : 0.02;
      Object.assign(form.dataset, { answer: ans, tol: String(tol), unit: v.yksikko, step: String(step) });   // as every other number task's form (the test reads them)
      if (choice) form.dataset.valinta = '1';
      if (exact) form.dataset.exact = '1';
      const mist = (errs || []).map(([id, a]) => ({ id, value: Number(a), step: stepOf(a) }));
      let tries = 0;
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        if (choice) {
          const on = form.querySelector('input:checked');
          if (!on) return;
          tries += 1;
          let text;
          if (on.value === ans) { text = J.correct; form.classList.add('is-ok'); form.querySelectorAll('input').forEach((x) => { x.disabled = true; }); }
          else { const wrong = (v.vaihtoehdot.find((o) => o[0] === on.value) || [])[1]; text = (wrong && C.virheet[wrong]) || (tries >= 2 ? J.check_give_up : J.check_retry); }
          out.textContent = text; out.dataset.state = on.value === ans ? 'ok' : 'wrong';
          if (text.includes('$')) typeset(out);
          if (tries === 1) { record(C.id, on.value === ans); drawCounter(); showClear(); }
          sol.hidden = false;
          return;
        }
        const j = window.flJudge(input.value, A, tol, v.yksikko, step, exact);
        if (!j) { out.textContent = J.check_number; out.dataset.state = 'hint'; return; }
        if (j.state === 'hint') { out.textContent = J.check_unit_unknown; out.dataset.state = 'hint'; return; }   // a unit virhe.js cannot read (88.1b): no attempt
        tries += 1;
        let text = '';
        if (j.state === 'ok') {
          text = J.correct; form.classList.add('is-ok'); input.setAttribute('aria-invalid', 'false');
          if (tx.sn_huomautus && digits(input.value) && digits(input.value) !== sn) text = say(T.sn_note, { n: sn });
        } else if (j.state === 'close') { text = J.check_near; input.setAttribute('aria-invalid', 'false'); }
        else {
          input.setAttribute('aria-invalid', 'true');
          const m = mist.filter((x) => Math.abs(j.value - x.value) <= Math.max(0.02 * Math.abs(x.value), x.step / 2))
            .sort((x, y) => Math.abs(j.value - x.value) - Math.abs(j.value - y.value))[0];   // two windows can overlap (step / 2): the nearest
          if (m && C.virheet[m.id]) text = C.virheet[m.id];
          else if (j.mistake) text = J['check_mistake_' + j.mistake];
          else if (Math.abs(j.value) > 0 && A !== 0 && (Math.abs(j.value / A) > 900 || Math.abs(A / j.value) > 900)) text = J.check_magnitude;
          else text = tries >= 2 ? J.check_give_up : J.check_retry;
        }
        out.textContent = text; out.dataset.state = j.state;
        if (text.includes('$')) typeset(out);
        if (tries === 1) { record(C.id, j.state === 'ok'); drawCounter(); showClear(); }
        sol.hidden = false;   // Yritä ensin: the model solution after one check
        fitMath(sol);
      });
      again.addEventListener('click', () => { task(); const t = host.querySelector('.rutiini-teksti'); if (t) t.focus(); });
    };
    draws.push(drawCounter);
    task();
  });
  if (clearBtn) clearBtn.addEventListener('click', () => { try { localStorage.removeItem(D.key); } catch (e) { /* none */ } draws.forEach((f) => f()); showClear(); });
  showClear();
})();
