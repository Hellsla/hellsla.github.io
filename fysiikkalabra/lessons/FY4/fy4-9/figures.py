"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy4-9` writes them into lesson.md."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT,
                    GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COPPER, SAND_LIGHT, SAND, GLASS, ICE, PAPER, n)
import herolib as H

RED = HOT              # forces and impulse (#c92a2a)
BLUE = COLD            # velocity (#1971c2)
PURPLE = "#7048e8"     # momentum: its own colour, apart from velocity, force and acceleration


def pent(cx, cy, R, rot):
    """The path of a regular pentagon of circumradius R centred at (cx, cy), turned by rot degrees."""
    pts = [(cx + R * math.cos(math.radians(rot + 72 * k - 90)), cy + R * math.sin(math.radians(rot + 72 * k - 90))) for k in range(5)]
    return "M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z"


def ball(f, x, y, r, kind):
    """A football (white with a dark centre pentagon and five dark patches cut by the rim) or a bowling ball (finger holes)."""
    if kind == "jalka":
        cid = f"{f.fid}-c{len(f.defs)}"
        f.defs_add(f'<clipPath id="{cid}"><circle cx="{n(x)}" cy="{n(y)}" r="{r:g}"/></clipPath>')
        f.circle(x, y, r, WHITE)
        f.path(pent(x, y, r * 0.34, 0), INK)
        for k in range(5):
            a = math.radians(72 * k + 90)
            ex, ey = x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0
            f.path(pent(ex, ey, r * 0.36, 36), INK, extra=f'clip-path="url(#{cid})"')
        for k in range(5):                                   # seams from the centre pentagon's corners to the rim patches
            a = math.radians(72 * k - 90)
            f.line(x + math.cos(a) * r * 0.34, y + math.sin(a) * r * 0.34, x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7, INK, 1.5)
        f.circle(x, y, r, "none", INK, 2.5)
    else:
        f.circle(x, y, r, IRON, INK, 2.5)
        for dx, dy in ((-0.25, -0.35), (0.12, -0.42), (-0.02, -0.05)):
            f.circle(x + dx * r, y + dy * r, r * 0.11, INK)


def liikemaara():
    """Ydinajatus: equal momenta of a fast football and a slow bowling ball, and a football moving the other way."""
    f = Fig("fy49-liikemaara", 370, "Kaavakuva, nuolet mittakaavassa: kolme palloa x-akselilla, jonka positiivinen suunta on oikealle. "
            "Ylhäällä 0,45 kilogramman jalkapallo liikkuu oikealle nopeudella 20 metriä sekunnissa: pitkä sininen nopeusnuoli ja "
            "violetti liikemääränuoli, liikemäärä 9,0 kilogrammametriä sekunnissa. Keskellä 6,0 kilogramman keilapallo liikkuu oikealle "
            "nopeudella 1,5 metriä sekunnissa: hyvin lyhyt nopeusnuoli mutta yhtä pitkä liikemääränuoli kuin jalkapallolla, sillä "
            "liikemäärä on sama 9,0. Alhaalla jalkapallo liikkuu vasemmalle nopeudella 10 metriä sekunnissa: nuolet osoittavat vasemmalle, "
            "ja liikemäärä on miinus 4,5 kilogrammametriä sekunnissa.")
    kv, kp = 12, 16                                        # px per m/s and px per kg·m/s
    rows = [(62, 70, "jalka", 22, 20, 0.45, r"0{,}45\,\text{kg}", r"v = 20\,\text{m/s}", r"p = 9{,}0\,\text{kg}\cdot\text{m/s}"),
            (168, 70, "keila", 30, 1.5, 6.0, r"6{,}0\,\text{kg}", r"v = 1{,}5\,\text{m/s}", r"p = 9{,}0\,\text{kg}\cdot\text{m/s}"),
            (274, 336, "jalka", 22, -10, 0.45, r"0{,}45\,\text{kg}", r"v = -10\,\text{m/s}", r"p = -4{,}5\,\text{kg}\cdot\text{m/s}")]
    for k, (y, bx, kind, r, v, m, ml, vl, pl) in enumerate(rows):
        if k: f.line(20, y - 46, 580, y - 46, RULE, 1.5, "6 6")
        ball(f, bx, y, r, kind)
        f.tex(bx, y + r + (12 if r > 25 else 18), ml, "middle")
        x0 = bx + r + 16 if v > 0 else bx - r - 16
        f.arrow(x0, y - 16, x0 + v * kv, y - 16, BLUE, 3.5, 13 if abs(v * kv) > 20 else 10)
        f.arrow(x0, y + 16, x0 + m * v * kp, y + 16, PURPLE, 5, 15)
        f.tex(388, y - 16, vl, "start", BLUE)
        f.tex(388, y + 16, pl, "start", PURPLE)
    f.arrow(40, 352, 360, 352, INK, 2, 12)
    f.tex(368, 352, r"x", "start")
    return f.svg()


