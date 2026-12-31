"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
water blue, heat orange and red, ice light blue, dimension and axis lines ink."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, RULE, WATER, WATER_LIGHT, GLASS, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT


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


def _nts(f):
    f.tex(300, 448, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 280)


def curve_num():
    f = _curve("k37-cn", "Lämpenemiskäyrä, kaavakuva, jonka viisi osaa on numeroitu yhdestä viiteen: jää, sulaminen, vesi, kiehuminen ja höyry.")
    for step, segs in (("g1", (0, 2, 4)), ("g2", (1,)), ("g3", (3,))):
        f.add(f'<g class="f" data-f="{step}">' + (f'<g data-until="g{int(step[1]) + 1}">' if step != "g3" else "<g>"))
        for i in segs: f.line(*PTS[i], *PTS[i + 1], HOT, 17, cap="round")
        f.add("</g></g>")
    for k, (x, y) in enumerate([(128, 385), (142, 290), (316, 244), (462, 172), (530, 70)], 1):
        f.circle(x, y, 23, WHITE, INK, 3)
        f.tex(x, y, str(k), "middle", INK, 32, 40)
    _nts(f)
    return f.svg()


# The schematic heating curve of the build slide: T on a true scale, the rising parts short of their real Q and the flat
# parts shortened (boiling is in reality about seven times melting); the slide says so.
BUILD = [(95, -20), (119, 0), (229, 0), (469, 100), (649, 100), (683, 130)]


def _T(t): return 390 - 2.1 * t


def _particles(f, state):
    """Sixteen water molecules as particles in the box x 790…1150, y 70…340; the arrows are their speeds, longer at a
    higher temperature and as long at the end of a plateau as at its start."""
    f.rect(790, 70, 360, 270, GLASS, INK, 4, 12)
    lattice = [(898 + 36 * i, 200 + 36 * j) for j in range(4) for i in range(5)]
    marks = [(1, 0), (0, -1), (-1, 0), (0, 1), (.7, -.7), (-.7, .7)]

    def dot(x, y, k, v):
        f.circle(x, y, 15, WHITE, WATER, 3)
        inside = lambda d: 796 <= x + d[0] * (15 + v) <= 1144 and 76 <= y + d[1] * (15 + v) <= 334
        dx, dy = next(d for d in (marks[(k + j) % 6] for j in range(6)) if inside(d))
        f.arrow(x + dx * 15, y + dy * 15, x + dx * (15 + v), y + dy * (15 + v), INK, 3, 9)

    ice = [(880 + 46 * i, 180 + 46 * j) for j in range(4) for i in range(4)]
    liquid = [(826, 312), (866, 318), (906, 310), (948, 316), (990, 312), (1032, 318), (1074, 310), (1116, 314),
              (846, 272), (890, 266), (934, 274), (978, 268), (1022, 274), (1066, 266), (1108, 272), (868, 228)]
    gas = [(828, 108), (920, 96), (1018, 114), (1112, 100), (868, 170), (970, 162), (1074, 182), (826, 236),
           (932, 232), (1030, 252), (1110, 226), (866, 300), (968, 306), (1052, 314), (1116, 290), (940, 130)]
    if state in ("ice0", "ice"):
        for k, (x, y) in enumerate(ice):
            dot(x, y, k, 8 if state == "ice0" else 17)
    elif state == "melt":
        for k, (x, y) in enumerate(ice[8:] + [(826, 318), (826, 272), (846, 232), (896, 228), (1062, 318), (1110, 312), (1066, 272), (1120, 264)]):
            if k < 8:
                dot(x, y, k, 17)
            else:
                dot(x, y, k + 1, 17)
    elif state == "water":
        for k, (x, y) in enumerate(liquid): dot(x, y, k * 5 + 1, 27)
    elif state == "boil":
        for k, (x, y) in enumerate(liquid[:8] + [gas[i] for i in (0, 1, 2, 3, 5, 6, 8, 15)]): dot(x, y, k * 5 + 1, 38)
    else:
        for k, (x, y) in enumerate(gas): dot(x, y, k * 5 + 1, 50)


