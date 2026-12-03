"""Figures of the FY9 unit fy9-aallot (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures fy9-aallot`
writes them into content/fi/units/fy9-aallot/unit.md. The unit is Finnish, so the decimal sign is a comma.

hero        the Why scene: an indoor swimming hall seen in cross-section, the lifeguard's chair on the deck with a
            whistle, the sound's wavefronts closely spaced in the air and far apart under the water (to the ratio of
            the wavelengths, 350 : 1500), lane ropes and the pool floor (no text, no people)
kartta      the concept map of the review: periodic motion at the top, then the oscillators, the waves and sound,
            each with its laws
pilli       the hook to scale: the same 3,0 kHz whistle as a pressure wave in the air (0,12 m) and in the water
            (0,50 m), one metre drawn equally long in both
ominais     the standing-wave conditions: a string fixed at both ends, a pipe open at both ends and a pipe closed at
            one end, each at its fundamental, with L = lambda/2, L = lambda/2 and L = lambda/4
"""
import math
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, HEAT, HOT, COLD, COLD_LIGHT,
                    WATER, WATER_LIGHT, ICE, IRON, ALUMINIUM, METAL_EDGE, n, fi)
import herolib as H

figlib.set_language({}, ",")

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)

# the hook (computed here and quoted in unit.md and inquiry.json)
F_WHISTLE = 3000.0          # Hz
V_AIR = 350.0               # m/s, the warm air of the hall (about 28 °C)
V_WATER = 1500.0            # m/s
LAM_AIR = V_AIR / F_WHISTLE         # 0,117 m
LAM_WATER = V_WATER / F_WHISTLE     # 0,50 m


def _arcs(f, cx, cy, radii, a0, a1, colour, w, opacity):
    """Circular wavefront arcs around (cx, cy) from angle a0 to a1 (degrees, 0 = right, positive = down)."""
    for r in radii:
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        f.path(f"M{n(x0)},{n(y0)} A{n(r)},{n(r)} 0 0 1 {n(x1)},{n(y1)}", "none", colour, w,
               extra=f'stroke-linecap="round" stroke-opacity="{opacity:g}"')