def pysaytys(caption=True):
    """Ydinajatus: the force F_x on a 1,0 kg cart stopped from 2,0 m/s by a hard and a soft bumper (the sim's model), below the
    axis as in the sim: equal areas, I = -2,0 N·s. Without the caption (`pysaytys-ilman`) neither the figure nor its text says that
    the areas are equal, for a task that asks it."""
    f = Fig("fy49-pysaytys" if caption else "fy49-pysaytys-ilman", 340, "Kuvaaja mittakaavassa, simulaation mallin arvoja: puskurin kärryyn kohdistaman voiman x-komponentti F_x newtoneina aja"
            "n funktiona, kun 1,0 kilogramman kärry pysähtyy nopeudesta 2,0 metriä sekunnissa. Kärry liikkuu positiiviseen suuntaan"
            " ja voima osoittaa negatiiviseen suuntaan, joten käyrät ovat vaaka-akselin alapuolella. Kova puskuri: voima on suurimm"
            "illaan miinus 80 newtonia ja törmäys kestää 0,039 sekuntia, kapea ja syvä käyrä. Pehmeä puskuri: voima on suurimmillaa"
            "n vain miinus 20 newtonia, mutta törmäys kestää 0,157 sekuntia, matala ja leveä käyrä. Käyrien ja vaaka-akselin välise"
            "t alueet on varjostettu" + (", ja ne ovat yhtä suuret: kummankin impulssi on miinus 2,0 newtonsekuntia." if caption else "."))
    ax = Axes(f, (92, 300), (478, 72), x=(0, 0.2), y=(-100, 0), xticks=[0, 0.05, 0.1, 0.15, 0.2], yticks=[-100, -80, -60, -40, -20, 0],
              xlabel=r"t\ (\text{s})", ylabel=r"F_x\ (\text{N})", x_at=0)   # signed, like the sim: the time axis at F_x = 0, the curves below it
    for Fm, T, dash, lx, ly, name in ((-80, 0.03927, None, 0.048, -80, r"\text{kova}"), (-20, 0.15708, "9 6", 0.162, -30, r"\text{pehmeä}")):
        w = math.pi / T                                          # a whole pulse, as in the sim's crushable bumper
        pts = [(T * i / 60, Fm * math.sin(w * T * i / 60)) for i in range(61)]
        ax.area([(0, 0)] + pts, HOT_LIGHT, 0.45)
        ax.line(pts, RED, 3, dash)
        f.tex(ax.X(lx), ax.Y(ly), name, "start", RED, bg=True)
    if caption: f.tex(ax.X(0.128), ax.Y(-52), r"\text{yhtä suuret pinta-alat}", "middle", INK, bg=True)
    return f.svg()


