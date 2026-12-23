"""A figure in a part of a Sovella task (`figure` of a part) is as wide as its text, not squeezed into the narrow column
of the part's letter. Usage: python scripts/test_part_figure.py [site]   (default: site, else preview with FY8-sovella
built). No committed task has such a figure yet, so one is put into a built page in the browser; the exam pages'
own rule (the whole row) must still hold."""
import pathlib, sys
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
args = sys.argv[1:]
SITE = ROOT / (args[0] if args else ("site" if (ROOT / "site" / "FY8-sovella.html").is_file() else "preview"))
FIG = '<div class="fig task-fig"><svg viewBox="0 0 600 300" role="img" aria-label="test"><rect width="600" height="300" fill="none" stroke="currentColor"/></svg></div>'
failures = []


def expect(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: failures.append(name)


def measure(pg):
    return pg.evaluate("""fig => { const li = [...document.querySelectorAll('ol.parts>li')].find(e => e.offsetParent);
        li.querySelector('.part-text').nextElementSibling.insertAdjacentHTML('afterend', fig);
        const f = li.querySelector(':scope>.task-fig');
        return {svg: f.querySelector('svg').getBoundingClientRect().width, column: getComputedStyle(f).gridColumnStart,
                overflow: document.documentElement.scrollWidth - innerWidth}; }""", FIG)


with sync_playwright() as p:
    br = p.chromium.launch()
    for name, width, least, column in (("FY8-sovella", 360, 300, "1"), ("FY8-sovella", 1280, 500, "2"), ("FY8-koe", 1280, 500, "1")):
        pg = br.new_page(viewport={"width": width, "height": 900})
        pg.goto((SITE / f"{name}.html").as_uri()); pg.wait_for_load_state("load")
        m = measure(pg)
        expect(f"{name} at {width} px: a part's figure is at least {least} px wide", m["svg"] >= least, m)
        expect(f"{name} at {width} px: it starts at grid column {column}", m["column"] == column, m)
        expect(f"{name} at {width} px: the page does not scroll sideways", m["overflow"] <= 0, m)
        pg.close()
    br.close()
if failures: sys.exit(f"{len(failures)} failure(s)")