def heat_build(narrow=False):
    f = Fig("k37-buildn" if narrow else "k37-build", 1100 if narrow else 540, "Lämpenemiskäyrä, kaavakuva: jää lämmitetään −20 asteesta höyryksi 130 asteeseen vakioteholla. Käyrä rakentuu vaiheittain, ja jokaisen vaiheen vieressä on hiukkaskuva: hiukkasten liike-energia kasvaa, kun lämpötila nousee, ja vaakasuorilla osilla energia menee hiukkasten välisiin vuorovaikutuksiin.", width=740 if narrow else 1230, size=32)
    ax0, ay0 = 80, 470
    f.arrow(ax0, ay0, ax0, 40, INK, 3.5, 18)
    f.arrow(ax0, ay0, 700, ay0, INK, 3.5, 18)
    f.tex(100, 42, r"T\ ({}^\circ\text{C})", "start", INK, 32, 150)
    f.tex(700, 505, r"\text{siirretty energia}\ Q", "end", INK, 32, 340)
    for t in (100, 0, -20):
        f.line(ax0, _T(t), 690, _T(t), MUTED, 2, "7 7")
        f.tex(ax0 - 10, _T(t), fi(t), "end", INK, 30, 100)
    f.tex(90, 548 if narrow else 505, r"\text{ei mittakaavassa}", "start", MUTED, 28, 270)
    pts = [(x, _T(t)) for x, t in BUILD]
    f.circle(*pts[0], 9, INK)
    for seg, step in enumerate((0, 2, 3, 5, 6)):     # steps 1 and 4 are the class's questions: nothing new is drawn
        (x1, y1), (x2, y2) = pts[seg], pts[seg + 1]
        if step in (2, 5): f.add(f'<g class="f" data-f="g{step - 1}"></g>')     # the question's place in the order of steps
        show = f'<g class="f" data-f="g{step}">' if step else "<g>"
        f.add(show)
        f.line(x1, y1, x2, y2, HOT, 7, cap="round")
        f.circle(x2, y2, 9, HOT, WHITE, 2)
        f.add("</g>")
        f.add(show + (f'<g data-until="g{step + 1}">' if step < 6 else "<g>"))
        f.line(x1, y1, x2, y2, HOT, 15, cap="round")
        f.add("</g></g>")
    warm = (r"\text{liike-energia kasvaa}", r"T\ \text{nousee}")
    flat = (r"\text{energia vuorovaikutuksiin,}", r"\text{liike-energia ei kasva}")
    names = [(r"\text{jää lämpenee}", warm + (r"\text{lämmitys vakioteholla}",), "ice"),
             (r"\text{jää alkaa sulaa}", (r"\text{Mitä lämpötilalle}", r"\text{tapahtuu?}"), "ice"),
             (r"\text{jää sulaa}", flat + (r"T = 0\,{}^\circ\text{C, ei muutu}",), "melt"),
             (r"\text{vesi lämpenee}", warm, "water"),
             (r"\text{vesi alkaa kiehua}", (r"\text{Mitä lämpötilalle}", r"\text{nyt tapahtuu?}"), "water"),
             (r"\text{vesi kiehuu}", flat + (r"T = 100\,{}^\circ\text{C, ei muutu}",), "boil"),
             (r"\text{höyry lämpenee}", warm, "gas")]
    for k, (title, lines, state) in enumerate(names):
        if k == 0: f.add('<g><g data-until="g1">')
        else: f.add(f'<g class="f" data-f="g{k}">' + (f'<g data-until="g{k + 1}">' if k < 6 else "<g>"))
        if narrow: f.add('<g transform="translate(-600,560)">')
        _particles(f, state)
        f.tex(970, 40, title, "middle", INK, 36, 420)
        for n, line in enumerate(lines):
            f.tex(970, 390 + 50 * n, line, "middle", HOT if k in (2, 5) and n == 0 else INK, 34, 480)
        if narrow: f.add("</g>")
        f.add("</g></g>")
    if narrow: return re.sub(r'viewBox="[^"]*"', 'viewBox="-45 0 785 1100"', f.svg(), count=1)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 0 1225 540"', f.svg(), count=1)


