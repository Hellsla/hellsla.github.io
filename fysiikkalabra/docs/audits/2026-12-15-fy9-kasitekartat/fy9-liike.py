"""Concept map of the unit fy9-liike, Liike kuvajina (draft, work queue 95.0). `python3 render.py fy9-liike` draws and checks it."""
from kasitekartta import *

def ghost_cart(f, x, yb, w=26, h=14):
    f.rect(x, yb - 4 - h, w, h, "none", MUTED, 1.5, 2, 'stroke-dasharray="3 2"')

def p_keskinopeus(f):                # a cart moves from an earlier place: displacement
    floor(f, 38); ghost_cart(f, 6, 38); cart(f, 54, 38, 26, 14)
    vel(f, 55, 15, 79, 15); t(f, 67, 6.5, r"\overline{v}_\text{k}", VELOCITY, size=12)
    dim_h(f, 19, 67, 44, r"\Delta x", 7)
def p_tasainen(f):                   # (t,x): a straight line with intercept x0
    axes(f, "t", "x", x0=20); curve(f, [(20, 38), (84, 12)], FORCE, 2.5)
    t(f, 11, 38, r"x_0", INK, "middle", 12)
def p_kiihtyvyys(f):                 # a cart gets faster: v0 short, v long
    floor(f, 46); cart(f, 30, 46, 30, 16)
    vel(f, 10, 36, 22, 36); t(f, 16, 27, r"\overline{v}_0", VELOCITY, size=12)
    vel(f, 62, 36, 88, 36); t(f, 75, 27, r"\overline{v}", VELOCITY, size=12)
    acc(f, 36, 14, 58, 14); t(f, 46, 6, r"\overline{a}", ACCEL, size=12)
def p_nopeus_t(f):                   # (t,v): a straight line with intercept v0
    axes(f, "t", "v", x0=20); curve(f, [(20, 38), (84, 14)], VELOCITY, 2.5)
    t(f, 11, 38, r"v_0", INK, "middle", 12)
def p_paikka(f):                     # (t,x): a parabola opening upward starting at x0
    axes(f, "t", "x", x0=20); curve(f, [(20 + k * 5.5, 40 - 0.006 * (k * 5.5) ** 2 - 0.1 * k * 5.5) for k in range(0, 13)], FORCE, 2.5)
    t(f, 11, 40, r"x_0", INK, "middle", 12)
def p_tangentti(f):                  # (t,x) curve with a tangent
    axes(f, "t", "x")
    pts = [(12 + k * 6, 46 - 0.005 * (k * 6) ** 2) for k in range(0, 13)]
    curve(f, pts, FORCE, 2.5)
    x0, y0 = 60, 46 - 0.005 * 48 ** 2; s = 0.01 * 48
    f.line(x0 - 20, y0 + 20 * s, x0 + 22, y0 - 22 * s, ACCEL, 2); f.circle(x0, y0, 2.6, WHITE, INK, 1.5)
    t(f, x0 + 14, y0 + 6, "k", ACCEL, "middle", 13)
def p_kulmakerroin_v(f):             # (t,v) straight line with a slope triangle
    axes(f, "t", "v"); curve(f, [(12, 44), (80, 14)], VELOCITY, 2.5)
    f.line(30, 36.1, 60, 36.1, INK, 1.2, "3 2"); f.line(60, 36.1, 60, 22.9, INK, 1.2, "3 2")
    t(f, 45, 43, r"\Delta t", INK, "middle", 12); t(f, 64, 30, r"\Delta v", INK, "start", 12)
def p_ala(f):                        # (t,v): trapezoid area marked with the displacement
    f.path("M12,50 L12,36 L76,14 L76,50 Z", VELOCITY + "33", VELOCITY, 2)
    axes(f, "t", "v"); t(f, 46, 40, r"\Delta x", INK, "middle", 13)
def p_kohtaaminen(f):                # two lines crossing
    axes(f, "t", "x"); curve(f, [(12, 40), (72, 15)], FORCE, 2.5); curve(f, [(12, 16), (72, 38)], VELOCITY, 2.5)
    f.circle(42.6, 27.2, 3, WHITE, INK, 2)
    t(f, 70, 8, r"x_\text{A}", FORCE, "middle", 12); t(f, 52, 44, r"x_\text{B}", VELOCITY, "middle", 12)
def p_sovite(f):                     # measured points with a fitted parabola
    axes(f, "t", "x")
    pts = [(12 + k * 6, 44 - 0.005 * (k * 6) ** 2 - 0.1 * k * 6) for k in range(0, 13)]
    curve(f, pts, FORCE, 2.5)
    for k, d in ((1, 3), (3, -3), (5, 3), (7, -2), (9, 2), (11, -3)):
        x, y = pts[k]; f.circle(x, y + d, 2.6, INK, WHITE, 1)

MAINS = [
    {"title": ["LIIKKEEN", "YHTÄLÖT"], "branches": [
        {"label": [T("kun nopeus on vakio")], "boxes": [
            {"k": "concept", "n": "keskinopeus", "f": r"\overline{v}_\text{k} = \frac{\Delta\overline{x}}{\Delta t}", "pic": p_keskinopeus},
            {"k": "law", "n": "tasainen liike", "f": r"x = x_0 + v\,t", "arrow": True, "pic": p_tasainen}]},
        {"label": [T("kun kiihtyvyys on vakio")], "boxes": [
            {"k": "concept", "n": "keskikiihtyvyys", "f": r"\overline{a}_\text{k} = \frac{\Delta\overline{v}}{\Delta t}", "pic": p_kiihtyvyys},
            {"k": "law", "n": "nopeus", "f": r"v = v_0 + a\,t", "arrow": True, "pic": p_nopeus_t}]},
        {"label": [T("kun kiihtyvyys on vakio"), T("ja kysytään paikkaa")], "boxes": [
            {"k": "law", "n": "paikka", "f": r"x = x_0 + v_0\,t + \tfrac{1}{2}\,a\,t^2", "pic": p_paikka}]},
    ]},
    {"title": ["KUVAAJA"], "branches": [
        {"label": [T("(t,x)-kuvaajan tangentin"), T("kulmakerroin k on")], "boxes": [
            {"k": "concept", "n": "hetkellinen nopeus", "pic": p_tangentti}]},
        {"label": [T("(t,v)-kuvaajan"), T("kulmakerroin on")], "boxes": [
            {"k": "concept", "n": "kiihtyvyys", "f": r"a = \tfrac{\Delta v}{\Delta t}", "pic": p_kulmakerroin_v}]},
        {"label": [T("(t,v)-kuvaajan ja"), T("aika-akselin pinta-ala on")], "boxes": [
            {"k": "concept", "n": "siirtymä", "f": r"\Delta x = \frac{v_0 + v}{2}\,t", "pic": p_ala}]},
    ]},
    {"title": ["KAKSI", "KAPPALETTA"], "branches": [
        {"label": [T("kohtaavat, kun")], "boxes": [
            {"k": "law", "n": "kohtaaminen", "f": r"x_\text{A}(t) = x_\text{B}(t)", "pic": p_kohtaaminen}]},
        {"label": [T("mittauspisteisiin"), T("sovitetaan")], "boxes": [
            {"k": "concept", "n": "toisen asteen sovite", "f": r"x = A\,t^2 + B\,t + C", "pic": p_sovite}]},
    ]},
]