def hero():
    """An indoor swimming hall in cross-section: a tiled wall with tall windows, the deck on the left with the
    lifeguard's high chair and a whistle hanging from it, the pool on the right seen through its glass side: water with
    a light surface, a lane rope of floats, the tiled floor with a dark lane line. Wavefronts leave the whistle closely
    spaced in the air; under the surface the same sound continues with wavefronts about 4,3 times farther apart."""
    f = H.hero("fy9aa-hero", "Kuvitus: uimahalli poikkileikkauksena. Taustalla laatoitettu seinä ja korkeat ikkunat. Vasemmalla "
               "allasreunalla on uinninvalvojan korkea tuoli, jonka käsinojalta roikkuu pilli. Pillistä lähtee ilmaan tiheästi "
               "toisiaan seuraavia aaltorintamien kaaria kohti allasta. Oikealla allas sivulta nähtynä: vesi, pinnalla ratamerkkiköysi "
               "kohoineen ja pohjalla tumma ratamerkintä. Veden alla samat aaltorintamat jatkuvat noin neljä kertaa harvempina.")
    # the hall: a light tiled wall and three tall windows
    H.tiles(f, 330, 60, RULE_LIGHT, "#f8f6f0")
    for k, x in enumerate((420, 650, 880)):
        f.rect(x, 48, 170, 200, H.grad(f, f"fy9aa-win{k}", ICE, COLD_LIGHT), INK, 3, 4)
        H.cloud(f, x + 70, 120, 0.42)
        f.line(x + 85, 48, x + 85, 248, INK, 3)
        f.line(x, 148, x + 170, 148, INK, 3)
        f.rect(x - 10, 248, 190, 12, RULE, INK, 2.5, 3)
    f.rect(0, 316, 1200, 14, RULE, INK, 2)                                  # the skirting band
    # the deck on the left (a tiled block) and the pool's glass side on the right
    f.rect(0, 330, 330, 270, "#e9e4d8", INK, 2.5)
    for y in range(360, 600, 30): f.line(0, y, 330, y, RULE, 1.5)
    for x in range(30, 330, 60): f.line(x, 330, x, 600, RULE, 1.5)
    surf = 352
    f.rect(330, 330, 870, 270, "#d7e3ea", INK, 2.5)                         # the pool shell behind the water
    f.rect(338, surf, 862, 236, H.grad(f, "fy9aa-water", WATER_LIGHT, WATER), None, 0)
    f.path(f"M338,{surf} " + " ".join(f"Q{x + 15},{surf - 5} {x + 30},{surf} T{x + 60},{surf}" for x in range(338, 1170, 60)) + f" V{surf + 8} H338 Z",
           WHITE, extra='fill-opacity="0.55"')
    f.rect(338, 560, 862, 28, "#cfe0ea", INK, 2)                            # the tiled floor
    for x in range(368, 1200, 40): f.line(x, 560, x, 588, RULE, 1.2)
    f.rect(560, 566, 480, 12, INK, None, 0, 3)                              # the dark lane line
    f.rect(1028, 548, 12, 30, INK, None, 0, 3)                              # its T end
    # the lane rope: alternating red and white floats on the surface
    for k, x in enumerate(range(360, 1200, 34)):
        f.add(f'<ellipse cx="{x}" cy="{surf + 2}" rx="15" ry="9" fill="{HOT if k % 4 < 2 else WHITE}" stroke="{INK}" stroke-width="1.5"/>')
    # the ladder at the pool's edge
    for x in (344, 372):
        f.path(f"M{x},{surf + 120} V{surf - 34} Q{x},{surf - 64} {x - 26},{surf - 64}", "none", METAL_EDGE, 6, extra='stroke-linecap="round"')
    for y in range(surf + 10, surf + 120, 34): f.line(344, y, 372, y, METAL_EDGE, 5, cap="round")
    # the lifeguard's high chair on the deck: two legs, a footrest, the seat, a back and an armrest
    f.line(120, 330, 160, 160, IRON, 9, cap="round")
    f.line(250, 330, 214, 160, IRON, 9, cap="round")
    f.line(136, 262, 236, 262, IRON, 6, cap="round")
    f.line(146, 214, 228, 214, IRON, 6, cap="round")
    f.rect(140, 148, 104, 18, "#2f74b5", INK, 2.5, 4)                      # the seat
    f.rect(140, 70, 18, 86, "#2f74b5", INK, 2.5, 4)                        # the back
    f.line(158, 112, 244, 112, IRON, 6, cap="round")                        # the armrest
    f.line(244, 112, 244, 148, IRON, 6, cap="round")
    # the whistle on its cord, hanging from the armrest's end
    f.path("M240,114 Q256,140 262,166", "none", HOT, 3)
    f.rect(252, 166, 30, 16, "#ffd43b", INK, 2.5, 6)
    f.rect(278, 168, 14, 10, "#ffd43b", INK, 2, 2)
    f.circle(262, 174, 4, INK)
    # the sound: wavefronts every 24 units in the air (lambda 0,12 m) and every 103 units under the water (0,50 m)
    wx, wy = 296, 173
    _arcs(f, wx, wy, [28 + 24 * k for k in range(7)], -38, 62, INK, 3, 0.75)
    ex, ey = 452, surf + 2
    _arcs(f, ex, ey, [44 + 103 * k for k in range(3)], 8, 86, WHITE, 4, 0.9)
    # bubbles and a beach ball on the surface
    for k, (x, y, r) in enumerate(((760, 470, 7), (772, 440, 5), (766, 414, 4), (1110, 500, 6), (1118, 470, 4))):
        f.circle(x, y, r, "none", WHITE, 2)
    f.circle(1080, surf - 26, 28, WHITE, INK, 2.5)
    f.path(f"M1052,{surf - 26} Q1080,{surf - 62} 1108,{surf - 26} Q1080,{surf - 44} 1052,{surf - 26} Z", HOT)
    f.path(f"M1052,{surf - 26} Q1080,{surf + 10} 1108,{surf - 26} Q1080,{surf - 8} 1052,{surf - 26} Z", COLD)
    # towels on the deck
    f.rect(30, 300, 70, 30, "#ffd43b", INK, 2, 4)
    f.rect(40, 286, 52, 16, HOT, INK, 2, 4)
    return f.svg()


