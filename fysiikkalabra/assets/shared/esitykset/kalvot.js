/* Kalvot: the shared slide deck of ruukkilab.fi/esitykset (work queue 56, 2026-12-05).
   Slides are <section class="slide"> inside #stage; an element with class "f" is a step that appears on "next"
   (elements sharing a data-f value appear together). Keys: arrows, PageUp/PageDown, space, Home, End, F (full screen).
   The address keeps the slide number (#3). No request leaves the page and nothing is stored.
   Two languages: a deck that has <l-t lang> (or .L[lang]) pairs gets a language button. The page opens in its own
   language (<html lang>) unless the address says ?lang=fi or ?lang=en; kalvot.css hides the other language.
   data-fi-alt / data-en-alt (also aria-label, title; on <html> data-fi-title, data-fi-description) carry the attributes. */
(function () {
  'use strict';
  var root = document.documentElement, wrap = document.getElementById('wrap'), stage = document.getElementById('stage');
  if (!wrap || !stage) return;
  var S = [].slice.call(stage.querySelectorAll('.slide')), n = S.length, i = 0;
  var own = (root.lang || 'fi').slice(0, 2) === 'en' ? 'en' : 'fi', lang = own;
  var two = !!document.querySelector('l-t,.L[lang]');
  var q = /[?&]lang=(fi|en)(&|$)/.exec(location.search); if (two && q) lang = q[1];
  var TT = { en: { prev: 'Previous', next: 'Next', fs: 'Full screen', slide: 'Slide', of: 'of', role: 'slide', other: 'Suomeksi' },
             fi: { prev: 'Edellinen', next: 'Seuraava', fs: 'Koko näyttö', slide: 'Dia', of: '/', role: 'dia', other: 'In English' } };
  var T = TT[lang];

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
  var bPrev = btn(T.prev, '‹'), bNext = btn(T.next, '›', 'pri'), bFs = btn(T.fs, '⛶'), bLang = btn('', '', 'lng');
  var num = document.createElement('span'); num.className = 'num2'; num.setAttribute('aria-live', 'polite');
  var prog = document.createElement('div'); prog.className = 'prog'; prog.setAttribute('aria-hidden', 'true'); var progI = document.createElement('i'); prog.appendChild(progI);
  var ttl = document.createElement('span'); ttl.className = 'ttl';
  [bPrev, num, bNext, prog, ttl].forEach(function (e) { bar.appendChild(e); });
  if (two) bar.appendChild(bLang);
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
  function fs() { if (document.fullscreenElement) document.exitFullscreen(); else if (wrap.requestFullscreen) { var r = wrap.requestFullscreen(); if (r && r.catch) r.catch(function () {}); } }

  // the language: texts are switched by kalvot.css from <html lang>; attributes, labels and links here
  function label(b, t) { b.setAttribute('aria-label', t); b.title = t; }
  function setLang(l, push) {
    lang = l; T = TT[lang]; root.lang = lang;
    ['alt', 'aria-label', 'title'].forEach(function (a) {
      [].forEach.call(document.querySelectorAll('[data-' + lang + '-' + a + ']'), function (e) { e.setAttribute(a, e.getAttribute('data-' + lang + '-' + a)); });
    });
    var t = root.getAttribute('data-' + lang + '-title'); if (t) document.title = 'Ruukkilabra | ' + t;
    var d = root.getAttribute('data-' + lang + '-description'), m = document.querySelector('meta[name="description"]'); if (d && m) m.content = d;
    ttl.textContent = document.title.replace(/^Ruukkilabra \| /, '');
    label(bPrev, T.prev); label(bNext, T.next); label(bFs, T.fs);
    bLang.textContent = T.other; bLang.setAttribute('lang', lang === 'fi' ? 'en' : 'fi');
    S.forEach(function (s, j) { s.setAttribute('aria-roledescription', T.role); if (!s.hasAttribute('aria-label') || s.kalvotLabel) { s.kalvotLabel = true; s.setAttribute('aria-label', T.slide + ' ' + (j + 1)); } });
    // links to the list of presentations and to other decks keep the language
    if (two) [].forEach.call(document.querySelectorAll('a[href]'), function (a) {
      var h = a.getAttribute('href'); if (/^[a-z0-9-]+\.html(\?lang=(fi|en))?$/.test(h)) a.setAttribute('href', h.replace(/\?.*$/, '') + '?lang=' + lang);
    });
    // a page shown inside a slide follows the language as well
    [].forEach.call(document.querySelectorAll('iframe[data-src]'), function (f) {
      var u = f.getAttribute('data-src').replace(/[?&]lang=(fi|en)/, ''); u += (u.indexOf('?') < 0 ? '?' : '&') + 'lang=' + lang;
      f.setAttribute('data-src', u); if (push && f.getAttribute('src')) f.src = u;
    });
    if (push) { try { history.replaceState(null, '', '?lang=' + lang + '#' + (i + 1)); } catch (e) {} show(i, 1); }
  }
  bPrev.onclick = prev; bNext.onclick = next; bFs.onclick = fs;
  bLang.onclick = function () { setLang(lang === 'fi' ? 'en' : 'fi', true); };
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

  setLang(lang, false);
  var h = parseInt(location.hash.slice(1), 10);
  i = -1; show(h > 0 ? h - 1 : 0, 0);
  window.kalvot = { show: function (k, all) { show(k, 0); if (all) setSteps(i, ST[i].length); }, count: n, next: next, prev: prev };
})();
