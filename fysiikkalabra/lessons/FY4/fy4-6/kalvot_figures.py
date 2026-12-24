"""Figures only the lesson slides of fy4-6 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours and force diagrams as
on the page (scripts/fbd.py): velocity blue, force red, acceleration orange, weight components dashed."""
import importlib.util
import math
import pathlib
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, SAND_LIGHT, SAND, SAND_DARK, GRAIN, COLD, COLD_LIGHT, GLASS, ALUMINIUM, METAL_EDGE, IRON
from fbd import FBD, ground, VELOCITY, ACCEL, FORCE

g = 9.81


def _page():
    spec = importlib.util.spec_from_file_location("fy46_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


P = _page()


def _view(svg, x, y, w, h):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def arc(f, x, y, r, deg):
    """The angle's arc alone; its label is placed by the caller, below the plank."""
    a = math.radians(deg)
    f.path(f"M{x + r},{y} A{r},{r} 0 0 0 {x + r * math.cos(a):.1f},{y - r * math.sin(a):.1f}", "none", INK, 2)


def title():
    """A box resting on a 30° slope: the force diagram, the arrows appearing one by one."""
    deg, G = 30.0, 200.0
    th = math.radians(deg)
    f = Fig("kal46-title", 520, "Rinteellä levossa olevan laatikon voimakuvio: paino G suoraan alas, tukivoima N kohtisuoraan pintaa vastaan ja "
            "kitka rinnettä ylös.", size=44)
    cx, cy, w, h = 300, 240, 190, 122
    t, nrm, bc, up, down, face = P.slope_frame(cx, cy, w, h, deg)
    d = FBD(f, 1.0, body=(cx, cy, w, h, deg), a_dir=(0, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(-36, -6))
    d.force("N", (G * math.cos(th) * nrm[0], G * math.cos(th) * nrm[1]), (bc[0] + 30 * t[0], bc[1] - 30 * t[1]), "normal", surface=deg, lab=(-34, -8))
    d.force("F_mu", (G * math.sin(th) * t[0], G * math.sin(th) * t[1]), up, "friction", surface=deg, lab=(34, 0))
    assert not d.conventions() + d.check()
    f.rect(cx - w / 2, cy - h / 2, w, h, "#f6f1e6", INK, 3, extra=f'transform="rotate({-deg} {cx} {cy})"')
    for x in d.forces:
        f.add(f'<g class="f" data-f="{x["sym"]}">'); d._arrow(x, True, 46); f.add("</g>")
    return _view(f.svg(), 110, 0, 470, 500)


def ramp(fid="kal46-ramp", sym=r"\alpha"):
    """Situation picture for the simulation and the friction slide: a box at rest on a plank, angle alpha, no forces."""
    f = Fig(fid, 340, "Tilannekuva: laatikko on levossa lankulla, jonka toinen pää on nostettu tolpan varaan kulmaan alfa.", size=38)
    x0, y0, deg = 60, 280, 26.0
    ground(f, 30, 570, 292)
    x1, y1 = P.plank(f, x0, y0, 460, deg)
    f.rect(x1 - 40, y1 + 12, 26, 280 - y1 - 1, SAND_DARK, P.WOOD_DARK, 2.5)
    P.box_on_slope(f, x0, y0, 280, 130, 90, deg)
    f.line(x0, y0, x0 + 190, y0, MUTED, 2, "6 6")
    arc(f, x0, y0, 120, deg)
    f.tex(x0 + 160, y0 - 28, sym, "middle", INK, 38, 80)
    return f.svg()


def _fr(name, curve, label, dashed=None):
    """An option of the prediction: friction force against the angle of the plank, no numbers."""
    f = Fig(f"kal46-opt-{name}", 300, label, size=40, width=340)
    ox, oy = 56, 246
    f.arrow(ox - 2, oy, 318, oy, INK, 3, 14); f.arrow(ox, oy + 2, ox, 40, INK, 3, 14)
    f.tex(306, 276, r"\alpha", "middle", INK, 40); f.tex(ox + 12, 30, r"F_\mu", "start", INK, 40, 90)
    for part in curve:
        pts = [(ox + 240 * a / 45, oy - 360 * v) for a, v in part]
        f.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), "none", COLD, 7)
    if dashed:
        a, v1, v2 = dashed
        f.line(ox + 240 * a / 45, oy - 360 * v1, ox + 240 * a / 45, oy - 360 * v2, COLD, 4, "9 7")
    return f.svg()


