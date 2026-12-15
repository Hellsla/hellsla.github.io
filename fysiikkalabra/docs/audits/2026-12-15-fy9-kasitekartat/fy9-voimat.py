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
    floor(f, 52); person(f, 18, 52, 32, 1, "push")
    cart(f, 30, on_floor(52), 30, 17)
    force(f, 45, 37.7, 69, 37.7); t(f, 80, 37, r"\Sigma\overline{F}", FORCE)
    acc(f, 33, 22, 57, 22); t(f, 45, 12.5, r"\overline{a}", ACCEL)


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


def kitka(f, fric, tex, pull=0, v=False):
    """The three friction pictures share the crate, the floor and the scale of the force arrows (07.06, 07.07):
    the friction force lies on the contact surface from its middle, the dark floor line is left out behind it."""
    yf, x0, w, h = 46, 34, 24, 17; cx = x0 + w / 2
    ground(f, yf, rough=True, gap=(cx - fric - 1.5, cx)); crate(f, x0, on_floor(yf), w, h)
    force(f, cx, yf, cx - fric, yf); t(f, cx - fric / 2 - 16, yf - 12, tex, FORCE)
    if pull: force(f, x0 + w, yf - 10.3, x0 + w + pull, yf - 10.3); t(f, x0 + w + pull / 2 + 1, yf - 21, r"\overline{F}", FORCE)
    if v: vel(f, cx - 12, 19, cx + 12, 19); t(f, cx, 9.5, r"\overline{v}", VELOCITY)


def p_lepokitka(f): kitka(f, 16, r"\overline{F}_{\mu}", pull=16)           # at rest: the friction is as large as the pull
def p_lahtokitka(f): kitka(f, 26, r"\overline{F}_{\mu_0}", pull=26)        # 07.07: just before sliding: the greatest static friction
def p_liukukitka(f): kitka(f, 20, r"\overline{F}_{\mu}", v=True)           # 07.06: sliding to the right: friction to the left, smaller than 26


def p_rinne(f):                      # 07.08: the weight and its two components, projected at the slope's own angle
    S = Slope(8, 98, 60, 30); S.draw(f); cx, cy = S.crate(f, 40); G = 30; a = math.radians(S.deg)
    gx, gy = G * math.sin(a), G * math.cos(a)
    X = (cx + gx * S.u[0], cy + gx * S.u[1]); Y = (cx - gy * S.nrm[0], cy - gy * S.nrm[1]); tip = (cx, cy + G)
    helper(f, *X, *tip); helper(f, *Y, *tip)                                  # the two sides that close the rectangle
    comp(f, cx, cy, *X); comp(f, cx, cy, *Y); force(f, cx, cy, *tip)
    t(f, X[0] + 10, X[1] - 5, r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, tip[0] + 14, tip[1] - 1, r"\overline{G}", FORCE)
    S.angle(f)


def p_voimakuvio(f):                 # the whole free-body diagram of a crate sliding down a rough slope, with the axes
    S = Slope(6, 114, 78, 30); s0 = 52; w, h = 20, 14; G = 36; a = math.radians(S.deg); gx, gy = G * math.sin(a), G * math.cos(a); fmu = 15
    S.draw(f, gap=(s0 - fmu - 1.5, s0)); cx, cy = S.crate(f, s0, w, h); px, py = S.at(s0)
    X = (cx + gx * S.u[0], cy + gx * S.u[1]); Y = (cx - gy * S.nrm[0], cy - gy * S.nrm[1])
    comp(f, cx, cy, *X); comp(f, cx, cy, *Y); force(f, cx, cy, cx, cy + G)
    N = (px + gy * S.nrm[0], py + gy * S.nrm[1]); force(f, px, py, *N)       # as long as G_y: no acceleration across the slope
    F = S.at(s0 - fmu); force(f, px, py, *F)                                 # on the contact surface, up the slope; shorter than G_x
    t(f, X[0] + 9, X[1] - 6, r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, cx + 9, cy + G - 4, r"\overline{G}", FORCE)
    t(f, N[0] + 9, N[1] + 3, r"\overline{N}", FORCE); t(f, F[0] - 6, F[1] - 12, r"\overline{F}_{\mu}", FORCE)
    a0, a1 = S.at(s0 + 27, 7), S.at(s0 + 43, 7); acc(f, *a0, *a1); t(f, a1[0] + 2, a1[1] - 10, r"\overline{a}", ACCEL)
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
            {"k": "concept", "n": "ilmanvastus", "f": r"F_\text{v} = G", "c": [T("laskuvarjohyppääjä rajanopeudella:"), T("kiihtyvyys on nolla")],
             "pic": p_ilma, "frame": (92, 68)}]},
        {"label": [T("erottaa voiman"), T("vastavoimasta, jonka kertoo")], "boxes": [
            {"k": "law", "n": "Newtonin 3. laki", "f": r"\overline{F}_{AB} = -\overline{F}_{BA}",
             "c": [T("voimat vaikuttavat eri kappaleisiin,"), T("joten ne eivät kumoa toisiaan")], "pic": p_laki3}]},
        {"label": [T("vaatii akselien valinnan;"), T("rinteessä tarvitaan")], "boxes": [
            {"k": "concept", "n": "painon komponentit", "f": [r"G_x = mg\sin\alpha", r"G_y = mg\cos\alpha"],
             "c": [T("komponentit ovat yhden voiman osia")], "pic": p_rinne, "frame": (104, 66)}]},
        {"label": [T("kokoaa kaikki voimat"), T("ja akselit, esimerkkinä")], "boxes": [
            {"k": "concept", "n": "liukuva kappale kaltevalla tasolla", "f": [r"G_x - F_\mu = ma", r"N - G_y = 0"],
             "c": [r"x\text{-akseli rinnettä alas, }y\text{ kohtisuoraan}"], "pic": p_voimakuvio, "frame": (120, 84)}]},
    ]},
    {"title": ["KITKA"], "branches": [
        {"label": [T("on levossa olevalla"), T("kappaleella")], "boxes": [
            {"k": "concept", "n": "lepokitka", "f": r"F_\mu \le \mu_0 N",
             "c": [T("vain niin suuri kuin tilanne vaatii")], "pic": p_lepokitka}]},
        {"label": [T("on suurimmillaan,"), T("kun se on")], "boxes": [
            {"k": "concept", "n": "lähtökitka, eli täysin kehittynyt lepokitka", "f": r"F_{\mu_0} = \mu_0 N",
             "c": [T("juuri ennen liukumista")], "pic": p_lahtokitka}]},
        {"label": [T("on liukuvalla"), T("kappaleella")], "boxes": [
            {"k": "concept", "n": "liukukitka", "f": r"F_\mu = \mu N",
             "c": [T("osoittaa liukumissuuntaa vastaan")], "pic": p_liukukitka}]},
    ]},
]
