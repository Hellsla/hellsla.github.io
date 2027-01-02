"""The teacher's lesson slides (work queue 87.20; scripts/oppituntikalvot.py). No build is needed: every deck is written
into a temporary folder and served from there.

  python scripts/test_oppituntikalvot.py            every deck
  python scripts/test_oppituntikalvot.py --shots DIR  also a screenshot of every slide, all steps shown, at 1920x1080

Static: every source renders, its numbers are filled in; no exercise of the chapter is used on a slide; noindex; no
address outside the folder; no page of the site's sources and not the presentations' catalogue links a deck.
Browser: at 1920x1080 (full screen: no bar, no padding) no console error, nothing outside its slide or scrolled, running
text at least 36 px and figure labels at least as large as the running text; the simulation's frame is loaded only on its slide, and Page Down
from inside it moves the deck; at 390 px no sideways scroll of the page; printed, every step is shown."""
import argparse, base64, concurrent.futures, functools, html, io, http.server, inspect, json, os, pathlib, re, shutil, socketserver, subprocess, sys, tempfile, threading

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _browser, kalvot_parit as parit, kalvot_sanasto as sanasto, oppituntikalvot as ok

ROOT = HERE.parent
passed = failed = 0
FAILED = []


def check(name, good, detail=""):
    global passed, failed
    if good: passed += 1
    else:
        failed += 1; FAILED.append(f"FAIL {name}" + (f": {detail}" if detail else "")); print(FAILED[-1])


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


# the smallest running text and figure label, and what sticks out of the shown slide
MEASURE = r"""() => {
  const s = document.querySelector('.slide.cur'), r = s.getBoundingClientRect(), out = [], small = [], labels = [];
  const skip = 'aside, .kv-tr, .sk, .badge, .eyebrow, .ans-l, .vh, .katex-mathml, .katex, .opt-k, svg, .poster-fig, .credit, figcaption';   // a photograph's credit line is small on purpose
    // the small-capital labels are not running text
  for (const e of s.querySelectorAll('*')) {
    if (e.closest('aside, .vh, .katex-mathml, .poster-fig')) continue;
    const b = e.getBoundingClientRect(); if (!b.width || !b.height) continue;
    if (!e.closest('svg, .katex') && (b.left < r.left - 1 || b.right > r.right + 1 || b.top < r.top - 1 || b.bottom > r.bottom + 1)) out.push(e.tagName + '.' + e.className);
    if (!e.closest(skip) && [...e.childNodes].some(c => c.nodeType === 3 && c.textContent.trim())) {
      const f = parseFloat(getComputedStyle(e).fontSize); if (f < (e.closest('.bi .fi, .bi .gloss, .vbar .vf') ? 31 : 35.9)) small.push([Math.round(f * 10) / 10, e.textContent.trim().slice(0, 30)]); }
  }
  for (const d of s.querySelectorAll('.sfig .fig-tex')) {
    const fo = d.closest('foreignObject'), svg = fo.closest('svg'), m = svg.getScreenCTM(); if (!m) continue;
    const f = parseFloat(getComputedStyle(d).fontSize) * Math.hypot(m.a, m.b); const want = parseFloat(getComputedStyle(s).fontSize); if (f < want - 1) labels.push([Math.round(f), d.textContent.slice(0, 20)]);
  }
  for (const e of s.querySelectorAll('.stack, .kbox, .cols')) if (e.scrollHeight > e.clientHeight + 2) out.push('clipped ' + e.className);
  return { out: out.slice(0, 4), small: small.slice(0, 4), labels: labels.slice(0, 4) };
}"""


# the litre alone is L on the slides (teacher, B 1003): a small l in a text command of a formula (not a subscript), after
# a number, or in a unit ("l/min", "kJ/l", "kPa·l"). A plain italic l in a formula is a length and stays; ml and dl stay.
LITRE_TEX = re.compile(r"(?<![_{])(?<!_\{)\\(?:text[a-z]*|math(?:rm|sf|bf|tt))\{(?:[^{}]*[^A-Za-zÅÄÖåäö{}])?l(?:[^A-Za-zÅÄÖåäö{}][^{}]*)?\}")
LITRE_SANS = re.compile(r"\\textsf\{[^{}]*L[^{}]*\}")     # L is in the same upright serif as the other units (\text)
LITRE_PLAIN = re.compile(r"(?<![_^])\d(?:\{,\}|\\,|\s)+l(?![\w'’-])|(?<![\w\\])l/(?:min|s|h|kg|100)|(?<=[A-Za-zµ])[/·⋅]l(?!\w)")


def small_litres(page):
    """The places of a deck's page (texts, formulas and figure labels) where a litre is written with a small l or in sans."""
    t = html.unescape(re.sub(r"<(script|style)\b.*?</\1>", " ", page, flags=re.S))
    seen = re.sub(r"<[^>]+>", "|", t) + " " + " ".join(re.findall(r'(?:alt|aria-label|title)="([^"]*)"', t))
    return sorted({" ".join(seen[max(0, m.start() - 20):m.end() + 5].split()) for rx in (LITRE_TEX, LITRE_SANS, LITRE_PLAIN) for m in rx.finditer(seen)})[:4]


def static(p):
    """The checks of one deck that need no browser."""
    folder, deck = ok.load(p, "fi")
    files = ok.render(p)
    page = files[f"{folder.name}.html"]
    # a renewed deck (work queue 118, it uses "layout") may grow where the teacher's commission of 2026-12-27 splits a heavy slide
    # ("Kalvojen kokonaismäärää saa kasvattaa perustellusti"); the others keep the 12-17 of 2026-12-23
    most = 22 if any("layout" in x for x in deck["slides"]) else 17
    check(f"{folder.name}: 12-{most} slides", 12 <= len(deck["slides"]) <= most, len(deck["slides"]))
    for name, text in files.items():
        check(f"{name}: noindex", '<meta name="robots" content="noindex">' in text)
        check(f"{name}: nothing from outside", not re.search(r'(?:src|href)="(?:https?:)?//', text))
    ids = re.findall(r'<[^<>]*\sid="([^"]+)"', page)
    check(f"{folder.name}: every id on the page is one of a kind (a figure used twice keeps its parts)", len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})[:4])
    photos = re.findall(r'<figure[^>]*\bcredited\b[^>]*>.*?</figure>', page, re.S)
    check(f"{folder.name}: every photograph has its creator and licence on the slide", all("<figcaption>" in f for f in photos), photos[:1])
    check(f"{folder.name}: no unfilled number and no raw maths delimiter left open", "{n:" not in page)
    pencils(folder.name, deck)
    check(f"{folder.name}: a litre alone is L, set like the other units", not small_litres(page), small_litres(page))
    nums = ok.computed(folder, deck.get("calc"))
    for key in ("ex-v", "ex-T", "sim-v-r1", "sim-v-r2"):
        if key in nums: check(f"{folder.name}: {key} is computed", nums[key] > 0)
    ex_file = folder / "exercises/exercises.json"                # a FY9 unit has no exercises of its own
    exs = json.loads(ex_file.read_text()) if ex_file.is_file() else {}
    source = p.read_text()
    given = [e for v in exs.values() if isinstance(v, list) for e in v]
    check(f"{folder.name}: no exercise is used on a slide (its solution would be shown in class)", not [e["id"] for e in given if e["id"] in source])
    # nor under another name: no two-number set of a task's text stands on one example slide
    num = lambda s: {x.replace("{,}", ".") for x in re.findall(r"\d+(?:(?:\{,\}|\.)\d+)?(?=\\,\\text)", s)}
    for s in (s for s in deck["slides"] if s["type"] == "esimerkki"):
        mine = num(json.dumps(s.get("left", []), ensure_ascii=False).replace("\\\\", "\\"))
        same = [e["id"] for e in given if len(num(e.get("text", ""))) > 1 and num(e.get("text", "")) <= mine]
        check(f"{folder.name} {s['id']}: the example is no task of the chapter", not same, same)


# the reveal steps, the pictures and the simulations of every slide: the same in FI, EN and EN+FI
SHAPE = r"""() => [...document.querySelectorAll('.slide')].map(s => { const keys = new Set(); let alone = 0;
  s.querySelectorAll('.f').forEach(e => { const d = e.getAttribute('data-f'); if (d) keys.add(d); else alone++; });
  return [s.id, keys.size + alone, s.querySelectorAll('svg.sfig, img').length, s.querySelectorAll('iframe').length, [...keys]]; })"""


def bilingual_static(p):
    """EN+FI (work queue 116.1) of the English source `p`: the pairs, the key terms and the page, without a browser."""
    name = p.parent.name
    files = ok.render(p, ok.BI)
    page = files[f"{name}-en-fi.html"]
    check(f"{name} en-fi: one page, the simulations are the English ones", list(files) == [f"{name}-en-fi.html"], list(files))
    check(f"{name} en-fi: noindex, the page's language is English", '<meta name="robots" content="noindex">' in page and '<html lang="en"' in page)
    check(f"{name} en-fi: nothing from outside, no unfilled number", not re.search(r'(?:src|href)="(?:https?:)?//', page) and "{n:" not in page)
    ids = re.findall(r'<[^<>]*\sid="([^"]+)"', page)
    check(f"{name} en-fi: every id is one of a kind", len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})[:4])
    check(f"{name} en-fi: a litre alone is L", not small_litres(page), small_litres(page))
    en, fi = page.count('<span class="en">'), page.count('<span class="fi" lang="fi">')
    if sanasto.of(p.parent) is not None:       # a deck with a vocabulary bar (work queue 119): the English slides and the Finnish lines behind them
        check(f"{name} en-fi: the Finnish lines are on the page", en >= fi > 20, (en, fi))
        english = len(json.loads(p.read_text(encoding="utf-8"))["slides"])
        check(f"{name} en-fi: the English deck's slides, none split", page.count('<section class="slide') == english)
        folder, deck = ok.bilingual(p)
        said = lambda o: {o} if isinstance(o, str) else set().union(*(said(v) for v in (o.values() if isinstance(o, dict) else o))) if isinstance(o, (dict, list)) else set()
        alone = untranslated(deck, said(ok.load(ok.finnish_of(p), "fi")[1]))
        dropped = sum(v == "" for own in parit.adjustments(folder)["slides"].values() for v in own.get("fi", {}).values())
        check(f"{name} en-fi: every English line has its Finnish one", len(alone) <= dropped, alone[:4])
        check(f"{name} en-fi: a bar and the translation's script", 'class="vbar' in page and '<script src="sanasto.js">' in page)
        return
    check(f"{name} en-fi: both languages are on the page (a line of maths only stands once)", en >= fi > 20, (en, fi))
    folder, deck = ok.bilingual(p)
    table = parit.terms()
    dropped = sum(v == "" for own in parit.adjustments(folder)["slides"].values() for v in own.get("fi", {}).values())
    said = lambda o: {o} if isinstance(o, str) else set().union(*(said(v) for v in (o.values() if isinstance(o, dict) else o))) if isinstance(o, (dict, list)) else set()
    same = said(ok.load(ok.ROOT / "content/fi" / p.relative_to(ok.ROOT / "content/en"), "fi")[1])     # "Tsunami": one line says both
    alone = [(w, x.en) for w, x in parit.pairs_of(deck) if not x.fi and x.en not in same and re.search(r"[A-Za-z]{3}", re.sub(r"\$[^$]*\$", "", x.en))]
    check(f"{name} en-fi: a text without Finnish only where {parit.ADJUST} drops it", len(alone) <= dropped, alone[:4])
    terms = [(w, x.en, x.fi) for w, x in parit.pairs_of(deck) if x.fi and parit.concepts(x.en, "en", table) != parit.concepts(x.fi, "fi", table)]
    check(f"{name} en-fi: the same key terms are marked in both languages", not terms, terms[:3])
    check(f"{name} en-fi: the key terms are marked", page.count('class="key-term"') >= 4, page.count('class="key-term"'))


