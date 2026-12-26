"""Before/after sheets (NYT / UUSI) of the changed figures as they show on the built pages, at 1280 and 390 px,
deviceScaleFactor 2. Run from fysiikkalabra/:
python <this file> <built site of origin/main> <built site of this branch> <sheet name> <page>:<figure>[=<figure it replaces>][:<nth>] …"""
import io, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

WIDTHS = (1280, 390)
SHOW = """([name, nth]) => {
  const all = [...document.querySelectorAll('svg[data-fig="' + name + '"], [data-fig-id$="/' + name + '"] svg')];
  const el = all[nth]; if (!el) return 0;
  document.querySelectorAll('details').forEach(d => d.open = true);
  for (let p = el; p && p !== document.body; p = p.parentElement) {
    p.hidden = false; p.removeAttribute('inert');
    if (getComputedStyle(p).display === 'none') p.style.setProperty('display', 'block', 'important');
    if (getComputedStyle(p).visibility === 'hidden') p.style.setProperty('visibility', 'visible', 'important');
    p.style.opacity = '1';
  }
  document.querySelectorAll('*').forEach(e => { const s = getComputedStyle(e).position; if ((s === 'sticky' || s === 'fixed') && !e.contains(el)) e.style.display = 'none'; });
  el.setAttribute('data-shot', '1'); el.scrollIntoView({block: 'center'}); return all.length;
}"""


def shoot(browser, site, page, name, nth, width):
    pg = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=2, reduced_motion="reduce")
    pg.goto((pathlib.Path(site).resolve() / f"{page}.html").as_uri() + "?ratkaisut=1", wait_until="load")
    pg.wait_for_timeout(400)
    if not pg.evaluate(SHOW, [name, nth]):
        pg.close(); return None
    pg.wait_for_timeout(500)
    png = pg.locator('[data-shot="1"]').screenshot()
    pg.close()
    return Image.open(io.BytesIO(png)).convert("RGB")


def main():
    before, after, out, *items = sys.argv[1:]
    font = ImageFont.load_default(34)
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for item in items:
            page, name, *nth = item.split(":")
            nth = int(nth[0]) if nth else 0
            name, _, old = name.partition("=")                    # "new=old": the figure that stood there before
            for width in WIDTHS:
                pair = [shoot(browser, before, page, old or name, nth, width), shoot(browser, after, page, name, nth, width)]
                rows.append((f"{page} {name} · {width} px", pair))
        browser.close()
    col = max(im.width for _, pair in rows for im in pair if im) + 40
    height = sum(max((im.height for im in pair if im), default=60) + 100 for _, pair in rows)
    sheet = Image.new("RGB", (2 * col, height), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    y = 0
    for title, pair in rows:
        d.line([0, y, 2 * col, y], fill=(120, 120, 120), width=3)
        d.text((20, y + 10), title, fill=(0, 0, 0), font=font)
        for k, (label, im) in enumerate(zip(("NYT", "UUSI"), pair)):
            d.text((k * col + 20, y + 52), label if im else f"{label}: (ei kuvaa)", fill=(180, 0, 0), font=font)
            if im: sheet.paste(im, (k * col + 20, y + 94))
        y += max((im.height for im in pair if im), default=60) + 100
    sheet.save(out, "PNG", optimize=True)
    print("wrote", out, sheet.size)


if __name__ == "__main__":
    main()