A0 = math.degrees(math.atan(0.50))          # the model of the friction graph: mu0 = 0,50, mu = 0,35
_REST = [(a, math.sin(math.radians(a))) for a in [i * A0 / 30 for i in range(31)]]
_SLIDE = [(a, 0.35 * math.cos(math.radians(a))) for a in [A0 + i * (45 - A0) / 20 for i in range(21)]]


def opt_const(): return _fr("a", [[(0, 0.45), (45, 0.45)]], "Kuvaaja: kitkavoima on sama kaikilla kulmilla.")
def opt_rise(): return _fr("b", [[(a, math.sin(math.radians(a))) for a in range(0, 46, 3)]], "Kuvaaja: kitkavoima kasvaa kulman mukana koko ajan.")
def opt_drop(): return _fr("c", [_REST, _SLIDE], "Kuvaaja: kitkavoima kasvaa, putoaa äkisti ja pienenee sen jälkeen hitaasti.",
                           (A0, math.sin(math.radians(A0)), 0.35 * math.cos(math.radians(A0))))
def opt_fall(): return _fr("d", [[(a, 0.5 * math.cos(math.radians(a * 2))) for a in range(0, 46, 3)]], "Kuvaaja: kitkavoima on suurin vaakatasossa ja pienenee kulman kasvaessa.")


def paino():
    """The same 60 kg on the Earth and on the Moon: the weight's arrows to one scale."""
    ge, gm = 60 * g, 60 * 1.62
    f = Fig("kal46-paino", 560, "Sama 60 kilogramman kappale Maassa ja Kuussa: painon nuoli on Kuussa noin kuudesosa Maan nuolesta.", size=40)
    for cx, place, G in ((150, "Maa", ge), (450, "Kuu", gm)):
        f.tex(cx, 34, rf"\text{{{place}}}", "middle", INK, 44, 120)
        cy = 150
        d = FBD(f, 0.5, body=(cx, cy, 150, 100))
        d.force("G", (0, -G), (cx, cy), "gravity", lab=(34, -6 if place == "Maa" else -24))
        d.draw()
        f.circle(cx, cy, 5, INK)
        f.tex(cx, 525, rf"G \approx {float(f'{G:.2g}'):.0f}\,\text{{N}}", "middle", FORCE, 42, 260)
    f.line(300, 70, 300, 470, RULE, 2, "8 8")
    return f.svg()


