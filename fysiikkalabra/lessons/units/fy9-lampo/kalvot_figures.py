"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
hot red, cold blue, liquid water blue; paths and axes ink or muted."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, SAND_LIGHT, SAND, GOOD_LIGHT, COLD_LIGHT, COLD, GOOD, IRON, HOT, HOT_LIGHT,
                    HEAT, HEAT_LIGHT, WATER, WATER_LIGHT, ICE, ICE_EDGE, GLASS, n)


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
    return chart("kal-la-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("lämpötila muuttuu, olomuoto ei", r"$Q = cm\Delta T$"),
        ("sulaa, höyrystyy tai tiivistyy", r"$Q = sm,\ Q = rm$"),
        ("eristetty astia, kaksi ainetta", r"$Q_\text{luovutettu} = Q_\text{vastaanotettu}$"),
        ("lämpö ja työ muuttavat sisäenergiaa", r"$\Delta U = Q + W$"),
        ("kappale tai neste laajenee", r"$\Delta l = \alpha l_0 \Delta T,\ \Delta V = \gamma V_0 \Delta T$"),
        ("lämpöä seinän tai ikkunan läpi", r"$P = UA\Delta T$")], lw=600)


def beaker(f, x, y, w, h, level, fill=WATER_LIGHT):
    f.rect(x, y + h * (1 - level), w, h * level, fill)
    f.path(f"M{x},{y} L{x},{y + h} L{x + w},{y + h} L{x + w},{y}", "none", INK, 5)


def steam_burn():
    f = Fig("kal-la-hoyry", 480, "Kaksi astiaa: vasemmalla kiehuvaa vettä 100 celsiusasteessa, oikealla 100 celsiusasteen "
            "vesihöyryä. Kummankin massa on sama.", size=40)
    beaker(f, 60, 130, 200, 280, 0.45)
    f.rect(340, 130, 200, 280, "#f1f3f5", INK, 5, 8)
    for x, y in ((380, 180), (450, 230), (400, 310), (500, 350), (480, 170), (370, 380)):
        f.circle(x, y, 13, WATER)
    f.tex(160, 80, r"\text{vesi}", "middle", INK, 44, 200)
    f.tex(440, 80, r"\text{höyry}", "middle", INK, 44, 200)
    f.tex(160, 450, r"100\,{}^\circ\text{C}", "middle", HOT, 40, 200)
    f.tex(440, 450, r"100\,{}^\circ\text{C}", "middle", HOT, 40, 200)
    return f.svg()


def particles():
    f = Fig("kal-la-hiukkaset", 440, "Kaksi astiallista hiukkasia: kylmässä aineessa hiukkaset liikkuvat hitaasti, kuumassa "
            "nopeasti. Nuoli kuumasta kylmään esittää lämpönä siirtyvää energiaa.", size=42)
    for x0, fill, L, name in ((30, COLD_LIGHT, 22, r"\text{kylmä}"), (370, HOT_LIGHT, 55, r"\text{kuuma}")):
        f.rect(x0, 110, 200, 240, fill, INK, 4, 14)
        for dx, dy, a in ((45, 50, 20), (140, 60, 150), (60, 130, 290), (140, 140, 45), (55, 195, 200), (135, 200, 330)):
            x, y = x0 + dx, 110 + dy
            r = math.radians(a)
            f.arrow(x, y, x + L * math.cos(r), y - L * math.sin(r), INK, 3, 12)
            f.circle(x, y, 12, WHITE, INK, 3)
        f.tex(x0 + 100, 400, name, "middle", INK, 44, 190)
    f.block_arrow(355, 230, 245, 230, HEAT, 30, 70, 45)
    f.tex(300, 160, r"Q", "middle", HEAT, 52)
    return f.svg()


def melting():
    f = Fig("kal-la-sulaa", 460, "Lämpötila siirtyneen lämmön funktiona: jää lämpenee, sulamisen aikana lämpötila pysyy vakiona, "
            "ja sitten vesi lämpenee.", size=40)
    ax = Axes(f, (80, 390), (530, 70), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel=r"Q", ylabel=r"\theta", grid=False, arrow_room=28, origin_label=False)
    ax.line([(0, 1), (2, 4)], COLD, 8)
    ax.line([(2, 4), (6, 4)], HOT, 8)
    ax.line([(6, 4), (8.6, 5.95)], COLD, 8)
    f.tex(ax.X(4), ax.Y(4) - 42, r"\text{sulaa}", "middle", INK, 40, 200)
    f.tex(ax.X(1.6), ax.Y(1.7), r"\text{jää}", "start", INK, 40, 140)
    f.tex(ax.X(7.7), ax.Y(3.1), r"\text{vesi}", "start", INK, 40, 140)
    step(f, "x", lambda: f.tex(ax.X(4.9), ax.Y(4) + 50, r"Q = sm", "middle", HOT, 46, 220))
    return f.svg()


