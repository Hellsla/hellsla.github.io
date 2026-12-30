"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
rays and graph curves #e64980, the electric field #8a5f22, polariser film grey with lines along its transmission axis."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, COLD_LIGHT, n

_spec = importlib.util.spec_from_file_location("fy715_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RAY, EF, FILM = page.RAY, page.EF, page.FILM


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    """The page's opening illustration around the sunglasses, the lake continued downwards so that it fills the box."""
    svg = page.hero().replace('cx="1010"', 'cx="850"')
    extra = f'<rect x="0" y="599" width="1200" height="161" fill="{WATER}"/>' + "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="4" fill="{WHITE}" fill-opacity="0.85"/>'
        for x, y, r in ((330, 625, 60), (520, 690, 80), (760, 640, 50), (880, 715, 70), (400, 730, 45), (650, 725, 35)))
    return crop(svg.replace("</svg>", extra + "</svg>"), 240, 0, 720, 750)


def _nowrap(svg):
    """A label of the page's figure that the slide draws larger stays on one line."""
    return svg.replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def sheets():
    """The page's figure with the divider ending inside its panel."""
    svg, k = re.subn(r'(<line x1="300" y1="24" x2="300" )y2="300"', r'\1y2="240"', page.sheets())
    assert k == 1
    svg, k = re.subn(r'(<rect x="14" y="14" width="572" height="236" rx="10" )fill="#ffffff"', r'\1fill="none"', svg)  # no white panel
    assert k == 1
    return _nowrap(svg)


def polariser():
    return _nowrap(page.polariser())


def brewster():
    """The page's figure with the air label above the incoming ray and the normal starting below the top label."""
    svg = _nowrap(page.brewster())
    svg, k = re.subn(r'(<foreignObject x="24" y=")125\.5(")', r'\g<1>22\2', svg)
    assert k == 1
    svg, k = re.subn(r'(<line x1="300" )y1="30"', r'\1y1="58"', svg)
    assert k == 1
    return svg


def _opt(fid, label, pts):
    f = Fig(fid, 420, label, width=440, size=40)
    x0, y0, x1, y1 = 80, 340, 390, 110
    f.line(x0, y0, x1 + 25, y0, INK, 3)
    f.line(x0, y0, x0, y1 - 25, INK, 3)
    X = lambda t: x0 + (x1 - x0) * t / 90
    Y = lambda v: y0 + (y1 - y0) * v
    f.line(x0, Y(1), x1, Y(1), RULE, 2, "8 7")
    f.path("M" + " L".join(f"{n(X(t))},{n(Y(v))}" for t, v in pts), "none", RAY, 6)
    f.tex(x0 - 14, Y(1), "1", "end", INK, 40, 40)
    f.tex(x0 - 14, y0, "0", "end", INK, 40, 40)
    f.tex(X(90), y0 + 40, r"90^\circ", "middle", INK, 40, 90)
    f.tex((x0 + X(90)) / 2 - 10, y0 + 40, r"\theta", "middle", INK, 40, 40)
    f.tex(x0 + 22, y1 - 50, r"I : I_1", "start", INK, 40, 140)
    return f.svg()


_L = "Kuvaaja: läpi tuleva intensiteetti kulman theeta funktiona nollasta 90 asteeseen. "


def opt_a():
    return _opt("kal715-a", _L + "Suora laskee arvosta 1 nollaan.", [(0, 1), (90, 0)])


def opt_b():
    return _opt("kal715-b", _L + "Vaakasuora viiva arvossa 1.", [(0, 1), (90, 1)])


def opt_c():
    return _opt("kal715-c", _L + "Käyrä laskee aluksi loivasti, sitten jyrkemmin nollaan.",
                [(t, math.cos(math.radians(t)) ** 2) for t in range(0, 91, 2)])


def opt_d():
    return _opt("kal715-d", _L + "Käyrä putoaa heti puoleen ja pysyy siinä.", [(0, 1), (3, .5), (90, .5)])


