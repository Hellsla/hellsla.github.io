"""Concept map of the unit fy9-ympyraliike, Tasapaino, ympyräliike ja gravitaatio (work queue 95.0; rewritten after
the teacher's corrections of 2026-12-15, lists 9 and 09.01-09.09). `python3 render.py fy9-ympyraliike` draws and checks it."""
from kasitekartta import *
from yhteiset_mekaniikka import *

ARIA = ("Käsitekartta: tasapaino, voiman momentti ja kaksi tasapainoehtoa; ympyräliikkeen ratanopeus, normaalikiihtyvyys ja "
        "Newtonin 2. laki säteen suunnassa; gravitaatiolaki, gravitaatiokentän voimakkuus sekä satelliitin liikeyhtälö ja ratanopeus.")


def orbit(f, cx, cy, r): f.circle(cx, cy, r, "none", MUTED, 1.4)


def radius(f, cx, cy, r, deg, tex="r", dx=0, dy=0, size=13):
    """A dashed radius from the centre to the path, deg degrees anticlockwise from the direction to the right, and its name."""
    c, s = math.cos(math.radians(deg)), -math.sin(math.radians(deg))
    helper(f, cx, cy, cx + r * c, cy + r * s, INK); t(f, cx + r * c / 2 + dx, cy + r * s / 2 + dy, tex, INK, "middle", size)


def p_momentti(f):                   # 09.01: a spanner pushed straight down: the arm r is the distance at right angles to the force's line
    nx, ny, L, deg = 18, 44, 54, -32; a = math.radians(deg)
    wrench(f, nx, ny, L, deg)
    fx, fy = nx + (L - 4) * math.cos(a), ny + (L - 4) * math.sin(a)             # where the hand pushes
    helper(f, fx, fy + 15, fx, ny, INK)                                         # the force's line of action, down to the arm
    f.line(nx, ny, fx, ny, INK, 1.2)
    for x in (nx, fx): f.line(x, ny - 3, x, ny + 3, INK, 1.2)
    right_angle(f, fx, ny, -1, 0, 0, -1, 3.5)
    force(f, fx, fy, fx, fy + 15); t(f, fx + 10, fy + 8, r"\overline{F}", FORCE); t(f, (nx + fx) / 2 + 4, ny + 7, "r")


def p_voimat(f):                     # 09.02: a crate at rest: support force and weight on the same vertical line, equally long
    floor(f, 40); crate(f, 26, on_floor(40), 40, 18); cx, cy = 46, 29.2
    force(f, cx, cy, cx, cy - 20); t(f, cx - 10, cy - 14, r"\overline{N}", FORCE)
    force(f, cx, cy, cx, cy + 20); t(f, cx + 10, cy + 19, r"\overline{G}", FORCE)
    f.circle(cx, cy, 1.4, FORCE)


def p_momentit(f):                   # 09.03: a level seesaw in balance: the load at r is twice the load at 2r
    px, r, F1 = 40, 18, 22; yb = 34                                             # the pivot, the shorter arm, the larger force
    f.line(26, 63, 54, 63, INK, 2, cap="round"); f.path(f"M{px},{yb + 4} L{px + 8},63 H{px - 8} Z", GREY, INK, 1.6, 'stroke-linejoin="round"')
    f.rect(8, yb, 78, 4, SAND, GRAIN, 1.5, 1)
    crate(f, px - r - 7, yb - 0.8, 14, 12); crate(f, px + 2 * r - 5, yb - 0.8, 10, 8)
    for x, y in ((px - r, yb - 13), (px, yb), (px + 2 * r, yb - 9)): helper(f, x, 17, x, y)
    dim_h(f, px - r, px, 17, "r", -7); dim_h(f, px, px + 2 * r, 17, "2r", -7)
    force(f, px - r, yb + 4, px - r, yb + 4 + F1); t(f, px - r - 10, yb + 17, r"\overline{F}_1", FORCE)
    force(f, px + 2 * r, yb + 4, px + 2 * r, yb + 4 + F1 / 2); t(f, px + 2 * r - 9, yb + 13, r"\overline{F}_2", FORCE)      # F1 r = F2 2r


def p_ratanopeus(f):                 # 09.04: a turntable turning anticlockwise: a point on the rim moves along the tangent
    f.circle(32, 32, 24, GREY, INK, 1.6); centre(f, 32, 32)
    f.line(32, 32, 56, 32, INK, 1.5, "3 3"); t(f, 44, 42, "r")
    f.circle(56, 32, 4, SAND, GRAIN, 1.6); vel(f, 56, 28, 56, 8); t(f, 68, 14, r"\overline{v}", VELOCITY)
    f.path("M44,32 A12,12 0 0 0 32,20", "none", VELOCITY, 1.6); vel(f, 37, 20, 32, 20); t(f, 20, 22, r"\omega", VELOCITY)


