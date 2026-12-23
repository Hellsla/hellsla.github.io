"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Laser light #e64980 as on the page;
maxima are placed from d sin θ = k λ."""
import importlib.util
import math
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, GLASS, IRON, METAL_EDGE, ALUMINIUM, RULE_LIGHT, HOT, COLD, n

RAY = "#e64980"
DARK = "#1f2933"


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def beam(f, x1, y1, x2, y2, color=RAY, w=5, opacity=1.0):
    f.add(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{color}" stroke-width="{w:g}" '
          f'stroke-linecap="round" stroke-opacity="{opacity:g}"/>')


def laser(f, x, y, length=90):
    f.rect(x - length, y - 17, length - 8, 34, IRON, INK, 2.5, 6)
    f.rect(x - 10, y - 11, 10, 22, ALUMINIUM, INK, 2, 2)
    f.rect(x - length + 16, y - 17, 14, 34, METAL_EDGE)


def grating(f, x, y, h=120):
    f.rect(x - 7, y - h / 2, 14, h, GLASS, INK, 2.5, 3)
    k = y - h / 2 + 8
    while k < y + h / 2 - 4:
        f.line(x - 7, k, x + 7, k, MUTED, 1.5); k += 9


def title():
    """The lesson's opening picture: a laser, a grating and the row of spots on the screen (to scale, 300 lines/mm, 650 nm)."""
    f = Fig("kal13-title", 615, "Laser valaisee hilaa, ja varjostimelle syntyy rivi punaisia valopisteitä.", size=32)
    f.rect(0, 0, 600, 615, DARK, None, 0, 16)
    gx, yc, sx = 170, 308, 520
    f.rect(sx, 22, 30, 571, WHITE, METAL_EDGE, 2, 4)
    laser(f, 130, yc, 112)
    beam(f, 130, yc, gx, yc, w=7)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        y = yc - (sx - gx) * math.tan(math.asin(k * 0.65 / (1000 / 300)))
        beam(f, gx, yc, sx, y, w=6 - abs(k), opacity=1 - 0.2 * abs(k))
        f.circle(sx + 15, y, 24 - 3 * abs(k), RAY, None, 0)
        f.circle(sx + 15, y, 14 - 2 * abs(k), RAY, None, 0)
        f.circle(sx + 15, y, 4, WHITE, None, 0)
    grating(f, gx, yc, 170)
    return f.svg()


def _option(fid, after, label):
    """Two screens side by side: the spots before (the same in every option) and after."""
    f = Fig(fid, 340, label, size=34)
    for x, name, ys in ((80, "ennen", (-90, 0, 90)), (220, "jälkeen", after)):
        f.rect(x - 45, 40, 90, 244, DARK, None, 0, 10)
        for dy in ys:
            f.circle(x, 162 + dy * 0.7, 17, RAY, None, 0)
            f.circle(x, 162 + dy * 0.7, 6, WHITE, None, 0)
        f.tex(x, 316, r"\text{%s}" % name, "middle", INK, 34, 140)
    svg = f.svg()
    return svg.replace('viewBox="0 0 600 340"', 'viewBox="10 0 280 340"')


def opt_a():
    return _option("kal13-oa", (-55, 0, 55), "Pisteet siirtyvät lähemmäs keskimmäistä.")


def opt_b():
    return _option("kal13-ob", (-90, 0, 90), "Pisteet pysyvät paikoillaan.")


def opt_c():
    return _option("kal13-oc", (-140, 0, 140), "Pisteet siirtyvät kauemmas keskimmäisestä.")


def opt_d():
    return _option("kal13-od", (0,), "Vain keskimmäinen piste jää näkyviin.")


def _screen(fid, label, L_text, k_text, extra, tan1):
    """An example's set-up seen from above, not to scale (the angle is drawn 1,9 times larger in tan θ): laser, grating,
    screen at L, the maxima k = 0, ±1."""
    f = Fig(fid, 500, label, size=34)
    gx, yc, sx = 160, 210, 440
    x = (sx - gx) * tan1 * 1.9                     # the angle drawn larger so that the labels have room
    laser(f, 115, yc, 100)
    beam(f, 115, yc, gx, yc)
    for s in (-1, 0, 1):
        beam(f, gx, yc, sx, yc + s * x, w=4)
    f.rect(sx, 40, 14, 340, WHITE, INK, 2.5)
    for s in (-1, 0, 1):
        f.circle(sx + 7, yc + s * x, 11, RAY, INK, 2)
    grating(f, gx, yc, 130)
    f.tex(66, yc + 58, r"\text{laser}", "middle", INK, 34, 110)
    f.tex(gx, yc - 98, r"\text{hila}", "middle", INK, 34, 90)
    f.tex(sx + 7, 18, r"\text{varjostin}", "middle", INK, 34, 170)
    top = yc - x
    if extra == "between":
        a, b = top, yc + x
    else:
        a, b = top, yc
    dx = sx + 40
    f.arrow(dx, (a + b) / 2, dx, a, INK, 2.5, 13); f.arrow(dx, (a + b) / 2, dx, b, INK, 2.5, 13)
    f.tex(dx + 14, (a + b) / 2, k_text, "start", INK, 34, 150)
    f.line(gx, 400, gx, 440, MUTED, 2); f.line(sx, 400, sx, 440, MUTED, 2)
    f.arrow((gx + sx) / 2, 420, gx, 420, INK, 2.5, 13); f.arrow((gx + sx) / 2, 420, sx, 420, INK, 2.5, 13)
    f.tex((gx + sx) / 2, 466, L_text, "middle", INK, 34, 260)
    f.tex(8, 22, r"\text{ei mittakaavassa}", "start", INK, 24, 230)
    return f.svg().replace('viewBox="0 0 600 500"', 'viewBox="0 0 640 500"')


