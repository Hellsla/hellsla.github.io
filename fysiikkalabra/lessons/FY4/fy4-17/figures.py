"""Figures of fy4-17 (scripts/figlib.py, scripts/fbd.py, scripts/herolib.py); `python scripts/figures.py fy4-17` writes them into
lesson.md. Every force diagram is an FBD: the body alone as a plain rectangle, its arrows drawn to scale and its physics checked
as it is drawn (buoyancy points vertically up); the situation is a separate pictorial situation picture (tilannekuva) above or
beside a dashed divider; no point-particle diagrams. The weight starts at the body's centre, the buoyancy at the lower face
(the liquid presses on it from below), tension at the face where the thread is attached. Velocity is blue, acceleration
orange and forces red in every figure (FBD.motion, FBD.force)."""
import math
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, SAND, SAND_DARK, GRAIN, COPPER, ICE, GLASS,
                    COLD, COLD_LIGHT, HOT, HEAT, HEAT_LIGHT, GOOD, GOOD_LIGHT, IRON, ALUMINIUM, METAL_EDGE, WATER, WATER_LIGHT, n, fi)
from fbd import FBD, open_head, FORCE
import herolib as H
from herolib import grad, rnd

g = 9.81
FN = r"\overline{F}_\text{noste}"


# ---------------------------------------------------------------- drawing helpers
def tank(f, x, y, w, h, wl, gid):
    """A glass tank: x, y its top left corner, w, h its size, wl the water's height above the bottom; water gradient and surface."""
    f.rect(x, y, w, h, GLASS, INK, 2.5)
    top = y + h - wl
    f.rect(x + 1.25, top, w - 2.5, wl - 1.25, grad(f, gid, WATER_LIGHT, WATER), "none", 0)
    f.line(x + 1.25, top, x + w - 1.25, top, COLD, 2)
    f.path(f"M{n(x)},{n(y)} V{n(y + h)} H{n(x + w)} V{n(y)}", "none", INK, 2.5)       # the walls over the water


def block(f, x, y, w, h, kind="wood", gid="b"):
    """A body of the given material at x, y (top left), w × h: wood with grains, steel, ice."""
    if kind == "wood":
        f.rect(x, y, w, h, SAND, INK, 2.5)
        for k in range(1, 4):
            f.path(f"M{n(x + 4)},{n(y + k * h / 4)} q{n(w / 4)},-4 {n(w / 2)},0 t{n(w / 2 - 8)},0", "none", GRAIN, 1.5)
    elif kind == "alu":
        f.rect(x, y, w, h, ALUMINIUM, INK, 2.5, 2)
        f.line(x + 5, y + 6, x + w - 5, y + 6, WHITE, 2)
    elif kind == "ice":
        f.rect(x, y, w, h, ICE, INK, 2.5, 4)
        f.path(f"M{n(x + 6)},{n(y + 8)} l{n(w * 0.3)},{n(h * 0.25)}", "none", WHITE, 2.5)
    else:
        f.rect(x, y, w, h, grad(f, gid, ALUMINIUM, IRON), INK, 2.5, 2)
        f.line(x + 5, y + 6, x + w - 5, y + 6, WHITE, 2)


def vline(f, x, y1, y2, col=COLD, sym=r"\overline{v}", lab_dx=18):
    """A thin velocity or acceleration arrow with an open head beside a body in the situation picture (not a force)."""
    d = 1 if y2 > y1 else -1
    f.line(x, y1, x, y2 - d * 2, col, 2.5); open_head(f, x, y2, 0, d, col, 2.5)
    f.tex(x + lab_dx, (y1 + y2) / 2, sym, "start", col)


