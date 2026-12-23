"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy7-2` writes them into lesson.md.
Colours (FY7 brief): force #c92a2a, velocity #1971c2, magnetic field #2b8a3e (• out of the page, × into it), electric
field #8a5f22, an ion beam (a current of ions) #7048e8. Positive particles #f2a69c, negative #d0e6fb, the sign drawn."""
import math
from figlib import (Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT,
                    GOOD, GOOD_LIGHT, GLASS, WATER, ALUMINIUM, METAL_EDGE, IRON, COPPER, ICE, PAPER, SAND, SAND_LIGHT, SAND_DARK, n)
import herolib as H
from fbd import FBD, FORCE as FBD_FORCE

FORCE, VEL, FIELD, EFIELD, BEAM = HOT, COLD, GOOD, "#8a5f22", "#7048e8"
e, mp, md, u = 1.602e-19, 1.673e-27, 3.344e-27, 1.661e-27


def out_mark(f, x, y, r=8):
    """Magnetic field out of the page: a dot in a circle."""
    f.circle(x, y, r, "none", FIELD, 2)
    f.circle(x, y, 2.6, FIELD)


def in_mark(f, x, y, a=6):
    """Magnetic field into the page: a cross."""
    f.line(x - a, y - a, x + a, y + a, FIELD, 2.2)
    f.line(x - a, y + a, x + a, y - a, FIELD, 2.2)


def seg_dist(px, py, x1, y1, x2, y2):
    """Distance from a point to a segment (figure units)."""
    dx, dy = x2 - x1, y2 - y1
    t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(px - x1 - t * dx, py - y1 - t * dy)


def charge(f, x, y, positive=True, r=13):
    f.circle(x, y, r, HOT_LIGHT if positive else COLD_LIGHT, INK, 2)
    f.line(x - r * 0.5, y, x + r * 0.5, y, INK, 2.5)
    if positive: f.line(x, y - r * 0.5, x, y + r * 0.5, INK, 2.5)


def force_dir():
    f = Fig("fy72-dir", 340, "Kaavakuva: kaksi paneelia, joissa magneettikenttä osoittaa paperiin sisään, mitä kuvaavat vihreät ristit. "
            "Vasemmalla positiivinen hiukkanen liikkuu oikealle, ja magneettinen voima osoittaa ylöspäin. Oikealla negatiivinen "
            "hiukkanen liikkuu samoin oikealle, ja voima osoittaa alaspäin. Voima on kohtisuorassa sekä nopeutta että kenttää vastaan.")
    f.line(300, 16, 300, 324, RULE, 2, "6 6")
    for cx, pos in ((150, True), (450, False)):
        for i in range(4):
            for j in range(4):
                x, y = cx - 105 + 70 * i, 56 + 70 * j
                if abs(x - cx) < 60 and abs(y - 196) < 40: continue
                if x == cx - 35 and y == (126 if pos else 266): continue   # room for the force's label
                in_mark(f, x, y)
        y0 = 196
        f.arrow(cx - 70, y0, cx + 40, y0, VEL, 3.5, 16)
        f.tex(cx + 48, y0, r"\overline{v}", "start", VEL)
        dy = -1 if pos else 1
        f.arrow(cx - 70, y0, cx - 70, y0 + dy * 88, FORCE, 3.5, 16)
        f.tex(cx - 60, y0 + dy * 78, r"\overline{F}_\text{m}", "start", FORCE)
        charge(f, cx - 70, y0, pos)
        f.tex(cx, 316, r"\text{positiivinen } q" if pos else r"\text{negatiivinen } q", "middle", w=220)
    f.tex(16, 24, r"\overline{B}\ \text{paperiin}", "start", FIELD, w=170)
    return f.svg()


