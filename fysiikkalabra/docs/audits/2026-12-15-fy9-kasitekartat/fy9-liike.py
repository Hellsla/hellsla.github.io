"""Concept map of the unit fy9-liike, Liike kuvaajina (work queue 95.0; the teacher's correction round of 2026-12-15).
`python3 render.py fy9-liike` draws and checks it.

One motion runs through the graphs of constant acceleration (06.04, 06.05, 06.08, 06.09, 06.10 and the (t, a) picture):
the velocity line starts at V0 and rises AK per unit of time, the position curve is its integral and the acceleration
line its slope, so the same slope, the same start and the same areas are drawn everywhere. Position curves are dark,
velocity curves blue, the acceleration line green; a force is never drawn here."""
from kasitekartta import *
from yhteiset_mittaus import tangentti, ala

V0, AK = 16.0, 0.3                   # the example motion in picture units: the velocity at the start and its rise per unit of time
XT = 20                              # the time axis starts here in the pictures that name a starting value left of the axis
PC = 0.02                            # the scale of the position curve: picture units of position per (velocity unit x time unit)

v_at = lambda X, y0=50: y0 - V0 - AK * (X - XT)                                    # the velocity line of the motion
x_at = lambda s, Y0=42: Y0 - PC * (V0 * s + AK / 2 * s * s)                        # its position curve, s = the time from the start

GHOST_FILL, GHOST_LINE = "#f7edd6", "#a39a85"            # an earlier position of the same body: pale but opaque


def _haamuauto(f, x, yb, w=30):
    """The car of kasitekartta.car as a pale silhouette: the same body at an earlier instant (no transparency)."""
    s = w / 38
    f.add(f'<g transform="translate({x:.2f},{yb:.2f}) scale({s:.3f})" stroke-linecap="round" stroke-linejoin="round">')
    f.path("M2,-5 V-11 Q2,-14 6,-14 H9 L14,-21 Q15,-22.5 17,-22.5 H25 Q27,-22.5 28.5,-21 L33,-14 Q37,-13.5 37,-10 V-5 Z", GHOST_FILL, GHOST_LINE, 1.4)
    f.path("M12,-14 L15.5,-20 H19.5 V-14 Z M21.5,-14 V-20 H25.5 L29.5,-14 Z", GHOST_FILL, GHOST_LINE, 1)
    for cx in (10, 29): f.circle(cx, -4.5, 4.5, GHOST_LINE); f.circle(cx, -4.5, 1.8, GHOST_FILL)
    f.add("</g>")


def _keski(x, w): return x + 19.5 * w / 38               # the middle of the wheelbase of a car whose left end is at x


KN_FRAME = (92, 64)
def p_keskinopeus(f):                # 06.01: the same car at t1 and at t2; the displacement between the two places of one point of it
    yb, w, xa, xb = 38, 30, 8, 54; ma, mb = _keski(xa, w), _keski(xb, w)
    floor(f, yb); _haamuauto(f, xa, yb, w); car(f, xb, yb, 1, COLD_LIGHT, w)
    for m in (ma, mb): f.line(m, yb + 1.5, m, 50, MUTED, 1, "2 2")
    dim_h(f, ma, mb, 46.5, r"\Delta x", 8.5)
    t(f, ma, 12, "t_1", INK, "middle", 12); t(f, mb, 12, "t_2", INK, "middle", 12)
    vel(f, 36, 24, 55, 24); t(f, 45.5, 13.5, r"\overline{v}_\text{k}", VELOCITY, "middle", 12)


def p_tasainen(f):                   # 06.02: (t, x), a rising straight line that starts at x0
    axes(f, "t", "x", x0=XT); f.line(XT, 38, 82, 14, INK, 2, cap="round")
    t(f, 11, 38, "x_0", INK, "middle", 12)


