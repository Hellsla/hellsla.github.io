"""Figures only the lesson slides of fy7-11 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Ray paths follow Snell's
law in vector form (the page figures' refract and reflect); where the colours are spread more than in reality the label
of the figure says so."""
import math
import pathlib
import re
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, COLD_LIGHT, COLD, IRON, HOT, GOOD, n

_spec = importlib.util.spec_from_file_location("fy711_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RED, GREEN, VIOLET, HEAT = page.RED, page.GREEN, page.VIOLET, page.ORANGE


def rot(v, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def along(p, d, t):
    return (p[0] + d[0] * t, p[1] + d[1] * t)


def direction(deg):
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))


def beam(f, a, b, w=11):
    """White light as polygons (the option cards restyle every line and path)."""
    u = page.unit(b[0] - a[0], b[1] - a[1])
    for half, col in ((w / 2 + 2.5, INK), (w / 2, WHITE)):
        px, py = -u[1] * half, u[0] * half
        f.add(f'<polygon points="{n(a[0]+px)},{n(a[1]+py)} {n(b[0]+px)},{n(b[1]+py)} {n(b[0]-px)},{n(b[1]-py)} '
              f'{n(a[0]-px)},{n(a[1]-py)}" fill="{col}"/>')


def title():
    svg = page.hero()
    return svg.replace('viewBox="0 0 1200 600"', 'viewBox="334 10 560 590"', 1)


def _move_label(svg, tex, dy):
    """A label of a page figure moved dy units, so that it is clear of the line under it."""
    m = next(m for m in re.finditer(r'<foreignObject x="[\d.-]+" y="([\d.-]+)".*?</foreignObject>', svg, re.S) if tex in m[0])
    return svg[:m.start(1)] + f"{float(m[1]) + dy:.1f}" + svg[m.end(1):]


def n_graph():
    """The page's graph with the label "punainen" above the curve instead of on it."""
    return _move_label(page.n_graph(), "{%s}" % figlib.TEXTS.get("punainen", "punainen"), -18)


def prism_angles():
    """The page's figure with the delta label clear of the dashed normal."""
    return _move_label(page.prism_angles(), r"\delta", -22)


# --- the four options of the prediction ---
def _option(kind):
    f = Fig(f"kal711-opt-{kind}", 400, {
        "A": "Prisma: punainen poikkeaa eniten ja violetti vähiten.",
        "B": "Prisma: violetti poikkeaa eniten ja punainen vähiten.",
        "C": "Prisma: kaikki värit poikkeavat yhtä paljon, ja ulos tulee valkoinen säde.",
        "D": "Prisma: punainen kääntyy alaspäin ja violetti ylöspäin."}[kind], width=440, size=42)
    T, L = (170, 70), 220
    B1, B2 = (T[0] - L * 0.5, T[1] + L * 0.866), (T[0] + L * 0.5, T[1] + L * 0.866)
    f.path(f"M{n(T[0])},{n(T[1])} L{n(B2[0])},{n(B2[1])} L{n(B1[0])},{n(B1[1])} Z", GLASS, INK, 3)
    P, Q = (T[0] - 52, T[1] + 90), (T[0] + 50, T[1] + 87)
    beam(f, (0, P[1] + 42), P)
    if kind == "C":
        beam(f, P, Q)
        beam(f, Q, along(Q, direction(22), 225))
        f.tex(300, 325, r"\text{valkoinen}", "middle")
    else:
        angles = {"A": (43, 10), "B": (10, 43), "D": (32, -22)}[kind]      # red, violet (svg degrees, down positive)
        heights = (150, 172) if angles[0] < angles[1] else (172, 150)       # where red, violet meet the right face
        for a, y, col, name in zip(angles, heights, (RED, VIOLET), ("punainen", "violetti")):
            R = (T[0] + (y - T[1]) * 0.5 / 0.866, y)
            f.line(P[0], P[1], R[0], R[1], col, 5)
            E = along(R, direction(a), 205)
            f.line(R[0], R[1], E[0], E[1], col, 5)
            if a != min(angles): at = (min(E[0], 340), E[1] + 36)
            elif a > 0: at = (345, Q[1] - 36)                        # above both rays
            else: at = (min(E[0], 340), E[1] - 30)
            f.tex(at[0], at[1], r"\text{%s}" % name, "middle", col, w=180)
    return f.svg()


