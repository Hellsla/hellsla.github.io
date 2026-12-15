"""Concept map of the unit fy9-magnetismi-valo, Magnetismi, induktio ja valo (draft, work queue 95.0).
`python3 render.py fy9-magnetismi-valo` draws and checks it."""
from kasitekartta import *


def cross(f, x, y, a=3):             # the magnetic field into the page: a cross
    f.line(x - a, y - a, x + a, y + a, MUTED, 1.5, cap="round"); f.line(x - a, y + a, x + a, y - a, MUTED, 1.5, cap="round")


def p_johtimen_b(f):                 # field lines round a straight wire, current out of the page
    cx, cy = 46, 32
    f.circle(cx, cy, 13, "none", MUTED, 1.5); f.circle(cx, cy, 23, "none", MUTED, 1.5)
    f.circle(cx, cy, 5, WHITE, INK, 1.6); f.circle(cx, cy, 1.6, INK)
    vel(f, 56, 10.5, 36, 9.5, INK)
    t(f, 62, 35, "I"); t(f, 76, 14, r"\overline{B}", INK)


def p_kaamin_b(f):                   # a long coil: the field inside runs along its axis
    f.line(4, 28, 20, 28, INK, 1.4, "3 2.5")
    coil(f, 16, 28, 50, 13, 7)
    vel(f, 20, 28, 86, 28, INK, 1.6); t(f, 81, 17, r"\overline{B}", INK)
    t(f, 41, 50, "N", INK, "middle", 12)


def p_voima_hiukkaseen(f):           # a positive particle crossing the field: force up
    for x, y in ((10, 10), (72, 8), (84, 26), (10, 52), (84, 52)): cross(f, x, y)
    f.circle(26, 40, 5, HEAT_LIGHT, FORCE, 1.6); f.line(23, 40, 29, 40, INK, 1.6); f.line(26, 37, 26, 43, INK, 1.6)
    vel(f, 33, 40, 66, 40); t(f, 50, 51, r"\overline{v}", VELOCITY)
    force(f, 26, 34, 26, 12); t(f, 34, 22, r"\overline{F}_\text{M}", FORCE, "start")


def p_voima_johtimeen(f):            # a current-carrying wire in the field: force up
    for x, y in ((10, 10), (30, 10), (62, 8), (84, 8), (10, 28), (28, 28), (84, 30)): cross(f, x, y)
    f.rect(8, 36, 76, 9, "#e9ecef", METAL_EDGE, 1.6, 2)
    vel(f, 14, 40.5, 54, 40.5, INK); t(f, 70, 51, "I")
    force(f, 46, 36, 46, 14); t(f, 54, 22, r"\overline{F}_\text{M}", FORCE, "start")


def p_ympyrarata(f):                 # a particle circling: the force points to the centre
    for x, y in ((10, 8), (10, 52), (86, 52), (84, 8)): cross(f, x, y)
    cx, cy, r = 48, 30, 24
    f.circle(cx, cy, r, "none", COLD, 1.6)
    f.circle(cx + r, cy, 4.5, HEAT_LIGHT, FORCE, 1.6)
    vel(f, cx + r, cy - 6, cx + r, cy - 22); t(f, 82, 22, r"\overline{v}", VELOCITY)
    force(f, cx + r - 5, cy, cx + 6, cy); t(f, 59, 21, r"\overline{F}_\text{M}", FORCE)
    f.circle(cx, cy, 1.3, INK, None); f.line(cx, cy, cx - 17, cy + 17, INK, 1.3, "3 3"); t(f, 36, 33, "r", INK)


def p_induktio(f):                   # a (t, Phi) graph: the slope is dPhi/dt
    axes(f, "t", r"\Phi")
    curve(f, [(20, 38), (76, 10)], INK, 1.9)
    k = -28 / 56
    y1 = 38 + k * (26 - 20); y2 = 38 + k * (52 - 20)
    f.line(26, y1, 52, y1, MUTED, 1.5, "3 3"); f.line(52, y1, 52, y2, MUTED, 1.5, "3 3")
    t(f, 39, y1 + 7, r"\Delta t"); t(f, 56, (y1 + y2) / 2 + 3, r"\Delta\Phi", INK, "start")


