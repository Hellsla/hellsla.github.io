"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy7-3` writes them into lesson.md.
Colours (FY7 brief): current #7048e8, magnetic field #2b8a3e, N pole fill #f2a69c, S pole fill #d0e6fb, both labelled."""
import math
from figlib import (Fig, Axes, fi, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, COPPER, IRON, ALUMINIUM, METAL_EDGE,
                    GOOD, GOOD_LIGHT, HOT_LIGHT, COLD_LIGHT, SAND, SAND_LIGHT, SAND_DARK, HEAT, HEAT_LIGHT, WATER_LIGHT, ICE, COLD, HOT)
import herolib as H

CURRENT, FIELD, NPOLE, SPOLE = "#7048e8", GOOD, HOT_LIGHT, COLD_LIGHT


def head(f, x, y, ang, color, s=13):
    """A filled arrowhead with its tip at (x, y) pointing at the angle ang (radians, SVG y down)."""
    c, si = math.cos(ang), math.sin(ang)
    bx, by = x - c * s, y - si * s
    hw = s * 0.45
    f.path(f"M{n(x)},{n(y)} L{n(bx - si * hw)},{n(by + c * hw)} L{n(bx + si * hw)},{n(by - c * hw)} Z", color)


def dot_out(f, x, y, r=13, color=CURRENT):
    """Current out of the page: a circle with a dot."""
    f.circle(x, y, r, WHITE, color, 2.5)
    f.circle(x, y, r * 0.28, color)


def cross_in(f, x, y, r=13, color=CURRENT):
    """Current into the page: a circle with a cross."""
    f.circle(x, y, r, WHITE, color, 2.5)
    d = r * 0.55
    f.line(x - d, y - d, x + d, y + d, color, 2.5)
    f.line(x - d, y + d, x + d, y - d, color, 2.5)


def pole(f, x, y, letter, r=19):
    f.circle(x, y, r, NPOLE if letter == "N" else SPOLE, INK, 2)
    f.tex(x, y, r"\text{" + letter + "}", "middle")


def needle(f, cx, cy, ang, L=24):
    """A compass: a white dial and a needle along ang, its N half light red and its S half light blue."""
    f.circle(cx, cy, L + 6, WHITE, INK, 2)
    c, s = math.cos(ang), math.sin(ang)
    w = 6
    tip, tail = (cx + c * L, cy + s * L), (cx - c * L, cy - s * L)
    left, right = (cx - s * w, cy + c * w), (cx + s * w, cy - c * w)
    f.path(f"M{n(tip[0])},{n(tip[1])} L{n(left[0])},{n(left[1])} L{n(right[0])},{n(right[1])} Z", NPOLE, INK, 1.5)
    f.path(f"M{n(tail[0])},{n(tail[1])} L{n(left[0])},{n(left[1])} L{n(right[0])},{n(right[1])} Z", SPOLE, INK, 1.5)
    f.circle(cx, cy, 2.5, INK)


