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


# the criterion of the friction branch is whether the surfaces slide on each other (teacher 2026-12-15, second check)
# the three friction pictures share the crate, the floor and the scale of the force arrows: kitka() of yhteiset_mekaniikka.py
def p_lepokitka(f): kitka(f, 16, r"\overline{F}_{\mu}", pull=16)           # at rest: the friction is as large as the pull
def p_lahtokitka(f): kitka(f, 26, r"\overline{F}_{\mu_0}", pull=26)        # 07.07: just before sliding: the greatest static friction
def p_liukukitka(f): kitka(f, 20, r"\overline{F}_{\mu}", v=True)           # 07.06: sliding to the right: friction to the left, smaller than 26


# ---- the two slope pictures: one angle, one coefficient of friction and one scale for mg (teacher 2026-12-15, second check) ----
ALFA, MU, MG = 30, 0.4, 36           # the slope's angle in degrees, the coefficient of sliding friction, the drawn length of G = mg


def rinnevoimat():
    """The drawn lengths on the slope, all from ALFA, MU and MG: G_x = mg sin a, |G_y| = mg cos a, N = |G_y| and F_mu = MU N."""
    a = math.radians(ALFA); gx, gy = MG * math.sin(a), MG * math.cos(a)
    return gx, gy, gy, MU * gy


def paino(f, S, cx, cy):
    """The weight from the crate's centre, solid, and its two components, both thin and dashed (x down the slope, y out of
    the surface: the component G_y points into the surface, so it is negative). Returns the tips of G_x, G_y and G."""
    gx, gy, _, _ = rinnevoimat()
    X = (cx + gx * S.u[0], cy + gx * S.u[1]); Y = (cx - gy * S.nrm[0], cy - gy * S.nrm[1]); tip = (cx, cy + MG)
    comp(f, cx, cy, *X); comp(f, cx, cy, *Y); force(f, cx, cy, *tip)
    return X, Y, tip


def akselit(f, S, ox, oy, L=13):
    """The axes chosen on the slope S, drawn from (ox, oy): x down the slope, y out of the surface."""
    for (ux, uy), tex, dx, dy in ((S.u, "x", 0, 1), (S.nrm, "y", 1, 0)):
        vel(f, ox, oy, ox + L * ux, oy + L * uy, INK, 1.2); t(f, ox + (L + 4.5) * ux + dx, oy + (L + 4.5) * uy + dy, tex, INK, "middle", 12)


def p_rinne(f):                      # 07.08: the weight and its two components, projected at the slope's own angle
    S = Slope(8, 98, 60, ALFA); S.draw(f); cx, cy = S.crate(f, 38, 16, 12)     # the crate of p_voimakuvio
    X, Y, tip = paino(f, S, cx, cy)
    helper(f, *X, *tip); helper(f, *Y, *tip)                                  # the two sides that close the rectangle
    t(f, X[0] + 10, X[1] - 5, r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, tip[0] + 17, tip[1] - 6, r"\overline{G}", FORCE)
    akselit(f, S, 80, 24); S.angle(f)


def p_voimakuvio(f):                 # the whole free-body diagram of a crate sliding down a rough slope, with the axes
    S = Slope(6, 114, 80, ALFA); s0 = 48; w, h = 16, 12; gx, gy, N, fmu = rinnevoimat()
    S.draw(f, gap=(s0 - fmu - 1.5, s0)); cx, cy = S.crate(f, s0, w, h); px, py = S.at(s0)
    d = h / 2 + 0.8                                                           # the height of the crate's centre over the surface
    X, Y, tip = paino(f, S, cx, cy)
    Nt = (cx + N * S.nrm[0], cy + N * S.nrm[1]); force(f, cx, cy, *Nt)        # from the centre, opposite to G_y and exactly as long: no acceleration across the slope
    F = S.at(s0 - fmu); force(f, px, py, *F)                                 # on the contact surface, up the slope; MU N, shorter than G_x
    t(f, *S.at(s0 + gx + 4, d + 10), r"\overline{G}_x", FORCE); t(f, Y[0] - 9, Y[1] + 1, r"\overline{G}_y", FORCE); t(f, tip[0] + 9, tip[1] - 6, r"\overline{G}", FORCE)
    t(f, Nt[0] + 9, Nt[1] + 3, r"\overline{N}", FORCE); t(f, F[0] - 7, F[1] - 11, r"\overline{F}_{\mu}", FORCE)
    for k, (draw, tex, col) in enumerate(((vel, r"\overline{v}", VELOCITY), (acc, r"\overline{a}", ACCEL))):      # down the slope, clear of the forces: past the tip of G_x and higher than it, each named over its middle
        sa = s0 + gx + 18 + 18 * k; draw(f, *S.at(sa, d + 8), *S.at(sa + 14, d + 8)); t(f, *S.at(sa + 7, d + 17.5), tex, col)
    akselit(f, S, 99, 25); S.angle(f)


