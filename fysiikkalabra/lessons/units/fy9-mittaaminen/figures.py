"""Figures of the FY9 review unit fy9-mittaaminen (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures
fy9-mittaaminen` writes them into content/fi/units/fy9-mittaaminen/unit.md. Every number drawn is computed here:
the heating series of the graph anatomy (invented example data) and the cart of the linearisation figure
(s = a t^2 / 2 with a = 0,50 m/s^2, model values)."""
import math
from figlib import (Fig, Axes, fi, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND,
                    SAND_DARK, GRAIN, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON,
                    GOOD, GOOD_LIGHT, PAPER)
import herolib as H
from herolib import grad, rnd

ACCENT = "#1a4d2e"                                        # the site's own dark green (site.css --accent, the buttons)


def _fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


# the graph anatomy: water heated in a kettle, read every minute, each reading uncertain by 1,0 °C (example data)
HEAT_T = [1, 2, 3, 4, 5, 6]                                     # min
HEAT_TEMP = [24.9, 30.6, 37.8, 43.1, 50.2, 55.6]                 # °C
HEAT_DT = 1.0                                                   # °C, the uncertainty bar of each reading
HEAT_K, HEAT_B = _fit(HEAT_T, HEAT_TEMP)                        # 6,23 °C/min and 18,6 °C


def _extreme_lines():
    """The steepest and the shallowest line that still pass through every uncertainty bar (searched in small steps)."""
    ok = []
    for i in range(4000, 9000):
        k = i / 1000
        lo = max(T - k * t - HEAT_DT for t, T in zip(HEAT_T, HEAT_TEMP))
        hi = min(T - k * t + HEAT_DT for t, T in zip(HEAT_T, HEAT_TEMP))
        if lo <= hi: ok.append((k, (lo + hi) / 2))
    return ok[-1], ok[0]


# the linearisation: a cart starting from rest, s = a t^2 / 2 (model values)
CART_A = 0.50                                                   # m/s^2
CART_T = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]                          # s
CART_S = [CART_A * t * t / 2 for t in CART_T]                    # m


