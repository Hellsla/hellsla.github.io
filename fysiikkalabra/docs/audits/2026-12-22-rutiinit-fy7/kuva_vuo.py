"""Piirtää tyypin 6 kuvaajan: assets/pics/fy7/fy7-rutiini-vuo.png (kielineutraali, 256 värin PNG). Aja fysiikkalabra/-kansiossa."""
from PIL import Image, ImageDraw, ImageFont

S = 2                                   # ylinäytteistys
W, H = 420, 320
im = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(im)
def font(n, italic=False):
    name = "DejaVuSans-Oblique" if italic else "DejaVuSans"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}.ttf", n * S)
INK, GRID, LINE = "#1f2933", "#e3dccb", "#2b8a3e"
x0, x1, y0, y1 = 56, 392, 264, 56       # t 0..800 ms, Φ 0..16 mWb
X = lambda t: (x0 + (x1 - x0) * t / 800) * S
Y = lambda f: (y0 - (y0 - y1) * f / 16) * S
for t in range(100, 801, 100):
    d.line([X(t), Y(0), X(t), Y(16)], fill=GRID, width=2 * S)
for f in range(2, 17, 2):
    d.line([X(0), Y(f), X(800), Y(f)], fill=GRID, width=2 * S)
for x2, y2, tip in ((400, y0, [(412, y0), (398, y0 - 7), (398, y0 + 7)]), (x0, 34, [(x0, 22), (x0 - 7, 36), (x0 + 7, 36)])):
    d.line([X(0), Y(0), x2 * S, y2 * S], fill=INK, width=2 * S)
    d.polygon([(a * S, b * S) for a, b in tip], fill=INK)
for t in range(0, 801, 200):
    d.text((X(t), Y(0) + 8 * S), str(t), font=font(22), fill=INK, anchor="ma")
for f in range(4, 17, 4):
    d.text((X(0) - 10 * S, Y(f)), str(f), font=font(22), fill=INK, anchor="rm")
d.line([(X(t), Y(f)) for t, f in ((0, 0), (400, 12), (600, 12), (800, 0))], fill=LINE, width=4 * S, joint="curve")
d.text((x0 * S + 14 * S, 10 * S), "Φ (mWb)", font=font(24), fill=INK, anchor="la")
d.text((416 * S, (y0 + 28) * S), "t (ms)", font=font(24), fill=INK, anchor="ra")
im.resize((W, H), Image.LANCZOS).convert("P", palette=Image.ADAPTIVE, colors=64).save("assets/pics/fy7/fy7-rutiini-vuo.png", optimize=True)