def push():
    """The lesson's model surface (N = 100 N, mu0 = 0,50, mu = 0,35) pulled with 30 N, 50 N and 60 N."""
    f = Fig("kal46-push", 450, "Kolme voimakuviota: sama laatikko, tukivoima 100 newtonia, vetona 30, 50 ja 60 newtonia. Kitka on ensin 30, sitten 50 "
            "ja lopuksi liukuvassa laatikossa 35 newtonia.", size=34, width=1200)
    for i, (F, Fmu, a) in enumerate(((30, 30, 0), (50, 50, 0), (60, 35, 1))):
        cx, cy, w, h = 200 + 400 * i, 215, 120, 76
        d = FBD(f, 1.35, body=(cx, cy, w, h), a_dir=(a, 0))
        d.force("G", (0, -100), (cx, cy), "gravity", lab=(28, -6))
        d.force("N", (0, 100), (cx + 30, cy + h / 2), "normal", surface=0, lab=(30, 6))
        d.force("F", (F, 0), (cx + w / 2, cy), "applied", lab=(6, -30))
        d.force("F_mu", (-Fmu, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, lab=(4, 30))
        assert not d.conventions() + d.check()
        f.rect(cx - w / 2, cy - h / 2, w, h, "#f6f1e6", INK, 2.5)
        for x in d.forces:
            if x["sym"] != "F_mu": d._arrow(x, True, 36)
        f.add(f'<g class="f" data-f="k{i}">')
        d._arrow(d.forces[-1], True, 36)
        f.tex(cx, 415, rf"F_\mu = {Fmu}\,\text{{N}}" + ("" if not a else r"\ \text{(liukuu)}"), "middle", FORCE, 34, 340)
        f.add("</g>")
        f.tex(cx, 26, rf"F = {F}\,\text{{N}}", "middle", INK, 38, 240)
    for x in (400, 800): f.line(x, 30, x, 425, RULE, 2, "8 8")
    return f.svg()


def truck():
    """Situation picture: a pickup that speeds up with a box on its bed (no forces)."""
    f = Fig("kal46-truck", 330, "Tilannekuva: avolava-auto lähtee kiihtyen liikkeelle oikealle, ja lavalla on laatikko, joka pysyy paikallaan.", size=36, width=340)
    ground(f, 14, 326, 268)
    f.path("M30,200 H196 V160 Q200,146 214,146 H246 Q262,148 270,176 L282,200 V236 H30 Z", COLD_LIGHT, INK, 2.5)
    f.path("M206,156 H240 Q252,158 258,186 H206 Z", GLASS, INK, 2)
    f.line(196, 200, 196, 236, INK, 2)
    for wx in (76, 232):
        f.circle(wx, 246, 21, INK); f.circle(wx, 246, 9, ALUMINIUM, METAL_EDGE, 1.5)
    f.rect(84, 150, 70, 50, SAND_LIGHT, GRAIN, 2.5); f.line(119, 150, 119, 172, GRAIN, 2)
    FBD(f, 1).motion(r"\overline{a}", (1, 0), (80, 104), 110, lab=(26, -4))
    return _view(f.svg(), 0, 60, 340, 240)


def truck_fbd():
    m, a = 20.0, 2.0
    G = m * g
    f = Fig("kal46-truckf", 360, "Voimakuvio: laatikkoon vaikuttavat paino G alas, lavan tukivoima N ylös ja lavan kitka eteenpäin.", size=36, width=340)
    cx, cy, w, h = 150, 186, 100, 70
    d = FBD(f, 0.72, body=(cx, cy, w, h), m=m, a=(a, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(28, -4))
    d.force("N", (0, G), (cx - 24, cy + h / 2), "normal", surface=0, lab=(-28, 8))
    d.force("F_mu", (m * a, 0), (cx + w / 2, cy + h / 2), "friction", surface=0, lab=(12, 28))
    d.draw()
    d.motion(r"\overline{a}", (1, 0), (cx + 70, cy - 60), 60)
    return _view(f.svg(), 30, 20, 280, 340)


def _slope_rest(f, cx, cy, deg, G=130.0, s=1.0, gx=(-30, 0), mu=None):
    """At rest (friction = G x), or sliding down with kinetic friction mu N when mu is given."""
    th = math.radians(deg); w, h = 100, 66
    t, nrm, bc, up, down, face = P.slope_frame(cx, cy, w, h, deg)
    d = FBD(f, s, body=(cx, cy, w, h, deg), a_dir=(0, 0) if mu is None else (-t[0], -t[1]))
    Fmu = G * math.sin(th) if mu is None else mu * G * math.cos(th)
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(-20, 18))
    d.force("N", (G * math.cos(th) * nrm[0], G * math.cos(th) * nrm[1]), (bc[0] + 18 * t[0], bc[1] - 18 * t[1]), "normal", surface=deg, lab=(-16, -12))
    d.force("F_mu", (Fmu * t[0], Fmu * t[1]), up, "friction", surface=deg, lab=(22, -6))
    d.component("G_x", "G", (-t[0], -t[1]), lab=gx)
    d.component("G_y", "G", (t[1], -t[0]), lab=(30, 4))
    d.draw()
    if mu is not None:
        d.motion(r"\overline{a}", (-t[0], -t[1]), (cx - 90, cy - 60), 80, lab=(-24, -6))


def slopes():
    """The same box on a gentle and on a steep slope, one scale."""
    f = Fig("kal46-slopes", 490, "Kaksi voimakuviota samassa mittakaavassa. Loivalla rinteellä laatikko on levossa: kitka on yhtä suuri kuin G x. Jyrkällä "
            "rinteellä laatikko liukuu: G x on kitkaa pidempi, G y ja tukivoima ovat lyhyempiä, ja kiihtyvyys osoittaa rinnettä alas.", size=34, width=900)
    for cx, deg in ((230, 15.0), (670, 40.0)):
        _slope_rest(f, cx, 190, deg, 185.0, gx=(-50, -24) if deg < 20 else (-24, 6), mu=None if deg < 20 else 0.35)
        f.tex(cx, 440, rf"\alpha = {deg:.0f}^\circ\text{{, {'levossa' if deg < 20 else 'liukuu'}}}", "middle", INK, 36, 400)
    f.line(450, 20, 450, 440, RULE, 2, "8 8")
    return f.svg()


def limit_fbd():
    """At the limit angle: the force diagram with the friction at its greatest, mu0 = tan alpha0."""
    f = Fig("kal46-limit", 380, "Voimakuvio rajakulmalla: paino G alas, tukivoima N kohtisuoraan ja lepokitka suurimmillaan rinnettä ylös. Painon "
            "komponentit katkoviivoin.", size=34, width=420)
    _slope_rest(f, 210, 170, 27.0, 160.0)
    return _view(f.svg(), 40, 20, 340, 360)


def ex_fbd():
    """The worked example's force diagram, drawn larger than on the page so the slide's labels have room."""
    m, deg, mu = P.EX["m"], P.EX["deg"], P.EX["mu"]
    th = math.radians(deg); G = m * g; N = G * math.cos(th); Fmu = mu * N; a = g * (math.sin(th) - mu * math.cos(th))
    f = Fig("kal46-exfbd", 560, "Voimakuvio: paino G alas, tukivoima N kohtisuoraan rinteestä ulos, liukukitka rinnettä ylös ja painon komponentit "
            "katkoviivoin. Akselit x rinnettä alas, y pinnasta ulos.", size=32)
    cx, cy, w, h = 300, 240, 160, 96
    t, nrm, bc, up, down, face = P.slope_frame(cx, cy, w, h, deg)
    d = FBD(f, 1.4, body=(cx, cy, w, h, deg), m=m, a=(-a * t[0], -a * t[1]))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(-26, 6))
    d.force("N", (N * nrm[0], N * nrm[1]), (bc[0] + 26 * t[0], bc[1] - 26 * t[1]), "normal", surface=deg, lab=(-30, -4))
    d.force("F_mu", (Fmu * t[0], Fmu * t[1]), up, "friction", surface=deg, lab=(30, 0))
    d.component("G_x", "G", (-t[0], -t[1]), lab=(-34, 8))
    d.component("G_y", "G", (t[1], -t[0]), lab=(36, 8))
    d.draw()
    d.motion(r"\overline{a}", (-t[0], -t[1]), (130, 130), 90)
    P.angle_arc(f, cx, cy, 130, -90, -90 + deg, r"25^\circ", lab_r=170)
    ox, oy, L = 540, 480, 56               # own axes: the y label stands clear of its arrow's head
    ax, ay = (math.cos(th), -math.sin(th)), (math.sin(th), math.cos(th))
    f.arrow(ox, oy, ox - L * ax[0], oy - L * ax[1], MUTED, 2, 10); f.arrow(ox, oy, ox - L * ay[0], oy - L * ay[1], MUTED, 2, 10)
    f.tex(ox - (L + 14) * ax[0], oy - (L + 14) * ax[1], "x", "middle", MUTED)
    f.tex(ox - (L + 14) * ay[0] - 14, oy - (L + 14) * ay[1] - 8, "y", "middle", MUTED)
    return f.svg()


