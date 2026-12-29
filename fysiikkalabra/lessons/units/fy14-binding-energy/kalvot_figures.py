"""Pictures of the slide deck of fy14-binding-energy (work queue 120): new drawings beside the page's own figures. Facts and
numbers are the page's own. Forces red and starting at the body, velocities blue, magnetic field green."""
import importlib.util, math, pathlib
from figlib import Fig, INK, COLD, HOT, GOOD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14be_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FOCUS = "#7a5200"


def tex(f, x, y, s, size=34, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def unwrapped(name):
    """The page's own drawing; on a slide its labels stay on one line (the slide's type is wider than the page's)."""
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def arrow(f, x0, y0, x1, y1, colour, w=7, head=22):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def ring(f, x, y, r, colour=FOCUS, w=7, dash=""):
    f.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
import base64, json

DATA = json.loads((pathlib.Path(__file__).resolve().parents[3] / "assets/units/fy14/data/nuclides.json").read_text(encoding="utf-8"))
BA = {x["id"]: (x["A"], x["be_per_A_MeV"]) for x in DATA["nuclides"]}


def he(f, pre, x, y, r, loose=False):
    at = ((-70, -55), (65, -65), (-55, 60), (75, 50)) if loose else ((-r * .75, -r * .75), (r * .75, -r * .75), (-r * .75, r * .75), (r * .75, r * .75))
    for (dx, dy), k in zip(at, "pnnp"): page.nucleon(f, pre, x + dx, y + dy, r, k)


def pmass():
    f = Fig("fy14be-kv-pm", 360, "Left: two protons and two neutrons far apart. Right: the same four packed into a helium-4 nucleus. A question mark between them.", width=1000)
    page.nucleon_defs(f, "fy14be-kp")
    he(f, "fy14be-kp", 200, 140, 40, True); he(f, "fy14be-kp", 800, 140, 40)
    tex(f, 500, 140, r"m_1 \;?\; m_2", 56, w=360, h=100)
    tex(f, 200, 315, r"m_1:\ 2\,\text{p} + 2\,\text{n apart}", 38, w=440); tex(f, 800, 315, r"m_2:\ {}^{4}\text{He nucleus}", 38, w=400)
    return f.svg()


def tea():
    f = Fig("fy14be-kv-tea", 420, "A cup of tea, 0.25 kg of water, heated from 20 to 80 degrees Celsius with about 63 kJ of energy.", width=1000)
    f.path("M330,130 H640 L615,360 Q610,385 585,385 H385 Q360,385 355,360 Z", WHITE, INK, 6)
    f.path("M343,200 H627 L610,355 Q606,370 590,370 H380 Q364,370 360,355 Z", "#c9893a", INK, 2)
    f.path("M640,180 C750,170 740,300 625,300", "none", INK, 14)
    for x in (420, 490, 560): f.path(f"M{x},115 c-25,-30 25,-50 0,-85", "none", MUTED, 5)
    arrow(f, 130, 290, 320, 290, FOCUS, 18, 46)
    tex(f, 160, 230, r"+63\,\text{kJ}", 48); tex(f, 860, 180, r"0.25\,\text{kg water}", 42); tex(f, 860, 270, r"20\,{}^\circ\text{C} \to 80\,{}^\circ\text{C}", 42, w=320)
    return f.svg()


def unit():
    f = Fig("fy14be-kv-u", 320, "One atomic mass unit corresponds to the energy 931.5 MeV.", width=1000)
    f.circle(190, 150, 110, "#e9e4d8", INK, 4); tex(f, 190, 150, r"1\,\text{u}", 80)
    arrow(f, 340, 150, 560, 150, FOCUS, 14, 40); tex(f, 450, 95, r"\cdot\, c^2", 56)
    f.rect(590, 75, 380, 150, "none", FOCUS, 7, 18); tex(f, 780, 150, r"931.5\,\text{MeV}", 68, w=380, h=100)
    tex(f, 190, 295, r"1.661 \cdot 10^{-27}\,\text{kg}", 36, w=400); tex(f, 780, 295, r"1.492 \cdot 10^{-10}\,\text{J}", 36, w=400)
    return f.svg()


def he4():
    f = Fig("fy14be-kv-he", 420, "A helium-4 nucleus of two protons and two neutrons, atomic mass 4.002603 u.", width=520)
    page.nucleon_defs(f, "fy14be-kh")
    he(f, "fy14be-kh", 260, 180, 75)
    tex(f, 260, 385, r"{}^{4}_{2}\text{He: } 4.002603\,\text{u}", 40, w=500)
    return f.svg()


def twofe():
    f = Fig("fy14be-kv-fe", 340, "Two iron-56 nuclei, an arrow and one large nucleus with mass number 112 marked with a question mark.", width=1100)
    page.nucleon_defs(f, "fy14be-kf")
    kinds = ["p" if (i * 26) % 56 < 26 else "n" for i in range(56)]
    page.blob(f, "fy14be-kf", 150, 140, 17, kinds); tex(f, 310, 140, "+", 60, w=60); page.blob(f, "fy14be-kf", 470, 140, 17, kinds)
    tex(f, 660, 140, r"\to", 64, w=100)
    f.circle(900, 140, 130, "#e9e4d8", INK, 3); tex(f, 900, 140, "?", 100)
    tex(f, 150, 310, r"{}^{56}\text{Fe}", 44); tex(f, 470, 310, r"{}^{56}\text{Fe}", 44); tex(f, 900, 310, r"A = 112", 44)
    return f.svg()


def _curve(marks, key):
    f = Fig("fy14be-kv-" + key, 560, "Binding energy per nucleon against mass number: a steep rise for light nuclei, a peak of 8.79 MeV near iron, then a slow fall to uranium.", width=1200)
    X = lambda a: 110 + a * 4.35
    Y = lambda b: 480 - b * 48
    f.line(110, 480, 1185, 480, INK, 4); f.line(110, 480, 110, 20, INK, 4)
    for b in (2, 4, 6, 8):
        f.line(100, Y(b), 110, Y(b), INK, 4); tex(f, 65, Y(b), str(b), 32, w=70)
        f.line(110, Y(b), 1180, Y(b), "#e3dccb", 2)
    for a in (50, 100, 150, 200):
        f.line(X(a), 480, X(a), 490, INK, 4); tex(f, X(a), 515, str(a), 32, w=90)
    tex(f, 230, 20, r"B/A\ (\text{MeV})", 36, w=230); tex(f, 1140, 545, r"A", 36, w=60)
    ids = ["H-2", "H-3", "He-4", "Li-6", "Li-7", "Be-9", "B-11", "C-12", "O-16", "Ne-20", "Mg-24", "Si-28", "S-32", "Ca-40", "Fe-56", "Kr-84",
           "Zr-94", "Sn-120", "Ba-141", "Nd-142", "Au-197", "Pb-208", "Th-232", "U-235", "U-238"]
    f.path("M" + " L".join(f"{X(BA[i][0]):.1f},{Y(BA[i][1]):.1f}" for i in ids), "none", "#355f8a", 6)
    for i in ids: f.circle(X(BA[i][0]), Y(BA[i][1]), 7, "#355f8a")
    for i, label, dx, dy in marks:
        x, y = X(BA[i][0]), Y(BA[i][1]); ring(f, x, y, 17, FOCUS, 6); tex(f, x + dx, y + dy, label, 34, w=340)
    return f.svg()


def curve():
    return _curve((("H-2", r"{}^{2}\text{H: }1.11", 150, 0), ("He-4", r"{}^{4}\text{He: }7.07", 160, 40),
                   ("Fe-56", r"{}^{56}\text{Fe: }8.79", 90, 55), ("U-235", r"{}^{235}\text{U: }7.59", -90, 70)), "curve")


def curve_fe():
    return _curve((("Fe-56", r"\text{iron: the peak}", 90, 55),), "curvefe")


def meitner():
    data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / "assets/units/fy14/pics/meitner.jpg").read_bytes()).decode()
    return ('<svg viewBox="0 0 960 1255" role="img" aria-label="Black-and-white photograph of Lise Meitner in front of bookshelves, a book in her hands.">'
            f'<image href="data:image/jpeg;base64,{data}" x="0" y="0" width="960" height="1255"/></svg>')


