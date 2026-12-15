"""Concept map of the unit fy9-magnetismi-valo, Magnetismi, induktio ja valo (draft, work queue 95.0; correction round
of the teacher 2026-12-15). `python3 render.py fy9-magnetismi-valo` draws and checks it.

Directions (right-hand rule), with x to the right, y up and z towards the reader:
    p_johtimen_b        current +z (the dot): the field circles counter-clockwise; at the point right of the wire it is +y (up).
    p_kaamin_b          the turns' front halves carry the current downwards (-y at z > 0), over the top towards the reader:
                        fingers along the current, thumb +x: the field inside points to the right.
    p_voima_hiukkaseen  Q > 0, v = +x, B = -z (crosses): v x B = (+x) x (-z) = +y, the force is up.
    p_voima_johtimeen   I = +x, B = -z: the same product, the force is up.
    p_ympyrarata        Q > 0 at the right end of the orbit, v = +y, B = -z: (+y) x (-z) = -x, the force is to the left,
                        towards the centre; the particle circles counter-clockwise.
    p_lenz              the N pole comes from the left: the magnet's field through the loop is +x and grows. The induced
                        field is -x: right hand, thumb along -x, and the fingers curl from +z over +y to -z. So the current
                        is +y (up) on the loop's near side (z > 0) and -y (down) on the far side. Seen from the magnet (the
                        eye at -x looks along +x, up is +y, so its right is x cross y = +z, the near side) the current runs
                        up on the right and down on the left: counter-clockwise, a north pole towards the coming north pole.
                        The loop is drawn as seen from the front and a little from the magnet's side, so its face towards
                        the magnet shows: the near half is the right arc (thick, unbroken, over the field arrows), the far
                        half the left arc (thin, dashed, under them), and the current runs counter-clockwise on the page too."""
from kasitekartta import *
from yhteiset_sahko import *

ARIA = ("Käsitekartta: magneettikenttä (suoran virtajohtimen ja pitkän käämin magneettivuon tiheys, hiukkaseen ja johtimeen "
        "kohdistuva magneettinen voima, ympyräradan säde), magneettivuo (jännite vuon muutosnopeudesta, vaihtojännitteen "
        "huippuarvo ja tehollisarvo, Lenzin laki, muuntaja, siirtojohdon häviöteho) ja valo (aaltoliikkeen perusyhtälö ja "
        "taitekerroin, taittumislaki, rajakulma, hilayhtälö, valon polarisaatio).")

POIKKEAMAT = {
    r"F_\text{M} = |Q|vB_\perp": "opettaja 2026-12-15: voiman suuruudessa varauksen itseisarvo; jaksossa ja MAFY:ssa F_M = QvB_⊥",
    r"r = \frac{mv}{|Q|B}": "opettaja 2026-12-15: säteessä varauksen itseisarvo; jaksossa r = mv/(QB)",
    r"\Phi = BA\cos\theta": "opettaja 2026-12-15: vuo yleisessä muodossa, kulma pinnan normaalista; jaksossa vain erikoistapaus Φ = BA (kenttä kohtisuorassa pintaa vastaan)",
    r"P_\text{h} = RI^2": "jaksossa P = RI² tasavirran jaksossa ja täällä ketjun osana; rivi näyttää, mistä häviöteho tulee (yhteys tasavirtakarttaan)",
    r"P_\text{h} = \frac{RP^2}{U^2}": "jaksossa ketjuna P_h = R(P/U)² = RP²/U²; tässä ketjun viimeinen muoto",
}

CORE = "#adb5bd"                     # the iron core of the transformer


def crosses(f, skip=(), rows=(6, 30, 54), b=(73, 18.5)):
    """The magnetic field into the page: the same grid of crosses in the pictures of the magnetic force, so that the
    cases can be laid side by side (teacher 2026-12-15, 13.03 and 13.04). skip: grid places something else covers."""
    for x in (10, 28, 46, 64, 82):
        for y in rows:
            if (x, y) not in skip:
                for s in (1, -1): f.line(x - 2.6, y - 2.6 * s, x + 2.6, y + 2.6 * s, MUTED, 1.5, cap="round")
    t(f, b[0], b[1], r"\overline{B}")


