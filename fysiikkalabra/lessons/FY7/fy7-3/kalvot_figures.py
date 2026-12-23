"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
current violet, magnetic field green."""
import importlib.util
import math
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, COPPER, GLASS, METAL_EDGE, SAND, SAND_LIGHT, GOOD

CURRENT, FIELD = "#7048e8", GOOD


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def head(f, x, y, ang, color, s=20):
    """A filled arrowhead with its tip at (x, y) pointing at the angle ang (radians, SVG y down)."""
    c, si = math.cos(ang), math.sin(ang)
    bx, by = x - c * s, y - si * s
    hw = s * 0.5
    f.path(f"M{x:.1f},{y:.1f} L{bx - si * hw:.1f},{by + c * hw:.1f} L{bx + si * hw:.1f},{by - c * hw:.1f} Z", color)


def dot_out(f, x, y, r, color=CURRENT):
    f.circle(x, y, r, WHITE, color, 4)
    f.circle(x, y, r * 0.3, color)


def cross_in(f, x, y, r, color=CURRENT):
    f.circle(x, y, r, WHITE, color, 4)
    d = r * 0.55
    f.line(x - d, y - d, x + d, y + d, color, 4)
    f.line(x - d, y + d, x + d, y - d, color, 4)


def _half(f, cx, y, rx, ry, front, w=4):
    sweep = 1 if front else 1
    a, b = (cx + rx, cx - rx) if front else (cx - rx, cx + rx)
    f.path(f"M{a},{y} A{rx},{ry} 0 0 {sweep} {b},{y}", stroke=FIELD, w=w, extra="" if front else 'stroke-opacity="0.55"')


def title():
    f = Fig("kal-title", 500, "Pystysuora virtajohdin levyn läpi: virta ylöspäin ja sitä kiertävät magneettikentän kenttäviivat.", size=46)
    cx, ell = 270, [(190, 120, 34), (340, 170, 46)]
    f.path("M40,300 L560,300 L500,390 L40,390 Z" if False else "M75,300 L525,300 L475,390 L25,390 Z", SAND_LIGHT, SAND, 3)
    def back():
        for y, rx, ry in ell: _half(f, cx, y, rx, ry, False)
    step(f, "B", back)
    f.rect(cx - 9, 40, 18, 430, COPPER, INK, 3, 4)
    def I():
        f.arrow(cx + 40, 130, cx + 40, 40, CURRENT, 8, 28)
        f.tex(cx + 66, 74, "I", "start", CURRENT, 52)
    def B():
        for y, rx, ry in ell:
            _half(f, cx, y, rx, ry, True, 5)
            head(f, cx - 30, y + ry, 0, FIELD, 28)     # front half rightwards: counter-clockwise seen from above
        f.tex(cx + 184, 300, r"\overline{B}", "start", FIELD, 52)
    step(f, "I", I); step(f, "B", B)
    return crop(f.svg(), 20, 15, 560, 465)


def dot_cross():
    f = Fig("kal-dotcross", 400, "Kaksi johdinta päästä katsottuna. Vasemmalla virta kohti katsojaa (piste) ja kenttä kiertää vastapäivään; "
            "oikealla virta poispäin (risti) ja kenttä kiertää myötäpäivään.", size=34)
    for cx, out, key in ((150, True, "a"), (450, False, "b")):
        def draw(cx=cx, out=out):
            r = 110
            f.circle(cx, 180, r, "none", FIELD, 5)
            for a in (90, 210, 330):
                t = math.radians(a)
                x, y = cx + r * math.cos(t), 180 - r * math.sin(t)
                ang = -t - math.pi / 2 if out else -t + math.pi / 2
                head(f, x + 13 * math.cos(ang), y + 13 * math.sin(ang), ang, FIELD, 30)
            (dot_out if out else cross_in)(f, cx, 180, 30)
            f.tex(cx, 340, r"\text{kohti sinua}" if out else r"\text{sinusta pois}", "middle", INK, 34, 280)
        step(f, key, draw)
    return crop(f.svg(), 18, 45, 564, 325)


def wire_down():
    f = Fig("kal-down", 440, "Pystysuora johdin, jossa virta kulkee alaspäin. Johtimen ympärillä on kenttäviiva ilman suuntaa, ja sitä katsotaan ylhäältä.", size=38)
    cx = 300
    _half(f, cx, 250, 170, 50, False)
    f.rect(cx - 9, 40, 18, 380, COPPER, INK, 3, 4)
    _half(f, cx, 250, 170, 50, True, 5)
    f.arrow(cx + 40, 60, cx + 40, 165, CURRENT, 8, 28)
    f.tex(cx + 66, 110, "I", "start", CURRENT, 46)
    f.arrow(130, 60, 130, 150, INK, 5, 22)
    f.tex(130, 34, r"\text{katse}", "middle", INK, 38, 160)
    f.tex(cx + 180, 190, "?", "middle", FIELD, 56)
    return crop(f.svg(), 50, 8, 470, 420)


def _wire_p(solved):
    label = "Pystysuora johdin, virta ylöspäin, ja piste P johtimen oikealla puolella etäisyydellä r."
    if solved: label += " Pisteessä P magneettikenttä osoittaa paperiin sisään; kenttäviiva kiertää johdinta."
    f = Fig("kal-wirep" + ("v" if solved else ""), 440, label, size=36)
    cx, y, r = 190, 230, 230
    if solved: _half(f, cx, y, r, 62, False)
    f.rect(cx - 9, 30, 18, 390, COPPER, INK, 3, 4)
    if solved:
        _half(f, cx, y, r, 62, True, 5)
        head(f, cx - 40, y + 62, 0, FIELD, 28)
    f.arrow(cx - 42, 150, cx - 42, 45, CURRENT, 8, 28)
    f.tex(cx - 60, 88, r"I = 18\,\text{A}", "end", CURRENT, 36, 190)
    f.line(cx + 9, y, cx + r - 24, y, INK, 3, "9 7")
    if solved:
        f.tex(cx + 112, y - 26, "r", "middle", INK, 40)
    else:
        f.tex(cx + 112, y + 28, r"r = 4{,}0\,\text{cm}", "middle", INK, 36, 210)
    px = cx + r
    if solved:
        cross_in(f, px, y, 22, FIELD)
        f.tex(px + 4, y - 62, r"\overline{B}", "middle", FIELD, 44)
    else:
        f.circle(px, y, 11, INK)
    f.tex(px + 30, y + 40, r"P", "start", INK, 40)
    return crop(f.svg(), -70, 15, 570, 415)


def wire_p():
    return _wire_p(False)


def wire_p_v():
    return _wire_p(True)


def _coil(solved):
    label = "Käämi sivulta: 600 kierrosta, pituus 15,0 senttimetriä ja virta 2,50 ampeeria."
    if solved: label += " Käämin sisällä magneettikenttä on akselin suuntainen ja osoittaa oikealle."
    f = Fig("kal-coil" + ("v" if solved else ""), 440, label, size=36)
    x0, x1, yc, rr, turns = 90, 510, 200, 36, 28
    st = (x1 - x0) / turns
    f.rect(x0, yc - rr * 0.8, x1 - x0, rr * 1.6, GLASS, METAL_EDGE, 2)
    for i in range(turns):
        x = x0 + (i + 0.5) * st
        f.add(f'<line x1="{x + st * 0.3:.1f}" y1="{yc - rr}" x2="{x - st * 0.3:.1f}" y2="{yc + rr}" stroke="{COPPER}" stroke-width="3" stroke-opacity="0.4"/>')
    if solved:
        f.arrow(x0 + 24, yc, x1 - 24, yc, FIELD, 6, 24)
    for i in range(turns):
        x = x0 + (i + 0.5) * st
        f.add(f'<line x1="{x - st * 0.3:.1f}" y1="{yc - rr}" x2="{x + st * 0.3:.1f}" y2="{yc + rr}" stroke="{COPPER}" stroke-width="6" stroke-linecap="round"/>')
    f.path(f"M{x0 + st * 0.2:.1f},{yc + rr} V{yc + rr + 60} H{x0 - 60}", stroke=INK, w=3)
    f.path(f"M{x1 - st * 0.2:.1f},{yc + rr} V{yc + rr + 60} H{x1 + 60}", stroke=INK, w=3)
    f.arrow(x0 - 50, yc + rr + 60, x0 + 8, yc + rr + 60, CURRENT, 7, 26)
    f.tex((x0 + x1) / 2, yc + rr + 100, r"I = 2{,}50\,\text{A}", "middle", CURRENT, 36, 230)
    yd = yc - rr - 34
    f.line(x0, yd, x1, yd, INK, 3)
    for x in (x0, x1): f.line(x, yd - 13, x, yd + 13, INK, 3)
    f.tex((x0 + x1) / 2, yd - 36, r"l = 15{,}0\,\text{cm}", "middle", INK, 36, 250)
    f.tex((x0 + x1) / 2, yc + rr + 32, r"N = 600", "middle", INK, 36, 200)
    if solved:
        f.tex(x1 + 44, yc, r"\overline{B}", "middle", FIELD, 46)
    return crop(f.svg(), 20, 56, 560, 310)


def coil():
    return _coil(False)


def coil_v():
    return _coil(True)


def coil_field():
    """A long coil cut lengthwise. Every line outside is the continuation of one inside, and the line that leaves nearer the
    axis goes round farther out, so no two lines cross."""
    f = Fig("kal-field", 360, "Pitkä käämi leikattuna: ylhäällä virta kohti katsojaa, alhaalla poispäin. Sisällä kenttä osoittaa "
            "oikealle, ulkona viivat kiertävät oikeasta päästä (N) vasempaan (S) eivätkä leikkaa toisiaan.", size=26)
    xl, xr = 140, 460
    for s in (-1, 1):
        for dy, out, a in ((42, 110, 50), (20, 150, 108)):
            y, yo = 176 + s * dy, 176 + s * out
            f.path(f"M{xl},{y} H{xr} C{xr + a},{y} {xr + a},{yo} 300,{yo} C{xl - a},{yo} {xl - a},{y} {xl},{y}", stroke=FIELD, w=3)
            head(f, 320, y, 0, FIELD, 15)
            head(f, 282, yo, math.pi, FIELD, 15)
    f.line(96, 176, 504, 176, FIELD, 3)
    head(f, 320, 176, 0, FIELD, 15)
    for k in range(9):
        x = 168 + k * 33
        for y, mark in ((100, "dot"), (252, "cross")):
            f.circle(x, y, 11, WHITE, CURRENT, 2.5)
            if mark == "dot":
                f.circle(x, y, 3.5, CURRENT)
            else:
                f.line(x - 6, y - 6, x + 6, y + 6, CURRENT, 2.5)
                f.line(x - 6, y + 6, x + 6, y - 6, CURRENT, 2.5)
    for x, letter, fill in ((542, "N", "#ffc9c9"), (58, "S", "#d0ebff")):
        f.circle(x, 176, 24, fill, INK, 2.5)
        f.tex(x, 176, r"\text{" + letter + "}", "middle", INK, 28, 50)
    f.tex(548, 66, r"\overline{B}", "middle", FIELD, 34)
    f.tex(300, 0, r"\odot \text{ kohti sinua, } \otimes \text{ poispäin}", "middle", INK, 26, 420)
    return crop(f.svg(), 24, -20, 552, 352)


def wire_graph():
    """The page's graph with the current's label wide enough to stay on one line at slide size."""
    spec = importlib.util.spec_from_file_location("fy73_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.wire_graph()
    m = re.search(r'<foreignObject x="[\d.]+" y="[\d.]+" width="([\d.]+)"(?=(?:(?!</foreignObject>).)*I = 10)', svg)
    assert m
    return svg[:m.start(1)] + "180" + svg[m.end(1):]


def _opt(kind):
    """One answer option: the wire from above (current towards the viewer) and four large compasses."""
    words = {"ccw": "kiertävät vastapäivään", "cw": "kiertävät myötäpäivään", "out": "osoittavat johtimesta poispäin", "same": "osoittavat kaikki ylös"}
    f = Fig("kal-opt-" + kind, 260, "Johdin, jossa virta tulee kohti katsojaa, ja neljä kompassia, joiden pohjoispäät " + words[kind] + ".", width=260)
    c, R, r = 130, 84, 38
    f.circle(c, c, R, "none", RULE, 3)
    dot_out(f, c, c, 17)
    for phi in (0, 90, 180, 270):
        a = math.radians(phi)
        ang = {"ccw": a + math.pi / 2, "cw": a - math.pi / 2, "out": a, "same": math.pi / 2}[kind]
        x, y = c + R * math.cos(a), c - R * math.sin(a)
        ux, uy = math.cos(ang), -math.sin(ang)
        nx, ny = -uy, ux
        f.circle(x, y, r, WHITE, INK, 2)
        L, w = 29, 10
        side = f"L{x + nx * w:.1f},{y + ny * w:.1f} "
        other = f"L{x - nx * w:.1f},{y - ny * w:.1f} Z"
        f.path(f"M{x + ux * L:.1f},{y + uy * L:.1f} " + side + other, "#e8590c", "#e8590c", 1)
        f.path(f"M{x - ux * L:.1f},{y - uy * L:.1f} " + side + other, "#a5d8ff", "#1971c2", 1)
    return f.svg()


def opt_ccw(): return _opt("ccw")


def opt_cw(): return _opt("cw")


def opt_out(): return _opt("out")


def opt_same(): return _opt("same")


FIGURES = {"coil-field": coil_field, "wire-graph": wire_graph, "opt-ccw": opt_ccw, "opt-cw": opt_cw, "opt-out": opt_out, "opt-same": opt_same, "title": title, "dot-cross": dot_cross, "wire-down": wire_down, "wire-p": wire_p, "wire-p-v": wire_p_v,
           "coil": coil, "coil-v": coil_v}
