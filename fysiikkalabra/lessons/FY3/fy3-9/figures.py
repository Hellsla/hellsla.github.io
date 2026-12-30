"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy3-9` writes them into lesson.md."""
import math
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, GLASS, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, \
    ALUMINIUM, IRON, WATER, fi, bounce_speed
import herolib as H


def star(f, cx, cy, r=8):
    """A small four-pointed hit mark."""
    q = r * 0.3
    pts = [(cx, cy - r), (cx + q, cy - q), (cx + r, cy), (cx + q, cy + q), (cx, cy + r), (cx - q, cy + q), (cx - r, cy), (cx - q, cy - q)]
    return f.path("M" + " L".join(f"{x:g},{y:g}" for x, y in pts) + " Z", fill=INK)


def fade(f, T):
    """Animated (work queue 8f): the marks that belong to the still's one moment (velocity arrows, hit marks) are
    gone while the particles run, and back at the loop's end; the still is unchanged."""
    return f.motion([(0, 0, 0, 0, 1), (0.03, 0, 0, 0, 0), (0.97, 0, 0, 0, 0), (1, 0, 0, 0, 1)], T)


def particle(f, x, y, vx, vy, length, color=HOT, run=None):
    """run = (box, vx, vy, period): the particle (not its arrow) bounces about in box while the figure plays."""
    if run: f.drift(x, y, run[0], run[1], run[2], run[3], 6.5)
    f.circle(x, y, 6.5, color)
    if run: f.end()
    L = math.hypot(vx, vy)
    ux, uy = vx / L, vy / L
    if run: fade(f, run[3])
    f.arrow(x + ux * 8, y + uy * 8, x + ux * (8 + length), y + uy * (8 + length), HEAT, 2.5, 10)
    if run: f.end()


def micro_boyle():
    f = Fig("fy39-micro", 332, "Mikromalli Boylen laista, kaaviokuva. Vasemmalla sylinterissä on kahdeksan kaasuhiukkasta "
            "tilavuudessa V ja paineessa p. Oikealla samat kahdeksan hiukkasta on puristettu mäntää painamalla puoleen "
            "tilavuuteen V/2 samassa lämpötilassa. Nopeusnuolet ovat yhtä pitkät, mutta männän ja pohjan osumamerkkejä "
            "on kaksi kertaa niin monta, joten paine on 2p. Kaasutilan korkeudet ovat suhteessa 2 : 1.", anim=True)
    dy = 14
    T = 8.0
    # one bounce pattern per particle: (k along x, k along y in the big cylinder); the squeezed one has twice the y-bounces at the same speed
    ks = [(1, 2), (2, 1), (1, 1), (2, 2), (1, 2), (2, 1), (3, 1), (1, 1)]
    signs = [(-1, 1), (1, -1), (1, 1), (-1, -1), (-1, 1), (1, -1), (1, 1), (1, -1)]
    # (x offset in cylinder, y in cylinder, direction): left cylinder, gas 30..250 -> 220 high; right one is squeezed to 110 high
    parts = [(28, 56, -20, 7), (75, 44, 20, -7), (125, 60, 18, 10), (52, 120, -2, -8), (100, 110, -9, 10),
             (145, 144, 5, -12), (30, 176, 20, 8), (118, 180, 20, -4)]
    for x0, top, name, hits_top, hits_bot in ((40, 30, "V", [38, 138], [60, 140]), (330, 140, "V/2", [23, 66, 110, 146], [23, 83, 108, 146])):
        h = 250 - top
        f.rect(x0, top + dy, 160, h, GLASS)
        f.path(f"M{x0},{14 + dy} V{250 + dy} H{x0 + 160} V{14 + dy}", stroke=INK, w=3)
        f.rect(x0 + 3, top - 14 + dy, 154, 14, ALUMINIUM, INK, 2)
        f.line(x0 + 80, 6 + dy, x0 + 80, top - 14 + dy, INK, 4)
        f.line(x0 + 55, 6 + dy, x0 + 105, 6 + dy, INK, 5, cap="round")
        scale = h / 220
        # the room of the particles' centres: the gas space less a particle radius; the squeezed one gets 3.25 px more each way
        # so that both cylinders' y-room is exactly 207 : 103.5 and the speeds can be equal (drift_track)
        pad = 0 if top == 30 else 3.25
        box = (x0, top + dy - pad, x0 + 160, 250 + dy + pad)
        for (px, py, vx, vy), (kx, ky), (sx, sy) in zip(parts, ks, signs):
            y = top + 12 + (py - 30) * scale if top != 30 else py + 0
            run = (box, sx * bounce_speed(160, T, kx, 6.5), sy * bounce_speed(box[3] - box[1], T, ky * (1 if top == 30 else 2), 6.5), T)
            particle(f, x0 + px, y + dy, vx, vy, 20, run=run)
        fade(f, T)
        for hx in hits_top:
            star(f, x0 + hx, top + 7 + dy)
        for hx in hits_bot:
            star(f, x0 + hx, 243 + dy)
        f.end()
    star(f, 222, 52 + dy)
    f.tex(238, 52 + dy, r"\text{osuma}", "start")
    f.line(218, 200 + dy, 296, 200 + dy, MUTED, 4)
    f.arrow(218, 200 + dy, 316, 200 + dy, HEAT, 4, 18)
    f.tex(267, 172 + dy, r"T\ \text{vakio}", "middle")
    f.tex(120, 290 + dy, r"V\ \text{ja}\ p", "middle")
    f.tex(410, 290 + dy, r"V/2\ \text{ja}\ 2p", "middle")
    return f.svg()


