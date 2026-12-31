"""Measures how tall each simulation card is, for the room the page keeps while its files load (work queue 117.6, UX-14).
Usage: python scripts/build.py && python scripts/sim_heights.py [site|preview]
Writes scripts/sim_heights.json: {sim file: [height at 390 px, height at 1280 px]} of #sim-root, from the built Finnish pages.
A simulation that is missing or has changed since only leaves a small jump while it loads; run this again after larger
changes to a simulation."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playwright.sync_api import sync_playwright
from _browser import launch

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")
TABLE = ROOT / "scripts" / "sim_heights.json"
table = json.loads(TABLE.read_text()) if TABLE.is_file() else {}
pages = {}
for f in sorted(OUT.glob("*.html")):
    m = re.search(r'<script data-sim="([^"]+)"', f.read_text())
    if m: pages.setdefault(m.group(1).split()[-1], f)
with sync_playwright() as pw:
    b = launch(pw)
    for n, (sim, f) in enumerate(sorted(pages.items()), 1):
        got = []
        for width in (390, 1280):
            p = b.new_page(viewport={"width": width, "height": 844}); p.goto(f.as_uri())
            p.evaluate("document.getElementById('sim').scrollIntoView()")
            try:
                p.wait_for_function("!!document.querySelector('#sim-root canvas') && !!window.simState", timeout=30000)
                p.evaluate("document.fonts.ready.then(() => 1)"); p.wait_for_timeout(600)
                got.append(p.evaluate("document.getElementById('sim-root').offsetHeight"))
            except Exception as e:
                print("FAIL", sim, width, str(e).splitlines()[0])
            p.close()
        if len(got) == 2: table[sim] = got
        print(n, len(pages), sim, got, flush=True)
    b.close()
TABLE.write_text("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in sorted(table.items())) + "\n}\n")
