"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange; path and string ink or muted."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, SAND_DARK, COLD, GOOD, COPPER, n
from fbd import FORCE, VELOCITY, ACCEL


def spring_h(f, wall, y, xb, bw=70, bh=60, coils=14, amp=13, w=3):
    """A wall at x = wall, a zigzag spring and a block centred at xb standing on the floor y."""
    left = xb - bw / 2
    y0 = y - bh / 2
    L = left - wall - 20
    pts = [(wall, y0), (wall + 10, y0)] + [(wall + 10 + L * (i + 0.5) / coils, y0 + (-amp if i % 2 == 0 else amp)) for i in range(coils)]
    pts += [(left - 10, y0), (left, y0)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), stroke=MUTED, w=w)
    f.rect(left, y - bh, bw, bh, SAND, INK, 3, 5)


def track(f, wall, y, right):
    f.rect(wall - 18, y - 96, 18, 96, IRON, INK, 2)
    f.rect(wall, y, right - wall, 8, ALUMINIUM)
    f.line(wall - 18, y, right, y, INK, 3)


def pend(f, px, py, L, deg, r=22, arc=True, dash_v=True):
    """A pendulum from the ceiling point (px, py), pulled to the angle deg."""
    a = math.radians(deg)
    bx, by = px + L * math.sin(a), py + L * math.cos(a)
    f.rect(px - 55, py - 16, 110, 16, IRON, INK, 2)
    if dash_v: f.line(px, py, px, py + L + 34, MUTED, 2, "7 6")
    if arc:
        f.path(f"M{n(px - L * math.sin(a))},{n(by)} A{L},{L} 0 0 0 {n(bx)},{n(by)}", "none", MUTED, 2, 'stroke-dasharray="7 6"')
    f.line(px, py, bx, by, INK, 3)
    f.circle(px, py, 5, INK)
    f.circle(bx, by, r, COPPER, INK, 3)
    return bx, by


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def angle(f, px, py, deg, r):
    a = math.radians(deg)
    f.path(f"M{n(px)},{n(py + r)} A{r},{r} 0 0 0 {n(px + r * math.sin(a))},{n(py + r * math.cos(a))}", "none", INK, 2.5)


def title():
    f = Fig("kal9-title", 460, "Kaksi värähtelijää: ylhäällä jousen päässä oleva kappale vaakasuoralla alustalla, alhaalla heiluri.", size=30)
    track(f, 40, 140, 440)
    f.line(270, 30, 270, 160, MUTED, 2, "7 6")
    spring_h(f, 40, 140, 350)
    f.tex(270, 186, r"x = 0", "middle", MUTED, 32, 200)
    f.arrow(392, 72, 308, 72, INK, 3, 14); f.arrow(308, 72, 392, 72, INK, 3, 14)
    bx, by = pend(f, 240, 226, 180, 28, 26)
    angle(f, 240, 226, 28, 70)
    f.tex(262, 322, r"\alpha", "middle", INK, 34)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="12 14 448 446"')


def _opt(fid, label, fn):
    f = Fig(fid, 470, label, size=44)
    f.arrow(70, 235, 392, 235, INK, 3, 14)
    f.arrow(70, 450, 70, 40, INK, 3, 14)
    f.line(70, 85, 380, 85, RULE, 2, "8 6"); f.line(70, 385, 380, 385, RULE, 2, "8 6")
    f.tex(58, 85, "A", "end", INK, 44); f.tex(56, 385, "-A", "end", INK, 44)
    f.tex(378, 278, "t", "middle", INK, 44); f.tex(108, 44, "x", "middle", INK, 44)
    pts = [(70 + 300 * i / 240, 235 - 150 * fn(1.5 * i / 240)) for i in range(241)]
    f.add('<polyline points="' + " ".join(f"{n(a)},{n(b)}" for a, b in pts) + f'" fill="none" stroke="{COLD}" stroke-width="7" stroke-linejoin="round"/>')
    return f.svg().replace('viewBox="0 0 600 470"', 'viewBox="0 10 405 450"')


def opt_tri():
    return _opt("kal9-otri", "Kuvaaja: suorista janoista koostuva sahalaita, joka alkaa arvosta A.", lambda t: 2 / math.pi * math.asin(math.cos(2 * math.pi * t)))


