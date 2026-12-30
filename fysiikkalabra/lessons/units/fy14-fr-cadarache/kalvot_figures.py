"""Pictures of the slide deck of fy14-fr-cadarache (work queue 120.2): the page's own pictures and drawings of its phrases."""
import base64, importlib.util, math, pathlib

_s = importlib.util.spec_from_file_location("fy14_fr_cadarache_fr", pathlib.Path(__file__).parent.parent / "fy14-fr-bonjour" / "kalvot_figures.py")
fr = importlib.util.module_from_spec(_s); _s.loader.exec_module(fr)
page = fr.page_of("fy14-fr-cadarache")
canvas, word, box, bubble, table, nested, H = fr.canvas, fr.word, fr.box, fr.bubble, fr.table, fr.nested, fr.H
INK, MUTED, WHITE, COLD, GOOD, HOT, IRON, METAL = fr.INK, fr.MUTED, fr.WHITE, fr.COLD, fr.GOOD, fr.HOT, fr.IRON, fr.METAL_EDGE


def hero():
    return nested(page.FIGURES["hero"]())


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw



def two_labs():
    f = canvas(640, 660, "Two boxes: the CEA, created in 1945, about 21,000 staff; the CNRS, founded in 1939, about 33,000 staff.")
    for y, name, year, staff, colour in ((10, "CEA", "1945", "≈ 21 000", COLD), (340, "CNRS", "1939", "≈ 33 000", HOT)):
        box(f, 10, y, 620, 300, "none", colour, 6)
        word(f, 320, y + 72, name, 90, colour, 600, 130, True)
        word(f, 320, y + 170, year, 66, INK, 600, 90)
        f.circle(150, y + 232, 18, INK)                      # a person: the number counts staff
        f.path(f"M118,{y + 282} q0,-30 32,-30 q32,0 32,30 Z", INK)
        word(f, 350, y + 248, staff, 60, INK, 360, 80)
    return f.svg()


def west():
    f = canvas(1200, 420, "Two bars of plasma duration in the WEST tokamak: 1,337 seconds on 12 February 2025 and 2,322 seconds on 10 December 2026.")
    for y, date, s, val, colour in ((40, "2025", 1337, "1 337 s", COLD), (230, "2026", 2322, "2 322 s", HOT)):
        word(f, 160, y + 60, date, 50, INK, 320, 90)
        w = s * .32
        box(f, 340, y + 10, w, 100, colour, colour, 0, 8)
        word(f, 340 + w + 120, y + 60, val, 56, colour, 230, 90, True)
    f.line(340, 20, 340, 380, INK, 4)
    return f.svg()


def floors():
    f = canvas(640, 620, "A building with two floors: the ground floor is le rez-de-chaussée, in Finnish 1. kerros, and above it le premier étage, in Finnish 2. kerros.")
    f.path("M40,180 L320,30 L600,180 Z", "none", INK, 6)
    for y, fr_, fi_, colour in ((180, "le premier étage", "2. kerros", HOT), (390, "le rez-de-chaussée", "1. kerros", COLD)):
        box(f, 60, y, 520, 210, "none", INK, 6, 4)
        word(f, 320, y + 70, fr_, 52, colour, 500, 80, True)
        word(f, 320, y + 150, fi_, 44, MUTED, 500, 70)
    return f.svg()


def map_clear():
    """The page's map with the north arrow and the Toulon label moved clear of the other words and the coast."""
    m = fr.page_of("fy14-fr-cadarache")
    at = m.P
    m.P = lambda lon, lat: at(5.90, 43.27) if (lon, lat) == (5.93, 43.34) else at(lon, lat)
    m.PLACES = [p if p[0] != "Toulon" else ("Toulon", p[1], p[2], "end", 0, 62) for p in m.PLACES]
    return m.FIGURES["map"]().replace("l'", "l{'}")


countries = table("Countries with de, du and des: de Finlande, d'Inde, d'Italie, du Japon, du Canada, des États-Unis.",
                  [["de Finlande", "du Japon"], ["d'Inde", "du Canada"], ["d'Italie", "des États-Unis"]], [440, 500], size=58, rh=130, colours=[COLD, HOT])

FIGURES = {"hero": hero, "labs": two_labs, "west": west, "floors": floors, "countries": countries, "map": map_clear, "plan": lambda: page.FIGURES["plan"]().replace("l'", "l{'}").replace(r"\text{la bibliothèque}", r"\small\text{la bibliothèque}"),
           "site": photo("iter-site-aerial-2", "The ITER buildings seen from a distance in 2022, near the CEA Cadarache research centre.", 1600, 1067)}
