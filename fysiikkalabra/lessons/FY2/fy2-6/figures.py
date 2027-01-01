"""Figures of fy2-6 (scripts/figlib.py); `python scripts/figures.py fy2-6` writes them into lesson.md."""
import math
from figlib import translate, visible_len
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, GLASS, WATER, WATER_LIGHT, n)
from figlib import ALUMINIUM, COLD_LIGHT, GOOD, GOOD_LIGHT, HOT_LIGHT, IRON, SAND_DARK, SAND_LIGHT
import herolib as H
from figlib import METAL_EDGE
from herolib import grad, steel


def hero():
    """The chapter's opening illustration: a nuclear plant, a hydro plant, wind turbines and a combined heat and power plant feed one grid to a town."""
    f = H.hero("fy26-hero", "Kuvitus: suomalainen maisema, jossa on ydinvoimala meren rannalla, vesivoimala joen padolla, tuulivoimaloita ja "
               "savupiipullinen polttoainevoimala. Kaikista lähtevät voimalinjat samaan verkkoon, joka vie sähkön kaupunkiin.")
    H.sky(f, "fy26h", 360); H.cloud(f, 300, 70, 0.7); H.cloud(f, 760, 50, 0.6)
    H.hills(f, "fy26h", 250, [ALUMINIUM, METAL_EDGE], amp=34, seed=6)
    H.forest(f, 320, 40, 24, GOOD, seed=7, depth=20)
    f.rect(0, 336, 1200, 264, grad(f, "fy26h-land", GOOD_LIGHT, SAND_LIGHT, y1=336, y2=600))
    # the sea on the left, a nuclear plant on its shore
    f.path("M0,380 Q140,372 300,392 Q250,480 260,600 H0 Z", grad(f, "fy26h-sea", WATER_LIGHT, WATER))
    for x, y in ((40, 420), (120, 470), (60, 530)): f.path(f"M{x},{y} q20,-6 40,0 t40,0", stroke=WHITE, w=3, extra='stroke-opacity="0.7"')
    f.rect(30, 300, 130, 80, steel(f, "fy26h-turb"), INK, 3)
    for k in range(4): f.rect(42 + k * 30, 316, 18, 20, GLASS, INK, 1.5)
    f.path("M150,380 V290 Q190,228 230,290 V380 Z", grad(f, "fy26h-dome", WHITE, ALUMINIUM, horizontal=True), INK, 3)
    f.rect(80, 262, 16, 40, IRON, INK, 2)
    # hydro plant: reservoir, a concrete dam across the river, the power house below it
    f.add(f'<path d="M330,346 Q420,330 520,346 L500,372 H350 Z" fill="{grad(f, "fy26h-res", WATER_LIGHT, WATER)}" stroke="{WATER}" stroke-width="2"/>')
    f.path("M340,372 H510 L520,410 H330 Z", grad(f, "fy26h-dam", RULE_LIGHT, RULE), INK, 3)
    f.rect(380, 410, 90, 44, SAND_LIGHT, INK, 3); f.path("M374,410 H476 L462,396 H388 Z", IRON, INK, 2)
    for k in range(3): f.rect(390 + k * 26, 420, 16, 22, GLASS, INK, 1.5)
    f.path("M400,454 Q370,520 330,600 H470 Q450,520 460,454 Z", grad(f, "fy26h-riv", WATER_LIGHT, WATER))
    # wind turbines on the ridge
    for k, (x, h) in enumerate(((610, 230), (700, 190), (790, 214))): H.wind_turbine(f, x, 380, h, 0.4 + 1.3 * k, 0.95)
    # CHP plant: boiler house, a striped chimney, a light plume
    f.rect(850, 300, 140, 90, grad(f, "fy26h-chp", SAND_LIGHT, SAND_DARK), INK, 3)
    for k in range(3): f.rect(866 + k * 40, 324, 26, 34, GLASS, INK, 1.5)
    f.rect(960, 150, 30, 150, WHITE, INK, 3)
    for k in range(3): f.rect(960, 166 + k * 44, 30, 12, HOT_LIGHT, INK, 1.5)
    H.smoke(f, 976, 132, 0.8, RULE, 0.8)
    # town
    for k, (x, w, h, c) in enumerate(((1030, 54, 140, COLD_LIGHT), (1086, 44, 180, SAND_LIGHT), (1132, 64, 110, HOT_LIGHT))):
        f.rect(x, 390 - h, w, h, c, INK, 3)
        for j in range(int(h / 34)):
            for i in range(int((w - 10) / 18)): f.rect(x + 7 + i * 18, 390 - h + 12 + j * 32, 11, 14, GLASS, INK, 1)
    # one grid joining them
    pts = [(250, 540), (560, 530), (840, 540), (1060, 530)]
    arms = [H.pylon(f, x, y, 120, 0.75) for x, y in pts]
    for a, b in zip(arms, arms[1:]):
        for p, q in zip(a, b): H.wire(f, p, q, 14, INK, 1.5)
    for a, b in ((arms[0][2], (200, 330)), (arms[1][2], (476, 430)), (arms[1][3], (700, 390)), (arms[2][3], (920, 390)), (arms[3][3], (1090, 390))): H.wire(f, a, b, 6, INK, 1.5)
    return f.svg()