def states():
    f = Fig("kal715-states", 560, "Säteen suunnasta katsottuna: polarisoimattomassa valossa sähkökenttä värähtelee moneen "
            "suuntaan, lineaarisesti polarisoituneessa vain yhteen suuntaan.", width=580, size=36)
    for y, dirs in ((135, (0, 30, 60, 90, 120, 150)), (415, (0,))):
        f.circle(130, y, 105, GLASS, INK, 3)
        for a in dirs:
            page.dbl(f, 130, y, math.sin(math.radians(a)), -math.cos(math.radians(a)), 86, w=4, head=15)
        f.circle(130, y, 6, INK)
    f.tex(270, 135, r"\text{polarisoimaton}", "start", INK, 36, 300)
    f.tex(270, 415, r"\text{polarisoitunut}", "start", INK, 36, 300)
    return f.svg()


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")

def three():
    f = Fig("kal715-three", 500, "Vinosti sivulta: lampun valo ja kolme polarisaattoria peräkkäin. Ensimmäisen "
            "läpäisysuunta on pystysuora, keskimmäisen 45 asteen kulmassa ja viimeisen vaakasuora.", width=600, size=40)
    y = 250
    page.lamp(f, 46, y)
    f.line(78, y, 180, y, RAY, 6)
    step(f, "a", lambda: (f.line(180, y, 330, y, RAY, 4), f.line(330, y, 480, y, RAY, 2.5), f.line(480, y, 560, y, RAY, 1.2)))
    for k, (x, a) in enumerate(((180, 0), (330, 45), (480, 90))):
        page.disc(f, x, y, 115, a, f"kal715t-{k}")
        t = math.radians(a)
        f.line(x - 115 * math.sin(t) * page.SQ, y + 115 * math.cos(t), x + 115 * math.sin(t) * page.SQ, y - 115 * math.cos(t), INK, 4)
        f.tex(x, 90, r"\text{P}_%d" % (k + 1), "middle", INK, 40, 80)
        f.tex(x, 420, r"%d^\circ" % a, "middle", INK, 40, 90)
    return f.svg()


def lens():
    f = Fig("kal715-lens", 480, "Säteen suunnasta katsottuna: häikäisyn värähtely on vaakasuuntaista, ja lasin "
            "läpäisysuunta on pystysuora.", width=520, size=36)
    cx, cy = 260, 210
    f.circle(cx, cy, 150, GLASS, INK, 3)
    f.line(cx, cy - 140, cx, cy + 140, INK, 5, "14 10")
    page.dbl(f, cx, cy, 1, 0, 125, w=6, head=20)
    f.tex(cx, 30, r"\text{läpäisysuunta}", "middle", INK, 36, 300)
    f.tex(cx, 410, r"\text{häikäisyn värähtely}", "middle", EF, 36, 420)
    return f.svg()


def _two(f, y):
    page.lamp(f, 46, y)
    f.line(78, y, 590, y, RAY, 3)
    for k, (x, a) in enumerate(((210, 0), (420, 30))):
        page.disc(f, x, y, 105, a, f"{f._kid}-{k}")
        t = math.radians(a)
        f.line(x - 105 * math.sin(t) * page.SQ, y + 105 * math.cos(t), x + 105 * math.sin(t) * page.SQ, y - 105 * math.cos(t), INK, 4)


def ex1(kid="kal715e"):
    f = Fig("kal715-ex1", 500, "Vinosti sivulta: polarisoimaton valo, intensiteetti 720 wattia neliömetriä kohti, kulkee "
            "kahden polarisaattorin läpi. Läpäisysuuntien välinen kulma on 30 astetta.", width=600, size=36)
    f._kid = kid
    _two(f, 250)
    f.tex(20, 70, r"I_0 = 720\,\text{W/m}^2", "start", INK, 36, 300)
    f.tex(315, 420, r"I_1 = \,?", "middle", INK, 36, 160)
    f.tex(520, 420, r"I_2 = \,?", "middle", INK, 36, 160)
    f.tex(420, 100, r"\theta = 30^\circ", "middle", INK, 36, 200)
    return f.svg()


def ex1_solution():
    return ex1("kal715r")


