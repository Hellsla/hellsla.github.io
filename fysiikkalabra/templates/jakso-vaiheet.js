/* The stage bar of a local course's lesson page (scripts/jaksot.py "stages", 71.8b). It marks the stage being read and, under
   700 px, folds the chips into one button "3/6 Investigate". No data is stored; without the script the chips are plain links.
   A link to something inside a closed box opens the box. */
(function () {
  var bar = document.querySelector(".jk-stagebar");
  if (!bar) return;
  var links = [].slice.call(bar.querySelectorAll(".jk-chips a"));
  var stages = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
  var btn = bar.querySelector(".jk-phone"), total = links.length;
  bar.classList.add("jk-js"); btn.hidden = false;
  function mark() {
    var cur = 0, line = bar.offsetHeight + 24;
    stages.forEach(function (s, i) { if (s && s.getBoundingClientRect().top <= line) cur = i; });
    links.forEach(function (a, i) { if (i === cur) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current"); });
    btn.querySelector(".jk-phone-n").textContent = (cur + 1) + "/" + total;
    btn.querySelector(".jk-phone-t").textContent = links[cur].querySelector("span").textContent;
  }
  var tick = false;
  window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; mark(); }); } }, { passive: true });
  window.addEventListener("resize", mark);
  btn.addEventListener("click", function () { var o = bar.classList.toggle("jk-open"); btn.setAttribute("aria-expanded", o ? "true" : "false"); });
  links.forEach(function (a) { a.addEventListener("click", function () { bar.classList.remove("jk-open"); btn.setAttribute("aria-expanded", "false"); }); });
  function unfold() {
    var id = location.hash.slice(1), t = id && document.getElementById(id), d = t && t.closest("details");
    if (d && !d.open) { d.open = true; t.scrollIntoView(); }
  }
  unfold(); window.addEventListener("hashchange", unfold); mark();
})();
