"""Concept map of the unit fy9-ympyraliike, Tasapaino, ympyräliike ja gravitaatio (draft, work queue 95.0).
`python3 render.py fy9-ympyraliike` draws and checks it."""
from kasitekartta import *


def p_momentti(f):                   # a bar turning about a pivot: force F at the arm r
    f.rect(14, 26, 62, 5, SAND_LIGHT, GRAIN, 2, 1)
    f.path("M14,31 L8,44 L20,44 Z", GREY, INK, 2); floor(f, 44, x0=4, x1=30)
    force(f, 72, 31, 72, 52); t(f, 77, 46, "F", FORCE, "start")
    dim_h(f, 14, 72, 17, "r", dy=-8)
def p_voimat(f):                     # a crate at rest: normal force and weight cancel
    floor(f, 48); crate(f, 31, 48, 28, 20)
    force(f, 38, 48, 38, 30); t(f, 32, 36, r"\overline{N}", FORCE, "end")
    force(f, 52, 38, 52, 56); t(f, 58, 52, r"\overline{G}", FORCE, "start")
def p_momentit(f):                   # a balanced plank: F1 r1 = F2 r2, the shorter arm has the larger force
    f.path("M46,34 L38,48 L54,48 Z", GREY, INK, 2); floor(f, 48)
    f.rect(8, 30, 76, 4, SAND_LIGHT, GRAIN, 2, 1)
    force(f, 28, 8, 28, 30); t(f, 20, 18, "F_1", FORCE, "end")
    force(f, 74, 16, 74, 30); t(f, 66, 20, "F_2", FORCE, "end")
def p_ratanopeus(f):                 # a turntable: a point on the rim moves with v, the disc turns with omega
    f.circle(32, 32, 24, GREY, INK, 2); f.circle(32, 32, 1.5, INK, INK, 1)
    f.line(32, 32, 56, 32, INK, 1.5, "3 3"); t(f, 44, 42, "r")
    f.circle(56, 32, 4, SAND, GRAIN, 2); vel(f, 56, 26, 56, 8); t(f, 68, 14, r"\overline{v}", VELOCITY)
    f.path("M42,32 A10,10 0 0 0 32,22", "none", VELOCITY, 2); vel(f, 36, 22, 32, 22); t(f, 30, 12, r"\omega", VELOCITY)
def p_normaali(f):                   # a ball at the top of its circle: v along the tangent, a_n to the centre
    f.circle(40, 38, 20, "none", MUTED, 1.5, ) if False else f.path("M60,38 A20,20 0 1 1 59.99,38", "none", MUTED, 1.5, 'stroke-dasharray="3 3"')
    f.circle(40, 38, 1.5, INK, INK, 1)
    ball(f, 40, 18, 4.5); vel(f, 30, 8, 56, 8); t(f, 66, 8, r"\overline{v}", VELOCITY)
    acc(f, 40, 24, 40, 36); t(f, 50, 30, "a_\\text{n}", ACCEL, "start")
def p_newton2(f):                    # a ball whirled round: the net force and the acceleration point to the centre
    f.path("M70,32 A26,26 0 1 1 69.99,32", "none", MUTED, 1.5, 'stroke-dasharray="3 3"'); f.circle(44, 32, 1.5, INK, INK, 1)
    ball(f, 70, 32, 5)
    force(f, 64, 26, 44, 26); t(f, 52, 14, r"\Sigma\overline{F}", FORCE)
    acc(f, 64, 40, 44, 40); t(f, 52, 50, r"\overline{a}_\text{n}", ACCEL)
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
    f.path("M54,32 A24,24 0 1 1 53.99,32", "none", MUTED, 1.5, 'stroke-dasharray="3 3"')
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
        {"label": [T("kulkee ympyrärataa")], "boxes": [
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
