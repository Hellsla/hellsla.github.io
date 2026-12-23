"""Figures only the lesson slides of fy6-16 use (scripts/oppituntikalvot.py, "kalvo/<name>"). The chapter's own painted
pictures (hero, home) are embedded as data so the deck needs no extra file; labels are LaTeX, colours as on the page."""
import base64
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, fi, n, INK, MUTED, WHITE, RULE, ALUMINIUM, METAL_EDGE, IRON, COPPER, SAND, SAND_LIGHT, HEAT, \
    HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ICE

ROOT = pathlib.Path(__file__).resolve().parents[3]
PICS = ROOT / "assets/pics/fy6"
U = 230.0


def data_uri(name):
    return "data:image/webp;base64," + base64.b64encode((PICS / name).read_bytes()).decode()


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    f = Fig("kal-title", 805, "Talvi-ilta: punainen omakotitalo, seinällä latausasema, josta kaapeli kulkee sähköautoon.", width=1600)
    f.rect(195, -260, 1215, 270, "#2071bf")
    for k in range(34):
        f.circle(215 + 1170 * ((k * 0.618) % 1), -205 + 190 * ((k * k * 0.377 + k * 0.13) % 1), 2 + k % 3, WHITE)
    f.rect(195, 795, 1215, 235, "#93cbf4")
    f.add(f'<image href="{data_uri("fy6-16-hero.webp")}" x="0" y="0" width="1600" height="805" preserveAspectRatio="none"/>')
    f.defs_add('<linearGradient id="kal-snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93cbf4" stop-opacity="0"/>'
               '<stop offset="1" stop-color="#93cbf4"/></linearGradient>')
    f.rect(195, 715, 1215, 91, "url(#kal-snow)")
    return crop(f.svg(), 195, -225, 1215, 1215)


def home():
    """The page's painted picture of the home's electrical system, with the labels larger and fewer."""
    f = Fig("kal-koti", 660, "Kaavakuva, ei mittakaavassa: sähkökeskus, jossa pääsulakkeet 3 kertaa 25 ampeeria ja kolme ryhmää: "
            "kiuas, pistorasiat ja latausaseman oma ryhmä, jossa on 30 milliampeerin vikavirtasuoja.", width=1000, size=38)
    f.add(f'<image href="{data_uri("fy6-16-koti.webp")}" x="0" y="0" width="1000" height="648.7" preserveAspectRatio="none"/>')
    f.tex(200, 180, r"3 \cdot 25\,\text{A}", "start", w=190, bg=True)
    f.tex(640, 250, r"\text{kiuas}", "middle", w=190, bg=True)
    f.tex(640, 395, r"\text{pistorasiat}", "middle", w=240, bg=True)
    f.tex(690, 505, r"\text{oma ryhmä}", "middle", w=260, bg=True)
    f.tex(435, 492, r"30\,\text{mA}", "middle", w=170, bg=True)
    return crop(f.svg(), 20, 20, 970, 620)


def flow():
    f = Fig("kal-flow", 460, "Energiavirta: verkosta otettu energia kulkee latausasemaan ja akkuun. Osa muuttuu laturin, johtojen ja "
            "akun sisäenergiaksi, joka siirtyy lämpönä ympäristöön.", size=34)
    # the grid energy as a wide band that splits
    f.path("M30,90 H330 V60 L440,130 L330,200 V170 H30 Z", COLD_LIGHT, INK, 3)
    f.tex(160, 130, r"W_\text{verkko}", "middle", INK, 40)
    f.rect(445, 55, 130, 160, ALUMINIUM, INK, 3.5, 12)
    f.rect(485, 35, 50, 20, METAL_EDGE, INK, 2.5, 3)
    f.rect(460, 105, 100, 95, GOOD_LIGHT, INK, 2, 6)
    f.tex(510, 245, r"\text{akku}", "middle", INK, 34)
    f.path("M190,170 H250 Q250,275 330,300 L320,325 L405,325 L370,250 L355,276 Q310,255 310,170 Z", HOT_LIGHT, INK, 3)
    f.tex(360, 362, r"\text{häviöt: sisäenergiaa,}", "middle", HOT, 32, 440)
    f.tex(360, 412, r"\text{lämpönä ympäristöön}", "middle", INK, 32, 440)
    return crop(f.svg(), 10, 15, 590, 425)