def p_normaali(f):                   # 09.05: velocity along the tangent, normal acceleration towards the centre of the path
    cx, cy, R = 54, 37, 21                                                      # the ball goes round anticlockwise, as the turntable of 09.04: to the left at the top
    orbit(f, cx, cy, R); centre(f, cx, cy); radius(f, cx, cy, R, 215, "r", -3, -5.5)
    acc(f, cx, cy - R, cx, cy - 5); t(f, cx + 12, cy - 9, r"\overline{a}_\text{n}", ACCEL)
    ball(f, cx, cy - R, 5)
    vel(f, cx - 5, cy - R, cx - 32, cy - R); t(f, cx - 24, cy - R - 8.5, r"\overline{v}", VELOCITY)


def p_newton2(f):                    # 09.06: a car in a bend, seen from above: the net force points to the centre of the bend
    cx, cy, R = 44, 54, 36
    f.path(f"M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}", "none", "#b8bec6", 12); f.path(f"M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy}", "none", WHITE, 1.2, 'stroke-dasharray="4 4"')
    centre(f, cx, cy); radius(f, cx, cy, R, 150, "r", -2, -6.5, 12)          # to another point of the road: the net force lies on the car's own radius
    f.rect(35, 13, 18, 10, COLD_LIGHT, INK, 1.6, 3); f.rect(46.5, 14.8, 3.5, 6.4, WHITE, INK, .8, 1); f.rect(37, 14.8, 2.5, 6.4, WHITE, INK, .8, 1)
    force(f, cx, 23, cx, 41); t(f, 58, 36, r"\Sigma\overline{F}", FORCE)
    vel(f, 55, 18, 76, 18); t(f, 84, 12, r"\overline{v}", VELOCITY)


def p_gravlaki(f):                   # 09.07: the Earth and the Moon pull each other with equally large forces, r from centre to centre
    earth(f, 20, 30, 12); f.circle(74, 30, 6, GREY, MUTED, 1.5)
    force(f, 20, 30, 42, 30); force(f, 74, 30, 52, 30); t(f, 47, 19, r"F_\text{g}", FORCE)
    t(f, 20, 9, r"m_1", INK); t(f, 74, 15, r"m_2", INK)
    helper(f, 20, 43, 20, 52); helper(f, 74, 37, 74, 52); dim_h(f, 20, 74, 52, "r", -7)


def p_kentta(f):                     # 09.08: the field at a point at the distance r: the acceleration of free fall there, towards the centre
    earth(f, 20, 30, 12); t(f, 20, 9, "M", INK)
    acc(f, 76, 30, 52, 30); f.circle(76, 30, 1.8, INK); t(f, 64, 20, r"\overline{g}", ACCEL)
    helper(f, 20, 43, 20, 52); helper(f, 76, 32.5, 76, 52); dim_h(f, 20, 76, 52, "r", -7)


def p_satelliitti(f):                # 09.09: a satellite on a circular orbit: gravitation is the only force, towards the centre
    cx, cy, R = 40, 32, 26
    orbit(f, cx, cy, R); earth(f, cx, cy, 6); radius(f, cx, cy, R, 222, "r", -5, -3, 12); t(f, cx, cy - 11.5, "M", INK, "middle", 12)
    satellite(f, cx + R, cy, .8, 45)
    force(f, cx + R, cy, cx + R - 18, cy); t(f, cx + R - 8, cy + 11.5, r"\overline{F}_\text{g}", FORCE)
    vel(f, cx + R, cy - 3, cx + R, cy - 23); t(f, cx + R + 9, cy - 17, r"\overline{v}", VELOCITY)


def p_radat(f):                      # two orbits round the same body: at the double radius the speed is 1/sqrt(2) of the inner one
    cx, cy, r1, v1, re = 52, 42, 20, 18, 4; r2 = 2 * r1; v2 = v1 * math.sqrt(r1 / r2)
    orbit(f, cx, cy, r1); orbit(f, cx, cy, r2); earth(f, cx, cy, re); t(f, cx + 1, cy + 10.5, "M", INK, "middle", 12)
    helper(f, cx - re, cy, cx - r1, cy, INK); t(f, cx - 10.3, cy - 6.5, "r_1", INK, "middle", 12)
    helper(f, cx + re, cy, cx + r2, cy, INK); t(f, cx + 29, cy + 6.5, "r_2", INK, "middle", 12)
    satellite(f, cx - r1, cy, .8, 45); vel(f, cx - r1, cy + 2, cx - r1, cy + 2 + v1); t(f, cx - r1 - 8.5, cy + 10, r"\overline{v}_1", VELOCITY)   # anticlockwise: downwards on the left
    satellite(f, cx + r2, cy, .8, 45); vel(f, cx + r2, cy - 2, cx + r2, cy - 2 - v2); t(f, cx + r2 + 10, cy - 9, r"\overline{v}_2", VELOCITY)   # and upwards on the right


