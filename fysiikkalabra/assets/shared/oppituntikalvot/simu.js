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