def p_johtimen_b(f):                 # the field lines round a straight wire whose current comes towards the reader
    cx, cy, r1, r2 = 38, 31, 15, 25
    for r in (r1, r2): f.circle(cx, cy, r, "none", MUTED, 1.5)
    head(f, cx - 3, cy - r1, 180, MUTED, 1.5); head(f, cx - r2, cy + 3, 270, MUTED, 1.5)      # counter-clockwise
    f.circle(cx, cy, 4.5, WHITE, INK, 1.8); f.circle(cx, cy, 1.5, INK)                        # the dot: towards the reader
    t(f, 28, 31, "I")
    f.line(cx + 4.5, cy, cx + r2, cy, INK, 1.1, "2.5 2"); t(f, 56.5, 38, "r")                 # from the wire's centre to the point
    vel(f, cx + r2, cy, cx + r2, 12, INK); f.circle(cx + r2, cy, 1.9, INK)                    # the field at that point: the tangent, up
    t(f, 72, 17, r"\overline{B}")


def p_kaamin_b(f):                   # a long coil: the current runs down the front of every turn, the field inside points right
    x0, turns, p, R, e, cy = 21, 5, 10, 11, 3.2, 28    # five turns with a wide pitch: the picture is read at phone size
    def half(i, a0, a1, k=24):       # the turn i from the angle a0 to a1 (0 = the top, pi = the bottom, front half first)
        return [(x0 + p * (i + a / (2 * math.pi)) + e * math.sin(a), cy - R * math.cos(a))
                for a in (a0 + (a1 - a0) * j / k for j in range(k + 1))]
    for i in range(turns): curve(f, half(i, math.pi, 2 * math.pi), COPPER, 1.1)               # the far halves: thinner
    f.line(6, cy, 20, cy, INK, 1.2, "3 2.5"); vel(f, 20, cy, 88, cy, INK); t(f, 82, 18, r"\overline{B}")
    for i in range(turns): curve(f, half(i, 0, math.pi), COPPER, 2.3)                         # the near halves
    xe = x0 + p * turns
    f.line(x0, cy - R, x0, 5, COPPER, 2.3, cap="round"); f.line(xe, cy - R, xe, 5, COPPER, 2.3, cap="round")      # the free ends
    for i in (1, 3):                 # the current on the near side of two turns: downwards, along the wire
        (xa, ya), (xb, yb) = half(i, 0.80 * math.pi, 0.86 * math.pi, 1)
        head(f, xb, yb, math.degrees(math.atan2(ya - yb, xb - xa)), INK, 1.8, 6.5)      # under the axis, clear of it
    head(f, x0, 14, 270, INK, 1.7, 6); head(f, xe, 7.5, 90, INK, 1.7, 6)                      # in at the left end, out at the right
    t(f, 13, 9, "I"); t(f, 46, 9, "N")
    dim_h(f, x0, xe, 44.5, r"\ell", 6.3)


def p_voima_hiukkaseen(f):           # a positive particle moving to the right in a field into the page: the force is up
    crosses(f)
    charge(f, 19, 41, 1, 6)
    vel(f, 25, 41, 60, 41); t(f, 65, 41, r"\overline{v}", VELOCITY)
    force(f, 19, 35, 19, 12); t(f, 23, 18.5, r"\overline{F}_\text{M}", FORCE, "start")


def p_voima_johtimeen(f):            # a wire whose current runs to the right in the same field: the force is up
    crosses(f)
    f.rect(8, 35, 76, 12, "#e9ecef", METAL_EDGE, 1.6, 2)
    vel(f, 15, 41, 52, 41, INK); t(f, 60, 41, "I")
    force(f, 37, 35, 37, 12); t(f, 41, 18.5, r"\overline{F}_\text{M}", FORCE, "start")


