"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams and tables
redrawn with large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, GOOD, ALUMINIUM, SAND_LIGHT, SAND, WATER, ICE, RULE_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy12_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#1f2933"/>'
            f'<rect y="600" width="1200" height="534" fill="#1f2933"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg></svg>')


def quantity():
    f = Fig("kal-q", 470, "Kynä viivaimen vieressä: pituus l = 12,0 cm. Suureen arvo on lukuarvo kertaa yksikkö.", size=34)
    f.path("M60,66 L110,44 V88 Z", SAND_LIGHT, INK, 3)
    f.path("M60,66 L78,58 V74 Z", INK)
    f.rect(110, 44, 392, 44, HEAT_LIGHT, INK, 3)
    f.rect(502, 44, 38, 44, ALUMINIUM, INK, 3, 8)
    f.rect(40, 106, 535, 72, SAND_LIGHT, INK, 3, 6)
    for i in range(121):
        x = 60 + 4 * i
        f.line(x, 106, x, 106 + (28 if i % 10 == 0 else 17 if i % 5 == 0 else 9), INK, 2.5 if i % 10 == 0 else 1.5)
    for c in range(0, 13, 3):
        f.tex(60 + 40 * c, 156, str(c), "middle", INK, 34, 60)
    for x, tex, col, w in ((140, "l", INK, 40), (215, "=", INK, 40), (320, r"12{,}0", HEAT, 130), (450, r"\text{cm}", GOOD, 100)):
        f.tex(x, 270, tex, "middle", col, 50, w)
    for x0, x1, col in ((116, 164, INK), (250, 390, HEAT), (408, 492, GOOD)):
        f.path(f"M{x0},310 v14 H{x1} v-14", stroke=col, w=3)
    f.tex(140, 364, r"\text{suure}", "middle", INK, 34, 150)
    f.tex(320, 410, r"\text{lukuarvo}", "middle", HEAT, 34, 180)
    f.tex(460, 364, r"\text{yksikkö}", "middle", GOOD, 34, 170)
    return f.svg()


def si():
    f = Fig("kal-si", 420, "SI-järjestelmän kolme tällä kurssilla eniten tarvittavaa perussuuretta ja yksikköä: pituus metri, massa kilogramma ja aika sekunti.", size=34)
    f.rect(0, 0, 600, 80, COLD_LIGHT, None, 0, 12)
    for x, t in ((20, "suure"), (205, "symboli"), (480, "yksikkö")):
        f.tex(x, 42, rf"\text{{{t}}}", "start", INK, 30, 120)
    for k, (name, sym, unit) in enumerate((("pituus", "l", r"\text{metri m}"), ("massa", "m", r"\text{kilogramma kg}"), ("aika", "t", r"\text{sekunti s}"))):
        y = 130 + k * 100
        f.line(0, y + 50, 600, y + 50, RULE_LIGHT, 2)
        f.tex(20, y, rf"\text{{{name}}}", "start", INK, 36, 200)
        f.tex(245, y, sym, "middle", INK, 36, 60)
        f.tex(580, y, unit, "end", INK, 36, 250)
    return f.svg()


def prefixes():
    f = Fig("kal-p", 600, "Etuliitteet ovat kymmenpotensseja: tera, giga, mega, kilo, milli, mikro ja nano.", size=34)
    rows = [("tera", r"\text{T}", 12), ("giga", r"\text{G}", 9), ("mega", r"\text{M}", 6), ("kilo", r"\text{k}", 3),
            ("milli", r"\text{m}", -3), ("mikro", r"\text{µ}", -6), ("nano", r"\text{n}", -9)]
    for k, (name, sym, e) in enumerate(rows):
        y = 44 + k * 82
        f.rect(30, y - 34, 540, 68, COLD_LIGHT if e < 0 else HEAT_LIGHT, None, 0, 12)
        f.tex(60, y, rf"\text{{{name}}}", "start", INK, 36, 160)
        f.tex(300, y, sym, "middle", INK, 36, 80)
        f.tex(540, y, rf"10^{{{e}}}", "end", INK, 36, 150)
    return f.svg()


def scales():
    f = Fig("kal-s", 560, "Jokaiselle mittakaavalle oma yksikkö: femtometri, nanometri, mikrometri, kilometri, astronominen yksikkö ja valovuosi.", size=34)
    rows = [("atomiydin", r"1\,\text{fm} = 10^{-15}\,\text{m}"), ("atomi", r"1\,\text{nm} = 10^{-9}\,\text{m}"),
            ("punasolu", r"1\,\text{µm} = 10^{-6}\,\text{m}"), ("Maa", r"1\,\text{km} = 10^{3}\,\text{m}"),
            ("planeettojen radat", r"1\,\text{AU} \approx 1{,}5\cdot10^{11}\,\text{m}"), ("tähtien välit", r"1\,\text{valovuosi} \approx 9{,}46\cdot10^{15}\,\text{m}")]
    for k, (name, unit) in enumerate(rows):
        y = 48 + k * 92
        if k % 2 == 0: f.rect(0, y - 45, 600, 90, ICE, None, 0, 12)
        f.tex(14, y - 14, rf"\text{{{name}}}", "start", MUTED, 30, 320)
        f.tex(14, y + 24, unit, "start", INK, 34, 560)
    return f.svg()


