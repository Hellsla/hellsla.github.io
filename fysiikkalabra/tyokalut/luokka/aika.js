/* Time tools: timer, stopwatch and lesson pacing (work queue 79.2, teacher 2026-12-12, BRIEF.md item 3 A–C).
   One file for the three pages (ajastin, sekuntikello, rytmitys; fi in tyokalut/luokka/, en in tyokalut/luokka/en/); the page
   says which with <body data-tool>. Static and local: no request, no CDN, no analytics.
   Time is the real clock, never a counter of ticks: the timer keeps its end time (Date.now), the stopwatch and the pacing
   keep a start time, so a hidden tab, a slow computer or a sleeping screen cannot make them wrong; every tick and every
   return to the tab only recomputes the display from the clock.
   Storage: nothing, except the lesson-pacing templates under the one key luokka:v1:rytmitys, and only when the teacher presses
   Save (the list is read when the page opens, never written otherwise). A storage that is not available is not an error. */
(() => {
  'use strict';
  const LANG = document.documentElement.lang === 'en' ? 'en' : 'fi';
  const TOOL = document.body.getAttribute('data-tool');
  const host = document.querySelector('[data-luokka-tool]');
  if (!host) return;

  const S = {
    fi: {
      start: 'Käynnistä', pause: 'Pysäytä', resume: 'Jatka', reset: 'Nollaa', fs: 'Koko näyttö', fsExit: 'Poistu koko näytöstä',
      sound: 'Äänimerkki', min: 'min', hint: 'Näppäimet: Välilyönti käynnistää ja pysäyttää, F koko näyttö.',
      tPick: 'Valitse aika', tFree: 'Vapaa aika', tMin: 'Minuutit', tSec: 'Sekunnit', tSet: 'Aseta', tNeed: 'Anna aika, esimerkiksi 3 min.',
      tAdd1: 'Lisää 1 minuutti', tAdd5: 'Lisää 5 minuuttia', tDone: 'Aika loppui', tDoneSay: 'Aika loppui.', tRun: 'Ajastin käynnissä.',
      tPaused: 'Ajastin pysäytetty.', tReset: 'Ajastin nollattu.', tName: 'Ajastin', tLeft: 'Jäljellä',
      swLap: 'Väliaika', swExport: 'Vie CSV', swExp: 'Koenäkymä', swName: 'Sekuntikello', swLaps: 'Väliajat', swN: 'Nro', swGap: 'Väli', swAll: 'Aika',
      swCount: 'Mittauksia', swMean: 'Keskiarvo', swMinMax: 'Pienin – suurin', swSay: 'Pysäytetty:', swNone: 'Ei väliaikoja vielä.',
      swTip: 'Käsin mitattu aika on epätarkka (reaktioaika noin 0,2 s). Mittaa monta jaksoa ja laske keskiarvo.',
      swHint: 'Näppäimet: Välilyönti käynnistää ja pysäyttää, L väliaika, F koko näyttö.',
      pName: 'Oppitunnin rytmitys', pPhases: 'Vaiheet', pPhase: 'Vaihe', pName1: 'Vaiheen nimi', pMin: 'Minuutit', pAdd: 'Lisää vaihe', pUp: 'Siirrä ylös', pDown: 'Siirrä alas', pDel: 'Poista vaihe',
      pTotal: 'Yhteensä', pBegin: 'Aloita oppitunti', pEdit: 'Muokkaa', pNext: 'Seuraava vaihe', pPrev: 'Edellinen vaihe', pNow: 'Nyt', pNextUp: 'Seuraavaksi',
      pLast: 'Viimeinen vaihe', pTotalLeft: 'Oppitunnista jäljellä', pEnds: 'päättyy klo', pOver: 'Oppitunti päättyi', pDoneSt: 'Valmis', pNowSt: 'Nyt', pNextSt: 'Seuraavaksi',
      pTpl: 'Pohjat', pTplName: 'Pohjan nimi', pSave: 'Tallenna pohja', pOpen: 'Avaa', pRemove: 'Poista', pClear: 'Poista kaikki pohjat', pNoTpl: 'Ei tallennettuja pohjia.',
      pPriv: 'Pohja tallentuu vain tämän laitteen selaimeen, kun painat Tallenna.', pSaved: 'Pohja tallennettu.', pNoStore: 'Selain ei salli tallennusta.',
      pConfirm: 'Poistetaanko kaikki tallennetut pohjat tästä selaimesta?', pNeedName: 'Anna pohjalle nimi.', pChange: 'Vaihe vaihtui:',
      pSoundHint: 'Äänimerkki vaiheen vaihtuessa', pDefault: ['Aloitus', 'Teoria', 'Parikeskustelu', 'Harjoittelu', 'Kokeellinen työ', 'Yhteenveto'], pNew: 'Uusi vaihe',
    },
    en: {
      start: 'Start', pause: 'Pause', resume: 'Resume', reset: 'Reset', fs: 'Full screen', fsExit: 'Exit full screen',
      sound: 'Sound signal', min: 'min', hint: 'Keys: Space starts and stops, F full screen.',
      tPick: 'Pick a time', tFree: 'Any time', tMin: 'Minutes', tSec: 'Seconds', tSet: 'Set', tNeed: 'Enter a time, for example 3 min.',
      tAdd1: 'Add 1 minute', tAdd5: 'Add 5 minutes', tDone: 'Time is up', tDoneSay: 'Time is up.', tRun: 'Timer running.',
      tPaused: 'Timer paused.', tReset: 'Timer reset.', tName: 'Timer', tLeft: 'Left',
      swLap: 'Lap', swExport: 'Export CSV', swExp: 'Experiment view', swName: 'Stopwatch', swLaps: 'Laps', swN: 'No.', swGap: 'Lap time', swAll: 'Time',
      swCount: 'Measurements', swMean: 'Mean', swMinMax: 'Smallest – largest', swSay: 'Stopped:', swNone: 'No laps yet.',
      swTip: 'A time measured by hand is not exact (reaction time about 0.2 s). Measure many periods and take the mean.',
      swHint: 'Keys: Space starts and stops, L lap, F full screen.',
      pName: 'Lesson pacing', pPhases: 'Phases', pPhase: 'Phase', pName1: 'Phase name', pMin: 'Minutes', pAdd: 'Add phase', pUp: 'Move up', pDown: 'Move down', pDel: 'Delete phase',
      pTotal: 'Total', pBegin: 'Start the lesson', pEdit: 'Edit', pNext: 'Next phase', pPrev: 'Previous phase', pNow: 'Now', pNextUp: 'Next',
      pLast: 'Last phase', pTotalLeft: 'Left of the lesson', pEnds: 'ends at', pOver: 'The lesson is over', pDoneSt: 'Done', pNowSt: 'Now', pNextSt: 'Next',
      pTpl: 'Templates', pTplName: 'Template name', pSave: 'Save template', pOpen: 'Open', pRemove: 'Delete', pClear: 'Delete all templates', pNoTpl: 'No saved templates.',
      pPriv: 'A template is saved only in this device’s browser, when you press Save.', pSaved: 'Template saved.', pNoStore: 'The browser does not allow saving.',
      pConfirm: 'Delete all saved templates from this browser?', pNeedName: 'Give the template a name.', pChange: 'Phase changed:',
      pSoundHint: 'Sound signal when the phase changes', pDefault: ['Start', 'Theory', 'Pair discussion', 'Practice', 'Experiment', 'Summary'], pNew: 'New phase',
    },
  }[LANG];

  // ---- small helpers ----
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const $ = (sel, root) => (root || host).querySelector(sel);
  const $$ = (sel, root) => [...(root || host).querySelectorAll(sel)];
  const svg = (d) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${d}</svg>`;
  const I = {
    play: svg('<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>'), pause: svg('<path d="M8 5v14M16 5v14" stroke-width="3.2"/>'),
    reset: svg('<path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v5h5"/>'), full: svg('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'),
    flag: svg('<path d="M6 21V4M6 5h12l-2.5 4 2.5 4H6"/>'), down: svg('<path d="M12 4v13M6 12l6 6 6-6"/>'), next: svg('<path d="M5 5l9 7-9 7zM18 5v14"/>'),
    prev: svg('<path d="M19 5l-9 7 9 7zM6 5v14"/>'), edit: svg('<path d="M4 20l1-5L16 4l4 4L9 19z"/>'), up: svg('<path d="M12 20V7M6 12l6-6 6 6"/>'), del: svg('<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>'),
    plus: svg('<path d="M12 5v14M5 12h14"/>'), save: svg('<path d="M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6"/>'), exp: svg('<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>'),
  };
  const pad = (n, w = 2) => String(Math.floor(n)).padStart(w, '0');
  // a count-down shows the whole second still to go (5:00 until one second has passed)
  const fmtDown = (ms) => { const s = Math.max(0, Math.ceil(ms / 1000 - 1e-9)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return h ? `${h}:${pad(m)}:${pad(s % 60)}` : `${m}:${pad(s % 60)}`; };
  const fmtUp = (ms) => { const c = Math.floor(Math.max(0, ms) / 10), s = Math.floor(c / 100), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60); return (h ? `${h}:${pad(m)}:` : `${m}:`) + `${pad(s % 60)}${LANG === 'fi' ? ',' : '.'}${pad(c % 100)}`; };
  const num = (x, d = 2) => x.toFixed(d).replace('.', LANG === 'fi' ? ',' : '.');
  const live = (t) => { const e = $('[data-r="live"]'); if (e) { e.textContent = ''; setTimeout(() => { e.textContent = t; }, 30); } };
  const setTitle = (t) => { document.title = t ? `${t} – ${S[{ ajastin: 'tName', sekuntikello: 'swName', rytmitys: 'pName' }[TOOL]]} – ${(window.Luokka && window.Luokka.title) || ''}` : TITLE0; };
  const TITLE0 = document.title;

  // ---- the sound signal: Web Audio, made only after a click (browsers refuse earlier), three short beeps ----
  let actx = null;
  function audio() {
    if (!actx) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; try { actx = new C(); } catch (e) { return null; } }
    if (actx.state === 'suspended' && actx.resume) actx.resume().catch(() => {});
    return actx;
  }
  function beep(n) {
    const c = audio(); if (!c) return;
    for (let i = 0; i < n; i++) {
      const o = c.createOscillator(), g = c.createGain(), t = c.currentTime + i * 0.4;
      o.type = 'sine'; o.frequency.value = 880; g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.25, t + 0.03); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.28);
      o.connect(g); g.connect(c.destination); o.start(t); o.stop(t + 0.3);
    }
  }

  // ---- full screen: the browser's own, with a plain fixed layer as the fall-back ----
  function fullscreen(box, btn) {
    const set = (on) => { box.classList.toggle('is-full', on); btn.setAttribute('aria-pressed', on ? 'true' : 'false'); btn.querySelector('span').textContent = on ? S.fsExit : S.fs; };
    const isOn = () => box.classList.contains('is-full');
    btn.addEventListener('click', () => toggle());
    function toggle() {
      if (isOn()) { if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {}); set(false); }
      else { set(true); if (box.requestFullscreen) box.requestFullscreen().catch(() => {}); }
    }
    document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && isOn()) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOn() && !document.fullscreenElement) set(false); });
    return toggle;
  }
  const fsButton = () => `<button type="button" class="btn" data-r="fs" aria-pressed="false">${I.full}<span>${S.fs}</span></button>`;
  const soundBox = (label) => `<label class="check"><input type="checkbox" data-r="sound"> ${esc(label || S.sound)}</label>`;
  // shortcuts act only when no control has the focus (a button keeps its own Space)
  function keys(map) {
    document.addEventListener('keydown', (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const t = e.target; if (t && t !== document.body && /^(INPUT|TEXTAREA|SELECT|BUTTON|A|SUMMARY)$/.test(t.tagName)) return;
      const f = map[e.key === ' ' ? ' ' : e.key.toLowerCase()]; if (f) { e.preventDefault(); f(); }
    });
  }
  const onVisible = (f) => { document.addEventListener('visibilitychange', f); window.addEventListener('focus', f); window.addEventListener('pageshow', f); };

  // =====================================================================================================
  // A. timer
  // =====================================================================================================
  function timer() {
    const PRESETS = [1, 2, 5, 10, 15, 20, 30, 45];
    host.innerHTML =
      `<section class="box" id="box" aria-label="${esc(S.tName)}"><div class="stage">
        <div class="dial" data-r="dial"><svg viewBox="0 0 100 100" aria-hidden="true"><circle class="trk" cx="50" cy="50" r="45"/><circle class="arc" data-r="arc" cx="50" cy="50" r="45"/></svg>
          <div class="read"><div class="time" role="timer" aria-live="off" data-r="time">5:00</div><div class="flag" data-r="flag"></div></div></div>
        <p class="sr" role="status" data-r="live"></p>
        <div class="controls"><button type="button" class="btn primary big" data-r="go"></button><button type="button" class="btn big" data-r="reset">${I.reset}<span>${S.reset}</span></button>
          <button type="button" class="btn big" data-r="add1" aria-label="${esc(S.tAdd1)}">+1 ${S.min}</button><button type="button" class="btn big" data-r="add5" aria-label="${esc(S.tAdd5)}">+5 ${S.min}</button>
          ${fsButton()}${soundBox()}</div></div>
        <div class="setup"><div><h2>${S.tPick}</h2><div class="chips" role="group" aria-label="${esc(S.tPick)}">${PRESETS.map((m) => `<button type="button" class="btn" data-min="${m}" aria-pressed="false">${m} ${S.min}</button>`).join('')}</div></div>
          <form class="free" data-r="free" novalidate><h2 class="sr">${S.tFree}</h2>
            <label>${S.tMin}<input type="number" inputmode="numeric" min="0" max="999" value="0" data-r="fm"></label><label>${S.tSec}<input type="number" inputmode="numeric" min="0" max="59" value="0" data-r="fs2"></label>
            <button type="submit" class="btn">${S.tSet}</button><p class="msg err" data-r="err" role="alert"></p></form></div>
        <p class="hint">${S.hint}</p></section>`;
    const box = $('#box'), time = $('[data-r="time"]'), arc = $('[data-r="arc"]'), dial = $('[data-r="dial"]'), flag = $('[data-r="flag"]'), go = $('[data-r="go"]');
    const C = 2 * Math.PI * 45; arc.style.strokeDasharray = C;
    let total = 5 * 60000, base = total, left = total, endAt = null, state = 'idle', endTimer = null;   // base = the chosen time, total = with the added time   // state: idle | running | paused | done
    const now = () => Date.now();
    const toggleFs = fullscreen(box, $('[data-r="fs"]'));

    function render() {
      if (state === 'running') left = Math.max(0, endAt - now());
      time.textContent = fmtDown(left);
      arc.style.strokeDashoffset = C * (1 - (total ? left / total : 0));
      dial.classList.toggle('done', state === 'done');
      flag.textContent = state === 'done' ? S.tDone : '';
      go.innerHTML = state === 'running' ? `${I.pause}<span>${S.pause}</span>` : `${I.play}<span>${state === 'paused' ? S.resume : S.start}</span>`;
      $('[data-r="reset"]').disabled = state === 'idle' && left === total;
      $$('[data-min]').forEach((b) => b.setAttribute('aria-pressed', String(+b.dataset.min * 60000 === total)));
      setTitle(state === 'running' || state === 'paused' ? fmtDown(left) : '');
    }
    function finish() {
      if (state !== 'running') return;
      state = 'done'; left = 0; clearTimeout(endTimer); render(); live(S.tDoneSay);
      if ($('[data-r="sound"]').checked) beep(3);
    }
    function arm() { clearTimeout(endTimer); endTimer = setTimeout(tick, Math.max(0, endAt - now()) + 20); }
    function tick() { if (state === 'running') { if (endAt - now() <= 0) finish(); else render(); } }
    function setTotal(ms) { base = total = left = ms; state = 'idle'; endAt = null; clearTimeout(endTimer); render(); }
    function start() {
      if ($('[data-r="sound"]').checked) audio();
      if (state === 'running') { left = Math.max(0, endAt - now()); state = 'paused'; clearTimeout(endTimer); live(S.tPaused); }
      else { if (state === 'done' || left <= 0) left = total = base; endAt = now() + left; state = 'running'; arm(); live(S.tRun); }
      render();
    }
    function add(min) {
      const ms = min * 60000;
      if (state === 'running') { endAt += ms; total += ms; arm(); }
      else if (state === 'done') { total = ms; left = ms; endAt = now() + ms; state = 'running'; arm(); }
      else { total += ms; left += ms; }
      render();
    }
    go.addEventListener('click', start);
    $('[data-r="reset"]').addEventListener('click', () => { setTotal(base); live(S.tReset); });
    $('[data-r="add1"]').addEventListener('click', () => add(1));
    $('[data-r="add5"]').addEventListener('click', () => add(5));
    $$('[data-min]').forEach((b) => b.addEventListener('click', () => { setTotal(+b.dataset.min * 60000); }));
    $('[data-r="sound"]').addEventListener('change', (e) => { if (e.target.checked) { audio(); beep(1); } });
    $('[data-r="free"]').addEventListener('submit', (e) => {
      e.preventDefault();
      const m = parseInt($('[data-r="fm"]').value, 10) || 0, s = parseInt($('[data-r="fs2"]').value, 10) || 0, ms = (Math.min(999, Math.max(0, m)) * 60 + Math.min(59, Math.max(0, s))) * 1000;
      $('[data-r="err"]').textContent = ms > 0 ? '' : S.tNeed;
      if (ms > 0) setTotal(ms);
    });
    keys({ ' ': start, f: toggleFs });
    setInterval(tick, 250); onVisible(tick);
    render();
  }

  // =====================================================================================================
  // B. stopwatch
  // =====================================================================================================
  function stopwatch() {
    host.innerHTML =
      `<section class="box sw" id="box" aria-label="${esc(S.swName)}"><div class="stage">
        <div class="face"><div class="time" role="timer" aria-live="off" data-r="time">0:00,00</div></div>
        <p class="sr" role="status" data-r="live"></p>
        <div class="controls"><button type="button" class="btn primary big" data-r="go"></button><button type="button" class="btn big" data-r="lap">${I.flag}<span>${S.swLap}</span></button>
          <button type="button" class="btn big" data-r="reset">${I.reset}<span>${S.reset}</span></button>
          <button type="button" class="btn" data-r="exp" aria-pressed="false">${I.exp}<span>${S.swExp}</span></button>
          <button type="button" class="btn" data-r="csv">${I.down}<span>${S.swExport}</span></button>${fsButton()}</div>
        <dl class="stats" data-r="stats"></dl><p class="tip">${esc(S.swTip)}</p>
        <div class="lapwrap" data-r="wrap"></div></div>
        <p class="hint">${S.swHint}</p></section>`;
    const box = $('#box'), time = $('[data-r="time"]'), go = $('[data-r="go"]');
    let acc = 0, t0 = null, laps = [], timerId = null;   // laps: the total time of each lap, ms
    const now = () => performance.now();
    const elapsed = () => acc + (t0 === null ? 0 : now() - t0);
    const toggleFs = fullscreen(box, $('[data-r="fs"]'));

    function table() {
      if (!laps.length) return `<p class="msg">${S.swNone}</p>`;
      const rows = laps.map((t, i) => [i + 1, t - (i ? laps[i - 1] : 0), t]).reverse();
      return `<table class="laps"><caption>${S.swLaps}</caption><thead><tr><th scope="col">${S.swN}</th><th scope="col">${S.swGap}</th><th scope="col">${S.swAll}</th></tr></thead><tbody>` +
        rows.map((r) => `<tr><td>${r[0]}</td><td>${fmtUp(r[1])}</td><td>${fmtUp(r[2])}</td></tr>`).join('') + '</tbody></table>';
    }
    function stats() {
      const gaps = laps.map((t, i) => t - (i ? laps[i - 1] : 0)) , n = gaps.length;
      const sec = (ms) => num(ms / 1000, 2) + ' s';
      $('[data-r="stats"]').innerHTML = n ?
        `<div><dt>${S.swCount}</dt><dd>${n}</dd></div><div><dt>${S.swMean}</dt><dd>${sec(gaps.reduce((a, b) => a + b, 0) / n)}</dd></div><div><dt>${S.swMinMax}</dt><dd>${num(Math.min(...gaps) / 1000, 2)} – ${sec(Math.max(...gaps))}</dd></div>` : '';
    }
    function render() {
      const run = t0 !== null, e = elapsed();
      time.textContent = fmtUp(e);
      go.innerHTML = run ? `${I.pause}<span>${S.pause}</span>` : `${I.play}<span>${S.start}</span>`;
      $('[data-r="lap"]').disabled = !run;
      $('[data-r="reset"]').disabled = !run && e === 0 && !laps.length;
      $('[data-r="csv"]').disabled = !laps.length && e === 0;
      setTitle(run ? fmtUp(e).replace(/[,.]\d\d$/, '') : '');
    }
    function structure() { $('[data-r="wrap"]').innerHTML = table(); stats(); render(); }
    function toggle() {
      if (t0 === null) { t0 = now(); timerId = setInterval(render, 40); }
      else { acc += now() - t0; t0 = null; clearInterval(timerId); live(`${S.swSay} ${fmtUp(acc)}`); }
      render();
    }
    function lap() { if (t0 === null) return; laps.push(elapsed()); structure(); }
    function reset() { acc = 0; t0 = null; laps = []; clearInterval(timerId); structure(); }
    function csv() {
      const e = elapsed(), rows = ['n,type,interval_s,total_s']; let prev = 0;
      laps.forEach((t, i) => { rows.push(`${i + 1},lap,${((t - prev) / 1000).toFixed(3)},${(t / 1000).toFixed(3)}`); prev = t; });
      if (t0 === null && e > prev) rows.push(`${laps.length + 1},stop,${((e - prev) / 1000).toFixed(3)},${(e / 1000).toFixed(3)}`);
      const blob = new Blob([rows.join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' });
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'sekuntikello.csv'; document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    }
    go.addEventListener('click', toggle); $('[data-r="lap"]').addEventListener('click', lap);
    $('[data-r="reset"]').addEventListener('click', reset); $('[data-r="csv"]').addEventListener('click', csv);
    $('[data-r="exp"]').addEventListener('click', (ev) => { const on = ev.currentTarget.getAttribute('aria-pressed') !== 'true'; ev.currentTarget.setAttribute('aria-pressed', String(on)); box.classList.toggle('exp', on); });
    keys({ ' ': toggle, l: lap, f: toggleFs });
    onVisible(render);
    structure();
  }

  // =====================================================================================================
  // C. lesson pacing
  // =====================================================================================================
  const KEY = 'luokka:v1:rytmitys', ALLOWED = [KEY];       // the only key this page may touch
  const store = {
    read(k) { if (!ALLOWED.includes(k)) throw new Error('key'); try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    write(k, v) { if (!ALLOWED.includes(k)) throw new Error('key'); try { window.localStorage.setItem(k, v); return true; } catch (e) { return false; } },
    remove(k) { if (!ALLOWED.includes(k)) throw new Error('key'); try { window.localStorage.removeItem(k); return true; } catch (e) { return false; } },
  };
  // a stored list is data to check, not to trust: only these fields, these types, these sizes
  function cleanTemplates(raw) {
    let o; try { o = JSON.parse(raw); } catch (e) { return []; }
    if (!o || o.v !== 1 || !Array.isArray(o.templates)) return [];
    return o.templates.slice(0, 20).map((t) => {
      if (!t || typeof t.name !== 'string' || !Array.isArray(t.phases)) return null;
      const phases = t.phases.slice(0, 20).map((p) => (p && typeof p.n === 'string' && Number.isInteger(p.m) && p.m >= 1 && p.m <= 180 ? { n: p.n.slice(0, 40), m: p.m } : null)).filter(Boolean);
      return phases.length && t.name.trim() ? { name: t.name.trim().slice(0, 40), phases } : null;
    }).filter(Boolean);
  }

  function pacing() {
    let phases = S.pDefault.map((n, i) => ({ n, m: [5, 15, 5, 25, 20, 5][i] }));
    let templates = (() => { const r = store.read(KEY); return r ? cleanTemplates(r) : []; })();
    let mode = 'edit', acc = 0, t0 = null, lastIdx = -1, over = false;   // run: acc = ms elapsed before the running stretch, t0 = start of it
    const now = () => Date.now();
    const clampM = (v) => Math.min(180, Math.max(1, parseInt(v, 10) || 1));
    host.innerHTML = `<section class="box pc" id="box" aria-label="${esc(S.pName)}"><div data-r="view"></div><p class="sr" role="status" data-r="live"></p></section>`;
    const box = $('#box'), view = $('[data-r="view"]');
    let toggleFs = () => {};
    const total = () => phases.reduce((a, p) => a + p.m * 60000, 0);
    const bounds = () => { let c = 0; return phases.map((p) => { const s = c; c += p.m * 60000; return [s, c]; }); };
    const elapsed = () => acc + (t0 === null ? 0 : now() - t0);
    const idxAt = (e) => { const b = bounds(); const i = b.findIndex((x) => e < x[1]); return i; };   // -1 = over

    // ---- edit view ----
    function renderEdit(focus) {
      mode = 'edit'; t0 = null; acc = 0; setTitle('');
      view.innerHTML =
        `<div class="editor"><h2>${S.pPhases}</h2><ol>${phases.map((p, i) =>
          `<li><div class="fld"><label>${S.pName1} ${i + 1}<input type="text" maxlength="40" value="${esc(p.n)}" data-i="${i}" data-f="n"></label></div>
            <div class="fld"><label>${S.pMin}<input type="number" min="1" max="180" value="${p.m}" data-i="${i}" data-f="m" inputmode="numeric"></label></div>
            <div class="acts"><button type="button" class="btn" data-a="up" data-i="${i}" aria-label="${esc(S.pUp + ': ' + (p.n || S.pPhase + ' ' + (i + 1)))}"${i === 0 ? ' disabled' : ''}>${I.up}</button>
              <button type="button" class="btn" data-a="down" data-i="${i}" aria-label="${esc(S.pDown + ': ' + (p.n || S.pPhase + ' ' + (i + 1)))}"${i === phases.length - 1 ? ' disabled' : ''}>${I.down}</button>
              <button type="button" class="btn" data-a="del" data-i="${i}" aria-label="${esc(S.pDel + ': ' + (p.n || S.pPhase + ' ' + (i + 1)))}"${phases.length === 1 ? ' disabled' : ''}>${I.del}</button></div></li>`).join('')}</ol>
          <p class="sum" data-r="sum"></p>
          <div class="controls" style="justify-content:flex-start;margin-top:.75rem"><button type="button" class="btn" data-a="add"${phases.length >= 20 ? ' disabled' : ''}>${I.plus}<span>${S.pAdd}</span></button>
            <button type="button" class="btn primary big" data-a="begin">${I.play}<span>${S.pBegin}</span></button></div></div>
        <div class="tpl"><h2>${S.pTpl}</h2><p class="msg" data-r="tmsg" role="status"></p>${tplList()}
          <div class="save"><label>${S.pTplName}<input type="text" maxlength="40" data-r="tname"></label><button type="button" class="btn" data-a="save">${I.save}<span>${S.pSave}</span></button></div>
          <p class="hint" style="margin:0">${S.pPriv}</p></div>`;
      sum();
      if (focus) { const e = $(focus); if (e && !e.disabled) e.focus(); else { const b = $('[data-a="add"]'); if (b) b.focus(); } }
    }
    function tplList() {
      return templates.length ? `<ul>${templates.map((t, i) => `<li><span>${esc(t.name)}</span>
        <button type="button" class="btn" data-a="open" data-i="${i}" aria-label="${esc(S.pOpen + ': ' + t.name)}">${S.pOpen}</button>
        <button type="button" class="btn" data-a="rm" data-i="${i}" aria-label="${esc(S.pRemove + ': ' + t.name)}">${S.pRemove}</button></li>`).join('')}</ul>
        <div><button type="button" class="btn" data-a="clear">${S.pClear}</button></div>` : `<p class="msg">${S.pNoTpl}</p>`;
    }
    function sum() { const e = $('[data-r="sum"]'); if (e) e.textContent = `${S.pTotal}: ${phases.reduce((a, p) => a + p.m, 0)} ${S.min}`; }
    const tmsg = (t, err) => { const e = $('[data-r="tmsg"]'); if (e) { e.textContent = t; e.classList.toggle('err', !!err); } };
    function persist() { return store.write(KEY, JSON.stringify({ v: 1, templates })); }

    // ---- run view ----
    function renderRun() {
      mode = 'run'; lastIdx = -1; over = false;
      view.innerHTML =
        `<div class="stage"><h2 class="now-name" data-r="name" aria-live="off"></h2>
          <div class="face"><div class="time" role="timer" aria-live="off" data-r="time"></div></div>
          <p class="next" data-r="next"></p><p class="total" data-r="total"></p>
          <div class="bar" aria-hidden="true">${phases.map((p) => `<i style="flex:${p.m} 1 0"><b></b></i>`).join('')}</div>
          <div class="controls"><button type="button" class="btn" data-a="prev">${I.prev}<span>${S.pPrev}</span></button><button type="button" class="btn primary big" data-a="go"></button>
            <button type="button" class="btn" data-a="next">${I.next}<span>${S.pNext}</span></button><button type="button" class="btn" data-a="reset">${I.reset}<span>${S.reset}</span></button>
            <button type="button" class="btn" data-a="edit">${I.edit}<span>${S.pEdit}</span></button>${fsButton()}${soundBox(S.pSoundHint)}</div>
          <ol class="plist" data-r="plist">${phases.map((p) => `<li><span class="st"></span><span class="nm">${esc(p.n || S.pPhase)}</span><span class="mi">${p.m} ${S.min}</span></li>`).join('')}</ol></div>
        <p class="hint">${S.hint}</p>`;
      toggleFs = fullscreen(box, $('[data-r="fs"]'));
      acc = 0; t0 = now(); update(true);
    }
    function update(first) {
      if (mode !== 'run') return;
      const e = Math.min(elapsed(), total()), i = idxAt(e), b = bounds(), run = t0 !== null;
      over = i === -1;
      if (over && run) { acc = total(); t0 = null; }
      const name = over ? S.pOver : (phases[i].n || `${S.pPhase} ${i + 1}`);
      $('[data-r="name"]').textContent = over ? name : `${S.pNow}: ${name}`;
      $('[data-r="time"]').textContent = fmtDown(over ? 0 : b[i][1] - e);
      $('[data-r="next"]').textContent = over ? '' : (i + 1 < phases.length ? `${S.pNextUp}: ${phases[i + 1].n || S.pPhase + ' ' + (i + 2)} · ${phases[i + 1].m} ${S.min}` : S.pLast);
      const left = total() - e, endClock = new Date(now() + left).toLocaleTimeString(LANG === 'fi' ? 'fi-FI' : 'en-GB', { hour: '2-digit', minute: '2-digit' });
      $('[data-r="total"]').textContent = over ? '' : `${S.pTotalLeft}: ${fmtDown(left)}` + (t0 !== null ? ` · ${S.pEnds} ${endClock}` : '');
      $$('.bar i').forEach((x, k) => { const done = over || k < i; x.classList.toggle('is-done', done); x.classList.toggle('is-now', k === i); x.querySelector('b').style.width = k === i ? `${((e - b[k][0]) / (b[k][1] - b[k][0])) * 100}%` : '0'; });
      $$('.plist li').forEach((x, k) => { const done = over || k < i; x.classList.toggle('is-done', done); x.classList.toggle('is-now', k === i); if (k === i) x.setAttribute('aria-current', 'step'); else x.removeAttribute('aria-current');
        x.querySelector('.st').textContent = done ? '✓ ' + S.pDoneSt : k === i ? '▶ ' + S.pNowSt : (k === i + 1 ? S.pNextSt : ''); });
      const go = $('[data-a="go"]'); if (go) go.innerHTML = over ? `${I.reset}<span>${S.reset}</span>` : run ? `${I.pause}<span>${S.pause}</span>` : `${I.play}<span>${S.resume}</span>`;
      const pv = $('[data-a="prev"]'), nx = $('[data-a="next"]'); if (pv) pv.disabled = over || e < 1; if (nx) nx.disabled = over;
      if (i !== lastIdx) {
        if (lastIdx !== -1 || !first) { live(over ? S.pOver : `${S.pChange} ${name}`); if (run && $('[data-r="sound"]') && $('[data-r="sound"]').checked) beep(over ? 3 : 1); }
        lastIdx = i;
      }
      setTitle(over ? '' : fmtDown(b[i][1] - e));
    }
    function jump(ms) { acc = Math.max(0, Math.min(total(), ms)); if (t0 !== null) t0 = now(); lastIdx = -2; update(false); }
    function toggleRun() {
      if (mode !== 'run') return;
      if (over) { acc = 0; t0 = now(); lastIdx = -1; update(true); return; }
      if (t0 === null) t0 = now(); else { acc += now() - t0; t0 = null; }
      update(false);
    }
    function move(i, d) { const j = i + d; if (j < 0 || j >= phases.length) return; [phases[i], phases[j]] = [phases[j], phases[i]]; renderEdit(`[data-a="${d < 0 ? 'up' : 'down'}"][data-i="${j}"]`); }

    host.addEventListener('click', (ev) => {
      const b = ev.target.closest('[data-a]'); if (!b) return; const a = b.dataset.a, i = +b.dataset.i;
      if (a === 'up') move(i, -1); else if (a === 'down') move(i, 1);
      else if (a === 'del') { phases.splice(i, 1); renderEdit(`[data-a="del"][data-i="${Math.min(i, phases.length - 1)}"]`); }
      else if (a === 'add') { phases.push({ n: S.pNew, m: 5 }); renderEdit(`input[data-i="${phases.length - 1}"][data-f="n"]`); }
      else if (a === 'begin') { if ($('[data-r="sound"]')) audio(); renderRun(); const g = $('[data-a="go"]'); if (g) g.focus(); }
      else if (a === 'edit') { renderEdit('[data-a="begin"]'); }
      else if (a === 'go') { if ($('[data-r="sound"]') && $('[data-r="sound"]').checked) audio(); toggleRun(); }
      else if (a === 'reset') { acc = 0; t0 = null; lastIdx = -1; update(true); }
      else if (a === 'next') { const k = idxAt(elapsed()); if (k !== -1) jump(bounds()[k][1]); }
      else if (a === 'prev') { const e = elapsed(), k = idxAt(e), s = k === -1 ? bounds()[phases.length - 1][0] : bounds()[k][0]; jump(k > 0 && e - s < 3000 ? bounds()[k - 1][0] : s); }
      else if (a === 'save') {
        const n = $('[data-r="tname"]').value.trim().slice(0, 40); if (!n) { tmsg(S.pNeedName, true); return; }
        const t = { name: n, phases: phases.map((p) => ({ n: p.n.slice(0, 40), m: p.m })) }, k = templates.findIndex((x) => x.name === n);
        const old = templates.slice(); if (k >= 0) templates[k] = t; else if (templates.length < 20) templates.push(t); else { tmsg(S.pNoStore, true); return; }
        if (persist()) { renderEdit(); tmsg(S.pSaved); live(S.pSaved); } else { templates = old; tmsg(S.pNoStore, true); }
      }
      else if (a === 'open') { phases = templates[i].phases.map((p) => ({ n: p.n, m: p.m })); renderEdit('[data-a="begin"]'); }
      else if (a === 'rm') { templates.splice(i, 1); persist(); renderEdit(); }
      else if (a === 'clear') { if (window.confirm(S.pConfirm)) { templates = []; store.remove(KEY); renderEdit(); } }
    });
    host.addEventListener('input', (ev) => {
      const t = ev.target; if (!t.dataset || t.dataset.f === undefined) return; const p = phases[+t.dataset.i]; if (!p) return;
      if (t.dataset.f === 'n') p.n = t.value.slice(0, 40); else { const m = parseInt(t.value, 10); if (m >= 1 && m <= 180) p.m = m; }
      sum();
    });
    host.addEventListener('change', (ev) => { const t = ev.target; if (t.dataset && t.dataset.f === 'm') { t.value = phases[+t.dataset.i].m = clampM(t.value); sum(); } });
    keys({ ' ': toggleRun, f: () => { if (mode === 'run') toggleFs(); } });
    setInterval(() => update(false), 250); onVisible(() => update(false));
    renderEdit();
  }

  ({ ajastin: timer, sekuntikello: stopwatch, rytmitys: pacing }[TOOL] || (() => {}))();
})();
