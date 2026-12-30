"""Figures only the lesson slides of fy4-4 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures
and force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange, net force a hollow green arrow."""
import importlib.util
import pathlib
import re
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, SAND, SAND_DARK, GRAIN, IRON, ALUMINIUM, METAL_EDGE, COPPER
from fbd import FBD, ground, hollow_arrow, open_head, FORCE, VELOCITY, ACCEL, NET
from herolib import grad

g = 9.81


def _page():
    spec = importlib.util.spec_from_file_location("fy44_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _arrow(f, x1, y1, x2, y2, color, w=6, head=20):
    f.arrow(x1, y1, x2, y2, color, w, head)


def title():
    """Two identical timber trucks, the loaded one below; the net force and the masses appear one by one. No acceleration:
    a later slide asks for that prediction."""
    page = _page()
    f = Fig("kal44-title", 600, "Kaksi samanlaista puutavara-autoa, ylempi tyhjä ja alempi lastattu. Kumpaankin vaikuttaa sama kokonaisvoima.", size=34)
    for yg, loaded, pre in ((250, False, "kal44-e"), (530, True, "kal44-l")):
        f.add(f'<g transform="translate(40,{yg}) scale(0.66) translate(0,{-yg})">')
        page._truck(f, 500, yg, loaded, pre)
        f.add("</g>")
        f.line(20, yg + 2, 580, yg + 2, INK, 3)
    f.add('<g class="f" data-f="F">')
    for y in (170, 450):
        hollow_arrow(f, 402, y, 492, y)
        f.tex(540, y, r"\Sigma\overline{F}", "middle", NET, 38)
    f.add('</g><g class="f" data-f="m">')
    f.tex(150, 68, r"\text{pieni } m", "middle", INK, 36)
    f.tex(150, 348, r"\text{suuri } m", "middle", INK, 36)
    f.add('</g>')
    return f.svg()


def _cart(f, x, y, w=150, load=0):
    """A lab cart standing on a track at height y, its middle at x; load: weights on it."""
    for k in range(load):
        f.rect(x - 36, y - 86 - 26 * k, 72, 24, IRON, INK, 2.5, 4)
    f.rect(x - w / 2, y - 62, w, 38, SAND_LIGHT, INK, 3, 6)
    for dx in (-w / 2 + 28, w / 2 - 28):
        f.circle(x + dx, y - 16, 16, INK); f.circle(x + dx, y - 16, 6, ALUMINIUM)


def _track(f, y, x1=15, x2=585):
    f.rect(x1, y, x2 - x1, 12, ALUMINIUM, INK, 2.5, 3)


def cart():
    f = Fig("kal44-cart", 340, "Tilannekuva: laboratoriokärry radalla, ja naru vetää sitä oikealle.", size=34)
    _track(f, 240)
    _cart(f, 190, 240)
    f.line(265, 197, 535, 197, GRAIN, 4)
    f.rect(532, 172, 40, 68, IRON, INK, 2.5, 5)
    f.tex(400, 164, r"\text{naru}", "middle")
    f.tex(190, 290, r"\text{kärry}", "middle")
    return f.svg()


def carts():
    f = Fig("kal44-carts", 520, "Tilannekuva: kaksi kärryä radalla, massat 0,50 ja 1,0 kilogrammaa. Kumpaankin vaikuttaa sama kokonaisvoima "
            "3,0 newtonia. Kevyemmän kiihtyvyys on kaksinkertainen.", size=38)
    for y, load, m, L, a in ((200, 0, r"0{,}50", 220, r"6{,}0"), (450, 2, r"1{,}0", 110, r"3{,}0")):
        _track(f, y)
        _cart(f, 110, y, 150, load)
        f.tex(110, y + 46, m + r"\,\text{kg}", "middle")
        f.line(230, y - 44, 230 + L - 2, y - 44, ACCEL, 6); open_head(f, 230 + L, y - 44, 1, 0, ACCEL, 6, 22)
        f.tex(230, y - 92, rf"a = {a}\,\text{{m/s}}^2", "start", ACCEL, 38, 330)
    return f.svg()


def carts_fbd():
    """The same two carts as force diagrams, one scale: weight, the track's normal force and the pull 3,0 N."""
    f = Fig("kal44-cartsf", 570, "Voimakuviot samassa mittakaavassa: kummankin kärryn narun voima T on yhtä pitkä. Raskaamman kärryn paino ja "
            "tukivoima ovat kaksi kertaa niin pitkät ja kumoavat toisensa.", size=38)
    for cx, m, a in ((140, 0.50, 6.0), (430, 1.0, 3.0)):
        G = m * g; cy = 250
        d = FBD(f, 20.0, body=(cx - 20, cy, 100, 54), m=m, a=(a, 0))
        d.force("G", (0, -G), (cx - 20, cy), "gravity", lab=(-28, 0))
        d.force("N", (0, G), (cx + 8, cy + 27), "normal", surface=0, lab=(28, 6))
        d.force("T", (3.0, 0), (cx + 30, cy), "tension", rope=(1, 0), lab=(24, -8))
        d.draw()
    f.tex(130, 520, r"0{,}50\,\text{kg}", "middle")
    f.tex(420, 520, r"1{,}0\,\text{kg}", "middle")
    return f.svg()


def two_carts():
    """Two carts of the same mass, the same scale: the net force (hollow green, beside the cart, B 820) is 4 N and 8 N, the
    acceleration (orange, open head, above the cart) 2 m/s² and, with the answer, 4 m/s²; "a = ?" goes when it comes."""
    f = Fig("kal44-two", 560, "Tilannekuva: kaksi samanmassaista vaunua radalla. Vaunuun A vaikuttaa 4 newtonin ja vaunuun B "
            "8 newtonin kokonaisvoima, jonka nuoli on kaksi kertaa niin pitkä. Vaunun A kiihtyvyys tunnetaan, vaunun B kiihtyvyyttä kysytään.", size=36)
    for y, name, F, a in ((225, "A", 4, 2), (500, "B", 8, 4)):
        _track(f, y)
        _cart(f, 110, y, 150, 0)
        mid = y - 43
        L, La = 30 * F, 40 * a
        f.tex(24, y - 172, rf"\text{{Vaunu {name}}}", "start", INK, 36, 220)
        hollow_arrow(f, 215, mid, 215 + L, mid, NET, 16, 38, 32)
        f.tex(215, mid - 40, rf"\Sigma F = {F}\,\text{{N}}", "start", NET, 36, 260)
        if name == "B": f.add('<g class="f" data-f="v">')
        f.line(110, y - 130, 110 + La - 2, y - 130, ACCEL, 6); open_head(f, 110 + La, y - 130, 1, 0, ACCEL, 6, 22)
        f.tex(128 + La, y - 134, r"\overline{a}", "start", ACCEL, 36, 80)
        if name == "B": f.add("</g>")
        f.tex(150, y + 44, r"m = 2\,\text{kg}", "middle", INK, 36, 280)
        value = rf"a = {a}\,\text{{m/s}}^2"
        if name == "A": f.tex(430, y + 44, value, "middle", ACCEL, 36, 280)
        else:
            f.add('<g class="kv-gone">'); f.tex(430, y + 44, r"a = \,?", "middle", ACCEL, 36, 280); f.add('</g><g class="f" data-f="v">')
            f.tex(430, y + 44, value, "middle", ACCEL, 36, 280); f.add("</g>")
    return f.svg()


def graph():
    """The page's (ΣF, a) graph with labels for the back row."""
    f = Fig("kal44-graph", 520, "Kuvaaja: kiihtyvyys kokonaisvoiman funktiona. Kaksi suoraa origon kautta: massalla 0,50 kg jyrkempi, "
            "massalla 1,0 kg puolet loivempi.", size=36)
    ax = Axes(f, (90, 430), (400, 80), x=(0, 3), y=(0, 6), xticks=[0, 1, 2, 3], yticks=[2, 4, 6],
              xlabel=r"\Sigma F\ (\text{N})", ylabel=r"a\ (\text{m/s}^2)")
    ax.line([(0, 0), (3, 6)], INK)
    ax.line([(0, 0), (3, 3)], COPPER)
    for F in (1, 2, 3):
        ax.point(F, F / 0.50, INK); ax.point(F, F / 1.0, COPPER)
    f.tex(300, 120, r"0{,}50\,\text{kg}", "end", INK, 36)
    f.tex(440, 300, r"1{,}0\,\text{kg}", "middle", COPPER, 36)
    return f.svg()


def _opt(name, slope, label):
    f = Fig(f"kal44-opt-{name}", 300, label, size=38, width=300)
    ox, oy = 46, 250
    _arrow(f, ox - 2, oy, 284, oy, INK, 3, 14); _arrow(f, ox, oy + 2, ox, 26, INK, 3, 14)
    f.tex(270, 278, "t", "middle"); f.tex(20, 34, "v", "middle")
    f.line(ox, oy, ox + 200, oy - 100, MUTED, 5, "12 9")
    if slope is None: f.line(ox, 190, ox + 200, 190, VELOCITY, 7)
    else: f.line(ox, oy, ox + 200, oy - 100 * slope, VELOCITY, 7)
    return f.svg()


def opt_double(): return _opt("a", 2.0, "Yhtenäinen suora nousee origosta kaksi kertaa niin jyrkästi kuin katkoviiva.")
def opt_same(): return _opt("b", 1.0, "Yhtenäinen suora on katkoviivan päällä.")
def opt_half(): return _opt("c", 0.5, "Yhtenäinen suora nousee origosta puolet niin jyrkästi kuin katkoviiva.")
def opt_const(): return _opt("d", None, "Yhtenäinen suora on vaakasuora: nopeus on vakio.")


def _crate(f, x, y, pre, w=84, h=62):
    f.rect(x - w / 2, y, w, h, grad(f, pre, SAND_DARK, SAND), INK, 2.5, 3)
    for k in (1, 2): f.line(x - w / 2, y + k * h / 3, x + w / 2, y + k * h / 3, GRAIN, 1.5)


def _hook(f, x, top, y):
    f.line(x, top, x, y - 50, INK, 3)
    f.path(f"M{x},{y - 50} q-13,4 -11,18 q4,11 15,6", stroke=IRON, w=5)
    f.line(x - 6, y - 28, x - 34, y, INK, 2); f.line(x + 6, y - 28, x + 34, y, INK, 2)


def pulled():
    """The page's box pulled with friction (mass 8,0 kg, T = 60 N, friction 20 N): situation picture, force diagram, net force."""
    f = Fig("kal44-pulled", 420, "Narulla vedettävä laatikko kiihtyy oikealle. Voimakuviossa paino ja tukivoima ovat yhtä pitkät, narun voima T "
            "oikealle on pidempi kuin kitkavoima vasemmalle, ja kokonaisvoima osoittaa oikealle.", size=30, width=340)
    ground(f, 20, 320, 112)
    f.rect(65, 64, 90, 48, SAND_LIGHT, GRAIN, 2.5, 3)
    f.line(155, 88, 260, 88, GRAIN, 3, cap="round"); f.circle(266, 88, 9, MUTED)
    m, T, Fmu = 8.0, 60.0, 20.0
    G = m * g
    cx, cy = 130, 250
    d = FBD(f, 1.3, body=(cx, cy, 90, 54), m=m, a=((T - Fmu) / m, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(24, -4))
    d.force("N", (0, G), (cx + 22, cy + 27), "normal", surface=0, lab=(24, 6))
    d.force("T", (T, 0), (cx + 45, cy), "tension", rope=(1, 0), lab=(22, -2))
    d.force("F_mu", (-Fmu, 0), (cx - 45, cy + 27), "friction", surface=0, lab=(-22, 16))
    d.draw()
    d.motion(r"\overline{a}", (1, 0), (80, 34), 80)
    d.net((220, 350), lab=(30, 0))
    return f.svg()


def _lift(f, oy, title, Tk, v, a, pre):
    """One row: the crate on the rope, its force diagram, and the velocity and acceleration beside it."""
    f.tex(300, oy + 26, rf"\text{{{title}}}", "middle", INK, 36)
    _hook(f, 80, oy + 60, oy + 170); _crate(f, 80, oy + 170, pre)
    G = 80.0
    cx, cy, w, h = 270, oy + 190, 84, 54
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, a))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -4))
    d.force("T", (0, G * Tk), (cx, cy - h / 2), "tension", rope=(0, 1), lab=(30, 16))
    d.draw()
    if v: d.motion(r"\overline{v}", (0, v), (400, cy + 34 if v > 0 else cy - 34), 72, lab=(26, 8 if v > 0 else -8))
    else: f.tex(400, cy, r"v = 0", "middle", VELOCITY, 36, 130)
    if a: d.motion(r"\overline{a}", (0, a), (510, cy + 26 if a > 0 else cy - 26), 56, lab=(26, 8 if a > 0 else -8))
    else: f.tex(510, cy, r"a = 0", "middle", ACCEL, 36, 130)