def p_ilma(f):                       # 07.09: a parachutist at the terminal speed: air resistance and weight equally long
    group(f, 46, 20, 0, .85); parachute(f, 0, 0); end(f)
    force(f, 46, 19, 46, 5); t(f, 60, 11, r"\overline{F}_\text{v}", FORCE)
    force(f, 46, 46, 46, 60); t(f, 57, 55, r"\overline{G}", FORCE)
    vel(f, 17, 26, 17, 44); t(f, 17, 53, r"\overline{v}", VELOCITY)


POIKKEAMAT = {
    r"\text{rajanopeudella: }F_\text{v} = G": "jaksossa sama yhtälö lauseessa 'Rajanopeudella kiihtyvyys on nolla, joten F_v = G'; ehto kirjoitetaan kaavariville, jottei yhtälöä lueta ilmanvastuksen määritelmäksi (riippumaton arvio 2026-12-15)",
    r"F_\mu \le \mu_0 N": "jaksossa sanoin: lepokitka on enintään lähtökitkan suuruinen; opettaja 2026-12-15: erota lepokitka, lähtökitka ja liukukitka",
    r"G_x - F_\mu = ma": "kokonaisen voimakuvion liikeyhtälö x-akselin suuntaan (jakson yleinen muoto: ΣF_x = ma_x); opettaja 2026-12-15: kokonainen voimakuvio ja koordinaatiston valinta",
    r"G_y = -mg\cos\alpha": "opettaja 2026-12-15 (toinen tarkistus): etumerkillinen komponentti, kun y-akseli osoittaa pinnasta ulospäin; jaksossa: G_y = mg cos α 'rinnettä kohti' (komponentin suuruus)",
    r"N + G_y = 0": "opettaja 2026-12-15 (toinen tarkistus): saman voimakuvion yhtälö y-akselin suuntaan etumerkillisellä komponentilla G_y = −mg cos α; jaksossa: N = mg cos α",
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
            {"k": "concept", "n": "painon komponentit", "f": [r"G_x = mg\sin\alpha", r"G_y = -mg\cos\alpha"],
             "c": [T("komponentit ovat yhden voiman osia;"), r"x\text{ rinnettä alas, }y\text{ pinnasta ulospäin}"], "pic": p_rinne, "frame": (104, 66)}]},
        {"label": [T("kokoaa kaikki voimat"), T("ja akselit, esimerkkinä")], "boxes": [
            {"k": "concept", "n": "liukuva kappale kaltevalla tasolla", "f": [r"G_x - F_\mu = ma", r"N + G_y = 0"],
             "c": [r"x\text{-akseli rinnettä alas, }y\text{ pinnasta ulospäin}"], "pic": p_voimakuvio, "frame": (120, 84)}]},
    ]},
    {"title": ["KITKA"], "branches": [
        {"label": [T("on, kun pinnat eivät liu’u"), T("toistensa suhteen,")], "boxes": [
            {"k": "concept", "n": "lepokitka", "f": r"F_\mu \le \mu_0 N",
             "c": [T("vain niin suuri kuin tilanne vaatii")], "pic": p_lepokitka}]},
        {"label": [T("on juuri liukumisen rajalla")], "boxes": [
            {"k": "concept", "n": "lähtökitka, eli täysin kehittynyt lepokitka", "f": r"F_{\mu_0} = \mu_0 N",
             "c": [T("lepokitkan suurin arvo")], "pic": p_lahtokitka}]},
        {"label": [T("on, kun pinnat liukuvat"), T("toistensa suhteen,")], "boxes": [
            {"k": "concept", "n": "liukukitka", "f": r"F_\mu = \mu N",
             "c": [T("osoittaa liukumissuuntaa vastaan"), r"\mu\text{ ja }\mu_0\text{: taulukko Kitkakertoimia}"], "pic": p_liukukitka}]},
    ]},
]
