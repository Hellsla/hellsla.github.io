"""The search interface (work queue 86.2 and 86.3): haku.html, the front page's field and shortcuts, the header's link and
the `/` key, in a browser on the built site.

  python scripts/test_haku_ui.py [site]

Served over http (the index is fetched). Per language (fi, en, fi-easy): the field and the shortcuts on the front
page and on haku.html; the index is not fetched before the field is used and fetched once; "paine"/"pressure" puts the
chapter first with its actions, each a link to a stage the page has; arrows, Enter and Esc by keyboard; a tap on a phone;
`/` goes to the field (a lesson page: to haku.html) and is an ordinary character inside a field; widths 320-1920 with no
sideways scroll, targets at least 44 px and the header on one row; nothing is stored, the query is not put in the
address, every request is to the site itself, no console errors; a fetch that fails says so."""
import functools, http.server, json, pathlib, sys, threading
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SITE = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")

fails = 0
def check(name, ok, detail=""):
    global fails
    if not ok: print(f"FAIL {name}: {detail}"); fails += 1


try:
    from playwright.sync_api import sync_playwright
    from _browser import launch
except ImportError:
    print("(no playwright: skipped)"); sys.exit(0)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_address[1]}/"

LANGS = {"fi": ("", "paine", "Ei tuloksia", ["Simulaatiot", "YO-kertaus"]),
         "en": ("en/", "pressure", "No results", None),
         "fi-easy": ("fi-easy/", "paine", "Mitään ei löytynyt", None)}
KE = {"fi": "Kemia", "en": "Chemistry", "fi-easy": "Kemia"}
ROWS = "#haku-r [role=row]"
ACTIVE = "(() => { const i = document.querySelector('#haku-q').getAttribute('aria-activedescendant'); const c = i && document.getElementById(i); return c ? c.querySelector('a').getAttribute('href') : null; })()"
SMALL = ("[...document.querySelectorAll('.haku input, .haku a, .shortcuts a, a.nav-search')].filter(e => e.offsetParent)"
         ".filter(e => { const r = e.getBoundingClientRect(); return r.height < 43.5 || r.width < 43.5; }).map(e => e.outerHTML.slice(0, 80))")
ONE_ROW = ("(() => { const v = [...document.querySelector('header.top').querySelectorAll('.brand, nav > *')].filter(e => e.getBoundingClientRect().width > 0)"
           ".map(e => e.getBoundingClientRect()); return Math.max(...v.map(r => r.top)) < Math.min(...v.map(r => r.bottom)); })()")
WIDE = "document.documentElement.scrollWidth > innerWidth"


def watch(page, log):
    page.on("console", lambda m: log["console"].append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: log["console"].append(str(e)))
    page.on("request", lambda r: log["requests"].append(r.url))