def plants():
    f = Fig("fy26-pl", 376, "Kaavakuva: viisi tapaa tuottaa sähköä. Putoava vesi pyörittää vesiturbiinia, tuuli roottoria, ja kummankin "
            "akseli pyörittää generaattoria G. Auringonsäteily osuu aurinkopaneeliin, joka tuottaa sähköä suoraan ilman generaattoria. "
            "Uraanin ydinenergialla tuotetaan höyryä reaktorissa ja polttoaineen kemiallisella energialla kattilassa, ja höyry pyörittää "
            "turbiinia ja generaattoria. Harmaat nuolet ovat luonnonvaran energiaa, paksu viiva laitteen ja generaattorin välissä on pyörivä akseli, tummat nuolet ovat sähköä, ja jokaisesta laitoksesta "
            "lähtee alaspäin oranssi nuoli: osa energiasta päätyy lämpönä ympäristöön. Kuva on kaavamainen, nuolten pituus ei kuvaa tehoa.")
    rows = [("vesi", "vesiturbiini", True), ("tuuli", "roottori", True), ("säteily", "aurinkopaneeli", False),
            ("uraani", "reaktori, turbiini", True), ("polttoaine", "kattila, turbiini", True)]
    top, step, bh = 14, 66, 44
    f.rect(496, top, 88, step * 4 + bh, GLASS, INK, 3, 10)
    cy_e = top + (step * 4 + bh) / 2
    if visible_len(translate(r"\text{sähkö}")) * 24 * 0.52 + 8 <= 80:     # the Finnish word fits across the narrow box
        f.tex(540, cy_e, r"\text{sähkö}", "middle", size=24, w=80)
    else:                                                                   # a longer word (en "electricity") runs up the box
        f.body.append(f'<g transform="rotate(-90 540 {n(cy_e)})">'); f.tex(540, cy_e, r"\text{sähkö}", "middle", size=24, w=step * 4 + bh - 24); f.body.append("</g>")
    for i, (src, dev, gen) in enumerate(rows):
        y = top + step * i; cy = y + bh / 2
        f.rect(16, y, 132, bh, WHITE, INK, 2.5, 10)
        f.tex(82, cy, r"\text{" + src + "}", "middle", size=24, w=124)
        f.block_arrow(150, cy, 174, cy, MUTED, 12, 24, 14)
        f.rect(176, y, 236, bh, GLASS, INK, 2.5, 10)
        f.tex(294, cy, r"\text{" + dev + "}", "middle", size=24, w=228)
        f.block_arrow(390, y + bh + 1, 390, y + bh + 14, HEAT, 8, 18, 8)
        if gen:
            f.line(413, cy, 440, cy, IRON, 8)          # the shaft: it turns, it carries no electricity yet
            f.circle(456, cy, 16, WHITE, INK, 2.5)
            f.tex(456, cy, "G", "middle", size=24, w=26)
            f.arrow(474, cy, 494, cy, INK, 3, 12)
        else:
            f.arrow(414, cy, 494, cy, INK, 3, 12)
    yb = top + step * 4 + bh + 16
    f.tex(16, yb, r"G\text{: generaattori}", "start", size=24, w=200)
    f.tex(390, yb + 14, r"\text{lämpö ympäristöön}", "middle", size=24, w=260)
    return f.svg()


