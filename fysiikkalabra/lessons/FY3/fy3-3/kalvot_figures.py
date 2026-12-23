"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
gas particles and cold blue, hot red, measured data ink, extrapolation muted."""
import importlib.util, pathlib, re
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER, WATER_LIGHT, COLD, HOT, ALUMINIUM, METAL_EDGE, IRON, COLD_LIGHT


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _particle(f, x, y, dx, dy, col=WATER):
    f.arrow(x, y, x + dx, y + dy, INK, 3, 12)
    f.circle(x, y, 10, col, WHITE, 2)


def _thermometer(f, x, top, bottom, level, col=HOT):
    f.rect(x - 11, top, 22, bottom - top, WHITE, INK, 3, 11)
    f.rect(x - 5, level, 10, bottom - level, col)
    f.circle(x, bottom + 14, 22, col, INK, 3)


def _gauge(f, cx, cy, r, angle_x, angle_y):
    f.circle(cx, cy, r, WHITE, INK, 4)
    for dx, dy in ((-.75, .3), (-.66, -.45), (-.25, -.77), (.25, -.77), (.66, -.45), (.75, .3)):
        f.line(cx + dx * r, cy + dy * r, cx + dx * r * 1.18, cy + dy * r * 1.18, MUTED, 3)
    f.line(cx, cy, cx + angle_x * r * .72, cy + angle_y * r * .72, HOT, 5)
    f.circle(cx, cy, 6, INK)


def title():
    f = Fig("kal33-title", 520, "Suljettu kaasusylinteri: hiukkaset liikkuvat joka suuntaan, ja systeemin tilaa kuvaavat paine p, tilavuus V ja lämpötila T.", size=44)
    f.path("M90,70 V480 H450 V70 H424 V454 H116 V70 Z", ALUMINIUM, INK, 3)
    f.rect(116, 150, 308, 304, GLASS)
    f.rect(116, 116, 308, 36, IRON, INK, 3)
    f.rect(256, 40, 28, 76, IRON, INK, 3)
    f.rect(206, 18, 128, 26, IRON, INK, 3, 6)
    f.rect(124, 160, 292, 286, "none", INK, 3, 8, 'stroke-dasharray="14 9"')
    for x, y, dx, dy in ((165, 215, 45, 28), (352, 205, -30, 36), (375, 260, -10, -55), (210, 320, -48, -18),
                         (330, 330, 45, 30), (180, 400, 40, -34), (290, 410, -36, -40), (385, 405, -18, -52)):
        _particle(f, x, y, dx, dy)
    _thermometer(f, 500, 150, 420, 250)
    f.tex(548, 270, "T", "middle", INK, 52)
    f.tex(270, 262, "p", "middle", INK, 52)
    f.tex(46, 302, "V", "middle", INK, 52)
    f.arrow(62, 260, 62, 154, INK, 4, 18); f.arrow(62, 344, 62, 452, INK, 4, 18)
    return crop(f.svg(), 14, 6, 566, 488)


def tyre():
    f = Fig("kal33-tyre", 520, "Pyörän renkaan poikkileikkaus: renkaan sisällä oleva ilma on rajattu katkoviivalla systeemiksi.", size=40)
    cx, cy = 260, 270
    f.circle(cx, cy, 215, "#2b2f36", INK, 3)
    f.circle(cx, cy, 182, "#d6ecfb")
    f.circle(cx, cy, 182, "none", INK, 3)
    f.circle(cx, cy, 118, ALUMINIUM, INK, 3)
    f.circle(cx, cy, 98, "#fffdf8", INK, 2)
    for r in (172, 128):
        f.path(f"M{cx + r},{cy} A{r},{r} 0 1 0 {cx - r},{cy} A{r},{r} 0 1 0 {cx + r},{cy} Z", "none", INK, 3, 'stroke-dasharray="12 9"')
    import math
    for k in range(14):
        a = 2 * math.pi * k / 14 + .2
        r = 150 + (12 if k % 2 else -12)
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        f.circle(x, y, 8, WATER, WHITE, 2)
    f.line(cx + 150, cy - 30, 505, 150, INK, 2.5); f.circle(cx + 150, cy - 30, 5, INK)
    f.tex(512, 118, r"\text{ilma}", "middle", INK, 40, 120)
    f.line(cx + 190, cy + 80, 505, 390, INK, 2.5); f.circle(cx + 190, cy + 80, 5, WHITE)
    f.tex(520, 426, r"\text{kumi}", "middle", INK, 40, 120)
    f.tex(cx, cy, r"\text{vanne}", "middle", INK, 40, 140)
    f.line(cx, cy + 30, cx, cy + 108, INK, 2.5); f.circle(cx, cy + 108, 5, INK)
    return crop(f.svg(), 30, 40, 570, 460)


def volume():
    f = Fig("kal33-vol", 500, "Kaksi astiaa samassa lämpötilassa: sama määrä hiukkasia suuressa ja puolet pienemmässä astiassa.", size=36)
    pts = [(60, 110, 34, 20), (170, 150, -30, 28), (100, 220, 36, -18), (210, 270, -28, -28), (70, 320, 28, 30), (190, 370, -34, 14)]
    f.rect(30, 70, 220, 340, GLASS, INK, 4, 8)
    for x, y, dx, dy in pts:
        _particle(f, x, y, dx, dy)
    f.rect(350, 240, 220, 170, GLASS, INK, 4, 8)
    for x, y, dx, dy in pts:
        _particle(f, x + 320, 240 + (y - 70) * .5, dx, dy)
    f.tex(140, 445, "V", "middle", INK, 44)
    f.tex(460, 445, r"\tfrac{1}{2}V", "middle", INK, 44, 90)
    f.tex(140, 30, "T", "middle", INK, 44)
    f.tex(460, 200, "T", "middle", INK, 44)
    return crop(f.svg(), 10, 0, 580, 485)


def _bars(fid, factor, texname, label):
    f = Fig(fid, 345, label, width=300, size=40)
    base, unit = 275, 17
    for x, h, col in ((40, unit, COLD), (170, unit * factor, HOT)):
        f.rect(x, base - h, 90, h, col, INK, 3)
    f.line(20, base, 280, base, INK, 4)
    f.tex(85, base - unit - 34, "p", "middle", INK, 40)
    f.tex(215, base - unit * factor - 34, texname, "middle", INK, 40, 120)
    f.tex(85, 312, r"\text{ennen}", "middle", INK, 34, 120)
    f.tex(215, 312, r"\text{jälkeen}", "middle", INK, 34, 130)
    return f.svg()


def opt_a(): return _bars("kal33-oa", 12, r"12p", "Pylväät: paine kasvaa kaksitoistakertaiseksi.")
def opt_b(): return _bars("kal33-ob", 2, r"2p", "Pylväät: paine kaksinkertaistuu.")
def opt_c(): return _bars("kal33-oc", 1, r"p", "Pylväät: paine pysyy samana.")
def opt_d(): return _bars("kal33-od", 1.4, r"1{,}4p", "Pylväät: paine kasvaa noin 1,4-kertaiseksi.")


def scales():
    f = Fig("kal33-scales", 600, "Lämpömittari, jossa on rinnakkain kelvin- ja celsiusasteikko mittakaavassa: 0 K, 273,15 K ja 373,15 K vastaavat lämpötiloja −273,15 °C, 0 °C ja 100 °C.", size=36)
    x = 300
    Y = lambda K: 500 - K
    f.rect(x - 16, 40, 32, 480, WHITE, INK, 3, 16)
    f.rect(x - 7, Y(293), 14, 520 - Y(293), HOT)
    f.circle(x, 535, 34, HOT, INK, 3)
    for K, kt, ct, col in ((0, r"0\,\text{K}", r"-273{,}15\,{}^\circ\text{C}", COLD), (273.15, r"273{,}15\,\text{K}", r"0\,{}^\circ\text{C}", COLD),
                           (373.15, r"373{,}15\,\text{K}", r"100\,{}^\circ\text{C}", HOT)):
        y = Y(K)
        f.line(x - 60, y, x + 60, y, col, 5)
        f.tex(x - 76, y, kt, "end", INK, 36, 200)
        f.tex(x + 76, y, ct, "start", INK, 36, 220)
    f.tex(x - 76, 45, r"T", "end", INK, 44)
    f.tex(x + 76, 45, r"\theta", "start", INK, 44)
    return crop(f.svg(), 45, 10, 525, 565)


def rule():
    f = Fig("kal33-rule", 500, "Harvan kaasun paine kelvinlämpötilan funktiona vakiotilavuudessa: suora, jonka jatke kulkee origon kautta. Lämpötilan kaksinkertaistuessa paine kaksinkertaistuu.", size=36)
    x0, y0 = 110, 420
    X = lambda T: x0 + .68 * T
    Y = lambda p: y0 - 1.6 * p
    f.arrow(x0, y0, 585, y0, INK, 4, 18); f.arrow(x0, y0, x0, 30, INK, 4, 18)
    f.line(x0, y0, X(150), Y(50), MUTED, 5, "12 10")
    f.line(X(150), Y(50), X(670), Y(223.3), INK, 5)
    for T, p, tl, pl in ((300, 100, r"300", r"p_1"), (600, 200, r"600", r"2p_1")):
        f.line(X(T), y0, X(T), Y(p), MUTED, 2.5, "7 6"); f.line(x0, Y(p), X(T), Y(p), MUTED, 2.5, "7 6")
        f.circle(X(T), Y(p), 11, HOT, WHITE, 3)
        f.tex(X(T), y0 + 34, tl, "middle", INK, 36, 90)
        f.tex(x0 - 20, Y(p), pl, "end", INK, 40, 70)
    f.tex(x0 - 20, y0 + 30, "0", "end", INK, 36)
    f.tex(x0 + 24, 42, "p", "start", INK, 44)
    f.tex(545, y0 - 34, r"T\,(\text{K})", "middle", INK, 36, 110)
    return crop(f.svg(), 30, 15, 570, 460)


def thermo():
    f = Fig("kal33-thermo", 520, "Kaksi lämpömittaria: 10 °C ja 20 °C, eli 283 K ja 293 K.", size=40)
    for x, lev, c, k in ((150, 250, r"10\,{}^\circ\text{C}", r"283\,\text{K}"), (420, 225, r"20\,{}^\circ\text{C}", r"293\,\text{K}")):
        _thermometer(f, x, 90, 420, lev)
        f.tex(x, 45, c, "middle", INK, 44, 200)
        f.tex(x, 490, k, "middle", INK, 44, 200)
    f.arrow(240, 240, 330, 240, INK, 5, 20)
    return crop(f.svg(), 40, 10, 490, 510)


def check():
    f = Fig("kal33-check", 520, "Lämpömittari, jonka viereen on merkitty 250 K; celsiuslukema on vielä tuntematon.", size=44)
    _thermometer(f, 250, 40, 440, 260, COLD)
    f.line(261, 260, 330, 260, INK, 4)
    f.tex(345, 260, r"250\,\text{K}", "start", INK, 48, 200)
    f.line(170, 260, 239, 260, INK, 4)
    f.tex(155, 260, r"?\,{}^\circ\text{C}", "end", INK, 48, 140)
    return crop(f.svg(), 20, 20, 520, 480)


def vessel():
    f = Fig("kal33-vessel", 500, "Suljettu jäykkä kaasuastia vesihauteessa: painemittari näyttää kaasun paineen ja lämpömittari lämpötilan.", size=42)
    f.path("M80,200 V450 H480 V200", "none", INK, 5)
    f.rect(83, 240, 394, 207, WATER_LIGHT)
    f.rect(160, 250, 200, 165, GLASS, INK, 5, 18)
    for x, y, dx, dy in ((195, 290, 25, 18), (290, 285, -28, 15), (225, 370, 30, -15), (320, 375, -15, -30), (255, 325, 22, 22)):
        _particle(f, x, y, dx, dy)
    f.rect(250, 150, 20, 100, IRON, INK, 3)
    _gauge(f, 260, 105, 62, .5, -.86)
    _thermometer(f, 430, 90, 370, 220)
    f.tex(155, 105, "p", "middle", INK, 52)
    f.tex(495, 140, r"\theta", "middle", INK, 52)
    f.tex(122, 420, r"\text{vesi}", "middle", INK, 40, 90)
    return crop(f.svg(), 70, 30, 470, 440)


def extrap():
    f = Fig("kal33-extrap", 520, "Kaasun paine lämpötilan funktiona: mittauspisteet 0–100 °C ovat suoralla, ja ekstrapoloitu suora kohtaa nollapaineen noin −270 °C:ssa.", size=34)
    x0, y0 = 90, 430
    X = lambda t: x0 + (t + 300) * 1.18
    Y = lambda p: y0 - 2.35 * p
    f.arrow(x0, y0, 600, y0, INK, 4, 18); f.arrow(x0, y0, x0, 30, INK, 4, 18)
    for t, lab in ((-270, "-270"), (-100, "-100"), (0, "0"), (100, "100")):
        f.line(X(t), y0, X(t), y0 + 9, INK, 3)
        f.tex(X(t), y0 + 34, lab, "middle", INK, 34, 90)
    for p in (50, 100):
        f.line(x0 - 9, Y(p), x0, Y(p), INK, 3)
        f.tex(x0 - 16, Y(p), str(p), "end", INK, 34, 70)
    f.line(X(-270.27), Y(0), X(0), Y(100), MUTED, 5, "12 10")
    f.line(X(0), Y(100), X(100), Y(137), INK, 5)
    for t, p in ((0, 100), (20, 107), (40, 115), (60, 122), (80, 129), (100, 137)):
        f.circle(X(t), Y(p), 8, INK, WHITE, 2)
    f.circle(X(-270.27), Y(0), 12, WHITE, COLD, 5)
    f.tex(X(-185), Y(10), r"p = 0", "middle", COLD, 38, 120)
    f.tex(X(-55), Y(27), r"\text{ekstrapolointi}", "middle", MUTED, 34, 250)
    f.tex(X(-5), Y(137), r"\text{mittaukset}", "end", INK, 34, 200)
    f.tex(x0 + 24, 40, r"p\,(\text{kPa})", "start", INK, 36, 140)
    f.tex(555, y0 + 76, r"\theta\,({}^\circ\text{C})", "middle", INK, 36, 120)
    return crop(f.svg(), 8, 10, 600, 540)


def jar():
    f = Fig("kal33-jar", 500, "Tiiviillä kannella suljettu lasipurkki kuumassa vesihauteessa.", size=40)
    f.path("M70,230 V450 H530 V230", "none", INK, 5)
    f.rect(73, 290, 454, 157, WATER_LIGHT)
    f.path("M205,140 H395 V165 Q425,185 425,220 V400 Q425,425 400,425 H200 Q175,425 175,400 V220 Q175,185 205,165 Z", GLASS, INK, 5)
    f.rect(196, 105, 208, 38, IRON, INK, 4, 8)
    for x, y, dx, dy in ((220, 230, 30, 22), (350, 220, -32, 18), (240, 340, 34, -20), (370, 350, -20, -36), (300, 285, 5, -40)):
        _particle(f, x, y, dx, dy)
    f.tex(300, 55, r"20\,{}^\circ\text{C} \to 80\,{}^\circ\text{C}", "middle", INK, 44, 380)
    f.tex(300, 476, r"\text{vesihaude}", "middle", INK, 40, 220)
    return crop(f.svg(), 55, 20, 490, 485)


def system():
    """The page's system figure without the two arrows by p: they stood in the gas, not on the piston they push."""
    spec = importlib.util.spec_from_file_location("fy33_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg, n = re.subn(r'<line x1="(262|302)" y1="176"[^>]*/>\s*<path d="M\1,158[^>]*/>', "", page.system())
    assert n == 2
    return svg


def _page():
    spec = importlib.util.spec_from_file_location("fy33_page_bg", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _no_wall(svg):
    """Without the white wall painted behind the picture (teacher B 825)."""
    svg, n = re.subn(r'<rect x="0" y="0" width="1200" height="600" fill="#ffffff"[^>]*/>', "", svg)
    assert n == 1
    return svg


def _snow(svg):
    """Snow and the foot of the sky in a light blue instead of white (teacher B 825)."""
    svg = svg.replace('stop-color="#ffffff"', 'stop-color="#cfe3f7"')
    svg, n = re.subn(r'(<path d="M0,(?:250|300) [^"]*" fill=)"#ffffff"', r'\1"#dbe9f7"', svg)
    assert n >= 1
    return svg


def scene():
    return _snow(_page().scene())


FIGURES = {"scene": scene, "system": system, "title": title, "tyre": tyre, "volume": volume, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d,
           "scales": scales, "rule": rule, "thermo": thermo, "check": check, "vessel": vessel, "extrap": extrap, "jar": jar}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("system", (0, 0, 26, 0)),):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
