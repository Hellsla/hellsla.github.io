/* Kalvot: the shared slide deck of ruukkilab.fi/esitykset (work queue 56, 2026-12-05).
   Slides are <section class="slide"> inside #stage; an element with class "f" is a step that appears on "next"
   (elements sharing a data-f value appear together). Keys: arrows, PageUp/PageDown, space, Home, End, F (full screen).
   The address keeps the slide number (#3). No request leaves the page and nothing is stored.
   On a phone-width card (under 760 px, also a zoomed desktop window) space, page down and the up and down arrows scroll the card first and
   change the slide only at its end; shift+space goes back. A box that scrolls sideways is its own: a swipe over it moves the box,
   not the slide, and the keyboard reaches it (tabindex, a name from the slide's heading).
   Notes (work queue 87.5): a deck with data-kalvot="notes" on <html> and an <aside class="notes"> in its slides gets a Notes button and the key N: the note of the
   slide under the slide (a panel; presenting mode); in reading mode the note is shown in the slide as its explanation. A deck without the attribute is as before.
   data-kalvot="notes window" (the lesson slides, work queue 105): the class never sees a note. N opens the presenter's own window (the note, the slide's and the
   next slide's title; it follows the deck and its keys move the deck); no panel and no explanation in reading mode. A blocked window gets one short line.
   data-kv-index / data-kv-lesson on <html>: links to the list of decks and the lesson page in the control row.
   Two languages: a deck that has <l-t lang> (or .L[lang]) pairs gets a language button. The page opens in its own
   language (<html lang>) unless the address says ?lang=fi or ?lang=en; kalvot.css hides the other language.
   Addresses (work queue 87.4): #agentti is a slide by its id, #agentti/3 the slide with three steps shown, #7 and #7.3 (the old number form) still work; the address is
   replaced, never pushed, so Back leaves the deck. Reading mode (button, L, ?tila=lue or #lue): every slide one under another, every step shown, a list of
   the slides on top; the slide you were on stays in view when the mode is changed. Keys: shift+arrows a slide at a time, A all steps of the slide, R the steps
   of the slide again from the first, L reading mode, Esc leaves reading mode. Nothing is stored; the language comes from the address or the page, never from memory.
   data-fi-alt / data-en-alt (also aria-label, title; on <html> data-fi-title, data-fi-description) carry the attributes.
   Modes (the lesson slides, work queue 116.1): data-kv-modes="fi=a.html en=a-en.html en-fi=a-en-fi.html" and data-kv-mode (this page's)
   on <html> add the links FI · EN · EN+FI to the control row. A link opens the sibling page with the same query, slide and
   step; in reading mode the slide at the top of the window. */
