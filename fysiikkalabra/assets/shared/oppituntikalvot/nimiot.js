/* Figure labels on a slide are never smaller than the slide's running text (work queue 87.20): a label that would be is
   drawn larger, about the same point. The figures themselves are the page's and stay as they are. */
(function () {
  var stage = document.getElementById('stage'); if (!stage) return;
  function fit(slide) {
    var want = parseFloat(getComputedStyle(slide).fontSize);
    slide.querySelectorAll('svg.sfig foreignObject').forEach(function (fo) {
      var div = fo.firstElementChild, svg = fo.ownerSVGElement, m = svg.getScreenCTM(); if (!div || !m) return;
      var o = fo._o || (fo._o = { x: +fo.getAttribute('x'), y: +fo.getAttribute('y'), w: +fo.getAttribute('width'), h: +fo.getAttribute('height'),
        f: parseFloat(div.style.fontSize || getComputedStyle(div).fontSize), j: div.style.justifyContent });
      var k = Math.hypot(m.a, m.b);
      var g = Math.max(1, Math.min(1.8, want / (o.f * k) * 1.01));
      var at = o.j === 'center' ? .5 : o.j === 'flex-end' ? 1 : 0;
      div.style.fontSize = (o.f * g) + 'px';
      fo.setAttribute('width', o.w * g); fo.setAttribute('height', o.h * g);
      fo.setAttribute('x', o.x - o.w * (g - 1) * at); fo.setAttribute('y', o.y - o.h * (g - 1) / 2);
    });
  }
  function all() { stage.querySelectorAll('.slide').forEach(function (s) { if (s.offsetWidth) fit(s); }); }
  new MutationObserver(all).observe(stage, { attributes: true, attributeFilter: ['class'], subtree: true });
  addEventListener('resize', function () { requestAnimationFrame(all); });
  addEventListener('beforeprint', all);
  if (document.fonts) document.fonts.ready.then(all);
  all();
})();
/* A sheet with no picture: its text grows until the sheet is full (at most 1,5 times), so it is read from the back. */
(function () {
  'use strict';
  var stage = document.getElementById('stage'), timer;
  var sheets = [].filter.call(document.querySelectorAll('.slide .kbox'), function (k) { return !k.querySelector('.sfig, img, .opts'); });
  sheets.forEach(function (k) { k.classList.add('nofig'); });
  function fits(k) {
    if (k.scrollHeight > k.clientHeight + 1) return false;
    return [].every.call(k.querySelectorAll('.cols, .stack, .step, .math, .sym, .ans'), function (e) {
      return e.scrollWidth <= e.clientWidth + 1 && (!e.matches('.cols, .stack') || e.scrollHeight <= e.clientHeight + 1);
    });
  }
  function grow() {
    sheets.forEach(function (k) {
      if (!k.clientHeight) return;
      var g = 1.5;
      k.style.setProperty('--grow', g);
      while (g > 1 && !fits(k)) k.style.setProperty('--grow', g = Math.round(g * 100 - 5) / 100);
    });
  }
  function later() { clearTimeout(timer); timer = setTimeout(grow, 30); }
  new MutationObserver(later).observe(stage, { subtree: true, attributes: true, attributeFilter: ['class'] });
  addEventListener('resize', later);
  addEventListener('beforeprint', grow);
  if (document.fonts) document.fonts.ready.then(later);
  later();
})();
/* A long word in the title slide's heading makes the heading smaller; it never runs onto the picture. */
(function () {
  'use strict';
  var h = document.querySelector('.k-title h1');
  if (!h) return;
  function fit() {
    if (!h.clientWidth) return;
    var k = 1;
    h.style.fontSize = '';
    var base = parseFloat(getComputedStyle(h).fontSize);
    while (k > 0.6 && h.scrollWidth > h.clientWidth + 1) h.style.fontSize = base * (k -= 0.05) + 'px';
  }
  addEventListener('resize', fit);
  addEventListener('beforeprint', fit);
  new MutationObserver(fit).observe(h.closest('.slide'), { attributes: true, attributeFilter: ['class'] });
  if (document.fonts) document.fonts.ready.then(fit);
  fit();
})();