def ex_situation():
    """The worked example: a moving box slides down the 25° loading ramp behind a van (no forces)."""
    f = Fig("kal46-exsit", 380, "Tilannekuva: muuttolaatikko, 18 kilogrammaa, liukuu lastaussiltaa alas. Silta on 25 asteen kulmassa vaakatasoon nähden.", size=36)
    x0, y0, deg = 40, 340, 25.0
    ground(f, 20, 580, 352)
    t = math.radians(deg); L = 390
    x1, y1 = x0 + L * math.cos(t), y0 - L * math.sin(t)
    f.rect(x1, y1 - 120, 580 - x1, 318 - y1 + 120, WHITE, INK, 3, 8)
    f.rect(x1 + 6, y1 - 104, 110, 104, IRON, INK, 2)                     # the open rear: the dark cargo space
    f.rect(x1 + 126, y1 - 100, 46, 46, GLASS, INK, 2.5, 6)
    f.rect(x1, y1, 580 - x1, 22, ALUMINIUM, INK, 2.5)
    f.circle(500, 318, 34, INK); f.circle(500, 318, 14, ALUMINIUM)
    P.plank(f, x0, y0, L, deg)
    c = P.box_on_slope(f, x0, y0, 250, 104, 76, deg)
    f.line(x0, y0, x0 + 170, y0, MUTED, 2, "6 6")
    arc(f, x0, y0, 120, deg)
    f.tex(x0 + 172, y0 - 26, r"25^\circ", "middle", INK, 36, 110)
    vx, vy = 140, 170
    FBD(f, 1).motion(r"\overline{v}", (-math.cos(t), -math.sin(t)), (vx, vy), 90, lab=(70, -52))
    return f.svg()


FIGURES = {"title": title, "ramp": ramp, "ramp0": lambda: ramp("kal46-ramp0", r"\alpha_0"), "opt-const": opt_const, "opt-rise": opt_rise, "opt-drop": opt_drop, "opt-fall": opt_fall,
           "paino": paino, "push": push, "truck": truck, "truck-fbd": truck_fbd, "slopes": slopes, "limit": limit_fbd, "ex": ex_situation, "ex-fbd": ex_fbd}
