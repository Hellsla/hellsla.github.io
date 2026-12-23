"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures
(figures.py): light rays pink, normals dashed grey, water blue. Angles are drawn to scale with n(water) = 1,33."""
import math
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, SAND_LIGHT, COLD, WATER, WATER_LIGHT, COLD_LIGHT, GLASS, n

_spec = importlib.util.spec_from_file_location("fy710_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
ray, arc, normal, refr, RAY = P.ray, P.arc, P.normal, P.refr, P.RAY
S = lambda d: math.sin(math.radians(d))
C = lambda d: math.cos(math.radians(d))


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _water(f, fid, x, y, w, h):
    f.rect(x, y, w, h, P.water_grad(f, fid, y, y + h), rx=8)


def title():
    a1, a2 = 50, refr(50, 1.00, 1.33)
    f = Fig("kal710-title", 540, "Valonsäde tulee ilmasta vedenpintaan: osa heijastuu ja osa taittuu kohti normaalia.", width=560, size=38)
    cx, cy, L = 280, 270, 260
    _water(f, "kal710-t-w", 0, cy, 560, 270)
    f.line(0, cy, 560, cy, INK, 3)
    normal(f, cx, 20, 525)
    ray(f, cx - L * S(a1), cy - L * C(a1), cx, cy, w=6, head=24)
    arc(f, cx, cy, 80, -a1, 0, w=3)
    f.tex(cx - 122 * S(25), cy - 122 * C(25), r"\alpha_1", "middle", size=42)

    def refl():
        ray(f, cx, cy, cx + L * S(a1), cy - L * C(a1), w=4, head=20)
        arc(f, cx, cy, 80, 0, a1, w=3)
        f.tex(cx + 122 * S(25), cy - 122 * C(25), r"\beta", "middle", size=42)

    def refrac():
        ray(f, cx, cy, cx + 250 * S(a2), cy + 250 * C(a2), w=5.5, head=22)
        arc(f, cx, cy, 100, 180 - a2, 180, w=3)
        f.tex(cx + 142 * S(a2 / 2), cy + 142 * C(a2 / 2), r"\alpha_2", "middle", size=42)
    step(f, "r", refl); step(f, "t", refrac)
    return f.svg()


def _opt(kind):
    a1 = 40
    labels = {"toward": "säde taittuu veteen kohti normaalia", "straight": "säde jatkaa veteen suoraan",
              "away": "säde taittuu veteen normaalista poispäin", "reflect": "säde heijastuu eikä mene veteen"}
    f = Fig("kal710-opt-" + kind, 340, "Valonsäde tulee ilmasta vedenpintaan. Vaihtoehto: " + labels[kind] + ".", width=300, size=34)
    cx, cy, L = 150, 160, 145
    _water(f, "kal710-o-" + kind, 0, cy, 300, 180)
    f.line(0, cy, 300, cy, INK, 3)
    normal(f, cx, 30, 325)
    ray(f, cx - L * S(a1), cy - L * C(a1), cx, cy, w=5, head=20)
    a2 = {"toward": refr(a1, 1.00, 1.33), "straight": a1, "away": 58, "reflect": a1}[kind]
    ray(f, cx, cy, cx + 150 * S(a2), cy + 150 * C(a2) * (-1 if kind == "reflect" else 1), w=5, head=20)
    f.tex(292, cy - 24, r"\text{ilma}", "end")
    f.tex(12, cy + 36, r"\text{vesi}", "start")
    return f.svg()


def interface():
    a1, a2 = 50, refr(50, 1.00, 1.33)
    f = Fig("kal710-if", 520, "Valonsäde ilmasta veteen: tulokulma alfa 1, heijastuskulma beeta ja taitekulma alfa 2 mitataan normaalista.", width=560, size=34)
    cx, cy, L = 280, 260, 250
    _water(f, "kal710-if-w", 0, cy, 560, 260)
    f.line(0, cy, 560, cy, INK, 3)
    normal(f, cx, 14, 506)
    ray(f, cx - L * S(a1), cy - L * C(a1), cx, cy, w=5, head=22, at=0.4)
    ray(f, cx, cy, cx + L * S(a1), cy - L * C(a1), w=3, head=18, at=0.6)
    ray(f, cx, cy, cx + 230 * S(a2), cy + 230 * C(a2), w=4.5, head=20, at=0.6)
    arc(f, cx, cy, 80, -a1, 0, w=2.5); arc(f, cx, cy, 80, 0, a1, w=2.5); arc(f, cx, cy, 94, 180 - a2, 180, w=2.5)
    f.tex(cx - 118 * S(25), cy - 118 * C(25), r"\alpha_1", "middle", size=40)
    f.tex(cx + 118 * S(25), cy - 118 * C(25), r"\beta", "middle", size=40)
    f.tex(cx + 130 * S(a2 / 2), cy + 130 * C(a2 / 2), r"\alpha_2", "middle", size=40)
    f.tex(cx - 16, 24, r"\text{normaali}", "end", MUTED)
    f.tex(16, cy - 30, r"\text{ilma}", "start")
    f.tex(16, cy + 36, r"\text{vesi}", "start")
    f.tex(544, cy - 30, r"\text{rajapinta}", "end")
    return f.svg()


def surfaces():
    f = Fig("kal710-surf", 540, "Sileä pinta heijastaa yhdensuuntaiset säteet yhdensuuntaisina, karhea pinta eri suuntiin.", width=560, size=34)
    a = 40
    f.tex(10, 24, r"\text{sileä pinta}", "start")
    y = 215
    f.rect(10, y, 540, 26, WATER_LIGHT)
    f.line(10, y, 550, y, INK, 4)
    for x in (170, 260, 350):
        ray(f, x - 180 * S(a), y - 180 * C(a), x, y, w=4, head=17)
        ray(f, x, y, x + 180 * S(a), y - 180 * C(a), w=4, head=17)
    f.tex(10, 300, r"\text{karhea pinta}", "start")
    # facets: the tilt of each hit facet in degrees; its normal leans by the same angle from the vertical
    y = 490
    hits = [(150, -14), (300, -6), (460, 16)]
    pts = [(10, y)]
    for x, t in hits:
        dx, dy = 45, 45 * math.tan(math.radians(t))
        pts += [(x - dx, y - dy), (x + dx, y + dy)]
    pts += [(550, y)]
    d = "M" + " L".join(f"{n(px)},{n(py)}" for px, py in pts)
    f.path(d + f" L550,{y + 40} L10,{y + 40} Z", SAND_LIGHT)
    f.path(d, "none", INK, 4)
    for (x, t), length in zip(hits, (130, 110, 90)):
        # incidence direction (dx, dy) and the facet's upward normal; r = d - 2 (d.n) n
        dx, dy = S(a), C(a)
        nx, ny = S(t), -C(t)
        k = dx * nx + dy * ny
        rx, ry = dx - 2 * k * nx, dy - 2 * k * ny
        ray(f, x - 150 * dx, y - 150 * dy, x, y, w=4, head=17, at=0.45)
        ray(f, x, y, x + length * rx, y + length * ry, w=4, head=17, at=0.65)
    return f.svg()


def speeds():
    f = Fig("kal710-speed", 500, "Pylväät: valon nopeus tyhjiössä 3,00, vedessä 2,26, ikkunalasissa 1,97 ja timantissa 1,24 kertaa kymmenen potenssiin kahdeksan metriä sekunnissa.", width=560, size=32)
    f.tex(16, 30, r"\text{valon nopeus } (10^8\,\text{m/s})", "start", w=520)
    rows = [(r"\text{tyhjiö},\ n = 1", 1.00, "#dee2e6"), (r"\text{vesi},\ n = 1{,}33", 1.33, WATER_LIGHT),
            (r"\text{lasi},\ n = 1{,}52", 1.52, "#cfe8e0"), (r"\text{timantti},\ n = 2{,}42", 2.42, "#d9d2f0")]
    for k, (name, idx, col) in enumerate(rows):
        y = 70 + k * 105
        v = 3.00 / idx
        f.tex(16, y + 16, name, "start", w=420)
        f.rect(16, y + 38, 140 * v, 46, col, INK, 2.5, 6)
        f.tex(28 + 140 * v, y + 61, f"{v:.2f}".replace(".", "{,}"), "start", w=110)
    return f.svg()


def snell():
    a1, a2 = 50, refr(50, 1.00, 1.33)
    f = Fig("kal710-snell", 520, "Säde aineesta, jonka taitekerroin on n1, aineeseen, jonka taitekerroin on n2: tulokulma alfa 1 ja taitekulma alfa 2.", width=560, size=38)
    cx, cy, L = 280, 250, 260
    _water(f, "kal710-sn-w", 0, cy, 560, 270)
    f.line(0, cy, 560, cy, INK, 3)
    normal(f, cx, 14, 506)
    ray(f, cx - L * S(a1), cy - L * C(a1), cx, cy, w=5.5, head=22)
    ray(f, cx, cy, cx + 245 * S(a2), cy + 245 * C(a2), w=5, head=22, at=0.6)
    arc(f, cx, cy, 80, -a1, 0, w=3); arc(f, cx, cy, 94, 180 - a2, 180, w=3)
    f.tex(cx - 122 * S(25), cy - 122 * C(25), r"\alpha_1", "middle", size=42)
    f.tex(cx + 138 * S(a2 / 2), cy + 138 * C(a2 / 2), r"\alpha_2", "middle", size=42)
    f.tex(540, cy - 40, r"n_1", "end", size=44)
    f.tex(540, cy + 44, r"n_2", "end", size=44)
    return f.svg()


def directions():
    a, w = 50, refr(50, 1.00, 1.33)
    f = Fig("kal710-dir", 560, "Ylhäällä säde ilmasta veteen taittuu kohti normaalia. Alhaalla säde vedestä ilmaan taittuu normaalista poispäin samaa reittiä takaisin.", width=560, size=32)
    for k, up in enumerate((False, True)):
        top = k * 290
        cx, cy = 330, top + 130
        _water(f, f"kal710-dir-w{k}", 0, cy, 560, 135)
        f.line(0, cy, 560, cy, INK, 3)
        normal(f, cx, top + 8, top + 262)
        A = (cx - 160 * S(a), cy - 160 * C(a))
        W = (cx + 130 * S(w), cy + 130 * C(w))
        if up:       # the same path backwards: from the water into the air
            ray(f, W[0], W[1], cx, cy, w=5, head=20, at=0.45)
            ray(f, cx, cy, A[0], A[1], w=5, head=20, at=0.55)
        else:
            ray(f, A[0], A[1], cx, cy, w=5, head=20, at=0.45)
            ray(f, cx, cy, W[0], W[1], w=5, head=20, at=0.55)
        arc(f, cx, cy, 66, -a, 0, w=2.5); arc(f, cx, cy, 80, 180 - w, 180, w=2.5)
        f.tex(cx - 102 * S(25), cy - 102 * C(25), r"50^\circ", "middle")
        f.tex(cx + 120 * S(w / 2) + 8, cy + 120 * C(w / 2), r"35^\circ", "middle")
        f.tex(544, cy - 30, r"\text{ilma}", "end")
        f.tex(16, cy + 34, r"\text{vesi}", "start")
    return f.svg()


def depth():
    """The page's apparent-depth drawing with larger labels, placed clear of the rays."""
    ys, coin = 190, (200.0, 440.0)
    f = Fig("kal710-depth", 500, "Altaan pohjalla olevasta kolikosta lähtevät säteet taittuvat pinnassa normaalista poispäin silmään. Jatkeet kohtaavat kolikon yläpuolella.", width=600, size=32)
    _water(f, "kal710-dp-w", 0, ys, 600, 300)
    f.rect(0, 462, 600, 26, SAND_LIGHT, rx=4)
    f.line(0, ys, 600, ys, INK, 3)

    def a_air(xs):
        return refr(math.degrees(math.atan2(xs - coin[0], coin[1] - 8 - ys)), 1.33, 1.00)

    def exit_for(T):
        lo, hi = coin[0] + 1, min(T[0], coin[0] + (coin[1] - 8 - ys) * math.tan(math.radians(48.5)))
        for _ in range(60):
            mid = (lo + hi) / 2
            if mid + (ys - T[1]) * math.tan(math.radians(a_air(mid))) > T[0]: hi = mid
            else: lo = mid
        return (lo + hi) / 2
    lines = []
    for T in ((462.0, 50.0), (480.0, 80.0)):
        xs = exit_for(T); lines.append((xs, a_air(xs)))
        ray(f, coin[0], coin[1] - 8, xs, ys, w=4, head=17, at=0.3)
        ray(f, xs, ys, T[0], T[1], w=4, head=17, at=0.45)
    (x1, b1), (x2, b2) = lines
    m1, m2 = math.tan(math.radians(b1)), math.tan(math.radians(b2))
    Y = ys + (x2 - x1) / (m2 - m1)
    X = x1 - m1 * (Y - ys)
    for xs, b in lines:
        f.line(xs, ys, X, Y, MUTED, 3, dash="9 7")
    f.path(f"M{n(coin[0] - 30)},{n(coin[1])} a30,10 0 1,0 60,0 a30,10 0 1,0 -60,0 Z", "#e9c98a", INK, 2.5)
    f.path(f"M{n(X - 30)},{n(Y)} a30,10 0 1,0 60,0 a30,10 0 1,0 -60,0 Z", "none", INK, 2.5, extra='stroke-dasharray="6 5"')
    ex, ey = 520, 62
    f.path(f"M{ex - 46},{ey} Q{ex},{ey - 34} {ex + 46},{ey} Q{ex},{ey + 34} {ex - 46},{ey} Z", WHITE, INK, 3)
    f.circle(ex - 15, ey, 13, COLD, INK, 2); f.circle(ex - 15, ey, 5, INK)
    f.tex(coin[0] + 46, coin[1] - 4, r"\text{kolikko}", "start")
    f.tex(16, Y - 30, r"\text{näennäinen}", "start")
    f.tex(16, Y + 10, r"\text{paikka}", "start")
    f.tex(16, ys - 34, r"\text{ilma}", "start")
    f.tex(584, 420, r"\text{vesi}", "end")
    return f.svg()


