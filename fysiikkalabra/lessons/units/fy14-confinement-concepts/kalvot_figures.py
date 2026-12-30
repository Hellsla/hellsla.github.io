"""Pictures of the slide deck of fy14-confinement-concepts (work queue 120.2): new drawings beside the page's own figures. Facts and
numbers are the page's own."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14cc_page_figures", pathlib.Path(__file__).with_name("figures.py"))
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

PL, PL_L = "#e64980", "#fcc2d7"


def current():
    f = Fig("fy14cc-kv-cu", 400, "A straight column of plasma with a large current flowing along it. Its own magnetic field circles the column. What does this field do to the column?", width=1000)
    f.rect(120, 130, 760, 140, PL_L, PL, 5, 30)
    arrow(f, 280, 200, 720, 200, RED, 16, 50)
    for x in (280, 500, 720):
        ring(f, x, 200, 36, 112, GREEN, 6, 'stroke-dasharray="14 10"')
    tex(f, 800, 70, "I", 60, RED, w=100, h=80)
    word(f, 500, 370, "field circles around the current", 38, GREEN, w=800)
    return f.svg()


def unstable():
    f = Fig("fy14cc-kv-un", 420, "Two unstable plasma columns: above, a kinked column that wriggles; below, a column pinched into sausage-like bulges.", width=1100)
    f.path("M" + " L".join(f"{x},{110 + 45 * math.cos(2 * math.pi * (x - 80) / 384):.1f}" for x in range(80, 1041, 8)), "none", PL, 46)
    pts = "M80,300 " + " ".join(f"Q{80 + k * 160 + 80},{300 - (80 if k % 2 == 0 else 8)} {80 + (k + 1) * 160},300" for k in range(6))
    pts2 = " ".join(f"Q{80 + (k + 1) * 160 - 80},{300 + (80 if k % 2 == 0 else 8)} {80 + k * 160},300" for k in range(5, -1, -1))
    f.path(pts + " " + pts2 + " Z", PL_L, PL, 5)
    word(f, 550, 195, "kink", 40, w=300)
    word(f, 550, 395, "sausage", 40, w=300)
    return f.svg()


def shots():
    f = Fig("fy14cc-kv-sh", 470, "NIF shots: 5 December 2022, 2.05 megajoules of laser light and 3.15 of fusion energy; 30 July 2023, 2.05 and 3.88; 12 February 2024, 2.2 and about 5.2, an estimate; 23 February 2025, 2.05 and 5.0; 7 April 2025, 2.08 and 8.6.", width=1100)
    f.rect(30, 10, 1040, 450, "none", INK, 4, 16)
    for x, s in ((200, "date"), (560, "laser (MJ)"), (880, "fusion (MJ)")):
        word(f, x, 55, s, 40, w=380)
    f.line(50, 95, 1050, 95, INK, 3)
    for k, (d, l, fu) in enumerate((("5 Dec 2022", "2.05", "3.15"), ("30 Jul 2023", "2.05", "3.88"), ("12 Feb 2024", "2.2", r"\text{about }5.2"), ("23 Feb 2025", "2.05", "5.0"), ("7 Apr 2025", "2.08", "8.6"))):
        y = 140 + k * 70
        word(f, 200, y, d, 40, w=380); tex(f, 560, y, l, 44, w=300); tex(f, 880, y, fu, 44, w=300)
    return f.svg()


def cards(f, items, head, size):
    for k, (title, lines) in enumerate(items):
        x = 20 + k * 400
        f.rect(x, 40, 370, 340, WHITE, INK, 4, 18)
        word(f, x + 185, 105, title, head[0], head[1], w=370)
        for i, line in enumerate(lines):
            word(f, x + 185, 195 + i * 62, line, size, w=370)
    return f.svg()


def claims():
    f = Fig("fy14cc-kv-cl", 420, "Three statement cards. A: a high-temperature superconducting magnet reached 20 tesla in 2021. B: ITER plans to start deuterium-tritium operation in 2039. C: Helion will deliver fusion electricity to Microsoft from 2028.", width=1200)
    return cards(f, (("A", ("An HTS magnet", "reached 20 T", "(September 2021).")), ("B", ("ITER plans", "D--T operation", "in 2039.")), ("C", ("Helion will sell", "fusion electricity", "from 2028 (2023)."))), (64, BLUE), 38)


def private():
    f = Fig("fy14cc-kv-pv", 420, "Three private companies and their claims: Commonwealth Fusion Systems, Helion and General Fusion.", width=1200)
    return cards(f, (("CFS (USA)", ("compact HTS", "tokamak SPARC,", "plasma about 2027")), ("Helion (USA)", ("sale agreed 2023:", "from 2028; in 2026:", "full power 2029--30")), ("General Fusion", ("liquid-metal wall,", "pistons", "(Canada)"))), (44, VIOLET), 36)


def pinch():
    """Z-pinch and theta-pinch: where the current flows, where its magnetic field points, and the inward force."""
    Fig = page.Fig
    PLASMA = page.PLASMA
    PLASMA_LIGHT = page.PLASMA_LIGHT
    I_COL = page.I_COL
    F_COL = page.F_COL
    B_COL = page.B_COL
    GLASS = page.GLASS
    METAL_EDGE = page.METAL_EDGE
    odot = page.odot
    otimes = page.otimes
    f = Fig("fy14cc-kv-pi", 400, "Two diagrams, one above the other. Top, Z-pinch: a horizontal column of plasma carries a "
            "violet current I to the right. Above the column its magnetic field points out of the page (green dotted circles), "
            "below it into the page (green crossed circles): the field circles the column. Red force arrows on the top and bottom "
            "surfaces point inward, squeezing the column. Bottom, theta-pinch: a coil wound around a tube carries a current around "
            "it; inside, a green magnetic field arrow points along the axis, and red arrows squeeze the plasma inward from all sides.")
    f.tex(14, 22, r"\text{Z-pinch}", "start")
    y0 = 110
    f.rect(70, y0 - 28, 460, 56, PLASMA_LIGHT, PLASMA, 2.5, 28)
    f.arrow(110, y0, 500, y0, I_COL, 4, 16); f.tex(300, y0 + 4, r"I", "middle", color=I_COL, bg=True)
    for x in range(100, 520, 70):
        odot(f, x, y0 - 52); otimes(f, x, y0 + 52)
    for x in (135, 275, 415):
        f.arrow(x, y0 - 82, x, y0 - 28, F_COL, 4, 14)
        f.arrow(x, y0 + 82, x, y0 + 28, F_COL, 4, 14)
    f.tex(472, y0 - 52, r"\overline{B}", "start", color=B_COL)
    f.tex(425, y0 - 86, r"\overline{F}", "start", color=F_COL, bg=True)
    f.tex(14, 222, r"\text{theta-pinch}", "start")
    y1 = 310
    f.add(f'<rect x="60" y="{y1 - 44}" width="480" height="88" rx="44" fill="{GLASS}" stroke="{METAL_EDGE}" stroke-width="3"/>')
    f.rect(100, y1 - 18, 400, 36, PLASMA_LIGHT, PLASMA, 2.5, 18)
    for k in range(10):
        x = 92 + k * 46
        f.add(f'<ellipse cx="{x}" cy="{y1}" rx="9" ry="56" fill="none" stroke="{I_COL}" stroke-width="5"/>')
    f.arrow(175, y1 + 4, 176, y1 + 30, I_COL, 5, 18)      # the current runs along the ring: down on the near side, B to the right
    f.tex(244, y1 - 82, r"I\ \text{around the tube}", "start", color=I_COL)
    f.arrow(180, y1, 420, y1, B_COL, 4, 16); f.tex(430, y1 + 2, r"\overline{B}", "start", color=B_COL, bg=True)
    for x in (207, 345):
        f.arrow(x, y1 - 66, x, y1 - 18, F_COL, 4, 14)
        f.arrow(x, y1 + 66, x, y1 + 18, F_COL, 4, 14)
    return f.svg()


FIGURES = {"hero": hero, "current": current, "pinch": pinch, "unstable": unstable, "icf": own("icf"), "energy": own("energy"), "aspect": own("aspect"),
           "shots": shots, "claims": claims, "private": private,
           "nif": photo("nif", "Photograph into the spherical target chamber of the National Ignition Facility.", 1600, 1065)}
