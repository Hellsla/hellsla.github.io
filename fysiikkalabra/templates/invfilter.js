/* FY9's course page (work queue 68.1): the topic tiles are open on a wide screen; on a phone every one but the first is closed, and a wide window opens them all again. */
(function () {
  const tiles = [...document.querySelectorAll('.fy9-topic')];
  if (!tiles.length) return;
  const mq = window.matchMedia('(max-width: 43.99rem)');
  const set = () => tiles.forEach((d, i) => { d.open = !mq.matches || i === 0; });
  set();
  if (mq.addEventListener) mq.addEventListener('change', set);
  tiles.forEach((d) => d.querySelector('summary').addEventListener('click', (e) => { if (!mq.matches) e.preventDefault(); }));
})();
/* The investigation bank of a course page (scripts/investigations.py bank, teacher 2026-10-31): a search field and
   its selects narrow the list in place (also the YO-sekoitin, scripts/mixer.py, which adds a random pick), without reloading. Without scripts the form stays hidden and every
   investigation shows; "Näytä kaikki" (the form's reset) shows them all again. The count is announced politely.

   The library (work queue 69.4, scripts/mixer.py): a form with data-shards is lazy. The list stays empty and the prompt shows until a
   search word or a filter is set (or "Arvo kolme tehtävää" is pressed); then the units' parts (data-shards, one small JSON each, the
   FY9 short tasks) are fetched once, in parallel, and only now, never with the page; the matching tasks show PAGE tasks at a time
   (easiest tier first) and "Näytä 10 lisää" adds the next ones; "Näytä kaikki" (the reset) clears the filters and lists the whole library the same way. Nothing is stored and nothing is sent: the word and the filters never
   leave the page. A part that cannot be fetched (the page opened from a file) shows the form's own message and the embedded tasks still work. */