def opt_a(): return _option("A")
def opt_b(): return _option("B")
def opt_c(): return _option("C")
def opt_d(): return _option("D")


# --- Newton: one colour of the spectrum through a second prism ---
def newton():
    f = Fig("kal711-newton", 500, "Periaatekuva: valkoinen valo hajoaa ensimmäisessä prismassa väreiksi. Varjostimen rako "
            "päästää läpi vain vihreän valon. Toinen prisma taittaa vihreää valoa, mutta se ei hajoa uusiksi väreiksi.", size=32)
    def prism(T, L, turn):
        B1 = along(T, rot(direction(120), turn), L)
        B2 = along(T, rot(direction(60), turn), L)
        f.path(f"M{n(T[0])},{n(T[1])} L{n(B2[0])},{n(B2[1])} L{n(B1[0])},{n(B1[1])} Z", GLASS, INK, 2.5)
        return T, B1, B2
    def through(T, B2, P, d0, nn, turn):
        d1 = page.refract(d0, rot(direction(210), turn), 1 / nn)
        _, Q = page.hit_line(P, d1, T, B2)
        out = rot(direction(-30), turn)
        return Q, page.refract(d1, (-out[0], -out[1]), nn)
    T, B1, B2 = prism((125, 50), 170, 0)
    P = along(T, rot(direction(120), 0), 95)
    d0 = direction(-20)
    xs = 305
    green = None
    for col, nn in ((RED, 1.48), (GREEN, 1.53), (VIOLET, 1.58)):
        Q, d2 = through(T, B2, P, d0, nn, 0)
        E = along(Q, d2, (xs - Q[0]) / d2[0])
        f.line(P[0], P[1], Q[0], Q[1], col, 3); f.line(Q[0], Q[1], E[0], E[1], col, 4)
        if col == GREEN: green = (E, d2)
    E, d = green
    f.rect(xs, 40, 14, E[1] - 40 - 7, IRON, INK, 2)
    f.rect(xs, E[1] + 7, 14, 330 - E[1] - 7, IRON, INK, 2)
    beam(f, along(P, d0, -130), P, 9)
    a_in = math.degrees(math.atan2(d[1], d[0]))
    turn = a_in + 180 + 50 - 210
    X = along(E, d, 120)                                   # the entry point on the second prism
    left = rot(direction(120), turn)
    T2 = along(X, left, -85)
    T2, C1, C2 = prism(T2, 160, turn)
    Q, d2 = through(T2, C2, X, d, 1.53, turn)
    F = along(Q, d2, 130)
    f.line(E[0], E[1], X[0], X[1], GREEN, 4)
    step(f, "a", lambda: (f.line(X[0], X[1], Q[0], Q[1], GREEN, 4), f.line(Q[0], Q[1], F[0], F[1], GREEN, 4),
                          page.arrowhead(f, F, d2, GREEN, 20), f.tex(F[0] - 24, F[1] - 4, r"\text{yhä vihreä}", "end", GREEN)))
    f.tex(xs + 30, 62, r"\text{rako}", "start")
    f.tex(20, 265, r"\text{1. prisma}", "start")
    f.tex(590, 170, r"\text{2. prisma}", "end")
    return f.svg()