def wire_field():
    f = Fig("fy73-wire", 372, "Kaavakuva, ei mittakaavassa, kaksi osaa. Vasemmalla pystysuora virtajohdin pöytälevyn läpi sivulta "
            "katsottuna: violetti nuoli osoittaa virran ylöspäin, ja johtimen ympärillä on kolme vihreää ympyränmuotoista "
            "kenttäviivaa, joiden nuolet kiertävät ylhäältä katsottuna vastapäivään. Oikealla sama tilanne ylhäältä: johdin "
            "on piste ympyrän sisällä, koska virta tulee kohti katsojaa, ja sen ympärillä on kolme samankeskistä "
            "kenttäviivaa vastapäivään. Neljä kompassia kenttäviivalla: jokaisen neulan pohjoispää, vaaleanpunainen, "
            "osoittaa kenttäviivan suuntaan.")
    f.tex(150, 24, r"\text{sivulta}", "middle")
    f.tex(450, 24, r"\text{ylhäältä}", "middle")
    f.line(300, 48, 300, 356, RULE, 2, "6 6")
    # left: wire through a board, field circles drawn as ellipses
    cx = 150
    f.path("M30,236 L270,236 L246,276 L54,276 Z", SAND_LIGHT, SAND, 2)
    ell = [(196, 92, 22), (256, 112, 26), (128, 64, 15)]
    for y, rx, ry in ell:   # back halves first, behind the wire
        f.path(f"M{cx - rx},{y} A{rx},{ry} 0 0 1 {cx + rx},{y}", stroke=FIELD, w=2.5, extra='stroke-opacity="0.55"')
    f.rect(cx - 5, 64, 10, 286, COPPER, INK, 2, 3)
    for y, rx, ry in ell:   # front halves with the arrow: counter-clockwise seen from above, so rightwards in front
        f.path(f"M{cx + rx},{y} A{rx},{ry} 0 0 1 {cx - rx},{y}", stroke=FIELD, w=3)
        head(f, cx - 22, y + ry, 0, FIELD, 14)
    f.arrow(cx + 26, 338, cx + 26, 288, CURRENT, 3, 14)
    f.tex(cx + 36, 318, "I", "start", CURRENT)
    f.tex(cx + 100, 160, r"\overline{B}", "start", FIELD)
    # right: the same from above, current out of the page
    cx, cy = 450, 200
    for r in (52, 96, 136):
        f.circle(cx, cy, r, "none", FIELD, 3 if r == 96 else 2.5)
        for k in range(4):
            a = k * math.pi / 2 + math.pi / 4          # arrows: counter-clockwise on the page (SVG y down: decreasing angle)
            x, y = cx + r * math.cos(a), cy - r * math.sin(a)
            head(f, x, y, -a - math.pi / 2, FIELD, 13)
    dot_out(f, cx, cy, 14)
    f.tex(cx + 20, cy + 24, "I", "start", CURRENT)
    for k in range(4):                                  # compasses on the middle circle, tangent to it
        a = k * math.pi / 2
        x, y = cx + 96 * math.cos(a), cy - 96 * math.sin(a)
        needle(f, x, y, -a - math.pi / 2, 20)
    f.tex(cx + 104, cy - 120, r"\overline{B}", "start", FIELD)
    return f.svg()


def coil_field():
    f = Fig("fy73-coil", 360, "Kaavakuva, ei mittakaavassa: pitkä käämi pituussuunnassa leikattuna. Ylärivin johdinpoikkileikkauksissa "
            "on piste (virta kohti katsojaa) ja alarivin poikkileikkauksissa risti (virta poispäin katsojasta). Käämin "
            "sisällä vihreät kenttäviivat ovat suoria, tasavälisiä ja oikealle osoittavia, eli kenttä on lähes homogeeninen. "
            "Ulkona kenttäviivat kaartuvat oikeasta päästä takaisin vasempaan. Oikea pää on pohjoisnapa N ja vasen "
            "eteläpää S, kuten sauvamagneetissa.")
    x0, x1, yt, yb = 150, 450, 116, 236
    # every off-axis line continues outside as a closed loop; the line nearer the winding turns back sooner (nested, no crossing)
    for s in (-1, 1):
        for dy, top, a in ((42, 94, 60), (21, 128, 124)):
            ya, yo = 176 + s * dy, 176 + s * top
            f.path(f"M{x1 + 24},{ya} C{x1 + 24 + a},{ya} {x1 + 24 + a},{yo} 300,{yo} C{x0 - 24 - a},{yo} {x0 - 24 - a},{ya} {x0 - 24},{ya}",
                   stroke=FIELD, w=2.5)
            head(f, 292, yo, math.pi, FIELD, 14)
    for y in (134, 155, 176, 197, 218):
        f.line(x0 - 24, y, x1 + 24, y, FIELD, 3)
        head(f, 320, y, 0, FIELD, 14)
    for k in range(9):
        x = x0 + 18 + k * 33
        dot_out(f, x, yt, 12)
        cross_in(f, x, yb, 12)
    pole(f, x1 + 58, 176, "N")
    pole(f, x0 - 58, 176, "S")
    f.tex(372, 68, r"\overline{B}", "start", FIELD)
    f.tex(300, 24, r"\text{virta: } \odot \text{ kohti katsojaa, } \otimes \text{ poispäin}", "middle", w=420)
    f.tex(300, 336, r"\text{sisällä lähes homogeeninen kenttä}", "middle", w=400)
    return f.svg()


