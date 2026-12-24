"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: rays
pink, normals dashed grey, core light blue, cladding pale glass. Angles are measured from the normal."""
import math
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, IRON, COLD_LIGHT, HEAT_LIGHT, n

_spec = importlib.util.spec_from_file_location("fy712_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
ray, normal, arc, RAY = page.ray, page.normal, page.arc, page.RAY


def view(svg, box):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{box}"', svg, count=1)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _sin(d): return math.sin(math.radians(d))
def _cos(d): return math.cos(math.radians(d))


def title():
    f = Fig("kal-title", 600, "Valonsäde etenee valokuidun ytimessä siksakkia kokonaisheijastuen ytimen ja kuoren rajapinnasta.", size=44)
    f.defs_add('<clipPath id="kal-title-box"><rect x="0" y="0" width="600" height="600" rx="18"/></clipPath>')
    f.rect(0, 0, 600, 600, "#101a2b", None, 0, 18)
    f.add('<g clip-path="url(#kal-title-box)"><g transform="translate(300 300) rotate(-38)">')
    f.rect(-460, -150, 920, 300, IRON, INK, 3)
    f.rect(-460, -124, 920, 248, GLASS, INK, 2)
    f.rect(-460, -64, 920, 128, COLD_LIGHT, INK, 2)
    pts, x, y = [(-460, 13.5)], -385, 64
    while x < 460:
        pts.append((x, y)); x += 190; y = -y
    last = pts[-1]
    pts.append((460, last[1] + (460 - last[0]) / 190 * (-2 * last[1])))
    ray(f, pts, w=10, arrow_at=[1, 2, 3, 4])
    f.add('</g></g>')
    return view(f.svg(), "7 0 586 600")


def _water(f, ys, h, y_top=0):
    f.rect(10, ys, 580, h, WATER_LIGHT)
    f.line(10, ys, 590, ys, INK, 3)


def water30():
    f = Fig("kal-w30", 500, "Lamppu veden alla: säde osuu pintaan 30 asteen tulokulmassa ja taittuu ilmaan 41,7 asteen kulmassa normaalista poispäin.", size=36)
    ys, hx, L = 240, 280, 220
    _water(f, ys, 250)
    normal(f, hx, 30, hx, 450)
    a1 = 30; b = math.degrees(math.asin(1.33 * _sin(a1)))
    ray(f, [(hx - L * _sin(a1), ys + L * _cos(a1)), (hx, ys)], w=6, arrow_at=0)
    ray(f, [(hx, ys), (hx + L * _sin(b), ys - L * _cos(b))], w=6, arrow_at=0)
    ray(f, [(hx, ys), (hx + 110 * _sin(a1), ys + 110 * _cos(a1))], w=3, opacity=0.45)
    arc(f, hx, ys, 90, 90 + a1, 90, INK, 2.5)
    arc(f, hx, ys, 70, -90, -90 + b, INK, 2.5)
    f.tex(hx - 34, ys + 136, r"30^\circ", "middle", INK, 36, 90)
    f.tex(hx + 49, ys - 108, r"41{,}7^\circ", "middle", INK, 36, 130)
    f.tex(40, 190, r"\text{ilma}", "start", INK, 36)
    f.tex(40, 450, r"\text{vesi}", "start", INK, 36)
    return f.svg()


def water3():
    f = Fig("kal-w3", 500, "Kolme sädettä vedestä ilmaan: rajakulmaa pienemmällä tulokulmalla säde taittuu ilmaan, rajakulmassa se kulkee pitkin pintaa ja sitä suuremmalla kulmalla se heijastuu kokonaan takaisin veteen.", size=40)
    ys, lx, ly = 200, 70, 440
    _water(f, ys, 290)
    ar = math.degrees(math.asin(1 / 1.33))
    hits = [(lx + (ly - ys) * math.tan(math.radians(d)), d) for d in (30.0, ar, 62.0)]
    for hx, d in hits:
        normal(f, hx, 90, hx, 300)
    for hx, d in hits:
        ray(f, [(lx, ly), (hx, ys)], w=5, arrow_at=0)

    def one():
        hx, d = hits[0]; b = math.degrees(math.asin(1.33 * _sin(d)))
        ray(f, [(hx, ys), (hx + 150 * _sin(b), ys - 150 * _cos(b))], w=5, arrow_at=0)
        ray(f, [(hx, ys), (hx + 60 * _sin(d), ys + 60 * _cos(d))], w=3, opacity=0.45)
        f.tex(hx - 45, 50, r"\alpha < \alpha_\text{r}", "middle", INK, 40, 130)

    def two():
        hx, d = hits[1]
        ray(f, [(hx, ys - 4), (hx + 120, ys - 4)], w=5, arrow_at=0)
        ray(f, [(hx, ys), (hx + 70 * _sin(d), ys + 70 * _cos(d))], w=4, opacity=0.7)
        f.tex(hx + 5, 50, r"\alpha_\text{r}", "middle", INK, 40, 80)

    def three():
        hx, d = hits[2]; L = (580 - hx) / _sin(d)
        ray(f, [(hx, ys), (hx + L * _sin(d), ys + L * _cos(d))], w=5, arrow_at=0)
        f.tex(hx - 25, 50, r"\alpha > \alpha_\text{r}", "middle", INK, 40, 130)
    step(f, "r1", one); step(f, "r2", two); step(f, "r3", three)
    f.circle(lx, ly + 4, 18, HEAT_LIGHT, INK, 3)
    f.tex(30, 150, r"\text{ilma}", "start", INK, 40)
    f.tex(575, 450, r"\text{vesi}", "end", INK, 40)
    return f.svg()


def critical():
    f = Fig("kal-crit", 500, "Rajakulmassa vedestä tuleva säde taittuu 90 asteen kulmaan eli kulkee pitkin rajapintaa.", size=40)
    ys, hx, L = 230, 300, 250
    _water(f, ys, 260)
    normal(f, hx, 40, hx, 470)
    ar = math.degrees(math.asin(1 / 1.33))
    ray(f, [(hx - L * _sin(ar), ys + L * _cos(ar)), (hx, ys)], w=6, arrow_at=0)
    ray(f, [(hx, ys - 4), (hx + 260, ys - 4)], w=6, arrow_at=0)
    arc(f, hx, ys, 80, 90 + ar, 90, INK, 2.5)
    arc(f, hx, ys, 60, -90, 0, INK, 2.5)
    f.tex(hx - 40, ys + 118, r"\alpha_\text{r}", "middle", INK, 42, 80)
    f.tex(hx + 76, ys - 82, r"90^\circ", "middle", INK, 40, 100)
    f.tex(40, 110, r"n_2", "start", INK, 46, 80)
    f.tex(560, 440, r"n_1", "end", INK, 46, 80)
    return f.svg()


def air_water():
    f = Fig("kal-aw", 500, "Valo tulee ilmasta veteen 60 asteen tulokulmassa.", size=40)
    ys, hx, L = 250, 300, 230
    _water(f, ys, 240)
    normal(f, hx, 50, hx, 460)
    ray(f, [(hx - L * _sin(60), ys - L * _cos(60)), (hx, ys)], w=6, arrow_at=0)
    arc(f, hx, ys, 80, -90 - 60, -90, INK, 2.5)
    f.tex(hx - 64, ys - 112, r"60^\circ", "middle", INK, 42, 100)

    def after():
        b = math.degrees(math.asin(_sin(60) / 1.33))
        ray(f, [(hx, ys), (hx + 225 * _sin(b), ys + 225 * _cos(b))], w=6, arrow_at=0)
        ray(f, [(hx, ys), (hx + 150 * _sin(60), ys - 150 * _cos(60))], w=3, opacity=0.45)
        arc(f, hx, ys, 90, 90 - b, 90, INK, 2.5)
        f.tex(hx + 190, ys + 125, r"40{,}6^\circ", "middle", INK, 40, 130)
    step(f, "v", after)
    f.tex(560, 80, r"\text{ilma}", "end", INK, 40)
    f.tex(40, 450, r"\text{vesi}", "start", INK, 40)
    return f.svg()


def _ex(fid, label, solved):
    f = Fig(fid, 430, label, size=40)
    f.rect(8, 60, 584, 310, GLASS, INK, 2.5)
    y1, y2 = 180, 250
    f.rect(8, y1, 584, y2 - y1, COLD_LIGHT, INK, 2.5)
    t = math.tan(math.radians(7))                         # 83° from the wall's normal, drawn to scale
    hx = 400
    normal(f, hx, 90, hx, 340)
    x0 = hx - (y2 - y1) / t
    pts = [(max(8, x0), y2 - (max(8, x0) - x0) * t), (hx, y1)]
    ray(f, pts, w=6, arrow_at=0)
    if solved:
        ray(f, [(hx, y1), (592, y1 + (592 - hx) * t)], w=6, arrow_at=0)
    arc(f, hx, y1, 56, 90, 173, INK, 2.5)
    f.line(hx - 42, y1 + 32, 300, 310, MUTED, 2)
    f.tex(290, 334, r"\alpha = 83^\circ", "middle", INK, 40, 210)
    f.tex(24, 108, r"\text{kuori } n_2 = 1{,}46", "start", INK, 40, 380)
    f.tex(24, 404, r"\text{ydin } n_1 = 1{,}48", "start", INK, 40, 380)
    f.line(120, 378, 120, 244, MUTED, 2)
    return view(f.svg(), "0 50 600 380")


def ex_q():
    return _ex("kal-exq", "Kuidun ytimessä etenevä säde osuu ytimen ja kuoren rajapintaan 83 asteen tulokulmassa.", False)


def ex_s():
    return _ex("kal-exs", "Säde kokonaisheijastuu ytimen ja kuoren rajapinnasta ja pysyy ytimessä.", True)


def fibre():
    f = Fig("kal-fibre", 470, "Valokuidun pituusleikkaus: ydin, sen ympärillä kuori ja uloimpana suojapäällyste. Säde etenee ytimessä kokonaisheijastuen.", size=38)
    f.rect(8, 80, 584, 270, IRON, INK, 3, 8)
    f.rect(8, 108, 584, 214, GLASS, INK, 2)
    f.rect(8, 170, 584, 90, COLD_LIGHT, INK, 2)
    pts = [(8, 213.5), (70, 260), (190, 170), (310, 260), (430, 170), (550, 260), (592, 228.5)]
    ray(f, pts, w=6, arrow_at=[1, 2, 3, 4])
    f.tex(130, 36, r"\text{kuori } n_2", "middle", INK, 38, 220)
    f.line(130, 62, 130, 140, MUTED, 2)
    f.tex(470, 36, r"\text{ydin } n_1", "middle", INK, 38, 220)
    f.line(490, 62, 490, 200, MUTED, 2)
    f.tex(300, 425, r"\text{suojapäällyste}", "middle", INK, 38, 360)
    f.line(300, 340, 300, 398, MUTED, 2)
    f.tex(300, 485, r"\text{(ei mittakaavassa)}", "middle", MUTED, 34, 420)
    return view(f.svg(), "0 0 600 515")


def _panel(f, y0, label, leaks, clad):
    """As the page's _fibre_panel (30° to the axis in air, 19,75° in the core), drawn taller for the A–D cards."""
    H, W, xe, xr = 230, 76, 66, 392
    yc = y0 + 128; wt, wb = yc - W / 2, yc + W / 2
    f.rect(8, y0, 384, H, "none", RULE, 2)
    if clad:
        f.rect(xe, y0 + 1, xr - xe - 1, H - 2, "#e9e4d8")
    f.rect(xe, wt, xr - xe - 1, W, COLD_LIGHT)
    for x1_, y1_, x2_, y2_ in ((xe, wt, xr - 1, wt), (xe, wb, xr - 1, wb), (xe, wt, xe, wb)):
        f.line(x1_, y1_, x2_, y2_, INK, 3)
    f.tex(xr - 10, y0 + 30, label, "end", INK, 40, 160)
    slope = math.tan(math.asin(_sin(30) / 1.48))
    ray(f, [(xe - 50, yc - 29), (xe, yc)], w=6, arrow_at=0)
    x1 = xe + (W / 2) / slope
    pts = [(xe, yc), (x1, wb)]
    if leaks:
        a = math.radians(72.5 if clad else 80.0)              # from the wall's normal
        dy = y0 + H - wb - 8
        pts.append((min(x1 + dy * math.tan(a), 388), wb + min(dy, (388 - x1) / math.tan(a))))
    else:
        x2 = x1 + W / slope; pts.append((x2, wt))
        pts.append((xr - 2, wt + (xr - 2 - x2) * slope))
    ray(f, pts, w=6, arrow_at=[0, 1])