def calc():
    f = Fig("fy14be-kv-calc", 210, "A student's calculation of the binding energy of helium-4, giving 27.3 MeV.", width=1400)
    f.rect(20, 10, 1360, 190, "none", METAL_EDGE, 4, 16)
    tex(f, 700, 65, r"\Delta m = 2 \cdot 1.007276\,\text{u} + 2 \cdot 1.008665\,\text{u} - 4.002603\,\text{u} = 0.029279\,\text{u}", 40, w=1340)
    tex(f, 700, 148, r"B = 27.3\,\text{MeV}", 48, w=600)
    return f.svg()


def qbars():
    """The page's chart with the fission panel's Q moved clear of the column's number."""
    s = unwrapped("qbars")()
    for a, b in (('viewBox="0 0 600 400"', 'viewBox="0 0 640 400"'), ('x2="570" y2="125"', 'x2="610" y2="125"'),
                 ('M560,125 V105', 'M600,125 V105'), ('x="564" y="99.5"', 'x="610" y="99.5"')):
        assert a in s, a
        s = s.replace(a, b)
    return s


FIGURES = {"pmass": pmass, "tea": tea, "unit": unit, "he4": he4, "twofe": twofe, "curve": curve, "curve-fe": curve_fe, "meitner": meitner, "calc": calc,
           "ladder": unwrapped("ladder"), "qbars": qbars}