def electromagnet():
    f = Fig("fy73-em", 360, "Kaavakuva, ei mittakaavassa: sähkömagneetti. Pystysuoran harmaan rautasydämen ympärille on kierretty "
            "kuparinen käämi, jonka johtimet menevät paristoon ja kytkimeen. Vasemmalla kytkin on kiinni ja virta kulkee: rautasydämen alapää vetää "
            "puoleensa rautanauloja, jotka roikkuvat siinä ketjuna. Oikealla sama sähkömagneetti kytkin auki: kytkimen terä on nostettu "
            "irti kärjestä, virtapiiri on katkennut ja naulat ovat pudonneet pöydälle.")
    f.line(300, 40, 300, 344, RULE, 2, "6 6")
    f.tex(150, 24, r"\text{virta kulkee}", "middle")
    f.tex(450, 24, r"\text{virta katkaistu}", "middle")
    f.line(12, 316, 588, 316, INK, 2.5)
    for cx, on in ((150, True), (450, False)):
        f.rect(cx - 18, 70, 36, 170, IRON, INK, 2.5, 3)
        for k in range(10):
            y = 92 + k * 13
            f.path(f"M{cx - 26},{y} Q{cx},{y + 10} {cx + 26},{y + 4}", stroke=COPPER, w=4, extra='stroke-linecap="round"')
        # leads to a battery
        bx = cx + 74
        f.path(f"M{cx + 26},96 H{cx + 34}", stroke=INK, w=2)          # upper lead with a switch between its contacts
        f.path(f"M{cx + 62},96 H{bx} V128", stroke=INK, w=2)
        f.circle(cx + 34, 96, 4, INK)
        f.circle(cx + 62, 96, 4, INK)
        f.path(f"M{cx + 26},210 H{bx} V182", stroke=INK, w=2)
        f.rect(bx - 16, 128, 32, 54, HEAT_LIGHT, INK, 2, 4)
        f.rect(bx - 7, 122, 14, 6, INK)
        if on:
            f.line(cx + 34, 96, cx + 62, 96, INK, 3)                  # closed switch: the blade touches both contacts
            f.arrow(cx + 40, 210, cx + 62, 210, CURRENT, 2.5, 11)   # from the battery's + (nub, top) round to its − (bottom)
            f.tex(cx + 51, 236, "I", "middle", CURRENT)
            for k in range(4):               # a chain of nails stuck to the core's lower end
                y = 246 + k * 17
                f.rect(cx - 3, y, 6, 16, METAL_EDGE, INK, 1.5, 1)
                f.rect(cx - 7, y, 14, 3, METAL_EDGE)
        else:
            f.line(cx + 34, 96, cx + 56, 72, INK, 3)        # open switch: the blade is lifted, a gap shows
            for k, (x, a) in enumerate(((cx - 40, 0), (cx - 6, 0), (cx + 26, 0), (cx + 54, 0))):
                f.rect(x, 306, 22, 6, METAL_EDGE, INK, 1.5, 1)
        f.tex(cx - 36, 160, r"\text{rauta}", "end")
    return f.svg()


def wire_graph():
    f = Fig("fy73-wgraph", 340, "Kuvaaja mittakaavassa: suoran johtimen magneettivuon tiheys B mikrotesloina etäisyyden r funktiona "
            "senttimetreinä, kun virta on 10 A. Käyrä laskee etäisyyden kasvaessa: 1 cm:n etäisyydellä B on 200 µT, 2 cm:n "
            "etäisyydellä 100 µT ja 4 cm:n etäisyydellä 50 µT. Kun etäisyys kaksinkertaistuu, kenttä puolittuu.")
    ax = Axes(f, (96, 290), (470, 56), x=(0, 5), y=(0, 250), xticks=[1, 2, 3, 4, 5], yticks=[50, 100, 150, 200, 250],
              xlabel=r"r\ (\text{cm})", ylabel=r"B\ (\mu\text{T})")
    ax.curve(lambda r: 200 / r, 0.8, 5, FIELD, 3)
    for r in (1, 2, 4):
        ax.guide(r, 200 / r)
        ax.point(r, 200 / r, FIELD)
    f.tex(ax.X(2.3), ax.Y(205), r"I = 10\,\text{A}", "start", FIELD)
    return f.svg()