def ladder(narrow=False):
    """The energy of one kilogram of water between ice at 0 °C and vapour at 100 °C, on a true scale: s = 334 kJ/kg,
    c ΔT = 4,19 · 100 = 419 kJ, r = 2260 kJ/kg."""
    f = Fig("k37-laddern" if narrow else "k37-ladder", 1330 if narrow else 680, "Energiatikkaat yhdelle kilogrammalle vettä, mittakaavassa: jää 0 asteessa, vesi 0 asteessa 334 kJ ylempänä, vesi 100 asteessa 419 kJ ylempänä ja vesihöyry 100 asteessa vielä 2260 kJ ylempänä. Ylöspäin energia sitoutuu aineeseen, alaspäin se vapautuu.", width=690, size=34)
    k = (1150 if narrow else 575) / 3013
    y0 = 1250 if narrow else 620
    ys = [y0, y0 - 334 * k, y0 - 753 * k, y0 - 3013 * k]
    for y, name in zip(ys, (r"\text{jää }0\,{}^\circ\text{C}", r"\text{vesi }0\,{}^\circ\text{C}", r"\text{vesi }100\,{}^\circ\text{C}", r"\text{höyry }100\,{}^\circ\text{C}")):
        f.line(75, y, 495, y, INK, 5)
    up = 52 if narrow else 24
    f.tex(280, ys[0] + (52 if narrow else 30), r"\text{jää }0\,{}^\circ\text{C}", "middle", INK, 34, 260)
    f.tex(280, ys[1] - up, r"\text{vesi }0\,{}^\circ\text{C}", "middle", INK, 34, 260)
    f.tex(280, ys[2] - up, r"\text{vesi }100\,{}^\circ\text{C}", "middle", INK, 34, 260)
    f.tex(280, ys[3] - up - 2, r"\text{höyry }100\,{}^\circ\text{C}", "middle", INK, 34, 320)
    xl, xr = (90, 480) if narrow else (105, 465)
    f.block_arrow(xl, ys[0], xl, ys[1] + 2, HEAT, 22, 44, 24)
    f.block_arrow(xl, ys[2], xl, ys[3] + 2, HEAT, 22, 44, 30)
    f.block_arrow(xl, ys[1], xl, ys[2] + 2, INK, 12, 28, 22)
    unit = r"\,\text{kJ/kg}"
    amount = (lambda v: r"\begin{gathered}%d\\[-2pt]\text{kJ/kg}\end{gathered}" % v) if narrow else (lambda v: str(v) + unit)
    mid = lambda i: (ys[i] + ys[i + 1]) / 2
    for i, v in ((0, 334), (1, 419), (2, 2260)):
        f.tex(xl - 35, mid(i), amount(v), "end", INK if i == 1 else HOT, 32, 130 if narrow else 230)
    if not narrow: f.tex(70, mid(2) + 66, r"\text{sitoo}", "end", HOT, 34, 170)
    f.add('<g class="f" data-f="g1">')
    f.block_arrow(xr, ys[1], xr, ys[0] - 2, COLD, 22, 44, 24)
    f.block_arrow(xr, ys[2], xr, ys[1] - 2, INK, 12, 28, 22)
    f.block_arrow(xr, ys[3], xr, ys[2] - 2, COLD, 22, 44, 30)
    for i, v in ((0, 334), (1, 419), (2, 2260)):
        f.tex(xr + 35, mid(i), amount(v), "start", INK if i == 1 else COLD, 32, 130 if narrow else 230)
    if not narrow: f.tex(500, mid(2) + 66, r"\text{vapauttaa}", "start", COLD, 34, 190)
    f.add("</g>")
    return re.sub(r'viewBox="[^"]*"', 'viewBox="-175 0 920 %d"' % f.h, f.svg(), count=1)


def _state_box(f, x, y, state, name):
    """One state as particles in a box 200 wide: order, disorder, far apart (the same three pictures as on the page)."""
    f.rect(x, y, 200, 200, GLASS, INK, 4, 10)
    if state == "solid":
        pts = [(x + 46 + 36 * i, y + 62 + 36 * j) for j in range(4) for i in range(4)]
    elif state == "liquid":
        pts = [(x + a, y + b) for a, b in ((24, 178), (58, 180), (92, 176), (126, 180), (160, 177), (184, 154), (40, 148), (75, 150), (110, 146), (145, 152), (24, 120), (58, 118), (94, 114), (128, 118), (165, 124), (76, 86))]
    else:
        pts = [(x + a, y + b) for a, b in ((30, 30), (100, 24), (172, 40), (60, 80), (142, 92), (26, 130), (102, 128), (176, 150), (62, 176), (138, 180), (64, 26), (138, 52), (26, 60), (104, 74), (178, 98), (60, 132))]
    for cx, cy in pts:
        f.circle(cx, cy, 15, WHITE, WATER, 3)
    f.tex(x + 100, y + 232, name, "middle", INK, 36, 200)


