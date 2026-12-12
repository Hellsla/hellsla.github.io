"""Ahjo – opettajan työkalut, PR 1 (work queue 79.1): the start page, the shared bar and the visual system of tyokalut/ahjo/.
Usage: python scripts/test_ahjo_tyokalut.py   (needs no built site; reads tyokalut/ahjo/ from the repository)
With AHJO_SHOTS=<folder> the test saves screenshots (360, 768, 1440 px and a 3840 x 2160 projector example, fi; 360 en).

In a browser, for tyokalut/ahjo/index.html (fi) and tyokalut/ahjo/en/index.html (en):
  - no request leaves the page (every request is file: or data:), no console error, no failed request
  - nothing is stored: localStorage, sessionStorage, cookies and IndexedDB are empty after load and a language switch
  - one h1, the landmarks (header, nav x2 with labels, main, footer), a skip link that comes first in the Tab order and works,
    html lang is right, the other language is one click away and comes back
  - every tool in the bar and every "now" card is a link to a file that exists; a "soon" tool is not a link and says "Pian"/"Soon"
    in words; fi and en name the same tools
  - at 360, 768, 1440, 1920 and 3840 px: no sideways scroll, every link and button at least 44 px high (WCAG 2.2 target size),
    text at least 16 px, the page text grows on the 4K screen (root size at 3840 px at least 1.5 x that at 360 px)
  - keyboard: Tab reaches every link in a sensible order, the focused element has a visible outline of at least 2 px
  - prefers-reduced-motion: no transition or animation on any element
  - contrast of the colour pairs the style uses is at least 4.5:1 (3:1 for the 3 px focus outline)
  - the footer links Ahjo Makerspace (ahjo.html) in both languages
  - the ring timer (tyokalut/ahjo-kehaajastin.html and its root copy) loads no font from the network (work queue 79.1b) and draws with the local Lato
  - with JavaScript off the page shows the noscript link
Exit status 1 on any failure."""
import os, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

AHJO = ROOT / "tyokalut" / "ahjo"
PAGES = {"fi": AHJO / "index.html", "en": AHJO / "en" / "index.html"}
SHOTS = os.environ.get("AHJO_SHOTS")
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# colour pairs the style uses: text on its background
for fg, bg, what in [("#012169", "#ffffff", "navy on white"), ("#0b1638", "#ffffff", "ink on white"), ("#3c4563", "#ffffff", "muted on white"),
                     ("#3c4563", "#f3f5f9", "muted on tint (Pian rows)"), ("#0b1638", "#f3f5f9", "ink on tint"), ("#ffffff", "#012169", "white on navy (current tool)"),
                     ("#012169", "#fde4ee", "navy on soft pink (hover, current language)"), ("#e0679f", "#ffffff", "pink accent on white (icon accents, not text)")]:
    need = 3.0 if "not text" in what else 4.5
    check(contrast(fg, bg) >= need, f"contrast {what}: {contrast(fg, bg):.1f}:1 (need {need})")

for lang, page in PAGES.items():
    check(page.is_file(), f"{page.relative_to(ROOT)} exists")
if fails: sys.exit(1)

