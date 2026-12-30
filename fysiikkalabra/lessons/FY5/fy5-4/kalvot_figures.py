"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange; path and radius ink or muted."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, GOOD_LIGHT, SAND_LIGHT, GRAIN, n
from fbd import FBD, ground, FORCE, VELOCITY, ACCEL

_spec = importlib.util.spec_from_file_location("fy54_page_figures", pathlib.Path(__file__).with_name("figures.py"))
PAGE = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PAGE)

g = 9.81


def pos(cx, cy, R, deg):
    a = math.radians(deg)
    return cx + R * math.cos(a), cy - R * math.sin(a)


def arc(cx, cy, R, d0, d1, k=40):
    return "M" + " L".join(f"{n(x)},{n(y)}" for x, y in (pos(cx, cy, R, d0 + (d1 - d0) * i / k) for i in range(k + 1)))


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    f = Fig("kal54-title", 460, "Auto ympyräradalla ylhäältä: nopeus on radan tangentin suuntainen ja normaalikiihtyvyys osoittaa keskipisteeseen.", size=30)
    cx, cy, R = 240, 260, 170
    f.circle(cx, cy, R, "none", ALUMINIUM, 62)
    f.path(arc(cx, cy, R, 0, 359.9), "none", WHITE, 3, 'stroke-dasharray="14 12"')
    f.circle(cx, cy, 8, INK)
    px, py = pos(cx, cy, R, 30)
    f.line(cx, cy, px, py, MUTED, 2.5, "8 7")
    f.tex(cx + 34, cy - 50, "r", "middle", INK, 44)
    PAGE.car_top(f, px, py, 120, 92, 50)
    a = math.radians(30)
    ux, uy = -math.sin(a), -math.cos(a)
    def v():
        x0, y0 = px + 54 * ux, py + 54 * uy
        f.arrow(x0, y0, x0 + 128 * ux, y0 + 128 * uy, VELOCITY, 8, 26)
        f.tex(x0 + 128 * ux + 44, y0 + 128 * uy + 2, r"\overline{v}", "middle", VELOCITY, 46)
    ix, iy = -math.cos(a), math.sin(a)
    def acc():
        x0, y0 = px + 36 * ix, py + 36 * iy
        f.arrow(x0, y0, x0 + 100 * ix, y0 + 100 * iy, ACCEL, 7, 24)
        f.tex(x0 + 100 * ix - 4, y0 + 100 * iy + 42, r"\overline{a}_\text{n}", "middle", ACCEL, 46)
    step(f, "v", v); step(f, "a", acc)
    return crop(f.svg(), 30, -10, 440, 485)


def _curve_option(fid, label, kind):
    """A road bending left seen from above; the car enters from below and the drawn path is one choice."""
    f = Fig(fid, 330, label, width=400, size=30)
    cx, cy, R = 80, 250, 220
    road = arc(cx, cy, R + 28, -8, 85) + " L" + arc(cx, cy, R - 28, 85, -8)[1:] + " Z"   # filled: the slide's CSS sets every option stroke's width
    f.path(road, ALUMINIUM, METAL_EDGE, 2)
    f.path(arc(cx, cy, R, -8, 85), "none", WHITE, 3, 'stroke-dasharray="12 10"')
    x, y = pos(cx, cy, R, 8)                              # where the grip gives out
    a = math.radians(8)
    tx, ty = -math.sin(a), -math.cos(a)
    out = (math.cos(a), -math.sin(a))
    if kind == "radial":
        ex, ey = x + 92 * out[0], y + 92 * out[1]
        f.line(x, y, ex, ey, INK, 6, "12 8")
        dx, dy = out
    elif kind == "tangent":
        ex, ey = x + 190 * tx, y + 190 * ty
        f.line(x, y, ex, ey, INK, 6, "12 8")
        dx, dy = tx, ty
    else:
        rr = 360 if kind == "wide" else 115
        ccx, ccy = x - rr * out[0], y - rr * out[1]
        d1 = 8 + (32 if kind == "wide" else 115)
        f.path(arc(ccx, ccy, rr, 8, d1), "none", INK, 6, 'stroke-dasharray="12 8"')
        ex, ey = pos(ccx, ccy, rr, d1)
        b = math.radians(d1); dx, dy = -math.sin(b), -math.cos(b)
    f.path(f"M{n(ex + 20 * dx)},{n(ey + 20 * dy)} L{n(ex - 11 * dy)},{n(ey + 11 * dx)} L{n(ex + 11 * dy)},{n(ey - 11 * dx)} Z", INK)
    PAGE.car_top(f, x, y, 98, 62, 34)
    return f.svg()


