"""The presentations of ruukkilab.fi/esitykset (work queue 87.1, teacher 2026-12-13, B 413; plan docs/audits/2026-12-13-esitykset/).

  python scripts/test_esitykset.py                 every presentation, Finnish and English, at 1280x720, 390x844 and 1920x1080
  python scripts/test_esitykset.py --wide          (kept; 1920x1080 is always run now)
  python scripts/test_esitykset.py --only flare    one presentation (file name without .html)
  python scripts/test_esitykset.py --selftest        plants faults in a copy and checks that the static checks find them
  python scripts/test_esitykset.py --update-baseline   rewrite the slide and step counts in scripts/esitykset_tila/*.json
  python scripts/test_esitykset.py --update-known      rewrite the measures of the known defects (after a fix that left one smaller)

This test needs no build: it serves the folder from a temporary tree of symbolic links shaped like the published
site (esitykset/, vendor/, brand/, pics/), so it runs in seconds and a change to a presentation can be tested alone.

Static (every esitykset/*.html except the list):
  - every local src / href / data-src exists (links to the site's own pages, ../index.html and ../en/*.html, are not resolved here);
    nothing is loaded from the network (script, stylesheet, image, iframe: a link a reader follows is allowed); every <img> has an alt
  - the list (index.html) is made from the presentations by scripts/esitykset.py: the test renders it; the cards are tested by test_esitykset_katalogi.py
  - the <l-t lang="fi"> and <l-t lang="en"> of a presentation are equal in number; a two-language presentation names itself in both
    (data-fi-title, data-en-title on <html>); the list lists every presentation; a deck of kalvot.js loads kalvot.js and kalvot.css
In a browser, per presentation, language and width (reduced motion, so no wait for a transition):
  - every slide and every reveal state is walked forward with the arrow key until the end: no console error, no failed request, no
    broken image, no horizontal scroll of the page, no element outside its slide (a scrollable box and an SVG excepted), no focusable
    element inside a reveal step that is not shown yet, the smallest text is not under 10 px
  - on the wide stage (1280 and 1920) no text lies on text, no text leaves its card, no card lies on a heading or on text (check
    no-overlap; a known exception is named by its slide numbers)
  - the numbers of slides and reveal steps equal scripts/esitykset_tila/<deck>.json (a change of the counts is on purpose or a mistake)
  - ?lang=en#5 opens slide 5 in English; the language button keeps the slide and puts ?lang=fi#5 in the address; the way back to the
    list carries the language (index.html?lang=en)
  - at 390 px a sideways swipe on a box that scrolls sideways does not change the slide (CDP touch events)
  - the animation of kehitystyon-organisointi fits the phone's width
  - printing a deck of kalvot.js gives one page per slide
The `known` of each scripts/esitykset_tila/<deck>.json holds defects found by the audit of 2026-12-13 (docs/audits/2026-12-13-esitykset/A-auditointi.md):
each is expected to fail and is counted, not hidden. A known defect carries what it measured (the smallest text in px, the width of the SVG,
the number of slides that overflow): a check that fails by another measure fails the test, so a new or a worse fault cannot hide under a
known one. When one is fixed its check passes and the test FAILS until the line is removed. A failure that is not known fails at once.
A test that walked nothing is a failure: no presentation, an unknown --only name, or an arrow key that stops moving fails too.
Not checked here: that scripts/build.py copies the folder into site/esitykset (build.py:66, no build-level test).
Exit status 1 on any failure."""
import argparse, functools, glob, http.server, json, os, pathlib, re, socketserver, sys, tempfile, threading

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); import esitykset
ROOT = HERE.parent
EX = ROOT / "assets/shared/esitykset"

# --- the state of each presentation: scripts/esitykset_tila/<deck>.json (one file per presentation, so the pull requests of different
# presentations never touch the same lines): "slides" and "steps" (the baseline) and "known", the defects found by the audit of 2026-12-13
# (docs/audits/2026-12-13-esitykset/) and by this test: check name -> the work queue row that fixes it. A known defect is expected to fail
# and is counted; when it is fixed the check passes and this test FAILS until the line is removed (so nobody forgets to).
TILA = HERE / "esitykset_tila"


def load_tila():
    return {p.stem: json.loads(p.read_text()) for p in sorted(TILA.glob("*.json"))}


KNOWN = {k: v for t in load_tila().values() for k, v in t.get("known", {}).items()}

passed = failed = xfailed = 0
failures = []
seen = set()


measured = {}                                          # check name -> what a known defect measured this run (--update-known)


