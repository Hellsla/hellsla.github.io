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
    f.line(6, 10, 6, 36, INK, 3)
    floor(f, 36, x0=6, x1=86)
    pts = [(7, 32)] + [(11 + k * 3.6, 32 + (4 if k % 2 else -4)) for k in range(10)] + [(50, 32)]
    curve(f, pts, INK, 2)
    crate(f, 50, 36, 24, 20)
    f.line(48, 10, 48, 42, MUTED, 1.2, "3 3")
    force(f, 62, 26, 40, 26); t(f, 44, 15, r"\overline{F}", FORCE)
    dim_h(f, 48, 62, 43, "x", 9)
def p_jakso_jousi(f):                # the (t, x) graph of the spring oscillator, one period marked
    axes(f, "t", "x", y0=30, y1=5)
    sine(f, 12, 76, 30, 14, 32, 0, COLD)
    dim_h(f, 12, 44, 51, "T", 0) if False else None
    f.line(12, 49, 44, 49, INK, 1.5)
    for xx in (12, 44): f.line(xx, 45, xx, 53, INK, 1.5)
    t(f, 28, 38, "T", INK)
def p_heiluri(f):                    # a pendulum of length l swung by the angle theta
    f.line(24, 6, 68, 6, INK, 3)
    f.line(46, 6, 46, 56, MUTED, 1.5, "4 3")
    a = math.radians(28); bx, by = 46 + 42 * math.sin(a), 6 + 42 * math.cos(a)
    f.line(46, 6, bx, by, INK, 1.8); ball(f, bx, by, 6)
    f.path(f"M46,22 A16,16 0 0 0 {n(46 + 16 * math.sin(a))},{n(6 + 16 * math.cos(a))}", "none", INK, 1.5)
    t(f, 53, 31, r"\theta", INK, "start"); t(f, 28, 30, "l", INK, "end")
def p_aalto(f):                      # a travelling wave: the wavelength and the velocity
    f.line(6, 30, 86, 30, RULE, 1.5)
    sine(f, 8, 84, 30, 11, 38, 0, COLD)
    dim_h(f, 8, 46, 49, r"\lambda", 0) if False else None
    f.line(8, 50, 46, 50, INK, 1.5)
    for xx in (8, 46): f.line(xx, 46, xx, 54, INK, 1.5)
    t(f, 27, 40, r"\lambda", INK, "middle")
    vel(f, 54, 10, 82, 10); t(f, 68, 20, "", VELOCITY) if False else None
    t(f, 68, 20, r"v", VELOCITY)
def _two_sources(f):
    for y in (14, 46):
        f.circle(10, y, 3.5, INK); f.line(10, y, 62, 30, MUTED, 1.5)
    t(f, 33, 14, "s_1", INK, "middle", 12); t(f, 33, 49, "s_2", INK, "middle", 12)
    f.circle(62, 30, 3.5, INK)
def p_vahvistaa(f):
    _two_sources(f); sine(f, 68, 88, 30, 14, 20, 0, COLD)
def p_heikentaa(f):
    _two_sources(f); f.line(68, 30, 88, 30, COLD, 2.5)
def p_kieli(f):                      # a string fixed at both ends: a standing wave, length L
    sine(f, 10, 82, 28, 14, 144, 0, COLD, 2.5)
    sine(f, 10, 82, 28, -14, 144, 0, COLD, 2.5)
    for x in (10, 46, 82): f.circle(x, 28, 3, INK)
    f.line(10, 48, 82, 48, INK, 1.5)
    for xx in (10, 82): f.line(xx, 44, xx, 52, INK, 1.5)
    t(f, 46, 38, "L", INK)
def p_putki(f):                      # a pipe closed at the right end: an antinode at the open end, a node at the closed
    f.rect(8, 14, 74, 28, WHITE, INK, 2.5, 2)
    f.line(8, 15, 8, 41, WHITE, 4)                    # the open end
    f.rect(82, 12, 4, 32, INK, INK, 1, 1)
    pts = [(10 + k, 28 - 11 * math.cos(2 * math.pi * k / 288 * 1.0)) for k in range(0, 73, 2)]
    pts = [(10 + k, 28 - 11 * math.cos(math.pi / 2 * k / 72)) for k in range(0, 73, 2)]
    curve(f, pts, COLD, 2.5); curve(f, [(x, 56 - y) for x, y in pts], COLD, 2.5)
    f.line(8, 50, 82, 50, INK, 1.5)
    for xx in (8, 82): f.line(xx, 46, xx, 54, INK, 1.5)
    t(f, 46, 30, "", INK) if False else None
def p_huojunta(f):                   # two nearly equal frequencies: the loudness swells and fades
    env = lambda x: abs(math.cos(math.pi * (x - 6) / 40))
    sine(f, 6, 86, 30, 20, 6, 0, COLD, 1.3, env, 0.75)
    for sg in (1, -1): curve(f, [(x, 30 - sg * 20 * env(x)) for x in range(6, 87, 2)], HEAT, 1.8, dash="4 3")
