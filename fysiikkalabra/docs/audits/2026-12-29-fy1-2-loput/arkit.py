"""NYT (origin/main) / UUSI (this branch) image pairs of work queue 117.12 and 117.9. Run from fysiikkalabra/:
python docs/audits/2026-12-29-fy1-2-loput/arkit.py <built pages of origin/main> <built pages of this branch>"""
import io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(__file__).parent
CHROME = "/opt/pw-browsers/chromium"

def pair(pics, title, name):
    font = ImageFont.load_default(28)
    col = max(p.width for p in pics) + 30
    sheet = Image.new("RGB", (2 * col, max(p.height for p in pics) + 90), "white")
    d = ImageDraw.Draw(sheet)
    d.text((15, 8), title, fill="black", font=font)
    for k, (label, im) in enumerate(zip(("NYT", "UUSI"), pics)):
        d.text((k * col + 15, 46), label, fill=(180, 0, 0), font=font)
        sheet.paste(im, (k * col + 15, 84))
    sheet.save(OUT / name, optimize=True)

# simulations: (page, file, title, what to do before the picture, element)
SIMS = [
    ("fy1-1", "sim-lmc.png", "fy1-1: Suuri Magellanin pilvi (B 1115)", "lmc", "canvas"),
    ("fy1-1", "sim-dna.png", "fy1-1: DNA", "dna", "canvas"),
    ("fy1-1", "sim-valas.png", "fy1-1: sinivalas", "whale", "canvas"),
    ("fy1-1", "sim-lyijy.png", "fy1-1: lyijy-ydin", "pbnuc", "canvas"),
    ("fy1-3", "sim-asteikko.png", "fy1-3: asteikon viivat", "", "canvas"),
    ("fy1-3", "sim-nolla.png", "fy1-3: lukema, kun keskiarvo - T = -0,0005 s", "n40", ".readout"),
    ("fy1-6", "sim-tauko.png", "fy1-6: lukema, kun on painettu Tauko", "pause", ".readout"),
]

def main():
    before, after = (pathlib.Path(a).resolve() for a in sys.argv[1:3])
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        def page(site, name, width=1000, height=900):
            pg = b.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
            pg.goto((site / f"{name}.html").as_uri() + "?ratkaisut=1", wait_until="load")
            pg.wait_for_timeout(800)
            return pg
        for name, file, title, do, el in SIMS:
            pics = []
            for site in (before, after):
                pg = page(site, name)
                src = pg.evaluate("() => { const f = document.querySelector('iframe'); return f ? f.src : null; }")
                fr = pg
                if src:
                    fr.goto(src); fr.wait_for_timeout(1200)
                fr.wait_for_selector("#sim-root canvas", state="attached")
                fr.locator("#sim-root").scroll_into_view_if_needed(); fr.wait_for_timeout(800)
                if do == "n40":
                    fr.evaluate("() => { const r = document.querySelectorAll('#sim-root input[type=range]')[0]; r.value = 40; r.dispatchEvent(new Event('input', {bubbles: true})); }")
                elif do == "pause":
                    fr.evaluate("() => document.querySelector('#sim-root button').click()"); fr.wait_for_timeout(1230)
                    fr.evaluate("() => document.querySelector('#sim-root button').click()")
                elif do:
                    print(name, do, fr.evaluate(FIND, do))
                fr.wait_for_timeout(9000 if name == "fy1-1" else 1000)
                pics.append(Image.open(io.BytesIO(fr.locator("#sim-root " + el).first.screenshot())).convert("RGB"))
                pg.close()
            pair(pics, title, file)
        # texts and the formula: the solution step that holds the change
        TEXTS = [("FY1-koe", "koe-fy1-2.png", "FY1-koe 2", "kuvaajan-lukeminen", "0\\,\\text{min}"),
                 ("FY1-sovella", "sovella-fy1-1.png", "FY1-sovella 1", "kuvaajan-lukeminen", ""),
                 ("FY2-koe", "koe-fy2-2b.png", "FY2-koe 2 b", "kaava", "")]
        for name, file, title, step, has in TEXTS:
            pics = []
            for site in (before, after):
                pg = b.new_page(viewport={"width": 390, "height": 800}, device_scale_factor=2)
                pg.goto((site / f"{name}.html").as_uri() + "?ratkaisut=1", wait_until="load")
                pg.wait_for_timeout(1500)
                ok = pg.evaluate("""([name, step]) => { let el = [...document.querySelectorAll('.sol-step[data-step="' + step + '"]')];
                    if (name === 'FY2-koe') el = el.filter(e => e.parentElement.textContent.includes('Latausasema'));
                    el = el[0]; if (!el) return 0;
                    for (let p = el; p && p !== document.body; p = p.parentElement) {
                        if (p.tagName === 'DETAILS') p.open = true; p.hidden = false; p.removeAttribute('inert');
                        if (getComputedStyle(p).display === 'none') p.style.setProperty('display', 'block', 'important'); }
                    el.id = 'shot'; el.scrollIntoView({block: 'center'}); return 1; }""", [name, step])
                assert ok, (name, site)
                pg.wait_for_timeout(1500)
                pics.append(Image.open(io.BytesIO(pg.locator("#shot").screenshot())).convert("RGB"))
                pg.close()
            pair(pics, title, file)
        b.close()

# fy1-1: jump to the object with the sim's own "Siirry" select
FIND = """(k) => { const s = [...document.querySelectorAll('#sim-root select')].find(e => [...e.options].some(o => o.value === k));
  if (!s) return 'ei löytynyt'; s.value = k; s.dispatchEvent(new Event('change', {bubbles: true})); return k; }"""

main()