def wire_graph_task():
    """Task variant of wire-graph: the same kind of curve for an unknown current, no values or current written."""
    f = Fig("fy73-wgtask", 340, "Kuvaaja mittakaavassa: suoran johtimen magneettivuon tiheys B mikrotesloina etäisyyden r funktiona "
            "senttimetreinä. Käyrä laskee etäisyyden kasvaessa. Kolme mittauspistettä on merkitty etäisyyksillä 1,0; 2,0 ja "
            "4,0 cm, ja niistä on vedetty apuviivat akseleille. Ruudukon väli on 1 cm ja 20 µT.")
    ax = Axes(f, (96, 290), (470, 56), x=(0, 5), y=(0, 140), xticks=[1, 2, 3, 4, 5], yticks=[20, 40, 60, 80, 100, 120, 140],
              xlabel=r"r\ (\text{cm})", ylabel=r"B\ (\mu\text{T})")
    ax.curve(lambda r: 120 / r, 0.9, 5, FIELD, 3)
    for r in (1, 2, 4):
        ax.guide(r, 120 / r)
        ax.point(r, 120 / r, FIELD)
    return f.svg()


def coil_dims():
    f = Fig("fy73-dims", 330, "Kaavakuva, ei mittakaavassa: käämi sivulta. Käämissä on N kierrosta kuparijohdinta pituudella l. "
            "Johtimen päistä kulkee virta I, joka on merkitty violetilla nuolella. Käämin sisällä vihreä nuoli osoittaa "
            "akselin suuntaan; sen merkintä B on käämin vasemmalla puolella nuolen kohdalla.")
    x0, x1, yc, rr = 120, 410, 150, 58
    xm = (x0 + x1) / 2
    f.rect(x0, yc - rr * 0.8, x1 - x0, rr * 1.6, GLASS, METAL_EDGE, 1.5)
    turns = 14
    st = (x1 - x0) / turns
    for i in range(turns):
        x = x0 + (i + 0.5) * st
        f.add(f'<line x1="{n(x + st * 0.3)}" y1="{yc - rr}" x2="{n(x - st * 0.3)}" y2="{yc + rr}" stroke="{COPPER}" stroke-width="2" stroke-opacity="0.45"/>')
    f.arrow(x0 + 30, yc, x1 - 30, yc, FIELD, 4, 18)
    f.tex(x0 - 14, yc, r"\overline{B}", "end", FIELD)
    for i in range(turns):
        x = x0 + (i + 0.5) * st
        f.add(f'<line x1="{n(x - st * 0.3)}" y1="{yc - rr}" x2="{n(x + st * 0.3)}" y2="{yc + rr}" stroke="{COPPER}" stroke-width="4" stroke-linecap="round"/>')
    # leads and current
    f.path(f"M{x0 + st * 0.2},{yc + rr} V{yc + rr + 34} H{x0 - 70}", stroke=INK, w=2)
    f.path(f"M{x1 - st * 0.2},{yc + rr} V{yc + rr + 34} H{x1 + 60}", stroke=INK, w=2)
    f.arrow(x0 - 60, yc + rr + 34, x0 - 16, yc + rr + 34, CURRENT, 3, 13)
    f.tex(x0 - 50, yc + rr + 60, "I", "middle", CURRENT)
    # length
    yd = 52
    f.line(x0, yd, x1, yd, INK, 2)
    f.line(x0, yd - 9, x0, yd + 9, INK, 2)
    f.line(x1, yd - 9, x1, yd + 9, INK, 2)
    f.tex(xm, yd - 22, "l", "middle", bg=True)
    f.tex(x1 + 16, yc, r"N\ \text{kierrosta}", "start", w=150)
    return f.svg()


DATA_I = [0.00, 0.50, 1.00, 1.50, 2.00, 2.50]
DATA_B = [0.04, 1.27, 2.51, 3.69, 4.99, 6.20]
FIT = (2.465143, 0.035238)        # lesson-answers.py fit-slope, fit-intercept


def coil_fit():
    """Task figure for the LOPS measurement: B in the middle of a coil against I, the points and the fitted line."""
    f = Fig("fy73-fit", 340, "Kuvaaja mittakaavassa: käämin keskeltä mitattu magneettivuon tiheys B millitesloina virran I "
            "funktiona ampeereina. Kuusi mittauspistettä virroilla 0; 0,5; 1,0; 1,5; 2,0 ja 2,5 A ovat lähes suoralla, "
            "ja niiden läpi on piirretty sovitettu suora. Ruudukon väli on 0,5 A ja 1 mT.")
    ax = Axes(f, (96, 290), (470, 56), x=(0, 3), y=(0, 7), xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[1, 2, 3, 4, 5, 6, 7],
              xlabel=r"I\ (\text{A})", ylabel=r"B\ (\text{mT})")
    k, b = FIT
    ax.line([(0, b), (2.75, k * 2.75 + b)], FIELD, 3)
    for i, bb in zip(DATA_I, DATA_B):
        ax.point(i, bb, INK)
    return f.svg()


