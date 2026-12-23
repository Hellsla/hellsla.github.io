"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The page's raster artwork is
embedded in the drawing (a slide lives one folder down, so the page's relative href would not resolve) and gets labels
of its own, large enough for a classroom. Colours as in the page's figures (figlib)."""
import base64
import math
import pathlib
import re
import importlib.util
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT,
                    ALUMINIUM, METAL_EDGE, IRON, ICE, ICE_EDGE, WATER_LIGHT, WATER, GLASS, SAND_LIGHT, GOOD, GOOD_LIGHT)

PICS = pathlib.Path(__file__).resolve().parents[3] / "assets/pics/fy3"


def pic(f, name, x, y, w, h, clip):
    """The artwork cut to the rectangle `clip` (x, y, w, h): a nested <svg> keeps its own frame line off the slide."""
    data = base64.b64encode((PICS / f"fy3-16-{name}.webp").read_bytes()).decode()
    cx, cy, cw, ch = clip
    f.add(f'<svg x="{cx}" y="{cy}" width="{cw}" height="{ch}" viewBox="{cx} {cy} {cw} {ch}"><image href="data:image/webp;base64,{data}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" preserveAspectRatio="none"/></svg>')


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """A group that appears together with the slide's step of the same name."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def box(f, x, y, w, h, fill, stroke=INK, rx=14):
    f.rect(x, y, w, h, fill, stroke, 3, rx)


def title():
    f = Fig("kal16-title", 600, "Helteinen rantapiknik: avoin kylmälaukku, jossa on jääpussi ja juomapulloja.", width=1200)
    pic(f, "hero", 0, 0, 1200, 600, (300, 6, 620, 588))
    # a sun of its own: the artwork's sun is outside the crop that fills the tall box of the title slide
    f.circle(830, 90, 56, HEAT_LIGHT, HEAT, 6)
    return crop(f.svg(), 300, 6, 620, 588)


# ---------- the four predictions: temperature inside the bag against time ----------
def _graph(name, desc, pts):
    f = Fig(f"kal16-opt-{name}", 460, desc, width=330, size=34)
    y0, ytop = 300, 90
    f.line(60, y0, 316, y0, MUTED, 2, "8 6")
    f.arrow(60, 430, 60, ytop - 40, INK, 4, 18)
    f.arrow(60, 430, 322, 430, INK, 4, 18)
    f.tex(84, ytop - 32, "T", "start", INK, 36, 40)
    f.tex(316, 402, "t", "end", INK, 36, 40)
    f.tex(52, y0, r"0\,{}^\circ\text{C}", "end", INK, 32, 80)
    d = "M" + " L".join(f"{60 + 240 * a:.1f},{y0 - b:.1f}" for a, b in pts)
    f.path(d, "none", HOT, 6)
    return crop(f.svg(), -30, 20, 362, 440)


def opt_a(): return _graph("a", "Lämpötila nousee heti 0 asteesta.", [(i / 40, 190 * (1 - math.exp(-1.6 * i / 40))) for i in range(41)])
def opt_b(): return _graph("b", "Lämpötila pysyy 0 asteessa koko ajan.", [(0, 0), (1, 0)])
def opt_c(): return _graph("c", "Lämpötila pysyy ensin 0 asteessa ja nousee sitten.", [(0, 0), (.5, 0)] + [(.5 + i / 80, 170 * (1 - math.exp(-2.6 * i / 40))) for i in range(41)])
def opt_d(): return _graph("d", "Lämpötila laskee ensin alle 0 asteen ja nousee sitten.", [(i / 60, -90 * math.sin(math.pi * i / 36) if i <= 36 else 190 * (1 - math.exp(-1.8 * (i - 36) / 24))) for i in range(61)])


def ledger():
    f = Fig("kal16-ledger", 470, "Energiakirjanpito: lähteestä, eli tehosta tai kuumemmasta kappaleesta, energia siirtyy kohteeseen, jossa se nostaa lämpötilaa tai muuttaa olomuotoa.", size=34)
    f.tex(130, 30, r"\text{lähde}", "middle", HOT, 40, 160)
    f.tex(470, 30, r"\text{kohde}", "middle", COLD, 40, 160)
    box(f, 10, 80, 240, 130, "#fdeee6", HOT)
    f.tex(130, 120, r"\text{teho}", "middle", INK, 34, 200); f.tex(130, 168, "Pt", "middle", INK, 40, 120)
    box(f, 10, 300, 240, 130, "#fdeee6", HOT)
    f.tex(130, 340, r"\text{kuumempi}", "middle", INK, 34, 220); f.tex(130, 388, r"\text{kappale}", "middle", INK, 34, 220)
    box(f, 350, 80, 240, 130, "#e7f2fc", COLD)
    f.tex(470, 120, r"\text{lämpötila}", "middle", INK, 34, 220); f.tex(470, 168, r"\text{muuttuu}", "middle", INK, 34, 220)
    box(f, 350, 300, 240, 130, "#e7f2fc", COLD)
    f.tex(470, 340, r"\text{olomuoto}", "middle", INK, 34, 220); f.tex(470, 388, r"\text{muuttuu}", "middle", INK, 34, 220)
    for y1 in (145, 365):
        for y2 in (145, 365):
            f.arrow(258, y1, 342, y2, HEAT, 7, 22)
    return f.svg()


def bars():
    """To scale: 334 kJ and 335 kJ (4190 J/(kg K) * 80 K)."""
    f = Fig("kal16-bars", 480, "Pylväät samassa mittakaavassa: yhden kilogramman jään sulattaminen vaatii 334 kJ. Toinen pylväs on veden lämmittäminen.", size=34)
    base, k = 390, 0.9
    f.tex(300, -5, r"m = 1{,}0\,\text{kg}", "middle", INK, 38, 300)
    f.rect(90, base - 334 * k, 150, 334 * k, ICE, INK, 3, 4)
    f.tex(165, base - 334 * k - 30, r"334\,\text{kJ}", "middle", INK, 36, 190)
    f.tex(165, base + 40, r"\text{jää sulaa}", "middle", INK, 36, 210)
    f.rect(360, base - 334.5 * k, 150, 334.5 * k, "none", MUTED, 3, 4, 'stroke-dasharray="10 8"')
    f.tex(435, 240, "?", "middle", MUTED, 46, 60)
    f.tex(435, base + 40, r"\text{vesi lämpenee}", "middle", INK, 36, 270)
    f.line(50, base, 560, base, INK, 4)
    def answer():
        f.rect(360, base - 335 * k, 150, 335 * k, HEAT_LIGHT, INK, 3, 4)
        f.tex(435, base - 335 * k - 30, r"335\,\text{kJ}", "middle", INK, 36, 190)
        f.tex(435, 240, r"+80\,\text{K}", "middle", INK, 40, 140)
    step(f, "v", answer)
    return crop(f.svg(), 0, -40, 600, 510)


def curve():
    f = Fig("kal16-curve", 500, "Kaaviokuva veden lämpötilasta tuodun energian funktiona: jää lämpenee, sulaa vakiolämpötilassa, vesi lämpenee ja höyrystyy vakiolämpötilassa. Ei mittakaavassa.", size=34)
    f.arrow(90, 450, 90, 20, INK, 3.5, 18); f.arrow(90, 450, 590, 450, INK, 3.5, 18)
    f.tex(106, 34, "T", "start", INK, 38, 40)
    f.tex(590, 482, r"\text{tuotu energia}", "end", INK, 32, 260)
    for y, t in ((330, r"0\,{}^\circ\text{C}"), (130, r"100\,{}^\circ\text{C}")):
        f.line(90, y, 570, y, RULE, 2, "7 6")
        f.tex(82, y, t, "end", INK, 30, 110)
    f.path("M90,400 L110,330", "none", COLD, 7)
    f.path("M110,330 H230", "none", HOT, 7)
    f.path("M230,330 L340,130", "none", COLD, 7)
    f.path("M340,130 H560", "none", HOT, 7)
    f.tex(116, 405, "cm\\Delta T", "start", COLD, 34, 140)
    f.tex(170, 295, "sm", "middle", HOT, 38, 80)
    f.tex(305, 260, "cm\\Delta T", "start", COLD, 34, 140)
    f.tex(450, 96, "rm", "middle", HOT, 38, 80)
    f.tex(170, 362, r"\text{sulaa}", "middle", INK, 32, 110)
    f.tex(450, 165, r"\text{höyrystyy}", "middle", INK, 32, 200)
    f.tex(330, 30, r"\text{ei mittakaavassa}", "middle", MUTED, 32, 270)
    return crop(f.svg(), -35, 0, 635, 500)


def sauna():
    f = Fig("kal16-sauna", 500, "Saunan kiuas: löylyvesi höyrystyy kuumilla kivillä, ja höyry tiivistyy iholle.", size=34)
    f.rect(0, 0, 600, 500, "#f4e7cf", None, 0, 16)
    for x in range(75, 600, 75): f.line(x, 6, x, 494, "#e3cfa6", 3)
    box(f, 30, 330, 250, 140, IRON, INK, 10)
    for cx, cy, r in ((70, 322, 34), (130, 316, 40), (195, 320, 36), (248, 326, 30), (100, 285, 30), (165, 278, 34), (222, 290, 28)):
        f.circle(cx, cy, r, "#8d8178", INK, 3)
    f.tex(155, 412, r"\text{kivet}", "middle", WHITE, 40, 160)
    for x in (80, 150, 220):
        f.path(f"M{x},238 q-24,-26 0,-52 q24,-26 0,-52", "none", METAL_EDGE, 7)
    f.arrow(245, 165, 385, 215, METAL_EDGE, 9, 28)
    # shoulder and head of a bather
    f.circle(480, 190, 58, "#f0c9a6", INK, 3)
    f.path("M400,500 V330 Q405,262 480,262 Q560,262 566,330 V500 Z", "#f0c9a6", INK, 3)
    for cx, cy in ((436, 310), (470, 345), (425, 375), (505, 300)):
        f.circle(cx, cy, 9, WATER_LIGHT, WATER, 2.5)
    f.tex(485, 440, r"\text{iho}", "middle", INK, 40, 100)
    def absorbs():
        f.tex(22, 50, r"\text{höyrystyy: sitoo }rm", "start", COLD, 34, 340)
    def releases():
        f.tex(585, 100, r"\text{tiivistyy: vapauttaa }rm", "end", HOT, 34, 390)
    step(f, "v", absorbs); step(f, "v", releases)
    return f.svg()


def enough():
    f = Fig("kal16-enough", 500, "Päätöskaavio: jos energia riittää vain osaan sulamisesta, lämpötila on sulamispiste; jos energiaa jää yli, lämpötila alkaa nousta.", size=34)
    box(f, 100, 10, 400, 130, "#fdf6e3")
    f.tex(300, 50, r"\text{riittääkö energia}", "middle", INK, 36, 380)
    f.tex(300, 100, r"\text{koko sulamiseen?}", "middle", INK, 36, 380)
    f.arrow(200, 145, 145, 250, INK, 5, 20); f.arrow(400, 145, 455, 250, INK, 5, 20)
    f.tex(140, 190, r"\text{ei}", "end", INK, 36, 60)
    f.tex(465, 190, r"\text{yli}", "start", INK, 36, 70)
    box(f, 5, 260, 285, 220, "#e7f2fc", COLD)
    f.tex(147, 310, r"\text{osa sulaa,}", "middle", INK, 34, 270)
    f.tex(147, 370, r"\text{lämpötila on}", "middle", INK, 34, 270)
    f.tex(147, 430, r"\text{sulamispiste}", "middle", INK, 34, 270)
    box(f, 310, 260, 285, 220, "#fdeee6", HOT)
    f.tex(452, 310, r"\text{kaikki sulaa,}", "middle", INK, 34, 270)
    f.tex(452, 370, r"\text{loppu energia}", "middle", INK, 34, 270)
    f.tex(452, 430, r"\text{lämmittää}", "middle", INK, 34, 270)
    return f.svg()


def mix():
    """Left: the insulated vessel. Right, with the answer: 126 kJ against 334 kJ, to scale."""
    f = Fig("kal16-mix", 500, "Eristetty astia, jossa on 1,0 kg jäätä ja 1,5 kg 20-asteista vettä.", size=34)
    f.path("M20,90 H270 V440 Q270,465 245,465 H45 Q20,465 20,440 Z", GLASS, INK, 8)
    f.rect(32, 190, 226, 262, WATER_LIGHT, None, 0, 10)
    for x, y in ((48, 165), (150, 180), (92, 240)):
        f.rect(x, y, 82, 72, ICE, ICE_EDGE, 3.5, 12)
    f.tex(145, 45, r"\text{eristetty astia}", "middle", INK, 34, 270)
    f.tex(145, 355, r"1{,}5\,\text{kg},\ 20\,{}^\circ\text{C}", "middle", INK, 30, 225)
    f.tex(145, 415, r"\text{jää }1{,}0\,\text{kg}", "middle", INK, 34, 220)
    base, k = 400, 0.95
    f.line(305, base, 595, base, INK, 4)
    f.tex(375, base + 35, r"\text{vesi}", "middle", INK, 32, 110)
    f.tex(375, base + 75, r"\text{antaa}", "middle", INK, 32, 120)
    f.tex(525, base + 35, r"\text{jää}", "middle", INK, 32, 110)
    f.tex(525, base + 75, r"\text{vaatii}", "middle", INK, 32, 120)
    def answer():
        f.rect(325, base - 126 * k, 100, 126 * k, HEAT_LIGHT, INK, 3, 4)
        f.tex(375, base - 126 * k - 28, r"126\,\text{kJ}", "middle", INK, 32, 130)
        f.rect(475, base - 334 * k, 100, 334 * k, ICE, INK, 3, 4)
        f.tex(525, base - 334 * k - 28, r"334\,\text{kJ}", "middle", INK, 32, 130)
    step(f, "v", answer)
    return f.svg()


def _bag(f, x=130, y=90, w=340, h=300):
    f.path(f"M{x + 100},{y - 8} Q{x + w / 2},{y - 68} {x + w - 100},{y - 8}", "none", INK, 7)
    f.rect(x, y, w, h, COLD, INK, 4, 22)
    f.rect(x + 24, y + 24, w - 48, h - 48, "#eef5f9", INK, 3, 10)
    bx, by = x + 24, y + h - 24
    f.rect(bx + 16, by - 96, 140, 86, ICE, ICE_EDGE, 3.5, 12)
    for px in (bx + 180, bx + 234):
        f.path(f"M{px + 12},{by - 108} v-30 h16 v30 q14,8 14,26 v66 q0,8 -8,8 h-28 q-8,0 -8,-8 v-66 q0,-18 14,-26 Z", WATER_LIGHT, INK, 3)


def bag():
    f = Fig("kal16-bag", 460, "Kylmälaukku poikkileikkauksena: lämpöteho P virtaa seinien läpi sisään, ja sisällä on 0 astetta niin kauan kuin jäätä on.", size=36)
    _bag(f)
    for x1, x2 in ((15, 140), (585, 460)):
        f.block_arrow(x1, 215, x2, 215, HEAT, 22, 52, 38)
    f.tex(60, 165, "P", "middle", HOT, 46, 60); f.tex(540, 165, "P", "middle", HOT, 46, 60)
    f.tex(300, 160, r"0\,{}^\circ\text{C}", "middle", COLD, 42, 160)
    f.tex(300, 425, r"\text{ulkona lämpimämpää}", "middle", HOT, 36, 420)
    return f.svg()


def bag_data():
    f = Fig("kal16-bagdata", 540, "Esimerkin kylmälaukku: ulkona 24 astetta, seinien ala 0,90 neliömetriä ja U-arvo 1,6, sisällä 1,2 kg jäätä ja 0,75 kg juomaa.", size=34)
    f.tex(300, 25, r"\text{ulkona }24\,{}^\circ\text{C}", "middle", HOT, 40, 340)
    _bag(f, 130, 125, 340, 290)
    f.tex(300, 176, r"A = 0{,}90\,\text{m}^2", "middle", INK, 30, 260)
    f.tex(300, 224, r"U = 1{,}6\,\text{W/(m}^2\text{K)}", "middle", INK, 30, 280)
    f.tex(135, 460, r"\text{jää }1{,}2\,\text{kg}", "middle", COLD, 34, 240)
    f.tex(135, 508, r"0\,{}^\circ\text{C}", "middle", COLD, 34, 130)
    f.tex(450, 460, r"\text{juoma }0{,}75\,\text{kg}", "middle", INK, 34, 290)
    f.tex(450, 508, r"18\,{}^\circ\text{C}", "middle", INK, 34, 130)
    return f.svg()


def split():
    """The melting energy 401 kJ split to scale: 56,6 kJ from the drinks, 344 kJ through the walls."""
    f = Fig("kal16-split", 500, "Jään sulattamiseen kuluva 400,8 kJ jaettuna mittakaavassa: juomista 57 kJ ja seinien läpi 344 kJ.", size=34)
    base, k = 460, 0.95
    f.tex(300, 30, r"sm_\text{jää} = 400{,}8\,\text{kJ}", "middle", INK, 40, 380)
    top = base - 400.8 * k
    f.rect(70, top, 180, 344.2 * k, HEAT_LIGHT, INK, 3)
    f.rect(70, top + 344.2 * k, 180, 56.6 * k, COLD_LIGHT, INK, 3)
    y1 = top + 344.2 * k / 2
    f.tex(280, y1 - 28, r"\text{seinien läpi}", "start", INK, 36, 300)
    f.tex(280, y1 + 28, r"UA\Delta T_\text{u}\,t", "start", HOT, 40, 300)
    y2 = base - 56.6 * k / 2
    f.tex(280, y2 - 36, r"\text{juomista}", "start", INK, 36, 300)
    f.tex(280, y2 + 16, r"cm_\text{j}\Delta T_\text{j}", "start", COLD, 40, 300)
    return f.svg()


def after():
    """The example's bag: t0 = 2,8 h, then a rise towards 24 degrees (C/UA = 8170/1,44 s)."""
    f = Fig("kal16-after", 500, "Esimerkin kylmälaukun sisälämpötila ajan funktiona: 0 astetta noin 2,8 tuntia, kun jää sulaa.", size=32)
    ax = Axes(f, (90, 420), (480, 50), x=(0, 6), y=(0, 30), xticks=[2, 4, 6], yticks=[10, 20, 30], xlabel=r"t\ (\text{h})", ylabel=r"T\ (^\circ\text{C})")
    t0, tau = 9961 / 3600, 8170.5 / 1.44 / 3600
    ax.line([(0, 24), (6, 24)], MUTED, 2.5, dash="9 7")
    ax.line([(0, 0), (t0, 0)], COLD, 8)
    f.tex(ax.X(3.6), ax.Y(26.7), r"\text{ulkona }24\,{}^\circ\text{C}", "middle", MUTED, 32, 250)
    f.tex(ax.X(1.2), ax.Y(0) - 32, r"\text{jää sulaa}", "middle", COLD, 32, 180)
    def rise():
        ax.line([(t0 + (6 - t0) * i / 60, 24 * (1 - math.exp(-(6 - t0) * i / 60 / tau))) for i in range(61)], HOT, 8)
        f.tex(ax.X(5.05), ax.Y(3.5), r"\text{vesi lämpenee}", "middle", HOT, 32, 250)
    step(f, "v", rise)
    return f.svg()