# --- refraction of white light into crown glass ---
def _surface(fid, label, mode):
    f = Fig(fid, 470, label, size=36)
    O = (270, 210)
    f.rect(0, O[1], 600, 260, GLASS)
    f.line(0, O[1], 600, O[1], INK, 2.5)
    f.line(O[0], 20, O[0], O[1] + 190, MUTED, 2.5, "9 7")
    S = (O[0] - 230 * math.sin(math.radians(70)), O[1] - 230 * math.cos(math.radians(70)))
    beam(f, S, O, 10)
    page.arrowhead(f, along(S, page.unit(O[0] - S[0], O[1] - S[1]), 125), page.unit(O[0] - S[0], O[1] - S[1]), INK, 22)
    ends = []
    for nn, col in ((1.40, RED), (1.75, VIOLET)):                   # spread exaggerated (the label says so)
        b = math.asin(math.sin(math.radians(70)) / nn)
        E = (O[0] + 215 * math.sin(b), O[1] + 215 * math.cos(b))
        f.line(O[0], O[1], E[0], E[1], col, 4); page.arrowhead(f, E, page.unit(E[0] - O[0], E[1] - O[1]), col, 20)
        ends.append((math.degrees(b), E, col))
    page.arc(f, O, 66, 200, 270, INK, 2.5)
    (bp, Ep, _), (bv, Ev, _) = ends
    f.tex(590, O[1] - 36, r"\text{ilma}", "end")
    f.tex(20, O[1] + 40, r"\text{lasi}", "start")
    f.tex(Ep[0] + 10, Ep[1] - 8, r"\text{punainen}", "start", RED)
    f.tex(Ev[0] - 14, Ev[1] + 32, r"\text{violetti}", "end", VIOLET)
    a1 = r"70{,}0^\circ" if mode == "task" else r"\alpha_1"
    f.tex(O[0] - (74 if mode == "task" else 55), O[1] - 92, a1, "middle")
    if mode == "theory":
        page.arc(f, O, 90, 90, 90 - bp, INK, 2.5)
        f.tex(O[0] + 128 * math.sin(math.radians(bp + 16)), O[1] + 128 * math.cos(math.radians(bp + 16)), r"\alpha_2", "middle")
    if mode == "sol":
        page.arc(f, O, 76, 90, 90 - bv, VIOLET, 2.5); page.arc(f, O, 112, 90, 90 - bp, RED, 2.5)
        f.tex(O[0] - 40, O[1] + 90, r"\alpha_\text{v}", "middle", VIOLET)
        f.tex(O[0] + 140 * math.sin(math.radians(bp + 13)), O[1] + 140 * math.cos(math.radians(bp + 13)), r"\alpha_\text{p}", "middle", RED)
    return f.svg()


def surface():
    return _surface("kal711-surface", "Valkoinen valo tulee ilmasta lasiin tulokulmassa alfa 1. Punainen ja violetti säde "
                    "taittuvat kohti normaalia, violetti enemmän. Värien ero on piirretty todellista suuremmaksi.", "theory")


def surface_task():
    return _surface("kal711-surft", "Valkoinen valo tulee ilmasta kruunulasiin tulokulmassa 70,0 astetta. Punainen ja "
                    "violetti säde taittuvat eri kulmiin. Värien ero on piirretty todellista suuremmaksi.", "task")


def surface_sol():
    return _surface("kal711-surfs", "Taitekulmat normaalista mitattuina: violetin taitekulma on pienempi kuin punaisen. "
                    "Värien ero on piirretty todellista suuremmaksi.", "sol")