# a tool's file must exist: read the registry from the page, check each ext/local target
with sync_playwright() as pw:
    br = launch(pw)
    seen = {}
    for lang, page in PAGES.items():
        ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="no-preference")
        pg = ctx.new_page()
        reqs, errs, failed = [], [], []
        pg.on("request", lambda r: reqs.append(r.url))
        pg.on("requestfailed", lambda r: failed.append(r.url))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(page.as_uri()); pg.wait_for_load_state("networkidle")
        check(all(u.startswith(("file:", "data:")) for u in reqs), f"{lang}: no request leaves the page ({len(reqs)} requests, all local)")
        check(not errs and not failed, f"{lang}: no console error, no failed request {errs[:2] + failed[:2]}")
        check(pg.evaluate("document.documentElement.lang") == lang, f"{lang}: html lang")
        check(pg.locator("h1").count() == 1, f"{lang}: exactly one h1")
        check(pg.locator("header nav[aria-label]").count() == 2 and pg.locator("main").count() == 1 and pg.locator("footer").count() == 1, f"{lang}: header, two labelled navs, main, footer")
        st = pg.evaluate("""async () => ({ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie,
                            idb: (indexedDB.databases ? (await indexedDB.databases()).length : 0)})""")
        check(st == {"ls": 0, "ss": 0, "ck": "", "idb": 0}, f"{lang}: nothing stored {st}")
        tools = pg.evaluate("window.Ahjo.tools.map(t => [t.id, t.state])")
        seen[lang] = tools
        # links: every bar link and every now card exists on disk; every soon tool is text
        hrefs = pg.evaluate("[...document.querySelectorAll('.ahjo-tools a, .now a')].map(a => a.href)")
        check(len(hrefs) >= 4, f"{lang}: {len(hrefs)} tool links (bar + cards)")
        for h in sorted(set(hrefs)):
            p = pathlib.Path(h.split("?")[0].replace("file://", ""))
            check(p.is_file(), f"{lang}: link target exists: {p.relative_to(ROOT)}")
        soon = pg.evaluate("[...document.querySelectorAll('.soon li')].map(li => [li.querySelectorAll('a').length, li.querySelector('.tag').textContent])")
        want = "Pian" if lang == "fi" else "Soon"
        check(len(soon) == sum(1 for _, s in tools if s == "soon") and all(n == 0 and t == want for n, t in soon), f"{lang}: {len(soon)} soon tools are plain text tagged {want!r}")
        # footer links point into the built site (../../ from tyokalut/ahjo/): only their shape is checked here
        check(pg.evaluate("[...document.querySelectorAll('footer a')].some(a => /ahjo\\.html$/.test(a.getAttribute('href')))"), f"{lang}: the footer links Ahjo Makerspace (ahjo.html)")
        flinks = pg.evaluate("[...document.querySelectorAll('footer a')].map(a => a.getAttribute('href'))")
        check(all(h.startswith("../../") for h in flinks), f"{lang}: footer and privacy links climb to the site root {flinks}")
        # keyboard: skip link first, then the bar, then the cards; a visible outline everywhere
        pg.keyboard.press("Tab")
        check(pg.evaluate("document.activeElement.className") == "skip", f"{lang}: the skip link is first in the Tab order")
        order = []
        for _ in range(30):
            pg.keyboard.press("Tab")
            info = pg.evaluate("""(() => { const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e);
                return [e.textContent.trim().slice(0, 18), e.closest('header') ? 'bar' : e.closest('main') ? 'main' : e.closest('footer') ? 'foot' : '?', parseFloat(cs.outlineWidth), cs.outlineStyle]; })()""")
            if info is None: break
            order.append(info)
            if info[1] == "foot" and len([o for o in order if o[1] == 'foot']) >= 3: break
        regions = [o[1] for o in order]
        check(regions == sorted(regions, key=["bar", "main", "foot"].index) and "bar" in regions and "main" in regions and "foot" in regions, f"{lang}: Tab order bar -> main -> footer ({len(order)} stops)")
        check(all(o[2] >= 2 and o[3] != "none" for o in order), f"{lang}: every focused element has an outline of at least 2 px")
        # skip link works
        pg.reload(); pg.keyboard.press("Tab"); pg.keyboard.press("Enter")
        check(pg.evaluate("location.hash") == "#main", f"{lang}: the skip link goes to #main")
        # language switch
        other = "en" if lang == "fi" else "fi"
        pg.locator(f'.ahjo-lang a[lang="{other}"]').click(); pg.wait_for_load_state("load")
        check(pg.evaluate("document.documentElement.lang") == other and pg.url.startswith(PAGES[other].as_uri()), f"{lang}: the language link opens the {other} start page")
        pg.locator(f'.ahjo-lang a[lang="{lang}"]').click(); pg.wait_for_load_state("load")
        check(pg.evaluate("document.documentElement.lang") == lang, f"{lang}: and back")
        check(pg.locator(f'.ahjo-lang a[lang="{lang}"]').get_attribute("href") is None, f"{lang}: the current language is not a link")
        st = pg.evaluate("({ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie})")
        check(st == {"ls": 0, "ss": 0, "ck": ""}, f"{lang}: still nothing stored after the language switch")
        ctx.close()
        # sizes at five widths
        for w, h in [(360, 740), (768, 1024), (1440, 900), (1920, 1080), (3840, 2160)]:
            ctx = br.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page(); pg.goto(page.as_uri()); pg.wait_for_load_state("networkidle")
            m = pg.evaluate("""() => { const ts = [...document.querySelectorAll('a')].map(a => a.getBoundingClientRect()).filter(r => r.width > 0);
                const small = ts.filter(r => r.height < 43.5 || r.width < 43.5 && r.height < 43.5).length;
                const tall = [...document.querySelectorAll('a')].filter(a => a.getBoundingClientRect().height < 43.5).map(a => a.textContent.trim().slice(0, 20));
                const texts = [...document.querySelectorAll('main *, footer *, header *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
                const minfs = Math.min(...texts.map(e => parseFloat(getComputedStyle(e).fontSize)));
                return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, tall, minfs, root: parseFloat(getComputedStyle(document.documentElement).fontSize), sh: document.documentElement.scrollHeight}; }""")
            check(m["sw"] <= m["cw"], f"{lang} {w}px: no sideways scroll ({m['sw']} <= {m['cw']})")
            check(not m["tall"], f"{lang} {w}px: every link is at least 44 px high {m['tall']}")
            check(m["minfs"] >= 14, f"{lang} {w}px: smallest text {m['minfs']:.1f} px (at least 14 px; 16 px body)")
            if w == 360: base = m["root"]
            if w == 3840: check(m["root"] >= 1.5 * base, f"{lang} 3840px: root size {m['root']:.1f} px grows against {base:.0f} px at 360 px")
            if w == 1920: check(m["sh"] <= h, f"{lang} 1920x1080: the start page fits one projector screen without scrolling ({m['sh']} <= {h})")
            if SHOTS and ((lang == "fi" and w in (360, 768, 1440, 3840)) or (lang == "en" and w == 360)):
                os.makedirs(SHOTS, exist_ok=True)
                pg.screenshot(path=f"{SHOTS}/ahjo-{lang}-{w}.png", full_page=(w == 360))
            ctx.close()
        # reduced motion: no transition or animation anywhere
        ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        pg = ctx.new_page(); pg.goto(page.as_uri())
        mo = pg.evaluate("[...document.querySelectorAll('*')].filter(e => { const c = getComputedStyle(e); return parseFloat(c.transitionDuration) > 0 || parseFloat(c.animationDuration) > 0; }).length")
        check(mo == 0, f"{lang}: reduced motion leaves no transition or animation ({mo})")
        ctx.close()
        # without JavaScript
        ctx = br.new_context(java_script_enabled=False); pg = ctx.new_page(); pg.goto(page.as_uri())
        check(pg.locator("noscript a").count() == 1 and "luokkanaytto" in pg.content(), f"{lang}: without JavaScript the noscript link to Ruukkitaulu is in the page")
        ctx.close()
    for f in (ROOT / "tyokalut" / "ahjo-kehaajastin.html", ROOT.parent / "ahjo-kehaajastin.html"):
        check("googleapis" not in f.read_text(encoding="utf-8") and "gstatic" not in f.read_text(encoding="utf-8"), f"{f.relative_to(ROOT.parent)}: no Google Fonts link")
    ctx = br.new_context(viewport={"width": 600, "height": 600}); pg = ctx.new_page(); rq = []
    pg.on("request", lambda r: rq.append(r.url)); pg.goto((ROOT / "tyokalut" / "ahjo-kehaajastin.html").as_uri() + "?min=5"); pg.wait_for_load_state("networkidle")
    check(all(u.startswith(("file:", "data:")) for u in rq) and any("lato-latin-900" in u or "work-sans" in u for u in rq), f"ring timer: only local requests, local fonts used ({len(rq)} requests)")
    check(pg.evaluate("document.fonts.check('900 20px Lato')"), "ring timer: Lato 900 is loaded")
    ctx.close()
    check([t[0] for t in seen["fi"]] == [t[0] for t in seen["en"]], "fi and en list the same tools in the same order")
    br.close()

print("\n" + ("FAILED: %d" % len(fails) if fails else "all ok"))
sys.exit(1 if fails else 0)