def p_ympyrarata(f):                 # the force turns the particle onto a circle: at the right end v is up, the force towards the centre
    cx, cy, r = 37, 34, 21           # a taller frame (92 x 68), so that the labels fit inside the orbit
    crosses(f, skip={(46, 34), (64, 34)}, rows=(6, 34, 62), b=(74, 48))      # B in the lower right, apart from v
    f.circle(cx, cy, r, "none", VELOCITY, 1.5)
    f.circle(cx, cy, 1.4, INK); f.line(cx, cy, cx + r * math.sqrt(.5), cy + r * math.sqrt(.5), INK, 1.2, "2.5 2"); t(f, 40, 46.5, "r")
    charge(f, cx + r, cy, 1, 5.5)
    vel(f, cx + r, cy - 5.5, cx + r, 10); t(f, 64, 22, r"\overline{v}", VELOCITY)
    force(f, cx + r - 5.5, cy, cx + 2.5, cy); t(f, 40, 22.5, r"\overline{F}_\text{M}", FORCE)


def p_induktio(f):                   # the flux as a function of time: the slope of the line is the rate of change
    axes(f, "t", r"\Phi")
    L = lambda x: 42 - 0.5 * (x - 20)                  # the line
    curve(f, [(20, L(20)), (76, L(76))], INK, 2)
    xa, xb = 34, 54                                    # the triangle: both corners on the line
    f.line(xa, L(xa), xb, L(xa), MUTED, 1.4, "3 2.5"); f.line(xb, L(xa), xb, L(xb), MUTED, 1.4, "3 2.5")
    for x in (xa, xb): f.circle(x, L(x), 1.9, INK)
    t(f, (xa + xb) / 2, L(xa) + 7.5, r"\Delta t"); t(f, xb + 3, (L(xa) + L(xb)) / 2 + 1, r"\Delta\Phi", INK, "start")


def p_generaattori(f):               # the generator from the side: the field is horizontal, the axis points at the reader
    cx, cy, th = 46, 30, 50                            # th: the angle between the coil's normal and the field
    for y in (5, 30, 55): vel(f, 5, y, 87, y, MUTED, 1.2)
    t(f, 81, 17.5, r"\overline{B}")
    ux, uy = unit(th + 90)                             # along the coil's plane
    f.line(cx - 14 * ux, cy - 14 * uy, cx + 14 * ux, cy + 14 * uy, COPPER, 4.5, cap="round")
    nx, ny = unit(th)
    vel(f, cx, cy, cx + 23 * nx, cy + 23 * ny, INK); t(f, 47.5, 12.5, r"\overline{n}")
    angle_arc(f, cx, cy, 13, 0, th); t(f, 65.5, 22, r"\theta")
    f.circle(cx, cy, 2.2, WHITE, INK, 1.4)             # the axis of rotation
    turn(f, cx, cy, 21, 152, 212, VELOCITY, 1.6); t(f, 19, 40, "f", VELOCITY)
    sx, sy = cx - 8 * ux, cy - 8 * uy                  # a point on the coil: N turns, the area A
    f.line(60, 42.5, sx, sy, INK, 0.9); f.circle(sx, sy, 1.3, INK); t(f, 61.5, 45.5, "N, A", INK, "start", 12)


def p_tehollinen(f):                 # one period of a sinusoidal voltage: the effective value is u_0 / sqrt(2) above zero
    x0, y0, A, T_ = 22, 31, 18, 54
    vel(f, x0, y0, 89, y0, INK, 1.4); vel(f, x0, 56, x0, 4, INK, 1.4)
    t(f, x0 + 5, 7, "u", INK, "start", 12); t(f, 86, 39.5, "t", INK, "middle", 12)
    ye = y0 - A / math.sqrt(2)
    f.line(x0, y0 - A, x0 + T_ / 4, y0 - A, MUTED, 1.2, "3 2.5"); t(f, x0 - 4.5, y0 - A - 1, "u_0", INK, "end", 12)
    f.line(x0, ye, 66, ye, INK, 1.3, "3 2.5"); t(f, 68, ye, r"U_\text{eff}", INK, "start", 12)
    smooth(f, lambda x: y0 - A * math.sin(2 * math.pi * (x - x0) / T_), x0, x0 + T_, INK, 2)


