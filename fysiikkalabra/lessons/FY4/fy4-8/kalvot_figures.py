"""Figures only the lesson slides of fy4-8 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures
and force diagrams (scripts/fbd.py): velocity blue, force red, potential energy green, kinetic energy orange, work of the
resistive force purple (B 1039; the resistive force itself keeps its colour on the other slides)."""
import importlib.util
import math
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, SAND_LIGHT, SAND, ALUMINIUM, METAL_EDGE, IRON, HOT, HEAT, COLD, GOOD, n
from fbd import FBD, VELOCITY, FORCE

spec = importlib.util.spec_from_file_location("fy48_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
EKT, WC = page.EKT, page.WC     # the page's own: kinetic energy as text, the work of friction (B 1039)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


class Valley:
    """A valley track: two circular ramps (radius r, up to th radians) and a level floor between bl and br at height bot."""
    def __init__(self, bl, br, bot, r, th=1.4):
        self.bl, self.br, self.bot, self.r, self.th = bl, br, bot, r, th

    def pt(self, side, th):
        x0 = self.bl if side < 0 else self.br
        return x0 + side * self.r * math.sin(th), self.bot - self.r * (1 - math.cos(th))

    def at(self, h):
        """The angle where the track is h units above the floor."""
        return math.acos(1 - h / self.r)

    def draw(self, f, ground_y):
        for k in range(1, 8):
            for side in (-1, 1):
                x, y = self.pt(side, self.th * k / 7.5)
                f.line(x, y + 6, x, ground_y, ALUMINIUM, 4)
        f.line(10, ground_y, 590, ground_y, INK, 3)
        d = [self.pt(-1, self.th * (1 - i / 30)) for i in range(31)] + [self.pt(1, self.th * i / 30) for i in range(31)]
        f.path("M" + " L".join(f"{n(a)},{n(b + 3)}" for a, b in d), "none", IRON, 8)


def _car(f, v, side, h, L=52, hh=23, body=HOT):
    """A car on the track at height h above the floor, on the given side (0: middle of the floor)."""
    if side == 0:
        x, y, ang = (v.bl + v.br) / 2, v.bot, 0
    else:
        th = v.at(h); (x, y), ang = v.pt(side, th), side * th
    page.car(f, x, y, ang, L, hh, body)
    return x, y


def _empty_car(f, v, h, L, hh, body):
    """The page's car without its riders, on the left ramp at height h."""
    th = v.at(h); (x, y), c, s = v.pt(-1, th), math.cos(-th), math.sin(-th)
    def P(u, w): return (x + u * c + w * s, y - u * s + w * c)
    for u in (-L * 0.3, L * 0.3):
        f.circle(*P(u, -hh * 0.22), hh * 0.24, INK)
    pts = [P(-L / 2, -hh * 0.35), P(L / 2, -hh * 0.35), P(L / 2, -hh * 1.3), P(-L / 2, -hh * 1.3)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", body, INK, 2)
    return x, y


def _dim_h(f, x, y1, y2, label, size=36):
    """A vertical dimension from y1 (top) down to y2, the label left of it."""
    f.line(x, y1, x, y2, INK, 2.5)
    f.path(f"M{n(x)},{n(y1)} l-7,14 h14 Z", INK); f.path(f"M{n(x)},{n(y2)} l-7,-14 h14 Z", INK)
    if label:
        f.tex(x - 14, (y1 + y2) / 2, label, "end", INK, size, 260)


def valley_bars():
    """The page's figure "laakso" with the label 2 inside the valley instead of on a support."""
    svg, k = re.subn(r'<foreignObject x="94" y="151.5"', '<foreignObject x="190" y="132"', page.laakso())
    assert k == 1
    return svg


def title():
    f = Fig("kal48-title", 590, "Vuoristoradan vaunu laaksossa: huipulla potentiaalienergiaa, pohjalla liike-energiaa. "
            "Vastusvoimien työ pienentää mekaanista energiaa.", size=38)
    v = Valley(240, 360, 290, 210)
    v.draw(f, 320)
    h = 150
    x, y = _car(f, v, -1, h)
    f.line(x, y, 560, y, MUTED, 2, "8 7")
    def one():
        f.rect(70, 390, 90, 120, GOOD); f.tex(115, 540, r"E_\text{p}", "middle", GOOD, 42)
    def two():
        xb, yb = _car(f, v, 0, 0)
        f.arrow(xb + 20, yb - 62, xb + 140, yb - 62, VELOCITY, 6, 20)
        f.tex(xb + 165, yb - 66, r"\overline{v}", "start", VELOCITY, 42)
        f.rect(250, 390, 90, 120, HEAT); f.tex(295, 540, r"E_\text{k}", "middle", EKT, 42)
    def three():
        f.rect(430, 420, 90, 90, HEAT); f.rect(430, 390, 90, 30, WC)
        f.tex(475, 540, r"E_\text{k}", "middle", EKT, 42)
        f.tex(556, 405, r"|W|", "middle", WC, 40, 80)
    step(f, "a", one); step(f, "b", two); step(f, "c", three)
    f.line(40, 510, 560, 510, INK, 3)
    return f.svg()


def start():
    """The simulation's starting situation: the car at rest on the left ramp. No outcome is shown."""
    f = Fig("kal48-start", 360, "Tilannekuva: vuoristoradan vaunu levossa laakson vasemmalla rinteellä lähtökorkeudella h1.", size=34)
    v = Valley(250, 350, 300, 220)
    v.draw(f, 325)
    x, y = _car(f, v, -1, 150)
    f.line(x, y, 520, y, MUTED, 2, "8 7")
    _dim_h(f, 0, y, 300, "h_1", 34)
    f.line(-12, y, x, y, MUTED, 2, "8 7")
    f.line(-12, 300, 250, 300, MUTED, 2, "8 7")
    return re.sub(r'viewBox="[^"]*"', 'viewBox="-80 0 680 360"', f.svg(), count=1)


def masses():
    f = Fig("kal48-masses", 520, "Kaksi samanlaista kitkatonta laaksoa. Ylemmässä lähtee levosta tyhjä vaunu, massa 400 kilogrammaa, "
            "alemmassa täysi vaunu, massa 800 kilogrammaa. Lähtökorkeus on kummassakin 10 metriä.", size=34)
    for dy, m, body in ((0, "400", HOT), (260, "800", "#8c2f7a")):
        v = Valley(280, 370, 210 + dy, 170)
        v.draw(f, 232 + dy)
        x, y = _empty_car(f, v, 120, 56, 24, body) if m == "400" else _car(f, v, -1, 120, 56, 24, body)
        f.line(70, y, x, y, MUTED, 2, "8 7")
        _dim_h(f, 90, y, 210 + dy, r"10\,\text{m}", 30)
        f.tex(325, 90 + dy, m + r"\,\text{kg}", "middle", INK, 36, 220)
        f.tex(325, 165 + dy, r"v = \,?", "middle", VELOCITY, 36, 220)
    return f.svg()


def resist():
    f = Fig("kal48-resist", 420, "Vaunu lähtee levosta 10 metrin korkeudelta. Koko matkan sitä vastustaa 200 newtonin vastusvoima. "
            "Vastakkaisella rinteellä kysymysmerkki: kuinka korkealle vaunu nousee?", size=34)
    v = Valley(250, 350, 300, 220)
    v.draw(f, 325)
    x, y = _car(f, v, -1, 150)
    f.line(x, y, 550, y, MUTED, 2, "8 7")
    _dim_h(f, 0, y, 300, r"h_1 = 10\,\text{m}", 32)
    f.line(-12, y, x, y, MUTED, 2, "8 7")
    f.line(-12, 300, 250, 300, MUTED, 2, "8 7")
    f.tex(300, 70, r"F_\text{vast} = 200\,\text{N}", "middle", INK, 36, 380)
    f.tex(440, y + 48, r"h_2 = \,?", "middle", INK, 36, 170)
    f.tex(300, 385, r"m = 400\,\text{kg}", "middle", INK, 34, 320)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="-215 0 815 420"', f.svg(), count=1)


def hills():
    f = Fig("kal48-hills", 460, "Tilannekuva: vaunu lähtee levosta 15 metrin korkeudelta, rullaa alas ja nousee 6,0 metriä "
            "korkean mäen huipulle. Siellä sen nopeus on vaakasuoraan oikealle.", size=34)
    base = 390
    def hy(x):
        k = [(90, 90), (290, 370), (460, 270), (590, 330)]
        for (a, ya), (b, yb) in zip(k, k[1:]):
            if a <= x <= b:
                return ya + (yb - ya) * (1 - math.cos(math.pi * (x - a) / (b - a))) / 2
        return 90
    xs = list(range(90, 591, 5))
    f.path(f"M90,{base} " + " ".join(f"L{x},{n(hy(x) + 3)}" for x in xs) + f" L590,{base} Z", SAND_LIGHT)
    f.path("M" + " L".join(f"{x},{n(hy(x) + 3)}" for x in xs), "none", IRON, 8)
    f.line(20, base, 590, base, INK, 3)
    page.car(f, 104, hy(104), -math.atan((hy(114) - hy(94)) / 20), 52, 23)
    page.car(f, 460, 270, 0, 52, 23)
    f.arrow(490, 222, 585, 222, VELOCITY, 6, 20); f.tex(532, 188, r"v = \,?", "middle", VELOCITY, 36, 200)
    _dim_h(f, 62, 90, base, r"", 30)
    f.tex(16, 30, r"15\,\text{m}", "start", INK, 34, 150)
    f.line(62, 90, 90, 90, MUTED, 2, "6 5")
    f.line(460, 274, 460, base, INK, 2.5)
    f.path("M460,274 l-7,14 h14 Z", INK); f.path(f"M460,{base} l-7,-14 h14 Z", INK)
    f.tex(474, 346, r"6{,}0\,\text{m}", "start", INK, 34, 130)
    return f.svg()


def paths():
    f = Fig("kal48-paths", 480, "Kaksi liukurataa, joilla on sama korkeusero h: ylempi loiva ja pitkä, alempi jyrkkä ja lyhyt. "
            "Kuljettu matka s1 on pidempi kuin s2.", size=36)
    for base, x2, name, s in ((190, 560, r"\text{loiva}", "s_1"), (440, 290, r"\text{jyrkkä}", "s_2")):
        x1, top = 100, base - 140
        f.path(f"M{x1},{top} L{x2},{base} L{x1},{base} Z", SAND_LIGHT, INK, 3)
        ang = math.atan(140 / (x2 - x1))
        px, py = x1 + (x2 - x1) * 0.28, top + 140 * 0.28
        f.add(f'<g transform="rotate({n(math.degrees(ang))} {n(px)} {n(py)})">')
        f.rect(px - 28, py - 32, 56, 30, SAND, INK, 2.5, 4)
        f.add("</g>")
        _dim_h(f, 62, top, base, "h", 38)
        f.line(62, top, x1, top, MUTED, 2, "6 5")
        if x2 > 400:
            f.tex(380, base - 112, s, "middle", INK, 40)
            f.tex(500, base - 80, name, "middle", INK, 36, 160)
        else:
            f.tex(250, base - 90, s, "middle", INK, 40)
            f.tex(420, base - 40, name, "middle", INK, 36, 160)
    return f.svg()


def sled_slope():
    f = Fig("kal48-sledslope", 420, "Tilannekuva: lapsi liukuu pulkalla lumista rinnettä alas. Nopeus on rinteen suuntainen alaspäin.", size=36)
    a = math.radians(20)
    y1, x1, x2 = 130, 30, 570
    y2 = y1 + (x2 - x1) * math.tan(a)
    f.path(f"M{x1},{y1} L{x2},{n(y2)} L{x2},400 L{x1},400 Z", "#e8f1fa")
    f.line(x1, y1, x2, y2, INK, 3)
    px, py = 250, y1 + (250 - x1) * math.tan(a)
    f.add(f'<g transform="translate({px},{n(py)}) rotate(20)">')
    _sled(f)
    f.add("</g>")
    ux, uy = math.cos(a), math.sin(a)
    sx, sy = px + 100, py - 70
    f.arrow(sx, sy, sx + 140 * ux, sy + 140 * uy, VELOCITY, 6, 20)
    f.tex(sx + 140 * ux + 10, sy + 140 * uy - 34, r"\overline{v}", "start", VELOCITY, 42)
    return f.svg()


def _sled(f):
    """A child on a sled; the runners stand on y = 0, the middle at x = 0, going right."""
    f.path("M-70,-6 H58 Q80,-8 80,-28", "none", INK, 6)
    f.rect(-66, -30, 122, 16, "#c0563a", INK, 2.5, 5)
    f.path("M-36,-30 q-4,-52 22,-54 q28,0 24,36 l40,2 v16 Z", "#2f6fbf", INK, 2.5)
    f.circle(-10, -102, 20, SAND_LIGHT, INK, 2.5)
    f.path("M-31,-108 q20,-30 42,0 Z", "#2b8a3e", INK, 2.5)


def sled_fbd():
    f = Fig("kal48-sledfbd", 900, "Voimakuvio: pulkkaan vaikuttavat paino G suoraan alas, rinteen tukivoima N kohtisuoraan "
            "rinnettä vastaan sekä kitka F_μ ja ilmanvastus F_v rinnettä ylöspäin.", size=54)
    a = math.radians(20)
    cx, cy, w, h = 300, 400, 250, 130
    ux, uy = math.cos(a), math.sin(a)                 # down the slope in figure coordinates
    nx, ny = math.sin(a), -math.cos(a)                # out of the surface
    def P(u, v): return (cx + u * ux + v * nx, cy + u * uy + v * ny)
    f.line(*P(-240, -h / 2), *P(260, -h / 2), MUTED, 3, "12 10")
    d = FBD(f, scale=3.4, body=(cx, cy, w, h, -20), a_dir=(math.cos(a), -math.sin(a)))
    G, mu, air = 100, 0.095, 6.5
    N = G * math.cos(a)
    fr = mu * N
    d.force("G", (0, -G), (cx, cy), kind="gravity", lab=(48, -10))
    d.force("N", (N * math.sin(a), N * math.cos(a)), P(60, -h / 2), kind="normal", surface=-20,
            outward=(math.sin(a), math.cos(a)), lab=(48, 6))
    d.force("F_mu", (-fr * math.cos(a), fr * math.sin(a)), P(-w / 2, -h / 2), kind="friction", surface=-20,
            outward=(math.sin(a), math.cos(a)), lab=(-30, 46))
    d.force("F_v", (-air * math.cos(a), air * math.sin(a)), P(w / 2, 0), kind="drag", v_rel=(math.cos(a), -math.sin(a)),
            tex=r"\overline{F}_\text{v}", lab=(48, 12), push=True)
    # heavier strokes: the figure is tall, so it is drawn smaller than the others
    plain = f.arrow
    f.arrow = lambda x1, y1, x2, y2, color, w, head: plain(x1, y1, x2, y2, color, 6, min(19, 0.6 * math.hypot(x2 - x1, y2 - y1)))   # a short arrow keeps a shaft
    d.draw()
    return re.sub(r'viewBox="[^"]*"', 'viewBox="40 60 530 700"', f.svg(), count=1)


def work():
    f = Fig("kal48-work", 600, "Kolme tilannetta, joissa laatikko liikkuu oikealle. Ylimpänä vetävä voima F on liikkeen suuntainen: W > 0. "
            "Keskellä kitka F_μ on liikettä vastaan: W < 0. Alimpana tukivoima N on kohtisuorassa liikettä vastaan: W = 0.", size=40)
    for k, (word, sign) in enumerate(((r"\text{liikkeen suuntaan}", "W > 0"), (r"\text{liikettä vastaan}", "W < 0"), (r"\text{kohtisuoraan}", "W = 0"))):
        fy = 150 + 200 * k
        cx = 130
        f.rect(20, fy, 250, 12, SAND_LIGHT); f.line(20, fy, 270, fy, INK, 2.5)
        f.rect(cx - 45, fy - 70, 90, 70, SAND, INK, 3, 4)
        f.arrow(cx - 45, fy - 108, cx + 45, fy - 108, VELOCITY, 5, 18); f.tex(cx + 56, fy - 112, r"\overline{v}", "start", VELOCITY, 40, 60)
        if k == 0:
            f.arrow(cx + 45, fy - 35, cx + 130, fy - 35, FORCE, 6, 20); f.tex(cx + 116, fy - 70, r"\overline{F}", "middle", FORCE, 40, 70)
        elif k == 1:
            f.arrow(cx + 45, fy, cx - 90, fy, FORCE, 6, 20); f.tex(cx - 84, fy - 48, r"\overline{F}_\mu", "middle", FORCE, 40, 80)
        else:
            f.arrow(cx + 20, fy, cx + 20, fy - 88, FORCE, 6, 20); f.tex(cx + 56, fy - 58, r"\overline{N}", "start", FORCE, 40, 60)
        f.tex(440, fy - 78, word, "middle", INK, 36, 320)
        f.add(f'<g class="f" data-f="w{k + 1}">')      # each sign comes with its paragraph
        f.tex(440, fy - 22, sign, "middle", INK, 44, 220)
        f.add("</g>")
        if k < 2:
            f.line(20, fy + 45, 580, fy + 45, MUTED, 2, "6 6")
    return f.svg()


def signs():
    f = Fig("kal48-signs", 620, "Kolme tilannetta. Ylimpänä ketjuhissi vetää vaunua ylämäkeen: muiden voimien työ on positiivinen. "
            "Keskellä auto jarruttaa: työ on negatiivinen. Alimpana vaunu rullaa laaksossa ilman vastusvoimia: työ on nolla.", size=38)
    # chain lift
    f.line(30, 190, 330, 60, IRON, 8)
    for k in range(9):
        f.circle(45 + k * 33, 184 - k * 14.3, 4, INK)
    page.car(f, 170, 128, math.atan(130 / 300), 62, 27)
    f.tex(470, 90, r"\text{ketjuhissi}", "middle", INK, 36, 240)
    f.tex(470, 150, r"W > 0", "middle", INK, 40, 220)
    f.line(20, 215, 580, 215, MUTED, 2, "6 6")
    # braking car
    f.line(30, 370, 330, 370, INK, 3)
    f.path("M80,350 v-34 h36 l22,-32 h66 l28,32 h38 v34 Z", "#2f6fbf", INK, 3)
    for x in (125, 235):
        f.circle(x, 350, 20, INK); f.circle(x, 350, 8, ALUMINIUM)
    for x in (30, 52):
        f.line(x, 368, x + 30, 368, "#6b7480", 9)
    f.tex(470, 280, r"\text{jarrutus}", "middle", INK, 36, 240)
    f.tex(470, 340, r"W < 0", "middle", INK, 40, 220)
    f.line(20, 405, 580, 405, MUTED, 2, "6 6")
    # frictionless valley
    v = Valley(150, 210, 570, 150, 1.0)
    d = [v.pt(-1, 1 - i / 20) for i in range(21)] + [v.pt(1, i / 20) for i in range(21)]
    f.path("M" + " L".join(f"{n(a)},{n(b + 3)}" for a, b in d), "none", IRON, 8)
    _car(f, v, -1, 45, 56, 24)
    f.tex(470, 470, r"\text{ei vastusvoimia}", "middle", INK, 36, 300)
    f.tex(470, 530, r"W = 0", "middle", INK, 40, 220)
    return f.svg()


def hill():
    f = Fig("kal48-hill", 440, "Tilannekuva: lapsi lähtee pulkalla levosta mäen huipulta, joka on 5,0 metriä mäen juurta "
            "korkeammalla. Juurella nopeus on 7,6 metriä sekunnissa.", size=36)
    top, base = 140, 340
    def hy(x):
        if x <= 120: return top
        if x >= 420: return base
        return top + (base - top) * (1 - math.cos(math.pi * (x - 120) / 300)) / 2
    xs = list(range(60, 591, 5))
    f.path("M60,380 " + " ".join(f"L{x},{n(hy(x))}" for x in xs) + " L590,380 Z", "#e8f1fa")
    f.path("M" + " L".join(f"{x},{n(hy(x))}" for x in xs), "none", INK, 3)
    f.add(f'<g transform="translate(125,{top}) scale(0.8)">'); _sled(f); f.add("</g>")
    f.add(f'<g transform="translate(465,{base}) scale(0.8)">'); _sled(f); f.add("</g>")
    f.line(40, base, 420, base, MUTED, 2, "8 7")
    f.line(40, top, 90, top, MUTED, 2, "8 7")
    _dim_h(f, 45, top, base, "", 30)
    f.tex(68, 260, r"5{,}0\,\text{m}", "start", INK, 36, 150)
    f.tex(125, 4, r"v_1 = 0", "middle", INK, 36, 160)
    f.arrow(440, 215, 560, 215, VELOCITY, 6, 20)
    f.tex(490, 175, r"v_2 = 7{,}6\,\text{m/s}", "middle", VELOCITY, 36, 260)
    f.tex(300, 418, r"m = 32\,\text{kg}", "middle", INK, 36, 260)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 -24 600 464"', f.svg(), count=1)


FIGURES = {"laakso": valley_bars, "title": title, "start": start, "masses": masses, "resist": resist, "hills": hills, "paths": paths,
           "work": work, "sled-slope": sled_slope, "sled-fbd": sled_fbd, "signs": signs, "hill": hill}
