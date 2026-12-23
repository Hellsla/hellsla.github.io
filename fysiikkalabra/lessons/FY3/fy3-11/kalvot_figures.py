"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
gas and heat orange, force red, work ink, work done on the gas blue, cold blue, metal grey."""
import importlib.util
import pathlib
import inspect
import re
import figlib
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, GLASS, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT,
                    ALUMINIUM, METAL_EDGE, IRON, WATER_LIGHT, WATER, n)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _cylinder(f, x, w, top, bottom, piston, fill=HEAT_LIGHT):
    """An upright cylinder, open at the top, with gas under a piston whose upper face is at y = piston."""
    f.rect(x, piston + 22, w, bottom - piston - 22, fill)
    f.path(f"M{n(x)},{n(top)} V{n(bottom)} H{n(x + w)} V{n(top)}", "none", INK, 5)
    f.rect(x + 3, piston, w - 6, 22, IRON, INK, 3)


def _flame(f, cx, y, s=1.0):
    f.path(f"M{n(cx)},{n(y - 52 * s)} q{n(30 * s)},{n(30 * s)} {n(18 * s)},{n(46 * s)} q{n(-18 * s)},{n(16 * s)} {n(-36 * s)},0 "
           f"q{n(-12 * s)},{n(-16 * s)} {n(18 * s)},{n(-46 * s)} Z", HEAT, HOT, 3)


def _page(name):
    spec = importlib.util.spec_from_file_location("fy311_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    if name == "piston-work":
        _gas_side(page)
        return page.piston_work()
    return page.FIGURES[name]()


def _widen(svg, tex, width, shift=0, dy=0):
    """The label box holding `tex` made `width` units wide about its old centre (moved by shift, dy), so it stays on one line."""
    for m in re.finditer(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"((?:(?!</foreignObject>).)*)</foreignObject>', svg, re.S):
        if "$" + tex + "$" in m[4]:
            x, y, w = float(m[1]), float(m[2]), float(m[3])
            new = f'<foreignObject x="{x + w / 2 - width / 2 + shift:g}" y="{y + dy:g}" width="{width}"{m[4]}</foreignObject>'
            return svg[:m.start()] + new + svg[m.end():]
    raise ValueError(f"no label {tex!r}")


def piston_work():
    svg = _widen(_page("piston-work"), r"F = pA", 120, 8, -12)
    return _widen(svg, r"W = F\,\Delta s = pA\,\Delta s = p\,\Delta V", 480)


def pv_work():
    return _widen(_page("pv-work"), r"W = p\,\Delta V", 150)


def title():
    f = Fig("k311-title", 540, "Sylinteri, jossa lämmitetty kaasu laajenee ja työntää mäntää ylöspäin. Kaasuun siirtyy lämpö Q ja kaasu tekee työn W.", size=44)
    x, w, top, bottom = 170, 260, 100, 420
    f.rect(x, 232, w, 100, HEAT_LIGHT, extra='fill-opacity="0.45"')
    f.rect(x, 332, w, bottom - 332, HEAT_LIGHT)
    f.path(f"M{x},{top} V{bottom} H{x + w} V{top}", "none", INK, 7)
    f.line(x, 332, x + w, 332, MUTED, 3, "10 8")
    f.rect(x + 4, 200, w - 8, 32, IRON, INK, 3)
    for cx in (230, 300, 370): _flame(f, cx, 490, 1.1)
    f.block_arrow(300, 190, 300, 40, INK, 30, 66, 40)
    f.tex(348, 90, r"W", "start", INK, 56, 80)
    f.block_arrow(60, 376, 215, 376, HEAT, 36, 72, 40)
    f.tex(70, 310, r"Q", "start", HEAT, 56, 80)
    f.tex(300, 280, r"\Delta V", "middle", INK, 48, 140)
    f.tex(300, 376, r"p", "middle", INK, 48, 80)
    return f.svg()


def _opt(fid, label, line1, line2, draw):
    f = Fig(fid, 340, label, width=300, size=32)
    draw(f)
    f.tex(150, 272, r"\text{%s}" % line1, "middle", INK, 32, 300)
    f.tex(150, 314, r"\text{%s}" % line2, "middle", INK, 32, 300)
    return f.svg()


def opt_bottle():
    def draw(f):
        f.path("M90,228 V86 q0,-34 42,-43 V22 h36 V43 q42,9 42,43 V228 Z", HEAT_LIGHT, INK, 5)
        f.line(60, 232, 240, 232, INK, 7)
        f.tex(150, 140, r"20\,\text{MPa}", "middle", INK, 30, 140)
    return _opt("k311-oa", "Paineistettu kaasupullo seisoo hyllyllä.", "kaasupullo", "hyllyllä", draw)


def opt_locked():
    def draw(f):
        _cylinder(f, 75, 150, 30, 180, 80)
        for x in (52, 225): f.rect(x, 62, 23, 16, HOT, INK, 2)
        _flame(f, 150, 244)
    return _opt("k311-ob", "Mäntä on lukittu paikalleen ja kaasua lämmitetään.", "mäntä lukittu,", "lämmitys", draw)


def opt_rising():
    def draw(f):
        _cylinder(f, 75, 150, 30, 180, 72)
        f.line(78, 122, 222, 122, MUTED, 3, "8 6")
        f.arrow(255, 130, 255, 62, INK, 7, 24)
        _flame(f, 150, 244)
    return _opt("k311-oc", "Kaasua lämmitetään ja mäntä nousee.", "mäntä nousee,", "lämmitys", draw)


def opt_heavy():
    def draw(f):
        _cylinder(f, 75, 150, 60, 228, 130)
        f.path("M95,130 L112,60 H188 L205,130 Z", METAL_EDGE, INK, 4)
        f.tex(150, 98, r"\text{paino}", "middle", INK, 30, 110)
    return _opt("k311-od", "Raskas paino männän päällä, mäntä pysyy paikallaan.", "raskas paino,", "mäntä paikallaan", draw)


def _axes(f, origin, corner, ymax, xmax, xticks, yticks):
    return Axes(f, origin, corner, x=(0, xmax), y=(0, ymax), xticks=xticks, yticks=yticks,
                xlabel=r"V\ (\textsf{l})", ylabel=r"p\ (\text{kPa})", origin_label=False)


def two_graphs():
    f = Fig("k311-two", 660, "Kaksi (V, p)-kuvaajaa samassa mittakaavassa. A: paine 200 kilopascalia, tilavuus kasvaa 1,0 litrasta "
            "2,0 litraan. B: paine 100 kilopascalia, tilavuus kasvaa 1,0 litrasta 4,0 litraan.", size=36)
    for y0, name, p, v2 in ((270, "A", 200, 2), (590, "B", 100, 4)):
        ax = _axes(f, (110, y0), (500, y0 - 190), 250, 4.6, [1, 2, 3, 4], [100, 200])
        step(f, "r", lambda: ax.area([(1, 0), (v2, 0), (v2, p), (1, p)], HEAT, 0.35))
        ax.line([(1, p), (v2, p)], INK, 7)
        for v in (1, v2): ax.point(v, p, HEAT)
        f.tex(580, y0 - 170, r"\text{%s}" % name, "end", INK, 48, 60)
    return f.svg()


def first_law():
    f = Fig("k311-law", 500, "Energiatase: kaasuun siirtyy lämpö Q. Kaasu laajenee ja tekee työntäessään mäntää työn p ΔV. Loput kasvattaa kaasun sisäenergiaa.", size=40)
    _cylinder(f, 190, 230, 90, 380, 160)
    f.tex(305, 270, r"\text{kaasu}", "middle", INK, 40, 200)
    f.add('<g class="f" data-f="g2">'); f.tex(305, 325, r"\Delta U", "middle", INK, 46, 140); f.add("</g>")
    f.block_arrow(40, 320, 215, 320, HEAT, 40, 76, 42)
    f.tex(60, 245, r"Q", "start", HEAT, 50, 80)
    f.block_arrow(305, 152, 305, 30, INK, 28, 60, 38)
    f.add('<g class="f" data-f="g1">'); f.tex(348, 62, r"p\,\Delta V", "start", INK, 46, 180); f.add("</g>")
    for cx in (255, 305, 355): _flame(f, cx, 450)
    f.tex(305, 480, r"\text{lämmitys}", "middle", MUTED, 34, 220)
    return f.svg()


def return_ways():
    f = Fig("k311-return", 670, "Kaksi tapaa palauttaa mäntä (V, p)-kuvaajassa. A: paluu samassa paineessa 200 kilopascalia, "
            "nettotyö on nolla. B: kaasu jäähdytetään ensin 100 kilopascaliin ja puristetaan siinä paineessa; silmukan sisään jää nettotyö.", size=34)
    for y0, way, key in ((270, "A", "a"), (600, "B", "b")):
        ax = _axes(f, (110, y0), (500, y0 - 180), 260, 2.6, [1, 2], [100, 200])
        f.tex(580, y0 - 160, r"\text{%s}" % way, "end", INK, 48, 60)
        if way == "A":
            ax.line([(1, 200), (2, 200)], HEAT, 7)
            f.arrow(ax.X(1.4), ax.Y(200) - 22, ax.X(1.65), ax.Y(200) - 22, HEAT, 6, 22)
            def back():
                ax.line([(2, 200), (1, 200)], COLD, 7, "14 14")     # back along the same pressure
                f.arrow(ax.X(1.65), ax.Y(200) + 18, ax.X(1.35), ax.Y(200) + 18, COLD, 6, 22)
                f.tex(ax.X(1.5), ax.Y(100), r"W = 0", "middle", INK, 40, 180)
            step(f, key, back)
        else:
            def loop():
                ax.area([(1, 100), (2, 100), (2, 200), (1, 200)], HEAT, 0.4)
                ax.line([(2, 200), (2, 100), (1, 100)], COLD, 7)
                ax.line([(1, 100), (1, 200)], HEAT, 7)
                f.arrow(ax.X(1.65), ax.Y(100), ax.X(1.38), ax.Y(100), COLD, 7, 24)
                f.tex(ax.X(1.5), ax.Y(150), r"W > 0", "middle", INK, 40, 150)
                f.tex(ax.X(2) + 18, ax.Y(150), r"\text{jäähdytys}", "start", COLD, 34, 180)
            step(f, key, loop)
            ax.line([(1, 200), (2, 200)], HEAT, 7)
            f.arrow(ax.X(1.4), ax.Y(200) - 22, ax.X(1.65), ax.Y(200) - 22, HEAT, 6, 22)
    return f.svg()


def _plant(f, y, outputs, waste_label=None, key=None):
    """One power plant as energy flows, widths to scale (500 MW = 100 units). outputs: [(MW, colour, name)]."""
    k, x0, x1 = 0.2, 20, 255
    top = y
    f.block_arrow(x0, top + 50, x1, top + 50, HEAT_LIGHT, 500 * k, 500 * k, 30)
    f.tex(x0, top - 22, r"500\,\text{MW}", "start", INK, 36, 200)
    at = top
    rows = []
    for mw, col, name in outputs:
        rows.append((at, mw, col, name)); at += mw * k
    waste = 500 - sum(m for m, _, _ in outputs)
    spread = top - 20
    for off, mw, col, name in rows:
        h = mw * k
        mid = spread + h / 2
        f.path(f"M{x1},{n(off)} C{x1 + 40},{n(off)} {x1 + 40},{n(spread)} {x1 + 80},{n(spread)} V{n(spread + h)} "
               f"C{x1 + 40},{n(spread + h)} {x1 + 40},{n(off + h)} {x1},{n(off + h)} Z", col)
        f.tex(x1 + 92, mid, name, "start", INK, 34, 260)
        spread += h + 30
    h = waste * k
    off = at
    end = max(spread, top + 100 - h + 30)
    f.path(f"M{x1},{n(off)} C{x1 + 40},{n(off)} {x1 + 40},{n(end)} {x1 + 80},{n(end)} V{n(end + h)} "
           f"C{x1 + 40},{n(end + h)} {x1 + 40},{n(off + h)} {x1},{n(off + h)} Z", RULE)
    mid = end + h / 2
    if key is None:
        f.tex(x1 + 92, mid, r"\text{hukka: ?}", "start", MUTED, 34, 260)
    else:
        step(f, key, lambda: f.tex(x1 + 92, mid, waste_label, "start", MUTED, 34, 260))


def _plants(fid, solved):
    f = Fig(fid, 540, "Biovoimalaitoksen energiavirrat, nuolten leveydet mittakaavassa. Polttoaineteho 500 megawattia. a) Vain sähköä: "
            "sähköteho 190 megawattia. b) Yhteistuotanto: sähköä 150 ja kaukolämpöä 290 megawattia. Loput on hukkalämpöä.", width=660, size=38)
    f.tex(300, 20, r"\text{a) vain sähköä}", "middle", INK, 38, 400)
    _plant(f, 90, [(190, INK if False else "#f2c94c", r"\text{sähkö }190\,\text{MW}")],
           r"\text{hukka }310\,\text{MW}", "a" if solved else None)
    f.tex(300, 290, r"\text{b) talvella}", "middle", INK, 38, 400)
    _plant(f, 370, [(150, "#f2c94c", r"\text{sähkö }150\,\text{MW}"), (290, HOT_LIGHT, r"\text{lämpö }290\,\text{MW}")],
           r"\text{hukka }60\,\text{MW}", "b" if solved else None)
    return f.svg()


def plant():
    return _plants("k311-plant", False)


def plant_solved():
    return _plants("k311-plants", True)


def share_bars():
    f = Fig("k311-bars", 500, "Kaksi pylvästä mittakaavassa, kumpikin polttoaineteho 500 megawattia. Vain sähköä: sähköä 190 megawattia, "
            "muu hukkaan. Talvella: sähköä 150, kaukolämpöä 290 ja hukkaa 60 megawattia.", size=36)
    base, k = 420, 0.7
    for x, parts, name, key, eta in ((70, [(190, "#f2c94c"), (310, RULE)], "vain sähköä", "r", r"38\,\%"),
                                     (350, [(150, "#f2c94c"), (290, HOT_LIGHT), (60, RULE)], "talvella", "r", r"30\,\%")):
        y = base
        for mw, col in parts:
            y -= mw * k
            f.rect(x, y, 170, mw * k, "none", INK, 3)
            step(f, key, lambda: f.rect(x, y, 170, mw * k, col, INK, 3))
        f.tex(x + 85, base + 45, r"\text{%s}" % name, "middle", INK, 36, 260)
        elec = parts[0][0] * k
        step(f, key, lambda: f.tex(x + 85, base - elec / 2, eta, "middle", INK, 44, 150))
    for i, (col, name) in enumerate((("#f2c94c", "sähkö"), (HOT_LIGHT, "kaukolämpö"), (RULE, "hukka"))):
        x = ((30, 190, 440) if figlib.DECIMAL == "{,}" else (0, 214, 455))[i]   # the English words need their own spacing
        step(f, "r", lambda: (f.rect(x, 14, 30, 30, col, INK, 2.5),
                              f.tex(x + 40, 30, r"\text{%s}" % name, "start", INK, 34, 210)))
    return f.svg()


def cycle():
    f = Fig("k311-cycle", 560, "Höyryvoimalaitoksen kierto: vesi kiehuu kattilassa, höyry laajenee turbiinissa, joka pyörittää generaattoria, "
            "ja tiivistyy lauhduttimessa vedeksi, joka palaa kattilaan. Merivesi jäähdyttää lauhdutinta.", size=36)
    f.path("M120,160 V90 H330", "none", HOT, 12)
    f.path("M440,150 V330", "none", HOT_LIGHT, 12)
    f.path("M330,400 H175 V290", "none", WATER, 12)
    f.rect(40, 160, 170, 130, HEAT_LIGHT, INK, 4, 10)
    f.tex(125, 225, r"\text{kattila}", "middle", INK, 38, 160)
    f.path("M330,60 L500,10 V180 L330,120 Z", ALUMINIUM, INK, 4)
    f.tex(425, 92, r"\text{turbiini}", "middle", INK, 36, 160)
    f.rect(330, 330, 200, 130, COLD_LIGHT, INK, 4, 10)
    f.tex(430, 394, r"\text{lauhdutin}", "middle", INK, 36, 200)
    f.arrow(190, 90, 260, 90, HOT, 10, 34)
    f.arrow(290, 400, 220, 400, WATER, 10, 34)
    f.block_arrow(430, 462, 430, 548, COLD, 30, 60, 34)
    f.tex(385, 505, r"Q_2\ \text{mereen}", "end", COLD, 40, 260)
    f.block_arrow(85, 420, 85, 294, HEAT, 30, 60, 34)
    f.tex(85, 450, r"Q_1", "middle", HEAT, 44, 100)
    f.block_arrow(500, 95, 598, 95, INK, 20, 44, 30)
    f.tex(550, 42, r"W", "middle", INK, 44, 80)
    return f.svg()


def _gas_side(page):
    """The page's piston with the force drawn as it pushes: its tip on the piston, from the gas's side."""
    src = inspect.getsource(page.piston_work)
    for a, b in (("f.arrow(p2 + 9, 130, 536, 130,", "f.arrow(296, 130, p2 - 7, 130,"), ("f.tex(478, 100,", "f.tex(358, 100,"),
                 ('f.tex(335, 130, r"\\Delta V"', 'f.tex(335, 172, r"\\Delta V"')):
        if a not in src: raise ValueError(f"piston: {a}")
        src = src.replace(a, b)
    exec(src, page.__dict__)


FIGURES = {"title": title, "opt-bottle": opt_bottle, "opt-locked": opt_locked, "opt-rising": opt_rising, "opt-heavy": opt_heavy,
           "two-graphs": two_graphs, "piston-work": piston_work, "pv-work": pv_work, "first-law": first_law, "return-ways": return_ways, "plant": plant,
           "plant-solved": plant_solved, "share-bars": share_bars, "cycle": cycle}