def light():
    f = Fig("kal-l", 420, "Sama etäisyys Auringosta Maahan: 1,496·10 potenssiin 8 km eli 1 AU, ja valo kulkee sen 499 sekunnissa eli 8,32 minuutissa.", size=34)
    f.circle(80, 110, 56, HEAT_LIGHT, HEAT, 4)
    f.circle(520, 110, 24, WATER, INK, 3)
    f.arrow(146, 110, 488, 110, HEAT, 8, 26)
    f.tex(317, 68, r"\text{valo}", "middle", HEAT, 36, 110)
    f.tex(80, 196, r"\text{Aurinko}", "middle", INK, 34, 180)
    f.tex(520, 196, r"\text{Maa}", "middle", INK, 34, 100)
    f.tex(300, 266, r"s = 1{,}496\cdot10^{8}\,\text{km} = 1\,\text{AU}", "middle", INK, 36, 560)
    f.tex(300, 340, r"t = 499\,\text{s} = 8{,}32\,\text{min}", "middle", COLD, 36, 480)
    f.tex(300, 400, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 330)
    return f.svg()


FIGURES = {"title": title, "quantity": quantity, "si": si, "prefixes": prefixes, "scales": scales, "light": light}


# --- figures for slides that had only text (teacher 2026-12-23: at most two slides without a picture per chapter)
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, RULE, IRON, ALUMINIUM, SAND_LIGHT


def _t(f, x, y, s, col=INK, size=34, w=300, anchor="middle"):
    """Plain words as a label."""
    f.tex(x, y, r"\text{%s}" % s, anchor, col, size, w)


def _m(f, x, y, tex, col=INK, size=34, w=300, anchor="middle"):
    f.tex(x, y, tex, anchor, col, size, w)


def _watch(f, x, y, r=50, deg=120):
    import math
    f.circle(x, y, r, WHITE, INK, 4); f.rect(x - 9, y - r - 16, 18, 14, INK, None, 0, 3)
    f.line(x, y, x, y - r + 12, INK, 4)
    f.line(x, y, x + (r - 16) * math.sin(math.radians(deg)), y - (r - 16) * math.cos(math.radians(deg)), HEAT, 4)
    f.circle(x, y, 5, INK)


def _dots(f, y, lo, hi, values, col=COLD, step=None, fmt=None, x0=40, x1=560, r=11):
    """A value axis from lo to hi with one dot per value; X is returned for more marks."""
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.arrow(x0 - 20, y, x1 + 30, y, INK, 4, 16)
    if step:
        v = lo
        while v <= hi + 1e-9:
            f.line(X(v), y - 8, X(v), y + 8, INK, 3)
            _m(f, X(v), y + 40, (fmt or "{:g}").format(v).replace(".", "{,}"), INK, 30, 100)
            v += step
    seen = {}
    for v in values:
        k = seen.get(round(v, 3), 0); seen[round(v, 3)] = k + 1
        f.circle(X(v), y - 2 * r * k - r, r, col, WHITE, 2)
    return X


def _ruler(f, x, y, w, n, h=46, labels=()):
    f.rect(x, y, w, h, SAND_LIGHT, INK, 3, 4)
    for i in range(n + 1):
        xi = x + i * w / n
        f.line(xi, y, xi, y + (h * 0.55 if i % 5 == 0 else h * 0.32), INK, 2)
    for frac, s in labels:
        _m(f, x + frac * w, y + h + 30, s, INK, 30, 200)


