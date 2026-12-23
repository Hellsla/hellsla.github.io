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