def circle_path():
    f = Fig("fy72-circle", 360, "Kaavakuva: positiivinen hiukkanen kiertää ympyrärataa myötäpäivään magneettikentässä, joka osoittaa "
            "paperista ulos (vihreät pisteympyrät). Radan neljässä kohdassa sininen nopeusnuoli on radan tangentin suuntainen ja "
            "punainen magneettisen voiman nuoli osoittaa kohti ympyrän keskipistettä. Nuolet ovat joka kohdassa yhtä pitkät, "
            "koska vauhti ei muutu. Keskipisteestä rataan on piirretty säde r.")
    cx, cy, R = 300, 180, 120
    segs = []                                      # the arrows and labels: no field mark under them
    for ang in (90, 0, 270, 180):
        a = math.radians(ang); x, y = cx + R * math.cos(a), cy - R * math.sin(a)
        segs += [(x, y, x + 62 * math.sin(a), y + 62 * math.cos(a)), (x, y, x + (cx - x) * 0.46, y + (cy - y) * 0.46)]
    segs += [(370, 56, 400, 56), (314, 136, 360, 136), (cx - 70, cy + 22, cx - 34, cy + 22)]
    for i in range(-3, 4):
        for j in range(-2, 3):
            x, y = cx + 76 * i, cy + 66 * j
            if abs(math.hypot(x - cx, y - cy) - R) < 26 or (i == 0 and j == 0): continue
            if x < 40 or x > 560: continue
            if any(seg_dist(x, y, *sg) < 22 for sg in segs): continue
            out_mark(f, x, y)
    f.circle(cx, cy, R, "none", INK, 2.5)
    f.line(cx, cy, cx + R * math.cos(math.radians(225)), cy - R * math.sin(math.radians(225)), MUTED, 2, "7 5")
    f.circle(cx, cy, 4, INK)
    f.tex(cx - 52, cy + 22, "r", "middle")
    for ang in (90, 0, 270, 180):                 # positions on the circle (degrees, counterclockwise from +x)
        a = math.radians(ang)
        x, y = cx + R * math.cos(a), cy - R * math.sin(a)
        tx, ty = math.sin(a), math.cos(a)          # clockwise tangent in screen coordinates
        f.arrow(x, y, x + 62 * tx, y + 62 * ty, VEL, 3.5, 15)
        f.arrow(x, y, x + (cx - x) * 0.46, y + (cy - y) * 0.46, FORCE, 3.5, 15)
        charge(f, x, y, True, 11)
        if ang == 90:
            f.tex(x + 70, y - 4, r"\overline{v}", "start", VEL)
            f.tex(x + 14, y + 44, r"\overline{F}_\text{m}", "start", FORCE)
    f.tex(584, 24, r"\overline{B}\ \text{paperista ulos}", "end", FIELD, w=230)
    f.tex(584, 336, r"\text{myötäpäivään}", "end", w=170)
    return f.svg()


def r_graph():
    f = Fig("fy72-rv", 340, "Kuvaaja mittakaavassa: ympyräradan säde r senttimetreinä hiukkasen vauhdin v funktiona, kun magneettikenttä "
            "on 0,20 teslaa. Protonin suora nousee origosta arvoon 10,4 cm vauhdilla 2,0 miljoonaa metriä sekunnissa, deuteronin "
            "suora kaksi kertaa jyrkemmin arvoon 20,9 cm. Säde on suoraan verrannollinen vauhtiin ja massaan. Kuvaaja näyttää säteen r, ei halkaisijaa 2r.")
    ax = Axes(f, (96, 286), (424, 52), x=(0, 2.0), y=(0, 22), xticks=[0.5, 1.0, 1.5, 2.0], yticks=[5, 10, 15, 20],
              xlabel=r"v\ (10^6\,\text{m/s})", ylabel=r"r\ (\text{cm})", xfmt=lambda v: fi(v, 1))
    rp = lambda v: mp * v * 1e6 / (e * 0.20) * 100
    rd = lambda v: md * v * 1e6 / (e * 0.20) * 100
    ax.line([(0, 0), (2.0, rp(2.0))], INK, 3)
    ax.line([(0, 0), (2.0, rd(2.0))], WATER, 3)
    for v in (1.0, 2.0):
        ax.point(v, rp(v), INK); ax.point(v, rd(v), WATER)
    f.tex(ax.X(1.5), ax.Y(rp(1.5)) + 48, r"\text{protoni}", "middle", INK, w=110)
    f.tex(ax.X(2.0) - 16, ax.Y(rd(2.0)) - 2, r"\text{deuteroni}", "end", WATER, w=130)
    f.tex(ax.X(0.08), ax.Y(17.5), r"B = 0{,}20\,\text{T}", "start", w=130, bg=True)   # under the axis name, which stands beside the arrow tip
    return f.svg()