def hero():
    """The chapter's opening illustration: a scrapyard crane's electromagnet lifting a scrapped car."""
    f = H.hero("fy73-hero", "Kuvitus: romuttamon nosturi. Nosturin puomin päästä riippuu ketjuissa pyöreä, harmaa "
               "sähkömagneetti, joka pitää vaaleanpunaista henkilöautoa kiinni pohjassaan ja nostaa sen ilmaan hiekkamaan yläpuolelle. Taustalla on romukasoja ja "
               "taivas.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy73h-sky", ICE, GLASS))
    H.cloud(f, 220, 110, 1.0)
    H.cloud(f, 980, 80, 0.7)
    # ground and scrap heaps
    f.rect(0, 470, 1200, 130, SAND_DARK)
    f.path("M0,480 L80,400 L170,430 L260,380 L360,470 Z", METAL_EDGE)
    f.path("M780,480 L860,390 L930,420 L1010,360 L1100,410 L1200,380 L1200,480 Z", METAL_EDGE)
    for x, y, w, h, c in ((40, 440, 70, 30, HOT_LIGHT), (190, 430, 60, 40, COLD_LIGHT), (880, 430, 80, 36, ALUMINIUM), (1040, 420, 90, 44, HEAT_LIGHT)):
        f.rect(x, y, w, h, c, INK, 2.5, 6)
    # crane: tracked base, cab, boom
    f.rect(820, 470, 280, 50, INK, rx=18)
    for x in range(845, 1090, 40): f.circle(x, 495, 14, IRON, METAL_EDGE, 3)
    f.rect(860, 380, 200, 90, HEAT, INK, 3, 6)
    f.rect(980, 330, 80, 60, HEAT, INK, 3, 6)
    f.rect(992, 342, 56, 34, GLASS, INK, 2, 4)
    f.path("M900,400 L560,90 L585,78 L940,392 Z", HEAT_LIGHT, INK, 3)
    for t in (0.2, 0.4, 0.6, 0.8):
        x1, y1 = 900 + (560 - 900) * t, 400 + (90 - 400) * t
        f.line(x1, y1, x1 + 30, y1 - 8, INK, 2)
    # chains and the magnet
    f.line(566, 92, 540, 200, INK, 3)
    f.line(566, 92, 600, 200, INK, 3)
    # the scrapped car clamped to the magnet's face (drawn first, so the magnet overlaps its roof)
    f.add('<g transform="translate(0 -14)">')
    f.path("M440,300 L480,262 L640,262 L690,300 L710,302 L710,348 L430,348 L430,302 Z", HOT_LIGHT, INK, 3)
    f.path("M470,298 L494,272 L560,272 L560,298 Z", GLASS, INK, 2)
    f.path("M574,298 L574,272 L630,272 L660,298 Z", GLASS, INK, 2)
    f.circle(490, 350, 26, INK)
    f.circle(490, 350, 11, ALUMINIUM)
    f.circle(650, 350, 26, INK)
    f.circle(650, 350, 11, ALUMINIUM)
    f.path("M520,320 L540,330 L530,340", stroke=HEAT, w=3)
    f.add('</g>')
    f.add(f'<ellipse cx="570" cy="206" rx="80" ry="16" fill="{METAL_EDGE}" stroke="{INK}" stroke-width="3"/>')
    f.rect(490, 206, 160, 38, IRON, INK, 3)
    f.add(f'<ellipse cx="570" cy="244" rx="80" ry="16" fill="{IRON}" stroke="{INK}" stroke-width="3"/>')
    f.path("M566,92 C520,140 640,150 600,206", stroke=CURRENT, w=3)
    return f.svg()


