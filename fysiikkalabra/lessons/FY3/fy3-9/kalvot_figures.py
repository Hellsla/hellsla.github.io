"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures."""
import math
import re
import importlib.util
import pathlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, COLD, COLD_LIGHT, HOT, HOT_LIGHT, ALUMINIUM, METAL_EDGE, IRON,
                    GLASS, WATER, WATER_LIGHT, SAND, SAND_DARK, HEAT, n)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def bag(f, cx, cy, w, h):
    """A sealed crisp bag, its middle bulge w wide."""
    top, bot, half = cy - h / 2, cy + h / 2, w / 2
    f.path(f"M{n(cx - half * .8)},{n(top)} Q{n(cx - half * 1.2)},{n(cy)} {n(cx - half * .8)},{n(bot)} "
           f"Q{n(cx)},{n(bot + 16)} {n(cx + half * .8)},{n(bot)} Q{n(cx + half * 1.2)},{n(cy)} {n(cx + half * .8)},{n(top)} "
           f"Q{n(cx)},{n(top - 16)} {n(cx - half * .8)},{n(top)} Z", COLD, INK, 3)
    for y in (top - 20, bot):
        f.rect(cx - half * .8 - 6, y, half * 1.6 + 12, 20, ALUMINIUM, INK, 3, 3)
    f.circle(cx, cy, min(w, h) * .18, SAND_DARK, SAND, 4)


def title():
    f = Fig("k39-title", 540, "Sama suljettu sipsipussi kahdesti: lentoasemalla löysä ja lentokoneessa pullea.", size=40)
    bag(f, 160, 280, 170, 250)
    bag(f, 440, 280, 221, 250)
    f.arrow(250, 80, 340, 80, INK, 9, 30)
    f.tex(160, 480, r"\text{maassa}", "middle", INK, 46, 240)
    f.tex(440, 480, r"\text{lennolla}", "middle", INK, 46, 240)
    return f.svg()


def gauge(f, cx, cy, r, ang, needle=True):
    f.circle(cx, cy, r, WHITE, INK, 4)
    for a in range(-120, 121, 40):
        c, s = math.sin(math.radians(a)), -math.cos(math.radians(a))
        f.line(cx + c * (r - 6), cy + s * (r - 6), cx + c * (r - 18), cy + s * (r - 18), MUTED, 3)
    c, s = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
    if needle: f.arrow(cx, cy, cx + c * (r - 14), cy + s * (r - 14), HOT, 5, 18)
    f.circle(cx, cy, 7, INK)


def _opt(fid, value, ang):
    f = Fig(fid, 270, f"Vaihtoehto: painemittari näyttää {value} kPa.", width=300, size=44)
    gauge(f, 150, 100, 90, ang)
    f.tex(150, 232, str(value) + r"\,\text{kPa}", "middle", INK, 46, 260)
    return f.svg()


def opt_100(): return _opt("k39-oa", 100, -60)
def opt_150(): return _opt("k39-ob", 150, -30)
def opt_200(): return _opt("k39-oc", 200, 0)
def opt_400(): return _opt("k39-od", 400, 120)


def syringe_question():
    f = Fig("k39-squeeze", 470, "Suljettu ruisku kahdesti, kaaviokuva: 50 millilitraa ilmaa 100 kilopascalin paineessa, ja mäntä painettuna 25 millilitraan.", size=40)
    for y, gas, label in ((110, 360, r"50\,\text{ml},\; 100\,\text{kPa}"), (330, 180, r"25\,\text{ml},\; p = ?")):
        f.tex(300, y - 74, label, "middle", INK, 42, 460)
        f.rect(80, y - 40, gas, 80, COLD_LIGHT)
        f.path(f"M500,{y - 40} H80 V{y - 12} H40 V{y + 12} H80 V{y + 40} H500", "none", INK, 4)
        f.rect(80 + gas, y - 37, 20, 74, METAL_EDGE, INK, 3)
        f.line(100 + gas, y, 560, y, IRON, 12)
        f.line(560, y - 36, 560, y + 36, IRON, 12)
    f.arrow(560, 420, 420, 420, HOT, 9, 30)
    return f.svg()


