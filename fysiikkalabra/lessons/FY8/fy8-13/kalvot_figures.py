"""Figures only the lesson slides of fy8-13 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: gamma and dose rate orange, alpha dark red, tissue light red, lead iron grey. Schematic, not to scale."""
import pathlib, importlib.util, math, re
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, HEAT, HOT, HOT_LIGHT, IRON, METAL_EDGE, ALUMINIUM,
                    COLD, COLD_LIGHT, SAND, SAND_LIGHT, GRAIN, PAPER, fi, n)

_spec = importlib.util.spec_from_file_location("fy813_kal_answers", pathlib.Path(__file__).with_name("lesson-answers.py"))
LA = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(LA)


def wave(f, x, y, length, color=HEAT, width=5):
    k = max(2, int(length // 26))
    step = length / k
    d = f"M{n(x)},{n(y)}"
    for i in range(k): d += f" q{n(step / 2)},{-16 if i % 2 == 0 else 16} {n(step)},0"
    f.path(d, "none", color, width)
    f.arrow(x + length, y, x + length + 26, y, color, width, 18)


def _opt(fid, label, text, draw):
    f = Fig(fid, 300, label, size=34)
    f.rect(130, 10, 340, 288, "none", None, 0, 16)
    draw(f)
    lines = text.split("|")
    for i, t in enumerate(lines):
        f.tex(300, (252 if len(lines) == 1 else 232 + 30 * i), r"\text{" + t + "}", "middle", INK, 34, 330)
    return f.svg().replace('viewBox="0 0 600 300"', 'viewBox="130 10 340 288"')


def opt_air():
    def d(f):
        f.path("M215,100 L300,40 L385,100 Z", "#b23a2e", INK, 3)
        f.rect(230, 100, 140, 115, WHITE, INK, 3)
        for x, y in ((262, 130), (318, 122), (340, 165), (280, 180), (255, 160), (312, 196)):
            f.circle(x, y, 7, COLD_LIGHT, INK, 1.5)
    return _opt("kal-optair", "Talo, jonka sisäilmaa kuvaavat pienet ympyrät.", "sisäilma", d)


def opt_xray():
    def d(f):
        f.rect(215, 50, 170, 165, "#17222e", INK, 3, 8)
        f.line(300, 68, 300, 200, "#dfe8f0", 9)
        for k in range(5):
            y = 85 + 22 * k
            f.path(f"M298,{y} q-38,-8 -58,18", "none", "#dfe8f0", 6); f.path(f"M302,{y} q38,-8 58,18", "none", "#dfe8f0", 6)
    return _opt("kal-optx", "Röntgenkuva rintakehästä.", "tutkimukset", d)


def opt_rock():
    def d(f):
        f.rect(175, 90, 250, 40, SAND_LIGHT, INK, 2)
        f.rect(175, 130, 250, 85, ALUMINIUM, INK, 2)
        for k in range(40): f.circle(185 + (k * 67) % 232, 140 + (k * 31) % 68, 3 + k % 3, IRON)
        for x in (225, 300, 375): f.arrow(x, 88, x, 38, HEAT, 5, 17)
    return _opt("kal-optr", "Maaperä ja kallio, josta nousee säteilyä kuvaavia nuolia.", "maaperän|gammasäteily", d)


def opt_space():
    def d(f):
        f.rect(175, 40, 250, 175, "#101a2b", None, 0, 10)
        for x, y in ((188, 60), (212, 118), (252, 52), (268, 96), (330, 122), (342, 50), (392, 92), (410, 58), (405, 140), (200, 155)):
            f.circle(x, y, 2.5, WHITE)
        f.path("M175,190 Q300,140 425,190 L425,215 L175,215 Z", "#2f6fbf", COLD_LIGHT, 3)
        for x in (235, 300, 365): f.arrow(x, 60, x - 14, 145, "#ffa94d", 5, 17)
    return _opt("kal-opts", "Avaruudesta Maata kohti tulevaa säteilyä.", "avaruus", d)


def energy():
    f = Fig("kal-energy", 420, "Kudospala, jonka massa on m, absorboi säteilystä energian E.", size=44)
    f.rect(260, 80, 250, 250, HOT_LIGHT, INK, 4, 30)
    for k in range(9): f.circle(305 + (k % 3) * 80, 125 + (k // 3) * 80, 17, "none", WHITE, 3)
    for y in (140, 210, 280): wave(f, 70, y, 190)
    f.tex(130, 70, "E", "middle", HEAT, 52)
    f.tex(385, 372, r"m", "middle", INK, 52)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="40 30 500 370"')


def pieces():
    f = Fig("kal-pieces", 420, "Kaksi kudospalaa absorboi saman säteilyenergian E; toisen massa on m ja toisen 2m.", size=44)
    for x, w, lab, cx in ((60, 130, "m", 125), (300, 260, "2m", 430)):
        f.rect(x, 170, w, 150, HOT_LIGHT, INK, 4, 24)
        f.arrow(cx, 60, cx, 162, HEAT, 8, 26)
        f.tex(cx + 36, 90, "E", "middle", HEAT, 48)
        f.tex(cx, 362, lab, "middle", INK, 48, 140)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="30 30 560 370"')


def radon():
    f = Fig("kal-radon", 520, "Talon poikkileikkaus talvella: lämmin sisäilma nousee ja vuotaa ulos yläosista, alaosaan syntyy "
            "alipaine, ja radonpitoinen maaperän ilma virtaa sisään perustusten raoista.", size=30)
    f.rect(0, 360, 600, 160, SAND_LIGHT)
    for k in range(70): f.circle(10 + (k * 89) % 582, 372 + (k * 47) % 140, 3.5, GRAIN)
    f.path("M110,150 L300,40 L490,150 Z", "#b23a2e", INK, 3)
    f.rect(130, 150, 340, 220, WHITE, INK, 4)
    for x in (250, 350): f.rect(x - 9, 362, 18, 16, SAND_LIGHT)
    for x in (250, 350):
        f.arrow(x, 470, x, 322, COLD, 9, 28)
    f.arrow(190, 300, 190, 185, HEAT, 7, 22)
    f.arrow(410, 300, 410, 185, HEAT, 7, 22)
    f.arrow(440, 180, 545, 130, HEAT, 7, 22)
    f.tex(300, 205, r"\text{lämmin ilma}", "middle", INK, 30, 190)
    f.tex(300, 290, r"\text{alipaine}", "middle", INK, 30, 180)
    f.tex(300, 500, r"\text{radon}", "middle", COLD, 36, 140)
    return f.svg()


def _lungs(f, cx, cy):
    f.rect(cx - 11, cy - 165, 22, 90, GLASS, INK, 3, 8)
    for s in (-1, 1):
        f.path(f"M{cx + 18 * s},{cy - 95} C{cx + 70 * s},{cy - 150} {cx + 165 * s},{cy - 30} {cx + 160 * s},{cy + 115} "
               f"C{cx + 110 * s},{cy + 80} {cx + 60 * s},{cy + 95} {cx + 20 * s},{cy + 110} Z", HOT_LIGHT, INK, 4)
        f.path(f"M{cx},{cy - 80} Q{cx + 30 * s},{cy - 50} {cx + 70 * s},{cy - 20}", "none", INK, 4)
    for x, y in ((-105, 30), (-55, -30), (-70, 55), (75, -25), (110, 55), (50, 40)):
        f.circle(cx + x, cy + y, 6, HOT)
        f.line(cx + x, cy + y, cx + x + 24, cy + y - 14, HOT, 6, cap="round")


def lungs():
    f = Fig("kal-lungs", 460, "Keuhkot, massa 1,2 kilogrammaa: alfasäteilyn lyhyitä jälkiä, ja keuhkot absorboivat vuodessa 2,0 millijoulea.", size=36)
    _lungs(f, 300, 210)
    f.tex(300, 370, r"m = 1{,}2\,\text{kg}", "middle", INK, 36, 300)
    f.tex(300, 425, r"E = 2{,}0\,\text{mJ}\ (\alpha)", "middle", HOT, 36, 340)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="110 30 380 430"')


def _meter(fid, value):
    f = Fig(fid, 300, f"Säteilymittari, näytöllä {value} mikrosievertiä tunnissa.", size=48)
    f.rect(150, 40, 300, 220, "#2b3440", INK, 4, 24)
    f.rect(172, 66, 256, 130, "#e6efe2", INK, 3, 10)
    f.tex(300, 108, value, "middle", INK, 56, 200)
    f.tex(300, 166, r"\mu\text{Sv/h}", "middle", INK, 40, 200)
    for x in (230, 300, 370): f.circle(x, 228, 13, ALUMINIUM, INK, 2)
    return f.svg().replace('viewBox="0 0 600 300"', 'viewBox="140 30 320 240"')


def m40(): return _meter("kal-m40", "40")
def m20(): return _meter("kal-m20", "20")
def m10(): return _meter("kal-m10", "10")
def m0(): return _meter("kal-m0", "0")


def shields():
    f = Fig("kal-shields", 520, "Kaavakuva, ei mittakaavassa: paperi pysäyttää alfasäteilyn, muutaman millimetrin alumiinilevy "
            "beetasäteilyn, ja lyijy vaimentaa gammasäteilyä, mutta osa pääsee läpi.", size=36)
    rows = ((70, r"\alpha", HOT, r"\text{paperi}", WHITE, 14), (230, r"\beta", COLD, r"\text{alumiini}", ALUMINIUM, 34),
            (390, r"\gamma", HEAT, r"\text{lyijy}", IRON, 80))
    for y, sym, col, name, fill, w in rows:
        f.tex(45, y, sym, "middle", col, 56, 70)
        f.rect(340 - w / 2, y - 48, w, 96, fill, INK, 3)
        f.tex(340, y + 82, name, "middle", INK, 36, 220)
    f.arrow(90, 70, 331, 70, HOT, 11, 28)
    f.arrow(90, 230, 321, 230, COLD, 7, 24)
    wave(f, 90, 390, 184)
    wave(f, 382, 390, 130, HEAT, 2.5)
    return f.svg().replace('viewBox="0 0 600 520"', 'viewBox="0 0 600 510"')


def title():
    spec = importlib.util.spec_from_file_location("fy813_kal_page", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="285 30 620 570"', page.hero(), count=1)


def weights():
    f = Fig("kal-weights", 560, "Kaavakuva, ei mittakaavassa: kaksi samanlaista kudospalaa saa absorboituneen annoksen 1 milligray. "
            "Gammasäteilystä ekvivalenttiannos on 1 millisievert, alfasäteilystä 20 millisievertiä.", size=34)
    f.tex(300, 35, r"\text{kummassakin } D = 1\,\text{mGy}", "middle", INK, 34, 520)
    for k, (name, H) in enumerate(((r"\text{gammasäteily}", "1"), (r"\text{alfasäteily}", "20"))):
        y = 90 + k * 240
        f.tex(150, y, name, "middle", INK, 34, 280)
        f.rect(55, y + 30, 190, 140, HOT_LIGHT, INK, 3, 16)
        for i in range(8): f.circle(83 + (i % 4) * 45, y + (58 if i < 4 else 142), 14, "none", WHITE, 2.5)
        if k == 0:
            wave(f, 20, y + 100, 240, HEAT, 4)
            for x in (105, 160, 215): f.circle(x, y + 100, 6, INK)
        else:
            f.line(20, y + 100, 160, y + 100, HOT, 11, cap="round")
            for j in range(13): f.circle(62 + j * 8, y + 100 + (8 if j % 2 else -8), 4.5, INK)
        f.tex(440, y + 100, r"H_\text{T} = " + H + r"\,\text{mSv}", "middle", HOT if k else INK, 40, 300)
    return f.svg()


def halving():
    f = Fig("kal-halving", 500, "Kuvaaja: annosnopeus lyijyn paksuuden funktiona. Arvot 40, 20, 10 ja 5 mikrosievertiä tunnissa "
            "paksuuksilla 0, 6, 12 ja 18 millimetriä.", size=34)
    X = lambda d: 110 + d * 18
    Y = lambda h: 420 - h * 8
    for d in (6, 12, 18):
        f.line(X(d), 420, X(d), Y(LA.hdot(1.0, d)), MUTED, 2, "7 6"); f.line(110, Y(LA.hdot(1.0, d)), X(d), Y(LA.hdot(1.0, d)), MUTED, 2, "7 6")
    f.arrow(110, 420, 540, 420, INK, 3, 18); f.arrow(110, 420, 110, 60, INK, 3, 18)
    for d in (0, 6, 12, 18): f.tex(X(d), 450, str(d), "middle")
    for h in (5, 10, 20, 40): f.tex(92, Y(h), str(h), "end")
    f.path("M" + " L".join(f"{n(X(k / 4))},{n(Y(LA.hdot(1.0, k / 4)))}" for k in range(0, 93)), "none", HEAT, 5)
    for d in (0, 6, 12, 18): f.circle(X(d), Y(LA.hdot(1.0, d)), 9, HEAT, WHITE, 2)
    f.tex(130, 30, r"\dot{H}\ (\mu\text{Sv/h})", "start", INK, 34, 260)
    f.tex(455, 485, r"d\ (\text{mm})", "middle", INK, 34, 180)
    f.tex(385, 190, r"d_{1/2} = 6{,}0\,\text{mm}", "middle", INK, 34, 300)
    f.tex(385, 130, r"\text{lyijy (malli)}", "middle", INK, 34, 300)
    return f.svg()


FIGURES = {"opt-air": opt_air, "opt-xray": opt_xray, "opt-rock": opt_rock, "opt-space": opt_space, "energy": energy,
           "pieces": pieces, "radon": radon, "lungs": lungs, "m40": m40, "m20": m20, "m10": m10, "m0": m0, "shields": shields, "title": title, "weights": weights, "halving": halving}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}