def known_row(name):
    k = KNOWN[name]
    return (k["row"], k.get("measure")) if isinstance(k, dict) else (k, None)


def check(name, ok, detail="", measure=None):
    """measure: a number that says how bad a defect is (px, count); a known defect must fail by exactly the measure its file records."""
    global passed, failed, xfailed
    seen.add(name)
    if name in KNOWN:
        row, want = known_row(name)
        if measure is not None: measured[name] = measure
        if ok: failed += 1; failures.append(f"{name}: expected to fail ({row}) but passes: remove it from the known defects of its esitykset_tila file")
        elif want is not None and measure != want:
            failed += 1; failures.append(f"{name}: the known defect ({row}) measured {want}, now {measure}: a new or a worse fault, or a fix that left one smaller (--update-known)")
        else: xfailed += 1
        return
    if ok: passed += 1
    else: failed += 1; failures.append(f"{name}" + (f": {detail}" if detail else ""))


def decks():
    return sorted(p.stem for p in EX.glob("*.html") if p.name != "index.html")


def kind(src):
    if "kalvot.js" in src: return "kalvot"
    if 'id="sv"' in src: return "scenes"
    return "slides"                                   # ruukkilabran-pedagogiikka: its own small engine


# ---------------------------------------------------------------- static
EXTERNAL = re.compile(r"""<(?:script|img|iframe|source|video|audio)\b[^>]*\bsrc=["']https?:|<link\b[^>]*\bhref=["']https?:""", re.I)
SITE_PAGE = re.compile(r"^\.\./(?:en/|fi/)?[A-Za-z0-9_.-]*\.html?(?:[?#].*)?$|^\.\./$")   # the site's own pages: not in this folder


def static(names):
    index = esitykset.render_index(EX)[0]             # the list is made from the presentations (work queue 87.3): the template holds no card
    for n in names:
        src = (EX / f"{n}.html").read_text()
        k = kind(src)
        refs = re.findall(r"""(?:src|href|data-src)=["']([^"'#][^"']*)""", src)
        for u in refs:
            if re.match(r"(?:https?:|mailto:|data:|javascript:|tel:)", u) or SITE_PAGE.match(u): continue
            p = (EX / u.split("?")[0]).resolve()
            check(f"static:{n}:ref:{u}", p.exists(), "the file does not exist")
        check(f"static:{n}:no-network-load", not EXTERNAL.search(src), "something is loaded from the network")
        imgs = re.findall(r"<img\b[^>]*>", src)
        check(f"static:{n}:img-alt", all(re.search(r"\balt=", i) for i in imgs), "an <img> without alt")
        if "@keyframes wm-fly" in src:            # the map's animation (work queue 87.19): moves only on screen and when the reader allows motion, once
            guard = re.search(r"@media screen and \(prefers-reduced-motion:no-preference\)\{@supports.*?\n\}\}", src, re.S)
            rest = src.replace(guard.group(0), "") if guard else src
            check(f"static:{n}:map-motion", bool(guard) and not re.search(r"animation(-name)?:\s*wm-", rest) and "infinite" not in guard.group(0),
                  "the map's animation outside the reduced-motion guard, or repeating")
        fi, en = len(re.findall(r'<l-t lang="fi"', src)), len(re.findall(r'<l-t lang="en"', src))
        check(f"static:{n}:l-t-pairs", fi == en, f"{fi} Finnish and {en} English <l-t>")
        if fi:
            check(f"static:{n}:two-titles", 'data-fi-title="' in src and 'data-en-title="' in src, "data-fi-title / data-en-title on <html>")
        if k == "kalvot":
            check(f"static:{n}:engine", "kalvot.js" in src and "kalvot.css" in src, "kalvot.js and kalvot.css")
        if k == "kalvot" and re.search(r'<html[^>]*data-kalvot="[^"]*\bnotes\b', src):     # 87.5: a deck that asks for notes has one in every slide
            sl = re.split(r'<section\b[^>]*class="[^"]*\bslide\b', src)[1:]
            miss = [j + 1 for j, x in enumerate(sl) if not re.search(r'<aside class="notes"', x.split("</section>")[0])]
            check(f"static:{n}:notes-every-slide", not miss, f"no <aside class=\"notes\"> in slides {miss}")
        check(f"static:{n}:in-list", f'href="{n}.html' in index, "the list (index.html) does not link it")