(function () {
  const form = document.getElementById('bank-filter');
  const list = document.getElementById('bank-list');
  if (!form || !list) return;
  let items = [...list.querySelectorAll('.bank-item')];
  const lazy = !!form.dataset.shards;        // the library of 69.4
  const PAGE = Number(form.dataset.page) || 10;
  const more = document.getElementById('bank-more');
  const prompt = document.getElementById('bank-prompt');
  let limit = PAGE, loaded = false, loading = null, failed = false, all = false;   // all: "Näytä kaikki" was pressed, the whole library shows 10 at a time
  const labels = [...list.querySelectorAll('[data-topic-label]')];
  const count = document.getElementById('bank-count');
  const none = document.getElementById('bank-none');
  const norm = (s) => s.toLowerCase().normalize('NFC').trim();
  // every select of the form filters on the item's data attribute of the same name (space-separated values)
  const selects = [...form.querySelectorAll('select')];
  const random = form.querySelector('[data-random]');
  let picked = null;                       // "Arvo n tehtävää": a random set among the matching items, until the filters change
  function matches(li, q) {
    return (!q || q.split(/\s+/).every((w) => li.dataset.words.includes(w)))
      && selects.every((s) => !s.value || (li.dataset[s.name] || '').split(' ').includes(s.value))
      && (!picked || picked.has(li));
  }
  function apply() {
    const q = norm(form.q.value);
    let shown = 0, found = 0;
    const active = !lazy || all || !!q || picked || selects.some((s) => s.value);
    for (const li of items) {
      const ok = active && matches(li, q);
      if (ok) found++;
      // the library shows the first `limit` matches; an ordinary bank shows every match
      const vis = ok && (!lazy || found <= limit);
      li.hidden = !vis; shown += vis;
    }
    // a bank in topic sections (FY10, scripts/cardgrid.py theme_row; teacher 2026-11-10): each topic is a row of its own
    // over its cards; a topic with no card shown is hidden with its row, and the row's count follows what is shown
    for (const lab of labels) {
      const n = items.filter((li) => !li.hidden && li.dataset.topic === lab.dataset.topicLabel).length;
      lab.hidden = n === 0;
      const jump = document.querySelector(`.kaava-nav a[href="#${lab.dataset.topicLabel}"]`);   // the gallery's module links (B 1035): none for a module without a match
      if (jump) jump.parentElement.hidden = n === 0;
      const c = lab.querySelector('[data-topic-count]');
      if (c) c.textContent = (n === 1 ? c.dataset.one : c.dataset.other).replace('{{n}}', n);
    }
    if (lazy) {
      if (prompt) prompt.hidden = active;
      list.hidden = shown === 0;
      none.hidden = !active || found > 0 || failed || !loaded;
      if (more) more.hidden = found <= shown;
      count.textContent = !active || !loaded ? '' : failed ? (JSON.parse(form.dataset.t || '{}')).fail || '' : count.dataset.template.replace('{shown}', shown).replace('{total}', found);
      return;
    }
    none.hidden = shown > 0;
    count.textContent = count.dataset.template.replace('{shown}', shown).replace('{total}', items.length);
  }
  // the library's parts: fetched once, on the first search or filter; the new tasks join the embedded ones, easiest tier first
  function load() {
    if (loaded || !lazy) return Promise.resolve();
    if (loading) return loading;
    const T = JSON.parse(form.dataset.t || '{}');
    const parts = JSON.parse(form.dataset.shards);
    const mk = (r) => {
      const li = document.createElement('li');
      li.className = 'live bank-item';
      li.dataset.module = r.o.join(' '); li.dataset.tag = r.c.join(' '); li.dataset.tier = r.r;
      li.dataset.kind = r.k === 'numeric' ? 'calc' : '';
      li.dataset.words = [r.t, r.w].concat(r.c.map((c) => (T.comp || {})[c] || c), r.s).join(' ').toLowerCase();
      const a = document.createElement('a'); a.href = r.h; a.textContent = r.t; li.appendChild(a);
      const meta = document.createElement('span'); meta.className = 'bank-meta';
      const add = (cls, txt) => { const e = document.createElement('span'); e.className = cls; e.textContent = txt; meta.appendChild(e); };
      add('bank-topic', r.w);
      add('bank-level', (T.tier || {})[r.r] + ' · ' + (T.min || '{n}').replace('{n}', r.m));
      add('bank-modes', r.c.map((c) => (T.comp || {})[c] || c).join(', '));
      if (r.s.length) add('bank-mods', r.s.join(', '));
      li.appendChild(meta);
      return li;
    };
    loading = Promise.all(parts.map((p) => fetch(p.url).then((res) => { if (!res.ok) throw new Error(res.status); return res.json(); })))
      .then((all) => {
        const made = [].concat(...all).map((r) => ({ li: mk(r), tier: r.r }));
        const rank = (li) => Number(li.dataset.tier) || 3;
        const merged = items.map((li) => ({ li, tier: rank(li) })).concat(made);
        merged.sort((x, y) => x.tier - y.tier);    // stable: the page order stays inside a tier
        items = merged.map((m) => m.li);
        const frag = document.createDocumentFragment();
        for (const li of items) frag.appendChild(li);
        list.appendChild(frag);
        loaded = true;
      })
      .catch(() => { failed = true; loaded = true; })
      .then(() => { loading = null; });
    return loading;
  }
  if (random) random.addEventListener('click', () => {
    if (lazy && !loaded) { load().then(() => random.click()); return; }
    picked = null; limit = Infinity; apply();
    const q0 = norm(form.q.value), pool = lazy ? items.filter((li) => matches(li, q0)) : items.filter((li) => !li.hidden);
    for (let i = pool.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [pool[i], pool[j]] = [pool[j], pool[i]]; }
    picked = new Set(pool.slice(0, Number(random.dataset.random) || 3)); limit = PAGE; apply();
  });
  if (more) more.addEventListener('click', () => { limit += PAGE; apply(); });
  form.hidden = false;
  const changed = () => { picked = null; limit = PAGE; apply(); if (lazy && !loaded && (all || form.q.value.trim() || selects.some((s) => s.value))) load().then(apply); };
  form.addEventListener('input', changed);
  form.addEventListener('change', changed);
  form.addEventListener('submit', (ev) => { ev.preventDefault(); apply(); });
  form.addEventListener('reset', () => { all = lazy; setTimeout(changed, 0); });
  apply();
})();
