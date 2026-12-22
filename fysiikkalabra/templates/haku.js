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
    if (len(raw) === 1) return y.indexOf(raw) !== -1 ? 60 : 0;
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
      var key = len(raw) === 1 ? raw : st;
      if (Object.prototype.hasOwnProperty.call(syn, key)) syn[key].forEach(function (alt) { best = Math.max(best, wordScore(alt, alt, row, 0.8)); });
      if (Object.prototype.hasOwnProperty.call(fuzzy, st)) fuzzy[st].forEach(function (alt) { best = Math.max(best, wordScore(alt, alt, row, 0.5)); });
      if (!best) return 0;
      total += best;
      if (a.indexOf(st) !== -1 || (len(raw) === 1 && (row.y || []).indexOf(raw) !== -1)) inTitle++;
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
})();
