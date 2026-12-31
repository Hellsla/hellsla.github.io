"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-6` writes them into lesson.md.
Apparatus drawings are simplified and say so where needed. No labels that look like element symbols."""
import math
from figlib import (Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, IRON)
import herolib as H

VIOLET = "#7048e8"


def grains(f, x0, x1, y0, y1, k0=1, step=11, fill=SAND, edge=GRAIN, r=5):
    """Sand grains filling a rectangle, staggered with a small jitter."""
    row, y = 0, y1 - r
    while y >= y0 + r:
        x, col = x0 + r + (step / 2) * (row % 2), 0
        while x <= x1 - r:
            k = k0 * 1000 + row * 40 + col
            f.circle(x + (H.rnd(k, 3) - 0.5) * 3, y + (H.rnd(k + 500, 3) - 0.5) * 3, r, fill, edge, 1.5)
            x += step
            col += 1
        y -= step * 0.85
        row += 1


def filings(f, x0, x1, y0, y1, count, seed=2):
    """Iron filings: short dark strokes."""
    for i in range(count):
        x = x0 + H.rnd(i, seed) * (x1 - x0)
        y = y0 + H.rnd(i + 50, seed) * (y1 - y0)
        a = H.rnd(i + 100, seed) * math.pi
        f.line(x - 5 * math.cos(a), y - 5 * math.sin(a), x + 5 * math.cos(a), y + 5 * math.sin(a), IRON, 3.5, cap="round")


def beaker(f, x, y, w, h, level=None, liquid=WATER_LIGHT, rim=True):
    """A glass beaker with its top left corner at (x, y); `level` = height of the liquid from the bottom."""
    d = f"M{x},{y} L{x},{y + h - 12} Q{x},{y + h} {x + 12},{y + h} L{x + w - 12},{y + h} Q{x + w},{y + h} {x + w},{y + h - 12} L{x + w},{y}"
    f.path(d + " Z", GLASS)
    if level:
        top = y + h - level
        f.path(f"M{x + 2},{top} L{x + w - 2},{top} L{x + w - 2},{y + h - 12} Q{x + w - 2},{y + h - 2} {x + w - 12},{y + h - 2} "
               f"L{x + 12},{y + h - 2} Q{x + 2},{y + h - 2} {x + 2},{y + h - 12} Z", liquid)
        f.line(x + 2, top, x + w - 2, top, WATER, 2)
    f.path(d, stroke=INK, w=3)
    if rim:
        f.line(x - 7, y, x + 4, y, INK, 3)
        f.line(x + w - 4, y, x + w + 7, y, INK, 3)


def flame(f, cx, base, h=46):
    f.path(f"M{cx - 16},{base} C{cx - 22},{base - h * 0.5} {cx - 2},{base - h * 0.55} {cx},{base - h} "
           f"C{cx + 6},{base - h * 0.55} {cx + 22},{base - h * 0.5} {cx + 16},{base} Z", HEAT, INK, 2)
    f.path(f"M{cx - 7},{base} C{cx - 8},{base - h * 0.3} {cx},{base - h * 0.3} {cx},{base - h * 0.45} "
           f"C{cx + 1},{base - h * 0.3} {cx + 8},{base - h * 0.3} {cx + 7},{base} Z", HEAT_LIGHT, None)


def label_line(f, x1, y1, x2, y2):
    f.line(x1, y1, x2, y2, MUTED, 2)
    f.circle(x2, y2, 4, MUTED)


def hero():
    f = Fig("ke16-hero", 600, "Kuvitus: aurinkoisella rannalla on meri, merivettä haihduttavia matalia altaita ja altaiden reunoilla valkoisia "
            "suolakasoja. Etualalla pöydällä on lasillinen kirkasta vettä.", width=1200, hero=True)
    H.grad(f, "ke16h-sky", "#a5d8ff", "#eef5f9")
    H.grad(f, "ke16h-sea", WATER_LIGHT, WATER)
    f.rect(0, 0, 1200, 600, "#f6f1e6")
    f.rect(0, 0, 1200, 270, "url(#ke16h-sky)")
    H.sun(f, "ke16h", 1040, 100, 56)
    H.cloud(f, 250, 90, 1.0)
    f.rect(0, 225, 1200, 90, "url(#ke16h-sea)")
    for k in range(9):
        x = 60 + 135 * k
        f.path(f"M{x},{258 + 24 * (k % 2)} q20,-10 40,0 t40,0", stroke=WHITE, w=4, extra='stroke-linecap="round"')
    f.rect(0, 310, 1200, 290, SAND_LIGHT)
    for x, w, fill in ((80, 300, "#a9d1f0"), (420, 300, "#d0e6fb"), (760, 300, "#f2a69c")):
        f.path(f"M{x + 40},340 H{x + w - 40} L{x + w},450 H{x} Z", fill, INK, 3)
    for cx in (130, 250, 500, 620, 860, 980):
        f.path(f"M{cx - 34},462 Q{cx},392 {cx + 34},462 Z", WHITE, METAL_EDGE, 2.5)
    for x in (90, 1084):
        f.rect(x, 528, 26, 60, SAND_DARK, INK, 3)
    f.rect(40, 498, 1120, 34, SAND, INK, 3, 8)
    beaker(f, 676, 350, 128, 148, 108)
    f.path("M694,364 L694,468", stroke=WHITE, w=9, extra='stroke-linecap="round" stroke-opacity="0.8"')
    return f.svg()


def suodatus():
    f = Fig("ke16-suodatus", 450, "Suodatus: suppilossa on kartioksi taitettu suodatinpaperi. Seosta kaadetaan paperille keitinlasista. "
            "Kiinteä hiekka jää paperille sakaksi, ja kirkas neste valuu suppilon läpi alla olevaan keitinlasiin suodokseksi.")
    beaker(f, 210, 290, 150, 130, 62)
    f.path("M220,130 L285,245 L285,300 M350,130 L285,245", stroke=INK, w=3)
    f.path("M220,130 L285,245 L350,130 Z", GLASS, INK, 3)
    f.path("M228,128 L285,230 L342,128", WHITE, INK, 2)
    grains(f, 266, 306, 178, 212, 2)
    f.line(285, 250, 285, 300, COLD, 4, cap="round")
    f.circle(285, 318, 5, WATER)
    # a beaker tilted over the funnel: the stream leaves its lip, the liquid surface is level
    lx, ly = 250, 105
    pour = "M205,27 L140,65 Q133,69 137,76 L172,137 Q176,144 183,141 L250,105"
    f.path(pour + " Z", GLASS)
    f.path("M248,106 L182,140 Q177,141 174,136 L157,106 Z", SAND_LIGHT)
    for x, y in ((178, 132), (190, 128), (172, 121), (184, 117), (201, 122), (169, 112)):
        f.circle(x, y, 5, SAND, GRAIN, 1.5)
    f.path(pour, stroke=INK, w=3)
    f.path(f"M{lx},{ly} Q{lx + 30},{ly + 6} 280,172", stroke=GRAIN, w=7, extra='stroke-linecap="round"')
    label_line(f, 415, 85, 340, 133); f.tex(420, 80, r"\text{suppilo}", "start", w=120)
    label_line(f, 388, 140, 315, 158); f.tex(392, 135, r"\text{suodatinpaperi}", "start", w=205)
    label_line(f, 415, 205, 296, 200); f.tex(420, 205, r"\text{sakka}", "start", w=100)
    label_line(f, 415, 385, 345, 385); f.tex(420, 385, r"\text{suodos}", "start", w=100)
    f.tex(105, 34, r"\text{seos}", "middle", w=100)
    return f.svg()


def dekantointi_draw(f, x0, y0):
    """A beaker tilted: clear liquid flows off and the sediment stays at the bottom; (x0, y0) is the pivot."""
    f.add(f'<g transform="rotate(52 {x0 + 70} {y0 + 70})">')
    beaker(f, x0, y0, 140, 140, None, rim=False)
    f.add('</g>')
    ax, ay = x0 + 70, y0 + 70

    def rot(px, py):
        a = math.radians(52)
        dx, dy = px - ax, py - ay
        return ax + dx * math.cos(a) - dy * math.sin(a), ay + dx * math.sin(a) + dy * math.cos(a)
    lip = rot(x0 + 140, y0)
    # liquid: the part of the tilted beaker below the lip level
    lvl = lip[1]
    lo = [rot(x0 + 12, y0 + 137), rot(x0 + 128, y0 + 137), rot(x0 + 137, y0 + 128)]
    t = (lvl - lo[0][1]) / (lo[1][1] - lo[0][1])
    left = lo[0][0] + t * (lo[1][0] - lo[0][0])
    f.path(f"M{lip[0]:.0f},{lvl:.0f} L{lo[2][0]:.0f},{lo[2][1]:.0f} L{lo[1][0]:.0f},{lo[1][1]:.0f} L{left:.0f},{lvl:.0f} Z", WATER_LIGHT)
    # sediment in the lowest corner: (a, b) = distance from that corner along the bottom and the wall
    cos, sin = math.cos(math.radians(52)), math.sin(math.radians(52))
    spots = [(a_, b_) for b_ in (8, 17, 26, 35, 44) for a_ in (8, 17, 26, 35) if a_ * sin + b_ * cos <= 44]
    for i, (a_, b_) in enumerate(spots):
        px, py = rot(x0 + 140 - a_ + 3 * (H.rnd(i, 4) - 0.5), y0 + 140 - b_ + 3 * (H.rnd(i + 60, 4) - 0.5))
        f.circle(px, py, 5, SAND, GRAIN, 1.5)
    f.add(f'<g transform="rotate(52 {ax} {ay})">')
    d = f"M{x0},{y0} L{x0},{y0 + 128} Q{x0},{y0 + 140} {x0 + 12},{y0 + 140} L{x0 + 128},{y0 + 140} Q{x0 + 140},{y0 + 140} {x0 + 140},{y0 + 128} L{x0 + 140},{y0}"
    f.path(d, stroke=INK, w=3)
    f.add('</g>')
    return lip


def dekantointi():
    f = Fig("ke16-dekant", 390, "Vasemmalla dekantointi: kirkas neste kaadetaan varovasti toiseen astiaan, ja pohjalle laskeutunut sakka jää "
            "kallistettuun astiaan. Oikealla sentrifugointi: vinossa oleva putki kiertää pystysuoran akselin ympäri, putken pohja akselista poispäin, ja kiinteä aine painuu ulospäin putken pohjalle.")
    lip = dekantointi_draw(f, 60, 60)
    f.path(f"M{lip[0]:.0f},{lip[1]:.0f} Q{lip[0] + 30:.0f},{lip[1] + 40:.0f} {lip[0] + 28:.0f},250", stroke=WATER, w=6, extra='stroke-linecap="round"')
    beaker(f, int(lip[0]) - 5, 235, 110, 90, 40)
    f.tex(165, 368, r"\text{dekantointi}", "middle", w=200)
    f.line(372, 20, 372, 340, RULE, 2, "6 6")
    # centrifuge: a vertical rotor axis, the tube tilted with its bottom away from the axis
    f.rect(394, 250, 52, 34, ALUMINIUM, INK, 3, 6)
    f.rect(414, 30, 12, 220, METAL_EDGE, INK, 2.5)
    f.line(426, 105, 447, 105, INK, 8, cap="round")
    mx, my, length, half = 447, 105, 150, 28
    dx, dy = math.cos(math.radians(40)), math.sin(math.radians(40))   # along the tube, outwards

    def at(t, s_):
        return mx + t * dx - s_ * dy, my + t * dy + s_ * dx

    def xy(p):
        return f"{p[0]:.1f},{p[1]:.1f}"
    outline = (f"M{xy(at(0, -half))} L{xy(at(length - half, -half))} A{half},{half} 0 0 1 {xy(at(length - half, half))} "
               f"L{xy(at(0, half))}")
    f.path(outline + " Z", GLASS)
    # in the spinning rotor the liquid surface stands parallel to the axis
    surf = 495
    low, high = [((surf - mx + s_ * dy) / dx) for s_ in (half, -half)]
    f.path(f"M{xy(at(high, -half))} L{xy(at(length - half, -half))} A{half},{half} 0 0 1 {xy(at(length - half, half))} "
           f"L{xy(at(low, half))} Z", WATER_LIGHT)
    f.line(*at(high, -half), *at(low, half), WATER, 2)
    for u, v in ((21, 0), (18, -12), (18, 12), (11, -19), (11, -7), (11, 6), (11, 18), (2, -13), (2, 0), (2, 13), (-6, -6), (-6, 7)):
        px, py = at(length - half + u, v)
        f.circle(px, py, 5, SAND, GRAIN, 1.5)
    f.path(outline, stroke=INK, w=3)
    f.line(*at(0, -half - 7), *at(0, half + 7), INK, 4)
    f.arrow(*at(46, -half - 22), *at(132, -half - 22), INK, 3, 15)
    f.path("M392,46 C392,72 448,72 448,52", stroke=INK, w=3, extra='stroke-linecap="round"')
    f.path("M449,34 L458,55 L438,54 Z", INK)
    f.tex(420, 308, r"\text{akseli}", "middle", w=100)
    f.tex(490, 368, r"\text{sentrifugointi}", "middle", w=220)
    return f.svg()


def magneetti():
    f = Fig("ke16-magneetti", 320, "Magneettinen erotus: hevosenkenkämagneetti nostaa rautajauheen hiekan joukosta. Hiekka jää astian pohjalle.")
    beaker(f, 100, 190, 330, 100, None)
    grains(f, 110, 420, 248, 288, 6, 13, r=6)
    filings(f, 120, 410, 242, 262, 22, 7)
    f.path("M220,165 V110 A90,90 0 0 1 400,110 V165 H340 V110 A30,30 0 0 0 280,110 V165 Z", HOT, INK, 3)
    f.rect(220, 133, 60, 32, ALUMINIUM, INK, 3)
    f.rect(340, 133, 60, 32, ALUMINIUM, INK, 3)
    for cx in (250, 370):
        filings(f, cx - 28, cx + 28, 168, 184, 16, int(cx))
    for x in (250, 370):
        f.arrow(x, 240, x, 194, INK, 3, 14)
    label_line(f, 468, 100, 402, 100); f.tex(475, 100, r"\text{magneetti}", "start", w=120)
    label_line(f, 440, 178, 400, 176); f.tex(445, 178, r"\text{rautajauhe}", "start", w=150)
    f.tex(515, 275, r"\text{hiekka}", "middle", w=110)
    label_line(f, 478, 275, 415, 275)
    return f.svg()


def funnel_sep(f, cx, top, layers=True):
    """A separating funnel: pear-shaped glass with a tap; upper layer violet (dye dissolved), lower water."""
    outline = (f"M{cx - 22},{top} L{cx - 22},{top + 22} Q{cx - 70},{top + 60} {cx - 70},{top + 105} Q{cx - 66},{top + 160} {cx - 10},{top + 215} "
               f"L{cx - 10},{top + 250} L{cx + 10},{top + 250} L{cx + 10},{top + 215} Q{cx + 66},{top + 160} {cx + 70},{top + 105} "
               f"Q{cx + 70},{top + 60} {cx + 22},{top + 22} L{cx + 22},{top} Z")
    f.path(outline, GLASS)
    if layers:
        f.path(f"M{cx - 68},{top + 82} L{cx + 68},{top + 82} Q{cx + 72},{top + 110} {cx + 60},{top + 135} L{cx - 60},{top + 135} "
               f"Q{cx - 72},{top + 110} {cx - 68},{top + 82} Z", GOOD_LIGHT)
        f.path(f"M{cx - 60},{top + 137} L{cx + 60},{top + 137} Q{cx + 40},{top + 180} {cx + 10},{top + 212} L{cx - 10},{top + 212} "
               f"Q{cx - 40},{top + 180} {cx - 60},{top + 137} Z", WATER_LIGHT)
    f.path(outline, stroke=INK, w=3)
    f.rect(cx - 16, top - 14, 32, 16, ALUMINIUM, INK, 2.5, 3)
    f.circle(cx, top + 232, 9, ALUMINIUM, INK, 2.5)
    f.line(cx + 9, top + 232, cx + 34, top + 232, INK, 5, cap="round")


def uutto():
    f = Fig("ke16-uutto", 420, "Vasemmalla uutto: teepussi kuumassa vedessä, ja vesi liuottaa lehdistä väriaineita. Oikealla erotussuppilo, jossa "
            "on kaksi päällekkäistä nestettä, jotka eivät sekoitu. Ylempi neste on värjääntynyt, ja neste voidaan laskea hanasta "
            "kerros kerrallaan.")
    f.path("M70,150 L86,300 Q88,310 100,310 L210,310 Q222,310 224,300 L240,150 Z", GLASS)
    f.path("M76,180 L234,180 L224,300 Q222,308 212,308 L98,308 Q90,308 88,300 Z", SAND_DARK)
    f.path("M70,150 L86,300 Q88,310 100,310 L210,310 Q222,310 224,300 L240,150", stroke=INK, w=3)
    f.rect(130, 200, 50, 66, SAND_LIGHT, INK, 2.5, 6)
    f.path("M155,200 Q165,140 250,110", stroke=INK, w=2)
    f.rect(246, 100, 26, 18, WHITE, INK, 2)
    for x, y in ((118, 270), (196, 232), (110, 222), (200, 286), (160, 284)):
        f.circle(x, y, 6, GRAIN)
    f.tex(145, 354, r"\text{uutto: teen haudutus}", "middle", w=270)
    f.line(300, 30, 300, 360, RULE, 2, "6 6")
    funnel_sep(f, 375, 40)
    label_line(f, 452, 130, 422, 140); f.tex(456, 128, r"\text{ylempi neste}", "start", w=144)
    label_line(f, 452, 200, 406, 196); f.tex(456, 202, r"\text{alempi neste}", "start", w=144)
    f.tex(405, 354, r"\text{erotussuppilo}", "middle", w=190)
    return f.svg()


def haihdutus():
    f = Fig("ke16-haihdutus", 420, "Haihdutus: haihdutusmaljassa on suolaliuosta, ja sitä lämmitetään miedosti liekillä kolmijalan päällä olevan "
            "verkon yläpuolella. Vesi höyrystyy ilmaan, ja kiinteä suola jää maljaan.")
    f.path("M150,170 Q160,258 290,258 Q420,258 430,170 Z", GLASS)
    f.path("M162,200 Q180,250 290,250 Q400,250 418,200 Z", WATER_LIGHT)
    for i in range(20):
        x = 215 + 150 * H.rnd(i, 8); y = 236 + 10 * H.rnd(i + 30, 8)
        f.rect(x - 4, y - 4, 8, 8, WHITE, METAL_EDGE, 1.5)
    f.path("M150,170 Q160,258 290,258 Q420,258 430,170", stroke=INK, w=3)
    f.line(140, 170, 160, 170, INK, 3); f.line(420, 170, 440, 170, INK, 3)
    for x in (220, 290, 360):
        f.path(f"M{x},150 q-18,-22 0,-44 t0,-44", stroke=WATER, w=3, extra='stroke-linecap="round" stroke-dasharray="10 10"')
    f.rect(180, 260, 220, 9, METAL_EDGE, INK, 2)
    f.line(195, 269, 165, 385, INK, 6, cap="round"); f.line(385, 269, 415, 385, INK, 6, cap="round")
    flame(f, 290, 335, 60)
    f.rect(268, 335, 44, 50, ALUMINIUM, INK, 2.5, 5)
    f.line(120, 388, 460, 388, INK, 3)
    label_line(f, 455, 70, 378, 90); f.tex(458, 68, r"\text{vesihöyry}", "start", w=130)
    label_line(f, 455, 165, 360, 240); f.tex(458, 160, r"\text{suola}", "start", w=90)
    label_line(f, 90, 345, 265, 340); f.tex(86, 345, r"\text{liekki}", "end", w=90)
    label_line(f, 100, 160, 160, 190); f.tex(96, 156, r"\text{malja}", "end", w=90)
    return f.svg()


def apparatus(f, thermometer_low=False, labels=True):
    """Distillation: flask with boiling stones on a heater, thermometer, sloped condenser, open receiver.
    `thermometer_low` puts the bulb into the liquid (a deliberate mistake for a task)."""
    f.circle(130, 260, 70, GLASS, INK, 3)
    f.path("M66,276 Q130,286 194,276 Q188,326 130,328 Q72,326 66,276 Z", WATER_LIGHT)
    for x, y in ((110, 312), (130, 318), (150, 310), (122, 302)):
        f.circle(x, y, 5, METAL_EDGE, INK, 1.5)
    f.rect(108, 120, 44, 80, GLASS, INK, 3)
    f.rect(110, 188, 40, 14, GLASS)
    f.rect(112, 110, 36, 16, GRAIN, INK, 2.5, 3)
    bulb = 300 if thermometer_low else 165
    f.rect(126, 62, 8, bulb - 62, WHITE, INK, 2, 4)
    f.circle(130, bulb, 9, HOT, INK, 2)
    f.line(130, bulb - 9, 130, 100 if thermometer_low else 118, HOT, 3)
    # condenser: an inner tube along the axis from the flask's side arm, inside a cooling water jacket
    x0, y0, x1, y1 = 150, 163, 432, 286
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux                      # normal pointing down and left

    def pt(t, off):
        return x0 + t * (x1 - x0) + off * nx, y0 + t * (y1 - y0) + off * ny

    def band(t0, t1, half, fill):
        pts = [pt(t0, -half), pt(t1, -half), pt(t1, half), pt(t0, half)]
        f.path("M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + " Z", fill, INK, 2.5)
    band(0.2, 0.84, 22, COLD_LIGHT)
    band(0.0, 1.0, 8, GLASS)
    inx, iny = pt(0.76, 22)
    f.line(inx, iny, inx, iny + 48, COLD, 8, cap="round")
    f.arrow(inx, iny + 62, inx, iny + 4, INK, 3, 14)
    outx, outy = pt(0.28, -22)
    f.line(outx, outy - 52, outx, outy, COLD, 8, cap="round")
    f.arrow(outx, outy - 4, outx, outy - 62, INK, 3, 14)
    # receiver, open at the top
    f.path("M420,285 Q440,295 446,320", stroke=WATER, w=4)
    beaker(f, 415, 305, 90, 90, 30)
    # heater
    f.rect(54, 332, 152, 42, METAL_EDGE, INK, 3, 10)
    f.rect(70, 332, 120, 10, HEAT, INK, 2)
    if labels:
        f.tex(12, 405, r"\text{lämmitin}", "start", w=120)
        label_line(f, 148, 80, 134, 85); f.tex(152, 62, r"\text{lämpömittari}", "start", w=170)
        label_line(f, 82, 190, 75, 232); f.tex(12, 168, r"\text{kolvi}", "start", w=90)
        label_line(f, 188, 430, 140, 318); f.tex(190, 442, r"\text{kiehumakivet}", "start", w=165)
        label_line(f, 440, 165, 345, 225); f.tex(430, 150, r"\text{jäähdytin}", "start", w=140)
        f.tex(360, 352, r"\text{vesi sisään}", "end", w=160)
        f.tex(242, 108, r"\text{vesi ulos}", "start", w=130)
        f.tex(512, 420, r"\text{vastaanotin}", "end", w=150)


def tislaus():
    f = Fig("ke16-tislaus", 466, "Tislauslaitteisto kaaviona. Kolvissa on liuosta ja kiehumakiviä, ja sitä lämmitetään. Lämpömittarin säiliö on "
            "kolvin kaulassa sivuputken korkeudella. Höyry kulkee vinoon jäähdyttimeen, jossa kylmä vesi tulee sisään alapäästä ja "
            "poistuu yläpäästä. Tiivistynyt neste valuu avoimeen vastaanottimeen.")
    apparatus(f)
    return f.svg()


def kalvo():
    f = Fig("ke16-kalvo", 360, "Käänteisosmoosi mallina, ei mittakaavassa: astian jakaa kalvo. Vasemmalla on merivettä, jossa on vesimolekyylien "
            "lisäksi natrium- ja kloridi-ioneja, ja sitä puristetaan paineella. Vesimolekyylit kulkevat kalvon läpi oikealle, "
            "ja suurin osa ioneista jää vasemmalle.")
    f.rect(100, 60, 410, 220, GLASS, INK, 3)
    f.rect(102, 90, 203, 188, COLD_LIGHT)
    f.rect(305, 90, 203, 188, WATER_LIGHT)
    f.line(305, 60, 305, 280, INK, 6, "12 8")
    for i, (x, y) in enumerate(((130, 120), (200, 110), (160, 170), (250, 150), (130, 230), (220, 210), (270, 240), (190, 260))):
        if i % 2 == 0:
            f.circle(x, y, 14, HEAT, INK, 2); f.tex(x, y, r"+", "middle", WHITE, size=24, w=30)
        else:
            f.circle(x, y, 17, GOOD, INK, 2); f.tex(x, y, r"-", "middle", WHITE, size=24, w=30)
    for x, y in ((165, 130), (250, 100), (120, 170), (235, 190), (165, 225), (345, 120), (420, 160), (360, 210), (470, 230), (450, 110)):
        f.circle(x, y, 8, HOT, INK, 1.5)
        f.circle(x - 8, y + 7, 5, WHITE, INK, 1.5); f.circle(x + 8, y + 7, 5, WHITE, INK, 1.5)
    for y in (135, 195, 255):
        f.arrow(285, y, 335, y, INK, 3, 14)
    f.block_arrow(20, 170, 96, 170, HEAT, 30, 54, 30)
    f.tex(58, 122, r"\text{paine}", "middle", w=90)
    f.tex(200, 312, r"\text{merivesi}", "middle", w=130)
    f.tex(410, 312, r"\text{makea vesi}", "middle", w=150)
    f.tex(305, 34, r"\text{puoliläpäisevä kalvo}", "middle", w=280)
    f.tex(305, 346, r"\text{ei mittakaavassa}", "middle", MUTED, w=260)
    return f.svg()


def chroma_paper(f, x, stage):
    """A paper strip in a glass with water at the bottom. stage 1: a dot; 2: water rising; 3: colours separated."""
    beaker(f, x + 10, 200, 130, 130, 62)
    f.rect(x + 40, 40, 70, 250, WHITE, INK, 2.5)
    base = 238
    f.line(x + 46, base, x + 104, base, MUTED, 2, "5 4")
    if stage == 1:
        f.circle(x + 75, base, 11, INK)
    if stage == 2:
        f.rect(x + 41, 150, 68, 139, COLD_LIGHT)
        f.line(x + 41, 150, x + 109, 150, WATER, 3)
        f.circle(x + 75, 214, 11, INK)
    if stage == 3:
        f.rect(x + 41, 70, 68, 219, COLD_LIGHT)
        f.line(x + 41, 70, x + 109, 70, WATER, 3)
        for y, col in ((100, COLD), (150, HOT), (196, GOOD)):
            f.circle(x + 75, y, 11, col, INK, 1.5)
    f.line(x + 12, 268, x + 138, 268, WATER, 2)
    f.path(f"M{x + 10},200 L{x + 10},318 Q{x + 10},330 {x + 22},330 L{x + 128},330 Q{x + 140},330 {x + 140},318 L{x + 140},200", stroke=INK, w=3)


def kromatografia():
    f = Fig("ke16-kroma", 410, "Paperikromatografia kolmessa vaiheessa. 1: paperille on piirretty musta piste lähtöviivalle, joka on vedenpinnan "
            "yläpuolella. 2: vesi nousee paperia pitkin ja vie väriä mukanaan. 3: väri on jakautunut eri värisiksi täpliksi eri "
            "korkeuksille.")
    for x, s in ((10, 1), (210, 2), (400, 3)):
        chroma_paper(f, x, s)
    f.tex(85, 368, r"\text{1. piste}", "middle", w=140)
    f.tex(285, 368, r"\text{2. vesi nousee}", "middle", w=200)
    f.tex(490, 368, r"\text{3. värit erillään}", "middle", w=200)
    return f.svg()


def rf():
    f = Fig("ke16-rf", 420, "Kromatogrammin mittaaminen. Paperilla on lähtöviiva, yksi täplä ja liuotinrintama. Aineen matka mitataan "
            "lähtöviivalta täplän keskelle ja liuottimen matka lähtöviivalta liuotinrintamaan.")
    f.rect(190, 30, 130, 360, WHITE, INK, 3)
    f.rect(191.5, 70, 127, 318, COLD_LIGHT)
    f.line(190, 340, 320, 340, INK, 3, "8 6")
    f.line(190, 70, 320, 70, WATER, 4)
    f.circle(255, 170, 17, HOT, INK, 2)
    f.arrow(360, 340, 360, 172, INK, 3, 15); f.line(330, 340, 370, 340, MUTED, 2); f.line(272, 170, 370, 170, MUTED, 2, "5 4")
    f.arrow(150, 340, 150, 72, INK, 3, 15); f.line(140, 340, 190, 340, MUTED, 2); f.line(140, 70, 190, 70, MUTED, 2)
    f.tex(372, 255, r"s_\text{aine}", "start", size=30, w=110)
    f.tex(136, 205, r"s_\text{liuotin}", "end", size=30, w=130)
    f.tex(340, 70, r"\text{liuotinrintama}", "start", w=200)
    f.tex(180, 372, r"\text{lähtöviiva}", "end", w=160)
    return f.svg()


# --- task figures ---

def ruler_paper(fid, alt, front, spots, height_cm=9):
    """A chromatogram with a centimetre ruler; 0 is the start line. spots = [(cm, colour), …]."""
    f = Fig(fid, 420, alt)
    k, y0 = 36, 360
    f.rect(230, 24, 130, 372, WHITE, INK, 3)
    f.rect(231.5, y0 - front * k, 127, 396 - (y0 - front * k) - 2, COLD_LIGHT)
    f.line(230, y0, 360, y0, INK, 3, "8 6")
    f.line(230, y0 - front * k, 360, y0 - front * k, WATER, 4)
    for cm, col in spots:
        f.circle(295, y0 - cm * k, 13, col, INK, 2)
    f.rect(372, y0 - height_cm * k - 10, 62, height_cm * k + 20, SAND_LIGHT, INK, 2.5, 4)
    for c in range(height_cm + 1):
        y = y0 - c * k
        f.line(372, y, 398, y, INK, 2)
        f.tex(420, y, "%d" % c, "middle", size=22, w=36)
        if c < height_cm:
            f.line(372, y - k / 2, 386, y - k / 2, INK, 1.5)
    f.tex(456, y0 - height_cm * k / 2, r"\text{cm}", "start", size=22, w=50)
    f.tex(220, y0, r"\text{lähtöviiva}", "end", w=160)
    f.tex(220, y0 - front * k, r"\text{liuotinrintama}", "end", w=200)
    return f.svg()


def t_esimerkki():
    return ruler_paper("ke16-tesim", "Kromatogrammi ja senttimetriviivain, jonka nollakohta on lähtöviivalla. Liuotinrintama on kohdassa "
                       "7,5 cm. Sinisen täplän keskikohta on kohdassa 4,5 cm ja punaisen kohdassa 2,0 cm.", 7.5, [(4.5, COLD), (2.0, HOT)])


def t_rf():
    return ruler_paper("ke16-trf", "Kromatogrammi ja senttimetriviivain, jonka nollakohta on lähtöviivalla. Liuotinrintama on kohdassa "
                       "8,0 cm ja vihreän täplän keskikohta kohdassa 3,0 cm.", 8.0, [(3.0, GOOD)])


def t_kolme():
    f = Fig("ke16-tkolme", 400, "Kromatogrammi: lähtöviivalta vesi on noussut paperia pitkin ja vienyt väriä mukanaan. Paperilla on täpliä eri "
            "korkeuksilla: ylimpänä oranssi, keskellä violetti ja alimpana sininen.")
    f.rect(230, 30, 140, 340, WHITE, INK, 3)
    f.line(230, 330, 370, 330, INK, 3, "8 6")
    f.line(230, 70, 370, 70, WATER, 4)
    for y, col in ((120, HEAT), (200, VIOLET), (270, COLD)):
        f.circle(300, y, 16, col, INK, 2)
    f.tex(220, 330, r"\text{lähtöviiva}", "end", w=160)
    f.tex(220, 70, r"\text{liuotinrintama}", "end", w=200)
    return f.svg()


def t_suppilo():
    f = Fig("ke16-tsupp", 320, "Lasinen, päärynän muotoinen astia, jonka yläpäässä on tulppa ja alapäässä hana. Astiassa on kaksi "
            "päällekkäistä nestekerrosta.")
    funnel_sep(f, 300, 30)
    return f.svg()


def t_dekant():
    f = Fig("ke16-tdek", 340, "Kallistetusta astiasta kaadetaan kirkasta nestettä toiseen astiaan. Kiinteä aine on jäänyt kallistetun "
            "astian pohjalle.")
    lip = dekantointi_draw(f, 160, 40)
    f.path(f"M{lip[0]:.0f},{lip[1]:.0f} Q{lip[0] + 30:.0f},{lip[1] + 40:.0f} {lip[0] + 28:.0f},230", stroke=WATER, w=6, extra='stroke-linecap="round"')
    beaker(f, int(lip[0]) - 5, 215, 110, 90, 40)
    return f.svg()


def t_suodos():
    f = Fig("ke16-tsuo", 420, "Suodatus: suppilossa on suodatinpaperi ja alla keitinlasi. Numero 1 osoittaa paperille jäänyttä ainetta ja "
            "numero 2 keitinlasiin valunutta nestettä.")
    beaker(f, 210, 260, 150, 130, 62)
    f.path("M220,100 L285,215 L350,100 Z", GLASS, INK, 3)
    f.path("M285,215 L285,270", stroke=INK, w=3)
    f.path("M228,98 L285,200 L342,98", WHITE, INK, 2)
    grains(f, 266, 306, 148, 182, 9)
    f.line(285, 220, 285, 270, COLD, 4, cap="round")
    for n_, y, x2, y2 in (("1", 120, 298, 165), ("2", 350, 345, 360)):
        f.circle(440, y, 22, SAND_LIGHT, INK, 2.5)
        f.tex(440, y, n_, "middle", w=40)
        f.line(418, y, x2, y2, MUTED, 2)
        f.circle(x2, y2, 4, MUTED)
    return f.svg()


def t_tislausvirhe():
    f = Fig("ke16-tvirhe", 440, "Tislauslaitteisto kaaviona ilman nimiä: lämmitettävä kolvi, lämpömittari, vino jäähdytin, johon kylmä vesi "
            "tulee alapäästä ja poistuu yläpäästä, sekä avoin vastaanotin. Lämpömittarin säiliö on upotettu kolvin nesteeseen.")
    apparatus(f, thermometer_low=True, labels=False)
    return f.svg()


def t_naytteet():
    f = Fig("ke16-tnayt", 420, "Kromatogrammi, jolle on tehty samassa kokeessa kolme näytettä 1, 2 ja 3 vierekkäin. Näytteessä 1 on sininen "
            "täplä matalalla ja punainen täplä korkealla. Näytteessä 2 on punainen täplä keskikorkealla. Näytteessä 3 on "
            "punainen täplä samalla korkeudella kuin näytteen 1 punainen täplä.")
    f.rect(100, 30, 400, 320, WHITE, INK, 3)
    f.line(100, 310, 500, 310, INK, 3, "8 6")
    f.line(100, 70, 500, 70, WATER, 4)
    for x, spots in ((180, ((250, COLD), (130, HOT))), (300, ((190, HOT),)), (420, ((130, HOT),))):
        for y, col in spots:
            f.circle(x, y, 17, col, INK, 2)
    for x, lab in ((180, "1"), (300, "2"), (420, "3")):
        f.tex(x, 385, lab, "middle", size=28, w=40)
    return f.svg()


def t_kaavio():
    f = Fig("ke16-tkaavio", 560, "Erotuskaavio, jossa on neljä peräkkäistä vaihetta 1, 2, 3 ja 4. Vaiheessa 1 saadaan erilleen "
            "rautajauhe, vaiheessa 2 korkkimurska, vaiheessa 3 hiekka ja vaiheessa 4 suola. Vaiheen menetelmä on merkitty "
            "kysymysmerkillä.")
    f.rect(40, 14, 240, 58, SAND_LIGHT, INK, 2.5, 10)
    f.tex(160, 43, r"\text{kuiva seos}", "middle", w=200)
    ys = (120, 230, 340, 450)
    for i, (y, out) in enumerate(zip(ys, (r"\text{rautajauhe}", r"\text{korkkimurska}", r"\text{hiekka}", r"\text{suola}"))):
        f.arrow(160, y - 46, 160, y - 4, INK, 3, 14)
        f.rect(70, y, 180, 60, GLASS, INK, 2.5, 10)
        f.tex(160, y + 30, r"\text{vaihe %d: ?}" % (i + 1), "middle", w=170)
        f.arrow(250, y + 30, 330, y + 30, INK, 3, 14)
        f.rect(336, y, 230, 60, WHITE, INK, 2.5, 10)
        f.tex(451, y + 30, out, "middle", w=200)
    return f.svg()


FIGURES = {"hero": hero, "suodatus": suodatus, "dekantointi": dekantointi, "magneetti": magneetti, "uutto": uutto,
           "haihdutus": haihdutus, "tislaus": tislaus, "kalvo": kalvo, "kromatografia": kromatografia, "rf": rf,
           "t-esimerkki": t_esimerkki, "t-rf": t_rf, "t-kolme": t_kolme, "t-suppilo": t_suppilo, "t-dekantointi": t_dekant,
           "t-suodos": t_suodos, "t-tislausvirhe": t_tislausvirhe, "t-naytteet": t_naytteet, "t-kaavio": t_kaavio}