KK_FRAME = (112, 66)
def p_keskikiihtyvyys(f):            # 06.03: the same car at t1 and at t2 (as 06.01); both velocities in one scale, the interval between the two instants
    yb, w, xa, xb = 56, 26, 6, 62; ma, mb = _keski(xa, w), _keski(xb, w); v1, v2 = 12, 28; yv, yt = 34, 8.5; mid = (ma + mb) / 2
    floor(f, yb, x0=4, x1=108); _haamuauto(f, xa, yb, w); car(f, xb, yb, 1, COLD_LIGHT, w)
    vel(f, ma, yv, ma + v1, yv); t(f, ma + v1 / 2, yv - 9.5, r"\overline{v}_1", VELOCITY, "middle", 12)
    vel(f, mb, yv, mb + v2, yv); t(f, mb + v2 / 2, yv - 9.5, r"\overline{v}_2", VELOCITY, "middle", 12)
    t(f, ma, yt, "t_1", INK, "middle", 12); t(f, mb, yt, "t_2", INK, "middle", 12); t(f, mid, yt, r"\Delta t", INK, "middle", 12)
    for x1, x2 in ((mid - 9, ma + 7), (mid + 9, mb - 7)): vel(f, x1, yt, x2, yt, INK, 1.1)       # the interval reaches from the one instant to the other (heads, so that the lines are not read as minus signs)
    acc(f, 38, 49, 55, 49); t(f, 46.5, 35.5, r"\overline{a}_\text{k}", ACCEL, "middle", 12)      # the label stands clear above its arrow


def p_nopeus(f):                     # 06.04: (t, v), a rising straight line that starts at v0
    axes(f, "t", "v", x0=XT); f.line(XT, v_at(XT), 80, v_at(80), VELOCITY, 1.9, cap="round")
    t(f, 11, v_at(XT), "v_0", INK, "middle", 12)


def p_paikka(f):                     # 06.05: (t, x) of the same motion: a parabola whose slope is clearly positive at the start
    axes(f, "t", "x", x0=XT); smooth(f, lambda X: x_at(X - XT), XT, 80, INK, 2)
    t(f, 11, x_at(0), "x_0", INK, "middle", 12)


def _lsq2(pts):
    """The least-squares parabola y = A x^2 + B x + C through pts (the normal equations, solved by elimination)."""
    S = lambda p, q=0: sum(x ** p * y ** q for x, y in pts)
    M = [[S(4), S(3), S(2), S(2, 1)], [S(3), S(2), S(1), S(1, 1)], [S(2), S(1), len(pts), S(0, 1)]]
    for i in range(3):
        M[i] = [v / M[i][i] for v in M[i]]
        for j in range(3):
            if j != i: M[j] = [a - M[j][i] * b for a, b in zip(M[j], M[i])]
    return M[0][3], M[1][3], M[2][3]


def p_sovite(f):                     # 06.10: measured points of the same motion and the parabola fitted to exactly these points
    axes(f, "t", "x")
    pts = [(12 + s, x_at(s, 44) + d) for s, d in ((8, 2.6), (18, -3), (28, 3), (38, -2.6), (48, 3), (58, -2.8))]
    A, B, C = _lsq2(pts)
    smooth(f, lambda X: A * X * X + B * X + C, 12, 74, INK, 2)
    for x, y in pts: f.circle(x, y, 2.6, INK, WHITE, 1)


def p_kohtaaminen(f):                # 06.06: two bodies in one coordinate system: their (t, x) lines cross where they meet
    axes(f, "t", "x")
    ka, kb, ya, yb = -0.56, 0.36, 42, 18                 # A moves forward from behind, B comes towards it
    xc = 12 + (ya - yb) / (kb - ka); yc = ya + ka * (xc - 12)
    f.line(12, yc, xc, yc, MUTED, 1, "2 2"); f.line(xc, yc, xc, 50, MUTED, 1, "2 2")
    xe = 56                                              # the lines end early enough to leave their names well clear of the axis name t
    f.line(12, ya, xe, ya + ka * (xe - 12), INK, 1.9, cap="round"); f.line(12, yb, xe, yb + kb * (xe - 12), INK, 1.9, "5 3")
    f.circle(xc, yc, 2.8, WHITE, INK, 1.5)
    t(f, xe + 3, ya + ka * (xe - 12), r"x_\text{A}", INK, "start", 12); t(f, xe + 3, yb + kb * (xe - 12), r"x_\text{B}", INK, "start", 12)


def p_hetkellinen(f): tangentti(f)   # 06.07 (shared with 01.11)


def p_kiihtyvyys(f):                 # 06.08: the velocity line of 06.04 and a slope triangle whose corners are on the line
    axes(f, "t", "v", x0=XT); xa, xb = 28, 60; ya, yb = v_at(xa), v_at(xb)
    curve(f, [(xa, ya), (xb, ya), (xb, yb)], INK, 1.2, dash="3 2")
    f.line(XT, v_at(XT), 80, v_at(80), VELOCITY, 1.9, cap="round")
    t(f, (xa + xb) / 2, ya + 6.5, r"\Delta t", INK, "middle", 12); t(f, xb + 3, (ya + yb) / 2 + 1.5, r"\Delta v", INK, "start", 12)