K = 2000.0   # pV in kPa ml


def boyle_graphs():
    f = Fig("fy39-boyle", 580, "Kaksi kuvaajaa samoista mittauksista, mittakaavassa, kun pV = 2000 kPa·ml. Ylhäällä paine "
            "tilavuuden funktiona on laskeva kaari; mittauspisteet V = 10, 15, 20, 30 ja 40 ml ovat kaarella. Alhaalla "
            "paine tilavuuden käänteisluvun 1/V funktiona on origon kautta kulkeva suora, jonka kulmakerroin on pV.")
    vs = [10, 15, 20, 30, 40]
    a = Axes(f, (96, 250), (430, 76), x=(0, 45), y=(0, 250), xticks=[10, 20, 30, 40], yticks=[50, 100, 150, 200, 250],
             xlabel=r"V\ (\text{ml})", ylabel=r"p\ (\text{kPa})")
    a.curve(lambda v: K / v, 8, 45, WATER, 3.5, 160)
    for v in vs:
        a.point(v, K / v)
    f.tex(a.X(45) + 10, a.Y(K / 45) - 4, r"\text{kaari}", "start", WATER)
    b = Axes(f, (96, 520), (430, 346), x=(0, 0.12), y=(0, 250), xticks=[0.04, 0.08, 0.12],
             yticks=[50, 100, 150, 200, 250], xlabel=r"1/V\ (\text{1/ml})", ylabel=r"p\ (\text{kPa})",
             xfmt=lambda v: fi(v, 2))
    b.line([(0, 0), (0.12, K * 0.12)], WATER, 3.5)
    for v in vs:
        b.point(1 / v, K / v)
    f.tex(b.X(0.12) + 10, b.Y(K * 0.12) + 22, r"\text{suora}", "start", WATER)
    return f.svg()


def absolute_zero():
    f = Fig("fy39-kelvin", 640, "Kuvaajat mittakaavassa, kun T on 0–400 K. Ylhäällä kaasun tilavuus vakiopaineessa, "
            "alhaalla kaasun paine vakiotilavuudessa kelvinlämpötilan funktiona. Mittauspisteet välillä 253–373 K "
            "ovat suoralla. Suoran katkoviivalla piirretty jatke kulkee origon kautta: tilavuus tai paine olisi nolla "
            "absoluuttisessa nollapisteessä 0 K eli −273 °C.")
    ts = [253, 283, 313, 343, 373]
    for (y0, y1, ymax, yt, ylab, k, yf, tag) in (
            (240, 76, 3.2, [1, 2, 3], r"V\ (\textsf{l})", 2 / 273.15, lambda v: fi(v), "a"),
            (556, 396, 160, [50, 100, 150], r"p\ (\text{kPa})", 101 / 273.15, lambda v: fi(v), "b")):
        ax = Axes(f, (96, y0), (430, y1), x=(0, 400), y=(0, ymax), xticks=[100, 200, 300, 400], yticks=yt,
                  xlabel=r"T\ (\text{K})", ylabel=ylab, yfmt=yf, origin_label=False)
        f.tex(ax.x0, y0 + 24, r"0", "middle")
        f.tex(ax.x0, y0 + 58, r"-273^\circ\text{C}", "middle", MUTED)
        ax.line([(0, 0), (253, k * 253)], MUTED, 3, "10 8")
        ax.line([(253, k * 253), (373, k * 373)], WATER, 3.5)
        for t in ts:
            ax.point(t, k * t, WATER)
        f.tex(ax.X(105), ax.Y(k * 105) - 24, r"\text{jatke}", "middle", MUTED, bg=True)
    return f.svg()


