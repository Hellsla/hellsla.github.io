"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, ALUMINIUM, IRON, SAND_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy13_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration."""
    return _page().hero()


def errors():
    f = Fig("kal-err", 520, "Sama mittaus kahdella tavalla, aika-akseli mittakaavassa: satunnaisvirhe hajottaa tulokset oikean arvon 2,40 s molemmin puolin, "
            "systemaattinen virhe siirtää tiiviin ryhmän oikean arvon oikealle puolelle.", size=32)
    X = lambda t: 40 + (t - 2.2) * 1000
    for y, name, ts, col in ((150, "satunnaisvirhe", (2.29, 2.33, 2.36, 2.38, 2.40, 2.43, 2.45, 2.48, 2.50, 2.52), COLD),
                             (380, "systemaattinen virhe", (2.55, 2.56, 2.57, 2.58, 2.58, 2.59, 2.60, 2.61, 2.62, 2.63), HEAT)):
        f.tex(20, y - 120, rf"\text{{{name}}}", "start", INK, 34, 420)
        f.line(20, y, 580, y, INK, 3)
        for t in ts: f.circle(X(t), y, 9, col, WHITE, 2)
        f.line(X(2.40), y - 50, X(2.40), y + 24, GOOD, 4, "8 6")
        for t in (2.3, 2.5): f.line(X(t), y, X(t), y + 12, INK, 2); f.tex(X(t), y + 40, rf"{t:.1f}".replace(".", "{,}") + r"\,\text{s}", "middle", MUTED, 30, 130)
    f.tex(X(2.40), 78, r"\text{oikea arvo}", "middle", GOOD, 30, 220)
    return f.svg()


def range_():
    f = Fig("kal-range", 420, "Kuusi mittaustulosta aika-akselilla: suurin ja pienin tulos rajaavat vaihteluvälin, keskiarvo on keskellä ja virhearvio on vaihteluvälin puolikas.", size=34)
    f.arrow(20, 250, 580, 250, INK, 3, 16)
    xs = (100, 200, 250, 340, 390, 500)
    for x in xs: f.circle(x, 250, 11, COLD, WHITE, 2)
    mean = sum(xs) / 6
    f.line(mean, 180, mean, 280, GOOD, 4)
    f.tex(mean, 150, r"\bar{t}", "middle", GOOD, 38, 60)
    f.tex(100, 205, r"t_\text{min}", "middle", INK, 34, 100)
    f.tex(500, 205, r"t_\text{max}", "middle", INK, 34, 100)
    f.line(100, 320, 500, 320, MUTED, 3); f.line(100, 306, 100, 334, MUTED, 3); f.line(500, 306, 500, 334, MUTED, 3)
    f.tex(300, 366, r"\text{vaihteluväli}", "middle", INK, 34, 300)
    f.line(mean, 90, 500, 90, HEAT, 4); f.line(mean, 76, mean, 104, HEAT, 4); f.line(500, 76, 500, 104, HEAT, 4)
    f.tex((mean + 500) / 2, 50, r"\Delta t", "middle", HEAT, 38, 100)
    return f.svg()


def ball():
    f = Fig("kal-ball", 420, "Kuula vierii kaltevaa kourua pitkin, ja sekuntikello mittaa ajan.", size=34)
    f.path("M30,110 L560,310 L560,340 L30,140 Z", ALUMINIUM, INK, 3)
    f.circle(150, 117, 34, IRON, INK, 3); f.circle(140, 107, 9, WHITE)
    f.arrow(205, 100, 300, 136, MUTED, 4, 16)
    f.line(30, 140, 30, 340, INK, 4); f.line(10, 340, 590, 340, INK, 4)
    f.circle(470, 120, 70, WHITE, INK, 5); f.rect(455, 30, 30, 22, INK, None, 0, 5)
    f.line(470, 120, 470, 66, INK, 5); f.line(470, 120, 510, 145, HOT, 5); f.circle(470, 120, 8, INK)
    return f.svg()


def scale():
    f = Fig("kal-scale", 420, "Keittiövaaka kahdesti: tyhjänä lukema 1,2 g ja rautakappaleen kanssa 48,7 g.", size=34)
    for x0, reading, body in ((10, r"1{,}2\,\text{g}", False), (310, r"48{,}7\,\text{g}", True)):
        f.rect(x0, 230, 280, 130, ALUMINIUM, INK, 3, 14)
        f.rect(x0 + 20, 205, 240, 26, WHITE, INK, 3, 6)
        f.rect(x0 + 40, 262, 200, 66, SAND_LIGHT, INK, 3, 8)
        f.tex(x0 + 140, 296, reading, "middle", INK, 38, 190)
        if body: f.rect(x0 + 85, 120, 110, 85, IRON, INK, 3, 8)
    f.tex(150, 394, r"\text{tyhjä}", "middle", INK, 34, 160)
    f.tex(450, 394, r"\text{kappale}", "middle", INK, 34, 200)
    return f.svg()


FIGURES = {"title": title, "errors": errors, "range": range_, "ball": ball, "scale": scale}
