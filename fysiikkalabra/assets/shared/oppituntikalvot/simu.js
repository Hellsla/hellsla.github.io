/* The simulation never keeps the "next" key: the presenter's keys (page up/down, escape; arrows and space unless a
   control is focused) go to the deck, and after a click or a change the focus goes back to it. */
(function () {
  'use strict';
  if (window.parent === window) return;
  var deck = window.parent;
  document.addEventListener('keydown', function (e) {
    var t = e.target, ctl = t && /^(INPUT|SELECT|BUTTON|TEXTAREA)$/.test(t.tagName), k = e.key;
    var always = k === 'PageUp' || k === 'PageDown' || k === 'Escape';
    var free = !ctl && /^(ArrowLeft|ArrowRight|ArrowUp|ArrowDown| |Home|End|f|F|n|N)$/.test(k);
    if (!always && !free) return;
    e.preventDefault(); e.stopPropagation();
    deck.document.dispatchEvent(new deck.KeyboardEvent('keydown', { key: k, shiftKey: e.shiftKey, bubbles: true, cancelable: true }));
    if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
    deck.focus();
  }, true);
  function back() { setTimeout(function () { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); deck.focus(); }, 0); }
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
      if (longest > room) s.style.fontSize = Math.max(size * room / longest, size * 0.6) + 'px';
    });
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
    tighten();
    selects();
  }
  /* a running simulation changes its readout all the time: then the type only gets smaller, never jumps back, and the
     wait is not started again by every change */
  function later() { if (!timer) timer = setTimeout(function () { timer = 0; tighten(); selects(); }, 120); }
  addEventListener('resize', fit);
  addEventListener('load', fit);
  if (document.fonts) document.fonts.ready.then(fit);
  new MutationObserver(later).observe(sim, { childList: true, subtree: true });
  setTimeout(fit, 300);
})();