def keskivoima():
    """Kaava: a varying force during Δt and the constant mean force with the same area (schematic)."""
    f = Fig("fy49-keskivoima", 330, "Kaavakuva, ei lukuarvoja: törmäyksen aikana voima F kasvaa nollasta suurimpaan arvoonsa ja "
            "pienenee takaisin nollaan aikavälin Delta t aikana. Käyrän alle jäävä pinta-ala on impulssi I. Katkoviivoin piirretty "
            "suorakulmio, jonka korkeus on keskimääräinen voima F_ka ja leveys Delta t, on pinta-alaltaan yhtä suuri kuin käyrän alle "
            "jäävä alue.")
    ax = Axes(f, (80, 262), (470, 52), x=(0, 1.25), y=(0, 1.1), xticks=[0], yticks=[0], xlabel=r"t", ylabel=r"F")
    t0, t1, Fm = 0.15, 1.05, 1.0
    pts = [(t0 + (t1 - t0) * i / 80, Fm * math.sin(math.pi * i / 80)) for i in range(81)]
    ax.area([(t0, 0)] + pts + [(t1, 0)], HOT_LIGHT, 0.45)
    Fka = 2 / math.pi * Fm
    f.rect(ax.X(t0), ax.Y(Fka), ax.X(t1) - ax.X(t0), ax.Y(0) - ax.Y(Fka), "none", INK, 2, extra='stroke-dasharray="7 5"')
    ax.line(pts, RED, 3)
    f.tex(ax.X(t1) + 10, ax.Y(Fka), r"F_\text{ka}", "start")
    f.tex(ax.X(0.6), ax.Y(0.3), r"I", "middle", RED, bg=True)
    y = ax.Y(0) + 32
    f.line(ax.X(t0), y - 10, ax.X(t0), y + 10, INK, 2); f.line(ax.X(t1), y - 10, ax.X(t1), y + 10, INK, 2)
    xm = ax.X(0.6); f.line(ax.X(t0), y, xm - 30, y, INK, 2); f.line(xm + 30, y, ax.X(t1), y, INK, 2)
    f.tex(ax.X(0.6), y, r"\Delta t", "middle")
    return f.svg()


def kimpoaminen():
    """Kaava: a ball bounces straight back from a wall; Δp = p − p0 is twice as long as p0 and points like the wall's force."""
    f = Fig("fy49-kimpoaminen", 330, "Kaavakuva, nuolet mittakaavassa. Vasemmalla pallo ennen törmäystä ja sen jälkeen: ennen törmäystä "
            "pallo liikkuu oikealle kohti seinää ja sen liikemäärä p0 osoittaa oikealle, jälkeen pallo liikkuu yhtä nopeasti vasemmalle ja "
            "sen liikemäärä p osoittaa vasemmalle. Oikealla liikemäärän muutos: p ja miinus p0 peräkkäin muodostavat nuolen Delta p, "
            "joka on kaksi kertaa niin pitkä kuin p0 ja osoittaa vasemmalle. Alimpana seinän voiman impulssi I, yhtä pitkä kuin Delta p "
            "ja samaan suuntaan.")
    L = 80
    # the wall and the ball before and after
    f.rect(272, 28, 34, 260, RULE)
    f.line(272, 28, 272, 288, INK, 2.5)
    for y in range(40, 288, 18): f.line(276, y + 14, 300, y, MUTED, 1.5)
    f.tex(40, 50, r"\text{ennen}", "start")
    ball(f, 246, 96, 22, "jalka")
    f.arrow(120, 96, 120 + L, 96, PURPLE, 5, 15); f.tex(160, 64, r"\overline{p}_0", "middle", PURPLE)
    f.tex(40, 180, r"\text{jälkeen}", "start")
    ball(f, 246, 226, 22, "jalka")
    f.arrow(204, 226, 204 - L, 226, PURPLE, 5, 15); f.tex(164, 194, r"\overline{p}", "middle", PURPLE)
    f.line(330, 20, 330, 310, RULE, 2, "6 6")
    # the vector difference: p followed by −p0
    xr = 560
    f.arrow(xr, 70, xr - L, 70, PURPLE, 5, 15); f.tex(xr - L / 2, 40, r"\overline{p}", "middle", PURPLE)
    f.arrow(xr - L, 70, xr - 2 * L, 70, PURPLE, 3, 13); f.tex(xr - 1.5 * L, 40, r"-\overline{p}_0", "middle", PURPLE)
    f.line(xr - L, 60, xr - L, 80, PURPLE, 2)
    f.arrow(xr, 160, xr - 2 * L, 160, PURPLE, 6, 16); f.tex(xr - L, 130, r"\Delta\overline{p}", "middle", PURPLE)
    f.arrow(xr, 250, xr - 2 * L, 250, RED, 6, 16); f.tex(xr - L, 220, r"\overline{I}", "middle", RED)
    f.tex(xr - L, 292, r"\overline{I} = \Delta\overline{p}", "middle")
    return f.svg()


