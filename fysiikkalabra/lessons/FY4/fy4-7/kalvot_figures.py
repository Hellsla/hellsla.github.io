"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the chapter's figures:
velocity blue, kinetic energy orange, potential energy green, mechanical energy ink."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import (Fig, INK, MUTED, WHITE, SAND, SAND_DARK, SAND_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COLD, COLD_LIGHT,
                    HEAT, HOT, GOOD, n)

V, EK, EP = COLD, HEAT, GOOD


def _cart(f, cx, cy, ang=0, k=1.0, op=1.0):
    """A cart whose wheels touch the surface at (cx, cy), tilted by ang degrees (negative: up to the right)."""
    f.add(f'<g opacity="{op:g}" transform="rotate({ang:g} {n(cx)} {n(cy)})">')
    f.rect(cx - 22 * k, cy - 29 * k, 44 * k, 17 * k, "#4a7fc9", INK, 2.5, 4)
    for wx in (cx - 12 * k, cx + 12 * k):
        f.circle(wx, cy - 8 * k, 8 * k, IRON, INK, 2)
    f.add("</g>")


def _ramp(f, foot, yfl, top, ytop, end=None):
    end = top + 30 if end is None else end
    f.path(f"M{n(foot)},{n(yfl)} L{n(top)},{n(ytop)} H{n(end)} V{n(yfl)} Z", SAND, INK, 3)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal47-title", 500, "Kärry lähtee rampin juurelta nopeudella v ja pysähtyy hetkeksi korkeudelle h.", size=40)
    foot, yfl, top, ytop = 210, 430, 540, 130
    ang = math.degrees(math.atan2(yfl - ytop, top - foot))
    _ramp(f, foot, yfl, top, ytop, 560)
    f.line(20, yfl, 600, yfl, INK, 4)
    _cart(f, 80, yfl, 0, 1.8)
    f.arrow(80, yfl - 80, 230, yfl - 80, V, 9, 30)
    f.tex(150, yfl - 130, r"\overline{v}", "middle", V, 52, 80)
    t = 0.86
    _cart(f, foot + t * (top - foot), yfl - t * (yfl - ytop), -ang, 1.8)
    y = yfl - t * (yfl - ytop)
    f.line(foot + t * (top - foot) + 30, y, 595, y, MUTED, 3, "10 8")
    f.line(595, y, 595, yfl, INK, 3)
    for yy in (y, yfl): f.line(580, yy, 610, yy, INK, 3)
    f.tex(612, (y + yfl) / 2, "h", "start", INK, 52, 40)
    f.add('<rect x="480" y="92" width="1" height="1" fill="none"/>')   # the slide trims to the drawing and misses the tilted cart
    return f.svg().replace('viewBox="0 0 600 500"', 'viewBox="0 0 660 500"')


def _poster(f):
    foot, yfl, top, ytop = 250, 330, 530, 90
    _ramp(f, foot, yfl, top, ytop, 570)
    f.line(30, yfl, 580, yfl, INK, 4)
    _cart(f, 130, yfl, 0, 1.5)


def poster():
    f = Fig("kal47-poster", 360, "Kärry rampin juurella lähdössä ylös.", size=36)
    _poster(f)
    f.arrow(130, 260, 230, 260, V, 8, 26)
    f.tex(180, 225, r"\overline{v}_0", "middle", V, 44, 90)
    return f.svg()


def _opt(k, label, oid):
    f = Fig(oid, 440, f"Kärry nousee rampissa korkeudelle {label}.", size=60)
    foot, yfl, top, unit = 130, 420, 330, 38
    ytop = yfl - 9.7 * unit
    _ramp(f, foot, yfl, top, ytop, 350)
    f.line(10, yfl, 350, yfl, INK, 3)
    t = k * unit / (yfl - ytop)
    x, y = foot + t * (top - foot), yfl - k * unit
    _cart(f, x, y, -math.degrees(math.atan2(yfl - ytop, top - foot)), 1.5)
    f.line(30, y, x - 12, y, INK, 3, "9 7")
    f.line(40, y, 40, yfl, EP, 7)
    f.tex(100 if k == 9 else 56, y - 42, label, "start", INK, 60, 120)
    return f.svg().replace('viewBox="0 0 600 440"', 'viewBox="0 0 360 440"')