# --- Kuvavaihtoehdot (työjono 61.7): Tarkistus 1 (four compasses around a vertical wire) and Ennuste 2 (B along a coil's axis) ---
def _compass(f, cx, cy, ang, r=22):
    """A compass: a white dial and a needle; the N half is the pointed, light red half (shape and colour), the S half the blunt light blue one.
    ang: the N end's direction on the drawing in radians, counterclockwise from the right."""
    f.circle(cx, cy, r, WHITE, INK, 2)
    ux, uy = math.cos(ang), -math.sin(ang)
    nx, ny = -uy, ux
    L, w = r - 3, 5
    f.path(f"M{n(cx + ux * L)},{n(cy + uy * L)} L{n(cx + nx * w)},{n(cy + ny * w)} L{n(cx - nx * w)},{n(cy - ny * w)} Z", NPOLE, INK, 1.3)
    f.path(f"M{n(cx + nx * w)},{n(cy + ny * w)} L{n(cx - ux * L + nx * w)},{n(cy - uy * L + ny * w)} "
           f"L{n(cx - ux * L - nx * w)},{n(cy - uy * L - ny * w)} L{n(cx - nx * w)},{n(cy - ny * w)} Z", SPOLE, INK, 1.3)
    f.circle(cx, cy, 2.4, INK)


def _opt_wire(fid, label, kind):
    f = Fig(fid, 250, label, width=300)
    cx, cy, R = 160, 130, 84
    f.circle(cx, cy, R, "none", RULE_LIGHT, 2.5)
    dot_out(f, cx, cy, 13)
    f.arrow(30, 70, 30, 22, MUTED, 3, 13)
    f.tex(44, 34, r"\text{pohjoinen}", "start", MUTED, 20, w=90)
    for phi in (0, 90, 180, 270):                         # E, N, W, S (counterclockwise from the east)
        a = math.radians(phi)
        ang = {"ccw": a + math.pi / 2, "cw": a - math.pi / 2, "out": a, "same": math.pi / 2}[kind]
        _compass(f, cx + R * math.cos(a), cy - R * math.sin(a), ang, 21)
    return f.svg()


_WIRE = ("Vaihtoehto: pöytä ylhäältä nähtynä, pohjoinen ylhäällä. Keskellä on pystysuora johdin, jossa virta tulee paperista ulos (piste ympyrässä). "
         "Johtimen ympärillä ohuella ympyrällä on neljä kompassia, itä-, pohjois-, länsi- ja eteläpuolella. Kompassien kärkiset pohjoispäät ")


def opt_wire_ccw():
    return _opt_wire("fy73-opt-ccw", _WIRE + "osoittavat ympyrän tangentin suuntaan vastapäivään kiertäen.", "ccw")


def opt_wire_cw():
    return _opt_wire("fy73-opt-cw", _WIRE + "osoittavat ympyrän tangentin suuntaan myötäpäivään kiertäen.", "cw")


def opt_wire_out():
    return _opt_wire("fy73-opt-out", _WIRE + "osoittavat suoraan johtimesta poispäin.", "out")


def opt_wire_same():
    return _opt_wire("fy73-opt-same", _WIRE + "osoittavat kaikki samaan suuntaan, pohjoiseen ylös.", "same")


# Ennuste 2: B / B_keski along the axis from the centre (x = 0) to the end of the coil (x = 1, the end L/2): the same axes, a dashed
# line at 1, and one smooth curve 1 + (e - 1) g(x), g the shape of the model coil's own field (flat in the middle, bending near the end), that ends at e (1; 0,5; 0,05; 1,4).
def _opt_axis(fid, label, e):
    f = Fig(fid, 250, label, width=300, size=22)
    ax = Axes(f, (56, 206), (232, 40), (0, 1), (0, 1.5), [1], [1], "x", r"B/B_\text{keski}", grid=False,
              xfmt=lambda v: r"\text{pää}", origin_label=False)
    f.tex(46, 206, "0", "end")
    f.tex(56, 232, r"\text{keski}", "middle", w=70)
    ax.line([(0, 1), (1, 1)], MUTED, 2, "7 6")
    def b(z):                                              # the model coil of the lesson: L = 20 cm, R = 2 cm, z in units of L/2 (0,1 m)
        a_, R_ = 0.1, 0.02
        return ((a_ + z * a_) / math.hypot(R_, a_ + z * a_) + (a_ - z * a_) / math.hypot(R_, a_ - z * a_)) / (2 * a_ / math.hypot(R_, a_))
    ax.curve(lambda x: 1 + (e - 1) * (1 - b(x)) / (1 - b(1)), 0, 1, COLD, 4)
    return f.svg()