def fi_bars():
    f = Fig("fy26-fi", 330, "Vaakapylväskaavio Suomen sähköntuotannosta vuonna 2024 energialähteittäin teravattitunteina (Tilastokeskus), "
            "mittakaavassa: ydinvoima 31, tuulivoima 20,2, vesivoima 14,1, bioperäiset polttoaineet 9,5, fossiiliset polttoaineet ja "
            "turve 3,4 ja aurinkosähkö 0,9. Ydinvoiman pylväs on noin kaksi viidesosaa kokonaistuotannosta 79,9.")
    f.tex(545, 316, r"E\ (\text{TWh})", "end", w=120)           # the quantity of the horizontal axis
    x0, per = 170, 10.5                 # 10 TWh = 105 units
    rows = [("ydinvoima", 31), ("tuulivoima", 20.2), ("vesivoima", 14.1), ("bioperäiset", 9.5), ("fossiiliset", 3.4), ("aurinko", 0.9)]
    for t in (10, 20, 30):
        f.line(x0 + t * per, 42, x0 + t * per, 262, RULE_LIGHT, 1.5)
    for i, (name, v) in enumerate(rows):
        y = 46 + 36 * i
        f.rect(x0, y, v * per, 26, HEAT_LIGHT, HEAT, 1.5, 3)
        f.tex(x0 - 10, y + 13, r"\text{" + name + "}", "end", size=24, w=150)
        lab = f"{v:g}".replace(".", "{,}")
        f.tex(x0 + v * per + 8, y + 13, lab, "start", size=24)
    f.arrow(x0, 262, x0 + 3 * 105 + 60, 262, INK, 2.5, 13)
    f.line(x0, 40, x0, 264, INK, 2.5)
    for t in (10, 20, 30):
        f.line(x0 + t * per, 262, x0 + t * per, 269, INK, 2)
        f.tex(x0 + t * per, 288, str(t), "middle", MUTED, size=24)
    f.tex(x0 - 10, 288, "0", "end", MUTED, size=24)
    return f.svg()