def states(narrow=False):
    """Three states and the changes between them, both directions: warm arrows bind energy, cold arrows release it."""
    f = Fig("k37-statesn" if narrow else "k37-states", 1290 if narrow else 540, "Kolme olomuotoa hiukkaskuvina: kiinteä, neste ja kaasu. Nuolet: sulaminen ja höyrystyminen sitovat energiaa, jähmettyminen ja tiivistyminen vapauttavat sitä, sublimoituminen vie kiinteästä suoraan kaasuksi ja härmistyminen kaasusta suoraan kiinteäksi.", width=640 if narrow else 1180, size=32)
    names = (("solid", r"\text{kiinteä}"), ("liquid", r"\text{neste}"), ("gas", r"\text{kaasu}"))
    for k, (state, name) in enumerate(names):
        _state_box(f, *((220, 20 + 440 * k) if narrow else (20 + 470 * k, 150)), state, name)
    changes = ((r"\text{sulaminen}", r"\text{jähmettyminen}"), (r"\text{höyrystyminen}", r"\text{tiivistyminen}"))
    for k, (up, down) in enumerate(changes):
        f.add(f'<g class="f" data-f="g{k + 1}">')
        if narrow:
            y = 275 + 440 * k
            f.block_arrow(20, y, 20, y + 160, HEAT, 16, 36, 30)
            f.block_arrow(85, y + 160, 85, y, COLD, 16, 36, 30)
            f.tex(125, y + 40, up, "start", HOT, 32, 460)
            f.tex(125, y + 120, down, "start", COLD, 32, 460)
        else:
            x = 232 + 470 * k
            f.block_arrow(x, 215, x + 246, 215, HEAT, 18, 40, 34)
            f.block_arrow(x + 246, 285, x, 285, COLD, 18, 40, 34)
            f.tex(x + 123, 175, up, "middle", HOT, 32, 250)
            f.tex(x + 123, 326, down, "middle", COLD, 32, 260)
        f.add("</g>")
    f.add('<g class="f" data-f="g3">')
    if narrow:
        f.path("M430,110 C780,200 780,860 430,950", "none", HEAT, 8)
        f.block_arrow(465, 925, 422, 955, HEAT, 8, 34, 30)
        f.tex(320, 1190, r"\text{sublimoituminen}", "middle", HOT, 30, 500)
        f.path("M430,890 C690,790 690,280 455,185", "none", COLD, 8)
        f.block_arrow(474, 208, 424, 158, COLD, 8, 34, 30)
        f.tex(320, 1250, r"\text{härmistyminen}", "middle", COLD, 30, 500)
    else:
        f.path("M130,140 C340,10 840,10 1045,135", "none", HEAT, 9)
        f.block_arrow(1020, 118, 1058, 146, HEAT, 9, 36, 32)
        f.tex(590, 34, r"\text{sublimoituminen}", "middle", HOT, 32, 300, bg=True)
        f.path("M1045,410 C840,510 340,510 150,420", "none", COLD, 9)
        f.block_arrow(175, 432, 122, 405, COLD, 9, 36, 32)
        f.tex(590, 492, r"\text{härmistyminen}", "middle", COLD, 32, 300, bg=True)
    f.add("</g>")
    return re.sub(r'viewBox="[^"]*"', 'viewBox="-60 0 800 1290"', f.svg(), count=1) if narrow else f.svg()


def sr():
    """The two latent heats of water as bars on one true scale."""
    f = Fig("k37-sr", 500, "Kaksi pylvästä samalla asteikolla yhdelle kilogrammalle vettä: sulattamiseen tarvitaan 334 kJ ja höyrystämiseen 2260 kJ, noin seitsemän kertaa niin paljon.", width=520, size=34)
    base, k = 400, 330 / 2260
    f.line(20, base, 500, base, INK, 4)
    for x, v, col, name in ((140, 334, ICE, r"\text{sulaminen}"), (370, 2260, HEAT_LIGHT, r"\text{höyrystyminen}")):
        f.rect(x - 70, base - v * k, 140, v * k, col, INK, 4)
        f.tex(x, base - v * k - 28, fi(v) + r"\,\text{kJ}", "middle", INK, 36, 200)
        f.tex(x, base + 36, name, "middle", INK, 34, 240)
    f.add('<g class="f" data-f="g1">')
    f.tex(140, 150, r"\dfrac{r}{s}\approx " + fi(2260 / 334, 1), "middle", HOT, 40, 220)
    f.add("</g>")
    f.tex(260, 478, r"\text{1 kg vettä}", "middle", MUTED, 32, 240)
    return f.svg()


