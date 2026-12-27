"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): the chapter's diagrams redrawn with
large labels for the classroom screen. Values are the page's."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, ALUMINIUM, IRON, SAND_LIGHT


def _page():
    spec = importlib.util.spec_from_file_location("fy13_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration, its sky and ground continued so that it fills the title slide's box."""
    art = _page().hero()
    label = re.search(r'aria-label="[^"]*"', art).group(0)
    body = art[art.index(">") + 1:art.rindex("</svg>")]
    return (f'<svg data-style="house" viewBox="0 0 1200 1134" role="img" {label}><rect width="1200" height="600" fill="#f6f1e6"/>'
            f'<rect y="600" width="1200" height="534" fill="#f6f1e6"/><svg y="267" width="1200" height="600" viewBox="0 0 1200 600" overflow="visible">{body}</svg></svg>')


def errors():
    f = Fig("kal-err", 520, "Sama mittaus kahdella tavalla, aika-akseli mittakaavassa: satunnaisvirhe hajottaa tulokset oikean arvon 2,40 s molemmin puolin, "
            "systemaattinen virhe siirtää tiiviin ryhmän oikean arvon oikealle puolelle.", size=32)
    X = lambda t: 40 + (t - 2.2) * 1000
    for y, name, ts, col in ((150, "satunnaisvirhe", (2.29, 2.33, 2.36, 2.38, 2.40, 2.43, 2.45, 2.48, 2.50, 2.52), COLD),
                             (380, "systemaattinen virhe", (2.54, 2.55, 2.56, 2.57, 2.58, 2.59, 2.60, 2.61, 2.62, 2.63), HEAT)):
        f.tex(20, y - 120, rf"\text{{{name}}}", "start", INK, 34, 420)
        f.line(20, y, 580, y, INK, 3)
        for t in ts: f.circle(X(t), y, 9, col, WHITE, 2)
        f.line(X(2.40), y - 50, X(2.40), y + 24, GOOD, 4, "8 6")
        for t in (2.3, 2.5): f.line(X(t), y, X(t), y + 12, INK, 2); f.tex(X(t), y + 40, rf"{t:.1f}".replace(".", "{,}") + r"\,\text{s}", "middle", MUTED, 30, 130)
    f.tex(X(2.40), 308, r"\text{oikea arvo}", "middle", GOOD, 30, 220)
    f.tex(X(2.40), 78, r"\text{oikea arvo}", "middle", GOOD, 30, 220)
    return f.svg()


def range_():
    f = Fig("kal-range", 420, "Kuusi mittaustulosta lukusuoralla: suurin ja pienin tulos rajaavat vaihteluvälin, keskiarvo on keskellä ja virhearvio on vaihteluvälin puolikas.", size=34)
    f.arrow(20, 250, 580, 250, INK, 3, 16)
    xs = (100, 200, 250, 360, 390, 500)
    for x in xs: f.circle(x, 250, 11, COLD, WHITE, 2)
    mean = sum(xs) / 6
    f.line(mean, 180, mean, 280, GOOD, 4)
    f.tex(mean, 150, r"\bar{x}", "middle", GOOD, 38, 60)
    f.tex(100, 205, r"x_\text{min}", "middle", INK, 34, 100)
    f.tex(500, 205, r"x_\text{max}", "middle", INK, 34, 100)
    f.line(100, 320, 500, 320, MUTED, 3); f.line(100, 306, 100, 334, MUTED, 3); f.line(500, 306, 500, 334, MUTED, 3)
    f.tex(300, 366, r"\text{vaihteluväli}", "middle", INK, 34, 300)
    f.line(mean, 90, 500, 90, HEAT, 4); f.line(mean, 76, mean, 104, HEAT, 4); f.line(500, 76, 500, 104, HEAT, 4)
    f.tex((mean + 500) / 2, 50, r"\Delta x", "middle", HEAT, 38, 100)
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


# --- figures for slides that had only text (teacher 2026-12-23: at most two slides without a picture per chapter)
from figlib import Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, GOOD, GOOD_LIGHT, RULE, IRON, ALUMINIUM, SAND_LIGHT


def _t(f, x, y, s, col=INK, size=34, w=300, anchor="middle"):
    """Plain words as a label."""
    f.tex(x, y, r"\text{%s}" % s, anchor, col, size, w)


def _m(f, x, y, tex, col=INK, size=34, w=300, anchor="middle"):
    f.tex(x, y, tex, anchor, col, size, w)


def _watch(f, x, y, r=50, deg=120):
    import math
    f.circle(x, y, r, WHITE, INK, 4); f.rect(x - 9, y - r - 16, 18, 14, INK, None, 0, 3)
    f.line(x, y, x, y - r + 12, INK, 4)
    f.line(x, y, x + (r - 16) * math.sin(math.radians(deg)), y - (r - 16) * math.cos(math.radians(deg)), HEAT, 4)
    f.circle(x, y, 5, INK)


def _dots(f, y, lo, hi, values, col=COLD, step=None, fmt=None, x0=40, x1=560, r=11):
    """A value axis from lo to hi with one dot per value; X is returned for more marks."""
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    f.arrow(x0 - 20, y, x1 + 30, y, INK, 4, 16)
    if step:
        v = lo
        while v <= hi + 1e-9:
            f.line(X(v), y - 8, X(v), y + 8, INK, 3)
            _m(f, X(v), y + 40, (fmt or "{:g}").format(v).replace(".", "{,}"), INK, 30, 100)
            v += step
    seen = {}
    for v in values:
        k = seen.get(round(v, 3), 0); seen[round(v, 3)] = k + 1
        f.circle(X(v), y - 2 * r * k - r, r, col, WHITE, 2)
    return X


def _ruler(f, x, y, w, n, h=46, labels=()):
    f.rect(x, y, w, h, SAND_LIGHT, INK, 3, 4)
    for i in range(n + 1):
        xi = x + i * w / n
        f.line(xi, y, xi, y + (h * 0.55 if i % 5 == 0 else h * 0.32), INK, 2)
    for frac, s in labels:
        _m(f, x + frac * w, y + h + 30, s, INK, 30, 200)


def watches():
    f = Fig("kal-watches", 420, "Kymmenen sekuntikelloa näyttää hieman eri aikoja.", size=34)
    for k, deg in enumerate((112, 125, 130, 118, 122, 135, 116, 128, 121, 133)):
        _watch(f, 70 + (k % 5) * 115, 110 + (k // 5) * 170, 46, deg)
    _t(f, 300, 396, "sama kuula, kymmenen ajanottoa", MUTED, 30, 560)
    return f.svg()


def truth():
    f = Fig("kal-truth", 340, "Aika-akselilla oikea arvo ja mitattu arvo; niiden väli on mittausvirhe.", size=34)
    X = _dots(f, 200, 0, 10, ())
    f.circle(X(4), 200, 14, GOOD, WHITE, 3); f.circle(X(7), 200, 14, HEAT, WHITE, 3)
    _t(f, X(4), 150, "oikea arvo", GOOD, 34, 240); _t(f, X(7), 250, "mitattu", HEAT, 34, 200)
    f.line(X(4), 96, X(7), 96, INK, 4); f.line(X(4), 82, X(4), 110, INK, 4); f.line(X(7), 82, X(7), 110, INK, 4)
    _t(f, (X(4) + X(7)) / 2, 56, "mittausvirhe", INK, 34, 260)
    return f.svg()


def outlier():
    f = Fig("kal-out", 320, "Mittaustulosten pisteet ovat ryhmässä, yksi on selvästi kauempana: karkea virhe.", size=34)
    X = _dots(f, 190, 0, 10, (2.6, 3, 3, 3.4, 3.8))
    f.circle(X(8.8), 179, 13, HOT, WHITE, 2); f.circle(X(8.8), 179, 26, "none", HOT, 4)
    _t(f, X(3.2), 270, "muut", INK, 34, 160); _t(f, X(8.8), 270, "karkea virhe?", HOT, 32, 260)
    return f.svg()


def shifted():
    f = Fig("kal-shift", 320, "Koko pisteryhmä on siirtynyt oikean arvon vasemmalle puolelle: systemaattinen virhe.", size=34)
    X = _dots(f, 200, 0, 10, (2.4,) * 5 + (2.9,) * 5 + (3.4,) * 5 + (3.9,) * 5)
    f.add('<g class="f" data-f="g1">')
    f.line(X(6.5), 80, X(6.5), 220, GOOD, 5, "10 8")
    _t(f, X(6.5), 50, "oikea arvo", GOOD, 34, 240); f.add("</g>")
    _t(f, X(3.2), 270, "kaikki tulokset", INK, 34, 320)
    return f.svg()


TARGET_LINES = {"toistettava ja oikea": ("toistettava", "ja oikea"), "toistettava, ei oikea": ("toistettava,", "ei oikea"),
                "oikea, ei toistettava": ("oikea,", "ei toistettava"), "ei kumpaakaan": ("ei kumpaakaan",)}


def targets():
    f = Fig("kal-targets", 640, "Neljä maalitaulua: osumat tiiviisti keskellä, tiiviisti sivussa, hajallaan keskikohdan ympärillä ja hajallaan sivussa.", size=34)
    tight, wide = ((0, 0), (8, 6), (-7, 4), (4, -8), (-5, -6)), ((0, 0), (44, 30), (-40, 22), (24, -46), (-30, -34))
    for k, (name, pts, dx) in enumerate((("toistettava ja oikea", tight, 0), ("toistettava, ei oikea", tight, 48), ("oikea, ei toistettava", wide, 0), ("ei kumpaakaan", wide, 34))):
        cx, cy = 150 + (k % 2) * 300, 130 + (k // 2) * 320
        for r, col in ((110, WHITE), (74, COLD_LIGHT), (38, WHITE)):
            f.circle(cx, cy, r, col, INK, 3)
        for x, y in pts:
            f.circle(cx + dx + x * 0.9, cy - dx * 0.6 + y * 0.9, 9, HEAT, WHITE, 2)
        if figlib.DECIMAL == ".":   # the English names are too long for one line
            for i, line in enumerate(TARGET_LINES[name]):
                _t(f, cx, cy + 134 + 32 * i, line, INK, 30, 300)
        else:
            _t(f, cx, cy + 150, name, INK, 30, 300)
    return f.svg()


def relative():
    f = Fig("kal-rel", 420, "Sama 0,5 mm:n epävarmuus on 0,05 % metrin mittauksessa ja 50 % millimetrin paksuisen langan mittauksessa. Ei mittakaavassa.", size=34)
    _ruler(f, 30, 40, 540, 20, 50)
    _m(f, 300, 140, r"1\,\text{m} \pm 0{,}5\,\text{mm}: \ \varepsilon = 0{,}05\,\%", GOOD, 34, 540)
    f.line(30, 240, 520, 240, IRON, 26)
    f.line(548, 227, 548, 253, INK, 4); f.line(536, 227, 560, 227, INK, 4); f.line(536, 253, 560, 253, INK, 4)
    _m(f, 300, 310, r"\text{paksuus } 1\,\text{mm} \pm 0{,}5\,\text{mm}: \ \varepsilon = 50\,\%", HEAT, 32, 590)
    _t(f, 300, 390, "ei mittakaavassa", MUTED, 30, 300)
    return f.svg()


def sixtimes(staged=False):
    f = Fig("kal-six", 360, "Kuusi ajanottoa 3,07–3,31 s akselilla; keskiarvo 3,18 s ja vaihteluvälin puolikas 0,12 s.", size=34)
    X = _dots(f, 210, 3.0, 3.4, (3.12, 3.25, 3.07, 3.31, 3.19, 3.15), step=0.1, fmt="{:.1f}")
    if staged: f.add('<g class="f" data-f="g1">')
    f.line(X(19.09 / 6), 120, X(19.09 / 6), 222, GOOD, 5)
    _m(f, X(19.09 / 6), 92, r"\bar{t}", GOOD, 40, 60)
    if staged: f.add('</g><g class="f" data-f="g2">')
    f.line(X(3.07), 298, X(3.31), 298, HEAT, 4); f.line(X(3.07), 286, X(3.07), 310, HEAT, 4); f.line(X(3.31), 286, X(3.31), 310, HEAT, 4)
    _m(f, X(3.19), 338, r"2\,\Delta t", HEAT, 34, 120)
    if staged: f.add("</g>")
    _m(f, 560, 160, r"t\ (\text{s})", INK, 32, 110)
    return f.svg()


def threetimes():
    f = Fig("kal-three", 320, "Kolme ajanottoa 4,2 s, 4,4 s ja 4,6 s akselilla.", size=34)
    _dots(f, 190, 4.0, 4.8, (4.2, 4.4, 4.6), step=0.2, fmt="{:.1f}")
    _m(f, 300, 300, r"t\ (\text{s})", INK, 34, 160)
    return f.svg()


FIGURES.update({"watches": watches, "truth": truth, "outlier": outlier, "shifted": shifted, "targets": targets, "relative": relative, "sixtimes": sixtimes, "threetimes": threetimes})


def half_step():
    f = Fig("kal-half", 330, "Viivaimen lukema: asteikkoväli 1 mm, lukeman epävarmuus puoli väliä 0,5 mm.", size=34)
    _ruler(f, 60, 130, 480, 4, 70)
    for i in range(5):
        _m(f, 60 + i * 120, 236, str(i), INK, 34, 80)
    f.line(300, 104, 360, 104, HEAT, 5); f.line(300, 90, 300, 118, HEAT, 5); f.line(360, 90, 360, 118, HEAT, 5)
    f.line(180, 280, 300, 280, INK, 4); f.line(180, 266, 180, 294, INK, 4); f.line(300, 266, 300, 294, INK, 4)
    _m(f, 240, 318, r"d = 1\,\text{mm}", INK, 32, 220)
    _m(f, 330, 48, r"\Delta x = 0{,}5\,\text{mm}", HEAT, 34, 260)
    return f.svg()


FIGURES.update({"half-step": half_step})


def _step(f, key, draw):
    """Draw inside a group that appears together with the blocks of the same step ("f": key)."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


FIGURES.update({"sixtimes-sol": lambda: sixtimes(True)})


# the slides have no white behind the labels (teacher, B 825): the patch that hides gridlines takes the slide's paper colour
def _paper(draw):
    return lambda: draw().replace(f"background:{WHITE};", "background:#fffefa;")


FIGURES = {name: _paper(draw) for name, draw in FIGURES.items()}


# --- work queue 118.1 (the renewed deck): wide pictures; the values are the page's own (the example's times 3,07–3,31 s
# and the page's gross error "3,52 s eikä 3,25 s")
def _stopwatch(f, x, y, r, deg, reading):
    _watch(f, x, y, r, deg)
    f.rect(x - 100, y + r + 22, 200, 68, WHITE, INK, 3, 12)
    _m(f, x, y + r + 56, reading, INK, 46, 196)


def timings():
    f = Fig("kal-timings", 560, "Kuula vierii kourua pitkin. Kolme sekuntikelloa näyttää samasta vierimisestä eri ajat: 3,12 s, 3,25 s ja 3,07 s.", width=1200, size=40)
    f.path("M20,200 L500,420 L500,456 L20,236 Z", ALUMINIUM, INK, 4)
    f.circle(128, 200, 54, IRON, INK, 4); f.circle(110, 182, 15, WHITE)
    f.arrow(210, 180, 340, 240, MUTED, 8, 32)
    f.line(20, 236, 20, 500, INK, 5); f.line(0, 500, 540, 500, INK, 5)
    for x, deg, reading in ((680, 112, r"3{,}12\,\text{s}"), (880, 148, r"3{,}25\,\text{s}"), (1080, 100, r"3{,}07\,\text{s}")):
        _stopwatch(f, x, 190, 92, deg, reading)
    return f.svg()


def gross():
    f = Fig("kal-gross", 380, "Kuusi mittaustulosta aika-akselilla: viisi tulosta on lähellä toisiaan noin 3,25 sekunnissa, yksi on 3,52 sekunnissa.", width=1200, size=44)
    X = lambda v: 80 + (v - 3.2) / 0.35 * 1010
    f.arrow(40, 260, 1185, 260, INK, 6, 30)
    for i in range(8):
        v = 3.2 + 0.05 * i
        f.line(X(v), 248, X(v), 272, INK, 4)
        if i % 2 == 0: _m(f, X(v), 318, f"{v:.1f}".replace(".", "{,}"), INK, 46, 140)
    _m(f, 1140, 356, r"t\ (\text{s})", INK, 44, 120)
    for v in (3.22, 3.24, 3.25, 3.27, 3.28, 3.52):
        f.circle(X(v), 220, 25, COLD, WHITE, 3)
    f.add('<g class="f" data-f="g1">')
    f.circle(X(3.52), 220, 58, "none", HOT, 10)
    _t(f, X(3.52) - 20, 60, "poikkeava tulos", HOT, 52, 420)
    f.line(X(3.52), 96, X(3.52), 158, HOT, 8)
    f.add("</g>")
    return f.svg()


def _zero(name, label, values):
    """One option of the zero-error prediction: the true value (dashed) and twenty results, the same axis on all three."""
    f = Fig(f"kal-zero-{name}", 360, label, width=360, size=34)
    f.arrow(14, 270, 350, 270, INK, 4, 18)
    f.line(160, 60, 160, 292, GOOD, 6, "14 10")
    seen = {}
    for x in values:
        k = seen.get(x, 0); seen[x] = k + 1
        f.circle(x, 256 - 22 * k, 10, COLD, WHITE, 2)
    _t(f, 160, 326, "oikea arvo", GOOD, 34, 240)
    return f.svg()


_TIGHT = (-22, -11, -11, 0, 0, 0, 0, 0, 0, 11, 11, 11, 22, -22, -11, 0, 11, 22, 0, -11)


def zero_a():
    return _zero("a", "Tulokset ovat tiiviissä ryhmässä oikean arvon kohdalla.", [160 + d for d in _TIGHT])


def zero_b():
    return _zero("b", "Tulokset ovat tiiviissä ryhmässä, mutta koko ryhmä on oikean arvon oikealla puolella.", [262 + d for d in _TIGHT])


def zero_c():
    return _zero("c", "Tulokset ovat hajallaan oikean arvon molemmin puolin.", [160 + d for d in (-110, -90, -66, -66, -44, -22, -22, 0, 0, 0, 22, 22, 44, 44, 66, 66, 90, 110, -44, 88)])


FIGURES.update({name: _paper(fn) for name, fn in (("timings", timings), ("gross", gross), ("zero-a", zero_a), ("zero-b", zero_b), ("zero-c", zero_c))})