def iso_processes():
    f = Fig("fy39-iso", 412, "Kaksi tilanmuutosta, kaaviokuva. Vasemmalla isobaarinen: sylinterin mäntää kuormittaa "
            "vakiopainoinen kappale, joten kaasun lämmetessä lämpötilasta T₁ lämpötilaan T₂ mäntä nousee ja tilavuus "
            "kasvaa V₁:stä V₂:een; hiukkasten nopeusnuolet ovat pidempiä. Oikealla isokoorinen: jäykän, suljetun "
            "astian tilavuus V pysyy samana, ja kaasun lämmetessä paineenmittarin viisari kääntyy suuremman paineen "
            "p₂ kohdalle. Lämpö Q tulee kaasuun ulkopuolelta: oranssi nuoli lämmitettävän (T₁) astian alla osoittaa astian pohjaan.")
    base, wall_top = 340, 110
    f.tex(150, 26, r"\text{isobaarinen}", "middle")
    f.tex(450, 26, r"\text{isokoorinen}", "middle")
    f.line(300, 12, 300, 400, RULE, 2, "8 6")
    pos = [(0.0, 0.1, 1, 0.4), (0.95, 0.2, -1, 0.6), (0.45, 0.5, 0.5, -1), (1.0, 0.8, -1, -0.5), (0.05, 0.9, 1, -0.3)]

    def fill(x, w, h, length, col, gas):
        f.rect(x, base - h, w, h, gas)
        for ux, uy, vx, vy in pos:
            px = x + 14 + ux * (w - 28)
            py = base - h + 14 + uy * (h - 28)
            particle(f, px, py, vx, vy, length, col)

    # isobaric: cold at x 30, hot at x 170; gas heights 70 and 105 (V proportional to T: 300 K and 450 K)
    for x, h, length, gas, tn, vn in ((30, 90, 12, COLD_LIGHT, "T_1", "V_1"), (170, 135, 22, HOT_LIGHT, "T_2", "V_2")):
        w = 90
        fill(x, w, h, length, COLD if h == 90 else HOT, gas)
        f.path(f"M{x},{wall_top} V{base} H{x + w} V{wall_top}", stroke=INK, w=3)
        top = base - h
        f.rect(x + 3, top - 12, w - 6, 12, ALUMINIUM, INK, 2)
        f.rect(x + 15, top - 40, w - 30, 28, IRON, INK, 2.5, 3)
        f.tex(x + w / 2, top - 26, r"m", "middle", WHITE)
        f.tex(x + w / 2, base + (56 if vn == "V_1" else 24), tn + r"\text{, }" + vn, "middle")
    f.line(33, base - 90 - 12, 260, base - 90 - 12, MUTED, 1.5, "6 5")
    f.arrow(138, 290, 166, 290, MUTED, 2.5, 11)
    f.block_arrow(83, 382, 83, 342, HEAT, 14, 26, 16)
    f.tex(114, 363, r"Q", "middle")
    # isochoric: vessel with a pressure gauge on a fixed lid
    for x, length, gas, col, ang, pn, tn in ((345, 12, COLD_LIGHT, COLD, -35, "p_1", "T_1"), (465, 22, HOT_LIGHT, HOT, 25, "p_2", "T_2")):
        w, h = 90, 135
        fill(x, w, h, length, col, gas)
        f.path(f"M{x},{wall_top} V{base} H{x + w} V{wall_top}", stroke=INK, w=3)
        top = base - h
        f.rect(x - 3, top - 12, w + 6, 12, IRON, INK, 2.5)
        f.line(x + w / 2, top - 12, x + w / 2, top - 30, INK, 3)
        cx, cy, r = x + w / 2, top - 62, 32
        f.circle(cx, cy, r, WHITE, INK, 2.5)
        for a in range(-120, 121, 40):
            c, s = math.sin(math.radians(a)), -math.cos(math.radians(a))
            f.line(cx + c * (r - 4), cy + s * (r - 4), cx + c * (r - 11), cy + s * (r - 11), MUTED, 1.5)
        c, s = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
        f.arrow(cx, cy, cx + c * (r - 8), cy + s * (r - 8), HOT, 2.5, 10)
        f.circle(cx, cy, 3.5, INK)
        f.tex(x + w / 2, base + (56 if pn == "p_1" else 24), tn + r"\text{, }" + pn, "middle")
    f.arrow(438, 290, 462, 290, MUTED, 2.5, 11)
    f.block_arrow(383, 382, 383, 342, HEAT, 14, 26, 16)
    f.tex(414, 363, r"Q", "middle")
    return f.svg()