def three():
    f = Fig("kal-three", 440, "Kolme vaihejohdinta L1, L2, L3 ja nollajohdin N sähkökeskuksesta latausasemalle. Jokaisen vaiheen ja "
            "nollan välillä on 230 volttia.", size=34)
    f.rect(20, 40, 120, 360, ALUMINIUM, INK, 3, 10)
    f.tex(80, 425, r"\text{keskus}", "middle")
    f.rect(470, 110, 110, 220, WHITE, INK, 3.5, 14)
    f.rect(490, 135, 70, 30, COLD_LIGHT, INK, 2, 4)
    f.circle(525, 240, 24, IRON, INK, 2.5)
    f.tex(525, 360, r"\text{asema}", "middle")
    for k, (name, col, y) in enumerate((("L_1", HOT, 100), ("L_2", HEAT, 170), ("L_3", COPPER, 240), ("N", COLD, 340))):
        f.line(140, y, 470, y if k < 3 else 310, col, 8) if k < 3 else f.path(f"M140,{y} H440 V310 H470", "none", col, 8)
        f.tex(176, y - 26, rf"\text{{{name[0]}}}_{name[2]}" if name != "N" else r"\text{N}", "start", col, 34)
    f.line(370, 172, 370, 336, INK, 2.5, "7 6")
    f.tex(358, 290, r"230\,\text{V}", "end", INK, 30, 140)
    return f.svg()


def _bars(f, one, three_len, x0=70):
    f.tex(x0, 40, r"\text{1 vaihe}", "start", INK, 28)
    f.rect(x0, 62, one, 38, ALUMINIUM, INK, 3, 4)
    f.tex(x0, 138, r"\text{3 vaihetta}", "start", INK, 28)
    f.rect(x0, 160, three_len, 38, SAND_LIGHT, INK, 3, 4)


def _opt(i, one, three_len, text1, text2):
    f = Fig(f"kal-opt{i}", 300, f"Latausajat palkkeina, kolmivaiheinen {text1} {text2}.", width=300, size=28)
    _bars(f, one, three_len, 20)
    f.tex(150, 240, rf"\text{{{text1}}}", "middle", INK, 30, 290)
    f.tex(150, 278, rf"\text{{{text2}}}", "middle", INK, 30, 290)
    return f.svg()


def opt_a(): return _opt("a", 240, 240, "yhtä", "nopeasti")
def opt_b(): return _opt("b", 240, 141, "1,7 kertaa", "nopeammin")
def opt_c(): return _opt("c", 240, 80, "3 kertaa", "nopeammin")
def opt_d(): return _opt("d", 160, 260, "hitaammin", "")


def times():
    f = Fig("kal-times", 470, "Pylväskuvaaja: 40 kilowattitunnin lataus kestää pistorasiasta noin 26 tuntia, yksivaiheisella asemalla noin "
            "12 tuntia ja kolmivaiheisella noin 4,0 tuntia. Kymmenen tunnin yöraja on katkoviiva.", size=32)
    x0, scale = 24, 20.0   # 1 h = 20 units
    rows = [("pistorasia, 8 A", 40 / (0.85 * U * 8 / 1000), HOT_LIGHT, "26 h", "s1"),
            ("asema, 1 vaihe, 16 A", 40 / (0.90 * U * 16 / 1000), SAND_LIGHT, "12 h", "s2"),
            ("asema, 3 vaihetta, 16 A", 40 / (0.90 * 3 * U * 16 / 1000), GOOD_LIGHT, "4{,}0 h", "s3")]
    for k in range(3):
        f.line(x0 + 10 * scale, 56 + k * 140, x0 + 10 * scale, 124 + k * 140, INK, 3, "10 8")
    f.line(x0 + 10 * scale, 404, x0 + 10 * scale, 440, INK, 3, "10 8")
    f.tex(x0 + 10 * scale + 12, 448, r"\text{yö, 10 h}", "start", INK, 30, 170)
    for k, (name, t, col, lab, key) in enumerate(rows):
        y = 30 + k * 140
        f.tex(x0, y, rf"\text{{{name}}}", "start", INK, 30, 360)
        def bar(y=y, t=t, col=col, lab=lab):
            f.rect(x0, y + 28, t * scale, 58, col, INK, 3, 5)
            tx = lab.replace(" h", "")
            f.tex(x0 + t * scale + 12 if t < 20 else x0 + t * scale - 12, y + 57, rf"{tx}\,\text{{h}}",
                  "start" if t < 20 else "end", INK, 34, 120)
        step(f, key, bar)
    return crop(f.svg(), 0, -6, 600, 480)