def ex_potku():
    """Exercise L3-01: a trapezoidal push on a sled (the area is not shaded)."""
    f = Fig("fy49-ex-potku", 340, "Kuvaaja mittakaavassa: vaakasuora voima, jolla pulkkaa työnnetään, ajan funktiona. Voima kasvaa "
            "tasaisesti nollasta 60 newtoniin 0,20 sekunnissa, pysyy 60 newtonissa hetkeen 0,80 sekuntia ja pienenee tasaisesti nollaan "
            "hetkellä 1,00 sekuntia. Vaaka-akselilla aika 0–1,2 sekuntia 0,2 sekunnin välein, pystyakselilla voima 0–80 newtonia "
            "20 newtonin välein.")
    ax = Axes(f, (92, 286), (478, 52), x=(0, 1.2), y=(0, 80), xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0, 20, 40, 60, 80],
              xlabel=r"t\ (\text{s})", ylabel=r"F\ (\text{N})")
    ax.line([(0, 0), (0.2, 60), (0.8, 60), (1.0, 0)], RED, 3)
    return f.svg()


def tarkistus_kolmio():
    """Check 2: a kick's force on a football as a triangle (the area is not shaded)."""
    f = Fig("fy49-tarkistus-kolmio", 340, "Kuvaaja mittakaavassa: voima, jolla jalka potkaisee palloa, ajan funktiona millisekunteina. "
            "Voima kasvaa tasaisesti nollasta 900 newtoniin 6 millisekunnissa ja pienenee tasaisesti nollaan hetkellä 12 millisekuntia. "
            "Vaaka-akselilla aika 0–14 millisekuntia 2 millisekunnin välein, pystyakselilla voima 0–1000 newtonia 100 newtonin "
            "ruuduin, luvut 200 newtonin välein.")
    ax = Axes(f, (100, 286), (478, 52), x=(0, 14), y=(0, 1000), xticks=[0, 2, 4, 6, 8, 10, 12, 14], yticks=list(range(0, 1001, 100)),
              xlabel=r"t\ (\text{ms})", ylabel=r"F\ (\text{N})", yfmt=lambda v: str(v) if v % 200 == 0 else "")
    ax.line([(0, 0), (6, 900), (12, 0)], RED, 3)
    return f.svg()


