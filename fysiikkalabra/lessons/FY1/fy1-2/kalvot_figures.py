"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams and tables
redrawn with large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, GOOD, ALUMINIUM, SAND_LIGHT, SAND, WATER, ICE, RULE_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy12_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration with less empty paper around it."""
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 60 1200 480"', _page().hero(), count=1)


def quantity():
    f = Fig("kal-q", 470, "Kynä viivaimen vieressä: pituus l = 12,0 cm. Suureen arvo on lukuarvo kertaa yksikkö.", size=34)
    f.path("M60,66 L110,44 V88 Z", SAND_LIGHT, INK, 3)
    f.path("M60,66 L78,58 V74 Z", INK)
    f.rect(110, 44, 392, 44, HEAT_LIGHT, INK, 3)
    f.rect(502, 44, 38, 44, ALUMINIUM, INK, 3, 8)
    f.rect(40, 106, 520, 72, SAND_LIGHT, INK, 3, 6)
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
    f.tex(320, 364, r"\text{lukuarvo}", "middle", HEAT, 34, 180)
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
            ("punasolu", r"1\,\mu\text{m} = 10^{-6}\,\text{m}"), ("Maa", r"1\,\text{km} = 10^{3}\,\text{m}"),
            ("planeettojen radat", r"1\,\text{AU} \approx 1{,}5\cdot10^{11}\,\text{m}"), ("tähtien välit", r"\text{valovuosi} \approx 9{,}46\cdot10^{15}\,\text{m}")]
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
