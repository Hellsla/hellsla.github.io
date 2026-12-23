"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Circuit pieces and models are those of
the page's figures (figures.py, called here)."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HOT, HOT_LIGHT, GOOD, WATER, HEAT, HEAT_LIGHT, SAND_LIGHT, ALUMINIUM, n

_spec = importlib.util.spec_from_file_location("fy614_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
CUR = page.CUR

def nobg(svg):
    """The figure without the wall or paper painted behind it: the slide's own colour shows (teacher B 825)."""
    svg, k = re.subn(r'<rect x="0" y="(?:0|-\d+)" width="(?:600|1200)" height="(?:[2-9]\d\d|1[5-9]\d|\d{4})"[^>]*/>', "", svg)
    assert k, "no background found"
    return svg



def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def lamp(f, x, y, lit=True):
    if lit: f.circle(x, y, 40, HEAT_LIGHT)
    f.circle(x, y, 22, WHITE, INK, 3)
    d = 15.5
    f.line(x - d, y - d, x + d, y + d, INK, 3); f.line(x - d, y + d, x + d, y - d, INK, 3)


def loop(f, x0, y0, kind, forward):
    """A small loop: source left, lamp or resistor + LED. forward: + plate above."""
    xs, xd, top, bot, yd = x0 + 40, x0 + 190, y0, y0 + 150, y0 + 75
    if kind == "lamp":
        page.wire(f, (xs, yd - 7), (xs, top), (xd, top), (xd, yd - 22))
        page.wire(f, (xd, yd + 22), (xd, bot), (xs, bot), (xs, yd + 7))
    else:
        page.wire(f, (xs, yd - 7), (xs, top), (xd, top), (xd, yd - 15))
        page.wire(f, (xd, yd + 15), (xd, bot), (xs, bot), (xs, yd + 7))
    if forward:
        page.cell(f, xs, yd)
    else:  # source turned round: the long plate below
        f.line(xs - 12, yd - 7, xs + 12, yd - 7, INK, 7); f.line(xs - 24, yd + 7, xs + 24, yd + 7, INK, 3)
    f.tex(xs - 30, yd - 22 if forward else yd + 22, "+", "end", w=24)
    if kind == "lamp":
        lamp(f, xd, yd)
    else:
        page.resistor(f, (xs + xd) / 2, top)
        page.diode(f, xd, yd, True, HOT, forward, f"kl614-{int(forward)}")


def lamps():
    f = Fig("kal-lamps", 470, "Hehkulamppu palaa, kummin päin pariston kytkee. LED palaa vain oikein päin.", size=30)
    f.tex(130, 24, r"\text{hehkulamppu}", "middle", INK, 30, 260)
    f.tex(430, 24, r"\text{LED ja vastus}", "middle", INK, 30, 260)
    for row, fwd in enumerate((True, False)):
        y = 70 + 220 * row
        loop(f, 20, y, "lamp", fwd)
        loop(f, 320, y, "led", fwd)
    f.line(30, 255, 570, 255, RULE, 2, "8 8")
    return crop(f.svg(), 0, 0, 580, 450)


def _bars(fid, ud, ur, lud, lur):
    f = Fig(fid, 420, "Pylväs: lähteen jännite 5,0 V jakautuu LEDin ja vastuksen jännitteiksi.", size=44)
    bx, by, k = 40, 380, 64
    if ur: f.rect(bx, by - 5 * k, 90, ur * k, RULE_LIGHT, INK, 3)
    if ud: f.rect(bx, by - ud * k, 90, ud * k, HOT_LIGHT, INK, 3)
    yd = by - ud * k / 2 if ud else by - 20
    yr = by - ud * k - ur * k / 2 if ur else by - 5 * k + 4
    f.tex(bx + 108, yd, lud, "start", INK, 44, 260)
    f.tex(bx + 108, yr, lur, "start", INK, 44, 260)
    f.line(20, by, 150, by, INK, 3)
    return crop(f.svg(), 10, 30, 380, 380)


def opt_a(): return _bars("kal-oa", 1.9, 3.1, r"U_\text{D} = 1{,}9\,\text{V}", r"U_R = 3{,}1\,\text{V}")
def opt_b(): return _bars("kal-ob", 5.0, 0, r"U_\text{D} = 5{,}0\,\text{V}", r"U_R = 0\,\text{V}")
def opt_c(): return _bars("kal-oc", 0, 5.0, r"U_\text{D} = 0\,\text{V}", r"U_R = 5{,}0\,\text{V}")
def opt_d(): return _bars("kal-od", 2.5, 2.5, r"U_\text{D} = 2{,}5\,\text{V}", r"U_R = 2{,}5\,\text{V}")


def points():
    f = Fig("kal-points", 440, "Punaisen LEDin ominaiskäyrä ja kaksi toimintapistettä: lähteen jännitteellä 3,0 V virta on 3,5 mA ja 6,0 V:lla 12,4 mA.", size=30)
    ax = Axes(f, (90, 370), (540, 70), x=(0, 2.5), y=(0, 20), xticks=[0.5, 1.0, 1.5, 2.0, 2.5], yticks=[5, 10, 15, 20],
              xlabel=r"U_\text{D}\,(\text{V})", ylabel=r"I\,(\text{mA})", xfmt=lambda v: f"{v:.1f}".replace(".", "{,}"), origin_label=False)
    ax.curve(lambda u: page.i_led("punainen", u), 0, page.u_led("punainen", 20), HOT, 4, steps=300)
    def pts():
        for u, i, lab, dy in ((1.85, 3.5, r"3{,}0\,\text{V}:\ 3{,}5\,\text{mA}", 0), (1.91, 12.4, r"6{,}0\,\text{V}:\ 12{,}4\,\text{mA}", 0)):
            ax.point(u, i, INK, 8)
            f.tex(ax.X(u) - 26, ax.Y(i) + dy, lab, "end", INK, 30, 250)
    step(f, "a", pts)
    return crop(f.svg(), 20, 20, 670, 410)


def split():
    f = Fig("kal-split", 430, "Pylväs: 3,3 V:n lähde jakautuu LEDin 1,8 V:ksi ja vastuksen 1,5 V:ksi.", size=32)
    bx, by, k = 110, 390, 100
    f.rect(bx, by - 3.3 * k, 110, 1.5 * k, RULE_LIGHT, INK, 3)
    f.rect(bx, by - 1.8 * k, 110, 1.8 * k, HOT_LIGHT, INK, 3)
    f.line(80, by, 250, by, INK, 3)
    f.tex(bx + 55, by - 3.3 * k - 28, r"U = 3{,}3\,\text{V}", "middle", INK, 32, 260)
    f.tex(bx + 134, by - 0.9 * k, r"U_\text{D} = 1{,}8\,\text{V}", "start", INK, 32, 260)
    step(f, "a", lambda: f.tex(bx + 134, by - 2.55 * k, r"U_R = 1{,}5\,\text{V}", "start", INK, 32, 260))
    return crop(f.svg(), 20, -30, 560, 470)


def _ex(fid, r_label, extra):
    f = Fig(fid, 420, "Kytkentäkaavio: 9,0 V:n lähde, etuvastus ja vihreä LED sarjassa päästösuunnassa.", size=34)
    xs, xd, top, bot, yd = 170, 390, 90, 340, 215
    page.wire(f, (xs, yd - 7), (xs, top), (xd, top), (xd, yd - 15))
    page.wire(f, (xd, yd + 15), (xd, bot), (xs, bot), (xs, yd + 7))
    page.cell(f, xs, yd)
    page.resistor(f, 280, top)
    page.diode(f, xd, yd, True, GOOD, True, fid + "-g")
    f.tex(xs - 36, yd, r"9{,}0\,\text{V}", "end", INK, 34, 130)
    f.tex(xs + 34, yd - 24, "+", "start", w=24)
    f.tex(280, top - 40, r_label, "middle", INK, 34, 230)
    f.tex(xd + 56, yd, r"2{,}2\,\text{V}", "start", INK, 34, 130)
    page.head(f, 210, top, "r")
    f.tex(210, bot + 34, r"I = 10\,\text{mA}", "middle", CUR, 34, 220)
    page.head(f, 250, bot, "l")
    if extra: f.tex(280, top + 44, extra, "middle", INK, 34, 200)
    return crop(f.svg(), 30, 24, 530, 366)


def ex_q(): return _ex("kal-exq", r"R = \,?", None)
def ex_s(): return _ex("kal-exs", r"R = 680\,\Omega", r"6{,}8\,\text{V}")


def _load(fid, R):
    f = Fig(fid, 420, "Aurinkopaneelin (U, I)-käyrä, toimintapiste ja suorakulmio, jonka pinta-ala on teho.", size=48)
    ax = Axes(f, (80, 340), (480, 60), x=(0, 7), y=(0, 250), xticks=[], yticks=[], xlabel=r"U", ylabel=r"I", origin_label=False)
    lo, hi = 0.0, page.u_open(1000)
    for _ in range(100):
        m = (lo + hi) / 2
        if page.i_pv(1000, m) / 1000 > m / R: lo = m
        else: hi = m
    u = (lo + hi) / 2; i = u / R * 1000
    ax.area([(0, 0), (0, i), (u, i), (u, 0)], HEAT_LIGHT, 0.75)
    ax.curve(lambda v: page.i_pv(1000, v), 0, page.u_open(1000), WATER, 6, steps=200)
    ax.point(u, i, INK, 11)
    return crop(f.svg(), 30, 0, 540, 370)


def load_a(): return _load("kal-la", 8)
def load_b(): return _load("kal-lb", 27)
def load_c(): return _load("kal-lc", 200)


def plate():
    f = Fig("kal-plate", 420, "Pieni aurinkopaneeli, jonka kyljessä lukee 6 V ja 200 mA.", size=40)
    f.rect(60, 30, 480, 270, ALUMINIUM, INK, 4, 14)
    for i in range(5):
        for j in range(2):
            f.rect(78 + 90 * i, 48 + 120 * j, 82, 112, WATER, WHITE, 3, 4)
    f.rect(130, 320, 340, 80, SAND_LIGHT, INK, 3, 10)
    f.tex(300, 360, r"6\,\text{V}\quad 200\,\text{mA}", "middle", INK, 40, 250)
    return crop(f.svg(), 40, 10, 520, 410)


def curves():
    f = Fig("kal-curves", 440, "Piidiodin, punaisen ja sinisen LEDin ominaiskäyrät: virta alkaa kasvaa jyrkästi vasta kynnysjännitteen yläpuolella.", size=32)
    ax = Axes(f, (90, 370), (540, 70), x=(0, 4), y=(0, 30), xticks=[1, 2, 3, 4], yticks=[10, 20, 30],
              xlabel=r"U_\text{D}\,(\text{V})", ylabel=r"I\,(\text{mA})", origin_label=False)
    for c, col in (("pii", INK), ("punainen", HOT), ("sininen", "#1971c2")):
        ax.curve(lambda u, c=c: page.i_led(c, u), 0, page.u_led(c, 30), col, 4, steps=300)
    f.tex(ax.X(0.98), ax.Y(33), r"\text{pii}", "start", INK, 32, 60)
    f.tex(ax.X(2.0), ax.Y(33), r"\text{punainen}", "middle", HOT, 32, 130)
    f.tex(ax.X(3.4), ax.Y(33), r"\text{sininen}", "middle", "#1971c2", 32, 110)
    return crop(f.svg(), 20, 10, 660, 410)


def kenno():
    f = Fig("kal-kenno", 420, "Aurinkopaneelin (U, I)-käyrät kahdella irradianssilla: valon puolittuessa oikosulkuvirta puolittuu, tyhjäkäyntijännite muuttuu vain vähän.", size=32)
    ax = Axes(f, (100, 350), (500, 60), x=(0, 7), y=(0, 250), xticks=[2, 4, 6], yticks=[100, 200],
              xlabel=r"U\,(\text{V})", ylabel=r"I\,(\text{mA})", origin_label=False)
    for G, col, dash in ((1000, WATER, None), (500, "#4f8fbf", "12 8")):
        ax.curve(lambda u, G=G: page.i_pv(G, u), 0, page.u_open(G), col, 5, steps=200, dash=dash)
        ax.point(0, page.ISC * G, INK, 8)
    ax.point(page.u_open(1000), 0, INK, 8)
    f.tex(ax.X(2.2), ax.Y(228), r"1000\,\text{W/m}^2", "middle", WATER, 32, 230)
    f.tex(ax.X(2.2), ax.Y(128), r"500\,\text{W/m}^2", "middle", "#4f8fbf", 32, 230)
    f.tex(ax.X(0) + 20, ax.Y(176), r"I_\text{k}", "start", INK, 32, 60)
    f.tex(ax.X(6) + 20, ax.Y(30), r"U_\text{t}", "start", INK, 32, 60)
    return crop(f.svg(), 10, 5, 650, 390)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Aurinkopaneelin (U, I)-käyrä, toimintapiste ja suorakulmio, jonka pinta-ala on teho.': '(U, I) curve of a solar panel, the operating point and a rectangle whose area is the power.',
    'Aurinkopaneelin (U, I)-käyrät kahdella irradianssilla: valon puolittuessa oikosulkuvirta puolittuu, tyhjäkäyntijännite muuttuu vain vähän.': '(U, I) curves of a solar panel at two irradiances: when the light is halved, the short-circuit current halves and the open-circuit voltage changes only slightly.',
    'Hehkulamppu palaa, kummin päin pariston kytkee. LED palaa vain oikein päin.': 'A filament lamp lights up whichever way the battery is connected. An LED lights up only the right way round.',
    'Kytkentäkaavio: 9,0 V:n lähde, etuvastus ja vihreä LED sarjassa päästösuunnassa.': 'Circuit diagram: a 9.0 V source, a series resistor and a green LED in series in the forward direction.',
    'LED ja vastus': 'LED and resistor',
    'Pieni aurinkopaneeli, jonka kyljessä lukee 6 V ja 200 mA.': 'A small solar panel with 6 V and 200 mA marked on its side.',
    'Piidiodin, punaisen ja sinisen LEDin ominaiskäyrät: virta alkaa kasvaa jyrkästi vasta kynnysjännitteen yläpuolella.': 'Characteristic curves of a silicon diode and a red and a blue LED: the current starts to rise steeply only above the threshold voltage.',
    'Punaisen LEDin ominaiskäyrä ja kaksi toimintapistettä: lähteen jännitteellä 3,0 V virta on 3,5 mA ja 6,0 V:lla 12,4 mA.': 'Characteristic curve of a red LED and two operating points: with a source voltage of 3.0 V the current is 3.5 mA and with 6.0 V 12.4 mA.',
    'Pylväs: 3,3 V:n lähde jakautuu LEDin 1,8 V:ksi ja vastuksen 1,5 V:ksi.': 'Bar: a 3.3 V source divides into 1.8 V across the LED and 1.5 V across the resistor.',
    'Pylväs: lähteen jännite 5,0 V jakautuu LEDin ja vastuksen jännitteiksi.': 'Bar: a source voltage of 5.0 V divides into the voltages of the LED and the resistor.',
    'hehkulamppu': 'filament lamp',
    'pii': 'Si',
    'punainen': 'red',
    'sininen': 'blue',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"curves": curves, "kenno": kenno, "lamps": lamps, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "points": points, "split": split,
           "ex-q": ex_q, "ex-s": ex_s, "load-a": load_a, "load-b": load_b, "load-c": load_c, "plate": plate}


def title():
    """The right part of the page's opening illustration: the two LEDs and the window with the panel."""
    return crop(page.hero(), 570, 40, 590, 550)


FIGURES["title"] = title

_title = FIGURES["title"]
FIGURES["title"] = lambda: nobg(_title())