_AXIS = ("Vaihtoehto: kuvaaja, jossa vaaka-akselilla on paikka x käämin akselilla keskeltä (keski) käämin päähän (pää) ja pystyakselilla "
         "magneettivuon tiheys suhteessa keskikohdan arvoon. Katkoviiva on arvossa 1, keskikohdan arvossa. Käyrä ")


def opt_axis_flat():
    return _opt_axis("fy73-opt-flat", _AXIS + "pysyy koko matkan arvossa 1.", 1.0)


def opt_axis_half():
    return _opt_axis("fy73-opt-half", _AXIS + "pysyy keskellä lähes tasaisena ja laskee käämin päässä arvoon 0,5.", 0.5)


def opt_axis_zero():
    return _opt_axis("fy73-opt-zero", _AXIS + "pysyy keskellä lähes tasaisena ja laskee käämin päässä lähes nollaan.", 0.05)


def opt_axis_up():
    return _opt_axis("fy73-opt-up", _AXIS + "pysyy keskellä lähes tasaisena ja kasvaa käämin päässä arvoon noin 1,4.", 1.4)


# --- task figures (teacher B 725): only the given situation ---
def task_two_wires():
    f = Fig("fy73-task-wires", 320, "Kaavakuva: kaksi pitkää yhdensuuntaista suoraa johdinta 10 cm:n etäisyydellä toisistaan. "
            "Vasemman johtimen virta on 4,0 A ja oikean 6,0 A, ja virrat ovat samansuuntaiset.")
    for x, t in ((180, r"4{,}0\,\text{A}"), (420, r"6{,}0\,\text{A}")):
        f.line(x, 30, x, 240, COPPER, 8, cap="round")
        f.arrow(x + 24, 170, x + 24, 90, CURRENT, 3, 14)
        f.tex(x + 38, 130, t, "start", CURRENT, w=90)
    f.arrow(300, 274, 184, 274, INK, 2, 12); f.arrow(300, 274, 416, 274, INK, 2, 12)
    f.line(180, 254, 180, 290, INK, 1.5); f.line(420, 254, 420, 290, INK, 1.5)
    f.tex(300, 300, r"10\,\text{cm}", "middle", w=90)
    return f.svg()


# Work queue 115.B
# task figures (work queue 115.B, learning guidance)
def words(f, x, y, label, anchor="middle", w=None, color=INK):
    f.tex(x, y, r"\text{" + label + "}", anchor, color, w=w)


def tip(f, x, y, ang, color, s=13):
    """A filled arrowhead with its tip at (x, y), pointing at ang (radians, screen coordinates)."""
    c, s_, hw = math.cos(ang), math.sin(ang), s * 0.45
    bx, by = x - c * s, y - s_ * s
    f.path(f"M{n(x)},{n(y)} L{n(bx - s_ * hw)},{n(by + c * hw)} L{n(bx + s_ * hw)},{n(by - c * hw)} Z", color)


def wire_below():
    f = Fig("fy73-wire-below-task", 340, "Periaatekuva: pitkä vaakasuora johdin pöydän yläpuolella etelä–pohjois-suunnassa. Virta kulkee "
            "pohjoiseen. Piste P on suoraan johtimen alapuolella. Kuvassa on ilmansuuntaristi: pohjoinen oikealle, itä "
            "viistosti katsojaa kohti ja ylös ylöspäin.")
    f.path("M40,300 L150,190 H585 L475,300 Z", SAND_LIGHT, SAND_DARK, 1.5)
    f.line(90, 110, 545, 110, COPPER, 9, cap="round")
    f.arrow(250, 84, 360, 84, CURRENT, 3.5, 14); f.tex(372, 84, "I", "start", CURRENT)
    f.line(310, 116, 310, 245, MUTED, 1.5, "5 4")
    f.circle(310, 245, 6, INK); f.tex(325, 245, "P", "start")
    ox, oy = 470, 246
    f.arrow(ox, oy, ox + 90, oy, INK, 2.5, 12); words(f, 580, 270, "pohjoinen", "end", 120)
    f.arrow(ox, oy, ox - 38, oy + 38, INK, 2.5, 12); words(f, ox - 44, oy + 56, "itä", "middle", 50)
    f.arrow(ox, oy, ox, oy - 60, INK, 2.5, 12); words(f, ox + 12, oy - 56, "ylös", "start", 60)
    return f.svg()