def bilingual_exceptions():
    """The exceptions of kalvot_enfi.json (116.3): "side" moves a left block under the picture; "split" makes one slide two; "same" accepts a place only while the
    sources still differ there, and a null drops the Finnish block that holds the line."""
    def deck(left): return {"id": "koe", "title": "Koe", "slides": [{"id": "a", "type": "teoria", "title": "T", "left": left}]}
    en = [{"p": "Because $F = ma$."}]
    fi = [{"p": "Koska:"}, {"math": "F = ma"}]
    def built(a, b, own):
        try: return parit.merge(deck(a), deck(b), {"slides": {"a": own}} if own else {"slides": {}}, lambda s, l: "")
        except ValueError as e: return str(e)
    check("en-fi: a formula on a line of its own does not pair by itself", "do not pair" in str(built(en, fi, {})))
    drop = {"F = ma": None, "Koska:": "Koska niin."}
    check("en-fi: dropping it is not enough while the formulas differ", "do not pair" in str(built(en, fi, {"fi": drop})))
    got = built(en, fi, {"fi": drop, "same": {"left 1": "the formula is in the English sentence"}})
    check("en-fi: a dropped block and an accepted difference pair", not isinstance(got, str) and got["slides"][0]["left"][0]["p"].fi == "Koska niin.", got)
    check("en-fi: an accepted difference that is gone is an error", "no longer differ" in str(built(en, en, {"same": {"left 1": "x"}})))
    got = built(en, en, {"side": ["Because $F = ma$."]})
    check("en-fi: a block can go under the picture", not isinstance(got, str) and not got["slides"][0]["left"] and got["slides"][0]["right"][-1]["p"].en == "Because $F = ma$.", got)
    check("en-fi: a block to move that is not there is an error", "no such block" in str(built(en, en, {"side": ["x"]})))
    two = [{"fig": "kalvo/a", "f": False}, {"p": "First $F = ma$ here.", "f": False}, {"p": "Because $F = ma$."}]
    got = built(two, two, {"split": "Because $F = ma$."})
    one, rest = got["slides"] if not isinstance(got, str) and len(got["slides"]) == 2 else ({}, {})
    check("en-fi: a slide splits from a block on, the picture on both", [list(x)[0] for x in one.get("left", [])] == ["fig", "p"] and [list(x)[0] for x in rest.get("left", [])] == ["fig", "p"]
          and rest.get("id") == "a-2" and rest.get("of") == "a" and one["title"].en == "T (1/2)" and rest["title"].en == "T (2/2)", got)
    check("en-fi: a split at a block that is not there is an error", "no such block" in str(built(two, two, {"split": "x"})))
    got = parit.pair("**A** near, **B** far", "**A** lähellä, **B** kaukana")
    check("a line that lists several choices keeps each letter in both languages", got.fi == "**A** lähellä, **B** kaukana", got.fi)


def untranslated(deck, same):
    """The English lines with words that have no Finnish line (nor say the same in both languages)."""
    return [x.en for _, x in parit.pairs_of(deck) if not x.fi and x.en not in same and re.search(r"[A-Za-z]{3}", re.sub(r"\$[^$]*\$", "", x.en))]


# the vocabulary bar in the browser: its share of the slide, no sideways overflow, and no term seen before its step
BAR = r"""() => { const s = document.querySelector('.slide.cur'), b = s.querySelector('.vbar'); if (!b) return [];
  const out = [], r = b.getBoundingClientRect(), h = r.height / s.getBoundingClientRect().height * 100;
  if (h > 15) out.push('bar ' + h.toFixed(1) + ' % of the slide');
  if (b.scrollWidth > b.clientWidth + 1) out.push('bar overflows');
  for (const v of b.querySelectorAll('.vt')) {
    const q = v.getBoundingClientRect(), f = v.getAttribute('data-f');
    if (q.left < r.left - 1 || q.right > r.right + 1 || q.bottom > r.bottom + 1) out.push('term outside the bar: ' + v.textContent);
    const due = !f || [...s.querySelectorAll('[data-f="' + f + '"]')].some(e => !e.classList.contains('vt') && e.classList.contains('on'));
    if (!due && +getComputedStyle(v).opacity > 0.01 && getComputedStyle(v).visibility !== 'hidden') out.push('term before its step: ' + v.textContent);
  }
  const k = b.querySelector('.kv-tr');
  if (k) { const a = getComputedStyle(k, '::after'), q = k.getBoundingClientRect(), w = parseFloat(a.width), t = parseFloat(a.height), y = q.top + q.height / 2;
    if (!(w >= 44 && t >= 44)) out.push('touch area under 44 px: ' + w + ' x ' + t);
    else if (y - t / 2 < r.top - 1 || y + t / 2 > r.bottom + 1) out.push('touch area leaves the bar'); }
  return out; }"""

# the translation of a slide whose pictures hold choices: the choices stand in the bar, and the bar holds them
CHOICES = r"""() => { const s = document.querySelector('.slide.cur'), c = s.querySelector('.vbar > .vc'); if (!c) return [];
  s.classList.add('tr'); const b = s.querySelector('.vbar'), r = b.getBoundingClientRect(), out = [];
  if (!c.getClientRects().length) out.push('choices not shown');
  if (b.scrollWidth > b.clientWidth + 1 || r.height > s.getBoundingClientRect().height * 0.15) out.push('bar overflows with the choices');
  for (const x of c.children) { const q = x.getBoundingClientRect(); if (q.left < r.left - 1 || q.right > r.right + 1 || q.top < r.top - 1 || q.bottom > r.bottom + 1) out.push('choice outside the bar: ' + x.textContent); }
  s.classList.remove('tr'); if (c.getClientRects().length) out.push('choices shown without the translation');
  return out; }"""


# the translation's display formulas are Finnish: a decimal comma; presenting keeps the English point
POINTS = r"""() => { const s = document.querySelector('.slide.cur'); if (!s.classList.contains('sb')) return [];
  const seen = () => [...s.querySelectorAll('.math .katex-html')].filter(e => e.getClientRects().length).map(e => e.textContent);
  const en = seen(); s.classList.add('tr'); const fi = seen(); s.classList.remove('tr'); const out = [];
  if (fi.length !== en.length) out.push('formulas while translating: ' + fi.length + ' of ' + en.length);
  fi.forEach((t, i) => { if (/\d\.\d/.test(t)) out.push('decimal point while translating: ' + t);
    else if (/\d\.\d/.test(en[i] || '') && !/\d,\d/.test(t)) out.push('no decimal comma: ' + t); });
  /* read from the TeX: a list "n = 1, 2, 3" has a space after its comma, a decimal comma has none (fy5-13) */
  const tex = [...s.querySelectorAll('.math annotation')].filter(e => !e.closest('.fi-m')).map(e => e.textContent);
  if (tex.length < en.length) out.push('no TeX source for ' + (en.length - tex.length) + ' formulas');
  if (tex.some(t => /\d(\{,\}|,)\d/.test(t) && !/\d(\{,\}|,)\d{3}/.test(t))) out.push('decimal comma in English');
  return out; }"""


def bar_checks(pg, where):
    """Every step of the shown slide, from the first."""
    k = pg.evaluate("[...document.querySelectorAll('.slide')].findIndex(s => s.classList.contains('cur'))")
    pg.evaluate(f"kalvot.show({k})"); bad = []
    for _ in range(12):
        pg.wait_for_timeout(260); bad += pg.evaluate(BAR)
        if pg.evaluate("!document.querySelector('.slide.cur .f:not(.on)')"): break
        pg.evaluate("kalvot.next()")
    check(f"{where}: the bar fits, is at most 15 % high and shows no term early", not bad, bad[:3])
    points = pg.evaluate(POINTS)
    check(f"{where}: the translation's display formulas have the decimal comma", not points, points[:3])
    said = pg.evaluate(CHOICES)
    check(f"{where}: the pictures' choices stand in Finnish in the bar while translating", not said, said[:3])
    pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(260)


def bar_faults(pg, where):
    """The bar's checks find a planted fault: a bar too high, a term too wide, a term seen early."""
    k = pg.evaluate("[...document.querySelectorAll('.slide')].findIndex(s => s.querySelector('.vbar .vt.f'))")
    if k < 0: return
    for name, css, word in (("too high", ".vbar{min-height:12em!important}", "of the slide"), ("too wide", ".vt{min-width:70%!important;flex:none}", "bar"),
                            ("early", ".js .vbar .vt.f{opacity:1!important;visibility:visible!important}", "before its step"),
                            ("small button", ".kv-tr::after{width:20px!important;height:20px!important}", "touch area")):
        pg.evaluate(f"kalvot.show({k})"); tag = pg.add_style_tag(content=css); pg.wait_for_timeout(300)
        got = pg.evaluate(BAR); tag.evaluate("e => e.remove()")
        check(f"{where}: the bar check finds a planted fault ({name})", any(word in g for g in got), got)


