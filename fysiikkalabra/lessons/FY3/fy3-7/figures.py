"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy3-7` writes them into lesson.md."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, GLASS, WATER_LIGHT, WATER, HEAT, HEAT_LIGHT, HOT, ICE, COLD_LIGHT, fi)
import herolib as H


def micro_model():
    f = Fig("fy37-micro", 306, "Mikromalli, kaavakuva: kiinteässä aineessa hiukkaset ovat säännöllisessä järjestyksessä "
            "toisissaan kiinni, nesteessä ne ovat epäjärjestyksessä mutta yhä kosketuksissa, kaasussa ne ovat kaukana "
            "toisistaan ja liikkuvat vapaasti. Nuolet: kiinteä sulaa nesteeksi, neste höyrystyy kaasuksi.")
    f.defs_add('<radialGradient id="fy37-ball" cx="0.35" cy="0.35" r="0.75"><stop offset="0" stop-color="#ffffff"/>'
               '<stop offset="1" stop-color="#a9d1f0"/></radialGradient>')
    for x in (20, 225, 430):
        f.rect(x, 92, 150, 150, GLASS, INK, 3, 6)
    balls = [(50 + 30 * i, 122 + 30 * j) for j in range(4) for i in range(4)]
    balls += [(247, 226), (275, 224), (303, 227), (331, 224), (357, 226), (261, 200), (289, 199), (318, 202), (346, 198),
              (250, 174), (278, 172), (307, 176), (336, 172)]
    balls += [(458, 120), (545, 130), (500, 172), (462, 218), (552, 212)]
    for cx, cy in balls:
        f.circle(cx, cy, 13, "url(#fy37-ball)", WATER, 2)
    for x1, y1, x2, y2 in [(472, 125, 494, 133), (536, 142, 522, 162), (496, 187, 489, 209), (460, 205, 456, 181), (539, 222, 520, 234)]:
        f.line(x1, y1, x2, y2, MUTED, 2, cap="round")
    f.block_arrow(178, 167, 218, 167, HEAT, 12, 26, 18)
    f.block_arrow(383, 167, 423, 167, HEAT, 12, 26, 18)
    f.tex(198, 62, r"\text{sulaa}", "middle")
    f.tex(403, 62, r"\text{höyrystyy}", "middle")
    for x, w in ((95, r"\text{kiinteä}"), (300, r"\text{neste}"), (505, r"\text{kaasu}")):
        f.tex(x, 274, w, "middle")
    return f.svg()


def heating_curve():
    f = Fig("fy37-curve", 350, "Veden lämpenemiskäyrä, kaavakuva: lämpötila siirretyn energian Q funktiona. Jää lämpenee "
            "jyrkästi, sulaa vaakasuoralla osalla 0 asteessa (Q = sm), vesi lämpenee loivemmin 0:sta 100 asteeseen, "
            "kiehuu pitkällä vaakasuoralla osalla 100 asteessa (Q = rm) ja höyry lämpenee jyrkästi. Jään ja höyryn "
            "osien jyrkkyys on noin kaksinkertainen veden osaan verrattuna. Vaakasuorien osien pituudet ovat "
            "mittakaavassa: kiehuminen vaatii noin 6,8 kertaa niin paljon energiaa kuin sulaminen.")
    # the y axis reaches 5 px below -50 degrees (same scale), so the label "sulaa Q = sm" stays clear of the Q axis
    ax = Axes(f, (96, 301), (476, 60), x=(0, 380), y=(-50 - 5 / 1.18, 150), xticks=[], yticks=[0, 100],
              xlabel=r"Q", ylabel=r"T\ (^\circ\text{C})", origin_label=False)
    pts = [(0, -30), (7.6, 0), (48.4, 0), (99.5, 100), (375.1, 100), (380.0, 120)]
    ax.line(pts, HOT, 3.5)
    f.tex(ax.X(380) + 8, ax.Y(120) - 2, r"\text{höyry}", "start", HOT)
    f.tex(ax.X(9), ax.Y(-12), r"\text{jää}", "start")
    f.tex(ax.X(22), ax.Y(-38), r"\text{sulaa}\quad Q = sm", "start")
    f.tex(ax.X(86), ax.Y(42), r"\text{vesi}", "start")
    f.tex(ax.X(238), ax.Y(120), r"\text{kiehuu}\quad Q = rm", "middle")
    return f.svg()


