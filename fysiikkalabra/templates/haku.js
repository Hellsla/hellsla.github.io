/* Sivustohaku (work queue 86.2, plan docs/briefs/loydettavyys-2026-12-13-suunnitelma.md; B 409). The search runs in the
   browser on haku/<lang>.json (scripts/haku.py), loaded on the first focus of a field. No server, no tracking, and no
   query or choice is stored. The first part (flHaku) is scripts/haku.py's `search` line for line; scripts/test_haku_js.py
   holds the two together. */
(function () {
  "use strict";

  /* ---- words and stems (haku.py) ---- */
  var FI_END = "iden itten ien jen issa issä ille ilta iltä ista istä ssa ssä sta stä lla llä lta ltä lle ksi ina inä ita itä tta ttä ja jä ta tä na nä a ä n t".split(" ")
    .sort(function (a, b) { return b.length - a.length; });   // stable: ties keep the list's order, as Python's sorted()
  var FOLD = [["mm", "mp"], ["nn", "nt"], ["ll", "lt"], ["rr", "rt"], ["ng", "nk"], ["pp", "p"], ["tt", "t"], ["kk", "k"]];
  var VOW = "aeiouyäö";
  var TYPE_BONUS = { l: 60, m: 50, k: 15, f: 10, s: 8, p: 5 };
  var STOP = {
    fi: "ja tai on ei se että kun miten mitä miksi voi ovat sen ne kuin eli myös niin joka jos vai".split(" "),
    en: "the and of a an to in is how what why are for on or it with that can do".split(" ")
  };
  var GREEK_NAMES = { alfa: "α", alpha: "α", beeta: "β", beta: "β", gamma: "γ", delta: "δ", epsilon: "ε", eeta: "η", eta: "η",
    theeta: "θ", teeta: "θ", theta: "θ", lambda: "λ", mu: "μ", myy: "μ", ny: "ν", nu: "ν", pii: "π", pi: "π",
    rho: "ρ", roo: "ρ", sigma: "σ", tau: "τ", fii: "φ", phi: "φ", omega: "ω", omega_: "Ω" };
  var WORD = /[\p{L}\p{N}]+/gu;

  function has(s, c) { return s.indexOf(c) !== -1; }
  function ends(w, list) { return list.some(function (e) { return w.endsWith(e); }); }
  function len(w) { return Array.from(w).length; }
  function words(s) { return String(s).normalize("NFC").toLowerCase().match(WORD) || []; }
  function plain(s) { return String(s).replace(/\$[^$]*\$/g, " "); }

  function stemFi(w) {
    if (len(w) <= 3 || !/^\p{L}+$/u.test(w)) return w;
    if (w.length > 5 && w.endsWith("nen")) w = w.slice(0, -3) + "s";
    if (w.length >= 7 && ends(w, ["utta", "yttä"])) w = w.slice(0, -3) + "d";
    else {
      for (var i = 0; i < FI_END.length; i++) {
        var e = FI_END[i];
        if (w.endsWith(e) && w.length - e.length >= 3) { w = w.slice(0, -e.length); break; }
      }
    }
    if (w.length > 3 && has("aä", w.slice(-1))) w = w.slice(0, -1);
    if (w.length >= 5 && w.endsWith("i")) w = w.slice(0, -1);
    if (w.length > 3 && w.slice(-1) === w.slice(-2, -1) && has(VOW, w.slice(-1))) w = w.slice(0, -1);
    FOLD.forEach(function (f) { w = w.split(f[0]).join(f[1]); });
    if (w.length >= 5 && ends(w, ["ude", "yde", "ise"])) w = w.slice(0, -1);
    if (w.length >= 5 && ends(w, ["us", "ys"])) w = w.slice(0, -1) + "d";
    if (w.length >= 5 && ends(w, ["uks", "yks"])) w = w.slice(0, -2) + "d";
    return w;
  }

  function stemEn(w) {
    if (len(w) <= 3 || !/^\p{L}+$/u.test(w)) return w;
    if (w.endsWith("ies") && w.length > 4) w = w.slice(0, -3) + "y";
    else if (w.endsWith("sses")) w = w.slice(0, -2);
    else if (ends(w, ["ing", "ed"]) && w.length - 3 >= 4) w = w.endsWith("ing") ? w.slice(0, -3) : w.slice(0, -2);
    else if (w.endsWith("es") && w.length > 4) w = w.slice(0, -2);
    else if (w.endsWith("s") && !w.endsWith("ss") && w.length > 3) w = w.slice(0, -1);
    if (w.endsWith("e") && w.length > 4) w = w.slice(0, -1);
    return w;
  }

  function stem(w, lang) { return lang === "en" ? stemEn(w) : stemFi(w); }

  function damerau1(a, b) {
    if (a === b) return true;
    var la = a.length, lb = b.length;
    if (Math.abs(la - lb) > 1) return false;
    var i = 0;
    while (i < Math.min(la, lb) && a[i] === b[i]) i++;
    if (la === lb) {
      if (a.slice(i + 1) === b.slice(i + 1)) return true;
      return i + 1 < la && a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2);
    }
    if (la > lb) { var t = a; a = b; b = t; }
    return a.slice(i) === b.slice(i + 1);
  }

  function queryTerms(q, lang) {
    var ws = String(q).normalize("NFC").match(WORD) || [];
    var one = ws.length === 1;
    ws = ws.map(function (w) {
      var low = len(w) === 1 ? w : w.toLowerCase();
      return one && Object.prototype.hasOwnProperty.call(GREEK_NAMES, w.toLowerCase()) ? GREEK_NAMES[w.toLowerCase()] : low;
    });
    var sw = STOP[lang === "en" ? "en" : "fi"];
    var keep = ws.filter(function (w) { return sw.indexOf(w) === -1; });
    return (keep.length ? keep : ws).map(function (w) { return [w, len(w) === 1 ? w : stem(w, lang)]; });
  }

  /* ---- ranking (haku.py _word_score, _score, search) ---- */
  function wordScore(raw, st, row, weight) {
    var a = (row.a || "").split(" ").filter(Boolean), b = (row.b || "").split(" ").filter(Boolean), y = row.y || [];
    if (len(raw) === 1) return y.indexOf(raw) !== -1 ? 60 : (row.z || []).indexOf(raw) !== -1 ? 40 : 0;
    if (a.indexOf(st) !== -1) return 100 * weight;
    var starts = function (x) { return x.startsWith(st); };
    if (a.some(starts) || words(plain(row.n || "")).some(function (w) { return w.startsWith(raw); })) return 60 * weight;
    if (b.indexOf(st) !== -1) return 30 * weight;
    if (b.some(starts)) return 15 * weight;
    return 0;
  }

  function score(row, terms, syn, fuzzy) {
    var total = 0, inTitle = 0;
    var a = (row.a || "").split(" ").filter(Boolean);
    for (var i = 0; i < terms.length; i++) {
      var raw = terms[i][0], st = terms[i][1];
      var best = wordScore(raw, st, row, 1);
      if (len(raw) > 1 && Object.prototype.hasOwnProperty.call(syn, st)) syn[st].forEach(function (alt) { best = Math.max(best, wordScore(alt, alt, row, 0.8)); });
      if (Object.prototype.hasOwnProperty.call(fuzzy, st)) fuzzy[st].forEach(function (alt) { best = Math.max(best, wordScore(alt, alt, row, 0.5)); });
      if (!best && len(raw) === 1 && terms.length > 1 && words(plain(row.n || "")).indexOf(raw.toLowerCase()) !== -1) best = 20;   // a letter of the title among other words: Newton's, X-ray
      if (!best) return 0;
      total += best;
      if (a.indexOf(st) !== -1 || (len(raw) === 1 && ((row.y || []).indexOf(raw) !== -1 || (row.z || []).indexOf(raw) !== -1))) inTitle++;
    }
    var n = terms.length;
    if (inTitle === n) total += 40;
    if (a.length && a.length === n && inTitle === n) total += 25;
    if (a.length && n && terms[0][1] === a[0]) total += 15;
    return total + (TYPE_BONUS[row.t] || 0) - Math.min(a.length, 12) * 0.1;
  }

  function search(index, q, limit) {
    limit = limit || 20;
    var lang = index.lang, rows = index.r, syn = index.syn || {};
    var terms = queryTerms(q, lang);
    if (!terms.length) return [];
    function run(fuzzy) {
      var res = [];
      rows.forEach(function (r, i) { var s = score(r, terms, syn, fuzzy); if (s) res.push([s, i, r]); });
      res.sort(function (x, y) { return y[0] - x[0] || x[1] - y[1]; });
      return res.slice(0, limit).map(function (x) { return [x[0], x[2]]; });
    }
    var hits = run({});
    if (hits.length) return hits;
    var vocab = new Set();
    rows.forEach(function (r) { ["a", "b"].forEach(function (k) { (r[k] || "").split(" ").forEach(function (w) { if (w.length >= 4) vocab.add(w); }); }); });
    var fuzzy = Object.create(null);
    terms.forEach(function (t) {
      if (len(t[0]) < 5) return;
      var near = Array.from(vocab).filter(function (v) { return damerau1(t[1], v); });
      if (near.length) fuzzy[t[1]] = near;
    });
    return run(fuzzy);
  }

  window.flHaku = { stem: stem, queryTerms: queryTerms, search: search, plain: plain };

  /* ---- the interface: a combobox over a grid (a row is a result, its cells the result and its actions) ---- */
  var script = document.currentScript;
  var loading = null, katexWait = null;

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }

  function loadScript(src) {
    return new Promise(function (ok, no) { var s = el("script"); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  }

  /* KaTeX only when a result has a formula; it is the site's own copy, beside this script */
  function katex() {
    if (window.katex) return Promise.resolve();
    if (!katexWait) {
      var base = new URL("vendor/katex/", script.src).href;
      var l = el("link"); l.rel = "stylesheet"; l.href = base + "katex.min.css"; document.head.appendChild(l);
      katexWait = loadScript(base + "katex.min.js").catch(function (e) { katexWait = null; throw e; });
    }
    return katexWait;
  }

  /* a title with inline LaTeX: the words as text, each formula in its own span that KaTeX fills when it has loaded */
  function mathText(parent, text) {
    String(text).split(/\$([^$]*)\$/).forEach(function (part, i) {
      if (!part) return;
      if (i % 2) { var m = el("span", "haku-tex", part); m.dataset.tex = part; parent.appendChild(m); }
      else parent.appendChild(document.createTextNode(part));
    });
  }

  function render(box) {
    var list = box.querySelectorAll(".haku-tex:not(.haku-done)");
    if (!list.length) return;
    katex().then(function () {
      list.forEach(function (m) { window.katex.render(m.dataset.tex, m, { throwOnError: false }); m.classList.add("haku-done"); });
    }).catch(function () { /* the source stays readable */ });
  }

  var made = 0;
  function start(root) {
    var t = JSON.parse(root.dataset.haku);
    var input = root.querySelector("input"), grid = root.querySelector("[role=grid]"), status = root.querySelector("[role=status]");
    var note = el("p", "haku-none"); note.hidden = true; root.appendChild(note);
    var index = null, rows = [], at = [-1, 0], closed = false, id = ++made;

    function load() {
      if (index) return Promise.resolve(index);
      if (!loading) loading = fetch(t.index).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .catch(function (e) { loading = null; throw e; });
      return loading.then(function (i) { index = i; return i; });
    }

    function select(row, cell) {
      var old = grid.querySelector("[aria-selected=true]");
      if (old) old.removeAttribute("aria-selected");
      at = [row, cell];
      if (row < 0) { input.removeAttribute("aria-activedescendant"); return; }
      var c = rows[row][cell];
      c.setAttribute("aria-selected", "true");
      input.setAttribute("aria-activedescendant", c.id);
      c.scrollIntoView({ block: "nearest" });
    }

    function open(on) {
      grid.hidden = !on;
      input.setAttribute("aria-expanded", on ? "true" : "false");
      if (!on) select(-1, 0);
    }

    function say(text, shown) {
      note.textContent = shown ? text : "";
      note.hidden = !shown;
      status.textContent = shown ? "" : text;
    }

    function cellFor(href, cls) {
      var c = el("span", "haku-cell"); c.setAttribute("role", "gridcell"); c.id = "haku-" + id + "-" + (++made);
      var a = el("a", cls); a.href = href; c.appendChild(a);
      return c;
    }

    function resultRow(r) {
      var row = el("div", "haku-row"); row.setAttribute("role", "row");
      var main = cellFor(r.h, "haku-hit"), a = main.firstChild;
      if (r.c) { a.appendChild(el("span", "haku-mod", r.c)); a.appendChild(document.createTextNode(" ")); }
      mathText(a, r.n);
      if (r.x) { var f = el("span", "haku-tex haku-formula", r.x); f.dataset.tex = r.x; a.appendChild(f); }
      row.appendChild(main);
      var cells = [main];
      (r.v || []).forEach(function (s) {
        var c = cellFor(r.h.split("#")[0] + "#" + s, "haku-act");
        c.firstChild.textContent = index.st[s] || s;
        row.appendChild(c); cells.push(c);
      });
      return { el: row, cells: cells };
    }

    function show() {
      var q = input.value;
      if (!q.trim()) { grid.textContent = ""; rows = []; open(false); say("", false); return; }
      var hits = search(index, q, 20).map(function (x) { return x[1]; });
      var groups = [], by = {};
      hits.forEach(function (r) { if (!by[r.t]) { by[r.t] = []; groups.push(r.t); } by[r.t].push(r); });
      grid.textContent = ""; rows = []; select(-1, 0);
      groups.forEach(function (k) {
        var g = el("div", "haku-group"); g.setAttribute("role", "rowgroup"); g.setAttribute("aria-label", t.types[k]);
        var h = el("div", "haku-g", t.types[k]); h.setAttribute("aria-hidden", "true"); g.appendChild(h);
        by[k].forEach(function (r) { var row = resultRow(r); g.appendChild(row.el); rows.push(row.cells); });
        grid.appendChild(g);
      });
      open(hits.length > 0 && !closed);
      if (hits.length) say((hits.length === 1 ? t.one : t.other).replace("%n", hits.length), false);
      else say(t.none, true);
      render(grid);
    }

    function update() {
      closed = false;
      load().then(show).catch(function () { open(false); say(t.fail, true); });
    }

    input.addEventListener("focus", function () { load().catch(function () { /* said when a word is typed */ }); });
    input.addEventListener("input", update);
    input.addEventListener("keydown", function (e) {
      var isOpen = !grid.hidden && rows.length;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (!rows.length || !index) return;
        if (grid.hidden) { closed = false; open(true); return; }
        var next = at[0] + (e.key === "ArrowDown" ? 1 : -1);
        if (next >= rows.length) next = 0;
        select(next < 0 ? -1 : next, 0);
      } else if ((e.key === "ArrowRight" || e.key === "ArrowLeft") && isOpen && at[0] >= 0) {
        e.preventDefault();
        var c = at[1] + (e.key === "ArrowRight" ? 1 : -1);
        if (c >= 0 && c < rows[at[0]].length) select(at[0], c);
      } else if (e.key === "Enter" && isOpen) {
        e.preventDefault();
        rows[Math.max(at[0], 0)][at[1]].firstChild.click();
      } else if (e.key === "Escape") {
        e.preventDefault();
        if (!grid.hidden || !note.hidden) { closed = true; open(false); say("", false); }
        else { input.value = ""; update(); }
      }
    });
    root.hidden = false;
    if (root.hasAttribute("data-focus")) input.focus();
  }

  if (typeof document !== "undefined") {
    document.querySelectorAll(".haku[data-haku]").forEach(start);
    document.addEventListener("keydown", function (e) {
      if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey || e.defaultPrevented) return;
      var t = e.target;
      if (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT|MATH-FIELD)$/.test(t.tagName)) return;
      var field = document.querySelector(".haku input"), link = document.querySelector("a.nav-search");
      if (!field && !link) return;
      e.preventDefault();
      if (field) field.focus(); else location.href = link.href;
    });
  }
})();