def p_generaattori(f):               # a loop turning in the field
    for x, y in ((12, 8), (46, 8), (80, 8), (12, 50), (46, 52), (80, 50)): cross(f, x, y)
    f.rect(26, 16, 34, 26, WHITE, INK, 2.2, 2)
    t(f, 43, 29, "A")
    f.path("M70,38 A14,14 0 1 0 70,20", "none", HEAT, 1.8); f.path("M70,38 l-5,-7 l10,0 z", HEAT)
    t(f, 84, 29, r"\omega", HEAT)


def p_tehollinen(f):                 # a sine voltage: the peak u_0 and the effective value, 71 % of it
    axes(f, "t", "u", 22, 34, 88, 5)
    curve(f, [(22 + i, 34 - 15 * math.sin(2 * math.pi * i / 44)) for i in range(0, 45)], ACCEL, 1.9)
    f.line(22, 19, 33, 19, MUTED, 1.2, "3 3"); t(f, 19, 19, "u_0", INK, "end", 12)
    ue = 34 - 15 / math.sqrt(2)
    f.line(22, ue, 55, ue, INK, 1.5, "4 3"); t(f, 57, ue, r"U_\text{eff}", INK, "start")


def p_muuntaja(f):                   # an iron core with two coils
    f.rect(32, 10, 28, 40, "none", "#868e96", 7, 2)
    for y in range(16, 46, 7): f.path(f"M28,{y} q8,3.5 0,7", "none", INK, 1.6); f.path(f"M64,{y} q8,3.5 0,7", "none", INK, 1.6)
    t(f, 14, 30, r"N_1"); t(f, 80, 30, r"N_2")


def p_johtohavio(f):                 # a power line: the resistance of the cable becomes internal energy
    f.line(6, 38, 86, 38, INK, 1.9)
    f.rect(30, 31, 32, 14, HEAT_LIGHT, INK, 1.6, 2); t(f, 46, 38, "R")
    for x in (36, 46, 56): f.path(f"M{x},27 q-3,-4 0,-8 q3,-4 0,-8", "none", HEAT, 1.8)
    vel(f, 36, 51, 60, 51, INK); t(f, 70, 50, "I")


def p_taittuminen(f):                # a ray bends towards the normal on entering the denser medium
    f.rect(6, 30, 80, 26, WATER_LIGHT, None, 0)
    f.line(6, 30, 86, 30, INK, 1.6); f.line(46, 6, 46, 54, MUTED, 1.5, "4 3")
    a, b = math.radians(45), math.radians(28)
    vel(f, 46 - 30 * math.sin(a), 30 - 30 * math.cos(a), 46, 30, HEAT)
    vel(f, 46, 30, 46 + 24 * math.sin(b), 30 + 24 * math.cos(b), HEAT)
    t(f, 56, 16, r"\alpha_1"); t(f, 36, 46, r"\alpha_2")


def p_kokonaisheijastus(f):          # the critical angle: the refracted ray runs along the surface
    f.rect(6, 30, 80, 26, WATER_LIGHT, None, 0)
    f.line(6, 30, 86, 30, INK, 1.6); f.line(46, 54, 46, 6, MUTED, 1.5, "4 3")
    a = math.radians(42)
    vel(f, 46 - 28 * math.sin(a), 30 + 28 * math.cos(a), 46, 30, HEAT)
    vel(f, 48, 30, 84, 30, HEAT, 2.2)
    t(f, 52, 42, r"\alpha_\text{r}", INK, "start")


def p_hila(f):                       # light through a grating: a beam in the direction alpha
    for y0, y1 in ((4, 11.5), (16.5, 23.5), (28.5, 35.5), (40.5, 47.5), (52.5, 56)): f.line(32, y0, 32, y1, INK, 4)
    dim_v(f, 22, 14, 26, "d", -1)
    vel(f, 6, 38, 30, 38, COLD)
    a = math.radians(24)
    vel(f, 36, 38, 84, 38, HEAT); vel(f, 36, 38, 36 + 46 * math.cos(a), 38 - 46 * math.sin(a), HEAT)
    t(f, 66, 30, r"\alpha")