def opt_radial(): return _curve_option("kal54-oa", "Vaihtoehto: auto liukuu säteen suuntaisesti ulos kaarteesta.", "radial")
def opt_tangent(): return _curve_option("kal54-ob", "Vaihtoehto: auto jatkaa suoraan radan tangentin suuntaan.", "tangent")
def opt_wide(): return _curve_option("kal54-oc", "Vaihtoehto: auto kaartaa yhä mutta loivemmin kuin tie.", "wide")
def opt_tight(): return _curve_option("kal54-od", "Vaihtoehto: auto kaartaa jyrkemmin kuin tie, sisäkaarteeseen.", "tight")


def bars():
    f = Fig("kal54-bars", 460, "Pylväät: 1500 kilogramman auto tarvitsee säteellä 50 metriä nopeudella 10 metriä sekunnissa kitkan 3,0 kilonewtonia "
            "ja nopeudella 20 metriä sekunnissa 12 kilonewtonia. Kuivan asfaltin suurin kitka on 11,8 kilonewtonia.", size=34)
    base, s = 390, 27.0
    f.line(40, base, 560, base, INK, 3)
    for x, F, val, lab in ((150, 3.0, r"3{,}0\,\text{kN}", r"10\,\text{m/s}"), (430, 12.0, r"12\,\text{kN}", r"20\,\text{m/s}")):
        h = F * s
        f.rect(x - 60, base - h, 120, h, "#f2a69c", FORCE, 3, 4)
        f.tex(x, base - h - 30, val, "middle", FORCE, 36)
        f.tex(x, base + 34, lab, "middle", VELOCITY, 36)
    y = base - 11.772 * s
    f.line(40, y, 350, y, INK, 3, "12 8")
    f.tex(190, y - 30, r"\text{suurin kitka}\ 11{,}8\,\text{kN}", "middle", INK, 32, 340)
    return f.svg()


def carousel():
    f = Fig("kal54-carousel", 420, "Tilannekuva ylhäältä: karusellin lattialla seisova laatikko kiertää vastapäivään, ja nopeus on radan tangentin suuntainen.", size=34)
    cx, cy, R = 260, 235, 170
    f.circle(cx, cy, R, SAND_LIGHT, GRAIN, 4)
    f.path(arc(cx, cy, 115, 0, 359.9), "none", MUTED, 2.5, 'stroke-dasharray="9 8"')
    f.circle(cx, cy, 10, IRON, INK, 2.5)
    px, py = pos(cx, cy, 115, 0)
    f.line(cx + 10, cy, px - 26, py, INK, 2.5, "8 7")
    f.tex(cx + 50, cy - 24, "r", "middle", INK, 40)
    f.rect(px - 26, py - 26, 52, 52, ALUMINIUM, INK, 3, 4)
    f.arrow(px, py - 30, px, py - 170, VELOCITY, 6, 20)
    f.tex(px + 28, py - 145, r"\overline{v}", "start", VELOCITY, 44)
    return crop(f.svg(), 80, 35, 370, 390)


