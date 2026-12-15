"""Concept map of the unit fy9-magnetismi-valo, Magnetismi, induktio ja valo (draft, work queue 95.0).
`python3 render.py fy9-magnetismi-valo` draws and checks it."""
from kasitekartta import *


def cross(f, x, y, a=3):             # the magnetic field into the page: a cross
    f.line(x - a, y - a, x + a, y + a, MUTED, 1.5, cap="round"); f.line(x - a, y + a, x + a, y - a, MUTED, 1.5, cap="round")


def p_johtimen_b(f):                 # field lines round a straight wire, current out of the page
    cx, cy = 46, 30
    f.circle(cx, cy, 12, "none", MUTED, 1.5); f.circle(cx, cy, 22, "none", MUTED, 1.5)
    f.circle(cx, cy, 5, WHITE, INK, 2); f.circle(cx, cy, 1.6, INK)
    vel(f, 53, 19, 39, 19, INK)
    t(f, 62, 33, "I"); t(f, 74, 12, r"\overline{B}", INK)


def p_kaamin_b(f):                   # a long coil: the field inside runs along the axis
    for x in (22, 32, 42, 52, 62): f.path(f"M{x},14 A5,16 0 1 1 {x},46", "none", INK, 2.2)
    vel(f, 6, 30, 86, 30, INK); t(f, 78, 18, r"\overline{B}", INK)


def p_voima_hiukkaseen(f):           # a positive particle crossing the field: force up
    for x, y in ((12, 10), (44, 10), (76, 10), (76, 32)): cross(f, x, y)
    f.circle(26, 40, 5, HEAT_LIGHT, FORCE, 2); f.line(23, 40, 29, 40, INK, 2); f.line(26, 37, 26, 43, INK, 2)
    vel(f, 33, 40, 66, 40); t(f, 50, 51, r"\overline{v}", VELOCITY)
    force(f, 26, 34, 26, 12); t(f, 34, 22, r"\overline{F}_\text{M}", FORCE, "start")


def p_voima_johtimeen(f):            # a current-carrying wire in the field: force up
    for x, y in ((12, 10), (44, 10), (80, 10), (80, 30)): cross(f, x, y)
    f.rect(8, 38, 76, 9, "#e9ecef", METAL_EDGE, 2, 2)
    vel(f, 14, 42.5, 54, 42.5, INK); t(f, 70, 51, "I")
    force(f, 46, 38, 46, 14); t(f, 54, 22, r"\overline{F}_\text{M}", FORCE, "start")


def p_ympyrarata(f):                 # a particle circling: the force points to the centre
    for x, y in ((10, 8), (82, 8), (10, 52), (82, 52)): cross(f, x, y)
    cx, cy, r = 46, 28, 20
    f.circle(cx, cy, r, "none", COLD, 2)
    f.circle(cx, cy + r, 4.5, HEAT_LIGHT, FORCE, 2)
    vel(f, 52, cy + r, 74, cy + r); t(f, 66, 40, r"\overline{v}", VELOCITY)
    force(f, cx, cy + r - 5, cx, cy + 5); t(f, cx + 6, cy + 8, r"\overline{F}_\text{M}", FORCE, "start")


def p_induktio(f):                   # a (t, Φ) graph: the slope is ΔΦ/Δt
    axes(f, "t", r"\Phi")
    curve(f, [(20, 44), (76, 14)], INK, 2.5)
    k = -30 / 56
    y1 = 44 + k * (36 - 20); y2 = 44 + k * (66 - 20)
    f.line(36, y1, 66, y1, MUTED, 1.5, "3 3"); f.line(66, y1, 66, y2, MUTED, 1.5, "3 3")
    t(f, 51, y1 + 8, r"\Delta t"); t(f, 74, (y1 + y2) / 2 + 3, r"\Delta\Phi", INK, "start")


