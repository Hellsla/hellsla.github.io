"""Task figure DRAFTS, batch 2 (FY1, FY2, FY3, FY8). Not used by the build and not attached to any task: the teacher sees
them first. Run from fysiikkalabra/:  python docs/audits/2026-12-23-tehtavakuvat-era2/figures.py  (writes svg/)."""
import math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import INK, MUTED, WHITE, COLD, COLD_LIGHT, HOT, HOT_LIGHT, HEAT, HEAT_LIGHT, GOOD, GOOD_LIGHT, GLASS, ALUMINIUM, IRON, METAL_EDGE, SAND, SAND_DARK, SAND_LIGHT, GRAIN, n
from figstyle import Fig

HERE = pathlib.Path(__file__).resolve().parent
T = lambda s: r"\text{%s}" % s


def box(f, x, y, w, h, label, fill=ALUMINIUM, size=None):
    f.rect(x, y, w, h, fill, INK, 2.5, 6)
    f.tex(x + w / 2, y + h / 2, T(label), "middle", size=size)


def water(f, x, y, w, h):
    f.rect(x, y, w, h, COLD_LIGHT)
    f.line(x, y, x + w, y, COLD, 2.5)


def tank(f, x, y, w, h):
    f.path(f"M{n(x)},{n(y)} V{n(y + h)} H{n(x + w)} V{n(y)}", stroke=INK, w=3)


def allas(name):
    f = Fig(name, 340, "Uima-allas sivulta. Hana on altaan vasemman reunan yläpuolella ja siitä valuu vettä altaaseen. Veden korkeus h "
            "on merkitty pystysuoralla mittaviivalla altaan pohjasta veden pintaan.")
    x, y, w, h = 90, 90, 420, 190
    water(f, x, 190, w, y + h - 190)
    tank(f, x, y, w, h)
    f.path("M30,50 H140 Q156,50 156,68 V80", stroke=METAL_EDGE, w=14)
    f.rect(92, 30, 26, 12, IRON, INK, 2, 3)
    f.line(105, 42, 105, 50, INK, 4)
    f.path("M156,82 C158,120 156,160 156,190", stroke=COLD, w=8)
    f.path("M134,202 q10,-9 22,-9 q12,0 22,9", stroke=COLD, w=2.5)
    f.tex(196, 52, T("hana"))
    f.dim_v(545, 190, 280, "h", side="right")
    f.line(510, 190, 556, 190, MUTED, 1.25, "5 4"); f.line(510, 280, 556, 280, MUTED, 1.25)
    f.tex(330, 236, T("vesi"), "middle")
    f.hatch_ground(40, 560, 283)
    return f.svg()


def jousi(name):
    f = Fig(name, 380, "Jousi riippuu telineestä, ja sen alapäässä on punnus. Jousen pituus l on merkitty mittaviivalla jousen "
            "yläpäästä alapäähän. Punnuksen massa on m.")
    f.rect(150, 30, 14, 320, IRON, INK, 2)
    f.rect(150, 30, 190, 14, IRON, INK, 2)
    f.rect(90, 350, 150, 14, IRON, INK, 2, 3)
    cx, top, bot = 300, 44, 232
    pts = [(cx, top), (cx, top + 14)]
    N = 18
    for i in range(N):
        pts.append((cx + (24 if i % 2 == 0 else -24), top + 20 + i * (bot - top - 40) / (N - 1)))
    pts += [(cx, bot - 14), (cx, bot)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), stroke=METAL_EDGE, w=4)
    f.rect(cx - 34, bot, 68, 56, ALUMINIUM, INK, 2.5, 6)
    f.tex(cx, bot + 28, "m", "middle")
    f.line(cx + 34, top, 420, top, MUTED, 1.25, "5 4"); f.line(cx + 6, bot, 420, bot, MUTED, 1.25, "5 4")
    f.dim_v(405, top, bot, "l", side="right")
    f.tex(262, 130, T("jousi"), "end")
    f.tex(254, bot + 28, T("punnus"), "end")
    return f.svg()