with sync_playwright() as pw:
    b = launch(pw)
    for lang, (pre, q, none, names) in LANGS.items():
        log = {"console": [], "requests": []}
        ctx = b.new_context(viewport={"width": 1366, "height": 768})
        pg = ctx.new_page(); watch(pg, log)
        for name in ("index.html", "haku.html"):
            pg.goto(BASE + pre + name); pg.wait_for_load_state("networkidle")
            check(f"{lang} {name}: the field shows", pg.is_visible("#haku-q"))
            hrefs = pg.eval_on_selector_all(".shortcuts a", "as => as.map(a => a.getAttribute('href'))")
            ke = [("ke/index.html", KE[lang])] if name == "index.html" else []   # Kemia only on the front page (work queue 121.5, B 1153)
            check(f"{lang} {name}: the shortcuts exist (Kaavat and Käsitetakomo are in the menu, teacher 2026-12-23)", len(hrefs) == 2 + len(ke) and hrefs[2:] == [h for h, _ in ke] and all((SITE / pre / h).is_file() for h in hrefs), hrefs)
            if names: check(f"{lang} {name}: the shortcuts' names", pg.eval_on_selector_all(".shortcuts a", "as => as.map(a => a.textContent)") == names + [n for _, n in ke])
            check(f"{lang} {name}: the chemistry link's name", pg.eval_on_selector_all(".shortcuts a", "as => as.map(a => a.textContent)")[2:] == [n for _, n in ke])
        log["requests"].clear()
        pg.goto(BASE + pre + "index.html"); pg.wait_for_load_state("networkidle")
        check(f"{lang}: the index is not fetched before the field is used", not [u for u in log["requests"] if u.endswith(".json") and "/haku/" in u])
        before = pg.evaluate("JSON.stringify(localStorage)")
        url = pg.url
        pg.click("#haku-q"); pg.keyboard.type(q); pg.wait_for_selector(ROWS)
        check(f"{lang}: the index is fetched once", len([u for u in log["requests"] if "/haku/" in u and u.endswith(".json")]) == 1, log["requests"])
        first = pg.eval_on_selector(ROWS, "r => [...r.querySelectorAll('a')].map(a => a.getAttribute('href'))")
        check(f"{lang}: the chapter is first with its four actions", first == ["fy3-4.html", "fy3-4.html#tutki", "fy3-4.html#selita", "fy3-4.html#sovella", "fy3-4.html#exercises"], first)
        check(f"{lang}: the field says it is open", pg.get_attribute("#haku-q", "aria-expanded") == "true")
        check(f"{lang}: a count is announced", any(c.isdigit() for c in pg.inner_text(".haku [role=status]")), pg.inner_text(".haku [role=status]"))
        missing = [h for h in pg.eval_on_selector_all(ROWS + " a", "as => as.map(a => a.getAttribute('href'))") if not (SITE / pre / h.split("#")[0]).resolve().is_file()]
        check(f"{lang}: every result leads to a page", not missing, missing[:5])
        pg.keyboard.press("ArrowDown"); check(f"{lang}: ArrowDown selects the first result", pg.evaluate(ACTIVE) == "fy3-4.html", pg.evaluate(ACTIVE))
        pg.keyboard.press("ArrowRight"); check(f"{lang}: ArrowRight goes to its first action", pg.evaluate(ACTIVE) == "fy3-4.html#tutki", pg.evaluate(ACTIVE))
        pg.keyboard.press("ArrowLeft"); pg.keyboard.press("ArrowUp"); check(f"{lang}: ArrowUp from the first result goes back to the field", pg.evaluate(ACTIVE) is None)
        pg.keyboard.press("Escape"); check(f"{lang}: Esc closes the results", not pg.is_visible(ROWS) and pg.input_value("#haku-q") == q and pg.get_attribute("#haku-q", "aria-expanded") == "false")
        pg.keyboard.press("Escape"); check(f"{lang}: a second Esc empties the field", pg.input_value("#haku-q") == "")
        pg.keyboard.type("a/b"); check(f"{lang}: / is a character inside the field", pg.input_value("#haku-q") == "a/b")
        pg.fill("#haku-q", "qqqqqqq"); pg.wait_for_timeout(50)
        check(f"{lang}: nothing found says so", pg.is_visible(".haku-none") and pg.inner_text(".haku-none") == none, pg.inner_text(".haku"))
        check(f"{lang}: the address holds no query and nothing is stored", pg.url == url and pg.evaluate("JSON.stringify(localStorage)") == before and not pg.context.cookies())
        pg.evaluate("document.activeElement.blur(); scrollTo(0, 0)"); pg.keyboard.press("/")
        check(f"{lang}: / goes to the field", pg.evaluate("document.activeElement.id") == "haku-q")
        pg.fill("#haku-q", q); pg.wait_for_selector(ROWS); pg.keyboard.press("Enter"); pg.wait_for_url("**/fy3-4.html")
        check(f"{lang}: Enter opens the first result", pg.url.endswith(pre + "fy3-4.html"), pg.url)
        pg.wait_for_load_state("load"); pg.keyboard.press("/"); pg.wait_for_url("**/haku.html")
        check(f"{lang}: / on a lesson page opens the search page", pg.url.endswith(pre + "haku.html"), pg.url)
        pg.wait_for_function("document.activeElement.id === 'haku-q'")
        pg.keyboard.type(q); pg.wait_for_selector(ROWS)
        pg.keyboard.press("ArrowDown"); pg.keyboard.press("ArrowRight"); pg.keyboard.press("ArrowRight"); pg.keyboard.press("Enter"); pg.wait_for_url("**/fy3-4.html#selita")
        check(f"{lang}: Enter opens the chosen action", pg.url.endswith("fy3-4.html#selita"), pg.url)
        pg.goto(BASE + pre + "index.html"); pg.click("a.nav-search"); pg.wait_for_url("**/haku.html")
        check(f"{lang}: the header's link opens the search page", pg.url.endswith(pre + "haku.html"), pg.url)
        outside = [u for u in log["requests"] if not u.startswith(BASE) and not u.startswith("data:")]
        check(f"{lang}: every request is to the site", not outside, outside[:3])
        check(f"{lang}: no console errors", not log["console"], log["console"][:3])
        ctx.close()

        for w, h in ((320, 568), (360, 800), (390, 844), (430, 932), (768, 1024), (1366, 768), (1920, 1080)):
            ctx = b.new_context(viewport={"width": w, "height": h}, has_touch=w < 800, is_mobile=w < 800)
            pg = ctx.new_page()
            for name in ("index.html", "haku.html"):
                pg.goto(BASE + pre + name); pg.wait_for_load_state("networkidle")
                check(f"{lang} {name} {w}: header on one row", (w < 360 or pg.evaluate(ONE_ROW)) and not pg.evaluate(WIDE))   # at 320 px the longer languages wrap the header, with or without the search
                check(f"{lang} {name} {w}: the magnifier is in the header and Haku is no row of the menu (menu plan 2026-12-23)", pg.is_visible("a.nav-search") and not pg.query_selector(".nav-list a[href$='haku.html']"))
                pg.fill("#haku-q", q); pg.wait_for_selector(ROWS)
                check(f"{lang} {name} {w}: no sideways scroll with results", not pg.evaluate(WIDE), pg.evaluate("document.documentElement.scrollWidth"))
                small = pg.evaluate(SMALL)
                check(f"{lang} {name} {w}: targets at least 44 px", not small, small[:3])
            if w == 390:
                pg.locator(ROWS + " a").first.tap(); pg.wait_for_url("**/fy3-4.html")
                check(f"{lang}: a tap opens the result", pg.url.endswith("fy3-4.html"), pg.url)
            ctx.close()

    # a fetch that fails says so, and the field still works on the next try
    ctx = b.new_context(service_workers="block"); pg = ctx.new_page()   # the worker would fetch past the route
    pg.route("**/haku/fi.json*", lambda r: r.abort())
    pg.goto(BASE + "haku.html"); pg.fill("#haku-q", "paine"); pg.wait_for_selector(".haku-none")
    check("a fetch that fails says so", pg.inner_text(".haku-none") == "Haku ei latautunut.", pg.inner_text(".haku"))
    pg.unroute("**/haku/fi.json*"); pg.fill("#haku-q", "paineen"); pg.wait_for_selector(ROWS)
    check("and the next try loads it", pg.locator(ROWS).count() > 0)
    b.close()
srv.shutdown()
print("FAILED" if fails else "ok: haku ui")
sys.exit(1 if fails else 0)