# ---------------------------------------------------------------- browser
METRICS = """() => {
  const root = document.documentElement, cur = document.querySelector('.slide.cur') || document.querySelector('.slide');
  const out = {docX: root.scrollWidth > root.clientWidth + 1, over: [], small: 99, hidden: [], broken: [], scrollers: [], clash: []};
  if (!cur) return out;
  const cr = cur.getBoundingClientRect();
  const shown = e => { for (let a = e; a && a !== cur.parentElement; a = a.parentElement) { const s = getComputedStyle(a);
      if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) < 0.05) return false; } return true; };
  const scrolls = e => { for (let a = e.parentElement; a && a !== cur; a = a.parentElement) { const s = getComputedStyle(a);
      if (/auto|scroll/.test(s.overflowX) || /auto|scroll/.test(s.overflowY)) return true; } return false; };
  cur.querySelectorAll('*').forEach(e => {
    if (!shown(e)) return;
    const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    const inSvg = !!e.closest('svg');
    if (!inSvg && !scrolls(e) && (r.right > cr.right + 2 || r.bottom > cr.bottom + 2 || r.left < cr.left - 2))
      out.over.push(e.tagName + '.' + String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className).slice(0, 30));
    if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1)) {
      let fs = parseFloat(getComputedStyle(e).fontSize);
      if (inSvg) { const sv = e.closest('svg'), vb = sv.viewBox && sv.viewBox.baseVal; if (vb && vb.width) fs *= sv.getBoundingClientRect().width / vb.width; }
      out.small = Math.min(out.small, fs);
    }
    if (e.tagName === 'IMG' && (!e.complete || e.naturalWidth === 0)) out.broken.push(e.getAttribute('src'));
    const cs = getComputedStyle(e);
    if ((/auto|scroll/.test(cs.overflowX)) && e.scrollWidth > e.clientWidth + 2) out.scrollers.push(e.tagName + '.' + e.className);
  });
  // text on text, text out of its card, a box over a heading or over text (HTML only: the labels of a drawing are its own business)
  const leaves = [];
  cur.querySelectorAll('*').forEach(e => {
    if (e.closest('svg, aside.notes') || !shown(e) || scrolls(e)) return;
    const own = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim().length > 0); if (!own.length) return;
    const g = document.createRange(), rects = [];
    own.forEach(n => { g.selectNodeContents(n); rects.push(...[...g.getClientRects()].filter(r => r.width > 2 && r.height > 2)); });
    if (rects.length) leaves.push({e, rects, t: own.map(n => n.textContent.trim()).join(' ').slice(0, 30)});
  });
  const hit = (a, b) => Math.min(a.right, b.right) - Math.max(a.left, b.left) > 4 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 0.35 * Math.min(a.height, b.height);
  for (let i = 0; i < leaves.length; i++) for (let j = i + 1; j < leaves.length; j++) {
    const a = leaves[i], b = leaves[j]; if (a.e.contains(b.e) || b.e.contains(a.e)) continue;
    if (a.rects.some(r => b.rects.some(q => hit(r, q)))) out.clash.push(a.t + ' / ' + b.t);
  }
  leaves.forEach(a => { const c = a.e.closest('.card'); if (c) { const cr2 = c.getBoundingClientRect(); if (a.rects.some(r => r.right > cr2.right + 3 || r.left < cr2.left - 3)) out.clash.push('out of its card: ' + a.t); } });
  cur.querySelectorAll('.card, .callout, .hm .c, .stairs > *').forEach(x => {
    if (!shown(x)) return; const q = x.getBoundingClientRect(); if (!q.width || !q.height) return;
    leaves.forEach(a => { if (x.contains(a.e) || a.e.contains(x)) return;
      if (a.rects.some(r => Math.min(r.right, q.right) - Math.max(r.left, q.left) > 4 && Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > 0.35 * r.height)) out.clash.push('box over: ' + a.t); });
  });
  cur.querySelectorAll('.f:not(.on) a, .f:not(.on) button, .f:not(.on) input, .f:not(.on) [tabindex]').forEach(e => {
    const s = getComputedStyle(e); if (s.visibility !== 'hidden' && s.display !== 'none') out.hidden.push(e.tagName); });
  return out;
}"""

STATE = """() => { const S = [...document.querySelectorAll('.slide')], c = document.querySelector('.slide.cur');
  const t = id => (document.getElementById(id) || {}).textContent || '';
  return [S.indexOf(c) + 1, c ? c.querySelectorAll('.f.on').length : 0, t('hmstep'), t('simstep')].join('|'); }"""