def p_lenz(f):                       # a north pole comes towards a loop: the induced current's own field points against it
    cy = 35                          # a wider frame (120 x 70): the box has no formula, and the labels need room at phone size
    group(f, 44, cy + 6.5, 180); magnet(f, 0, 0, 38, 13); end(f)                              # N (red) on the right
    t(f, 15.5, cy, "S"); t(f, 34.5, cy, "N")
    vel(f, 12, 19.5, 38, 19.5); t(f, 25, 10.5, r"\overline{v}", VELOCITY)
    ex, rx, ry = 82, 12, 25          # the loop, seen from the front and a little from the magnet's side: its near half is the right arc
    arc = lambda a0, a1: [(ex + rx * math.sin(math.radians(a)), cy - ry * math.cos(math.radians(a))) for a in range(a0, a1 + 1, 6)]
    curve(f, arc(180, 360), COPPER, 1.2, dash="3 2.5")                                        # the far half: thin and dashed, behind the field arrows
    head(f, ex - rx, cy + 3, 270, INK, 1.3, 5)                                                # the current on the far half: down
    vel(f, 52, 25, 116, 25, INK); t(f, 109, 14, r"\overline{B}")                              # the magnet's field through the loop
    vel(f, 116, 45, 52, 45, COPPER, 1.8); t(f, 106, 58.5, r"\overline{B}_\text{ind}", COPPER)  # the induced field: against the growth
    curve(f, arc(0, 180), COPPER, 2.8)                                                        # the near half: thick and unbroken, in front of the arrows
    head(f, ex + rx, cy - 3.5, 90, INK, 1.8, 6.5); t(f, ex + rx + 8, cy, "I")                 # the current on the near half: up


def p_muuntaja(f):                   # two coils round the legs of one iron core, different numbers of turns
    n1, p1, d1, n2, p2, d2 = 3, 8, 1.6, 6, 3.4, 1.2    # turns, their pitch and half of their rise across the leg: primary, secondary
    y1 = [22 + p1 * i for i in range(n1)]; y2 = [21.5 + p2 * i for i in range(n2)]            # the middle of each turn's near half
    up1, low1, up2, low2 = y1[0] + d1, y1[-1] + p1 + d1, y2[0] - d2, y2[-1] + p2 - d2         # the leads: where the windings begin and end
    f.line(12, low1, 30, low1, COPPER, 2); f.line(62, low2, 80, low2, COPPER, 1.5)            # the lower ends come from behind the core
    f.path("M30,8 H62 Q64,8 64,10 V50 Q64,52 62,52 H30 Q28,52 28,50 V10 Q28,8 30,8 Z M38,18 V42 H54 V18 Z", CORE, INK, 1.4, 'fill-rule="evenodd"')
    f.path("M33,15 Q33,13 35,13 H57 Q59,13 59,15 V45 Q59,47 57,47 H35 Q33,47 33,45 Z", "none", INK, 1.1, 'stroke-dasharray="2.5 2"')
    head(f, 48.5, 13, 0, INK, 1.2, 4); t(f, 46, 30, r"\Phi")                                  # the flux in the core
    for y in y1: f.line(26.2, y + d1, 39.8, y - d1, COPPER, 2.4, cap="round")                 # N_1: three turns over the leg
    for y in y2: f.line(52.2, y + d2, 65.8, y - d2, COPPER, 1.5, cap="round")                 # N_2: six turns
    f.line(12, up1, 26.2, up1, COPPER, 2); f.line(65.8, up2, 80, up2, COPPER, 1.5)            # the upper ends
    for x, y in ((10, up1), (10, low1), (82, up2), (82, low2)): f.circle(x, y, 2, WHITE, INK, 1.4)               # the free ends
    t(f, 13, (up1 + low1) / 2, "U_1", INK, "middle", 12); t(f, 79, (up2 + low2) / 2, "U_2", INK, "middle", 12)   # each midway between its leads
    t(f, 14, 10, "N_1", INK, "middle", 12); t(f, 78, 10, "N_2", INK, "middle", 12)


def p_aalto(f):                      # light from vacuum into a medium: the same frequency, a smaller speed, a shorter wavelength
    xb, cy, A, lam, n_ = 46, 29, 6.5, 18, 1.5
    f.rect(xb, 3, 42, 54, WATER_LIGHT, None, 0)
    wave(f, 4, xb, cy, A, lam, -1 / 3, LIGHT, 2); wave(f, xb, 88, cy, A, lam / n_, 0, LIGHT, 2)
    f.line(xb, 3, xb, 57, INK, 1.4)
    dim_h(f, 14.5, 14.5 + lam, 16, r"\lambda", -7.5); dim_h(f, 61, 61 + lam / n_, 16, r"\lambda / n", -7.5)
    vel(f, 9, 45, 33, 45); t(f, 38.5, 45, "c", VELOCITY)
    vel(f, 51, 45, 51 + 24 / n_, 45); t(f, 72, 45, "v", VELOCITY)