# ---------------------------------------------------------------- opening illustration
def hero():
    """The chapter's opening illustration: a heavy cargo ship floats in a calm sea beside an iceberg whose larger part is under
    the surface, while a small steel ball sinks to the bottom."""
    f = H.hero("fy417-hero", "Kuvitus: tyyni meri ja taivas. Keskellä painava rahtilaiva kelluu veden pinnalla, ja sen rungon alaosa näkyy "
               "veden läpi. Oikealla jäävuoren pieni valkoinen huippu nousee pinnan yläpuolelle ja sen paljon suurempi osa on veden alla. "
               "Vasemmalla pieni teräspallo vajoaa kohti merenpohjaa ilmakuplien saattelemana.")
    H.sky(f, "fy417h", 330, ICE, GLASS)
    H.cloud(f, 220, 90, 1.0); H.cloud(f, 960, 130, 0.8); H.cloud(f, 620, 50, 0.6, extra='fill-opacity="0.8"')
    f.rect(0, 330, 1200, 270, grad(f, "fy417h-sea", WATER_LIGHT, WATER), "none", 0)
    f.path("M0,330 H1200", "none", COLD, 3)
    for k in range(8):                                                           # small waves on the surface
        x = 40 + k * 150 + 30 * rnd(k, 2)
        f.path(f"M{n(x)},{n(344 + 12 * rnd(k, 5))} q20,-8 40,0 t40,0", "none", WHITE, 2.5)
    # the ship: the hull dips into the water, the part below the surface seen through it
    f.path("M330,300 H830 L790,372 Q780,392 750,392 H400 Q370,392 360,372 Z", grad(f, "fy417h-hull", HOT, INK), INK, 3)
    f.path("M330,300 H830", "none", INK, 3)
    for k, col in enumerate([COLD, HEAT, GOOD, SAND_DARK, HOT, COLD, HEAT]):          # containers on the deck
        f.rect(350 + k * 50, 250, 46, 50, col, INK, 2, 2)
        f.rect(350 + k * 50, 200, 46, 50, [GOOD, COLD, HOT, HEAT, SAND_DARK, GOOD, COLD][k], INK, 2, 2)
    f.rect(710, 140, 96, 160, WHITE, INK, 3, 3); f.rect(722, 154, 72, 22, GLASS, INK, 2, 2)
    for k in range(3): f.rect(722, 188 + k * 28, 72, 16, GLASS, INK, 2, 2)
    f.rect(742, 96, 20, 44, HOT, INK, 2.5, 2)
    # the iceberg: a small tip above the surface, the large part under it
    f.path("M960,334 L990,248 L1020,282 L1050,224 L1100,334 Z", WHITE, INK, 3)
    f.path("M960,334 L1100,334 L1140,400 L1120,470 L1040,520 L960,490 L920,420 Z", ICE, INK, 3, extra='fill-opacity="0.8"')
    f.path("M1050,224 L1065,262 L1052,300", "none", COLD_LIGHT, 3)
    # the steel ball sinking, with bubbles
    f.circle(170, 470, 34, grad(f, "fy417h-ball", ALUMINIUM, IRON), INK, 3)
    f.path("M150,458 q8,-10 20,-8", "none", WHITE, 3)
    for k, (bx, by, br) in enumerate([(230, 420, 8), (244, 380, 6), (222, 346, 5), (210, 500, 5)]):
        f.circle(bx, by, br, GLASS, INK, 2)
    f.path("M0,560 Q300,540 600,556 T1200,548 V600 H0 Z", SAND, INK, 2)
    return f.svg()


# ---------------------------------------------------------------- theory figures
def _col(f, ox, title, kind, sub, Gn, Fn, a_dir, vlen, alen, rel):
    """One column of the Ydinajatus figure: the tank and the body above the divider, the body's force diagram below it."""
    f.tex(ox + 96, 22, title, "middle", MUTED, size=24)
    tank(f, ox + 10, 44, 130, 124, 90, f"fy417-t{ox}")
    by = {"sink": 96, "float": 58, "rise": 114}[sub]                  # the body's top edge
    s = 36 if sub == "sink" else 50                                  # alumiini: V = (36/50)^3 = 0,37 puukappaleesta
    block(f, ox + 75 - s / 2, by, s, s, kind, f"fy417-bl{ox}")
    if sub == "sink": vline(f, ox + 148, 90, 90 + vlen, lab_dx=8)
    if sub == "rise": vline(f, ox + 148, 150, 150 - vlen, col=COLD, lab_dx=8)
    cx, cy, w, h = ox + 96, 262, 64, 40
    wide = figlib.DECIMAL != "{,}"            # English labels (buoyancy) are wider than the Finnish ones: keep them apart; the Finnish figure is unchanged
    d = FBD(f, 0.8, body=(cx, cy, w, h), a_dir=a_dir)
    d.force("G", (0, -Gn), (cx, cy), "gravity", lab=(58 if wide and sub == "sink" else 44, -2))
    d.force("F_noste", (0, Fn), (cx - 24, cy + h / 2), "buoyancy", tex=FN, lab=((-6, 66) if wide and sub == "sink" else (-10, 22)), push=True)
    d.draw(label_size=26)
    if alen:
        up = a_dir[1] > 0
        d.motion(r"\overline{a}", (0, 1 if up else -1), (ox + 160, 266 if up else 236), alen)
    else:
        f.tex(ox + 160, 214, r"a = 0", "middle", MUTED)
    f.tex(ox + 96, 424, rel, "middle")