def lukupisteet(name):
    f = Fig(name, 380, "Suora y = 2,0 x koordinaatistossa. Suoralle on merkitty kaksi lähekkäistä pistettä kohtiin x = 4,0 ja x = 4,5 "
            "neliöinä sekä kaksi kaukaista pistettä kohtiin x = 1,0 ja x = 9,0 ympyröinä.")
    X = lambda v: 70 + v * 48
    Y = lambda v: 320 - v * 14
    for i in range(0, 11, 1):
        f.line(X(i), Y(0), X(i), Y(20), "#e3dccb", 1)
    for j in range(0, 21, 4):
        f.line(X(0), Y(j), X(10), Y(j), "#e3dccb", 1)
        if j: f.tex(X(0) - 12, Y(j), str(j), "end", MUTED)
    for i in range(1, 11):
        f.tex(X(i), Y(0) + 20, str(i), "middle", MUTED)
    f.arrow(X(0), Y(0), X(10) + 24, Y(0), INK, 2.5)
    f.arrow(X(0), Y(0), X(0), Y(20) - 14, INK, 2.5)
    f.tex(X(10) + 34, Y(0), "x", "start"); f.tex(X(0) + 12, Y(20) - 8, "y", "start")
    f.line(X(0), Y(0), X(10), Y(20), INK, 3)
    for v in (1.0, 9.0):
        f.circle(X(v), Y(2 * v), 9, COLD, WHITE, 2)
    for v in (4.0, 4.5):
        f.rect(X(v) - 7, Y(2 * v) - 7, 14, 14, HOT, WHITE, 2)
    f.circle(150, 40, 9, COLD); f.tex(166, 40, T("kaukaiset pisteet"), "start")
    f.rect(143, 68, 14, 14, HOT); f.tex(166, 75, T("lähekkäiset pisteet"), "start")
    return f.svg()


def astiat(name):
    f = Fig(name, 340, "Kolme samankokoista astiaa vierekkäin: lasiastia, metalliastia ja muoviastia. Jokaisessa on yhtä paljon "
            "kuumaa vettä ja lämpömittari. Vieressä on sekuntikello.")
    for i, (nm, fill) in enumerate((("lasi", GLASS), ("metalli", ALUMINIUM), ("muovi", SAND_LIGHT))):
        x = 40 + i * 160
        f.rect(x, 130, 110, 140, fill, None, 2, 0, 'fill-opacity="0.45"')
        water(f, x + 3, 165, 104, 102)
        tank(f, x, 130, 110, 140)
        f.rect(x + 70, 70, 14, 176, WHITE, INK, 2, 7)
        f.rect(x + 74, 150, 6, 92, HOT)
        f.circle(x + 77, 240, 9, HOT, INK, 2)
        f.tex(x + 55, 298, T(nm), "middle")
    f.circle(545, 210, 34, WHITE, INK, 3)
    f.rect(539, 166, 12, 10, IRON, INK, 2)
    f.line(545, 210, 545, 186, INK, 3); f.line(545, 210, 562, 218, INK, 3)
    f.tex(95, 40, T("kuuma vesi"), "middle")
    f.line(95, 56, 85, 180, MUTED, 1.25)
    f.tex(410, 40, T("lämpömittari"), "start")
    f.line(430, 56, 446, 84, MUTED, 1.25)
    return f.svg()