def summary():
    """The heating curve with the formula of each part."""
    f = _curve("k37-sum", "Lämpenemiskäyrä, kaavakuva: nousevilla osilla Q = cmΔT, vaakasuoralla osalla 0 asteessa Q = sm ja 100 asteessa Q = rm.")
    f.tex(150, 368, r"sm", "middle", HOT, 40, 70)
    f.tex(462, 92, r"rm", "middle", HOT, 40, 70)
    f.tex(305, 268, r"cm\Delta T", "start", INK, 40, 180)
    _nts(f)
    return f.svg()


def phase():
    f = Fig("k37-phase", 630, "Faasikaavio, kaavakuva: paine lämpötilan funktiona, akselit eivät ole mittakaavassa. Nesteen ja kaasun rajakäyrällä on kolme pistettä: vuorella paine ja kiehumispiste ovat pienimmät, painekattilassa suurimmat.", size=36)

    def Y(y):
        return 20 + (y - 20) * 1.34
    tp = (170, Y(350))
    f.path(f"M70,{Y(420)} Q130,{Y(400)} 170,{Y(350)} L140,{Y(50)} H70 Z", COLD_LIGHT)
    f.path(f"M170,{Y(350)} C300,{Y(330)} 430,{Y(250)} 540,{Y(80)} L560,{Y(50)} H140 Z", WATER_LIGHT)
    f.path(f"M70,{Y(420)} Q130,{Y(400)} 170,{Y(350)} C300,{Y(330)} 430,{Y(250)} 540,{Y(80)} L560,{Y(50)} H580 V{Y(420)} Z", HEAT_LIGHT)
    f.path(f"M70,{Y(420)} Q130,{Y(400)} 170,{Y(350)}", "none", INK, 4)
    f.path(f"M170,{Y(350)} L140,{Y(50)}", "none", INK, 4)
    f.path(f"M170,{Y(350)} C300,{Y(330)} 430,{Y(250)} 540,{Y(80)}", "none", INK, 4)
    f.circle(*tp, 7, INK)
    f.arrow(70, Y(420), 70, 20, INK, 3.5, 18)
    f.arrow(70, Y(420), 590, Y(420), INK, 3.5, 18)
    f.tex(48, 36, "p", "middle", INK, 40, 40)
    f.tex(565, Y(420) + 30, "T", "middle", INK, 40, 40)
    f.tex(300, Y(420) + 30, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 280)
    f.tex(92, Y(160), r"\text{jää}", "start", INK, 34, 70)
    wide = figlib.TEXTS.get("painekattila", "painekattila") == "painekattila"
    f.tex(232 if wide else 210, Y(150 if wide else 90), r"\text{neste}", "middle", INK, 36, 140)
    f.tex(420, Y(390), r"\text{kaasu}", "middle", INK, 36, 140)

    def bez(u_):
        q = ((170, 350), (300, 330), (430, 250), (540, 80))
        u = 1 - u_
        w = (u**3, 3 * u * u * u_, 3 * u * u_ * u_, u_**3)
        x, y = (sum(a * c[i] for a, c in zip(w, q)) for i in (0, 1))
        return x, Y(y)
    for u_, name, step in ((0.6, r"\text{merenpinta}", None), (0.88, r"\text{painekattila}", "g1"), (0.3, r"\text{vuori}", "g2")):
        x, y = bez(u_)
        if step: f.add(f'<g class="f" data-f="{step}">')
        f.circle(x, y, 10, HOT, INK, 2)
        if u_ < 0.5:
            f.tex(x + 14, y + 26, name, "start", INK, 34, 250)
        else:
            f.tex(x - 18, y - 6, name, "end", INK, 34, 250)
        if u_ == 0.6: f.tex(x + 16, y + 22, r"100\,{}^\circ\text{C}", "start", INK, 32, 150)
        if step: f.add("</g>")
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
    for x, y, vx, vy in ((120, 100, 34, 18), (240, 80, -30, 26), (320, 130, -12, -36), (200, 165, 36, -10), (130, 235, 0, -70), (300, 195, 0, 62), (131, 408, 26, -14), (243, 355, -26, 12), (313, 309, 20, 20)):
        f.arrow(x, y, x + vx, y + vy, INK, 4, 14)
    f.add("</g>")
    f.tex(405, 110, r"\text{höyry}", "start", INK, 40, 160)
    f.tex(405, 360, r"\text{neste}", "start", INK, 40, 160)
    return f.svg()


