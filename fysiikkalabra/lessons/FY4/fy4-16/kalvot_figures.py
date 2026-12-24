"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The drawing helpers (lift car,
person, canopy, sled) are the page's own (figures.py); forces are FBDs (scripts/fbd.py) with lengths to scale."""
import math
import pathlib
import re
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE_EDGE, COLD, COLD_LIGHT, GOOD, n
from fbd import FBD, VELOCITY

_spec = importlib.util.spec_from_file_location("fy416_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
g = 9.81


def _snow(f, d, gid):
    f.path(d, page.grad(f, gid, WHITE, COLD_LIGHT), ICE_EDGE, 2.5)


def title():
    f = Fig("kal-title", 500, "Kolme tilannetta: ihminen hississä, laskuvarjohyppääjä varjon varassa ja pulkka rinteessä.", size=30)
    floor = page.cabin(f, 20, 30, 190, 240)
    page.person(f, 115, floor, 170)
    page.canopy(f, 365, 205, 1.4, 150, "kt-c")
    page.skydiver_hang(f, 365, 205, 1.4)
    _snow(f, "M20,480 L470,316 V480 Z", "kt-s")
    a = math.degrees(math.atan(164 / 450))
    page.sled(f, 290, 480 - 270 * 164 / 450, a, 1.5, "kt-p")
    return page_crop(f.svg(), 8, 8, 474, 484)


def page_crop(svg, x, y, w, h):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


# the two-sided hill: height 120, both stops h/mu = 270 from the summit (mu = 4/9), slopes 52° and 30° (tan > mu)
SX, SY, H, D = 300, 90, 120, 270
YB = SY + H
XL, XR = SX - H / math.tan(math.radians(52)), SX + H / math.tan(math.radians(30))


def _hill(f, gid):
    _snow(f, f"M8,{YB} H{n(XL)} L{SX},{SY} L{n(XR)},{YB} H592 V{YB + 24} H8 Z", gid)
    for deg, side, x, face, coat, sid in ((52, -1, SX, True, COLD, gid + "a"), (-30, 1, SX, False, GOOD, gid + "b")):
        y = SY + 22                                   # both sleds at the same height, just below the summit
        x += side * 22 / math.tan(math.radians(abs(deg)))
        page.sled(f, x, y, deg, 0.62, sid, coat=coat, face_left=face)


def hill():
    """The question: the two sleds at the top; the flags at the stops come with the answer."""
    f = Fig("kal-hill", 280, "Pulkkamäki, jonka vasen rinne on jyrkkä ja oikea loiva. Kumpaakin rinnettä on lähdössä pulkka mäen huipulta.", size=30)
    _hill(f, "kh")
    f.tex(XL - 42, 130, r"\text{jyrkkä}", "middle", INK, 30)
    f.tex(XR - 20, 120, r"\text{loiva}", "middle", INK, 30)
    f.add('<g class="f" data-f="p">')
    page.flag(f, SX - D, YB); page.flag(f, SX + D, YB)
    f.add("</g>")
    return page_crop(f.svg(), 0, 4, 600, 244)


def stops():
    """Both sleds stop h/mu from the summit, measured horizontally (drawn to scale: mu = h / 270)."""
    f = Fig("kal-stops", 360, "Pulkkamäki: jyrkältä ja loivalta rinteeltä laskeneet pulkat pysähtyvät lipuille, jotka ovat vaakasuunnassa yhtä "
            "kaukana huipusta, etäisyydellä h jaettuna myyllä.", size=30)
    _hill(f, "ks")
    for x, face, coat, sid in ((SX - D + 34, True, COLD, "ks1"), (SX + D - 34, False, GOOD, "ks2")):
        page.flag(f, x + (-34 if face else 34), YB)
        page.sled(f, x, YB, 0, 0.62, sid, coat=coat, face_left=face)
    f.line(SX, SY, SX, YB, MUTED, 2, "6 5")
    f.tex(SX + 20, YB - 22, "h", "middle", INK, 30)
    y = YB + 62
    for x in (SX - D, SX, SX + D):
        f.line(x, y - 12, x, y + 12, INK, 2.5); f.line(x, YB + 24, x, y - 12, MUTED, 1.5, "4 5")
    f.line(SX - D, y, SX + D, y, INK, 2.5)
    f.add('<g class="f" data-f="r">')                    # the result: only with its formula
    for x in (SX - D / 2, SX + D / 2): f.tex(x, y + 34, r"h/\mu", "middle", INK, 32, 140)
    f.add("</g>")
    return page_crop(f.svg(), 0, 4, 600, 346)


def _cab(f, x=30, y=70, w=190, h=280):
    floor = page.cabin(f, x, y, w, h)
    page.person(f, x + w / 2 - 10, floor, 180)


def lift():
    f = Fig("kal-lift", 400, "Ihminen seisoo vaa'alla hississä, joka liikkuu ylöspäin tasaisella nopeudella.", size=30)
    floor = page.cabin(f, 90, 40, 220, 330)
    f.rect(155, floor - 14, 90, 14, "#dde1e6", INK, 2.5, 4)
    page.person(f, 200, floor - 14, 210)
    page.vline(f, 370, 260, 370, 130, sym=r"\overline{v}", lab=(34, 0))
    return page_crop(f.svg(), 66, 18, 372, 372)


def _person_fbd(f, cx, cy, m, a, scale, w=80, h=130, lab=True):
    G, N = m * g, m * (g + a)
    d = FBD(f, scale, body=(cx, cy, w, h), m=m, a=(0, a))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(28, -6))
    d.force("N", (0, N), (cx - 22, cy + h / 2), "normal", surface=0, lab=(-30, 4))
    d.draw()
    return d


