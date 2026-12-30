"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Energy flow in the heat colour, wind
and water velocity blue, as in the page's figures (figures.py). Heads, radii and arrow lengths are to scale where the
figure compares them."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import (Fig, Axes, fi, INK, MUTED, WHITE, RULE, METAL_EDGE, ALUMINIUM, IRON, SAND, SAND_LIGHT, GOOD, GOOD_LIGHT,
                    GLASS, ICE, WATER, WATER_LIGHT, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, n)

_spec = importlib.util.spec_from_file_location("fy415_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def _widen(svg, text, w, dx=0, dy=0):
    """The label holding `text` in a page figure: a wider box (so it does not wrap when enlarged), moved by dx, dy."""
    text = figlib.TEXTS.get(text, text)
    for m in re.finditer(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"[^>]*>(?:(?!</foreignObject>).)*</foreignObject>', svg):
        if text in m[0]:
            x = float(m[1]) - (w - float(m[3])) / 2 if "justify-content:center" in m[0] else float(m[1])
            new = m[0].replace(f'x="{m[1]}" y="{m[2]}" width="{m[3]}"', f'x="{x + dx:g}" y="{float(m[2]) + dy:g}" width="{w}"')
            svg = svg.replace(m[0], new)
    return svg


def vesivoimala():
    svg = _widen(page.vesivoimala(), "E_\\text{p} = mgh", 170)
    return _widen(svg, "turbiini", 130, -12, -8)


def ilmalierio():
    svg = _widen(page.ilmalierio(), "s = vt", 130, 0, 6)
    svg = _widen(svg, "m = \\rho A v t", 180)
    svg = _widen(svg, "A = \\pi r^2", 150, -4)
    # the air's mass is a step of its own, shown with the slide's m = ρAvt
    text = figlib.TEXTS.get("m = \\rho A v t", "m = \\rho A v t")
    mass = [m[0] for m in re.finditer(r"<foreignObject (?:(?!</foreignObject>).)*</foreignObject>", svg, re.S) if text in m[0]]
    if len(mass) != 1: raise ValueError(f"ilmalierio: {len(mass)} mass labels")
    return svg.replace(mass[0], f'<g class="f" data-f="m">{mass[0]}</g>')


def title():
    """The opening picture composed for the title's nearly square box: turbines on the ridge, the station below."""
    f = Fig("kal-title", 600, "Vesivoimalaitos padolla ja tuulivoimaloita harjanteella.")
    f.rect(0, 0, 600, 600, ICE)
    for x, y in ((90, 70), (420, 50)):
        for dx, dy, r in ((0, 0, 26), (32, -12, 34), (68, 0, 26)):
            f.circle(x + dx, y + dy, r, WHITE)
    f.path("M0,300 Q150,230 320,270 T600,250 V600 H0 Z", GOOD_LIGHT)
    for x, y, r in ((125, 165, 95), (320, 135, 115), (500, 180, 85)):
        _turbine(f, x, y, r, 275, 9)
    f.path("M0,330 Q200,300 300,330 T600,320 V600 H0 Z", GOOD)
    f.path("M70,372 Q120,330 200,328 H430 Q500,332 540,372 Z", WATER_LIGHT)
    f.path("M175,460 H430 L560,600 H40 Z", WATER_LIGHT)
    f.path("M60,370 H540 L522,470 H78 Z", ALUMINIUM, INK, 3)
    f.rect(140, 270, 320, 102, SAND_LIGHT, INK, 3, 4)
    f.path("M128,272 L150,232 H450 L472,272 Z", "#c92a2a", INK, 3)
    for k in range(6):
        x = 160 + k * 50
        f.path(f"M{x},352 V310 Q{x + 14},286 {x + 28},310 V352 Z", GLASS, INK, 2.5)
    for x in (180, 300, 420):
        f.path(f"M{x - 34},470 Q{x - 34},426 {x},426 Q{x + 34},426 {x + 34},470 Z", INK)
        for j in range(5):
            f.circle(x - 32 + 16 * j, 478 + (j % 2) * 7, 17, WHITE)
    for x, y in ((150, 540), (320, 560), (400, 520)):
        f.path(f"M{x},{y} q18,-9 36,0 t36,0", stroke=WHITE, w=4)
    return f.svg()


def vuoksi():
    """The two Vuoksi plants with the same flow: heads 7,8 m and 24 m to scale (10 units per metre)."""
    f = Fig("kal-vuoksi", 460, "Tainionkosken ja Imatran voimalaitosten putouskorkeudet samassa mittakaavassa, 7,8 m ja 24 m. "
            "Virtaama on lähes sama. Tehot 62 MW ja 192 MW.", size=30)
    low = 350
    for x0, h, name, P, ht in ((20, 7.8, "Tainionkoski", 62, r"7{,}8\,\text{m}"), (320, 24, "Imatra", 192, r"24\,\text{m}")):
        top = low - 10 * h
        f.rect(x0 + 155, low, 105, 50, WATER_LIGHT)                                       # lower water
        f.line(x0, low + 50, x0 + 260, low + 50, INK, 2.5)
        f.tex(x0 + 130, 30, rf"\text{{{name}}}", "middle", INK, 32, 240)
        f.tex(x0 + 130, 438, rf"{P}\,\text{{MW}}", "middle", INK, 34, 180)
        f.add('<g class="f" data-f="h">')                   # dam, water levels and head: the explanation
        f.rect(x0, top, 90, low - top + 50, WATER_LIGHT)                                  # upper water
        f.path(f"M{x0 + 90},{top - 14} H{x0 + 120} L{x0 + 155},{low + 50} H{x0 + 90} Z", ALUMINIUM, INK, 2.5)
        f.line(x0, low + 50, x0 + 90, low + 50, INK, 2.5)
        f.line(x0 + 120, top, x0 + 225, top, MUTED, 2, "7 5")
        x = x0 + 205
        f.line(x, top, x, low, INK, 3)
        for y in (top, low): f.line(x - 12, y, x + 12, y, INK, 3)
        f.tex(x0 + 130, top - 40, ht, "start", INK, 32, 140)
        f.add("</g>")
    return f.svg()


def flow():
    """An energy flow of the lesson's own question, widths to scale: 100 MW in, 90 MW electricity, 10 MW elsewhere."""
    f = Fig("kal-flow", 440, "Energiavirta: vedestä otetaan teho 100 MW, sähköteho on 90 MW ja 10 MW päätyy muualle. Nuolten leveydet ovat mittakaavassa.", size=32)
    f.rect(20, 90, 250, 200, "#a9d1f0")
    f.path("M270,90 H420 V60 L580,180 L420,300 V270 H270 Z", HEAT_LIGHT)
    f.path("M270,270 H300 Q350,270 350,320 V350 H330 V320 Q330,290 300,290 H270 Z", "#c4ccd4")
    f.path("M318,350 H362 L340,378 Z", "#c4ccd4")
    f.tex(145, 190, r"P_\text{o} = 100\,\text{MW}", "middle", INK, 32, 270)
    f.tex(390, 180, r"P_\text{a} = 90\,\text{MW}", "middle", INK, 32, 260)
    f.tex(340, 410, r"10\,\text{MW}\text{: häviöt}", "middle", INK, 32, 300)
    f.tex(145, 55, r"\text{vesi}", "middle", INK, 32, 150)
    f.tex(505, 40, r"\text{sähkö}", "middle", INK, 32, 150)
    return f.svg()


def head():
    """The water that flows in time t, V = Qt, falls the head h."""
    f = Fig("kal-head", 460, "Periaatekuva: ajassa t turbiinien läpi virtaa vesimäärä V = Qt, joka putoaa putouskorkeuden h yläaltaasta alaveteen.", size=34)
    f.rect(20, 120, 200, 300, WATER_LIGHT)
    f.path("M220,90 H270 L350,420 H220 Z", ALUMINIUM, INK, 3)
    f.rect(350, 350, 230, 70, WATER_LIGHT)
    f.line(20, 420, 580, 420, INK, 3)
    f.rect(40, 130, 160, 70, WATER, INK, 3, 6)
    f.tex(120, 165, r"V = Qt", "middle", WHITE, 30, 140)
    f.line(270, 120, 525, 120, MUTED, 2, "8 6")
    f.line(490, 120, 490, 350, INK, 3)
    for y in (120, 350): f.line(474, y, 506, y, INK, 3)
    f.tex(515, 235, "h", "start", INK, 44)
    f.tex(120, 60, r"\text{yläallas}", "middle", INK, 32, 180)
    f.tex(465, 390, r"\text{alavesi}", "middle", INK, 32, 180)
    return f.svg()


def small():
    """The second example: a small plant, head 5,5 m, 18 m³/s."""
    f = Fig("kal-small", 420, "Tilannekuva: pienvesivoimala padolla. Putouskorkeus on 5,5 m ja virtaama 18 kuutiometriä sekunnissa.", size=34)
    f.rect(0, 0, 600, 420, GLASS, None, 0, 14)
    f.rect(0, 150, 225, 230, WATER_LIGHT)
    f.path("M220,135 H265 L310,380 H220 Z", ALUMINIUM, INK, 3)
    f.rect(290, 310, 310, 70, WATER_LIGHT)
    f.rect(315, 225, 120, 85, SAND_LIGHT, INK, 3, 4)
    f.path("M305,225 L375,175 L445,225 Z", "#c92a2a", INK, 3)
    f.rect(358, 255, 36, 55, GLASS, INK, 2)
    f.rect(0, 380, 600, 40, SAND)
    f.arrow(30, 250, 185, 250, COLD, 9, 28)
    f.tex(110, 90, r"Q = 18\,\text{m}^3/\text{s}", "middle", INK, 32, 220)
    f.line(225, 150, 565, 150, MUTED, 2, "8 6")
    f.line(520, 150, 520, 310, INK, 3)
    for y in (150, 310): f.line(504, y, 536, y, INK, 3)
    f.tex(475, 100, r"h = 5{,}5\,\text{m}", "middle", INK, 34, 190)
    return f.svg()


def _turbine(f, cx, cy, r, ground, blade=10):
    f.path(f"M{n(cx - 5)},{n(cy)} L{n(cx - 11)},{n(ground)} H{n(cx + 11)} L{n(cx + 5)},{n(cy)} Z", WHITE, INK, 2.5)
    for k in range(3):
        a = math.radians(90 + 120 * k)
        ux, uy = math.cos(a), -math.sin(a)
        px, py = -uy, ux
        tip = (cx + r * ux, cy + r * uy)
        m = (cx + 0.35 * r * ux, cy + 0.35 * r * uy)
        f.path(f"M{n(cx)},{n(cy)} L{n(m[0] + blade * px)},{n(m[1] + blade * py)} L{n(tip[0])},{n(tip[1])} L{n(m[0] - blade * px * .4)},{n(m[1] - blade * py * .4)} Z", WHITE, INK, 2.5)
    f.circle(cx, cy, 10, ALUMINIUM, INK, 2.5)


def rotor():
    f = Fig("kal-rotor", 500, "Tuulivoimalan roottori edestä: lapojen pyyhkäisemä ympyrä, jonka säde on r ja pinta-ala A = πr².", size=34)
    cx, cy, r = 300, 220, 180
    f.circle(cx, cy, r, COLD_LIGHT, COLD, 3)
    _turbine(f, cx, cy, r, 480)
    f.line(cx, cy, cx + r, cy, INK, 3)
    f.circle(cx, cy, 6, INK)
    f.tex(cx + 100, cy - 26, "r", "middle", INK, 42)
    f.tex(cx - 92, cy - 62, r"A = \pi r^2", "middle", INK, 36, 160)
    f.line(40, 480, 560, 480, INK, 3)
    return f.svg()


def double():
    """The same rotor in wind v and 2v: the arrows' lengths are 1 : 2."""
    f = Fig("kal-double", 500, "Sama roottori kahdessa tuulessa: ylempänä tuulen nopeus v, alempana 2v. Nuolten pituudet ovat suhteessa 1 : 2.", size=36)
    for cy, L, tex in ((125, 130, r"\overline{v}"), (375, 260, r"2\overline{v}")):
        f.arrow(40, cy, 40 + L, cy, COLD, 9, 30)
        f.tex(40 + L / 2, cy - 45, tex, "middle", COLD, 44, 120)
        cx = 460
        f.path(f"M{cx + 12},{cy + 5} L{cx + 6},{cy + 112} H{cx + 34} L{cx + 28},{cy + 5} Z", WHITE, INK, 2.5)
        f.path(f"M{cx},{cy} Q{cx - 16},{cy - 55} {cx - 3},{cy - 105} H{cx + 7} Q{cx + 12},{cy - 55} {cx},{cy} Z", WHITE, INK, 2.5)
        f.path(f"M{cx},{cy} Q{cx - 16},{cy + 55} {cx - 3},{cy + 105} H{cx + 7} Q{cx + 12},{cy + 55} {cx},{cy} Z", WHITE, INK, 2.5)
        f.rect(cx, cy - 13, 60, 26, WHITE, INK, 2.5, 8)
        f.circle(cx, cy, 10, ALUMINIUM, INK, 2.5)
    return f.svg()


def curve():
    """The page's V82 power curve and the model curve, with larger letters for the back row."""
    f = Fig("kal-curve", 480, "Vestas V82 -tuulivoimalan tehokäyrä (mustat pisteet) ja mallin käyrä ½ηρAv³ (katkoviiva, η = 0,45). "
            "Pisteet tasaantuvat 1650 kilowattiin noin 13 m/s:n tuulesta alkaen.", size=30)
    ax = Axes(f, (110, 410), (520, 60), x=(0, 20), y=(0, 1800), xticks=[4, 8, 12, 16, 20], yticks=[400, 800, 1200, 1600],
              xlabel=r"v\ (\text{m/s})", ylabel=r"P\ (\text{kW})")
    vmax = (1800e3 / (0.45 * 0.5 * page.RHO_A * page.A82)) ** (1 / 3)
    ax.curve(lambda v: 0.45 * 0.5 * page.RHO_A * page.A82 * v ** 3 / 1e3, 0, vmax, HEAT, 4, dash="10 7")
    f.tex(ax.X(vmax) - 16, ax.Y(1760), r"\text{malli}", "end", HEAT, 30, 110, bg=True)
    for v, P in page.V82:
        ax.point(v, P, INK, 8)
    f.tex(ax.X(16), ax.Y(1430), r"\text{tehokäyrä}", "middle", INK, 30, 190, bg=True)
    return f.svg().replace('viewBox="0 0 600 480"', 'viewBox="0 0 670 480"')


def example():
    """The worked example: rotor diameter 120 m, wind 9,0 m/s."""
    f = Fig("kal-ex", 540, "Tuulivoimala, jonka roottorin halkaisija on 120 m, tuulessa, jonka nopeus on 9,0 m/s.", size=34)
    cx, cy, r = 390, 190, 160
    f.circle(cx, cy, r, "none", MUTED, 2.5)
    _turbine(f, cx, cy, r, 420)
    f.line(30, 420, 580, 420, INK, 3)
    f.line(cx - r, 460, cx + r, 460, INK, 3)
    for x in (cx - r, cx + r):
        f.line(x, 446, x, 474, INK, 3)
        f.line(x, cy, x, 446, MUTED, 2, "7 6")
    f.tex(cx, 505, r"d = 120\,\text{m}", "middle", INK, 34, 230)
    f.arrow(20, 140, 180, 140, COLD, 9, 28)
    f.tex(100, 95, r"9{,}0\,\text{m/s}", "middle", COLD, 34, 180)
    return f.svg()


def summary():
    """Doubling h, v or the rotor's diameter: the drawings are to scale."""
    f = Fig("kal-sum", 540, "Kolme muutosta mittakaavassa: putouskorkeus kaksinkertaiseksi, tuulen nopeus kaksinkertaiseksi ja roottorin halkaisija kaksinkertaiseksi.", size=36)
    for y, tex in ((90, r"h \to 2h"), (270, r"v \to 2v"), (450, r"d \to 2d")):
        f.tex(20, y, tex, "start", INK, 40, 180)
    for x, h in ((270, 60), (420, 120)):
        f.rect(x, 150 - h, 60, h, WATER_LIGHT, INK, 3)
    for y, L in ((245, 90), (300, 180)):
        f.arrow(260, y, 260 + L, y, COLD, 9, 28)
    for x, r in ((290, 40), (450, 80)):
        f.circle(x, 450, r, COLD_LIGHT, COLD, 3)
        f.line(x - r, 450, x + r, 450, INK, 3)
        f.circle(x, 450, 6, INK)
    f.line(20, 180, 580, 180, RULE, 2); f.line(20, 350, 580, 350, RULE, 2)
    return f.svg()


FIGURES = {"vesivoimala": vesivoimala, "ilmalierio": ilmalierio, "title": title, "vuoksi": vuoksi, "flow": flow, "head": head, "small": small, "rotor": rotor, "double": double,
           "curve": curve, "example": example, "summary": summary}