def spectrometer():
    f = Fig("fy72-ms", 410, "Periaatekuva, ei mittakaavassa: massaspektrometri. Vasemmalla ionilähde. Ionit kulkevat ensin "
            "nopeusvalitsimen läpi: levyjen välillä sähkökenttä osoittaa ylöspäin ja magneettikenttä paperista ulos, ja "
            "suoraan kulkevaan ioniin vaikuttavat yhtä suuret vastakkaiset voimat, sähköinen ylös ja magneettinen alas. Raon "
            "jälkeen ionit kaartuvat toisessa magneettikentässä puoliympyrän ja osuvat ilmaisimeen. Raskaampien ionien "
            "puoliympyrä on suurempi, joten ne osuvat kauemmas raosta. Osumakohdan etäisyys raosta on radan halkaisija 2r.")
    yb = 78                                        # the beam line
    # ion source
    f.rect(14, yb - 18, 46, 36, ALUMINIUM, INK, 2, 5)
    f.tex(37, yb + 42, r"\text{lähde}", "middle", w=80)
    # velocity selector: plates, E arrows, B marks, forces on an ion
    f.rect(84, yb - 46, 190, 10, METAL_EDGE, INK, 1.5, 2)
    f.rect(84, yb + 36, 190, 10, METAL_EDGE, INK, 1.5, 2)
    for x in (104, 254):
        f.line(x, yb + 34, x, yb - 32, EFIELD, 2)
        f.path(f"M{x},{yb - 34} L{x - 6},{yb - 20} L{x + 6},{yb - 20} Z", EFIELD)
    for x in (124, 232):
        out_mark(f, x, yb - 20, 7); out_mark(f, x, yb + 20, 7)
    f.tex(179, 16, r"\text{nopeusvalitsin}", "middle", w=200)
    # the deflection chamber: B2 out of the page, two semicircles back to the detector on its left wall
    wall = 330
    r1, r2 = 106, 126                              # a lighter and a heavier ion; schematic, not to scale (the ratio is exaggerated)
    f.rect(wall, yb - 30, 250, 2 * r2 + 70, GLASS, None)
    f.rect(wall, yb - 30, 250, 2 * r2 + 70, "none", INK, 2.5, 6)
    for i in range(3):
        for j in range(4):
            x, y = wall + 70 + 66 * i, yb + 30 + 62 * j
            out_mark(f, x, y, 7)
    f.tex(574, yb - 12, r"\overline{B}_2", "end", FIELD)
    f.line(60, yb, wall, yb, BEAM, 3)
    for r, w in ((r1, 3), (r2, 3)):
        f.path(f"M{wall},{yb} A{r},{r} 0 0 1 {wall},{yb + 2 * r}", stroke=BEAM, w=w)
    # detector on the left wall below the slit
    f.rect(wall - 10, yb + 20, 10, 2 * r2 + 14, INK)
    for r in (r1, r2): f.circle(wall - 5, yb + 2 * r, 5, HEAT_LIGHT, INK, 1.5)
    f.tex(wall - 18, yb + 2 * r2 + 50, r"\text{ilmaisin}", "end", w=110)
    f.tex(wall - 56, yb + 2 * r1, r"\text{kevyempi}", "end", BEAM, w=130)
    f.tex(wall - 22, yb + 2 * r2 + 2, r"\text{raskaampi}", "end", BEAM, w=130)
    # 2r of the lighter ion
    xd = wall - 34
    f.line(xd, yb, xd, yb + 2 * r1, INK, 1.5)
    for y in (yb, yb + 2 * r1): f.line(xd - 6, y, xd + 6, y, INK, 1.5)
    f.tex(xd - 10, yb + r1 + 16, "2r", "end")
    # forces on an ion in the selector, drawn on its own row under the plates
    ix = 160
    f.arrow(ix, yb, ix, yb - 28, FORCE, 3, 11)
    f.arrow(ix, yb, ix, yb + 28, FORCE, 3, 11)
    charge(f, ix, yb, True, 8)
    f.tex(ix + 14, yb - 22, r"\overline{F}_\text{s}", "start", FORCE)
    f.tex(ix + 14, yb + 22, r"\overline{F}_\text{m}", "start", FORCE)
    f.tex(104, yb + 80, r"\overline{E}", "middle", EFIELD)
    f.tex(232, yb + 80, r"\overline{B}_1", "middle", FIELD)
    return f.svg()