def micro():
    f = Fig("k39-micro", 500, "Mikromalli, kaaviokuva: samat kahdeksan hiukkasta tilavuudessa V ja puolet pienemmässä tilavuudessa. "
            "Nopeusnuolet ovat yhtä pitkät, ja pienemmässä tilassa männän osumamerkkejä on kaksi kertaa niin monta.", size=42)
    base = 400
    pos = [(.14, .12, 1, .5), (.55, .08, -.4, 1), (.86, .22, -1, -.3), (.3, .42, -1, .4),
           (.68, .48, .6, -1), (.14, .72, .5, -1), (.46, .84, 1, .2), (.84, .76, -.7, -.8)]
    for x, h, hits in ((40, 300, (.3, .7)), (340, 150, (.15, .38, .62, .85))):
        w, top = 220, base - h
        f.rect(x, top, w, h, GLASS)
        f.path(f"M{x},50 V{base} H{x + w} V50", "none", INK, 4)
        f.rect(x + 3, top - 18, w - 6, 18, ALUMINIUM, INK, 3)
        f.line(x + w / 2, 30, x + w / 2, top - 18, INK, 6)
        f.line(x + w / 2 - 40, 30, x + w / 2 + 40, 30, INK, 8, cap="round")
        for ux, uy, vx, vy in pos:
            px, py = x + 30 + ux * (w - 60), top + 24 + uy * (h - 48)
            f.circle(px, py, 10, COLD)
            L = math.hypot(vx, vy)
            f.arrow(px + vx / L * 10, py + vy / L * 10, px + vx / L * 34, py + vy / L * 34, HEAT, 3.5, 12)
        if x == 340: f.add('<g class="f" data-f="r">')     # the smaller volume's hits come with the sentence
        for hx in hits:
            cx, cy, r, q = x + hx * w, top + 9, 15, 5
            pts = [(cx, cy - r), (cx + q, cy - q), (cx + r, cy), (cx + q, cy + q), (cx, cy + r), (cx - q, cy + q), (cx - r, cy), (cx - q, cy - q)]
            f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", INK)
        if x == 340: f.add("</g>")
    f.tex(150, 450, r"V,\; p", "middle", INK, 46, 220)
    step(f, "r", lambda: f.tex(450, 450, r"\tfrac{V}{2},\; 2p", "middle", HOT, 46, 240))
    return f.svg()


def cylinder(f, x, w, h, base, gas, col, length, weight=True, lid=False):
    top = base - h
    wall = h if lid else 270          # a closed rigid vessel ends at its lid; an open cylinder goes on above the piston
    f.rect(x, top, w, h, gas)
    f.path(f"M{x},{base - wall} V{base} H{x + w} V{base - wall}", "none", INK, 4)
    for ux, uy, vx, vy in ((.18, .2, 1, .4), (.8, .3, -1, .6), (.45, .55, .5, -1), (.78, .82, -1, -.5), (.2, .8, 1, -.3)):
        px, py = x + 16 + ux * (w - 32), top + 16 + uy * (h - 32)
        f.circle(px, py, 9, col)
        L = math.hypot(vx, vy)
        f.arrow(px + vx / L * 9, py + vy / L * 9, px + vx / L * (9 + length), py + vy / L * (9 + length), HEAT, 3.5, 11)
    if lid:
        f.rect(x - 6, top - 18, w + 12, 18, IRON, INK, 3)
    else:
        f.rect(x + 3, top - 16, w - 6, 16, ALUMINIUM, INK, 3)
    if weight:
        f.rect(x + 25, top - 56, w - 50, 40, IRON, INK, 3, 4)


def three_types():
    f = Fig("k39-types", 560, "Kolme tilanmuutosta: isotermisessä lämpötila, isobaarisessa paine ja isokoorisessa tilavuus pysyy vakiona.", size=42)
    for y, name, const, icon in ((95, "isoterminen", r"T\ \text{vakio}", "therm"), (280, "isobaarinen", r"p\ \text{vakio}", "weight"),
                                 (465, "isokoorinen", r"V\ \text{vakio}", "lid")):
        if icon == "therm":
            f.rect(62, y - 75, 26, 120, GLASS, INK, 3, 13)
            f.circle(75, y + 50, 26, HOT, INK, 3)
            f.rect(68, y - 10, 14, 55, HOT)
        elif icon == "weight":
            f.path(f"M30,{y - 40} V{y + 70} H130 V{y - 40}", "none", INK, 4)
            f.rect(33, y + 5, 94, 63, COLD_LIGHT)
            f.rect(33, y - 9, 94, 14, ALUMINIUM, INK, 3)
            f.rect(52, y - 62, 56, 53, IRON, INK, 3, 4)
        else:
            f.rect(32, y - 40, 96, 108, COLD_LIGHT, INK, 4)
            f.rect(20, y - 60, 120, 20, IRON, INK, 3)
        f.tex(180, y - 34, r"\text{" + name + "}", "start", INK, 46, 380)
        f.tex(180, y + 34, const, "start", HOT, 46, 300)
    return f.svg()