def hero():
    """Opening illustration of the Why question: a school lab bench. A measuring cylinder with liquid stands on a digital
    scale, a bottle beside it; in the middle an open notebook with a table and a graph whose points scatter round one
    fitted line; a ruler and a stopwatch on the right. No text, no numerals."""
    f = H.hero("fy9m-hero", "Kuvitus: koulun laboratorion työpöytä. Vasemmalla digitaalisella vaa'alla on mittalasi, jossa on nestettä, "
               "ja sen vieressä pullo. Keskellä on avoin vihko: vasemmalla sivulla mittaustaulukko ja oikealla sivulla kuvaaja, jonka "
               "pisteet ovat virhejanoineen hieman hajallaan yhden sovitetun suoran ympärillä. Oikealla pöydällä ovat viivain ja sekuntikello.")
    f.rect(0, 0, 1200, 600, PAPER)
    f.rect(0, 0, 1200, 360, grad(f, "fy9m-h-wall", "#efe7d6", PAPER))
    for k in range(6):                                         # tiles on the wall
        f.line(0, 60 + 60 * k, 1200, 60 + 60 * k, RULE_LIGHT, 2)
    f.rect(0, 360, 1200, 240, grad(f, "fy9m-h-bench", SAND, SAND_DARK))
    f.line(0, 360, 1200, 360, GRAIN, 3)
    for k in range(5):
        y = 392 + 44 * k
        f.path(f"M0,{y} q300,{n(-8 + 16 * rnd(k, 5))} 600,0 t600,0", stroke=GRAIN, w=1.5, extra='stroke-opacity="0.45"')

    # left: the digital scale with the measuring cylinder, and a bottle
    f.add(f'<ellipse cx="190" cy="452" rx="150" ry="16" fill="{INK}" fill-opacity="0.18"/>')
    f.rect(52, 404, 276, 44, grad(f, "fy9m-h-scale", ALUMINIUM, METAL_EDGE), INK, 3, 10)
    f.rect(78, 414, 92, 24, INK, None, 2, 4)
    for k in range(3):                                         # display segments, no numerals
        f.rect(86 + 26 * k, 420, 18, 12, GOOD_LIGHT, None, 2, 2)
    f.circle(214, 426, 9, IRON, INK, 2); f.circle(248, 426, 9, IRON, INK, 2)
    f.rect(64, 392, 252, 14, IRON, INK, 2.5, 4)                # the weighing plate
    # the measuring cylinder: foot, glass tube, liquid with a meniscus, scale marks
    f.rect(118, 376, 132, 16, GLASS, INK, 2.5, 4)
    f.rect(146, 128, 76, 250, GLASS, None, 0, 0, 'fill-opacity="0.85"')
    f.rect(148, 238, 72, 138, grad(f, "fy9m-h-liquid", WATER_LIGHT, WATER), None)
    f.path("M148,238 Q184,250 220,238", WHITE, extra='fill-opacity="0.6"')
    f.path("M146,378 V128 M222,128 V378", stroke=INK, w=3)
    f.path("M140,124 Q146,128 152,126 M216,126 Q222,128 228,124", stroke=INK, w=2.5)
    for k in range(13):
        y = 360 - 18 * k
        f.line(146, y, 146 + (22 if k % 5 == 0 else 13), y, INK, 2)
    f.line(160, 150, 160, 370, WHITE, 4, cap="round")
    # the bottle
    f.path("M330,360 V250 Q330,226 350,214 V180 H378 V214 Q398,226 398,250 V360 Z", grad(f, "fy9m-h-bottle", HEAT_LIGHT, HEAT), INK, 3)
    f.rect(346, 166, 36, 16, IRON, INK, 2.5, 3)
    f.rect(336, 268, 56, 52, SAND_LIGHT, INK, 2, 4)
    f.line(346, 284, 382, 284, MUTED, 3, cap="round"); f.line(346, 300, 372, 300, MUTED, 3, cap="round")

    # middle: the open notebook, a table on the left page and a graph on the right page
    f.add(f'<path d="M444,402 L956,402 L968,560 L432,560 Z" fill="{INK}" fill-opacity="0.18"/>')
    f.path("M440,386 L696,396 L696,548 L428,544 Z", WHITE, INK, 2.5)
    f.path("M696,396 L952,386 L964,544 L696,548 Z", WHITE, INK, 2.5)
    f.line(696, 396, 696, 548, RULE, 3)
    for k in range(6):                                         # the table: rows and one column rule
        y = 418 + 22 * k
        f.line(456, y, 680, y + 2, RULE, 2)
    f.line(560, 410, 560, 534, RULE, 2)
    for k in range(5):
        y = 429 + 22 * k
        f.line(472, y, 472 + 40 + 12 * rnd(k, 2), y, MUTED, 3, cap="round")
        f.line(580, y + 1, 580 + 50 + 20 * rnd(k, 4), y + 1, COLD, 3, cap="round")
    # the graph on the right page
    gx0, gy0 = 724, 528
    for k in range(1, 10):
        f.line(gx0 + 22 * k, 412, gx0 + 22 * k, gy0, COLD_LIGHT, 1.5)
    for k in range(1, 6):
        f.line(gx0, gy0 - 22 * k, gx0 + 214, gy0 - 22 * k, COLD_LIGHT, 1.5)
    f.arrow(gx0, gy0, gx0 + 222, gy0, INK, 2.5, 11)
    f.arrow(gx0, gy0, gx0, 404, INK, 2.5, 11)
    f.line(gx0 + 6, gy0 - 14, gx0 + 206, gy0 - 108, HOT, 3.5, cap="round")
    for k, (u, d) in enumerate(((0.12, 5), (0.27, -6), (0.42, 4), (0.58, -5), (0.73, 6), (0.88, -3))):
        x = gx0 + 6 + u * 200; y = gy0 - 14 - u * 94 + d
        f.line(x, y - 13, x, y + 13, COLD, 2.5); f.line(x - 5, y - 13, x + 5, y - 13, COLD, 2.5); f.line(x - 5, y + 13, x + 5, y + 13, COLD, 2.5)
        f.circle(x, y, 5.5, COLD, WHITE, 2)
    # a pencil across the notebook
    f.add(f'<g transform="translate(640,568) rotate(-8)"><rect x="-150" y="-9" width="230" height="18" fill="{HEAT_LIGHT}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="-168" y="-9" width="18" height="18" rx="4" fill="{HOT_LIGHT}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M80,-9 L110,0 L80,9 Z" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2"/><path d="M101,-3 L110,0 L101,3 Z" fill="{INK}"/></g>')

    # right: a ruler lying on the bench and a stopwatch
    f.add(f'<g transform="translate(1062,500) rotate(-14)"><rect x="-120" y="-20" width="240" height="40" rx="4" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2.5"/>'
          + "".join(f'<line x1="{-108 + 12 * k}" y1="-20" x2="{-108 + 12 * k}" y2="{-6 if k % 5 else 2}" stroke="{INK}" stroke-width="2"/>' for k in range(19))
          + "</g>")
    f.add(f'<ellipse cx="1060" cy="404" rx="70" ry="12" fill="{INK}" fill-opacity="0.18"/>')
    H.stopwatch(f, 1060, 320, 76, 0.18)
    return f.svg()


