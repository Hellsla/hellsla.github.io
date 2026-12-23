"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The plates, charges and field lines
are drawn with the functions of the page's figures.py, so the colours and symbols are the same."""
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, ALUMINIUM, METAL_EDGE, n

_spec = importlib.util.spec_from_file_location("fy611_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
FIELD, FORCE, VEL = P.FIELD, P.FORCE, P.VEL


def cut(svg, x, y, w, h):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def moved(draw, arrows, labels=None):
    """The page's figure with every force arrow starting on the body it acts on (teacher B 815): arrows maps a page arrow
    (x1, y1, x2, y2) to the slide's, labels maps the place of its label (x, y). Every entry must be used."""
    labels = labels or {}
    used, arrow, tex = set(), Fig.arrow, Fig.tex

    def a(f, x1, y1, x2, y2, *args, **kw):
        k = (x1, y1, x2, y2)
        if k in arrows: used.add(k); k = arrows[k]
        return arrow(f, *k, *args, **kw)

    def t(f, x, y, *args, **kw):
        if (x, y) in labels: used.add((x, y)); x, y = labels[(x, y)]
        return tex(f, x, y, *args, **kw)
    Fig.arrow, Fig.tex = a, t
    try: svg = draw()
    finally: Fig.arrow, Fig.tex = arrow, tex
    assert used == set(arrows) | set(labels), set(arrows) | set(labels) - used
    return svg


def testivaraus():
    return moved(P.testivaraus, {(194, 170, 276, 170): (191, 170, 273, 170), (466, 170, 388, 170): (469, 170, 391, 170)})


def plates():
    return moved(P.levyt, {(x, y + 13, x, y + 54): (x, y + 10, x, y + 51) for x, y in ((212, 138), (408, 178))})


def work():
    return moved(P.tyo, {(330, 134, 330, 194): (330, 130, 330, 190)})


def electron():
    # F starts on the electron; the acceleration may stand beside it
    ye = 196 - 70 * ((320 - 150) / (530 - 150)) ** 2
    return moved(P.elektroni, {(312, ye - 14, 312, ye - 60): (320, ye - 10, 320, ye - 60),
                               (330, ye - 14, 330, ye - 50): (338, ye - 14, 338, ye - 50)}, {(302, ye - 46): (310, ye - 46)})


def _plates(f, top, bot, x0=90, x1=510, step=60, marks=11):
    for x in range(x0 + step // 2 + 10, x1, step):
        f.arrow(x, top + 6, x, bot - 6, FIELD, 2.5, 13)
    P.plate(f, x0, x1, top, 1, marks, 16)
    P.plate(f, x0, x1, bot, -1, marks, 16)


def title():
    f = Fig("kal611-title", 440, "Kaksi yhdensuuntaista levyä, ylempi positiivinen ja alempi negatiivinen, niiden välissä "
            "vihreät kenttäviivat ja positiivinen pallo, johon kohdistuu voima alaspäin.", size=34)
    _plates(f, 115, 325)
    P.charge(f, 300, 195, 1, 20)
    f.arrow(300, 213, 300, 296, FORCE, 8, 26)
    f.tex(318, 265, r"\overline{F}", "start", FORCE, 46, 50, True)
    f.tex(548, 220, r"\overline{E}", "middle", FIELD, 46, 50)
    return cut(f.svg(), 30, 50, 560, 340)


def double():
    f = Fig("kal611-double", 380, "Sama kohta levyjen välissä kahdesti: vasemmalla testivaraus q ja voima F, oikealla "
            "testivaraus 2q ja kaksi kertaa niin pitkä voima 2F.", size=34)
    for ox, k in ((0, 1), (300, 2)):
        _plates(f, 80, 300, ox + 40, ox + 260, 55, 6)
        x = ox + 122
        P.charge(f, x, 130, 1, 18)
        f.tex(x - 24, 130, "q" if k == 1 else "2q", "end", INK, 36, 48, True)
        f.arrow(x, 146, x, 146 + 60 * k, FORCE, 8, 24)
        f.tex(x + 14, 150 + 30 * k, r"\overline{F}" if k == 1 else r"2\overline{F}", "start", FORCE, 40, 56, True)
    return cut(f.svg(), 10, 30, 580, 320)


def gap():
    f = Fig("kal611-gap", 360, "Kaksi vaakasuoraa levyä, joiden välinen jännite on 600 volttia ja etäisyys 3,0 "
            "senttimetriä; vihreät kenttäviivat osoittavat alas.", size=34)
    _plates(f, 90, 270, 80, 440)
    f.line(470, 90, 470, 270, INK, 3)
    for y in (90, 270):
        f.line(458, y, 482, y, INK, 3)
    f.tex(488, 180, r"3{,}0\,\text{cm}", "start", INK, 34, 130)
    f.tex(260, 40, r"U = 600\,\text{V}", "middle", INK, 34, 240)
    return cut(f.svg(), 50, 10, 580, 300)


def two_gaps():
    f = Fig("kal611-two", 400, "Kaksi levyparia samalla jännitteellä U: vasemman levyjen etäisyys on d ja oikean 2d. "
            "Kummassakin on sama positiivinen pallo.", size=34)
    for ox, k in ((0, 1), (300, 2)):
        top, bot = 210 - 60 * k, 210 + 60 * k
        P.plate(f, ox + 40, ox + 230, top, 1, 6, 16)
        P.plate(f, ox + 40, ox + 230, bot, -1, 6, 16)
        P.charge(f, ox + 132, 210, 1, 18)
        f.line(ox + 252, top, ox + 252, bot, INK, 3)
        for y in (top, bot):
            f.line(ox + 242, y, ox + 262, y, INK, 3)
        f.tex(ox + 262, 210, "d" if k == 1 else "2d", "start", INK, 36, 46)
        f.tex(ox + 135, 45, "U", "middle", INK, 36, 40)
    return cut(f.svg(), 20, 15, 610, 340)


def electron_start():
    f = Fig("kal611-el", 340, "Elektroni tulee vasemmalta vaakasuorassa kahden levyn väliin; ylempi levy on positiivinen, "
            "alempi negatiivinen.", size=24)
    top, bot, ym = 96, 256, 196
    for x in range(176, 530, 56):
        f.arrow(x, top + 6, x, bot - 6, FIELD, 2, 11)
    P.plate(f, 150, 530, top, 1, 12)
    P.plate(f, 150, 530, bot, -1, 12)
    f.tex(556, top + 40, r"\overline{E}", "start", FIELD, w=40)
    P.charge(f, 60, ym, -1)
    f.arrow(76, ym, 140, ym, VEL, 4, 15)
    f.tex(108, ym + 28, r"\overline{v}", "middle", VEL, w=36)
    f.tex(60, ym + 36, r"-e", "middle", w=40)
    f.tex(340, ym - 6, "?", "middle", INK, 40, 30, True)
    return cut(f.svg(), 20, 50, 580, 250)


def purifier():
    f = Fig("kal611-pur", 380, "Ilmanpuhdistimen levyt sivulta: ylempi levy positiivinen, alempi negatiivinen. Ilma virtaa "
            "vasemmalta oikealle, ja positiivisesti varattu pölyhiukkanen ajautuu alalevylle.", size=34)
    _plates(f, 90, 290, 110, 530, 70, 11)
    f.arrow(20, 140, 96, 140, VEL, 6, 20)
    f.tex(20, 108, r"\text{ilma}", "start", VEL, 32, 90)
    pts = [(40, 190), (110, 190)] + [(110 + 40 * k, 190 + 90 * (k / 9) ** 2) for k in range(1, 10)]
    P.polyline(f, pts, MUTED, 3, "8 7")
    x, y = 270, 190 + 90 * (4 / 9) ** 2
    P.charge(f, x, y, 1, 16)
    f.arrow(x, y + 14, x, y + 68, FORCE, 6, 20)
    f.tex(x + 14, y + 46, r"\overline{F}", "start", FORCE, 38, 46, True)
    for dx in (1, 21, 39):
        f.circle(450 + dx, 281, 9, "#a97a35", INK, 2)
    f.tex(320, 342, r"5{,}0\,\text{kV},\ \ 1{,}0\,\text{cm}", "middle", INK, 34, 320)
    return cut(f.svg(), 10, 55, 560, 320)


def _drop(f, x, y):
    f.circle(x, y, 17, "#d8a843", INK, 2.5)


def drop():
    f = Fig("kal611-drop", 420, "Öljypisara leijuu paikallaan kahden vaakasuoran levyn välissä; ylempi levy on positiivinen. "
            "Levyjen etäisyys on 6,0 millimetriä ja jännite 600 volttia.", size=34)
    _plates(f, 100, 320, 70, 430, 70, 10)
    _drop(f, 260, 210)
    f.line(460, 100, 460, 320, INK, 3)
    for y in (100, 320):
        f.line(448, y, 472, y, INK, 3)
    f.tex(478, 210, r"6{,}0\,\text{mm}", "start", INK, 34, 130)
    f.tex(250, 45, r"600\,\text{V}", "middle", INK, 34, 180)
    f.tex(250, 375, r"m = 4{,}9 \cdot 10^{-15}\,\text{kg}", "middle", INK, 34, 340)
    return cut(f.svg(), 40, 12, 570, 395)


def drop_fbd():
    from fbd import FBD
    f = Fig("kal611-fbd", 420, "Voimakuvio: leijuvaan pisaraan vaikuttavat paino G alaspäin ja yhtä suuri sähköinen voima "
            "ylöspäin.", size=34)
    d = FBD(f, scale=1.0, body=(300, 205, 140, 90), a_dir=None)
    d.force("G", (0, -140), (300, 205), "gravity", tex=r"\overline{G}", lab=(26, -4))
    d.force("F_s", (0, 140), (300, 205), "electric", tex=r"\overline{F}_\text{s}", lab=(28, 4))
    d.draw()
    f.circle(300, 205, 6, INK)
    f.tex(380, 205, r"\text{öljypisara}", "start", MUTED, 30, 140)
    return cut(f.svg(), 190, 35, 340, 345)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Elektroni tulee vasemmalta vaakasuorassa kahden levyn väliin; ylempi levy on positiivinen, alempi negatiivinen.': 'An electron enters horizontally from the left between two plates; the upper plate is positive, the lower negative.',
    'Ilmanpuhdistimen levyt sivulta: ylempi levy positiivinen, alempi negatiivinen. Ilma virtaa vasemmalta oikealle, ja positiivisesti varattu pölyhiukkanen ajautuu alalevylle.': 'Air cleaner plates from the side: the upper plate positive, the lower negative. Air flows from left to right, and a positively charged dust particle drifts onto the lower plate.',
    'Kaksi levyparia samalla jännitteellä U: vasemman levyjen etäisyys on d ja oikean 2d. Kummassakin on sama positiivinen pallo.': 'Two pairs of plates at the same voltage U: the plate distance is d on the left and 2d on the right. Each has the same positive ball.',
    'Kaksi vaakasuoraa levyä, joiden välinen jännite on 600 volttia ja etäisyys 3,0 senttimetriä; vihreät kenttäviivat osoittavat alas.': 'Two horizontal plates with a voltage of 600 volts between them and a distance of 3.0 centimetres; green field lines point down.',
    'Kaksi yhdensuuntaista levyä, ylempi positiivinen ja alempi negatiivinen, niiden välissä vihreät kenttäviivat ja positiivinen pallo, johon kohdistuu voima alaspäin.': 'Two parallel plates, the upper positive and the lower negative, with green field lines between them and a positive ball with a downward force on it.',
    'Sama kohta levyjen välissä kahdesti: vasemmalla testivaraus q ja voima F, oikealla testivaraus 2q ja kaksi kertaa niin pitkä voima 2F.': 'The same point between the plates twice: on the left a test charge q and force F, on the right a test charge 2q and a force 2F twice as long.',
    'Voimakuvio: leijuvaan pisaraan vaikuttavat paino G alaspäin ja yhtä suuri sähköinen voima ylöspäin.': 'Force diagram: the weight G downwards and an equal electric force upwards act on a levitating droplet.',
    'ilma': 'air',
    'Öljypisara leijuu paikallaan kahden vaakasuoran levyn välissä; ylempi levy on positiivinen. Levyjen etäisyys on 6,0 millimetriä ja jännite 600 volttia.': 'An oil droplet hovers at rest between two horizontal plates; the upper plate is positive. The plate distance is 6.0 millimetres and the voltage 600 volts.',
    'öljypisara': 'oil droplet',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "double": double, "gap": gap, "two-gaps": two_gaps, "electron-start": electron_start,
           "purifier": purifier, "drop": drop, "drop-fbd": drop_fbd,
           "testivaraus": testivaraus, "plates": plates, "work": work, "electron": electron}
