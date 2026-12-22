/* TSC Mission Projects (scripts/jaksot.py "projektit", 75.S3). The filter by mission works without this script (radio buttons and
   :has() in site.css). The script only says how many projects are shown, and sets the filter to "all" when a link opens a project that the
   chosen mission hides. Nothing is stored. */
(function () {
  var radios = [].slice.call(document.querySelectorAll('.kr-chips input[name="kr-mission"]'));
  var status = document.querySelector(".kr-filter-status");
  if (!radios.length || !status) return;
  function chosen() { var r = radios.filter(function (x) { return x.checked; })[0]; return r ? r.value : "all"; }
  function say() {
    var m = chosen(), total = +status.getAttribute("data-total");
    var n = m === "all" ? total : document.querySelectorAll('.kr-mission[data-mission="' + m + '"] .kr-card').length;
    status.textContent = status.getAttribute(n === 1 ? "data-one" : "data-many").replace("{n}", n).replace("{total}", total);
  }
  radios.forEach(function (r) { r.addEventListener("change", say); });
  function follow() {
    var id = location.hash.slice(1), t = id && document.getElementById(id), s = t && t.closest(".kr-mission");
    if (s && chosen() !== "all" && s.getAttribute("data-mission") !== chosen()) { document.getElementById("kf-all").checked = true; say(); }
  }
  window.addEventListener("hashchange", follow); follow(); say();
})();