def voyager_rulers():
    f = Fig("kal-voyr", 480, "Aurinko, Voyager 2 ja sama matka kolmella viivaimella, joiden jakovälit ovat eripituiset.", size=34)
    f.circle(50, 70, 34, HEAT); f.path("M520,55 h34 v30 h-34 Z", SAND_LIGHT, INK, 3); f.path("M520,58 q-22,12 0,24 Z", WHITE, INK, 3)
    f.line(96, 70, 490, 70, INK, 4, "12 9")
    _t(f, 90, 140, "Aurinko", INK, 30, 160); _t(f, 505, 140, "Voyager 2", INK, 30, 190)
    for k, n in enumerate((4, 10, 40)):
        _ruler(f, 50, 190 + k * 80, 500, n)
    _t(f, 300, 456, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def metre():
    f = Fig("kal-metre", 330, "Viivain, jonka pituus on 2,5 m.", size=34)
    _ruler(f, 30, 110, 540, 25, 60, ((0, "0"), (0.4, "1\\,\\text{m}"), (0.8, "2\\,\\text{m}")))
    f.line(30, 70, 570, 70, HEAT, 5); f.line(30, 56, 30, 84, HEAT, 5); f.line(570, 56, 570, 84, HEAT, 5)
    _m(f, 300, 30, r"2{,}5\,\text{m} = \text{?}\,\text{mm}", HEAT, 38, 480)
    _t(f, 300, 270, "millimetri on metrin tuhannesosa", MUTED, 30, 560)
    return f.svg()


def ladder():
    f = Fig("kal-ladder", 420, "Yksiköiden portaat: kilometri, metri, senttimetri ja millimetri; portaiden välissä kertoimet 1000, 100 ja 10.", size=34)
    for k, (u, s) in enumerate((("km", None), ("m", "1000"), ("cm", "100"), ("mm", "10"))):
        x, y = 20 + k * 145, 40 + k * 95
        f.rect(x, y, 110, 70, COLD_LIGHT, COLD, 3, 10); _m(f, x + 55, y + 36, rf"\text{{{u}}}", INK, 36, 100)
        if s:
            f.arrow(x - 40, y - 40, x + 20, y - 4, INK, 4, 14); _m(f, x + 45, y - 70, rf"\cdot {s}", HEAT, 32, 130)
    if figlib.DECIMAL == ".":   # too long for one line in English
        _t(f, 170, 362, "kerrotaan", HEAT, 30, 320); _t(f, 170, 398, "lukuarvo", HEAT, 30, 320)
    else:
        _t(f, 220, 400, "lukuarvo kerrotaan", HEAT, 30, 400)
    return f.svg()


def square():
    f = Fig("kal-sq", 520, "Neliömetri jaettuna sataan neliödesimetriin: sivulla 10 dm, pinta-alassa 100 dm².", size=34)
    for i in range(10):
        for j in range(10):
            f.rect(80 + i * 40, 20 + j * 40, 40, 40, HEAT_LIGHT if i == 0 and j == 0 else "none", INK, 2, 0)
    _m(f, 280, 456, r"1\,\text{m} = 10\,\text{dm}", INK, 36, 400)
    _m(f, 280, 502, r"1\,\text{m}^2 = 100\,\text{dm}^2", HEAT, 36, 400)
    return f.svg()


def neptune():
    f = Fig("kal-nep", 360, "Aurinko ja Neptunus: etäisyys 30,1 AU. Ei mittakaavassa.", size=34)
    f.circle(70, 160, 52, HEAT_LIGHT, HEAT, 4); f.circle(520, 160, 30, COLD, INK, 3)
    f.line(130, 160, 482, 160, INK, 4, "12 9")
    _m(f, 300, 110, r"30{,}1\,\text{AU}", INK, 38, 260)
    _t(f, 80, 260, "Aurinko", INK, 34, 160); _t(f, 505, 260, "Neptunus", INK, 34, 190)
    _t(f, 300, 330, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def digits():
    f = Fig("kal-dig", 420, "Merkitsevät numerot: luvussa 0,00340 merkitseviä ovat 3, 4 ja viimeinen 0.", size=34)
    for i, ch in enumerate(("0", "{,}", "0", "0", "3", "4", "0")):
        x = 60 + i * 80
        sig = i >= 4
        f.rect(x - 34, 100, 68, 100, GOOD_LIGHT if sig else "none", GOOD if sig else MUTED, 3, 10)
        _m(f, x, 152, ch, INK, 56, 70)
    f.line(346, 240, 574, 240, GOOD, 5)
    _t(f, 460, 290, "merkitsevät", GOOD, 34, 240)
    _t(f, 170, 290, "alkunollat eivät", MUTED, 32, 300)
    _m(f, 300, 376, r"0{,}00340: \ 3\ \text{merkitsevää}", INK, 36, 520)
    return f.svg()


def moon():
    f = Fig("kal-moon", 340, "Maa ja Kuu: etäisyys noin 384 400 km. Ei mittakaavassa.", size=34)
    f.circle(90, 150, 66, COLD, INK, 3); f.circle(510, 150, 30, ALUMINIUM, INK, 3)
    f.line(165, 150, 470, 150, INK, 4, "12 9")
    _m(f, 320, 100, r"384\,400\,\text{km}", INK, 38, 300)
    _t(f, 90, 260, "Maa", INK, 34, 140); _t(f, 510, 260, "Kuu", INK, 34, 140)
    _t(f, 300, 318, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def cancel():
    f = Fig("kal-cancel", 300, "Yksiköt supistuvat: metriä sekunnissa kertaa sekunti on metri.", size=34)
    f.rect(30, 70, 540, 150, COLD_LIGHT, COLD, 3, 14)
    _m(f, 300, 145, r"\dfrac{\text{m}}{\cancel{\text{s}}} \cdot \cancel{\text{s}} = \text{m}", INK, 56, 500)
    _t(f, 300, 270, "tarkista, että yksikkö on oikea", MUTED, 30, 520)
    return f.svg()


FIGURES.update({"voyager-rulers": voyager_rulers, "metre": metre, "ladder": ladder, "square": square, "neptune": neptune, "digits": digits, "moon": moon, "cancel": cancel})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}