def track_sign():
    """Task figure: a track in a field into the page that bends down. The sign of the charge is not given."""
    f = Fig("fy72-track", 330, "Kaavakuva: tyhjiökammiossa magneettikenttä osoittaa paperiin sisään (vihreät ristit). Hiukkanen "
            "tulee vasemmalta vaakasuoraan oikealle, ja sen rata kaartuu ympyränkaarena alaspäin. Hiukkasen varauksen merkkiä "
            "ei ole merkitty.")
    f.rect(40, 30, 520, 270, GLASS, None)
    f.rect(40, 30, 520, 270, "none", INK, 2.5, 6)
    R = 190
    ang = math.radians(62); px, py = 40 + R * math.sin(ang), 100 + R - R * math.cos(ang)
    for i in range(7):
        for j in range(4):
            x, y = 80 + 74 * i, 62 + 70 * j
            th = math.atan2(x - 40, 100 + R - y)           # a cross keeps clear of the dashed track and the particle
            d_track = abs(math.hypot(x - 40, y - 100 - R) - R) if 0 <= th <= ang else 1e9
            if d_track < 22 or math.hypot(x - px, y - py) < 36: continue
            in_mark(f, x, y)
    f.line(14, 100, 40, 100, INK, 2.5, "6 4")
    f.path(f"M40,100 A{R},{R} 0 0 1 {n(40 + R * math.sin(math.radians(62)))},{n(100 + R - R * math.cos(math.radians(62)))}", stroke=INK, w=2.5, extra='stroke-dasharray="6 4"')
    a = math.radians(62); x, y = 40 + R * math.sin(a), 100 + R - R * math.cos(a)
    f.circle(x, y, 11, ALUMINIUM, INK, 2)
    f.tex(552, 270, r"\overline{B}\ \text{paperiin}", "end", FIELD, w=170, bg=True)
    return f.svg()


# Task fy7-2-L2-08: an electron (m = 9,109e-31 kg, q = -1,602e-19 C) moves up the page at 3,0e6 m/s in a homogeneous
# field of 0,50 mT out of the page. The magnetic force |q| v B = 2,4e-16 N points left (v x B points right for a positive
# charge); its weight 8,9e-30 N is negligible. Four option diagrams to one scale, the same force arrow length and the
# velocity beside the body in each (FBD.motion, velocity blue); only "pick-vasen" is right, each other has one error.
PK_BODY, PK_L = (150, 170, 100, 40), 80          # the electron as a rectangle; every force arrow is PK_L figure units
PK_DESC = ("Voimakuvio mittakaavassa: elektroni suorakulmiona. Kappaleen vasemman yläkulman yläpuolella on sininen "
           "nopeuden nuoli v suoraan ylöspäin; se ei ole voima. ")


def _pick(name, desc, vec=None, out=False, wrong=None):
    """An option of task fy7-2-L2-08: the magnetic force F_m as a red arrow of length PK_L from the middle of a side
    (vec: its direction, y up) or, as an error, out of the page along the field (out=True: a red circled dot on the
    body); the velocity v beside the body, up, in every option."""
    cx, cy, w, h = PK_BODY
    f = Fig(f"fy72-pick-{name}", 250, desc, width=300)
    d = FBD(f, 1.0, body=PK_BODY, a_dir=None if wrong else vec, wrong=wrong)
    if vec is not None:
        at = (cx + vec[0] * w / 2, cy - vec[1] * h / 2)
        lab = (34, 4) if vec[1] else (0, 26)
        d.force("F_m", (vec[0] * PK_L, vec[1] * PK_L), at, "other", tex=r"\overline{F}_\text{m}", lab=lab)
    d.draw()
    if out:                                           # the error: the force drawn along B, out of the page
        f.circle(cx, cy, 12, "none", FBD_FORCE, 3)
        f.circle(cx, cy, 4, FBD_FORCE)
        f.tex(cx + 24, cy - 40, r"\overline{F}_\text{m}", "start", FBD_FORCE)
    d.motion(r"\overline{v}", (0, 1), (cx - w / 2 - 14, cy - h / 2 - 12), length=70, lab=(0, -16))
    return f.svg()


def pick_vasen():
    return _pick("vasen", PK_DESC + "Kappaleen vasemman kyljen keskeltä lähtee magneettinen voima F m vaakasuoraan "
                 "vasemmalle, kohtisuoraan nopeutta vastaan.", vec=(-1, 0))


def pick_oikea():
    return _pick("oikea", PK_DESC + "Kappaleen oikean kyljen keskeltä lähtee magneettinen voima F m vaakasuoraan "
                 "oikealle, kohtisuoraan nopeutta vastaan.", vec=(1, 0),
                 wrong="the right-hand rule for a positive charge: the electron is negative, so the force points left")


def pick_ylos():
    return _pick("ylos", PK_DESC + "Kappaleen yläpinnan keskeltä lähtee magneettinen voima F m suoraan ylöspäin, "
                 "nopeuden suuntaan.", vec=(0, 1),
                 wrong="the force drawn along the velocity, as if the field sped the electron up: F_m is perpendicular to v")


