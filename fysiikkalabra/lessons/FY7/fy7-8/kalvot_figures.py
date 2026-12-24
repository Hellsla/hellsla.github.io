"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: current
violet, magnetic flux green, heat (losses) orange, copper coils on an iron core."""
import importlib.util
import math
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, COPPER, IRON, METAL_EDGE, ALUMINIUM, SAND_LIGHT, HEAT_LIGHT, HEAT, GOOD, COLD, COLD_LIGHT, n

CURRENT, FIELD = "#7048e8", GOOD


def _core(f, x0=150, y0=60, w=300, h=270, t=55, n1=8, n2=4, flux=True):
    """An iron core frame with the primary coil on the left leg and the secondary on the right leg."""
    x1, y1 = x0 + w, y0 + h
    f.path(f"M{x0},{y0} H{x1} V{y1} H{x0} Z M{x0 + t},{y0 + t} V{y1 - t} H{x1 - t} V{y0 + t} Z", IRON, INK, 3, extra='fill-rule="evenodd"')
    if flux:
        a, b, c, d = x0 + t / 2, y0 + t / 2, x1 - t / 2, y1 - t / 2
        f.path(f"M{n(a)},{n(b)} H{n(c)} V{n(d)} H{n(a)} Z", "none", "#69db7c", 6, 'stroke-dasharray="14 10"')
        for x, y, dx in (((a + c) / 2, b, 1), ((a + c) / 2, d, -1)):
            f.path(f"M{n(x + 16 * dx)},{n(y)} L{n(x - 10 * dx)},{n(y - 14)} L{n(x - 10 * dx)},{n(y + 14)} Z", "#69db7c", INK, 1.5)
    cy = y0 + h / 2
    for cx, k in ((x0 + t / 2, n1), (x1 - t / 2, n2)):
        step = 20
        top = cy - (k * step) / 2
        for i in range(k):
            f.rect(cx - t / 2 - 14, top + i * step + 3, t + 28, 13, COPPER, INK, 2, 6)
    return cy - n1 * 10 + 10, cy + n1 * 10 - 10, cy - n2 * 10 + 10, cy + n2 * 10 - 10


def _source(f, x, y, r=30):
    f.circle(x, y, r, WHITE, INK, 3)
    f.path(f"M{n(x - 18)},{n(y)} q9,-22 18,0 t18,0", "none", INK, 3)


def _lamp(f, x, y, r=25):
    f.circle(x, y, r, HEAT_LIGHT, INK, 3)
    k = r * 0.7
    f.line(x - k, y - k, x + k, y + k, INK, 2); f.line(x + k, y - k, x - k, y + k, INK, 2)


def _leads(f, a, b, c, d, y=195):
    f.path(f"M136,{n(a)} H90 V{y - 30}", "none", INK, 3); f.path(f"M136,{n(b)} H90 V{y + 30}", "none", INK, 3)
    _source(f, 90, y)
    f.path(f"M464,{n(c)} H510 V{y - 25}", "none", INK, 3); f.path(f"M464,{n(d)} H510 V{y + 25}", "none", INK, 3)
    _lamp(f, 510, y)


def title():
    f = Fig("kal-title", 400, "Muuntaja: rautasydämen kaksi käämiä, vaihtojännitelähde ja lamppu; magneettivuo kiertää sydäntä.", size=38)
    a, b, c, d = _core(f)
    _leads(f, a, b, c, d)
    f.tex(300, 195, r"\Phi", "middle", FIELD, 52)
    f.tex(26, 195, r"U_1", "middle", INK, 40, 60)
    f.tex(574, 195, r"U_2", "middle", INK, 40, 60)
    return f.svg().replace('viewBox="0 0 600 400"', 'viewBox="-10 30 620 330"')


def trafo():
    f = Fig("kal-trafo", 440, "Periaatekuva muuntajasta: ensiökäämi on kytketty vaihtojännitteeseen U1 ja toisiokäämi lamppuun, jonka jännite on U2. Magneettivuo kiertää rautasydäntä.", size=36)
    a, b, c, d = _core(f)
    _leads(f, a, b, c, d)
    f.tex(300, 195, r"\Phi", "middle", FIELD, 44)
    f.tex(28, 195, r"U_1", "middle", INK, 36, 60)
    f.tex(572, 195, r"U_2", "middle", INK, 36, 60)
    f.tex(130, 375, r"\text{ensiökäämi}", "middle", INK, 36, 240)
    f.tex(470, 375, r"\text{toisiokäämi}", "middle", INK, 36, 250)
    f.tex(300, 28, r"\text{rautasydän}", "middle", INK, 36, 230)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="-5 0 610 405"')


def turns():
    f = Fig("kal-turns", 480, "Jokaiseen käämin kierrokseen indusoituu yhtä suuri jännite u: ensiökäämissä on 8 ja toisiokäämissä 4 kierrosta.", size=36)
    a, b, c, d = _core(f, flux=False)
    f.path("M136,%s H70 M136,%s H70" % (n(a), n(b)), "none", INK, 3)
    f.path("M464,%s H530 M464,%s H530" % (n(c), n(d)), "none", INK, 3)
    for x, y in ((70, a), (70, b), (530, c), (530, d)): f.circle(x, y, 7, WHITE, INK, 3)
    f.tex(70, 195, r"U_1", "middle", INK, 42)
    f.tex(558, 195, r"U_2", "middle", INK, 42)
    f.tex(130, 370, r"N_1 = 8", "middle", INK, 36, 190)
    f.tex(470, 370, r"N_2 = 4", "middle", INK, 36, 190)
    f.tex(300, 440, r"\text{joka kierroksessa jännite } u", "middle", INK, 34, 520)
    return f.svg().replace('viewBox="0 0 600 480"', 'viewBox="30 40 560 425"')


def power():
    f = Fig("kal-power", 420, "Ideaalisessa muuntajassa teho säilyy: ensiökäämiin tuleva teho U1 I1 on yhtä suuri kuin toisiokäämistä lähtevä teho U2 I2.", size=38)
    f.block_arrow(20, 210, 205, 210, "#ffd8a8", 70, 120, 55)
    f.block_arrow(395, 210, 580, 210, "#ffd8a8", 70, 120, 55)
    f.rect(215, 120, 170, 180, ALUMINIUM, INK, 3, 14)
    f.circle(275, 210, 48, WHITE, INK, 4); f.circle(325, 210, 48, "none", INK, 4)
    f.tex(300, 345, r"\text{muuntaja}", "middle", INK, 36, 220)
    f.tex(105, 105, r"U_1 I_1", "middle", INK, 46, 160)
    f.tex(495, 105, r"U_2 I_2", "middle", INK, 46, 160)
    f.tex(105, 320, r"\text{sisään}", "middle", MUTED, 34, 160)
    f.tex(495, 320, r"\text{ulos}", "middle", MUTED, 34, 160)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="0 60 600 320"')


def _axes(f, y, label):
    f.arrow(50, y + 75, 50, y - 90, INK, 3, 16)
    f.arrow(50, y, 570, y, INK, 3, 16)
    f.tex(66, y - 82, label, "start", INK, 36, 90)
    f.tex(565, y + 34, r"t", "end", INK, 36, 40)


def acdc():
    f = Fig("kal-acdc", 520, "Ylempi kuvaaja: vaihtovirta ja rautasydämen vuo muuttuvat koko ajan, joten toisiokäämiin syntyy jännite. Alempi: tasavirta on vakio, vuo ei muutu, joten jännitettä ei synny.", size=34)
    _axes(f, 130, r"i_1")
    pts = " ".join(f"{'M' if k == 0 else 'L'}{50 + 4.6 * k:.1f},{130 - 60 * math.sin(2 * math.pi * k / 50):.1f}" for k in range(101))
    f.path(pts, "none", CURRENT, 6)
    f.tex(330, 28, r"\text{vaihtovirta: } U_2 \neq 0", "middle", INK, 36, 420)
    _axes(f, 420, r"i_1")
    f.line(50, 365, 520, 365, CURRENT, 6)
    f.tex(330, 290, r"\text{tasavirta: } U_2 = 0", "middle", INK, 36, 420)
    return f.svg()


def _opt(fid, pts):
    f = Fig(fid, 420, "Kuvaaja: toisiokäämin jännite ajan funktiona; kytkin suljetaan katkoviivan hetkellä.", size=56)
    f.w = 400
    f.arrow(50, 390, 50, 50, INK, 4, 22)
    f.arrow(30, 250, 385, 250, INK, 4, 22)
    f.line(180, 90, 180, 370, MUTED, 3, "10 10")
    f.path(pts, "none", "#7048e8", 9)
    f.tex(70, 75, r"U_2", "start", INK, 56, 120)
    f.tex(375, 305, r"t", "end", INK, 56, 50)
    return f.svg()


def opt_const():
    return _opt("kal-opta", "M50,250 H180 V150 H370")


def opt_pulse():
    return _opt("kal-optb", "M50,250 H180 V140 C195,215 220,250 265,250 H370")


def opt_ramp():
    return _opt("kal-optc", "M50,250 H180 L360,130")


def opt_zero():
    return _opt("kal-optd", "M50,250 H370")


def switch():
    f = Fig("kal-switch", 420, "Kytkentä: paristo, avoin kytkin ja ensiökäämi; toisiokäämiin on kytketty jännitemittari.", size=38)
    a, b, c, d = _core(f, flux=False, n1=6, n2=8)
    f.path(f"M136,{n(a)} H105 M75,{n(a)} H40 V165", "none", INK, 3)
    f.line(75, a, 108, a - 30, INK, 4); f.circle(75, a, 6, INK); f.circle(105, a, 6, INK)
    f.path(f"M136,{n(b)} H40 V205", "none", INK, 3)
    f.line(15, 168, 65, 168, INK, 5); f.line(27, 202, 53, 202, INK, 10)
    f.path(f"M464,{n(c)} H535 V165 M464,{n(d)} H535 V225", "none", INK, 3)
    f.circle(535, 195, 30, WHITE, INK, 3)
    f.tex(535, 195, r"V", "middle", INK, 36, 40)
    f.tex(92, a - 62, r"\text{kytkin}", "middle", INK, 34, 130)
    f.tex(78, 186, r"+", "middle", INK, 36, 30)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="0 20 600 340"')


def _symbol(f, x, y, r=50):
    f.circle(x - r * 0.55, y, r, WHITE, INK, 4); f.circle(x + r * 0.55, y, r, "none", INK, 4)


def substation():
    f = Fig("kal-sub", 440, "Sähköaseman muuntaja: ensiöjännite 110 kV, toisiojännite 20 kV, toisiokäämissä 360 kierrosta ja toisiovirta 450 A.", size=38)
    f.line(20, 220, 210, 220, INK, 6); f.line(390, 220, 580, 220, INK, 6)
    _symbol(f, 300, 220, 58)
    f.arrow(70, 220, 140, 220, CURRENT, 6, 30); f.arrow(440, 220, 510, 220, CURRENT, 6, 30)
    f.tex(115, 90, r"U_1 = 110\,\text{kV}", "middle", INK, 36, 240)
    f.tex(485, 90, r"U_2 = 20\,\text{kV}", "middle", INK, 36, 230)
    f.tex(115, 165, r"I_1 = ?", "middle", CURRENT, 38, 160)
    f.tex(485, 165, r"I_2 = 450\,\text{A}", "middle", CURRENT, 36, 230)
    f.tex(170, 335, r"N_1 = ?", "middle", INK, 38, 170)
    f.tex(440, 335, r"N_2 = 360", "middle", INK, 38, 200)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 50 600 330"')


def _pylon(f, x, y, h):
    f.path(f"M{x - 28},{y} L{x - 7},{y - h} H{x + 7} L{x + 28},{y}", "none", IRON, 5)
    f.line(x - 42, y - h + 14, x + 42, y - h + 14, IRON, 5)
    f.line(x - 17, y - h * 0.35, x + 12, y - h * 0.68, IRON, 3); f.line(x + 17, y - h * 0.35, x - 12, y - h * 0.68, IRON, 3)


def line_fig():
    f = Fig("kal-line", 460, "Voimalaitos siirtää tehon 80 MW jännitteellä 110 kV voimajohtoa pitkin kaupunkiin; johtimien yhteinen resistanssi on 5,0 ohmia.", size=38)
    f.line(10, 350, 590, 350, INK, 4)
    f.rect(20, 260, 110, 90, SAND_LIGHT, INK, 3); f.rect(92, 205, 24, 55, IRON, INK, 3)
    f.path("M14,262 L75,230 L136,262 Z", IRON, INK, 3)
    for x in (230, 370): _pylon(f, x, 350, 190)
    f.path("M116,262 Q170,210 230,174 Q300,230 370,174 Q430,210 490,265", "none", INK, 4)
    for x, w, h in ((470, 55, 85), (530, 55, 125)):
        f.rect(x, 350 - h, w, h, SAND_LIGHT, INK, 3)
        f.rect(x + 17, 350 - h + 18, 20, 20, HEAT_LIGHT, INK, 2)
    f.tex(300, 62, r"P = 80\,\text{MW},\;U = 110\,\text{kV}", "middle", INK, 38, 500)
    f.tex(300, 125, r"R = 5{,}0\,\Omega", "middle", HEAT, 40, 240)
    f.tex(14, 388, r"\text{voimalaitos}", "start", INK, 34, 210)
    f.tex(588, 388, r"\text{kaupunki}", "end", INK, 34, 180)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="0 25 600 390"')


def _resistor(f, x, y):
    f.rect(x - 50, y - 19, 100, 38, HEAT_LIGHT, INK, 3, 5)


def _circuit(f, top, bottom):
    mid = (top + bottom) / 2
    f.path(f"M80,{mid - 34} V{top} H520 V{mid - 34} M80,{mid + 34} V{bottom} H520 V{mid + 34}", "none", INK, 4)
    _source(f, 80, mid, 34)
    f.rect(488, mid - 34, 64, 68, ALUMINIUM, INK, 3, 6)
    _resistor(f, 300, top); _resistor(f, 300, bottom)
    f.arrow(140, top, 215, top, CURRENT, 5, 26); f.arrow(215, bottom, 140, bottom, CURRENT, 5, 26)


def circuit():
    f = Fig("kal-circ", 440, "Kaksijohtiminen malli: voimalaitos antaa jännitteen U, virta I kulkee kuormalle toista johdinta pitkin ja palaa toista. Kummankin johtimen resistanssi on puolet R:stä.", size=38)
    _circuit(f, 100, 320)
    f.tex(175, 55, r"I", "middle", CURRENT, 44, 40)
    f.tex(300, 45, r"\tfrac{R}{2}", "middle", INK, 40, 60)
    f.tex(300, 375, r"\tfrac{R}{2}", "middle", INK, 40, 60)
    f.tex(160, 210, r"U", "middle", INK, 44, 50)
    f.tex(410, 210, r"\text{kuorma}", "middle", INK, 36, 140)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="30 15 540 400"')


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")

def drop():
    f = Fig("kal-drop", 440, "Siirtojännite U on johtimien välinen jännite, mutta kummankin johtimen resistanssin yli on vain RI/2, pieni osa siirtojännitteestä.", size=36)
    _circuit(f, 120, 320)
    f.line(160, 140, 160, 300, MUTED, 3, "10 8")
    f.tex(178, 220, r"U = 400\,\text{kV}", "start", INK, 36, 240)
    def halves():
        f.path("M250,88 V72 H350 V88", "none", HEAT, 4)
        f.path("M250,352 V368 H350 V352", "none", HEAT, 4)
        f.tex(300, 42, r"RI/2", "middle", HEAT, 40, 130)
        f.tex(300, 402, r"RI/2", "middle", HEAT, 40, 130)
    step(f, "d", halves)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="30 10 540 430"')


def substation_tall():
    """The same transformer standing, for the narrow column of the solution."""
    f = Fig("kal-subt", 520, "Sähköaseman muuntaja: ensiöjännite 110 kV, toisiojännite 20 kV, toisiokäämissä 360 kierrosta ja toisiovirta 450 A.", size=38)
    f.w = 440
    f.line(110, 10, 110, 172, INK, 6); f.line(110, 348, 110, 510, INK, 6)
    f.circle(110, 228, 56, WHITE, INK, 4); f.circle(110, 292, 56, "none", INK, 4)
    f.arrow(110, 40, 110, 120, CURRENT, 6, 30); f.arrow(110, 390, 110, 470, CURRENT, 6, 30)
    f.tex(195, 40, r"U_1 = 110\,\text{kV}", "start", INK, 36, 245)
    f.tex(195, 110, r"I_1 = ?", "start", CURRENT, 36, 150)
    f.tex(195, 200, r"N_1 = ?", "start", INK, 36, 160)
    f.tex(195, 320, r"N_2 = 360", "start", INK, 36, 200)
    f.tex(195, 410, r"I_2 = 450\,\text{A}", "start", CURRENT, 36, 235)
    f.tex(195, 480, r"U_2 = 20\,\text{kV}", "start", INK, 36, 235)
    return f.svg()


def line_tall():
    f = Fig("kal-linet", 540, "Voimalaitos siirtää tehon 80 MW jännitteellä 110 kV voimajohtoa pitkin kaupunkiin; johtimien yhteinen resistanssi on 5,0 ohmia.", size=38)
    f.w = 440
    f.line(10, 500, 430, 500, INK, 4)
    f.rect(16, 420, 90, 80, SAND_LIGHT, INK, 3)
    f.path("M10,422 L61,390 L112,422 Z", IRON, INK, 3)
    _pylon(f, 220, 500, 270)
    f.path("M95,412 Q150,320 220,244 Q290,330 352,402", "none", INK, 4)
    for x, h in ((330, 100), (380, 140)):
        f.rect(x, 500 - h, 45, h, SAND_LIGHT, INK, 3); f.rect(x + 13, 500 - h + 18, 19, 19, HEAT_LIGHT, INK, 2)
    f.tex(220, 45, r"P = 80\,\text{MW}", "middle", INK, 40, 300)
    f.tex(220, 105, r"U = 110\,\text{kV}", "middle", INK, 40, 300)
    f.tex(220, 170, r"R = 5{,}0\,\Omega", "middle", HEAT, 40, 260)
    return f.svg()


def grid():
    """The page's grid; a two-word name of the muuntamo ("local substation") stands on two lines, clear of the roof."""
    spec = importlib.util.spec_from_file_location("fy78_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.grid()
    words = figlib.TEXTS.get("muuntamo", "muuntamo").split()
    if len(words) != 2:
        return svg
    label = next(m for m in re.finditer(r"<foreignObject.*?</foreignObject>", svg, re.S) if "{%s}" % " ".join(words) in m[0])
    y = float(re.search(r' y="([\d.]+)"', label[0])[1])
    lines = "".join(label[0].replace(" ".join(words), word).replace(f' y="{y:g}"', f' y="{y - up:g}"') for word, up in zip(words, (28, 0)))
    return svg[:label.start()] + lines + svg[label.end():]


FIGURES = {"grid": grid, "substation-tall": substation_tall, "line-tall": line_tall, "title": title, "trafo": trafo, "turns": turns, "power": power, "acdc": acdc, "switch": switch,
           "opt-const": opt_const, "opt-pulse": opt_pulse, "opt-ramp": opt_ramp, "opt-zero": opt_zero,
           "substation": substation, "line": line_fig, "circuit": circuit, "drop": drop}