def vesilaite(name):
    f = Fig(name, 380, "Keksijän laite. Yläaltaasta vesi putoaa putkea pitkin generaattorin läpi ala-altaaseen. Generaattorista lähtee "
            "sähköjohto pumppuun ja lamppuun. Pumppu nostaa vettä putkea pitkin ala-altaasta takaisin yläaltaaseen.")
    water(f, 90, 50, 420, 40); tank(f, 90, 34, 420, 56)
    water(f, 90, 320, 420, 32); tank(f, 90, 300, 420, 52)
    f.tex(300, 70, T("yläallas"), "middle"); f.tex(280, 336, T("ala-allas"), "middle")
    f.path("M170,68 V300", stroke=MUTED, w=24); f.path("M170,66 V302", stroke=COLD_LIGHT, w=20)
    f.arrow(170, 100, 170, 140, COLD, 4)
    f.arrow(170, 250, 170, 292, COLD, 4)
    f.path("M430,342 V60", stroke=MUTED, w=24); f.path("M430,344 V58", stroke=COLD_LIGHT, w=20)
    f.arrow(430, 140, 430, 104, COLD, 4)
    box(f, 72, 162, 196, 60, "generaattori")
    box(f, 364, 162, 132, 60, "pumppu")
    f.path("M268,192 H364", stroke=INK, w=3)
    f.path("M316,192 V250", stroke=INK, w=3)
    f.circle(316, 266, 17, "#fff3bf", INK, 2.5)
    f.path("M307,258 L325,274 M325,258 L307,274", stroke=INK, w=2)
    f.tex(344, 266, T("lamppu"), "start")
    f.tex(316, 164, T("sähkö"), "middle")
    return f.svg()


def voimala(name):
    f = Fig(name, 360, "Ydinvoimalayksikkö kaaviona: reaktori, turbiini ja generaattori vierekkäin. Generaattorista lähtee sähköjohto. "
            "Höyry kulkee reaktorista turbiiniin ja sieltä lauhduttimeen, ja vesi palaa reaktoriin. Merivesi virtaa lauhduttimen läpi ja takaisin mereen.")
    box(f, 24, 60, 140, 100, "reaktori")
    box(f, 232, 74, 120, 72, "turbiini")
    box(f, 388, 74, 190, 72, "generaattori")
    f.arrow(164, 110, 230, 110, HEAT, 6)
    f.tex(197, 82, T("höyry"), "middle")
    f.line(352, 110, 388, 110, INK, 6)
    f.arrow(483, 74, 483, 26, INK, 3)
    f.tex(496, 36, T("sähkö"), "start")
    box(f, 222, 204, 140, 56, "lauhdutin")
    f.path("M222,232 H94 V176", stroke=COLD, w=5)
    f.arrow(94, 196, 94, 162, COLD, 5)
    f.tex(108, 208, T("vesi"), "start")
    f.arrow(292, 146, 292, 202, HEAT, 6)
    water(f, 12, 308, 576, 40)
    f.arrow(250, 320, 250, 262, COLD, 5)
    f.arrow(334, 262, 334, 320, HEAT, 5)
    f.tex(232, 284, T("jäähdytysvesi"), "end")
    f.tex(96, 332, T("meri"), "middle")
    return f.svg()


def kattila(name):
    f = Fig(name, 340, "Öljykattila kaaviona. Öljysäiliöstä johtaa putki kattilan polttimeen. Kattilasta lähtee lämmin vesi patteriin "
            "ja viileämpi vesi palaa. Savupiipusta nousee savukaasuja.")
    box(f, 18, 210, 130, 80, "öljy", SAND_LIGHT)
    f.path("M148,262 H214", stroke=INK, w=5)
    f.rect(214, 130, 150, 160, ALUMINIUM, INK, 2.5, 8)
    f.tex(289, 160, T("kattila"), "middle")
    f.path("M289,268 C262,252 278,230 284,214 C288,232 296,226 298,206 C320,232 322,258 289,268 Z", HEAT, INK, 1.5)
    f.rect(232, 40, 28, 90, IRON, INK, 2)
    f.path("M246,34 q-18,-14 0,-22 q18,-8 34,2", stroke=MUTED, w=3)
    f.tex(222, 76, T("savukaasut"), "end")
    f.path("M364,160 H460", stroke=HOT, w=8); f.path("M460,260 H364", stroke=COLD, w=8)
    f.arrow(392, 160, 428, 160, HOT, 4); f.arrow(428, 260, 392, 260, COLD, 4)
    for i in range(5):
        f.rect(460 + i * 22, 140, 18, 140, WHITE, INK, 2, 8)
    f.tex(514, 116, T("patteri"), "middle")
    f.hatch_ground(12, 588, 292)
    return f.svg()


