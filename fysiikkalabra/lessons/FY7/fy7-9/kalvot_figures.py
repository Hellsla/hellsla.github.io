"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: electric
field #8a5f22, magnetic field green, current violet; the black-body curves are Planck's law (figures.py)."""
import importlib.util
import math
import pathlib
import re
from figlib import (Fig, INK, MUTED, WHITE, RULE, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, IRON, ALUMINIUM, METAL_EDGE,
                    SAND_LIGHT, GOOD_LIGHT, COLD_LIGHT, n)

_spec = importlib.util.spec_from_file_location("fy79_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
EF = page.EFIELD


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    """The page's forge: the hearth and the glowing rod."""
    return crop(page.hero(), 177, 0, 586, 600)


def _option(key, label, peak):
    """One claim of the prediction: the 3000 K peak dashed, the claimed 6000 K peak solid (no curve shape)."""
    f = Fig(f"kal79-{key}", 340, label, width=340, size=40)
    x0, y0 = 30, 290
    X = lambda v: x0 + v * 36
    f.arrow(x0, y0, 330, y0, INK, 4, 16)
    f.arrow(x0, y0, x0, 60, INK, 4, 16)
    f.line(X(3), y0, X(3), 180, MUTED, 7, "12 8")
    f.circle(X(3), 180, 10, MUTED)
    h = 90
    f.line(X(peak), y0, X(peak), h, INK, 8)
    f.circle(X(peak), h, 13, INK)
    if key == "taller":   # same wavelength: the dashed 3000 K line stays visible on top of the solid one
        f.line(X(3), y0, X(3), 180, "#b8bfc9", 7, "12 8")
        f.circle(X(3), 180, 10, MUTED)
    f.tex(X(3), y0 + 28, r"\lambda_0", "middle", INK, 40, 70)
    f.tex(322, y0 + 28, r"\lambda", "middle", INK, 40, 40)
    return crop(f.svg(), 0, 40, 340, 300)


def opt_double():
    return _option("double", "Huippu kaksinkertaisella aallonpituudella.", 6)


def opt_half():
    return _option("half", "Huippu puolella aallonpituudella.", 1.5)


def opt_taller():
    return _option("taller", "Huippu samalla aallonpituudella, korkeammalla.", 3)


def opt_quarter():
    return _option("quarter", "Huippu neljäsosalla aallonpituudesta.", 0.75)


def wave():
    """The page's figure with the label E above and left of the crest instead of on the curve."""
    svg = page.wave()
    m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\overline\{E\})', svg)
    assert m
    svg = svg[:m.start()] + f'<foreignObject x="62" y="56" width="{m[3]}"' + svg[m.end():]
    return crop(svg, 30, 0, 560, 290)


def curves():
    """The page's figure with the long y title on one line."""
    svg = page.curves()
    m = re.search(r'(<foreignObject x="[\d.]+" y="[\d.]+" width=")([\d.]+)("(?=(?:(?!</foreignObject>).)*M_\\lambda))', svg)
    assert m
    svg = svg[:m.start()] + m[1] + "330" + m[3] + svg[m.end():]
    return crop(svg, 30, 0, 555, 335)


def waves():
    f = Fig("kal79-waves", 520, "Kaksi aaltoa samalla nopeudella c: ylemmällä on pitkä aallonpituus ja pieni taajuus, "
            "alemmalla lyhyt aallonpituus ja suuri taajuus.", size=36)
    x0, x1 = 30, 540
    for y, lam, col, text in ((150, 300, HOT, r"\text{pieni } f"), (400, 120, "#1971c2", r"\text{suuri } f")):
        f.line(x0, y, x1, y, MUTED, 2)
        f.path("M" + " L".join(f"{n(x0 + i * 3)},{n(y - 55 * math.sin(2 * math.pi * i * 3 / lam))}" for i in range(171)), stroke=col, w=6)
        a = x0 + lam / 4
        ya = y - 80
        f.line(a, ya, a + lam, ya, INK, 3)
        for x in (a, a + lam):
            f.line(x, ya - 12, x, ya + 12, INK, 3)
        f.tex(a + lam / 2, ya - 32, r"\lambda", "middle", INK, 40, 40)
        f.tex(x1, y + 88, text, "end", col, 38, 180)
        f.arrow(x1 + 4, y, 596, y, INK, 5, 18)
        f.tex(575, y - 36, r"c", "middle", INK, 40, 36)
    return f.svg()


