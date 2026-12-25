"""The shared parts of the simulations (work queue 111.5, B 1034), on small made pages: no site build, a few seconds.

  python scripts/test_sim_yhteiset.py

A) simulaatiot.html (scripts/simulaatiogalleria.py with templates/invfilter.js): the search and the two selects, the empty
   result, no script, a phone.
B) the CSV of an experiment without an `export` key (templates/inquiry.js 3c'), in Finnish and English.
C) the demo mode of the enlarged simulation (templates/sim-embed.js): keys, hidden readings, the ?demo link.
D) one state everywhere: what the simulation holds (simState), the measurement table and the CSV say the same. A graph drawn
   by a sim.js on its canvas is not readable here; that belongs to the course's own tests."""
import json, pathlib, sys, tempfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
import courses, i18n, inquiry, simulaatiogalleria as G
from courses import ROOT

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


def uri(rel): return (ROOT / rel).as_uri()


HEAD = ('<!doctype html><html lang="fi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<link rel="stylesheet" href="{uri("templates/vendor/katex/katex.min.css")}"><link rel="stylesheet" href="{uri("templates/site.css")}">')

SKETCH = r"""
let h, running = false;
new p5((p) => {
  p.setup = () => {
    const root = document.getElementById('sim-root');
    p.createCanvas(600, 400).parent(root);
    const c = p.createDiv().class('controls').parent(root);
    const go = p.createButton('go').parent(c); go.elt.addEventListener('click', () => { running = !running; });
    h = p.createSlider(0, 10, 0, 0.5).parent(c);
    p.createDiv().class('readout').parent(root);
    window.defineSimAdapter({ params: { h: { input: h.elt, unit: 'm' } }, reset: () => { h.value(0); running = false; }, step: () => p.redraw() });
  };
  p.draw = () => {
    p.background(255);
    const v = Number(h.value()), P = 101.3 + 9.81 * v;
    p.text('$P = ' + P.toFixed(1).replace('.', '{,}') + '\\,\\text{kPa}$', 20, 40);
    p.text('$5$', 20, 80);
    document.querySelector('.readout').textContent = 'P = ' + P.toFixed(1);
    window.simState = { h: v, P, running };
  };
});
"""

ACTIVITY = {"id": "exp-1", "intro": "x", "initial": {"h": 0}, "locked": [], "vary": "h", "units": {"h": "m"}, "names": {"h": "syvyys $h$"}, "vary_decimals": 1,
            "measure": [{"key": "P", "label": "$P$ (kPa)", "decimals": 1}], "min": 2}


def lesson_page(lang, d):
    T = i18n.T(lang)
    saved, inquiry.T = inquiry.T, T
    try: experiment = inquiry.experiment_html(ACTIVITY, lambda t: f"<p>{t}</p>", "fy3-4")
    finally: inquiry.T = saved
    strings = json.loads((ROOT / f"lang/{lang}.json").read_text(encoding="utf-8"))
    f = pathlib.Path(d) / f"fy3-4-{lang}.html"
    f.write_text(HEAD + '<main class="reading lesson"><section class="activity" id="exp-1">'
                 '<section id="sim" class="sim-card"><h3>Simulaatio</h3><div id="sim-root"></div></section>' + experiment + "</section>"
                 '<section id="tutki"><details class="opt" data-type="explain"><summary>x</summary></details></section></main>'
                 + '<script id="fl-strings" type="application/json">' + json.dumps({"js": strings["js"], "format": strings["format"]}, ensure_ascii=False) + "</script>"
                 + "".join(f'<script src="{uri(s)}"></script>' for s in ("templates/vendor/katex/katex.min.js", "templates/vendor/katex/contrib/auto-render.min.js",
                                                                       "templates/vendor/p5.min.js", "templates/sim-embed.js"))
                 + f"<script>{SKETCH}</script>" + f'<script src="{uri("templates/inquiry.js")}"></script>', encoding="utf-8")
    return f


def gallery_page(d):
    T = i18n.T("fi")
    cur = courses.curriculum()
    modules = [(c, m) for c, m in cur.items() if not c.startswith("_")]
    lessons = courses.lessons()
    built = {f.name for f in lessons}
    mods = G.collect(modules, built, G.sim_ids(lessons))
    f = pathlib.Path(d) / "simulaatiot.html"
    body = G.body(T, mods).replace('src="invfilter.js"', f'src="{uri("templates/invfilter.js")}"')
    f.write_text(HEAD + f'<main class="reading kaava-page sim-page">{body}</main>', encoding="utf-8")
    return f, mods