# ---- the icons of the recognition chart (work queue 67.2; teacher 2026-12-06, B 300 and B 301): scripts/tunnistuskaavio.py ----
# An icon is drawn straight into 64 x 64 units with the kit of tunnistuskaavio.py: four colours (G outlines and letters,
# O the quantity the method is about, L the matter or the measured points, Q the secondary), symbols only, and every
# coloured mark has its symbol beside it.
import tunnistuskaavio as K
from tunnistuskaavio import G, O, L, Q, it, iarr, iline, idots, idim


def _nl(f, y=46):
    """A number line."""
    iarr(f, 4, y, 60, y, G, 1.5, 4.5)


def _pts(f, xs, y):
    for x in xs: f.circle(x, y, 3.2, L, G, 1.5)


MEAS = (12, 21, 25, 31, 37, 49)


def _da_toisto(f):
    _nl(f); _pts(f, MEAS, 38)
    iline(f, "M30.7,16 V50", O, 2, "4 3"); it(f, 31, 8, r"\bar{x}", "middle", 12, 14)


def _da_suhteellinen(f):
    f.rect(6, 32, 40, 14, L, G, 1.5, 2); it(f, 26, 39, r"\bar{x}", "middle", 12, 14)
    iline(f, "M38,20 H54 M38,15 v10 M54,15 v10", O, 2); it(f, 46, 7, r"\Delta x", "middle", 12, 20)


def _da_karkea(f):
    _nl(f); _pts(f, (8, 14, 18, 24, 29), 38)
    f.circle(52, 38, 3.2, O, G, 1.5); f.circle(52, 38, 8, "none", O, 1.8)


def _da_systemaattinen(f):
    _nl(f); _pts(f, (34, 40, 45, 51), 38)
    iline(f, "M16,14 V50", G, 1.5, "4 3"); it(f, 16, 8, r"x_0", "middle", 12, 14)
    iarr(f, 19, 26, 34, 26, O)


PTS = ((14, 44), (20, 39), (27, 34), (34, 33), (42, 25), (49, 21), (56, 14))


def _scatter(f, xl=r"x", yl=r"y", line=True):
    iaxes = K.iaxes
    iaxes(f, xl, yl)
    if line: iline(f, "M12,50 L58,12", O, 2)
    for x, y in PTS: f.circle(x, y, 2.8, L, G, 1.3)


def _da_suora(f): _scatter(f)


def _da_kulmakerroin(f):
    K.iaxes(f, r"x", r"y")
    iline(f, "M12,50 L58,12", O, 2)
    for x, y in PTS[:2]: f.circle(x, y, 2.8, L, G, 1.3)
    for x, y in ((26, 38.4), (48, 20.3)): f.circle(x, y, 3, O, G, 1.3)
    iline(f, "M26,38.4 H48 V20.3", G, 1.2, "3 2.5")
    it(f, 37, 47, r"\Delta x", "middle", 11, 18); it(f, 50, 30, r"\Delta y", "start", 11, 18)