def launch(pw):
    try: return pw.chromium.launch()
    except Exception:                                 # a machine whose browser lives elsewhere (PW_CHROMIUM, or the cloud image's /opt/pw-browsers)
        ex = os.environ.get("PW_CHROMIUM") or next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))), None)
        if not ex: raise
        return pw.chromium.launch(executable_path=ex, args=["--no-sandbox"])


def serve():
    tmp = tempfile.mkdtemp(prefix="esitykset-")
    os.mkdir(os.path.join(tmp, "esitykset"))          # the folder as the build makes it: the files as they are, and index.html with its cards (no preview pictures)
    for f in EX.iterdir():
        if f.name != "index.html": os.symlink(f, os.path.join(tmp, "esitykset", f.name))
    (pathlib.Path(tmp) / "esitykset" / "index.html").write_text(esitykset.render_index(EX)[0], encoding="utf-8")
    for name, target in (("vendor", ROOT / "templates/vendor"), ("brand", ROOT / "assets/shared/brand"), ("pics", ROOT / "assets/shared/pics")):
        if target.exists(): os.symlink(target, os.path.join(tmp, name))
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=tmp)
    handler.log_message = lambda *a: None
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/esitykset/"


def walk(page):
    """Every slide and reveal state, forward with the arrow key until the state stops changing. Returns the metrics of every state."""
    seen, ms = None, []
    for _ in range(400):
        st = page.evaluate(STATE)
        if st == seen: break
        seen = st
        m = page.evaluate(METRICS); m["id"] = st; ms.append(m)
        page.keyboard.press("ArrowRight")
    return ms


def counts(page):
    """(slides, reveal steps) of the loaded presentation: the groups of .f as kalvot.js forms them (data-f shares a step)."""
    return page.evaluate("""() => { const S = [...document.querySelectorAll('.slide')]; let steps = 0;
      S.forEach(s => { const keys = new Set(); s.querySelectorAll('.f').forEach(e => { const k = e.getAttribute('data-f'); if (k === null) steps++; else if (!keys.has(k)) { keys.add(k); steps++; } }); });
      return [S.length, steps]; }""")


def swipe(ctx, page, x, y, dx):
    cdp = ctx.new_cdp_session(page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, 9): cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + dx * i / 8, "y": y}]})
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    page.wait_for_timeout(150)


