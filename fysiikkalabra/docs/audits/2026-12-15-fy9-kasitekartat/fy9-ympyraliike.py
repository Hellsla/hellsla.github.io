"""Concept map of the unit fy9-ympyraliike, Tasapaino, ympyräliike ja gravitaatio (draft, work queue 95.0).
`python3 render.py fy9-ympyraliike` draws and checks it."""
from kasitekartta import *


def ring(f, cx, cy, r):
    f.path(f"M{cx + r},{cy} A{r},{r} 0 0 1 {cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}", "none", MUTED, 1.5, 'stroke-dasharray="3 3"')


def arc(f, cx, cy, r, a0, a1):
    """A dashed piece of a circle from angle a0 to a1 (degrees, anticlockwise, y up on screen)."""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    f.path(f"M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {1 if a1 < a0 else 0} {x1:.1f},{y1:.1f}", "none", MUTED, 1.5, 'stroke-dasharray="3 3"')


def p_momentti(f):                   # a spanner turns a nut: the force at the end of the arm r
    wrench(f, 16, 32, 56)
    force(f, 68, 32, 68, 55); t(f, 79, 48, r"\overline{F}", FORCE)
    dim_h(f, 16, 68, 18, "r", -7)


def p_voimat(f):                     # a crate at rest: the support force from the surface and the weight from the centre
    floor(f, 40); crate(f, 28, 40, 40, 18)
    force(f, 42, 40, 42, 15); t(f, 32, 17, r"\overline{N}", FORCE)             # as long as the weight: the forces balance
    force(f, 54, 31, 54, 56); t(f, 65, 51, r"\overline{G}", FORCE)


def p_momentit(f):                   # a balanced seesaw: the heavy load near the pivot, the light one far from it
    floor(f, 50); f.path("M46,28 L54,50 H38 Z", GREY, INK, 1.6, 'stroke-linejoin="round"')
    f.rect(8, 24, 78, 4, SAND, GRAIN, 1.5, 1)
    crate(f, 22, 24, 16, 14); crate(f, 72, 24, 9, 8)
    force(f, 30, 28, 30, 48); t(f, 19, 40, r"\overline{F}_1", FORCE)
    force(f, 76.5, 28, 76.5, 43); t(f, 66, 40, r"\overline{F}_2", FORCE)      # F1 r1 = F2 r2: 20 * 20 = 15 * 26,5


def p_ratanopeus(f):                 # a turntable: a point on the rim moves with v, the disc turns with omega
    f.circle(32, 32, 24, GREY, INK, 1.6); f.circle(32, 32, 1.5, INK, INK, 1)
    f.line(32, 32, 56, 32, INK, 1.5, "3 3"); t(f, 44, 42, "r")
    f.circle(56, 32, 4, SAND, GRAIN, 1.6); vel(f, 56, 26, 56, 8); t(f, 68, 14, r"\overline{v}", VELOCITY)
    f.path("M44,32 A12,12 0 0 0 32,20", "none", VELOCITY, 1.6); vel(f, 37, 20, 32, 20); t(f, 20, 22, r"\omega", VELOCITY)
def p_normaali(f):                   # a body on a circular path: velocity along the tangent, acceleration towards the centre
    f.circle(38, 37, 21, "none", MUTED, 1.5); f.circle(38, 37, 1.6, INK)
    acc(f, 38, 16, 38, 32); t(f, 50, 29, r"\overline{a}_\text{n}", ACCEL)
    ball(f, 38, 16, 5)
    vel(f, 43, 16, 70, 16); t(f, 60, 7, r"\overline{v}", VELOCITY)


def p_newton2(f):                    # a car in a bend seen from above: the net force points to the centre of the bend
    f.path("M8,54 A36,36 0 0 1 80,54", "none", "#b8bec6", 12); f.path("M8,54 A36,36 0 0 1 80,54", "none", WHITE, 1.2, 'stroke-dasharray="4 4"')
    f.circle(44, 54, 1.8, INK); f.line(44, 54, 44, 42, MUTED, 1.2, "3 3")
    f.rect(35, 13, 18, 10, COLD_LIGHT, INK, 1.6, 3); f.rect(46.5, 14.8, 3.5, 6.4, WHITE, INK, .8, 1); f.rect(37, 14.8, 2.5, 6.4, WHITE, INK, .8, 1)
    force(f, 44, 23, 44, 41); t(f, 58, 37, r"\Sigma\overline{F}", FORCE)
    vel(f, 55, 18, 74, 18); t(f, 82, 12, r"\overline{v}", VELOCITY)


