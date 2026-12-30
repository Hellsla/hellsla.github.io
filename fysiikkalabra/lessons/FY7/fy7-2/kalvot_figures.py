"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in figures.py: force red,
velocity blue, magnetic field green (dot = out of the page, cross = into it), electric field brown, ion beam violet."""
import importlib.util
import math
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, GLASS, ALUMINIUM, METAL_EDGE, HOT, HOT_LIGHT, COLD, COLD_LIGHT, GOOD, n
from fbd import FBD

FORCE, VEL, FIELD, EFIELD, BEAM = HOT, COLD, GOOD, "#8a5f22", "#7048e8"


def cross(f, x, y, a=10):
    f.line(x - a, y - a, x + a, y + a, FIELD, 3.5)
    f.line(x - a, y + a, x + a, y - a, FIELD, 3.5)


def dot(f, x, y, r=12):
    f.circle(x, y, r, "none", FIELD, 3)
    f.circle(x, y, r / 3, FIELD)


def charge(f, x, y, positive=True, r=18):
    f.circle(x, y, r, HOT_LIGHT if positive else COLD_LIGHT, INK, 2.5)
    f.line(x - r * 0.5, y, x + r * 0.5, y, INK, 3.5)
    if positive: f.line(x, y - r * 0.5, x, y + r * 0.5, INK, 3.5)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def circle():
    """The page's circle-path figure with its two text labels moved clear of the field marks."""
    spec = importlib.util.spec_from_file_location("fy72_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.circle_path()
    for name, dy in (("paperista ulos", -48), ("myötäpäivään", 40)):
        m = re.search(r'<foreignObject x="[\d.]+" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*%s)' % re.escape(figlib.TEXTS.get(name, name)), svg, re.S)
        assert m, name
        svg = svg[:m.start(1)] + f"{float(m[1]) + dy:g}" + svg[m.end(1):]
    return crop(svg, 30, -52, 570, 452)


def spectrometer():
    """The page's figure with the selector's name lifted clear of the upper plate."""
    spec = importlib.util.spec_from_file_location("fy72_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.spectrometer()
    m = re.search(r'<foreignObject x="[\d.]+" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*%s)' % re.escape(figlib.TEXTS.get("nopeusvalitsin", "nopeusvalitsin")), svg, re.S)
    assert m
    svg = svg[:m.start(1)] + f"{float(m[1]) - 6:g}" + svg[m.end(1):]
    # F_m's subscript clear of the lower plate
    m = re.search(r'<foreignObject x="[\d.]+" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*F\}_\\text\{m\})', svg, re.S)
    assert m
    return svg[:m.start(1)] + f"{float(m[1]) - 5:g}" + svg[m.end(1):]


def chamber(f, x, y, w, h):
    f.rect(x, y, w, h, GLASS, INK, 3, 10)


def title():
    f = Fig("fy72k-title", 516, "Positiivinen hiukkanen ympyräradalla magneettikentässä, joka osoittaa paperista ulos: nopeus on radan "
            "tangentin suuntainen ja magneettinen voima osoittaa kohti keskipistettä.", width=500, size=40)
    f.rect(0, 0, 500, 516, GLASS, None, 0, 16)
    cx, cy, R = 240, 278, 165
    for x, y in ((45, 55), (145, 45), (445, 55), (45, 165), (45, 380), (445, 380), (45, 478), (145, 478), (345, 478), (445, 478),
                 (165, 220), (165, 345), (290, 345), (445, 285)):
        dot(f, x, y, 11)
    px, py = cx, cy - R

    def orbit():
        f.circle(cx, cy, R, "none", INK, 3)
        f.circle(cx, cy, 6, INK)
        f.line(cx, cy, cx - R * math.cos(math.radians(20)), cy + R * math.sin(math.radians(20)), MUTED, 3, "9 7")
        f.tex(cx - 90, cy, "r", "middle", INK, 44)
    def v():
        f.arrow(px, py, px + 160, py, VEL, 8, 28)
        f.tex(px + 140, py - 40, r"\overline{v}", "middle", VEL, 46)
    def F():
        f.arrow(px, py, px, py + 115, FORCE, 8, 28)
        f.tex(px + 20, py + 100, r"\overline{F}_\text{m}", "start", FORCE, 46)
    step(f, "v", v); step(f, "F", lambda: (orbit(), F()))
    charge(f, px, py, True, 22)
    return f.svg()


def _option(fid, label, path, arrow):
    f = Fig(fid, 330, label, width=360, size=34)
    nums = [float(v) for v in re.findall(r"[\d.]+", path)]
    if "A" in path:                                    # sample the arc (quarter circle) and keep the crosses clear of it
        up = nums[-1] < 185
        track = [(110 + 130 * math.sin(math.radians(t)), 185 + (-1 if up else 1) * 130 * (1 - math.cos(math.radians(t)))) for t in range(0, 91, 3)]
    elif "L" in path:
        track = list(zip(nums[0::2], nums[1::2]))
    else:
        track = [(x, 185) for x in range(110, 346, 8)]
    track.append((arrow[2], arrow[3]))
    for x in (70, 150, 230, 310):
        for y in (45, 125, 245, 305):
            if min(math.hypot(x - a, y - b) for a, b in track) > 28: cross(f, x, y, 9)
    f.path("M14,185 H110", stroke=INK, w=5, extra='stroke-dasharray="10 8"')
    f.path(path, stroke=INK, w=5)
    f.arrow(*arrow, INK, 5, 22)
    charge(f, 60, 185, True, 20)
    return f.svg()


_O = "Hiukkanen tulee vasemmalta magneettikenttään, joka osoittaa paperiin sisään. "


def opt_straight():
    return _option("fy72k-optA", _O + "Rata jatkuu suorana.", "M110,185 H300", (290, 185, 345, 185))


def opt_down():
    return _option("fy72k-optB", _O + "Rata kaartuu ympyränkaarena alaspäin.", "M110,185 A130,130 0 0 1 240,315", (239, 290, 240, 326))


def opt_up():
    return _option("fy72k-optC", _O + "Rata kaartuu ympyränkaarena ylöspäin.", "M110,185 A130,130 0 0 0 240,55", (239, 80, 240, 22))


def opt_spiral():
    pts, x, y = [(110.0, 185.0)], 110.0, 185.0
    n_steps, turn = 60, math.radians(100)              # heading 0 -> 100 degrees, radius of curvature R0 + k*heading growing all the way
    dth = turn / n_steps
    for i in range(n_steps):
        th = (i + 0.5) * dth
        R = 60 + 75 * th
        x += R * math.cos(th) * dth
        y -= R * math.sin(th) * dth
        pts.append((x, y))
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    (x1, y1), (x2, y2) = pts[-4], pts[-1]
    return _option("fy72k-optD", _O + "Rata kaartuu ylöspäin yhä loivemmin avautuvana kierteenä.", d, (x1, y1, x2 + (x2 - x1) * 1.2, y2 + (y2 - y1) * 1.2))


def angle():
    f = Fig("fy72k-angle", 440, "Magneettikentän kenttäviivat osoittavat oikealle. Positiivisen hiukkasen nopeus on kulmassa alfa "
            "kenttää vastaan, ja magneettinen voima osoittaa paperiin sisään.", width=520, size=42)
    for y in (70, 190, 390):
        f.arrow(20, y, 450, y, FIELD, 4, 20)
    f.tex(466, 70, r"\overline{B}", "start", FIELD, 46, 60)
    px, py = 120, 300
    a = math.radians(40)
    f.line(px, py, px + 250, py, MUTED, 3, "9 7")
    f.arrow(px, py, px + 260 * math.cos(a), py - 260 * math.sin(a), VEL, 8, 28)
    f.tex(px + 260 * math.cos(a) + 18, py - 260 * math.sin(a) - 4, r"\overline{v}", "start", VEL, 46, 60)
    f.path(f"M{px + 100},{py} A100,100 0 0 0 {n(px + 100 * math.cos(a))},{n(py - 100 * math.sin(a))}", stroke=INK, w=3)
    f.tex(px + 128, py - 40, r"\alpha", "middle", INK, 46, 60)
    f.circle(px, py, 38, "#f3b1a8", INK, 3)  # the charge the force acts on
    f.circle(px, py, 26, WHITE, FORCE, 5)
    f.line(px - 17, py - 17, px + 17, py + 17, FORCE, 5)
    f.line(px - 17, py + 17, px + 17, py - 17, FORCE, 5)
    f.tex(px - 36, py + 46, r"\overline{F}_\text{m}", "middle", FORCE, 46, 90)
    return f.svg()


def e_fbd():
    f = Fig("fy72k-efbd", 330, "Voimakuvio: radan ylimmässä kohdassa elektroniin vaikuttaa magneettinen voima alaspäin kohti keskipistettä.", width=500, size=40)
    d = FBD(f, 1.0, body=(250, 125, 170, 80), a_dir=(0, -1))
    d.force("F_m", (0, -130), (250, 165), "other", tex=r"\overline{F}_\text{m}", lab=(46, -18))
    d.draw()
    f.circle(250, 165, 26, "#d0e6fb", INK, 3)              # the electron: a small ball with its sign, not a box
    f.line(237, 165, 263, 165, INK, 4)
    svg, n = re.subn(r'<rect [^>]*width="170"[^>]*/>', "", f.svg())
    assert n == 1
    return crop(svg, 110, 60, 280, 260)


def _deut_base(fid, label):
    f = Fig(fid, 420, label, width=500, size=40)
    chamber(f, 40, 20, 440, 380)
    for x in (110, 200, 290, 380):
        for y in (70, 160, 255, 355):
            if (x, y) in ((110, 355), (200, 355), (290, 355), (380, 355)): continue
            cross(f, x, y)
    return f


def deut():
    f = _deut_base("fy72k-deut", "Deuteroni tulee vasemmalta vaakasuoraan oikealle magneettikenttään, joka osoittaa paperiin sisään.")
    f.line(6, 300, 90, 300, INK, 3, "10 8")
    f.arrow(110, 300, 300, 300, VEL, 8, 28)
    charge(f, 105, 300, True, 22)
    f.tex(322, 300, r"\overline{v}", "start", VEL, 46, 60)
    f.tex(175, 355, r"\text{deuteroni}", "middle", INK, 36, 200)
    f.tex(380, 355, r"\overline{B}\ \text{sisään}", "middle", FIELD, 36, 160)
    return f.svg()


def deut_r():
    f = Fig("fy72k-deutr", 420, "Deuteronin rata kaartuu ylöspäin ympyränkaarena, ja magneettinen voima osoittaa kohti kaaren keskipistettä.", width=500, size=40)
    chamber(f, 40, 20, 440, 380)
    for x, y in ((100, 70), (200, 70), (300, 70), (420, 70), (100, 165), (420, 165), (100, 260), (200, 355), (300, 355), (420, 355)):
        cross(f, x, y)
    R = 215
    x0, y0 = 90, 335
    cx, cy = x0, y0 - R
    a = math.radians(55)
    px, py = cx + R * math.sin(a), cy + R * math.cos(a)
    f.line(6, y0, x0, y0, INK, 3, "10 8")
    f.path(f"M{x0},{y0} A{R},{R} 0 0 0 {cx + R},{cy}", stroke=INK, w=4)
    f.line(cx, cy, cx + R * math.sin(math.radians(20)), cy + R * math.cos(math.radians(20)), MUTED, 3, "9 7")
    f.circle(cx, cy, 6, INK)
    f.tex(cx + 62, cy + 100, "r", "middle", INK, 46, 50)
    f.arrow(px, py, px + 130 * math.cos(a), py - 130 * math.sin(a), VEL, 8, 28)
    f.arrow(px, py, px + 110 * (cx - px) / R, py + 110 * (cy - py) / R, FORCE, 8, 28)
    f.tex(px + 130 * math.cos(a) + 16, py - 130 * math.sin(a) + 6, r"\overline{v}", "start", VEL, 46, 55)
    f.tex(px - 58, py - 100, r"\overline{F}_\text{m}", "middle", FORCE, 46, 80)
    charge(f, px, py, True, 20)
    return f.svg()


def pe():
    f = Fig("fy72k-pe", 520, "Kaksi paneelia: protoni ja elektroni tulevat samalla vauhdilla vasemmalta kenttään, joka osoittaa paperiin "
            "sisään. Protonin rata kaartuu loivasti ylöspäin ja elektronin jyrkästi alaspäin. Kuva ei ole mittakaavassa.", width=520, size=38)
    for y0 in (0, 265):
        chamber(f, 4, y0 + 4, 512, 248)
        for x in (70, 160, 390, 470):
            for y in (50, 205):
                if (x == 70 and y0 == 0 and y == 205) or (x == 160 and y0 == 265): continue
                cross(f, x, y0 + y, 9)
    f.tex(265, 40, r"\text{protoni}", "middle", INK, 38, 170)
    f.tex(265, 305, r"\text{elektroni}", "middle", INK, 38, 190)
    for y, pos in ((180, True), (365, False)):
        f.arrow(60, y, 180, y, VEL, 6, 22)
        charge(f, 60, y, pos, 20)
    def proton():
        f.path("M180,180 A170,170 0 0 0 330,90", stroke=INK, w=4, extra='stroke-dasharray="11 8"')
    def electron():
        f.path("M180,365 A45,45 0 1 1 135,410", stroke=INK, w=4, extra='stroke-dasharray="11 8"')
        f.tex(500, 385, r"\text{ei mittakaavassa}", "end", MUTED, 32, 280)
    step(f, "r", proton); step(f, "r", electron)
    return f.svg()


def selector():
    f = Fig("fy72k-sel", 420, "Nopeusvalitsin: alalevy on positiivinen ja ylälevy negatiivinen, joten sähkökenttä osoittaa ylöspäin. "
            "Magneettikenttä osoittaa paperista ulos. Positiivinen ioni liikkuu levyjen välissä oikealle.", width=520, size=40)
    f.rect(40, 40, 440, 26, ALUMINIUM, INK, 3, 4)
    f.rect(40, 354, 440, 26, ALUMINIUM, INK, 3, 4)
    f.tex(501, 53, "-", "middle", INK, 46, 30)
    f.tex(501, 367, "+", "middle", INK, 46, 30)
    for x in (80, 440):
        f.arrow(x, 345, x, 80, EFIELD, 5, 24)
    f.tex(105, 110, r"\overline{E}", "start", EFIELD, 46, 60)
    for x in (200, 285, 370):
        for y in (120, 295):
            dot(f, x, y, 14)
    f.tex(408, 268, r"\overline{B}", "middle", FIELD, 46, 50)
    f.line(8, 210, 512, 210, BEAM, 4, "14 10")
    f.arrow(190, 210, 340, 210, VEL, 8, 28)
    charge(f, 190, 210, True, 22)
    f.tex(355, 180, r"\overline{v}", "start", VEL, 46, 60)
    return f.svg()


def selector_fbd():
    f = Fig("fy72k-selfbd", 390, "Voimakuvio: ioniin vaikuttavat yhtä suuret ja vastakkaiset voimat, sähköinen ylöspäin ja magneettinen alaspäin.", width=440, size=42)
    d = FBD(f, 1.0, body=(220, 195, 130, 80), a_dir=(0, 0))
    d.force("F_s", (0, 130), (220, 155), "electric", tex=r"\overline{F}_\text{s}", lab=(46, 16))
    d.force("F_m", (0, -130), (220, 235), "other", tex=r"\overline{F}_\text{m}", lab=(46, -16))
    d.draw()
    return f.svg()


def _ms_base(fid, label):
    f = Fig(fid, 460, label, width=500, size=40)
    chamber(f, 150, 20, 330, 420)
    for x in (210, 420):
        for y in (150, 240, 330, 415):
            dot(f, x, y, 11)
    dot(f, 320, 415, 11)
    f.line(10, 60, 150, 60, BEAM, 5)
    f.arrow(10, 60, 62, 60, BEAM, 5, 22)
    f.rect(136, 90, 14, 340, INK)
    f.tex(125, 420, r"\text{ilmaisin}", "end", INK, 28 if figlib.TEXTS else 34, 125)
    return f


def carbon():
    f = _ms_base("fy72k-ms", "Ionit tulevat nopeusvalitsimesta raon kautta magneettikenttään, kulkevat puoliympyrän ja osuvat ilmaisimeen "
                 "raon alapuolelle. Kenttä osoittaa paperista ulos.")
    f.path("M150,60 A150,150 0 0 1 150,360", stroke=BEAM, w=5)
    f.circle(143, 360, 11, "#ffc078", INK, 2.5)
    f.line(92, 60, 92, 360, INK, 3)
    for y in (60, 360): f.line(78, y, 106, y, INK, 3)
    f.tex(78, 210, "d", "end", INK, 46, 50)
    f.tex(320, 55, r"\overline{B}_2\ \text{ulos}", "middle", FIELD, 38, 160)
    return f.svg()


FIGURES = {"title": title, "opt-straight": opt_straight, "opt-down": opt_down, "opt-up": opt_up, "opt-spiral": opt_spiral,
           "angle": angle, "e-fbd": e_fbd, "deut": deut, "deut-r": deut_r, "pe": pe, "selector": selector,
           "selector-fbd": selector_fbd, "carbon": carbon, "circle": circle, "spectrometer": spectrometer}


def circle_into():
    f = Fig("fy72k-into", 360, "Kaavakuva: positiivinen hiukkanen kiertää ympyrärataa vastapäivään magneettikentässä, joka osoittaa paperiin sisään.")
    cx, cy, R = 300, 180, 120
    pts = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a)), math.radians(a)) for a in (90, 180, 270, 0)]
    for i in range(-3, 4):
        for j in range(-2, 3):
            x, y = cx + 76 * i, cy + 66 * j
            if abs(math.hypot(x - cx, y - cy) - R) < 26 or (i == 0 and j == 0) or x < 40 or x > 560: continue
            if any(math.hypot(x - px, y - py) < 62 for px, py, _ in pts) or (x > 380 and y < 60) or (x < 240 and y < 62 and x > 180): continue
            cross(f, x, y, 6)
    f.circle(cx, cy, R, "none", INK, 2.5)
    f.line(cx, cy, cx + R * math.cos(math.radians(225)), cy - R * math.sin(math.radians(225)), MUTED, 2, "7 5")
    f.circle(cx, cy, 4, INK)
    f.tex(cx - 52, cy + 22, "r", "middle")
    for x, y, a in pts:
        f.arrow(x, y, x - 62 * math.sin(a), y - 62 * math.cos(a), "#1971c2", 3.5, 15)
        f.arrow(x, y, x + (cx - x) * 0.46, y + (cy - y) * 0.46, "#c92a2a", 3.5, 15)
        charge(f, x, y, True, 11)
    x, y, _ = pts[0]
    f.tex(x - 70, y - 4, r"\overline{v}", "end", "#1971c2")
    f.tex(x + 14, y + 44, r"\overline{F}_\text{m}", "start", "#c92a2a")
    f.tex(584, 24, r"\overline{B}\ \text{paperiin}", "end", "#2b8a3e", w=260)
    f.tex(584, 336, r"\text{vastapäivään}", "end", w=170)
    return f.svg()


FIGURES["circle-into"] = circle_into
