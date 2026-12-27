"""Quality check of lesson slides (work queue 118.1, the teacher's commission of 2026-12-27, section 15).

  python scripts/oppituntikalvot_laatu.py fy1-3 [fy3-7 …]     the three languages of these decks
  python scripts/oppituntikalvot_laatu.py --root DIR fy1-3    decks already written into DIR/kalvot/ (a "before" measurement)
  --json FILE                                       the numbers as JSON

Every slide is measured at 1280 × 720 with all its steps shown. ERRORS (exit 1): content outside the slide or clipped,
blocks or figure labels on top of each other, a missing picture or file, a console error, sideways scrolling on a 390 px
phone in reading mode, a figure or photograph without a text alternative, under 12 px of spare height at 1920 × 1080
or something wider than its column. WARNINGS (never fail): many visible words for the
kind of slide, a long paragraph, a small figure, a large empty area, a slide without a picture, a run of theory slides.
Visible words: the teaching text a class sees; formulas (KaTeX), figure labels, the box's name, the teacher's note and the
reading-mode text (class "read") are not counted. The limits are the commission's guide values, not rules."""
import argparse, functools, http.server, json, pathlib, socketserver, sys, tempfile, threading

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _browser, oppituntikalvot as ok
from test_oppituntikalvot import MEASURE, OVERLAP, CUT, EMPTY

# guide values: visible words per kind of slide (section 5); a kind not listed has no limit (examples and solutions)
LIMITS = {"title": 30, "ilmio": 15, "ennusta": 30, "pohdi": 30, "havainnoi": 25, "oivalla": 30, "kokeile": 25,
          "teoria": 35, "muistiinpano": 40, "vertaa": 35, "tulkitse": 30, "sovella": 40, "tilanne": 35}
THEORY = {"teoria", "muistiinpano", "oivalla"}                    # a run of these without the class doing anything
LONG = 25                                                         # words in one paragraph
SMALL = 0.35                                                      # a theory or phenomenon slide's picture, share of the sheet

WORDS = r"""() => {
  const s = document.querySelector('.slide.cur'), skip = 'aside, .read, .katex, svg, .badge, .opt-k, .vh, .credit, figcaption, .sk, .ans-l, .penline';
  const count = e => { let n = 0; const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    for (let t; (t = w.nextNode());) { const p = t.parentElement; if (p.closest(skip)) continue;
      const st = getComputedStyle(p); if (st.visibility === 'hidden' || st.display === 'none') continue;
      n += (t.textContent.match(/[\p{L}]+(?:[-'’][\p{L}]+)*/gu) || []).filter(x => x.length > 1 || /[aio]/i.test(x)).length; }
    return n; };
  const paras = [...s.querySelectorAll('p, li, dd')].filter(e => !e.querySelector('p, li, dd')).map(count);
  return { words: count(s), longest: Math.max(0, ...paras) };
}"""

# the drawn part of every picture (a "meet" drawing is smaller than its box) as a share of the sheet
PICTURE = r"""() => {
  const s = document.querySelector('.slide.cur'), box = (s.querySelector('.kbox') || s).getBoundingClientRect(); let area = 0, n = 0;
  for (const e of s.querySelectorAll('.sfig, img, iframe, .poster-fig')) {
    if (e.closest('.poster-fig') && e.tagName !== 'DIV') continue;
    let r = e.getBoundingClientRect(); if (!r.width || !r.height) continue; n++;
    if (e.viewBox && e.viewBox.baseVal && e.viewBox.baseVal.width) { const v = e.viewBox.baseVal, k = Math.min(r.width / v.width, r.height / v.height); area += v.width * k * v.height * k; }
    else area += r.width * r.height;
  }
  return { share: Math.min(1, area / (box.width * box.height)), n };
}"""