def p_gravlaki(f):                   # the Earth and the Moon pull each other with equal forces
    earth(f, 20, 31, 12); f.circle(74, 31, 6, GREY, MUTED, 1.5)
    force(f, 32, 31, 46, 31); force(f, 68, 31, 54, 31); t(f, 50, 20, r"F_\text{g}", FORCE)
    t(f, 20, 10, r"m_1", INK); t(f, 74, 16, r"m_2", INK)
    dim_h(f, 20, 74, 52, "r", -7)


def p_kentta(f):                     # the field of the Earth at the distance r: a body there falls with g
    earth(f, 20, 31, 12); t(f, 20, 10, "M", INK)
    ball(f, 76, 31, 4.5); acc(f, 71, 31, 50, 31); t(f, 60, 21, "g", ACCEL)
    dim_h(f, 20, 76, 52, "r", -7)


def p_satelliitti(f):                # a satellite in a circular orbit: gravity is its centripetal force
    f.circle(38, 31, 25, "none", MUTED, 1.4); earth(f, 38, 31, 8)
    f.line(38, 31, 20.3, 48.7, MUTED, 1.2, "3 3"); t(f, 24, 36, "r", INK, "middle", 12)
    force(f, 59, 31, 48, 31)
    satellite(f, 63, 31, .85)
    vel(f, 63, 27, 63, 7); t(f, 74, 12, r"\overline{v}", VELOCITY)


MAINS = [
    {"title": ["TASAPAINO"], "branches": [
        {"label": [T("kierto riippuu voimasta"), T("ja voiman varresta")], "boxes": [
            {"k": "concept", "n": "voiman momentti", "f": r"M = Fr", "pic": p_momentti}]},
        {"label": [T("kappale pysyy"), T("tasapainossa, kun")], "boxes": [
            {"k": "law", "n": "voimien summa", "f": r"\Sigma\overline{F} = \overline{0}", "pic": p_voimat},
            {"k": "law", "n": "momenttien summa", "f": r"\Sigma M = 0", "pic": p_momentit}]},
    ]},
    {"title": ["YMPYRÄLIIKE"], "branches": [
        {"label": [T("kappaleen vauhti"), T("radalla on")], "boxes": [
            {"k": "concept", "n": "ratanopeus", "f": r"v = \omega r", "pic": p_ratanopeus}]},
        {"label": [T("nopeuden suunta muuttuu,"), T("joten kiihtyvyys osoittaa"), T("keskipisteeseen")], "boxes": [
            {"k": "concept", "n": "normaalikiihtyvyys", "f": r"a_\text{n} = \frac{v^2}{r} = \omega^2 r", "pic": p_normaali}]},
        {"label": [T("kokonaisvoima antaa"), T("normaalikiihtyvyyden")], "boxes": [
            {"k": "law", "n": "Newtonin 2. laki", "f": r"\Sigma F = m\frac{v^2}{r}", "pic": p_newton2}]},
    ]},
    {"title": ["GRAVITAATIO"], "branches": [
        {"label": [T("vetää kappaleita"), T("toisiaan kohti")], "boxes": [
            {"k": "law", "n": "Newtonin gravitaatiolaki", "f": r"F_\text{g} = \gamma\frac{m_1 m_2}{r^2}", "pic": p_gravlaki}]},
        {"label": [T("voimakkuus riippuu"), T("keskuskappaleen massasta")], "boxes": [
            {"k": "concept", "n": "gravitaatiokentän voimakkuus", "f": r"g = \gamma\frac{M}{r^2}", "pic": p_kentta}]},
        {"label": [T("pitää satelliitin"), T("ympyräradalla, jolloin")], "boxes": [
            {"k": "concept", "n": "satelliitin ratanopeus", "f": r"v = \sqrt{\frac{\gamma M}{r}}", "pic": p_satelliitti}]},
    ]},
]