def _side(fid, label, m, an, extra=False):
    """A body seen from the side on a level floor, the centre to the left: G, N and static friction to the left."""
    f = Fig(fid, 420, label, size=36)
    G = m * g
    bx, by, w, h = 330, 200, 150, 90
    ground(f, 130, 500, by + h / 2)
    wrong = "a separate 'centripetal force' arrow: it is the sum of the forces (here the friction), not a force of its own" if extra else None
    d = FBD(f, 140 / G, body=(bx, by, w, h), m=None if wrong else m, a=None if wrong else (-an, 0), wrong=wrong)
    d.force("G", (0, -G), (bx, by), "gravity", lab=(28, -4))
    d.force("N", (0, G), (bx + 40, by + h / 2), "normal", surface=0, lab=(30, 8))
    d.force("F_mu", (-m * an, 0), (bx - w / 2, by + h / 2), "friction", surface=0, lab=(-10, 30))
    if extra:
        d.force("F_k", (-m * an, 0), (bx - w / 2, by - 8), "other", tex=r"\overline{F}_\text{keskeis}", lab=(-30, -30))
    d.draw()
    d.motion(r"\overline{a}_\text{n}", (-1, 0), (bx - 20, by - h / 2 - 66), 80)
    return f.svg()


def box_fbd():
    svg = _side("kal54-boxf", "Voimakuvio sivulta: laatikko suorakulmiona. Paino G keskipisteestä alas, lattian tukivoima N alapinnasta ylös yhtä pitkänä "
                "ja lepokitka vasemmalle kohti karusellin keskipistettä.", 10.0, 3.0)
    return crop(svg, 110, 50, 420, 320)


def car_fbd():
    """The worked example's force diagram with the centre to the left, as in the example's situation picture."""
    m, v, r = 1200.0, 15.0, 45.0
    svg = _side("kal54-carf", "Auton voimakuvio takaa katsottuna. Kaarteen keskipiste on vasemmalla. Paino G alas, tien tukivoima N ylös "
                "yhtä pitkänä ja kitkavoima vasemmalle kohti keskipistettä, noin puolet painon pituudesta. Kiihtyvyys a n vasemmalle. "
                "Akselit: x vasemmalle kohti keskipistettä ja y ylös.", m, v * v / r)
    f = Fig("kal54-carax", 420, "", size=34)
    f.tex(96, 40, r"\text{kohti keskipistettä}", "start", MUTED, 30, 320)
    ax, ay, L = 530, 362, 46
    f.arrow(ax, ay, ax - L, ay, MUTED, 2, 10); f.arrow(ax, ay, ax, ay - L, MUTED, 2, 10)
    f.tex(ax - L - 16, ay, "x", "middle", MUTED); f.tex(ax, ay - L - 28, "y", "middle", MUTED)
    extra = f.svg()
    inner = extra[extra.index(">", extra.index("<svg")) + 1:extra.rindex("</svg>")]
    inner = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", "", inner, flags=re.S)
    return crop(svg.replace("</svg>", inner + "</svg>"), 80, 12, 490, 378)


def wrong_fbd():
    svg = _side("kal54-wrongf", "Voimakuvio autosta takaa kaarteessa: paino G alas, tukivoima N ylös sekä vasemmalle kaksi nuolta, F µ ja F keskeis.", 1000.0, 4.0, extra=True)
    return crop(svg, 80, 50, 450, 320)


def car_curve():
    f = Fig("kal54-curve", 420, "Tilannekuva ylhäältä: auto ajaa vasemmalle kaartuvassa kaarteessa, jonka säde on 45 metriä, nopeudella 54 kilometriä tunnissa.", size=32)
    cx, cy, R = 80, 250, 270
    f.path(arc(cx, cy, R, -35, 48), "none", ALUMINIUM, 76)
    f.path(arc(cx, cy, R, -35, 48), "none", WHITE, 3, 'stroke-dasharray="14 12"')
    f.circle(cx, cy, 8, INK)
    f.line(cx, cy, cx + R - 30, cy, INK, 2.5, "8 7")
    f.tex(cx + 115, cy - 28, r"r = 45\,\text{m}", "middle", INK, 34, 220)
    f.tex(cx - 6, cy + 40, r"\text{keskipiste}", "start", INK, 30)
    PAGE.car_top(f, cx + R, cy, 90, 82, 46)
    f.arrow(cx + R, cy - 48, cx + R, cy - 170, VELOCITY, 7, 22)
    f.tex(cx + R + 20, cy - 130, r"54\,\text{km/h}", "start", VELOCITY, 34, 220)
    return crop(f.svg(), 60, 30, 450, 390)


