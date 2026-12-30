"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
the standing wave water blue with its swing in light blue, nodes ink dots."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, WATER, WATER_LIGHT, SAND_LIGHT, IRON, ALUMINIUM, n


def _page():
    spec = importlib.util.spec_from_file_location("fy513_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


P = _page()


def _string(f, x0, x1, yc, amp, shape, nodes=(0, 1)):
    P.clamp(f, x0, yc, "left"); P.clamp(f, x1, yc, "right")
    P.lens(f, x0, x1, yc, amp, shape)
    for u in nodes: f.circle(x0 + (x1 - x0) * u, yc, 7, INK, WHITE, 2)


def _pipe(f, x0, x1, yc, hh, shape, closed, nodes):
    f.rect(x0, yc - hh, x1 - x0, 2 * hh, GLASS)
    P.lens(f, x0 + 2, x1 - 2, yc, hh - 8, shape)
    f.line(x0, yc - hh, x1, yc - hh, INK, 4); f.line(x0, yc + hh, x1, yc + hh, INK, 4)
    if closed: f.rect(x1 - 2, yc - hh - 6, 16, 2 * hh + 12, IRON, INK, 2.5, 2)
    for u in nodes: f.circle(x0 + (x1 - x0) * u, yc, 7, INK, WHITE, 2)


def _row_labels(svg, letter):
    """The page's figure with its row labels ("t = …", "n = …") on one line, with room to their left."""
    def rep(m):
        return (f'<foreignObject x="{float(m[1]) - 34:g}" y="{m[2]}" width="130"{m[3]}style="white-space:nowrap;{m[4]}{letter} =')
    svg, k = re.subn(r'<foreignObject x="([\d.]+)" y="([\d.-]+)" width="[\d.]+"((?:(?!foreignObject|style=).)*?)style="([^<]*?>\$)%s =' % letter, rep, svg, flags=re.S)
    assert k == 3, (letter, k)
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
    return re.sub(r'viewBox="[^"]*"', f'viewBox="-28 0 {w + 28:g} {h:g}"', svg, count=1)


def superpos():
    """The node letters a little lower, clear of the wall's lower end."""
    svg = _row_labels(P.superposition(), "t")
    svg, k = re.subn(r'(<foreignObject x="[\d.]+" y=")([\d.]+)("(?=[^>]*><div[^>]*>\$\\text\{%s\}\$</div>))' % figlib.TEXTS.get("S", "S"), lambda m: f"{m[1]}{float(m[2]) + 8:g}{m[3]}", svg)
    assert k == 5, k
    return re.sub(r'viewBox="-28 0 ([\d.]+) ([\d.]+)"', lambda m: f'viewBox="-28 0 {m[1]} {float(m[2]) + 8:g}"', svg, count=1)


def modes():
    return _row_labels(P.string_modes(), "n")


def putket():
    """The page's figure with "ilman siirtymä" above "molemmat päät auki" (on the slide the two lines lay on each other)."""
    svg = P.pipes()
    words = figlib.TEXTS.get("ilman siirtymä", "ilman siirtymä")
    svg, k = re.subn(r'(<foreignObject x="[\d.]+" y=")-1\.5("(?=[^>]*><div[^>]*>\$\\text\{%s\}\$</div>))' % re.escape(words), r"\g<1>-23\g<2>", svg)
    assert k == 1, k
    svg, k = re.subn(r'viewBox="0 0 600 400"', 'viewBox="0 -24 600 424"', svg, count=1)
    assert k == 1, k
    return svg


def title():
    f = Fig("kal13-title", 520, "Kaavakuva: ylhäällä kahdesta päästä kiinnitetty kieli värähtelee yhtenä silmukkana, alhaalla "
            "toisesta päästä suljetun putken ilman siirtymän seisova aalto.", width=440, size=34)
    _string(f, 36, 404, 130, 90, lambda u: math.sin(math.pi * u))
    f.tex(220, 258, r"\text{kieli}", "middle")
    _pipe(f, 36, 390, 380, 72, lambda u: math.cos(math.pi * u / 2), True, (1.0,))
    f.tex(220, 490, r"\text{putki}", "middle")
    return f.svg()


def _opt(fid, label, curve_amp, shape):
    f = Fig(fid, 300, label, width=300, size=26)
    x0, x1, yc = 34, 266, 165
    f.line(x0, yc, x1, yc, MUTED, 1.5, "6 5")
    for sgn, dash in ((1, None), (-1, "9 7")):
        pts = [(x0 + (x1 - x0) * i / 160, yc - sgn * curve_amp * shape(i / 160)) for i in range(161)]
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), stroke=WATER, w=5, extra=f'stroke-dasharray="{dash}"' if dash else "")
    f.circle(x0, yc, 9, INK); f.circle(x1, yc, 9, INK)
    return f.svg()


_B = "Vaihtoehto: kahdesta päästä kiinnitetty kieli, siniset käyrät ovat kaksi ääriasentoa. "


def opt_big():
    return _opt("kal13-optbig", _B + "Yksi silmukka, jonka poikkeama on suuri.", 105, lambda u: math.sin(math.pi * u))


def opt_three():
    return _opt("kal13-opt3", _B + "Kolme silmukkaa.", 62, lambda u: math.sin(3 * math.pi * u))


def opt_two():
    return _opt("kal13-opt2", _B + "Kaksi silmukkaa.", 70, lambda u: math.sin(2 * math.pi * u))


def opt_mess():
    return _opt("kal13-optm", _B + "Pieni epäsäännöllinen aaltoilu ilman selviä silmukoita.", 30,
                lambda u: math.sin(math.pi * u) * (0.6 * math.sin(5.3 * math.pi * u + 0.7) + 0.5 * math.sin(2.6 * math.pi * u)))