def ex1():
    return _screen("kal13-ex1", "Punainen laser, hila ja varjostin 2,00 metrin päässä; maksimien k = 1 ja k = −1 väli on 79,2 senttimetriä.",
                   r"L = 2{,}00\,\text{m}", r"79{,}2\,\text{cm}", "between", 0.198)


def ex2():
    return _screen("kal13-ex2", "Vihreä laser, hila ja varjostin 1,50 metrin päässä; ensimmäisen maksimin etäisyys x keskimaksimista on kysytty.",
                   r"L = 1{,}50\,\text{m}", r"x = ?", "one", 0.218).replace(RAY, "#2b8a3e")


def white_q():
    """White light into a grating of 600 lines/mm; the step "a" draws the first-order blue (450 nm) and red (650 nm)."""
    f = Fig("kal13-white", 520, "Valkoinen valo osuu hilaan. Paljastuksessa sininen valo poikkeaa keskimaksimista vähemmän kuin punainen.", size=34)
    gx, yc, sx = 150, 260, 410
    f.rect(0, 0, 600, 520, DARK, None, 0, 16)
    beam(f, 16, yc, gx, yc, WHITE, 9)
    beam(f, gx, yc, sx, yc, WHITE, 7)
    f.rect(sx, 20, 18, 480, WHITE, METAL_EDGE, 2, 4)
    f.circle(sx + 9, yc, 16, WHITE, INK, 2)
    f.tex(6, yc + 36, r"\text{valkoinen}", "start", WHITE, 22, 126)

    def spread():
        for lam, color, name, off in ((0.45, "#4dabf7", "sininen", 12), (0.65, "#ff6b6b", "punainen", -14)):
            t = math.tan(math.asin(lam / (1000 / 600)))
            for s in (-1, 1):
                y = yc + s * (sx - gx) * t
                beam(f, gx, yc, sx, y, color, 6)
                f.circle(sx + 9, y, 13, color, None, 0)
            if lam == 0.45:                                  # the second order of blue still hits the screen
                t2 = math.tan(math.asin(2 * lam / (1000 / 600)))
                for s in (-1, 1):
                    y2 = yc + s * (sx - gx) * t2
                    beam(f, gx, yc, sx, y2, color, 4)
                    f.circle(sx + 9, y2, 11, color, None, 0)
                f.tex(sx + 30, yc - (sx - gx) * t2, r"k = 2", "start", color, 34, 100)
            f.tex(sx + 30, yc - (sx - gx) * t + off, r"\text{%s}" % name, "start", color, 34, 150)
    step(f, "a", spread)
    grating(f, gx, yc, 150)
    f.tex(gx, yc + 108, r"\text{hila}", "middle", WHITE, 34, 90)
    return f.svg()


def _page(name):
    spec = importlib.util.spec_from_file_location("fy713_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page.FIGURES[name]()


def _relabel(svg, text, dx=0, dy=0, dw=0):
    """Move or widen the one label of the page's figure that holds `text`."""
    found = [m for m in re.finditer(r"<foreignObject .*?</foreignObject>", svg, re.S) if text in m[0]]
    assert len(found) == 1, (text, len(found))
    old = found[0][0]
    new = old
    for attr, d in (("x", dx), ("y", dy), ("width", dw)):
        new = re.sub(r' %s="([-\d.]+)"' % attr, lambda m: f' {attr}="{float(m[1]) + d:g}"', new, count=1)
    return svg.replace(old, new)


def geometry():
    """The page's figure with the label d below the incoming ray and the path difference on one line."""
    svg = _relabel(_page("geometry"), "$d$", dy=34)
    return _relabel(svg, r"\Delta s", dw=90)


def pattern():
    """The page's graph with the axis named as a relative intensity."""
    axis = figlib.translate(r"\text{intensiteetti}")  # as the page figure wrote it in this language
    return _relabel(_page("pattern"), axis, dw=190).replace(axis, figlib.translate(r"\text{suhteellinen intensiteetti}"))


def setup():
    """The page's figure with "k = −1" on one line."""
    return _relabel(_page("setup"), "$k = -1$", dx=-40, dw=40)


FIGURES = {"title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "ex1": ex1, "ex2": ex2, "white-q": white_q, "geometry": geometry, "setup": setup, "pattern": pattern}
