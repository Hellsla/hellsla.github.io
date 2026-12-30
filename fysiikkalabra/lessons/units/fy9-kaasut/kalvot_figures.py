"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
water blue, force red, heat orange; paths and axes ink or muted."""
import importlib.util
import math
import pathlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, SAND_LIGHT, SAND, GOOD_LIGHT, COLD_LIGHT, COLD, GOOD, IRON, HOT, HOT_LIGHT,
                    HEAT, HEAT_LIGHT, WATER, WATER_LIGHT, n)
from fbd import FORCE, VELOCITY


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def chart(fid, label, rows, lw=620, height=None):
    """Recognition chart: what the task says (left) -> which law or method (right). rows = [(clue, method_latex_or_text)];
    a part starting with "$" is LaTeX, else plain text."""
    H = height or 20 + 96 * len(rows)
    f = Fig(fid, H, label, width=1200, size=34)
    def t(x, y, s, col, w):
        f.tex(x, y, s[1:-1] if s.startswith("$") else r"\text{%s}" % s, "start", col, 32, w)
    for k, (clue, how) in enumerate(rows):
        y = 20 + 96 * k
        f.rect(8, y, lw, 80, COLD_LIGHT, COLD, 3, 14)
        t(28, y + 40, clue, INK, lw - 30)
        f.arrow(lw + 22, y + 40, lw + 80, y + 40, INK, 5, 20)
        f.rect(lw + 90, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 112, y + 40, how, INK, 1070 - lw)
    return f.svg()


def tunnista():
    return chart("kal-ka-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("voima ja pinta-ala", r"$p = \frac{F}{A}$"),
        ("syvyys nesteessä", r"$p = p_0 + \rho g h$"),
        ("kaasun massa tai ainemäärä", r"$pV = nRT,\ n = \frac{m}{M}$"),
        ("sama kaasu, kaksi tilaa", r"$\frac{p_1 V_1}{T_1} = \frac{p_2 V_2}{T_2}$"),
        ("mäntä liikkuu vakiopaineessa", r"$W_\text{k} = p\Delta V$"),
        ("moottori tai voimala", r"$\eta = \frac{W}{Q_1},\ W = Q_1 - Q_2$")], lw=600)


def points():
    f = Fig("kal-ka-pisteet", 460, "Vesisäiliö, jossa on kaksi pistettä: piste A säiliön syvässä osassa ja piste B matalan "
            "katon alla, yhtä syvällä.", size=42)
    f.path("M60,90 L60,400 L540,400 L540,270 L420,270 L420,90", "none", INK, 6)
    f.path("M63,120 L63,397 L537,397 L537,273 L417,273 L417,120 Z", WATER_LIGHT)
    f.line(60, 120, 420, 120, WATER, 5)
    f.line(63, 355, 537, 355, MUTED, 3, "10 8")
    for x, name in ((150, "A"), (480, "B")):
        f.circle(x, 355, 14, HOT, INK, 3)
        f.tex(x, 318, r"\text{%s}" % name, "middle", INK, 46)
    f.arrow(100, 122, 100, 350, MUTED, 3, 16)
    f.tex(122, 240, r"h", "start", INK, 46)
    return f.svg()


def depth():
    f = Fig("kal-ka-syvyys", 500, "Vesisäiliö: paine syvyydellä h on ulkoilman paine lisättynä nesteen paineella. Nuolet "
            "osoittavat, että paine kohdistaa pintaan kohtisuoran voiman.", size=44)
    f.rect(100, 90, 400, 360, WATER_LIGHT)
    f.path("M100,60 L100,450 L500,450 L500,60", "none", INK, 6)
    f.line(100, 90, 500, 90, WATER, 5)
    f.tex(300, 45, r"p_0", "middle", INK, 46)
    f.arrow(70, 95, 70, 300, MUTED, 3, 16); f.arrow(70, 300, 70, 95, MUTED, 3, 16); f.tex(52, 210, r"h", "end", INK, 48)
    f.line(100, 300, 500, 300, MUTED, 3, "10 8")
    f.rect(240, 240, 120, 120, "#c4ccd4", INK, 4, 4)
    for x1, y1, x2, y2 in ((300, 200, 300, 240), (300, 432, 300, 360), (184, 300, 240, 300), (416, 300, 360, 300)):
        f.arrow(x1, y1, x2, y2, FORCE, 8, 24)
    f.tex(300, 135, r"p = p_0 + \rho g h", "middle", INK, 44, 320)
    return f.svg()


def cylinder(f, x, y, w, h, piston, fill=COLD_LIGHT):
    f.rect(x, y + piston, w, h - piston, fill)
    f.path(f"M{x},{y} L{x},{y + h} L{x + w},{y + h} L{x + w},{y}", "none", INK, 6)
    f.rect(x + 3, y + piston - 26, w - 6, 26, IRON, INK, 3)
    f.line(x + w / 2, y + piston - 26, x + w / 2, y + piston - 90, IRON, 16)


def gas():
    f = Fig("kal-ka-kaasu", 540, "Sylinterissä männän alla kaasua, jonka hiukkaset törmäävät seinämiin.", size=44)
    cylinder(f, 160, 60, 280, 380, 170)
    for dx, dy, a in ((60, 230, 40), (200, 260, 160), (120, 300, 280), (220, 340, 110), (60, 350, 330), (150, 240, 220)):
        x, y = 160 + dx, 60 + dy
        r = math.radians(a)
        f.arrow(x, y, x + 40 * math.cos(r), y - 40 * math.sin(r), INK, 3, 14)
        f.circle(x, y, 12, WHITE, INK, 3)
    f.tex(300, 495, r"p,\,V,\,T", "middle", INK, 46, 260)
    return f.svg()


def laws():
    f = Fig("kal-ka-lait", 560, "Kolme kuvaajaa: vakiolämpötilassa paine pienenee, kun tilavuus kasvaa; vakiopaineessa tilavuus "
            "on suoraan verrannollinen kelvinlämpötilaan; vakiotilavuudessa paine on suoraan verrannollinen kelvinlämpötilaan.",
            width=1200, size=40)
    for i, (xl, yl, name) in enumerate(((r"V", r"p", r"T \text{ vakio}"), (r"T", r"V", r"p \text{ vakio}"), (r"T", r"p", r"V \text{ vakio}"))):
        x0 = 70 + i * 400
        ax = Axes(f, (x0, 420), (x0 + 270, 120), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel=xl, ylabel=yl, grid=False, arrow_room=28)
        if i == 0: ax.curve(lambda v: 12 / v, 1.3, 9.6, COLD, 8)
        else: ax.line([(0, 0), (9, 8.5)], HOT, 8)
        f.tex(x0 + 150, 510, name, "middle", INK, 46, 250)
    return f.svg()


def engine():
    f = Fig("kal-ka-kone", 500, "Lämpövoimakoneen energiakaavio: kuumasta lähteestä tulee lämpö Q1, kone tekee työn W ja "
            "luovuttaa lämmön Q2 kylmään.", size=44)
    f.rect(120, 10, 360, 90, HOT_LIGHT, HOT, 4, 14); f.tex(300, 55, r"\text{kuuma}", "middle", INK, 46, 260)
    f.rect(120, 400, 360, 90, COLD_LIGHT, COLD, 4, 14); f.tex(300, 445, r"\text{kylmä}", "middle", INK, 46, 260)
    f.block_arrow(230, 100, 230, 200, HEAT, 60, 110, 45)
    f.block_arrow(230, 300, 230, 398, HEAT, 36, 80, 40)
    f.circle(230, 250, 62, "#c4ccd4", INK, 5)
    f.block_arrow(292, 250, 480, 250, GOOD, 24, 60, 45)
    f.tex(300, 150, r"Q_1", "start", HEAT, 48)
    f.tex(290, 340, r"Q_2", "start", HEAT, 48)
    f.tex(505, 250, r"W", "start", GOOD, 50)
    return f.svg()


def gauge():
    f = Fig("kal-ka-mittari", 480, "Painemittari, jonka lukema on 180 kilopascalia.", size=44)
    f.circle(300, 230, 190, WHITE, INK, 8)
    for k in range(11):
        a = math.radians(225 - 27 * k)
        f.line(300 + 160 * math.cos(a), 230 - 160 * math.sin(a), 300 + 185 * math.cos(a), 230 - 185 * math.sin(a), INK, 4)
    a = math.radians(70)
    f.line(300, 230, 300 + 135 * math.cos(a), 230 - 135 * math.sin(a), HOT, 10, cap="round")
    f.circle(300, 230, 16, INK)
    f.tex(300, 340, r"180\,\text{kPa}", "middle", INK, 48, 260)
    step(f, "x", lambda: f.tex(300, 455, r"p = p_0 + 180\,\text{kPa}", "middle", HOT, 46, 420))
    return f.svg()


def thermo():
    f = Fig("kal-ka-celsius", 480, "Kaksi lämpömittaria: 20 ja 40 celsiusastetta.", size=44)
    for x, level, lab, kel in ((170, 0.45, r"20\,{}^\circ\text{C}", r"293\,\text{K}"), (430, 0.62, r"40\,{}^\circ\text{C}", r"313\,\text{K}")):
        f.rect(x - 22, 40, 44, 320, WHITE, INK, 5, 22)
        f.rect(x - 12, 355 - 300 * level, 24, 300 * level, HOT)
        f.circle(x, 370, 36, HOT, INK, 5)
        f.tex(x, 440, lab, "middle", INK, 46, 220)
        step(f, "x", lambda x=x, kel=kel: f.tex(x + 90, 180, kel, "middle", COLD, 46, 160))
    return f.svg()


def straw():
    f = Fig("kal-ka-pilli", 500, "Mehulasi ja pilli, jossa mehu on noussut pillissä lasin pintaa korkeammalle.", size=42)
    f.rect(130, 260, 300, 200, HEAT_LIGHT)
    f.path("M130,200 L130,460 L430,460 L430,200", "none", INK, 6)
    f.rect(262, 70, 36, 360, WHITE)
    f.rect(264, 120, 32, 312, HEAT_LIGHT)
    f.line(262, 70, 262, 430, INK, 4); f.line(298, 70, 298, 430, INK, 4)
    f.tex(300, 35, r"\text{imu}", "middle", INK, 46, 200)
    def answer():
        for x in (180, 380):
            f.arrow(x, 165, x, 260, FORCE, 9, 30)
        f.tex(180, 130, r"p_0", "middle", FORCE, 48)
        f.tex(380, 130, r"p_0", "middle", FORCE, 48)
        f.tex(420, 40, r"p < p_0", "start", COLD, 46, 180)
        f.arrow(412, 48, 288, 98, COLD, 4, 18)
    step(f, "x", answer)
    return f.svg()


def bubble():
    f = Fig("kal-ka-kupla", 500, "Sukeltajan puhaltama ilmakupla nousee 15 metrin syvyydeltä veden pintaan.", size=42)
    f.rect(40, 80, 520, 400, WATER_LIGHT)
    f.line(40, 80, 560, 80, WATER, 6)
    f.circle(300, 400, 26, WHITE, INK, 4)
    f.circle(300, 120, 36, "none", MUTED, 4)
    f.arrow(300, 360, 300, 168, INK, 5, 22)
    f.arrow(130, 85, 130, 400, MUTED, 3, 16); f.arrow(130, 400, 130, 85, MUTED, 3, 16)
    f.tex(150, 250, r"15\,\text{m}", "start", INK, 46, 160)
    f.tex(350, 400, r"6\,{}^\circ\text{C}", "start", INK, 46, 200)
    f.tex(350, 130, r"18\,{}^\circ\text{C}", "start", INK, 46, 200)
    f.tex(300, 40, r"\text{pinta}", "middle", INK, 42, 200)
    return f.svg()


def bubble_fbd():
    f = Fig("kal-ka-kupla2", 500, "Kaksi kuplaa vierekkäin: syvällä pieni kupla suuressa paineessa, pinnalla suurempi kupla "
            "pienemmässä paineessa.", size=44)
    f.circle(150, 250, 60, WATER_LIGHT, INK, 5)
    f.circle(430, 250, 82, WATER_LIGHT, INK, 5)
    f.arrow(230, 250, 310, 250, INK, 7, 26)
    f.tex(150, 410, r"p_1,\,V_1,\,T_1", "middle", INK, 44, 250)
    f.tex(430, 410, r"p_2,\,V_2,\,T_2", "middle", INK, 44, 250)
    return f.svg()


def pump():
    f = Fig("kal-ka-pumppu", 580, "Pyöränpumppu: mäntää työnnetään nopeasti alas, ja ilma puristuu pienempään tilaan.", size=44)
    f.arrow(300, 14, 300, 118, FORCE, 10, 32)
    f.tex(330, 62, r"\overline{F}", "start", FORCE, 50)
    f.add('<g transform="translate(0,90)">')
    cylinder(f, 210, 70, 180, 380, 220)
    f.line(300, 45, 300, 206, IRON, 16)
    f.rect(230, 28, 140, 28, IRON, INK, 3, 10)
    step(f, "x", lambda: f.tex(500, 380, r"W > 0", "middle", HEAT, 48, 180))
    f.add("</g>")
    return f.svg()


def dam():
    f = Fig("kal-ka-pato", 480, "Pato, jonka takana on vettä. Padon seinä on alhaalta paksumpi kuin ylhäältä.", size=44)
    f.rect(30, 90, 330, 340, WATER_LIGHT)
    f.line(30, 90, 360, 90, WATER, 6)
    f.path("M360,60 L450,60 L580,430 L360,430 Z", "#c4ccd4", INK, 5)
    f.line(20, 430, 580, 430, INK, 6)
    def answer():
        for y, L in ((140, 32), (230, 82), (320, 132), (405, 182)):
            f.arrow(360 - L, y, 360, y, FORCE, 9, 24)
    step(f, "x", answer)
    return f.svg()


def hero():
    """The topic's own title picture with its snow a shade bluer, so that no large near-white surface stands on the slide (B 825)."""
    spec = importlib.util.spec_from_file_location("kal_unit_hero", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES["hero"]().replace("#f8fbfd", "#e4eef6")


FIGURES = {"hero": hero, "tunnista": tunnista, "pisteet": points, "syvyys": depth, "kaasu": gas, "lait": laws, "kone": engine, "mittari": gauge,
           "celsius": thermo, "pilli": straw, "kupla": bubble, "kuplat": bubble_fbd, "pumppu": pump, "pato": dam}