def unit_power():
    """Four power plants as points on one horizontal logarithmic axis (like fy2-2/tikapuut): each name with its small
    picture sits at the end of a leader from its own point, so name, value and place read as one thing."""
    f = Fig("fy26-up", 368, "Yksittäisten voimalaitosten tehot yhdellä vaakasuoralla logaritmisella akselilla, jossa jokainen väli on "
            "kymmenkertainen edelliseen: omakotitalon aurinkopaneelit noin 5 kW, tuulivoimala noin 5 MW, suuri vesivoimalaitos noin "
            "100 MW ja Olkiluoto 3 noin 1600 MW. Jokaisen laitoksen nimi on viiteviivan päässä oman pisteensä yläpuolella. Pisteen "
            "paikka kertoo tehon kymmenen potenssin, joten Olkiluoto 3:n teho on noin 320-kertainen tuulivoimalaan verrattuna, vaikka sen piste "
            "on vain kaksi ja puoli väliä oikeammalla.")
    x0, per, ya = 44, 78, 292           # one decade = 78 units, the axis starts at 10^3 W
    X = lambda p: x0 + (math.log10(p) - 3) * per
    for k in range(0, 7): f.line(x0 + k * per, 24, x0 + k * per, ya, RULE_LIGHT, 1.5)

    def panel(x, y):
        f.path(f"M{x},{y + 18} L{x + 10},{y} H{x + 40} L{x + 30},{y + 18} Z", WATER, INK, 1.75)
        for d in (10, 20): f.line(x + d, y + 18, x + d + 10, y, WHITE, 1.2)
        f.line(x + 5, y + 9, x + 35, y + 9, WHITE, 1.2)
    def turbine(x, y):
        f.path(f"M{x + 12},{y + 30} L{x + 14},{y + 8} H{x + 16} L{x + 18},{y + 30} Z", WHITE, INK, 1.5)
        for a in (90, 210, 330):
            f.line(x + 15, y + 8, x + 15 + 15 * math.cos(math.radians(a)), y + 8 - 15 * math.sin(math.radians(a)), INK, 2.2, cap="round")
        f.circle(x + 15, y + 8, 2.4, INK)
    def dam(x, y):
        f.rect(x, y + 8, 18, 20, WATER_LIGHT, None); f.path(f"M{x},{y + 8} H{x + 18}", stroke=WATER, w=2)
        f.path(f"M{x + 18},{y + 2} H{x + 26} L{x + 36},{y + 28} H{x + 18} Z", ALUMINIUM, INK, 1.75)
        f.path(f"M{x + 36},{y + 25} q6,3 12,0", stroke=WATER, w=2)
    def reactor(x, y):
        f.path(f"M{x + 2},{y + 30} V{y + 14} Q{x + 14},{y - 6} {x + 26},{y + 14} V{y + 30} Z", WHITE, INK, 1.75)
        f.rect(x + 26, y + 16, 20, 14, ALUMINIUM, INK, 1.75)

    # name, power, value label, the row of the label, its picture and the picture's width, text on the left or right
    rows = [("Olkiluoto 3", 1.6e9, "1600\\,\\text{MW}", 46, reactor, 48, "end"),          # rows 60 apart: a name and its value are 30 apart (a label is 29 high)
            ("omakotitalon aurinkopaneelit", 5e3, "5\\,\\text{kW}", 106, panel, 40, "start"),
            ("suuri vesivoimalaitos", 1e8, "100\\,\\text{MW}", 166, dam, 48, "end"),
            ("tuulivoimala", 5e6, "5\\,\\text{MW}", 226, turbine, 30, "end")]
    for name, p, lab, ly, icon, iw, side in rows:
        x = X(p)
        f.line(x, ya, x, ly + 16, MUTED, 1.25)
        icon(x - iw / 2, ly - 18)
        tx = x + iw / 2 + 8 if side == "start" else x - iw / 2 - 8
        f.tex(tx, ly - 11, r"\text{" + name + "}", side, size=24, w=300)
        f.tex(tx, ly + 19, lab, side, HEAT, size=24, w=120)
        f.circle(x, ya, 6.5, HEAT, WHITE, 2)
    f.arrow(x0, ya, x0 + 6 * per + 46, ya, INK, 2.5, 13)
    for k in range(0, 7):
        f.line(x0 + k * per, ya, x0 + k * per, ya + 7, INK, 2)
        f.tex(x0 + k * per, ya + 26, "10^{" + str(3 + k) + "}", "middle", MUTED, size=24, w=60)
    f.tex(x0 + 6 * per + 46, ya + 58, r"P\ (\text{W})", "end", size=24, w=80)
    f.tex(x0, ya + 58, r"\text{jokainen väli on 10-kertainen}", "start", MUTED, size=24, w=330)
    return f.svg()


# Kuvavaihtoehdot (work queue 61.6): one small picture per way of making electricity, for Ennuste (eniten sähköä) and Käsite 1 (säätövoima).
# The same frame (ground line and name below) in every option; the picture shows the plant only, no size, share or verdict.
def _plant_frame(fid, label, name):
    f = Fig(fid, 300, label)
    f.line(30, 232, 570, 232, INK, 3)
    f.tex(300, 272, r"\text{" + name + "}", "middle", w=420)
    return f