def spektri():
    f = Fig("kal79-spektri", 420, "Sähkömagneettinen spektri pitkästä lyhyeen aallonpituuteen: radioaallot, mikroaallot, "
            "infrapuna, näkyvä valo, ultravioletti, röntgen ja gamma.", width=1200, size=34)
    xs = [30, 220, 410, 600, 700, 860, 1020, 1170]
    cols = [GOOD_LIGHT, SAND_LIGHT, HOT_LIGHT, None, COLD_LIGHT, ALUMINIUM, METAL_EDGE]
    g = page.spectral_grad(f, "kal79-band", 600, 700)
    for a, b, col in zip(xs, xs[1:], cols):
        f.rect(a, 150, b - a, 90, col or g)
        f.line(a, 150, a, 240, INK, 2)
    f.rect(30, 150, 1140, 90, "none", INK, 3, 4)
    for i, name in ((0, "radioaallot"), (2, "infrapuna"), (4, "ultravioletti"), (6, "gamma")):
        x = (xs[i] + xs[i + 1]) / 2
        f.tex(x, 110, rf"\text{{{name}}}", "middle", INK, 34, 240)
    for i, name in ((1, "mikroaallot"), (3, "näkyvä valo"), (5, "röntgen")):
        x = (xs[i] + xs[i + 1]) / 2
        f.line(x, 45, x, 150, MUTED, 2)
        f.tex(x, 24, rf"\text{{{name}}}", "middle", INK, 34, 240)
    for x, t in ((220, r"1\,\text{m}"), (410, r"1\,\text{mm}"), (600, r"750\,\text{nm}"), (720, r"380\,\text{nm}"),
                 (860, r"10\,\text{nm}"), (1020, r"0{,}01\,\text{nm}")):
        xx = 700 if x == 720 else x
        f.line(xx, 240, xx, 256, INK, 3)
        f.tex(x + (20 if x == 720 else -20 if x == 600 else 0), 284 if x != 720 else 284, t, "middle", INK, 30, 140)
    f.arrow(60, 360, 1140, 360, INK, 5, 24)
    f.tex(600, 398, r"\text{aallonpituus lyhenee, taajuus kasvaa}", "middle", INK, 34, 760)
    return f.svg()


def effects():
    f = Fig("kal79-effects", 560, "Vasemmalla: säteily lisää aineen sisäenergiaa, molekyylit liikkuvat. Oikealla: "
            "ionisoiva säteily irrottaa elektronin atomista.", size=36)

    def ray(x0, x1, y, col, lam):
        k = int((x1 - x0) / 3)
        f.path("M" + " L".join(f"{n(x0 + i * 3)},{n(y - 18 * math.sin(2 * math.pi * i * 3 / lam))}" for i in range(k + 1)), stroke=col, w=5)
        f.arrow(x1, y, x1 + 28, y, col, 5, 18)
    f.tex(300, 30, r"\text{radio, mikro, infrapuna}", "middle", INK, 36, 560)
    ray(30, 230, 150, HOT, 80)
    for x, y in ((350, 110), (450, 150), (370, 200)):
        f.circle(x, y, 26, HOT_LIGHT, INK, 3)
        for d in (-1, 1):
            f.path(f"M{x + d * 36},{y - 20} q{d * 16},20 0,40", "none", HOT, 4)
    f.line(20, 265, 580, 265, RULE, 4)
    f.tex(270, 305, r"\text{lyhyt UV, röntgen, gamma}", "middle", INK, 36, 560)
    ray(30, 260, 460, "#1971c2", 34)
    cx, cy = 380, 460
    f.circle(cx, cy, 80, "none", MUTED, 3)
    f.circle(cx, cy, 28, ALUMINIUM, INK, 3)
    f.circle(cx, cy + 80, 13, "#1971c2", INK, 2.5)
    f.arrow(cx + 50, cy - 50, cx + 140, cy - 92, "#1971c2", 5, 20)
    f.circle(cx + 162, cy - 102, 15, "#1971c2", INK, 2.5)
    f.tex(cx + 165, cy - 52, r"e^-", "middle", INK, 44, 70)
    return f.svg()