# two labels of one drawing on top of each other, and a picture without a text alternative
LABELS = r"""() => { const s = document.querySelector('.slide.cur'), over = [], alt = [];
  for (const svg of s.querySelectorAll('svg.sfig')) {
    if (!svg.getAttribute('aria-label') && !svg.querySelector('title') && !svg.closest('[aria-hidden]')) alt.push('svg');
    const r = [...svg.querySelectorAll('.fig-tex')].filter(e => getComputedStyle(e).visibility !== 'hidden' && e.textContent.trim()).map(e => {
      const k = e.querySelector('.katex-html'); const q = k ? [...k.querySelectorAll('.base')].map(x => x.getBoundingClientRect()).filter(b => b.width) : [];
      if (!q.length) return null;
      return { l: Math.min(...q.map(b => b.left)), t: Math.min(...q.map(b => b.top)), r: Math.max(...q.map(b => b.right)), b: Math.max(...q.map(b => b.bottom)), x: e.textContent.slice(0, 12) }; }).filter(Boolean);
    for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++) {
      const a = r[i], b = r[j], w = Math.min(a.r, b.r) - Math.max(a.l, b.l), h = Math.min(a.b, b.b) - Math.max(a.t, b.t);
      if (w > 4 && h > 0.3 * Math.min(a.b - a.t, b.b - b.t)) over.push(a.x + ' / ' + b.x); }
  }
  for (const i of s.querySelectorAll('img')) if (!i.getAttribute('alt')) alt.push('img'); else if (!i.complete || !i.naturalWidth) over.push('broken picture ' + i.getAttribute('src'));
  return { over: over.slice(0, 3), alt };
}"""


# reading mode on a phone: a label past its drawing's edge or on another label (every slide at once)
PHONE = r"""() => { const bad = [];
  for (const s of document.querySelectorAll('.slide')) for (const svg of s.querySelectorAll('svg.sfig')) {
    const R = svg.getBoundingClientRect(); if (!R.width) continue;
    const boxes = [];
    for (const e of svg.querySelectorAll('.fig-tex')) {
      if (getComputedStyle(e).visibility === 'hidden' || !e.textContent.trim()) continue;
      for (const b of e.querySelectorAll('.katex-html .base')) { const r = b.getBoundingClientRect(); if (r.width) boxes.push([r, e]); } }
    const cut = boxes.find(([r]) => r.left < R.left - 2 || r.right > R.right + 2);
    const over = boxes.find(([a, x]) => boxes.some(([b, y]) => x !== y && Math.min(a.right, b.right) - Math.max(a.left, b.left) > 3 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 0.4 * Math.min(a.height, b.height)));
    if (cut) bad.push(s.id + ': label cut: ' + cut[1].textContent.slice(0, 14));
    if (over) bad.push(s.id + ': labels overlap: ' + over[1].textContent.slice(0, 14));
  }
  // a formula line past its card that cannot be scrolled is cut
  for (const s of document.querySelectorAll('.slide')) { const c = (s.querySelector('.kbox') || s).getBoundingClientRect();
    for (const e of s.querySelectorAll('.math .katex-html>.base, .ans .katex-html>.base')) { const r = e.getBoundingClientRect(); if (!r.width || r.right <= c.right + 1) continue;
      let p = e.parentElement; while (p && p !== s && !/auto|scroll/.test(getComputedStyle(p).overflowX)) p = p.parentElement;
      if (!p || p === s || p.getBoundingClientRect().right > c.right + 1) { bad.push(s.id + ': formula cut: ' + e.textContent.slice(0, 14)); break; } } }
  return bad; }"""


# room to spare (teacher's CI cut three slides that fitted locally: a drawing differs by a few pixels between machines): at
# 1920 × 1080 every sheet still fits with SPARE px less height; and nothing in a column reaches past the column
SPARE = 12
TIGHTEN = r"""n => { const k = document.querySelector('.slide.cur .kbox'); if (!k) return false;
  k.style.paddingBottom = n ? (parseFloat(getComputedStyle(k).paddingBottom) + n) + 'px' : ''; return true; }"""