def p_generaattori(f):               # a loop turning in the field
    for x, y in ((12, 8), (46, 8), (80, 8), (12, 50), (46, 52), (80, 50)): cross(f, x, y)
    f.rect(26, 16, 34, 26, WHITE, INK, 3, 2)
    t(f, 43, 29, "A")
    f.path("M70,38 A14,14 0 1 0 70,20", "none", HEAT, 2.2); f.path("M70,38 l-5,-7 l10,0 z", HEAT)
    t(f, 84, 29, r"\omega", HEAT)


def p_tehollinen(f):                 # a sine voltage: peak u_0 and the effective value
    axes(f, "t", "u", 12, 34, 88, 5)
    pts = [(12 + i * 2, 34 - 20 * math.sin(2 * math.pi * i * 2 / 56)) for i in range(0, 38)]
    curve(f, pts, ACCEL, 2.5)
    f.line(12, 14, 26, 14, MUTED, 1.2, "3 3"); t(f, 40, 8, r"u_0", INK)
    f.line(12, 34 - 20 / math.sqrt(2), 86, 34 - 20 / math.sqrt(2), INK, 1.5, "4 3"); t(f, 80, 28, r"U_\text{eff}", INK, "end")


def p_muuntaja(f):                   # an iron core with two coils
    f.rect(32, 10, 28, 40, "none", "#868e96", 7, 2)
    for y in range(16, 46, 7): f.path(f"M28,{y} q8,3.5 0,7", "none", INK, 2); f.path(f"M64,{y} q8,3.5 0,7", "none", INK, 2)
    t(f, 14, 30, r"N_1"); t(f, 80, 30, r"N_2")


def p_johtohavio(f):                 # a power line: the resistance of the cable becomes internal energy
    f.line(6, 38, 86, 38, INK, 2.5)
    f.rect(30, 31, 32, 14, HEAT_LIGHT, INK, 2, 2); t(f, 46, 38, "R")
    for x in (36, 46, 56): f.path(f"M{x},27 q-3,-4 0,-8 q3,-4 0,-8", "none", HEAT, 2.2)
    vel(f, 8, 50, 34, 50, INK); t(f, 46, 51, "I")


def p_taittuminen(f):                # a ray bends towards the normal on entering the denser medium
    f.rect(6, 4, 80, 26, WHITE, None, 0); f.rect(6, 30, 80, 26, WATER_LIGHT, None, 0)
    f.line(6, 30, 86, 30, INK, 2); f.line(46, 6, 46, 54, MUTED, 1.5, "4 3")
    a, b = math.radians(45), math.radians(28)
    vel(f, 46 - 30 * math.sin(a), 30 - 30 * math.cos(a), 46, 30, HEAT)
    vel(f, 46, 30, 46 + 24 * math.sin(b), 30 + 24 * math.cos(b), HEAT)
    t(f, 38, 14, r"\alpha"); t(f, 51, 49, r"\beta")


def p_kokonaisheijastus(f):          # the critical angle: the refracted ray runs along the surface
    f.rect(6, 4, 80, 26, WHITE, None, 0); f.rect(6, 30, 80, 26, WATER_LIGHT, None, 0)
    f.line(6, 30, 86, 30, INK, 2); f.line(46, 54, 46, 6, MUTED, 1.5, "4 3")
    a = math.radians(42)
    vel(f, 46 - 28 * math.sin(a), 30 + 28 * math.cos(a), 46, 30, HEAT)
    vel(f, 48, 25, 82, 25, HEAT)
    t(f, 53, 45, r"\alpha_\text{r}", INK, "start")


def p_hila(f):                       # light through a grating: a beam in the direction alpha
    f.line(32, 4, 32, 56, INK, 4)
    for y in (14, 26, 38, 50): f.line(32, y - 2.5, 32, y + 2.5, WHITE, 5)
    dim_v(f, 22, 14, 26, "d", -1)
    vel(f, 6, 38, 30, 38, COLD)
    a = math.radians(24)
    vel(f, 36, 38, 84, 38, HEAT); vel(f, 36, 38, 36 + 46 * math.cos(a), 38 - 46 * math.sin(a), HEAT)
    t(f, 66, 30, r"\alpha")


