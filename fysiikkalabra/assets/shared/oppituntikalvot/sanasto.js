/* The translation of an EN+FI slide with a vocabulary bar (work queue 119). The slide's Finnish lines are already on the
   page: the key T, or the small button in the slide's corner, shows them in the English lines' place, on the same slide and
   step. T and Escape close it, and so does leaving the slide. Reading mode shows both languages and needs neither. */
(function () {
  var stage = document.getElementById('stage'), root = document.documentElement; if (!stage) return;
  var S = [].slice.call(stage.querySelectorAll('.slide.sb'));
  function current() { return stage.querySelector('.slide.cur.sb'); }
  function set(s, on) {
    s.classList.toggle('tr', on);
    var b = s.querySelector('.kv-tr'); if (b) b.setAttribute('aria-pressed', on ? 'true' : 'false');
  }
  function toggle() { var s = current(); if (s) set(s, !s.classList.contains('tr')); }
  S.forEach(function (s) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'kv-tr'; b.textContent = 'FI (T)'; b.lang = 'fi';
    b.title = 'Näytä suomennos (T)'; b.setAttribute('aria-label', b.title); b.setAttribute('aria-pressed', 'false');
    b.onclick = function () { set(s, !s.classList.contains('tr')); b.blur(); };
    (s.querySelector('.vbar') || s).appendChild(b);
  });
  new MutationObserver(function (list) {
    list.forEach(function (m) { var s = m.target; if (s.classList.contains('tr') && !s.classList.contains('cur')) set(s, false); });
  }).observe(stage, { subtree: true, attributes: true, attributeFilter: ['class'] });
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.isComposing || root.classList.contains('kv-read')) return;
    var t = e.target; if (t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable)) return;
    if (e.key === 't' || e.key === 'T') { toggle(); e.preventDefault(); }
    else if (e.key === 'Escape') { var s = current(); if (s && s.classList.contains('tr')) { set(s, false); e.preventDefault(); } }
  });
})();
