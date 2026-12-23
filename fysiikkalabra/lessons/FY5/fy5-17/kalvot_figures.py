"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
the direction a wave travels is blue, the P wave a solid ink line and the S wave a dashed orange one."""
import math
import re
import pathlib
import importlib.util
from figlib import (Fig, Axes, fi, n, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, HOT_LIGHT, HEAT, COLD, COLD_LIGHT,
                    WATER_LIGHT, ALUMINIUM, METAL_EDGE, IRON, ICE)


def probe(f, x, y, w=120, h=60):
    f.path(f"M{n(x + w / 2)},{n(y)} q10,-24 50,-28", stroke=IRON, w=7, extra='stroke-linecap="round"')
    f.rect(x, y, w, h, ALUMINIUM, INK, 3, 12)
    f.rect(x + 5, y + h - 14, w - 10, 11, METAL_EDGE)


def _page():
    spec = importlib.util.spec_from_file_location("fy517_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def maapallo():
    """The page's figure with the S ray that meets the outer core ending (with its cross) where it first meets it."""
    svg = _page().maapallo()
    cx, cy, R = 214, 196, 166                       # as in figures.py
    rc = R * 3480 / 6371
    ex, ey = cx, cy - R
    x2, y2 = cx - rc / 2, cy + rc * math.sqrt(3) / 2
    dx, dy = x2 - ex, y2 - ey
    a, b, c = dx * dx + dy * dy, 2 * ((ex - cx) * dx + (ey - cy) * dy), (ex - cx) ** 2 + (ey - cy) ** 2 - rc * rc
    t = (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
    hx, hy = ex + t * dx, ey + t * dy

    def move(svg, old, new):
        tags = [m for m in re.finditer(r"<line [^>]*/>", svg)
                if all(f'{k}="{n(v)}"' in m[0] for k, v in zip(("x1", "y1", "x2", "y2"), old))]
        assert len(tags) == 1, (old, len(tags))
        tag = tags[0][0]
        for k, v in zip(("x1", "y1", "x2", "y2"), new):
            tag = re.sub(rf' {k}="[^"]*"', f' {k}="{n(v)}"', tag)
        return svg[:tags[0].start()] + tag + svg[tags[0].end():]

    svg = move(svg, (ex, ey, x2, y2), (ex, ey, hx, hy))
    svg = move(svg, (x2 - 8, y2 - 8, x2 + 8, y2 + 8), (hx - 8, hy - 8, hx + 8, hy + 8))
    return move(svg, (x2 - 8, y2 + 8, x2 + 8, y2 - 8), (hx - 8, hy + 8, hx + 8, hy - 8))


def kulkuaika():
    """The page's figure with the Δt label higher, clear of the P line."""
    page = _page()
    svg = page.kulkuaika()
    svg, k = re.subn(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\Delta)',
                     lambda m: f'<foreignObject x="{m[1]}" y="{float(m[2]) - 10:g}"', svg, flags=re.S)
    assert k == 1, k
    return svg


def taajuus():
    """The page's figure with the two wavelength labels a little lower, clear of the dashed depth line."""
    svg = _page().taajuus()
    svg, k = re.subn(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\lambda)',
                     lambda m: f'<foreignObject x="{m[1]}" y="{float(m[2]) + 24:g}"', svg, flags=re.S)
    assert k == 2, k
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 0 600 400"', svg, count=1)


def title():
    f = Fig("kal-title", 560, "Ultraäänianturi iholla: sininen pulssi etenee syvälle rajapintaan, ja osa siitä palaa kaikuna.", size=34)
    f.rect(60, 130, 480, 410, HOT_LIGHT, None, 0, 14)
    f.line(60, 130, 540, 130, INK, 4)
    f.path("M60,440 Q300,405 540,440 L540,526 Q540,540 526,540 L74,540 Q60,540 60,526 Z", SAND_LIGHT, INK, 3)
    probe(f, 215, 62, 170, 68)
    for k, y in enumerate((170, 225, 280, 335)):
        f.path(f"M{235},{y} Q275,{y + 18} 315,{y}", stroke=COLD, w=6, extra='stroke-linecap="round"')
    f.arrow(275, 345, 275, 416, COLD, 7, 24)
    f.arrow(385, 415, 385, 145, COLD, 4, 20)
    f.tex(405, 280, r"\text{kaiku}", "start", COLD, 40)
    f.tex(200, 280, r"\text{pulssi}", "end", COLD, 40)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="40 20 520 540"', f.svg(), count=1)


