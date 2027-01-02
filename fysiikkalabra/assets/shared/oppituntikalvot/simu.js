/* The simulation never keeps the "next" key: the presenter's keys (page up/down, escape; arrows and space unless a
   control is focused) go to the deck, and after a click or a change the focus goes back to it. A field that is typed into
   keeps the focus until Enter, Escape or a click outside it. */
(function () {
  'use strict';
  if (window.parent === window) return;
  var deck = window.parent;
  function typed(t) { return !!t && (t.tagName === 'TEXTAREA' || t.tagName === 'INPUT' && /^(text|number|date|time|search)$/.test(t.type)); }
  function leave() { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); deck.focus(); }
  document.addEventListener('keydown', function (e) {
    var t = e.target, ctl = t && /^(INPUT|SELECT|BUTTON|TEXTAREA)$/.test(t.tagName), k = e.key;
    var always = k === 'PageUp' || k === 'PageDown' || k === 'Escape';
    var free = !ctl && /^(ArrowLeft|ArrowRight|ArrowUp|ArrowDown| |Home|End|f|F|n|N)$/.test(k);
    if (k === 'Enter' && typed(t)) setTimeout(leave, 0);
    if (!always && !free) return;
    e.preventDefault(); e.stopPropagation();
    deck.document.dispatchEvent(new deck.KeyboardEvent('keydown', { key: k, shiftKey: e.shiftKey, bubbles: true, cancelable: true }));
    leave();
  }, true);
  function back() { setTimeout(function () { if (!typed(document.activeElement)) leave(); }, 0); }
  document.addEventListener('pointerup', back, true);
  document.addEventListener('change', back, true);
})();
/* More controls than the frame is tall: their type shrinks, and if that is not enough they stand in two columns, until everything is in sight. */
(function () {
  'use strict';
  var sim = document.getElementById('sim'), timer;
  if (!sim) return;
  function over() { return sim.scrollHeight > sim.clientHeight + 2; }
  var k = 1, cv = document.createElement('canvas').getContext('2d');
  /* a closed select cannot wrap: its type shrinks until the chosen words are whole */
  function selects() {
    [].forEach.call(sim.querySelectorAll('select'), function (s) {
      s.style.fontSize = '';
      if (!s.clientWidth || !s.options.length) return;
      var cs = getComputedStyle(s), size = parseFloat(cs.fontSize);
      cv.font = cs.fontWeight + ' ' + size + 'px ' + cs.fontFamily;
      var longest = Math.max.apply(null, [].map.call(s.options, function (o) { return cv.measureText(o.text).width; }));
      var room = s.clientWidth - 2.2 * size;
      if (longest > room) s.style.fontSize = Math.max(size * room / longest, size * 0.6) + 'px';          // 0.6 is still over 18 px on a 1920 px slide (117.14)
      /* still too long: the chosen words stand under the select, on as many lines as they need */
      var under = s.nextElementSibling;
      if (under && under.className !== 'chosen') under = null;
      var chosen = s.selectedIndex >= 0 ? s.options[s.selectedIndex].text : '';
      var px = parseFloat(getComputedStyle(s).fontSize);
      var fits = longest * px / size <= s.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - px;   // px: the arrow
      if (under && fits) { under.remove(); under = null; }
      if (!fits && !under) { under = document.createElement('small'); under.className = 'chosen'; s.insertAdjacentElement('afterend', under); }
      if (under && under.textContent !== chosen) under.textContent = chosen;
    });
  }
  /* one unbreakable formula or label wider than the column: the readout's type gets smaller until it is whole (the
     simulation may rewrite the readout all the time, so the size is kept on the frame, not on the formula) */
  var long = 1;
  function wide() {
    var walk, n, range = document.createRange(), worst = 1;
    [].forEach.call(sim.querySelectorAll('.readout .katex'), function (e) {
      var box = e.closest('.readout').getBoundingClientRect(), left = e.getBoundingClientRect().left, most = 0;
      walk = document.createTreeWalker(e.querySelector('.katex-html') || e, NodeFilter.SHOW_TEXT);
      while ((n = walk.nextNode())) { range.selectNodeContents(n); [].forEach.call(range.getClientRects(), function (r) { most = Math.max(most, r.right); }); }
      var room = box.right - left, need = most - left;
      if (need > room + 1 && room > 0) worst = Math.min(worst, 0.97 * room / need);
    });
    if (worst < 1) sim.style.setProperty('--long', long = Math.max(0.55, long * worst));
  }
  function shrink(floor) {
    while (over() && k > floor) sim.style.setProperty('--fit', k = Math.round(k * 100 - 5) / 100);
  }
  function tighten() {
    if (innerWidth <= 900) return;
    shrink(0.65);
    if (over()) {
      if (!sim.classList.contains('wide')) { sim.classList.add('wide'); sim.style.setProperty('--fit', k = 1); }
      shrink(0.45);
    }
  }
  function fit() {
    sim.classList.remove('wide');
    sim.style.setProperty('--fit', k = 1);
    sim.style.setProperty('--long', long = 1);
    tighten();
    selects();
    wide();
  }
  /* a running simulation changes its readout all the time: then the type only gets smaller, never jumps back, and the
     wait is not started again by every change */
  function later() { if (!timer) timer = setTimeout(function () { timer = 0; tighten(); selects(); wide(); }, 120); }
  addEventListener('resize', fit);
  addEventListener('load', fit);
  if (document.fonts) document.fonts.ready.then(fit);
  new MutationObserver(later).observe(sim, { childList: true, subtree: true });
  sim.addEventListener('change', later);
  /* the simulation builds its picture and controls in its own time: measured again from full size once it has */
  [300, 800, 1600].forEach(function (ms) { setTimeout(fit, ms); });
})();
/* A phone (the deck's slides are cards under 760 px): the frame grows to the simulation's own height, so no control is
   left under its lower edge. The height goes to the box around the frame (--sim-h, oppitunti.css). */
