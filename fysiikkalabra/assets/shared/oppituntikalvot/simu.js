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
  function shrink(floor) {
    var k = 1;
    sim.style.setProperty('--fit', k);
    while (over() && k > floor) sim.style.setProperty('--fit', k = Math.round(k * 100 - 5) / 100);
  }
  function fit() {
    sim.classList.remove('wide');
    sim.style.setProperty('--fit', 1);
    if (innerWidth <= 900) return;
    shrink(0.65);
    if (over()) { sim.classList.add('wide'); shrink(0.45); }
  }
  function later() { clearTimeout(timer); timer = setTimeout(fit, 120); }
  addEventListener('resize', later);
  addEventListener('load', later);
  new MutationObserver(later).observe(sim, { childList: true, subtree: true });
  later();
})();