# --- blue light from air into water: the frequency stays, the wavelength gets shorter ---
def _wave(fid, label, water_label):
    f = Fig(fid, 420, label, size=38)
    X = 290
    f.rect(X, 20, 310, 340, WATER_LIGHT)
    f.line(X, 20, X, 360, INK, 3)
    lam_a = 120.0; lam_w = lam_a / 1.3375
    y0, A = 200, 52
    def y(x):
        ph = 2 * math.pi * ((x - 20) / lam_a if x <= X else (X - 20) / lam_a + (x - X) / lam_w)
        return y0 - A * math.sin(ph)
    pts = " ".join(f"{n(x)},{n(y(x))}" for x in [20 + 2 * k for k in range(0, 286)])
    f.add(f'<polyline points="{pts}" fill="none" stroke="{COLD}" stroke-width="5" stroke-linejoin="round"/>')
    def span(x0, x1, yy):
        f.line(x0, yy, x1, yy, INK, 2.5)
        for x in (x0, x1): f.line(x, yy - 12, x, yy + 12, INK, 2.5)
    def crest(x0, lam, phase):                                 # the first crest at or after x0
        k = math.ceil((x0 - 20) / lam - 0.25) if phase == 0 else 0
        return 20 + (k + 0.25) * lam
    c1 = crest(20, lam_a, 0)
    span(c1, c1 + lam_a, 124)
    f.tex(145, 62, r"\lambda_0 = 486\,\text{nm}", "middle", INK, w=270)
    first = X + (((0.25 - (X - 20) / lam_a) % 1) * lam_w)
    span(first, first + lam_w, 124)
    f.tex(445, 62, water_label, "middle", INK, w=270)
    f.tex(60, 320, r"\text{ilma}", "start")
    f.tex(565, 320, r"\text{vesi}", "end")
    f.tex(300, 394, r"\text{valo} \rightarrow", "middle")
    return f.svg()


def wave():
    return _wave("kal711-wave", "Sininen valoaalto tulee ilmasta veteen. Vedessä aallonpituus on lyhyempi kuin ilmassa.", r"\lambda = ?")


def wave_sol():
    return _wave("kal711-waves", "Sininen valoaalto: vedessä aallonpituus lambda on lyhyempi kuin aallonpituus lambda nolla.", r"\lambda = \lambda_0 : n")


# --- the secondary bow: two reflections, light escapes at each ---
def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")

def secondary():
    f = Fig("kal711-second", 470, "Periaatekuva: auringonvalon säde tulee pisaran alaosaan, heijastuu pisaran sisällä "
            "kahdesti ja lähtee vinosti alas. Jokaisessa heijastuskohdassa osa valosta pääsee ulos, mikä on piirretty "
            "katkoviivalla.", width=640, size=36)
    C, R, nn = (420, 235), 150, 1.333
    f.circle(C[0], C[1], R, WATER_LIGHT, WATER, 3)
    a = math.radians(71.8)
    P1 = (C[0] - R * math.cos(a), C[1] + R * math.sin(a))
    nrm = lambda P: page.unit(P[0] - C[0], P[1] - C[1])
    d1 = page.refract((1.0, 0.0), nrm(P1), 1 / nn)
    P2 = page.hit_circle(P1, d1, C, R)
    d2 = page.reflect(d1, (-nrm(P2)[0], -nrm(P2)[1]))
    P3 = page.hit_circle(P2, d2, C, R)
    d3 = page.reflect(d2, (-nrm(P3)[0], -nrm(P3)[1]))
    P4 = page.hit_circle(P3, d3, C, R)
    d4 = page.refract(d3, (-nrm(P4)[0], -nrm(P4)[1]), nn)
    assert d4[0] < 0 < d4[1]                                   # down and back towards the Sun, to the viewer
    for P, d in ((P2, d1), (P3, d2)):
        out = page.refract(d, (-nrm(P)[0], -nrm(P)[1]), nn)
        E = along(P, out, 75)
        step(f, "a", lambda: (f.line(P[0], P[1], E[0], E[1], HOT, 3, "8 7"), page.arrowhead(f, along(P, out, 92), out, HOT, 18)))
    for A, B in ((P1, P2), (P2, P3), (P3, P4)):
        f.line(A[0], A[1], B[0], B[1], RED, 4)
    E = along(P4, d4, 170)
    f.line(P4[0], P4[1], E[0], E[1], RED, 4); page.arrowhead(f, E, d4, RED, 22)
    beam(f, (20, P1[1]), P1, 10); page.arrowhead(f, (190, P1[1]), (1, 0), INK, 22)
    f.tex(20, P1[1] + 44, r"\text{auringonvalo}", "start")
    step(f, "a", lambda: f.tex(20, 60, r"\text{osa valosta ulos}", "start", HOT))
    f.tex(E[0] - 18, E[1] - 6, r"\text{silmään}", "end", RED, w=160)
    return f.svg()