def phase_diagram():
    f = Fig("fy37-phase", 350, "Faasikaavio, kaavakuva: paine p lämpötilan T funktiona. Käyrät erottavat kiinteän, "
            "nesteen ja kaasun alueet ja kohtaavat kolmoispisteessä. Kun paine on ilmanpaine, vesi kiehuu 100 "
            "asteessa; vuorella paine on pienempi ja kiehumispiste alempi.")
    ax = Axes(f, (96, 296), (476, 56), x=(0, 100), y=(0, 100), xticks=[], yticks=[], xlabel=r"T", ylabel=r"p",
              grid=False, origin_label=False)
    tp, cp = (30, 12), (88, 70)
    sub = [(T, 12 * (T / 30) ** 2.2) for T in [30 * i / 30 for i in range(0, 31)]]
    vap = [(T, 12 + 58 * ((T - 30) / 58) ** 1.6) for T in [30 + 58 * i / 40 for i in range(41)]]
    melt = [(30, 12), (27, 100)]
    ax.area(sub + melt[1:] + [(0, 100)], COLD_LIGHT, 0.7)
    ax.area(vap + [(100, 70), (100, 100)] + melt[::-1], WATER_LIGHT, 0.55)
    ax.area(sub + vap[1:] + [(100, 70), (100, 0), (0, 0)], HEAT_LIGHT, 0.5)
    ax.line(sub, INK, 3); ax.line(vap, INK, 3); ax.line(melt, INK, 3)
    g = lambda p: 30 + 58 * ((p - 12) / 58) ** (1 / 1.6)
    p0, p1 = 46, 28
    for p, name in ((p0, r"\text{ilmanpaine}"), (p1, r"\text{vuori}")):
        T = g(p)
        ax.guide(T, p)
        ax.point(T, p, HOT)
        if p == p1: f.tex(ax.X(T) - 10, ax.Y(p) - 14, name, "end")    # left of its point: the 100 °C line is on the right
        else: f.tex(ax.X(T) + 14, ax.Y(p) + 8, name, "start")
    f.tex(ax.X(g(p0)), ax.y0 + 24, r"100\,{}^\circ\text{C}", "middle", w=100)
    ax.point(*tp, INK)
    f.line(ax.X(tp[0]), ax.Y(tp[1]), ax.X(tp[0]), ax.y0, MUTED, 1.5, "6 5")
    f.tex(ax.X(tp[0]), ax.y0 + 24, r"\text{kolmoispiste}", "middle", w=140)
    f.tex(ax.X(13), ax.Y(66), r"\text{kiinteä}", "middle")
    f.tex(ax.X(58), ax.Y(88), r"\text{neste}", "middle")
    f.tex(ax.X(84), ax.Y(9), r"\text{kaasu}", "middle")
    return f.svg()


def melting_curve():
    """Task variant of the heating curve, to scale: 0,60 kg of ice, T against the energy transferred Q in kJ. Points
    (0; -16), (20; 0), (220; 0) and (300; 31,9): no label says which part is melting and no s is written."""
    f = Fig("fy37-melting-curve", 330, "Kuvaaja mittakaavassa: jään lämmityksessä lämpötila T celsiusasteina siirretyn energian Q "
            "funktiona kilojouleina. Lämpötila nousee pisteestä (0 kJ; −16 °C) pisteeseen (20 kJ; 0 °C), pysyy 0 °C:ssa pisteeseen "
            "(220 kJ; 0 °C) ja nousee sen jälkeen loivemmin. Ruudukon väli on 20 kJ ja 10 °C.")
    ax = Axes(f, (96, 280), (470, 56), x=(0, 320), y=(-20, 40), xticks=list(range(20, 321, 20)),
              yticks=[-10, 0, 10, 20, 30, 40], xlabel=r"Q\ (\text{kJ})", ylabel=r"T\ ({}^\circ\text{C})",
              xfmt=lambda v: fi(v) if v % 40 == 0 else "")
    ax.line([(0, -16), (20, 0), (220, 0), (300, 80 / 251 * 100)], HOT, 3)
    for q, t in [(0, -16), (20, 0), (220, 0)]:
        ax.point(q, t, HOT)
    return f.svg()