def hero():
    """The chapter's opening illustration: a sealed crisp bag puffed up on a tray table high above the clouds."""
    f = H.hero("fy39-hero", "Kuvitus: lentokoneen istuimen tarjottimella on pullistunut, kireä sipsipussi ja vesimuki. "
               "Ikkunasta näkyvät pilvet kaukana alapuolella.")
    f.rect(0, 0, 1200, 600, H.RULE_LIGHT)
    f.path("M0,0 H1200 V60 Q600,20 0,60 Z", H.WHITE)
    # window
    f.rect(780, 70, 230, 300, H.WHITE, H.RULE, 6, 100)
    f.add('<clipPath id="fy39h-win"><rect x="800" y="90" width="190" height="260" rx="90"/></clipPath>')
    f.add('<g clip-path="url(#fy39h-win)">')
    f.rect(800, 90, 190, 260, H.grad(f, "fy39h-sky", H.COLD, H.ICE))
    for cx, cy, sc in ((830, 300, 0.8), (950, 320, 0.9), (880, 340, 1.0)): H.cloud(f, cx, cy, sc)
    f.add("</g>")
    f.rect(800, 90, 190, 260, extra=f'rx="90" fill="none" stroke="{H.INK}" stroke-width="3"')
    # seat back and tray table
    f.rect(120, 40, 520, 560, H.grad(f, "fy39h-seat", H.METAL_EDGE, H.IRON), H.INK, 3, 40)
    f.rect(170, 80, 420, 60, H.ALUMINIUM, H.INK, 2, 14)
    f.path("M60,430 H760 L720,480 H100 Z", H.RULE, H.INK, 3)
    f.rect(100, 480, 620, 16, H.MUTED)
    # the puffed crisp bag
    f.path("M260,250 Q206,335 262,420 Q380,462 500,420 Q556,335 500,250 Q380,208 260,250 Z", H.COLD, H.INK, 3)
    f.path("M248,246 H512 L506,268 H254 Z", H.ALUMINIUM, H.INK, 2.5)
    f.path("M252,412 H508 L514,434 H246 Z", H.ALUMINIUM, H.INK, 2.5)
    f.path("M300,300 Q380,284 460,300", stroke=H.WHITE, w=4, extra='stroke-opacity="0.7" stroke-linecap="round"')
    f.circle(380, 352, 44, H.SAND_DARK, H.SAND, 3)
    # cup of water
    f.path("M560,330 L572,428 H640 L652,330 Z", H.GLASS, H.INK, 3)
    f.path("M563,354 L572,426 H640 L649,354 Z", H.WATER_LIGHT)
    f.path("M560,330 L572,428 H640 L652,330", stroke=H.INK, w=3)
    return f.svg()