# ---- the situation pictures of the recognition chart (work queue 44.7): the same kit and card in every FY9 unit ----------------
# A picture is drawn in its own frame of PW x PH figure units, local coordinates; symbols only (no words), vectors with an
# overline, force red and solid, velocity blue and acceleration orange with an open head (scripts/fbd.py conventions), and
# a quantity is always named by its label, never by its colour alone.
import math
from fbd import FORCE, VELOCITY, ACCEL
PW, PH, S, FLOOR = 322, 74, 1.6, "#fbfaf6"      # the frame, the local height of a picture and its scale (144 x 74 local units)
PHF = round(PH * S) + 8


def _pic(f, x, y, draw):
    """The picture's frame, the whole width of the card; the picture is drawn 144 x 74 local units, scaled by S and centred."""
    f.rect(x, y, PW, PHF, FLOOR, RULE, 1.5, 8)
    f.add(f'<g transform="translate({n(x + (PW - 144 * S) / 2)},{n(y + 4)}) scale({S})">'); draw(f); f.add("</g>")


def _t(f, x, y, tex, col=INK, anchor="middle", w=None):
    return f.tex(x, y, tex, anchor, col, size=11, w=w)


def _arr(f, x1, y1, x2, y2, col=FORCE, kind="force"):
    """A force (solid head) or a velocity or acceleration (open head) from (x1, y1) to the tip (x2, y2)."""
    if kind == "force": return f.arrow(x1, y1, x2, y2, col, 2.5, 8)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 2)
    for s in (1, -1):
        f.line(x2, y2, x2 - 8 * ux - s * 4.5 * uy, y2 - 8 * uy + s * 4.5 * ux, col, 2, cap="round")


def _floor(f, y, rough=False, x0=8, x1=136):
    f.line(x0, y, x1, y, INK, 2.5, cap="round")
    if rough:
        for x in range(x0 + 4, x1 - 4, 9): f.line(x, y + 1, x - 5, y + 7, MUTED, 1.5, cap="round")


def _box(f, cx, yb, w=28, h=20, fill=SAND_LIGHT):
    f.rect(cx - w / 2, yb - h, w, h, fill, "#a97a35", 2, 2)


def _dim(f, x1, x2, y, tex, col=INK, label_dy=9):
    """A dimension line with ticks between x1 and x2 at height y, its label under it."""
    f.line(x1, y, x2, y, col, 1.5)
    for x in (x1, x2): f.line(x, y - 4, x, y + 4, col, 1.5)
    _t(f, (x1 + x2) / 2, y + label_dy, tex, col)


def _axes(f, x0, y0, x1, y1, xl, yl):
    """Two axes from the origin (x0, y0) to their ends (x1 right, y1 up), each named at its tip."""
    _arr(f, x0, y0, x1, y0, INK, "motion"); _arr(f, x0, y0, x0, y1, INK, "motion")
    _t(f, x1 - 1, y0 + 9, xl, INK, "end"); _t(f, x0 + 5, y1 - 2, yl, INK, "start")


def _layout(rows, top=98, gap=14):
    """The top and height of each card; a row is (sign, choice lines, law, pill width, picture, wide); `wide` puts the law's pill on a row of its own under the choice."""
    hs = []
    for r in rows:
        body = max(1, len(r[1])) * 22 + (30 if r[5] else 0)
        hs.append(46 + body + 6 + PHF + 8)
    ys = [top + sum(hs[:k]) + gap * k for k in range(len(rows))]
    return ys, hs, ys[-1] + hs[-1] + 8