(function () {
  'use strict';
  var root = document.documentElement, wrap = document.getElementById('wrap'), stage = document.getElementById('stage');
  if (!wrap || !stage) return;
  var S = [].slice.call(stage.querySelectorAll('.slide')), n = S.length, i = 0;
  var own = (root.lang || 'fi').slice(0, 2) === 'en' ? 'en' : 'fi', lang = own;
  var two = !!document.querySelector('l-t,.L[lang]');
  var q = /[?&]lang=(fi|en)(&|$)/.exec(location.search); if (two && q) lang = q[1];
  q = !!q;
  var TT = { en: { prev: 'Previous', next: 'Next', fs: 'Full screen', slide: 'Slide', of: 'of', role: 'slide', other: 'Suomeksi', read: 'Read', present: 'Present', toc: 'Contents', notes: 'Notes', expl: 'Explanation', blocked: 'The browser blocked the window. Allow pop-ups and press N.', decks: 'All slides', lesson: 'Lesson' },
             fi: { prev: 'Edellinen', next: 'Seuraava', fs: 'Koko näyttö', slide: 'Dia', of: '/', role: 'dia', other: 'In English', read: 'Lue', present: 'Esitä', toc: 'Sisällys', notes: 'Muistiinpanot', expl: 'Selitys', blocked: 'Selain esti ikkunan. Salli ponnahdusikkunat ja paina N.', decks: 'Kaikki kalvot', lesson: 'Oppitunti' } };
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
  var phone = window.matchMedia('(max-width:759px)');
  var ST = S.map(steps), shown = S.map(function () { return 0; });
  function setSteps(j, k) {
    shown[j] = Math.max(0, Math.min(ST[j].length, k));
    ST[j].forEach(function (g, x) { g.forEach(function (e) { e.classList.toggle('on', x < shown[j]); }); });
  }

  // the control row
  var bar = document.createElement('div'); bar.className = 'bar';
  function btn(label, text, cls) { var b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', label); b.title = label; b.textContent = text; if (cls) b.className = cls; return b; }
  var bPrev = btn(T.prev, '‹'), bNext = btn(T.next, '›', 'pri'), bFs = btn(T.fs, '⛶'), bLang = btn('', '', 'lng'), bMode = btn('', '', 'kv-mode');
  var num = document.createElement('span'); num.className = 'num2'; num.setAttribute('aria-live', 'polite');
  var prog = document.createElement('div'); prog.className = 'prog'; prog.setAttribute('aria-hidden', 'true'); var progI = document.createElement('i'); prog.appendChild(progI);
  var ttl = document.createElement('span'); ttl.className = 'ttl';
  var useNotes = /(^|\s)notes(\s|$)/.test(root.getAttribute('data-kalvot') || '') && !!stage.querySelector('.slide aside.notes');
  var bNotes = btn('', 'N', 'kv-nbtn'), panel = document.createElement('div'), notesOn = false;
  panel.className = 'kv-notes'; panel.hidden = true; panel.setAttribute('role', 'region'); panel.tabIndex = 0;
  var winNotes = useNotes && /(^|\s)window(\s|$)/.test(root.getAttribute('data-kalvot')), win = null, hint = null, hintT = 0;
  if (useNotes && !winNotes) root.classList.add('kv-notes-on');
  [bPrev, num, bNext, prog, ttl].forEach(function (e) { bar.appendChild(e); });
  if (useNotes) bar.appendChild(bNotes);
  if (two) bar.appendChild(bLang);
  bar.appendChild(bMode);
  if (wrap.requestFullscreen) bar.appendChild(bFs);
  // opt-in links of a deck (data-kv-index: the list of decks, data-kv-lesson: the deck's own lesson page); full screen hides the row
  var links = [['data-kv-index', 'decks'], ['data-kv-lesson', 'lesson']].filter(function (l) { return root.getAttribute(l[0]); }).map(function (l) {
    var a = document.createElement('a'); a.className = 'kv-link'; a.href = root.getAttribute(l[0]); a.textContent = T[l[1]]; bar.appendChild(a); return a;
  });
  // the same deck in another language or in both: a link each, the current one marked
  var modes = (root.getAttribute('data-kv-modes') || '').split(' ').filter(Boolean).map(function (x) { return x.split('='); });
  if (modes.length) {
    var box = document.createElement('span'); box.className = 'kv-modes'; box.setAttribute('role', 'group'); box.setAttribute('aria-label', own === 'en' ? 'Language of the slides' : 'Kalvojen kieli');
    modes.forEach(function (m) {
      var a = document.createElement('a'), here = m[0] === root.getAttribute('data-kv-mode'); a.href = m[1]; a.textContent = m[0].toUpperCase().replace('-', '+'); if (here) a.setAttribute('aria-current', 'page');
      a.addEventListener('click', function (e) {
        if (e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
        e.preventDefault(); if (here) return;
        if (reading) { i = topSlide(); booting = false; addr(); }
        location.assign(m[1] + location.search + placeOf());
      });
      box.appendChild(a);
    });
    bar.appendChild(box);
  }
  if (useNotes && !winNotes) wrap.appendChild(panel);
  wrap.appendChild(bar);
  // the note of the slide on show goes into the panel (a copy: the language pairs inside it follow <html lang>)
  function fillNotes() {
    if (!useNotes) return;
    if (winNotes) { fillWindow(); return; }
    var a = S[i] && S[i].querySelector('aside.notes'); panel.textContent = '';
    if (a) [].forEach.call(a.childNodes, function (c) { panel.appendChild(c.cloneNode(true)); });
    panel.setAttribute('aria-label', T.notes + ' ' + (i + 1));
  }
  function setNotes(on) {
    if (!useNotes) return;
    if (winNotes) { if (on && !reading) openWindow(); else closeWindow(); return; }
    notesOn = on && !reading; panel.hidden = !notesOn; root.classList.toggle('kv-np', notesOn);
    bNotes.setAttribute('aria-pressed', notesOn ? 'true' : 'false'); fillNotes(); fitSoon();
  }
  bNotes.onclick = function () { setNotes(!notesOn); };

  // the presenter's window: its own document, written here, so that nothing of a note is ever on the deck's screen
  function pressed(on) { notesOn = on; bNotes.setAttribute('aria-pressed', on ? 'true' : 'false'); }
  function say(t) {
    if (!hint) { hint = document.createElement('p'); hint.className = 'kv-hint'; hint.setAttribute('role', 'status'); wrap.appendChild(hint); }
    hint.textContent = t; hint.hidden = !t; clearTimeout(hintT); if (t) hintT = setTimeout(function () { hint.hidden = true; }, 8000);
  }
  function openWindow() {
    var w = null; try { w = window.open('', 'kalvot-notes', 'popup,width=760,height=520'); } catch (e) {}
    if (!w) { pressed(false); say(T.blocked); return; }
    say(''); win = w;
    var d = w.document, css = new URL('../vendor/katex/katex.min.css', location.href).href;
    d.open();
    d.write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="' + css + '">' +
      '<style>body{margin:0;padding:20px 26px;background:#fffdf8;color:#14171e;font:22px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}' +
      'header{font-size:16px;color:#474c5b}h1{font-size:24px;line-height:1.25;margin:2px 0 16px}footer{margin-top:24px;padding-top:12px;border-top:1px solid #d9d0bb;font-size:18px;color:#474c5b}</style>' +
      '<header id="kv-n"></header><h1 id="kv-t"></h1><main id="kv-m"></main><footer id="kv-next"></footer>');
    d.close();
    // the window has the keyboard after it opens: the presenter's keys move the deck from there too
    d.addEventListener('keydown', function (e) {
      if (e.altKey || e.ctrlKey || e.metaKey || !/^(Arrow(Left|Right|Up|Down)|Page(Up|Down)| |Home|End|n|N)$/.test(e.key)) return;
      e.preventDefault(); document.dispatchEvent(new KeyboardEvent('keydown', { key: e.key, shiftKey: e.shiftKey, bubbles: true, cancelable: true }));
    });
    w.addEventListener('pagehide', function () { if (win === w) { win = null; pressed(false); } });
    pressed(true); fillWindow();
  }
  function closeWindow() { var w = win; win = null; pressed(false); if (w && !w.closed) w.close(); }
  function fillWindow() {
    if (!win || win.closed || i < 0) return;
    var d = win.document, s = S[i];
    function put(id, from, before) {
      var e = d.getElementById(id); if (!e) return;
      e.textContent = before || '';
      if (from) [].forEach.call(from.childNodes, function (c) { e.appendChild(d.importNode(c, true)); });
    }
    d.documentElement.lang = lang; d.title = T.notes;
    d.getElementById('kv-n').textContent = T.notes + ' · ' + (i + 1) + ' / ' + n;
    put('kv-t', s.querySelector('h1,h2'));
    put('kv-m', s.querySelector('aside.notes'));
    var nx = S[i + 1] && S[i + 1].querySelector('h1,h2');
    put('kv-next', nx, nx ? T.next + ': ' : '');
    d.getElementById('kv-next').hidden = !nx;
  }
  window.addEventListener('pagehide', function () { if (winNotes) closeWindow(); });

  // the address: ?lang (when the page was opened with one) and ?tila=lue are kept, the slide is its id (or its number when it has none), a step after a slash
  function slideKey(j) { return S[j].id || String(j + 1); }
  var booting = !location.hash;      // a page opened without a slide in the address stays without one until the reader moves (a fragment would scroll the page to the slide in reading mode)
  function addr() {
    if (booting) return;
    var p = []; if (two && q) p.push('lang=' + lang); if (reading) p.push('tila=lue');
    try { history.replaceState(null, '', (p.length ? '?' + p.join('&') : location.pathname.replace(/^.*\//, '') || location.pathname) + '#' + slideKey(i) + (!reading && shown[i] > 0 ? '/' + shown[i] : '')); } catch (e) {}
  }
  var reading = false, ids = {}; S.forEach(function (s, j) { if (s.id) ids[s.id] = j; });
  // #id, #id/3, #7, #7.3 -> {j: slide index, k: steps} or null
  function parseHash() {
    var m = /^#([A-Za-z][\w-]*|\d+)(?:[\/.](\d+))?$/.exec(location.hash); if (!m) return null;
    var j = /^\d+$/.test(m[1]) ? parseInt(m[1], 10) - 1 : (m[1] in ids ? ids[m[1]] : -1);
    if (j < 0 || j >= n) return null;
    var k = m[2] ? parseInt(m[2], 10) : 0, two = S[j + 1];
    // a split slide (data-kv-of on its second half): the other decks count the steps of both halves as one slide's
    if (two && two.getAttribute('data-kv-of') === S[j].id) {
      var left = null; try { left = (sessionStorage.getItem('ruukkilabra:kv-part') || '').split('/'); sessionStorage.removeItem('ruukkilabra:kv-part'); } catch (e) {}
      if (left && left[0] === two.id && k === +left[1]) { j++; k = +left[2]; }          // left from the second half: back to it
      else if (k > ST[j].length) { k -= ST[j].length - shared(j + 1); j++; }
    }
    return { j: j, k: k };
  }
  // the address's fragment for another language's deck: the second half of a split slide is that slide, its steps after the first half's
  // (a picture's step that stands on both halves is one step)
  function shared(j) {
    var keys = function (s) { return [].map.call(s.querySelectorAll('.f[data-f]'), function (e) { return e.getAttribute('data-f'); }); };
    var one = keys(S[j - 1]);
    return keys(S[j]).filter(function (k, x, all) { return all.indexOf(k) === x && one.indexOf(k) >= 0; }).length;
  }
  function placeOf() {
    var of = S[i].getAttribute('data-kv-of'); if (!of) return location.hash;
    var n1 = ST[ids[of]].length, k = reading ? 0 : n1 + shown[i] - shared(i);
    // where the first half's steps do not tell the halves apart, this tab remembers that it was the second
    try { if (!reading && k <= n1) sessionStorage.setItem('ruukkilabra:kv-part', S[i].id + '/' + k + '/' + shown[i]); else sessionStorage.removeItem('ruukkilabra:kv-part'); } catch (e) {}
    return '#' + of + (k ? '/' + k : '');
  }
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
    if (i !== old) [].forEach.call(S[i].querySelectorAll('iframe[data-src]'), function (f) { if (!f.getAttribute('src')) f.src = f.getAttribute('data-src'); });
    if (notesOn) fillNotes();
    num.textContent = (i + 1) + ' / ' + n;
    num.setAttribute('aria-label', T.slide + ' ' + (i + 1) + ' ' + T.of + ' ' + n);
    progI.style.width = (n > 1 ? (i / (n - 1)) * 100 : 100) + '%';
    bPrev.disabled = i === 0 && shown[i] === 0;
    bNext.disabled = i === n - 1 && shown[i] === ST[i].length;
    addr();
    if (phone.matches && i !== old) window.scrollTo(0, 0);
    fit();
  }
  // the smallest text of a drawing: under MIN px a drawing on a narrow card is read in a box that scrolls sideways (the drawing keeps the size
  // that makes its smallest text MIN px); a small shortfall, and a drawing on a wide stage, grow the text in place
  var MIN = 10.5;
  function ownText(e) { return [].some.call(e.childNodes, function (c) { return c.nodeType === 3 && c.textContent.trim().length > 1; }); }
  function fitSvg(svg) {
    var vb = svg.viewBox && svg.viewBox.baseVal, host = svg.closest('.fig,.scroll') || svg.parentElement;
    svg.style.minWidth = ''; if (host) host.classList.remove('kv-pan');
    [].forEach.call(svg.querySelectorAll('[data-kv-fs]'), function (e) { e.style.fontSize = ''; e.removeAttribute('data-kv-fs'); });
    var w = svg.getBoundingClientRect().width; if (!vb || !vb.width || !w) return;
    var sc = w / vb.width, small = [], low = 1e9;
    [].forEach.call(svg.querySelectorAll('text,tspan'), function (e) {
      if (!ownText(e) || !e.getClientRects().length) return;
      var f = parseFloat(getComputedStyle(e).fontSize); if (f * sc < MIN) small.push([e, f]); low = Math.min(low, f);
    });
    if (!small.length) return;
    if (phone.matches && MIN / (low * sc) > 1.35) { var need = Math.ceil(vb.width * MIN / low); svg.style.minWidth = need + 'px'; if (host && need > host.clientWidth) host.classList.add('kv-pan'); return; }
    small.forEach(function (x) { x[0].style.fontSize = (MIN / sc) + 'px'; x[0].setAttribute('data-kv-fs', ''); });
  }
  // a box that scrolls sideways can be reached with the keyboard and has a name (the slide's heading)
  function markScrollers(s) {
    var h = s.querySelector('h1,h2'); if (h && !h.id) h.id = 'kv-h' + S.indexOf(s);
    [].forEach.call(s.querySelectorAll('.scroll,.kv-pan,table.t'), function (e) {
      var sc = /auto|scroll/.test(getComputedStyle(e).overflowX) && e.scrollWidth > e.clientWidth + 1;
      if (sc) {
        e.setAttribute('tabindex', '0'); e.setAttribute('data-kv-sc', '');
        if (e.tagName !== 'TABLE') e.setAttribute('role', 'region');
        if (h) e.setAttribute('aria-labelledby', h.id);
      } else if (e.hasAttribute('data-kv-sc')) {
        ['tabindex', 'data-kv-sc', 'role', 'aria-labelledby'].forEach(function (a) { e.removeAttribute(a); });
      }
    });
  }
  function edge(e) { e.classList.toggle('kv-end', e.scrollLeft + e.clientWidth >= e.scrollWidth - 2 || e.scrollWidth <= e.clientWidth + 1); }
  stage.addEventListener('scroll', function (ev) { if (ev.target.classList && ev.target.classList.contains) edge(ev.target); }, true);
  function fit() { var s = S[i]; if (!s) return; [].forEach.call(s.querySelectorAll('svg[viewBox]'), fitSvg); markScrollers(s); [].forEach.call(s.querySelectorAll('.scroll,.kv-pan'), edge); }
  var fitT = 0;
  function fitSoon() { cancelAnimationFrame(fitT); fitT = requestAnimationFrame(fit); }
  window.addEventListener('resize', fitSoon); window.addEventListener('load', fitSoon);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitSoon);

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
    label(bPrev, T.prev); label(bNext, T.next); label(bFs, T.fs); label(bNotes, T.notes); modeLabel(); tocTitle();
    [].forEach.call(document.querySelectorAll('aside.notes'), function (a) { a.setAttribute('data-kv-label', T.expl); });
    if (notesOn) fillNotes();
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
    if (push) { q = true; show(i, 1); }
  }
  // reading mode: the same slides as a page (kalvot.css without the .js class: every slide under the last, every step shown), with a list of the slides on top
  var toc = document.createElement('nav'), tocH = document.createElement('p'), tocL = document.createElement('ol');
  toc.className = 'kv-toc'; tocH.className = 'kv-toc-h'; toc.hidden = true; toc.appendChild(tocH); toc.appendChild(tocL);
  S.forEach(function (s, j) {
    if (!s.id) s.id = 'kv-s' + (j + 1);
    ids[s.id] = j;
    var h = s.querySelector('h1,h2'), a = document.createElement('a'); a.href = '#' + s.id;
    if (h) [].forEach.call(h.childNodes, function (c) { var d = c.cloneNode(true); if (d.removeAttribute) d.removeAttribute('id'); a.appendChild(d); });
    else a.textContent = String(j + 1);
    a.addEventListener('click', function (ev) { ev.preventDefault(); here(j); });
    var li = document.createElement('li'); li.appendChild(a); tocL.appendChild(li);
  });
  stage.parentNode.insertBefore(toc, stage);
  function tocTitle() { tocH.textContent = T.toc; toc.setAttribute('aria-label', T.toc); }
  function modeLabel() { var t = reading ? T.present : T.read; bMode.textContent = t; label(bMode, t); bMode.setAttribute('aria-pressed', reading ? 'true' : 'false'); }
  function here(j) { i = j; addr(); var e = S[j]; if (e.scrollIntoView) e.scrollIntoView({ block: 'start' }); }
  // the slide at the top of the window: where the reader is when reading mode is left
  function topSlide() {
    var best = 0; S.forEach(function (s, j) { if (s.getBoundingClientRect().top <= window.innerHeight * 0.4) best = j; });
    if (!canScroll(1) && S[n - 1].getBoundingClientRect().top < window.innerHeight * 0.9) best = n - 1;   // the end of the page: the last slide, however short
    return best;
  }
  function setReading(on, to, top) {
    if (on === reading) return;
    var at = on ? i : topSlide();
    reading = on; root.classList.toggle('kv-read', on); toc.hidden = !on; if (on && notesOn) setNotes(false); if (on && hint) say('');
    if (on) {
      root.classList.remove('js');
      S.forEach(function (s) { s.setAttribute('aria-hidden', 'false'); if ('inert' in s) s.inert = false; s.classList.remove('cur', 'back'); });
      S.forEach(function (s, j) { ST[j].forEach(function (g) { g.forEach(function (e) { e.classList.add('on'); }); }); shown[j] = ST[j].length; });
      modeLabel(); i = to === undefined ? at : to; addr();
      S.forEach(function (s) { [].forEach.call(s.querySelectorAll('svg[viewBox]'), fitSvg); markScrollers(s); });
      if (top) window.scrollTo(0, 0); else S[i].scrollIntoView({ block: 'start' });
    } else {
      root.classList.add('js'); window.scrollTo(0, 0);
      S.forEach(function (s, j) { shown[j] = 0; ST[j].forEach(function (g) { g.forEach(function (e) { e.classList.remove('on'); }); }); });
      modeLabel(); i = -1; show(to === undefined ? at : to, 0);
    }
  }
  bMode.onclick = function () { setReading(!reading); };
  bPrev.onclick = prev; bNext.onclick = next; bFs.onclick = fs;
  bLang.onclick = function () { setLang(lang === 'fi' ? 'en' : 'fi', true); };
  // can the card (or a focused box) still scroll in this direction? then the browser does it and the slide stays
  function canScroll(dir) {
    var el = document.scrollingElement || root;
    return dir > 0 ? el.scrollTop + window.innerHeight < el.scrollHeight - 2 : el.scrollTop > 0;
  }
  function boxCanScroll(t, dx) {
    var b = t && t.closest && t.closest('[data-kv-sc]'); if (!b) return false;
    return dx > 0 ? b.scrollLeft + b.clientWidth < b.scrollWidth - 1 : b.scrollLeft > 0;
  }
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.isComposing) return;
    var t = e.target, tag = t && t.tagName, k = e.key;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
    if ((tag === 'BUTTON' || tag === 'A') && (k === ' ' || k === 'Enter')) return;
    // shift is the browser's (a selection) except shift+space (back), shift+left and right (a whole slide) and the letters of caps lock
    if (e.shiftKey && !/^(?: |ArrowLeft|ArrowRight|[A-Za-z])$/.test(k)) return;
    if (useNotes && !reading && (k === 'n' || k === 'N')) { setNotes(!notesOn); e.preventDefault(); return; }
    if (k === 'l' || k === 'L') { setReading(!reading); e.preventDefault(); return; }
    if (k === 'Escape') { if (reading) { setReading(false); e.preventDefault(); } return; }
    if (reading) return;                                       // reading: the page scrolls like any page
    if (e.shiftKey && (k === 'ArrowRight' || k === 'ArrowLeft')) { show(i + (k === 'ArrowRight' ? 1 : -1), 0); e.preventDefault(); return; }
    if (e.shiftKey && k !== ' ' && k !== 'F') return;
    if (k === 'a' || k === 'A') { setSteps(i, ST[i].length); show(i, 1); e.preventDefault(); return; }
    if (k === 'r' || k === 'R') { setSteps(i, 0); show(i, 1); e.preventDefault(); return; }
    var back = k === 'ArrowLeft' || k === 'PageUp' || k === 'ArrowUp' || (k === ' ' && e.shiftKey);
    var fwd = !back && (k === 'ArrowRight' || k === 'PageDown' || k === ' ' || k === 'ArrowDown');
    if (!back && !fwd) {
      if (k === 'Home') { show(0, 0); e.preventDefault(); } else if (k === 'End') { show(n - 1, 0); e.preventDefault(); } else if (k === 'f' || k === 'F') fs();
      return;
    }
    var vertical = k === 'ArrowUp' || k === 'ArrowDown' || k === 'PageUp' || k === 'PageDown' || k === ' ';
    if (vertical && phone.matches && canScroll(fwd ? 1 : -1)) return;
    if (!vertical && boxCanScroll(t, fwd ? 1 : -1)) return;
    if (fwd) next(); else prev();
    e.preventDefault();
  });
  // a sideways swipe on a touch screen
  // a swipe that starts on a box that scrolls sideways (a table, a wide drawing) belongs to the box
  function inScroller(t) {
    for (var a = t; a && a !== stage; a = a.parentElement) {
      if (a.nodeType !== 1) continue;
      if (a.hasAttribute && a.hasAttribute('data-noswipe')) return true;
      if (a.scrollWidth > a.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(a).overflowX)) return true;
    }
    return false;
  }
  var x0 = null, y0 = null;
  stage.addEventListener('touchstart', function (e) {
    x0 = null;
    if (e.touches.length === 1 && !inScroller(e.target)) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }
  }, { passive: true });
  stage.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) { if (dx < 0) next(); else prev(); }
  }, { passive: true });
  stage.addEventListener('touchcancel', function () { x0 = null; }, { passive: true });
  window.addEventListener('hashchange', function () {
    if (location.hash === '#lue') { setReading(true); return; }
    var a = parseHash(); if (!a) return;
    if (reading) { here(a.j); return; }
    if (a.j !== i) show(a.j, 0); if (a.k) { setSteps(i, a.k); show(i, 1); }
  });

  setLang(lang, false);
  var h0 = parseHash(), want = /[?&]tila=lue(&|$)/.test(location.search) || location.hash === '#lue';
  i = -1; show(h0 ? h0.j : 0, 0); if (h0 && h0.k) { setSteps(i, h0.k); show(i, 1); }
  if (want) setReading(true, h0 ? h0.j : 0, !h0);
  booting = false;
  window.kalvot = { show: function (k, all) { show(k, 0); if (all) setSteps(i, ST[i].length); }, count: n, next: next, prev: prev };
})();
