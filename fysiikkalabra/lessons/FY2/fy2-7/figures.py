"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy2-7` writes them into lesson.md."""
from figlib import (Fig, INK, MUTED, RULE, RULE_LIGHT, WHITE, GLASS, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, ALUMINIUM,
                    METAL_EDGE, IRON, GOOD, GOOD_LIGHT, WATER, WATER_LIGHT, SAND, SAND_LIGHT, n)
from figlib import GRAIN
from figlib import translate, visible_len
import herolib as H
from figlib import SAND_DARK
from herolib import grad, rnd


def hero():
    """The chapter's opening illustration: a high-voltage line across the land and, in a cut through the ground, thickly insulated district heating pipes to a house."""
    f = H.hero("fy27-hero", "Kuvitus: maisemassa korkeat voimalinjapylväät, joiden johdot kulkevat kauas. Etualalla maan läpi leikattu näkymä: "
               "kaukolämpöputket, joiden ympärillä on paksu eristekerros, vievät lämpöä talolle.")
    H.sky(f, "fy27h", 380); H.cloud(f, 220, 70, 0.6); H.cloud(f, 640, 110, 0.5)
    H.hills(f, "fy27h", 250, [ALUMINIUM, METAL_EDGE], amp=34, seed=9)
    H.forest(f, 300, 40, 26, GOOD, seed=8, depth=20)
    f.rect(0, 316, 1200, 110, grad(f, "fy27h-field", GOOD_LIGHT, SAND_LIGHT))
    pts = [(80, 400, 240, 1.0), (420, 360, 180, 0.76), (680, 336, 136, 0.58), (860, 322, 104, 0.45)]
    arms = [H.pylon(f, x, y, h, s) for x, y, h, s in pts]
    for a, b in zip(arms, arms[1:]):
        for p, q in zip(a, b): H.wire(f, p, q, 26, INK, 2)
    for k, x in enumerate((540, 760)): H.spruce(f, x, 420, 110 - 20 * k)
    H.red_house(f, 960, 420, 190, 110)
    # the ground cut open: soil layers, the pipes in their insulation
    f.rect(0, 420, 1200, 180, grad(f, "fy27h-soil", SAND, GRAIN, y1=420, y2=600))
    f.rect(0, 420, 1200, 14, GOOD, None)
    for k in range(60): f.circle(rnd(k, 3) * 1200, 446 + rnd(k, 9) * 150, 2 + 3 * rnd(k, 5), SAND_DARK if k % 2 else GRAIN)
    f.line(0, 420, 1200, 420, INK, 3)
    def pipe(y, colour, x_end):
        f.rect(0, y - 30, x_end, 60, grad(f, f"fy27h-case{y}", IRON, INK, horizontal=False), INK, 3)       # the outer casing
        f.rect(0, y - 24, x_end, 48, SAND_LIGHT, None)                                                     # the thick foam insulation
        for x in range(12, x_end, 26): f.circle(x, y - 12 + (x // 26 % 2) * 22, 3, SAND_DARK)
        f.rect(0, y - 9, x_end, 18, colour, INK, 2)                                                        # the steel pipe and its water
    pipe(486, HOT, 1010); pipe(556, COLD, 1060)
    for x, y0, colour in ((1010, 486, HOT), (1060, 556, COLD)):
        f.rect(x - 30, 420, 60, y0 - 420 + 30, SAND_LIGHT, INK, 3)
        f.rect(x - 9, 420, 18, y0 - 420 + 9, colour, INK, 2)
    # the cut ends: round cross-sections show the layers
    for y, colour in ((486, HOT), (556, COLD)):
        f.circle(0, y, 30, IRON, INK, 3); f.circle(0, y, 24, SAND_LIGHT); f.circle(0, y, 9, colour, INK, 2)
    return f.svg()


def wire(f, x1, y1, x2, y2, sag=10, w=2):
    """A sagging power line between two points (a quadratic curve)."""
    return f.path(f"M{n(x1)},{n(y1)} Q{n((x1 + x2) / 2)},{n((y1 + y2) / 2 + 2 * sag)} {n(x2)},{n(y2)}", stroke=INK, w=w)


def longer(tex):
    """True when the page language's label is clearly longer than the Finnish one (en "distribution network" for
    "jakeluverkko"): such a label gets its own place or size, and the Finnish figure stays as it was reviewed."""
    return visible_len(translate(tex)) > visible_len(tex)


def pylon(f, cx, base=206, top=112):
    """A lattice tower with two cross arms."""
    f.path(f"M{n(cx - 20)},{base} L{n(cx - 5)},{top} L{n(cx + 5)},{top} L{n(cx + 20)},{base}", stroke=INK, w=2.5)
    for y, hw in ((172, 14), (140, 10)):
        f.line(cx - hw, y, cx + hw, y, INK, 1.5)
    f.line(cx - 13, 172, cx + 10, 140, INK, 1.5); f.line(cx + 13, 172, cx - 10, 140, INK, 1.5)
    f.line(cx - 30, 124, cx + 30, 124, INK, 3)
    for dx in (-26, 26):
        f.line(cx + dx, 124, cx + dx, 132, INK, 2.5)


def grid():
    f = Fig("fy27-grid", 332, "Kaavakuva sähköverkon reitistä voimalaitokselta kotiin. Vasemmalta oikealle: voimalaitos ja muuntaja, joka nostaa "
            "jännitteen; kantaverkon voimalinja (110–400 kV); sähköasema, jonka muuntaja laskee jännitteen 20 kV:iin; jakeluverkon pylväät (20 kV); "
            "pylväsmuuntaja, joka laskee jännitteen 0,4 kV:iin; ja koti (pistorasiassa 230 V). Alla oranssi nuoli kuvaa energian kulkua "
            "voimalaitokselta kotiin. Kuva ei ole mittakaavassa.")
    g = 206
    f.line(12, g, 588, g, MUTED, 2)
    # power plant with chimney and smoke
    f.rect(30, 150, 76, 56, ALUMINIUM, INK, 2.5)
    f.rect(44, 96, 16, 54, IRON, INK, 2.5)
    f.add(f'<ellipse cx="58" cy="82" rx="14" ry="9" fill="{GLASS}" stroke="{RULE}" stroke-width="1.5"/>'
          f'<ellipse cx="72" cy="66" rx="12" ry="8" fill="{GLASS}" stroke="{RULE}" stroke-width="1.5"/>')
    f.rect(76, 166, 18, 22, WHITE, INK, 2)
    # step-up transformer: a box with two coils
    f.rect(118, 172, 34, 34, IRON, INK, 2.5)
    f.circle(130, 189, 8, "none", WHITE, 2); f.circle(141, 189, 8, "none", WHITE, 2)
    wire(f, 106, 189, 118, 189, 0)                      # the generator feeds the transformer, never the line
    # transmission line, two pylons
    pylon(f, 190); pylon(f, 300)
    # one circuit, hanging from the insulators (never tied to the steel)
    wire(f, 152, 178, 164, 132, 1); wire(f, 164, 132, 216, 132, 5); wire(f, 216, 132, 274, 132, 6)
    wire(f, 274, 132, 326, 132, 5); wire(f, 326, 132, 384, 155, 5)
    # substation: fence and transformer
    f.rect(372, 164, 54, 42, GLASS, INK, 2.5)
    f.rect(381, 172, 34, 34, IRON, INK, 2.5)
    f.circle(393, 189, 8, "none", WHITE, 2); f.circle(404, 189, 8, "none", WHITE, 2)
    for x in (384, 414):                                # two bushings: the two voltages never share a conductor
        f.line(x, 164, x, 154, INK, 2.5); f.line(x - 4, 153, x + 4, 153, INK, 3)
    # distribution poles
    for px in (452, 500):
        f.line(px, 206, px, 142, INK, 4); f.line(px - 14, 150, px + 14, 150, INK, 3)
    wire(f, 414, 155, 452, 150, 5); wire(f, 452, 150, 500, 150, 8)
    # the pole transformer: 20 kV down to 0,4 kV before the house
    f.line(491, 150, 491, 161, INK, 2); f.rect(484, 161, 24, 24, IRON, INK, 2)
    f.circle(492, 173, 6, "none", WHITE, 1.5); f.circle(500, 173, 6, "none", WHITE, 1.5)
    wire(f, 508, 177, 528, 184, 2)
    # house
    f.rect(528, 172, 54, 34, SAND_LIGHT, INK, 2.5)
    f.path("M520,174 L555,142 L590,174 Z", HOT_LIGHT, INK, 2.5)
    f.rect(536, 182, 14, 24, WHITE, INK, 2); f.rect(558, 182, 16, 14, GLASS, INK, 2)
    # voltage labels above
    f.tex(245, 62, r"110\text{–}400\,\text{kV}", "middle", w=170)
    f.tex(476, 116, r"20\,\text{kV}", "middle", w=100)
    f.tex(556, 62, r"0{,}4\,\text{kV}", "middle", w=100)
    if longer(r"\text{muuntaja}"): f.tex(132, 100.5, r"\text{muuntaja}", "middle", size=20, w=110)
    else: f.tex(130, 100.5, r"\text{muuntaja}", "middle", w=90)
    f.line(130, 118, 130, 171, MUTED, 1.5, "4 4")
    f.line(556, 82, 556, 130, RULE, 1.5, "5 5")
    # names below
    f.tex(88, 262, r"\text{voimalaitos}", "middle", w=140)
    f.tex(250, 262, r"\text{kantaverkko}", "middle", w=150)
    f.tex(400, 296, r"\text{sähköasema}", "middle", w=150)
    if longer(r"\text{jakeluverkko}"):       # two lines, e.g. "distribution" over "network"
        first, _, rest = translate(r"\text{jakeluverkko}")[6:-1].partition(" ")
        f.tex(530, 254, r"\text{" + first + "}", "middle", size=22, w=136); f.tex(530, 280, r"\text{" + rest + "}", "middle", size=22, w=96)   # clear of "substation" below left
    else: f.tex(520, 262, r"\text{jakeluverkko}", "middle", w=140)
    # the energy flow underneath, to scale of nothing: a schematic arrow
    f.block_arrow(30, 228, 570, 228, HEAT, 14, 30, 26)
    return f.svg()


def district():
    f = Fig("fy27-district", 320, "Kaavakuva kaukolämmön kierrosta. Vasemmalla lämpölaitos, oikealla koti. Punainen menoputki vie kuumaa vettä "
            "kotiin ja sininen paluuputki tuo jäähtyneen veden takaisin. Putket ovat yhteisen eristeen sisällä. Oranssit nuolet "
            "osoittavat, että eristeestäkin pääsee vähän lämpöä maahan. Kuva ei ole mittakaavassa.")
    f.rect(20, 124, 86, 80, ALUMINIUM, INK, 2.5)
    f.rect(34, 80, 16, 44, IRON, INK, 2.5)
    f.add(f'<ellipse cx="46" cy="66" rx="14" ry="9" fill="{GLASS}" stroke="{RULE}" stroke-width="1.5"/>')
    f.rect(64, 150, 30, 54, HOT, INK, 2.5)
    f.path("M492,128 L546,84 L600,128 Z", HOT_LIGHT, INK, 2.5)
    f.rect(500, 128, 90, 76, SAND_LIGHT, INK, 2.5)
    f.rect(512, 140, 22, 26, GLASS, INK, 2)
    # radiator inside the house
    f.rect(548, 144, 32, 52, WHITE, INK, 2)
    for x in (556, 564, 572): f.line(x, 148, x, 192, HOT, 3)
    # the insulation shell around both pipes, then the pipes
    f.rect(106, 120, 394, 78, SAND_LIGHT, INK, 2.5, 8)
    f.rect(106, 138, 394, 14, HOT, INK, 2)
    f.rect(106, 166, 394, 14, COLD, INK, 2)
    for x, d, c in ((300, 1, HOT), (300, -1, COLD)):
        y = 145 if d == 1 else 173
        f.path(f"M{x + 12 * d},{y} L{x - 7 * d},{y - 8} L{x - 7 * d},{y + 8} Z", WHITE, INK, 1.5)
    # losses: small arrows through the insulation into the ground
    for x in (180, 420):
        f.block_arrow(x, 204, x, 236, HEAT, 8, 20, 14)
    f.tex(444, 224, r"\text{häviö}", "start", w=100)
    if longer(r"\text{menovesi}"):           # side by side with "eriste" it would read as one phrase: a leader to the red pipe
        f.tex(196, 94, r"\text{menovesi}", "middle", w=150); f.line(196, 108, 196, 137, MUTED, 1.5)
    else: f.tex(250, 94, r"\text{menovesi}", "middle", w=160)
    f.tex(250, 268, r"\text{paluuvesi}", "middle", w=170)
    ex = 404 if longer(r"\text{eriste}") else 376
    f.tex(ex, 94, r"\text{eriste}", "middle", w=130 if ex != 376 else 90)
    f.line(ex, 108, ex, 124, MUTED, 1.5)
    f.tex(16, 262, r"\text{lämpölaitos}", "start", w=146)   # clear of the left edge in every language (teacher 2026-11-11)
    f.tex(545, 262, r"\text{koti}", "middle", w=80)
    return f.svg()


def storage():
    f = Fig("fy27-storage", 300, "Kaavakuva kolmesta energiavarastosta. Vasemmalla akku, jossa energia on kemiallista. Keskellä pumppuvoimala: "
            "ylempi allas, alempi allas ja niitä yhdistävä putki, jossa on kone (ympyrä). Oikealla lämpövarasto, eristetty säiliö täynnä kuumaa vettä. "
            "Kuva ei ole mittakaavassa.")
    f.defs_add(f'<linearGradient id="fy27-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/><stop offset="1" stop-color="{WATER}"/></linearGradient>')
    f.defs_add(f'<linearGradient id="fy27-hot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HOT_LIGHT}"/><stop offset="1" stop-color="{HOT}"/></linearGradient>')
    # battery
    f.rect(60, 100, 80, 110, GLASS, INK, 3, 8)
    f.rect(84, 88, 32, 12, INK, None, 2)
    f.rect(70, 150, 60, 50, GOOD_LIGHT, GOOD, 2, 4)
    f.line(100, 112, 100, 132, INK, 3); f.line(90, 122, 110, 122, INK, 3)
    f.line(90, 138, 110, 138, INK, 3)
    # pumped storage: upper and lower reservoir, slope and pipe
    f.path("M220,110 L330,110 L330,206 L186,206 Z", SAND, INK, 2.5)
    f.path("M220,110 L300,110 L300,128 L214,128 Z", "url(#fy27-water)", INK, 2)
    f.rect(190, 190, 72, 16, "url(#fy27-water)", INK, 2)
    f.line(290, 128, 290, 190, INK, 4); f.line(290, 190, 262, 198, INK, 4)
    f.circle(290, 160, 9, "none", INK, 3)
    # heat store: an insulated tank
    f.rect(420, 92, 100, 118, SAND_LIGHT, INK, 3, 14)
    f.rect(430, 102, 80, 98, "url(#fy27-hot)", INK, 2, 8)
    f.line(470, 82, 470, 92, INK, 4); f.line(470, 210, 470, 222, INK, 4)
    f.tex(100, 267, r"\text{akku}", "middle", w=90)
    f.tex(282, 267, r"\text{pumppuvoimala}", "middle", w=180)   # centred in its panel, clear of the divider (teacher 2026-11-11)
    f.tex(470, 267, r"\text{lämpövarasto}", "middle", w=190)
    f.tex(100, 40, r"\text{kemiallinen}", "middle", w=150)
    if translate(r"\text{potentiaali-}") != r"\text{potentiaali-}":   # a language without the hyphenated compound: one line
        f.tex(283, 40, r"\text{potentiaali-}" + r"\ " + r"\text{energia}", "middle", w=190)
    else:
        f.tex(283, 28.5, r"\text{potentiaali-}", "middle", w=190)
        f.tex(283, 56.5, r"\text{energia}", "middle", w=190)
    f.tex(470, 40, r"\text{lämpö}", "middle", w=100)
    f.tex(251, 92.5, r"\text{yläallas}", "middle", w=110)
    if longer(r"\text{alaallas}"): f.tex(244, 226, r"\text{alaallas}", "middle", w=116)
    else: f.tex(231, 224.5, r"\text{alaallas}", "middle", w=110)
    f.line(184, 20, 184, 280, RULE, 2, "6 6"); f.line(380, 20, 380, 280, RULE, 2, "6 6")
    return f.svg()


def lamp_grad(f, gid, x0, x1, c0, c1):
    """A horizontal gradient along the flow (a copy of fy2-4's grad, the energy-flow model)."""
    f.defs_add(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x1}" y2="0">'
               f'<stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>')
    return f"url(#{gid})"


def lamp_flow(f, tag, x0, ytop, H, eta, xs, xend, yloss):
    """The three arrows of an energy-flow diagram drawn as fy2-4/lamp (a copy of its flow, without the device box):
    grey input of thickness H from x0 to the split at xs, green useful arrow (eta * H) on the top edge to xend, orange
    loss arrow ((1 - eta) * H) bending down so that its top edge is at yloss."""
    Ta, Th = H * eta, H * (1 - eta)
    tip = xend + 30
    gi = lamp_grad(f, f"{tag}-in", x0, xs, RULE_LIGHT, RULE)
    go = lamp_grad(f, f"{tag}-ok", xs, tip, GOOD_LIGHT, GOOD)
    gl = lamp_grad(f, f"{tag}-loss", xs, tip, HEAT_LIGHT, HEAT)
    e = 8
    f.path(f"M{x0},{ytop} L{xs},{ytop} L{xs},{ytop + H} L{x0},{ytop + H} Z", fill=gi, stroke=INK, w=2)
    f.path(f"M{xs},{ytop} L{xend},{ytop} L{xend},{ytop - e} L{tip},{n(ytop + Ta / 2)} L{xend},{n(ytop + Ta + e)} L{xend},{n(ytop + Ta)} L{xs},{n(ytop + Ta)} Z",
           fill=go, stroke=INK, w=2)
    cx = xs + 90
    f.path(f"M{xs},{n(ytop + Ta)} C{cx},{n(ytop + Ta)} {xs + 30},{yloss} {cx + 40},{yloss} L{xend},{yloss} L{xend},{yloss - e} L{tip},{n(yloss + Th / 2)} "
           f"L{xend},{n(yloss + Th + e)} L{xend},{n(yloss + Th)} L{cx + 40},{n(yloss + Th)} C{xs + 30},{n(yloss + Th)} {cx},{ytop + H} {xs},{ytop + H} Z",
           fill=gl, stroke=INK, w=2)


def sankey():
    """Redrawn in the energy-flow style of fy2-4/lamp (teacher 2026-11-11, illustration audit group C): grey energy
    sent, green delivered, orange lost as heat; the widths stay to scale (the energy sent is 80 units in both)."""
    f = Fig("fy27-sankey", 330, "Energiavirtakuva mittakaavassa. Ylhäällä sähköverkko: lähtevästä energiasta 96 % tulee perille ja 4 % häviää. "
            "Alhaalla kaukolämpöverkko: 91 % tulee perille ja 9 % häviää. Virran leveys on verrannollinen energiaan; lähtevän energian "
            "leveys on molemmissa sama.")
    H = 80.0
    def flow(yc, share_lost, name):
        top = yc - H / 2; bot = yc + H / 2
        hd, hl = H * (1 - share_lost), H * share_lost
        x0, xs, xend = 150, 270, 470
        yloss = bot + 26 - hl
        f.tex(12, top - 20, name, "start", w=200)
        lamp_flow(f, f"fy27s{round(share_lost * 100)}", x0, top, H, 1 - share_lost, xs, xend, yloss)
        f.tex(x0 - 10, yc, r"100\,\%", "end", w=90)
        f.tex(xend + 40, top + hd / 2, f"{round((1 - share_lost) * 100)}" + r"\,\%", "start", GOOD, w=80)
        f.tex(xend + 40, yloss + hl / 2, f"{round(share_lost * 100)}" + r"\,\%", "start", w=70)
    flow(92, 0.04, r"\text{sähkö}")
    flow(250, 0.09, r"\text{kaukolämpö}")
    return f.svg()


# Kuvavaihtoehdot (work queue 61.6): Ennuste 1 (how much of the fed-in electricity is lost) as energy-flow arrows to scale, and Käsite 1 (two district-heating
# pipes) as two cross-sections. The same frame in every option; only the loss arrow (or the heat arrows) differs.
def _loss_option(fid, label, lost):
    f = Fig(fid, 300, label)
    ytop, H, x0, xs, xend = 56, 100, 150, 270, 470
    yloss = ytop + H + 20
    lamp_flow(f, fid, x0, ytop, H, 1 - lost, xs, xend, yloss)
    f.tex(x0 - 10, ytop + H / 2, r"\text{syötetty}", "end", w=130)
    f.tex(xend - 90, ytop - 26, r"\text{perille}", "middle", GOOD, w=130)
    f.tex(xend + 20, yloss + H * lost / 2 + 24, r"\text{häviö}", "start", w=100)
    return f.svg()


_LOSS = "Energiavirtakuvio mittakaavassa: verkkoon syötetty energia on harmaa nuoli vasemmalla; oikealle jatkuvat vihreä perille tulevan energian nuoli ja oranssi häviön nuoli, ja nuolten paksuudet ovat suhteessa energioihin. "


def opt_loss_01():
    return _loss_option("fy27-ol01", _LOSS + "Häviön nuoli on lähes näkymättömän ohut: noin tuhannesosa syötetystä energiasta.", 0.001)


def opt_loss_4():
    return _loss_option("fy27-ol4", _LOSS + "Häviön nuoli on ohut: noin kaksikymmentäviidesosa syötetystä energiasta.", 0.04)


def opt_loss_25():
    return _loss_option("fy27-ol25", _LOSS + "Häviön nuoli on neljäsosa syötetyn energian nuolen paksuudesta.", 0.25)


def opt_loss_50():
    return _loss_option("fy27-ol50", _LOSS + "Häviön nuoli on puolet syötetyn energian nuolen paksuudesta, ja perille tulevan energian nuoli on yhtä paksu.", 0.5)


def _pipe_option(fid, label, thin_len, thick_len):
    """Two cross-sections of a district-heating pipe: hot water, steel wall and insulation (thin on the left, thick on the right); heat arrows out through the insulation, long = more heat."""
    f = Fig(fid, 300, label)
    cy = 138
    for cx, outer, L, name in ((150, 52, thin_len, "ohut eriste"), (450, 88, thick_len, "paksu eriste")):
        f.circle(cx, cy, outer, SAND_LIGHT, INK, 2.5)
        f.circle(cx, cy, 44, IRON, INK, 2.5)
        f.circle(cx, cy, 36, HEAT_LIGHT, None)
        if L:
            for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                r0 = outer + 5
                f.arrow(cx + sx * r0 * 0.7071, cy + sy * r0 * 0.7071, cx + sx * (r0 + L) * 0.7071, cy + sy * (r0 + L) * 0.7071, HEAT, 4, 15)
        f.tex(cx, 276, r"\text{" + name + "}", "middle", w=240)
    return f.svg()


_PIPE = "Kaavakuva kahdesta kaukolämpöputken poikkileikkauksesta: sisällä kuuma vesi, sen ympärillä teräsputki ja ulommaisena eristekerros. Vasemmalla putkessa on ohut eriste ja oikealla paksu eriste. "


def opt_pipe_thin():
    return _pipe_option("fy27-op-thin", _PIPE + "Ohuen eristeen putkesta lähtee ympäristöön pitkät lämpönuolet, paksun eristeen putkesta lyhyet.", 56, 22)


def opt_pipe_thick():
    return _pipe_option("fy27-op-thick", _PIPE + "Paksun eristeen putkesta lähtee ympäristöön pitkät lämpönuolet, ohuen eristeen putkesta lyhyet.", 22, 56)


def opt_pipe_same():
    return _pipe_option("fy27-op-same", _PIPE + "Kummastakin putkesta lähtee ympäristöön yhtä pitkät lämpönuolet.", 40, 40)


def opt_pipe_none():
    return _pipe_option("fy27-op-none", _PIPE + "Kummastakaan putkesta ei lähde ympäristöön lämpönuolia.", 0, 0)

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import ALUMINIUM, HOT, INK, IRON, RULE, n


def _wave(f, x, y, h):
    f.path(f"M{n(x)},{n(y)} q-9,{n(-h/6)} 0,{n(-h/3)} t0,{n(-h/3)} t0,{n(-h/3)}", stroke=HOT, w=3.5)
    f.path(f"M{n(x)},{n(y-h-14)} l-7,13 h14 Z", HOT)
def lines():
    f = _fl.Fig("d2-lines", 620, "Kaaviokuva, ei mittakaavassa: kaksi voimalinjaa, joissa on samanlainen johdin, siirtää saman tehon P. Ylemmässä jännite "
            "on pieni ja sähkövirta suuri (leveä nuoli), ja johdin lämpenee paljon (monta lämpönuolta). Alemmassa "
            "jännite on suuri ja sähkövirta pieni (kapea nuoli), ja johdin lämpenee vähän (yksi lämpönuoli).")
    f.tex(300, 24, r"\text{sama siirretty teho } P", "middle", size=28)
    for k, (top, wid, waves, t1, t2) in enumerate(((70, 46, 5, r"\text{pieni jännite, suuri virta}", r"\text{johdin lämpenee paljon}"),
                                                   (370, 12, 1, r"\text{suuri jännite, pieni virta}", r"\text{johdin lämpenee vähän}"))):
        yw = top + 120
        f.tex(300, top, t1, "middle")
        f.rect(20, yw - 45, 100, 90, ALUMINIUM, INK, 2.5, 8); f.tex(70, yw, r"\text{lähde}", "middle", size=24)
        f.rect(480, yw - 45, 100, 90, "#eef5f9", INK, 2.5, 8); f.tex(530, yw, r"\text{käyttö}", "middle", size=24)
        f.line(120, yw, 480, yw, IRON, 8)
        f.block_arrow(150, yw + 40, 450, yw + 40, INK, wid / 2 + 4, wid + 6, 30)
        f.tex(300, yw + 40 + wid / 2 + 26, r"\text{virta } I", "middle")
        for i in range(waves):
            x = 300 if waves == 1 else 170 + i * 65
            _wave(f, x, yw - 12, 48)
        f.tex(300, yw + wid / 2 + 100, t2, "middle", HOT)
    f.line(20, 340, 580, 340, RULE, 2, "8 6")
    return f.svg()


def grid_errors():
    """Task figure: two routes, electricity and heat, with two deliberate errors (a step-down after the plant, no return pipe)."""
    f = Fig("fy27-errors", 560, "Kaavio, jossa on kaksi reittiä. Sähkön reitti: voimalaitos, sitten muuntaja, joka laskee jännitteen, "
            "sitten 400 kV:n voimalinja, sitten muuntajat, jotka laskevat jännitteen vaiheittain, ja lopuksi koti, 230 V. Lämmön reitti: "
            "lämpölaitos, sitten putki, jossa on kuumaa vettä, ja koti.")
    def box(cx, y, h, *lines, fill=WHITE):
        f.rect(cx - 132, y, 264, h, fill, INK, 2.5, rx=8)
        for k, t in enumerate(lines): f.tex(cx, y + h / 2 + (k - (len(lines) - 1) / 2) * 28, t, "middle", w=258, size=22)
    def down(cx, y1, y2): f.arrow(cx, y1, cx, y2, INK, 3, 13)
    f.tex(150, 22, r"\text{sähkön reitti}", "middle", w=220); f.tex(450, 22, r"\text{lämmön reitti}", "middle", w=220)
    L, R = 150, 450
    box(L, 46, 54, r"\text{voimalaitos}"); down(L, 100, 128)
    box(L, 128, 84, r"\text{muuntaja}", r"\text{laskee jännitteen}"); down(L, 212, 240)
    box(L, 240, 54, r"\text{voimalinja } 400\,\text{kV}"); down(L, 294, 322)
    box(L, 322, 112, r"\text{muuntajat}", r"\text{laskevat jännitteen}", r"\text{vaiheittain}"); down(L, 434, 462)
    box(L, 462, 70, r"\text{koti } 230\,\text{V}", fill=SAND_LIGHT)
    box(R, 46, 54, r"\text{lämpölaitos}")
    f.arrow(R - 40, 100, R - 40, 462, HOT, 7, 24)
    f.tex(R - 28, 260, r"\text{putki}", "start", w=150, size=22); f.tex(R - 28, 292, r"\text{kuuma vesi}", "start", w=160, size=22)
    box(R, 462, 70, r"\text{koti}", fill=SAND_LIGHT)
    return f.svg()


FIGURES = {"grid-errors": grid_errors, "lines": lines, "hero": hero, "grid": grid, "district": district, "storage": storage, "sankey": sankey,
           "opt-loss-01": opt_loss_01, "opt-loss-4": opt_loss_4, "opt-loss-25": opt_loss_25, "opt-loss-50": opt_loss_50,
           "opt-pipe-thin": opt_pipe_thin, "opt-pipe-thick": opt_pipe_thick, "opt-pipe-same": opt_pipe_same, "opt-pipe-none": opt_pipe_none}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "grid-errors": "safe: two routes with two deliberate errors drawn as if correct, no marks on them",
    "sankey": "safe: shows only the shares 96/4 % and 91/9 %, no energies",
    "opt-loss-01": "safe: one option of Ennuste 1 (loss arrow 0,1 % of the energy fed in), no verdict",
    "opt-loss-4": "safe: one option of Ennuste 1 (loss arrow 4 %), no verdict",
    "opt-loss-25": "safe: one option of Ennuste 1 (loss arrow 25 %), no verdict",
    "opt-loss-50": "safe: one option of Ennuste 1 (loss arrow 50 %), no verdict",
    "opt-pipe-thin": "safe: one option of Käsite 1 (long heat arrows from the thin-insulated pipe), no verdict",
    "opt-pipe-thick": "safe: one option of Käsite 1 (long heat arrows from the thick-insulated pipe), no verdict",
    "opt-pipe-same": "safe: one option of Käsite 1 (equal heat arrows), no verdict",
    "opt-pipe-none": "safe: one option of Käsite 1 (no heat arrows), no verdict",
}