def lift_rule():
    f = Fig("kal44-liftrule", 610, "Nosturin laatikko nousee. Kiihtyen noustessa köyden voima T on painoa G pidempi ja kiihtyvyys ylös. "
            "Hidastuen noustessa T on lyhyempi ja kiihtyvyys alas, vaikka nopeus on yhä ylös.", size=36)
    _lift(f, 0, "nousee kiihtyen", 1.35, 1, 1, "kal44-lr1")
    f.line(20, 310, 580, 310, RULE, 2, "8 8")
    _lift(f, 320, "nousee hidastuen", 0.65, 1, -1, "kal44-lr2")
    return f.svg()


def lift_still():
    f = Fig("kal44-liftstill", 610, "Nosturin laatikko levossa ja tasaisessa nousussa: köyden voima T ja paino G ovat yhtä pitkät.", size=36)
    _lift(f, 0, "levossa", 1.0, 0, 0, "kal44-ls1")
    f.line(20, 310, 580, 310, RULE, 2, "8 8")
    _lift(f, 320, "nousee tasaisesti", 1.0, 1, 0, "kal44-ls2")
    return f.svg()


def _lower(name, Tk, desc, wrong=None, extra=False):
    """An option of the prediction: a crate lowered on a rope, slowing down before the ground."""
    f = Fig(f"kal44-low-{name}", 340, desc, size=36, width=300)
    f.tex(132, 46, r"\overline{v}", "middle", VELOCITY, 40)
    f.line(100, 14, 100, 76, VELOCITY, 4); open_head(f, 100, 80, 0, 1, VELOCITY, 4, 18)
    _hook(f, 68, 96, 206); _crate(f, 68, 206, f"kal44-lc{name}", 76, 56)
    f.rect(16, 306, 104, 14, RULE, INK, 2)
    G = 74.0
    cx, cy, w, h = 214, 178, 66, 48
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=None if wrong else (0, 1), wrong=wrong)
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -4))
    d.force("T", (0, G * Tk), (cx, cy - h / 2), "tension", rope=(0, 1), lab=(30, 16))
    if extra: d.force("F", (0, -40), (cx - 20, cy + h / 2), "other", lab=(-26, -8))
    d.draw()
    return f.svg()


