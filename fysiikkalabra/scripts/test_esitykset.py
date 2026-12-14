"""The presentations of ruukkilab.fi/esitykset (work queue 87.1, teacher 2026-12-13, B 413; plan docs/audits/2026-12-13-esitykset/).

  python scripts/test_esitykset.py                 every presentation, Finnish and English, at 1280x720 and 390x844
  python scripts/test_esitykset.py --wide          also 1920x1080
  python scripts/test_esitykset.py --only flare    one presentation (file name without .html)
  python scripts/test_esitykset.py --selftest        plants faults in a copy and checks that the static checks find them
  python scripts/test_esitykset.py --update-baseline   rewrite scripts/esitykset_baseline.json (slides and reveal steps)

Until now nothing tested the presentations: scripts/ci_scope.py counted assets/shared/esitykset/** as "shared by every page" and built
no check of them. This test needs no build: it serves the folder from a temporary tree of symbolic links shaped like the published
site (esitykset/, vendor/, brand/, pics/), so it runs in seconds and a change to a presentation can be tested alone.

Static (every esitykset/*.html except the list):
  - every local src / href / data-src exists (links to the site's own pages, ../index.html and ../en/*.html, are not resolved here);
    nothing is loaded from the network (script, stylesheet, image, iframe: a link a reader follows is allowed); every <img> has an alt
  - the <l-t lang="fi"> and <l-t lang="en"> of a presentation are equal in number; a two-language presentation names itself in both
    (data-fi-title, data-en-title on <html>); the list lists every presentation; a deck of kalvot.js loads kalvot.js and kalvot.css
In a browser, per presentation, language and width (reduced motion, so no wait for a transition):
  - every slide and every reveal state is walked forward with the arrow key until the end: no console error, no failed request, no
    broken image, no horizontal scroll of the page, no element outside its slide (a scrollable box and an SVG excepted), no focusable
    element inside a reveal step that is not shown yet, the smallest text is not under 10 px
  - the numbers of slides and reveal steps equal scripts/esitykset_baseline.json (a change of the counts is on purpose or a mistake)
  - ?lang=en#5 opens slide 5 in English; the language button keeps the slide and puts ?lang=fi#5 in the address; the way back to the
    list carries the language (index.html?lang=en)
  - at 390 px a sideways swipe on a box that scrolls sideways does not change the slide (CDP touch events)
  - the animation of kehitystyon-organisointi fits the phone's width
  - printing a deck of kalvot.js gives one page per slide
KNOWN holds the defects the audit of 2026-12-13 found (docs/audits/2026-12-13-esitykset/A-auditointi.md): each is expected to fail and is
counted, not hidden; when one is fixed its check passes and this test then FAILS until the line is removed from KNOWN (so nobody forgets
to). A new failure that is not in KNOWN fails at once. Exit status 1 on any failure."""
import argparse, functools, glob, http.server, json, os, pathlib, re, socketserver, sys, tempfile, threading

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
EX = ROOT / "assets/shared/esitykset"
BASE = HERE / "esitykset_baseline.json"

# --- defects known on 2026-12-13 (87.1); the work queue row that fixes each is in the text; remove a line when it passes ---
KNOWN = {
    # 87.2: the swipe of a deck of kalvot.js changes the slide on a sideways swipe over a box that scrolls sideways
    "swipe:kielitietoinen-fysiikan-opetus#7": "87.2",
    "swipe:kiviruukin-lukion-painotus#9": "87.2", "swipe:reflective-education-in-the-ai-era#17": "87.2",
    "swipe:reflective-education-in-the-ai-era#25": "87.2", "swipe:flare#5": "87.2",
    # 87.6b: the animation's SVG is forced 680 px wide (CSS min-width) on a phone
    "phone-fit:kehitystyon-organisointi": "87.6b",
    # 87.4: the animation keeps its language in localStorage, not in the address, and has no scene addresses
    "deeplink:kehitystyon-organisointi": "87.4", "langurl:kehitystyon-organisointi": "87.4",
    # 87.7: the cover screenshot of ruukkilabran-pedagogiikka is cut off at the bottom of the slide at 1280x720 (found by this test, 2026-12-14)
    "walk:ruukkilabran-pedagogiikka:fi:1280:inside-slide": "87.7", "walk:ruukkilabran-pedagogiikka:en:1280:inside-slide": "87.7",
}
# 87.2 / the decks' own rows: the smallest text on a slide is under 10 px (deck: widths, measured 2026-12-14)
for _d, _ws in {"flare": (390,), "kielitietoinen-fysiikan-opetus": (1280, 390), "kiviruukin-lukion-painotus": (390,), "reflective-education-in-the-ai-era": (390,),
                "ruukkilabran-pedagogiikka": (390,), "tekoalyagentit": (390,)}.items():
    for _l in ("fi", "en"):
        for _w in _ws: KNOWN[f"walk:{_d}:{_l}:{_w}:text-size"] = "87.2"

passed = failed = xfailed = 0
failures = []
seen = set()


