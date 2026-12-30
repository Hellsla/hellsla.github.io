"""Pictures of the slide deck of fy14-quantum-tunnelling (work queue 120.2): new drawings beside the page's own figures. Facts and
numbers are the page's own. Positive particles red, electrons blue."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14qt_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RED, BLUE, GREEN, VIOLET, SUN, PINK, GREY = HOT, COLD, "#2f9e44", "#7048e8", "#f59f00", "#e64980", "#dee2e6"


def tex(f, x, y, s, size=42, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=40, colour=INK, w=300, h=70):
    tex(f, x, y, r"\text{" + s + "}", size, colour, w, h)


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def pos(f, x, y, r=20):
    f.circle(x, y, r, RED, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5); f.line(x, y - r * .5, x, y + r * .5, WHITE, 5)


def ele(f, x, y, r=16):
    f.circle(x, y, r, BLUE, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5)


def ring(f, x, y, rx, ry, colour, w, extra=""):
    f.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{colour}" stroke-width="{w}" {extra}/>')


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def wave(f, x0, x1, y, amp, period, colour=BLUE, w=6, decay=0):
    pts = " ".join(f"{x},{y - amp * math.exp(-decay * (x - x0)) * math.sin((x - x0) * 2 * math.pi / period):.1f}" for x in range(int(x0), int(x1) + 1, 3))
    f.add(f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{w}"/>')


def setup():
    f = Fig("fy14qt-kv-se", 440, "Electrons sent one at a time towards a plate with two narrow slits, with a detector screen behind it.", width=1000)
    f.rect(30, 170, 130, 90, GREY, INK, 4, 10)
    ele(f, 260, 215, 18); arrow(f, 284, 215, 360, 215, BLUE, 7, 22)
    for y0, y1 in ((40, 150), (180, 250), (280, 390)):
        f.rect(480, y0, 24, y1 - y0, INK)
    f.rect(850, 40, 30, 350, WHITE, INK, 4)
    word(f, 95, 320, "source", 38, w=200); word(f, 300, 130, "one at a time", 38, BLUE, w=380)
    word(f, 492, 420, "two slits", 38, w=260); word(f, 865, 420, "screen", 38, w=200)
    return f.svg()


def duality():
    f = Fig("fy14qt-kv-du", 330, "Left, an electron detected as a single dot on a screen. Right, a wave that describes where it is likely to be found.", width=1100)
    f.rect(30, 30, 330, 210, WHITE, INK, 4, 14); f.circle(215, 125, 11, BLUE)
    wave(f, 600, 1060, 135, 90, 150, BLUE, 7)
    word(f, 195, 285, "detected: one point", 40, w=420); word(f, 830, 285, "travels: a wave", 40, w=420)
    return f.svg()


def lam():
    f = Fig("fy14qt-kv-la", 420, "A particle moving with the momentum p, and the wave that goes with it, whose wavelength is lambda.", width=900)
    ele(f, 140, 110, 36); arrow(f, 190, 110, 390, 110, GREEN, 12, 34); tex(f, 300, 60, "p", 56, w=90)
    wave(f, 100, 800, 280, 60, 220, BLUE, 8)
    f.line(155, 370, 375, 370, INK, 5); f.line(155, 350, 155, 390, INK, 5); f.line(375, 350, 375, 390, INK, 5)
    tex(f, 265, 400, r"\lambda", 52, w=100, h=50)
    return f.svg()


def compare():
    f = Fig("fy14qt-kv-co", 380, "An electron and a proton with the same kinetic energy. Which has the longer de Broglie wavelength?", width=900)
    ele(f, 130, 90, 24); pos(f, 130, 270, 50)
    for y, s in ((90, "electron"), (270, "proton")):
        arrow(f, 200, y, 330, y, GREEN, 9, 28)
        word(f, 130, y + 85 if y > 100 else y + 60, s, 36, w=240)
        tex(f, 560, y, r"\lambda = ?", 60, w=300, h=90)
    return f.svg()


def gun():
    f = Fig("fy14qt-kv-gu", 420, "Electrons accelerated from rest through 100 volts hit a crystal, rows of atoms about 0.1 to 0.3 nanometres apart.", width=1000)
    f.rect(60, 140, 40, 140, GREY, INK, 4, 4); f.rect(330, 140, 40, 140, GREY, INK, 4, 4)
    tex(f, 215, 320, r"100\,\text{V}", 46, w=240)
    ele(f, 150, 210, 18); arrow(f, 175, 210, 300, 210, BLUE, 8, 26)
    arrow(f, 390, 210, 600, 210, BLUE, 8, 26)
    for i in range(5):
        for j in range(5):
            f.circle(680 + i * 56, 98 + j * 56, 18, MUTED, WHITE, 2)
    tex(f, 800, 385, r"\text{atoms } 0.1\text{–}0.3\,\text{nm apart}", 38, w=520)
    return f.svg()


def walls():
    f = Fig("fy14qt-kv-wa", 420, "Two energy barriers, one thin and one twice as wide, both higher than the electron's kinetic energy.", width=1000)
    for x, width, name in ((200, 50, "thin"), (660, 100, "twice as wide")):
        f.line(x - 180, 180, x + width + 180, 180, SUN, 5, "12 8")
        f.rect(x, 70, width, 260, "#dee2e6", INK, 4)
        wave(f, x - 180, x - 4, 180, 50, 90)
        tex(f, x + width + 100, 130, "?", 70, w=80, h=90)
        word(f, x + width / 2, 380, name, 40, w=360)
    word(f, 500, 30, "dashed line: the electron's energy", 36, MUTED, w=800)
    return f.svg()


def table():
    f = Fig("fy14qt-kv-tb", 470, "Model values: an electron 1 electronvolt below the top of a barrier passes it with a chance of 7.7 percent at 0.25 nanometres, 0.60 percent at 0.50, 0.046 percent at 0.75 and 0.0035 percent at 1.00 nanometres.", width=900)
    f.rect(100, 10, 700, 430, WHITE, INK, 4, 16)
    tex(f, 290, 60, r"\text{width}", 42, w=300); tex(f, 610, 60, r"\text{chance of passing}", 42, w=420)
    f.line(120, 100, 780, 100, INK, 3)
    for k, (w, c) in enumerate((("0.25", "7.7"), ("0.50", "0.60"), ("0.75", "0.046"), ("1.00", "0.0035"))):
        y = 150 + k * 78
        tex(f, 290, y, w + r"\,\text{nm}", 48, w=300); tex(f, 610, y, c + r"\,\%", 48, w=380)
    return f.svg()


def weak():
    f = Fig("fy14qt-kv-wk", 300, "Two protons tunnel close and one turns into a neutron: the result is a deuteron, a positron and a neutrino.", width=1100)
    pos(f, 90, 140, 42); tex(f, 180, 140, "+", 60, w=80); pos(f, 270, 140, 42)
    arrow(f, 360, 140, 500, 140, INK, 9, 30)
    pos(f, 610, 140, 42); f.circle(680, 140, 42, MUTED, WHITE, 3)
    tex(f, 780, 140, "+", 60, w=80); ele(f, 870, 140, 22); f.line(870, 129, 870, 151, WHITE, 5); f.circle(870, 140, 22, "none", RED, 4)
    tex(f, 940, 140, "+", 60, w=80); f.circle(1030, 140, 14, VIOLET)
    for x, s in ((180, r"\text{p} + \text{p}"), (645, r"\text{d}"), (870, r"\text{e}^+"), (1030, r"\nu")):
        tex(f, x, 250, s, 52, w=240)
    return f.svg()


FIGURES = {"hero": hero, "setup": setup, "dots": own("slits"), "duality": duality, "compare": compare, "lam": lam, "gun": gun, "walls": walls,
           "barrier": own("barrier"), "table": table, "sunbarrier": own("sunbarrier"), "weak": weak}