def _option(fid, air_leaks, clad_leaks):
    f = Fig(fid, 480, "Kuitu ilmassa (ylempi) ja kuorilasin ympäröimänä (alempi).", width=400, size=40)
    _panel(f, 6, r"\text{ilma}", air_leaks, False)
    _panel(f, 244, r"\text{kuori}", clad_leaks, True)
    return view(f.svg(), "0 -34 400 514")


def opt_air(): return _option("kal-opt-a", False, True)
def opt_clad(): return _option("kal-opt-b", True, False)
def opt_both(): return _option("kal-opt-c", False, False)
def opt_none(): return _option("kal-opt-d", True, True)


def pulse():
    f = Fig("kal-pulse", 400, "Valopulssi etenee kuidun akselin suuntaisesti matkan s nopeudella v.", size=44)
    f.rect(8, 140, 584, 130, GLASS, INK, 3, 10)
    f.rect(8, 180, 584, 50, COLD_LIGHT, INK, 2)
    f.circle(200, 205, 34, RAY + "33"); f.circle(200, 205, 18, RAY)
    f.arrow(226, 205, 380, 205, RAY, 7, 24)
    f.tex(303, 90, r"v = c : n", "middle", INK, 46, 300)
    for x in (40, 560): f.line(x, 300, x, 340, INK, 3)
    f.line(40, 320, 560, 320, INK, 3)
    f.tex(300, 366, r"s", "middle", INK, 48, 60)
    return view(f.svg(), "0 50 600 350")