def p_muutos(f):                     # new: (t, a) of the same motion: the area under the constant acceleration is the change of velocity
    y0, xe = 42, 74; ya = y0 - 18
    f.rect(XT, ya, xe - XT, y0 - ya, COLD_LIGHT)
    f.line(xe, ya, xe, y0, INK, 1.2, "3 2")              # the limit ends at the axis, clear of the instant's name
    f.line(XT, ya, xe + 7, ya, ACCEL, 1.9, cap="round")
    axes(f, "t", "a", XT, y0)
    t(f, xe, y0 + 9.5, "t", INK, "middle", 12); t(f, (XT + xe) / 2, (ya + y0) / 2, r"\Delta v")


def p_siirtyma(f):                   # 06.09: the trapezium under the velocity line of 06.04 (shared with 01.12)
    ala(f, V0, AK, 68, r"\Delta x", "t", "v_0", "v")


MATKA_FRAME = (104, 68)
def p_matka(f):                      # new (06.09's separate version): the velocity changes sign; A1 and A2 are the sizes of the two areas
    x0, y0, k, ys, xe = XT, 34, 0.6, 10, 94; xc = x0 + (y0 - ys) / k; ye = ys + k * (xe - x0)
    f.path(f"M{x0},{y0} L{x0},{ys} L{xc:.2f},{y0} Z", COLD_LIGHT); f.path(f"M{xc:.2f},{y0} L{xe},{y0} L{xe},{ye:.2f} Z", COLD_LIGHT)
    f.line(xe, y0, xe, ye, INK, 1.2, "3 2")
    f.line(x0, y0, x0, 60, INK, 1.4, cap="round"); vel(f, x0, y0, 100, y0, INK, 1.4); vel(f, x0, y0, x0, 5, INK, 1.4)
    f.line(x0, ys, xe, ye, VELOCITY, 1.9, cap="round")
    t(f, 98, y0 - 10, "t", INK, "end", 12); t(f, x0 - 8.5, 11, "v", INK, "middle", 12)
    t(f, x0 + 9, y0 - 7.5, "A_1", INK, "middle", 12); t(f, xe - 8.5, y0 + 6.5, "A_2", INK, "middle", 12)


