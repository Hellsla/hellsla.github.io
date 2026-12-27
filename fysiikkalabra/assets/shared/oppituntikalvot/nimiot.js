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
  /* Reading mode (work queue 107): the sheet has no fixed height, so a figure's floor comes from its own shape (--ar, used
     by oppitunti.css), and a label that reaches past the figure's edge widens the viewBox, else it would be cut or lost there. */
  var wide = window.matchMedia('(min-width:760px)'), root = document.documentElement;
  function words(e) {
    var k = e.querySelector('.katex-html'), list;
    if (k) list = k.querySelectorAll('.base');
    else { var g = document.createRange(); g.selectNodeContents(e); list = [g]; }
    var r = [];
    [].forEach.call(list, function (q) {
      [].forEach.call(q.getClientRects(), function (c) { if (c.width > 1 && c.height > 1) r.push(c); });
    });
    if (!r.length) return null;
    return { l: Math.min.apply(null, r.map(function (c) { return c.left; })), t: Math.min.apply(null, r.map(function (c) { return c.top; })),
      r: Math.max.apply(null, r.map(function (c) { return c.right; })), b: Math.max.apply(null, r.map(function (c) { return c.bottom; })) };
  }
  function room(svg, slack) {
    var R = svg.getBoundingClientRect(), v = svg.viewBox.baseVal, m = svg.getScreenCTM(); if (!R.width || !v || !m) return false;
    var inv = m.inverse(), x0 = v.x, y0 = v.y, x1 = v.x + v.width, y1 = v.y + v.height, grew = false;
    [].forEach.call(svg.querySelectorAll('.fig-tex, text'), function (e) {
      if (!e.textContent.trim() || getComputedStyle(e).visibility === 'hidden') return;
      var w = words(e); if (!w) return;
      var h = w.b - w.t, over = Math.max(R.left - w.l, w.r - R.right, R.top - (w.t + h * slack), (w.b - h * slack) - R.bottom);
      if (over <= 1) return;                                          /* also a label wholly outside: the slide shows it */
      var a = new DOMPoint(w.l - 3, w.t).matrixTransform(inv), b = new DOMPoint(w.r + 3, w.b).matrixTransform(inv);
      x0 = Math.min(x0, a.x); y0 = Math.min(y0, a.y); x1 = Math.max(x1, b.x); y1 = Math.max(y1, b.y); grew = true;
    });
    if (grew) svg.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].join(' '));
    return grew;
  }
  function widen(figs) {
    var s = figs.length && figs[0].closest('.slide');
    for (var pass = 0; pass < 8; pass++) {
      var more = false;
      figs.forEach(function (f) {
        var was = f.getAttribute('viewBox');
        if (room(f, 0)) { if (f._vb === undefined) f._vb = was; more = true; }
      });
      if (!more) break;
      fit(s);
    }
  }
  /* answer pictures of one shape keep one scale: where one was widened, the others get the same viewBox */
  function level(opts) {
    var boxes = {};
    opts.forEach(function (f) { var was = f._vb === undefined ? f.getAttribute('viewBox') : f._vb; (boxes[was] = boxes[was] || []).push(f); });
    Object.keys(boxes).forEach(function (k) {
      var group = boxes[k];
      if (!group.some(function (f) { return f._vb !== undefined; })) return;
      var v = group.map(function (f) { return f.viewBox.baseVal; });
      var x = Math.min.apply(null, v.map(function (b) { return b.x; })), y = Math.min.apply(null, v.map(function (b) { return b.y; }));
      var w = Math.max.apply(null, v.map(function (b) { return b.x + b.width; })) - x, h = Math.max.apply(null, v.map(function (b) { return b.y + b.height; })) - y;
      group.forEach(function (f) { if (f._vb === undefined) f._vb = k; f.setAttribute('viewBox', [x, y, w, h].join(' ')); });
      fit(group[0].closest('.slide'));
    });
  }
  function figures(slide) {
    return [].filter.call(slide.querySelectorAll('.kbox .fig > svg.sfig'), function (f) { return !f.closest('.k-title') && f.viewBox.baseVal; });
  }
  /* --ar: the picture's shape. --now: the height it would be drawn at without the rules of 107 (its scale then times the
     viewBox's height), so no figure ends up smaller than it was. */
  function shape(svg) {
    var v = svg.viewBox.baseVal;
    svg.style.setProperty('--ar', (v.width / v.height).toFixed(4));
    svg.style.setProperty('--now', (svg._k * v.height).toFixed(1) + 'px');
  }
  function all() {
    var reading = root.classList.contains('kv-read') && wide.matches;
    stage.querySelectorAll('.slide').forEach(function (s) {
      if (!s.offsetWidth) return;
      var figs = figures(s);
      var opts = s.classList.contains('bi') || s.classList.contains('sb') ? [].filter.call(s.querySelectorAll('.kbox .opts svg.sfig'), function (f) { return f.viewBox.baseVal; }) : [];
      s.removeAttribute('data-kv-grow');
      figs.concat(opts).forEach(function (f) { if (f._vb !== undefined) { f.setAttribute('viewBox', f._vb); delete f._vb; } });
      fit(s);
      if (!reading) {
        /* EN+FI (116.3): the figure's column is narrower, so an enlarged label can reach past the picture's edge; the
           viewBox is widened for it, as in reading mode */
        if ((s.classList.contains('bi') || s.classList.contains('sb')) && !s.classList.contains('k-title')) { widen(figs); widen(opts); level(opts); }
        return;
      }
      figs.forEach(function (f) {
        var r = f.getBoundingClientRect(), v = f.viewBox.baseVal;
        f._k = Math.min(r.width / v.width, r.height / v.height);
      });
      figs.forEach(shape);
      s.setAttribute('data-kv-grow', '');        /* an attribute, not a class: the class observer must not see it */
      fit(s);
      for (var pass = 0; pass < 3; pass++) {
        var more = false;
        figs.forEach(function (f) {
          var was = f.getAttribute('viewBox');
          if (room(f, .18)) { if (f._vb === undefined) f._vb = was; shape(f); more = true; }
        });
        if (!more) break;
        fit(s);
      }
    });
  }
  new MutationObserver(all).observe(stage, { attributes: true, attributeFilter: ['class'], subtree: true });
  new MutationObserver(all).observe(root, { attributes: true, attributeFilter: ['class'] });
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
/* An example or a solution whose lower part would be empty: its text grows, at most 1,3 times, never past the sheet. */
(function () {
  'use strict';
  var stage = document.getElementById('stage'), timer;
  var sheets = [].filter.call(document.querySelectorAll('.slide.k-esim .kbox, .slide.k-ratk .kbox'), function (k) { return k.querySelector('.sfig, img'); });
  function used(s) {
    var last = s.lastElementChild;
    return last ? (last.getBoundingClientRect().bottom - s.getBoundingClientRect().top) / s.getBoundingClientRect().height : 1;
  }
  function fits(k, s) {
    return k.scrollHeight <= k.clientHeight + 1 && s.scrollHeight <= s.clientHeight + 1 &&
      [].every.call(s.querySelectorAll('.step, .math, .sym, .ans'), function (e) { return e.scrollWidth <= e.clientWidth + 1; });
  }
  function grow() {
    sheets.forEach(function (k) {
      var s = k.querySelector('.cols > .stack:not(.side)');
      if (!s || !s.clientHeight) return;
      k.classList.remove('grow');
      if (used(s) >= 0.6) return;
      var base = k.closest('.k-esim') ? 1.14 : 1, g = base, max = base * 1.3;
      k.classList.add('grow');
      k.style.setProperty('--grow', g);
      while (g + 0.05 <= max && used(s) < 0.75) {
        k.style.setProperty('--grow', g + 0.05);
        if (!fits(k, s)) { k.style.setProperty('--grow', g); break; }
        g += 0.05;
      }
    });
  }
  function later() { clearTimeout(timer); timer = setTimeout(grow, 40); }
  new MutationObserver(later).observe(stage, { subtree: true, attributes: true, attributeFilter: ['class'], attributeOldValue: false });
  addEventListener('resize', later);
  addEventListener('beforeprint', grow);
  if (document.fonts) document.fonts.ready.then(later);
  later();
})();
/* The title's picture: its empty paper is cut off, so the box is as large as what is drawn and no larger. */
(function () {
  'use strict';
  var svg = document.querySelector('.k-title .fig > .sfig');
  if (!svg || !svg.viewBox.baseVal) return;
  function crop() {
    var v = svg.viewBox.baseVal, x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, X = v.x, Y = v.y, W = v.width, H = v.height;
    [].forEach.call(svg.querySelectorAll('path,line,circle,ellipse,rect,polygon,polyline,text,image,use,foreignObject > *'), function (e) {
      if (e.closest('defs, marker, clipPath, pattern')) return;
      var b, pts, m;
      if (e.namespaceURI !== svg.namespaceURI) {          /* a label: the words, not the wide box they stand in */
        var fo = e.parentNode, t = e.querySelector('.katex') || e, r = t.getBoundingClientRect(), s = svg.getScreenCTM();
        if (!r.width || !s) return;
        s = s.inverse();
        var p = new DOMPoint(r.left, r.top).matrixTransform(s), q = new DOMPoint(r.right, r.bottom).matrixTransform(s);
        pts = [p, q];
      } else {
        b = e.getBBox();
        if (!b.width && !b.height) return;
        if (e.tagName === 'rect' && b.width >= W * 0.97 && b.height >= H * 0.97) return;   /* the paper itself */
        m = svg.getScreenCTM().inverse().multiply(e.getScreenCTM());
        pts = [new DOMPoint(b.x, b.y).matrixTransform(m), new DOMPoint(b.x + b.width, b.y + b.height).matrixTransform(m)];
      }
      pts.forEach(function (p) { x0 = Math.min(x0, p.x); y0 = Math.min(y0, p.y); x1 = Math.max(x1, p.x); y1 = Math.max(y1, p.y); });
    });
    var pad = 0.03 * Math.max(W, H);
    x0 = Math.max(X, x0 - pad); y0 = Math.max(Y, y0 - pad); x1 = Math.min(X + W, x1 + pad); y1 = Math.min(Y + H, y1 + pad);
    if (x1 - x0 < W * 0.3 || y1 - y0 < H * 0.3) return;
    svg.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].join(' '));
    svg.style.setProperty('--ar', ((x1 - x0) / (y1 - y0)).toFixed(4));
  }
  var done = false;
  function once() { if (!done && svg.getScreenCTM() && svg.getBoundingClientRect().width) { done = true; crop(); } }
  if (document.fonts) document.fonts.ready.then(function () { setTimeout(once, 60); });
  else setTimeout(once, 200);
})();
/* Reading mode: the deck (kalvot.js) loads a simulation when its slide is shown; in reading mode no slide is "shown",
   so each one is loaded when it comes near the window. */
(function () {
  'use strict';
  var frames = document.querySelectorAll('.slide iframe[data-src]');
  if (!frames.length || !window.IntersectionObserver) return;
  var root = document.documentElement, seen;
  function load(f) { if (!f.getAttribute('src')) f.src = f.getAttribute('data-src'); }
  function watch() {
    var on = root.classList.contains('kv-read');
    if (!on) { if (seen) seen.disconnect(); seen = null; return; }
    if (seen) return;
    seen = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) load(e.target); }); }, { rootMargin: '50% 0px' });
    frames.forEach(function (f) { seen.observe(f); });
  }
  new MutationObserver(watch).observe(root, { attributes: true, attributeFilter: ['class'] });
  watch();
})();