def _opt(fid, depth_label, depth, extra=None):
    f = Fig(fid, 420, "Vaihtoehto: rajapinnan syvyys ihon pinnasta " + depth_label + ".", size=56)
    f.rect(70, 100, 360, 310, HOT_LIGHT)
    f.line(70, 100, 430, 100, INK, 5)
    probe(f, 190, 40, 120, 60)
    if extra:
        for k, text in enumerate(extra):
            f.tex(250, 200 + 70 * k, r"\text{" + text + "}", "middle", INK, 44, 356)
    else:
        y = 100 + depth
        f.line(70, y, 430, y, INK, 7)
        f.line(110, 106, 110, y - 6, INK, 3)
        for yy in (103, y - 3): f.line(96, yy, 124, yy, INK, 3)
        f.tex(280, min(y - 34, 100 + depth / 2 + 10) if depth > 100 else y + 56, depth_label, "middle", INK, 60, 260)
    return f.svg()


def opt10():
    return _opt("kal-o10", r"10\,\text{cm}", 280)


def opt5():
    return _opt("kal-o5", r"5{,}0\,\text{cm}", 140)


def opt25():
    return _opt("kal-o25", r"2{,}5\,\text{cm}", 70)


def optf():
    return _opt("kal-of", "ei voi päätellä ilman taajuutta", 0, ("Ei voi", "päätellä ilman", "taajuutta"))


def geeli():
    f = Fig("kal-geeli", 560, "Ylempänä anturin ja ihon välissä on ilmaa, ja lähes koko pulssi heijastuu takaisin. Alempana välissä on geeliä, ja pulssi pääsee kehoon.", size=34)
    for y0, gel in ((0, False), (280, True)):
        skin = y0 + 150
        f.rect(60, skin, 480, 100, HOT_LIGHT)
        f.line(60, skin, 540, skin, INK, 4)
        if gel:
            f.path(f"M150,{skin} Q160,{skin - 44} 190,{skin - 44} H330 Q360,{skin - 44} 370,{skin} Z", WATER_LIGHT, INK, 2)
        probe(f, 190, skin - 104, 140, 60)
        f.tex(400, skin - 26, r"\text{geeli}" if gel else r"\text{ilma}", "start", INK, 40)
        if gel:
            f.arrow(260, skin - 40, 260, skin + 90, COLD, 9, 28)
        else:
            f.arrow(235, skin - 40, 235, skin - 4, COLD, 7, 18)
            f.path(f"M235,{skin - 3} Q260,{skin + 6} 285,{skin - 3}", stroke=COLD, w=7)
            f.arrow(285, skin - 4, 285, skin - 40, COLD, 7, 18)
    return f.svg()


def luotain():
    f = Fig("kal-luotain", 440, "Vene järvellä: kaikuluotaimen äänipulssi etenee suoraan alas pohjaan ja palaa kaikuna.", size=36)
    f.rect(20, 100, 560, 320, COLD_LIGHT)
    f.line(20, 100, 580, 100, INK, 3)
    f.path("M180,70 L420,70 L385,118 L215,118 Z", HOT_LIGHT, INK, 3)
    f.rect(265, 34, 70, 36, ALUMINIUM, INK, 3, 6)
    f.path("M20,375 Q150,340 300,370 T580,365 L580,420 L20,420 Z", SAND_LIGHT, INK, 3)
    f.arrow(260, 126, 260, 358, COLD, 7, 26)
    f.arrow(340, 358, 340, 126, COLD, 4, 20)
    f.tex(236, 240, r"\text{pulssi}", "end", COLD, 40)
    f.tex(364, 240, r"\text{kaiku}", "start", COLD, 40)
    f.line(90, 105, 90, 360, INK, 3)
    for y in (105, 360): f.line(74, y, 106, y, INK, 3)
    f.tex(68, 240, "d", "end", INK, 46)
    return f.svg()