def low_up(): return _lower("a", 1.4, "Voimakuvio: T pidempi kuin G.")
def low_eq(): return _lower("b", 1.0, "Voimakuvio: T ja G yhtä pitkät.", wrong="T = G although the crate slows down")
def low_down(): return _lower("c", 0.6, "Voimakuvio: T lyhyempi kuin G.", wrong="T < G: the crate would speed up")
def low_extra(): return _lower("d", 1.4, "Voimakuvio: T, G ja lisäksi voima F alas.", wrong="an invented force along the motion", extra=True)


def element():
    f = Fig("kal44-element", 440, "Tilannekuva: nosturi nostaa betonielementtiä köydellä, elementin massa 480 kilogrammaa.", size=30)
    _hook(f, 200, 20, 240)
    f.rect(90, 240, 220, 110, grad(f, "kal44-elem", SAND_DARK, SAND), INK, 3, 3)
    f.line(90, 277, 310, 277, GRAIN, 2); f.line(90, 313, 310, 313, GRAIN, 2)
    f.line(30, 420, 370, 420, GRAIN, 4)
    f.tex(200, 386, r"m = 480\,\text{kg}", "middle", INK, 30, 260)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 0 400 440"')


def element_fbd():
    T, m = 5200.0, 480.0
    G = m * g
    f = Fig("kal44-elemf", 440, "Voimakuvio: elementtiin vaikuttavat köyden jännitysvoima T ylös ja paino G alas. T on vähän pidempi. "
            "Kiihtyvyys ylös, positiivinen suunta ylös.", size=36)
    cx, cy, w, h = 180, 220, 130, 66
    d = FBD(f, 0.033, body=(cx, cy, w, h), m=m, a=(0, (T - G) / m))
    d.force("T", (0, T), (cx, cy - h / 2), "tension", rope=(0, 1), lab=(32, 16))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(32, -6))
    d.draw()
    f.add('<g class="f" data-f="suunta">')   # part b asks the direction, so the arrow comes with the answer
    d.motion(r"\overline{a}", (0, 1), (300, 260), 80, lab=(28, 8))
    f.add("</g>")
    f.line(390, 380, 390, 302, MUTED, 3); open_head(f, 390, 298, 0, -1, MUTED, 3, 14)
    f.tex(390, 272, "y", "middle", MUTED, 36)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="40 0 400 440"')