def pick_ulos():
    return _pick("ulos", PK_DESC + "Kappaleen keskellä on punainen ympyrä, jonka sisällä on piste: magneettinen voima "
                 "F m osoittaa paperista ulos eli kentän suuntaan. Paperin tasossa ei ole voiman nuolta.", out=True,
                 wrong="the force drawn along the field B, out of the page: F_m is perpendicular to B as well as to v")


def hero():
    """Opening illustration: a radiocarbon laboratory. A piece of old wood is the sample; its ions fly through a vacuum
    tube between the poles of a large electromagnet and split into two beams that hit two spots on a detector."""
    f = H.hero("fy72-hero", "Kuvitus: radiohiililaboratorio. Pöydällä on vanha puunpala näytteenä. Sen hiili-ioneista syntyvä säde "
               "kulkee tyhjiöputkessa suuren sähkömagneetin napojen välistä, kaartuu ja jakautuu kahdeksi säteeksi, jotka osuvat "
               "ilmaisimen kahteen eri kohtaan. Näytöllä näkyy kaksi eri korkuista piikkiä.")
    f.rect(0, 0, 1200, 600, PAPER)
    # the bench low in the picture, so the apparatus fills the height and reads at tile size (audit 2026-11-11)
    yb = 470
    f.rect(0, 0, 1200, yb, H.grad(f, "fy72h-wall", GLASS, "#e3dccb"))
    for x in range(0, 1200, 150): f.line(x, 0, x, yb, WHITE, 3, None)
    f.rect(0, yb, 1200, 26, SAND, INK, 3)
    f.rect(0, yb + 26, 1200, 600 - yb - 26, SAND_LIGHT)
    for x in (120, 1080): f.rect(x - 14, yb + 26, 28, 600 - yb - 26, SAND_DARK)
    # the sample: a large piece of old wood on a low plinth at the left
    f.rect(40, yb - 26, 140, 26, ALUMINIUM, INK, 3, 6)
    f.path(f"M52,{yb - 26} L78,{yb - 104} L162,{yb - 116} L178,{yb - 26} Z", "#a97a35", INK, 3)
    for k in range(3): f.path(f"M{92 + 24 * k},{yb - 104 - 3 * k} q10,26 2,68", stroke="#8a5f22", w=3)
    # ion source box and the vacuum tube to the magnet, on the beam's height yc
    yc = 312
    f.rect(200, yc - 70, 130, 140, ALUMINIUM, INK, 3, 10)
    f.rect(250, yc + 70, 30, yb - yc - 70, METAL_EDGE, INK, 3)
    f.circle(265, yc, 22, IRON, INK, 3)
    f.rect(330, yc - 22, 180, 44, GLASS, INK, 3, 6)
    f.path(f"M265,{yc} H500", stroke=BEAM, w=14, extra='stroke-linecap="round" stroke-opacity="0.85"')
    # the electromagnet: an iron yoke behind, pole pieces with copper coils above and below the gap
    f.rect(500, 118, 300, yb - 118, METAL_EDGE, INK, 3, 10)
    f.rect(510, 128, 280, 42, IRON, INK, 3, 6)
    f.rect(510, yb - 44, 280, 34, IRON, INK, 3, 6)
    for y0 in (172, yc + 48):
        f.rect(520, y0, 260, 90 if y0 == 172 else yb - 48 - y0, H.grad(f, f"fy72h-coil{y0}", COPPER, "#8a5f22"), INK, 3, 10)
        for x in range(538, 780, 22): f.line(x, y0 + 4, x, y0 + (86 if y0 == 172 else yb - 52 - y0), "#8a5f22", 2)
    f.rect(510, yc - 46, 280, 92, GLASS, INK, 3, 10)          # the gap between the poles with the beam tube in it
    f.path(f"M500,{yc} C600,{yc} 700,{yc - 6} 770,{yc - 30}", stroke=WHITE, w=34, extra='stroke-linecap="round"')
    f.path(f"M500,{yc} C600,{yc} 700,{yc - 6} 770,{yc - 30}", stroke=BEAM, w=14, extra='stroke-linecap="round" stroke-opacity="0.85"')
    # two beams leaving the magnet towards the detector, the lighter one bent more
    f.path(f"M800,{yc - 46} C840,{yc - 74} 872,{yc - 120} 902,{yc - 178}", stroke=GLASS, w=44, extra='stroke-linecap="round"')
    f.path(f"M772,{yc - 31} C835,{yc - 66} 870,{yc - 120} 902,{yc - 178}", stroke=BEAM, w=12, extra='stroke-linecap="round"')
    f.path(f"M772,{yc - 27} C845,{yc - 50} 900,{yc - 74} 942,{yc - 96}", stroke=BEAM, w=8, extra='stroke-linecap="round" stroke-opacity="0.8"')
    # detector plate with two glowing spots, on a slim post
    f.rect(958, 290, 24, yb - 290, METAL_EDGE, INK, 3, 4)
    f.path("M870,110 L966,80 L1030,280 L934,310 Z", METAL_EDGE, INK, 3)
    for x, y, r in ((904, yc - 178, 24), (944, yc - 96, 16)):
        f.circle(x, y, r + 16, HEAT_LIGHT)
        f.circle(x, y, r, HEAT, INK, 2.5)
    # a screen with two peaks of different height
    f.rect(1012, 300, 170, 140, INK, None, 0, 10)
    f.rect(1024, 312, 146, 116, INK, MUTED, 2, 6)
    f.path("M1032,414 L1060,414 L1072,328 L1084,414 L1110,414 L1120,394 L1130,414 L1162,414", stroke=GOOD_LIGHT, w=5,
           extra='stroke-linejoin="round"')
    f.rect(1082, 440, 30, yb - 440, IRON)
    return f.svg()