def talo(name):
    f = Fig(name, 360, "Kaukolämpötalo kaaviona. Lämpölaitokselta johtaa putki maan alla taloon. Talosta lähtee lämpönuolet "
            "yläpohjan, ulkoseinän ja ikkunan läpi ulos. Myös putkesta lähtee lämpönuoli maahan.")
    f.rect(12, 290, 576, 58, SAND_LIGHT)
    f.line(12, 290, 588, 290, INK, 2.5)
    box(f, 14, 200, 150, 90, "", ALUMINIUM)
    f.rect(34, 150, 26, 50, IRON, INK, 2)
    f.tex(89, 230, T("lämpö-"), "middle"); f.tex(89, 258, T("laitos"), "middle")
    f.path("M100,290 V318 H352 V256", stroke=HOT, w=10)
    f.arrow(160, 318, 250, 318, HOT_LIGHT, 4)
    f.block_arrow(220, 322, 220, 346, HEAT_LIGHT, 8, 18, 12)
    f.path("M300,290 V150 L410,70 L520,150 V290 Z", WHITE, INK, 3)
    f.path("M300,150 H520", stroke=INK, w=2)
    f.rect(428, 204, 60, 44, GLASS, INK, 2.5)
    f.line(458, 204, 458, 248, INK, 2)
    f.rect(456, 256, 40, 34, SAND_DARK, INK, 2.5)
    f.rect(336, 236, 32, 36, ALUMINIUM, INK, 2.5, 4)
    f.block_arrow(384, 184, 384, 112, HEAT_LIGHT, 10, 24, 18)
    f.block_arrow(324, 190, 252, 190, HEAT_LIGHT, 10, 24, 18)
    f.block_arrow(488, 226, 560, 226, HEAT_LIGHT, 10, 24, 18)
    f.tex(404, 170, T("yläpohja"), "start")
    f.tex(278, 164, T("ulkoseinä"), "end")
    f.tex(530, 202, T("ikkuna"), "start")
    f.tex(372, 334, T("kaukolämpöputki"), "start")
    return f.svg()


def portaat(name):
    f = Fig(name, 380, "Portaat, joissa on 18 askelmaa, ja niitä nouseva oppilas. Yhden askelman korkeus on 0,17 metriä.")
    x0, y0, dx, dy = 40, 340, 26, 16
    d = f"M{x0},{y0}"
    for i in range(18):
        d += f" V{y0 - (i + 1) * dy} H{x0 + (i + 1) * dx}"
    f.path(d + f" V{y0} Z", ALUMINIUM, INK, 2)
    px, py = x0 + 6 * dx + 12, y0 - 7 * dy
    f.circle(px + 8, py - 92, 14, SAND, INK, 2.5)
    for a, b, c, e in ((px + 6, py - 78, px, py - 40), (px, py - 40, px - 12, py), (px, py - 40, px + 24, py - 16), (px + 24, py - 16, px + 26, py - 16), (px + 4, py - 68, px + 26, py - 52)):
        f.line(a, b, c, e, INK, 6, cap="round")
    # one step's height, marked on the sixteenth step
    sx, top = x0 + 15 * dx, y0 - 16 * dy
    f.line(sx - 40, top + dy, sx, top + dy, MUTED, 1.25, "5 4")
    f.line(sx - 40, top, sx, top, MUTED, 1.25, "5 4")
    f.dim_v(sx - 32, top, top + dy, r"0{,}17\,\text{m}", side="left")
    f.tex(120, 60, r"18\ \text{askelmaa}", "middle")
    f.hatch_ground(20, 540, y0)
    return f.svg()