def curve():
    f = Fig("kal-la-kayra", 500, "Lämpötila siirtyneen lämmön funktiona: jää lämpenee, sulaa, vesi lämpenee ja höyrystyy. "
            "Sulaminen ja höyrystyminen näkyvät vaakasuorina osina.", size=40)
    ax = Axes(f, (80, 430), (530, 60), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel=r"Q", ylabel=r"\theta", grid=False, arrow_room=28, origin_label=False)
    ax.line([(0, 0.6), (0.6, 3)], COLD, 8)
    ax.line([(0.6, 3), (3, 3)], HOT, 8)
    ax.line([(3, 3), (5.6, 8)], COLD, 8)
    ax.line([(5.6, 8), (9.6, 8)], HOT, 8)
    f.tex(ax.X(3.9), ax.Y(3) + 46, r"Q = sm", "middle", HOT, 44, 210)
    f.tex(ax.X(7.6), ax.Y(8) - 44, r"Q = rm", "middle", HOT, 44, 210)
    f.tex(ax.X(5.2), ax.Y(4.8), r"Q = cm\Delta T", "start", COLD, 44, 250)
    return f.svg()


def two_cups():
    f = Fig("kal-la-kupit", 430, "Kaksi astiaa: suuressa 0,30 kilogrammaa vettä 20 celsiusasteessa, pienessä 0,10 kilogrammaa "
            "vettä 80 celsiusasteessa. Vedet kaadetaan yhteen.", size=40)
    beaker(f, 40, 100, 240, 260, 0.75, COLD_LIGHT)
    beaker(f, 380, 200, 160, 160, 0.55, HOT_LIGHT)
    f.tex(160, 60, r"0{,}30\,\text{kg}", "middle", INK, 42, 240)
    f.tex(460, 160, r"0{,}10\,\text{kg}", "middle", INK, 42, 240)
    f.tex(160, 400, r"20\,{}^\circ\text{C}", "middle", COLD, 42, 220)
    f.tex(460, 400, r"80\,{}^\circ\text{C}", "middle", HOT, 42, 220)
    return f.svg()


def hole():
    f = Fig("kal-la-reika", 420, "Metallilevy, jossa on pyöreä reikä, ennen lämmitystä.", size=40)
    cx, cy = 300, 205
    f.rect(cx - 190, cy - 150, 380, 300, "#c4ccd4", INK, 4, 6)
    f.circle(cx, cy, 80, WHITE, INK, 4)
    f.tex(cx, 390, r"\text{ennen}", "middle", INK, 40, 200)
    return f.svg()


def hole_grown():
    f = Fig("kal-la-reika2", 440, "Lämmitetty levy: levy ja reikä ovat molemmat suurentuneet, alkuperäiset reunat on piirretty "
            "katkoviivalla.", size=40)
    cx, cy = 300, 195
    f.rect(cx - 220, cy - 174, 440, 348, "#e2b9a8", INK, 4, 6)
    f.circle(cx, cy, 93, WHITE, INK, 4)
    f.add(f'<rect x="{cx - 190}" y="{cy - 150}" width="380" height="300" fill="none" stroke="{MUTED}" stroke-width="4" stroke-dasharray="12 9"/>')
    f.add(f'<circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="{MUTED}" stroke-width="4" stroke-dasharray="12 9"/>')
    f.tex(cx, 410, r"\text{lämmin}", "middle", HOT, 40, 220)
    return f.svg()


