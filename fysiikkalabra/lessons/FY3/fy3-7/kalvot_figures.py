"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
water blue, heat orange and red, ice light blue, dimension and axis lines ink."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, WATER, WATER_LIGHT, GLASS, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT


def title():
    """The page's opening illustration cut to the pot on the stove, so it fills the title slide's box."""
    spec = importlib.util.spec_from_file_location("fy37_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="360 20 480 580"', _no_wall(page.hero()), count=1)


def _bars(fid, melt, boil):
    """One option of the prediction: how long melting and boiling take, as two bars on one time scale."""
    f = Fig(fid, 330, "Vaihtoehto: kaksi pylvästä, jotka näyttävät sulamisen ja kiehumisen keston samalla asteikolla.", width=300, size=40)
    base = 250
    f.line(20, base, 280, base, INK, 4)
    for x, h, c, name in ((85, melt, ICE, r"\text{sulaa}"), (215, boil, HEAT_LIGHT, r"\text{kiehuu}")):
        f.rect(x - 45, base - h, 90, h, c, INK, 3)
        f.tex(x, 290, name, "middle", INK, 40, 150)
    return f.svg()


def bars_a(): return _bars("k37-ba", 180, 60)
def bars_b(): return _bars("k37-bb", 100, 100)
def bars_c(): return _bars("k37-bc", 90, 180)
def bars_d(): return _bars("k37-bd", 27, 183)


# the schematic heating curve: the three rising parts have lengths c·ΔT on one scale (ice, water, steam), the flat
# parts are shortened
PTS = [(80, 390), (110, 330), (175, 330), (375, 130), (550, 130), (570, 90)]


def _curve(fid, label):
    f = Fig(fid, 470, label, size=36)
    f.arrow(70, 420, 70, 30, INK, 3.5, 18)
    f.arrow(70, 420, 590, 420, INK, 3.5, 18)
    f.tex(88, 40, r"T\ ({}^\circ\text{C})", "start", INK, 36, 170)
    f.tex(560, 448, r"Q", "middle", INK, 38, 60)
    for y, t in ((330, "0"), (130, "100")):
        f.line(70, y, 570, y, MUTED, 2, "7 7")
        f.tex(58, y, t, "end", INK, 34, 70)
    f.path("M" + " L".join(f"{x},{y}" for x, y in PTS), "none", HOT, 7)
    return f


def curve_flat():
    f = _curve("k37-cf", "Lämpenemiskäyrä, kaavakuva: lämpötila siirretyn energian funktiona. Käyrässä on kaksi vaakasuoraa osaa, 0 ja 100 asteessa.")
    f.tex(142, 362, r"?", "middle", INK, 48, 50)
    f.tex(462, 168, r"?", "middle", INK, 48, 50)
    return f.svg()


def curve_num():
    f = _curve("k37-cn", "Lämpenemiskäyrä, kaavakuva, jonka viisi osaa on numeroitu yhdestä viiteen: jää, sulaminen, vesi, kiehuminen ja höyry.")
    for k, (x, y) in enumerate([(128, 385), (142, 290), (316, 244), (462, 172), (530, 70)], 1):
        f.circle(x, y, 23, WHITE, INK, 3)
        f.tex(x, y, str(k), "middle", INK, 32, 40)
    return f.svg()


def phase():
    f = Fig("k37-phase", 470, "Faasikaavio, kaavakuva: paine lämpötilan funktiona. Nesteen ja kaasun rajakäyrällä on kolme pistettä: vuorella paine ja kiehumispiste ovat pienimmät, painekattilassa suurimmat.", size=36)
    tp = (170, 350)
    f.path("M70,420 Q130,400 170,350 L140,50 H70 Z", COLD_LIGHT)
    f.path("M170,350 C300,330 430,250 540,80 L560,50 H140 Z", WATER_LIGHT)
    f.path("M70,420 Q130,400 170,350 C300,330 430,250 540,80 L560,50 H580 V420 Z", HEAT_LIGHT)
    f.path("M70,420 Q130,400 170,350", "none", INK, 4)
    f.path("M170,350 L140,50", "none", INK, 4)
    f.path("M170,350 C300,330 430,250 540,80", "none", INK, 4)
    f.circle(*tp, 7, INK)
    f.arrow(70, 420, 70, 20, INK, 3.5, 18)
    f.arrow(70, 420, 590, 420, INK, 3.5, 18)
    f.tex(48, 36, "p", "middle", INK, 40, 40)
    f.tex(565, 448, "T", "middle", INK, 40, 40)
    f.tex(92, 160, r"\text{jää}", "start", INK, 34, 70)
    f.tex(232 if figlib.TEXTS.get("painekattila", "painekattila") == "painekattila" else 210, 150 if figlib.TEXTS.get("painekattila", "painekattila") == "painekattila" else 90, r"\text{neste}", "middle", INK, 36, 140)
    f.tex(420, 390, r"\text{kaasu}", "middle", INK, 36, 140)

    def bez(t):
        p = ((170, 350), (300, 330), (430, 250), (540, 80))
        u = 1 - t
        w = (u**3, 3 * u * u * t, 3 * u * t * t, t**3)
        return tuple(sum(a * q[i] for a, q in zip(w, p)) for i in (0, 1))
    for t, name in ((0.3, r"\text{vuori}"), (0.6, r"\text{merenpinta}"), (0.88, r"\text{painekattila}")):
        x, y = bez(t)
        f.circle(x, y, 10, HOT, INK, 2)
        if t < 0.5:
            f.tex(x + 14, y + 26, name, "start", INK, 34, 250)
        else:
            f.tex(x - 18, y - 6, name, "end", INK, 34, 250)
    return f.svg()


def _molecule(f, x, y, vx=0, vy=0):
    f.circle(x, y, 14, WHITE, WATER, 3)
    if vx or vy:
        f.arrow(x, y, x + vx, y + vy, INK, 4, 14)


def jar():
    f = Fig("k37-jar", 470, "Suljettu astia: alaosassa neste, yläosassa höyry. Osa hiukkasista lähtee nesteestä höyryyn ja osa palaa höyrystä nesteeseen.", size=38)
    f.rect(70, 40, 300, 410, GLASS, INK, 5, 16)
    f.rect(90, 14, 260, 34, IRON, INK, 4, 6)
    f.rect(73, 260, 294, 187, WATER_LIGHT)
    f.line(73, 260, 367, 260, WATER, 5)
    # liquid: particles touching, without order
    for x, y in ((90, 431), (118, 430), (145, 433), (173, 429), (201, 432), (229, 431), (256, 428), (284, 432), (312, 430), (340, 431),
                 (103, 406), (131, 408), (160, 407), (186, 405), (215, 408), (243, 404), (270, 406), (299, 408), (327, 405), (352, 408),
                 (89, 383), (117, 381), (147, 382), (173, 381), (200, 384), (229, 380), (257, 381), (284, 385), (313, 382), (343, 384),
                 (102, 358), (132, 356), (159, 360), (187, 357), (214, 359), (243, 355), (271, 361), (297, 358), (329, 360), (353, 356),
                 (90, 334), (118, 332), (146, 335), (174, 333), (202, 334), (229, 331), (256, 337), (285, 333), (313, 335), (342, 332),
                 (103, 309), (130, 308), (161, 311), (188, 309), (217, 310), (242, 307), (270, 312), (300, 309), (326, 311), (353, 307),
                 (90, 284), (119, 283), (145, 286), (175, 285), (201, 284), (228, 282), (257, 287), (284, 284), (314, 286), (341, 283)):
        f.circle(x, y, 14, WHITE, WATER, 3)
    for x, y, vx, vy in ((120, 100, 34, 18), (240, 80, -30, 26), (320, 130, -12, -36), (200, 165, 36, -10)):
        _molecule(f, x, y)
    _molecule(f, 130, 235)
    _molecule(f, 300, 195)
    f.add('<g class="f" data-f="g1">')
    for x, y, vx, vy in ((120, 100, 34, 18), (240, 80, -30, 26), (320, 130, -12, -36), (200, 165, 36, -10), (130, 235, 0, -70), (300, 195, 0, 62)):
        f.arrow(x, y, x + vx, y + vy, INK, 4, 14)
    f.add("</g>")
    f.tex(405, 110, r"\text{höyry}", "start", INK, 40, 160)
    f.tex(405, 360, r"\text{neste}", "start", INK, 40, 160)
    return f.svg()


def psat(t):
    """Saturation vapour pressure of water in kPa (Antoine, 1…100 °C); only the shape of the curve, not a quoted value."""
    return 10 ** (8.07131 - 1730.63 / (233.426 + t)) * 0.133322


def vapour_curve():
    f = Fig("k37-vp", 490, "Kuvaaja: kylläisen vesihöyryn paine lämpötilan funktiona. Paine kasvaa jyrkästi ja on 100 asteessa 101,3 kPa eli normaalin ilmanpaineen suuruinen.", size=34)
    ax = Axes(f, (100, 410), (540, 70), x=(0, 110), y=(0, 120), xticks=[20, 60, 100], yticks=[50, 100], xlabel=r"", ylabel=r"")
    f.tex(122, 36, r"p\ (\text{kPa})", "start", INK, 36, 180)
    f.tex(555, 468, r"T\ ({}^\circ\text{C})", "end", INK, 36, 170)
    ax.line([(0, 101.3), (110, 101.3)], MUTED, 3.5, "12 9")
    ax.line([(t, psat(t)) for t in range(0, 101, 2)], WATER, 7)
    ax.point(100, 101.325)
    f.tex(ax.X(4), ax.Y(112), r"\text{ilmanpaine}", "start", INK, 34, 220)
    f.line(ax.X(100), ax.Y(101.3), ax.X(100), 410, MUTED, 2.5, "7 7")
    return f.svg()


def glass():
    f = Fig("k37-glass", 470, "Kylmä juomalasi lämpimässä huoneessa: lasin ulkopintaan on tiivistynyt vesipisaroita.", size=38)
    f.rect(0, 400, 600, 70, "#e9d3a3")
    f.line(0, 400, 600, 400, INK, 3)
    f.path("M180,80 H400 L372,400 H208 Z", GLASS, INK, 5)
    f.path("M190,170 H390 L372,394 H208 Z", WATER_LIGHT)
    for x, y in ((214, 190), (300, 200), (330, 182)):
        f.rect(x, y, 48, 44, ICE, ICE_EDGE, 3, 8)
    # drops on the outer surface: along both walls and on the front below the water line
    def drop(x, y, r):
        f.path(f"M{x},{y - 2 * r} Q{x + r},{y - r * 0.7} {x + r},{y} A{r},{r} 0 0 1 {x - r},{y} Q{x - r},{y - r * 0.7} {x},{y - 2 * r} Z", WHITE, COLD, 3)
    for y, r in ((150, 8), (215, 11), (285, 9), (355, 10)):
        xl = 180 + (y - 80) * 28 / 320
        drop(xl - 6, y, r); drop(600 - 20 - xl + 6, y + 18, r)
    for x, y, r in ((235, 260, 9), (285, 320, 11), (345, 280, 8), (250, 355, 8), (330, 365, 10)):
        drop(x, y, r)
    f.tex(500, 96, r"\text{huone}", "middle", INK, 36, 160)
    f.tex(500, 146, r"20\,{}^\circ\text{C}", "middle", INK, 36, 160)
    f.tex(500, 340, r"\text{pisaroita}", "middle", INK, 36, 190)
    f.line(440, 325, 396, 300, INK, 2.5)
    return f.svg()


def _boiler(fid, label, after):
    f = Fig(fid, 470, label, size=36)
    f.rect(70, 390, 420, 70, ALUMINIUM, INK, 4, 10)
    f.rect(135, 400, 290, 52, GLASS, INK, 3, 5)
    f.tex(280, 426, r"\text{vaaka}", "middle", INK, 30, 300)
    if after:
        f.tex(280, 488, r"\text{lukema pieneni }128\,\text{g}", "middle", INK, 36, 460)
    f.path("M140,150 V376 Q140,390 154,390 H406 Q420,390 420,376 V150", GLASS, INK, 5)
    f.rect(143, 205, 274, 182, WATER_LIGHT)
    f.line(143, 205, 417, 205, WATER, 5)
    f.path("M350,90 V340 H230 V310 H320 V90", ALUMINIUM, INK, 4)
    for x, y, r in ((180, 340, 9), (205, 280, 12), (175, 235, 8), (265, 250, 10), (385, 300, 11), (390, 230, 8), (300, 365, 8)):
        f.circle(x, y, r, WHITE, WATER, 3)
    for x in (185, 245, 390):
        f.path(f"M{x},185 c22,-30 -22,-50 0,-80", "none", METAL_EDGE, 7, 'stroke-linecap="round"')
    f.tex(335, 56, r"P = 1000\,\text{W}", "middle", INK, 38, 300)
    f.tex(520, 260, r"t = 300\,\text{s}", "middle", INK, 38, 170)
    view = "50 20 560 495" if after else "50 20 560 450"
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{view}"', f.svg(), count=1)


def boiler():
    return _boiler("k37-boil", "Avoin astia vaa'an päällä: uppokuumennin, jonka teho on 1000 wattia, kiehuttaa vettä 300 sekunnin ajan.", False)


def boiler_dm():
    return _boiler("k37-boildm", "Sama koejärjestely: vaa'an lukema on pienentynyt 128 grammaa.", True)


def _page():
    spec = importlib.util.spec_from_file_location("fy37_page_bg", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _no_wall(svg):
    """Without the white wall painted behind the picture (teacher B 825)."""
    svg, n = re.subn(r'<rect x="0" y="0" width="1200" height="600" fill="#ffffff"[^>]*/>', "", svg)
    assert n == 1
    return svg


def _snow(svg):
    """Snow and the foot of the sky in a light blue instead of white (teacher B 825)."""
    svg = svg.replace('stop-color="#ffffff"', 'stop-color="#cfe3f7"')
    svg, n = re.subn(r'(<path d="M0,(?:250|300) [^"]*" fill=)"#ffffff"', r'\1"#dbe9f7"', svg)
    assert n >= 1
    return svg


def winter():
    return _snow(_page().scene())


FIGURES = {"winter": winter, "bars-a": bars_a, "bars-b": bars_b, "bars-c": bars_c, "bars-d": bars_d, "curve-flat": curve_flat, "curve-num": curve_num,
           "title": title, "phase": phase, "jar": jar, "vapour-curve": vapour_curve, "glass": glass, "boiler": boiler, "boiler-dm": boiler_dm}