def cooling():
    f = Fig("kal16-cool", 400, "Moottorin jäähdytyspiiri: neste ottaa moottorista lämpötehon P, lämpenee ja luovuttaa saman tehon jäähdyttimessä ilmaan.", size=34)
    pic(f, "cooling-circuit", 0, 0, 600, 347.5, (70, 40, 515, 260))
    f.tex(150, 318, r"\text{moottori}", "middle", INK, 34, 200)
    f.tex(450, 318, r"\text{jäähdytin}", "middle", INK, 34, 220)
    f.tex(118, 227, "P", "start", WHITE, 42, 50)
    f.tex(526, 110, "P", "start", INK, 42, 50)
    f.tex(300, 76, "T_2", "middle", HOT, 40, 80)
    f.tex(260, 250, "T_1", "middle", COLD, 40, 80)
    f.tex(300, 162, "m/t", "middle", INK, 40, 110)
    return crop(f.svg(), 70, 40, 515, 302)


def everyday():
    f = Fig("kal16-everyday", 520, "Kolme arjen tilannetta: saunan kiuas, kylmälaukku ja moottorin jäähdytys. Kaikissa sama energiakirjanpito.", size=34)
    for y, fill in ((5, "#f4e7cf"), (180, "#e7f2fc"), (355, "#eceef1")):
        f.rect(10, y, 580, 160, fill, INK, 3, 16)
    # sauna stove
    f.rect(50, 100, 130, 50, IRON, INK, 3, 6)
    for cx, cy in ((72, 92), (112, 86), (154, 93)): f.circle(cx, cy, 22, "#8d8178", INK, 3)
    for x in (80, 115, 150): f.path(f"M{x},60 q-12,-10 0,-21 q12,-11 0,-22", "none", METAL_EDGE, 5)
    f.tex(230, 85, r"\text{sauna}", "start", INK, 40, 200)
    # cool bag
    f.path("M80,218 Q115,188 150,218", "none", INK, 5)
    f.rect(55, 220, 120, 100, COLD, INK, 3, 12); f.rect(55, 255, 120, 16, WHITE)
    f.tex(230, 260, r"\text{kylmälaukku}", "start", INK, 40, 300)
    # engine
    f.rect(55, 390, 60, 90, IRON, INK, 3, 6); f.rect(155, 390, 40, 90, ALUMINIUM, INK, 3, 4)
    f.line(115, 410, 155, 410, HOT, 10); f.line(115, 460, 155, 460, COLD, 10)
    f.tex(230, 435, r"\text{auton jäähdytys}", "start", INK, 40, 350)
    return f.svg()


FIGURES = {"title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "ledger": ledger, "bars": bars,
           "curve": curve, "sauna": sauna, "enough": enough, "mix": mix, "bag": bag, "bag-data": bag_data, "split": split,
           "after": after, "cooling": cooling, "everyday": everyday}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("mix", (14, 0, 0, 0)),):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