def vocabulary_exceptions():
    """The vocabulary bar (work queue 119): a slide's terms are data, and a missing or doubled one stops the build."""
    table = {"mass": {"en": "mass", "fi": "massa"}, "net-force": {"en": "net force", "fi": "kokonaisvoima"}}
    def deck():
        return {"id": "koe", "slides": [{"id": "a", "type": "teoria", "title": parit.Pair("T", "T"), "pairs": True, "left": [
            {"p": parit.pair("The net force changes the mass $m_{mass}$.", "Kokonaisvoima."), "f": False},
            {"p": parit.pair("The mass doubles.", "Massa kaksinkertaistuu.")}]}]}
    def built(slides, t=table):
        d = deck()
        try: sanasto.apply(d, {"slides": slides}, t); return d["slides"][0]
        except ValueError as e: return str(e)
    got = built({"a": [["net-force"], ["mass", "left2"]]})
    check("vocabulary: two terms in order, the second at the step of its block", not isinstance(got, str) and [(v["en"], v["step"]) for v in got["vocab"]] == [("net force", None), ("mass", "t-left2")]
          and got["left"][1]["f"] == "t-left2", got)
    check("vocabulary: a term is marked once, never in a formula, never before its step",
          not isinstance(got, str) and ok.md(got["left"][0]["p"]).count("key-term") == 1 and "m_{mass}" in ok.md(got["left"][0]["p"]) and ok.md(got["left"][1]["p"]).count("key-term") == 1,
          got if isinstance(got, str) else [ok.md(x["p"]) for x in got["left"]])
    check("vocabulary: a slide without terms gets no bar", built({"a": []}).get("vocab") == [])
    check("vocabulary: a slide that is not listed stops the build", "not listed" in str(built({})))
    check("vocabulary: a slide the deck does not have stops the build", "no slide" in str(built({"a": [], "b": []})))
    check("vocabulary: an unknown term stops the build", "no such term" in str(built({"a": [["nope"]]})))
    check("vocabulary: a term without Finnish stops the build", "both languages" in str(built({"a": [["mass"]]}, {"mass": {"en": "mass", "fi": ""}})))
    check("vocabulary: a doubled term stops the build", "twice" in str(built({"a": [["mass"], ["mass", "left2"]]})))
    check("vocabulary: the same words under two ids are doubled too", "twice" in str(built({"a": [["mass"], ["m2"]]}, {**table, "m2": {"en": "Mass", "fi": "massa"}})))
    check("vocabulary: six terms stop the build", "more than 5" in str(built({"a": [[k] for k in "abcdef"]}, {k: {"en": k, "fi": k} for k in "abcdef"})))
    check("vocabulary: a term before the step that says it stops the build", "before the step" in str(built({"a": [["m3"]]}, {"m3": {"en": "doubles", "fi": "x"}})))
    # a list revealed row by row (122.2): a term names one row and shares its step, the others stay steps of their own
    def listed(rows, **block):
        d = deck(); d["slides"][0]["left"] = [{"list": [parit.pair("The area is equal.", "Pinta-ala."), parit.pair("The mass doubles.", "Massa.")], **block}]
        try: sanasto.apply(d, {"slides": {"a": rows}}, table); return d["slides"][0]
        except ValueError as e: return str(e)
    got = listed([["mass", "left1.2"]])
    html_ = "" if isinstance(got, str) else ok.block(got["left"][0], {})
    check("vocabulary: a term shares the step of one row of a list, the other rows keep their own", not isinstance(got, str) and got["vocab"][0]["step"] == "t-left1.2"
          and re.findall(r"<li([^>]*)>", html_) == [' class="f"', ' class="f" data-f="t-left1.2"'] and html_.count("key-term") == 1 and html_.index("key-term") > html_.index("t-left1.2"), got if isinstance(got, str) else html_)
    check("vocabulary: a row the list does not have stops the build", "no block" in str(listed([["mass", "left1.3"]])))
    check("vocabulary: a row of a block that is no list stops the build", "no block" in str(built({"a": [["mass", "left2.1"]]})))
    check("vocabulary: a row of a list that shows at once stops the build", "shows at once" in str(listed([["mass", "left1.2"]], f=False)))
    check("vocabulary: a term before the row that says it stops the build", "before the step" in str(listed([["mass"]])))
    d = deck(); d["slides"][0]["left"][1]["p"] = parit.Pair("A line without Finnish.", "")
    check("vocabulary: an English line without Finnish is found", untranslated(d, set()) == ["A line without Finnish."], untranslated(d, set()))
    d = deck(); d["slides"][0]["vocab"] = [1]
    try: sanasto.choices(d, {"choices": {"a": [["A", "ei kuvassa"]]}}, {"massa"}); got = None
    except ValueError as e: got = str(e)
    check("vocabulary: a choice that is no word of the Finnish pictures stops the build", got and "not the words" in got, got)
    check("vocabulary: a step of a block that shows at once stops the build", "shows at once" in str(built({"a": [["mass", "left1"]]})))


def bilingual_browser(b, base, name):
    """The three pages of one chapter side by side: the same steps and pictures, and the switch keeps the place."""
    urls = {m: f"{base}/kalvot/{name}{'' if m == 'fi' else '-' + m}.html" for m in ok.MODES}
    pg = b.new_page(viewport={"width": 1366, "height": 768}, reduced_motion="reduce")
    shape = {}
    for m, u in urls.items():
        pg.goto(u); pg.wait_for_function("window.kalvot"); shape[m] = pg.evaluate(SHAPE)
    pg.goto(urls[ok.BI]); pg.wait_for_function("window.kalvot")
    halves = dict((a, (o, pics)) for a, o, pics in pg.evaluate("[...document.querySelectorAll('.slide[data-kv-of]')].map(s => [s.id, s.getAttribute('data-kv-of'), s.querySelectorAll('svg.sfig, img').length])"))
    joined = []                          # a split slide counts as the one it is: its steps together, its pictures once
    for x in shape[ok.BI]:
        if x[0] in halves:           # a picture's own step stands on both halves and is one step of the slide
            joined[-1][1] += x[1] - len(set(joined[-1][4]) & set(x[4])); joined[-1][4] = joined[-1][4] + x[4]
        else: joined.append(list(x))
    whole, shape[ok.BI] = shape[ok.BI], joined
    split_pics = {o for o, _ in halves.values()}
    for i, x in enumerate(joined):
        if x[0] in split_pics: x[2] = shape["fi"][i][2]
    for two, (one, _) in halves.items():              # back and forth: each half comes back to itself
        for k in ("", "/1"):
            n1 = next(x[1] for x in whole if x[0] == one)
            if k and not next(x[1] for x in whole if x[0] == two): continue
            pg.goto("about:blank"); pg.goto(urls[ok.BI] + f"#{two}{k}"); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(200)
            there = pg.evaluate("location.hash") or f"#{two}{k}"
            pg.click(f".bar .kv-modes a[href='{urls['fi'].rsplit('/', 1)[1]}']"); pg.wait_for_url(lambda u: u.split("#")[0] == urls["fi"]); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(200)
            at_fi = pg.evaluate("location.hash")
            check(f"{name}: from the split half {two}{k} the Finnish deck is on {one}", at_fi.split("/")[0] == f"#{one}", at_fi)
            pg.click(f".bar .kv-modes a[href='{urls[ok.BI].rsplit('/', 1)[1]}']"); pg.wait_for_url(lambda u: u.split("#")[0] == urls[ok.BI]); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(200)
            got = pg.evaluate("document.querySelector('.slide.cur').id")
            check(f"{name}: and back on {two}{k}", got == two, (got, there, at_fi))
    for m in ("en", ok.BI):
        diff = [(x, y) for x, y in zip(shape["fi"], shape[m]) if x[:4] != y[:4]]
        check(f"{name} {m}: the slides, reveal steps and pictures of the Finnish deck", len(shape["fi"]) == len(shape[m]) and not diff, diff[:3])
    place = "[document.querySelector('.slide.cur').id, location.hash, document.querySelectorAll('.slide.cur .f.on, .slide.cur .f.shown').length]"
    slide = next(i for i, x in enumerate(shape["fi"]) if x[1] >= 2)          # a slide with steps, one of them shown
    for query in ("", "?tila=lue"):
        pg.goto(urls["fi"] + query); pg.wait_for_function("window.kalvot")
        if query:       # reading: the current slide is the last one starting in the top 40 % of the window, so a short one hands over to the next
            tall = pg.evaluate("[...document.querySelectorAll('.slide')].map(s => s.getBoundingClientRect().height > innerHeight * .45)")
            slide = next(i for i, x in enumerate(shape["fi"]) if x[1] >= 2 and tall[i])
            pg.evaluate(f"document.querySelectorAll('.slide')[{slide}].scrollIntoView()"); pg.wait_for_timeout(500)
        else:
            pg.evaluate(f"kalvot.show({slide}); kalvot.next()"); pg.wait_for_timeout(300)
        want = "#" + shape["fi"][slide][0] if query else pg.evaluate("location.hash")     # reading writes no address until the reader moves
        for m in (ok.BI, "en", "fi"):
            pg.click(f".bar .kv-modes a[href='{urls[m].rsplit('/', 1)[1]}']")
            pg.wait_for_url(lambda u: u.split("?")[0].split("#")[0] == urls[m]) ; pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(300)
            got = pg.evaluate("[location.search, location.hash, document.querySelector('.bar .kv-modes [aria-current]').textContent]")
            if query:
                got[1] = got[1].split("/")[0]
            exp = want
            if m == ok.BI and "/" in want:                  # a split slide: the steps past the first half are the second's
                sid, k = want[1:].split("/")
                one = next((x[1] for x in whole if x[0] == sid), 0)
                if f"{sid}-2" in halves and int(k) > one:
                    two = next(x for x in whole if x[0] == f"{sid}-2")
                    first = next(x for x in whole if x[0] == sid)
                    exp = f"#{sid}-2/{int(k) - one + len(set(first[4]) & set(two[4]))}"
            check(f"{name}{query}: switching to {m} keeps the slide, the step and the mode", got == [query, exp, ok.MODES[m][0]], (got, query, exp))
    for size in ({"width": 390, "height": 844}, {"width": 1280, "height": 720}):
        pg.set_viewport_size(size); pg.goto(urls[ok.BI] + "?tila=lue"); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(500)
        check(f"{name} en-fi reading at {size['width']} px: no sideways scroll", pg.evaluate("document.scrollingElement.scrollWidth <= innerWidth + 1"))
        check(f"{name} en-fi reading at {size['width']} px: the switch is in sight", pg.evaluate("document.querySelector('.bar .kv-modes').getClientRects().length > 0"))
    pg.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots"); ap.add_argument("--jobs", type=int, default=(os.cpu_count() or 2) * 3 // 2, help="decks tested at a time")
    ap.add_argument("--deck", help="one deck only, without the checks of the template (what a parallel run starts)")
    ap.add_argument("--shard", help="i/n: only every n-th deck of the sorted list from the i-th; common: only the checks of all decks together and of the template (CI runs each as a job of its own); without it everything runs")
    a = ap.parse_args()
    common = a.shard == "common"
    si, sn = (0, 1) if common or not a.shard else (int(x) for x in a.shard.split("/"))
    if not 0 <= si < sn: ap.error(f"--shard {a.shard}: not common, nor i/n with 0 <= i < n")
    paths = ok.sources() + ok.solo()     # an EN+FI-only deck (work queue 120) is its English source
    if a.deck:
        paths = [p for p in paths if p.parent.name == a.deck]
        check(f"there is a deck {a.deck}", paths)
        for p in paths:
            if is_solo(p): solo_static(p); continue
            static(p)
            if p.parent.name in ok.BILINGUAL: bilingual_static(ok.ROOT / "content/en" / p.relative_to(ok.ROOT / "content/fi"))
        browser(paths, a.shots, template=False)
        return report()
    check("there is at least one deck", paths)
    mine = [] if common else sorted(paths)[si::sn]
    if sn > 1: print(f"shard {a.shard}: {len(mine)} of {len(paths)} decks: {' '.join(p.parent.name for p in mine)}")
    if common or not a.shard: together()
    parallel(mine, a.shots, max(1, a.jobs))
    if common or not a.shard: browser([], a.shots)     # the kinds of slide that no deck may happen to have
    report()


def together():
    """What is checked of all decks together, without a browser."""
    english()
    bilingual_exceptions()
    vocabulary_exceptions()
    linked = [f.relative_to(ROOT).as_posix() for d in ("templates", "content", "assets/shared/esitykset") for f in (ROOT / d).rglob("*")
              if f.suffix in (".html", ".js", ".md") and f.is_file() and "vendor" not in f.parts and re.search(r"""["'(/]kalvot/[a-z]+\d*-\d+""", f.read_text(errors="ignore"))]
    check("no page or the presentations' catalogue links a deck", not linked, linked[:3])
    others = [f.name for f in HERE.glob("*.py") if f.name not in ("build.py", "deploy_site.py", "ci_scope.py", "test_offline.py") and "oppituntikalvot" not in f.name
              and re.search(r"""["'/]kalvot/""", f.read_text(errors="ignore"))]
    check("no script (the search index and the front pages among them) writes an address of a deck", not others, others)
    with tempfile.TemporaryDirectory() as tmp:                    # every deck is written once, for both checks
        made = ok.write(tmp)
        unlisted(made, pathlib.Path(tmp))
        published(made, pathlib.Path(tmp))