def _laser_water(fid, label, a2_label=True, answers=False):
    a1, a2 = 55, refr(55, 1.00, 1.33)
    f = Fig(fid, 500, label, width=560, size=36)
    cx, cy, L = 280, 245, 265
    _water(f, fid + "-w", 0, cy, 560, 255)
    f.line(0, cy, 560, cy, INK, 3)
    normal(f, cx, 14, 486)
    sx, sy = cx - L * S(a1), cy - L * C(a1)
    ray(f, sx, sy, cx, cy, w=5.5, head=22)
    ray(f, cx, cy, cx + 230 * S(a2), cy + 230 * C(a2), w=5, head=22, at=0.6)
    arc(f, cx, cy, 70, -a1, 0, w=3); arc(f, cx, cy, 90, 180 - a2, 180, w=3)
    f.tex(cx - 26, cy - 108, r"55{,}0^\circ", "end")
    f.tex(cx + 135 * S(a2 / 2) + 6, cy + 135 * C(a2 / 2), r"\alpha_2", "middle", size=42)
    f.tex(540, cy - 34, r"\text{ilma}", "end")
    f.tex(20, cy + 40, r"\text{vesi}", "start")
    return f.svg()


def ex1():
    return _laser_water("kal710-ex1", "Laserin säde tulee ilmasta altaan veteen, tulokulma 55,0 astetta, taitekulmaa kysytään.")