(function () {
  'use strict';
  var frame = window.frameElement, root = document.getElementById('sim-root'), sim = document.getElementById('sim');
  if (!frame || !root || !window.ResizeObserver) return;
  var box = frame.parentElement, phone = window.parent.matchMedia('(max-width:759px)'), wide = 0, full = 0;
  function tall() {
    var h = root.getBoundingClientRect().height;
    if (!phone.matches) { box.style.removeProperty('--sim-h'); return; }
    if (!h) return;                                  /* a hidden slide: measured when it is shown */
    var pad = getComputedStyle(sim);
    h += parseFloat(pad.paddingTop) + parseFloat(pad.paddingBottom);
    /* what sticks out under #sim-root (a table's margin, a tall formula): the frame's scroll height has it */
    if (innerWidth !== wide) { wide = innerWidth; full = 0; }
    if (sim.scrollHeight > sim.clientHeight + 1) full = sim.scrollHeight;
    box.style.setProperty('--sim-h', Math.ceil(Math.max(h, full) + box.offsetHeight - frame.offsetHeight) + 'px');
  }
  new ResizeObserver(tall).observe(root);
  addEventListener('resize', tall);
})();
/* The slide's start state (kalvot.json "start", on the frame as data-start): {"label of the control": value}. The controls are
   set the way a user sets them, once the simulation has built them; its reset button brings the same state back. A control
   is named by the words of its label, never by its place, so the lesson's sim.js needs no change. */
(function () {
  'use strict';
  var frame = window.frameElement, root = document.getElementById('sim-root'), given = frame && frame.getAttribute('data-start');
  if (!given || !root) return;
  var start = JSON.parse(given), names = Object.keys(start), tries = 0;
  function words(el) {
    var label = null, n;
    for (n = el.parentElement; n && n !== root; n = n.parentElement) if (n.tagName === 'LABEL') label = n;
    if (!label) return '';
    var copy = label.cloneNode(true);
    [].forEach.call(copy.querySelectorAll('.katex-mathml,select,option,small,button'), function (x) { x.parentNode.removeChild(x); });
    return copy.textContent.replace(/\u200b/g, '').split('=')[0].replace(/\s+/g, ' ').trim().replace(/ -?\d+([,.]\d+)? ?%?$/, '');
  }
  function control(name) {
    return [].filter.call(root.querySelectorAll('input,select'), function (el) { return words(el) === name; })[0];
  }
  function value(el) { return el.type === 'checkbox' ? String(el.checked) : el.value; }
  function values() { return names.map(function (name) { var el = control(name); return el ? value(el) : null; }); }
  function set() {
    names.forEach(function (name) {                  /* in the given order: a select may change the sliders' ranges */
      var el = control(name);
      if (!el) return;
      if (el.type === 'checkbox') el.checked = !!start[name]; else el.value = start[name];
      el.dispatchEvent(new Event('input', { bubbles: true }));
      el.dispatchEvent(new Event('change', { bubbles: true }));
    });
    /* a graph that draws every value leaves the default's point on the way here */
    [].forEach.call(root.querySelectorAll('button'), function (b) { if (/^(Tyhjennä kuvaaja|Clear (the )?graph)$/.test(b.textContent.trim())) b.click(); });
  }
  (function ready() {
    if (names.every(control)) { set(); return; }
    if (tries++ < 200) setTimeout(ready, 50);
  })();
  /* A reset that put a set control back to the simulation's default: the slide's state again. One that only rewinds the
     motion changes none of them, and what the teacher has chosen stays. */
  var before = null;
  function isReset(t) { var b = t && t.closest && t.closest('button'); return b && /^(Alusta|Reset)$/.test(b.textContent.trim()); }
  root.addEventListener('click', function (e) { if (isReset(e.target)) before = values(); }, true);
  root.addEventListener('click', function (e) {
    if (!isReset(e.target) || !before) return;
    var was = before;
    before = null;
    if (values().some(function (v, i) { return v !== was[i]; })) set();
  });
})();