def ydin():
    """Ydinajatus: three steps of one fact: the liquid pushes a body up with the buoyancy F_noste; it is smaller than the weight
    (the body sinks), equal to it (it floats at rest, partly submerged) or larger (it rises) (example situation of the plan:
    buoyancy up, weight down, floating = equal)."""
    f = Fig("fy417-ydin", 450, "Kolme tilannetta vedessä, voimat mittakaavassa. Ylhäällä vesiastia ja kappale, alhaalla kappaleen voimakuvio, "
            "jossa kappale on suorakulmio. Vasemmalla puukappaletta pienempi alumiinikappale on kokonaan veden alla: sininen nopeusnuoli alas, paino G keskipisteestä "
            "alas ja noste F_noste alhaalta ylös alapintaan asti, noin 37 prosenttia painosta, ja oranssi kiihtyvyysnuoli alas. Keskellä puukappale kelluu osittain "
            "veden alla levossa: paino alas ja noste ylös yhtä pitkinä, kiihtyvyys on nolla. Oikealla vapautettu puukappale on kokonaan veden "
            "alla pohjan lähellä: heti vapautuksen jälkeen noste ylös on painoa pidempi (puun tiheys 600 kg/m³), ja oranssi kiihtyvyysnuoli osoittaa ylös.", size=30)
    f.line(14, 190, 586, 190, RULE, 1.5, "6 6")
    f.line(200, 36, 200, 440, RULE_LIGHT, 1.5, "4 6"); f.line(400, 36, 400, 440, RULE_LIGHT, 1.5, "4 6")
    _col(f, 0, r"\text{uppoaa}", "alu", "sink", 100, 37, (0, -1), 50, 40, r"F_\text{noste} < G")   # aluminium: F_noste/G = 1000/2700
    _col(f, 200, r"\text{kelluu}", "wood", "float", 60, 60, (0, 0), 0, 0, r"F_\text{noste} = G")
    _col(f, 400, r"\text{nousee}", "wood", "rise", 60, 100, (0, 1), 12, 36, r"F_\text{noste} > G")
    return f.svg()


def kaava():
    """Kaava: a block of density 600 kg/m³ floats in water, 60 % of its volume below the surface, drawn to scale; the displaced
    volume V_syrj = 0,60 V is marked, and in the force diagram buoyancy equals the weight."""
    f = Fig("fy417-kaava", 370, "Vasemmalla vesiastia, jossa kelluu kuutio, jonka tiheys on 600 kg/m³: kuution korkeudesta 60 prosenttia on "
            "veden pinnan alla, mittakaavassa. Kuution koko tilavuutta V merkitsee pystysuora mitta kuution vasemmalla puolella ja veden alla "
            "olevaa osaa V_syrj mitta oikealla puolella. Oikealla kuution voimakuvio: paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan "
            "asti, yhtä pitkinä. Alla yhtälö V_syrj/V = ρ_kappale/ρ_neste = 0,60.", size=24)
    tank(f, 100, 40, 210, 250, 170, "fy417-kaava-w")
    sy = 120                                                              # the water surface
    block(f, 155, sy - 40, 100, 100, "wood")                              # 60 % of 100 is below the surface
    f.line(70, sy - 40, 70, sy + 60, MUTED, 1.5); f.line(62, sy - 40, 78, sy - 40, MUTED, 1.5); f.line(62, sy + 60, 78, sy + 60, MUTED, 1.5)
    f.tex(50, sy + 10, r"V", "end", MUTED)
    f.line(335, sy, 335, sy + 60, MUTED, 1.5); f.line(327, sy, 343, sy, MUTED, 1.5); f.line(327, sy + 60, 343, sy + 60, MUTED, 1.5)
    f.tex(350, sy + 30, r"V_\text{syrj}", "start", MUTED)
    f.tex(205, 326, r"\dfrac{V_\text{syrj}}{V} = \dfrac{\rho_\text{kappale}}{\rho_\text{neste}} = 0{,}60", "middle")
    cx, cy, w, h = 500, 150, 84, 50
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, 0))
    d.force("G", (0, -100), (cx, cy), "gravity", lab=(24, -2))
    d.force("F_noste", (0, 100), (cx - 24, cy + h / 2), "buoyancy", tex=FN, lab=(-34, 20), push=True)
    d.draw()
    f.tex(500, 326, r"F_\text{noste} = G", "middle")
    return f.svg()