def browser(names, base, widths, update=False, update_known=False):
    from playwright.sync_api import sync_playwright
    tila = load_tila(); newbase = {}
    with sync_playwright() as pw:
        b = launch(pw)
        for n in names:
            src = (EX / f"{n}.html").read_text(); k = kind(src)
            for lang in ("fi", "en"):
                for (w, h) in widths:
                    mobile = w < 760
                    ctx = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce", has_touch=mobile, is_mobile=mobile)
                    p = ctx.new_page(); errs = []
                    p.on("pageerror", lambda e: errs.append(str(e)))
                    p.on("requestfailed", lambda r: errs.append("request failed " + r.url))
                    p.on("response", lambda r: errs.append(f"HTTP {r.status} {r.url}") if r.status >= 400 else None)
                    p.goto(f"{base}{n}.html?lang={lang}"); p.wait_for_timeout(300)
                    tag = f"{n}:{lang}:{w}"
                    if k == "scenes":
                        geo = p.evaluate("""() => { const sv = document.getElementById('sv'), r = sv.getBoundingClientRect(), par = sv.parentElement;
                          return [r.width, par.clientWidth, document.documentElement.scrollWidth, document.documentElement.clientWidth]; }""")
                        check(f"scenes:{tag}:no-page-scroll", geo[2] <= geo[3] + 1, str(geo))
                        if mobile and lang == "fi": check(f"phone-fit:{n}", geo[0] <= geo[1] + 1, f"the SVG is {geo[0]:.0f} px in a box of {geo[1]} px", measure=round(geo[0]))
                        check(f"scenes:{tag}:no-errors", not errs, "; ".join(errs[:3]))
                        ctx.close(); continue
                    ms = walk(p)
                    sl, st = counts(p)
                    last = int(ms[-1]["id"].split("|")[0])
                    need = sl + st if k == "kalvot" else sl     # kalvot.js: a state per slide and per reveal step; the other engine also has sub-steps of its own
                    check(f"walk:{tag}:reached-end", last == sl and len(ms) >= need, f"the arrow key ended on slide {last} of {sl} after {len(ms)} states (at least {need} expected)")
                    if lang == "fi" and w == widths[0][0]:
                        newbase[n] = {"slides": sl, "steps": st}
                        if not update: check(f"counts:{n}", (tila.get(n, {}).get("slides"), tila.get(n, {}).get("steps")) == (sl, st), f"{sl} slides and {st} steps, scripts/esitykset_tila/{n}.json has {tila.get(n, {}).get('slides')} and {tila.get(n, {}).get('steps')}")
                    check(f"walk:{tag}:no-errors", not errs, "; ".join(errs[:3]))
                    check(f"walk:{tag}:no-page-scroll", not any(m["docX"] for m in ms), "the page scrolls sideways at " + ", ".join(m["id"] for m in ms if m["docX"])[:80])
                    over = [(m["id"], m["over"][:2]) for m in ms if m["over"]]
                    check(f"walk:{tag}:inside-slide", not over, f"{over[:3]}", measure=len(over))
                    check(f"walk:{tag}:no-broken-image", not any(m["broken"] for m in ms), str([m["broken"] for m in ms if m["broken"]][:2]))
                    check(f"walk:{tag}:hidden-focus", not any(m["hidden"] for m in ms), "a focusable element in a step not shown yet")
                    if not mobile:     # M1 (audit 2026-12-23): nothing lies on anything else on the wide stage
                        bad = [(m["id"], m["clash"][:2]) for m in ms if m["clash"]]
                        nos = ",".join(str(x) for x in sorted({int(i.split("|")[0]) for i, _ in bad}))
                        check(f"walk:{tag}:no-overlap", not bad, f"slides {nos}: {bad[:3]}", measure=nos)
                    small = min(m["small"] for m in ms)
                    check(f"walk:{tag}:text-size", small >= 10, f"the smallest text is {small:.1f} px", measure=round(small, 1))
                    if mobile and lang == "fi" and k == "kalvot":
                        check_swipes(ctx, p, base, n, lang, ms)
                    ctx.close()
                # language and address (once per language, at the first width)
            ctx = b.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce")
            p = ctx.new_page()
            p.goto(f"{base}{n}.html?lang=en#5"); p.wait_for_timeout(300)
            if k == "scenes":
                p.close(); ctx2 = b.new_context(viewport={"width": 1280, "height": 720}); p = ctx2.new_page()
                p.goto(f"{base}{n}.html?lang=en"); p.wait_for_timeout(500)
                back = p.evaluate("() => (document.querySelector('.back a')||{}).getAttribute && document.querySelector('.back a').getAttribute('href')")
                check(f"backlink:{n}", back == "index.html?lang=en", str(back))
                p.click("#lang"); p.wait_for_timeout(300)
                url = p.evaluate("() => location.search + location.hash")
                check(f"langurl:{n}", "lang=fi" in url, f"the address after the language button is {url!r}")
                p.goto(f"{base}{n}.html?lang=en#5"); p.wait_for_timeout(300)
                check(f"deeplink:{n}", False, "the scenes of an animation have no addresses (#n opens nothing)")   # fails by design until 87.4 gives them addresses
                ctx2.close(); continue
            cur = p.evaluate(STATE).split("|")[0]
            check(f"deeplink:{n}", cur == "5" and p.evaluate("document.documentElement.lang") == "en", f"slide {cur}")
            back = p.evaluate("() => { const a = document.querySelector('a[href^=\"index.html\"]'); return a && a.getAttribute('href'); }")
            check(f"backlink:{n}", back == "index.html?lang=en", str(back))
            p.click("#lang, .lng"); p.wait_for_timeout(500)
            url = p.evaluate("() => location.search + location.hash"); cur = p.evaluate(STATE).split("|")[0]
            sid5 = p.evaluate("() => document.querySelectorAll('.slide')[4].id")
            check(f"langkeeps:{n}", cur == "5" and p.evaluate("document.documentElement.lang") == "fi" and url.endswith("#" + (sid5 or "5")), f"slide {cur}, address {url!r}")
            if k == "kalvot": check_routes(b, base, n)
            if k == "kalvot":
                p.emulate_media(media="print"); pdf = p.pdf(width="1280px", height="720px", print_background=True)
                pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
                check(f"print:{n}", pages == counts(p)[0], f"{pages} printed pages for {counts(p)[0]} slides")
            ctx.close()
        b.close()
    if update:
        for n, c in newbase.items():
            t = tila.get(n, {}); t.update(c); t.setdefault("known", {})
            (TILA / f"{n}.json").write_text(json.dumps(t, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
        print("wrote scripts/esitykset_tila/")
    if update_known:
        for f in TILA.glob("*.json"):
            t = json.loads(f.read_text()); kn = t.get("known", {})
            for key in list(kn):
                if key in measured: kn[key] = {"row": known_row(key)[0], "measure": measured[key]}
            f.write_text(json.dumps(t, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
        print("wrote the measures of the known defects")


def check_swipes(ctx, page, base, n, lang, ms):
    """A sideways swipe over a box that scrolls sideways must not change the slide or show a reveal step (CDP touch events, 390 px)."""
    slides = sorted({int(m["id"].split("|")[0]) for m in ms if m["scrollers"]})
    for s in slides:
        page.goto(f"{base}{n}.html?lang={lang}#{s}"); page.wait_for_timeout(200)
        before = page.evaluate(STATE)
        pos = page.evaluate("""() => { const c = document.querySelector('.slide.cur'); const e = [...c.querySelectorAll('*')].find(e => /auto|scroll/.test(getComputedStyle(e).overflowX) && e.scrollWidth > e.clientWidth + 2);
          if (!e) return null; e.scrollIntoView({block: 'center'}); const r = e.getBoundingClientRect(); return [r.left + r.width * 0.8, r.top + Math.min(r.height / 2, 200)]; }""")
        if not pos: continue
        swipe(ctx, page, pos[0], pos[1], -200)
        now = page.evaluate(STATE)
        check(f"swipe:{n}#{s}", now == before, f"the state changed from {before} to {now} (slide|reveal steps shown)")


def check_routes(b, base, n):
    """87.4: addresses by id and by number, steps in the address, reading mode (every slide, every step, the contents, the place kept), the keys."""
    ctx = b.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce"); p = ctx.new_page(); p.goto(f"{base}{n}.html"); p.wait_for_timeout(300)
    ids = p.evaluate("() => [...document.querySelectorAll('.slide')].map(s => s.id)"); N = len(ids)
    check(f"ids:{n}", all(ids) and len(set(ids)) == N and all(not re.fullmatch(r"\d+", x) for x in ids), "every slide has its own id")
    for i in (1, N // 2, N):                             # old number form, id form, both languages
        for lang in ("fi", "en"):
            for h in (f"#{i}", f"#{ids[i - 1]}"):
                p.goto(f"{base}{n}.html?lang={lang}{h}"); p.wait_for_timeout(150)
                check(f"route:{n}:{lang}{h}", p.evaluate(STATE).split("|")[0] == str(i) and p.evaluate("document.documentElement.lang") == lang, p.evaluate(STATE))
    st = p.evaluate("() => [...document.querySelectorAll('.slide')].map(s => new Set([...s.querySelectorAll('.f')].map((e, j) => e.getAttribute('data-f') ?? 'x' + j)).size)")
    j = next((x for x, c in enumerate(st) if c >= 2), None)
    if j is not None:
        p.goto(f"{base}{n}.html#{ids[j]}/2"); p.wait_for_timeout(150)
        check(f"route-step:{n}", p.evaluate(STATE).split("|")[0] == str(j + 1) and p.evaluate("document.querySelector('.slide.cur').querySelectorAll('.f.on').length") >= 2, p.evaluate(STATE))
        p.goto(f"{base}{n}.html#{j + 1}.2"); p.wait_for_timeout(150)
        check(f"route-old-step:{n}", p.evaluate(STATE).split("|")[0] == str(j + 1), p.evaluate(STATE))
    p.goto("about:blank"); p.goto(f"{base}{n}.html#nothing-like-this"); p.wait_for_timeout(150)
    check(f"route-unknown:{n}", p.evaluate(STATE).split("|")[0] == "1", "an address that names no slide opens the first")
    p.goto(f"{base}{n}.html?lang=en#{ids[2]}"); p.wait_for_timeout(150); p.keyboard.press("Shift+ArrowRight"); p.wait_for_timeout(100)
    check(f"key-shift-arrow:{n}", p.evaluate(STATE).split("|")[0] == "4", p.evaluate(STATE))
    p.keyboard.press("a"); p.wait_for_timeout(100)
    check(f"key-A:{n}", p.evaluate("() => { const c = document.querySelector('.slide.cur'); return c.querySelectorAll('.f').length === c.querySelectorAll('.f.on').length; }"))
    p.keyboard.press("r"); p.wait_for_timeout(100)
    check(f"key-R:{n}", p.evaluate("document.querySelector('.slide.cur').querySelectorAll('.f.on').length") == 0)
    p.keyboard.press("Control+l"); p.wait_for_timeout(100)
    check(f"key-modifier:{n}", p.evaluate("!document.documentElement.classList.contains('kv-read')"), "ctrl+L is the browser's")
    # reading mode
    p.goto(f"{base}{n}.html?lang=en#{ids[3]}"); p.wait_for_timeout(200); p.keyboard.press("l"); p.wait_for_timeout(300)
    r = p.evaluate("""() => { const S = [...document.querySelectorAll('.slide')], d = document.documentElement;
      const vis = S.every(s => getComputedStyle(s).display !== 'none' && getComputedStyle(s).visibility !== 'hidden' && s.getAttribute('aria-hidden') === 'false' && !s.inert);
      const steps = [...document.querySelectorAll('.f')].every(e => getComputedStyle(e).visibility !== 'hidden' && getComputedStyle(e).opacity === '1');
      const toc = document.querySelector('.kv-toc'), vt = [...toc.querySelectorAll('li')].filter(li => li.offsetParent && li.getBoundingClientRect().width > 0).length;
      const top = S[3].getBoundingClientRect().top;
      return {read: d.classList.contains('kv-read'), js: d.classList.contains('js'), vis, steps, toc: !toc.hidden, tocN: toc.querySelectorAll('li').length, vt, top, addr: location.search + location.hash, x: d.scrollWidth - d.clientWidth}; }""")
    check(f"read-on:{n}", r["read"] and not r["js"] and r["vis"] and r["steps"] and r["toc"], str(r))
    check(f"read-toc:{n}", r["tocN"] == N, f"{r['tocN']} entries for {N} slides")
    check(f"read-keeps-place:{n}", abs(r["top"]) < 40, f"the slide is {r['top']:.0f} px from the top")
    check(f"read-address:{n}", "tila=lue" in r["addr"] and "lang=en" in r["addr"] and r["addr"].endswith("#" + ids[3]), r["addr"])
    check(f"read-no-sideways-scroll:{n}", r["x"] <= 1, f"{r['x']} px")
    p.click(f".kv-toc li:nth-child({N}) a"); p.wait_for_timeout(300)
    check(f"read-toc-link:{n}", p.evaluate(f"() => Math.abs(document.getElementById({ids[-1]!r}).getBoundingClientRect().top) < 60 || document.documentElement.scrollTop + innerHeight >= document.documentElement.scrollHeight - 2"))
    p.keyboard.press("l"); p.wait_for_timeout(400)
    cur = p.evaluate(STATE).split("|")[0]; back = p.evaluate("() => [document.documentElement.classList.contains('js'), document.documentElement.classList.contains('kv-read'), location.search]")
    check(f"read-off:{n}", back[0] and not back[1] and cur == str(N) and "tila" not in back[2], f"{cur} of {N}, {back}")
    p.goto(f"{base}{n}.html?tila=lue#{ids[1]}"); p.wait_for_timeout(300)
    check(f"read-from-address:{n}", p.evaluate("document.documentElement.classList.contains('kv-read')") and abs(p.evaluate(f"document.getElementById({ids[1]!r}).getBoundingClientRect().top")) < 40)
    p.goto(f"{base}{n}.html#lue"); p.wait_for_timeout(300)
    check(f"read-hash-lue:{n}", p.evaluate("document.documentElement.classList.contains('kv-read')"))
    p.keyboard.press("Escape"); p.wait_for_timeout(300)
    check(f"read-escape:{n}", p.evaluate("!document.documentElement.classList.contains('kv-read')"))
    # 87.5 notes: only a deck with data-kalvot="notes" has the key N, the button and the panel; reading mode shows the note as the explanation
    has = p.evaluate("document.documentElement.getAttribute('data-kalvot') === 'notes'")
    p.goto(f"{base}{n}.html?lang=en#{ids[2]}"); p.wait_for_timeout(200); p.keyboard.press("n"); p.wait_for_timeout(200)
    pn = p.evaluate("() => { const e = document.querySelector('.kv-notes'); return e ? [!e.hidden, e.innerText.trim().slice(0, 60), e.getBoundingClientRect().height, document.querySelector('.slide.cur').getBoundingClientRect().height, innerHeight, document.documentElement.scrollHeight - innerHeight] : null; }")
    if not has:
        check(f"notes-off:{n}", pn is None, "a deck without data-kalvot=\"notes\" has no panel")
    else:
        note = p.evaluate("document.querySelector('.slide.cur aside.notes l-t[lang=en]').textContent.trim().slice(0, 60)")
        check(f"notes-key-N:{n}", bool(pn) and pn[0] and pn[1] == note and pn[1] != "", f"{pn} / {note}")
        check(f"notes-fit:{n}", bool(pn) and pn[2] > 20 and pn[3] > 150 and pn[5] <= 1, f"{pn}")
        p.keyboard.press("ArrowRight"); p.keyboard.press("Shift+ArrowRight"); p.wait_for_timeout(200)
        note2 = p.evaluate("document.querySelector('.slide.cur aside.notes l-t[lang=en]').textContent.trim().slice(0, 60)")
        check(f"notes-follow-slide:{n}", p.evaluate("document.querySelector('.kv-notes').innerText.trim().slice(0, 60)") == note2 and note2 != note)
        p.click(".bar .lng"); p.wait_for_timeout(200)
        check(f"notes-follow-language:{n}", p.evaluate("document.querySelector('.kv-notes').innerText.trim().slice(0, 60)") == p.evaluate("document.querySelector('.slide.cur aside.notes l-t[lang=fi]').textContent.trim().slice(0, 60)"))
        p.keyboard.press("n"); p.wait_for_timeout(100)
        check(f"notes-key-N-off:{n}", p.evaluate("document.querySelector('.kv-notes').hidden"))
        p.keyboard.press("n"); p.keyboard.press("l"); p.wait_for_timeout(300)
        rd = p.evaluate("() => { const a = document.querySelectorAll('.slide aside.notes'); return [a.length, [...a].every(e => getComputedStyle(e).display === 'block' && e.getBoundingClientRect().width > 100), document.querySelector('.kv-notes').hidden, getComputedStyle(a[0], '::before').content]; }")
        check(f"notes-read:{n}", rd[0] == N and rd[1] and rd[2] and "Selitys" in rd[3], str(rd))
    ctx.close()
    for w, h in ((390, 844), (1920, 1080)):
        ctx = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce", has_touch=w < 760, is_mobile=w < 760); p = ctx.new_page(); errs = []
        p.on("pageerror", lambda e: errs.append(str(e)))
        p.goto(f"{base}{n}.html?tila=lue"); p.wait_for_timeout(400)
        o = p.evaluate("""() => { const d = document.documentElement; const bad = [];
          document.querySelectorAll('.slide').forEach((s, j) => { const r = s.getBoundingClientRect(); if (r.right > d.clientWidth + 1) bad.push(j + 1); });
          return {x: d.scrollWidth - d.clientWidth, bad}; }""")
        check(f"read-fit:{n}:{w}", o["x"] <= 1 and not o["bad"] and not errs, f"{o} {errs[:2]}", measure=len(o["bad"]))
        ctx.close()


def selftest():
    """The test's own test: a copy of the folder with broken things in it must fail the static checks."""
    import shutil
    global EX, passed, failed, xfailed
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="esitykset-self-")) / "esitykset"; shutil.copytree(EX, tmp)
    f = tmp / "flare.html"; t = f.read_text()
    f.write_text(t.replace("</body>", '<img src="missing-picture.png"><img src="x.png" alt="x"><script src="https://cdn.example/a.js"></script><l-t lang="fi">a</l-t></body>', 1))
    old, EX = EX, tmp
    passed = failed = xfailed = 0; failures.clear()
    try: static(["flare"])
    finally: EX = old
    names = " ".join(failures)
    ok = all(k in names for k in ("ref:missing-picture.png", "no-network-load", "img-alt", "l-t-pairs"))
    print("selftest:", "the four planted faults were found" if ok else f"NOT found: {failures}")
    sys.exit(0 if ok else 1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); ap.add_argument("--wide", action="store_true"); ap.add_argument("--update-baseline", action="store_true"); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--update-known", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest()
    names = [n for n in decks() if not a.only or n == a.only]
    if not names: sys.exit(f"no presentation to test ({'unknown --only ' + a.only if a.only else 'esitykset/ holds none'})")
    static(names)
    srv, base = serve()
    widths = [(1280, 720), (390, 844), (1920, 1080)]     # 1920 always: the overlap check is for both wide sizes
    browser(names, base, widths, update=a.update_baseline, update_known=a.update_known)
    srv.shutdown()
    if not a.only:
        for k in sorted(set(KNOWN) - seen): failures.append(f"{k}: in KNOWN but never checked (a stale line)"); globals()["failed"] += 1
    for f in failures: print("FAIL", f)
    print(f"{passed} passed, {failed} failed, {xfailed} known defects (KNOWN) still failing")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