def psat(t):
    """Saturation vapour pressure of water in kPa (Antoine, 1…100 °C); only the shape of the curve, not a quoted value."""
    return 10 ** (8.07131 - 1730.63 / (233.426 + t)) * 0.133322


def vapour_curve():
    f = Fig("k37-vp", 630, "Kuvaaja: kylläisen vesihöyryn paine lämpötilan funktiona. Paine kasvaa jyrkästi ja on 100 asteessa 101,3 kPa eli normaalin ilmanpaineen suuruinen.", size=34)
    ax = Axes(f, (100, 530), (540, 70), x=(0, 110), y=(0, 120), xticks=[20, 60, 100], yticks=[50, 100], xlabel=r"", ylabel=r"")
    f.tex(122, 36, r"p\ (\text{kPa})", "start", INK, 36, 180)
    f.tex(555, 608, r"T\ ({}^\circ\text{C})", "end", INK, 36, 170)
    ax.line([(0, 101.3), (110, 101.3)], MUTED, 3.5, "12 9")
    ax.line([(t, psat(t)) for t in range(0, 101, 2)], WATER, 7)
    f.tex(ax.X(4), ax.Y(112), r"\text{ilmanpaine}", "start", INK, 34, 220)
    f.add('<g class="f" data-f="g1">')       # the crossing point comes with the answer
    f.line(ax.X(100), ax.Y(101.3), ax.X(100), 530, MUTED, 2.5, "7 7")
    ax.point(100, 101.325)
    f.rect(135, 250, 190, 170, WATER_LIGHT, INK, 3, 10)
    f.circle(230, 335, 42, WHITE, WATER, 4)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        f.arrow(230 + dx * 8, 335 + dy * 8, 230 + dx * 38, 335 + dy * 38, HOT, 5, 13)
        f.arrow(230 + dx * 78, 335 + dy * 78, 230 + dx * 48, 335 + dy * 48, INK, 5, 13)
    f.tex(230, 448, r"\text{höyrykupla}", "middle", INK, 32, 220, bg=True)
    f.add("</g>")
    return f.svg()


def _drop(f, x, y, r):
    f.path(f"M{x},{y - 2 * r} Q{x + r},{y - r * 0.7} {x + r},{y} A{r},{r} 0 0 1 {x - r},{y} Q{x - r},{y - r * 0.7} {x},{y - 2 * r} Z", WHITE, COLD, 3)


def _tumbler(f):
    """The cold glass of water and ice: a thick glass wall between the water inside and the drops on the outer surface."""
    f.path("M120,60 H420 L392,500 H148 Z", "#cbd8e0", INK, 6)
    f.path("M150,60 H390 L366,474 H174 Z", GLASS, INK, 3)
    f.path("M156,170 H383 L366,474 H174 Z", WATER_LIGHT)
    f.line(156, 170, 383, 170, WATER, 5)
    for x, y in ((172, 196), (246, 214), (300, 180)):
        f.rect(x, y, 62, 56, ICE, ICE_EDGE, 4, 10)
    for y in (130, 215, 300, 385, 450):
        xl = 120 + (y - 60) * 28 / 440
        _drop(f, xl - 20, y, 10 + (y % 3))
        _drop(f, 540 - xl + 20, y + 24, 11 - (y % 3))