def jumper(f):
    """A Fosbury flop seen from the side, moving to the right: back to the bar, belly to the sky, the hips highest, head and
    shoulders already over and dropping, the knees bent and the feet still on the take-off side (1600 × 806 units)."""
    skin, skin_far, hair, shirt, shirt_far, short = "#f6cfa3", "#d9a97c", "#5a3420", "#e03a3a", "#b42c2c", "#263445"
    def limb(pts, widths, fills):
        for (a, b), w in zip(zip(pts, pts[1:]), widths):
            f.path(f"M{a[0]},{a[1]} L{b[0]},{b[1]}", stroke=INK, w=w + 8, extra='stroke-linecap="round"')
        for (a, b), w, c in zip(zip(pts, pts[1:]), widths, fills):
            f.path(f"M{a[0]},{a[1]} L{b[0]},{b[1]}", stroke=c, w=w, extra='stroke-linecap="round"')
    def shoe(d): f.path(d, "#ffffff", INK, 4)
    # the legs, the far one a shade darker and a little higher: thigh to the knee, the knee bent sharply, the shin hanging
    # on the take-off side with the calf on the inside of the bend
    def leg(fill):
        f.path("M812,220 C780,216 746,208 722,208 C698,207 688,222 691,238 C688,262 674,300 663,332 L686,342 "
               "C700,322 722,300 724,278 C725,266 719,258 718,254 C740,258 778,272 812,272 Z", fill, INK, 4)
        f.path("M661,328 L689,339 C687,356 676,376 662,388 C651,396 640,389 645,378 C654,362 659,346 661,328 Z", "#ffffff", INK, 4)
    def shorts():
        f.path("M812,220 C792,216 766,210 748,209 C756,225 756,245 747,261 C768,265 790,272 812,272 Z", short, INK, 4)
    f.add('<g transform="translate(34 -20)">'); leg(skin_far); shorts(); f.add('</g>')
    leg(skin)
    f.path("M654,366 l20,12", stroke="#e8590c", w=6)
    shorts()
    # shorts and the arched trunk (belly up)
    f.path("M766,230 C790,196 828,188 862,192 L870,256 C840,252 818,262 800,280 C780,276 764,252 766,230 Z", short, INK, 4)
    f.path("M856,192 C905,194 950,224 978,272 C984,292 960,312 938,312 C920,278 896,260 862,256 Z", shirt, INK, 4)
    f.path("M868,206 C905,212 938,234 958,266", stroke="#f47a6e", w=9, extra='stroke-linecap="round"')
    # neck and head, tipped back: face to the sky, hair below and ahead
    limb([(956, 288), (984, 312)], [30], [skin])
    f.circle(1006, 326, 36, skin, INK, 4)
    f.path("M1038,310 C1052,340 1032,368 1002,364 C982,362 972,350 971,338 C990,344 1006,338 1014,324 C1022,312 1030,308 1038,310 Z", hair, INK, 3.5)
    f.path("M1012,292 q10,-12 16,0", "#f6cfa3", INK, 3.5)                  # the nose, pointing up
    f.circle(1003, 326, 7, skin_far, INK, 2.5)                             # the ear
    # the near arm along the side, wholly in front of the body
    limb([(944, 270), (898, 232), (842, 228)], [28, 21], [skin, skin])
    limb([(944, 270), (921, 251)], [32], [shirt])
    f.circle(836, 228, 13, skin, INK, 4)