POIKKEAMAT = {
    r"\Sigma F_\text{n} = m\frac{v^2}{r}": "opettaja 2026-12-15: ympyräliikkeessä säteen suuntainen voimayhtälö ΣF_n = mv²/r (jaksossa ΣF = ma_n = mv²/r)",
}

MAINS = [
    {"title": ["TASAPAINO"], "branches": [
        {"label": [T("rikkoutuu, jos kumoamatta jää"), T("kappaletta kiertävä")], "boxes": [
            {"k": "concept", "n": "voiman momentti", "f": r"M = Fr",
             "c": [r"r\text{: akselin kohtisuora etäisyys}", T("voiman vaikutussuorasta")], "pic": p_momentti}]},
        {"label": [T("vallitsee vain, kun"), T("samaan aikaan toteutuu")], "boxes": [
            {"k": "law", "n": "tasapainoehto voimille", "f": r"\Sigma\overline{F} = \overline{0}", "c": [T("massakeskipisteen kiihtyvyys on nolla")], "pic": p_voimat},
            {"k": "law", "n": "tasapainoehto momenteille", "f": r"\Sigma M = 0",
             "c": [r"\text{kuvassa }F_1 r - F_2\cdot 2r = 0", T("vastapäivään kiertävä on positiivinen")], "pic": p_momentit, "frame": (92, 70)}]},
    ]},
    {"title": ["YMPYRÄLIIKE"], "branches": [
        {"label": [T("on tasaista, kun"), T("vakiona pysyy")], "boxes": [
            {"k": "concept", "n": "ratanopeus", "f": [r"v = \omega r", r"v = \frac{2\pi r}{T}"], "c": [r"T\text{: yhden kierroksen aika}"], "pic": p_ratanopeus}]},
        {"label": [T("kääntää nopeuden suuntaa,"), T("joten kappaleella on")], "boxes": [
            {"k": "concept", "n": "normaalikiihtyvyys", "f": r"a_\text{n} = \frac{v^2}{r} = \omega^2 r",
             "c": [T("aina kohti keskipistettä,"), T("kohtisuoraan nopeutta vastaan")], "pic": p_normaali}]},
        {"label": [T("vaatii kokonaisvoimalta säteen"), T("suuntaisen komponentin; sen kertoo")], "boxes": [
            {"k": "law", "n": "Newtonin 2. laki säteen suunnassa", "f": r"\Sigma F_\text{n} = m\frac{v^2}{r}",
             "c": [T("komponentti osoittaa kohti keskipistettä;"), r"\text{tasaisessa ympyräliikkeessä (kuva) koko }\Sigma\overline{F}"], "see": "fy9-voimat", "pic": p_newton2}]},
    ]},
    {"title": ["GRAVITAATIO"], "branches": [
        {"label": [T("vetää kappaleita toisiaan"), T("kohti voimalla, jonka kertoo")], "boxes": [
            {"k": "law", "n": "Newtonin gravitaatiolaki", "f": r"F_\text{g} = \gamma\frac{m_1 m_2}{r^2}",
             "c": [r"r\text{: massakeskipisteiden välinen etäisyys}", r"\gamma\text{: taulukko Luonnonvakiot}"], "pic": p_gravlaki}]},
        {"label": [T("antaa putoavalle kappaleelle"), T("kiihtyvyyden, joka on")], "boxes": [
            {"k": "concept", "n": "gravitaatiokentän voimakkuus", "f": r"g = \gamma\frac{M}{r^2}",
             "c": [T("Maan pinnalla putoamiskiihtyvyys")], "pic": p_kentta}]},
        {"label": [T("on mallissa satelliitin ainoa"), T("voima; siitä seuraa")], "boxes": [
            {"k": "concept", "n": "satelliitin liikeyhtälö", "f": r"\gamma\frac{Mm}{r^2} = m\frac{v^2}{r}",
             "c": [T("ympyrärata, vain gravitaatio huomioidaan;"), T("gravitaatiovoima antaa normaalikiihtyvyyden")], "pic": p_satelliitti},
            {"k": "concept", "n": "satelliitin ratanopeus", "f": r"v = \sqrt{\frac{\gamma M}{r}}", "arrow": True,
             "c": [T("kauempana ratanopeus on pienempi;"), r"\text{kiertoaika }T = 2\pi r/v"], "pic": p_radat, "frame": (112, 84)}]},
    ]},
]