def opt_cos():
    return _opt("kal9-ocos", "Kuvaaja: pehmeä aaltokäyrä, joka alkaa arvosta A.", lambda t: math.cos(2 * math.pi * t))


def opt_sin():
    return _opt("kal9-osin", "Kuvaaja: pehmeä aaltokäyrä, joka alkaa nollasta.", lambda t: math.sin(2 * math.pi * t))


def opt_abs():
    return _opt("kal9-oabs", "Kuvaaja: kaaria, jotka alkavat arvosta A ja pysyvät nollan yläpuolella.", lambda t: abs(math.cos(2 * math.pi * t)))


def spring_mk():
    f = Fig("kal9-mk", 330, "Jousi, jonka jousivakio on k, ja kappale, jonka massa on m, vedettynä amplitudin A päähän tasapainoasemasta.", size=36)
    track(f, 50, 220, 580)
    f.line(330, 60, 330, 250, MUTED, 2.5, "8 7")
    spring_h(f, 50, 220, 470, 100, 80, 16, 18, 4)
    f.tex(230, 135, "k", "middle", INK, 44)
    f.tex(470, 180, "m", "middle", INK, 44)
    f.tex(330, 285, r"x = 0", "middle", MUTED, 36, 220)
    f.line(330, 90, 470, 90, INK, 3)
    for x in (330, 470): f.line(x, 78, x, 102, INK, 3)
    f.tex(400, 62, "A", "middle", INK, 40)
    return f.svg().replace('viewBox="0 0 600 330"', 'viewBox="20 28 570 290"')


def pend_sit():
    f = Fig("kal9-pend", 420, "Tilannekuva: heiluri, jonka pituus on l, on poikkeutettu kulmaan alfa pystysuorasta.", size=36)
    bx, by = pend(f, 270, 46, 300, 35, 30)
    angle(f, 270, 46, 35, 100)
    f.tex(299, 181, r"\alpha", "middle", INK, 40)
    f.tex(385, 150, "l", "middle", INK, 44)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="70 14 410 400"')


def _person(f, x, seat, standing):
    """A stick figure on the swing seat; returns the height of its centre of mass."""
    c = "#1864ab"
    if standing:
        hip = seat - 62
        f.path(f"M{x - 14},{seat} L{x},{hip} L{x + 14},{seat}", "none", c, 9)
        f.line(x, hip, x, hip - 62, c, 11)
        f.circle(x, hip - 82, 18, SAND_LIGHT, INK, 3)
        f.path(f"M{x - 40},{hip - 72} L{x},{hip - 46} L{x + 40},{hip - 72}", "none", c, 8)
        return hip - 4
    f.path(f"M{x},{seat - 10} L{x + 38},{seat - 8} L{x + 46},{seat + 40}", "none", c, 9)
    f.line(x, seat - 10, x, seat - 70, c, 11)
    f.circle(x, seat - 90, 18, SAND_LIGHT, INK, 3)
    f.path(f"M{x - 40},{seat - 82} L{x},{seat - 52} L{x + 40},{seat - 82}", "none", c, 8)
    return seat - 30


def swings():
    f = Fig("kal9-swing", 420, "Kaksi keinua: vasemmalla lapsi istuu, oikealla seisoo. Kummankin painopiste on merkitty pisteellä, ja sen etäisyys kiinnityksestä mittajanalla l1 tai l2.", size=36)
    top, seat = 40, 340
    for x, standing in ((170, False), (430, True)):
        f.rect(x - 70, top - 16, 140, 16, IRON, INK, 2)
        for dx in (-40, 40): f.line(x + dx, top, x + dx, seat, MUTED, 3)
        f.rect(x - 46, seat, 92, 12, SAND_DARK, INK, 2.5, 3)
        cm = _person(f, x, seat, standing)
        def length():
            f.circle(x, cm, 10, "#c92a2a", WHITE, 3)
            bx = x - 92
            f.line(bx, top, bx, cm, INK, 3)
            for y in (top, cm): f.line(bx - 11, y, bx + 11, y, INK, 3)
            f.line(bx, cm, x - 10, cm, INK, 1.5, "5 5")
            f.tex(bx - 30, (top + cm) / 2, "l_2" if standing else "l_1", "middle", INK, 40)
        step(f, "l", length)
    f.tex(170, 402, r"\text{istuu}", "middle", INK, 36)
    f.tex(430, 402, r"\text{seisoo}", "middle", INK, 36)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="34 14 472 414"')