def _fuse(f, x0, w, vals, label=True):
    """Three phase bars against the dashed 25 A line."""
    base, scale = 230, 4.6
    for k, v in enumerate(vals):
        x = x0 + k * (w + 14)
        f.rect(x, base - v * scale, w, v * scale, HOT_LIGHT if v > 25 else SAND_LIGHT, INK, 3, 4)
        f.tex(x + w / 2, base + 28, rf"\text{{L}}_{k + 1}", "middle", INK, 28)
    f.line(x0 - 16, base - 25 * scale, x0 + 3 * w + 40, base - 25 * scale, INK, 4, "9 7")
    f.tex(x0 + 3 * w + 40, 72, r"25\,\text{A}", "end", INK, 28, 110)


def _opt2(i, vals, text1, text2):
    f = Fig(f"kal-fopt{i}", 340, f"Vaiheiden virrat palkkeina pääsulakkeen 25 ampeerin rajaan verrattuna: {text1} {text2}.", width=300, size=28)
    _fuse(f, 46, 56, vals)
    f.tex(150, 300, rf"\text{{{text1}}}", "middle", INK, 28, 290)
    f.tex(150, 336, rf"\text{{{text2}}}", "middle", INK, 28, 290)
    return crop(f.svg(), 0, 20, 300, 340)


def f_a(): return _opt2("a", (19, 16, 16), "ei mitään: oma", "ryhmä kullakin")
def f_b(): return _opt2("b", (37.7, 29, 29), "kaikki kolme", "yli rajan")
def f_c(): return _opt2("c", (33, 22, 22), "vain", "L1 yli")
def f_d(): return _opt2("d", (21, 21, 21), "tasan jaettuna", "alle rajan")


def _bat(f, x, y, w, h, lo, hi):
    f.rect(x, y, w, h, WHITE, INK, 4, 14)
    f.rect(x + w, y + h * 0.3, 18, h * 0.4, METAL_EDGE, INK, 3, 4)
    f.rect(x + 8, y + 8, (w - 16) * lo, h - 16, ALUMINIUM, None, 0, 6)
    f.rect(x + 8 + (w - 16) * lo, y + 8, (w - 16) * (hi - lo), h - 16, GOOD_LIGHT, GOOD, 3, 4)


def battery():
    f = Fig("kal-bat", 330, "Akku, jonka energia on 64 kilowattituntia: varaustaso nousee 20 prosentista 80 prosenttiin.", size=36)
    f.tex(300, 30, r"64\,\text{kWh}", "middle", INK, 44, 260)
    _bat(f, 30, 70, 510, 160, 0.2, 0.8)
    x = lambda p: 38 + 494 * p
    for p, lab in ((0.2, r"20\,\%"), (0.8, r"80\,\%")):
        f.line(x(p), 232, x(p), 262, INK, 3)
        f.tex(x(p), 288, lab, "middle", INK, 40, 120)
    return crop(f.svg(), 0, -6, 600, 330)


def reel():
    f = Fig("kal-reel", 440, "Kelattu jatkojohto ja löystynyt liitos vanhassa pistorasiassa: kumpikin kuumenee.", size=34)
    cx, cy = 165, 200
    f.circle(cx, cy, 130, "#3f4a57", INK, 3)
    for r in (112, 96, 80, 64):
        f.circle(cx, cy, r, "none", HEAT, 9)
    f.circle(cx, cy, 44, ALUMINIUM, INK, 3); f.circle(cx, cy, 10, INK)
    f.path(f"M{cx + 118},{cy + 40} C360,300 330,360 430,330", "none", HEAT, 10, 'stroke-linecap="round"')
    f.rect(430, 250, 140, 160, WHITE, INK, 3.5, 16)
    f.circle(500, 330, 48, ALUMINIUM, INK, 3)
    f.circle(482, 330, 8, INK); f.circle(518, 330, 8, INK)
    f.circle(455, 330, 15, HOT, HEAT, 5)
    f.tex(cx, 390, r"25\,\text{m kelalla}", "middle", INK, 34, 320)
    f.tex(500, 205, r"\text{liitos}", "middle", INK, 34, 160)
    return crop(f.svg(), 20, 55, 570, 370)


def _sq(f, x, y, side):
    f.rect(x, y, side, side, HEAT_LIGHT, INK, 3)