def p_polarisaatio(f):               # the Malus law graph: I = I_0 cos^2 θ
    axes(f, r"\theta", "I")
    curve(f, [(12 + i * 2, 50 - 38 * math.cos(math.pi * i / 38) ** 2) for i in range(0, 39)], HEAT, 2.5)
    f.line(12, 12, 20, 12, MUTED, 1.2, "3 3"); t(f, 40, 9, r"I_0", INK, "middle")


MAINS = [
    {"title": ["MAGNEETTI-", "KENTTÄ"], "f": r"B_\perp = B\sin\alpha", "branches": [
        {"label": [T("syntyy, kun virta"), T("kulkee johtimessa")], "boxes": [
            {"k": "concept", "n": "johtimen kenttä", "f": r"B = \frac{\mu_0}{2\pi r}\,I", "pic": p_johtimen_b},
            {"k": "concept", "n": "käämin kenttä", "f": r"B = N\,\frac{\mu_0}{\ell}\,I", "pic": p_kaamin_b}]},
        {"label": [T("kohdistaa voiman, kun"), T("liike ei ole kentän"), T("suuntainen")], "boxes": [
            {"k": "law", "n": "voima hiukkaseen", "f": r"F_\text{M} = QvB_\perp", "pic": p_voima_hiukkaseen},
            {"k": "law", "n": "voima johtimeen", "f": r"F_\text{M} = I\ell B_\perp", "pic": p_voima_johtimeen}]},
        {"label": [T("hiukkanen kiertää"), T("ympyrää, kun"), r"\text{liike on kohtisuorassa}"], "boxes": [
            {"k": "concept", "n": "ympyräradan säde", "f": r"r = \frac{mv}{QB}", "pic": p_ympyrarata}]},
    ]},
    {"title": ["MAGNEETTIVUO"], "f": r"\Phi = BA", "branches": [
        {"label": [T("indusoi jännitteen,"), T("kun vuo muuttuu")], "boxes": [
            {"k": "law", "n": "induktiojännite", "f": r"e = -N\frac{\Delta\Phi}{\Delta t}", "pic": p_induktio}]},
        {"label": [T("generaattorissa"), T("pyörivä käämi")], "boxes": [
            {"k": "concept", "n": "huippuarvo", "f": r"u_0 = NAB\cdot 2\pi f", "pic": p_generaattori},
            {"k": "concept", "n": "tehollinen arvo", "f": r"U_\text{eff} = \frac{u_0}{\sqrt{2}}", "arrow": True, "pic": p_tehollinen}]},
        {"label": [T("sähkön siirrossa")], "boxes": [
            {"k": "law", "n": "muuntaja", "f": r"\frac{N_1}{N_2} = \frac{U_1}{U_2}", "pic": p_muuntaja},
            {"k": "concept", "n": "häviöteho", "f": r"P_\text{h} = \frac{RP^2}{U^2}", "arrow": True, "pic": p_johtohavio}]},
    ]},
    {"title": ["VALO"], "f": r"c = f\lambda", "branches": [
        {"label": [T("siirtyy aineesta"), T("toiseen")], "boxes": [
            {"k": "law", "n": "taittumislaki", "f": r"\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{n_2}{n_1}", "pic": p_taittuminen},
            {"k": "concept", "n": "rajakulma", "f": r"\sin\alpha_\text{r} = \frac{n_2}{n_1}", "arrow": True, "pic": p_kokonaisheijastus}]},
        {"label": [T("käyttäytyy aaltona")], "boxes": [
            {"k": "law", "n": "hilayhtälö", "f": r"d\sin\alpha = n\lambda", "pic": p_hila},
            {"k": "law", "n": "Malusin laki", "f": r"I = I_0\cos^2\theta", "pic": p_polarisaatio}]},
    ]},
]
