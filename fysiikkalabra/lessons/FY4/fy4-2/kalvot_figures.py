"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
velocity blue, acceleration orange; bodies and paths ink or muted."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, Axes, INK, MUTED, WHITE, IRON, ALUMINIUM, SAND, SAND_LIGHT, SAND_DARK, WATER_LIGHT, WATER, COLD, COLD_LIGHT, HEAT, GOOD, COPPER, fi, n

V, A = COLD, HEAT


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _stone(f, x, y, r=17):
    f.circle(x, y, r, IRON, INK, 3)
    f.circle(x - r / 3, y - r / 3, r / 4, ALUMINIUM)


def title():
    f = Fig("kal-title", 520, "Pudotettu kivi sekunnin välein: välit kasvavat suhteessa 1 : 3 : 5, sininen nopeusnuoli pitenee tasaisesti ja oranssi kiihtyvyysnuoli pysyy samana.", size=34)
    x, y0, u = 250, 40, 46
    ys = [y0 + u * t * t for t in range(4)]
    for t, y in enumerate(ys):
        f.line(105, y, x - 26, y, MUTED, 2, "7 6")
        f.tex(95, y, r"%d\,\text{s}" % t, "end", INK, 32, 80)
        if t: f.arrow(x + 48, y - 26 * t, x + 48, y + 26 * t, V, 8, 22)
        _stone(f, x, y, 20)
    f.tex(x + 68, ys[3] - 40, r"\overline{v}", "start", V, 46)
    f.arrow(x + 180, 160, x + 180, 270, A, 8, 26)
    f.tex(x + 200, 215, r"\overline{a}", "start", A, 46)
    return crop(f.svg(), 10, 0, 500, 540)


def _opt(kind, what):
    f = Fig("kal-opt-" + kind, 240, "Vaihtoehto: pallo lakipisteessään, " + what + ".", size=30)
    cx = 250
    f.line(cx - 80, 90, cx + 40, 90, MUTED, 2, "7 6")
    f.circle(cx, 120, 30, "#c0563a", INK, 3)
    if kind == "up":
        f.arrow(cx + 60, 150, cx + 60, 50, A, 8, 26); f.tex(cx + 76, 100, r"\overline{a}", "start", A, 42, 70)
    elif kind == "zero":
        f.tex(cx + 45, 120, r"\overline{a} = \overline{0}", "start", A, 40, 150)
    elif kind == "down":
        f.arrow(cx + 60, 95, cx + 60, 215, A, 8, 26); f.tex(cx + 76, 155, r"a = g", "start", A, 40, 130)
    else:
        f.arrow(cx + 60, 105, cx + 60, 160, A, 8, 26); f.tex(cx + 76, 135, r"a < g", "start", A, 40, 130)
    return crop(f.svg(), 165, 10, 300, 220)


def signs():
    f = Fig("kal-signs", 460, "Kaksi kärryä, positiivinen suunta oikealle. Kummankin kiihtyvyys osoittaa vasemmalle. Vasemmalle liikkuvan kärryn nopeus on samaan suuntaan ja vauhti kasvaa, oikealle liikkuvan nopeus on vastakkainen ja vauhti pienenee.", size=34)
    f.arrow(200, 34, 400, 34, INK, 4, 16); f.tex(420, 34, "+", "start", INK, 40)
    for y, vdir, key, name in ((195, -1, "kasvaa", r"\text{vauhti kasvaa}"), (400, 1, "pienenee", r"\text{vauhti pienenee}")):
        f.rect(24, y, 552, 10, SAND_LIGHT); f.line(24, y, 576, y, INK, 3)
        f.rect(255, y - 52, 90, 34, ALUMINIUM, INK, 3, 8)
        for wx in (275, 325): f.circle(wx, y - 14, 14, IRON, INK, 3)
        vx = 300 + vdir * 62
        f.arrow(vx, y - 36, vx + vdir * 140, y - 36, V, 8, 24)
        f.tex(vx + vdir * 80, y - 70, r"\overline{v}", "middle", V, 40)
        f.arrow(360, y - 100, 250, y - 100, A, 8, 24)
        f.tex(375, y - 100, r"\overline{a}", "start", A, 40)
        f.add(f'<g class="f" data-f="{key}">')          # the answer: on the step of the text that says it
        f.tex(300, y + 36, name, "middle", INK, 34, 330)
        f.add("</g>")
    return crop(f.svg(), 14, 8, 572, 440)