def hero():
    """The chapter's opening illustration: water boiling hard on a hot plate, the thermometer stuck at the boiling point."""
    from figlib import WHITE, INK, RULE, RULE_LIGHT, IRON, ALUMINIUM, METAL_EDGE, n
    f = Fig("fy37-hero", 600, "Kuvitus: keittiön liedellä kattila, jossa vesi kiehuu voimakkaasti. Levy hehkuu punaisena ja "
            "siitä siirtyy jatkuvasti energiaa kattilaan, vedessä on kuplia ja siitä nousee höyryä. Veteen upotetun "
            "lämpömittarin pylväs pysyy samalla korkeudella.", width=1200, hero=True)
    f.defs_add(f'<linearGradient id="fy37h-steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{METAL_EDGE}"/>'
               f'<stop offset="0.3" stop-color="{WHITE}"/><stop offset="0.65" stop-color="{ALUMINIUM}"/><stop offset="1" stop-color="{METAL_EDGE}"/></linearGradient>')
    f.defs_add(f'<linearGradient id="fy37h-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/><stop offset="1" stop-color="{WATER}"/></linearGradient>')
    f.defs_add(f'<radialGradient id="fy37h-glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="{HOT}"/><stop offset="0.8" stop-color="{HEAT}"/>'
               f'<stop offset="1" stop-color="{HEAT_LIGHT}" stop-opacity="0"/></radialGradient>')
    f.defs_add(f'<linearGradient id="fy37h-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ICE}"/><stop offset="1" stop-color="{COLD_LIGHT}"/></linearGradient>')
    # tiled wall and a window with a winter sky
    f.rect(0, 0, 1200, 600, WHITE)
    for x in range(0, 1201, 75): f.line(x, 0, x, 420, RULE_LIGHT, 2)
    for y in range(0, 421, 75): f.line(0, y, 1200, y, RULE_LIGHT, 2)
    f.rect(70, 50, 230, 270, "url(#fy37h-sky)", INK, 3, 4)
    f.path("M70,282 Q140,250 200,272 T300,262 V320 H70 Z", WHITE)
    f.line(185, 50, 185, 320, INK, 3); f.line(70, 185, 300, 185, INK, 3)
    f.rect(58, 320, 254, 14, RULE, INK, 3, 3)
    # worktop and cupboards
    f.rect(0, 420, 1200, 26, RULE, INK, 3)
    f.rect(0, 446, 1200, 154, RULE_LIGHT)
    for x in (300, 900): f.line(x, 446, x, 600, INK, 2)
    for x in (270, 330, 870, 930): f.rect(x - 4, 470, 8, 44, METAL_EDGE, rx=4)
    # stove: hob and front with knobs
    f.rect(340, 404, 520, 22, IRON, INK, 3, 4)
    f.rect(340, 446, 520, 154, ALUMINIUM, INK, 3)
    f.rect(370, 476, 460, 110, GLASS, INK, 2.5, 6)
    for x in (400, 460, 740, 800): f.circle(x, 461, 9, INK)
    f.add('<ellipse cx="600" cy="404" rx="210" ry="18" fill="url(#fy37h-glow)"/>')     # the hot plate glows around the pot
    # the pot: steel body, handles, the boiling water seen over the rim
    f.path("M440,236 V380 Q440,404 470,404 H730 Q760,404 760,380 V236 Z", "url(#fy37h-steel)", INK, 3)
    for x0, x1 in ((440, 398), (760, 802)):
        f.path(f"M{x0},262 H{x1} Q{x1 + (6 if x1 > x0 else -6)},262 {x1 + (6 if x1 > x0 else -6)},272 V276 Q{x1 + (6 if x1 > x0 else -6)},284 {x1},284 H{x0} Z", INK)
    f.add(f'<ellipse cx="600" cy="236" rx="160" ry="30" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="3"/>')
    f.add(f'<ellipse cx="600" cy="242" rx="146" ry="22" fill="url(#fy37h-water)"/>')
    for x, y, r in ((520, 240, 9), (556, 248, 6), (600, 236, 11), (640, 250, 7), (680, 240, 9), (575, 254, 5), (712, 248, 5), (494, 248, 5)):
        f.circle(x, y, r, WHITE, WATER, 2)
    # steam rising from the pot in soft wisps
    for x, top, sway in ((520, 110, 1), (585, 50, -1), (650, 80, 1), (700, 140, -1)):
        d = f"M{x},214 c{18 * sway},-30 {-18 * sway},-50 0,-80 s{-18 * sway},-50 0,{n(-(134 - top) - 0)}"
        f.path(d, stroke=RULE, w=26, extra='stroke-linecap="round" stroke-opacity="0.55"')
        f.path(d, stroke=WHITE, w=20, extra='stroke-linecap="round"')
    # thermometer leaning in the pot, its column steady
    f.add('<g transform="rotate(18 760 150)">')
    f.rect(751, 40, 18, 230, WHITE, INK, 3, 9)
    f.rect(756, 176, 8, 94, HOT)
    for k in range(6): f.line(769, 70 + 22 * k, 777, 70 + 22 * k, MUTED, 2)
    f.add('</g>')
    f.add(f'<ellipse cx="600" cy="242" rx="146" ry="22" fill="none" stroke="{WHITE}" stroke-width="2" stroke-opacity="0.6"/>')
    return f.svg()