def r_points():
    f = Fig("fy72-rp", 340, "Kuvaaja mittakaavassa: tuntemattoman hiukkasen ympyräradan säde r senttimetreinä hiukkasen vauhdin v funktiona, "
            "kun magneettikenttä on 0,20 teslaa. Neljä mittauspistettä vauhdeilla 0,5; 1,0; 1,5 ja 2,0 miljoonaa metriä sekunnissa. "
            "Pisteiden kautta kulkee ohut harmaa suora origosta.")
    ax = Axes(f, (96, 286), (424, 52), x=(0, 2.0), y=(0, 22), xticks=[0.5, 1.0, 1.5, 2.0], yticks=[5, 10, 15, 20],
              xlabel=r"v\ (10^6\,\text{m/s})", ylabel=r"r\ (\text{cm})", xfmt=lambda v: fi(v, 1))
    rx = lambda v: md * v * 1e6 / (e * 0.20) * 100
    ax.line([(0, 0), (2.0, rx(2.0))], MUTED, 1.5)
    for v in (0.5, 1.0, 1.5, 2.0):
        ax.point(v, rx(v), WATER)
    f.tex(ax.X(0.08), ax.Y(17.5), r"B = 0{,}20\,\text{T}", "start", w=130, bg=True)
    return f.svg()


# --- Kuvavaihtoehdot (työjono 61.7): the picture options of Ennuste 2 (the radius when the speed doubles) ---
# Slit at the lower left, the field out of the page (as in the experiment), the proton leaves the slit upwards; the original
# orbit (radius r) is dashed grey, the new one solid with radius r/2, r, 2r or 4r, all to scale (r = 30 units).
OPT_R, OPT_X0, OPT_Y0 = 30, 36, 176


def _opt_radius(fid, label, k):
    f = Fig(fid, 222, label, width=330, size=22)
    x0, y0, r = OPT_X0, OPT_Y0, OPT_R
    arcs = [r * m for m in (0.5, 1, 2, 4)]
    for i in range(7):                                   # the field marks: the same in all four, clear of every candidate orbit
        for j in range(5):
            x, y = 60 + 38 * i, 22 + 38 * j
            if y > y0 - 12 or (y < 44 and x > 200): continue
            if any(abs(math.hypot(x - (x0 + a), y - y0) - a) < 12 for a in arcs): continue
            out_mark(f, x, y, 7)
    f.line(8, y0, x0 - 7, y0, METAL_EDGE, 6)
    f.line(x0 + 7, y0, 322, y0, METAL_EDGE, 6)
    f.tex(x0, y0 + 26, r"\text{rako}", "middle", w=70)
    f.tex(300, y0 + 26, r"\text{ilmaisin}", "end", w=100)
    f.tex(326, 20, r"\overline{B}\ \text{ulos}", "end", FIELD, w=110)
    f.add(f'<path d="M{x0},{y0} A{r} {r} 0 0 1 {x0 + 2 * r},{y0}" fill="none" stroke="{MUTED}" stroke-width="3" stroke-dasharray="7 6"/>')
    R = r * k
    f.add(f'<path d="M{x0},{y0} A{R:g} {R:g} 0 0 1 {x0 + 2 * R:g},{y0}" fill="none" stroke="{VEL}" stroke-width="3.5"/>')
    f.arrow(x0, y0, x0, y0 - 22, VEL, 3.5, 13)
    f.circle(x0, y0, 5, HOT_LIGHT, INK, 2)
    return f.svg()