def _ascan(fid, second):
    label = "Kuvaaja, keksitty esimerkkiaineisto: kaikukäyrä, jossa lähetyspulssi hetkellä nolla ja kaiku A hetkellä 30 mikrosekuntia"
    label += " sekä kaiku B hetkellä 52 mikrosekuntia." if second else "."
    f = Fig(fid, 420, label, size=34)
    ax = Axes(f, (70, 340), (520, 80), x=(0, 70), y=(0, 1.0), xticks=[10, 20, 30, 40, 50, 60, 70], yticks=[],
              xlabel=r"t\ (\mu\text{s})", ylabel=r"\text{voimakkuus}", xfmt=lambda v: fi(v) if v in (10, 30, 50, 70) else "")
    peaks = [(0.8, 1.0, 0.9), (30, 0.6, 0.9)] + ([(52, 0.4, 0.9)] if second else [])
    amp = lambda t: min(0.98, sum(h * math.exp(-((t - t0) / s) ** 2) for t0, h, s in peaks))
    ax.line([(k * 0.1, amp(k * 0.1)) for k in range(0, 701)], INK, 4)
    f.tex(ax.X(30), ax.Y(0.6) - 30, r"\text{A}", "middle", INK, 42)
    if second:
        f.tex(ax.X(52), ax.Y(0.4) - 30, r"\text{B}", "middle", COLD, 42)
    return f.svg()


def ascan():
    return _ascan("kal-ascan", False)


def ascan2():
    return _ascan("kal-ascan2", True)


def quake():
    f = Fig("kal-quake", 430, "Kaavakuva: maanjäristyksestä lähtee P-aalto ja S-aalto asemalle, jonka etäisyyttä d kysytään.", size=36)
    f.rect(20, 130, 560, 250, SAND_LIGHT)
    f.line(20, 130, 580, 130, INK, 4)
    sx, sy = 90, 280
    f.path(" ".join(("M" if k == 0 else "L") + f"{n(sx + (34 if k % 2 == 0 else 15) * math.sin(k * math.pi / 8))},{n(sy - (34 if k % 2 == 0 else 15) * math.cos(k * math.pi / 8))}" for k in range(16)) + " Z", HEAT, INK, 2)
    f.rect(470, 90, 70, 40, ALUMINIUM, INK, 3, 6)
    f.tex(505, 56, r"\text{asema}", "middle", INK, 40)
    f.arrow(130, 255, 468, 135, INK, 5, 22)
    f.line(132, 292, 478, 151, HEAT, 5, "16 10")
    f.arrow(472, 153.4, 500, 142, HEAT, 5, 22)          # the head lies on the same straight line
    f.tex(260, 176, r"\text{P}", "middle", INK, 46)
    f.tex(340, 262, r"\text{S}", "middle", HEAT, 46)
    f.tex(108, 345, r"\text{järistys}", "middle", INK, 40, 200)
    f.tex(430, 345, r"d = \,?", "middle", INK, 46, 200)
    return f.svg()


def summary():
    f = Fig("kal-summary", 480, "Vertailu: ultraäänessä yksi aalto kulkee rajapintaan ja takaisin; maanjäristyksessä kaksi aaltoa kulkee saman matkan yhteen suuntaan.", size=38)
    f.add('<g class="f" data-f="kaiku">')   # each half appears with its text
    f.tex(20, 34, r"\text{kaiku: edestakaisin}", "start", INK, 40, 500)
    probe(f, 20, 90, 80, 60)
    f.line(540, 70, 540, 200, INK, 7)
    f.arrow(112, 112, 528, 112, COLD, 6, 22)
    f.arrow(528, 160, 112, 160, COLD, 4, 20)
    f.add("</g>")
    f.add('<g class="f" data-f="jarist">')
    f.line(20, 235, 580, 235, RULE, 3)
    f.tex(20, 280, r"\text{järistys: kaksi aaltoa}", "start", INK, 40, 500)
    f.path(" ".join(("M" if k == 0 else "L") + f"{n(50 + (30 if k % 2 == 0 else 13) * math.sin(k * math.pi / 8))},{n(390 - (30 if k % 2 == 0 else 13) * math.cos(k * math.pi / 8))}" for k in range(16)) + " Z", HEAT, INK, 2)
    f.rect(510, 368, 60, 44, ALUMINIUM, INK, 3, 6)
    f.arrow(94, 370, 498, 370, INK, 5, 22)
    f.line(94, 416, 468, 416, HEAT, 5, "16 10")
    f.arrow(468, 416, 498, 416, HEAT, 5, 22)
    f.tex(300, 340, r"\text{P}", "middle", INK, 42)
    f.tex(300, 452, r"\text{S}", "middle", HEAT, 42)
    f.add("</g>")
    return f.svg()


FIGURES = {"maapallo": maapallo, "kulkuaika": kulkuaika, "taajuus": taajuus, "title": title, "opt-10": opt10, "opt-5": opt5, "opt-25": opt25, "opt-f": optf, "geeli": geeli, "luotain": luotain,
           "ascan": ascan, "ascan-2": ascan2, "quake": quake, "summary": summary}