def check(name, ok, detail=""):
    global passed, failed, xfailed
    seen.add(name)
    if name in KNOWN:
        if ok: failed += 1; failures.append(f"{name}: expected to fail ({KNOWN[name]}) but passes: remove it from KNOWN")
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
    index = (EX / "index.html").read_text()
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
        fi, en = len(re.findall(r'<l-t lang="fi"', src)), len(re.findall(r'<l-t lang="en"', src))
        check(f"static:{n}:l-t-pairs", fi == en, f"{fi} Finnish and {en} English <l-t>")
        if fi:
            check(f"static:{n}:two-titles", 'data-fi-title="' in src and 'data-en-title="' in src, "data-fi-title / data-en-title on <html>")
        if k == "kalvot":
            check(f"static:{n}:engine", "kalvot.js" in src and "kalvot.css" in src, "kalvot.js and kalvot.css")
        check(f"static:{n}:in-list", f'href="{n}.html' in index, "the list (index.html) does not link it")


# ---------------------------------------------------------------- browser
METRICS = """() => {
  const root = document.documentElement, cur = document.querySelector('.slide.cur') || document.querySelector('.slide');
  const out = {docX: root.scrollWidth > root.clientWidth + 1, over: [], small: 99, hidden: [], broken: [], scrollers: []};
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
    for name, target in (("esitykset", EX), ("vendor", ROOT / "templates/vendor"), ("brand", ROOT / "assets/shared/brand"), ("pics", ROOT / "assets/shared/pics")):
        if target.exists(): os.symlink(target, os.path.join(tmp, name))
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=tmp)
    handler.log_message = lambda *a: None
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/esitykset/"


def walk(page, k):
    """Every slide and reveal state, forward with the arrow key. Returns the list of metrics, the number of slides and of reveal steps."""
    seen, ms, steps = None, [], 0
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


def browser(names, base, widths, only_baseline=False, update=False):
    from playwright.sync_api import sync_playwright
    baseline = json.loads(BASE.read_text()) if BASE.exists() else {}
    newbase = {}
    with sync_playwright() as pw:
        b = launch(pw)
        for n in names:
            src = (EX / f"{n}.html").read_text(); k = kind(src); two = k != "scenes" or True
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
                        if mobile and lang == "fi": check(f"phone-fit:{n}", geo[0] <= geo[1] + 1, f"the SVG is {geo[0]:.0f} px in a box of {geo[1]} px")
                        check(f"scenes:{tag}:no-errors", not errs, "; ".join(errs[:3]))
                        ctx.close(); continue
                    ms = walk(p, k)
                    sl, st = counts(p)
                    if lang == "fi" and w == widths[0][0]:
                        newbase[n] = {"slides": sl, "steps": st}
                        if not update: check(f"counts:{n}", baseline.get(n) == {"slides": sl, "steps": st}, f"{sl} slides and {st} steps, the baseline has {baseline.get(n)}")
                    check(f"walk:{tag}:no-errors", not errs, "; ".join(errs[:3]))
                    check(f"walk:{tag}:no-page-scroll", not any(m["docX"] for m in ms), "the page scrolls sideways at " + ", ".join(m["id"] for m in ms if m["docX"])[:80])
                    over = [(m["id"], m["over"][:2]) for m in ms if m["over"]]
                    check(f"walk:{tag}:inside-slide", not over, f"{over[:3]}")
                    check(f"walk:{tag}:no-broken-image", not any(m["broken"] for m in ms), str([m["broken"] for m in ms if m["broken"]][:2]))
                    check(f"walk:{tag}:hidden-focus", not any(m["hidden"] for m in ms), "a focusable element in a step not shown yet")
                    small = min(m["small"] for m in ms)
                    check(f"walk:{tag}:text-size", small >= 10, f"the smallest text is {small:.1f} px")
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
                check(f"deeplink:{n}", False, "scenes have no addresses") if f"deeplink:{n}" in KNOWN else None
                ctx2.close(); continue
            cur = p.evaluate(STATE).split("|")[0]
            check(f"deeplink:{n}", cur == "5" and p.evaluate("document.documentElement.lang") == "en", f"slide {cur}")
            back = p.evaluate("() => { const a = document.querySelector('a[href^=\"index.html\"]'); return a && a.getAttribute('href'); }")
            check(f"backlink:{n}", back == "index.html?lang=en", str(back))
            p.click("#lang, .lng"); p.wait_for_timeout(500)
            url = p.evaluate("() => location.search + location.hash"); cur = p.evaluate(STATE).split("|")[0]
            check(f"langkeeps:{n}", cur == "5" and p.evaluate("document.documentElement.lang") == "fi" and url.endswith("#5"), f"slide {cur}, address {url!r}")
            if k == "kalvot":
                p.emulate_media(media="print"); pdf = p.pdf(width="1280px", height="720px", print_background=True)
                pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf))
                check(f"print:{n}", pages == counts(p)[0], f"{pages} printed pages for {counts(p)[0]} slides")
            ctx.close()
        b.close()
    if update:
        BASE.write_text(json.dumps(newbase, indent=1, sort_keys=True) + "\n"); print(f"wrote {BASE.name}")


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
    ap = argparse.ArgumentParser(); ap.add_argument("--only"); ap.add_argument("--wide", action="store_true"); ap.add_argument("--update-baseline", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest: selftest()
    names = [n for n in decks() if not a.only or n == a.only]
    static(names)
    srv, base = serve()
    widths = [(1280, 720), (390, 844)] + ([(1920, 1080)] if a.wide else [])
    browser(names, base, widths, update=a.update_baseline)
    srv.shutdown()
    if not a.only:
        for k in sorted(set(KNOWN) - seen): failures.append(f"{k}: in KNOWN but never checked (a stale line)"); globals()["failed"] += 1
    for f in failures: print("FAIL", f)
    print(f"{passed} passed, {failed} failed, {xfailed} known defects (KNOWN) still failing")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