def link():
    f = Fig("kal-link", 420, "Kahden rakennuksen välillä kulkee 18,0 kilometrin pituinen valokuitu, jonka ytimen taitekerroin on 1,48.", size=44)
    for x, h in ((20, 180), (460, 220)):
        f.rect(x, 300 - h, 120, h, HEAT_LIGHT, INK, 3)
        for j in range(3):
            for i in range(2): f.rect(x + 20 + 52 * i, 300 - h + 20 + 48 * j, 28, 26, WHITE, INK, 2)
    f.line(140, 270, 460, 270, IRON, 14)
    f.line(140, 270, 460, 270, RAY, 4)
    f.line(8, 300, 592, 300, INK, 3)
    for x in (140, 460): f.line(x, 325, x, 355, INK, 3)
    f.line(140, 340, 460, 340, INK, 3)
    f.tex(300, 388, r"s = 18{,}0\,\text{km}", "middle", INK, 46, 300)
    f.tex(300, 150, r"n = 1{,}48", "middle", INK, 46, 280)
    return view(f.svg(), "0 70 600 350")


def diamond():
    f = Fig("kal-diamond", 390, "Sama pystysäde timantissa ja lasikivessä: timantissa se kokonaisheijastuu takaisin ylös, lasissa se taittuu ulos alapuolelta.", size=36)
    tex = f.tex
    f.tex = lambda *a, **k: None                          # the page's own small labels are replaced below
    page._gem(f, 150, 2.42, "")
    page._gem(f, 450, 1.50, "")
    f.tex = tex
    f.line(300, 20, 300, 370, RULE, 2, "6 5")
    for cx, name, ar in ((150, "timantti", "24{,}4"), (450, "lasi", "41{,}8")):
        f.tex(cx, 300, r"\text{%s}" % name, "middle", INK, 36, 240)
        f.tex(cx, 350, r"\alpha_\text{r} = %s^\circ" % ar, "middle", INK, 36, 260)
    return view(f.svg(), "0 0 600 380")


FIGURES = {"title": title, "water30": water30, "water3": water3, "critical": critical, "air-water": air_water, "ex-q": ex_q,
           "ex-s": ex_s, "fibre": fibre, "opt-air": opt_air, "opt-clad": opt_clad, "opt-both": opt_both,
           "opt-none": opt_none, "pulse": pulse, "link": link, "diamond": diamond}