def opt_wind():
    f = _plant_frame("fy26-o-wind", "Vaihtoehto: tuulivoimala. Kaksi tuulivoimalaa, joiden roottorit pyörivät.", "tuulivoimala")
    H.wind_turbine(f, 220, 232, 150, 0.5, 1.35)
    H.wind_turbine(f, 410, 232, 120, 1.7, 1.1)
    return f.svg()


def opt_hydro():
    f = _plant_frame("fy26-o-hydro", "Vaihtoehto: vesivoimala. Pato pidättää vasemmalla vesialtaan, ja padon juurella oikealla on voimalaitosrakennus; vesi virtaa padon läpi voimalaitokseen.", "vesivoimala")
    f.rect(60, 120, 220, 112, WATER_LIGHT)
    f.path("M60,120 q18,-8 36,0 t36,0 t36,0 t36,0 t36,0 t36,0", stroke=WATER, w=3)
    f.path("M280,92 H338 L376,232 H280 Z", ALUMINIUM, INK, 3)
    f.rect(376, 172, 110, 60, SAND_LIGHT, INK, 3)
    f.path("M366,172 L431,138 L496,172 Z", IRON, INK, 3)
    f.rect(408, 194, 46, 38, GLASS, INK, 2)
    f.path("M280,186 H376", stroke=WATER, w=8)
    f.path("M486,222 q16,-6 32,0 t32,0", stroke=WATER, w=3)
    return f.svg()


def opt_nuclear():
    f = _plant_frame("fy26-o-nuclear", "Vaihtoehto: ydinvoimala meren rannalla. Pyöreä suojarakennus kupolikattoineen, sen vieressä turbiinirakennus ja kapea piippu.", "ydinvoimala")
    f.rect(40, 214, 150, 18, WATER_LIGHT)                                              # the sea the plant is cooled with
    f.path("M40,214 q12,-6 25,0 t25,0 t25,0 t25,0 t25,0 t25,0", stroke=WATER, w=3)
    f.line(190, 204, 190, 232, INK, 3)                                                  # the shore
    f.rect(428, 34, 14, 198, ALUMINIUM, INK, 3)                                        # the slim ventilation chimney
    f.rect(428, 52, 14, 10, HOT_LIGHT, INK, 1.5)
    f.rect(222, 116, 134, 116, ALUMINIUM, INK, 3)                                      # the round containment
    f.path("M222,116 C222,62 356,62 356,116 Z", WHITE, INK, 3)
    f.line(222, 134, 356, 134, INK, 2)
    f.path("M246,118 V220", stroke=WHITE, w=8)
    f.rect(356, 172, 170, 60, SAND_LIGHT, INK, 3)                                      # the turbine hall
    f.rect(350, 162, 182, 10, IRON, INK, 3)
    for k in range(5): f.rect(372 + k * 30, 188, 18, 20, GLASS, INK, 2)
    return f.svg()


def opt_fossil():
    f = _plant_frame("fy26-o-fossil", "Vaihtoehto: polttovoimala. Voimalaitosrakennus ja kaksi korkeaa savupiippua, joista nousee tummaa savua; rakennuksen vieressä on polttoainekasa.", "polttovoimala")
    f.path("M44,232 L84,184 H150 L190,232 Z", INK)
    f.rect(190, 136, 190, 96, IRON, INK, 3)
    for k in range(4): f.rect(206 + k * 44, 160, 28, 34, GLASS, INK, 2)
    for x in (400, 450):
        f.rect(x, 108, 24, 124, HOT_LIGHT, INK, 3)
        f.rect(x, 128, 24, 12, WHITE, INK, 1.5); f.rect(x, 166, 24, 12, WHITE, INK, 1.5)
    for x in (412, 462): H.smoke(f, x, 96, 0.45, INK, 0.55)          # one plume from each chimney
    return f.svg()