def boyle_areas():
    f = Fig("k39-areas", 520, "Paine tilavuuden funktiona on laskeva kaari. Kaaren kahteen pisteeseen piirretyt suorakulmiot p kertaa V ovat yhtä suuret.", size=42)
    a = Axes(f, (100, 420), (480, 70), x=(0, 4), y=(0, 4), xticks=[], yticks=[], xlabel=r"V", ylabel=None, grid=False)
    f.tex(a.x0, a.y1 - 56, r"p", "middle", INK, 46, 60)
    for v, col, i in ((1.2, COLD, "1"), (3.0, HOT, "2")):
        p = 3 / v
        f.rect(a.X(0), a.Y(p), a.X(v) - a.X(0), a.Y(0) - a.Y(p), col, col, 4, extra='fill-opacity="0.14"')
        f.tex(a.X(v), 462, "V_" + i, "middle", col, 46, 80)
        f.tex(a.X(0) - 14, a.Y(p), "p_" + i, "end", col, 46, 70)
    a.curve(lambda v: 3 / v, .8, 4, INK, 5)
    a.point(1.2, 2.5, COLD, 10); a.point(3.0, 1.0, HOT, 10)
    return f.svg()


def _graph(fid, label, xlabel, line):
    f = Fig(fid, 420, label, size=44)
    a = Axes(f, (80, 350), (450, 80), x=(0, 1), y=(0, 1), xticks=[], yticks=[], xlabel=xlabel, ylabel=None, grid=False)
    f.tex(a.x0, a.y1 - 56, "p", "middle", INK, 46, 60)
    if line:
        a.line([(0, 0), (1, .95)], MUTED, 3, "10 8")
    for v in (.30, .38, .50, .70, .95):
        a.point(.27 / v if line else v, .2565 / v, WATER, 11)
    return f.svg()


def pv_points():
    return _graph("k39-pv", "Mittauspisteet (V, p)-koordinaatistossa asettuvat laskevalle kaarelle.", r"V", False)


def inv_points():
    return _graph("k39-inv", "Samat mittaukset (1/V, p)-koordinaatistossa asettuvat origon kautta kulkevalle suoralle.", r"1/V", True)


def bags():
    f = Fig("k39-bags", 540, "Sipsipussi lentoasemalla, 0,80 litraa ilmaa 101 kilopascalin paineessa, ja sama pussi lennolla 78 kilopascalin paineessa.", size=40)
    for cx, w, head, v, p, col in ((150, 160, "lentoasemalla", r"V_1 = 0{,}80\,\textsf{l}", r"p_1 = 101\,\text{kPa}", INK),
                                   (450, 208, "lennolla", r"V_2 = ?", r"p_2 = 78\,\text{kPa}", HOT)):
        f.tex(cx, 34, r"\text{" + head + "}", "middle", col, 42, 290)
        bag(f, cx, 230, w, 250)
        f.tex(cx, 430, v, "middle", col, 42, 290)
        f.tex(cx, 495, p, "middle", INK, 40, 290)
    return f.svg()


def bag_free():
    f = Fig("k39-bagfree", 500, "Laajentunut sipsipussi lennolla: pussin sisällä ja ympärillä on sama paine.", size=42)
    bag(f, 300, 250, 250, 280)
    f.tex(300, 40, r"p_\text{sisä} = p_\text{ulko}", "middle", INK, 46, 420)
    f.tex(300, 465, r"T\ \text{vakio}", "middle", INK, 46, 300)
    return f.svg()


def heating():
    f = Fig("k39-heating", 500, "Kaaviokuva: kaasu lämpenee ja hiukkaset nopeutuvat. Vapaan männän alla tilavuus kasvaa, ja paine pysyy samana.", size=42)
    base = 400
    cylinder(f, 60, 170, 120, base, COLD_LIGHT, COLD, 18)
    f.tex(145, 455, r"\text{kylmä}", "middle", COLD, 44, 220)
    def warm():
        cylinder(f, 370, 170, 180, base, HOT_LIGHT, HOT, 34)
        f.block_arrow(260, 340, 340, 340, HEAT, 22, 44, 30)
        f.tex(455, 455, r"\text{lämmin}", "middle", HOT, 44, 220)
        f.tex(300, 70, r"p\ \text{vakio}", "middle", INK, 46, 240)
    step(f, "r", warm)
    return f.svg()