MAINS = [
    {"title": ["LIIKKEEN", "SUUREET"], "branches": [
        {"label": [T("kuvaavat aikaväliä,"), T("kun lasketaan")], "boxes": [
            {"k": "concept", "n": "keskinopeus", "f": r"\overline{v}_\text{k} = \frac{\Delta\overline{x}}{\Delta t}",
             "c": [T("määritelmä: pätee myös,"), T("kun nopeus muuttuu")], "pic": p_keskinopeus, "frame": KN_FRAME},
            {"k": "concept", "n": "keskikiihtyvyys", "f": r"\overline{a}_\text{k} = \frac{\Delta\overline{v}}{\Delta t}",
             "c": [T("määritelmä: pätee myös,"), T("kun kiihtyvyys muuttuu")], "pic": p_keskikiihtyvyys, "frame": KK_FRAME}]},
        {"label": [T("erottavat paikan muutoksen ja"), T("reitin pituuden; pari on")], "boxes": [
            {"k": "concept", "n": "siirtymä ja matka", "f": [r"\Delta x = A_1 - A_2", r"s = A_1 + A_2"],
             "c": [r"A_1\text{, }A_2\text{: alojen suuruudet; akselin alapuolinen}", T("vähennetään siirtymässä, lisätään matkassa")], "pic": p_matka, "frame": MATKA_FRAME}]},
    ]},
    {"title": ["LIIKKEEN", "MALLI"], "branches": [
        {"label": [T("on yksinkertaisimmillaan")], "boxes": [
            {"k": "concept", "n": "tasainen liike", "f": r"x = x_0 + v\,t",
             "c": [T("vain kun nopeus on vakio:"), r"(t, x)\text{-kuvaaja on suora}"], "pic": p_tasainen}]},
        {"label": [T("on tasaisesti kiihtyvässä liikkeessä"), T("yhtälöpari, jonka toinen yhtälö on")], "boxes": [
            {"k": "concept", "n": "nopeus vakiokiihtyvyydellä", "f": r"v = v_0 + a\,t",
             "c": [r"(t, v)\text{-kuvaaja on suora}"], "pic": p_nopeus},
            {"k": "concept", "n": "paikka vakiokiihtyvyydellä", "f": r"x = x_0 + v_0\,t + \frac{1}{2}\,a\,t^2",
             "c": [r"(t, x)\text{-kuvaaja on paraabeli}"], "pic": p_paikka}]},
        {"label": [T("saa lukuarvonsa aineistosta,"), T("kun pisteisiin tehdään")], "boxes": [
            {"k": "concept", "n": "toisen asteen sovite", "f": [r"x = A\,t^2 + B\,t + C", r"a = 2A,\ \ v_0 = B,\ \ x_0 = C"],
             "c": [T("vertaa termi termiltä paikan yhtälöön;"), T("pätee, kun kiihtyvyys on vakio")], "pic": p_sovite}]},
        {"label": [T("kirjoitetaan kahdelle"), T("kappaleelle, kun ratkaistaan")], "boxes": [
            {"k": "concept", "n": "kohtaaminen", "f": r"x_\text{A}(t) = x_\text{B}(t)",
             "c": [T("sama koordinaatisto ja sama kello:"), r"(t, x)\text{-kuvaajien leikkauspiste}"], "pic": p_kohtaaminen}]},
    ]},
    {"title": ["LIIKKEEN", "KUVAAJAT"], "f": r"(t, x),\ \ (t, v),\ \ (t, a)", "branches": [
        {"label": [T("kertovat kulmakertoimellaan,"), T("mikä on")], "boxes": [
            {"k": "concept", "n": "hetkellinen nopeus", "f": r"v = \frac{\Delta x}{\Delta t}",
             "c": [r"(t, x)\text{-kuvaajan tangentin kulmakerroin;}", r"\Delta x\text{ ja }\Delta t\text{ luetaan tangentilta}"], "see": "fy9-mittaaminen", "pic": p_hetkellinen},
            {"k": "concept", "n": "kiihtyvyys", "f": r"a = \frac{\Delta v}{\Delta t}", "arrow": True,
             "c": [r"(t, v)\text{-kuvaajan kulmakerroin;}", T("suoralla sama joka kohdassa")], "pic": p_kiihtyvyys}]},
        {"label": [T("kertovat pinta-alallaan,"), T("mikä on")], "boxes": [
            {"k": "concept", "n": "nopeuden muutos", "f": r"\Delta v = a\,t",
             "c": [r"(t, a)\text{-kuvaajan ja aika-akselin}", T("välinen ala; tässä kiihtyvyys on vakio")], "pic": p_muutos},
            {"k": "concept", "n": "siirtymä", "f": r"\Delta x = \frac{v_0 + v}{2}\,t", "arrow": True,
             "c": [r"(t, v)\text{-kuvaajan ja aika-akselin välinen ala;}", T("kaava pätee, kun kiihtyvyys on vakio")], "see": "fy9-mittaaminen", "pic": p_siirtyma}]},
    ]},
]

POIKKEAMAT = {
    r"\Delta x = A_1 - A_2": "Opettaja 2026-12-15: siirtymän ja matkan ero kuvaajalla, jossa nopeus vaihtaa merkkiä. Jaksossa sanoin: akselin alapuolinen osa lasketaan negatiivisena.",
    r"s = A_1 + A_2": "Opettaja 2026-12-15: siirtymän ja matkan ero. Jaksossa sanoin (matka on reitin pituus, ei koskaan negatiivinen); matkan tunnus s on MAFY:n.",
    r"a = 2A,\ \ v_0 = B,\ \ x_0 = C": "Opettaja 2026-12-15: yhdistä sovite liikkeen yhtälöön. Jaksossa vain a = 2A.",
    r"(t, x),\ \ (t, v),\ \ (t, a)": "Ei kaava: jakson kolme kuvaajaa.",
    r"v = \frac{\Delta x}{\Delta t}": "Jaksossa sanoin (tangentin kulmakerroin k); sama merkintä kuin kartassa fy9-mittaaminen.",
    r"\Delta v = a\,t": "Jaksossa sanoin: pinta-ala on edellisen suureen muutos. Seuraa kaavasta v = v0 + at.",
}

ARIA = ("Käsitekartta: liikkeen suureet ovat keskinopeus, keskikiihtyvyys sekä siirtymä ja matka, liikkeen malli on tasainen tai "
        "tasaisesti kiihtyvä liike yhtälöineen, ja liikkeen kuvaajista kulmakerroin antaa nopeuden ja kiihtyvyyden ja pinta-ala nopeuden muutoksen ja siirtymän.")