def ex_spring():
    f = Fig("kal9-ex1", 380, "Kappale 0,400 kilogrammaa jousen päässä kitkattomalla alustalla ja sekuntikello, joka näyttää 8,00 sekuntia.", size=36)
    track(f, 50, 330, 580)
    spring_h(f, 50, 330, 440, 110, 90, 16, 18, 4)
    f.tex(400, 214, r"m = 0{,}400\,\text{kg}", "middle", INK, 36, 300)
    f.circle(170, 112, 74, WHITE, INK, 5)
    f.rect(158, 20, 24, 18, IRON, INK, 2, 3)
    for k in range(12):
        a = k * math.pi / 6
        f.line(170 + 60 * math.sin(a), 112 - 60 * math.cos(a), 170 + 68 * math.sin(a), 112 - 68 * math.cos(a), INK, 3)
    a = 8 / 60 * 2 * math.pi
    f.line(170, 112, 170 + 54 * math.sin(a), 112 - 54 * math.cos(a), "#c92a2a", 5)
    f.circle(170, 112, 6, INK)
    f.tex(410, 90, r"10\,T = 8{,}00\,\text{s}", "middle", INK, 36, 300)
    return f.svg().replace('viewBox="0 0 600 380"', 'viewBox="22 10 566 340"')


def tall():
    f = Fig("kal9-tall", 520, "Porraskäytävän katosta riippuva 12 metriä pitkä heiluri. Ei mittakaavassa: heilahdus on piirretty suureksi.", size=38)
    f.rect(60, 20, 34, 480, SAND_LIGHT, INK, 2)
    for k in range(3):
        y = 140 + 120 * k
        f.rect(94, y, 90, 12, SAND_DARK, INK, 2)
    f.line(40, 500, 480, 500, INK, 4)
    bx, by = pend(f, 300, 40, 420, 9, 24)
    f.line(420, 40, 420, 460, INK, 3)
    for y in (40, 460): f.line(408, y, 432, y, INK, 3)
    f.tex(500, 250, r"12\,\text{m}", "middle", INK, 40, 160)
    return f.svg().replace('viewBox="0 0 600 520"', 'viewBox="40 10 540 500"')


def jousi(poster=False):
    """The block at +A, at x = 0 and at -A: force, acceleration and velocity (the page's figure, redrawn for the slide).
    The zero values and the velocity are one step of the slide ("nolla"); the poster of the simulation slides leaves them out."""
    label = ("Kolme hetkeä allekkain: kappale kohdissa x = A, x = 0 ja x = −A jousen päässä." if poster else
             "Kolme hetkeä allekkain: ääriasennoissa x = A ja x = −A voima ja kiihtyvyys osoittavat kohti tasapainoasemaa ja nopeus on nolla; tasapainoasemassa x = 0 voima on nolla ja nopeus suurin.")
    f = Fig("kal9-jousi-p" if poster else "kal9-jousi", 560, label, size=34)
    xeq, A, FL = 330, 130, 90
    # the line of x = 0 is left open beside the lowest block
    f.line(xeq, 20, xeq, 436, MUTED, 2, "7 6")
    f.line(xeq, 488, xeq, 510, MUTED, 2, "7 6")
    for y, xb, kind in ((150, xeq + A, 1), (320, xeq, 0), (490, xeq - A, -1)):
        track(f, 50, y, 580)
        spring_h(f, 50, y, xb, 70, 56, 14, 12, 3)
        top = y - 56
        if kind:
            left = xb - 35                                  # the spring is fastened here: the force's point of application
            if kind > 0:                                    # stretched: the pull starts on the block
                f.arrow(left, y - 28, left - FL, y - 28, FORCE, 7, 22)
                f.circle(left, y - 28, 6, FORCE)
                f.tex(left - FL - 18, y - 62, r"\overline{F}", "middle", FORCE, 34)
            else:                                           # compressed: the push comes from outside, its tip on the block
                f.arrow(left - FL, y - 46, left, y - 46, FORCE, 7, 22)
                f.tex(left - FL + 20, y - 80, r"\overline{F}", "middle", FORCE, 34)
            f.arrow(xb, top - 24, xb - kind * 90, top - 24, ACCEL, 4, 16)
            f.tex(xb - kind * 108, top - 28, r"\overline{a}", "middle", ACCEL, 34)
            if not poster:
                pos = (xb + 82, y - 28) if kind > 0 else (xb, top - 58)
                step(f, "nolla", lambda: f.tex(*pos, r"v = 0", "middle", INK, 34, 160))
        elif not poster:
            def middle():
                f.arrow(xb, top - 22, xb - 120, top - 22, VELOCITY, 5, 18)
                f.tex(xb - 148, top - 24, r"\overline{v}", "middle", VELOCITY, 34)
                f.tex(xb + 130, y - 66, r"F = 0", "middle", INK, 34, 160)
            step(f, "nolla", middle)
    f.tex(xeq + A, 188, r"x = A", "middle", INK, 34, 160)
    f.tex(xeq, 540, r"x = 0", "middle", MUTED, 34, 160)
    f.tex(xeq - A, 540, r"x = -A", "middle", INK, 34, 180)
    return f.svg().replace('viewBox="0 0 600 560"', 'viewBox="22 6 568 556"')


