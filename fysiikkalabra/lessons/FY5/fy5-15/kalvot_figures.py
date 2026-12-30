"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Heat colour for sound and intensity,
as in the page's figures."""
import math
import re
import pathlib
import importlib.util
from figlib import (Fig, INK, MUTED, WHITE, HEAT, HEAT_LIGHT, IRON, ALUMINIUM, METAL_EDGE, SAND, SAND_LIGHT,
                    GOOD_LIGHT, COLD_LIGHT, n)


def _speaker(f, x, y, s=1.0):
    """A loudspeaker whose front faces right; (x, y) is the middle of the front."""
    f.rect(x - 70 * s, y - 85 * s, 70 * s, 170 * s, INK, None, 0, 8)
    for dy, r in ((-42, 20), (30, 30)):
        f.circle(x - 35 * s, y + dy * s, r * s, IRON, METAL_EDGE, 3)
        f.circle(x - 35 * s, y + dy * s, r * s * 0.35, METAL_EDGE)


def _arcs(f, x, y, radii, half=0.8):
    for k, r in enumerate(radii):
        op = max(0.25, 1 - 0.2 * k)
        a, b = r * math.cos(half), r * math.sin(half)
        f.path(f"M{n(x + a)},{n(y - b)} A{r},{r} 0 0 1 {n(x + a)},{n(y + b)}", "none", HEAT, 7,
               f'stroke-linecap="round" stroke-opacity="{op:.2f}"')


def _meter(f, x, y, reading=None, floor=None):
    """A sound level meter: microphone at the top, the reading in its window."""
    if floor:
        f.line(x, y + 50, x, floor, IRON, 7)
        f.line(x - 34, floor, x + 34, floor, IRON, 7)
    f.rect(x - 34, y - 46, 68, 100, ALUMINIUM, INK, 3, 10)
    f.circle(x, y - 62, 17, IRON, INK, 3)
    f.rect(x - 24, y - 32, 48, 30, WHITE, INK, 2, 3)
    for dx in (-13, 13): f.circle(x + dx, y + 24, 7, IRON)


def title():
    f = Fig("kal-title", 620, "Kaavakuva: kaiuttimesta leviää ääniaaltoja, ja desibelimittari seisoo jalustalla niiden edessä.", size=30)
    f.rect(0, 0, 600, 620, SAND_LIGHT, None, 0, 18)
    f.line(30, 550, 570, 550, INK, 4)
    f.rect(70, 415, 30, 135, IRON, INK, 3)
    _speaker(f, 150, 325, 1.55)
    _arcs(f, 150, 325, (60, 125, 190, 255, 320))
    _meter(f, 500, 355, floor=550)
    return f.svg()


def _option(value):
    def make():
        f = Fig(f"kal-opt{value}", 270, f"Desibelimittarin näytössä lukema {value} desibeliä.", size=44)
        f.rect(195, 30, 210, 225, ALUMINIUM, INK, 4, 22)
        f.circle(300, 30, 24, IRON, INK, 4)
        f.rect(210, 75, 180, 90, WHITE, INK, 3, 8)
        f.tex(300, 122, rf"{value}\,\text{{dB}}", "middle", INK, 46, 180)
        for dx in (-45, 45): f.circle(300 + dx, 213, 15, IRON)
        return re_crop(f.svg(), "175 0 250 270")
    return make


def re_crop(svg, box):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{box}"', svg, count=1)


def tenfold():
    f = Fig("kal-tenfold", 420, "Kaavakuva: kun intensiteetti I kymmenkertaistuu arvoon 10 I, intensiteettitaso L kasvaa arvoon L plus 10 desibeliä.", size=34)
    for y, i, lv, fill in ((110, r"I", r"L", HEAT_LIGHT), (320, r"10\,I", r"L + 10\,\text{dB}", HEAT)):
        f.rect(40, y - 60, 200, 120, WHITE, INK, 3, 14)
        f.tex(140, y, i, "middle", INK, 46, 180)
        f.rect(360, y - 60, 220, 120, fill, INK, 3, 14)
        f.tex(470, y, lv, "middle", INK, 40, 220)
        f.arrow(252, y, 348, y, INK, 5, 18)
    f.arrow(140, 180, 140, 250, HEAT, 8, 24)
    f.tex(160, 215, r"\cdot\,10", "start", INK, 36, 100)
    f.arrow(470, 180, 470, 250, HEAT, 8, 24)
    f.tex(450, 215, r"+10\,\text{dB}", "end", INK, 36, 150)
    return f.svg()


def _machine(f, x, y, fill, on=True):
    f.rect(x - 65, y - 50, 130, 100, fill, INK, 3, 12)
    f.circle(x - 25, y, 24, IRON, INK, 3); f.circle(x - 25, y, 7, METAL_EDGE)
    for k in range(3): f.line(x + 14, y - 22 + 22 * k, x + 46, y - 22 + 22 * k, INK, 4)