def brake():
    f = Fig("kal44-brake", 340, "Tilannekuva: auto ajaa oikealle ja jarruttaa. Nopeus on oikealle, kiihtyvyys vasemmalle.", size=38)
    f.line(15, 290, 585, 290, INK, 4)
    f.path("M110,250 V200 Q112,184 135,182 L190,178 L232,132 Q242,122 260,122 H360 Q376,122 388,136 L425,180 L480,190 Q496,194 496,212 V250 Z",
           "#c92a2a", INK, 3)
    f.path("M208,176 L242,140 Q248,134 258,134 H300 V176 Z", "#dbeaf7", INK, 2.5)
    f.path("M314,134 H358 Q368,134 376,143 L404,176 H314 Z", "#dbeaf7", INK, 2.5)
    for x in (185, 420):
        f.circle(x, 252, 36, INK); f.circle(x, 252, 15, ALUMINIUM, METAL_EDGE, 3)
    f.line(230, 62, 408, 62, VELOCITY, 6); open_head(f, 410, 62, 1, 0, VELOCITY, 6, 22)
    f.tex(450, 58, r"\overline{v}", "middle", VELOCITY, 42)
    f.line(380, 100, 242, 100, ACCEL, 6); open_head(f, 240, 100, -1, 0, ACCEL, 6, 22)
    f.tex(202, 96, r"\overline{a}", "middle", ACCEL, 42)
    return f.svg()


