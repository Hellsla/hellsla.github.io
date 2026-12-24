// Interactive space timeline (Transatlantic Space Camp, lesson 1; work queue 71.11 and 75.G). 25 events from 1957 to 2026
// (model.js, window.TimelineData). No canvas, no request outside the page, nothing stored or sent. The texts are English only
// (the course page is English). Parts:
//  - the bar: the year, the era and a count; Play runs a clock from event to event (slow / normal / fast = 3.2 / 1.6 / 0.8 s
//    an event, 40 s for the whole timeline at normal speed); Previous / Next step one event; Restart goes back to 1957;
//  - the scale bar (to scale in years; the list below it has equal gaps) with the cursor;
//  - five theme filters (a button pressed = only events with that theme; none pressed = all events);
//  - the list: each event is a button (aria-expanded) that opens a picture, a text and a credit line with the source. Any
//    number can be open. While the clock runs, later events are dimmed and the current one opens by itself.
// Scrolling moves the year and the cursor to the event in view; an event slides in once when it first comes into view.
// prefers-reduced-motion: no clock, no sliding, no smooth scrolling; the buttons Previous and Next step one event.
// The static figure #fig-timeline stays in the page as the no-JS fallback and is hidden once this script has built the list.
new p5((p) => {
  const DATA = window.TimelineData, EV = DATA.EVENTS;
  const DWELL = { slow: 3.2, normal: 1.6, fast: 0.8 };                         // s an event at each speed
  const reduce = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  const eraOf = (y) => DATA.ERAS.find((e) => y < e[0])[1];
  let root, base, list, items = [], btns = [], panels = [], bYear, bEra, bCount, live, cursor, btnPlay, btnPrev, btnNext, speedBtns = [], themeBtns = [], allBtn;
  let themes = new Set(), speed = 'normal', playing = false, pos = 0, cur = 0, lastT = 0, raf = 0, autoOpen = -1, lock = 0;   // lock: until when the scroll observer is ignored (a scroll the script itself makes)

  const visible = () => EV.map((e, i) => i).filter((i) => themes.size === 0 || EV[i].th.some((t) => themes.has(t)));
  const isOpen = (i) => btns[i].getAttribute('aria-expanded') === 'true';
  const mapX = (t) => ((t - 1957) / (2027 - 1957)) * 100;

  const publish = () => {
    const open = EV.map((e, i) => (isOpen(i) ? e.y + ' ' + e.n : '')).filter(Boolean);
    const vis = visible();
    window.simState = { open: open.join(', '), count: open.length, year: EV[cur].y, current: cur, playing: playing ? 1 : 0, shown: vis.length, total: EV.length,
      themes: [...themes].sort().join(','), speed: DWELL[speed] };
  };
  const setOpen = (i, on) => {
    btns[i].setAttribute('aria-expanded', on ? 'true' : 'false');
    panels[i].hidden = !on; items[i].classList.toggle('is-open', on);
    if (!on && autoOpen === i) autoOpen = -1;
    publish();
  };
  const show = (i, fy) => {                                                       // year, era, cursor and count for event i (fy: fractional year while the clock runs)
    cur = i; const y = fy != null ? fy : EV[i].t;
    bYear.textContent = String(Math.floor(y + 0.0001)); bEra.textContent = eraOf(Math.floor(y + 0.0001));
    cursor.style.left = mapX(y) + '%';
    btns.forEach((b, k) => b.classList.toggle('is-current', k === i));
    publish();
  };
  const announce = () => {                                                        // the one polite message: how many events, and which is current
    const vis = visible(), n = vis.indexOf(cur) + 1;
    live.textContent = (n ? n : 0) + ' of ' + vis.length + ' events: ' + EV[cur].y + ', ' + EV[cur].n;
    bCount.textContent = vis.length < EV.length ? vis.length + ' of ' + EV.length + ' events' : EV.length + ' events';
  };
  const scrollTo = (i) => {                                                      // put the row just under the sticky bar
    const bar = root.querySelector('.tl-bar'), off = (parseFloat(getComputedStyle(bar).top) || 0) + bar.offsetHeight + 12;
    lock = performance.now() + (reduce() ? 250 : 1100);
    window.scrollTo({ top: items[i].getBoundingClientRect().top + window.scrollY - off, behavior: reduce() ? 'auto' : 'smooth' });
  };
  const dim = (idx) => {                                                          // clock mode: events after the current one are dimmed
    const on = playing; list.classList.toggle('tl-clock', on);
    items.forEach((li, k) => li.classList.toggle('is-ahead', on && k > idx));
  };

  const tick = (now) => {
    if (!playing) return;
    const vis = visible(); if (!vis.length) { stop(); return; }
    const dt = Math.max(0, Math.min((now - lastT) / 1000, 0.25)); lastT = now;   // a frame time can be earlier than the click's performance.now()
    pos = Math.min(vis.length - 1, pos + dt / DWELL[speed]);
    const k = Math.floor(pos), f = pos - k, a = EV[vis[k]], b = EV[vis[Math.min(k + 1, vis.length - 1)]];
    const idx = vis[k];
    if (idx !== cur || !items[idx].classList.contains('is-reached')) {
      if (autoOpen >= 0 && autoOpen !== idx) setOpen(autoOpen, false);
      items.forEach((li, q) => li.classList.toggle('is-reached', EV[q].t <= EV[idx].t));
      if (!isOpen(idx)) { setOpen(idx, true); autoOpen = idx; }
      dim(idx); scrollTo(idx);
    }
    show(idx, a.t + (b.t - a.t) * f);
    if (pos >= vis.length - 1) { stop(true); return; }
    raf = requestAnimationFrame(tick);
  };
  const stop = (ended) => {
    playing = false; cancelAnimationFrame(raf); btnPlay.textContent = ended ? 'Play again' : 'Play'; btnPlay.setAttribute('aria-pressed', 'false');
    list.classList.remove('tl-clock'); items.forEach((li) => li.classList.remove('is-ahead')); show(cur); announce();
  };
  const start = () => {
    const vis = visible(); if (!vis.length || reduce()) return;
    if (pos >= vis.length - 1 || btnPlay.textContent === 'Play again') { pos = 0; }
    else { const q = vis.indexOf(cur); if (q >= 0) pos = q; }
    playing = true; btnPlay.textContent = 'Pause'; btnPlay.setAttribute('aria-pressed', 'true'); lastT = performance.now(); raf = requestAnimationFrame(tick); publish();
  };
  const step = (d) => {                                                           // previous (-1) or next (+1) event among the shown ones
    if (playing) stop();
    const vis = visible(); if (!vis.length) return;
    let q = vis.indexOf(cur); if (q < 0) q = vis.findIndex((i) => i >= cur) - (d > 0 ? 1 : 0);
    q = Math.max(0, Math.min(vis.length - 1, (q < 0 ? 0 : q) + d)); const i = vis[q]; pos = q;
    show(i); announce(); scrollTo(i);
  };
  const focusRow = (i) => { btns[i].focus(); };

  const applyFilter = () => {
    const vis = new Set(visible());
    items.forEach((li, i) => { li.hidden = !vis.has(i); });
    themeBtns.forEach(([t, b]) => b.setAttribute('aria-pressed', themes.has(t) ? 'true' : 'false'));
    allBtn.setAttribute('aria-pressed', themes.size === 0 ? 'true' : 'false');
    if (playing) stop();
    if (!vis.has(cur)) { const first = [...vis][0]; if (first != null) show(first); }
    pos = Math.max(0, [...vis].indexOf(cur)); announce(); publish();
  };

  p.setup = () => {
    p.noCanvas(); p.noLoop();
    root = document.getElementById('sim-root'); base = root.dataset.base || '';
    const motionOK = !reduce();

    // the bar
    const bar = el('div', 'tl-bar');
    bYear = el('div', 'tl-year', '1957'); bYear.setAttribute('aria-hidden', 'true');
    const mid = el('div', 'tl-mid'); bEra = el('div', 'tl-era', eraOf(1957)); bCount = el('div', 'tl-count', ''); mid.append(bEra, bCount);
    live = el('div', 'tl-live visually-hidden'); live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite');
    const ctl = el('div', 'tl-ctl');
    btnPlay = el('button', 'tl-btn tl-primary', 'Play'); btnPlay.type = 'button'; btnPlay.setAttribute('aria-pressed', 'false');
    btnPlay.addEventListener('click', () => { if (playing) stop(); else start(); });
    btnPrev = el('button', 'tl-btn', 'Previous'); btnPrev.type = 'button'; btnPrev.addEventListener('click', () => step(-1));
    btnNext = el('button', 'tl-btn', 'Next'); btnNext.type = 'button'; btnNext.addEventListener('click', () => step(1));
    const btnReset = el('button', 'tl-btn', 'Restart'); btnReset.type = 'button';
    btnReset.addEventListener('click', () => { if (playing) stop(); const v = visible(); if (v.length) { pos = 0; show(v[0]); announce(); scrollTo(v[0]); } });
    const sp = el('div', 'tl-speed'); sp.setAttribute('role', 'group'); sp.setAttribute('aria-label', 'Clock speed');
    [['slow', 'Slow'], ['normal', 'Normal'], ['fast', 'Fast']].forEach(([k, t]) => {
      const b = el('button', 'tl-btn tl-seg', t); b.type = 'button'; b.setAttribute('aria-pressed', k === speed ? 'true' : 'false');
      b.addEventListener('click', () => { speed = k; speedBtns.forEach(([q, x]) => x.setAttribute('aria-pressed', q === k ? 'true' : 'false')); publish(); });
      speedBtns.push([k, b]); sp.append(b);
    });
    ctl.append(btnPrev, btnNext, btnReset, sp);
    if (!motionOK) { btnPlay.hidden = true; sp.hidden = true; btnReset.hidden = false; }
    const map = el('div', 'tl-map'); map.setAttribute('aria-hidden', 'true');
    EV.forEach((e) => { const t = el('i', 'tl-tick'); t.style.left = mapX(e.t) + '%'; map.append(t); });
    cursor = el('u', 'tl-cursor'); map.append(cursor, el('span', 'tl-y0', '1957'), el('span', 'tl-y1', '2026'));
    bar.append(bYear, mid, btnPlay, map, live);

    // the filters
    const flt = el('div', 'tl-filters'); flt.setAttribute('role', 'group'); flt.setAttribute('aria-label', 'Show events about');
    allBtn = el('button', 'tl-chip', 'All events'); allBtn.type = 'button'; allBtn.addEventListener('click', () => { themes.clear(); applyFilter(); });
    flt.append(allBtn);
    DATA.THEMES.forEach(([k, t]) => {
      const b = el('button', 'tl-chip tl-th-' + k, t); b.type = 'button'; b.setAttribute('aria-pressed', 'false');
      b.addEventListener('click', () => { if (themes.has(k)) themes.delete(k); else themes.add(k); applyFilter(); });
      themeBtns.push([k, b]); flt.append(b);
    });

    // the list
    list = el('ol', 'stl' + (motionOK ? ' tl-anim' : ''));
    EV.forEach((e, i) => {
      const li = el('li', 'stl-item'); li.dataset.id = e.id;
      const b = el('button', 'stl-btn'); b.type = 'button'; b.id = 'stl-b' + i; b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', 'stl-p' + i);
      b.innerHTML = '<span class="stl-dot" aria-hidden="true"></span><span class="stl-year"></span><span class="stl-txt"><strong></strong><span></span></span>';
      b.querySelector('.stl-year').textContent = e.y; b.querySelector('strong').textContent = e.n; b.querySelector('.stl-txt > span').textContent = e.s;
      const pan = el('div', 'stl-panel'); pan.id = 'stl-p' + i; pan.hidden = true;
      const fig = el('figure', 'stl-fig');
      const img = document.createElement('img'); img.src = base + 'img/' + e.img; img.width = e.w; img.height = e.h; img.alt = e.alt; img.decoding = 'async'; img.loading = 'lazy';
      const cap = el('figcaption'); cap.append(document.createTextNode(e.c.trim() + ' Facts and date (' + e.d + '): ' + e.src.who + ', “' + e.src.title + '”, checked ' + DATA.CHECKED + '. '));
      const a = el('a', null, 'Open the page'); a.href = e.src.url; a.target = '_blank'; a.rel = 'noopener';
      const hid = el('span', 'visually-hidden', ' (opens in a new tab)'); cap.append(a, hid);
      fig.append(img, cap);
      const tx = el('p', 'stl-text'); tx.textContent = e.x; const dt = el('p', 'stl-date', e.d);
      pan.append(fig, el('div', 'stl-body')); pan.querySelector('.stl-body').append(dt, tx);
      b.addEventListener('click', () => { if (playing) stop(); const on = !isOpen(i); setOpen(i, on); if (on) { show(i); announce(); } });
      b.addEventListener('keydown', (ev) => {
        const vis = visible(), q = vis.indexOf(i);
        const go = ev.key === 'ArrowDown' || ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowUp' || ev.key === 'ArrowLeft' ? -1 : 0;
        if (go) { ev.preventDefault(); const t = vis[(q + go + vis.length) % vis.length]; focusRow(t); }
        else if (ev.key === 'Home') { ev.preventDefault(); focusRow(vis[0]); }
        else if (ev.key === 'End') { ev.preventDefault(); focusRow(vis[vis.length - 1]); }
        else if (ev.key === 'Escape' && isOpen(i)) { ev.preventDefault(); setOpen(i, false); }
      });
      btns.push(b); panels.push(pan); items.push(li); li.append(b, pan); list.append(li);
    });
    root.append(bar, ctl, flt, list);
    show(0); announce(); applyFilter();

    // scrolling moves the year; an event slides in once
    if ('IntersectionObserver' in window) {
      const band = new IntersectionObserver((es) => {
        if (playing || performance.now() < lock) return;
        const hit = es.filter((x) => x.isIntersecting).map((x) => items.indexOf(x.target)).sort((a, b) => a - b);
        if (hit.length) { show(hit[0]); }
      }, { rootMargin: '-30% 0px -60% 0px' });
      items.forEach((li) => band.observe(li));
      if (motionOK) {
        const enter = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { x.target.classList.add('is-in'); enter.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px' });
        items.forEach((li) => enter.observe(li));
      }
    }
    const f = document.getElementById('fig-timeline'); if (f) f.hidden = true;
  };
  p.draw = () => {};
});