def thick():
    f = Fig("kal13-thick", 420, "Kaksi yhtä pitkää ja yhtä kireää kieltä, ylempi ohut ja alempi paksu.", size=36)
    for y, w, lab in ((130, 4, r"\text{ohut kieli}"), (300, 14, r"\text{paksu kieli}")):
        P.clamp(f, 60, y, "left"); P.clamp(f, 540, y, "right")
        f.line(60, y, 540, y, WATER, w)
        f.tex(300, y - 55, lab, "middle")
    f.line(60, 370, 540, 370, INK, 2.5)
    for x in (60, 540): f.line(x, 358, x, 382, INK, 2.5)
    f.tex(300, 402, "L", "middle")
    return f.svg()


def air():
    f = Fig("kal13-air", 400, "Kaavakuva: toisesta päästä suljettu putki, jossa ilman hiukkaset värähtelevät putken suunnassa. "
            "Avoimessa päässä liike on suurinta, suljetussa päässä ilma ei liiku.", size=36)
    x0, x1, yc, hh = 60, 520, 190, 90
    f.rect(x0, yc - hh, x1 - x0, 2 * hh, GLASS)
    for row in range(4):
        for k in range(15):
            x = x0 + 22 + (x1 - x0 - 44) * k / 14
            y = yc - 63 + 42 * row
            f.circle(x, y, 6, WATER)
    f.line(x0, yc - hh, x1, yc - hh, INK, 4); f.line(x0, yc + hh, x1, yc + hh, INK, 4)
    f.rect(x1 - 2, yc - hh - 6, 18, 2 * hh + 12, IRON, INK, 2.5, 2)
    f.arrow(130, 55, 62, 55, INK, 4, 16); f.arrow(130, 55, 198, 55, INK, 4, 16)
    f.tex(130, 25, r"\text{ilma liikkuu}", "middle", w=300)
    for x, a, b, anchor in ((x0, "avoin", "kupu", "start"), (x1 + 16, "suljettu", "solmu", "end")):
        f.tex(x, 320, r"\text{%s pää:}" % a, anchor, w=260)
        f.tex(x, 364, r"\text{%s}" % b, anchor, w=260)
    return f.svg()


def guitar_ex():
    f = Fig("kal13-ex1", 440, "Kaavakuva, ei mittakaavassa: ylhäällä kieli, jonka värähtelevä osa on 0,650 metriä ja taajuus "
            "110 hertsiä. Alhaalla sama kieli painettuna otelautaa vasten, värähtelevän osan pituus L' on kysytty ja taajuus 165 hertsiä.", size=36)
    def dim(a, b, y, lab):
        f.line(a, y, b, y, INK, 2.5)
        for x in (a, b): f.line(x, y - 12, x, y + 12, INK, 2.5)
        f.tex((a + b) / 2, y + 32, lab, "middle", w=360)
    _string(f, 50, 550, 90, 42, lambda u: math.sin(math.pi * u))
    f.tex(300, 20, r"110\,\text{Hz}", "middle", w=260)
    dim(50, 550, 160, r"L = 0{,}650\,\text{m}")
    xf = 190
    f.line(50, 320, xf, 320, MUTED, 4); P.clamp(f, 50, 320, "left")
    _string(f, xf, 550, 320, 42, lambda u: math.sin(math.pi * u))
    f.tex(370, 250, r"165\,\text{Hz}", "middle", w=260)
    dim(xf, 550, 390, r"L' = ?")
    return f.svg()


def tube():
    f = Fig("kal13-tube", 440, "Kaavakuva: pystyssä oleva koeputki, joka on alhaalta suljettu ja ylhäältä avoin. Pituus on 17,0 senttimetriä.", size=36)
    x, y0, y1, hh = 190, 80, 390, 55
    f.path(f"M{x - hh},{y0} V{y1 - hh} A{hh},{hh} 0 0 0 {x + hh},{y1 - hh} V{y0}", GLASS, INK, 4)
    f.arrow(80, 55, x - 20, 72, INK, 4, 16)
    f.tex(90, 22, r"\text{puhallus}", "middle", w=220)
    d = 290
    f.line(d, y0, d, y1, INK, 2.5)
    for y in (y0, y1): f.line(d - 14, y, d + 14, y, INK, 2.5)
    f.tex(d + 24, (y0 + y1) / 2, r"L = 17{,}0\,\text{cm}", "start", w=240)
    return f.svg()


def clear(svg):
    """The figure without its pale backdrop: the background is the slide's own colour (teacher, B 825)."""
    return re.sub(r'(<rect\b[^>]*?)fill="#eef5f9"', r'\1fill="none"', svg)


def summary():
    f = Fig("kal13-sum", 480, "Kolme perustaajuuden kuviota allekkain: kieli, molemmista päistä avoin putki ja toisesta päästä "
            "suljettu putki.", size=36)
    _string(f, 40, 390, 80, 50, lambda u: math.sin(math.pi * u))
    _pipe(f, 40, 390, 240, 55, lambda u: math.cos(math.pi * u), False, (0.5,))
    _pipe(f, 40, 378, 400, 55, lambda u: math.cos(math.pi * u / 2), True, (1.0,))
    for y, lab in ((80, r"L = \tfrac{\lambda}{2}"), (240, r"L = \tfrac{\lambda}{2}"), (400, r"L = \tfrac{\lambda}{4}")):
        f.tex(430, y, lab, "start", w=170)
    return clear(f.svg())


FIGURES = {"title": title, "opt-big": opt_big, "opt-three": opt_three, "opt-two": opt_two, "opt-mess": opt_mess,
           "thick": thick, "superpos": superpos, "modes": modes, "putket": putket, "air": air, "guitar-ex": guitar_ex, "tube": tube, "summary": summary}
