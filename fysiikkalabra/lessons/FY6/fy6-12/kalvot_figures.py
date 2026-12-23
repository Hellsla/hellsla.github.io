"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Plates, charges and colours are the
page's own (figures.py): field green, force red, velocity blue, equipotential lines dashed grey."""
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, COLD_LIGHT, GOOD_LIGHT, ALUMINIUM
from fbd import VELOCITY

_spec = importlib.util.spec_from_file_location("fy612_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
plate, charge, bracket = page.plate, page.charge, page.bracket
FORCE, FIELD, EQ = page.FORCE, page.FIELD, page.EQ


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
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


def kentta():
    return moved(page.kentta, {(110, 110, 110, 172): (110, 106, 110, 172), (440, 106, 440, 172): (440, 101, 440, 172)})


def plates(f, x0, x1, top, bot, fields=()):
    plate(f, x0, x1, top, +1); plate(f, x0, x1, bot, -1)
    for x in fields:
        f.arrow(x, top + 12, x, bot - 14, FIELD, 3, 16)


def title():
    f = Fig("kal612-title", 480, "Kaksi levyä, niiden välissä kenttä E. Positiiviseen varaukseen vaikuttaa voima, ja se lähtee "
            "liikkeelle kohti pienempää potentiaalia.", size=34)
    plates(f, 110, 500, 60, 420)
    for x in (160, 450):
        f.arrow(x, 74, x, 404, FIELD, 4, 20)
    f.tex(100, 60, "+", "end", w=40, size=44); f.tex(100, 420, "-", "end", w=40, size=44)
    f.tex(176, 240, r"\overline{E}", "start", FIELD, 46)
    charge(f, 305, 130, True, 24)
    def F():
        f.arrow(305, 151, 305, 280, FORCE, 9, 28)
        f.tex(272, 250, r"\overline{F}", "end", FORCE, 46, w=70)
    def v():
        f.arrow(328, 160, 328, 340, VELOCITY, 9, 28)
        f.tex(346, 300, r"\overline{v}", "start", VELOCITY, 46, w=60)
    step(f, "F", F); step(f, "v", v)
    return crop(f.svg(), 30, 20, 510, 440)


def point_q():
    f = Fig("kal612-pointq", 400, "Levyjen välinen kohta, jonka potentiaali on V, ja siinä varaus q.", size=36)
    plates(f, 100, 500, 50, 350, (150, 450))
    f.line(100, 200, 500, 200, EQ, 3.5, "12 9")
    charge(f, 300, 200, True, 24)
    f.tex(300, 138, "q", "middle", INK, 40, w=60)
    f.tex(520, 200, "V", "start", INK, 44, w=50)
    f.tex(166, 120, r"\overline{E}", "start", FIELD, 40)
    return crop(f.svg(), 70, 20, 500, 360)


def point150():
    f = Fig("kal612-p150", 440, "Levyt 200 V ja 0 V. Katkoviivalla, jonka potentiaali on 150 V, ovat protoni ja elektroni.", size=34)
    plates(f, 160, 560, 50, 390)
    y = 50 + 340 / 4
    f.line(160, y, 560, y, EQ, 3.5, "12 9")
    f.tex(145, 50, r"200\,\text{V}", "end", w=130)
    f.tex(145, y, r"150\,\text{V}", "end", w=130)
    f.tex(145, 390, r"0\,\text{V}", "end", w=130)
    charge(f, 270, y, True, 24); charge(f, 450, y, False, 24)
    f.tex(270, y + 70, r"\text{protoni}", "middle", w=160)
    f.tex(450, y + 70, r"\text{elektroni}", "middle", w=170)
    return crop(f.svg(), 0, 20, 590, 400)


def along():
    f = Fig("kal612-along", 400, "Positiivista varausta siirretään tasapotentiaaliviivaa pitkin oikealle. Sähköinen voima "
            "osoittaa alaspäin, kohtisuoraan siirtymää vastaan.", size=28)
    plates(f, 80, 520, 40, 360, (130, 470))
    f.line(80, 160, 520, 160, EQ, 3.5, "12 9")
    charge(f, 220, 160, True, 24)
    f.arrow(250, 160, 410, 160, INK, 6, 22)
    f.arrow(220, 182, 220, 290, FORCE, 8, 26)
    f.tex(238, 260, r"\overline{F}", "start", FORCE, 34, w=60)
    f.tex(330, 118, r"\text{siirtymä}", "middle", INK, 28, w=200)
    return crop(f.svg(), 50, 10, 500, 380)


def _option(k, move):
    f = Fig(f"kal612-opt{k}", 360, "Elektroni levyjen välissä; ylälevy positiivinen ja alalevy negatiivinen.", width=300, size=40)
    for y in (50, 310): f.rect(60, y - 8, 210, 16, ALUMINIUM, INK, 3, rx=3)
    f.tex(46, 50, "+", "end", w=36, size=48); f.tex(46, 310, "-", "end", w=36, size=48)
    charge(f, 165, 180, False, 24)
    if move == "down": f.arrow(165, 210, 165, 290, VELOCITY, 8, 28)
    if move == "up": f.arrow(165, 150, 165, 70, VELOCITY, 8, 28)
    if move == "side": f.arrow(195, 180, 280, 180, VELOCITY, 8, 28)
    if move == "still": f.circle(165, 180, 46, "none", VELOCITY, 5)
    return crop(f.svg(), 0, 10, 300, 340)


def both():
    f = Fig("kal612-both", 440, "Levyt 200 V ja 0 V. Protoni lähtee kohti pienempää potentiaalia ja elektroni kohti suurempaa.", size=36)
    plates(f, 150, 500, 50, 390)
    f.tex(135, 50, r"200\,\text{V}", "end", w=130)
    f.tex(135, 390, r"0\,\text{V}", "end", w=130)
    charge(f, 240, 110, True, 24); charge(f, 410, 330, False, 24)
    f.arrow(240, 140, 240, 250, VELOCITY, 8, 28)
    f.arrow(410, 300, 410, 190, VELOCITY, 8, 28)
    f.tex(205, 110, r"+e", "end", w=80)
    f.tex(445, 330, r"-e", "start", w=80)
    return crop(f.svg(), 0, 20, 520, 400)


def gaps():
    f = Fig("kal612-gaps", 420, "Kaksi levyparia, kummankin jännite 500 V. Vasemmalla levyjen väli on 2,5 cm, oikealla 10 cm. "
            "Protoni lähtee levosta positiiviselta levyltä.", size=32)
    for x0, gap, lab, xs in ((30, 80, r"2{,}5\,\text{cm}", (50, 90, 170, 210)), (330, 320, r"10\,\text{cm}", (370, 500))):
        top = 40
        plates(f, x0, x0 + 210, top, top + gap, xs)
        charge(f, x0 + 105, top + 20, True, 13)
        bracket(f, x0 + 232, top, top + gap, 9)
        f.tex(x0 + 105, top + gap + 34, lab, "middle", w=150)
    f.tex(135, 240, r"\text{kummassakin}", "middle", w=220)
    f.tex(135, 285, r"U = 500\,\text{V}", "middle", w=220)
    return crop(f.svg(), 0, 10, 600, 400)


def _aurora(k, moving):
    f = Fig(f"kal612-au{k}", 440, "Revontulielektroni kulkee potentiaalista nolla potentiaaliin 3,0 kV; alempana on ilmakehä, "
            "joka hehkuu vihreänä." + (" Nopeus osoittaa alaspäin." if moving else " Alussa elektroni on levossa."), size=36)
    f.rect(0, 0, 600, 440, COLD_LIGHT, None, 0, 14)
    f.rect(0, 372, 600, 68, GOOD_LIGHT, None, 0, 14)
    for y in (80, 340):
        f.line(40, y, 560, y, EQ, 3.5, "12 9")
    f.tex(555, 46, r"V = 0", "end", w=160)
    f.tex(555, 306, r"V = 3{,}0\,\text{kV}", "end", w=250)
    charge(f, 190, 80, False, 24)
    if moving:
        f.circle(190, 340, 24, "none", MUTED, 3)
        f.arrow(190, 110, 190, 300, MUTED, 3, 18)
        f.arrow(230, 300, 230, 420, VELOCITY, 8, 28)
        f.tex(252, 388, r"\overline{v}", "start", VELOCITY, 46, w=70)
        f.tex(230, 130, r"v_0 \approx 0", "start", w=180)
    else:
        f.tex(230, 120, r"v_0 \approx 0", "start", w=180)
        f.tex(230, 46, r"\text{elektroni}", "start", w=200)
    f.tex(555, 406, r"\text{ilmakehä}", "end", w=200)
    return f.svg()


def energy():
    """The page's energy bars for the proton alone, larger: before and after crossing 200 V."""
    f = Fig("kal612-energy", 440, "Protonin energiat: alussa potentiaalienergia 200 eV ja liike-energia nolla, lopussa "
            "potentiaalienergia nolla ja liike-energia 200 eV.", width=460, size=34)
    zero = 310
    f.tex(230, 34, r"\text{protoni, } 200\,\text{V}", "middle", w=300)
    f.line(20, zero, 440, zero, INK, 3)
    for gx, lab, ep, ek in ((40, r"\text{alussa}", 200, 0), (260, r"\text{lopussa}", 0, 200)):
        for b, val, col, sym in ((0, ep, page.POT, r"E_\text{p}"), (1, ek, page.KIN, r"E_\text{k}")):
            bx = gx + b * 90
            if val:
                f.rect(bx, zero - val, 70, val, col, INK, 2)
                f.tex(bx + 35, zero - val - 26, r"200\,\text{eV}", "middle", w=140)
            else: f.line(bx, zero, bx + 70, zero, col, 8)
            f.tex(bx + 35, zero + 36, sym, "middle", w=60)
        f.tex(gx + 80, zero + 90, lab, "middle", w=170)
    return crop(f.svg(), 10, 0, 440, 430)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Elektroni levyjen välissä; ylälevy positiivinen ja alalevy negatiivinen.': 'An electron between plates; the upper plate positive and the lower negative.',
    'Kaksi levyparia, kummankin jännite 500 V. Vasemmalla levyjen väli on 2,5 cm, oikealla 10 cm. Protoni lähtee levosta positiiviselta levyltä.': 'Two pairs of plates, each at 500 V. The plate distance is 2.5 cm on the left and 10 cm on the right. A proton starts from rest at the positive plate.',
    'Kaksi levyä, niiden välissä kenttä E. Positiiviseen varaukseen vaikuttaa voima, ja se lähtee liikkeelle kohti pienempää potentiaalia.': 'Two plates with a field E between them. A force acts on a positive charge, and it starts moving towards lower potential.',
    'Levyjen välinen kohta, jonka potentiaali on V, ja siinä varaus q.': 'A point between the plates with potential V, and a charge q there.',
    'Levyt 200 V ja 0 V. Katkoviivalla, jonka potentiaali on 150 V, ovat protoni ja elektroni.': 'Plates at 200 V and 0 V. A proton and an electron are on a dashed line with a potential of 150 V.',
    'Levyt 200 V ja 0 V. Protoni lähtee kohti pienempää potentiaalia ja elektroni kohti suurempaa.': 'Plates at 200 V and 0 V. The proton starts towards lower potential and the electron towards higher.',
    'Positiivista varausta siirretään tasapotentiaaliviivaa pitkin oikealle. Sähköinen voima osoittaa alaspäin, kohtisuoraan siirtymää vastaan.': 'A positive charge is moved to the right along an equipotential line. The electric force points down, perpendicular to the displacement.',
    'Protonin energiat: alussa potentiaalienergia 200 eV ja liike-energia nolla, lopussa potentiaalienergia nolla ja liike-energia 200 eV.': 'Energies of a proton: at the start potential energy 200 eV and kinetic energy zero, at the end potential energy zero and kinetic energy 200 eV.',
    'Revontulielektroni kulkee potentiaalista nolla potentiaaliin 3,0 kV; alempana on ilmakehä, joka hehkuu vihreänä. Alussa elektroni on levossa.': 'An aurora electron travels from potential zero to potential 3.0 kV; lower down is the atmosphere, glowing green. At the start the electron is at rest.',
    'Revontulielektroni kulkee potentiaalista nolla potentiaaliin 3,0 kV; alempana on ilmakehä, joka hehkuu vihreänä. Nopeus osoittaa alaspäin.': 'An aurora electron travels from potential zero to potential 3.0 kV; lower down is the atmosphere, glowing green. The velocity points down.',
    'ilmakehä': 'atmosphere',
    'kummassakin': 'in both',
    'protoni, ': 'proton, ',
    'siirtymä': 'displacement',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"energy": energy, "title": title, "point-q": point_q, "point150": point150, "along": along, "both": both, "gaps": gaps,
           "opt-down": lambda: _option("a", "down"), "opt-up": lambda: _option("b", "up"),
           "opt-still": lambda: _option("c", "still"), "opt-side": lambda: _option("d", "side"),
           "aurora": lambda: _aurora("1", False), "aurora-v": lambda: _aurora("2", True),
           "kentta": kentta}