def lift_fbd():
    """60,0 kg, a = 1,0 m/s² up."""
    f = Fig("kal-liftf", 420, "Voimakuvio: paino G alas ja tukivoima N ylös, painoa pidempänä. Kiihtyvyys ylös on piirretty erikseen.", size=34)
    d = _person_fbd(f, 190, 230, 60.0, 1.0, 0.3)
    d.motion(r"\overline{a}", (0, 1), (320, 250), 80, lab=(34, 10))
    return page_crop(f.svg(), 80, 42, 310, 370)


def lift_three():
    """60 kg, a = 0, +2 and −2 m/s²: N = G, N > G, N < G, to one scale."""
    f = Fig("kal-lift3", 400, "Kolme voimakuviota samassa mittakaavassa: kiihtyvyys nolla, tukivoima yhtä suuri kuin paino; kiihtyvyys ylös, "
            "tukivoima painoa suurempi; kiihtyvyys alas, tukivoima painoa pienempi.", size=30)
    for x, a, head, rel in ((100, 0.0, r"a = 0", r"N = G"), (300, 2.0, r"a\ \text{ylös}", r"N > G"), (500, -2.0, r"a\ \text{alas}", r"N < G")):
        f.tex(x, 26, head, "middle", INK, 30, 180)
        d = _person_fbd(f, x, 218, 60.0, a, 0.2, 56, 74)
        if a: d.motion(r"\overline{a}", (0, 1 if a > 0 else -1), (x + 60, 155 if a > 0 else 105), 50, lab=(22, 0) if a > 0 else (22, -12))
        f.tex(x, 378, rel, "middle", INK, 30, 180)
    f.line(200, 10, 200, 395, RULE, 1.5, "6 6"); f.line(400, 10, 400, 395, RULE, 1.5, "6 6")
    return f.svg()


def brake():
    """45,0 kg, the lift goes up and slows down: a = 1,40 m/s² down."""
    f = Fig("kal-brake", 420, "Vasemmalla hissi, joka nousee ja hidastaa: nopeus ylös, kiihtyvyys alas. Oikealla ihmisen voimakuvio: paino G alas "
            "ja tukivoima N ylös, painoa lyhyempänä.", size=32)
    floor = page.cabin(f, 20, 60, 150, 300)
    f.rect(60, floor - 12, 70, 12, "#dde1e6", INK, 2.5, 4)
    page.person(f, 95, floor - 12, 190)
    page.vline(f, 205, 190, 205, 100, sym=r"\overline{v}", lab=(30, 0))
    f.add('<g class="f" data-f="r">')                  # the answer: a downward, N < G
    page.vline(f, 205, 250, 205, 320, col="#e8590c", sym=r"\overline{a}", lab=(30, 0))
    f.line(265, 20, 265, 400, RULE, 1.5, "6 6")
    _person_fbd(f, 400, 215, 45.0, -1.40, 0.34, 74, 110)
    f.add("</g>")
    return page_crop(f.svg(), 8, 40, 488, 366)