ROOM = r"""() => { const s = document.querySelector('.slide.cur'), out = [];
  for (const e of s.querySelectorAll('.stack, .kbox, .cols')) if (e.scrollHeight > e.clientHeight + 2) out.push('no room in ' + e.className);
  for (const col of s.querySelectorAll('.cols>.stack')) { const c = col.getBoundingClientRect();
    for (const e of col.querySelectorAll('.katex-html>.base, p, .ans, .sym')) { const r = e.getBoundingClientRect();
      if (r.width && (r.right > c.right + 1 || r.left < c.left - 1)) out.push('wider than its column: ' + (e.className || e.tagName)); } }
  return [...new Set(out)].slice(0, 4); }"""


def spare(b, url, name, problems):
    errors = []
    pg = open_page(b, url, (1920, 1080), problems)
    pg.add_style_tag(content=".bar{display:none!important}.wrap{padding:0!important;gap:0!important}")
    for k in range(pg.evaluate("kalvot.count")):
        pg.evaluate(f"kalvot.show({k}, true)")
        if not pg.evaluate(TIGHTEN, SPARE): continue
        pg.evaluate("window.dispatchEvent(new Event('resize'))"); pg.wait_for_timeout(150)
        sid = pg.evaluate("document.querySelector('.slide.cur').id")
        bad = pg.evaluate(ROOM)
        if bad: errors.append(f"{name} {k + 1} {sid}: under {SPARE} px to spare at 1920 × 1080: {bad}")
        pg.evaluate(TIGHTEN, 0)
    pg.close()
    return errors


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def open_page(b, url, size, problems):
    pg = b.new_page(viewport={"width": size[0], "height": size[1]}, reduced_motion="reduce")
    pg.on("pageerror", lambda e: problems.append(f"script error: {e}"))
    pg.on("console", lambda m: m.type == "error" and problems.append(f"console: {m.text}"))
    pg.on("response", lambda r: r.status >= 400 and problems.append(f"missing file: {r.url.split('/', 3)[-1]}"))
    pg.goto(url); pg.wait_for_function("window.kalvot"); pg.evaluate("document.fonts.ready")
    return pg