def glass(narrow=False):
    """The three guesses, the glass, and from step g1 an enlargement of its surface (vapour, the cold wall, a drop)."""
    f = Fig("k37-glass", 540, "Kylmä vesilasi, jossa on jäitä; lasin ulkopinnalle on ilmestynyt vesipisaroita. Suurennos lasin pinnasta: huoneilman näkymätön vesihöyry tiivistyy kylmälle pinnalle nestepisaraksi ja luovuttaa energiaa lasiin.", width=600 if narrow else 1180, size=34)
    if narrow: f.h = 1330

    left = 20 if narrow else -85

    def option(y, letter, text, right=False):
        f.rect(left, y, 380 if not narrow else 560, 100, "none", RULE, 3, 14)
        f.tex(left + 30, y + 50, r"\textbf{%s}" % letter, "start", INK, 42, 50)
        f.tex(left + 88, y + 50, text, "start", INK, 36, 300 if not narrow else 440)
        if right:
            f.add('<g class="f" data-f="g1">')
            f.rect(left, y, 380 if not narrow else 560, 100, "none", "#7a5200", 9, 14)
            f.add("</g>")
    option(60 if not narrow else 0, "A", r"\text{lasin läpi}")
    option(200 if not narrow else 115, "B", r"\text{reunan yli}")
    option(340 if not narrow else 230, "C", r"\text{huoneilmasta}", True)
    f.add('<g transform="translate(%s)">' % ("230,0" if not narrow else "30,340"))
    f.rect(20, 500, 520, 22, "#e9d3a3", INK, 3, 6)
    _tumbler(f)
    f.add("</g>")
    f.add('<g class="f" data-f="g1"><g transform="translate(%s)">' % ("230,0" if not narrow else "30,340"))
    f.circle(399, 215, 34, "none", INK, 4)
    if not narrow:
        f.line(418, 187, 508, 120, INK, 3)
        f.line(420, 243, 508, 420, INK, 3)
    f.add("</g>")
    f.add('<g transform="translate(%s)">' % ("100,0" if not narrow else "-565,850"))
    f.circle(866, 270, 250, WHITE, INK, 4)
    f.rect(622, 150, 42, 240, WATER_LIGHT)
    f.rect(664, 90, 50, 360, "#cbd8e0")
    f.line(664, 90, 664, 450, INK, 3)
    f.line(714, 62, 714, 478, INK, 7)
    f.tex(728, 130, r"\text{lasi}", "start", INK, 34, 100)
    # the drop on the wall: molecules touching, without order (liquid)
    for x, y in ((729, 232), (729, 258), (729, 285), (729, 312), (729, 338), (754, 245), (756, 272), (753, 298), (755, 325), (780, 262), (781, 290), (779, 316), (802, 288)):
        f.circle(x, y, 13, WATER_LIGHT, WATER, 3)
    # vapour: far apart, moving
    for x, y, dx, dy in ((860, 158, -34, 22), (990, 200, -40, -6), (1032, 290, -36, 14), (905, 250, -44, 8), (800, 176, -28, 30)):
        f.circle(x, y, 13, WHITE, WATER, 3)
        f.arrow(x + dx * 0.45, y + dy * 0.45, x + dx * 1.25, y + dy * 1.25, INK, 3, 12)
    f.tex(940, 70, r"\text{vesihöyry}", "middle", INK, 34, 210, bg=True)
    f.tex(940, 112, r"\text{(näkymätön)}", "middle", MUTED, 30, 220)
    f.tex(885, 388, r"\text{vettä (neste)}", "middle", INK, 34, 260, bg=True)
    f.add("</g></g>")
    f.add('<g class="f" data-f="g2">')
    f.add('<g transform="translate(%s)">' % ("100,0" if not narrow else "-565,850"))
    f.block_arrow(752, 362, 660, 362, HEAT, 18, 40, 30)
    f.tex(815, 456, r"\text{energiaa}", "middle", HOT, 34, 200, bg=True)
    f.add("</g></g>")
    return f.svg() if narrow else re.sub(r'viewBox="[^"]*"', 'viewBox="-95 0 1315 540"', f.svg(), count=1)