def jousi_poster():
    return jousi(poster=True)


def heiluri():
    """The page's force diagram without the formula under it (the slide's text has it)."""
    spec = importlib.util.spec_from_file_location("fy59_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.pendulum()
    svg, k = re.subn(r'<foreignObject (?:(?!</foreignObject>).)*?\\sin(?:(?!</foreignObject>).)*</foreignObject>', "", svg, flags=re.S)
    assert k == 1
    return re.sub(r'viewBox="[^"]*"', 'viewBox="85 14 430 350"', svg, count=1)


def xt():
    f = Fig("kal9-xt", 440, "Paikka ajan funktiona: siniaallon muotoinen käyrä, johon on merkitty amplitudi A ja jaksonaika T.", size=36)
    X = lambda t: 80 + 300 * t
    f.arrow(80, 250, 590, 250, INK, 3, 14)
    f.arrow(80, 420, 80, 30, INK, 3, 14)
    for y in (130, 370): f.line(80, y, 560, y, RULE, 2, "8 6")
    pts = [(X(1.6 * i / 240), 250 - 120 * math.cos(2 * math.pi * 1.6 * i / 240)) for i in range(241)]
    f.add('<polyline points="' + " ".join(f"{n(a)},{n(b)}" for a, b in pts) + f'" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    f.tex(62, 130, "A", "end", INK, 38); f.tex(62, 370, "-A", "end", INK, 38)
    f.tex(585, 292, "t", "middle", INK, 38); f.tex(112, 32, "x", "middle", INK, 38)
    f.arrow(X(1), 248, X(1), 134, INK, 3, 14)
    f.tex(X(1) + 24, 204, "A", "middle", INK, 38)
    f.line(X(0), 92, X(1), 92, INK, 3)
    for x in (X(0), X(1)): f.line(x, 78, x, 106, INK, 3)
    f.tex((X(0) + X(1)) / 2, 58, "T", "middle", INK, 40)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 6 605 420"')


FIGURES = {"jousi": jousi, "jousi-poster": jousi_poster, "heiluri": heiluri, "xt": xt, "title": title, "opt-tri": opt_tri, "opt-cos": opt_cos, "opt-sin": opt_sin, "opt-abs": opt_abs, "spring-mk": spring_mk,
           "pend": pend_sit, "swings": swings, "ex-spring": ex_spring, "tall": tall}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["opt-tri"] = _pad(FIGURES["opt-tri"], l=22)
FIGURES["opt-cos"] = _pad(FIGURES["opt-cos"], l=22)
FIGURES["opt-sin"] = _pad(FIGURES["opt-sin"], l=22)
FIGURES["opt-abs"] = _pad(FIGURES["opt-abs"], l=22)
FIGURES["xt"] = _pad(FIGURES["xt"], l=6)
_spec = importlib.util.spec_from_file_location("fy59_page_vaimeneva", pathlib.Path(__file__).with_name("figures.py"))
_page_figures = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_page_figures)
FIGURES["vaimeneva"] = _pad(_page_figures.FIGURES["vaimeneva"], r=6)
