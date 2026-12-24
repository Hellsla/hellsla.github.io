"""Draws the two opening pictures from hero() of the lessons' figures.py and saves them as WebP (run in fysiikkalabra/).
Playwright/Chromium + Pillow; the size is that of the pictures they replace."""
import importlib.util, io, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright
sys.path.insert(0, "scripts")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    for course, lid, h in (("FY4", "fy4-9", 806), ("FY7", "fy7-13", 805)):
        spec = importlib.util.spec_from_file_location("figures_" + lid, f"lessons/{course}/{lid}/figures.py")
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        svg = mod.hero().replace('style="max-width:100%;', f'xmlns="http://www.w3.org/2000/svg" width="1600" height="{h}" preserveAspectRatio="none" style="display:block;')
        pg = b.new_page(viewport={"width": 1600, "height": h})
        pg.set_content('<body style="margin:0">' + svg)
        im = Image.open(io.BytesIO(pg.screenshot())).convert("RGB")
        out = pathlib.Path(f"assets/pics/{course.lower()}/{lid}-hero.webp")
        im.save(out, "WEBP", quality=88, method=6)
        print(out, im.size, out.stat().st_size)
    b.close()