def scene():
    """A second everyday scene: a lake freezing over in early winter, the first snow on the shore."""
    f = H.scene("fy37-scene", "Kuvitus: järvi jäätyy alkutalvella. Rannan puolella on jo ohut jääkansi, ulompana vesi on vielä "
                "sulana, ja rannalla on ensilumi.")
    H.sky(f, "fy37s", 200, H.COLD_LIGHT, H.WHITE)
    H.forest(f, 190, 46, 24, H.METAL_EDGE, seed=3, depth=20)
    f.rect(0, 200, 600, 160, H.grad(f, "fy37s-lake", H.WATER_LIGHT, H.WATER))
    f.path("M0,240 Q200,226 340,252 Q420,268 600,256 V360 H0 Z", H.ICE)
    f.path("M0,240 Q200,226 340,252 Q420,268 600,256", stroke=H.ICE_EDGE, w=3)
    for d in ("M60,290 L120,300 L150,280", "M220,320 L260,296 L320,310", "M400,300 L460,320"):
        f.path(d, stroke=H.ICE_EDGE, w=2)
    f.path("M0,300 Q120,290 220,312 Q320,334 340,360 H0 Z", H.WHITE, H.RULE, 2)
    for k in range(30): f.circle(H.rnd(k, 5) * 600, H.rnd(k + 70, 5) * 190, 2 + 1.5 * H.rnd(k + 9, 5), H.WHITE, H.ICE_EDGE, 1)
    return f.svg()



# Kuvavaihtoehdot (work queue 61.5): options of the bank task fy3-7-L1-06 (four (t, T) graphs of the melting mixture), of
# Ennuste 1 (four (t, T) graphs of boiling with the power doubled) and of Tarkista 1 (four pairs of particle pictures,
# liquid and vapour). The options of a task share one base; only the asked difference varies.
def _melt_option(name, desc, pts):
    f = Fig(f"fy37-pick-{name}", 300, desc, width=300, size=30)
    ax = Axes(f, (60, 250), (250, 40), x=(0, 1), y=(0, 1), xticks=[], yticks=[], xlabel=r"t", ylabel=r"T", grid=False, origin_label=False)
    ax.line([(0, 0.5), (1, 0.5)], MUTED, 1.5, dash="6 5")
    ax.line(pts, INK)
    return f.svg()


_MG = "Vaihtoehto: kuvaaja, jossa vaaka-akselilla on aika t ja pystyakselilla lämpötila T, ilman lukuarvoja. Katkoviiva näyttää alkulämpötilan. "
def pick_melt_rise(): return _melt_option("melt-rise", _MG + "Suora nousee alkulämpötilasta tasaisesti oikeaan yläreunaan.", [(0, 0.5), (1, 0.92)])
def pick_melt_fall(): return _melt_option("melt-fall", _MG + "Suora laskee alkulämpötilasta tasaisesti oikeaan alareunaan.", [(0, 0.5), (1, 0.08)])
def pick_melt_hump(): return _melt_option("melt-hump", _MG + "Käyrä nousee alkulämpötilasta huippuun vaaka-akselin keskivaiheilla ja laskee sitten alkulämpötilan alapuolelle.", [(0, 0.5), (0.15, 0.68), (0.4, 0.88), (0.65, 0.68), (1, 0.2)])
def pick_melt_flat(): return _melt_option("melt-flat", _MG + "Vaakasuora viiva jatkuu alkulämpötilassa koko ajan.", [(0, 0.5), (1, 0.5)])