# --- the Sun's height and the top of the bow ---
def height():
    f = Fig("kal711-height", 460, "Katsoja sivulta: aurinko paistaa selän takaa korkeudella h. Vastapiste on kulman h "
            "horisontin alapuolella, ja punaisen kaaren huippu on 42 astetta vastapisteen suunnasta ylöspäin eli "
            "korkeudella 42 astetta miinus h.", size=34)
    h = 20
    eye = (150, 260)
    ground = 340
    f.rect(0, ground, 600, 120, SAND_LIGHT); f.line(0, ground, 600, ground, INK, 2.5)
    # the viewer
    f.line(eye[0] - 8, eye[1] + 16, eye[0] - 8, eye[1] + 50, COLD, 18, cap="round")
    f.line(eye[0] - 14, eye[1] + 50, eye[0] - 17, ground - 4, INK, 7, cap="round")
    f.line(eye[0] - 3, eye[1] + 50, eye[0] + 1, ground - 4, INK, 7, cap="round")
    f.circle(eye[0] - 8, eye[1], 15, "#f3d2b3", INK, 2)
    d_sun = direction(h)                                       # sunlight goes down to the right
    anti = along(eye, d_sun, 320)
    up = direction(-(42 - h))
    top = along(eye, up, 320)
    S = along(eye, d_sun, -135)
    f.line(S[0], S[1], eye[0] - 26, eye[1] - 9, HEAT, 4)
    page.arrowhead(f, along(S, d_sun, 80), d_sun, HEAT, 20)
    f.circle(S[0], S[1] - 4, 20, "#f59f00", HEAT, 2)
    f.line(eye[0], eye[1], anti[0], anti[1], MUTED, 3, "9 7")
    f.circle(anti[0], anti[1], 8, WHITE, MUTED, 3)
    f.line(eye[0], eye[1], 590, eye[1], MUTED, 2, "3 6")
    f.line(eye[0], eye[1], top[0], top[1], RED, 4)
    for k, col in enumerate((RED, HEAT, "#f59f00", GOOD, COLD, VIOLET)):   # red outside (above), violet inside
        x, y = top[0], top[1] - 8 + k * 7
        f.path(f"M{n(x - 60)},{n(y + 16)} Q{n(x)},{n(y - 12)} {n(x + 60)},{n(y + 16)}", stroke=col, w=7)
    page.arc(f, eye, 200, 0, h, INK, 3)
    page.arc(f, eye, 215, 0, -(42 - h), RED, 3)
    page.arc(f, eye, 126, -(42 - h), h, INK, 2.5)
    m = direction(h / 2)
    f.tex(eye[0] + 228 * m[0], eye[1] + 228 * m[1], r"h", "middle")
    f.tex(385, 226, r"42^\circ - h", "start", RED, w=190)
    f.tex(eye[0] + 86, eye[1] + 1, r"42^\circ", "middle", INK, bg=True)
    f.tex(20, S[1] - 44, r"\text{aurinko}", "start", HEAT)
    f.tex(anti[0] + 6, anti[1] + 44, r"\text{vastapiste}", "middle", MUTED)
    f.tex(590, 290, r"\text{horisontti}", "end", MUTED)
    return f.svg()


FIGURES = {"title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "newton": newton,
           "surface": surface, "surface-task": surface_task, "surface-sol": surface_sol, "wave": wave, "wave-sol": wave_sol,
           "secondary": secondary, "height": height, "n-graph": n_graph, "prism-angles": prism_angles}