def p_taittuminen(f):                # from air (n_1 = 1,00) into water (n_2 = 1,33): 60 degrees becomes 40,6 degrees
    px, py, a1 = 46, 28, 60
    a2 = math.degrees(math.asin(math.sin(math.radians(a1)) * 1.00 / 1.33))
    f.rect(4, py, 84, 29, WATER_LIGHT, None, 0); f.line(4, py, 88, py, INK, 1.6)
    f.line(px, 3, px, 57, MUTED, 1.2, "3 2.5")                                                # the normal
    ux, uy = unit(90 + a1); wx, wy = unit(270 + a2)
    f.line(px + 40 * ux, py + 40 * uy, px, py, LIGHT, 2, cap="round"); head(f, px + 17 * ux, py + 17 * uy, 270 + a1, LIGHT, 2, 6)
    vel(f, px, py, px + 35 * wx, py + 35 * wy, LIGHT, 2)
    angle_arc(f, px, py, 11, 90, 90 + a1); t(f, 35, 9.5, r"\alpha_1")                        # between the ray and the normal
    angle_arc(f, px, py, 13, 270, 270 + a2); t(f, 55.3, 50.5, r"\alpha_2")
    t(f, 80, 17, "n_1"); t(f, 80, 43, "n_2")


def p_rajakulma(f):                  # from water (n_1 = 1,33) towards air (n_2 = 1,00) at the critical angle 48,8 degrees
    px, py = 46, 26
    ar = math.degrees(math.asin(1.00 / 1.33))
    f.rect(4, py, 84, 31, WATER_LIGHT, None, 0); f.line(4, py, 88, py, INK, 1.6)
    f.line(px, 3, px, 57, MUTED, 1.2, "3 2.5")
    ux, uy = unit(270 - ar)
    f.line(px + 38 * ux, py + 38 * uy, px, py, LIGHT, 2, cap="round"); head(f, px + 15 * ux, py + 15 * uy, 90 - ar, LIGHT, 2, 6)
    vel(f, px, py - 1.5, 86, py - 1.5, LIGHT, 2)                                              # the refracted ray: along the surface, just over it in the rarer medium
    angle_arc(f, px, py, 13, 270 - ar, 270); t(f, 38.5, 45, r"\alpha_\text{r}")
    t(f, 78, 44, "n_1"); t(f, 78, 14, "n_2")


def p_hila(f):                       # a grating: the incoming ray, the zeroth order and the first order
    gx, ys, a = 30, (12, 24, 36, 48), 24
    for y0, y1 in ((2, 10), (14, 22), (26, 34), (38, 46), (50, 58)): f.line(gx, y0, gx, y1, INK, 4)
    dim_v(f, 19, ys[0], ys[1], "d", -1)                                                       # between the centres of two slits
    vel(f, 4, ys[2], 25, ys[2], LIGHT, 2)
    ux, uy = unit(a)
    vel(f, gx + 2.5, ys[2], 87, ys[2], LIGHT, 2); vel(f, gx + 2.5, ys[2], gx + 2.5 + 52 * ux, ys[2] + 52 * uy, LIGHT, 2)
    angle_arc(f, gx + 2.5, ys[2], 30, 0, a); t(f, 68.5, 28.5, r"\alpha")