def _boil_option(name, desc, kind):
    """Ennuste 1: the old run (dashed, grey) and the run at double power (solid) from boiling; the dot is where all water has boiled away."""
    f = Fig(f"fy37-opt-{name}", 300, desc, width=330, size=26)
    ax = Axes(f, (120, 250), (262, 40), x=(0, 1), y=(0, 1), xticks=[], yticks=[0.6], xlabel=r"t", ylabel=r"T", grid=False, origin_label=False,
              yfmt=lambda v: r"100\,{}^\circ\text{C}")
    end_old = 0.5
    ax.line([(0, 0.6), (end_old, 0.6)], MUTED, 3, dash="7 5")
    ax.point(end_old, 0.6, MUTED, 5.5)
    if kind == "above": pts, end = [(0, 0.6), (end_old, 0.95)], end_old
    else:
        end = {"half": end_old / 2, "same": end_old, "double": end_old * 2}[kind]
        pts = [(0, 0.6), (end, 0.6)]
    ax.line(pts, INK)
    ax.point(end, pts[-1][1], INK, 6.5)
    return f.svg()


_BG = "Vaihtoehto: kuvaaja, jossa vaaka-akselilla on aika t ja pystyakselilla lämpötila T; pystyakselilla on merkitty 100 °C. Harmaa katkoviiva on kiehuminen alkuperäisellä teholla ja loppuu pisteeseen, jossa kaikki vesi on kiehunut pois. Musta viiva on kiehuminen kaksinkertaisella teholla. "
def opt_above(): return _boil_option("above", _BG + "Musta viiva nousee yli 100 asteen ja päättyy pisteeseen, joka on samalla kohdalla kuin harmaan viivan loppu.", "above")
def opt_half(): return _boil_option("half", _BG + "Musta viiva pysyy 100 asteessa ja päättyy pisteeseen, joka on puolet harmaan viivan pituudesta.", "half")
def opt_same(): return _boil_option("same", _BG + "Musta viiva pysyy 100 asteessa ja päättyy samaan kohtaan kuin harmaa viiva.", "same")
def opt_double(): return _boil_option("double", _BG + "Musta viiva pysyy 100 asteessa ja päättyy pisteeseen, joka on kaksi kertaa niin kaukana kuin harmaan viivan loppu.", "double")


def _h2o(f, x, y, s=1.0, rot=0.0):
    """A water molecule: the oxygen as a large circle and two hydrogens as small ones, 104.5 degrees apart."""
    for sgn in (-1, 1):
        a = math.radians(rot + 90 + sgn * 52.25)
        f.circle(x + math.cos(a) * 15 * s, y + math.sin(a) * 15 * s, 6.5 * s, WHITE, INK, 2)
    f.circle(x, y, 11 * s, COLD_LIGHT, INK, 2)


def _vapour_option(name, desc, mode):
    """Tarkista 1: the liquid (tight, short velocity arrows) and, after the arrow, the vapour in one of four ways."""
    f = Fig(f"fy37-opt-{name}", 220, desc, width=330, size=26)
    f.rect(12, 50, 125, 140, GLASS, INK, 3, 6); f.rect(193, 50, 125, 140, GLASS, INK, 3, 6)
    f.tex(75, 24, r"\text{neste}", "middle"); f.tex(255, 24, r"\text{höyry}", "middle")
    f.block_arrow(143, 120, 187, 120, HEAT, 12, 24, 16)
    liquid = [(45, 95, 20), (95, 98, 70), (47, 145, 110), (97, 148, 160)]
    for x, y, r in liquid:
        _h2o(f, x, y, 1.0, r)
        a = math.radians(r + 40); f.arrow(x, y, x + math.cos(a) * 17, y + math.sin(a) * 17, MUTED, 2.5, 7)
    if mode == "faster":
        for x, y, r in liquid:
            _h2o(f, x + 181, y, 1.0, r)
            a = math.radians(r + 40); f.arrow(x + 181, y, x + 181 + math.cos(a) * 32, y + math.sin(a) * 32, MUTED, 2.5, 8)
    elif mode == "apart":
        for x, y, r in [(222, 80, 20), (290, 90, 70), (225, 160, 110), (292, 164, 160)]:
            _h2o(f, x, y, 1.0, r)
            a = math.radians(r + 40); f.arrow(x, y, x + math.cos(a) * 17, y + math.sin(a) * 17, MUTED, 2.5, 7)
    elif mode == "split":
        for ox, oy in [(224, 82), (288, 90), (226, 160), (288, 164)]:
            f.circle(ox, oy, 11, COLD_LIGHT, INK, 2)
            for k, (dx, dy) in enumerate([(-19, -9), (16, 14)]):
                f.circle(ox + dx, oy + dy, 6.5, WHITE, INK, 2)
            f.arrow(ox, oy, ox + 12, oy - 14, MUTED, 2.5, 7)
    elif mode == "bigger":
        for x, y, r in liquid:
            _h2o(f, x + 181, y, 1.3, r)
            a = math.radians(r + 40); f.arrow(x + 181, y, x + 181 + math.cos(a) * 17, y + math.sin(a) * 17, MUTED, 2.5, 7)
    return f.svg()


