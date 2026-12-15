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


def p_momentti(f):                   # a bar turning about a pivot: force F at the arm r
    f.rect(14, 26, 62, 5, SAND_LIGHT, GRAIN, 2, 1)
    f.path("M14,31 L8,44 L20,44 Z", GREY, INK, 2); floor(f, 44, x0=4, x1=30)
    force(f, 72, 31, 72, 52); t(f, 77, 46, "F", FORCE, "start")
    dim_h(f, 14, 72, 17, "r", dy=-8)
def p_voimat(f):                     # a crate at rest: normal force and weight cancel
    floor(f, 38); crate(f, 26, 38, 40, 18)
    force(f, 40, 38, 40, 12); t(f, 34, 14, r"\overline{N}", FORCE, "end")
    force(f, 46, 29, 46, 55); t(f, 52, 50, r"\overline{G}", FORCE, "start")
def p_momentit(f):                   # a balanced plank: F1 r1 = F2 r2, the shorter arm has the larger force
    f.path("M46,34 L38,48 L54,48 Z", GREY, INK, 2); floor(f, 48)
    f.rect(8, 30, 76, 4, SAND_LIGHT, GRAIN, 2, 1)
    force(f, 28, 8, 28, 30); t(f, 20, 18, "F_1", FORCE, "end")
    force(f, 74, 16, 74, 30); t(f, 66, 20, "F_2", FORCE, "end")
def p_ratanopeus(f):                 # a turntable: a point on the rim moves with v, the disc turns with omega
    f.circle(32, 32, 24, GREY, INK, 2); f.circle(32, 32, 1.5, INK, INK, 1)
    f.line(32, 32, 56, 32, INK, 1.5, "3 3"); t(f, 44, 42, "r")
    f.circle(56, 32, 4, SAND, GRAIN, 2); vel(f, 56, 26, 56, 8); t(f, 68, 14, r"\overline{v}", VELOCITY)
    f.path("M44,32 A12,12 0 0 0 32,20", "none", VELOCITY, 2); vel(f, 37, 20, 32, 20); t(f, 20, 22, r"\omega", VELOCITY)
def p_normaali(f):                   # a ball at the top of its circle: v along the tangent, a_n to the centre
    arc(f, 40, 38, 18, 140, 40)
    f.circle(40, 38, 1.5, INK, INK, 1)
    ball(f, 40, 20, 4.5); vel(f, 28, 10, 54, 10); t(f, 64, 10, r"\overline{v}", VELOCITY)
    acc(f, 40, 26, 40, 37); t(f, 48, 31, "a_\\text{n}", ACCEL, "start")
def p_newton2(f):                    # a ball whirled round: the net force and the acceleration point to the centre
    arc(f, 44, 31, 24, -40, 40); f.circle(44, 31, 1.5, INK, INK, 1)
    ball(f, 68, 31, 5)
    force(f, 62, 25, 44, 25); t(f, 54, 13, r"\Sigma\overline{F}", FORCE)
    acc(f, 62, 37, 44, 37); t(f, 54, 49, r"\overline{a}_\text{n}", ACCEL)
def p_gravlaki(f):                   # two bodies pull each other: F_g along the line, distance r between centres
    f.circle(20, 28, 11, SAND_LIGHT, GRAIN, 2); f.circle(72, 28, 11, SAND_LIGHT, GRAIN, 2)
    t(f, 20, 28, "m_1", INK, "middle", 12); t(f, 72, 28, "m_2", INK, "middle", 12)
    force(f, 31, 28, 44, 28); force(f, 61, 28, 48, 28); t(f, 46, 17, r"F_\text{g}", FORCE)
    dim_h(f, 20, 72, 50, "r", dy=-8)
def p_kentta(f):                     # a body near the Earth: the field g points to the centre
    f.circle(26, 28, 18, WATER_LIGHT, WATER, 2); t(f, 26, 28, "M")
    f.circle(76, 28, 4.5, SAND, GRAIN, 2); acc(f, 69, 28, 50, 28); t(f, 60, 17, "g", ACCEL)
    dim_h(f, 26, 76, 52, "r", dy=-8)
def p_satelliitti(f):                # a satellite on a circular orbit round the Earth
    ring(f, 30, 32, 24)
    f.circle(30, 32, 9, WATER_LIGHT, WATER, 2)
    f.rect(50, 29, 8, 6, SAND_DARK, INK, 1.5, 1); f.rect(46, 30.5, 4, 3, COLD_LIGHT, COLD, 1.2); f.rect(58, 30.5, 4, 3, COLD_LIGHT, COLD, 1.2)
    vel(f, 54, 22, 54, 8); t(f, 66, 14, r"\overline{v}", VELOCITY)
    t(f, 38, 46, "r")


MAINS = [
    {"title": ["TASAPAINO"], "branches": [
        {"label": [T("kierto riippuu voimasta"), T("ja voiman varresta")], "boxes": [
            {"k": "concept", "n": "voiman momentti", "f": r"M = Fr", "pic": p_momentti}]},
        {"label": [T("ei etene eikä kierry, kun")], "boxes": [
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
        {"label": [T("on satelliitin keskeisvoima,"), T("joten")], "boxes": [
            {"k": "concept", "n": "satelliitin ratanopeus", "f": r"v = \sqrt{\frac{\gamma M}{r}}", "pic": p_satelliitti}]},
    ]},
]
