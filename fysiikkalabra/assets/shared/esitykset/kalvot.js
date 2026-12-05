/* Kalvot: the shared slide deck of ruukkilab.fi/esitykset (work queue 56, 2026-12-05).
   Slides are <section class="slide"> inside #stage; an element with class "f" is a step that appears on "next"
   (elements sharing a data-f value appear together). Keys: arrows, PageUp/PageDown, space, Home, End, F (full screen).
   The address keeps the slide number (#3). No request leaves the page and nothing is stored. */
(function () {
  'use strict';
  var root = document.documentElement, wrap = document.getElementById('wrap'), stage = document.getElementById('stage');
  if (!wrap || !stage) return;
  var S = [].slice.call(stage.querySelectorAll('.slide')), n = S.length, i = 0;
  var en = (root.lang || 'fi').slice(0, 2) === 'en';
  var T = en ? { prev: 'Previous', next: 'Next', fs: 'Full screen', slide: 'Slide', of: 'of' }
             : { prev: 'Edellinen', next: 'Seuraava', fs: 'Koko näyttö', slide: 'Dia', of: '/' };

  // the steps of a slide, in order; elements with the same data-f form one step
  function steps(s) {
    var out = [], byKey = {};
    [].forEach.call(s.querySelectorAll('.f'), function (e) {
      var k = e.getAttribute('data-f');
      if (k !== null && byKey[k]) { byKey[k].push(e); return; }
      var g = [e]; if (k !== null) byKey[k] = g; out.push(g);
    });
    return out;
  }
  var ST = S.map(steps), shown = S.map(function () { return 0; });
  function setSteps(j, k) {
    shown[j] = Math.max(0, Math.min(ST[j].length, k));
    ST[j].forEach(function (g, x) { g.forEach(function (e) { e.classList.toggle('on', x < shown[j]); }); });
  }

  // the control row
  var bar = document.createElement('div'); bar.className = 'bar';
  function btn(label, text, cls) { var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', label); b.title = label; b.textContent = text; if (cls) b.className = cls; return b; }
  var bPrev = btn(T.prev, '‹'), bNext = btn(T.next, '›', 'pri'), bFs = btn(T.fs, '⛶');
  var num = document.createElement('span'); num.className = 'num2'; num.setAttribute('aria-live', 'polite');
  var prog = document.createElement('div'); prog.className = 'prog'; prog.setAttribute('aria-hidden', 'true'); var progI = document.createElement('i'); prog.appendChild(progI);
  var ttl = document.createElement('span'); ttl.className = 'ttl'; ttl.textContent = document.title.replace(/^Ruukkilabra \| /, '');
  [bPrev, num, bNext, prog, ttl].forEach(function (e) { bar.appendChild(e); });
  if (wrap.requestFullscreen) bar.appendChild(bFs);
  wrap.appendChild(bar);

  function show(k, dir) {
    var old = i; i = Math.max(0, Math.min(n - 1, k));
    S.forEach(function (s, j) {
      var on = j === i;
      s.classList.toggle('cur', on); s.classList.toggle('back', j < i);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      if ('inert' in s) s.inert = !on;
    });
    if (i !== old || dir === 0) setSteps(i, dir < 0 ? ST[i].length : 0);
    // a background page of a slide (an animation) starts when its slide is shown
    if (i !== old) [].forEach.call(S[i].querySelectorAll('iframe[data-src]'), function (f) { f.src = f.getAttribute('data-src'); });
    num.textContent = (i + 1) + ' / ' + n;
    num.setAttribute('aria-label', T.slide + ' ' + (i + 1) + ' ' + T.of + ' ' + n);
    progI.style.width = (n > 1 ? (i / (n - 1)) * 100 : 100) + '%';
    bPrev.disabled = i === 0 && shown[i] === 0;
    bNext.disabled = i === n - 1 && shown[i] === ST[i].length;
    try { history.replaceState(null, '', '#' + (i + 1)); } catch (e) {}
    if (window.matchMedia('(max-width:759px)').matches && i !== old) window.scrollTo(0, 0);
  }
  function next() { if (shown[i] < ST[i].length) { setSteps(i, shown[i] + 1); show(i, 1); } else if (i < n - 1) show(i + 1, 1); }
  function prev() { if (shown[i] > 0) { setSteps(i, shown[i] - 1); show(i, 1); } else if (i > 0) show(i - 1, -1); }
  function fs() { if (document.fullscreenElement) document.exitFullscreen(); else if (wrap.requestFullscreen) wrap.requestFullscreen(); }

  bPrev.onclick = prev; bNext.onclick = next; bFs.onclick = fs;
  document.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var t = e.target, tag = t && t.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    if ((tag === 'BUTTON' || tag === 'A') && (e.key === ' ' || e.key === 'Enter')) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ' || e.key === 'ArrowDown') { next(); e.preventDefault(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp' || e.key === 'ArrowUp') { prev(); e.preventDefault(); }
    else if (e.key === 'Home') show(0, 0);
    else if (e.key === 'End') show(n - 1, 0);
    else if (e.key === 'f' || e.key === 'F') fs();
  });
  // a sideways swipe on a touch screen
  var x0 = null, y0 = null;
  stage.addEventListener('touchstart', function (e) { if (e.touches.length === 1) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; } }, { passive: true });
  stage.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) { if (dx < 0) next(); else prev(); }
  }, { passive: true });
  window.addEventListener('hashchange', function () { var h = parseInt(location.hash.slice(1), 10); if (h > 0 && h - 1 !== i) show(h - 1, 0); });

  S.forEach(function (s, j) { s.setAttribute('aria-roledescription', en ? 'slide' : 'dia'); if (!s.hasAttribute('aria-label')) s.setAttribute('aria-label', T.slide + ' ' + (j + 1)); });
  var h = parseInt(location.hash.slice(1), 10);
  i = -1; show(h > 0 ? h - 1 : 0, 0);
  window.kalvot = { show: function (k, all) { show(k, 0); if (all) setSteps(i, ST[i].length); }, count: n, next: next, prev: prev };
})();