def _da_aariviivat(f):
    K.iaxes(f, r"x", r"y")
    for x, y in PTS[:5]:                                   # the error bars ±4,5: the steepest and the gentlest line through all of them
        iline(f, f"M{x},{y - 4.5} V{y + 4.5} M{x - 2},{y - 4.5} h4 M{x - 2},{y + 4.5} h4", G, 1.2); f.circle(x, y, 2, L, G, 1.2)
    iline(f, "M12,50.5 L50,12.5", O, 2, "4 3"); iline(f, "M12,40.2 L50,26.6", Q, 2, "4 3")
    it(f, 57, 11, r"k_1", "middle", 11, 14); it(f, 57, 28, r"k_2", "middle", 11, 14)


def _da_st2(f):
    K.iaxes(f, r"t^2", r"s")
    iline(f, "M9,52 L56,12", O, 2)
    for x, y in ((18, 46), (26, 40), (34, 33), (42, 27), (49, 20)): f.circle(x, y, 2.8, L, G, 1.3)


def kartta(cols=1):
    """The recognition chart (teacher 2026-11-15, replaces the concept map): "Mistä tunnistan, mitä menetelmää käytän?".
    One row per sign in the task's own words: its icon, the sign, the choice it leads to and, as the result in a pill, the
    method (no list of formulas). A row is (sign, choice, law, pill width, icon). The compact layout (work queue 67.2,
    B 300 and B 301): rows without frames in three layouts from the same rows, one column for a phone and print (`kartta`),
    two for a tablet (`kartta-2`) and three from 1024 px (`kartta-3`); site.css shows one of them."""
    rows = [
        (r"\text{toistettu mittaus}", r"\to\ \text{paras arvio}", r"\bar{x} \pm \Delta x", 110, _da_toisto),
        (r"\text{kuinka suuri virhe on}", r"\to\ \text{suhteellinen}", r"\varepsilon = \Delta x/\bar{x}", 140, _da_suhteellinen),
        (r"\text{yksi poikkeava tulos}", r"\to\ \text{tarkista}", r"\text{karkea virhe}", 130, _da_karkea),
        (r"\text{poikkeama aina samaan suuntaan}", r"\to\ \text{etsi syy}", r"\text{systemaattinen}", 140, _da_systemaattinen),
        (r"\text{pisteet asettuvat suoralle}", r"\to\ \text{sovita suora}", r"y = kx + b", 100, _da_suora),
        (r"\text{kysytään kuvaajan jyrkkyyttä}", r"\to\ \text{kaukaiset pisteet}", r"k = \Delta y/\Delta x", 120, _da_kulmakerroin),
        (r"\text{kulmakertoimen epävarmuus}", r"\to\ \Delta k\;\;", r"\text{ääriviivat}", 110, _da_aariviivat),
        (r"\text{pisteet muodostavat käyrän}", r"\to\ \text{uusi suure}", r"s\ \text{vs.}\ t^2", 100, _da_st2),
    ]
    return K.rivit("fy9m-kartta", ARIA_KARTTA, r"\textbf{mistä tunnistan menetelmän?}", r"\text{mitä aineisto antaa, mitä kysytään?}", rows, cols, slack=6, mid=True)


