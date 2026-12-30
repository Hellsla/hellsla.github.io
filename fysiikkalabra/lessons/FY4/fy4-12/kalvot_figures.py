"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Body A (car, bus) is green, body B
(cyclist, runner) brown, velocity arrows blue, as in the page's figures (figures.py). Positions and arrow lengths are to
scale inside each figure."""
import re
import pathlib
import importlib.util
from figlib import Fig, Axes, INK, MUTED, WHITE, METAL_EDGE, GOOD, GOOD_LIGHT, SAND, SAND_DARK, HOT, COLD, n
import herolib as H
import figlib

_spec = importlib.util.spec_from_file_location("fy412_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
A_COL, B_COL = page.A_COL, page.B_COL


def _car(f, x, y, sc=0.5, col=A_COL, pre="kc"):
    """The page's car centred at x, tyres on the ground y."""
    page.car(f, x - 122 * sc, y - 7 * sc, sc, col, GOOD_LIGHT if col == A_COL else SAND, pre)
    # the page's trim line writes "H x,y", which also draws a stray line to x = y: keep only the x
    f.body = [re.sub(r'H([\d.-]+),[\d.-]+" fill', r'H\1" fill', e) for e in f.body]


def _rider(f, x, y, L=58, r=19):
    """A cyclist centred at x, tyres on the ground y."""
    H.rider(f, x - L / 2, x + L / 2, y - r, r, B_COL, SAND, HOT)


def _road(f, y, x0=10, x1=590):
    f.rect(x0, y, x1 - x0, 9, METAL_EDGE)


def _axis(f, y, X, ticks, label=r"x\ (\text{m})", end=575):
    f.arrow(10, y, end, y, INK, 2.5, 13)
    for m, text in ticks:
        f.line(X(m), y - 5, X(m), y + 8, INK, 2)
        f.tex(X(m), y + 30, text, "middle")


def _dot(f, x, y1, y2, col):
    f.line(x, y1, x, y2, MUTED, 2, "6 5")
    f.circle(x, y2, 8, col, WHITE, 2)


def title():
    f = Fig("kal-title", 500, "Auto A ja pyöräilijä B samalla tiellä sekä niiden (t,x)-kuvaajat, jotka leikkaavat kohtaamisessa.", size=30)
    _road(f, 138)
    _car(f, 130, 138, 0.62, pre="kt")
    _rider(f, 390, 138, 74, 24)
    f.tex(130, 34, r"\text{A}", "middle", A_COL, 36)
    f.tex(438, 42, r"\text{B}", "middle", B_COL, 36)
    ax = Axes(f, (90, 456), (480, 212), x=(0, 8), y=(0, 56), xticks=[], yticks=[], xlabel=r"t", ylabel=r"x", origin_label=False)
    f.add('<g class="f" data-f="g">')
    ax.curve(lambda t: t * t, 0, 7.4, A_COL, 5)
    ax.line([(0, 16), (7.4, 16 + 4 * 7.4)], B_COL, 5)
    f.tex(ax.X(7.4) + 12, ax.Y(54), r"x_\text{A}", "start", A_COL, 34)
    f.tex(ax.X(7.4) + 12, ax.Y(44), r"x_\text{B}", "start", B_COL, 34)
    f.add("</g>")
    f.add('<g class="f" data-f="p">')
    t = 2 + 20 ** 0.5
    ax.guide(t, t * t)
    ax.point(t, t * t, INK, 10)
    f.add("</g>")
    return f.svg()


def start():
    """Case 1 of the simulation at t = 0: A at 10 m, 4,0 m/s to the right; B at 70 m, 2,0 m/s to the left."""
    f = Fig("kal-start", 300, "Hetki t = 0: kappale A on paikassa 10 m ja liikkuu nopeudella 4,0 m/s oikealle, kappale B on paikassa 70 m ja liikkuu "
            "nopeudella 2,0 m/s vasemmalle.", size=28)
    X = lambda m: 40 + m * 6.4
    _axis(f, 228, X, [(m, f"{m}") for m in (0, 10, 40, 70)])
    f.tex(575, 196, r"x\ (\text{m})", "end")
    for m, col, name, v in ((10, A_COL, "A", 4.0), (70, B_COL, "B", -2.0)):
        x = X(m)
        _dot(f, x, 137, 228, col)
        f.circle(x, 120, 24, col, WHITE, 2.5)
        f.tex(x, 120, rf"\text{{{name}}}", "middle", WHITE, 30)
        s = 1 if v > 0 else -1
        f.arrow(x + s * 32, 120, x + s * (32 + abs(v) * 30), 120, COLD, 6, 20)
    f.tex(X(10) + 90, 70, r"4{,}0\,\text{m/s}", "middle", COLD, 28, 180)
    f.tex(X(70) - 70, 70, r"2{,}0\,\text{m/s}", "middle", COLD, 28, 180)
    return f.svg()