def p_polarisaatio(f):               # the Malus law graph: the intensity through the second filter falls as cos^2
    axes(f, r"\theta", "I")
    f.line(12, 20, 84, 20, MUTED, 1.1, "3 3"); t(f, 48, 12, r"I_0", INK, "middle", 12)
    smooth(f, lambda x: 50 - 30 * math.cos(math.pi * (x - 12) / 72) ** 2, 12, 84, HEAT, 1.9)


MAINS = [
    {"title": ["MAGNEETTI-", "KENTTÄ"], "f": r"B_\perp = B\sin\alpha", "branches": [
        {"label": [T("syntyy, kun virta"), T("kulkee johtimessa")], "boxes": [
            {"k": "concept", "n": "suoran virtajohtimen magneettivuon tiheys", "f": r"B = \frac{\mu_0}{2\pi r}\,I", "pic": p_johtimen_b},
            {"k": "concept", "n": "pitkän käämin magneettivuon tiheys", "f": r"B = N\,\frac{\mu_0}{\ell}\,I", "pic": p_kaamin_b}]},
        {"label": [T("kohdistaa voiman, kun"), T("liike ei ole kentän"), T("suuntainen")], "boxes": [
            {"k": "concept", "n": "hiukkaseen kohdistuva magneettinen voima", "f": r"F_\text{M} = QvB_\perp", "pic": p_voima_hiukkaseen},
            {"k": "concept", "n": "johtimeen kohdistuva magneettinen voima", "f": r"F_\text{M} = I\ell B_\perp", "pic": p_voima_johtimeen}]},
        {"label": [T("kääntää kohtisuoraan"), T("liikkuvan hiukkasen"), T("ympyräradalle")], "boxes": [
            {"k": "concept", "n": "ympyräradan säde", "f": r"r = \frac{mv}{QB}", "pic": p_ympyrarata}]},
    ]},
    {"title": ["MAGNEETTIVUO"], "f": r"\Phi = BA", "branches": [
        {"label": [T("indusoi käämiin"), T("jännitteen, kun se muuttuu")], "boxes": [
            {"k": "law", "n": "käämiin indusoituva jännite", "f": r"e = -N\frac{\Delta\Phi}{\Delta t}", "pic": p_induktio}]},
        {"label": [T("muuttuu generaattorin"), T("pyörivässä käämissä")], "boxes": [
            {"k": "concept", "n": "vaihtojännitteen huippuarvo", "f": r"u_0 = NAB\cdot 2\pi f", "pic": p_generaattori},
            {"k": "concept", "n": "vaihtojännitteen tehollinen arvo", "f": r"U_\text{eff} = \frac{u_0}{\sqrt{2}}", "arrow": True, "pic": p_tehollinen}]},
        {"label": [T("kulkee muuntajan"), T("molempien käämien läpi")], "boxes": [
            {"k": "concept", "n": "muuntaja", "f": r"\frac{N_1}{N_2} = \frac{U_1}{U_2}", "pic": p_muuntaja},
            {"k": "concept", "n": "häviöteho", "f": r"P_\text{h} = \frac{RP^2}{U^2}", "arrow": True, "pic": p_johtohavio}]},
    ]},
    {"title": ["VALO"], "f": r"c = f\lambda", "branches": [
        {"label": [T("taittuu, kun se siirtyy"), T("aineesta toiseen")], "boxes": [
            {"k": "law", "n": "taittumislaki", "f": r"\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{n_2}{n_1}", "pic": p_taittuminen},
            {"k": "concept", "n": "rajakulma", "f": r"\sin\alpha_\text{r} = \frac{n_2}{n_1}", "arrow": True, "pic": p_kokonaisheijastus}]},
        {"label": [T("käyttäytyy aaltona")], "boxes": [
            {"k": "law", "n": "hilayhtälö", "f": r"d\sin\alpha = n\lambda", "pic": p_hila},
            {"k": "concept", "n": "Malusin laki", "f": r"I = I_0\cos^2\theta", "pic": p_polarisaatio}]},
    ]},
]