def coil_side_view():
    f = Fig("fy73-coil-side-task", 320, "Periaatekuva käämistä etelästä katsottuna. Akseli on itä–länsi-suuntainen: länsi on vasemmalla ja "
            "itä oikealla. Käämin näkyvällä etupuolella virta kulkee jokaisessa kierroksessa alaspäin.")
    x0, dx, cy, rx, ry = 170, 44, 150, 16, 70
    for k in range(7):
        x = x0 + k * dx
        f.path(f"M{x},{cy - ry} A{rx},{ry} 0 0 1 {x},{cy + ry}", stroke=METAL_EDGE, w=2.5)   # far half
    for k in range(7):
        x = x0 + k * dx
        f.path(f"M{x},{cy - ry} A{rx},{ry} 0 0 0 {x},{cy + ry}", stroke=COPPER, w=5)        # near half
        tip(f, x - rx, cy + 12, math.pi / 2, CURRENT, 20)
    f.tex(x0 - rx - 26, cy + 12, "I", "middle", CURRENT)
    f.line(x0, cy - ry, x0 - 50, cy - ry - 30, COPPER, 4); f.line(x0 + 6 * dx, cy - ry, x0 + 6 * dx + 50, cy - ry - 30, COPPER, 4)
    f.arrow(300, 275, 100, 275, INK, 2.5, 12); f.arrow(300, 275, 500, 275, INK, 2.5, 12)
    words(f, 100, 298, "länsi", "middle", 80); words(f, 500, 298, "itä", "middle", 80)
    return f.svg()


FIGURES = {"opt-wire-ccw": opt_wire_ccw, "opt-wire-cw": opt_wire_cw, "opt-wire-out": opt_wire_out, "opt-wire-same": opt_wire_same, "opt-axis-flat": opt_axis_flat, "opt-axis-half": opt_axis_half, "opt-axis-zero": opt_axis_zero, "opt-axis-up": opt_axis_up,
           "hero": hero, "wire-field": wire_field, "coil-field": coil_field, "electromagnet": electromagnet,
           "wire-graph": wire_graph, "coil-dims": coil_dims, "coil-fit": coil_fit,
           "wire-graph-task": wire_graph_task, "task-two-wires": task_two_wires,
           "wire-below-task": wire_below, "coil-side-task": coil_side_view}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "wire-below-task": "safe: figure of task fy7-3-L1-10, does not show the answer",
    "coil-side-task": "safe: figure of task fy7-3-L2-11, does not show the answer",
    "opt-wire-ccw": "safe: one option of Tarkistus 1 (needles tangent counterclockwise), no verdict",
    "opt-wire-cw": "safe: one option of Tarkistus 1 (needles tangent clockwise), no verdict",
    "opt-wire-out": "safe: one option of Tarkistus 1 (needles radially outward), no verdict",
    "opt-wire-same": "safe: one option of Tarkistus 1 (needles all pointing north), no verdict",
    "opt-axis-flat": "safe: one option of Ennuste 2 (B at the end of the coil: equal), no verdict",
    "opt-axis-half": "safe: one option of Ennuste 2 (B at the end of the coil: about half), no verdict",
    "opt-axis-zero": "safe: one option of Ennuste 2 (B at the end of the coil: nearly zero), no verdict",
    "opt-axis-up": "safe: one option of Ennuste 2 (B at the end of the coil: larger), no verdict",
    "wire-field": "reveals: the field circles and their direction around a wire (right-hand rule)",
    "coil-field": "reveals: the coil's field inside and outside, which end is N",
    "electromagnet": "reveals: an electromagnet holds iron only while the current flows",
    "wire-graph": "reveals: B of a 10 A wire at 1, 2 and 4 cm (200, 100, 50 µT)",
    "wire-graph-task": "safe: B(r) curve of a straight wire with three marked points, current and values not written",
    "coil-dims": "safe: a coil with N, l, I and B labelled, no values",
    "coil-fit": "safe: example data B against I in a coil (six points and a fitted line), slope not written",
}