def two_processes():
    f = Fig("k39-two", 540, "Isobaarinen: vapaa mäntä nousee ja tilavuus kasvaa. Isokoorinen: lukittu kansi, ja mittarin näyttämä paine kasvaa.", size=42)
    f.tex(150, 36, r"p\ \text{vakio}", "middle", INK, 46, 240)
    f.tex(450, 36, r"V\ \text{vakio}", "middle", INK, 46, 240)
    f.line(300, 20, 300, 520, MUTED, 2.5, "8 6")
    base = 430
    cylinder(f, 75, 150, 180, base, HOT_LIGHT, HOT, 30)
    cylinder(f, 375, 150, 140, base, HOT_LIGHT, HOT, 30, weight=False, lid=True)
    f.line(450, base - 158, 450, base - 180, INK, 6)
    gauge(f, 450, base - 240, 60, 40)
    f.arrow(44, 300, 44, 180, HOT, 9, 30)
    f.tex(150, 490, r"V\ \text{kasvaa}", "middle", HOT, 46, 280)
    f.tex(450, 490, r"p\ \text{kasvaa}", "middle", HOT, 46, 280)
    return f.svg()


def rigid():
    f = Fig("k39-rigid", 500, "Jäykkä suljettu astia, jossa on painemittari, lämpötilassa 20 ja 40 celsiusastetta.", size=42)
    for x, gas, col, length, t, ang in ((50, COLD_LIGHT, COLD, 22, r"20\,{}^\circ\text{C}", -30), (370, HOT_LIGHT, HOT, 30, r"40\,{}^\circ\text{C}", -24)):
        cylinder(f, x, 180, 150, 410, gas, col, length, weight=False, lid=True)
        f.line(x + 90, 242, x + 90, 210, INK, 6)
        gauge(f, x + 90, 140, 70, ang, needle=x < 300)
        if x > 300:
            c, s = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
            step(f, "r", lambda: (f.arrow(x + 90, 140, x + 90 + c * 56, 140 + s * 56, HOT, 5, 18), f.circle(x + 90, 140, 7, INK)))
        f.tex(x + 90, 460, t, "middle", col, 46, 220)
    f.block_arrow(268, 340, 332, 340, HEAT, 22, 44, 28)
    return f.svg()


def zero():
    f = Fig("k39-zero", 500, "Paine kelvinlämpötilan funktiona vakiotilavuudessa. Mittauspisteet ovat suoralla, jonka katkoviivalla piirretty "
            "jatke kulkee origon eli absoluuttisen nollapisteen kautta.", size=42)
    a = Axes(f, (80, 390), (480, 80), x=(0, 400), y=(0, 160), xticks=[], yticks=[], xlabel=r"T", ylabel=None, grid=False)
    f.tex(a.x0, a.y1 - 54, "p", "middle", INK, 46, 60)
    a.line([(250, 100), (380, 152)], WATER, 5)
    for t in (260, 295, 330, 365):
        a.point(t, .4 * t, WATER, 11)
    def ext():
        a.line([(0, 0), (250, 100)], MUTED, 4, "12 9")
        f.tex(a.X(190), 335, r"\text{jatke}", "middle", MUTED, 42, 160)
        f.tex(a.X(0), 450, r"0\,\text{K} \approx -273\,{}^\circ\text{C}", "start", HOT, 44, 420)
    step(f, "r", ext)
    return f.svg()


def summary():
    f = Fig("k39-summary", 500, "Sipsipussi lennolla pulleana ja laskeutumisen jälkeen taas löysänä.", size=42)
    bag(f, 160, 240, 221, 260)
    bag(f, 450, 240, 165, 260)
    f.arrow(280, 60, 350, 60, INK, 8, 28)
    f.tex(160, 445, r"\text{lennolla}", "middle", INK, 46, 250)
    f.tex(450, 445, r"\text{maassa}", "middle", INK, 46, 250)
    return f.svg()


FIGURES = {"title": title, "opt-100": opt_100, "opt-150": opt_150, "opt-200": opt_200, "opt-400": opt_400,
           "squeeze": syringe_question, "micro": micro, "types": three_types, "areas": boyle_areas, "pv-points": pv_points,
           "inv-points": inv_points, "bags": bags, "bag-free": bag_free, "heating": heating, "two": two_processes,
           "rigid": rigid, "zero": zero, "summary": summary}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("areas", (0, 18, 0, 0)),):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