def opt_3(): return _opt(3, "3h", "kal47-o3")
def opt_6(): return _opt(6, "6h", "kal47-o6")
def opt_9(): return _opt(9, "9h", "kal47-o9")
def opt_1(): return _opt(1, "h", "kal47-o1")


def two_carts():
    """Two carts, masses m and 2m, start with the same speed up the same frictionless ramp and reach the same height."""
    f = Fig("kal47-two", 560, "Kaksi samanlaista ramppia: massoiltaan m ja 2m olevat kärryt lähtevät samalla nopeudella ja nousevat yhtä korkealle.", size=38)
    for yfl, k, tag in ((250, 1, "m"), (530, 2, "2m")):
        foot, top, ytop = 250, 500, yfl - 190
        ang = math.degrees(math.atan2(yfl - ytop, top - foot))
        _ramp(f, foot, yfl, top, ytop, 525)
        f.line(20, yfl, 580, yfl, INK, 4)
        _cart(f, 110, yfl, 0, 1.6)
        if k == 2: f.rect(88, yfl - 76, 44, 30, "#adb5bd", INK, 2.5, 3)
        f.tex(110, yfl - (116 if k == 2 else 80), tag, "middle", INK, 44, 90)
        f.arrow(150, yfl - 28, 230, yfl - 28, V, 8, 26)
        f.tex(190, yfl - 66, r"\overline{v}", "middle", V, 44, 60)
        t = 0.75
        x, y = foot + t * (top - foot), yfl - t * (yfl - ytop)
        f.add('<g class="f" data-f="a">')                      # the result: it comes with the text that gives it
        _cart(f, x, y, -ang, 1.6, 0.6)
        if k == 2:
            f.add(f'<g opacity="0.6" transform="rotate({-ang:g} {n(x)} {n(y)})">')
            f.rect(x - 22, y - 76, 44, 30, "#adb5bd", INK, 2.5, 3)
            f.add("</g>")
        f.line(552, y, x + 30, y, MUTED, 3, "9 7")
        f.line(552, y, 552, yfl, INK, 3)
        f.line(542, y, 562, y, INK, 3)
        f.tex(566, (y + yfl) / 2, "h", "start", INK, 46, 30)
        f.add("</g>")
    return f.svg()