with sync_playwright() as pw, tempfile.TemporaryDirectory() as d:
    b = launch(pw)

    # A) the library
    page, mods = gallery_page(d)
    total = sum(len(m["tiles"]) for m in mods)
    pg = b.new_page(viewport={"width": 360, "height": 800}); errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(page.as_uri())
    shown = lambda: pg.locator("li.bank-item:visible").count()
    check("library: the form shows with a script and every tile with it", pg.locator("#bank-filter").is_visible() and shown() == total, f"{shown()}/{total}")
    check("library: no horizontal scroll at 360 px", pg.evaluate("document.documentElement.scrollWidth") <= 360)
    pg.fill("#bank-q", "paine")
    n = shown()
    check("library: a concept finds some tiles, not all, and the count says how many", 0 < n < total and f"{n}/{total}" in pg.inner_text("#bank-count"), pg.inner_text("#bank-count"))
    jumps = pg.eval_on_selector_all(".kaava-nav li:not([hidden]) a", "a => a.map((x) => x.getAttribute('href').slice(1))")
    found = pg.eval_on_selector_all("section.sim-moduuli:not([hidden])", "s => s.map((x) => x.id)")
    check("library: the module links are those of the modules with a match (B 1035)", jumps == found and 0 < len(found) < len(mods), f"{jumps} {found}")
    pg.fill("#bank-q", "qqqzzz")
    check("library: an empty result is said, and no module heading is left", pg.locator("#bank-none").is_visible() and shown() == 0 and pg.locator("section.sim-moduuli:visible").count() == 0)
    pg.click(".bank-reset"); pg.wait_for_function(f"document.querySelectorAll('li.bank-item:not([hidden])').length === {total}")
    pg.select_option("#bank-module", "FY5")
    fy5 = next(len(m["tiles"]) for m in mods if m["code"] == "FY5")
    check("library: the module filter shows that module only", shown() == fy5 and pg.locator("section.sim-moduuli:visible").count() == 1)
    theme = pg.locator('#bank-theme optgroup[label="FY5"] option').first.get_attribute("value")
    pg.select_option("#bank-theme", theme)
    check("library: the topic filter narrows inside the module", 0 < shown() < fy5, str(shown()))
    hrefs = pg.eval_on_selector_all("li.bank-item a", "a => a.map((x) => x.getAttribute('href'))")
    check("library: every tile still links to its chapter's #tutki", len(hrefs) == total and all(h.endswith("#tutki") for h in hrefs))
    pg.focus("#bank-q"); pg.keyboard.press("Tab")
    check("library: the keyboard goes from the search to the module select", pg.evaluate("document.activeElement.id") == "bank-module")
    check("library: no script error", not errors, str(errors))
    nojs = b.new_context(java_script_enabled=False).new_page(); nojs.goto(page.as_uri())
    check("library: without scripts every tile shows and no form", nojs.locator("li.bank-item:visible").count() == total and not nojs.locator("#bank-filter").is_visible())
    check("library: synonyms add their search word", "vauhti" in G.search_words("fi", "fy1-1", ["nopeus"]))

    # B, D) the CSV and one state everywhere
    for lang, sep, dec in (("fi", ";", ","), ("en", ",", ".")):
        ctx = b.new_context(accept_downloads=True, viewport={"width": 1280, "height": 800}); pg = ctx.new_page(); errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(lesson_page(lang, d).as_uri()); pg.wait_for_function("window.simAdapter && window.simState", timeout=8000)
        ex = pg.locator(".experiment")
        check(f"{lang} CSV: the button is disabled before the first measurement", ex.locator(".exp-export").is_disabled())
        ex.locator(".exp-start").click()
        states = []
        for v in (2, 4.5):
            pg.evaluate(f"window.simAdapter.set({{ h: {v} }})"); pg.wait_for_timeout(60)
            states.append(pg.evaluate("window.simState")); ex.locator(".exp-record").click()
        with pg.expect_download() as dl: ex.locator(".exp-export").click()
        text = pathlib.Path(dl.value.path()).read_bytes().decode("utf-8")
        lines = text.lstrip("\ufeff").split("\r\n")
        check(f"{lang} CSV: a BOM and a first row that says the data come from a simulation", text.startswith("\ufeff") and ("simula" in lines[0].lower()), lines[0])
        head = pg.eval_on_selector_all(".exp-table thead th", "t => t.map((x) => x.dataset.plain)")
        check(f"{lang} CSV: the headings are the table's, with quantity and unit", lines[1].split(sep) == head and "(m)" in head[0], lines[1])
        cells = pg.eval_on_selector_all(".exp-table tbody tr", "r => r.map((t) => [...t.children].map((c) => c.dataset.value))")
        check(f"{lang}: the varied column has its own decimals (vary_decimals)", [r[0] for r in cells] == ["2,0", "4,5"], str(cells))
        rows = [l.split(sep) for l in lines[2:4]]
        check(f"{lang} CSV: the rows are the table's, decimal {dec!r}", rows == [[c.replace(",", dec) for c in r] for r in cells], f"{rows} {cells}")
        same = all(abs(float(r[0].replace(",", ".")) - s["h"]) < 0.05 and abs(float(r[1].replace(",", ".")) - s["P"]) <= 0.05 for r, s in zip(rows, states))
        check(f"{lang}: the simulation's state, the table and the CSV agree", same and len(rows) == 2, f"{rows} {states}")
        check(f"{lang} CSV: named …-simulated", dl.value.suggested_filename == f"ruukkilabra-fy3-4-{lang}-koe1-{'simuloitu' if lang == 'fi' else 'simulated'}.csv", dl.value.suggested_filename)
        check(f"{lang}: no script error", not errors, str(errors))
        ctx.close()

    # the optional open task after the experiments (B 1038): its box releases the locks, the table stays
    f = lesson_page("fi", d)
    pg = b.new_page(); errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f.as_uri()); pg.wait_for_function("window.simAdapter && window.simState")
    ex = pg.locator(".experiment"); locked = "document.querySelector('#sim-root input').disabled"
    ex.locator(".exp-start").click(); pg.evaluate("window.simAdapter.set({ h: 2 })"); ex.locator(".exp-record").click()
    pg.evaluate("window.simAdapter.lock('h', true)")   # as a koe's own locked list leaves it
    pg.click("details.opt > summary"); pg.wait_for_timeout(100)
    check("open task: its box releases the locks", pg.evaluate(locked) is False)
    check("open task: the table stays and a new row waits for the koe's start state", ex.locator("tbody tr").count() == 1 and ex.locator(".exp-record").is_disabled())
    ex.locator(".exp-start").click()
    check("open task: the start state arms the koe again", not ex.locator(".exp-record").is_disabled())
    check("open task: no script error", not errors, str(errors))

    # C) the demo mode
    f = lesson_page("fi", d)
    pg = b.new_page(viewport={"width": 1920, "height": 1080}); errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(f.as_uri()); pg.wait_for_function("window.simState")
    size = "parseFloat(getComputedStyle(document.querySelector('#sim-root .readout')).fontSize)"
    check("demo: its buttons are not on the card", not pg.locator(".sim-demo-on").is_visible())
    pg.click(".sim-expand"); small = pg.evaluate(size)
    check("demo: the enlarged card offers it, hiding only inside it", pg.locator(".sim-demo-on").is_visible() and not pg.locator(".sim-demo-hide").is_visible())
    pg.click(".sim-demo-on"); pg.wait_for_timeout(300)
    check("demo: the readings are larger and the address says ?demo", pg.evaluate(size) > small and "demo=1" in pg.url, f"{small} {pg.evaluate(size)}")
    pg.keyboard.press("Space"); pg.wait_for_timeout(150); started = pg.evaluate("window.simState.running")
    pg.keyboard.press("Space"); pg.wait_for_timeout(150)
    check("demo: space starts and stops", started is True and pg.evaluate("window.simState.running") is False)
    pg.evaluate("window.simAdapter.set({ h: 5 })"); pg.keyboard.press("r"); pg.wait_for_timeout(150)
    check("demo: R puts the start state back", pg.evaluate("window.simState.h") == 0)
    vis = "[...document.querySelectorAll('.sim-tex')].map((e) => [e.textContent.includes('kPa'), getComputedStyle(e).visibility])"
    pg.keyboard.press("h"); pg.wait_for_timeout(150)
    labels = pg.evaluate(vis)
    check("demo: H hides the readout and the labels with a value, a bare tick stays",
          not pg.locator("#sim-root .readout").is_visible() and all(v == ("hidden" if value else "visible") for value, v in labels) and len(labels) == 2, str(labels))
    check("demo: the button now offers to show them", pg.inner_text(".sim-demo-hide") == "Näytä lukemat", pg.inner_text(".sim-demo-hide"))
    pg.keyboard.press("h")
    check("demo: H again shows them", pg.locator("#sim-root .readout").is_visible() and pg.inner_text(".sim-demo-hide") == "Piilota lukemat")
    check("demo: a mouse and keyboard see the key help", pg.locator(".sim-demo-keys").is_visible() and bool(pg.locator(".sim-demo-keys").text_content()))
    touch = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True).new_page()
    touch.goto(f.as_uri() + "?demo=1"); touch.wait_for_function("window.simState"); touch.wait_for_timeout(300)
    check("demo: a touch screen gets no key help", touch.locator("#sim.sim-demo").count() == 1 and not touch.locator(".sim-demo-keys").is_visible())
    pg.keyboard.press("Escape"); pg.wait_for_timeout(300)
    check("demo: Esc leaves it and takes ?demo away", pg.evaluate("document.getElementById('sim').className").find("sim-demo") < 0 and "demo" not in pg.url)
    check("demo: outside demo mode the key help has no text", pg.locator(".sim-demo-keys").text_content() == "")
    check("demo: no script error", not errors, str(errors))
    pg.goto(f.as_uri() + "?demo=1#exp-1"); pg.wait_for_function("window.simState"); pg.wait_for_timeout(300)
    check("demo: a ?demo link opens it and keeps the anchor", pg.locator("#sim.sim-expanded.sim-demo").count() == 1 and pg.url.endswith("#exp-1"))
    b.close()

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