def pass_start():
    """Same place at t = 0: the car at rest, the cyclist passing it."""
    f = Fig("kal-pass", 340, "Hetki t = 0: levossa oleva auto A ja tasaisesti ajava pyöräilijä B ovat samassa kohdassa. Vain pyöräilijällä on nopeus.", size=30)
    _road(f, 135)
    _road(f, 285)
    x = 180
    f.line(x, 30, x, 308, MUTED, 2, "7 6")
    _car(f, x, 135, 0.6, pre="kp")
    _rider(f, x, 285, 74, 24)
    f.arrow(x + 66, 240, x + 246, 240, COLD, 7, 22)
    f.tex(x + 160, 205, r"\overline{v}_\text{B}", "middle", COLD, 36)
    f.tex(x + 210, 90, r"v_\text{A} = 0", "middle", INK, 34, 180)
    f.tex(52, 90, r"\text{A}", "middle", A_COL, 36)
    f.tex(52, 240, r"\text{B}", "middle", B_COL, 36)
    f.tex(x + 14, 322, r"t = 0", "start", INK, 30, 110)
    return f.svg()


def parallel():
    """Two cars with the same velocity, 50 m apart: the lines of the (t,x) graph are parallel."""
    f = Fig("kal-par", 500, "Kaksi autoa 50 metrin päässä toisistaan ajaa samalla nopeudella. Niiden (t,x)-kuvaajat ovat yhdensuuntaiset suorat.", size=30)
    X = lambda m: 130 + m * 6.4
    _road(f, 140)
    for m, pre, col in ((0, "kq", A_COL), (50, "kr", B_COL)):
        x = X(m)
        _car(f, x, 140, 0.48, col, pre)
        f.arrow(x - 40, 56, x + 60, 56, COLD, 6, 20)
    f.tex(X(0) + 12, 24, r"\overline{v}", "middle", COLD, 34)
    f.tex(X(50) + 12, 24, r"\overline{v}", "middle", COLD, 34)
    for m in (0, 50):
        f.line(X(m), 154, X(m), 188, INK, 2.5)
    f.line(X(0), 176, X(50), 176, INK, 2.5)
    f.tex(X(25), 204, r"50\,\text{m}", "middle", INK, 30, 150)
    f.add('<g class="f" data-f="g">')
    ax = Axes(f, (90, 460), (480, 262), x=(0, 8), y=(0, 120), xticks=[], yticks=[], xlabel=r"t", ylabel=r"x", origin_label=False)
    ax.line([(0, 0), (7.4, 74)], A_COL, 5)
    ax.line([(0, 40), (7.4, 114)], B_COL, 5)
    f.add("</g>")
    return f.svg()


def scene():
    """The worked example at t = 0, to scale: the car at the stop line, the cyclist 16 m ahead."""
    f = Fig("kal-scene", 340, "Hetki t = 0: auto A seisoo pysäytysviivalla paikassa 0, pyöräilijä B on 16 m edellä ja ajaa nopeudella 6,0 m/s.", size=30)
    X = lambda m: 150 + m * 20
    _road(f, 212)
    f.rect(X(0) - 4, 196, 8, 25, INK)
    _car(f, X(0), 212, 0.56, pre="ks")
    _rider(f, X(16), 212, 74, 24)
    f.arrow(X(16) - 20, 106, X(16) + 70, 106, COLD, 7, 22)
    f.tex(X(16) + 20, 58, r"6{,}0\,\text{m/s}", "middle", COLD, 34, 200)
    f.tex(X(0), 108, r"a = 2{,}0\,\text{m/s}^2", "middle", INK, 32, 270)
    _axis(f, 262, X, [(0, "0"), (16, "16")])
    f.tex(575, 296, r"x\ (\text{m})", "end")
    f.circle(X(0), 262, 8, A_COL, WHITE, 2); f.circle(X(16), 262, 8, B_COL, WHITE, 2)
    f.tex(X(0) - 100, 170, r"\text{A}", "middle", A_COL, 36)
    f.tex(X(16) + 80, 170, r"\text{B}", "middle", B_COL, 36)
    return f.svg()


