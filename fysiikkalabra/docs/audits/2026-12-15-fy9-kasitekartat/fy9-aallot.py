"""Concept map of the unit fy9-aallot, Värähtely, aallot ja ääni (draft, work queue 95.0). `python3 render.py fy9-aallot`."""
from kasitekartta import *


def sine(f, x0, x1, y, amp, period, ph=0.0, col=COLD, w=2.5, env=None, step=1.5):
    pts = []; x = x0
    while x <= x1 + 1e-9:
        a = amp * math.sin(2 * math.pi * (x - x0) / period + ph)
        if env: a *= env(x)
        pts.append((x, y - a)); x += step
    curve(f, pts, col, w)


def p_jousivoima(f):                 # a mass on a spring pulled to the right: the force points back to equilibrium
    f.line(6, 6, 6, 38, INK, 2.2)
    floor(f, 38, x0=6, x1=86)
    pts = [(7, 30)] + [(11 + k * 3.9, 30 + (4 if k % 2 else -4)) for k in range(10)] + [(52, 30)]
    curve(f, pts, INK, 1.6)
    crate(f, 52, 38, 24, 18)
    force(f, 52, 17, 26, 17); t(f, 39, 8, r"\overline{F}", FORCE)
    dim_h(f, 50, 64, 44, "x", 7)
def p_jakso_jousi(f):                # the (t, x) graph of the oscillator, one period marked
    axes(f, "t", "x", 12, 22, 88, 3)
    wave(f, 12, 80, 22, 11, 28, .5)
    dim_h(f, 26, 54, 42, "T", 8)


def p_heiluri(f):                    # a pendulum of length l swung by the angle theta
    f.line(24, 6, 68, 6, INK, 2.2)
    f.line(46, 6, 46, 56, MUTED, 1.5, "4 3")
    a = math.radians(35); bx, by = 46 + 42 * math.sin(a), 6 + 42 * math.cos(a)
    f.line(46, 6, bx, by, INK, 1.5); ball(f, bx, by, 6)
    f.path(f"M46,34 A28,28 0 0 0 {n(46 + 28 * math.sin(a))},{n(6 + 28 * math.cos(a))}", "none", INK, 1.5)
    t(f, 51, 21, r"\theta", INK); t(f, 62, 17, "l", INK, "start")                 # beside the string, whose length it is
def p_aalto(f):                      # a wave travelling to the right: the wavelength and the speed
    f.line(6, 28, 86, 28, RULE, 1.2)
    wave(f, 6, 86, 28, 8, 32)
    dim_h(f, 14, 46, 43, r"\lambda", 8)
    vel(f, 48, 9, 74, 9); t(f, 82, 9, "v", VELOCITY)


def _two_sources(f):
    for y in (14, 46):
        f.circle(10, y, 3.5, INK); f.line(10, y, 62, 30, MUTED, 1.5)
    t(f, 33, 14, "s_1", INK, "middle", 12); t(f, 33, 49, "s_2", INK, "middle", 12)
    f.circle(62, 30, 3.5, INK)
def p_vahvistaa(f):                  # the waves arrive in phase: a strong sound at the point
    _lahteet(f); wave(f, 61, 87, 30, 14, 13)


def p_heikentaa(f):                  # the waves arrive in opposite phases: they cancel
    _lahteet(f); f.line(61, 30, 87, 30, COLD, 1.9, cap="round")


def p_kieli(f):                      # a string fixed at both ends: the fundamental standing wave, length L
    for sg in (1, -1): smooth(f, lambda x: 22 - sg * 11 * math.sin(math.pi * (x - 10) / 72), 10, 82, COLD, 1.8)
    f.line(10, 22, 82, 22, RULE, 1)
    for x in (10, 82): f.rect(x - 2, 14, 4, 16, INK, INK, 1, 1)
    dim_h(f, 10, 82, 43, "L", 8)


def p_putki(f):                      # a pipe closed at the right end: an antinode at the open end, a node at the closed
    f.line(8, 8, 82, 8, INK, 1.9); f.line(8, 32, 82, 32, INK, 1.9)
    f.rect(82, 6, 4, 28, INK, INK, 1, 1)
    for sg in (1, -1): smooth(f, lambda x: 20 - sg * 9 * math.cos(math.pi / 2 * (x - 10) / 72), 10, 82, COLD, 1.8)
    dim_h(f, 8, 82, 43, "L", 8)


def p_huojunta(f):                   # two nearly equal frequencies: the loudness swells and fades
    env = lambda x: abs(math.cos(math.pi * (x - 6) / 40))
    smooth(f, lambda x: 30 - 20 * env(x) * math.sin(2 * math.pi * (x - 6) / 5), 6, 86, COLD, 1.2, k=640)
    for sg in (1, -1): smooth(f, lambda x: 30 - sg * 20 * env(x), 6, 86, HEAT, 1.5, "4 3", k=160)


def p_kohti(f):                      # the source approaches the listener: the wave fronts are packed together
    _ambulanssi(f, 6, 1); fronts(f, 40, 40, (5, 10, 15, 20), 36)
    person(f, 82, 52, 28)
    vel(f, 10, 20, 34, 20); t(f, 22, 10, r"v_\text{L}", VELOCITY)