def report():
    if FAILED and not any(x == "--deck" for x in sys.argv): print("\nFAILED:\n  " + "\n  ".join(FAILED))
    print(f"test_oppituntikalvot: {passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


def is_solo(p): return (p.parent / ok.OWN_FI).is_file()


def solo_static(p):
    """An EN+FI-only deck (work queue 120): what static() and bilingual_static() check, on its one page."""
    name = p.parent.name
    _, deck = ok.load(p, "en")
    check(f"{name}: 12-16 slides", 12 <= len(deck["slides"]) <= 16, len(deck["slides"]))
    pencils(name, deck)
    bilingual_static(p)


def pencils(lid, deck):
    """The pencil means "write this down", so it is rare (teacher 2026-12-23: not every slide; one worked example)."""
    pen = [s.get("pen", ok.KINDS[s["type"]][2]) for s in deck["slides"]]
    check(f"{lid}: at most 5 pencils and at most a third of the slides", sum(pen) <= min(5, len(pen) // 3), sum(pen))
    check(f"{lid}: never a pencil on three slides in a row", not any(all(pen[i:i + 3]) for i in range(len(pen) - 2)))
    check(f"{lid}: at most one solution has a pencil", sum(p for p, s in zip(pen, deck["slides"]) if s["type"] == "ratkaisu") <= 1)


# Finnish words that no English sentence has
FINNISH = re.compile(r"(?<![\w-])(ja|että|kun|joka|mikä|kuinka|miksi|sekä|vastaus|kirjoita|vihkoon|ratkaisu|esimerkki|kumpi|ovat|sama|suurempi|nopeus|voima|aika|massa|simulaatio)(?![\w-])", re.I)


def english():
    """The English decks: the same slides and pencils as the Finnish ones, every figure word translated, no Finnish left."""
    fi = {p.parent.relative_to(ok.ROOT / "content/fi").as_posix(): p for p in ok.sources(lang="fi")}
    en = {p.parent.relative_to(ok.ROOT / "content/en").as_posix(): p for p in ok.sources(lang="en")}
    check("every English deck has its Finnish one", not set(en) - set(fi), sorted(set(en) - set(fi)))
    started = {k.split("/")[0] for k in en}
    lacking = sorted(k for k in set(fi) - set(en) if k.split("/")[0] in started)
    check("a course with English decks has every chapter in English", not lacking, lacking)
    for key in sorted(set(en) & set(fi)):
        (_, a), (folder, b) = ok.load(fi[key], "fi"), ok.load(en[key], "en")
        shape = lambda d: [(s.get("id"), s["type"], s.get("pen", ok.KINDS[s["type"]][2])) for s in d["slides"]]
        check(f"{key} en: the same slides and pencils as in Finnish", shape(a) == shape(b), [x for x in zip(shape(a), shape(b)) if x[0] != x[1]][:3] or (len(shape(a)), len(shape(b))))
        missing = []
        page = ok.render(en[key], "en", missing)[f"{folder.name}-en.html"]
        check(f"{key} en: every word of the figures is translated (kalvot_figures.json)", not missing, missing[:8])
        seen = re.sub(r"<(script|style)\b.*?</\1>", " ", page, flags=re.S)
        seen = " ".join(re.findall(r'(?:alt|aria-label|title)="([^"]*)"', seen)) + " " + re.sub(r"<[^>]+>", " ", seen)
        left = sorted({m.group(1) for m in FINNISH.finditer(seen)})
        check(f"{key} en: no Finnish on the slides", not left, left)
        check(f"{key} en: a litre alone is L, set like the other units", not small_litres(page), small_litres(page))
        check(f"{key} en: says it is English", '<html lang="en"' in page)


def published(made, out):
    """Every language of the decks is published (B 879, B 914, B 928); each page is noindex and not in the sitemap."""
    import deploy_site
    build = (ok.ROOT / "scripts/build.py").read_text(encoding="utf-8")
    check("build: the lesson slides are written in every language", re.findall(r"oppituntikalvot\.write\(([^)]*)\)", build) == ["SITE, only"])   # only: the one lesson of a single-lesson build, None in a full build; no language is chosen
    check("write: the second argument is a lesson, not a language", list(inspect.signature(ok.write).parameters) == ["out", "lesson", "lang"])
    english = [p for p in ok.sources(lang="en")]
    check("every English deck is written", all(f"{ok.OUT_DIR}/{p.parent.name}-en.html" in made for p in english), len(english))
    open_ = [f.name for f in (out / ok.OUT_DIR).glob("*.html") if '<meta name="robots" content="noindex">' not in f.read_text(encoding="utf-8")]
    check("every page of the slides is noindex", not open_, open_[:3])
    index = (out / ok.OUT_DIR / "index.html").read_text(encoding="utf-8")
    check("the list links every English deck", all(f'href="{p.parent.name}-en.html"' in index for p in english))
    (out / "index.html").write_text("<!doctype html><title>x</title><body>x</body>")
    deploy_site.write_extras(out)
    check("no deck of any language is in the sitemap", "kalvot" not in (out / "sitemap.xml").read_text())


def unlisted(made, out):
    """The teacher's list: every deck, noindex; neither it nor a deck in the sitemap."""
    import deploy_site
    index = (out / "kalvot/index.html").read_text()
    check("the list is noindex", '<meta name="robots" content="noindex">' in index)
    check("every course of the list is named, the local course FY9 too", not re.search(r'<section id="FY\d+"><h2>FY\d+</h2>', index) and "<h2>FY9 · Fysiikan ylioppilaskertaus</h2>" in index)
    for p in ok.sources():
        name = p.parent.name
        check(f"the list links {name}", f'href="{name}.html"' in index)
        linked = [m for m in ok.MODES if f'href="{name}{"" if m == "fi" else "-" + m}.html"' in index]
        if name in ok.BILINGUAL: check(f"the list links {name} in FI, EN and EN+FI", linked == list(ok.MODES), linked)
        else: check(f"the list has no EN+FI for {name}", ok.BI not in linked, linked)
    (out / "index.html").write_text("<!doctype html><title>x</title><body>x</body>")
    deploy_site.write_extras(out)
    sitemap = (out / "sitemap.xml").read_text()
    check("neither the list nor a deck is in the sitemap", "<loc>" in sitemap and "kalvot" not in sitemap, made[:2])


# how much of the sheet has nothing on it, in a grid of cells (a warning, not a failure)
EMPTY = r"""() => {
  const k = document.querySelector('.slide.cur .kbox'); if (!k) return 0;
  const r = k.getBoundingClientRect(), W = 48, H = 27, used = new Set();
  const boxes = [...k.querySelectorAll('.sfig, img, .opts li, .katex, .ik')].map(e => e.getBoundingClientRect());
  const walk = document.createTreeWalker(k, NodeFilter.SHOW_TEXT);
  for (let n; (n = walk.nextNode());) if (n.textContent.trim()) { const g = document.createRange(); g.selectNodeContents(n); boxes.push(...g.getClientRects()); }
  for (const b of boxes) for (let x = 0; x < W; x++) for (let y = 0; y < H; y++) {
    const cx = r.left + (x + .5) * r.width / W, cy = r.top + (y + .5) * r.height / H;
    if (cx >= b.left && cx <= b.right && cy >= b.top - r.height / H / 2 && cy <= b.bottom + r.height / H / 2) used.add(x * 100 + y); }
  return Math.round(100 - 100 * used.size / W / H);
}"""

# in the simulation's frame: every control wholly in sight
CONTROLS = r"""() => {
  const out = [], els = document.querySelectorAll('#sim-root .controls :is(button, select, input)');
  for (const e of els) { const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (r.left < -1 || r.top < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1 || (e.tagName === 'BUTTON' && e.scrollWidth > e.clientWidth + 2))
      out.push(e.tagName + ' ' + (e.closest('label') || e).textContent.trim().slice(0, 20)); }
  const cv = document.createElement('canvas').getContext('2d');
  for (const e of document.querySelectorAll('#sim-root .controls select')) { const cs = getComputedStyle(e);
    cv.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
    const under = e.nextElementSibling && e.nextElementSibling.className === 'chosen';
    if (!under && e.clientWidth && cv.measureText(e.options[e.selectedIndex].text).width > e.clientWidth - 1.2 * parseFloat(cs.fontSize)) out.push('cut SELECT ' + e.options[e.selectedIndex].text.slice(0, 25)); }
  return out.slice(0, 4);
}"""

# blocks of one column, and the header, never on top of each other
OVERLAP = r"""() => {
  const s = document.querySelector('.slide.cur'), r = s.getBoundingClientRect(), bad = [], tiny = [];
  for (const box of s.querySelectorAll('.stack, .step, .sym, .kbox, .title-grid>div')) {
    const k = [...box.children].filter(e => getComputedStyle(e).position !== 'absolute' && e.getBoundingClientRect().height);
    for (let i = 0; i < k.length; i++) for (let j = i + 1; j < k.length; j++) {
      const a = k[i].getBoundingClientRect(), b = k[j].getBoundingClientRect();
      if (a.left < b.right - 2 && b.left < a.right - 2 && a.top < b.bottom - 2 && b.top < a.bottom - 2) bad.push(k[i].className + ' / ' + k[j].className);
    }
  }
  for (const e of s.querySelectorAll('.kbox *')) { const b = e.getBoundingClientRect();
    if (!e.closest('svg, .katex, .vh') && b.height && (b.bottom > r.bottom + 1 || b.right > r.right + 1)) bad.push('outside ' + e.className);
    if (!e.closest('svg, .katex, .vh, .credit, figcaption') && [...e.childNodes].some(c => c.nodeType === 3 && c.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 15) tiny.push(e.textContent.slice(0, 20)); }
  if (s.classList.contains('bi')) for (const li of s.querySelectorAll('.opts li')) { const c = li.getBoundingClientRect(), w = document.createTreeWalker(li, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) { if (!n.textContent.trim() || n.parentElement.closest('svg, .katex, .vh')) continue; const g = document.createRange(); g.selectNodeContents(n);
      if ([...g.getClientRects()].some(b => b.width > 1 && (b.left < c.left - 2 || b.right > c.right + 2 || b.bottom > c.bottom + 2))) { bad.push('past its option card: ' + n.textContent.trim().slice(0, 30)); break; } } }
  return { bad: bad.slice(0, 4), tiny: tiny.slice(0, 4) };
}"""


# 106.2: a kokeile slide's "start" is the state its title and notes speak of. A control is named by the words of its label
# (never by its place), so a changed simulation fails here instead of setting the wrong control
CONTROL_VALUES = r"""() => { const out = {};
  for (const e of document.querySelectorAll('#sim-root input, #sim-root select')) {
    let l = null; for (let n = e.parentElement; n && n.id !== 'sim-root'; n = n.parentElement) if (n.tagName === 'LABEL') l = n;
    if (!l) continue;
    const h = l.cloneNode(true); h.querySelectorAll('.katex-mathml,select,option,small,button').forEach(x => x.remove());
    const name = h.textContent.replace(/\u200b/g, '').split('=')[0].replace(/\s+/g, ' ').trim().replace(/ -?\d+([,.]\d+)? ?%?$/, '');
    (out[name] = out[name] || []).push(e.type === 'checkbox' ? +e.checked : e.value); }
  return out; }"""


def started(pg, where, start):
    """The frame stands in the slide's start state, and the simulation's own reset button brings it back to it."""
    fr = pg.frame_locator(".slide.cur iframe")
    def wrong():
        got = fr.locator("body").evaluate(CONTROL_VALUES)
        return {k: (v, got.get(k)) for k, v in start.items()
                if len(got.get(k, [])) != 1 or not (str(got[k][0]) == str(v) or isinstance(v, (int, float)) and re.fullmatch(r"-?[\d.]+", str(got[k][0])) and float(got[k][0]) == v)}
    # "Siirry kohteeseen" empties itself once the view has moved
    if start.get("Siirry kohteeseen") or start.get("Go to object"): return
    bad = wrong()
    check(f"{where}: the simulation starts where the slide says", not bad, bad)
    reset = fr.locator("#sim-root .controls button").filter(has_text=re.compile(r"^(Alusta|Reset)$"))
    if reset.count() and not bad:
        reset.first.click(); pg.wait_for_timeout(300)
        bad = wrong()
        check(f"{where}: after the reset button it is there again", not bad, bad)


def sim_ready(pg):
    """The frame has drawn its picture (and simu.js has had time to fit the controls)."""
    try: pg.frame_locator(".slide.cur iframe").locator("#sim-root :is(canvas, svg)").first.wait_for(timeout=20000)
    except Exception: return False
    pg.wait_for_timeout(700)
    return True


# a closed menu shows its chosen words whole: they never run under its arrow (117.14, fy9-kaasut)
MENUS = r"""() => [...document.querySelectorAll('select')].filter(s => s.clientWidth && s.selectedIndex >= 0).map(s => {
  const c = getComputedStyle(s), x = document.createElement('canvas').getContext('2d'); x.font = c.fontWeight + ' ' + c.fontSize + ' ' + c.fontFamily;
  const t = s.options[s.selectedIndex].text, over = x.measureText(t).width - (s.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight) - parseFloat(c.fontSize));
  const u = s.nextElementSibling;          // words too long for the smallest type stand whole under the menu (simu.js)
  if (u && u.className === 'chosen' && u.textContent === t && u.getClientRects().length && u.scrollWidth <= u.clientWidth + 1) return '';
  return over > 1 ? t + ' cut by ' + Math.round(over) + ' px' : ''; }).filter(Boolean)"""


# a label that runs past its picture's edge is cut off (a translated word is often longer)
CUT = r"""() => { const out = [];
  for (const s of document.querySelectorAll('.slide.cur svg.sfig')) { const r = s.getBoundingClientRect(); if (!r.width) continue;
    for (const k of s.querySelectorAll('foreignObject .katex-html')) { const b = k.getBoundingClientRect();
      if (b.width && (b.left < r.left - 3 || b.right > r.right + 3 || b.top < r.top - 3 || b.bottom > r.bottom + 3)) out.push(k.textContent.trim().slice(0, 30)); } }
  return out.slice(0, 3);
}"""


# EN+FI (116.3): the glyphs and fraction bars of two formula lines never overlap or touch; at least 6 px between them at
# 1920 px. A line is a formula block or one row of an aligned chain; the boxes are the ink's, from the font's own measures.
TOUCH = r"""() => {
  const s = document.querySelector('.slide.cur'), cx = document.createElement('canvas').getContext('2d'), lines = [];
  const boxes = root => { const out = [], w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n; (n = w.nextNode());) { const t = n.textContent.replace(/[\s\u200b]/g, ''), e = n.parentElement;
      if (!t || e.closest('.katex-mathml') || getComputedStyle(e).visibility === 'hidden') continue;
      const g = document.createRange(); g.selectNodeContents(n); const r = g.getBoundingClientRect(); if (!r.width) continue;
      const c = getComputedStyle(e); cx.font = `${c.fontStyle} ${c.fontWeight} ${c.fontSize} ${c.fontFamily}`; const m = cx.measureText(n.textContent);
      const k = r.height / (m.fontBoundingBoxAscent + m.fontBoundingBoxDescent), base = r.top + m.fontBoundingBoxAscent * k;
      out.push([r.left, base - m.actualBoundingBoxAscent * k, r.right, base + m.actualBoundingBoxDescent * k, t]); }
    for (const e of root.querySelectorAll('.frac-line')) { const r = e.getBoundingClientRect(); if (r.width) out.push([r.left, r.top, r.right, r.bottom, '—']); }
    return out; };
  for (const m of s.querySelectorAll('.kbox .math, .kbox .katex-display')) {
    if (m.parentElement.closest('.math') && m.matches('.katex-display')) continue;
    const cols = m.querySelectorAll('.mtable > [class^="col-align"] > .vlist-t > .vlist-r:first-child > .vlist');
    if (cols.length) { const rows = [];
      cols.forEach(v => [...v.children].forEach((row, i) => { (rows[i] = rows[i] || []).push(...boxes(row)); }));
      rows.forEach(r => lines.push(r)); }
    else lines.push(boxes(m));
  }
  const unit = s.getBoundingClientRect().width / 1920, out = [];
  for (let i = 0; i < lines.length; i++) for (let j = i + 1; j < lines.length; j++) {
    let worst = null;
    for (const a of lines[i]) for (const b of lines[j]) {
      if (Math.min(a[2], b[2]) - Math.max(a[0], b[0]) <= 1) continue;
      const gap = Math.max(b[1] - a[3], a[1] - b[3]) / unit;
      if (gap < 6 && (!worst || gap < worst[0])) worst = [Math.round(gap * 10) / 10, a[4], b[4]];
    }
    if (worst) out.push([i, j, ...worst]);
  }
  return out.slice(0, 4);
}"""


# EN+FI (116.3): a slide keeps spare room, so that another machine's rendering (a few pixels) does not clip it: it still
# fits when its sheet is SPARE px shorter at 1920x1080. Text a script grows to fill the sheet is measured at its own size.
SPARE = 12
SPARE_JS = r"""px => { const s = document.querySelector('.slide.cur'), k = s.querySelector('.kbox'); if (!k) return [];
  const margin = k.style.marginBottom, grow = k.style.getPropertyValue('--grow');
  k.style.marginBottom = px + 'px'; if (grow) k.style.setProperty('--grow', 1);
  const out = [...s.querySelectorAll('.stack, .kbox, .cols')].filter(e => e.scrollHeight > e.clientHeight + 2).map(e => e.className);
  k.style.marginBottom = margin; if (grow) k.style.setProperty('--grow', grow);
  return out.slice(0, 3);
}"""


# no white sheet behind a picture (teacher 2026-12-23, B 825): a white or nearly white shape that covers most of the
# drawing, or a large part of it up to two of its edges, is a background; a white object (a mug, a clock face, a paper) is not
WHITEBG = r"""() => { const out = [], white = c => { const m = (c || '').match(/[\d.]+/g); return m && m[0] >= 245 && m[1] >= 245 && m[2] >= 245 && (m.length < 4 || +m[3] > .5); };
  for (const s of document.querySelectorAll('.slide.cur svg.sfig, .slide.cur .simbox:not(:has(iframe[src])) svg.sfig')) {
    const r = s.getBoundingClientRect(); if (!r.width) continue;
    if (white(getComputedStyle(s).backgroundColor)) out.push('svg background');
    for (const e of s.querySelectorAll('rect, path, polygon')) {
      if (e.closest('defs, clipPath, mask, marker, pattern')) continue;
      const cs = getComputedStyle(e); if (!white(cs.fill) || +cs.fillOpacity < .5) continue;
      const b = e.getBoundingClientRect(), w = Math.max(0, Math.min(b.right, r.right) - Math.max(b.left, r.left)), h = Math.max(0, Math.min(b.bottom, r.bottom) - Math.max(b.top, r.top));
      const part = w * h / (r.width * r.height), edges = (b.left <= r.left + 3) + (b.top <= r.top + 3) + (b.right >= r.right - 3) + (b.bottom >= r.bottom - 3);
      if (part > .6 || (part > .25 && edges >= 2)) out.push(e.tagName + ' ' + Math.round(part * 100) + ' % of the drawing');
    } }
  return out.slice(0, 3);
}"""


# the picture's own background is the sheet's colour (teacher 2026-12-25, B 825): no paper-coloured sheet over the whole
# drawing. A painted wall, a sky and a body of a force diagram (the same colour, but smaller) are not paper.
PAPERBG = r"""papers => { const out = [], hex = c => { const m = (c || '').match(/[\d.]+/g); return m && (m.length < 4 || +m[3] > .5) ? '#' + m.slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('') : null; };
  const under = e => { for (; e; e = e.parentElement) { const c = hex(getComputedStyle(e).backgroundColor); if (c) return c; } };
  for (const s of document.querySelectorAll('.slide.cur svg.sfig')) {
    const r = s.getBoundingClientRect(); if (!r.width) continue;
    const v = s.viewBox.baseVal, m = s.getScreenCTM(), a = new DOMPoint(v.x, v.y).matrixTransform(m), z = new DOMPoint(v.x + v.width, v.y + v.height).matrixTransform(m);
    const by = {};
    for (const e of s.querySelectorAll('rect, path, polygon')) {
      if (e.closest('defs, clipPath, mask, marker, pattern')) continue;
      const f = hex(getComputedStyle(e).fill); if (papers.includes(f) && f !== under(s)) (by[f] = by[f] || []).push(e.getBoundingClientRect()); }
    for (const [f, boxes] of Object.entries(by)) {
      let hit = 0; for (let i = 0; i < 20; i++) for (let j = 0; j < 20; j++) {
        const x = a.x + (i + .5) * (z.x - a.x) / 20, y = a.y + (j + .5) * (z.y - a.y) / 20;
        hit += boxes.some(b => x >= b.left && x <= b.right && y >= b.top && y <= b.bottom); }
      if (hit >= 392) out.push(f + ' behind the whole drawing, the sheet is ' + under(s)); } }
  return out.slice(0, 3);
}"""

# the drawn raster pictures of a slide: the part of each in sight (a nested <svg> crops it) and the colour under it
RASTERS = r"""() => [...document.querySelectorAll('.slide.cur svg.sfig image')].map(i => { const top = i.closest('svg.sfig');
  let {left: l, top: t, right: r, bottom: b} = i.getBoundingClientRect(); if (r <= l) return null;
  for (let e = i.parentElement; e && e !== top; e = e.parentElement) { if (e.tagName !== 'svg') continue;
    const m = e.parentElement.getScreenCTM(), n = k => e[k].baseVal.value;
    const a = new DOMPoint(n('x'), n('y')).matrixTransform(m), z = new DOMPoint(n('x') + n('width'), n('y') + n('height')).matrixTransform(m);
    l = Math.max(l, a.x); t = Math.max(t, a.y); r = Math.min(r, z.x); b = Math.min(b, z.y); }
  let c; for (let e = top; e && !c; e = e.parentElement) { const x = getComputedStyle(e).backgroundColor; if (x !== 'rgba(0, 0, 0, 0)') c = x.match(/\d+/g).slice(0, 3).map(Number); }
  return r - l > 20 && b - t > 20 ? {href: i.getAttribute('href'), box: [l, t, r - l, b - t], bg: c} : null; }).filter(Boolean)"""


def flat_margin(pixels):
    """The median colour of the pixels when at least 90 % of them are that colour and it is light; None for a scene."""
    mid = [sorted(c)[len(pixels) // 2] for c in zip(*pixels)]
    near = sum(max(abs(a - b) for a, b in zip(p, mid)) <= 6 for p in pixels)
    return mid if near >= .9 * len(pixels) and sum(mid) > 675 else None


def margin(im, inset):
    """Pixels a little inside the picture's edge."""
    w, h = im.size
    at = [inset + i * (w - 1 - 2 * inset) // 40 for i in range(41)], [inset + i * (h - 1 - 2 * inset) // 40 for i in range(41)]
    return [im.getpixel((x, y)) for x in at[0] for y in (inset, h - 1 - inset)] + [im.getpixel((x, y)) for y in at[1] for x in (inset, w - 1 - inset)]


def raster_backgrounds(pg):
    """A raster picture whose own margin is one light colour (a sheet, not a scene) shows the sheet's colour there."""
    from PIL import Image
    bad = []
    for r in pg.evaluate(RASTERS):
        src = r["href"]
        if not src.startswith("data:"): continue
        own = Image.open(io.BytesIO(base64.b64decode(src.split(",", 1)[1]))).convert("RGB")
        if not flat_margin(margin(own, 8)): continue
        x, y, w, h = r["box"]
        shot = Image.open(io.BytesIO(pg.screenshot(clip={"x": x, "y": y, "width": w, "height": h}))).convert("RGB")
        seen = flat_margin(margin(shot, max(3, shot.width // 100)))
        if not seen or max(abs(a - b) for a, b in zip(seen, r["bg"])) > 3: bad.append((seen, r["bg"]))
    return bad[:3]


# a note's formulas are typeset: no "$" left outside KaTeX's own markup, no formula KaTeX could not read
RAWNOTES = r"""sel => [...document.querySelectorAll(sel)].map(a => { const c = a.cloneNode(true); c.querySelectorAll('.katex, .katex-error').forEach(e => e.remove());
  return c.textContent.includes('$') || a.querySelector('.katex-error') ? a.textContent.slice(0, 40) : null; }).filter(Boolean).slice(0, 3)"""

# reading mode: a slide with drawn options whose cards have lost their height: a drawing squashed out of its own
# proportion (a wide drawing is low on a phone, and that is right), a card lower than its drawing, a letter past its card
FLAT = r"""() => [...document.querySelectorAll('.slide .opts:not(.text)')].map(o => { const li = [...o.children];
  const ok = li.every(e => { const s = e.querySelector('svg.sfig'), c = e.getBoundingClientRect(), k = e.querySelector('.opt-k').getBoundingClientRect();
    if (k.bottom > c.bottom + 1) return false;
    if (!s) return c.height >= 40;
    const r = s.getBoundingClientRect(), v = s.viewBox.baseVal;
    return r.width > 40 && r.height >= 0.9 * r.width * v.height / v.width && c.height >= r.height - 1; });
  return ok ? null : [o.closest('.slide').id, li.map(e => Math.round(e.getBoundingClientRect().height))]; }).filter(Boolean)"""


# reading mode on a laptop (work queue 107): every drawn figure is at least 150 px wide with no label under 14 px, and every
# label shown in its figure lies inside the figure's box (none cut at the edge, none outside it)
BIG = r"""() => [...document.querySelectorAll('section.slide')].flatMap((s, i) => [...s.querySelectorAll('.kbox .fig > svg.sfig')].flatMap(f => {
  const R = f.getBoundingClientRect(), v = f.viewBox.baseVal, m = f.getScreenCTM(), bad = []; if (!m || !v) return [];
  const drawn = v.width * Math.hypot(m.a, m.b); if (drawn < 150) bad.push(`slide ${i + 1}: a figure ${Math.round(drawn)} px wide`);
  f.querySelectorAll('.fig-tex, text').forEach(e => { if (!e.textContent.trim() || getComputedStyle(e).visibility === 'hidden') return;
    const n = (e.closest('foreignObject') || e).getScreenCTM(), px = n && parseFloat(getComputedStyle(e).fontSize) * Math.hypot(n.a, n.b);
    if (px && px < 14) bad.push(`slide ${i + 1}: a label of ${px.toFixed(1)} px`);
    const h = e.querySelector('.katex-html'); let l = h ? [...h.querySelectorAll('.base')].map(q => q.getBoundingClientRect()) : [e.getBoundingClientRect()];
    l = l.filter(q => q.width > 1 && q.height > 1); if (!l.length) return;
    const L = Math.min(...l.map(q => q.left)), T = Math.min(...l.map(q => q.top)), Q = Math.max(...l.map(q => q.right)), B = Math.max(...l.map(q => q.bottom)), p = (B - T) * .18;
    if (Math.max(R.left - L, Q - R.right, R.top - (T + p), (B - p) - R.bottom) > 2) bad.push(`slide ${i + 1}: label cut: ${e.textContent.trim().slice(0, 30)}`);
  });
  return bad; }))"""


def whole_sim(pg, frame, where):
    """The simulation of one kokeile slide is there and whole: loaded, every control inside the frame, nothing to
    scroll inside the frame, and the picture under it (the poster) no larger than its box."""
    loc = pg.locator(f"#{frame} iframe")
    loc.scroll_into_view_if_needed()
    fr = pg.frame_locator(f"#{frame} iframe")
    try: fr.locator("#sim-root :is(canvas, svg)").first.wait_for(timeout=8000)
    except Exception:
        check(f"{where}: the simulation loads", False, loc.get_attribute("src"))
    else:
        pg.wait_for_timeout(1900)
        out = fr.locator("body").evaluate(CONTROLS)
        check(f"{where}: every control of the simulation is inside its frame", not out, out)
        over = fr.locator("#sim").evaluate("e => e.scrollHeight - e.clientHeight")
        check(f"{where}: the simulation is not cut off by its frame", over <= 2, f"{over} px below the frame")
    size = pg.evaluate("id => { const b = document.querySelector(`#${id} .simbox`).getBoundingClientRect(), p = document.querySelector(`#${id} .poster-fig .sfig`).getBoundingClientRect(); return [p.width - b.width, p.height - b.height]; }", frame)
    check(f"{where}: the poster fits its box", max(size) <= 1, size)


def modes(b, url, lid):
    """Reading mode (?tila=lue) on a laptop and a phone, the notes, and a simulation slide on a phone."""
    for w, h in ((1600, 900), (390, 844)):
        where = f"{lid} at {w} px"
        pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce")
        pg.goto(url); pg.wait_for_function("window.kalvot")
        sims = pg.evaluate("[...document.querySelectorAll('.slide.k-kokeile')].map(s => [...document.querySelectorAll('.slide')].indexOf(s))")
        ids = pg.evaluate("[...document.querySelectorAll('.slide.k-kokeile')].map(s => s.id)")
        raw = pg.evaluate(RAWNOTES, ".slide aside.notes")
        check(f"{where}: the formulas of the notes are typeset", not raw, raw)
        if w > 760: presenter(pg, where)
        if w < 760:
            for k, sid in zip(sims, ids):
                pg.evaluate(f"kalvot.show({k})")
                whole_sim(pg, sid, f"{where} slide {k + 1}")
        pg.goto(url + "?tila=lue"); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(500)
        seen = pg.evaluate("[...document.querySelectorAll('.notes, .kv-notes, .kv-hint')].filter(e => e.getClientRects().length).length")
        check(f"{where}, reading: no note on the screen", not seen, seen)
        flat = pg.evaluate(FLAT)
        check(f"{where}, reading: the drawn options keep their size", not flat, flat[:3])
        if w > 760:
            pg.set_viewport_size({"width": 1280, "height": 800}); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
            bad = pg.evaluate(BIG)
            check(f"{lid} at 1280 px, reading: the figures are large and no label is cut", not bad, bad[:4])
            pg.set_viewport_size({"width": w, "height": h})
        for k, sid in zip(sims, ids):
            whole_sim(pg, sid, f"{where}, reading, slide {k + 1}")
        pg.close()


NOTE_ON_SCREEN = "() => [...document.querySelectorAll('.notes, .kv-notes')].filter(e => e.getClientRects().length).length"


def presenter(pg, where):
    """N opens the notes in a window of their own that follows the deck; the deck's screen never shows one."""
    a, b = pg.evaluate("(() => { const S = [...document.querySelectorAll('.slide')]; const n = S.map((s, i) => s.querySelector('aside.notes .katex') ? i : -1).filter(i => i >= 0 && i < S.length - 1); return [n[0], n[1]]; })()")
    if a is None: return
    pg.evaluate(f"kalvot.show({a})")
    try:
        with pg.context.expect_page(timeout=5000) as info: pg.keyboard.press("n")
    except Exception:
        check(f"{where}: N opens the notes window", False); return
    win = info.value
    win.wait_for_selector("#kv-m *")
    note = "i => document.querySelectorAll('.slide')[i].querySelector('aside.notes').textContent"
    title = "i => document.querySelectorAll('.slide')[i].querySelector('h1,h2').textContent"
    check(f"{where}: the window shows the slide's note", win.inner_text("#kv-m").strip() and win.evaluate("document.getElementById('kv-m').textContent") == pg.evaluate(note, a))
    check(f"{where}: the window's formulas are typeset", win.locator("#kv-m .katex").count() and not win.evaluate(RAWNOTES, "#kv-m") and win.evaluate("!!document.styleSheets.length && [...document.styleSheets].some(s => /katex/.test(s.href || ''))"))
    check(f"{where}: the window names the next slide", pg.evaluate(title, a + 1)[:12] in win.evaluate("document.getElementById('kv-next').textContent"))
    check(f"{where}: no note on the deck's screen", not pg.evaluate(NOTE_ON_SCREEN))
    if b is not None:
        pg.evaluate(f"kalvot.show({b})")
        check(f"{where}: the window follows the deck", win.evaluate("document.getElementById('kv-m').textContent") == pg.evaluate(note, b))
    before = pg.evaluate("location.hash")
    win.keyboard.press("ArrowRight"); pg.wait_for_timeout(200)
    check(f"{where}: an arrow in the notes window moves the deck", pg.evaluate("location.hash") != before, before)
    pg.keyboard.press("n")
    for _ in range(50):     # up to 5 s: on a loaded machine the window's closing takes longer than a fixed 300 ms
        if win.is_closed(): break
        pg.wait_for_timeout(100)
    check(f"{where}: N closes the window", win.is_closed())
    pg.evaluate("window.open = () => null"); pg.keyboard.press("n"); pg.wait_for_timeout(200)
    check(f"{where}: a blocked window gets a short line and no note", pg.locator(".kv-hint").is_visible() and not pg.evaluate(NOTE_ON_SCREEN))


def moved(pg, before):
    """Has the deck moved? Waits up to 5 s: on a loaded machine a key takes longer than a fixed 300 ms (#2256)."""
    for _ in range(50):
        if pg.evaluate("location.hash") != before: return True
        pg.wait_for_timeout(100)
    return False


def given_back(frame):
    """The simulation's frame holds no control and no open menu (waits up to 5 s)."""
    try: frame.wait_for_function("document.activeElement === document.body && !document.querySelector('select:open')", timeout=5000)
    except Exception: return False
    return True


def keys(pg, lid, k):
    """Whatever the simulation has (a button, a select, a slider, or only its picture), it does not keep the next key."""
    pg.evaluate(f"kalvot.show({k})")
    if not sim_ready(pg): return
    fr = pg.frame_locator(".slide.cur iframe")
    ctl = fr.locator("#sim-root .controls :is(button, input[type=checkbox], input[type=range], select)")
    before = pg.evaluate("location.hash")
    (ctl.first if ctl.count() else fr.locator("#sim-root :is(canvas, svg)").first).click()
    # 115.E: simu.js gives the focus back from a timer, and here (headless) a click opens a menu that takes the next key
    # until then: wait for that, not for a time. A frame that never gives it back fails the check
    frame = pg.query_selector(".slide.cur iframe").content_frame()
    back = given_back(frame)
    pg.keyboard.press("PageDown")
    check(f"{lid}: after a click in the simulation Page Down moves the deck", back and moved(pg, before), before)
    pg.evaluate(f"kalvot.show({k})"); pg.wait_for_timeout(200)     # back: the frame is found on the current slide only
    frame = pg.query_selector(".slide.cur iframe").content_frame()
    menu = frame.query_selector("#sim-root .controls select")     # the frame's own element: a changed slide cannot hide it
    if menu:    # the mouse on a menu: it opens and stays, a choice is made in it, and then the keys are the deck's again
        at = pg.evaluate("location.hash")
        was = menu.evaluate("s => s.selectedIndex"); menu.hover(); pg.mouse.down()
        try: frame.wait_for_function("s => s.matches(':open')", arg=menu, timeout=5000)
        except Exception: pass     # never opened: `stays` is False below
        pg.wait_for_timeout(300)
        stays = menu.evaluate("s => s.matches(':open')")
        if stays: pg.keyboard.press("ArrowUp" if was else "ArrowDown"); pg.keyboard.press("Enter")     # else the keys would be the deck's
        pg.mouse.up()
        back = given_back(frame); chosen = menu.evaluate("s => s.selectedIndex")
        before = pg.evaluate("location.hash"); pg.keyboard.press("PageDown")
        check(f"{lid}: a menu opened with the mouse stays open, takes a choice, and then Page Down moves the deck", stays and chosen != was and back and before == at and moved(pg, before), (stays, was, chosen, back, at, before))
    pg.evaluate(f"kalvot.show({k})"); pg.wait_for_timeout(200)     # back: the frame is found on the current slide only
    typed = fr.locator("#sim-root .controls input:is([type=date], [type=number], [type=text])")
    if typed.count():    # a field that is typed into keeps the focus until Enter, Escape or a click outside it
        date = typed.first.get_attribute("type") == "date"
        # a date: day and month only, "0202" whichever comes first; the year is left, fy1-2's sim rewrites a half-typed one
        want = typed.first.input_value()[:4] + "-02-02" if date else "25"
        typed.first.click(position={"x": 12, "y": 10})
        if not date: pg.keyboard.press("Control+a")
        for c in ("0202" if date else want):
            pg.keyboard.press(c); pg.wait_for_timeout(30)
        value = typed.first.input_value()
        held = typed.first.evaluate("e => document.activeElement === e")
        check(f"{lid}: a field takes what is typed and keeps the focus", value == want and held, (value, held))
        frame = pg.query_selector(".slide.cur iframe").content_frame()
        before = pg.evaluate("location.hash")
        for leave, how in (("Enter", lambda: pg.keyboard.press("Enter")),
                           ("a click outside", lambda: fr.locator("#sim-root :is(canvas, svg)").first.click(position={"x": 3, "y": 3}))):
            if leave != "Enter": typed.first.click(position={"x": 12, "y": 10})
            how(); back = given_back(frame)
            check(f"{lid}: after {leave} the field gives the focus back", back)
        pg.keyboard.press("PageDown")
        check(f"{lid}: after typing in a field Page Down moves the deck", moved(pg, before), before)
    pg.evaluate(f"kalvot.show({k})"); pg.wait_for_timeout(200)     # back: the frame is found on the current slide only
    field = fr.locator("#sim-root .controls :is(input[type=range], select)")
    if field.count():
        field.first.focus(); before = pg.evaluate("location.hash")
        pg.keyboard.press("PageDown")
        check(f"{lid}: Page Down from a focused control moves the deck", moved(pg, before), before)


def extras(b, tmp, url, shots):
    """What the pilot deck does not have: a text-only sheet, text options, a title's wide picture and an FY3 simulation."""
    folder = ROOT / "content/fi/FY3/fy3-5"
    deck = {"id": "koe", "title": "Koe", "slides": [
        {"type": "teoria", "id": "a", "title": "Pelkkää tekstiä", "left": [{"p": "Lämpö siirtyy kuumemmasta kylmempään."}, {"math": "Q = cm\\Delta T", "main": True}]},
        {"type": "ennusta", "id": "b", "title": "Kumpi?", "left": [{"options": [{"text": "Vesi lämpenee nopeammin"}, {"text": "Öljy lämpenee nopeammin", "right": True}]}, {"p": "**B**: pienempi $c$."}]},
        {"type": "ennusta", "id": "c", "title": "Sivupalsta", "left": [{"options": [{"text": "Yksi"}, {"text": "Kaksi", "right": True}, {"text": "Kolme"}]}, {"p": "**B**."}], "right": [{"p": "Sivussa."}]}]}
    dest = pathlib.Path(tmp) / "kalvot"
    (dest / "koe.html").write_text(ok.deck_html(deck, None, "fi"))
    (dest / "fy3-5-sim.html").write_text(ok.sim_page({"title": "FY3"}, folder, ok.courses.meta_of(folder), "fi"))
    shutil.copy(ok.courses.lesson_file(folder, "sim.js"), pathlib.Path(tmp) / "fy3-5-sim.js")
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, reduced_motion="reduce")
    errors = []; pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(url + "koe.html"); pg.wait_for_function("window.kalvot")
    pg.evaluate("kalvot.show(0, true)"); pg.wait_for_timeout(300)
    size = pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.slide.cur .kbox p')).fontSize)")
    check("a sheet with no picture: the text grows", size >= 48, size)
    m = pg.evaluate(MEASURE); check("a sheet with no picture: nothing clipped", not m["out"], m["out"])
    check("a note without the pencil has none", pg.evaluate("!document.querySelector('#a .pen')"))
    if shots: pg.screenshot(path=str(pathlib.Path(shots) / "extra-teoria.png"))
    pg.evaluate("kalvot.show(1, true)"); pg.wait_for_timeout(600)
    m = pg.evaluate(MEASURE); check("text options: nothing clipped, readable", not m["out"] and not m["small"], m)
    check("text options: the right card is marked on the answer's step", pg.evaluate("getComputedStyle(document.querySelector('#b li[data-right]')).boxShadow") != "none")
    if shots: pg.screenshot(path=str(pathlib.Path(shots) / "extra-ennusta.png"))
    pg.evaluate("kalvot.show(2, true)"); pg.wait_for_timeout(600)
    check("options beside a side column: the right card is marked on the answer's step", pg.evaluate("getComputedStyle(document.querySelector('#c li[data-right]')).boxShadow") != "none")
    check("three text cards keep two columns, clear of the side column", pg.evaluate("getComputedStyle(document.querySelector('#c .opts')).gridTemplateColumns.split(' ').length") == 2
          and pg.evaluate("Math.max(...[...document.querySelectorAll('#c .opts li')].map(e => e.getBoundingClientRect().right)) <= document.querySelector('#c .side').getBoundingClientRect().left + 1"))
    pg.set_viewport_size({"width": 1880, "height": 975})
    pg.goto(url + "fy3-5-sim.html")
    try: pg.locator("#sim-root canvas").first.wait_for(timeout=20000); pg.wait_for_timeout(800); loaded = True
    except Exception: loaded = False
    check("an FY3 simulation (the lesson's own sim.js) loads in the slide's page", loaded and not errors, errors[:3])
    if loaded:
        out = pg.evaluate(CONTROLS); check("an FY3 simulation: every control is in sight", not out, out)
    pg.close()


def graph_pair(b, tmp, url, shots):
    """118.1: the "graph" layout with two graphs that advance in step: the same data-f reveals in both, data-until gives way, and going back undoes it."""
    def graph(name):
        return (f'<svg class="sfig" viewBox="0 0 600 220" role="img" aria-label="{name}"><path d="M20,10 V200 H580" fill="none" stroke="#222" stroke-width="4"/>'
                f'<g data-until="g1"><circle class="before" cx="100" cy="150" r="14"/></g><g class="f" data-f="g1"><circle class="one" cx="300" cy="100" r="14"/></g>'
                f'<g class="f" data-f="g2"><circle class="two" cx="500" cy="50" r="14"/></g></svg>')
    deck = {"id": "koe", "title": "Koe", "slides": [{"type": "tulkitse", "id": "g", "layout": "graph", "title": "Mitä kuvaajat kertovat?",
            "left": [{"p": "Vertaa kuvaajia.", "f": False}], "right": [{"fig": "kalvo/x", "f": False}, {"fig": "kalvo/v", "f": False}]}]}
    (pathlib.Path(tmp) / "kalvot" / "pari.html").write_text(ok.deck_html(deck, lambda n: graph(n[-1]), "fi"))
    pg = b.new_page(viewport={"width": 1366, "height": 768}, reduced_motion="reduce")
    pg.goto(url + "pari.html"); pg.wait_for_function("window.kalvot")
    seen = "['one','two','before'].map(c => [...document.querySelectorAll('.cur .' + c)].filter(e => getComputedStyle(e).visibility === 'visible' && getComputedStyle(e.parentNode).opacity !== '0').length)"
    def at(key):
        pg.keyboard.press(key); pg.wait_for_timeout(700); return pg.evaluate(seen)
    check("two graphs: before the first step only the start points", pg.evaluate(seen) == [0, 0, 2], pg.evaluate(seen))
    got = at("ArrowRight"); check("two graphs: the first step shows in both, the start points give way", got == [2, 0, 0], got)
    got = at("ArrowRight"); check("two graphs: the second step shows in both", got == [2, 2, 0], got)
    got = at("ArrowLeft"); check("two graphs: back one step", got == [2, 0, 0], got)
    got = at("ArrowLeft"); check("two graphs: back to the start", got == [0, 0, 2], got)
    box = pg.evaluate("(() => { const s = document.querySelector('.cur .kbox').getBoundingClientRect(); return [...document.querySelectorAll('.cur figure')].map(e => { const r = e.getBoundingClientRect(); return [r.width / s.width, r.height / s.height, r.top, r.bottom] }) })()")
    check("two graphs: each takes most of the width and a good third of the height, without overlapping", len(box) == 2 and all(w > .6 and h > .3 for w, h, _, _ in box) and box[0][3] <= box[1][2] + 1, box)
    if shots: pg.screenshot(path=str(pathlib.Path(shots) / "extra-graph.png"))
    pg.close()


def long_line(b, tmp, url):
    """118: on a phone a long formula line of a renewed deck is scrolled inside its card, never cut."""
    line = "v = v_0 + at = 12{,}5\\,\\text{m/s} + 2{,}35\\,\\text{m/s}^2 \\cdot 14{,}0\\,\\text{s} = 45{,}4\\,\\text{m/s}"
    deck = {"id": "koe", "title": "Koe", "slides": [{"type": "teoria", "id": "a", "layout": "hero", "title": "T", "left": [{"p": "A."}]},
            {"type": "ratkaisu", "id": "r", "title": "Ratkaisu", "left": [{"h": "a) Nopeus"}, {"math": line}]}]}
    (pathlib.Path(tmp) / "kalvot" / "rivi.html").write_text(ok.deck_html(deck, None, "fi"))
    pg = b.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
    pg.goto(url + "rivi.html?tila=lue"); pg.wait_for_function("window.kalvot"); pg.wait_for_timeout(1000)
    got = pg.evaluate("""(() => { const m = document.querySelector('#r .math'), c = document.querySelector('#r .kbox').getBoundingClientRect(), r = m.getBoundingClientRect();
        return { inside: r.right <= c.right + 1, scrolls: m.scrollWidth > m.clientWidth + 1 && getComputedStyle(m).overflowX === 'auto', page: document.scrollingElement.scrollWidth - innerWidth }; })()""")
    check("a long formula line on a phone: inside its card, scrolled, the page still", got["inside"] and got["scrolls"] and got["page"] <= 1, got)
    pg.close()


def parallel(paths, shots, jobs):
    """Every deck in a process and a browser of its own, `jobs` at a time."""
    global passed, failed
    def one(p):
        cmd = [sys.executable, __file__, "--deck", p.parent.name] + (["--shots", shots] if shots else [])
        try: r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired: return p.parent.name, 0, [f"FAIL {p.parent.name}: the deck's run took over 10 minutes"], []
        lines = r.stdout.splitlines()
        total = re.search(r"test_oppituntikalvot: (\d+) passed, (\d+) failed", r.stdout)
        bad = [l for l in lines if l.startswith("FAIL")]
        if not total: bad.append(f"FAIL {p.parent.name}: the deck's run stopped: " + (r.stderr.strip().splitlines() or ["no output"])[-1])
        return p.parent.name, int(total[1]) if total else 0, bad, [l for l in lines if l.startswith("WARN")]
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        for _, good, bad, warn in pool.map(one, paths):
            passed += good; failed += len(bad); FAILED.extend(bad)
            for l in warn + bad: print(l)


def links(b, url, lid, deck, lang, page=None):
    """The control row's two links (work queue 106.3): the list of decks and the chapter's own lesson page, in
    presentation and reading mode, at both sizes; full screen hides the whole row, and the slide itself has neither."""
    lesson = page or f"../{'en/' if lang in ('en', ok.BI) else ''}{deck}.html"
    for size in ({"width": 1600, "height": 900}, {"width": 390, "height": 844}):
        for mode in ("", "?tila=lue"):
            pg = b.new_page(viewport=size, reduced_motion="reduce"); pg.goto(url + mode); pg.wait_for_function("window.kalvot")
            got = pg.evaluate("[...document.querySelectorAll('.bar a.kv-link')].map(a => [a.getAttribute('href'), a.textContent, a.getClientRects().length > 0])")
            where = f"{lid} {size['width']} px{mode}"
            check(f"{where}: the bar links the list of decks and the lesson", [x[0] for x in got] == ["index.html", lesson] and all(x[1] and x[2] for x in got), got)
            check(f"{where}: no link to them inside a slide", pg.evaluate("!document.querySelector('.stage a.kv-link')"))
            check(f"{where}: the bar with the links stays in the window's width", pg.evaluate("document.scrollingElement.scrollWidth <= innerWidth + 1"))
            pg.close()


def browser(paths, shots, template=True):
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as tmp:
        for p in paths: ok.write(tmp, p.parent.name)
        if not paths: ok.write(tmp, "fy5-3")
        srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp)); threading.Thread(target=srv.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            b = _browser.launch(pw)
            names = {r.parent.name for r in paths}
            decks = [(p, l) for l in ok.LANGS for p in ([q for q in paths if not is_solo(q)] if l == "fi" else [q for q in ok.sources(lang=l) if q.parent.name in names])]
            decks += [(p, ok.BI) for p, l in decks if l == "en" and p.parent.name in ok.BILINGUAL]
            decks += [(p, ok.BI) for p in paths if is_solo(p)]
            for p, lang in decks:
                lid = p.parent.name + ok.suffix(lang); url = f"http://127.0.0.1:{srv.server_address[1]}/kalvot/{lid}.html"
                errors = []
                pg = b.new_page(viewport={"width": 1920, "height": 1080}, reduced_motion="reduce")
                pg.on("pageerror", lambda e: errors.append(str(e))); pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
                pg.goto(url); pg.wait_for_function("window.kalvot")
                check(f"{lid}: no simulation loads before its slide", pg.evaluate("document.querySelectorAll('iframe[src]').length") == 0)
                pg.add_style_tag(content=".bar{display:none!important}.wrap{padding:0!important;gap:0!important}")
                pg.evaluate("window.dispatchEvent(new Event('resize'))")
                sim_slides = []
                slides = json.loads(p.read_text(encoding="utf-8"))["slides"]
                for k in range(pg.evaluate("kalvot.count")):
                    pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(120)
                    if pg.evaluate("!!document.querySelector('.slide.cur iframe')"):
                        sim_slides.append(k)
                        ready = sim_ready(pg)
                        check(f"{lid} slide {k + 1}: the simulation loads", ready)
                        start = slides[k].get("start")
                        if ready and start: started(pg, f"{lid} slide {k + 1}", start)
                        if ready:
                            menus = pg.query_selector(".slide.cur iframe").content_frame().evaluate(MENUS)
                            check(f"{lid} slide {k + 1}: the simulation's menus show their words whole", not menus, menus)
                    else:
                        m = pg.evaluate(MEASURE)
                        check(f"{lid} slide {k + 1}: nothing outside or clipped", not m["out"], m["out"])
                        check(f"{lid} slide {k + 1}: running text at least 36 px", not m["small"], m["small"])
                        check(f"{lid} slide {k + 1}: figure labels at least as large as the running text", not m["labels"], m["labels"])
                        if k == 0:
                            bad = pg.evaluate("() => { const s = document.querySelector('.slide.cur .fig > .sfig'); if (!s) return 0; const r = s.getBoundingClientRect(), v = s.viewBox.baseVal; return Math.abs(r.width / r.height - v.width / v.height) > .03 ? [r.width, r.height, v.width, v.height] : 0; }")
                            check(f"{lid}: the title's picture box is the shape of the picture (no empty bands)", not bad, bad)
                        cut = pg.evaluate(CUT)
                        check(f"{lid} slide {k + 1}: no label cut off at its picture's edge", not cut, cut)
                        if lang == ok.BI and pg.evaluate("!!document.querySelector('.slide.cur.sb')"):
                            bar_checks(pg, f"{lid} slide {k + 1}")
                        if lang == ok.BI:
                            touching = pg.evaluate(TOUCH)
                            check(f"{lid} slide {k + 1}: no formula line touches another", not touching, touching)
                            tight = pg.evaluate(SPARE_JS, SPARE)
                            check(f"{lid} slide {k + 1}: {SPARE} px of spare room", not tight, tight)
                        white = pg.evaluate(WHITEBG)
                        check(f"{lid} slide {k + 1}: no white background behind a picture", not white, white)
                        paper = pg.evaluate(PAPERBG, list(ok.PAPERS))
                        check(f"{lid} slide {k + 1}: no paper of another colour behind a picture", not paper, paper)
                        boxed = raster_backgrounds(pg)
                        check(f"{lid} slide {k + 1}: a raster picture's sheet is the slide's colour", not boxed, boxed)
                        empty = pg.evaluate(EMPTY)
                        if empty > 45: print(f"WARN {lid} slide {k + 1}: {empty} % of the sheet is empty")
                    if shots:
                        d = pathlib.Path(shots); d.mkdir(parents=True, exist_ok=True)
                        pg.screenshot(path=str(d / f"{lid}-{k + 1:02d}.png"))
                if lang == ok.BI and pg.evaluate("!!document.querySelector('.vbar .vt.f')"): bar_faults(pg, lid)
                for w, h in ((1920, 1080), (1366, 768), (1280, 720), (1024, 768)) if lang == ok.BI else ((1920, 1080), (1280, 720)):
                    pg.set_viewport_size({"width": w, "height": h}); pg.wait_for_timeout(300)
                    for k in range(pg.evaluate("kalvot.count")):
                        pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(80)
                        m = pg.evaluate(OVERLAP)
                        check(f"{lid} slide {k + 1} at {w}x{h}: nothing on top of anything or past the edge", not m["bad"], m["bad"])
                        if w in (1920, 1280): check(f"{lid} slide {k + 1} at {w}x{h}: no tiny text", not m["tiny"], m["tiny"])    # at 1024 the box's name is small in every deck
                for w, h in ((1280, 720), (1920, 1080)):
                    pg.set_viewport_size({"width": w, "height": h}); pg.wait_for_timeout(200)
                    for k in sim_slides:
                        pg.evaluate(f"kalvot.show({k})")
                        if not sim_ready(pg): continue
                        out = pg.frame_locator(".slide.cur iframe").locator("body").evaluate(CONTROLS)
                        check(f"{lid} slide {k + 1} at {w}x{h}: every control of the simulation is inside its frame", not out, out)
                if sim_slides:
                    keys(pg, lid, sim_slides[-1])
                check(f"{lid}: no console error", not errors, errors[:3])
                pg.emulate_media(media="print")
                hidden = pg.evaluate("[...document.querySelectorAll('.slide .f')].filter(e => getComputedStyle(e).visibility === 'hidden' || getComputedStyle(e).opacity === '0').length")
                check(f"{lid}: printed, every step is shown", hidden == 0, hidden)
                pg.close()
                if lang == ok.BI:
                    for w, h in ((1366, 768),):
                        pg = b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce"); pg.goto(url); pg.wait_for_function("window.kalvot")
                        for k in range(pg.evaluate("kalvot.count")):
                            pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(80)
                            m = pg.evaluate(OVERLAP)
                            check(f"{lid} slide {k + 1} at {w}x{h}: nothing on top of anything or past the edge", not m["bad"], m["bad"])
                        pg.close()
                    if not is_solo(p): bilingual_browser(b, url.rsplit("/kalvot/", 1)[0], p.parent.name)
                ph = b.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce"); ph.goto(url); ph.wait_for_function("window.kalvot")
                wide = []
                for k in range(ph.evaluate("kalvot.count")):
                    ph.evaluate(f"kalvot.show({k}, true)"); ph.wait_for_timeout(80)
                    if ph.evaluate("document.scrollingElement.scrollWidth > innerWidth + 1"): wide.append(k + 1)
                check(f"{lid}: no sideways scroll on a phone", not wide, wide)
                ph.close()
                if not is_solo(p): modes(b, url, lid)
                links(b, url, lid, p.parent.name, lang, json.loads(p.read_text(encoding="utf-8")).get("page"))
            if template:
                extras(b, tmp, f"http://127.0.0.1:{srv.server_address[1]}/kalvot/", shots)
                graph_pair(b, tmp, f"http://127.0.0.1:{srv.server_address[1]}/kalvot/", shots)
                long_line(b, tmp, f"http://127.0.0.1:{srv.server_address[1]}/kalvot/")
            b.close()
        srv.shutdown()


if __name__ == "__main__":
    main()