def _widen(svg, text, w, dx=0, dy=0):
    """The label holding `text` in a page figure: a wider box (so it does not wrap when enlarged), moved by dx, dy."""
    for m in re.finditer(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"[^>]*>(?:(?!</foreignObject>).)*</foreignObject>', svg):
        if text in m[0]:
            new = m[0].replace(f'x="{m[1]}" y="{m[2]}" width="{m[3]}"', f'x="{float(m[1]) + dx:g}" y="{float(m[2]) + dy:g}" width="{w}"')
            svg = svg.replace(m[0], new)
    return svg


def tilanne():
    """The page's figure with boxes wide enough for the enlarged labels."""
    svg = page.tilanne()
    svg = _widen(svg, "$t = 0$", 130)
    svg = _widen(svg, r"$t = 12\,\text{s}$", 160)
    return _widen(svg, r"x_\text{A} = x_\text{B}", 250, -10, -8)


def overtake():
    """The page's figure with the word "lähtö" lifted off the graphs."""
    return _widen(page.kaava(), r"\text{%s}" % figlib.TEXTS.get("lähtö", "lähtö"), 110, 0, -55)


def gap():
    """The page's (t,v) figure with "−9 m" moved off the dashed line."""
    return _widen(page.vt(), "-9", 70, -18, -6)


def types():
    """(t,x): a uniform motion is a straight line, a uniformly accelerated one a parabola."""
    f = Fig("kal-types", 460, "(t,x)-kuvaaja: tasaisen liikkeen kuvaaja on suora ja tasaisesti kiihtyvän liikkeen kuvaaja paraabeli.", size=32)
    ax = Axes(f, (80, 400), (440, 80), x=(0, 8), y=(0, 64), xticks=[], yticks=[], xlabel=r"t", ylabel=r"x", origin_label=False)
    ax.line([(0, 16), (8, 48)], B_COL, 5)
    ax.curve(lambda t: t * t, 0, 8, A_COL, 5)
    f.tex(ax.X(0.3), ax.Y(38), r"\text{tasainen}", "start", B_COL, 34, 180)
    f.tex(ax.X(6.6), ax.Y(58), r"\text{kiihtyvä}", "end", A_COL, 34, 180)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="30 30 480 400"')


def solution():
    """The worked example's (t,x) graph with few, large ticks."""
    f = Fig("kal-sol", 500, "(t,x)-kuvaaja: auton paraabeli ja pyöräilijän suora, joka alkaa paikasta 16 m, leikkaavat hetkellä 8,0 s paikassa 64 m.", size=32)
    ax = Axes(f, (96, 436), (450, 78), x=(0, 10), y=(0, 100), xticks=[4], yticks=[16], xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})")
    ax.curve(lambda t: t * t, 0, 10, A_COL, 5)
    ax.line([(0, 16), (10, 76)], B_COL, 5)
    ax.point(0, 16, B_COL, 9); ax.point(0, 0, A_COL, 9)
    f.tex(ax.X(10) + 10, ax.Y(100), r"x_\text{A}", "start", A_COL)
    f.tex(ax.X(10) + 10, ax.Y(76), r"x_\text{B}", "start", B_COL)
    f.add('<g class="f" data-f="ans">')                  # the answer: its guides, numbers and point
    ax.guide(8, 64)
    f.line(ax.X(8), ax.y0, ax.X(8), ax.y0 + 7, INK, 2); f.tex(ax.X(8), ax.y0 + 24, "8", "middle")
    f.line(ax.x0 - 7, ax.Y(64), ax.x0, ax.Y(64), INK, 2); f.tex(ax.x0 - 12, ax.Y(64), "64", "end")
    ax.point(8, 64, INK, 10)
    f.add("</g>")
    return f.svg()


def twice():
    """(t,x) graph: a bus from rest (a = 1,0 m/s²) from 0 and a runner from −5,0 m at 4,0 m/s."""
    f = Fig("kal-twice", 440, "(t,x)-kuvaaja: levosta lähtevän bussin A paraabeli ja juoksijan B suora leikkaavat kaksi kertaa, noin hetkillä 1,6 s ja 6,4 s.", size=30)
    ax = Axes(f, (92, 370), (480, 62), x=(0, 8), y=(-8, 32), xticks=[2, 4, 6, 8], yticks=[0, 10, 20, 30],
              xlabel=r"t\ (\text{s})", ylabel=r"x\ (\text{m})", x_at=0, origin_label=False, ticks_below=True)
    f.add('<g class="f" data-f="p">')                    # only the axes before the reveal
    ax.curve(lambda t: 0.5 * t * t, 0, 8, A_COL, 4.5)
    ax.line([(0, -5), (8, 27)], B_COL, 4.5)
    f.tex(ax.X(8) + 10, ax.Y(32), r"x_\text{A}", "start", A_COL)
    f.tex(ax.X(8) + 10, ax.Y(25), r"x_\text{B}", "start", B_COL)
    for t in (4 - 6 ** 0.5, 4 + 6 ** 0.5):
        ax.point(t, 0.5 * t * t, INK, 10)
    f.add("</g>")
    return f.svg()


FIGURES = {"title": title, "start": start, "pass-start": pass_start, "parallel": parallel, "scene": scene, "twice": twice,
           "tilanne": tilanne, "overtake": overtake, "types": types, "gap": gap, "solution": solution}
