"""Concept map of the unit fy9-voimat, Newtonin lait ja voimakuvio (work queue 95.0; rewritten after the teacher's
corrections of 2026-12-15, lists 7 and 07.01-07.09). `python3 render.py fy9-voimat` draws and checks it."""
from kasitekartta import *
from yhteiset_mekaniikka import *

ARIA = ("Käsitekartta: kokonaisvoima ja Newtonin 1. ja 2. laki, voimakuvio, sen voimat, Newtonin 3. laki, painon "
        "komponentit ja kokonainen voimakuvio kaltevalla tasolla sekä lepokitka, lähtökitka ja liukukitka.")


def p_laki1(f):                      # 07.01: a puck glides on ice at constant velocity: equal steps in equal times
    f.rect(6, 49, 80, 6, ICE, None, 0); f.line(6, 49, 86, 49, ICE_EDGE, 1.6)
    for x in (12, 34): ghost_rect(f, x, 42, 16, 7, 2, col=MUTED)
    f.rect(56, 42, 16, 7, INK, INK, 1.5, 2)
    for a in (20, 42):               # from the middle of one position to the middle of the next: the same time
        f.path(f"M{a},38.5 Q{a + 11},28.5 {a + 22},38.5", "none", MUTED, 1.1); t(f, a + 11, 25.5, r"\Delta t", INK, "middle", 12)
    vel(f, 52, 13, 76, 13); t(f, 83, 12, r"\overline{v}", VELOCITY)


def p_laki2(f):                      # 07.02: a pushed cart speeds up: the net force on the cart and its acceleration
    x = 27; floor(f, 52); person(f, x - 12, 52, 32, 1, "push")                # the label of the net force stays 4 inside the right edge
    cart(f, x, on_floor(52), 30, 17)
    force(f, x + 15, 37.7, x + 39, 37.7); t(f, x + 50, 37, r"\Sigma\overline{F}", FORCE)
    acc(f, x + 3, 22, x + 27, 22); t(f, x + 15, 12.5, r"\overline{a}", ACCEL)


def p_laki3(f):                      # 07.03: two bodies push each other: one force on each body, equal and opposite
    floor(f, 50); crate(f, 10, on_floor(50), 34, 22, COLD_LIGHT); crate(f, 45.6, on_floor(50), 34, 22)
    t(f, 17, 42, "A", INK, "middle", 12); t(f, 73, 42, "B", INK, "middle", 12)
    force(f, 44, 33, 22, 33); t(f, 27, 15, r"\overline{F}_{BA}", FORCE)       # on A, from B
    force(f, 45.6, 33, 67.6, 33); t(f, 63, 15, r"\overline{F}_{AB}", FORCE)   # on B, from A (the unit: the force A exerts on B)


def p_paino(f):                      # 07.04: a dropped ball: the weight from its centre, straight down
    f.line(18, 52, 74, 52, INK, 2, cap="round"); ball(f, 46, 15, 7); t(f, 31, 15, "m", INK)
    force(f, 46, 15, 46, 45); t(f, 56, 35, r"\overline{G}", FORCE)


def p_tuki(f):                       # 07.05: a book at rest on a table: the table's support force on the book
    f.rect(10, 40, 72, 4, SAND, GRAIN, 1.5, 1)
    for x in (16, 72): f.rect(x, 44, 4, 10, SAND, GRAIN, 1.5)
    f.rect(30, 32, 30, 8, COLD_LIGHT, COLD, 1.5, 1.5); f.line(33, 36, 57, 36, COLD, 1)
    force(f, 45, 40, 45, 10); t(f, 56, 16, r"\overline{N}", FORCE)


# the three friction pictures share the crate, the floor and the scale of the force arrows: kitka() of yhteiset_mekaniikka.py
def p_lepokitka(f): kitka(f, 16, r"\overline{F}_{\mu}", pull=16)           # at rest: the friction is as large as the pull
def p_lahtokitka(f): kitka(f, 26, r"\overline{F}_{\mu 0}", pull=26)        # 07.07: just before sliding: the greatest static friction
def p_liukukitka(f): kitka(f, 20, r"\overline{F}_{\mu}", v=True)           # 07.06: sliding to the right: friction to the left, smaller than 26