def machines():
    f = Fig("kal-machines", 480, "Kaksi samanlaista konetta käy vierekkäin ja desibelimittari mittaa niiden ääntä; toinen kone sammutetaan.", size=34)
    for y in (130, 340):
        _machine(f, 90, y, SAND)
    _arcs(f, 155, 130, (40, 90, 140), 0.6)
    _meter(f, 500, 235, floor=430)
    f.path("M30,285 L150,395 M150,285 L30,395", "none", HEAT, 10, 'stroke-linecap="round" class="x"')
    return f.svg()


def room():
    f = Fig("kal-room", 460, "Kaavakuva: sisätilassa mittarille tulee ääntä suoraan kaiuttimesta ja lisäksi seinästä heijastuneena.", size=34)
    f.rect(20, 40, 560, 380, SAND_LIGHT, INK, 8, 4)
    _speaker(f, 140, 260, 1.0)
    _meter(f, 490, 275)
    f.arrow(150, 260, 445, 260, HEAT, 7, 22)
    f.line(150, 235, 310, 48, HEAT, 5, "14 10")
    f.line(310, 48, 425, 182, HEAT, 5, "14 10")
    f.arrow(425, 182, 455, 218, HEAT, 5, 22)
    f.tex(300, 300, r"\text{suora}", "middle", INK, 34, 160)
    f.tex(310, 195, r"\text{heijastunut}", "middle", INK, 34, 260)
    return f.svg()


def _dim(f, x1, x2, y, label):
    f.line(x1, y, x2, y, INK, 3)
    for x in (x1, x2): f.line(x, y - 13, x, y + 13, INK, 3)
    f.tex((x1 + x2) / 2, y + 38, label, "middle", INK, 36, 280)


def tower():
    f = Fig("kal-tower", 470, "Ulkoilmakonsertti: desibelimittari näyttää 96 desibeliä 10 metrin päässä kaiutintornista. Ei mittakaavassa.", size=36)
    f.line(20, 370, 580, 370, INK, 4)
    f.rect(40, 80, 100, 290, INK, None, 0, 10)
    for y in (135, 225, 315):
        f.circle(90, y, 33, IRON, METAL_EDGE, 4); f.circle(90, y, 11, METAL_EDGE)
    _arcs(f, 140, 210, (45, 105, 165), 0.7)
    _meter(f, 490, 220, floor=370)
    f.tex(490, 100, r"96\,\text{dB}", "middle", INK, 42, 200)
    _dim(f, 90, 490, 400, r"r = 10\,\text{m}")
    f.tex(300, 40, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 320)
    return f.svg()


def fans():
    f = Fig("kal-fans", 480, "Puhallin, yksinään 76 desibeliä, ja pumppu, yksinään 71 desibeliä, käyvät vierekkäin; desibelimittari mittaa niiden yhteistä ääntä.", size=36)
    f.circle(105, 135, 75, ALUMINIUM, INK, 4)
    for k in range(3):
        a = math.radians(120 * k)
        x, y = 105 + 40 * math.cos(a), 135 + 40 * math.sin(a)
        f.circle(x, y, 24, IRON)
    f.circle(105, 135, 14, INK)
    f.rect(40, 300, 130, 90, COLD_LIGHT, INK, 4, 14)
    f.circle(105, 345, 28, IRON, INK, 3); f.rect(92, 270, 26, 30, IRON, INK, 3)
    _arcs(f, 180, 135, (35, 80, 125), 0.6)
    _arcs(f, 180, 345, (35, 80, 125), 0.6)
    _meter(f, 500, 250, floor=440)
    f.tex(105, 30, r"76\,\text{dB}", "middle", INK, 38, 200)
    f.tex(105, 430, r"71\,\text{dB}", "middle", INK, 38, 200)
    return f.svg()


def summa():
    """The page's figure with the label of the sum on one line."""
    spec = importlib.util.spec_from_file_location("fy515_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.summa()
    m = re.search(r'<foreignObject x="([\d.]+)"( y="[\d.]+") width="([\d.]+)"(?=(?:(?!</foreignObject>).)*I_1 \+ I_2)', svg)
    assert m
    x, w = float(m[1]), float(m[3])
    return svg[:m.start()] + f'<foreignObject x="{x + w / 2 - 70:g}"{m[2]} width="140"' + svg[m.end():]


FIGURES = {"summa": summa, "title": title, "opt-45": _option(45), "opt-22": _option(22), "opt-84": _option(84), "opt-90": _option(90),
           "tenfold": tenfold, "machines": machines, "room": room, "tower": tower, "fans": fans}