def drop():
    f = Fig("kal-drop", 460, "Tennispallo ja teräskuula pudotetaan samalta korkeudelta. Ne ovat joka hetki samalla korkeudella ja kummankin kiihtyvyys on g alaspäin.", size=34)
    ys = [60 + 20 * t * t for t in range(4)]
    for y in ys:
        f.line(130, y, 470, y, MUTED, 2, "7 6")
        f.circle(200, y, 24, "#c8d846", INK, 3)
        f.path(f"M{n(183)},{n(y - 17)} q24,17 0,34 M{n(217)},{n(y - 17)} q-24,17 0,34", "none", WHITE, 3)
        _stone(f, 400, y, 17)
    for x in (254, 448):
        f.arrow(x, 150, x, 250, A, 7, 22)
    f.tex(272, 205, "g", "start", A, 46); f.tex(466, 205, "g", "start", A, 46)
    f.rect(100, 265, 400, 10, SAND_DARK)
    f.tex(200, 320, r"\text{tennispallo}", "middle", INK, 34, 230)
    f.tex(400, 320, r"\text{teräskuula}", "middle", INK, 34, 230)
    return crop(f.svg(), 76, 20, 454, 325)


def throw():
    f = Fig("kal-throw", 460, "Ylös heitetty pallo noustessa, lakipisteessä ja pudotessa. Nopeus osoittaa ylös, on nolla ja osoittaa alas; kiihtyvyys g osoittaa joka kohdassa alas ja on yhtä suuri.", size=34)
    for x, y, v, name in ((110, 250, -1, "nousee"), (320, 130, 0, "lakipiste"), (530, 250, 1, "putoaa")):
        f.circle(x, y, 26, "#c0563a", INK, 3)
        if v:
            f.arrow(x - 45, y - v * 60, x - 45, y + v * 60, V, 8, 24)
            f.tex(x - 62, y, r"\overline{v}", "end", V, 42)
        else:
            f.tex(x - 40, y, r"\overline{v} = \overline{0}", "end", V, 40, 160)
        f.arrow(x + 45, y - 5, x + 45, y + 95, A, 8, 24)
        f.tex(x + 62, y + 60, r"\overline{a}", "start", A, 42)
        f.tex(x, 405, r"\text{%s}" % name, "middle", INK, 34, 190)
    return crop(f.svg(), 0, 55, 620, 385)


