/* Poista kaikki oppimistietoni (work queue 88.8, B 416): the button on Tietosuoja that clears this browser's learning data.
   It asks twice: the first button opens a panel that says what goes and what stays and offers the whole-work file (kaikki.js)
   and the progress backup (edistyminen.js); the last button works only after the box is ticked. Nothing is sent anywhere.

   RULES is the inventory of every key, database and cache the site keeps in a browser. A key is removed only when a remove
   rule matches and no keep rule does (keep wins), so anything this list does not know is left alone. scripts/test_poista.py
   reads the list and fails when the code uses a key that is not on it: a new key is added here and to the privacy page. */
(() => {
  const R = /*RULES*/{
    "remove": {
      "local": ["^fl:", "^fx:", "^ruukkilabra:"],
      "session": ["^ruukkilabra:"],
      "db": ["^ruukkilabra-ratkaisut$"]
    },
    "keep": {
      "local": [["^ruukkilabra:arviointi:", "the teacher's grading page: students' submissions and points"],
                ["^kiviruukki\\.", "Ruukkitaulu (the teacher's classroom screen), the name list included"],
                ["^luokka:", "the classroom timer's own schedules"],
                ["^fl-ra-", "read-aloud settings"],
                ["^rl-lang$", "a slide show's language"],
                ["^MathJax-Menu-Settings$", "the formula menu's settings"],
                ["^kasitetakomo-mode$", "an old card direction setting, only read"]],
      "db": [["^ruukkilabra-arviointi$", "the teacher's grading page"],
             ["^kiviruukki-classroom$", "Ruukkitaulu's boards"]],
      "cache": [["^fl-sw-", "the site's own pages, for use without a network"],
                ["^fl-tts-", "the read-aloud speech model"]]
    }
  }/*END RULES*/;

  const host = document.getElementById('poista-tiedot');
  if (!host) return;
  const T = (() => { try { return JSON.parse(document.getElementById('fl-kaikki').textContent); } catch (e) { return {}; } })();
  if (!T.poista_button) return;
  const test = (rules, k) => (rules || []).some((r) => new RegExp(Array.isArray(r) ? r[0] : r).test(k));
  const gone = (area, k) => !test(R.keep[area], k) && test(R.remove[area], k);
  const drop = (store, area) => {
    const keys = [];
    for (let i = 0; i < store.length; i++) keys.push(store.key(i));
    keys.filter((k) => gone(area, k)).forEach((k) => store.removeItem(k));
  };
  const erase = async () => {
    // the database first: were it to fail, the rest is still cleared and the failure is told
    let dbFailed = false;
    try { if (window.indexedDB) await window.flPadStore.clear(); } catch (e) { dbFailed = true; }
    drop(localStorage, 'local');
    drop(sessionStorage, 'session');
    if (dbFailed) throw new Error('db');
  };

  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const btn = (cls, text) => { const b = el('button', 'pad-btn ' + cls, text); b.type = 'button'; return b; };
  const start = btn('poista-start', T.poista_button);
  const panel = el('div', 'poista-panel'); panel.id = 'poista-paneeli'; panel.hidden = true;
  panel.setAttribute('role', 'region'); panel.setAttribute('aria-labelledby', 'poista-otsikko');
  start.setAttribute('aria-expanded', 'false'); start.setAttribute('aria-controls', panel.id);
  const title = el('h3', 'poista-title', T.poista_title); title.id = 'poista-otsikko'; title.tabIndex = -1;
  const files = el('div', 'work-row');
  const whole = btn('palautus-btn', T.kaikki_save), progress = btn('palautus-btn', T.siirto_save);
  files.append(whole, progress);
  const label = el('label', 'poista-ok'), box = el('input'); box.type = 'checkbox'; label.append(box, el('span', null, T.poista_ok));
  const act = el('div', 'work-row'), go = btn('poista-go', T.poista_go), no = btn('poista-cancel', T.siirto_cancel);
  go.disabled = true; act.append(go, no);
  panel.append(title, el('p', null, T.poista_gone), el('p', null, T.poista_stay), el('p', null, T.poista_file), files,
    el('p', null, T.poista_tabs), label, act);
  const status = el('p', 'pad-status'); status.setAttribute('aria-live', 'polite');
  const say = (t, state) => { status.textContent = t; if (state) status.dataset.state = state; else delete status.dataset.state; };

  const close = () => { panel.hidden = true; box.checked = false; go.disabled = true; start.setAttribute('aria-expanded', 'false'); say(''); start.focus(); };
  start.addEventListener('click', () => {
    if (!panel.hidden) { close(); return; }
    say(''); panel.hidden = false; start.setAttribute('aria-expanded', 'true'); title.focus();
  });
  no.addEventListener('click', close);
  panel.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
  box.addEventListener('change', () => { go.disabled = !box.checked; });
  const save = async (b, work) => {
    b.disabled = true;
    try { if ((await work()) === false) say(T.siirto_empty, 'no'); else say(''); } catch (e) { say(e && e.user ? e.message : T.palautus_failed, 'no'); } finally { b.disabled = false; }
  };
  whole.addEventListener('click', () => save(whole, () => window.flKaikki.save()));
  progress.addEventListener('click', () => save(progress, () => window.flEdistyminen.save()));
  go.addEventListener('click', async () => {
    if (!box.checked) return;
    go.disabled = true; say(T.palautus_busy);
    try {
      await erase();
      try { sessionStorage.setItem('ruukkilabra:poista-viesti', T.poista_done); } catch (e) { /* the page says nothing after the reload */ }
      location.reload();
    } catch (e) { say(T.poista_failed, 'no'); go.disabled = false; }
  });
  host.append(start, panel, status); host.hidden = false;
  try { const m = sessionStorage.getItem('ruukkilabra:poista-viesti'); if (m) { sessionStorage.removeItem('ruukkilabra:poista-viesti'); setTimeout(() => say(m, 'ok'), 0); } } catch (e) { /* none */ }
})();