_RADIUS = ("Vaihtoehto: tyhjiökammion pohjalla on ilmaisin ja vasemmalla rako; magneettikenttä osoittaa paperista ulos, mitä kuvaavat "
           "vihreät pisteympyrät. Protoni lähtee raosta ylöspäin. Katkoviivainen harmaa puoliympyrä on alkuperäinen rata, "
           "jonka säde on r, ja yhtenäinen sininen puoliympyrä on uusi rata, ")


def opt_radius_half():
    return _opt_radius("fy72-opt-half", _RADIUS + "jonka säde on puolet alkuperäisestä, r/2.", 0.5)


def opt_radius_same():
    return _opt_radius("fy72-opt-same", _RADIUS + "jonka säde on sama r ja joka peittää alkuperäisen radan.", 1)


def opt_radius_double():
    return _opt_radius("fy72-opt-double", _RADIUS + "jonka säde on kaksinkertainen, 2r.", 2)


def opt_radius_quad():
    return _opt_radius("fy72-opt-quad", _RADIUS + "jonka säde on nelinkertainen, 4r.", 4)


# --- teoriakuvat (docs/audits/2026-12-23-teoriakuvat/FY7) ---
def head(f, x, y, ang, color, s=12):
    """Nuolenpää kulmaan ang (asteina, 0 = oikealle, 90 = ylös)."""
    a = math.radians(ang); u = (math.cos(a), -math.sin(a)); p = (-u[1], u[0])
    tip = (x + u[0] * s, y + u[1] * s)
    b1 = (x - u[0] * s + p[0] * s * .8, y - u[1] * s + p[1] * s * .8)
    b2 = (x - u[0] * s - p[0] * s * .8, y - u[1] * s - p[1] * s * .8)
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in (tip, b1, b2)) + " Z", color)


def syklotroni():
    """Positiivinen hiukkanen, B paperista ulos → v × B kääntää myötäpäivään. Raossa E kiihdyttää; säde r_n = r_1·√n."""
    r1, g, cx, cy, Rd = 50.0, 40.0, 300.0, 300.0, 196.0
    rs = [r1 * math.sqrt(k) for k in range(1, 7)]
    ys = [0.0]
    for k, r in enumerate(rs): ys.append(ys[-1] + (2 * r if k % 2 == 0 else -2 * r))
    shift = cy - (min(ys) + max(ys)) / 2
    ys = [y + shift for y in ys]
    f = Fig("fy72-syklotroni", 620, "Periaatekuva ylhäältä, ei mittakaavassa. Kaksi puoliympyrän muotoista D-elektrodia, joiden "
            "välissä on rako. Magneettikenttä osoittaa paperista ulos. Positiivinen hiukkanen lähtee raon vasemmasta reunasta läheltä keskustaa ja kiertää "
            "myötäpäivään puoliympyrä kerrallaan: oikeassa D:ssä ylhäältä alas, vasemmassa alhaalta ylös. Jokaisella raon "
            "ylityksellä sähkökenttä kasvattaa sen vauhtia, joten puoliympyrän säde kasvaa. Raon sähkökentän suunta vaihtuu "
            "puolen kierroksen välein; kuvassa kenttä osoittaa oikealle.")
    xl, xr = cx - g / 2, cx + g / 2
    for x, sweep in ((xr, 1), (xl, 0)):
        f.path(f"M{n(x)},{n(cy - Rd)} A{Rd:g},{Rd:g} 0 0 {sweep} {n(x)},{n(cy + Rd)} Z", "#eef0f2", IRON, 3)
    for x in (cx - 160, cx - 80, cx + 80, cx + 160):
        for y in (cy - 80, cy + 40, cy + 120):
            if math.hypot(x - cx, y - cy) < Rd - 12:
                f.circle(x, y, 8, WHITE, MUTED, 2); f.circle(x, y, 3, MUTED)
    f.arrow(xl + 2, cy - 160, xr - 2, cy - 160, BEAM, 3.5, 13)
    f.arrow(xl + 2, cy + 160, xr - 2, cy + 160, BEAM, 3.5, 13)
    # rata: vuorotellen rako ja puoliympyrä
    x = xl
    pts_path = f"M{n(xl)},{n(ys[0])}"
    for k, r in enumerate(rs):
        a, b = (xl, xr) if k % 2 == 0 else (xr, xl)
        pts_path += f" L{n(b)},{n(ys[k])} A{r:.1f},{r:.1f} 0 0 1 {n(b)},{n(ys[k + 1])}"
    pts_path += f" L{n(xr)},{n(ys[6])}"
    f.path(pts_path, "none", HOT, 3.5)
    head(f, xr - 8, ys[6], 0, HOT, 11)
    for k in (0, 2, 4):
        head(f, xr + rs[k], (ys[k] + ys[k + 1]) / 2, 270, HOT, 12)
    for k in (1, 3, 5):
        head(f, xl - rs[k], (ys[k] + ys[k + 1]) / 2, 90, HOT, 12)
    f.circle(xl, ys[0], 10, HOT, INK, 2)
    f.line(xl - 5, ys[0], xl + 5, ys[0], WHITE, 3); f.line(xl, ys[0] - 5, xl, ys[0] + 5, WHITE, 3)
    # vaihtojännite
    f.line(cx - 80, cy + Rd * math.cos(math.asin((80 - g / 2) / Rd)), cx - 80, 550, INK, 3)
    f.line(cx + 80, cy + Rd * math.cos(math.asin((80 - g / 2) / Rd)), cx + 80, 550, INK, 3)
    f.line(cx - 80, 550, cx - 26, 550, INK, 3); f.line(cx + 26, 550, cx + 80, 550, INK, 3)
    f.circle(cx, 550, 26, WHITE, INK, 3)
    f.path(f"M{n(cx - 15)},550 q8,-16 15,0 t15,0", "none", INK, 3)
    f.tex(cx, 600, r"\text{vaihtojännite}", "middle")
    f.tex(cx, 30, r"\overline{E}\ \text{raossa vaihtaa suuntaa}", "middle", BEAM)
    f.line(cx, 46, cx, cy - 168, BEAM, 1.5)
    f.tex(104, 72, r"\text{D-elektrodi}", "middle")
    f.circle(470, 72, 9, WHITE, MUTED, 2); f.circle(470, 72, 3.5, MUTED)
    f.tex(486, 72, r"\overline{B}\ \text{ulos}", "start", MUTED)
    f.tex(xl - 16, ys[0] - 20, r"q > 0", "end", HOT, bg=True)
    return f.svg()