def ex2():
    f = Fig("kal710-ex2", 480, "Vihreän laserin valo etenee ilmasta kohtisuoraan akryylipalaan: aallonpituus ilmassa 532 nanometriä, akryylissä kysytään.", width=560, size=36)
    f.rect(290, 40, 260, 400, GLASS, INK, 3, 10)
    y = 190
    green = "#2b8a3e"
    ray(f, 10, y, 290, y, w=7, head=26, color=green)
    ray(f, 290, y, 540, y, w=7, head=26, color=green)
    f.tex(140, 100, r"\text{ilma}", "middle", w=200)
    f.tex(420, 100, r"\text{akryyli}", "middle", w=200)
    f.tex(140, 270, r"\lambda_1 = 532\,\text{nm}", "middle", w=270)
    f.tex(420, 270, r"\lambda_2 = \,?", "middle", w=200)
    f.tex(140, 360, r"n_1 = 1{,}00", "middle", w=250)
    f.tex(420, 360, r"n_2 = 1{,}49", "middle", w=250)
    return f.svg()


def wavefronts():
    """The page's wavefront drawing (same geometry), with larger labels."""
    a1, a2 = 50, refr(50, 1.00, 1.33)
    s1, c1, s2, c2 = S(a1), C(a1), S(a2), C(a2)
    f = Fig("kal710-wf", 440, "Aaltorintamat kääntyvät vedenpinnassa: vedessä ne ovat tiheämmässä ja säde etenee lähempänä normaalia.", width=560, size=38)
    cx, cy = 280, 220
    lam1 = 52.0; lam2 = lam1 / 1.33; D = lam1 / s1
    W1 = 190.0; W2 = W1 * c2 / c1
    _water(f, "kal710-wf-w", 0, cy, 560, 220)
    f.line(0, cy, 560, cy, INK, 3)
    normal(f, cx, 10, 430)
    centres = {}

    def clip(p, q, ylim, above):
        (x1, y1), (x2, y2) = p, q
        inside = (lambda y: y <= ylim + 1e-9) if above else (lambda y: y >= ylim - 1e-9)
        if inside(y1) and inside(y2): return p, q
        if not inside(y1) and not inside(y2): return None
        t = (ylim - y1) / (y2 - y1); m = (x1 + t * (x2 - x1), ylim)
        return (p, m) if inside(y1) else (m, q)
    d1, t1, d2, t2 = (s1, c1), (c1, -s1), (s2, c2), (c2, -s2)
    for k in range(-5, 8):
        for upper, (d, t, W) in ((True, (d1, t1, W1)), (False, (d2, t2, W2))):
            sk = k * D * d[0]
            mx, my = cx + sk * d[0], cy + sk * d[1]
            seg = clip((mx - W / 2 * t[0], my - W / 2 * t[1]), (mx + W / 2 * t[0], my + W / 2 * t[1]), cy, upper)
            seg = seg and clip(*seg, 14 if upper else 426, not upper)
            if not seg: continue
            (x1, y1), (x2, y2) = seg
            if math.hypot(x2 - x1, y2 - y1) < 8: continue
            f.line(x1, y1, x2, y2, INK, 3, cap="round")
            centres[(upper, k)] = (mx, my)
    L1 = 2.9 * lam1
    ray(f, cx - L1 * s1, cy - L1 * c1, cx, cy, w=5, head=20, at=0.5)
    ray(f, cx, cy, cx + 200 * s2, cy + 200 * c2, w=5, head=20, at=0.6)

    def mark(c, d, t, off, lam, label, side):
        ox, oy = c[0] + off * t[0], c[1] + off * t[1]
        ex, ey = ox + lam * d[0], oy + lam * d[1]
        f.line(ox, oy, ex, ey, INK, 2.5)
        for x, y in ((ox, oy), (ex, ey)): f.line(x - 9 * t[0], y - 9 * t[1], x + 9 * t[0], y + 9 * t[1], INK, 2.5)
        f.tex((ox + ex) / 2 + side * 36 * t[0], (oy + ey) / 2 + side * 36 * t[1], label, "middle", size=42)
    mark(centres[(True, -2)], d1, t1, W1 / 2 + 16, lam1, r"\lambda_1", 1)
    mark(centres[(False, 2)], d2, t2, -(W2 / 2 + 16), lam2, r"\lambda_2", -1)
    f.tex(544, 184, r"\text{ilma}", "end")
    f.tex(16, 400, r"\text{vesi}", "start")
    return f.svg()


FIGURES = {"title": title, "interface": interface, "surfaces": surfaces, "speeds": speeds, "snell": snell,
           "directions": directions, "depth": depth, "ex1": ex1, "ex2": ex2, "wavefronts": wavefronts,
           "opt-straight": lambda: _opt("straight"), "opt-away": lambda: _opt("away"),
           "opt-toward": lambda: _opt("toward"), "opt-reflect": lambda: _opt("reflect")}