def sylinteri(name):
    f = Fig(name, 340, "Vaakasuora sylinteri, jonka sisällä on kaasua. Sylinterin oikeassa päässä on tiivis liikkuva mäntä, ja männässä "
            "on varsi.")
    f.rect(80, 100, 270, 140, COLD_LIGHT)
    for i, (a, b) in enumerate(((110, 130), (150, 205), (195, 150), (232, 214), (270, 128), (305, 180), (125, 188), (245, 170), (320, 132), (180, 118))):
        f.circle(a, b, 6, COLD)
    f.path("M460,100 H80 V240 H460", stroke=INK, w=5)
    f.rect(350, 103, 28, 134, ALUMINIUM, INK, 2.5)
    f.rect(378, 158, 150, 24, ALUMINIUM, INK, 2.5)
    f.tex(215, 66, T("kaasu"), "middle")
    f.line(215, 82, 215, 140, MUTED, 1.25)
    f.tex(364, 284, T("mäntä"), "middle")
    f.line(364, 268, 364, 232, MUTED, 1.25)
    f.tex(130, 284, T("sylinteri"), "middle")
    f.line(130, 268, 130, 243, MUTED, 1.25)
    return f.svg()


def pumppu(name):
    f = Fig(name, 320, "Pyöräpumppu vaakatasossa. Sormi tukkii suuaukon vasemmassa päässä. Sylinterissä on ilmaa, ja mäntää "
            "painetaan kohti suuaukkoa voimalla F. Männän siirtymä on merkitty merkinnällä s.")
    f.rect(110, 120, 250, 90, COLD_LIGHT)
    f.rect(72, 150, 40, 30, COLD_LIGHT)
    f.path("M412,120 H110 V150 H72 V180 H110 V210 H412", stroke=INK, w=4)
    f.rect(46, 140, 26, 50, SAND, INK, 2.5, 12)
    f.tex(60, 100, T("sormi"), "middle")
    f.rect(360, 123, 22, 84, IRON, INK, 2)
    f.rect(382, 155, 130, 20, ALUMINIUM, INK, 2.5)
    f.rect(512, 118, 16, 94, IRON, INK, 2.5, 6)
    f.arrow(590, 165, 532, 165, HOT, 5)
    f.tex(566, 134, r"F", "middle", HOT)
    f.tex(235, 165, T("ilma"), "middle")
    f.line(360, 210, 360, 262, MUTED, 1.25, "5 4"); f.line(270, 123, 270, 262, MUTED, 1.25, "5 4")
    f.arrow(360, 250, 272, 250, INK, 2.5)
    f.tex(315, 276, "s", "middle")
    f.tex(420, 92, T("mäntä"), "middle")
    f.line(400, 106, 374, 130, MUTED, 1.25)
    return f.svg()


def joule(name):
    f = Fig(name, 394, "Joulen kokeen kaltainen laitteisto. Eristetyssä vesiastiassa on siipipyörä. Sen akselilta kulkee naru väkipyörän "
            "kautta punnukseen, joka riippuu astian vieressä. Punnuksen massa on 5,0 kilogrammaa. Laskeutumiskorkeus on merkitty kirjaimella h.")
    f.rect(60, 180, 230, 170, SAND_LIGHT, INK, 2.5, 6)
    water(f, 76, 210, 198, 124)
    f.path("M76,188 V334 H274 V188", stroke=INK, w=2)
    f.line(175, 130, 175, 290, IRON, 8)
    for dx in (-44, 4):
        f.rect(175 + dx, 244, 40, 46, ALUMINIUM, INK, 2)
    f.rect(153, 112, 44, 26, ALUMINIUM, INK, 2.5, 4)
    f.path("M197,118 L420,62", stroke=INK, w=2)
    f.circle(420, 82, 22, ALUMINIUM, INK, 2.5); f.circle(420, 82, 4, INK)
    f.line(420, 82, 420, 30, INK, 4); f.hatch_ground(390, 450, 30) if False else f.line(390, 30, 450, 30, INK, 4)
    f.line(442, 82, 442, 140, INK, 2)
    f.rect(410, 140, 64, 56, IRON, INK, 2.5, 6)
    f.tex(488, 168, r"5{,}0\,\text{kg}", "start")
    f.rect(410, 284, 64, 56, "none", MUTED, 1.5, 6, 'stroke-dasharray="6 5"')
    f.line(478, 196, 540, 196, MUTED, 1.25, "5 4"); f.line(478, 340, 540, 340, MUTED, 1.25, "5 4")
    f.dim_v(530, 196, 340, "h", side="right")
    f.tex(175, 368, T("siipipyörä vedessä"), "middle")
    f.tex(362, 46, T("väkipyörä"), "end")
    f.hatch_ground(300, 588, 344)
    return f.svg()