def dew(narrow=False):
    """The saturated vapour pressure of water (the page figure's own model, the Buck equation; 10 and 20 °C agree with
    the MAFY values 1,227 and 2,339 kPa to 0,1 %). The room's air cools at a constant partial pressure to the curve."""
    psat_b = _page().psat
    room_t, room_p = 20, 1.227
    lo, hi = 0.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if psat_b(mid) < room_p else (lo, mid)
    dp = (lo + hi) / 2
    assert abs(dp - 10) < 0.05
    H = 320 if narrow else 270
    f = Fig("k37-dewn" if narrow else "k37-dew", 560 + H, "Kuvaaja: kylläisen vesihöyryn paine lämpötilan funktiona 0–25 °C. Huoneilman piste 20 °C, 1,227 kPa on käyrän alapuolella. Kylläisen höyryn paine 20 °C:ssa on 2,339 kPa. Kun ilma jäähtyy, piste siirtyy vaakasuoraan käyrälle, ja kastepiste 10 °C luetaan lämpötila-akselilta.", width=800, size=30)
    ax = Axes(f, (130, 450 + H), (690, 50), x=(0, 25), y=(0, 3.3), xticks=[5, 10, 15, 20, 25], yticks=[1, 2, 3], xlabel=r"", ylabel=r"")
    f.tex(150, 28, r"p\ (\text{kPa})", "start", INK, 30, 150)
    f.tex(690, 520 + H, r"T\ ({}^\circ\text{C})", "end", INK, 30, 150)
    ax.curve(psat_b, 0, 25, WATER, 7)
    for n, line in enumerate((r"\text{kylläisen}", r"\text{höyryn paine}") if narrow else (r"\text{kylläisen höyryn paine}",)):
        f.tex(ax.X(0.8), ax.Y(3.05 if narrow else 2.9) + 58 * n, line, "start", WATER, 36, 440)
    f.line(ax.x0, ax.Y(room_p), ax.X(room_t), ax.Y(room_p), MUTED, 2, "7 7")
    f.tex(ax.x0 - 10, ax.Y(room_p), fi(room_p, 3), "end", INK, 34, 130)
    ax.point(room_t, room_p, INK, 10)
    f.tex(ax.X(room_t) + (60 if narrow else 10), ax.Y(room_p) - 32 if not narrow else ax.Y(room_p) + 150, r"\text{huoneilma}", "end" if narrow else "start", INK, 36, 200)
    f.add('<g class="f" data-f="g1">')
    f.line(ax.X(room_t), ax.Y(room_p), ax.X(room_t), ax.Y(psat_b(room_t)), MUTED, 3, "7 7")
    f.line(ax.x0, ax.Y(2.339), ax.X(room_t), ax.Y(2.339), MUTED, 2, "7 7")
    ax.point(room_t, psat_b(room_t), WATER, 10)
    f.tex(ax.x0 - 10, ax.Y(2.339), fi(2.339, 3), "end", INK, 34, 130)
    f.add("</g>")
    f.add('<g class="f" data-f="g2">')
    f.arrow(ax.X(room_t) - 14, ax.Y(room_p), ax.X(dp) + 14, ax.Y(room_p), INK, 6, 22)
    f.tex(ax.X(17.6 if narrow else 15.6), ax.Y(room_p) + (70 if narrow else 40), r"\text{ilma jäähtyy}", "middle", INK, 36, 280)
    f.add("</g>")
    f.add('<g class="f" data-f="g3">')
    f.line(ax.X(dp), ax.Y(room_p), ax.X(dp), ax.y0, INK, 4, "9 7")
    ax.point(dp, room_p, WATER, 12)
    f.tex(ax.X(dp) - 14, ax.Y(room_p) - (130 if narrow else 40), r"\text{kastepiste}", "end", INK, 38, 230, bg=True)
    f.circle(ax.X(dp), ax.y0, 7, INK)
    f.add("</g>")
    return re.sub(r'viewBox="[^"]*"', 'viewBox="-35 0 815 %d"' % f.h, f.svg(), count=1)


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


FIGURES = {"bars-a": bars_a, "bars-b": bars_b, "bars-c": bars_c, "bars-d": bars_d, "curve-flat": curve_flat, "curve-num": curve_num,
           "title": title, "phase": phase, "jar": jar, "vapour-curve": vapour_curve, "glass": glass, "glass-n": lambda: glass(True), "dew": dew, "dew-n": lambda: dew(True), "heat-build": heat_build, "heat-build-n": lambda: heat_build(True), "ladder": ladder, "states": states, "states-n": lambda: states(True), "sr": sr, "summary": summary, "ladder-n": lambda: ladder(True), "boiler": boiler, "boiler-dm": boiler_dm}