ARIA_KARTTA = ('Tunnistuskaavio: mistä tunnistan, mitä menetelmää käytän? Katso, mitä tehtävä antaa ja mitä siinä kysytään. Jokaisen tunnusmerkin alla on kuva. '
               'Toistettu mittaus: paras arvio on keskiarvo ja hajonta on vaihteluvälin puolikas, tulos on keskiarvo plus miinus epävarmuus. Kuvassa mittaustulokset ovat lukusuoralla ja keskiarvo on katkoviivalla. '
               'Kuinka suuri virhe on: suhteellinen epävarmuus on epävarmuus jaettuna keskiarvolla. Kuvassa keskiarvoa kuvaavan palkin päässä on epävarmuuden delta x väli. '
               'Yksi poikkeava tulos: karkea virhe, tarkista tulos äläkä poista sitä perustelematta. Kuvassa yksi tulos on kaukana muista ja merkitty ympyrällä. '
               'Poikkeama aina samaan suuntaan: systemaattinen virhe, toisto ei poista sitä. Kuvassa kaikki tulokset ovat samalla puolella oikeaa arvoa x nolla. '
               'Pisteet asettuvat suoralle: sovita suora, y on k x plus b. Kuvassa mittauspisteet ovat lähellä suoraa kuvaajassa. '
               'Kysytään kuvaajan jyrkkyyttä: kulmakerroin luetaan suoran kahdesta kaukana toisistaan olevasta pisteestä, k on delta y jaettuna delta x:llä. Kuvassa on suora ja sen kulmakertoimen kolmio, jonka sivut ovat delta x ja delta y. '
               'Kulmakertoimen epävarmuus: piirrä ääriviivat, epävarmuus on suurimman ja pienimmän kulmakertoimen erotuksen puolikas. Kuvassa pisteiden epävarmuusjanojen kautta kulkee kaksi suoraa, jyrkin k yksi ja loivin k kaksi. '
               'Pisteet muodostavat käyrän: muuta akselin suuretta, esimerkiksi matka ajan neliön funktiona, jolloin kuvaaja on suora. Kuvassa on matka s ajan neliön t toiseen funktiona suorana.')


def anatomia():
    """The parts of a fitted graph: points with uncertainty bars, the fitted line, the steepest and the shallowest line,
    the slope read from two far-apart points of the line, and the intercept on the vertical axis."""
    (k_hi, b_hi), (k_lo, b_lo) = _extreme_lines()
    f = Fig("fy9m-anatomia", 410, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: veden lämpötila θ celsiusasteina ajan t funktiona "
            f"minuutteina. Kuusi mittauspistettä hetkillä 1–6 min, jokaisella pystysuora epävarmuusjana ±1 °C. Pisteiden lomaan on sovitettu "
            f"yhtenäinen suora θ = {f'{HEAT_K:.1f}'.replace('.', ',')} °C/min · t + {HEAT_B:.0f} °C, ja katkoviivoina ovat jyrkin ja loivin suora, jotka "
            "vielä kulkevat kaikkien janojen kautta. Suoralle on piirretty kolmio kaukana toisistaan olevien pisteiden t = 1 min ja t = 6 min "
            "väliin: vaakasivu on Δt ja pystysivu Δθ, ja kulmakerroin on k = Δθ/Δt. Suora leikkaa pystyakselin kohdassa b, joka on alkulämpötila. "
            "Oikeassa alakulmassa on selite: katkoviiva tarkoittaa jyrkintä ja loivinta suoraa.", size=27)
    ax = Axes(f, (84, 356), (462, 60), x=(0, 7), y=(0, 60), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[15, 30, 45, 60],
              xlabel=r"t\ (\text{min})", ylabel=r"\theta\ (^\circ\text{C})")
    ax.line([(0, b_hi), (6.6, b_hi + 6.6 * k_hi)], MUTED, 2, dash="8 6")
    ax.line([(0, b_lo), (7, b_lo + 7 * k_lo)], MUTED, 2, dash="8 6")
    ax.line([(0, HEAT_B), (6.9, HEAT_B + 6.9 * HEAT_K)], INK, 3)
    # the slope triangle between t = 1 min and t = 6 min on the fitted line
    y1, y2 = HEAT_B + HEAT_K, HEAT_B + 6 * HEAT_K
    f.line(ax.X(1), ax.Y(y1), ax.X(6), ax.Y(y1), HEAT, 2.5)
    f.line(ax.X(6), ax.Y(y1), ax.X(6), ax.Y(y2), HEAT, 2.5)
    for t, T in zip(HEAT_T, HEAT_TEMP):
        x, y0, y9 = ax.X(t), ax.Y(T - HEAT_DT), ax.Y(T + HEAT_DT)
        f.line(x, y0, x, y9, COLD, 2.5); f.line(x - 6, y0, x + 6, y0, COLD, 2.5); f.line(x - 6, y9, x + 6, y9, COLD, 2.5)
        ax.point(t, T, COLD)
    f.tex(ax.X(3.5), ax.Y(y1) + 22, r"\Delta t", "middle", HEAT)
    f.tex(ax.X(6) + 12, ax.Y((y1 + y2) / 2) + 26, r"\Delta \theta", "start", HEAT)
    f.tex(ax.X(3.2), ax.Y(52), r"k = \dfrac{\Delta \theta}{\Delta t}", "end", INK)
    f.circle(ax.X(0), ax.Y(HEAT_B), 9, "none", INK, 2)
    f.tex(ax.X(0) + 16, ax.Y(HEAT_B) + 14, "b", "start")
    lx, ly = ax.X(3.7), ax.Y(7)                                    # the legend in the empty lower right corner
    f.line(lx, ly, lx + 34, ly, MUTED, 2.5, "8 6")
    f.tex(lx + 42, ly, r"\text{jyrkin, loivin}", "start", MUTED)
    return f.svg()