def bump():
    f = Fig("kal54-bump", 420, "Tilannekuva sivulta: auto ajaa nyppylän huipun yli nopeudella 14 metriä sekunnissa; nyppylän kaaren säde on 40 metriä.", size=34)
    cx, cy, R = 300, 470, 300
    f.path(arc(cx, cy, R, 40, 140) + " Z", SAND_LIGHT, GRAIN, 3)
    PAGE.car_side(f, cx, cy - R + 1, 1.6)
    f.arrow(cx + 76, cy - R - 40, cx + 200, cy - R - 40, VELOCITY, 7, 22)
    f.tex(cx + 150, cy - R - 76, r"14\,\text{m/s}", "middle", VELOCITY, 36, 220)
    f.line(cx, cy - R + 8, cx, 420, INK, 2.5, "9 8")
    f.tex(cx + 24, 300, r"r = 40\,\text{m}", "start", INK, 36, 220)
    return crop(f.svg(), 60, 40, 480, 390)


def bump_fbd():
    m, an = 1400.0, 14 ** 2 / 40
    G = m * g
    f = Fig("kal54-bumpf", 420, "Voimakuvio: auto suorakulmiona. Paino G keskipisteestä alas ja tien tukivoima N alapinnasta ylös, noin puolet painosta. "
            "Oranssi kiihtyvyys osoittaa alas.", size=38)
    bx, by, w, h = 270, 215, 190, 80
    ground(f, 90, 450, by + h / 2)
    d = FBD(f, 160 / G, body=(bx, by, w, h), m=m, a=(0, -an))
    d.force("G", (0, -G), (bx, by), "gravity", lab=(-34, -6))
    d.force("N", (0, m * (g - an)), (bx + 30, by + h / 2), "normal", surface=0, lab=(34, 30))
    d.draw()
    d.motion(r"\overline{a}_\text{n}", (0, -1), (bx + 150, by - 100), 90, lab=(30, 0))
    return crop(f.svg(), 80, 70, 410, 320)


def _label(svg, tex, **attrs):
    """Move or widen one label of a page figure (the page's figure stays as it is)."""
    for m in re.finditer(r'<foreignObject x="([\d.]+)" y="(-?[\d.]+)" width="([\d.]+)"(?:(?!</foreignObject>).)*', svg):
        if tex not in m[0]: continue
        new = m[0]
        x, y, w = float(m[1]), float(m[2]), float(m[3])
        new = new.replace(f'x="{m[1]}" y="{m[2]}" width="{m[3]}"', f'x="{x + attrs.get("dx", 0):g}" y="{y + attrs.get("dy", 0):g}" width="{w + attrs.get("dw", 0):g}"', 1)
        return svg[:m.start()] + new + svg[m.end():]
    raise AssertionError(tex)


def kaarre():
    """The page's figure with its two headings higher, clear of the road."""
    svg = _label(_label(PAGE.kaarre(), figlib.TEXTS.get("tilannekuva ylhäältä", "tilannekuva"), dy=-20), figlib.TEXTS.get("voimakuvio takaa", "voimakuvio"), dy=-20)
    svg = _label(svg, r"\overline{a}_\text{n}", dx=-20)       # the road's edge ran through the subscript
    return crop(svg, 0, -24, 600, 404)


def kuvaaja():
    """The page's graph with room for the two radius labels on one line each."""
    svg = _label(_label(PAGE.kuvaaja(), "= 50", dw=80), "= 100", dw=80)
    return crop(svg, 0, 0, 650, 360)


FIGURES = {"car-fbd": car_fbd, "kaarre": kaarre, "kuvaaja": kuvaaja, "title": title, "opt-radial": opt_radial, "opt-tangent": opt_tangent, "opt-wide": opt_wide, "opt-tight": opt_tight,
           "bars": bars, "carousel": carousel, "box-fbd": box_fbd, "wrong-fbd": wrong_fbd, "car-curve": car_curve, "bump": bump, "bump-fbd": bump_fbd}