def boyle_points():
    """The measurements of `boyle-graphs`' upper panel without the curve, for a task (scripts/figcat.py variant): the
    student reads points off and uses pV = vakio; the description gives the points, not the constant."""
    f = Fig("fy39-boyle-points", 330, "Kuvaaja mittakaavassa: ilman paine p tilavuuden V funktiona vakiolämpötilassa, viisi mittauspistettä "
            "ilman piirrettyä käyrää. Pisteet ovat (10 ml; 200 kPa), (15 ml; 133 kPa), (20 ml; 100 kPa), (30 ml; 67 kPa) ja (40 ml; 50 kPa). "
            "Ruudukon väli on 5 ml ja 25 kPa.")
    a = Axes(f, (96, 280), (430, 56), x=(0, 45), y=(0, 250), xticks=[5, 10, 15, 20, 25, 30, 35, 40, 45], yticks=[25, 50, 75, 100, 125, 150, 175, 200, 225, 250],
             xlabel=r"V\ (\text{ml})", ylabel=r"p\ (\text{kPa})", xfmt=lambda v: fi(v) if v % 10 == 0 else "", yfmt=lambda v: fi(v) if v % 50 == 0 else "")
    for v in [10, 15, 20, 30, 40]:
        a.point(v, K / v, WATER)
    return f.svg()


def kelvin_points():
    """Task fy3-9-L2-09: four isochoric (T, p) measurements of one closed rigid container, without a line or its
    extension; the description gives the points, not the constant p/T or the extrapolation."""
    f = Fig("fy39-kelvin-points", 330, "Kuvaaja mittakaavassa: suljetun jäykän astian ilman paine p kelvinlämpötilan T funktiona, neljä mittauspistettä "
            "ilman piirrettyä suoraa. Pisteet ovat (200 K; 80 kPa), (250 K; 100 kPa), (300 K; 120 kPa) ja (350 K; 140 kPa). "
            "Ruudukon väli on 50 K ja 20 kPa.")
    a = Axes(f, (96, 280), (430, 56), x=(0, 400), y=(0, 160), xticks=[50, 100, 150, 200, 250, 300, 350, 400], yticks=[20, 40, 60, 80, 100, 120, 140, 160],
             xlabel=r"T\ (\text{K})", ylabel=r"p\ (\text{kPa})", xfmt=lambda v: fi(v) if v % 100 == 0 else "", yfmt=lambda v: fi(v) if v % 40 == 0 else "")
    for t in [200, 250, 300, 350]:
        a.point(t, 0.4 * t, WATER)
    return f.svg()


# Kuvaajan valinta (task fy3-9-L2-08, docs/exercise-types.md type 2): 40 ml of air at 100 kPa is pushed slowly to 10 ml
# at a constant temperature, so pV = 4000 kPa·ml: 200 kPa at 20 ml and 400 kPa at 10 ml. Four (V, p) option graphs on
# the same grid over 10–40 ml; only "pick-boyle" is right.
PICK_K, PICK_V = 4000.0, (10, 40)
PICK_DESC = "Kuvaaja mittakaavassa: ilman paine p tilavuuden V funktiona, kun V on 10–40 ml. Ruudukon väli on 5 ml ja 50 kPa. "


def pick_axes(fid, label):
    """One option of the graph choice: (V, p) axes, V 0–45 ml and p 0–450 kPa, on one grid for every option."""
    f = Fig(fid, 380, PICK_DESC + label)
    a = Axes(f, (96, 320), (470, 50), x=(0, 45), y=(0, 450), xticks=[5, 10, 15, 20, 25, 30, 35, 40, 45],
             yticks=[50, 100, 150, 200, 250, 300, 350, 400, 450], xlabel=r"V\ (\text{ml})", ylabel=r"p\ (\text{kPa})",
             xfmt=lambda v: fi(v) if v % 10 == 0 else "", yfmt=lambda v: fi(v) if v % 100 == 0 else "")
    return f, a


def pick_boyle():
    f, a = pick_axes("fy39-pick-boyle", "Laskeva kaari: paine on 100 kPa tilavuudella 40 ml, 200 kPa tilavuudella 20 ml "
                     "ja 400 kPa tilavuudella 10 ml.")
    a.curve(lambda v: PICK_K / v, *PICK_V, WATER, 3.5, 120)
    return f.svg()


def pick_line():
    """The lesson's warned mistake: a falling straight line through the right end points (300 kPa at 20 ml)."""
    f, a = pick_axes("fy39-pick-line", "Laskeva suora: paine on 100 kPa tilavuudella 40 ml, 300 kPa tilavuudella 20 ml "
                     "ja 400 kPa tilavuudella 10 ml.")
    a.line([(40, 100), (10, 400)], WATER, 3.5)
    return f.svg()


def pick_flat():
    """Constant temperature read as constant pressure."""
    f, a = pick_axes("fy39-pick-flat", "Vaakasuora jana: paine on 100 kPa kaikilla tilavuuksilla 10 ml:stä 40 ml:aan.")
    a.line([(10, 100), (40, 100)], WATER, 3.5)
    return f.svg()