def isolated():
    f = Fig("kal-la-eristys", 460, "Eristetty astia, jossa kuuma kappale vedessä. Nuolet kuumasta kappaleesta veteen esittävät "
            "siirtyvää lämpöä, eikä lämpöä siirry ulos.", size=42)
    f.rect(100, 40, 400, 340, "#d9b26a", INK, 4, 24)
    f.rect(135, 75, 330, 270, WATER_LIGHT, INK, 4, 10)
    f.rect(240, 190, 120, 100, HOT_LIGHT, HOT, 5, 8)
    f.arrow(240, 240, 160, 240, HEAT, 9, 28); f.arrow(360, 240, 440, 240, HEAT, 9, 28)
    f.arrow(300, 190, 300, 100, HEAT, 9, 28)
    f.tex(330, 125, r"Q", "start", HEAT, 50)
    f.tex(300, 425, r"\text{eristetty astia}", "middle", INK, 40, 360)
    return f.svg()


def wall():
    f = Fig("kal-la-seina", 460, "Seinä lämpimän huoneen ja kylmän ulkoilman välissä. Nuoli seinän läpi osoittaa lämpimästä "
            "kylmään.", size=42)
    f.rect(0, 40, 230, 340, HOT_LIGHT); f.rect(370, 40, 230, 340, COLD_LIGHT)
    f.rect(230, 40, 140, 340, "#d9b26a", INK, 4)
    f.block_arrow(150, 215, 480, 215, HEAT, 34, 80, 55)
    f.tex(115, 100, r"21\,{}^\circ\text{C}", "middle", HOT, 46, 200)
    f.tex(485, 100, r"-15\,{}^\circ\text{C}", "middle", COLD, 46, 200)
    f.tex(300, 310, r"A,\,U", "middle", INK, 50, 130)
    f.tex(300, 425, r"\text{seinä}", "middle", INK, 40, 260)
    return f.svg()


def kettle():
    f = Fig("kal-la-keitin", 460, "Vedenkeitin, jossa on 1,2 kilogrammaa vettä. Keittimen teho on 2,0 kilowattia.", size=40)
    beaker(f, 160, 90, 250, 300, 0.7)
    f.path("M410,140 Q500,140 495,230 Q490,320 410,320", "none", INK, 14)
    f.rect(140, 390, 290, 36, IRON, INK, 4, 8)
    f.path("M200,365 l30,-24 l30,24 l30,-24 l30,24 l30,-24 l30,24", "none", HOT, 8)
    f.tex(285, 270, r"m = 1{,}2\,\text{kg}", "middle", INK, 40, 240)
    f.tex(285, 50, r"P = 2{,}0\,\text{kW}", "middle", INK, 42, 260)
    return f.svg()


def energy_flow():
    f = Fig("kal-la-virta", 440, "Energiakaavio: sähköenergiasta suurin osa siirtyy veteen lämpönä ja pieni osa ympäristöön.", size=42)
    f.rect(20, 120, 320, 90, HEAT_LIGHT)
    f.block_arrow(330, 160, 580, 160, HEAT, 80, 140, 70)
    f.path("M330,205 Q410,205 410,320", "none", MUTED, 10)
    f.path("M398,318 L422,318 L410,344 Z", MUTED)
    f.tex(175, 165, r"E = Pt", "middle", INK, 48, 260)
    f.tex(455, 62, r"\text{veteen}", "middle", INK, 40, 220)
    f.tex(410, 405, r"\text{häviöt}", "middle", INK, 40, 220)
    return f.svg()


def sweat():
    f = Fig("kal-la-hiki", 440, "Iho, jolla on vesipisaroita. Pisaroista lähtee höyryä ylöspäin.", size=42)
    f.rect(20, 300, 560, 120, "#f2c9a5", INK, 4, 16)
    for x in (150, 300, 450):
        f.path(f"M{x},215 Q{x + 45},270 {x + 40},285 Q{x},310 {x - 40},285 Q{x - 45},270 {x},215 Z", WATER_LIGHT, WATER, 4)
        f.arrow(x, 200, x, 100, COLD, 7, 24)
    f.tex(300, 55, r"\text{haihtuminen}", "middle", COLD, 42, 320)
    def answer():
        for x in (150, 300, 450): f.arrow(x, 375, x, 300, HEAT, 9, 28)
        f.tex(375, 380, r"Q", "middle", HEAT, 52)
    step(f, "x", answer)
    return f.svg()


FIGURES = {"tunnista": tunnista, "hoyry": steam_burn, "hiukkaset": particles, "sulaa": melting, "kayra": curve, "kupit": two_cups, "reika": hole,
           "reika-lammin": hole_grown, "eristys": isolated, "seina": wall, "keitin": kettle, "virta": energy_flow, "hiki": sweat}