def osa(f, x1, y1, x2, y2, col=FORCE):
    """The component of a force along the slope in 07.08: a solid arrow, thinner than the force, with an open head."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    f.line(x1, y1, x2 - ux, y2 - uy, col, 1.3)
    for s in (1, -1): f.line(x2, y2, x2 - 5 * ux - s * 2.6 * uy, y2 - 5 * uy + s * 2.6 * ux, col, 1.3, cap="round")


def p_rinne(f):                      # 07.08: the weight and its two components, projected at the slope's own angle
    S = Slope(8, 98, 60, 30); S.draw(f); cx, cy = S.crate(f, 40, 16, 12); G = 34; a = math.radians(S.deg)      # the crate of p_voimakuvio: G_x reaches out of it
    gx, gy = G * math.sin(a), G * math.cos(a)
    X = (cx + gx * S.u[0], cy + gx * S.u[1]); Y = (cx - gy * S.nrm[0], cy - gy * S.nrm[1]); tip = (cx, cy + G)
    helper(f, *X, *tip); helper(f, *Y, *tip)                                  # the two sides that close the rectangle
    osa(f, cx, cy, *X); comp(f, cx, cy, *Y); force(f, cx, cy, *tip)           # G solid, G_x thinner, the perpendicular one dashed (teacher 07.08)
    t(f, X[0] + 10, X[1] - 5, r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, tip[0] + 14, tip[1] - 5, r"\overline{G}", FORCE)
    S.angle(f)


def p_voimakuvio(f):                 # the whole free-body diagram of a crate sliding down a rough slope, with the axes
    S = Slope(6, 114, 80, 30); s0 = 46; w, h = 16, 12; G = 40; a = math.radians(S.deg); gx, gy = G * math.sin(a), G * math.cos(a); fmu = 15
    S.draw(f, gap=(s0 - fmu - 1.5, s0)); cx, cy = S.crate(f, s0, w, h); px, py = S.at(s0)
    X = (cx + gx * S.u[0], cy + gx * S.u[1]); Y = (cx - gy * S.nrm[0], cy - gy * S.nrm[1])      # G_x reaches well out of the crate
    d = h / 2 + 0.8                                                           # how far over the surface the line of G_x lies
    osa(f, cx, cy, *X); comp(f, cx, cy, *Y); force(f, cx, cy, cx, cy + G)      # the components as in 07.08: along the slope thin and solid, across it dashed
    N = (px + gy * S.nrm[0], py + gy * S.nrm[1]); force(f, px, py, *N)       # as long as G_y: no acceleration across the slope
    F = S.at(s0 - fmu); force(f, px, py, *F)                                 # on the contact surface, up the slope; shorter than G_x
    gl = S.at(s0 + gx - 6, d + 10.5); t(f, *gl, r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, cx + 9, cy + G - 5, r"\overline{G}", FORCE)
    t(f, N[0] + 9, N[1] + 3, r"\overline{N}", FORCE); t(f, F[0] - 6, F[1] - 12, r"\overline{F}_{\mu}", FORCE)
    for k, (draw, tex, col) in enumerate(((vel, r"\overline{v}", VELOCITY), (acc, r"\overline{a}", ACCEL))):      # down the slope, on the line of G_x, each named over its middle
        sa = s0 + gx + 6 + 24 * k; draw(f, *S.at(sa, d), *S.at(sa + 18, d)); t(f, *S.at(sa + 9, d + 9.5), tex, col)
    ox, oy = 94, 27                                                           # the axes chosen: x down the slope, y out of the surface
    vel(f, ox, oy, ox + 15 * S.u[0], oy + 15 * S.u[1], INK, 1.2); vel(f, ox, oy, ox + 15 * S.nrm[0], oy + 15 * S.nrm[1], INK, 1.2)
    t(f, ox + 20 * S.u[0], oy + 20 * S.u[1] + 1, "x", INK, "middle", 12); t(f, ox + 20 * S.nrm[0] + 1, oy + 20 * S.nrm[1], "y", INK, "middle", 12)
    S.angle(f)


def p_ilma(f):                       # 07.09: a parachutist at the terminal speed: air resistance and weight equally long
    group(f, 46, 20, 0, .85); parachute(f, 0, 0); end(f)
    force(f, 46, 19, 46, 5); t(f, 60, 11, r"\overline{F}_\text{v}", FORCE)
    force(f, 46, 46, 46, 60); t(f, 57, 55, r"\overline{G}", FORCE)
    vel(f, 17, 26, 17, 44); t(f, 17, 53, r"\overline{v}", VELOCITY)


POIKKEAMAT = {
    r"\text{rajanopeudella: }F_\text{v} = G": "jaksossa sama yhtälö lauseessa 'Rajanopeudella kiihtyvyys on nolla, joten F_v = G'; ehto kirjoitetaan kaavariville, jottei yhtälöä lueta ilmanvastuksen määritelmäksi (riippumaton arvio 2026-12-15)",
    r"F_\mu \le \mu_0 N": "jaksossa sanoin: lepokitka on enintään lähtökitkan suuruinen; opettaja 2026-12-15: erota lepokitka, lähtökitka ja liukukitka",
    r"G_x - F_\mu = ma": "kokonaisen voimakuvion liikeyhtälö x-akselin suuntaan (jakson yleinen muoto: ΣF_x = ma_x); opettaja 2026-12-15: kokonainen voimakuvio ja koordinaatiston valinta",
    r"N - G_y = 0": "saman voimakuvion yhtälö y-akselin suuntaan (jaksossa N = mg cos α)",
}

MAINS = [
    {"title": ["KOKONAISVOIMA"], "f": r"\Sigma\overline{F}", "branches": [
        {"label": [T("on nolla aina, kun nopeus"), T("on vakio, kuten sanoo")], "boxes": [
            {"k": "law", "n": "Newtonin 1. laki", "f": r"\Sigma\overline{F} = \overline{0} \ \Leftrightarrow\ \overline{v} = \text{vakio}",
             "c": [T("paikat tasavälein ajassa")], "pic": p_laki1}]},
        {"label": [T("antaa samansuuntaisen"), T("kiihtyvyyden, jonka kertoo")], "boxes": [
            {"k": "law", "n": "Newtonin 2. laki (dynamiikan peruslaki)", "f": r"\Sigma\overline{F} = m\overline{a}",
             "c": [r"\text{akseleittain: }\Sigma F_x = ma_x,\ \Sigma F_y = ma_y"],
             "see": "fy9-ympyraliike", "pic": p_laki2}]},
    ]},
    {"title": ["VOIMAKUVIO"], "branches": [
        {"label": [T("näyttää yhteen kappaleeseen"), T("vaikuttavat voimat, kuten")], "boxes": [
            {"k": "concept", "n": "painovoima", "f": r"\overline{G} = m\overline{g}", "pic": p_paino},
            {"k": "concept", "n": "tukivoima", "c": [T("pöydän tukivoima kirjaan:"), T("kohtisuoraan pintaa vastaan")], "pic": p_tuki},
            {"k": "concept", "n": "ilmanvastus", "f": r"\text{rajanopeudella: }F_\text{v} = G", "c": [T("laskuvarjohyppääjä rajanopeudella:"), T("kiihtyvyys on nolla")],
             "pic": p_ilma, "frame": (92, 68)}]},
        {"label": [T("näyttää voimaparista vain"), T("toisen; parin kertoo")], "boxes": [
            {"k": "law", "n": "Newtonin 3. laki", "f": r"\overline{F}_{AB} = -\overline{F}_{BA}",
             "c": [T("voimat vaikuttavat eri kappaleisiin,"), T("joten ne eivät kumoa toisiaan")], "pic": p_laki3}]},
        {"label": [T("vaatii akselien valinnan;"), T("rinteessä tarvitaan")], "boxes": [
            {"k": "concept", "n": "painon komponentit", "f": [r"G_x = mg\sin\alpha", r"G_y = mg\cos\alpha"],
             "c": [T("komponentit ovat yhden voiman osia;"), r"x\text{ rinnettä alas, }y\text{ kohtisuoraan pintaa vastaan}"], "pic": p_rinne, "frame": (104, 66)}]},
        {"label": [T("kokoaa kaikki voimat"), T("ja akselit, esimerkkinä")], "boxes": [
            {"k": "concept", "n": "liukuva kappale kaltevalla tasolla", "f": [r"G_x - F_\mu = ma", r"N - G_y = 0"],
             "c": [r"x\text{-akseli rinnettä alas, }y\text{ kohtisuoraan}"], "pic": p_voimakuvio, "frame": (120, 84)}]},
    ]},
    {"title": ["KITKA"], "branches": [
        {"label": [T("on levossa olevalla"), T("kappaleella")], "boxes": [
            {"k": "concept", "n": "lepokitka", "f": r"F_\mu \le \mu_0 N",
             "c": [T("vain niin suuri kuin tilanne vaatii")], "pic": p_lepokitka}]},
        {"label": [T("on levossa enintään")], "boxes": [
            {"k": "concept", "n": "lähtökitka, eli täysin kehittynyt lepokitka", "f": r"F_{\mu_0} = \mu_0 N",
             "c": [T("juuri ennen liukumista")], "pic": p_lahtokitka}]},
        {"label": [T("on liukuvalla"), T("kappaleella")], "boxes": [
            {"k": "concept", "n": "liukukitka", "f": r"F_\mu = \mu N",
             "c": [T("osoittaa liukumissuuntaa vastaan")], "pic": p_liukukitka}]},
    ]},
]