def pick_rising():
    """Pressure read as proportional to volume: 100 kPa at 40 ml, 25 kPa at 10 ml."""
    f, a = pick_axes("fy39-pick-rising", "Nouseva suora: paine on 25 kPa tilavuudella 10 ml, 50 kPa tilavuudella 20 ml "
                     "ja 100 kPa tilavuudella 40 ml.")
    a.line([(10, 25), (40, 100)], WATER, 3.5)
    return f.svg()


# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "micro-boyle": "reveals: half the volume gives twice the pressure",
    "boyle-graphs": "reveals: pV = 2000 kPa·ml and the straight p(1/V) line (boyle-points: the points only)",
    "boyle-points": "safe: five (V, p) points without the curve; the description lists the points",
    "kelvin-points": "safe: four isochoric (T, p) points without a line or extension; the description lists the points",
    "absolute-zero": "reveals: the extrapolation to 0 K",
    "iso-processes": "safe: the isobaric and isochoric setups, no values",
    "pick-boyle": "reveals: the right option of task fy3-9-L2-08 (40 ml at 100 kPa pushed to 10 ml, pV = 4000 kPa·ml)",
    "pick-line": "safe: a wrong option of task fy3-9-L2-08 (a falling straight line through the right end points)",
    "pick-flat": "safe: a wrong option of task fy3-9-L2-08 (constant pressure 100 kPa)",
    "pick-rising": "safe: a wrong option of task fy3-9-L2-08 (pressure proportional to volume)",
    "pick-iso-line": "safe: one option of task fy3-9-L1-06 (a falling straight (V, p) line, no numbers), no verdict",
    "pick-iso-up": "safe: one option of task fy3-9-L1-06 (a rising straight (V, p) line, no numbers), no verdict",
    "pick-iso-curve": "reveals: the right option of task fy3-9-L1-06 (a falling (V, p) hyperbola; pV is constant)",
    "pick-iso-flat": "safe: one option of task fy3-9-L1-06 (a constant (V, p) line, no numbers), no verdict",
}


# Kuvavaihtoehdot (work queue 61.5): options of the bank task fy3-9-L1-06, four (V, p) graphs of an isothermal change.
def _iso_option(name, desc, fn, a=0.1, b=0.95):
    f = Fig(f"fy39-pick-{name}", 300, desc, width=320, size=30)
    ax = Axes(f, (60, 250), (250, 40), x=(0, 1), y=(0, 1), xticks=[], yticks=[], xlabel=r"V", ylabel=r"p", grid=False, origin_label=False)
    ax.curve(fn, a, b, INK)
    return f.svg()


_IG = "Vaihtoehto: kuvaaja, jossa vaaka-akselilla on tilavuus V ja pystyakselilla paine p, ilman lukuarvoja. "
def pick_iso_line(): return _iso_option("iso-line", _IG + "Suora laskee vasemmasta yläreunasta oikeaan alareunaan.", lambda x: 1.0 - x)
def pick_iso_up(): return _iso_option("iso-up", _IG + "Suora nousee vasemmasta alareunasta oikeaan yläreunaan.", lambda x: x)
def pick_iso_curve(): return _iso_option("iso-curve", _IG + "Käyrä laskee jyrkästi vasemmasta yläreunasta ja loivenee lähestyen vaaka-akselia koskematta siihen.", lambda x: 0.09 / x, 0.11, 0.97)
def pick_iso_flat(): return _iso_option("iso-flat", _IG + "Vaakasuora viiva keskikorkeudella koko leveydeltä.", lambda x: 0.5)


FIGURES = {"hero": hero, "micro-boyle": micro_boyle, "boyle-graphs": boyle_graphs, "absolute-zero": absolute_zero,
           "iso-processes": iso_processes, "boyle-points": boyle_points, "kelvin-points": kelvin_points,
           "pick-boyle": pick_boyle, "pick-line": pick_line, "pick-flat": pick_flat, "pick-rising": pick_rising,
           "pick-iso-line": pick_iso_line, "pick-iso-up": pick_iso_up, "pick-iso-curve": pick_iso_curve, "pick-iso-flat": pick_iso_flat}