def _cards(f, rows, ys, hs, x0=30, x1=372):
    """One card per sign: the sign on top, then the choice and the law's pill, and under them the situation picture the width of the card."""
    for (sign, choice, law, pw, pic, wide), y, h in zip(rows, ys, hs):
        f.line(14, y + h / 2, x0, y + h / 2, RULE, 3)
        f.rect(x0, y, x1 - x0, h, WHITE, MUTED, 2, 10)
        f.tex(x0 + 14, y + 22, sign, "start", INK, size=19, w=x1 - x0 - 28)
        f.line(x0 + 10, y + 40, x1 - 10, y + 40, RULE_LIGHT, 1.5)
        for k, c in enumerate(choice): f.tex(x0 + 14, y + 56 + 22 * k, c, "start", MUTED, size=17, w=168)
        body = max(1, len(choice)) * 22 + (30 if wide else 0)
        py = y + 56 + 22 * len(choice) + 6 if wide else y + 56
        px = x0 + 14 if wide else x1 - 10 - pw
        f.rect(px, py - 12, pw, 24, ACCENT, ACCENT, 2, 8)
        f.tex(px + pw / 2, py + 1, law, "middle", WHITE, size=17, w=pw - 8)
        _pic(f, x0 + 10, y + 46 + body + 6, pic)


def _sine(f, x0, x1, y, amp, period, ph=0.0, col=COLD, w=2.5, env=None):
    pts = []
    for i in range(0, 101):
        x = x0 + (x1 - x0) * i / 100
        a = amp * math.sin(2 * math.pi * (x - x0) / period + ph)
        if env: a *= env(x)
        pts.append(f"{n(x)},{n(y - a)}")
    f.path("M" + " L".join(pts), "none", col, w)


def _aa_jousi(f):
    f.line(8, 14, 8, 52, INK, 3)
    for y in range(18, 52, 8): f.line(8, y + 5, 2, y + 11, MUTED, 1.5, cap="round")
    f.line(8, 52, 136, 52, INK, 2.5, cap="round")
    pts = [(10, 38)] + [(14 + k * 4.5, 38 + (8 if k % 2 else -8)) for k in range(12)] + [(70, 38)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", INK, 2)
    f.rect(70, 26, 28, 26, SAND_LIGHT, "#a97a35", 2, 2); _t(f, 84, 39, r"m")
    _t(f, 40, 22, r"k")
    f.line(112, 22, 112, 52, MUTED, 1.5, "4 3"); _arr(f, 98, 18, 124, 18, VELOCITY, "motion"); _t(f, 128, 18, r"\overline{v}", VELOCITY, "start")


def _aa_heiluri(f):
    f.line(40, 6, 104, 6, INK, 3)
    f.line(72, 6, 72, 58, MUTED, 1.5, "4 3")
    bx, by = 72 + 46 * math.sin(math.radians(25)), 6 + 46 * math.cos(math.radians(25))
    f.line(72, 6, bx, by, INK, 1.8); f.circle(bx, by, 7, SAND, "#a97a35", 2)
    f.path("M72,22 A16,16 0 0 0 " + f"{n(72 + 16 * math.sin(math.radians(25)))},{n(6 + 16 * math.cos(math.radians(25)))}", "none", INK, 1.5)
    _t(f, 80, 32, r"\theta", INK, "start", 14); _t(f, 52, 30, r"l", INK, "end", 8)


def _aa_aalto(f):
    f.line(8, 37, 136, 37, RULE, 1.5)
    _sine(f, 12, 124, 37, 14, 56)
    _dim(f, 12, 68, 62, r"\lambda", INK, 0)
    _arr(f, 96, 14, 128, 14, VELOCITY, "motion"); _t(f, 132, 14, r"\overline{v}", VELOCITY, "start")


def _aa_interferenssi(f, loud=True):
    for y, lab in ((18, r"s_1"), (54, r"s_2")):
        f.circle(14, y, 4, INK); f.line(14, y, 100, 36, MUTED, 1.5)
    _t(f, 50, 20, r"s_1", INK, "middle", 14); _t(f, 50, 56, r"s_2", INK, "middle", 14)
    f.circle(100, 36, 4, INK)
    if loud: _sine(f, 108, 140, 36, 13, 32)
    else: f.line(108, 36, 140, 36, COLD, 2.5)


def _aa_voimistuu(f): _aa_interferenssi(f, True)
def _aa_vaimenee(f): _aa_interferenssi(f, False)


def _aa_seisova(f):
    f.circle(14, 38, 3.5, INK); f.circle(130, 38, 3.5, INK)
    for sgn in (1, -1): _sine(f, 14, 130, 38, 20 * sgn, 116, 0, COLD, 2.2, lambda x: 1)
    _sine(f, 14, 130, 38, 20, 116, math.pi, "#9ec3ea", 1.5, lambda x: 1)
    for x in (14, 72, 130): f.circle(x, 38, 3.5, INK)
    _dim(f, 14, 130, 66, r"L", INK, 0)


def _aa_huojunta(f):
    _sine(f, 8, 136, 36, 17, 8, 0, COLD, 1.5, lambda x: abs(math.cos(math.pi * (x - 8) / 64)))
    env = [(x, 36 - 17 * abs(math.cos(math.pi * (x - 8) / 64))) for x in range(8, 137, 4)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in env), "none", HEAT, 1.5, 'stroke-dasharray="4 3"')
    f.path("M" + " L".join(f"{n(a)},{n(72 - b)}" for a, b in env), "none", HEAT, 1.5, 'stroke-dasharray="4 3"')


