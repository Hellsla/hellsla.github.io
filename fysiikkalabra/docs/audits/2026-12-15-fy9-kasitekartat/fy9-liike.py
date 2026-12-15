"""Concept map of the unit fy9-liike, Liike kuvajina (draft, work queue 95.0). `python3 render.py fy9-liike` draws and checks it."""
from kasitekartta import *

def ghost_cart(f, x, yb, w=26, h=14):
    f.rect(x, yb - 4 - h, w, h, "none", MUTED, 1.5, 2, 'stroke-dasharray="3 2"')

def p_keskinopeus(f):                # a car moves on from an earlier place: the displacement and the mean velocity
    floor(f, 36); f.add('<g opacity="0.35">'); car(f, 4, 36, 1, WHITE, 30); f.add("</g>"); car(f, 50, 36, 1, COLD_LIGHT, 30)
    dim_h(f, 19, 65, 43, r"\Delta x", 7)
    vel(f, 36, 9, 62, 9); t(f, 74, 9, r"\overline{v}_\text{k}", VELOCITY)


def p_tasainen(f):                   # (t,x): a straight line with intercept x0
    axes(f, "t", "x", x0=20); curve(f, [(20, 38), (84, 12)], FORCE, 1.9)
    t(f, 11, 38, r"x_0", INK, "middle", 12)
def p_kiihtyvyys(f):                 # a car gets faster: a short velocity arrow first, a long one later
    floor(f, 50); f.add('<g opacity="0.35">'); car(f, 4, 50, 1, WHITE, 26); f.add("</g>"); car(f, 46, 50, 1, COLD_LIGHT, 26)
    vel(f, 8, 26, 22, 26); t(f, 15, 16, r"\overline{v}_0", VELOCITY)
    vel(f, 46, 26, 80, 26); t(f, 63, 16, r"\overline{v}", VELOCITY)
    acc(f, 30, 42, 42, 42); t(f, 36, 33, r"\overline{a}", ACCEL)


def p_nopeus_t(f):                   # (t,v): a straight line with intercept v0
    axes(f, "t", "v", x0=20); curve(f, [(20, 38), (84, 14)], VELOCITY, 1.9)
    t(f, 11, 38, r"v_0", INK, "middle", 12)
def p_paikka(f):                     # (t,x): a parabola opening upward starting at x0
    axes(f, "t", "x", x0=20); curve(f, [(20 + k * 5.5, 40 - 0.006 * (k * 5.5) ** 2 - 0.1 * k * 5.5) for k in range(0, 13)], FORCE, 1.9)
    t(f, 11, 40, r"x_0", INK, "middle", 12)
def p_tangentti(f):                  # (t,x) curve with a tangent
    axes(f, "t", "x")
    pts = [(12 + k * 6, 46 - 0.005 * (k * 6) ** 2) for k in range(0, 13)]
    curve(f, pts, FORCE, 1.9)
    x0, y0 = 60, 46 - 0.005 * 48 ** 2; s = 0.01 * 48
    f.line(x0 - 20, y0 + 20 * s, x0 + 22, y0 - 22 * s, ACCEL, 1.6); f.circle(x0, y0, 2.6, WHITE, INK, 1.5)
    t(f, x0 + 14, y0 + 6, "k", ACCEL, "middle", 13)
def p_kulmakerroin_v(f):             # (t,v) straight line with a slope triangle
    axes(f, "t", "v"); curve(f, [(12, 44), (80, 14)], VELOCITY, 1.9)
    f.line(30, 36.1, 60, 36.1, INK, 1.2, "3 2"); f.line(60, 36.1, 60, 22.9, INK, 1.2, "3 2")
    t(f, 45, 43, r"\Delta t", INK, "middle", 12); t(f, 64, 30, r"\Delta v", INK, "start", 12)
def p_ala(f):                        # (t,v): trapezoid area marked with the displacement
    f.path("M12,50 L12,36 L76,14 L76,50 Z", COLD_LIGHT, VELOCITY, 1.6)
    axes(f, "t", "v"); t(f, 46, 40, r"\Delta x", INK, "middle", 13)
def p_kohtaaminen(f):                # two bodies: their (t, x) lines cross where they meet
    axes(f, "t", "x"); curve(f, [(12, 42), (58, 14)], FORCE, 1.9); curve(f, [(12, 16), (58, 34)], VELOCITY, 1.9)
    f.circle(37.9, 26.2, 3, WHITE, INK, 1.6)
    t(f, 67, 11, r"x_\text{A}", FORCE, "middle", 12); t(f, 67, 31, r"x_\text{B}", VELOCITY, "middle", 12)


def p_sovite(f):                     # measured points with a fitted parabola
    axes(f, "t", "x")
    pts = [(12 + k * 6, 44 - 0.005 * (k * 6) ** 2 - 0.1 * k * 6) for k in range(0, 13)]
    curve(f, pts, FORCE, 1.9)
    for k, d in ((1, 3), (3, -3), (5, 3), (7, -2), (9, 2), (11, -3)):
        x, y = pts[k]; f.circle(x, y + d, 2.6, INK, WHITE, 1)

MAINS = [
    {"title": ["LIIKKEEN", "YHTÄLÖT"], "branches": [
        {"label": [T("kun nopeus on vakio")], "boxes": [
            {"k": "concept", "n": "keskinopeus", "f": r"\overline{v}_\text{k} = \frac{\Delta\overline{x}}{\Delta t}", "pic": p_keskinopeus},
            {"k": "concept", "n": "tasainen liike", "f": r"x = x_0 + v\,t", "arrow": True, "pic": p_tasainen}]},
        {"label": [T("kun kiihtyvyys on vakio")], "boxes": [
            {"k": "concept", "n": "keskikiihtyvyys", "f": r"\overline{a}_\text{k} = \frac{\Delta\overline{v}}{\Delta t}", "pic": p_kiihtyvyys},
            {"k": "concept", "n": "nopeus", "f": r"v = v_0 + a\,t", "arrow": True, "pic": p_nopeus_t}]},
        {"label": [T("kun kiihtyvyys on vakio"), T("ja kysytään paikkaa")], "boxes": [
            {"k": "concept", "n": "paikka", "f": r"x = x_0 + v_0\,t + \tfrac{1}{2}\,a\,t^2", "pic": p_paikka}]},
        {"label": [T("kaksi kappaletta"), T("kohtaavat, kun")], "boxes": [
            {"k": "concept", "n": "kohtaaminen", "f": r"x_\text{A}(t) = x_\text{B}(t)", "pic": p_kohtaaminen}]},
    ]},
    {"title": ["KUVAAJA"], "branches": [
        {"label": [r"(t,x)\text{-kuvaajan}", T("tangentin kulmakerroin on")], "boxes": [
            {"k": "concept", "n": "hetkellinen nopeus", "pic": p_tangentti}]},
        {"label": [r"(t,v)\text{-kuvaajan}", T("kulmakerroin on")], "boxes": [
            {"k": "concept", "n": "kiihtyvyys", "f": r"a = \tfrac{\Delta v}{\Delta t}", "pic": p_kulmakerroin_v}]},
        {"label": [r"(t,v)\text{-kuvaajan ja}", T("aika-akselin välinen"), T("pinta-ala on")], "boxes": [
            {"k": "concept", "n": "siirtymä", "f": r"\Delta x = \frac{v_0 + v}{2}\,t", "pic": p_ala}]},
        {"label": [T("mittauspisteisiin"), T("sovitetaan")], "boxes": [
            {"k": "concept", "n": "toisen asteen sovite", "f": r"x = A\,t^2 + B\,t + C", "pic": p_sovite}]},
    ]},
]