def opt_solar():
    f = _plant_frame("fy26-o-solar", "Vaihtoehto: aurinkopaneelit. Kolme vinoa aurinkopaneelia maassa ja kirkas aurinko vasemmassa yläkulmassa.", "aurinkopaneelit")
    H.sun(f, "fy26-o-solar", 82, 64, 30)
    for x in (170, 290, 410):
        f.path(f"M{x},218 L{x + 28},150 H{x + 110} L{x + 82},218 Z", WATER, INK, 3)
        for d in (27, 54): f.line(x + d, 218, x + d + 28, 150, WHITE, 2)
        f.line(x + 14, 184, x + 96, 184, WHITE, 2)
        f.line(x + 41, 218, x + 41, 232, INK, 4)
    return f.svg()

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, INK, IRON, WATER_LIGHT, fi


P_NOM, P_AVE = 5.0, 1.5                                  # MW; 1,5 MW is given in the Pysähdy after the paragraph (1,6 would be the later example's answer)
def _raw(t): return math.sin(7.3 * t + 1) + 0.7 * math.sin(17 * t + 2) + 0.5 * math.sin(31 * t) + 0.6 * math.sin(67 * t + 4)
N = 240
def series():
    """An invented wind-turbine power series 0…5 MW whose mean is exactly 1,5 MW (bisection on the offset)."""
    lo, hi = -5.0, 8.0
    for _ in range(60):
        off = (lo + hi) / 2
        v = [min(P_NOM, max(0.0, off + 1.9 * _raw(i / (N - 1)))) for i in range(N)]
        m = (sum(v) - (v[0] + v[-1]) / 2) / (N - 1)          # trapezium mean = area under the drawn line
        lo, hi = (off, hi) if m < P_AVE else (lo, off)
    return v, m
V, MEAN = series()
def wind():
    f = _fl.Fig("d2-wind", 480, "Kaavakuva keksitystä tuulivoimalan vuodesta: teho ajan funktiona vaihtelee nollan ja "
            "nimellistehon 5 MW (katkoviiva) välillä. Vaakaviiva näyttää keskitehon 1,5 MW. Keskitehon yläpuolelle "
            "jäävät alueet (oranssi) ovat pinta-alaltaan yhtä suuret kuin alapuolelle jäävät aukot (sininen), joten "
            "käyrän alle ja keskitehon viivan alle jää yhtä suuri pinta-ala, sama energia.")
    ax = _fl.Axes(f, (80, 300), (520, 40), x=(0, 1), y=(0, 5), xticks=[], yticks=[1, 2, 3, 4, 5], xlabel="", ylabel=r"P\ (\text{MW})")
    pts = [(i / (N - 1), v) for i, v in enumerate(V)]
    fine = []                                            # split the segments where the curve crosses the mean
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        fine.append((a, va))
        if (va - P_AVE) * (vb - P_AVE) < 0: fine.append((a + (b - a) * (P_AVE - va) / (vb - va), P_AVE))
    fine.append(pts[-1])
    ax.area([(0, P_AVE)] + [(t, max(v, P_AVE)) for t, v in fine] + [(1, P_AVE)], HEAT, 0.55)
    ax.area([(0, P_AVE)] + [(t, min(v, P_AVE)) for t, v in fine] + [(1, P_AVE)], COLD, 0.3)
    ax.line(pts, INK, 2.5)
    f.line(ax.x0, ax.Y(5), ax.x1, ax.Y(5), INK, 2.5, "10 7")
    ax.line([(0, P_AVE), (1, P_AVE)], HOT, 4)
    f.tex(300, 322, r"\text{aika (yksi vuosi), keksitty esimerkki} \rightarrow", "middle")
    f.line(90, 364, 150, 364, INK, 2.5, "10 7"); f.tex(164, 364, r"\text{nimellisteho } 5\,\text{MW}", "start")
    f.line(90, 400, 150, 400, HOT, 4); f.tex(164, 400, r"\text{keskiteho } 1{,}5\,\text{MW}", "start", HOT)
    f.rect(90, 424, 26, 22, HEAT_LIGHT, HEAT, 2); f.tex(126, 436, r"\text{ylitykset}", "start")
    f.rect(280, 424, 26, 22, COLD_LIGHT, COLD, 2); f.tex(316, 436, r"\text{vajeet}", "start")
    f.tex(90, 466, r"\text{ylitykset ja vajeet: yhtä suuri ala}", "start", size=24)
    return f.svg()