def brake_fbd():
    m, a = 1100.0, -5.0
    G = m * g
    f = Fig("kal44-brakef", 340, "Voimakuvio: jarruttavaan autoon vaikuttavat paino G alas, tien tukivoima N ylös ja kitkavoima taaksepäin.", size=36)
    cx, cy, w, h = 340, 170, 160, 70
    d = FBD(f, 0.0118, body=(cx, cy, w, h), m=m, a=(a, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -4))
    d.force("N", (0, G), (cx + 46, cy + h / 2), "normal", surface=0, lab=(32, 8))
    d.force("F_mu", (m * a, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, lab=(-32, 0))
    d.draw()
    return f.svg().replace('viewBox="0 0 600 340"', 'viewBox="110 0 370 340"')


def ball():
    f = Fig("kal44-ball", 440, "Tilannekuva: ylöspäin heitetty pallo on matkalla ylös, nopeus ylöspäin.", size=38)
    f.line(40, 420, 360, 420, INK, 4)
    for y, r in ((394, 0.25), (304, 0.45), (231, 0.7)):
        f.add(f'<circle cx="180" cy="{y}" r="24" fill="{COPPER}" fill-opacity="{r / 2}"/>')
    f.circle(180, 175, 30, COPPER, INK, 3)
    f.line(180, 137, 180, 44, VELOCITY, 6); open_head(f, 180, 40, 0, -1, VELOCITY, 6, 22)
    f.tex(220, 70, r"\overline{v}", "middle", VELOCITY, 42)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 0 400 440"')


def ball_fbd():
    f = Fig("kal44-ballf", 440, "Voimakuvio: nousevaan palloon vaikuttaa vain paino G alas. Kiihtyvyys on alas, nopeus ylös.", size=38)
    cx, cy, w, h = 200, 190, 90, 90
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, -1))
    d.force("G", (0, -130), (cx, cy), "gravity", lab=(34, -8))
    d.draw()
    d.motion(r"\overline{v}", (0, 1), (70, 220), 100, lab=(-28, 10))
    d.motion(r"\overline{a}", (0, -1), (330, 140), 100, lab=(30, -10))
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 0 400 440"')


FIGURES = {"title": title, "pulled": pulled, "cart": cart, "carts": carts, "carts-fbd": carts_fbd, "two-carts": two_carts, "graph": graph,
           "opt-double": opt_double, "opt-same": opt_same, "opt-half": opt_half, "opt-const": opt_const,
           "lift-rule": lift_rule, "lift-still": lift_still, "low-up": low_up, "low-eq": low_eq, "low-down": low_down, "low-extra": low_extra,
           "element": element, "element-fbd": element_fbd, "brake": brake, "brake-fbd": brake_fbd, "ball": ball, "ball-fbd": ball_fbd}