def p_pois(f):                       # the source moves away from the listener: the fronts reaching the listener are far apart
    _ambulanssi(f, 6, -1); fronts(f, 38, 38, (7, 16, 25), 30)
    person(f, 82, 52, 28)
    vel(f, 34, 20, 10, 20); t(f, 22, 10, r"v_\text{L}", VELOCITY)


def p_intensiteetti(f):              # the power P of a loudspeaker spreads over the area A
    speaker(f, 12, 30); t(f, 12, 49, "P", INK)
    f.line(17, 30, 70, 10, MUTED, 1.3); f.line(17, 30, 70, 50, MUTED, 1.3)
    fronts(f, 17, 30, (14, 26, 38), 19)
    f.path("M66,12 L74,8 V48 L66,52 Z", COLD_LIGHT, COLD, 1.6, 'stroke-linejoin="round"'); t(f, 83, 30, "A", INK)


def p_taso(f):                       # the level L grows logarithmically with the intensity
    axes(f, "I", "L")
    smooth(f, lambda x: 49 - 31 * math.log10(1 + 9 * (x - 14) / 70), 14, 84, COLD, 1.9)


def _lahteet(f):                     # two loudspeakers and the paths from them to the listening point
    speaker(f, 12, 13, 1, .8); speaker(f, 12, 47, 1, .8)
    f.line(17, 13, 56, 30, MUTED, 1.5); f.line(17, 47, 56, 30, MUTED, 1.5); f.circle(56, 30, 2.5, INK)
    t(f, 38, 12, r"s_1", INK); t(f, 38, 49, r"s_2", INK)


def _ambulanssi(f, x, d):            # an ambulance on the road, heading d
    floor(f, 52); car(f, x, 52, d, WHITE, 32); f.rect(x + (12 if d > 0 else 15), 30.5, 5, 3.5, COLD, INK, .8, 1)
    f.path(f"M{x + 15},43 h4 m-2,-2 v4", "none", FORCE, 1.6)


MAINS = [
    {"title": ["VÄRÄHTELY"], "f": r"f = \frac{1}{T}", "branches": [
        {"label": [T("jousen voima vie kohti"), T("tasapainoa, jolloin")], "boxes": [
            {"k": "concept", "n": "harmoninen voima", "f": r"\overline{F} = -k\overline{x}", "pic": p_jousivoima},
            {"k": "concept", "n": "harmonisen värähtelijän jaksonaika", "f": r"T = 2\pi\sqrt{\frac{m}{k}}", "arrow": True, "pic": p_jakso_jousi}]},
        {"label": [T("heilurilla, kun"), T("kulma on pieni")], "boxes": [
            {"k": "concept", "n": "matemaattisen heilurin jaksonaika", "f": r"T = 2\pi\sqrt{\frac{l}{g}}", "pic": p_heiluri}]},
    ]},
    {"title": ["AALTO"], "branches": [
        {"label": [r"\text{etenee nopeudella }v\text{,}", T("jonka väliaine määrää")], "boxes": [
            {"k": "law", "n": "aaltoliikkeen perusyhtälö", "f": r"v = f\lambda", "pic": p_aalto}]},
        {"label": [T("kahden lähteen aaltojen"), T("matkaero ratkaisee")], "boxes": [
            {"k": "concept", "n": "vahvistuminen", "f": r"\Delta s = n\lambda", "pic": p_vahvistaa},
            {"k": "concept", "n": "heikkeneminen", "f": r"\Delta s = \left(n + \tfrac12\right)\lambda", "pic": p_heikentaa}]},
        {"label": [T("seisova aalto syntyy"), T("ominaistaajuuksilla")], "boxes": [
            {"k": "concept", "n": "kieli, avoin putki", "f": r"f_n = n \cdot \tfrac{v}{2L}", "pic": p_kieli},
            {"k": "concept", "n": "suljettu putki", "f": r"f_n = n \cdot \tfrac{v}{4L}", "pic": p_putki}]},
    ]},
    {"title": ["ÄÄNI"], "branches": [
        {"label": [T("kahdesta lähes samasta"), T("taajuudesta syntyy")], "boxes": [
            {"k": "concept", "n": "huojunta", "f": r"f_\text{H} = |f_1 - f_2|", "pic": p_huojunta}]},
        {"label": [T("Dopplerin ilmiössä"), T("kuultu taajuus muuttuu,"), T("kun lähde liikkuu")], "boxes": [
            {"k": "concept", "n": "lähde lähestyy", "f": r"f = f_0\,\frac{v}{v - v_\text{L}}", "pic": p_kohti},
            {"k": "concept", "n": "lähde loittonee", "f": r"f = f_0\,\frac{v}{v + v_\text{L}}", "pic": p_pois}]},
        {"label": [T("voimakkuutta kuvaa")], "boxes": [
            {"k": "concept", "n": "intensiteetti", "f": r"I = \frac{P}{A}", "pic": p_intensiteetti},
            {"k": "concept", "n": "äänen intensiteettitaso", "f": r"L = 10\lg\left(\frac{I}{I_0}\right)\,\text{dB}", "arrow": True, "pic": p_taso}]},
    ]},
]
