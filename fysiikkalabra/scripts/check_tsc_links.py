r"""Link audit of the TSC pages in a browser (work queue 75.S2): at 360, 390, 768, 1280 and 1440 px every page of Transatlantic Space Camp
has no sideways overflow, and every link of the menu, the Flight Plan track and cards, the previous/next row and the Mission Log's lesson links are visible, inside the
viewport, at least 40 px tall (a touch target), and points to a built page (and an anchor that exists). A planned lesson's card is not a link.
Usage: python scripts/check_tsc_links.py [--dir preview|site]   (default: site, else preview). Exit status 1 on any finding."""
import pathlib, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from _browser import launch
from playwright.sync_api import sync_playwright

ROOT = jaksot.ROOT
arg = sys.argv[sys.argv.index("--dir") + 1] if "--dir" in sys.argv else ("site" if (ROOT / "site" / "TSC.html").exists() else "preview")
OUT = ROOT / arg
WIDTHS = (360, 390, 768, 1280, 1440)
d = jaksot.load("transatlantic")
files = [p["file"] for p in d["pages"]]
planned = [v["file"] for v in jaksot.lessons(d).values() if v["status"] == "planned"]
bad = []
JS = """() => [...document.querySelectorAll('main a[href]')].filter(a => a.closest('.kr-nav,.fp-track,.fp-cards,.fp-pager,.kr-link-card,.kr-quick,.ml-entry,.ml-add')).map(a => {
  const r = a.getBoundingClientRect(); const s = getComputedStyle(a);
  return {href: a.getAttribute('href'), x: r.left, w: r.width, h: r.height, shown: r.width > 0 && r.height > 0 && s.visibility !== 'hidden', text: a.textContent.trim().slice(0, 30)}})"""
with sync_playwright() as pw:
    b = launch(pw)
    for w in WIDTHS:
        ctx = b.new_context(viewport={"width": w, "height": 900}); page = ctx.new_page()
        for f in files:
            if not (OUT / f).is_file(): bad.append(f"{f}: not built in {arg}/"); continue
            page.goto((OUT / f).as_uri()); page.wait_for_timeout(100)
            if page.evaluate("document.documentElement.scrollWidth > innerWidth + 1"): bad.append(f"{f} @{w}: sideways overflow")
            for a in page.evaluate(JS):
                name, _, frag = a["href"].partition("#")
                where = f"{f} @{w}: link {a['text']!r} -> {a['href']}"
                if a["href"].startswith("https://"): continue
                if not a["shown"]: bad.append(where + " is not visible"); continue
                if a["x"] < -1 or a["x"] + a["w"] > w + 1: bad.append(where + " is outside the viewport")
                if a["h"] < 40: bad.append(where + f" is {a['h']:.0f} px tall (under 40)")
                if name and not (OUT / name).is_file(): bad.append(where + ": no such page")
                if name in planned: bad.append(where + ": a planned lesson is linked")
                if frag:
                    tgt = OUT / (name or f)
                    if f'id="{frag}"' not in tgt.read_text(): bad.append(where + ": no such anchor")
        ctx.close()
    b.close()
print("\n".join(bad) or f"TSC links OK: {len(files)} pages x {len(WIDTHS)} widths in {arg}/")
sys.exit(1 if bad else 0)