def _doppler(f, sgn):
    for k, (cx, r) in enumerate(((46 - sgn * 24, 7), (46 - sgn * 17, 14), (46 - sgn * 8, 22), (46 + sgn * 4, 31)) if False else ()): pass
    x0 = 52 + sgn * 0
    for r, cx in ((8, 46 + sgn * 22), (16, 46 + sgn * 11), (24, 46), (32, 46 - sgn * 11)):
        f.circle(cx, 30, r, "none", COLD, 1.8)
def p_kohti(f):                      # the source moves right, towards the ear: the fronts are close together ahead of it
    for r, cx in ((6, 52), (14, 44), (22, 36), (30, 28)): f.circle(cx, 30, r, "none", COLD, 1.8)
    f.circle(52, 30, 3.5, INK)
    vel(f, 56, 10, 82, 10); t(f, 70, 20, r"v_\text{L}", VELOCITY, size=12)
def p_pois(f):                       # the source moves left, away from the ear on the right: the fronts are sparse there
    for r, cx in ((6, 40), (14, 48), (22, 56), (30, 64)): f.circle(cx, 30, r, "none", COLD, 1.8)
    f.circle(40, 30, 3.5, INK)
    vel(f, 36, 10, 10, 10); t(f, 22, 20, r"v_\text{L}", VELOCITY, size=12)
def p_intensiteetti(f):              # the power P of a point source spreads over the area A
    f.circle(10, 30, 3.5, INK); t(f, 10, 44, "P", INK)
    f.line(10, 30, 72, 12, MUTED, 1.5); f.line(10, 30, 72, 48, MUTED, 1.5); f.line(10, 30, 72, 30, MUTED, 1.5)
    f.line(72, 10, 72, 50, INK, 3.5); t(f, 80, 30, "A", INK, "start")
def p_taso(f):                       # the level L grows logarithmically with the intensity
    axes(f, "I", "L")
    pts = [(14 + k, 49 - 31 * math.log10(1 + 9 * k / 70)) for k in range(0, 71, 2)]
    curve(f, pts, COLD, 2.5)

MAINS = [
    {"title": ["VÄRÄHTELY"], "f": r"f = \frac{1}{T}", "branches": [
        {"label": [T("jousen voima vie kohti"), T("tasapainoa, jolloin")], "boxes": [
            {"k": "law", "n": "harmoninen voima", "f": r"\overline{F} = -k\overline{x}", "pic": p_jousivoima},
            {"k": "concept", "n": "jousen jaksonaika", "f": r"T = 2\pi\sqrt{\frac{m}{k}}", "arrow": True, "pic": p_jakso_jousi}]},
        {"label": [T("riippuu pituudesta, kun"), T("kulma on pieni")], "boxes": [
            {"k": "concept", "n": "heilurin jaksonaika", "f": r"T = 2\pi\sqrt{\frac{l}{g}}", "pic": p_heiluri}]},
    ]},
    {"title": ["AALTO"], "branches": [
        {"label": [T("etenee nopeudella v,"), T("jonka väliaine määrää")], "boxes": [
            {"k": "law", "n": "aaltoliikkeen perusyhtälö", "f": r"v = f\lambda", "pic": p_aalto}]},
        {"label": [T("kahden lähteen aallot"), T("kohtaavat, kun matkaero")], "boxes": [
            {"k": "law", "n": "vahvistuminen", "f": r"\Delta s = n\lambda", "pic": p_vahvistaa},
            {"k": "law", "n": "heikkeneminen", "f": r"\Delta s = \left(n + \tfrac12\right)\lambda", "pic": p_heikentaa}]},
        {"label": [T("seisova aalto, kun"), T("pituus L mahtuu aaltoon")], "boxes": [
            {"k": "concept", "n": "kieli, avoin putki", "f": r"f_n = n \cdot \tfrac{v}{2L}", "pic": p_kieli},
            {"k": "concept", "n": "suljettu putki", "f": r"f_n = n \cdot \tfrac{v}{4L}", "pic": p_putki}]},
    ]},
    {"title": ["ÄÄNI"], "branches": [
        {"label": [T("kaksi lähes samaa"), T("taajuutta")], "boxes": [
            {"k": "concept", "n": "huojunta", "f": r"f_\text{H} = |f_1 - f_2|", "pic": p_huojunta}]},
        {"label": [T("kuultu taajuus muuttuu,"), T("kun lähde liikkuu")], "boxes": [
            {"k": "law", "n": "lähde lähestyy", "f": r"f = f_0\,\frac{v}{v - v_\text{L}}", "pic": p_kohti},
            {"k": "law", "n": "lähde loittonee", "f": r"f = f_0\,\frac{v}{v + v_\text{L}}", "pic": p_pois}]},
        {"label": [T("voimakkuus mitataan")], "boxes": [
            {"k": "concept", "n": "intensiteetti", "f": r"I = \frac{P}{A}", "pic": p_intensiteetti},
            {"k": "concept", "n": "intensiteettitaso", "f": r"L = 10\lg\left(\frac{I}{I_0}\right)\,\text{dB}", "arrow": True, "pic": p_taso}]},
    ]},
]
