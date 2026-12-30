"""The panel swap button of templates/sim-embed.js (window.flSimPanels; work queue 53.2, B 278 table C).

  python scripts/test_sim_panel.py

A made-up card with a canvas and the shared sim-embed.js, site.css and the lang files' texts: no build, a few seconds."""
import json, pathlib, sys, tempfile
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
from courses import ROOT

WANT = {"fi": ("Näytä kuvaaja", "Näytä kuva"), "en": ("Show graph", "Show picture"), "fi-easy": ("Näytä kuvaaja", "Näytä kuva")}
PAGE = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="%(css)s"><section id="sim" class="sim-card"><div id="sim-root"><canvas width="100" height="100"></canvas><div class="readout">x</div></div></section>
<script id="fl-strings" type="application/json">%(strings)s</script>
<script src="%(js)s"></script>
<script>window.seen=[];window.panels=window.flSimPanels({onChange:(v)=>window.seen.push(v)});</script>"""

passed = failed = 0


def check(name, ok, detail=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


with sync_playwright() as pw, tempfile.TemporaryDirectory() as d:
    b = launch(pw)
    for lang, (graph, picture) in WANT.items():
        js = json.loads((ROOT / f"lang/{lang}.json").read_text())["js"]
        f = pathlib.Path(d) / f"{lang}.html"
        f.write_text(PAGE % {"css": (ROOT / "templates/site.css").as_uri(), "js": (ROOT / "templates/sim-embed.js").as_uri(),
                             "strings": json.dumps({"js": js})}, encoding="utf-8")
        pg = b.new_page(viewport={"width": 390, "height": 844}); errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(f.as_uri())
        btn = pg.locator("#sim-root > .sim-panel-swap")
        check(f"{lang}: no script error", not errors, str(errors))
        check(f"{lang}: the button stands right after the canvas", pg.evaluate("document.querySelector('#sim-root canvas').nextElementSibling.className") == "sim-panel-swap")
        check(f"{lang}: a phone shows the picture first, the button names the graph",
              btn.is_visible() and btn.inner_text() == graph and pg.evaluate("panels.view()") == "picture", btn.inner_text())
        box = btn.bounding_box()
        check(f"{lang}: the button is at least 40 px high and wide", box["height"] >= 39.5 and box["width"] >= 39.5, str(box))
        btn.click()
        check(f"{lang}: a press shows the graph and names the picture",
              btn.inner_text() == picture and pg.evaluate("panels.view()") == "graph" and pg.evaluate("seen") == ["graph"], btn.inner_text())
        btn.click()
        check(f"{lang}: the same button switches back", btn.inner_text() == graph and pg.evaluate("seen") == ["graph", "picture"])
        pg.set_viewport_size({"width": 1280, "height": 800}); pg.wait_for_timeout(100)
        check(f"{lang}: a wide window has no button and both panels", not btn.is_visible() and pg.evaluate("panels.view()") == "both"
              and pg.evaluate("seen.at(-1)") == "both")
        pg.close()
    b.close()

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