def linearisointi():
    """The same cart data twice: s against t is a curve, s against t^2 a line through the origin with the slope a/2."""
    f = Fig("fy9m-linearisointi", 340, "Kaksi kuvaajaa samasta mallin aineistosta: levosta tasaisesti kiihtyvä vaunu, kiihtyvyys 0,50 m/s². "
            "Vasemmalla matka s metreinä ajan t funktiona: kuusi pistettä hetkillä 0,5–3,0 s asettuvat ylöspäin kaartuvalle käyrälle. "
            "Oikealla sama matka ajan neliön t² funktiona: pisteet ovat origon kautta kulkevalla suoralla, jonka kulmakerroin on "
            "puolet kiihtyvyydestä, 0,25 m/s².", size=27)
    left = Axes(f, (52, 284), (200, 60), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[1, 2],
                xlabel=r"t\ (\text{s})", ylabel=r"s\ (\text{m})", arrow_room=20)
    left.curve(lambda t: CART_A * t * t / 2, 0, 3.2, MUTED, 2, dash="7 6")
    for t, s in zip(CART_T, CART_S): left.point(t, s, COLD)
    right = Axes(f, (352, 284), (470, 60), x=(0, 10), y=(0, 2.5), xticks=[3, 6, 9], yticks=[1, 2],
                 xlabel=r"t^2\ (\text{s}^2)", ylabel=r"s\ (\text{m})", arrow_room=20)
    right.line([(0, 0), (9.8, CART_A * 9.8 / 2)], INK, 3)
    for t, s in zip(CART_T, CART_S): right.point(t * t, s, COLD)
    # the slope on one line, as in the text, at the end of the line in its colour and clear of the gridlines
    f.tex(right.X(10) + 10, right.Y(1.5), r"k = a/2", "start", INK)
    return f.svg()


# the skill path (Taitopolku): a cart rolling down a slope, a logger reads the position every 0,5 s (invented example data);
# s = 0,25 t^2 m, so v = 0,50 t m/s. The table of the text has the readings in cm, rounded to whole centimetres.
EX_T = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]                      # s
EX_S = [0.25 * t * t for t in EX_T]                              # m
EX_A = 0.50                                                     # m/s^2