KUL = [11.3, 11.9, 12.6, 13.1, 12.7, 11.4, 10.8]; YDIN = 4.3; TUULI = [6.4, 5.1, 2.2, 0.4, 1.1, 3.6, 5.8]
KUL = [11.3, 11.9, 12.6, 13.1, 12.7, 11.4, 10.8]; YDIN = 4.3; TUULI = [6.4, 5.1, 2.2, 0.4, 1.1, 3.6, 5.8]
KUL = [11.3, 11.9, 12.6, 13.1, 12.7, 11.4, 10.8]; YDIN = 4.3; TUULI = [6.4, 5.1, 2.2, 0.4, 1.1, 3.6, 5.8]
MUU = [round(k - YDIN - t, 1) for k, t in zip(KUL, TUULI)]
def week():
    f = _fl.Fig("d2-week", 528, "Pinottu pylväskuva mittakaavassa: keksitty tammikuinen esimerkkiviikko, vuorokauden keskitehot gigawatteina. Jokaisen "
            "päivän pylvään korkeus on kulutus, ja se jakautuu ydinvoimaan (4,3 GW joka päivä), tuulivoimaan ja muulla "
            "tuotannolla katettavaan osaan. Muu tuotanto: ma 0,6, ti 2,5, ke 6,1, to 8,4, pe 7,3, la 3,5 ja su 0,7 GW. "
            "Torstaina tuulta on vähän ja muun tuotannon osuus suurin.")
    ax = _fl.Axes(f, (70, 390), (550, 60), x=(0, 7), y=(0, 14), xticks=[], yticks=[2, 4, 6, 8, 10, 12, 14],
              xlabel="", ylabel=r"P\ (\text{GW})")
    for i, day in enumerate(["ma", "ti", "ke", "to", "pe", "la", "su"]):
        x = ax.X(i + 0.5) - 24
        for lo, hi, col in ((0, YDIN, IRON), (YDIN, YDIN + TUULI[i], WATER_LIGHT), (YDIN + TUULI[i], KUL[i], HEAT_LIGHT)):
            f.rect(x, ax.Y(hi), 48, ax.Y(lo) - ax.Y(hi), col, INK, 2)
        f.tex(x + 24, ax.Y(KUL[i]) - 16, fi(MUU[i], 1), "middle", HOT, size=24)
        f.tex(x + 24, 414, r"\text{%s}" % day, "middle")
    for i, (col, lab) in enumerate(((HEAT_LIGHT, r"\text{muu tuotanto (luku pylvään päällä)}"), (WATER_LIGHT, r"\text{tuulivoima}"), (IRON, r"\text{ydinvoima}"))):
        y = 448 + i * 30
        f.rect(100, y - 11, 26, 22, col, INK, 2); f.tex(138, y, lab, "start", size=24)
    return f.svg()


