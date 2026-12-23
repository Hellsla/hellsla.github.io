"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Charges and colours are those of the
page's figures (figures.py, whose pieces are called here): positive red with an ink plus, negative blue with a white
minus, forces red."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GLASS, IRON, SAND, SAND_LIGHT, SAND_DARK, PAPER, ALUMINIUM, n

_spec = importlib.util.spec_from_file_location("fy610_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FORCE = page.FORCE


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def ball(f, gid, x, y, sign, R=34):
    """A charged metal sphere: sign "+", "-" or "0"."""
    page.sphere(f, gid, x, y, R, HOT_LIGHT if sign == "+" else COLD if sign == "-" else ALUMINIUM)
    s = R * 0.45
    if sign == "+":
        f.line(x - s, y, x + s, y, INK, 4); f.line(x, y - s, x, y + s, INK, 4)
    elif sign == "-":
        f.line(x - s, y, x + s, y, WHITE, 4)


def dim(f, x1, x2, y, label, size=36):
    f.line(x1, y, x2, y, INK, 2.5)
    for x in (x1, x2): f.line(x, y - 12, x, y + 12, INK, 2.5)
    f.tex((x1 + x2) / 2, y + 36, label, "middle", INK, size, 300)


def title():
    f = Fig("kal-title", 420, "Kaksi erimerkkistä varausta etäisyydellä r vetävät toisiaan puoleensa yhtä suurilla voimilla; kaksi samanmerkkistä hylkivät toisiaan.", size=40)
    for row, (y, s2) in enumerate(((95, "-"), (270, "+"))):
        x1, x2 = 190, 410
        ball(f, f"kt-a{row}", x1, y, "+", 40); ball(f, f"kt-b{row}", x2, y, s2, 40)
        def arrows(y=y, s2=s2):
            d = 1 if s2 == "-" else -1
            f.arrow(x1 + 44 * d, y, x1 + (44 + 62) * d, y, FORCE, 8, 24)
            f.arrow(x2 - 44 * d, y, x2 - (44 + 62) * d, y, FORCE, 8, 24)
        step(f, f"r{row}", arrows)
    dim(f, 190, 410, 350, "r", 40)
    return crop(f.svg(), 45, 30, 510, 390)


def signs():
    f = Fig("kal-signs", 400, "Samanmerkkiset varaukset hylkivät toisiaan, erimerkkiset vetävät toisiaan puoleensa.", size=38)
    for row, (y, s1, s2, txt) in enumerate(((110, "-", "-", r"\text{samanmerkkiset hylkivät}"), (300, "+", "-", r"\text{erimerkkiset vetävät}"))):
        ball(f, f"ks-a{row}", 190, y, s1); ball(f, f"ks-b{row}", 410, y, s2)
        d = -1 if s1 == s2 else 1
        f.arrow(190 + 38 * d, y, 190 + 100 * d, y, FORCE, 7, 22)
        f.arrow(410 - 38 * d, y, 410 - 100 * d, y, FORCE, 7, 22)
        f.tex(300, y - 72, txt, "middle", INK, 36, 500)
    return crop(f.svg(), 50, 8, 500, 352)


def touch():
    f = Fig("kal-touch", 460, "Kaksi samanlaista metallipalloa: ennen kosketusta varaukset ovat +12 nC ja 0 nC, kosketuksen jälkeen kumpikin +6 nC.", size=34)
    f.tex(300, 34, r"\text{ennen kosketusta}", "middle", MUTED, 34, 420)
    ball(f, "kt1", 180, 120, "+", 48); ball(f, "kt2", 420, 120, "0", 48)
    f.tex(180, 205, r"+12\,\text{nC}", "middle", INK, 36, 200); f.tex(420, 205, r"0\,\text{nC}", "middle", INK, 36, 200)
    def after():
        f.tex(300, 292, r"\text{kosketuksen jälkeen}", "middle", MUTED, 34, 440)
        ball(f, "kt3", 180, 378, "+", 48); ball(f, "kt4", 420, 378, "+", 48)
        f.tex(180, 463, r"+6\,\text{nC}", "middle", INK, 36, 200); f.tex(420, 463, r"+6\,\text{nC}", "middle", INK, 36, 200)
    step(f, "after", after)
    return crop(f.svg(), 60, 0, 480, 498)


def wall():
    """The balloon and the wall of the question; the molecules of the wall appear with the answer."""
    f = Fig("kal-wall", 420, "Negatiivisesti varattu ilmapallo neutraalin seinän vieressä.", size=34)
    f.rect(330, 30, 170, 340, page.H.grad(f, "kw-seina", SAND_LIGHT, PAPER, horizontal=True), RULE, 2)
    f.line(330, 30, 330, 370, INK, 3)
    page.balloon(f, "kw-ilma", 250, 180, 76, 96)
    for x, y in ((222, 130), (278, 130), (214, 180), (262, 184), (240, 232), (290, 220)):
        page.minus(f, x, y, 13)
    f.tex(250, 342, r"\text{ilmapallo}", "middle", MUTED, 32, 200)
    f.tex(415, 402, r"\text{seinä}", "middle", MUTED, 32, 140)
    def mol():
        for i in range(2):
            for j in range(5):
                mx, my = 376 + i * 76, 62 + j * 68
                f.add(f'<ellipse cx="{mx}" cy="{my}" rx="32" ry="21" fill="{WHITE}" stroke="{MUTED}" stroke-width="2"/>')
                f.line(mx - 25, my, mx - 9, my, HOT, 4); f.line(mx - 17, my - 8, mx - 17, my + 8, HOT, 4)
                f.line(mx + 9, my, mx + 25, my, COLD, 4)
    step(f, "a", mol)
    return crop(f.svg(), 144, 0, 386, 432)


def spark():
    f = Fig("kal-spark", 420, "Käden etusormi lähestyy oven kahvaa, ja niiden välissä näkyy kipinä.", size=38)
    skin = "#e8b99a"
    f.rect(400, 30, 150, 340, SAND, INK, 3, 8)
    f.rect(424, 60, 102, 110, SAND_LIGHT, SAND_DARK, 2, 6)
    f.circle(436, 225, 34, ALUMINIUM, INK, 3); f.rect(336, 212, 100, 26, ALUMINIUM, INK, 3, 13)
    # one outline: the arm, the hand with curled fingers and the index finger stretched out
    f.path("M20,208 L110,200 Q150,184 180,196 L262,206 Q282,208 282,224 Q282,240 262,240 L204,240 "
           "Q222,244 220,258 Q220,268 206,270 Q218,276 214,288 Q212,298 196,298 Q204,314 184,320 "
           "Q150,330 112,304 L20,306 Z", skin, INK, 3, 'stroke-linejoin="round"')
    f.path("M160,270 Q182,272 206,270 M160,298 L196,298", "none", INK, 2.5)
    f.path("M286,224 L298,209 L304,233 L318,213 L326,235 L335,224", "none", "#f08c00", 7, 'stroke-linejoin="round" stroke-linecap="round"')
    f.tex(292, 150, r"\text{kipinä}", "middle", INK, 38, 200)
    return crop(f.svg(), 10, 20, 550, 360)


def hankaus():
    """The page's figure with wider boxes for the four charge labels, which would break into two lines on a slide."""
    svg = page.hankaus()

    def wider(m):
        x, w = float(m[1]), float(m[3])
        return f'<foreignObject x="{x - 30:g}" y="{m[2]}" width="{w + 60:g}"'
    svg, k = re.subn(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?=(?:(?!</foreignObject>).)*\$Q = )', wider, svg)
    assert k == 4, k
    return svg


def _opt(k, factor, label):
    f = Fig(f"kal-opt{k}", 330, f"Kaksi positiivista palloa 6,0 senttimetrin etäisyydellä; voimanuolet poispäin toisistaan, pituus {factor} kertaa alkuperäinen.", width=300, size=44)
    for d, x in ((-1, 105), (1, 195)):
        ball(f, f"ko{k}{'ab'[d > 0]}", x, 95, "+", 24)
        f.arrow(x + d * 27, 95, x + d * (27 + 72 * factor), 95, FORCE, 8, min(20, 36 * factor))
    f.tex(150, 235, label, "middle", INK, 52, 280)
    return crop(f.svg(), 0, 30, 300, 260)


def opt_a(): return _opt("a", 0.5, r"\tfrac{1}{2}F_0")
def opt_b(): return _opt("b", 0.25, r"\tfrac{1}{4}F_0")
def opt_c(): return _opt("c", 1.0, r"F_0")
def opt_d(): return _opt("d", 0.9, r"0{,}9\,F_0")


def unequal():
    f = Fig("kal-uneq", 340, "Pallon 1 varaus on +20 nC ja pallon 2 varaus +40 nC; molempiin vaikuttaa yhtä suuri voima.", size=38)
    y = 150
    ball(f, "ku1", 210, y, "+", 36); ball(f, "ku2", 390, y, "+", 36)
    f.tex(175, 250, r"q_1 = +20\,\text{nC}", "middle", INK, 34, 240)
    f.tex(425, 250, r"q_2 = +40\,\text{nC}", "middle", INK, 34, 240)
    def ar():
        f.arrow(176, y, 56, y, FORCE, 8, 26); f.arrow(438, y, 558, y, FORCE, 8, 26)
        f.tex(105, y - 55, r"\overline{F}_{21}", "middle", FORCE, 42); f.tex(505, y - 55, r"\overline{F}_{12}", "middle", FORCE, 42)
    step(f, "a", ar)
    return crop(f.svg(), 25, 40, 560, 290)


def three():
    f = Fig("kal-three", 300, "Kolme varausta samalla suoralla: keskimmäisen molemmilla puolilla yhtä kaukana yhtä suuri positiivinen varaus.", size=38)
    y = 130
    f.line(40, y, 560, y, RULE, 2.5, "8 8")
    for k, x in enumerate((110, 300, 490)):
        ball(f, f"k3{k}", x, y, "+", 34)
    dim(f, 110, 300, 205, "r"); dim(f, 300, 490, 205, "r")
    def ar():
        f.arrow(300, y - 52, 400, y - 52, FORCE, 7, 22); f.arrow(300, y - 52, 200, y - 52, FORCE, 7, 22)
        f.tex(215, y - 92, r"\overline{F}_2", "middle", FORCE, 40); f.tex(385, y - 92, r"\overline{F}_1", "middle", FORCE, 40)
    step(f, "a", ar)
    return crop(f.svg(), 50, 10, 500, 270)


def _rods(fid, forces):
    f = Fig(fid, 430, "Kaksi pientä metallipalloa eristetangoilla, keskipisteiden etäisyys 6,0 senttimetriä; varaukset +12 nC ja −8,0 nC.", size=38)
    x1, x2, y = 170, 430, 150
    for x in (x1, x2):
        f.rect(x - 8, y + 40, 16, 150, GLASS, INK, 2.5)
        f.rect(x - 50, y + 190, 100, 18, IRON, INK, 2.5, 4)
    ball(f, fid + "a", x1, y, "+", 44); ball(f, fid + "b", x2, y, "-", 44)
    f.tex(x1, 62, r"+12\,\text{nC}", "middle", INK, 40, 220)
    f.tex(x2, 62, r"-8{,}0\,\text{nC}", "middle", INK, 40, 220)
    dim(f, x1, x2, 388, r"6{,}0\,\text{cm}", 40)
    if forces:
        def ar():
            f.arrow(x1 + 48, y, x1 + 118, y, FORCE, 8, 24); f.arrow(x2 - 48, y, x2 - 118, y, FORCE, 8, 24)
            f.tex(x1 + 70, y + 62, r"\overline{F}_{21}", "middle", FORCE, 40); f.tex(x2 - 70, y + 62, r"\overline{F}_{12}", "middle", FORCE, 40)
        step(f, "dir", ar)
    return crop(f.svg(), 60, 15, 480, 440)


def rods(): return _rods("kal-rods", False)
def rods_f(): return _rods("kal-rodsf", True)


FIGURES = {"title": title, "hankaus": hankaus, "signs": signs, "touch": touch, "wall": wall, "spark": spark, "opt-a": opt_a, "opt-b": opt_b,
           "opt-c": opt_c, "opt-d": opt_d, "unequal": unequal, "three": three, "rods": rods, "rods-f": rods_f}