def tangentti():
    """s(t) of the example cart with the tangent at t = 2,0 s and its slope triangle: the slope is the speed."""
    f = Fig("fy9m-tangentti", 340, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: vaunun paikka s metreinä ajan t funktiona sekunteina. "
            "Seitsemän mittauspistettä hetkillä 0–3,0 s asettuu ylöspäin kaartuvalle käyrälle. Hetkeen t = 2,0 s on piirretty käyrän tangentti, "
            "joka kulkee pisteiden (1,0 s; 0,00 m) ja (3,0 s; 2,00 m) kautta. Tangentin alle on piirretty kolmio: vaakasivu Δt = 2,0 s ja "
            "pystysivu Δs = 2,00 m. Tangentin kulmakerroin Δs/Δt = 1,0 m/s on vaunun nopeus hetkellä 2,0 s.", size=27)
    ax = Axes(f, (84, 284), (440, 52), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[1, 2],
              xlabel=r"t\ (\text{s})", ylabel=r"s\ (\text{m})")
    ax.curve(lambda t: 0.25 * t * t, 0, 3.3, MUTED, 2, dash="7 6")
    ax.line([(1.0, 0.0), (3.3, 2.3)], INK, 3)
    f.add(f'<circle cx="{n(ax.X(2.0))}" cy="{n(ax.Y(1.0))}" r="9" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    f.line(ax.X(1), ax.Y(0), ax.X(3), ax.Y(0), GOOD, 2.5)
    f.line(ax.X(3), ax.Y(0), ax.X(3), ax.Y(2), GOOD, 2.5)
    for t, s in zip(EX_T, EX_S): ax.point(t, s, COLD)
    f.tex(ax.X(2), ax.Y(0) - 16, r"\Delta t = " + fi(2.0, 1) + r"\,\text{s}", "middle", GOOD)
    f.tex(ax.X(3) + 12, ax.Y(1.0), r"\Delta s = " + fi(2.0, 2) + r"\,\text{m}", "start", GOOD)
    f.tex(ax.X(0.25), ax.Y(2.05), r"v = \dfrac{\Delta s}{\Delta t} = " + fi(1.0, 1) + r"\,\text{m/s}", "start", INK, bg=True)
    return f.svg()


def pinta_ala():
    """v(t) of the example cart: the area under the line from 0 to 3,0 s is the distance travelled."""
    f = Fig("fy9m-pinta-ala", 340, "Kuvaaja mittakaavassa, keksitty esimerkkiaineisto: vaunun nopeus v metreinä sekunnissa ajan t funktiona sekunteina. "
            "Nopeus kasvaa tasaisesti origosta suoraa pitkin arvoon 1,5 m/s hetkellä 3,0 s. Suoran ja vaaka-akselin välinen kolmio hetkien 0 ja 3,0 s välillä "
            "on väritetty: sen pinta-ala, puolet kannasta 3,0 s ja korkeudesta 1,5 m/s, on 2,25 m eli vaunun kulkema matka.", size=27)
    ax = Axes(f, (84, 284), (440, 52), x=(0, 3.5), y=(0, 2.5), xticks=[1, 2, 3], yticks=[0.5, 1.0, 1.5, 2.0],
              xlabel=r"t\ (\text{s})", ylabel=r"v\ (\text{m/s})")
    ax.area([(0, 0), (3, 0), (3, EX_A * 3)], GOOD_LIGHT, 0.9)
    ax.line([(0, 0), (3.3, EX_A * 3.3)], INK, 3)
    f.tex(ax.X(0.25), ax.Y(2.3), r"s = \tfrac{1}{2} \cdot " + fi(3.0, 1) + r"\,\text{s} \cdot " + fi(1.5, 1) + r"\,\text{m/s}", "start", INK, bg=True)
    f.tex(ax.X(0.25), ax.Y(1.8), r"= " + fi(2.25, 2) + r"\,\text{m}", "start", INK, bg=True)
    f.tex(ax.X(3) + 12, ax.Y(0.75), fi(1.5, 1) + r"\,\text{m/s}", "start", GOOD)
    return f.svg()


FIGURES = {"hero": hero, "kartta": kartta, "kartta-2": lambda: kartta(2), "kartta-3": lambda: kartta(3), "anatomia": anatomia, "linearisointi": linearisointi, "tangentti": tangentti, "pinta-ala": pinta_ala}
LAYOUTS = {"kartta-2": "kartta", "kartta-3": "kartta"}        # the two- and three-column layouts of `kartta` (scripts/tunnistuskaavio.py): one figure in the catalog