def hero():
    """The chapter's opening illustration: a Fosbury flop over the bar above a thick landing mat in a stadium."""
    f = H.hero("fy49-hero", "Kuvitus: korkeushyppy ulkostadionilla kesäpäivänä. Hyppääjä ylittää riman selkä rimaan päin: "
               "vartalo on kaarella riman yläpuolella, pää ja hartiat ovat jo ylittäneet riman ja jalat tulevat perässä. "
               "Katkoviiva näyttää hyppääjän radan, joka kaartuu riman yli alas paksulle siniselle alastulopatjalle. "
               "Taustalla on katsomo ja juoksurata.")
    f.add('<g transform="scale(0.75 0.74442)">')                          # drawn on the picture's own 1600 × 806 grid
    f.rect(0, 0, 1600, 806, H.grad(f, "fy49h-sky", "#76c3fb", "#eaf7ff", y1=0, y2=330))
    f.circle(1450, 92, 74, "#ffffff")
    f.add('<circle cx="1450" cy="92" r="74" fill="#76c3fb" fill-opacity="0.45"/>')
    f.circle(1450, 92, 46, H.grad(f, "fy49h-sun", "#ffc05a", "#f7681c", y1=50, y2=140))
    def puff(x, y, s):
        f.path(f"M{x},{y} c{-4*s},{-30*s} {34*s},{-40*s} {50*s},{-24*s} c{8*s},{-38*s} {70*s},{-42*s} {84*s},{-6*s} "
               f"c{22*s},{-14*s} {52*s},{0} {48*s},{30*s} Z", "#ffffff")
    puff(150, 118, 1.1); puff(1140, 84, 0.8); puff(540, 70, 0.6)
    # far hills and the spruce belt
    f.path("M0,200 q110,-58 220,-20 q90,-44 200,-6 q120,-60 250,-8 q100,-40 210,0 q130,-56 260,-4 q110,-46 220,-4 q120,-42 240,-6 V330 H0 Z", "#a5c8e2")
    f.path("M0,238 q150,-44 300,-8 q160,-40 330,0 q170,-46 340,-4 q180,-40 350,0 q140,-30 280,-6 V330 H0 Z", "#7fa9c9")
    for k in range(74):
        x = -10 + k * 22 + 10 * H.rnd(k, 3); h = 42 + 34 * H.rnd(k, 5)
        f.path(f"M{n(x - 17)},300 L{n(x)},{n(300 - h)} L{n(x + 17)},300 Z", "#2f8a4c" if k % 3 else "#236f3d")
    f.rect(0, 298, 1600, 148, H.grad(f, "fy49h-field", "#9bd98a", "#c4eab0", y1=298, y2=446))   # the field behind
    # the grandstand: a roofless block with rows of spectators, open sky to the right of it
    def stand(x0, x1):
        f.rect(x0, 292, x1 - x0, 152, "#cfd8e0", INK, 3.5, 4)
        for r in range(4):
            y = 300 + r * 36
            f.rect(x0 + 2, y + 24, x1 - x0 - 4, 12, "#9fadba")
            for k in range(int((x1 - x0 - 20) / 27)):
                if H.rnd(k + 71 * r, int(x0) % 7 + 2) < 0.68:
                    x = x0 + 22 + k * 27
                    c = ("#2f7fc4", "#e0524a", "#f2a23c", "#3a9a5b", "#e8c66a", "#f4f6f8")[int(H.rnd(k + 13 * r, 8) * 6)]
                    f.path(f"M{x - 10},{y + 24} q0,-17 10,-17 q10,0 10,17 Z", c)
                    f.circle(x, y + 2, 6.5, "#f1cfa5" if H.rnd(k, r + 4) < 0.6 else "#b9835a")
    stand(34, 520); stand(1110, 1566)
    f.rect(0, 444, 1600, 14, "#f4f6f8", INK, 3)
    # the running track and the infield
    f.rect(0, 458, 1600, 100, H.grad(f, "fy49h-track", "#cf5f37", "#b9502c"))
    for y in (482, 508, 534): f.line(0, y, 1600, y, "#f6e3d8", 3)
    f.rect(0, 558, 1600, 248, H.grad(f, "fy49h-grass", "#aee59a", "#7fcb72", y1=558, y2=806))
    f.path("M0,700 q260,-46 520,0 q300,40 620,-8 q230,-34 460,4 V806 H0 Z", "#8fd47f")
    f.path("M820,572 C560,572 300,590 270,660 C250,730 500,768 820,748 Z", "#dd7a50", "#f6e3d8", 4)   # the run-up area
    def bush(x, y, s):
        f.path(f"M{x},{y} c{-6*s},{-34*s} {36*s},{-46*s} {54*s},{-26*s} c{10*s},{-40*s} {72*s},{-36*s} {74*s},{2*s} "
               f"c{30*s},{-16*s} {60*s},{6*s} {46*s},{24*s} Z", "#3f9e50")
    bush(-10, 812, 1.3); bush(1420, 810, 1.2); bush(1300, 640, 0.6)
    # the far post stands behind the left edge of the landing mat, so it is drawn first and the mat hides its foot
    def standard(x, base):
        top = base - 418
        f.add(f'<ellipse cx="{x + 8}" cy="{base + 6}" rx="42" ry="10" fill="#1f2933" fill-opacity="0.2"/>')
        f.rect(x - 9, top, 18, base - top, "#cdd5dd", INK, 3.5)
        f.line(x - 3, top + 6, x - 3, base - 8, "#ffffff", 3)
        f.rect(x - 28, base - 10, 56, 16, "#5b6775", INK, 3.5, 3)
    standard(938, 618)
    # the landing mat beyond the bar (oblique: the bar's direction runs up and to the right)
    f.path("M800,736 L1340,736 L1545,632 L1385,612 Z", "#000000", extra='fill-opacity="0.12"')
    f.path("M768,596 L1306,596 L1526,484 L988,484 Z", H.grad(f, "fy49h-mattop", "#dcefff", "#a9d3f7"), INK, 4)
    f.path("M1306,596 L1526,484 L1526,620 L1306,732 Z", "#155a9c", INK, 4)
    f.rect(768, 596, 538, 136, H.grad(f, "fy49h-mat", "#2b80cf", "#1c66ae"), INK, 4)
    for x in (902, 1037, 1171): f.line(x, 600, x, 728, "#9cc9ee", 3)
    f.line(772, 664, 1302, 664, "#9cc9ee", 3)
    f.add('<ellipse cx="1076" cy="546" rx="126" ry="23" fill="#1f2933" fill-opacity="0.16"/>')
    # the bar from support to support (parallel to the line between the two feet), then the near post in front of its end
    a, b = (720, 338), (938, 220)
    f.line(920, 241, 942, 229, INK, 9, cap="round")                         # the far support
    f.line(a[0], a[1], b[0], b[1], INK, 19, cap="round")
    f.line(a[0], a[1], b[0], b[1], "#ffffff", 12, cap="round")
    for k in (1, 3, 5, 7):
        p = [(a[0] + (b[0] - a[0]) * t / 8, a[1] + (b[1] - a[1]) * t / 8) for t in (k - 0.5, k + 0.5)]
        f.line(p[0][0], p[0][1], p[1][0], p[1][1], "#d92f2f", 12)
    # the path of the jump (a parabola: apex over the bar), dashed
    f.path("M580,480 Q832,-70 1084,518", stroke="#3d5166", w=5, extra='stroke-dasharray="17 15" stroke-linecap="round" stroke-opacity="0.8"')
    standard(720, 736)
    f.line(720, 350, 742, 338, INK, 9, cap="round")                         # the near support
    f.add('<g transform="translate(0 -92)">'); jumper(f); f.add('</g>')
    f.add('</g>')
    return f.svg()


FIGURES = {"hero": hero, "liikemaara": liikemaara, "pysaytys": pysaytys, "pysaytys-ilman": lambda: pysaytys(False), "keskivoima": keskivoima, "kimpoaminen": kimpoaminen,
           "ex-potku": ex_potku, "tarkistus-kolmio": tarkistus_kolmio}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "liikemaara": "reveals: p = m v with equal momenta of a fast light and a slow heavy ball, and a negative momentum",
    "pysaytys": "reveals: a hard and a soft stop have equal impulses (areas) but different peak forces and times",
    "pysaytys-ilman": "safe: the same two curves without the words that the areas are equal",
    "keskivoima": "reveals: the impulse as the area under (t, F) and the mean force as the rectangle of equal area",
    "kimpoaminen": "reveals: Δp of a ball bouncing straight back is twice p0 and points like the wall's force",
    "ex-potku": "safe: a trapezoidal (t, F) graph on a grid, the area not shaded",
    "tarkistus-kolmio": "safe: a triangular (t, F) graph on a grid, the area not shaded",
}