def _wlan(f):
    # router on the left, laptop on the right
    f.rect(40, 250, 140, 56, IRON, INK, 3, 10)
    for x in (65, 155):
        f.line(x, 250, x, 180, INK, 7, cap="round")
    for i in range(3):
        f.circle(70 + 22 * i, 279, 6, "#2fbf3f")
    for r in (45, 80, 115):
        f.path(f"M{n(195 + r * 0.5)},{n(230 - r * 0.7)} A{r},{r} 0 0 1 {n(195 + r * 0.5)},{n(230 + r * 0.7)}", "none", "#1971c2", 5)
    f.rect(430, 190, 130, 90, COLD_LIGHT, INK, 4, 8)
    f.path("M405,306 H585 L560,280 H430 Z", ALUMINIUM, INK, 3)


def wlan():
    f = Fig("kal79-wlan", 400, "Langattoman verkon reititin lähettää mikroaaltoja kannettavalle tietokoneelle.", size=38)
    _wlan(f)
    f.line(110, 355, 495, 355, INK, 3)
    for x in (110, 495):
        f.line(x, 340, x, 370, INK, 3)
    f.tex(300, 385, r"12\,\text{m}", "middle", INK, 40, 200)
    f.tex(110, 120, r"f = 5{,}2\,\text{GHz}", "start", INK, 40, 300)
    return crop(f.svg(), 20, 80, 580, 340)


def star_sky():
    f = Fig("kal79-star", 440, "Punertava tähti yötaivaalla ja kaukoputki, joka on suunnattu tähteen.", size=38)
    f.rect(0, 0, 600, 440, "#101a2b", None, 0, 16)
    for k in range(50):
        f.circle((k * 137) % 580 + 10, (k * 83) % 420 + 10, 2, WHITE)
    for r, o in ((95, 0.18), (72, 0.3)):
        f.add(f'<circle cx="440" cy="120" r="{r}" fill="#e8590c" fill-opacity="{o}"/>')
    f.circle(440, 120, 52, "#f0803c", "#ffd8a8", 3)
    f.path("M100,330 L250,232 L278,272 L128,370 Z", ALUMINIUM, WHITE, 3)
    f.path("M250,232 L292,206 L322,250 L278,272 Z", METAL_EDGE, WHITE, 3)
    f.line(180, 325, 120, 430, WHITE, 8, cap="round")
    f.line(180, 325, 245, 430, WHITE, 8, cap="round")
    f.line(310, 214, 385, 160, WHITE, 3, "10 10")
    return f.svg()


def _curve(f, T, X, Y, col, w=6):
    pts = [150 + 10 * i for i in range(286)]
    f.path("M" + " L".join(f"{n(X(l))},{n(Y(page.planck(l, T)))}" for l in pts), stroke=col, w=w)


def star_peak():
    T = 2.898e-3 / 850e-9
    top = page.planck(850, T)
    f = Fig("kal79-starpeak", 430, "Tähden spektri: huippu aallonpituudella 850 nanometriä, näkyvän valon alueen ulkopuolella "
            "infrapunassa.", size=36)
    X = lambda l: 50 + l / 3000 * 500
    Y = lambda v: 340 - v / top * 250
    g = page.spectral_grad(f, "kal79-sband", X(750), X(380))
    f.rect(X(380), 70, X(750) - X(380), 270, g, extra='fill-opacity="0.25"')
    _curve(f, T, X, Y, HOT)
    f.arrow(50, 340, 590, 340, INK, 4, 18)
    f.arrow(50, 340, 50, 30, INK, 4, 18)
    f.line(X(850), 340, X(850), Y(top), INK, 3, "10 8")
    f.circle(X(850), Y(top), 11, INK)
    f.tex(X(850) + 40, Y(top) - 34, r"\lambda_\text{max} = 850\,\text{nm}", "start", INK, 36, 300)
    f.tex((X(380) + X(750)) / 2, 380, r"\text{näkyvä}", "middle", INK, 34, 130)
    f.tex(X(2000), 380, r"\text{infrapuna}", "middle", INK, 34, 220)
    f.tex(574, 305, r"\lambda", "middle", INK, 40, 40)
    return f.svg()