def esimerkki():
    """The worked example's force diagram (stage Voimakuvio): a cube of mass 0,640 kg floats in water at rest; F_noste = G = 6,28 N.
    The situation picture with the submerged share is a figure of its own (esimerkki-tulos), shown only at the stage Tulos."""
    f = Fig("fy417-esimerkki", 300, "Esimerkin kelluvan kuution voimakuvio, kuutio suorakulmiona: paino G keskipisteestä alas ja noste "
            "F_noste alhaalta ylös alapintaan asti, yhtä pitkinä. Oikealla pieni nuoli y ylös: positiivinen suunta on ylös.")
    cx, cy, w, h = 290, 110, 90, 44
    G = 0.640 * g
    d = FBD(f, 12.0, body=(cx, cy, w, h), m=0.640, a=(0, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(26, -4))
    d.force("F_noste", (0, G), (cx - 26, cy + h / 2), "buoyancy", tex=FN, lab=(-34, 26), push=True)
    d.draw()
    f.arrow(470, 190, 470, 124, MUTED, 2, 10); f.tex(470, 106, r"y", "middle", MUTED)
    return f.svg()


def esimerkki_tulos():
    """The worked example's result (stage Tulos): the cube of side 10,0 cm floats with 64,0 % of its height under the surface,
    drawn to scale (80 px of 125 px), h = 6,40 cm marked."""
    f = Fig("fy417-esimerkki-tulos", 320, "Tilannekuva mittakaavassa: vesiastiassa kelluu puinen kuutio, jonka sivu on 10,0 senttimetriä. "
            "Kuution korkeudesta 64,0 prosenttia on veden pinnan alla, ja mitta h näyttää kuution alapinnan syvyyden veden pinnasta. "
            "Oikealla tulokset: h = 6,40 cm ja veden alla olevan osan osuus tilavuudesta 0,640.", size=24)
    tank(f, 40, 30, 260, 270, 170, "fy417-ext-w")                        # the water surface at y = 130
    block(f, 108, 85, 125, 125, "wood")                                   # 64 % of 125 = 80 px below the surface
    f.line(262, 130, 262, 210, MUTED, 1.5); f.line(255, 130, 269, 130, MUTED, 1.5); f.line(255, 210, 269, 210, MUTED, 1.5)
    f.tex(274, 170, r"h", "start", INK)
    f.tex(460, 130, r"h = 6{,}40\,\text{cm}", "middle")
    f.tex(460, 215, r"\dfrac{V_\text{syrj}}{V} = 0{,}640", "middle")
    return f.svg()


# ---------------------------------------------------------------- task figures (shown by id from inquiry.json and exercises.json)
FLOAT = ("Vasemmalla tilannekuva: vesiastiassa kelluu puupalikka levossa, osittain veden alla. Oikealla palikan voimakuvio, palikka suorakulmiona: "
         "paino G keskipisteestä alas")


def _float(name, desc, wrong=None, mode="right"):
    """An option of Tarkista 1: the force diagram of a wooden block floating at rest, only the asked difference varies."""
    f = Fig(f"fy417-check-{name}", 320, desc, width=300, size=30)
    tank(f, 12, 70, 122, 190, 124, f"fy417-c{name}")
    block(f, 44, 118, 54, 54, "wood")
    f.line(144, 20, 144, 300, RULE, 1.5, "6 6")
    cx, cy, w, h = 222, 140, 60, 42
    d = FBD(f, 0.8, body=(cx, cy, w, h), a_dir=(0, 0) if not wrong else None, wrong=wrong)
    Fn = {"right": 70, "weight": 0, "more": 110, "extra": 70}[mode]
    d.force("G", (0, -70), (cx, cy), "gravity", lab=(24, -2))
    if Fn: d.force("F_noste", (0, Fn), (cx - 18, cy + h / 2), "buoyancy", tex=FN, lab=(20 if figlib.DECIMAL != "{,}" else -12, 24), push=True)
    if mode == "extra": d.force("F", (0, 50), (cx + 20, cy - h / 2), "other", lab=(20, 0))
    d.draw()
    return f.svg()


def check_a(): return _float("a", FLOAT + " ja noste F_noste alhaalta ylös alapintaan asti, yhtä pitkinä.")
def check_b(): return _float("b", FLOAT + ". Muita nuolia ei ole.", wrong="the buoyancy is missing", mode="weight")
def check_c(): return _float("c", FLOAT + " ja noste F_noste alhaalta ylös alapintaan asti, painoa pidempänä.", wrong="the buoyancy is longer than the weight although the block is at rest", mode="more")
def check_d(): return _float("d", FLOAT + ", noste F_noste alhaalta ylös alapintaan asti yhtä pitkänä kuin paino, ja lisäksi voima F yläpinnasta ylös.", wrong="an invented upward force F: nothing pulls the block up", mode="extra")


def malli_lanka():
    """Model diagram for the drawing task: an aluminium body of 100 cm³ (0,270 kg) hangs from a thread fully under water, at rest:
    T + F_noste = G with G = 2,65 N, F_noste = 0,981 N, T = 1,67 N."""
    G, Fn = 0.270 * g, 1000 * 100e-6 * g
    T = G - Fn
    f = Fig("fy417-malli-lanka", 340, "Mallikuvio: vesiastiassa roikkuu langan varassa alumiinikappale levossa, kokonaan veden alla. Vasemmalla tilannekuva. "
            "Oikealla kappaleen voimakuvio, kappale suorakulmiona: paino G keskipisteestä alas, noste F_noste alhaalta ylös alapintaan asti ja langan "
            "jännitysvoima T yläpinnasta ylös; paino on pisin, jännitysvoima keskipitkä ja noste lyhin, ja ylöspäin osoittavat nuolet yhdessä yhtä pitkät kuin paino.")
    tank(f, 20, 90, 190, 230, 170, "fy417-ml-w")
    f.line(115, 40, 115, 160, INK, 2); f.line(95, 40, 135, 40, INK, 3)
    block(f, 90, 160, 50, 50, "steel", "fy417-ml-b")
    f.line(232, 20, 232, 330, RULE_LIGHT, 1.5, "4 5")
    cx, cy, w, h = 400, 190, 90, 46
    d = FBD(f, 40.0, body=(cx, cy, w, h), m=0.270, a=(0, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(26, -4))
    d.force("T", (0, T), (cx + 24, cy - h / 2), "tension", rope=(0, 1), lab=(26, 0))
    d.force("F_noste", (0, Fn), (cx - 24, cy + h / 2), "buoyancy", tex=FN, lab=(-34, 20), push=True)
    d.draw()
    return f.svg()


# Exercise figure (L2-04): a spring balance reading while a body is lowered into water: the weight 8,0 N, then a steady 6,0 N.
LANKA = [(0, 8.0), (1, 7.75), (2, 7.5), (3, 7.25), (4, 7.0), (5, 6.75), (6, 6.5), (7, 6.25), (8, 6.0), (9, 6.0), (10, 6.0)]


def ex_nosto_points():
    """Exercise graph: a spring balance's reading T against the depth h of the body's lower face below the water surface, points only."""
    f = Fig("fy417-ex-nosto", 360, "Kuvaaja mittakaavassa: vaaka-akselilla syvyys h senttimetreinä 0–10 yhden sentin välein, pystyakselilla "
            "jousivaa'an lukema T newtoneina 0–9 yhden newtonin välein. Yksitoista mittauspistettä ilman piirrettyä käyrää: lukema on 8,0 newtonia, kun h = 0, "
            "ja pienenee tasaisesti 0,25 newtonia senttimetriä kohti arvoon 6,0 newtonia, kun h = 8 senttimetriä; syvyyksillä 9 ja 10 senttimetriä lukema on yhä 6,0 newtonia.")
    ax = Axes(f, (80, 310), (500, 56), x=(0, 10), y=(0, 9), xticks=list(range(1, 11)), yticks=list(range(1, 10)),
              xlabel=r"h\ (\text{cm})", ylabel=r"T\ (\text{N})")
    for h, t in LANKA:
        ax.point(h, t, COLD)
    return f.svg()


def noste():
    """Painevoima pinnalla ∝ syvyys (vain veden aiheuttama osa): F = ρ g h A."""
    f = Fig("fy417-noste", 420, "Vesiastiaan kokonaan upotettu kuutio ja veden siihen kohdistamat painevoimat punaisina nuolina; "
            "nuolen pituus on verrannollinen syvyyteen. Yläpintaan kohdistuu lyhyt voima alas ja alapintaan pidempi voima ylös. "
            "Kummallakin sivulla on kaksi nuolta kuutiota kohti, alemmat pidempiä, ja vastakkaiset nuolet ovat yhtä pitkät. "
            "Ylä- ja alapinnalle on piirretty kolme nuolta. Oikealla noste ylös: sen pituus on yhden alapinnan nuolen ja yhden yläpinnan nuolen erotus.")
    ys, x0, a = 56, 130, 150            # pinta, kuution vasen reuna, särmä
    top = 150; bot = top + a
    k = 0.36                            # nuolen pituus / syvyys (kuvayksikköinä)
    L = lambda y: k * (y - ys)
    f.rect(14, 30, 382, 376, GLASS, None)
    f.rect(14, ys, 382, 350, WATER_LIGHT, None)
    f.line(14, ys, 396, ys, WATER, 3)
    f.path("M14,30 V406 H396 V30", "none", INK, 3)
    f.rect(x0, top, a, a, "#c4ccd4", INK, 2.5)
    for x in (x0 + 25, x0 + a / 2, x0 + a - 25):
        f.arrow(x, top - L(top), x, top, FORCE, 4, 16)
        f.arrow(x, bot + L(bot), x, bot, FORCE, 4, 16)
    for y in (top + 35, bot - 35):
        f.arrow(x0 - L(y), y, x0, y, FORCE, 4, 16)
        f.arrow(x0 + a + L(y), y, x0 + a, y, FORCE, 4, 16)
    f.tex(x0 + a + 4, top - 26, r"\overline{F}_\text{ylä}", "start", FORCE)
    f.tex(x0 + a + 4, bot + 40, r"\overline{F}_\text{ala}", "start", FORCE)
    f.tex(24, ys + 22, r"\text{veden pinta}", "start", INK)
    # tulos
    net = L(bot) - L(top)
    f.tex(498, 150, r"\text{yhteensä:}", "middle", MUTED)
    f.arrow(498, 251 + net / 2, 498, 251 - net / 2, FORCE, 5, 18)
    f.tex(498, 251 - net / 2 - 26, r"\overline{F}_\text{noste}", "middle", FORCE)
    f.tex(498, 312, r"\text{sivuvoimat}", "middle", MUTED)
    f.tex(498, 342, r"\text{kumoutuvat}", "middle", MUTED)
    return f.svg()


FIGURES = {"noste": noste, "hero": hero, "ydin": ydin, "kaava": kaava, "esimerkki": esimerkki, "esimerkki-tulos": esimerkki_tulos,
           "check-a": check_a, "check-b": check_b, "check-c": check_c, "check-d": check_d,
           "malli-lanka": malli_lanka, "ex-nosto-points": ex_nosto_points}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "noste": 'reveals: the pressure forces on a submerged cube and that the buoyancy is their difference, upwards (a theory figure)',
    "ydin": "reveals: the force diagrams of a body sinking, floating and rising with F_noste smaller than, equal to and larger than G",
    "kaava": "reveals: a floating block of density 600 kg/m³ is 60 % under the surface, with F_noste = G",
    "esimerkki": "reveals: the force diagram of the worked example (a floating cube, F_noste = G = 6,28 N)",
    "esimerkki-tulos": "reveals: the worked example's result, a cube of side 10,0 cm 64,0 % under the surface, h = 6,40 cm",
    "check-a": "reveals: the right diagram for a wooden block floating at rest (an option figure)",
    "check-b": "safe: a wrong option (the buoyancy is missing) for diagram selection",
    "check-c": "safe: a wrong option (the buoyancy longer than the weight at rest) for diagram selection",
    "check-d": "safe: a wrong option (an invented upward force) for diagram selection",
    "malli-lanka": "reveals: the model diagram of an aluminium body hanging from a thread under water (shown after the attempt)",
    "ex-nosto-points": "safe: a spring balance's reading against depth as points, no curve drawn; the weight, the buoyancy and the density are not given",
}