_VG = "Vaihtoehto: kaavakuva, jossa vasemmalla on neste ja oikealla höyry laatikoissa, välissä nuoli. Vesimolekyyli on iso ympyrä (happi) ja kaksi pientä ympyrää (vedyt); harmaa nuoli kertoo liikkeen. Nesteessä neljä molekyyliä on lähellä toisiaan ja nuolet ovat lyhyitä. "
def opt_faster(): return _vapour_option("faster", _VG + "Höyryssä molekyylit ovat yhtä lähellä toisiaan ja nuolet ovat kaksi kertaa niin pitkiä.", "faster")
def opt_apart(): return _vapour_option("apart", _VG + "Höyryssä molekyylit ovat kaukana toisistaan ja nuolet ovat yhtä lyhyitä kuin nesteessä.", "apart")
def opt_split(): return _vapour_option("split", _VG + "Höyryssä molekyylit ovat hajonneet: jokaisen hapen vieressä on kaksi vetyä irrallaan, kaukana toisistaan.", "split")
def opt_bigger(): return _vapour_option("bigger", _VG + "Höyryssä molekyylit ovat samoilla paikoilla mutta noin puolitoista kertaa suurempia, nuolet ovat yhtä lyhyitä.", "bigger")

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import COLD, HOT, INK, MUTED


def psat(t): return 0.61121 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t)))   # kPa, water (Buck)
MAFY = [(10, 1.227), (20, 2.339), (30, 4.246), (100, 101.325)]
def saturation():
    f = _fl.Fig("d3-psat", 820, "Kaksi kuvaajaa mittakaavassa: kylläisen vesihöyryn paine lämpötilan funktiona. Ylempi: käyrä "
            "nousee jyrkästi, ja se saavuttaa normaalin ilmanpaineen 101,3 kPa (katkoviiva) lämpötilassa 100 °C, "
            "kiehumispisteessä. Alempi, suurennos välillä 0–40 °C: ilma, jonka lämpötila on 30 °C ja vesihöyryn "
            "osapaine 2,34 kPa, on käyrän alapuolella (suhteellinen kosteus 55 %). Kun ilma jäähtyy ja osapaine pysyy "
            "samana, piste siirtyy vasemmalle käyrälle 20 °C:ssa, joka on kastepiste.")
    ax = _fl.Axes(f, (96, 320), (480, 60), x=(0, 110), y=(0, 140), xticks=[20, 40, 60, 80, 100], yticks=[40, 80, 120],
              xlabel=r"T\ ({}^\circ\text{C})", ylabel=r"p\ (\text{kPa})")
    ax.curve(psat, 0, 108, COLD, 3.5)
    f.line(ax.x0, ax.Y(101.325), ax.x1, ax.Y(101.325), HOT, 2.5, "10 7")
    f.tex(ax.x0 + 12, ax.Y(101.325) - 20, r"\text{ilmanpaine } 101{,}3\,\text{kPa}", "start", HOT, size=24)
    ax.point(100, 101.325, HOT, 8)
    f.line(ax.X(89), ax.Y(88), ax.X(98.5), ax.Y(99), MUTED, 1.5)
    f.tex(ax.X(88), ax.Y(88), r"\text{kiehumispiste}", "end", size=24)
    f.tex(ax.X(52), ax.Y(45), r"\text{neste}", "middle", MUTED); f.tex(ax.X(90), ax.Y(18), r"\text{kaasu}", "middle", MUTED)
    # zoom
    f.tex(300, 402, r"\text{suurennos } 0\text{–}40\,{}^\circ\text{C}", "middle")
    z = _fl.Axes(f, (96, 720), (480, 470), x=(0, 40), y=(0, 8), xticks=[10, 20, 30, 40], yticks=[2, 4, 6, 8],
             xlabel=r"T\ ({}^\circ\text{C})", ylabel=r"p\ (\text{kPa})")
    z.curve(psat, 0, 39, COLD, 3.5)
    for t, p in MAFY[:3]: z.point(t, p, COLD, 6)
    f.line(z.X(30), z.Y(2.339), z.X(30), z.y0, MUTED, 1.5, "6 5")
    f.line(z.X(20), z.Y(2.339), z.X(20), z.y0, MUTED, 1.5, "6 5")
    f.arrow(z.X(30) - 8, z.Y(2.339), z.X(20) + 10, z.Y(2.339), INK, 3, 15)
    z.point(30, 2.339, INK, 8)
    f.tex(z.X(31), z.Y(1.55), r"\text{ilman höyry}", "start", size=24)
    f.tex(z.X(25), z.Y(1.55), r"\text{jäähtyy}", "middle", size=24)
    f.line(z.X(20), z.Y(2.339) - 8, z.X(15), z.Y(4.5), MUTED, 1.5)
    f.tex(z.X(15), z.Y(5.0), r"\text{kastepiste } 20\,{}^\circ\text{C}", "middle")
    f.tex(z.X(27), z.Y(6.4), r"\text{kylläinen höyry}", "end", COLD)
    f.tex(300, 796, r"\text{ilman suhteellinen kosteus: } 2{,}34 : 4{,}25 \approx 55\,\%", "middle", size=24)
    return f.svg()