def _popt(i, boxes, text):
    f = Fig(f"kal-popt{i}", 300, f"Lämpenemisteho: {text}.", width=300, size=28)
    cols = 2 if boxes > 1 else 1
    rows = (boxes + cols - 1) // cols
    side = 50
    x0 = 150 - (cols * side) / 2; y0 = 135 - (rows * side) / 2
    for k in range(boxes):
        _sq(f, x0 + (k % cols) * side, y0 + (k // cols) * side, side)
    f.tex(150, 270, rf"\text{{{text}}}", "middle", INK, 36, 290)
    return f.svg()


def p_a(): return _popt("a", 1, "sama")
def p_b(): return _popt("b", 2, "2-kertainen")
def p_c(): return _popt("c", 4, "4-kertainen")
def p_d(): return _popt("d", 8, "8-kertainen")


def fuse():
    f = Fig("kal-fuse", 420, "Sulake suojaa johtoa: liian suuri sulake päästää johtoon virran, joka kuumentaa johtoa ja eristettä.", size=34)
    f.rect(60, 150, 90, 170, WHITE, INK, 4, 14)
    f.rect(60, 150, 90, 30, METAL_EDGE, INK, 2.5, 4); f.rect(60, 290, 90, 30, METAL_EDGE, INK, 2.5, 4)
    f.tex(105, 236, "?", "middle", INK, 70, 60)
    f.tex(105, 355, r"\text{sulake}", "middle", INK, 36, 180)
    f.line(105, 150, 105, 110, COPPER, 12)
    f.path("M105,110 Q105,80 150,80 H560", "none", HOT_LIGHT, 40, 'stroke-linecap="round"')
    f.path("M105,110 Q105,80 150,80 H560", "none", COPPER, 14, 'stroke-linecap="round"')
    for x in (250, 340, 430):
        f.path(f"M{x},45 q-18,-18 0,-34 q16,-14 0,-30", "none", HEAT, 6, 'stroke-linecap="round"')
    f.tex(390, 160, r"\text{johto kuumenee}", "middle", INK, 36, 330)
    f.rect(225, 220, 375, 150, COLD_LIGHT, INK, 3, 16)
    f.tex(412, 268, r"\text{oma ryhmä}", "middle", INK, 34, 360)
    f.tex(412, 322, r"\text{tai vuorottelu}", "middle", INK, 34, 360)
    return crop(f.svg(), 25, -30, 590, 420)


def curve():
    """The page's charging curve with the label of 99 % moved off the line."""
    spec = importlib.util.spec_from_file_location("fy616_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.curve()
    m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*99\\,)', svg)
    assert m
    return svg[:m.start()] + f'<foreignObject x="{float(m[1]) + 66:g}" y="{float(m[2]) - 36:g}"' + svg[m.end():]

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    '1 vaihe': '1 phase',
    '1,7 kertaa': '1.7 times',
    '2-kertainen': '2 times',
    '3 kertaa': '3 times',
    '3 vaihetta': '3 phases',
    '4-kertainen': '4 times',
    '8-kertainen': '8 times',
    'Akku, jonka energia on 64 kilowattituntia: varaustaso nousee 20 prosentista 80 prosenttiin.': 'A battery with an energy of 64 kilowatt-hours: the charge level rises from 20 percent to 80 percent.',
    'Energiavirta: verkosta otettu energia kulkee latausasemaan ja akkuun. Osa muuttuu laturin, johtojen ja akun sisäenergiaksi, joka siirtyy lämpönä ympäristöön.': 'Energy flow: the energy taken from the grid goes into the charging station and the battery. Part of it becomes internal energy of the charger, the cables and the battery, which is transferred as heat to the surroundings.',
    'Kaavakuva, ei mittakaavassa: sähkökeskus, jossa pääsulakkeet 3 kertaa 25 ampeeria ja kolme ryhmää: kiuas, pistorasiat ja latausaseman oma ryhmä, jossa on 30 milliampeerin vikavirtasuoja.': "Diagram, not to scale: a distribution board with main fuses of 3 times 25 amperes and three circuits: sauna heater, sockets and the charging station's own circuit, which has a 30-milliampere residual current device.",
    'Kelattu jatkojohto ja löystynyt liitos vanhassa pistorasiassa: kumpikin kuumenee.': 'A coiled extension cord and a loose joint in an old socket: both get hot.',
    'Kolme vaihejohdinta L1, L2, L3 ja nollajohdin N sähkökeskuksesta latausasemalle. Jokaisen vaiheen ja nollan välillä on 230 volttia.': 'Three phase conductors L1, L2, L3 and the neutral conductor N from the distribution board to the charging station. There are 230 volts between each phase and the neutral.',
    'L1 yli': 'over',
    'Latausajat palkkeina, kolmivaiheinen 1,7 kertaa nopeammin.': 'Charging times as bars, three-phase 1.7 times faster.',
    'Latausajat palkkeina, kolmivaiheinen 3 kertaa nopeammin.': 'Charging times as bars, three-phase 3 times faster.',
    'Latausajat palkkeina, kolmivaiheinen hitaammin .': 'Charging times as bars, three-phase slower .',
    'Latausajat palkkeina, kolmivaiheinen yhtä nopeasti.': 'Charging times as bars, three-phase equally fast.',
    'Lämpenemisteho: 2-kertainen.': 'Heating power: 2 times.',
    'Lämpenemisteho: 4-kertainen.': 'Heating power: 4 times.',
    'Lämpenemisteho: 8-kertainen.': 'Heating power: 8 times.',
    'Lämpenemisteho: sama.': 'Heating power: the same.',
    'Pylväskuvaaja: 40 kilowattitunnin lataus kestää pistorasiasta noin 26 tuntia, yksivaiheisella asemalla noin 12 tuntia ja kolmivaiheisella noin 4,0 tuntia. Kymmenen tunnin yöraja on katkoviiva.': 'Bar chart: charging 40 kilowatt-hours takes about 26 hours from a socket, about 12 hours with a single-phase station and about 4.0 hours with a three-phase one. The ten-hour night limit is a dashed line.',
    'Sulake suojaa johtoa: liian suuri sulake päästää johtoon virran, joka kuumentaa johtoa ja eristettä.': 'A fuse protects the cable: too large a fuse lets into the cable a current that heats the conductor and the insulation.',
    'Talvi-ilta: punainen omakotitalo, seinällä latausasema, josta kaapeli kulkee sähköautoon.': 'Winter evening: a red detached house with a charging station on the wall, from which a cable runs to an electric car.',
    'Vaiheiden virrat palkkeina pääsulakkeen 25 ampeerin rajaan verrattuna: ei mitään: oma ryhmä kullakin.': 'Phase currents as bars compared with the 25-ampere limit of the main fuse: nothing: own circuit for each.',
    'Vaiheiden virrat palkkeina pääsulakkeen 25 ampeerin rajaan verrattuna: kaikki kolme yli rajan.': 'Phase currents as bars compared with the 25-ampere limit of the main fuse: all three over the limit.',
    'Vaiheiden virrat palkkeina pääsulakkeen 25 ampeerin rajaan verrattuna: tasan jaettuna alle rajan.': 'Phase currents as bars compared with the 25-ampere limit of the main fuse: shared evenly, under the limit.',
    'Vaiheiden virrat palkkeina pääsulakkeen 25 ampeerin rajaan verrattuna: vain L1 yli.': 'Phase currents as bars compared with the 25-ampere limit of the main fuse: only L1 over.',
    'akku': 'battery',
    'alle rajan': 'under the limit',
    'asema': 'station',
    'asema, 1 vaihe, 16 A': 'station, 1 phase, 16 A',
    'asema, 3 vaihetta, 16 A': 'station, 3 phases, 16 A',
    'ei mitään: oma': 'nothing: own',
    'hitaammin': 'slower',
    'häviöt: sisäenergiaa,': 'losses: internal energy,',
    'johto kuumenee': 'cable gets hot',
    'kaikki kolme': 'all three',
    'keskus': 'board',
    'liitos': 'joint',
    'lämpönä ympäristöön': 'as heat to surroundings',
    'm kelalla': 'm on reel',
    'nopeammin': 'faster',
    'nopeasti': 'fast',
    'oma ryhmä': 'own circuit',
    'pistorasia, 8 A': 'socket, 8 A',
    'ryhmä kullakin': 'circuit for each',
    'sama': 'same',
    'sulake': 'fuse',
    'tai vuorottelu': 'or taking turns',
    'tasan jaettuna': 'shared evenly',
    'vain': 'only L1',
    'yhtä': 'equally',
    'yli rajan': 'over the limit',
    'yö, 10 h': 'night, 10 h',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "home": home, "flow": flow, "three": three, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c,
           "opt-d": opt_d, "times": times, "f-a": f_a, "f-b": f_b, "f-c": f_c, "f-d": f_d, "battery": battery, "reel": reel,
           "p-a": p_a, "p-b": p_b, "p-c": p_c, "p-d": p_d, "fuse": fuse, "curve": curve}
