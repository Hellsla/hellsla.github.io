"""Piirtää heijastuksenestopinnoitteen kuvan (ilma, pinnoite, lasi). Aja fysiikkalabra/-kansiossa."""
import io, math
from playwright.sync_api import sync_playwright
from PIL import Image

W, H, T, B = 400, 260, 110, 180


def x(x0, y0, y1, deg):
    return x0 + abs(y1 - y0) * math.tan(math.radians(deg))


p0 = (50.0, 20.0)
p1 = (x(50, 20, T, 40), T)
p2 = (x(p1[0], T, B, 27.8), B)
p3 = (x(p2[0], B, T, 27.8), T)
segs = [(p0, p1), (p1, (x(p1[0], T, 20, 40), 20)), (p1, p2), (p2, p3),
        (p3, (x(p3[0], T, 20, 40), 20)), (p2, (x(p2[0], B, H - 12, 25), H - 12))]
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
       f'<rect y="{T}" width="{W}" height="{B - T}" fill="#bfe3f5"/>',
       f'<rect y="{B}" width="{W}" height="{H - B}" fill="#8fa9bd"/>',
       f'<path d="M0 {T}H{W}M0 {B}H{W}" stroke="#1d2b36" stroke-width="1.5"/>']
for (a, b) in segs:
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    svg.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#c2410c" stroke-width="3" fill="none"/>')
    svg.append(f'<path d="M7 0L-6 -6V6Z" fill="#c2410c" transform="translate({mx} {my}) rotate({ang})"/>')
svg.append(f'<path d="M348 {T + 2}V{B - 2}M341 {T + 12}L348 {T + 2}L355 {T + 12}M341 {B - 12}L348 {B - 2}L355 {B - 12}" '
           'stroke="#1d2b36" stroke-width="2" fill="none"/>')
svg.append(f'<text x="364" y="{(T + B) / 2 + 8}" font-family="DejaVu Serif, serif" font-style="italic" font-size="24" fill="#1d2b36">d</text></svg>')
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    pg.set_content('<body style="margin:0">' + "".join(svg) + "</body>")
    png = pg.screenshot()
    br.close()
Image.open(io.BytesIO(png)).convert("RGB").quantize(256).save("assets/pics/fy7/fy7-rutiini-kalvo.png", optimize=True)
