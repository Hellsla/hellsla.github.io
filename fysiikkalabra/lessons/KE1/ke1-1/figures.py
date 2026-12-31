"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-1` writes them into lesson.md.
The nine hazard pictograms are the public-domain UNECE/GHS files in assets/pics/ke1/ghs-*.svg (sources in photos.json),
drawn into the figures with their own shapes; only the colours are the figure palette's red, ink and white.
Every package, label, value and company in these pictures is invented."""
import pathlib, re
from figlib import (Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, IRON)
import herolib as H

PICS = pathlib.Path(__file__).resolve().parents[3] / "assets" / "pics" / "ke1"
PAGE = "#f6f1e6"


def ghs(f, name, x, y, size):
    """The pictogram `name` (file ghs-<name>.svg) with its top left corner at (x, y)."""
    s = (PICS / f"ghs-{name}.svg").read_text()
    side = float(re.search(r'viewBox="0 0 ([\d.]+)', s).group(1))
    inner = s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]
    inner = re.sub(r"<metadata\b.*?</metadata>|<metadata\b[^>]*/>|<sodipodi:namedview\b.*?(/>|</sodipodi:namedview>)|<defs\b[^>]*/>|<!--.*?-->", "", inner, flags=re.S)
    inner = re.sub(r'\s(?:id|sodipodi:[a-z-]+|inkscape:[a-z-]+)="[^"]*"', "", inner)
    for old, new in (("#ff0000", HOT), ("#f00", HOT), ('"red"', f'"{HOT}"'), ("#ffffff", WHITE), ("#fff", WHITE), ("#000000", INK), ("#000", INK)):
        inner = re.sub(re.escape(old) + r"(?![0-9a-fA-F])", new, inner)
    f.add(f'<g transform="translate({x:g} {y:g}) scale({size / side:.6f})" fill="{INK}">{inner.strip()}</g>')


def label_line(f, x1, y1, x2, y2):
    f.line(x1, y1, x2, y2, MUTED, 2)
    f.circle(x2, y2, 4, MUTED)


def number(f, x, y, k):
    """A numbered or lettered marker."""
    f.circle(x, y, 18, WHITE, INK, 2.5)
    f.tex(x, y, rf"\text{{{k}}}", "middle", w=30)


def words(f, x, y, text, anchor="start", w=200, color=INK, size=None):
    f.tex(x, y, rf"\text{{{text}}}", anchor, color=color, w=w, size=size)


# ---------------------------------------------------------------- drawn things

def bottle(f, x, ybot, w, h, body, cap=INK):
    """An unbranded household bottle standing on ybot."""
    top = ybot - h
    f.rect(x + w * 0.32, top, w * 0.36, h * 0.09, cap, INK, 2.5, 4)
    f.rect(x + w * 0.38, top + h * 0.09, w * 0.24, h * 0.1, body, INK, 2.5)
    f.path(f"M{x + w * 0.38},{top + h * 0.19} Q{x},{top + h * 0.22} {x},{top + h * 0.38} V{ybot - 12} Q{x},{ybot} {x + 12},{ybot} "
           f"H{x + w - 12} Q{x + w},{ybot} {x + w},{ybot - 12} V{top + h * 0.38} Q{x + w},{top + h * 0.22} {x + w * 0.62},{top + h * 0.19} Z", body, INK, 3)


def blank_lines(f, x, y, widths, gap=16, color=MUTED):
    for i, w in enumerate(widths):
        f.line(x, y + i * gap, x + w, y + i * gap, color, 5, cap="round")


def goggles(f, cx, cy, s=1.0):
    f.path(f"M{cx - 92 * s},{cy - 30 * s} Q{cx - 92 * s},{cy - 46 * s} {cx - 70 * s},{cy - 46 * s} H{cx + 70 * s} Q{cx + 92 * s},{cy - 46 * s} {cx + 92 * s},{cy - 30 * s} "
           f"V{cy + 14 * s} Q{cx + 92 * s},{cy + 40 * s} {cx + 60 * s},{cy + 40 * s} H{cx + 30 * s} Q{cx + 14 * s},{cy + 40 * s} {cx},{cy + 14 * s} "
           f"Q{cx - 14 * s},{cy + 40 * s} {cx - 30 * s},{cy + 40 * s} H{cx - 60 * s} Q{cx - 92 * s},{cy + 40 * s} {cx - 92 * s},{cy + 14 * s} Z", COLD_LIGHT, INK, 3.5)
    f.path(f"M{cx - 92 * s},{cy - 12 * s} H{cx - 112 * s} M{cx + 92 * s},{cy - 12 * s} H{cx + 112 * s}", stroke=INK, w=9 * s, extra='stroke-linecap="round"')
    f.path(f"M{cx - 68 * s},{cy - 30 * s} L{cx - 48 * s},{cy - 30 * s}", stroke=WHITE, w=7 * s, extra='stroke-linecap="round"')


def eyeglasses(f, cx, cy, s=1.0):
    for dx in (-44, 44):
        f.circle(cx + dx * s, cy, 32 * s, GLASS, INK, 3)
    f.path(f"M{cx - 12 * s},{cy - 6 * s} Q{cx},{cy - 18 * s} {cx + 12 * s},{cy - 6 * s} M{cx - 76 * s},{cy - 6 * s} L{cx - 98 * s},{cy - 26 * s} M{cx + 76 * s},{cy - 6 * s} L{cx + 98 * s},{cy - 26 * s}", stroke=INK, w=3.5, extra='stroke-linecap="round"')


def dustmask(f, cx, cy, s=1.0):
    f.path(f"M{cx - 56 * s},{cy - 18 * s} Q{cx},{cy - 58 * s} {cx + 56 * s},{cy - 18 * s} L{cx + 42 * s},{cy + 30 * s} Q{cx},{cy + 52 * s} {cx - 42 * s},{cy + 30 * s} Z", WHITE, INK, 3)
    f.path(f"M{cx - 56 * s},{cy - 18 * s} Q{cx - 100 * s},{cy} {cx - 42 * s},{cy + 30 * s} M{cx + 56 * s},{cy - 18 * s} Q{cx + 100 * s},{cy} {cx + 42 * s},{cy + 30 * s}", stroke=MUTED, w=3)


def apron(f, cx, top, s=1.0):
    f.path(f"M{cx - 26 * s},{top} Q{cx},{top + 24 * s} {cx + 26 * s},{top} L{cx + 34 * s},{top + 40 * s} Q{cx + 58 * s},{top + 48 * s} {cx + 56 * s},{top + 62 * s} L{cx + 50 * s},{top + 150 * s} "
           f"H{cx - 50 * s} L{cx - 56 * s},{top + 62 * s} Q{cx - 58 * s},{top + 48 * s} {cx - 34 * s},{top + 40 * s} Z", COLD, INK, 3)
    f.rect(cx - 24 * s, top + 90 * s, 48 * s, 30 * s, COLD_LIGHT, INK, 2.5, 4)


def glove(f, cx, cy, s=1.0, fill="#a9d1f0"):
    f.path(f"M{cx - 30 * s},{cy + 70 * s} V{cy + 20 * s} L{cx - 56 * s},{cy - 8 * s} Q{cx - 62 * s},{cy - 26 * s} {cx - 44 * s},{cy - 22 * s} L{cx - 30 * s},{cy - 6 * s} "
           f"V{cy - 58 * s} Q{cx - 24 * s},{cy - 72 * s} {cx - 16 * s},{cy - 58 * s} V{cy - 20 * s} V{cy - 70 * s} Q{cx - 8 * s},{cy - 84 * s} {cx} ,{cy - 70 * s} V{cy - 20 * s} "
           f"V{cy - 66 * s} Q{cx + 8 * s},{cy - 80 * s} {cx + 16 * s},{cy - 66 * s} V{cy - 18 * s} V{cy - 50 * s} Q{cx + 24 * s},{cy - 62 * s} {cx + 32 * s},{cy - 50 * s} "
           f"V{cy + 20 * s} Q{cx + 30 * s},{cy + 40 * s} {cx + 26 * s},{cy + 70 * s} Z", fill, INK, 3)


def labcoat(f, cx, top, s=1.0):
    f.path(f"M{cx - 30 * s},{top} L{cx},{top + 26 * s} L{cx + 30 * s},{top} L{cx + 62 * s},{top + 16 * s} L{cx + 92 * s},{top + 100 * s} L{cx + 66 * s},{top + 112 * s} L{cx + 50 * s},{top + 68 * s} "
           f"L{cx + 56 * s},{top + 170 * s} H{cx - 56 * s} L{cx - 50 * s},{top + 68 * s} L{cx - 66 * s},{top + 112 * s} L{cx - 92 * s},{top + 100 * s} L{cx - 62 * s},{top + 16 * s} Z", WHITE, INK, 3)
    f.line(cx, top + 26 * s, cx, top + 170 * s, INK, 2)
    for y in (70, 100, 130):
        f.circle(cx + 10 * s, top + y * s, 4 * s, MUTED)


def window_open(f, x, y, w, h):
    """A window open to fresh air (ventilation)."""
    f.rect(x, y, w, h, "#d0e6fb", INK, 3, 4)
    f.path(f"M{x + w / 2},{y} L{x + w * 0.9},{y + 12} V{y + h - 12} L{x + w / 2},{y + h}", GLASS, INK, 3)
    for dy, tip in ((0.25, -14), (0.55, 0), (0.85, 14)):
        yy = y + h * dy
        f.arrow(x - 40, yy, x + w * 0.47, yy + tip, MUTED, 5, 16)


# ---------------------------------------------------------------- lesson figures

def hero():
    f = Fig("ke11-hero", 600, "Kuvitus: kodin keittiössä hyllyllä on kolme pakkausta, joissa ei ole tuotemerkkiä. Suurennuslasin läpi näkyy yhden pullon etiketti, jossa on punareunainen neliön muotoinen varoitusmerkki.", width=1200, hero=True)
    f.rect(0, 0, 1200, 600, PAGE)
    for x in range(40, 1200, 160):
        f.line(x, 40, x, 390, "#e3dccb", 3)
    for y in (130, 260):
        f.line(0, y, 1200, y, "#e3dccb", 3)
    f.rect(0, 410, 1200, 40, SAND, INK, 3)
    f.rect(0, 450, 1200, 150, SAND_LIGHT)
    for x in (100, 420, 740):
        f.rect(x, 478, 280, 122, SAND_DARK, INK, 3, 6)
        f.circle(x + 140, 500, 9, ALUMINIUM, INK, 3)
    bottle(f, 250, 410, 140, 300, "#a9d1f0", "#2f74b5")
    f.rect(268, 280, 104, 90, WHITE, INK, 3, 6)
    blank_lines(f, 284, 300, (70, 54, 62), 20)
    bottle(f, 830, 410, 120, 240, "#e9c98a", "#a97a35")
    f.rect(846, 300, 88, 76, WHITE, INK, 3, 6)
    blank_lines(f, 860, 320, (60, 46, 52), 18)
    # a jar of salt
    f.rect(1000, 270, 130, 140, GLASS, INK, 3, 14)
    f.rect(1004, 320, 122, 86, WHITE, None, 0, 8)
    f.rect(1012, 248, 106, 24, ALUMINIUM, INK, 3, 6)
    # tap and sink
    f.path("M80,410 V300 Q80,260 130,260 H160 Q180,262 180,292", stroke=METAL_EDGE, w=18, extra='stroke-linecap="round"')
    f.path("M180,315 q-12,18 0,26 q12,-8 0,-26 Z", WATER)
    bottle(f, 520, 410, 150, 320, WHITE, "#c92a2a")
    # magnifying glass over the middle bottle
    f.line(704, 372, 800, 470, INK, 30, cap="round")
    f.line(704, 372, 800, 470, "#8a96a3", 16, cap="round")
    f.circle(630, 290, 110, WHITE, INK, 10)
    ghs(f, "acid", 575, 196, 110)
    blank_lines(f, 572, 334, (116,), 20, INK)
    blank_lines(f, 590, 358, (80,), 20)
    f.path("M548,250 Q566,205 608,192", stroke="#d0e6fb", w=9, extra='stroke-linecap="round"')
    return f.svg()


MARKS = [("explos", "GHS01", ("räjähtävä",)), ("flamme", "GHS02", ("palovaarallinen",)), ("rondflam", "GHS03", ("hapettava",)),
         ("bottle", "GHS04", ("paineen alainen", "kaasu")), ("acid", "GHS05", ("syövyttävä",)), ("skull", "GHS06", ("välittömästi", "myrkyllinen")),
         ("exclam", "GHS07", ("haitallinen/", "ärsyttävä/", "herkistävä")), ("silhouette", "GHS08", ("vakava", "terveysvaara")), ("pollu", "GHS09", ("ympäristövaara",))]


def merkit():
    f = Fig("ke11-merkit", 744, "Yhdeksän varoitusmerkkiä kolmessa rivissä. Jokainen on punareunainen, kärjellään seisova neliö, jonka sisällä on musta kuva: GHS01 räjähtävä (kuvana räjähtävä pommi), GHS02 palovaarallinen (liekki), GHS03 hapettava (liekki ympyrän päällä), GHS04 paineen alainen kaasu (kaasupullo), GHS05 syövyttävä (neste syövyttää kättä ja pintaa), GHS06 välittömästi myrkyllinen (pääkallo ja luut), GHS07 haitallinen/ärsyttävä/herkistävä (huutomerkki), GHS08 vakava terveysvaara (ihmishahmo) ja GHS09 ympäristövaara (puu ja kala).")
    for i, (name, code, lines) in enumerate(MARKS):
        cx, y = 100 + 200 * (i % 3), 16 + 232 * (i // 3)
        ghs(f, name, cx - 62, y, 124)
        f.tex(cx, y + 144, rf"\text{{{code}}}", "middle", color=MUTED, w=110)
        for k, line in enumerate(lines):
            words(f, cx, y + 174 + 28 * k, line, "middle", 198)
    return f.svg()


def etiketti_draw(f, x, y, w, h):
    f.rect(x, y, w, h, WHITE, INK, 3, 14)


def etiketti():
    f = Fig("ke11-etiketti", 586, "Keksitty viemärinavaajan etiketti, jonka osat on nimetty viivoilla: tuotteen nimi, vaarallinen aine ja sen pitoisuus, varoitusmerkki, huomiosana Vaara, vaaralauseke Voimakkaasti ihoa syövyttävää ja silmiä vaurioittavaa sekä turvalauseke Käytä suojakäsineitä/suojavaatetusta/silmiensuojainta/kasvonsuojainta.")
    etiketti_draw(f, 20, 20, 340, 546)
    words(f, 190, 56, "Putkenavaaja", "middle", 260)
    f.line(44, 84, 336, 84, RULE, 2)
    words(f, 190, 110, "sisältää natriumhydroksidia", "middle", 320)
    f.tex(190, 142, r"20\,\%", "middle", w=90)
    ghs(f, "acid", 135, 164, 110)
    words(f, 190, 302, "VAARA", "middle", 120)
    for y, text in ((344, "Voimakkaasti ihoa"), (374, "syövyttävää ja silmiä"), (404, "vaurioittavaa."),
                    (448, "Käytä suojakäsineitä/"), (478, "suojavaatetusta/"), (508, "silmiensuojainta/"), (538, "kasvonsuojainta.")):
        words(f, 190, y - 4, text, "middle", 320)
    for y, lines, x2 in ((56, ("nimi",), 280), (142, ("aine ja", "pitoisuus"), 232), (218, ("varoitus-", "merkki"), 252),
                         (302, ("huomiosana",), 250), (370, ("vaaralauseke",), 340), (489, ("turvalauseke",), 320)):
        label_line(f, 396, y, x2, y)
        for k, line in enumerate(lines):
            words(f, 404, y + 28 * (k - (len(lines) - 1) / 2), line, "start", 190)
    return f.svg()


def suojat():
    f = Fig("ke11-suojat", 460, "Suojavarusteita: suojalasit, jotka peittävät silmät myös sivuilta, suojakäsine, laboratoriotakki ja avoin ikkuna, josta ilma vaihtuu.")
    goggles(f, 155, 90, 1.0)
    words(f, 155, 176, "suojalasit", "middle", 200)
    glove(f, 450, 90, 1.0)
    words(f, 450, 192, "suojakäsine", "middle", 200)
    labcoat(f, 155, 232, 0.95)
    words(f, 155, 430, "laboratoriotakki", "middle", 240)
    window_open(f, 400, 240, 160, 150)
    words(f, 450, 430, "ilmanvaihto", "middle", 200)
    return f.svg()


def annos():
    f = Fig("ke11-annos", 390, "Ihmisen massa jaettuna kuuteen osaan, joista jokainen on 10 kilogrammaa. Keksityn aineen ADI-arvo on 5 milligrammaa kehon massakiloa kohti, joten jokaista 10 kilogramman osaa kohti voi saada 50 milligrammaa vuorokaudessa. Kuudesta osasta tulee yhteensä 300 milligrammaa.")
    f.tex(300, 24, r"\text{keksitty aine: ADI} = 5\,\text{mg/kg}", "middle", w=420)
    for i in range(6):
        x = 24 + 94 * i
        f.rect(x, 60, 82, 92, "#d0e6fb", INK, 3, 8)
        f.tex(x + 41, 106, r"10\,\text{kg}", "middle", w=80)
        f.arrow(x + 41, 158, x + 41, 196, HOT, 4, 14)
        f.circle(x + 41, 222, 22, SAND, GRAIN, 3)
        f.tex(x + 41, 264, r"50\,\text{mg}", "middle", w=90)
    f.path("M24,292 v14 H576 v-14", stroke=INK, w=2.5)
    f.tex(300, 336, r"60\,\text{kg}", "middle", w=120)
    f.tex(300, 368, r"\text{yhteensä enintään } 300\,\text{mg vuorokaudessa}", "middle", w=560)
    return f.svg()


def ld50():
    f = Fig("ke11-ld50", 300, "LD50-asteikko nollasta 5000 milligrammaan kilogrammaa kohti. Vasemmassa päässä aineet ovat akuutisti myrkyllisempiä, oikeassa päässä vähemmän myrkyllisiä. Asteikolle on merkitty keksityt aineet X kohdassa 500 ja Y kohdassa 4000.")
    X = lambda v: 40 + v * 0.1
    f.line(40, 170, 556, 170, INK, 3)
    f.path("M572,170 L554,161 V179 Z", INK)
    for v in range(0, 5001, 1000):
        f.line(X(v), 163, X(v), 177, INK, 2.5)
        f.tex(X(v), 202, str(v), "middle", w=80)
    words(f, 576, 246, "LD50 (mg/kg)", "end", 220)
    for v, name in ((500, "X"), (4000, "Y")):
        f.circle(X(v), 140, 20, SAND, GRAIN, 3)
        f.tex(X(v), 140, rf"\text{{{name}}}", "middle", w=30)
    f.arrow(290, 56, 40, 56, HOT, 5, 18)
    words(f, 40, 30, "akuutisti myrkyllisempi", "start", 300)
    f.arrow(310, 100, 560, 100, GOOD, 5, 18)
    words(f, 560, 76, "vähemmän myrkyllinen", "end", 300)
    return f.svg()


def lahteet():
    f = Fig("ke11-lahteet", 440, "Piirretty verkkosivu, josta on merkitty neljä asiaa, jotka kannattaa tarkistaa ennen kuin luottaa tietoon: julkaisija, päiväys, käytetyt lähteet ja sivun tarkoitus, esimerkiksi myyminen.")
    f.rect(20, 20, 340, 400, WHITE, INK, 3, 12)
    f.rect(20, 20, 340, 46, ALUMINIUM, INK, 3, 12)
    for i in range(3):
        f.circle(46 + 22 * i, 43, 7, WHITE, INK, 2)
    f.rect(44, 90, 46, 46, COLD, INK, 2.5, 8)
    blank_lines(f, 106, 104, (150, 100), 22, INK)
    blank_lines(f, 44, 160, (90,), 20)
    blank_lines(f, 44, 196, (280, 260, 290, 220), 22)
    f.rect(44, 292, 120, 48, HOT, INK, 2.5, 10)
    words(f, 104, 316, "Osta", "middle", 100, WHITE)
    blank_lines(f, 44, 368, (200, 160), 22, WATER)
    for y, x2, text in ((112, 262, "julkaisija"), (160, 136, "päiväys"), (316, 166, "tarkoitus"), (379, 246, "lähteet")):
        label_line(f, 400, y, x2, y)
        words(f, 410, y, text, "start", 180)
    return f.svg()


# ---------------------------------------------------------------- task figures

def t_liekki():
    f = Fig("ke11-t-liekki", 260, "Punareunainen, kärjellään seisova neliö, jonka sisällä on musta liekki.")
    ghs(f, "flamme", 180, 10, 240)
    return f.svg()


def t_suojaimet():
    f = Fig("ke11-t-suojaimet", 400, "Neljä välinettä numeroituina: 1 hengityksensuojain, joka peittää suun ja nenän, 2 tiiviit, myös sivuilta suojaavat lasit, 3 tavalliset silmälasit ja 4 esiliina.")
    dustmask(f, 160, 105, 1.2)
    goggles(f, 450, 100, 1.0)
    eyeglasses(f, 160, 300, 1.2)
    apron(f, 450, 228, 1.0)
    for x, y, k in ((40, 40, "1"), (320, 40, "2"), (40, 240, "3"), (320, 240, "4")):
        number(f, x, y, k)
    return f.svg()


def t_etiketti():
    f = Fig("ke11-t-etiketti", 520, "Keksityn puhdistusaineen etiketti, jossa viisi aluetta on numeroitu 1–5: 1 tuotteen nimi, 2 aineen nimi ja pitoisuus, 3 varoitusmerkki ja sana Varoitus, 4 lause Ärsyttää voimakkaasti silmiä, 5 lause Käytä suojakäsineitä/suojavaatetusta/silmiensuojainta/kasvonsuojainta.")
    etiketti_draw(f, 90, 14, 480, 492)
    words(f, 330, 52, "Kirkas-pesu", "middle", 300, size=28)
    f.line(120, 82, 540, 82, RULE, 2)
    words(f, 330, 110, r"sisältää sitruunahappoa 15 \%", "middle", 420, size=28)
    f.line(120, 138, 540, 138, RULE, 2)
    ghs(f, "exclam", 190, 156, 120)
    words(f, 420, 216, "Varoitus", "middle", 150, size=28)
    f.line(120, 296, 540, 296, RULE, 2)
    words(f, 330, 330, "Ärsyttää voimakkaasti silmiä.", "middle", 420, size=28)
    f.line(120, 366, 540, 366, RULE, 2)
    for y, text in ((402, "Käytä suojakäsineitä/suojavaatetusta/"), (444, "silmiensuojainta/kasvonsuojainta.")):
        words(f, 330, y, text, "middle", 460, size=26)
    for y, k in ((52, "1"), (110, "2"), (216, "3"), (330, "4"), (423, "5")):
        number(f, 50, y, k)
        f.line(70, y, 96, y, MUTED, 2, "6 5")
    return f.svg()


def t_kaksi():
    f = Fig("ke11-t-kaksi", 380, "Kahden keksityn puhdistusaineen etiketit vierekkäin. Aineen A etiketissä on huutomerkki ja sana Varoitus. Aineen B etiketissä on syövyttävyyden merkki ja sana Vaara.")
    for x, name, mark, signal in ((20, "A", "exclam", "Varoitus"), (320, "B", "acid", "Vaara")):
        etiketti_draw(f, x, 20, 260, 340)
        words(f, x + 130, 58, f"Aine {name}", "middle", 220, size=30)
        f.line(x + 24, 88, x + 236, 88, RULE, 2)
        ghs(f, mark, x + 55, 108, 150)
        words(f, x + 130, 292, signal, "middle", 180, size=30)
        blank_lines(f, x + 60, 324, (140,), 20)
    return f.svg()


def t_roiske():
    f = Fig("ke11-t-roiske", 620, "Keksityn puhdistusaineen etiketti, jossa on syövyttävyyden merkki, sana Vaara ja kaksi turvalauseketta. Jos kemikaalia joutuu silmiin: Huuhdo huolellisesti vedellä usean minuutin ajan. Poista piilolinssit, jos sen voi tehdä helposti. Jatka huuhtomista. Jos kemikaalia joutuu iholle (tai hiuksiin): Riisu saastunut vaatetus välittömästi. Huuhdo/suihkuta iho vedellä.")
    etiketti_draw(f, 20, 14, 560, 592)
    words(f, 300, 52, "Uunipesu", "middle", 300, size=30)
    ghs(f, "acid", 110, 82, 130)
    words(f, 390, 147, "Vaara", "middle", 180, size=30)
    f.line(50, 228, 550, 228, RULE, 2)
    for y, text in ((258, "JOS KEMIKAALIA JOUTUU SILMIIN:"), (292, "Huuhdo huolellisesti vedellä usean"), (326, "minuutin ajan. Poista piilolinssit,"),
                    (360, "jos sen voi tehdä helposti."), (394, "Jatka huuhtomista."),
                    (448, "JOS KEMIKAALIA JOUTUU IHOLLE"), (482, "(tai hiuksiin): Riisu saastunut"), (516, "vaatetus välittömästi."),
                    (550, "Huuhdo/suihkuta iho vedellä.")):
        words(f, 300, y, text, "middle", 540, size=26)
    return f.svg()


def t_mainos():
    f = Fig("ke11-t-mainos", 430, "Keksitty mainos. Isolla lukee Luonnollinen puhdistusaine, 100 % turvallinen. Kuvassa on myös pullo, jonka etiketissä on huutomerkki, ja alareunassa lukee pienellä Ärsyttää silmiä ja Myyjä: Vihreä koti.")
    f.rect(20, 20, 560, 390, "#d0e6fb", INK, 3, 16)
    words(f, 220, 72, "LUONNOLLINEN", "middle", 320)
    words(f, 220, 108, "puhdistusaine!", "middle", 320)
    f.rect(52, 140, 336, 56, WHITE, HOT, 3, 10)
    words(f, 220, 168, r"100 \% turvallinen", "middle", 320)
    bottle(f, 420, 340, 130, 290, WHITE, GOOD)
    ghs(f, "exclam", 445, 186, 80)
    blank_lines(f, 450, 296, (70, 54), 18)
    words(f, 220, 260, "Valmistettu sitruunasta.", "middle", 340)
    words(f, 220, 380, "Ärsyttää silmiä. Myyjä: Vihreä koti", "middle", 400, INK)
    return f.svg()


def t_pylvaat():
    f = Fig("ke11-t-pylvaat", 420, "Pylväskaavio neljän keksityn aineen LD50-arvoista rotalle suun kautta annettuna, milligrammaa kilogrammaa kohti. Aine P 500, aine Q 2500, aine R 4000 ja aine S 1500.")
    y0, k = 340, 0.06
    for v in range(0, 5001, 1000):
        y = y0 - v * k
        f.line(100, y, 560, y, "#e3dccb", 2)
        f.line(94, y, 100, y, INK, 2)
        f.tex(86, y, str(v), "end", w=70)
    f.line(100, y0, 100, 26, INK, 2.5)
    f.path("M100,14 L92,32 H108 Z", INK)
    f.line(100, y0, 560, y0, INK, 2.5)
    words(f, 120, 22, "LD50 (mg/kg)", "start", 220)
    for i, (name, v) in enumerate((("P", 500), ("Q", 2500), ("R", 4000), ("S", 1500))):
        x = 130 + 108 * i
        f.rect(x, y0 - v * k, 72, v * k, WATER, INK, 2.5)
        words(f, x + 36, 372, name, "middle", 40)
    words(f, 330, 404, "aine", "middle", 100)
    return f.svg()


def t_kortit():
    f = Fig("ke11-t-kortit", 500, "Lajittelukortit. Ylärivissä kolme varoitusmerkkiä numeroituina: 1 liekki, 2 syövyttävyyden merkki ja 3 ympäristön merkki. Alarivissä kolme suojauskorttia kirjaimin: A pullosta kaadetaan nestettä viemäriin, ja kuvan päällä on rasti, B suojalasit ja suojakäsine, C palava tulitikku, jonka päällä on rasti.")
    for i, mark in enumerate(("flamme", "acid", "pollu")):
        x = 16 + 196 * i
        f.rect(x, 16, 176, 190, "none", INK, 3, 14)
        ghs(f, mark, x + 23, 58, 130)
        number(f, x + 28, 44, str(i + 1))
    for i in range(3):
        x = 16 + 196 * i
        f.rect(x, 250, 176, 230, "none", INK, 3, 14)
        number(f, x + 28, 278, "ABC"[i])
    # A: a bottle pouring liquid into a floor drain
    f.add('<g transform="rotate(125 86 345)">')
    bottle(f, 62, 385, 48, 90, "#e9c98a", "#a97a35")
    f.add('</g>')
    f.path("M121,373 Q134,388 132,436", stroke=WATER, w=9, extra='stroke-linecap="round"')
    f.path("M82,444 a50,18 0 1,0 100,0 a50,18 0 1,0 -100,0 Z", ALUMINIUM, INK, 3)
    for dx in (-24, 0, 24):
        f.line(132 + dx, 434, 132 + dx, 454, INK, 5, cap="round")
    f.path("M44,310 L164,462 M164,310 L44,462", stroke=HOT, w=8, extra='stroke-linecap="round"')
    # B: goggles and a glove
    goggles(f, 300, 336, 0.6)
    glove(f, 300, 420, 0.6)
    # C: a burning match
    f.line(468, 440, 520, 372, "#a97a35", 12, cap="round")
    f.path("M522,374 C494,360 506,332 524,306 C528,330 552,344 540,366 C536,374 530,378 522,374 Z", HEAT, INK, 2.5)
    f.path("M436,330 L556,450 M556,330 L436,450", stroke=HOT, w=10, extra='stroke-linecap="round"')
    return f.svg()


FIGURES = {"hero": hero, "merkit": merkit, "etiketti": etiketti, "suojat": suojat, "annos": annos, "ld50": ld50, "lahteet": lahteet,
           "t-liekki": t_liekki, "t-suojaimet": t_suojaimet, "t-etiketti": t_etiketti, "t-kaksi": t_kaksi, "t-roiske": t_roiske,
           "t-mainos": t_mainos, "t-pylvaat": t_pylvaat, "t-kortit": t_kortit}