def _brew(fid, solved):
    label = "Sivulta: valo tulee ilmasta levyn pintaan, osa heijastuu ja osa taittuu levyyn. Kulmat mitataan normaalista."
    f = Fig(fid, 500, label, width=600, size=36)
    ys, hx = 250, 260
    aB, a2 = math.radians(60), math.radians(30)
    f.rect(10, ys, 580, 240, COLD_LIGHT)
    f.line(10, ys, 590, ys, INK, 3)
    page.normal(f, hx, 30, hx, 405)
    L = 230
    page.ray(f, [(hx - L * math.sin(aB), ys - L * math.cos(aB)), (hx, ys)], w=4, arrow_at=0)
    page.ray(f, [(hx, ys), (hx + L * math.sin(aB), ys - L * math.cos(aB))], w=4, arrow_at=0)
    page.ray(f, [(hx, ys), (hx + L * math.sin(a2), ys + L * math.cos(a2))], w=4, arrow_at=0)
    page.arc(f, hx, ys, 65, -150, -90, w=3)
    page.arc(f, hx, ys, 100, 60, 90, w=3)
    f.tex(hx - 40, ys - 115, r"60{,}0^\circ" if solved else r"\alpha_\text{B} = \,?", "end", INK, 36, 180)
    f.tex(20, ys - 40, r"\text{ilma}", "start", INK, 36, 90)
    f.tex(20, ys + 200, r"\text{levy},\ n_2" + (r" \approx 1{,}73" if solved else r" = \,?"), "start", INK, 36, 240)
    if solved:
        r1 = (math.sin(aB), -math.cos(aB)); r2 = (math.sin(a2), math.cos(a2)); s = 32
        f.path(f"M{n(hx + r1[0] * s)},{n(ys + r1[1] * s)} L{n(hx + (r1[0] + r2[0]) * s)},{n(ys + (r1[1] + r2[1]) * s)} "
               f"L{n(hx + r2[0] * s)},{n(ys + r2[1] * s)}", "none", INK, 3)
        f.tex(hx + 52, ys + 34, r"90^\circ", "start", INK, 36, 90)
    f.tex(hx + 140, ys + 130, r"\alpha_2 = 30{,}0^\circ", "start", INK, 36, 180)
    return f.svg()


def ex2():
    return _nowrap(_brew("kal715-ex2", False))


def ex2_solved():
    return _nowrap(_brew("kal715-ex2s", True))


def head():
    f = Fig("kal715-head", 520, "Polaroidut lasit kahdessa asennossa: pää pystyssä ja pää kallistettuna 90 astetta. "
            "Heijastuneen valon värähtely on vaakasuuntaista.", width=520, size=36)
    def pair(cx, cy, vertical):
        for d in (-62, 62):
            x, y = (cx + d, cy) if vertical else (cx, cy + d)
            f.circle(x, y, 52, GLASS, INK, 7)
        f.add('<g class="f" data-f="k">')
        for d in (-62, 62):
            x, y = (cx + d, cy) if vertical else (cx, cy + d)
            f.line(x - (0 if vertical else 45), y - (45 if vertical else 0), x + (0 if vertical else 45), y + (45 if vertical else 0), INK, 5, "12 8")
        f.add("</g>")
    pair(135, 150, True)
    pair(390, 150, False)
    f.tex(135, 305, r"\text{pää pystyssä}", "middle", INK, 36, 250)
    f.tex(390, 305, r"90^\circ\ \text{kallellaan}", "middle", INK, 36, 250)
    page.dbl(f, 260, 390, 1, 0, 130, w=6, head=20)
    f.tex(260, 450, r"\text{häikäisyn värähtely}", "middle", EF, 36, 420)
    return f.svg()


def components():
    """The page's figure with the name of the transmission axis above the end of its line: beside it, it reaches the edge."""
    spec = importlib.util.spec_from_file_location("fy715_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.components()
    name = figlib.TEXTS.get("läpäisysuunta", "läpäisysuunta")
    m = next(m for m in re.finditer(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S)
             if "{%s}" % name in m[0])
    x, y, w = float(m[1]), float(m[2]), float(m[3])
    moved = m[0].replace(f' x="{m[1]}"', f' x="{x - w / 2 - 8:g}"', 1).replace(f' y="{m[2]}"', f' y="{y - 34:g}"', 1).replace("justify-content:flex-start", "justify-content:center")
    return svg[:m.start()] + moved + svg[m.end():]


FIGURES = {"components": components, "title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "states": states, "three": three,
           "lens": lens, "ex1": ex1, "ex1-solution": ex1_solution, "sheets": sheets, "polariser": polariser,
           "brewster": brewster, "ex2": ex2, "ex2-solved": ex2_solved, "head": head}