def atomit(name):
    f = Fig(name, 340, "Koejärjestely: hehkulampun valo kulkee kaasua sisältävän läpinäkyvän astian läpi spektroskooppiin.")
    f.circle(84, 160, 34, "#fff3bf", INK, 2.5)
    f.path("M70,166 q7,-18 14,0 q7,18 14,0", stroke=INK, w=2)
    f.rect(70, 192, 28, 24, IRON, INK, 2)
    for dy in (-24, 0, 24):
        f.arrow(130, 160 + dy, 208, 160 + dy, MUTED, 4)
        f.arrow(372, 160 + dy, 438, 160 + dy, MUTED, 4)
    f.rect(214, 100, 150, 120, GLASS, INK, 2.5, 18)
    for a, b in ((245, 130), (290, 180), (330, 126), (255, 195), (320, 170), (290, 135)):
        f.circle(a, b, 6, MUTED)
    f.rect(446, 120, 130, 80, ALUMINIUM, INK, 2.5, 8)
    f.line(446, 150, 446, 170, WHITE, 5)
    f.tex(84, 252, T("hehkulamppu"), "middle")
    f.tex(289, 252, T("kaasu"), "middle")
    f.tex(511, 252, T("spektroskooppi"), "middle")
    return f.svg()


def ledkytkenta(name):
    f = Fig(name, 380, "Virtapiiri: säädettävä jännitelähde, suojavastus ja punainen LED on kytketty sarjaan. Virtamittari A on sarjassa "
            "piirissä, ja jännitemittari V on kytketty LEDin rinnalle.")
    f.path("M90,190 V80 H470 V300 H90 V222", stroke=INK, w=3)
    # adjustable source
    f.line(62, 190, 118, 190, INK, 3); f.line(76, 222, 104, 222, INK, 6)
    f.arrow(52, 232, 132, 172, INK, 2.5)
    f.tex(146, 208, T("lähde"), "start")
    # resistor
    f.rect(190, 64, 100, 32, WHITE, INK, 3)
    f.tex(240, 40, T("suojavastus"), "middle")
    # ammeter
    f.circle(380, 80, 26, WHITE, INK, 3); f.tex(380, 80, r"\text{A}", "middle")
    # LED (conducting downwards)
    f.rect(444, 156, 52, 56, WHITE)
    f.path("M448,162 H492 L470,200 Z", HOT_LIGHT, INK, 3)
    f.line(448, 202, 492, 202, INK, 3); f.line(470, 156, 470, 162, INK, 3); f.line(470, 200, 470, 214, INK, 3)
    f.arrow(498, 172, 530, 150, HOT, 3); f.arrow(498, 194, 530, 172, HOT, 3)
    f.tex(540, 190, T("LED"), "start")
    # voltmeter across the LED
    f.path("M470,128 H360 V252 H470", stroke=INK, w=2.5)
    f.circle(470, 128, 5, INK); f.circle(470, 252, 5, INK)
    f.circle(360, 190, 26, WHITE, INK, 3); f.tex(360, 190, r"\text{V}", "middle")
    return f.svg()


def tasot(name):
    f = Fig(name, 340, "Ytimen energiatasokaavio mittakaavassa: perustila 0 MeV, välitaso 0,40 MeV ja ylin taso 1,00 MeV. Ydin on aluksi "
            "ylimmällä tasolla, mikä on merkitty pallolla. Siirtymiä ei ole piirretty.")
    Y = lambda e: 290 - e * 230
    f.arrow(80, 310, 80, 30, INK, 2.5)
    f.tex(94, 30, r"E\ (\text{MeV})", "start")
    for e, lab in ((0.0, "0"), (0.40, r"0{,}40"), (1.00, r"1{,}00")):
        f.line(80, Y(e), 440, Y(e), INK, 3)
        f.tex(68, Y(e), lab, "end")
    f.circle(260, Y(1.0) - 16, 14, HEAT, INK, 2.5)
    f.tex(286, Y(1.0) - 20, T("ydin aluksi"), "start")
    f.tex(450, Y(0.0), T("perustila"), "start")
    return f.svg()


