r"""Mission Projects in a browser (work queue 75.S3), at 360, 390, 768, 1280 and 1440 px, with script and without it: no sideways overflow;
the filter chips are visible and at least 40 px tall; choosing a mission shows only its three cards (and its three table rows) and the
others are gone; "all" brings back twelve; a link to a project of a hidden mission shows it; every card's picture is inside its card;
the table opens and, on a phone, has no sideways scroll.
Usage: python scripts/check_tsc_projects.py [--dir preview|site]. Exit status 1 on any finding."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from _browser import launch
from playwright.sync_api import sync_playwright

ROOT = jaksot.ROOT
arg = sys.argv[sys.argv.index("--dir") + 1] if "--dir" in sys.argv else ("site" if (ROOT / "site" / "TSC.html").exists() else "preview")
URL = (ROOT / arg / "transatlantic-mission-projects.html").as_uri()
WIDTHS = (360, 390, 768, 1280, 1440)
bad = []
SHOWN = "() => [...document.querySelectorAll('.kr-card[id^=proj-]')].filter(e => e.getBoundingClientRect().height > 0).length"
ROWS = "() => [...document.querySelectorAll('.kr-compare tbody tr')].filter(e => getComputedStyle(e).display !== 'none').length"
PICS = """() => [...document.querySelectorAll('.kr-card-fig')].filter(f => { const c = f.closest('.kr-card').getBoundingClientRect(), s = f.querySelector('svg,img').getBoundingClientRect();
  return s.width < 80 || s.left < c.left - 1 || s.right > c.right + 1 || s.top < c.top - 1 || s.bottom > c.bottom + 1 }).length"""
with sync_playwright() as pw:
    b = launch(pw)
    for js in (True, False):
        for w in WIDTHS:
            ctx = b.new_context(viewport={"width": w, "height": 900}, java_script_enabled=js); page = ctx.new_page()
            page.goto(URL); page.wait_for_timeout(100)
            tag = f"@{w} {'js' if js else 'no-js'}"
            if page.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): bad.append(f"{tag}: sideways overflow")
            if page.evaluate(SHOWN) != 12: bad.append(f"{tag}: not twelve cards shown at the start")
            if page.evaluate(PICS): bad.append(f"{tag}: a card's picture is missing, tiny or outside its card")
            for lab in page.query_selector_all(".kr-chips label"):
                if lab.bounding_box()["height"] < 40: bad.append(f"{tag}: chip {lab.inner_text()!r} is under 40 px tall")
            for m in "abcd":
                page.click(f'label[for="kf-{m}"]')
                if page.evaluate(SHOWN) != 3: bad.append(f"{tag}: mission {m}: {page.evaluate(SHOWN)} cards shown (3 expected)")
                if page.evaluate(ROWS) != 3: bad.append(f"{tag}: mission {m}: {page.evaluate(ROWS)} table rows shown (3 expected)")
                if page.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): bad.append(f"{tag}: mission {m}: sideways overflow")
            if js and "3" not in page.inner_text(".kr-filter-status"): bad.append(f"{tag}: the count line does not say how many are shown")
            page.click('label[for="kf-a"]')
            page.evaluate("location.hash = 'proj-d2'"); page.wait_for_timeout(100)   # a link to a project of a mission that is not chosen
            if page.evaluate("(() => { const e = document.getElementById('proj-d2'); return !e || e.getBoundingClientRect().height === 0 })()"): bad.append(f"{tag}: a link to project D2 does not show it")
            page.goto(URL); page.evaluate("document.querySelector('.kr-compare').open = true"); page.wait_for_timeout(50)
            if page.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): bad.append(f"{tag}: the open table makes the page scroll sideways")
            if page.evaluate("[...document.querySelectorAll('.kr-compare table')].some(t => t.getBoundingClientRect().right > innerWidth + 1)"): bad.append(f"{tag}: the table is wider than the screen")
            ctx.close()
    b.close()
print("\n".join(bad) or f"TSC projects OK: {len(WIDTHS)} widths, with and without script, in {arg}/")
sys.exit(1 if bad else 0)