def paths():
    """The chapter's figure of the three paths without its caption, which would give the answer away."""
    spec = importlib.util.spec_from_file_location("fy47_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    class Stepped(Fig):
        """The three speed arrows and their labels wait for the answer's step."""
        def _later(self, draw):
            self.add('<g class="f" data-f="a">'); draw(); self.add("</g>")

        def arrow(self, *a, **k):
            self._later(lambda: Fig.arrow(self, *a, **k))

        def tex(self, x, y, s, *a, **k):
            draw = lambda: Fig.tex(self, x, y, s, *a, **k)
            self._later(draw) if s == r"\overline{v}" else draw()

    page.Fig = Stepped
    svg = page.polut()
    cap = "sama korkeus, sama nopeus"
    cap = re.escape(figlib.TEXTS.get(cap, cap).split(",")[0])
    svg, k = re.subn(r'<foreignObject (?:(?!</foreignObject>).)*' + cap + r'(?:(?!</foreignObject>).)*</foreignObject>', "", svg, flags=re.S)
    assert k == 1
    return svg.replace('viewBox="0 0 600 350"', 'viewBox="10 60 590 260"')


def zero():
    """A book on a shelf 1,80 m and a table 0,80 m above the floor, with two zero levels (as the chapter's figure)."""
    f = Fig("kal47-zero", 520, "Kirja hyllyllä 1,80 metrin ja pöytä 0,80 metrin korkeudella. Kun nollataso on lattia, potentiaalienergia on "
            "hyllyllä 8,8 joulea, pöydällä 3,9 joulea ja lattialla 0 joulea. Kun nollataso on pöydän pinta, arvot ovat 4,9, 0 ja miinus 3,9 joulea.", size=34)
    yfl, k = 420, 195
    Y = lambda h: yfl - k * h
    f.line(10, yfl, 590, yfl, INK, 4)
    f.rect(14, Y(1.80), 130, 10, SAND_DARK, INK, 2)
    f.rect(52, Y(1.80) - 40, 52, 40, COLD, INK, 3, 3)
    f.rect(40, Y(0.80), 110, 12, SAND_DARK, INK, 2)
    f.rect(50, Y(0.80) + 12, 9, yfl - Y(0.80) - 12, SAND, INK, 1.5); f.rect(131, Y(0.80) + 12, 9, yfl - Y(0.80) - 12, SAND, INK, 1.5)
    f.tex(79, Y(1.80) + 40, r"1{,}80\,\text{m}", "middle", MUTED, 32, 140)
    f.tex(95, Y(0.80) - 30, r"0{,}80\,\text{m}", "middle", MUTED, 32, 140)
    for h in (1.80, 0.80): f.line(172, Y(h), 560, Y(h), MUTED, 2, "8 7")
    for xs, zh, vals, name in ((260, 0.0, ("8{,}8", "3{,}9", "0"), "lattia"), (440, 0.80, ("4{,}9", "0", "-3{,}9"), "pöytä")):
        f.add('<g class="f" data-f="a">')                      # the scales and values wait: the class is asked first
        f.line(xs, Y(1.80) - 8, xs, yfl, INK, 3)
        f.line(xs - 24, Y(zh), xs + 24, Y(zh), EP, 7)
        for h, v in zip((1.80, 0.80, 0.0), vals):
            f.circle(xs, Y(h), 9, EP, WHITE, 2)
            f.tex(xs + 16, Y(h) - 26, v + r"\,\text{J}", "start", EP, 36, 130)
        f.tex(xs, yfl + 34, r"\text{nollataso:}", "middle", INK, 34, 180)
        f.tex(xs, yfl + 74, r"\text{%s}" % name, "middle", INK, 34, 180)
        f.add("</g>")
    return f.svg()


def energy():
    f = Fig("kal47-energy", 560, "Kärry kitkattomassa rampissa kolmessa kohdassa. Pylväät: liike-energia pienenee ja "
            "potentiaalienergia kasvaa, ja niiden summa pysyy samana.", size=34)
    foot, yfl, top, ytop = 100, 230, 500, 40
    ang = math.degrees(math.atan2(yfl - ytop, top - foot))
    _ramp(f, foot, yfl, top, ytop, 570)
    f.line(20, yfl, 580, yfl, INK, 3)
    xs = (90, 300, 500)
    _cart(f, 70, yfl, 0, 1.2)
    _cart(f, 300, yfl - 95, -ang, 1.2)
    _cart(f, 532, ytop, 0, 1.2)
    f.arrow(65, yfl - 52, 155, yfl - 52, V, 6, 20)
    s = math.radians(ang)
    px, py = 300 - 30 * math.sin(s), yfl - 95 - 44 * math.cos(s)
    f.arrow(px, py, px + 63.6 * math.cos(s), py - 63.6 * math.sin(s), V, 6, 20)
    base, H = 500, 190
    for x, ek in zip(xs, (1.0, 0.5, 0.0)):
        hp, hk = H * (1 - ek), H * ek
        if hk: f.rect(x - 34, base - hk, 68, hk, EK, INK, 2)
        if hp: f.rect(x - 34, base - H, 68, hp, EP, INK, 2)
    f.line(30, base, 570, base, INK, 3)
    f.line(30, base - H, 570, base - H, INK, 2.5, "9 7")
    f.tex(195, base - 90, r"E_\text{k}", "middle", EK, 40, 100)
    f.tex(405, base - 90, r"E_\text{p}", "middle", EP, 40, 100)
    step(f, "summa", lambda: f.tex(300, base + 32, r"E_\text{k} + E_\text{p}\ \text{pysyy samana}", "middle", INK, 34, 500))
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 -20 600 580"', f.svg(), count=1)


def height():
    f = Fig("kal47-height", 460, "Kappale, jonka massa on m, liikkuu nopeudella v korkeudella h nollatason yläpuolella.", size=38)
    y0 = 390
    f.line(30, y0, 570, y0, INK, 4)
    for x in range(40, 560, 26): f.line(x, y0, x - 14, y0 + 16, MUTED, 2)
    f.tex(430, y0 + 46, r"\text{nollataso}", "middle", INK, 38, 220)
    f.rect(190, 90, 100, 76, "#4a7fc9", INK, 3, 8)
    f.circle(240, 128, 6, INK)
    f.tex(240, 56, "m", "middle", INK, 44, 60)
    f.arrow(305, 128, 470, 128, V, 8, 28)
    f.tex(400, 90, r"\overline{v}", "middle", V, 46, 60)
    f.line(140, 128, 232, 128, MUTED, 2.5, "9 7")
    f.line(140, 128, 140, y0, INK, 3)
    f.line(124, 128, 156, 128, INK, 3)
    f.tex(112, 260, "h", "end", INK, 46, 50)
    return f.svg()


def _car(f, x, y):
    f.path(f"M{x},{y - 20} v-26 h22 l22,-28 h52 l24,28 h24 v26 Z", "#c92a2a", INK, 3)
    f.path(f"M{x + 48},{y - 68} h22 v20 h-38 Z", COLD_LIGHT, INK, 2)
    f.path(f"M{x + 78},{y - 68} h14 l16,20 h-30 Z", COLD_LIGHT, INK, 2)
    for wx in (x + 30, x + 114):
        f.circle(wx, y - 18, 18, IRON, INK, 3)


def cars():
    f = Fig("kal47-cars", 460, "Sama auto nopeudella 50 kilometriä tunnissa ja 70 kilometriä tunnissa. Nopeusnuolet ovat mittakaavassa.", size=38)
    for y, v, tag in ((190, 50, r"50\,\text{km/h}"), (420, 70, r"70\,\text{km/h}")):
        f.line(20, y, 580, y, INK, 4)
        _car(f, 40, y)
        f.arrow(200, y - 46, 200 + v * 4.6, y - 46, V, 9, 30)
        f.tex(200 + v * 2.3, y - 98, tag, "middle", V, 42, 240)
    return f.svg()


def car_bars():
    f = Fig("kal47-carbars", 420, "Auton liike-energia pylväinä: 70 kilometriä tunnissa pylväs on noin kaksi kertaa niin korkea kuin 50 kilometriä tunnissa.", size=38)
    base, H = 330, 140
    for x, k, tag in ((180, 1.0, r"50\,\text{km/h}"), (420, 1.96, r"70\,\text{km/h}")):
        f.rect(x - 55, base - H * k, 110, H * k, EK, INK, 3)
        f.tex(x, base + 40, tag, "middle", INK, 38, 230)
    f.line(60, base, 540, base, INK, 4)
    f.line(125, base - H, 480, base - H, INK, 2.5, "9 7")
    f.tex(90, base - H, r"E_\text{k}", "middle", EK, 46, 90)
    return f.svg()


def spring():
    f = Fig("kal47-spring", 420, "Puristettu jousi työntää kärryn liikkeelle: jousen potentiaalienergia muuttuu kärryn liike-energiaksi.", size=38)
    for y in (170, 370):
        f.line(30, y, 570, y, INK, 4)
        f.rect(30, y - 100, 24, 100, IRON, INK, 2)
    def coil(x1, x2, y):
        pts = [(x1, y - 28)] + [(x1 + (x2 - x1) * (i + 0.5) / 10, y - 28 + (-22 if i % 2 else 22)) for i in range(10)] + [(x2, y - 28)]
        f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", INK, 4)
    coil(54, 154, 170); _cart(f, 188, 170, 0, 1.6)
    coil(54, 254, 370); _cart(f, 330, 370, 0, 1.6)
    f.arrow(375, 340, 540, 340, V, 9, 30)
    f.tex(450, 296, r"\overline{v}", "middle", V, 46, 60)
    f.tex(400, 110, r"\text{puristettu jousi}", "middle", INK, 36, 320)
    return f.svg()


def friction():
    f = Fig("kal47-friction", 420, "Laatikko liukuu lattialla, hidastuu ja pysähtyy. Nopeusnuolet lyhenevät.", size=38)
    y = 260
    f.rect(30, y, 540, 26, SAND_LIGHT)
    f.line(30, y, 570, y, INK, 4)
    for x in range(40, 560, 20): f.line(x, y + 4, x - 10, y + 18, SAND_DARK, 2)
    for x, L, op in ((50, 120, 0.4), (250, 84, 0.65), (440, 0, 1.0)):
        f.add(f'<g opacity="{op:g}">'); f.rect(x, y - 70, 80, 70, "#4a7fc9", INK, 3, 6); f.add("</g>")
        if L: f.arrow(x + 40, y - 100, x + 40 + L, y - 100, V, 8, 24)
    f.tex(130, y - 146, r"\overline{v}", "middle", V, 46, 60)
    f.tex(480, y - 112, "v = 0", "middle", V, 42, 150)
    f.tex(300, y + 74, r"\text{sisäenergia kasvaa}", "middle", INK, 38, 460)
    return f.svg()


def rider():
    """The worked example: a snowboarder on a slope, 25 m above its foot, at 12 m/s (no results drawn)."""
    f = Fig("kal47-rider", 480, "Lumilautailija rinteessä 25 metriä rinteen alapään yläpuolella nopeudella 12 metriä sekunnissa.", size=36)
    f.path("M30,60 L450,380 H580 V420 H30 Z", "#eef5f9", INK, 3)
    ang = math.degrees(math.atan2(320, 420))
    x, y = 180, 60 + 320 * 150 / 420
    f.add(f'<g transform="rotate({ang:g} {x} {n(y)})">')
    f.rect(x - 48, y - 10, 96, 9, HOT, INK, 2, 4)
    f.path(f"M{x - 16},{n(y - 10)} l6,-34 h20 l6,34", "none", INK, 8)
    f.rect(x - 14, y - 84, 28, 42, IRON, INK, 2, 8)
    f.circle(x, y - 98, 15, SAND_DARK, INK, 2)
    f.add("</g>")
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    sx, sy = x + 75, y - 5
    f.arrow(sx, sy, sx + 130 * ux, sy + 130 * uy, V, 8, 26)
    f.tex(sx + 130 * ux - 20, sy + 130 * uy - 60, r"12\,\text{m/s}", "start", V, 38, 200)
    f.line(30, 380, 580, 380, MUTED, 2.5, "9 7")
    f.line(120, y, x - 10, y, MUTED, 2.5, "9 7")
    f.line(120, y, 120, 380, INK, 3)
    f.line(104, y, 136, y, INK, 3); f.line(104, 380, 136, 380, INK, 3)
    f.tex(136, 300, r"25\,\text{m}", "start", INK, 38, 160)
    f.tex(522, 344, r"\text{nollataso}", "middle", INK, 36, 180)
    return f.svg()


FIGURES = {"title": title, "poster": poster, "opt-3": opt_3, "opt-6": opt_6, "opt-9": opt_9, "opt-1": opt_1, "energy": energy,
           "height": height, "two-carts": two_carts, "paths": paths, "zero": zero, "cars": cars, "car-bars": car_bars, "spring": spring, "friction": friction, "rider": rider}