def deck(b, base, name):
    """(rows, errors, warnings) of one deck file."""
    rows, errors, warnings, problems = [], [], [], []
    pg = open_page(b, f"{base}/kalvot/{name}.html", (1280, 720), problems)
    pg.add_style_tag(content=".bar{display:none!important}.wrap{padding:0!important;gap:0!important}")
    pg.evaluate("window.dispatchEvent(new Event('resize'))")
    kinds = pg.evaluate("""[...document.querySelectorAll('.slide')].map(s => [s.id, (s.className.match(/\\bk-([a-z]+)/) || [])[1]])""")
    run = []
    for k, (sid, cls) in enumerate(kinds):
        where = f"{name} {k + 1} {sid}"
        pg.evaluate(f"kalvot.show({k})"); pg.wait_for_timeout(60)
        first = pg.evaluate(EMPTY) if cls != "kokeile" else 0       # the sheet as the class first sees it
        pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(120)
        kind = pg.evaluate("(k => { const s = document.querySelectorAll('.slide')[k]; return (s.querySelector('.badge') || {}).textContent || ''; })", k)
        kind = next((n for n, v in ok.KINDS.items() if v[1]["fi"] and v[1]["fi"].lower() in kind.lower() or v[1]["en"] and v[1]["en"].lower() in kind.lower()), None) \
            or {"esim": "esimerkki", "ratk": "ratkaisu", "muisti": "muistiinpano"}.get(cls, cls)
        w = pg.evaluate(WORDS); p = pg.evaluate(PICTURE) if cls != "title" else {"share": 1, "n": 1}
        if cls != "kokeile":
            m = pg.evaluate(MEASURE); o = pg.evaluate(OVERLAP); cut = pg.evaluate(CUT); lab = pg.evaluate(LABELS)
            for bad, what in ((m["out"], "outside or clipped"), (o["bad"], "on top of each other or past the edge"), (cut, "a label cut off"), (lab["over"], "labels overlap or a picture is broken"), (lab["alt"], "no text alternative")):
                if bad: errors.append(f"{where}: {what}: {bad}")
        empty = pg.evaluate(EMPTY) if cls != "kokeile" else 0
        limit = LIMITS.get(kind) if not name.endswith("-en-fi") else None      # two languages: the words of each are the other decks'
        if limit and name.endswith("-en"): limit = round(limit * 1.4)      # English writes apart what Finnish joins in one word
        if limit and w["words"] > limit: warnings.append(f"{where}: {w['words']} visible words ({kind}: about {limit})")
        if w["longest"] > (35 if name.endswith("-en") else LONG) and not name.endswith("-en-fi"): warnings.append(f"{where}: a paragraph of {w['longest']} words")
        if not p["n"] and kind not in ("title", "kokeile"): warnings.append(f"{where}: no picture")
        elif p["share"] < SMALL and kind in ("ilmio", "havainnoi", "oivalla", "vertaa", "tulkitse", "teoria", "ennusta"): warnings.append(f"{where}: the picture is {p['share']:.0%} of the sheet")
        if empty > 45: warnings.append(f"{where}: {empty} % of the sheet is empty")
        elif first > 70: warnings.append(f"{where}: {first} % of the sheet is empty in the first view")
        run = run + [sid] if kind in THEORY else []
        if len(run) == 3: warnings.append(f"{where}: three theory slides in a row without the class doing anything: {', '.join(run)}")
        rows.append({"id": sid, "kind": kind, "words": w["words"], "picture": p["n"], "share": round(p["share"], 2), "heavy": bool(limit and w["words"] > limit), "predict": kind in ("ennusta", "pohdi")})
    pg.close()
    errors += spare(b, f"{base}/kalvot/{name}.html", name, problems)
    ph = open_page(b, f"{base}/kalvot/{name}.html?tila=lue", (390, 844), problems)
    ph.wait_for_timeout(1500)
    wide = ph.evaluate("document.scrollingElement.scrollWidth - innerWidth")
    if wide > 1: errors.append(f"{name}: reading mode at 390 px scrolls sideways by {wide} px")
    errors += [f"{name}: reading mode at 390 px: {x}" for x in ph.evaluate(PHONE)]
    ph.close()
    errors += [f"{name}: {x}" for x in sorted(set(problems))]
    return rows, errors, warnings


def main():
    ap = argparse.ArgumentParser(description="quality check of lesson slides")
    ap.add_argument("decks", nargs="+"); ap.add_argument("--root"); ap.add_argument("--json")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    out, errors, warnings = {}, [], []
    with tempfile.TemporaryDirectory() as tmp:
        root = a.root or tmp
        if not a.root:
            for d in a.decks: ok.write(tmp, d)
        srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=root)); threading.Thread(target=srv.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            b = _browser.launch(pw)
            for d in a.decks:
                for suffix in ("", "-en", "-en-fi"):
                    if not (pathlib.Path(root) / "kalvot" / f"{d}{suffix}.html").is_file(): continue
                    rows, e, w = deck(b, f"http://127.0.0.1:{srv.server_address[1]}", d + suffix)
                    out[d + suffix] = rows; errors += e; warnings += w
            b.close()
        srv.shutdown()
    for name, rows in out.items():
        n = len(rows); words = sum(r["words"] for r in rows)
        print(f"{name}: {n} slides, {words} visible words, {words / n:.1f} a slide, {sum(r['heavy'] for r in rows)} text-heavy, "
              f"{sum(not r['picture'] for r in rows)} without a picture, {sum(r['predict'] for r in rows)} predictions")
    for w in warnings: print("WARN ", w)
    for e in errors: print("ERROR", e)
    print(f"oppituntikalvot_laatu: {len(errors)} errors, {len(warnings)} warnings")
    if a.json: pathlib.Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(1 if errors or not out else 0)


if __name__ == "__main__":
    main()