FIGURES = {"saturation": saturation, "pick-melt-rise": pick_melt_rise, "pick-melt-fall": pick_melt_fall, "pick-melt-hump": pick_melt_hump, "pick-melt-flat": pick_melt_flat,
           "opt-above": opt_above, "opt-half": opt_half, "opt-same": opt_same, "opt-double": opt_double,
           "opt-faster": opt_faster, "opt-apart": opt_apart, "opt-split": opt_split, "opt-bigger": opt_bigger, "hero": hero, "scene": scene, "micro-model": micro_model, "heating-curve": heating_curve, "phase-diagram": phase_diagram, "melting-curve": melting_curve}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "micro-model": "safe: the three phases as particles",
    "heating-curve": "reveals: which part is melting and which boiling",
    "phase-diagram": "reveals: a lower pressure lowers the boiling point",
    "melting-curve": "safe: heating curve of 0,60 kg ice to scale, the end points of the flat part on grid crossings, no part named, no s",
    "pick-melt-rise": "safe: one option of task fy3-7-L1-06 (a steadily rising (t, T) line, no numbers), no verdict",
    "pick-melt-fall": "safe: one option of task fy3-7-L1-06 (a steadily falling (t, T) line, no numbers), no verdict",
    "pick-melt-hump": "safe: one option of task fy3-7-L1-06 (a (t, T) curve that rises and then falls, no numbers), no verdict",
    "pick-melt-flat": "safe: one option of task fy3-7-L1-06 (a constant (t, T) line, no numbers), no verdict",
    "opt-above": "safe: one option of Ennuste 1 (a (t, T) line rising above 100 degrees, no numbers), no verdict",
    "opt-half": "safe: one option of Ennuste 1 (constant 100 degrees, ends at half the time), no verdict",
    "opt-same": "safe: one option of Ennuste 1 (constant 100 degrees, ends at the same time), no verdict",
    "opt-double": "safe: one option of Ennuste 1 (constant 100 degrees, ends at double the time), no verdict",
    "opt-faster": "safe: one option of Tarkista 1 (liquid and vapour as molecules, same spacing and longer arrows), no verdict",
    "opt-apart": "safe: one option of Tarkista 1 (liquid and vapour as molecules, farther apart), no verdict",
    "opt-split": "safe: one option of Tarkista 1 (liquid and vapour as molecules, the atoms of each molecule apart), no verdict",
    "opt-bigger": "safe: one option of Tarkista 1 (liquid and vapour as molecules, the vapour molecules larger), no verdict",
}