FIGURES = {"opt-radius-half": opt_radius_half, "opt-radius-same": opt_radius_same, "opt-radius-double": opt_radius_double, "opt-radius-quad": opt_radius_quad,
           "hero": hero, "force-dir": force_dir, "circle-path": circle_path, "r-graph": r_graph, "spectrometer": spectrometer,
           "track-sign": track_sign, "pick-vasen": pick_vasen, "pick-oikea": pick_oikea, "pick-ylos": pick_ylos,
           "pick-ulos": pick_ulos, "r-points": r_points,
           "syklotroni": syklotroni}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "opt-radius-half": "safe: one option of Ennuste 2 (radius halves), no verdict",
    "opt-radius-same": "safe: one option of Ennuste 2 (radius unchanged), no verdict",
    "opt-radius-double": "safe: one option of Ennuste 2 (radius doubles), no verdict",
    "opt-radius-quad": "safe: one option of Ennuste 2 (radius quadruples), no verdict",
    "r-points": "safe: r against v for an unknown particle at 0,20 T, four points on the line (task fy7-2-L2-09); the mass is not marked",
    "force-dir": "reveals: the direction of the magnetic force for a positive and a negative charge in a field into the page",
    "circle-path": "reveals: the force points to the centre and the speed stays constant on the circle",
    "r-graph": "reveals: r grows in proportion to v and to m (proton and deuteron at 0,20 T)",
    "spectrometer": "reveals: the heavier ion lands farther from the slit",
    "track-sign": "safe: a track bending down in a field into the page, the sign of the charge not marked",
    "pick-vasen": "reveals: the right option of task fy7-2-L2-08 (an electron moving up in a field out of the page: F_m to the left)",
    "pick-oikea": "safe: a wrong option of task fy7-2-L2-08 (the force on an electron drawn as for a positive charge)",
    "pick-ylos": "safe: a wrong option of task fy7-2-L2-08 (the magnetic force drawn along the velocity)",
    "pick-ulos": "safe: a wrong option of task fy7-2-L2-08 (the magnetic force drawn out of the page, along the field)",
    "syklotroni": "reveals: in a cyclotron the radius of the half circles grows as the gap field speeds the particle up",
}