def wien():
    f = Fig("kal79-wien", 520, "Kaksi mustan kappaleen spektriä: kuumemman käyrän huippu on korkeammalla ja lyhyemmällä "
            "aallonpituudella kuin kylmemmän.", size=38)
    top = page.planck(2.898e-3 / 5000 * 1e9, 5000)
    X = lambda l: 50 + l / 2500 * 510
    Y = lambda v: 420 - v / top * 320
    _curve_pts = [150 + 10 * i for i in range(236)]
    for T, col, dash in ((5000, INK, None), (4000, HOT, "14 9")):
        f.path("M" + " L".join(f"{n(X(l))},{n(Y(page.planck(l, T)))}" for l in _curve_pts), stroke=col, w=6,
               extra=f'stroke-dasharray="{dash}"' if dash else "")
        lm = 2.898e-3 / T * 1e9
        f.line(X(lm), 420, X(lm), Y(page.planck(lm, T)), col, 3, "6 7")
        f.circle(X(lm), Y(page.planck(lm, T)), 11, col)
    f.arrow(50, 420, 595, 420, INK, 4, 18)
    f.arrow(50, 420, 50, 40, INK, 4, 18)
    f.tex(260, 80, r"\text{kuumempi}", "start", INK, 40, 240)
    f.tex(330, 270, r"\text{kylmempi}", "start", HOT, 40, 230)
    f.tex(X(2.898e-3 / 5000 * 1e9) - 14, 465, r"\lambda_1", "middle", INK, 40, 60)
    f.tex(X(2.898e-3 / 4000 * 1e9) + 24, 465, r"\lambda_2", "middle", HOT, 40, 60)
    f.tex(580, 460, r"\lambda", "middle", INK, 40, 40)
    return f.svg()


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")

def camera():
    f = Fig("kal79-camera", 480, "Pimeässä huoneessa lämpökamera on suunnattu ihmiseen.", size=36)
    f.rect(0, 0, 600, 480, "#101a2b", None, 0, 16)
    # the person, a dark silhouette
    f.circle(455, 135, 48, "#3a4658", METAL_EDGE, 3)
    f.path("M385,420 V270 Q385,195 455,195 Q525,195 525,270 V420 Z", "#3a4658", METAL_EDGE, 3)
    # the camera
    f.rect(50, 195, 135, 100, ALUMINIUM, WHITE, 4, 14)
    f.circle(188, 245, 32, IRON, WHITE, 4)
    f.rect(92, 295, 36, 90, METAL_EDGE, WHITE, 3, 8)
    def waves_in():
        for y in (185, 245, 305):
            f.path("M" + " L".join(f"{n(365 - i * 4)},{n(y + (245 - y) * i / 33 * 0.4 + 11 * math.sin(i * 0.8))}" for i in range(30)), stroke=HEAT_LIGHT, w=5)
            f.arrow(249, y + (245 - y) * 0.36, 224, y + (245 - y) * 0.42, HEAT_LIGHT, 5, 16)
    step(f, "a", waves_in)
    f.tex(150, 140, r"\text{lämpökamera}", "middle", WHITE, 36, 260)
    return f.svg()


FIGURES = {"title": title, "curves": curves, "wave": wave, "opt-double": opt_double, "opt-half": opt_half, "opt-taller": opt_taller,
           "opt-quarter": opt_quarter, "waves": waves, "spektri": spektri, "effects": effects, "wlan": wlan,
           "star-sky": star_sky, "star-peak": star_peak, "wien": wien, "camera": camera}