def p_polarisaatio(f):               # crossed polarisers: unpolarised light, one direction of vibration after the first, none after the second
    y = 30                           # a wider frame (120 x 60): the box has no formula
    def kalvo(x, deg):               # a polarising sheet seen at a slant, its lines along the direction it lets through
        f.add(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="19" fill="{COLD_LIGHT}" stroke="{INK}" stroke-width="1.4"/>')
        for k in (-1, 0, 1):
            h = 19 * math.sqrt(1 - (k * 3.3 / 7) ** 2) - 3; w = 7 * math.sqrt(1 - (k * 8 / 19) ** 2) - 2
            if deg == 90: f.line(x + k * 3.3, y - h, x + k * 3.3, y + h, INK, 1)
            else: f.line(x - w, y + k * 8, x + w, y + k * 8, INK, 1)
    def nuoli(x, deg, L=11):         # a direction of vibration: a two-headed arrow across the ray
        ux, uy = unit(deg)
        f.line(x - L * ux, y - L * uy, x + L * ux, y + L * uy, INK, 1.3)
        head(f, x + L * ux, y + L * uy, deg, INK, 1.2, 3.4); head(f, x - L * ux, y - L * uy, deg + 180, INK, 1.2, 3.4)
    f.line(3, y, 31, y, LIGHT, 2); f.line(45, y, 73, y, LIGHT, 2)
    for deg in (90, 30, 150): nuoli(15, deg)                                                  # unpolarised: every direction
    kalvo(38, 90); nuoli(59, 90); kalvo(80, 0)
    f.line(88, y, 117, y, MUTED, 1.2, "3 2.5")                                                # nothing comes through


MAINS = [
    {"title": ["MAGNEETTIKENTTÄ"], "branches": [
        {"label": [T("syntyy sähkövirrasta;"), T("kentän suuruuden kertoo")], "boxes": [
            {"k": "concept", "n": "suoran virtajohtimen magneettivuon tiheys", "f": r"B = \frac{\mu_0}{2\pi r}\,I",
             "c": [r"r = \text{etäisyys pitkästä suorasta johtimesta}", T("oikea käsi: peukalo = virta, sormet = kenttä")], "pic": p_johtimen_b},
            {"k": "concept", "n": "pitkän käämin magneettivuon tiheys", "f": r"B = N\,\frac{\mu_0}{\ell}\,I",
             "c": [T("käämin sisällä, kaukana päistä"), T("oikea käsi: sormet = virta, peukalo = kenttä")], "pic": p_kaamin_b}]},
        {"label": [T("kohdistaa voiman liikkuvaan"), T("varaukseen ja virtajohtimeen: lasketaan")], "boxes": [
            {"k": "concept", "n": "johtimeen kohdistuva magneettinen voima", "f": r"F_\text{M} = I\ell B_\perp",
             "c": [r"B_\perp = B\sin\alpha\text{ (}\alpha\text{: johdin tai }\overline{v}\text{ ja kenttä)}", r"\ell = \text{johtimen pituus kentässä}"],
             "pic": p_voima_johtimeen},
            {"k": "concept", "n": "hiukkaseen kohdistuva magneettinen voima", "f": r"F_\text{M} = |Q|vB_\perp",
             "c": [r"\text{voima }{\perp}\,\overline{v}\text{ ja }{\perp}\,\overline{B}\text{: oikean käden sääntö}", r"\text{negatiivinen }Q\text{: voiman suunta vastakkainen}"],
             "pic": p_voima_hiukkaseen},
            {"k": "concept", "n": "ympyräradan säde", "f": r"r = \frac{mv}{|Q|B}", "arrow": True,
             "c": [r"\text{kun }\overline{v} \perp \overline{B}\text{: voima kääntää suuntaa,}", T("vauhti ei muutu (normaalikiihtyvyys)")],
             "see": "fy9-ympyraliike", "pic": p_ympyrarata, "frame": (92, 68)}]},
    ]},
    {"title": ["MAGNEETTIVUO"], "f": r"\Phi = BA\cos\theta", "branches": [
        {"label": [T("muuttuu, jolloin käämiin"), T("indusoituu jännite: lasketaan")], "boxes": [
            {"k": "law", "n": "jännite vuon muutosnopeudesta", "f": r"e = -N\frac{\Delta\Phi}{\Delta t}",
             "c": [r"\text{aikavälin }\Delta t\text{ keskimääräinen induktiojännite}", T("kuvan suora: hetkellinen jännite on vakio")], "pic": p_induktio},
            {"k": "concept", "n": "vaihtojännitteen huippuarvo", "f": r"u_0 = NAB\cdot 2\pi f", "arrow": True,
             "c": [r"\theta = \text{normaalin }\overline{n}\text{ ja kentän }\overline{B}\text{ välinen kulma}",
                   r"\text{huippu, kun }\overline{n} \perp \overline{B}\text{: vuo käy nollassa}"], "pic": p_generaattori},
            {"k": "concept", "n": "vaihtojännitteen tehollisarvo", "f": r"U_\text{eff} = \frac{u_0}{\sqrt{2}}", "arrow": True,
             "c": [T("sinimuotoisen jännitteen tehollisarvo"), r"\text{verkkojännitteen }230\,\text{V on tehollisarvo}"], "pic": p_tehollinen}]},
        {"label": [T("muuttuu: induktiovirran"), T("suunnan kertoo")], "boxes": [
            {"k": "law", "n": "Lenzin laki",
             "c": [T("magneetti lähestyy: vuo silmukassa kasvaa,"), T("induktiovirran kenttä vastustaa muutosta")], "pic": p_lenz, "frame": (120, 70)}]},
        {"label": [T("kulkee rautasydämessä kahden"), T("käämin läpi: laite on")], "boxes": [
            {"k": "concept", "n": "muuntaja", "f": r"\frac{N_1}{N_2} = \frac{U_1}{U_2} \approx \frac{I_2}{I_1}",
             "c": [T("toimii vain vaihtojännitteellä (vuo muuttuu)"), T("virtojen suhde: häviötön muuntaja")], "pic": p_muuntaja}]},
        {"label": [T("muuttuu muuntajassa: siirtojännite nousee,"), T("ja samalla siirtoteholla pienenevät virta ja")], "boxes": [
            {"k": "concept", "n": "siirtojohdon häviöteho", "f": [r"P_\text{h} = RI^2", r"P_\text{h} = \frac{RP^2}{U^2}"],
             "c": [r"\text{sama siirtoteho }P = UI\text{: suuri }U\text{, pieni }I", r"U = \text{siirtojännite, ei johdon jännitehäviö}"],
             "see": "fy9-tasavirta", "pic": heating_resistor}]},
    ]},
    {"title": ["VALO"], "branches": [
        {"label": [T("on sähkömagneettinen aalto,"), T("jolle pätee")], "boxes": [
            {"k": "law", "n": "aaltoliikkeen perusyhtälö", "f": [r"c = f\lambda", r"n = \frac{c}{v}"],
             "c": [r"c\text{ tyhjiössä, }v\text{ aineessa (taitekerroin }n\text{)}", T("aineessa taajuus säilyy, aallonpituus lyhenee")],
             "see": "fy9-aallot", "pic": p_aalto}]},
        {"label": [T("taittuu rajapinnassa, koska"), T("sen nopeus muuttuu: pätee")], "boxes": [
            {"k": "law", "n": "taittumislaki", "f": r"\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{v_1}{v_2} = \frac{n_2}{n_1}",
             "c": [T("kulmat mitataan pinnan normaalista"), r"\text{suurempi }n\text{: säde lähempänä normaalia}"], "pic": p_taittuminen}]},
        {"label": [T("kokonaisheijastuu, kun"), T("tulokulma on suurempi kuin")], "boxes": [
            {"k": "concept", "n": "rajakulma", "f": r"\sin\alpha_\text{r} = \frac{n_2}{n_1}",
             "c": [r"\text{vain kun }n_1 > n_2\text{ (tiheämmästä harvempaan)}", r"\text{rajakulmalla taitekulma on }90^\circ"], "pic": p_rajakulma}]},
        {"label": [T("interferoi: eri raoista tulevat valoaallot"), T("muodostavat hilamaksimit; suunnat kertoo")], "boxes": [
            {"k": "concept", "n": "hilayhtälö", "f": r"d\sin\alpha = n\lambda",
             "c": [r"\text{kohtisuora valo; maksimit }n = 0, 1, 2, \ldots", r"d = \text{vierekkäisten rakojen väli (hilavakio)}"], "pic": p_hila}]},
        {"label": [T("on poikittaista aaltoliikettä"), T("ja voi siksi polarisoitua: ilmiö on")], "boxes": [
            {"k": "concept", "n": "valon polarisaatio",
             "c": [T("polarisaattori läpäisee yhden värähtelysuunnan"), T("valo polarisoituu myös heijastuessaan eristeestä")],
             "pic": p_polarisaatio, "frame": (120, 60)}]},
    ]},
]