FALL_T = [0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
FALL_S = [0.002, 0.018, 0.065, 0.128, 0.223, 0.338, 0.477, 0.646, 0.832]


def fit():
    import numpy as np
    f = Fig("kal-fit", 420, "Pudotetun teräskuulan putoamismatka ajan funktiona: mittauspisteet ja niihin sovitettu toisen asteen käyrä.", size=30)
    ax = Axes(f, (110, 350), (540, 60), x=(0, 0.45), y=(0, 0.9), xticks=[0.1, 0.2, 0.3, 0.4], yticks=[0.2, 0.4, 0.6, 0.8],
              xlabel=r"t\,(\text{s})", ylabel=r"s\,(\text{m})")
    a, b, c = np.polyfit(FALL_T, FALL_S, 2)
    f.add('<g class="f" data-f="fit">')
    ax.curve(lambda t: a * t * t + b * t + c, 0, 0.41, V, 4)
    f.add("</g>")
    for t, s in zip(FALL_T, FALL_S): ax.point(t, s, INK, 8)
    return crop(f.svg(), 20, 0, 620, 410)


def bike():
    f = Fig("kal-bike", 460, "Pyöräilijä mäen alussa: alkunopeus 4,0 metriä sekunnissa ja kiihtyvyys 0,50 metriä sekunnissa toiseen alamäen suuntaan, mäen pituus 60 metriä.", size=34)
    x0, y0, x1, y1 = 40, 190, 570, 370
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    f.path(f"M{x0},{y0} L{x1},{y1} L{x0},{y1} Z", SAND_LIGHT)
    f.line(x0, y0, x1, y1, INK, 4)
    f.add(f'<g transform="translate({x0},{y0}) rotate({ang:.2f}) translate(40,0)">')
    for wx in (-38, 38): f.circle(wx, -27, 26, "none", INK, 5)
    f.path("M-38,-27 L-5,-30 L20,-62 L-18,-62 L-5,-30 M20,-62 L38,-27 M20,-62 L26,-76 H38", "none", IRON, 5)
    f.path("M-18,-68 L-2,-112 L26,-78 M-18,-68 L4,-52 L-5,-30", "none", GOOD, 9, 'stroke-linecap="round"')
    f.circle(10, -130, 15, COPPER, INK, 3)
    f.add("</g>")
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def along(d, up):
        return x0 + ux * d + uy * up, y0 + uy * d - ux * up
    p, q = along(190, 70), along(340, 70)
    f.arrow(*p, *q, V, 8, 26)
    f.tex(q[0] - 10, q[1] - 66, r"v_0 = 4{,}0\,\text{m/s}", "middle", V, 34, 260)
    p, q = along(285, 22), along(385, 22)
    f.arrow(*p, *q, A, 8, 26)
    f.tex(q[0] + 18, q[1] - 18, r"\overline{a}", "start", A, 44)
    p, q = along(0, -45), along(math.hypot(x1 - x0, y1 - y0), -45)
    f.line(*p, *q, INK, 2.5)
    for pt in (p, q): f.line(pt[0] + uy * 12, pt[1] - ux * 12, pt[0] - uy * 12, pt[1] + ux * 12, INK, 2.5)
    f.tex((p[0] + q[0]) / 2 - 60, (p[1] + q[1]) / 2 + 72, r"60\,\text{m}", "middle", INK, 34, 150)
    return crop(f.svg(), 8, 30, 582, 420)


def secant():
    f = Fig("kal-secant", 420, "Kuvaaja paikka ajan funktiona: käyrän kahden pisteen kautta kulkeva suora. Paljastuksessa käyrälle piirretään tangentti yhteen pisteeseen.", size=30)
    ax = Axes(f, (70, 360), (500, 50), x=(0, 10), y=(0, 10), xticks=[], yticks=[], grid=False, origin_label=False, xlabel="t", ylabel="x")
    x = lambda t: 0.1 * t * t
    ax.curve(x, 0, 9.8, INK, 4)
    ax.line([(2.0, x(3) - 0.11 * 10), (9.5, x(3) + 1.1 * 6.5)], MUTED, 3)
    for t in (3, 8): ax.point(t, x(t), INK, 9)
    f.tex(ax.X(8) - 20, ax.Y(x(8)) - 30, r"\text{suora}", "end", MUTED, 32, 120)
    f.add('<g class="f" data-f="tan">')
    t0 = 5.5
    tl = lambda t: x(t0) + 0.2 * t0 * (t - t0)
    ax.line([(3.0, tl(3.0)), (9.8, tl(9.8))], V, 4, "11 8")
    ax.point(t0, x(t0), V, 9)
    f.tex(ax.X(9.8) - 40, ax.Y(tl(9.8)) + 50, r"\text{tangentti}", "start", V, 32, 170)
    f.add("</g>")
    return crop(f.svg(), 30, 0, 600, 400)


def bridge():
    f = Fig("kal-bridge", 460, "Kivi pudotetaan levosta sillalta veteen; putoamisaika on 1,8 sekuntia ja sillan korkeus h kysytään.", size=36)
    f.rect(20, 380, 560, 60, WATER_LIGHT)
    f.line(20, 380, 580, 380, WATER, 4)
    f.rect(60, 80, 300, 24, IRON, INK, 3)
    f.rect(100, 104, 40, 296, SAND_DARK, INK, 3)
    f.line(60, 45, 320, 45, COPPER, 7)
    for x in range(70, 330, 50): f.line(x, 45, x, 80, COPPER, 5)
    _stone(f, 395, 92, 17)
    f.line(395, 115, 395, 361, MUTED, 2.5, "9 8")
    _stone(f, 395, 363, 17)
    f.line(470, 109, 470, 380, INK, 3)
    for y in (109, 380): f.line(456, y, 484, y, INK, 3)
    f.tex(490, 236, "h", "start", INK, 46)
    f.tex(260, 236, r"t = 1{,}8\,\text{s}", "middle", INK, 36, 200)
    return crop(f.svg(), 40, 25, 510, 430)


def seconds():
    f = Fig("kal-seconds", 520, "Pudotetun kiven paikka 0, 1, 2 ja 3 sekunnin kohdalla: peräkkäisten sekuntien matkat ovat 4,9 metriä, 14,7 metriä ja 24,5 metriä.", size=34)
    x, y0, u = 190, 30, 48
    ys = [y0 + u * t * t for t in range(4)]
    for t, y in enumerate(ys):
        f.line(100, y, 300, y, MUTED, 2, "7 6")
        f.tex(90, y, r"%d\,\text{s}" % t, "end", INK, 32, 80)
        _stone(f, x, y, 16)
    for i in range(3):
        lab = fi(round(0.5 * 9.81 * ((i + 1) ** 2 - i ** 2), 1)) + r"\,\text{m}"
        f.line(300, ys[i] + 3, 300, ys[i + 1] - 3, INK, 4)
        f.line(288, ys[i] + 3, 312, ys[i] + 3, INK, 3); f.line(288, ys[i + 1] - 3, 312, ys[i + 1] - 3, INK, 3)
        f.tex(325, (ys[i] + ys[i + 1]) / 2, lab, "start", INK, 34, 170)
    return crop(f.svg(), 10, 0, 500, 485)


def _page(name, box):
    """The page's figure with its labels kept on one line when the slide draws them larger."""
    spec = importlib.util.spec_from_file_location("fy42_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')
    return crop(svg, *box)


def tv_graph():
    """The page's figure with what answers the title (the formula and the signs of a) on a step of its own."""
    svg = _page("tv-graph", (-20, 0, 660, 315))
    out, k = re.subn(r'<foreignObject (?:(?!</foreignObject>).)*?</foreignObject>',
                     lambda m: f'<g class="f" data-f="a">{m[0]}</g>' if re.search(r"a = \\dfrac|a (?:&gt;|&lt;|=|>|<) 0", m[0]) else m[0], svg, flags=re.S)
    assert out.count('data-f="a"') == 4
    return out


def strobe():
    """The page's figure with the divider a little higher, clear of the enlarged label under it."""
    svg = _page("strobe", (0, 0, 600, 368))
    out = svg.replace('y1="196" x2="576" y2="196"', 'y1="188" x2="576" y2="188"')
    assert out != svg
    return out


FIGURES = {"strobe": strobe, "tv-graph": tv_graph, "tangent": lambda: _page("tangent", (30, 0, 560, 340)),
           "title": title, "opt-up": lambda: _opt("up", "kiihtyvyys ylöspäin"), "opt-zero": lambda: _opt("zero", "kiihtyvyys nolla"),
           "opt-down": lambda: _opt("down", "kiihtyvyys g alaspäin"), "opt-less": lambda: _opt("less", "kiihtyvyys alaspäin ja pienempi kuin g"),
           "secant": secant, "signs": signs, "drop": drop, "throw": throw, "fit": fit, "bike": bike, "bridge": bridge, "seconds": seconds}