def chute():
    """80 kg at the terminal speed: F_v = G."""
    f = Fig("kal-chute", 420, "Vasemmalla laskuvarjohyppääjä laskeutuu tasaisella nopeudella. Oikealla voimakuvio: paino G alas ja ilmanvastus F_v "
            "ylös, yhtä pitkinä.", size=32)
    page.canopy(f, 120, 250, 1.35, 150, "kc-c")
    page.skydiver_hang(f, 120, 250, 1.35)
    page.vline(f, 190, 250, 190, 350, sym=r"\overline{v}", lab=(28, 0))
    f.add('<g class="f" data-f="a">')
    f.line(260, 20, 260, 400, RULE, 1.5, "6 6")
    m = 80.0; G = m * g; cx, cy, w, h = 390, 215, 90, 80
    d = FBD(f, 0.19, body=(cx, cy, w, h), m=m, a=(0, 0))
    d.force("F_v", (0, G), (cx - 22, cy - h / 2), "drag", v_rel=(0, -1), tex=r"\overline{F}_\text{v}", lab=(-38, 16))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(28, -6))
    d.draw()
    f.tex(485, 135, r"a = 0", "middle", MUTED, 32, 130)
    f.add("</g>")
    return page_crop(f.svg(), 14, 20, 532, 388)


def scene():
    """The worked example's situation: a 25,0 m slope at 20,0°, the sled at rest at the top."""
    f = Fig("kal-scene", 340, "Pulkka ja lapsi levossa suoran rinteen ylimmässä kohdassa. Rinteen pituus 25,0 metriä ja kaltevuuskulma 20,0 astetta.", size=32)
    x0, y0, L = 40, 280, 540
    th = math.radians(20); ex, ey = x0 + L * math.cos(th), y0 - L * math.sin(th)
    _snow(f, f"M{x0},{y0} L{n(ex)},{n(ey)} V{y0} Z", "kc-s")
    page.sled(f, x0 + 0.86 * L * math.cos(th), y0 - 0.86 * L * math.sin(th), 20, 1.1, "kc-p")
    page.angle_arc(f, x0, y0, 90, 0, 20, r"20{,}0^\circ", lab_r=150)
    f.tex(250, 130, r"25{,}0\,\text{m}", "middle", INK, 32, 170)
    f.tex(ex - 170, ey - 30, r"v_1 = 0", "middle", INK, 32, 130)
    return page_crop(f.svg(), 20, 0, 590, 305)


def friction_work():
    """The page's figure with wider label boxes, so the labels stay on one line when the slide enlarges them."""
    import re
    def widen(m):
        x, w = float(m[1]), float(m[2])
        new = w * 2.2
        return f'<foreignObject x="{x - (new - w) / 2:g}" y="{m[3]}" width="{new:g}"'
    svg = re.sub(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"',
                 lambda m: widen((None, m[1], m[3], m[2])), page.kitkatyo())
    return page_crop(svg, 4, 4, 592, 322)


def example_fbd():
    """The page's force diagram of the worked example alone (the right half of its figure)."""
    # the left half's labels and the heading are left out: the crop would only cut them
    svg = re.sub(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)".*?</foreignObject>',
                 lambda m: m[0] if float(m[1]) > 300 and float(m[2]) > 20 else "", page.esimerkki(), flags=re.S)
    return page_crop(svg, 314, 40, 252, 338)


def masses():
    f = Fig("kal-mass", 300, "Kaksi samanlaista rinnettä: toisessa pulkassa massa m, toisessa massa 2m.", size=34)
    for x0, lab, sid, two in ((10, "m", "km1", False), (320, "2m", "km2", True)):
        x1, y0, rise = x0 + 270, 270, 120
        _snow(f, f"M{x0},{y0} L{x1},{y0 - rise} V{y0} Z", sid + "s")
        deg = math.degrees(math.atan(rise / 270))
        x, y = x0 + 175, y0 - 175 * rise / 270
        page.sled(f, x, y, deg, 1.0, sid)
        if two:
            f.add(f'<g transform="translate({n(x)},{n(y)}) rotate({n(-deg)})">')
            f.rect(14, -44, 30, 30, "#c9a46a", INK, 2.5, 4)
            f.add("</g>")
        f.tex(x0 + 90, 100, lab, "middle", INK, 40, 90)
    return page_crop(f.svg(), 0, 50, 600, 232)


FIGURES = {"title": title, "hill": hill, "stops": stops, "lift": lift, "lift-fbd": lift_fbd, "lift-three": lift_three,
           "friction-work": friction_work, "example-fbd": example_fbd, "brake": brake, "chute": chute, "scene": scene, "masses": masses}