def day_power():
    """Task figure: four power plants and the consumption of one summer day (example data)."""
    f = _fl.Fig("fy26-day", 640, "Esimerkkiaineisto yhden kesävuorokauden ajalta. Ylemmässä kuvaajassa neljän voimalan teho: voimala 1 on "
            "koko vuorokauden tasan 900 MW. Voimala 2 on yöllä 0, nousee aamulla, on suurimmillaan keskipäivällä noin 300 MW ja laskee "
            "illalla nollaan. Voimala 3 on yöllä 200 MW ja nousee aamulla ja illalla 600 MW:iin. Voimala 4 vaihtelee epäsäännöllisesti "
            "välillä 50–400 MW. Alemmassa kuvaajassa on sähkön kulutus, jossa on huiput aamulla ja illalla.")
    X = [0, 6, 12, 18, 24]
    ax = _fl.Axes(f, (80, 330), (520, 50), x=(0, 24), y=(0, 1000), xticks=X, yticks=[200, 400, 600, 800, 1000],
                  xlabel=r"t\ (\text{h})", ylabel=r"P\ (\text{MW})", xfmt=lambda v: "", arrow_room=20)
    solar = lambda t: 300 * math.sin(math.pi * (t - 5) / 16) ** 1.4 if 5 < t < 21 else 0
    reg = lambda t: min(600, 200 + 420 * (math.exp(-((t - 8) / 1.7) ** 2) + math.exp(-((t - 18.5) / 1.9) ** 2)))
    pts4 = [(0, 260), (1.5, 340), (3, 190), (4, 230), (5.5, 80), (7, 160), (9, 120), (10.5, 370), (12, 300), (13.5, 400),
            (15, 210), (16, 260), (17.5, 50), (19, 130), (20.5, 100), (22, 320), (23, 250), (24, 290)]
    ax.line([(0, 900), (24, 900)], INK, 4)
    ax.curve(solar, 0, 24, HOT, 4, 240, "12 6")
    ax.curve(reg, 0, 24, COLD, 4, 240)
    ax.line(pts4, GOOD, 3.5, "3 6")
    f.tex(ax.X(3), ax.Y(900) - 20, "1", "middle", w=30)
    f.tex(ax.X(9.6), ax.Y(60), "2", "middle", HOT, w=30, bg=True)
    f.tex(ax.X(8), ax.Y(600) - 20, "3", "middle", COLD, w=30)
    f.tex(ax.X(13.6), ax.Y(450), "4", "middle", GOOD, w=30)
    for t in X[1:]: f.tex(ax.X(t), 356, str(t), "middle")
    ax2 = _fl.Axes(f, (80, 580), (520, 430), x=(0, 24), y=(0, 2000), xticks=X, yticks=[1000, 2000],
                   xlabel=r"t\ (\text{h})", ylabel=r"P\ (\text{MW})", xfmt=lambda v: fi(v), arrow_room=20)
    use = lambda t: 1300 + 500 * math.exp(-((t - 8) / 2.2) ** 2) + 580 * math.exp(-((t - 18.5) / 2.6) ** 2) + 330 * math.exp(-((t - 13) / 3.5) ** 2)
    ax2.curve(use, 0, 24, IRON, 4, 240)
    f.tex(ax2.X(12), ax2.Y(700), r"\text{sähkön kulutus}", "middle", w=240, bg=True)
    return f.svg()


FIGURES = {"day-power": day_power, "wind": wind, "week": week, "hero": hero, "plants": plants, "fi-bars": fi_bars, "unit-power": unit_power,
           "opt-wind": opt_wind, "opt-hydro": opt_hydro, "opt-nuclear": opt_nuclear, "opt-fossil": opt_fossil, "opt-solar": opt_solar}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "day-power": "safe: four numbered power curves (MW) and the consumption curve over one day, no source names or classes",
    "fi-bars": "safe: the 2024 production of each source printed at its bar (TWh); the total 79,9 TWh is only in the description, shares are not shown",
    "opt-wind": "safe: one option of Ennuste (eniten sähköä) and Käsite 1 (säätövoima), a wind plant picture only, no size, share or verdict",
    "opt-hydro": "safe: one option of Ennuste (eniten sähköä) and Käsite 1 (säätövoima), a hydro plant picture only, no size, share or verdict",
    "opt-nuclear": "safe: one option of Ennuste (eniten sähköä) and Käsite 1 (säätövoima), a nuclear plant picture only, no size, share or verdict",
    "opt-fossil": "safe: one option of Ennuste (eniten sähköä) and Käsite 1 (säätövoima), a fossil-fuel plant picture only, no size, share or verdict",
    "opt-solar": "safe: one option of Ennuste (eniten sähköä) and Käsite 1 (säätövoima), a solar panel picture only, no size, share or verdict",
}