def _aa_doppler(f):
    for k, (cx, r) in enumerate(((90, 5), (84, 14), (78, 23), (72, 32))):
        f.circle(cx, 37, r, "none", COLD if k else INK, 1.8)
    f.circle(90, 37, 4, INK)
    _arr(f, 96, 62, 128, 62, VELOCITY, "motion"); _t(f, 132, 62, r"\overline{v}", VELOCITY, "start")


def _aa_desibeli(f):
    f.path("M14,28 L26,28 L40,16 L40,58 L26,46 L14,46 Z", WHITE, INK, 2)
    for k, r in enumerate((12, 22, 32)):
        f.path(f"M{n(44 + r * 0.2)},{n(37 - r)} A{r},{r} 0 0 1 {n(44 + r * 0.2)},{n(37 + r)}", "none", COLD, 2)
    _t(f, 118, 37, r"I", INK)


def kartta():
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä lakia käytän?". One
    card per sign in the task's own words (YO language): the sign on top, the choice it leads to and, as the result in a
    pill in the site's dark green, the law or method (no list of formulas), and under them a situation picture of the sign
    (work queue 44.7, teacher 2026-12-03). A row is (sign, choice lines, law, pill width, picture, law on a row of its own).
    Stacked for a phone: a spine down the left from the start box."""
    rows = [
        (r"\text{massa jousen päässä}", [r"\to\ \text{jaksonaika}"], r"T = 2\pi\sqrt{m/k}", 150, _aa_jousi, False),
        (r"\text{heiluri, pieni kulma}", [r"\to\ \text{jaksonaika}"], r"T = 2\pi\sqrt{l/g}", 150, _aa_heiluri, False),
        (r"\text{aallon nopeus, taajuus, pituus}", [r"\to\ \text{aaltoyhtälö}"], r"v = f\lambda", 124, _aa_aalto, False),
        (r"\text{kaksi lähdettä, voimistuu}", [r"\to\ \text{matkaero}"], r"\Delta s = n\lambda", 124, _aa_voimistuu, False),
        (r"\text{kaksi lähdettä, vaimenee}", [r"\to\ \text{matkaero}"], r"\Delta s = (n + 1/2)\lambda", 170, _aa_vaimenee, True),
        (r"\text{kieli tai avoin putki}", [r"\to\ \text{seisova aalto}"], r"f_n = n\,v/(2L)", 140, _aa_seisova, False),
        (r"\text{kaksi lähes samaa taajuutta}", [r"\to\ \text{huojunta}"], r"f_\text{H} = |f_1 - f_2|", 150, _aa_huojunta, False),
        (r"\text{lähde tai havaitsija liikkuu}", [r"\to\ \text{taajuus muuttuu}"], r"\text{Doppler}", 124, _aa_doppler, False),
        (r"\text{äänen voimakkuus desibeleinä}", [r"\to\ \text{intensiteettitaso}"], r"L = 10\lg(I/I_0)\,\text{dB}", 190, _aa_desibeli, True),
    ]
    hub_h, x0, x1 = 72, 30, 372
    ys, hs, height = _layout(rows)
    f = Fig("fy9aa-kartta", height, ARIA_KARTTA, width=380, size=21)
    f.line(14, hub_h + 8, 14, ys[-1] + hs[-1] / 2, RULE, 3)
    f.rect(8, 8, 364, hub_h, SAND_LIGHT, SAND, 2.5, 12)
    f.tex(190, 8 + 26, r"\textbf{mistä tunnistan lain?}", "middle", INK, w=330)
    f.tex(190, 8 + 54, r"\text{liike vai aalto? katso tunnusmerkki}", "middle", INK, size=17, w=340)
    _cards(f, rows, ys, hs)
    return f.svg()


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita kysymällä, onko tehtävässä liike vai aalto, ja katso, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. '
               'Massa jousen päässä: värähtelijän jaksonaika on kaksi pii kertaa neliöjuuri massasta jaettuna jousivakiolla. Kuvassa massa m on seinään kiinnitetyn jousen, jousivakio k, päässä tasaisella pinnalla. '
               'Heiluri, pieni kulma: jaksonaika on kaksi pii kertaa neliöjuuri pituudesta jaettuna putoamiskiihtyvyydellä. Kuvassa heilurin lanka, pituus l, on kulmassa theta pystysuorasta. '
               'Aallon nopeus, taajuus, pituus: aaltoyhtälö, nopeus on taajuus kertaa aallonpituus. Kuvassa on siniaalto, jonka aallonpituus lambda on merkitty, ja etenemisnopeus osoittaa oikealle. '
               'Kaksi lähdettä, voimistuu: matkaero on kokonaisluku kertaa aallonpituus. Kuvassa kaksi lähdettä lähettää aallot pisteeseen matkoja s yksi ja s kaksi, ja pisteessä on suuri aalto. '
               'Kaksi lähdettä, vaimenee: matkaero on kokonaisluku ja puoli kertaa aallonpituus. Kuvassa on sama asetelma, mutta pisteessä on suora viiva eli aalto on vaimentunut. '
               'Kieli tai avoin putki: seisova aalto, ominaistaajuus on n kertaa nopeus jaettuna kahdella pituudella. Kuvassa on kiinnitetyistä päistä värähtelevän kielen seisova aalto, jonka pituus on L. '
               'Kaksi lähes samaa taajuutta: huojunta, huojuntataajuus on taajuuksien erotuksen itseisarvo. Kuvassa on aalto, jonka voimakkuus vaihtelee katkoviivalla piirretyn verhokäyrän mukaan. '
               'Lähde tai havaitsija liikkuu: taajuus muuttuu, kyseessä on Dopplerin ilmiö. Kuvassa liikkuvan lähteen aaltorintamat ovat tiheässä liikkeen edessä ja harvassa takana, lähteen nopeus osoittaa oikealle. '
               'Äänen voimakkuus desibeleinä: intensiteettitaso on kymmenen kertaa intensiteetin ja kynnysintensiteetin suhteen kymmenkantainen logaritmi desibeleinä. Kuvassa kaiutin lähettää ääntä, jonka intensiteetti on I.')


def pilli():
    """The hook to scale: one metre is 400 units in both strips. Above, the whistle's pressure wave in the air,
    lambda = 0,117 m (about 8,6 wavelengths per metre); below, the same frequency in the water, lambda = 0,50 m. A bracket
    marks one wavelength in each (ink, not the force red); a labelled blue arrow shows the direction of travel and a
    title says the curve is the pressure wave."""
    f = Fig("fy9aa-pilli", 380, "Kaavakuva mittakaavassa: saman pillin ääni paineaaltona ilmassa ja vedessä, kummassakin yhden "
            "metrin matka yhtä pitkänä. Ylempänä ilmassa aallonpituus on 0,12 metriä, joten metrille mahtuu lähes yhdeksän "
            "aaltoa. Alempana vedessä aallonpituus on 0,50 metriä, ja metrille mahtuu kaksi aaltoa. Kummassakin yksi "
            "aallonpituus on merkitty hakasulkeella, ja nuoli näyttää etenemissuunnan. Käyrä kuvaa paineen vaihtelua. Taajuus on molemmissa sama, 3,0 kilohertsiä, mutta äänen nopeus on ilmassa "
            "noin 350 ja vedessä noin 1500 metriä sekunnissa.", size=26)
    x0, M = 24, 400                               # one metre = 400 units
    f.tex(300, 20, r"\text{paineaalto, sama taajuus } f = 3{,}0\,\text{kHz}", "middle", INK)
    for k, (lam, yc, name, speed, back) in enumerate(((LAM_AIR, 118, r"\text{ilma}", r"v \approx 350\,\text{m/s}", GLASS),
                                                       (LAM_WATER, 278, r"\text{vesi}", r"v \approx 1500\,\text{m/s}", "#dcecf8"))):
        f.rect(x0 - 10, yc - 46, M + 20, 92, back, RULE, 1.5, 8)
        f.line(x0, yc, x0 + M, yc, RULE, 1.5, dash="5 5")
        pts = " ".join(f"{n(x0 + M * s / 240)},{n(yc - 30 * math.sin(2 * math.pi * (s / 240) / lam))}" for s in range(241))
        f.add(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        f.tex(x0 + M + 22, yc - 18, name, "start", INK)
        f.tex(x0 + M + 22, yc + 16, r"\lambda \approx " + (r"0{,}12" if k == 0 else r"0{,}50") + r"\,\text{m}", "start", INK, size=24)
        # a bracket over one wavelength, from the first crest to the next
        c1 = x0 + M * lam / 4; c2 = c1 + M * lam; yb = yc - 40
        f.path(f"M{n(c1)},{n(yb + 6)} V{n(yb)} H{n(c2)} V{n(yb + 6)}", "none", INK, 2.5)
        f.tex((c1 + c2) / 2, yb - 16, r"\lambda", "middle", INK, size=24)
        f.tex(x0, yc + 64, speed, "start", COLD, size=24)
    f.arrow(446, 362, 540, 362, COLD, 3, 13)
    f.tex(446, 336, r"\text{etenee}", "start", COLD, size=24)
    f.line(x0, 360, x0 + M, 360, INK, 2)
    for x in (x0, x0 + M): f.line(x, 352, x, 368, INK, 2)
    f.tex(x0 + M / 2, 342, r"1\,\text{m}", "middle", INK, size=24)
    return f.svg()


def ominais():
    """The standing waves at the fundamental: a string fixed at both ends (nodes at the ends, L = lambda/2), a pipe open
    at both ends (displacement antinodes at the ends, L = lambda/2) and a pipe closed at the left end (a node at the
    closed end, an antinode at the open one, L = lambda/4). The pale band in a pipe is how far the air moves."""
    f = Fig("fy9aa-ominais", 466, "Kaavakuva, ei mittakaavassa: kolme seisovaa aaltoa perustaajuudella allekkain, kaikki pituudeltaan L. "
            "Ylimpänä kahdesta päästä kiinnitetty kieli: päissä on solmu, keskellä kupu, ja kielen pituus on puolet aallonpituudesta. "
            "Keskellä molemmista päistä avoin putki: ilman siirtymän kuvut ovat putken päissä ja solmu keskellä, ja putken pituus "
            "on puolet aallonpituudesta. Alimpana toisesta päästä suljettu putki: suljetussa päässä on solmu ja avoimessa kupu, "
            "ja putken pituus on neljäsosa aallonpituudesta.", size=26)
    x0, x1 = 40, 360
    W = x1 - x0
    # the string
    y = 70
    f.circle(x0, y, 6, INK); f.circle(x1, y, 6, INK)
    for s, dash in ((1, None), (-1, "7 6")):
        pts = " ".join(f"{n(x0 + W * t / 100)},{n(y - s * 34 * math.sin(math.pi * t / 100))}" for t in range(101))
        f.add(f'<polyline points="{pts}" fill="none" stroke="{COLD}" stroke-width="3"{(" stroke-dasharray=" + chr(34) + dash + chr(34)) if dash else ""}/>')
    f.tex(390, y - 18, r"\text{kieli}", "start", INK)
    f.tex(390, y + 20, r"L = \lambda/2", "start", INK)

    def pipe(yc, closed):
        h = 64
        f.rect(x0, yc - h / 2, W, h, GLASS, None, 0)
        f.line(x0, yc - h / 2, x1, yc - h / 2, INK, 3); f.line(x0, yc + h / 2, x1, yc + h / 2, INK, 3)
        if closed: f.rect(x0 - 12, yc - h / 2 - 4, 12, h + 8, IRON, INK, 2)
        # displacement envelope: cos for an open pipe (antinodes at both ends), cos of a quarter wave for a closed one
        amp = h / 2 - 6
        env = (lambda t: abs(math.cos(math.pi * t))) if not closed else (lambda t: math.sin(math.pi * t / 2))
        top = [(x0 + W * t / 100, yc - amp * env(t / 100)) for t in range(101)]
        bot = [(x0 + W * t / 100, yc + amp * env(t / 100)) for t in range(100, -1, -1)]
        f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in top + bot) + " Z", COLD_LIGHT, COLD, 2)
        for t in ((0.5,) if not closed else (0.0,)):
            f.tex(x0 + W * t + (14 if closed else 0), yc + h / 2 + 20, r"\text{S}", "middle" if not closed else "start", MUTED, size=24)
        for t in ((0.0, 1.0) if not closed else (1.0,)):
            f.tex(x0 + W * t, yc + h / 2 + 20, r"\text{K}", "middle", MUTED, size=24)
    yo = 208
    pipe(yo, False)
    f.tex(390, yo - 18, r"\text{avoin putki}", "start", INK)
    f.tex(390, yo + 20, r"L = \lambda/2", "start", INK)
    yc = 342
    pipe(yc, True)
    f.tex(390, yc - 18, r"\text{suljettu putki}", "start", INK)
    f.tex(390, yc + 20, r"L = \lambda/4", "start", INK)
    # the common length L under all three
    f.line(x0, 446, x1, 446, INK, 2)
    for x in (x0, x1): f.line(x, 438, x, 454, INK, 2)
    f.tex((x0 + x1) / 2, 428, r"L", "middle", INK, size=26)
    f.tex(390, 446, r"\text{S solmu, K kupu}", "start", MUTED, size=24)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "pilli": pilli, "ominais": ominais}
REUSE = {"kartta": "reveals: the key laws of FY5 oscillations, waves and sound",
         "pilli": "reveals: the frequency stays and the wavelength grows about 4,3-fold from air to water",
         "ominais": "reveals: L = lambda/2 for a string and an open pipe, L = lambda/4 for a closed pipe"}
