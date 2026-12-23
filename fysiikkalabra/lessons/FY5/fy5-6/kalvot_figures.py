"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Schematic, not to scale. Colours as in
the page's figures: velocity blue, force red, acceleration orange."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, ALUMINIUM, IRON, SAND, SAND_LIGHT, SAND_DARK, n
from fbd import FORCE, VELOCITY, ACCEL

_spec = importlib.util.spec_from_file_location("fy56_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def ring(f, cx, cy, R, color=MUTED):
    f.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(R)}" fill="none" stroke="{color}" stroke-width="2.5" stroke-dasharray="9 8"/>')


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def widen(svg, needle, w):
    """A wider box for one label of a page figure, around the same centre, so that it does not wrap on the slide."""
    for m in re.finditer(r'<foreignObject x="([\d.]+)"( y="[\d.]+") width="([\d.]+)"(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S):
        if needle in m[0]:
            x = float(m[1]) - (w - float(m[3])) / 2
            new = m[0].replace(f'x="{m[1]}"', f'x="{x:g}"', 1).replace(f'width="{m[3]}"', f'width="{w}"', 1)
            return svg[:m.start()] + new + svg[m.end():]
    raise ValueError(f"no label {needle!r}")


def vr():
    # v² instead of the root: the root sign of a label inside a figure does not show on the slide
    svg, root = page.vr_graph(), r"v = \sqrt{\dfrac{\gamma M}{r}}"
    assert root in svg
    return widen(svg.replace(root, r"v^2 = \dfrac{\gamma M}{r}"), r"v^2", 250)


def paino():
    return widen(page.weightless(), "N = 0", 160)


def orbit():
    f = Fig("kal6-orbit", 420, "Satelliitti Maan ympyräradalla: ainoa voima on gravitaatiovoima kohti Maan keskipistettä, samaan "
            "suuntaan osoittaa normaalikiihtyvyys, ja nopeus on radan tangentin suuntainen. Katkoviiva näyttää liikkeen ilman gravitaatiota.", size=32)
    cx, cy, R = 250, 265, 150
    ring(f, cx, cy, R)
    page.earth_disc(f, "kal6o", cx, cy, 66)
    f.circle(cx, cy, 5, INK)
    sy = cy - R
    f.line(cx + 70, sy, 560, sy, MUTED, 2, "4 6")
    f.tex(566, sy - 56, r"\text{ilman gravitaatiota}", "end", MUTED, 30, 300)
    page.satellite(f, cx, sy, 1.7)
    f.arrow(cx + 60, sy, cx + 190, sy, VELOCITY, 6, 20)
    f.tex(cx + 204, sy + 30, r"\overline{v}", "start", VELOCITY, 42)
    f.arrow(cx, sy, cx, sy + 80, FORCE, 7, 22)
    f.tex(cx + 30, sy + 54, r"\overline{F}", "middle", FORCE, 42)
    f.arrow(cx - 36, sy + 22, cx - 36, sy + 84, ACCEL, 5, 18)
    f.tex(cx - 72, sy + 62, r"\overline{a}_\text{n}", "middle", ACCEL, 42)
    return crop(f.svg(), 70, 40, 510, 380)


def title():
    f = Fig("kal6-title", 460, "Satelliitti Maan ympyräradalla: nopeus tangentin suuntaan, gravitaatiovoima ja "
            "normaalikiihtyvyys kohti Maan keskipistettä.", size=30)
    cx, cy, R = 300, 275, 160
    ring(f, cx, cy, R)
    page.earth_disc(f, "kal6t", cx, cy, 70)
    f.circle(cx, cy, 5, INK)
    sy = cy - R
    page.satellite(f, cx, sy, 1.8)

    def v():
        f.arrow(cx + 66, sy, cx + 188, sy, VELOCITY, 7, 24)
        f.tex(cx + 170, sy - 38, r"\overline{v}", "middle", VELOCITY, 46)

    def F():
        f.arrow(cx, sy, cx, sy + 82, FORCE, 7, 22)
        f.tex(cx + 36, sy + 58, r"\overline{F}", "middle", FORCE, 46)

    def a():
        f.arrow(cx - 40, sy + 24, cx - 40, sy + 92, ACCEL, 5, 20)
        f.tex(cx - 80, sy + 68, r"\overline{a}_\text{n}", "middle", ACCEL, 46)
    step(f, "v", v); step(f, "F", F); step(f, "a", a)
    return crop(f.svg(), 105, 55, 390, 400)


def _radius(fid, label, hlab, rlab):
    f = Fig(fid, 460, label, size=34)
    cx, cy, R, E = 270, 260, 180, 92
    ring(f, cx, cy, R)
    page.earth_disc(f, fid, cx, cy, E)
    f.circle(cx, cy, 6, INK)
    f.line(cx, cy, cx, cy - E, INK, 4)
    f.line(cx, cy - E, cx, cy - R, COLD, 5)
    f.tex(cx + 16, cy - 46, rlab, "start", INK, 32, 240, bg=True)
    f.tex(cx + 16, cy - E - 44, hlab, "start", COLD, 32, 240, bg=True)
    x = cx - 40
    f.line(x, cy, x, cy - R, INK, 2.5)
    for y in (cy, cy - R): f.line(x - 12, y, x + 12, y, INK, 2.5)
    f.tex(x - 26, cy - R / 2 - 18, "r", "middle", INK, 46)
    page.satellite(f, cx, cy - R, 1.3)
    f.arrow(cx + 50, cy - R, cx + 160, cy - R, VELOCITY, 6, 20)
    f.tex(cx + 148, cy - R - 34, r"\overline{v}", "middle", VELOCITY, 44)
    return crop(f.svg(), 76, 24, 452, 428)


def radius():
    return _radius("kal6-r", "Radan säde r mitataan Maan keskipisteestä: r on Maan säteen R ja satelliitin korkeuden h summa.", "h", "R")


def iss():
    return _radius("kal6-iss", "ISS kiertää Maata 420 kilometrin korkeudella. Maan säde on 6371 kilometriä.",
                   "h", "R")


def mass():
    f = Fig("kal6-mass", 460, "Kuutiosatelliitti ja avaruusasema samalla ympyräradalla Maan ympäri; kummallakin on nopeusnuoli.", size=34)
    cx, cy, R = 300, 250, 165
    ring(f, cx, cy, R)
    page.earth_disc(f, "kal6m", cx, cy, 74)
    top, bot = cy - R, cy + R
    f.rect(cx - 10, top - 10, 20, 20, ALUMINIUM, INK, 2.5, 3)
    step(f, "v", lambda: f.arrow(cx + 30, top, cx + 150, top, VELOCITY, 7, 22))
    f.tex(cx, top - 40, r"1\,\text{kg}", "middle", INK, 34, 200)
    page.satellite(f, cx, bot, 2.0)
    step(f, "v", lambda: f.arrow(cx - 80, bot, cx - 200, bot, VELOCITY, 7, 22))
    f.tex(cx, bot + 46, r"420\,000\,\text{kg}", "middle", INK, 34, 260)
    return crop(f.svg(), 90, 14, 420, 468)


def geo():
    f = Fig("kal6-geo", 460, "Maa pohjoisnavan yläpuolelta katsottuna: geostationaarinen satelliitti on koko ajan saman "
            "päiväntasaajan kohdan yläpuolella, ja molemmat kiertävät vastapäivään samassa ajassa.", size=32)
    cx, cy, R, E = 240, 250, 190, 80
    ring(f, cx, cy, R)
    page.earth_disc(f, "kal6g", cx, cy, E)
    f.circle(cx, cy, 6, INK)
    f.line(cx + E, cy, cx + R, cy, INK, 2.5, "6 6")
    f.circle(cx + E, cy, 10, INK)
    page.satellite(f, cx + R, cy, 1.3)
    f.arrow(cx + R, cy - 26, cx + R, cy - 140, VELOCITY, 6, 20)
    f.tex(cx + R + 22, cy - 116, r"\overline{v}", "start", VELOCITY, 44)
    f.tex(cx + (E + R) / 2 - 6, cy - 52, "h", "middle", INK, 40)
    # the Earth turns the same way (counterclockwise)
    f.path(f"M{n(cx)},{n(cy - E - 22)} A{E + 22},{E + 22} 0 0 0 {n(cx - E - 22)},{n(cy)}", "none", MUTED, 4)
    f.path(f"M{n(cx - E - 34)},{n(cy - 4)} L{n(cx - E - 22)},{n(cy + 18)} L{n(cx - E - 10)},{n(cy - 4)} Z", MUTED)
    return crop(f.svg(), 36, 46, 470, 408)


def titan():
    f = Fig("kal6-titan", 460, "Titan-kuu kiertää Saturnusta ympyrärataa, jonka säde on r.", size=34)
    cx, cy, R = 270, 250, 180
    ring(f, cx, cy, R)
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="112" ry="30" fill="none" stroke="{SAND_DARK}" stroke-width="12"/>')
    f.circle(cx, cy, 66, SAND, INK, 2.5)
    f.add(f'<path d="M{cx - 112},{cy} A112,30 0 0 0 {cx + 112},{cy}" fill="none" stroke="{SAND_DARK}" stroke-width="12"/>')
    f.circle(cx, cy, 5, INK)
    a = math.radians(50)
    px, py = cx + R * math.cos(a), cy - R * math.sin(a)
    f.line(cx, cy, px, py, INK, 3)
    f.tex(cx + 26, cy - 108, "r", "middle", INK, 46)
    f.circle(px, py, 20, SAND_LIGHT, INK, 3)
    f.tex(px + 28, py - 40, r"\text{Titan}", "start", INK, 34, 140)
    f.tex(cx, cy + 112, r"\text{Saturnus}", "middle", INK, 34, 200)
    return crop(f.svg(), 74, 56, 454, 388)


FIGURES = {"orbit": orbit, "vr": vr, "paino": paino, "title": title, "radius": radius, "iss": iss, "mass": mass, "geo": geo, "titan": titan}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["title"] = _pad(FIGURES["title"], t=9)
FIGURES["iss"] = _pad(FIGURES["iss"], t=9)
FIGURES["mass"] = _pad(FIGURES["mass"], b=6)
FIGURES["cannon"] = _pad(page.FIGURES["cannon"], t=6)