def spektrometri(name):
    f = Fig(name, 320, "Gammaspektrometri kaaviona: lähde lähettää gammasäteilyä ilmaisimeen. Ilmaisimen pulssit menevät "
            "kanaviin, ja näytöllä näkyy kanavien pulssimäärät pylväinä, joissa on yksi piikki.")
    f.circle(56, 150, 22, "#fff3bf", INK, 2.5); f.circle(56, 150, 5, INK)
    f.path("M84,150 q10,-16 20,0 t20,0 t20,0 t20,0", stroke=HEAT, w=3.5)
    f.arrow(164, 150, 188, 150, HEAT, 3.5)
    f.tex(56, 196, T("lähde"), "middle")
    box(f, 190, 114, 134, 72, "ilmaisin")
    f.arrow(324, 150, 366, 150, INK, 3)
    f.rect(370, 60, 214, 170, WHITE, INK, 2.5, 8)
    heights = [34, 28, 30, 24, 22, 24, 40, 96, 130, 92, 34, 14, 10, 8]
    for i, h in enumerate(heights):
        f.rect(384 + i * 13.5, 206 - h, 10, h, COLD)
    f.line(380, 207, 574, 207, INK, 2)
    f.tex(477, 254, T("kanavan numero"), "middle")
    f.tex(477, 36, T("pulssien määrä"), "middle")
    f.tex(257, 90, T("pulssit"), "middle") if False else None
    f.tex(257, 222, T("kiteen ilmaisin"), "middle") if False else None
    return f.svg()


def vetykaasu(name):
    f = Fig(name, 340, "Koejärjestely: ultraviolettilamppu valaisee vetykaasua astiassa. Kaasun lähettämä valo kulkee sivulle suodattimen "
            "läpi spektrometriin.")
    box(f, 20, 70, 160, 80, "UV-lamppu")
    f.arrow(182, 110, 258, 110, "#7048e8", 5)
    f.rect(264, 60, 150, 100, GLASS, INK, 2.5, 18)
    for a, b in ((290, 88), (335, 132), (385, 84), (300, 135), (370, 122), (345, 95)):
        f.circle(a, b, 6, MUTED)
    f.tex(339, 36, T("vetykaasu"), "middle")
    f.arrow(339, 162, 339, 208, HEAT, 4)
    f.rect(279, 212, 120, 18, COLD_LIGHT, INK, 2)
    f.tex(264, 221, T("suodatin"), "end")
    f.arrow(339, 232, 339, 262, HEAT, 4)
    box(f, 244, 266, 190, 60, "spektrometri")
    return f.svg()


# task id -> (function, chapter figure name)
FIGS = [
    ("fy1-4-L1-02", allas), ("fy1-4-L1-08", jousi), ("fy1-4-L3-03", lukupisteet), ("fy1-8-L3-05", astiat),
    ("fy2-1-L2-06", vesilaite), ("fy2-2-L3-02", voimala), ("fy2-4-L1-09", kattila), ("fy2-7-L3-04", talo),
    ("fy3-2-L2-06", portaat), ("fy3-3-L1-06", sylinteri), ("fy3-5-L3-01", pumppu), ("fy3-5-L3-02", joule),
    ("fy8-2-L2-08", atomit), ("fy8-6-L2-05", ledkytkenta), ("fy8-8-L3-02", tasot), ("fy8-8-L2-07", spektrometri),
]

if __name__ == "__main__":
    (HERE / "svg").mkdir(exist_ok=True)
    for tid, fn in FIGS:
        (HERE / "svg" / f"{tid}.svg").write_text(fn("ex-" + tid), encoding="utf-8")
    print(len(FIGS), "svg")
