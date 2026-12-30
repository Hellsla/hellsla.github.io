"""Figures only the lesson slides of fy4-11 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: velocity blue, acceleration orange, force red, reaction distance green, braking distance copper. In every road
picture a distance is measured between the positions of the car's front bumper."""
import importlib.util
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, SAND, SAND_LIGHT, COPPER, GOOD, IRON, ALUMINIUM, METAL_EDGE, GLASS, COLD_LIGHT, HOT, n
from fbd import FBD, VELOCITY, ACCEL

spec = importlib.util.spec_from_file_location("fy411_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)

FRONT = 225                     # the page's car is this long at scale 1; x is its rear bumper
_ids = [0]


def car(f, front, yg, sc, lights=None, ghost=False):
    """The page's car with its front bumper at x = front, wheels on y = yg."""
    _ids[0] += 1
    if ghost: f.add('<g opacity="0.4">')
    page.car(f, front - FRONT * sc, yg, sc, f"{f.fid}-c{_ids[0]}", lights=lights)
    if ghost: f.add("</g>")


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def view(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def road(f, y, h=30, x0=0, x1=600):
    f.rect(x0, y, x1 - x0, h, IRON)
    f.line(x0, y, x1, y, INK, 2.5); f.line(x0, y + h, x1, y + h, INK, 2.5)


def span(f, x1, x2, y, color=INK):
    """A horizontal dimension line with end ticks and arrowheads."""
    f.line(x1, y, x2, y, color, 4)
    for x, s in ((x1, 1), (x2, -1)):
        f.line(x, y - 14, x, y + 14, color, 3)
        f.path(f"M{n(x)},{n(y)} l{14 * s},-8 v16 Z", color)


def title():
    f = Fig("kal411-title", 560, "Ylhäällä jarruttava auto, sen nopeus eteenpäin ja kiihtyvyys taaksepäin sekä "
            "pysähtymismatkan osat. Alhaalla turvavyöhön kiinnitetty matkustaja.", size=34)
    x0, sr, sj = 160, 13.9, 10.7
    k = (580 - x0) / (sr + sj)
    xr, xs = x0 + sr * k, x0 + (sr + sj) * k
    road(f, 160)
    f.line(x0, 70, x0, 250, INK, 2.5, "8 6")
    car(f, x0, 160, 0.55, ghost=True)
    xm = xr + 0.5 * (xs - xr)
    f.line(xs, 120, xs, 250, INK, 2.5, "8 6")
    car(f, xm, 160, 0.55, "brake")
    def a():
        f.rect(x0, 215, xr - x0, 28, GOOD, INK, 2)
        f.rect(xr, 215, xs - xr, 28, COPPER, INK, 2)
        f.tex((x0 + xr) / 2, 278, r"s_\text{r}", "middle", GOOD, 40)
        f.tex((xr + xs) / 2, 278, r"s_\text{j}", "middle", COPPER, 40)
    def b():
        f.arrow(400, 75, 520, 75, VELOCITY, 6, 20); f.tex(545, 73, r"\overline{v}", "middle", VELOCITY, 42)
        f.arrow(500, 25, 400, 25, ACCEL, 6, 20); f.tex(375, 25, r"\overline{a}", "middle", ACCEL, 42)
    def c():
        _seat(f, 300, 545)
        _person(f, 300, 545)
        _belt(f, 300, 545)
    step(f, "a", a); step(f, "b", b); step(f, "c", c)
    return view(f.svg(), 0, 0, 600, 560)


def _seat(f, x, y):
    """A seat facing right; (x, y) is the floor under the hip."""
    f.path(f"M{x - 70},{y - 205} q-18,4 -12,26 l30,120 q6,18 26,18 h82 v-26 h-66 l-34,-128 q-6,-14 -26,-10 Z", ALUMINIUM, INK, 3)
    f.rect(x - 24, y - 40, 20, 40, METAL_EDGE, INK, 2)


def _person(f, x, y, lean=0):
    """A seated person facing right, the hip at (x - 20, y - 70); lean moves head and chest forward."""
    hx, hy = x - 20, y - 74
    f.path(f"M{hx},{hy} L{x + 55},{y - 74} L{x + 85},{y - 8}", "none", "#495057", 22, 'stroke-linecap="round"')
    f.path(f"M{hx},{hy} L{hx - 18 + lean},{y - 165}", "none", "#2f6fbf", 34, 'stroke-linecap="round"')
    f.circle(hx - 16 + lean * 1.2, y - 212, 27, SAND_LIGHT, INK, 3)
    f.path(f"M{hx - 14 + lean * 0.8},{y - 145} L{x + 40 + lean * 0.5},{y - 120}", "none", "#2f6fbf", 14, 'stroke-linecap="round"')


def _belt(f, x, y, lean=0):
    hx, hy = x - 20, y - 74
    # a leaning passenger: the strap runs from behind over the shoulder and down across the chest to the hip
    shoulder = (f"M{hx - 36},{y - 188} L{hx - 18 + lean + 3},{y - 170} L{hx + 14},{hy - 4}" if lean
                else f"M{hx - 36},{y - 178} L{hx + 14},{hy - 4}")
    for d in (shoulder, f"M{hx - 24},{hy - 6} L{hx + 24},{hy - 12}"):
        f.path(d, "none", HOT, 10, 'stroke-linecap="round"')


def start():
    """The simulation's starting situation: the car at the dashed line with its speed. No outcome is shown."""
    f = Fig("kal411-start", 300, "Tilannekuva: auto ajaa suoralla tiellä, ja kuljettaja huomaa vaaran katkoviivan kohdalla.", size=34)
    road(f, 210)
    f.line(300, 60, 300, 260, INK, 3, "9 7")
    car(f, 300, 210, 0.9)
    f.arrow(318, 130, 448, 130, VELOCITY, 6, 20); f.tex(478, 128, r"\overline{v}", "middle", VELOCITY, 42)
    return f.svg()


def speeds():
    f = Fig("kal411-speeds", 556, "Kaksi autoa samanlaisella tiellä alkaa jarruttaa samasta kohdasta: toisen nopeus on "
            "50 kilometriä tunnissa, toisen 100 kilometriä tunnissa. Jarrutusmatkoja ei näytetä.", size=36)
    for y, v, length in ((170, 50, 110), (440, 100, 220)):
        road(f, y)
        f.line(210, y - 130, 210, y + 55, INK, 3, "9 7")
        car(f, 210, y, 0.8, "brake")
        f.arrow(228, y - 45, 228 + length, y - 45, VELOCITY, 6, 20)
        f.tex(228, y - 105, rf"{v}\,\text{{km/h}}", "start", VELOCITY, 38, 240)
        f.tex(420, y + 75, r"s_\text{j} = \,?", "middle", COPPER, 40, 220)
    return f.svg()


def stop():
    """50 km/h, t_r = 1,0 s, a = 9,0 m/s²: the front bumper at 0, s_r = 13,9 m and s_p = 24,6 m, to scale."""
    f = Fig("kal411-stop", 510, "Tilannekuva mittakaavassa: auto kolmessa kohdassa. Vaara havaitaan, jarrutus alkaa ja auto "
            "pysähtyy. Alla reaktiomatka, jarrutusmatka ja niiden summa pysähtymismatka, mitattuna auton etupäästä.", size=38)
    sr, sj = page.stop(50)
    x0 = 110
    k = (585 - x0) / (sr + sj)
    xr, xs = x0 + sr * k, x0 + (sr + sj) * k
    road(f, 150)
    for x, end in ((x0, 385), (xr, 290), (xs, 445)): f.line(x, 60, x, end, INK, 2.5, "8 6")
    car(f, x0, 150, 0.45, ghost=True)
    car(f, xr, 150, 0.45, "brake", ghost=True)
    car(f, xs, 150, 0.45, "brake")
    f.arrow(x0 + 10, 72, x0 + 100, 72, VELOCITY, 6, 20); f.tex(x0 + 55, 30, r"\overline{v}_0", "middle", VELOCITY, 42)
    f.arrow(xr + 10, 72, xr + 100, 72, VELOCITY, 6, 20); f.tex(xr + 55, 30, r"\overline{v}_0", "middle", VELOCITY, 42)
    span(f, x0, xr, 260, GOOD); span(f, xr, xs, 260, COPPER)
    f.tex((x0 + xr) / 2, 223, r"s_\text{r}", "middle", GOOD, 44)
    f.tex((xr + xs) / 2, 223, r"s_\text{j}", "middle", COPPER, 44)
    span(f, x0, xs, 360)
    f.tex((x0 + xs) / 2, 320, r"s_\text{p}", "middle", INK, 44)
    f.tex(x0, 420, r"\text{vaara}", "middle", MUTED, 36, 180)
    f.tex(xr, 420, r"\text{jarrutus}", "middle", MUTED, 36, 220)
    f.tex(600, 475, r"\text{pysähtyy}", "end", MUTED, 36, 180)
    return f.svg()


def brake_scene():
    f = Fig("kal411-brake", 420, "Tilannekuva: auto jarruttaa vaakasuoralla tiellä. Nopeus osoittaa eteenpäin ja "
            "kiihtyvyys taaksepäin.", size=40)
    road(f, 320, 36)
    car(f, 540, 320, 2.1, "brake")
    f.arrow(230, 120, 430, 120, VELOCITY, 7, 24); f.tex(470, 118, r"\overline{v}", "middle", VELOCITY, 48)
    f.arrow(380, 45, 250, 45, ACCEL, 7, 24); f.tex(210, 45, r"\overline{a}", "middle", ACCEL, 48)
    return view(f.svg(), 50, 0, 510, 370)


def brake_fbd():
    m, dec = 1200.0, 9.0
    G = m * page.g
    f = Fig("kal411-fbd", 440, "Voimakuvio: paino G alas, tien tukivoima N ylös yhtä pitkänä ja tien kitkavoima "
            "taaksepäin. Kitka on ainoa vaakasuora voima.", size=44)
    cx, cy, w, h = 370, 220, 220, 100
    d = FBD(f, 0.0145, body=(cx, cy, w, h), m=m, a=(-dec, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(34, -10))
    d.force("N", (0, G), (cx + 60, cy + h / 2), "normal", surface=0, lab=(34, 12))
    d.force("F_mu", (-m * dec, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, tex=r"\overline{F}_{\mu}", lab=(14, 36))
    d.draw()
    return view(f.svg(), 60, 30, 440, 370)


def _trip(name, label, dims, width, x0, sc):
    """The worked example to scale along the road (80 km/h, t_r = 2,0 s, a = 9,0 m/s²); the cars are not to scale."""
    f = Fig(name, 430, label, width=width, size=38)
    v = 80 / 3.6
    sr, sj = v * 2.0, v * v / 18
    k = (width - 15 - x0) / (sr + sj)
    xr, xs = x0 + sr * k, x0 + (sr + sj) * k
    road(f, 165, x1=width)
    for x in (x0, xr, xs): f.line(x, 80, x, 350 if x != xr else 285, INK, 2.5, "8 6")
    car(f, x0, 165, sc)
    car(f, xr, 165, sc, "brake", ghost=True)
    car(f, xs, 165, sc, "brake", ghost=True)
    f.arrow(x0 + 10, 85, x0 + 90, 85, VELOCITY, 6, 20); f.tex(x0 + 50, 42, r"\overline{v}_0", "middle", VELOCITY, 42)
    if dims:
        span(f, x0, xr, 255, GOOD); span(f, xr, xs, 255, COPPER)
        f.tex((x0 + xr) / 2, 218, r"s_\text{r}", "middle", GOOD, 44)
        f.tex((xr + xs) / 2, 218, r"s_\text{j}", "middle", COPPER, 44)
    span(f, x0, xs, 335)
    f.tex((x0 + xs) / 2, 385, r"s_\text{p}" if dims else r"s_\text{p} = \,?", "middle", INK, 44, 240)
    return view(f.svg(), 0, 5, width, 410)


def phone():
    return _trip("kal411-phone", "Auto ajaa nopeudella 80 kilometriä tunnissa. Kuljettaja huomaa vaaran katkoviivan kohdalla. "
                 "Kysytään matkaa, jonka jälkeen auto on pysähtynyt.", False, 600, 135, 0.55)


def phone_dims():
    return _trip("kal411-phoned", "Matkat mittakaavassa, autot eivät: reaktiomatka, jarrutusmatka ja niiden summa "
                 "pysähtymismatka.", True, 440, 100, 0.4)


def tyres():
    f = Fig("kal411-tyres", 450, "Pysähtymismatka reaktiomatkana ja jarrutusmatkana vanhoilla ja paremmin pitävillä "
            "renkailla: reaktiomatka on sama, jarrutusmatka puolittuu.", size=40)
    x0, sr, sj = 20, 250, 300
    def row(y, name, brake):
        f.tex(x0 + 12, y - 45, name, "start", INK, 38, 460)
        f.rect(x0, y, sr, 66, GOOD, INK, 2.5)
        f.tex(x0 + sr / 2, y + 33, r"s_\text{r}", "middle", WHITE, 42)
        if brake:
            f.rect(x0 + sr, y, brake, 66, COPPER, INK, 2.5)
            f.tex(x0 + sr + brake / 2, y + 33, r"s_\text{j}", "middle", WHITE, 42)
    row(90, r"\text{vanhat renkaat}", sj)
    step(f, "v", lambda: (row(290, r"\text{paremmat renkaat}", sj / 2),
                          f.line(x0 + sr + sj, 156, x0 + sr + sj, 370, INK, 2.5, "8 6")))
    f.line(x0, 70, x0, 370, INK, 3)
    return view(f.svg(), 0, 0, 600, 390)


def _cabin(f, y, belted):
    """A car seen from the side, cut open, crashed into a wall and still slowing down; floor at y."""
    f.rect(516, y - 262, 40, 294, SAND, INK, 3)
    f.path(f"M40,{y} V{y - 130} Q60,{y - 255} 160,{y - 262} H330 L430,{y - 140} L505,{y - 120} l-14,30 l30,20 l-22,30 l28,16 V{y} Z",
           "#eef0f2", INK, 4)
    f.path(f"M325,{y - 252} L418,{y - 140}", "none", "#6fb3f2", 8)
    f.path(f"M430,{y - 130} L385,{y - 112} V{y - 60}", "none", INK, 10)
    for x in (130, 430):
        f.circle(x, y, 32, INK); f.circle(x, y, 14, ALUMINIUM)
    _seat(f, 205, y - 25)
    lean = 0 if belted else 95
    _person(f, 205, y - 25, lean)
    if belted: _belt(f, 205, y - 25)


def crash():
    f = Fig("kal411-crash", 760, "Kaksi autoa, jotka ovat törmänneet seinään ja hidastuvat. Ylemmässä matkustaja on ilman vyötä ja "
            "jatkaa eteenpäin suurella nopeudella. Alemmassa vyöllinen matkustaja hidastuu auton mukana, ja hänen nopeutensa on "
            "jo selvästi pienempi.", size=40)
    _cabin(f, 330, False)
    f.arrow(345, 34, 485, 34, VELOCITY, 7, 22); f.tex(515, 32, r"\overline{v}", "middle", VELOCITY, 46)
    f.tex(20, 30, r"\text{ilman vyötä}", "start", INK, 40, 320)
    _cabin(f, 710, True)
    f.tex(20, 405, r"\text{vyössä}", "start", INK, 40, 260)
    f.arrow(345, 409, 395, 409, VELOCITY, 7, 22); f.tex(425, 407, r"\overline{v}", "middle", VELOCITY, 46)
    return view(f.svg(), 0, 0, 600, 745)


def airbag():
    f = Fig("kal411-airbag", 420, "Matkustaja istuu turvavyössä, ja hänen edessään on täyttynyt turvatyyny.", size=42)
    f.rect(20, 380, 560, 16, METAL_EDGE, INK, 2.5)
    _seat(f, 190, 380)
    _person(f, 190, 380, 45)
    _belt(f, 190, 380, 45)
    f.path("M405,160 L480,190 Q560,215 560,300 V380 H500 L480,265 L415,225 Z", ALUMINIUM, INK, 3)
    f.path("M250,200 Q245,120 335,115 Q430,110 440,195 Q450,280 360,285 Q258,290 250,200 Z", WHITE, INK, 4)
    f.line(194, 253, 70, 300, INK, 2.5)
    f.tex(62, 325, r"\text{vyö}", "middle", INK, 42, 130)
    f.line(375, 118, 420, 70, INK, 2.5)
    f.tex(430, 45, r"\text{turvatyyny}", "middle", INK, 42, 280)
    return view(f.svg(), 0, 10, 600, 400)


def scale():
    """The page's figure "pysahtyminen" with more room between the rows, so the labels stay on one line."""
    f = Fig("kal411-scale", 500, "Matkat mittakaavassa nopeuksilla 50 ja 100 kilometriä tunnissa: reaktiomatka "
            "kaksinkertaistuu ja jarrutusmatka nelinkertaistuu.", size=34)
    x0, k = 40, 7.6
    for y, v in ((0, 50), (250, 100)):
        sr, sj = page.stop(v)
        xr, xs = x0 + sr * k, x0 + (sr + sj) * k
        f.tex(10, y + 28, rf"{v}\,\text{{km/h}}:\ s_\text{{p}} = {page.fi(sr + sj, 1)}\,\text{{m}}", "start", INK, 34, 580)
        road(f, y + 110, 26)
        f.line(x0, y + 60, x0, y + 190, INK, 2.5, "8 6")
        car(f, xs, y + 110, 0.4, "brake")
        f.rect(x0, y + 150, xr - x0, 26, GOOD, INK, 2)
        f.rect(xr, y + 150, xs - xr, 26, COPPER, INK, 2)
        f.tex((x0 + xr) / 2, y + 207, r"s_\text{r}", "middle", GOOD, 36)
        f.tex((xr + xs) / 2, y + 207, r"s_\text{j}", "middle", COPPER, 36)
    return view(f.svg(), 0, 0, 600, 480)


def speed_graph():
    """The page's figure "tormays" (example values) with the labels above and below the lines."""
    v = 50 / 3.6
    f = Fig("kal411-vt", 440, "Matkustajan nopeus ajan funktiona, pyöristetyt esimerkkiarvot: vyössä nopeus pienenee "
            "tasaisesti nollaan 0,10 sekunnissa, ilman vyötä vasta aivan lopussa 0,010 sekunnissa.", size=28)
    ax = page.Axes(f, (80, 380), (500, 70), x=(0, 0.12), y=(0, 20), xticks=[0.02, 0.04, 0.06, 0.08, 0.10],
                   yticks=[4, 8, 12, 16], xlabel=r"t\ (\text{s})", ylabel=r"v\ (\text{m/s})")
    ax.line([(0, v), (0.10, 0)], VELOCITY, 4)
    ax.line([(0, v), (0.09, v), (0.10, 0)], COPPER, 4)
    f.tex(ax.X(0.004), ax.Y(17.2), r"\text{ilman vyötä: }\Delta t = 0{,}010\,\text{s}", "start", COPPER, 30, 470)
    f.tex(ax.X(0.003), ax.Y(1.8), r"\text{vyössä: }\Delta t = 0{,}10\,\text{s}", "start", VELOCITY, 30, 420)
    return f.svg()


def force_graph():
    """The page's figure "tF" (example values) with one-line labels beside the rectangles."""
    m, v = 75.0, 50 / 3.6
    Fb, Fn = m * v / 0.10 / 1000, m * v / 0.010 / 1000
    f = Fig("kal411-Ft", 440, "Keskimääräinen voima ajan funktiona, pyöristetyt esimerkkiarvot: vyössä noin 10 kilonewtonia "
            "0,10 sekunnin ajan, ilman vyötä noin 100 kilonewtonia 0,010 sekunnin ajan. Pinta-alat ovat yhtä suuret.", size=30)
    ax = page.Axes(f, (90, 380), (490, 70), x=(0, 0.12), y=(0, 120), xticks=[0.02, 0.04, 0.06, 0.08, 0.10],
                   yticks=[20, 40, 60, 80, 100], xlabel=r"t\ (\text{s})", ylabel=r"F_\text{ka}\ (\text{kN})")
    ax.area([(0, 0), (0, Fb), (0.10, Fb), (0.10, 0)], VELOCITY, 0.45)
    ax.line([(0, Fb), (0.10, Fb), (0.10, 0)], VELOCITY, 3)
    ax.area([(0.09, 0), (0.09, Fn), (0.10, Fn), (0.10, 0)], COPPER, 0.6)
    ax.line([(0.09, 0), (0.09, Fn), (0.10, Fn), (0.10, 0)], COPPER, 3)
    f.tex(ax.X(0.052), ax.Y(42), r"\text{vyössä:}", "middle", VELOCITY, 32, 220, True)
    f.tex(ax.X(0.052), ax.Y(23), r"\text{noin } 10\,\text{kN}", "middle", VELOCITY, 32, 260, True)
    f.tex(ax.X(0.052), ax.Y(88), r"\text{ilman vyötä:}", "middle", COPPER, 32, 260, True)
    f.tex(ax.X(0.052), ax.Y(68), r"\text{noin } 100\,\text{kN}", "middle", COPPER, 32, 260, True)
    return f.svg()


def stop_graph():
    """The page's (t,v) figure with a wider box for its last tick label, so that it does not wrap."""
    svg = page.tv()
    def rep(m):
        if " + t_" not in m[0]: return m[0]
        x, w = float(m[1]), float(m[2])
        return m[0].replace(f'x="{m[1]}"', f'x="{x - w / 4:g}"', 1).replace(f'width="{m[2]}"', f'width="{w * 1.5:g}"', 1)
    return re.sub(r'<foreignObject x="([\d.-]+)" y="[\d.-]+" width="([\d.]+)"(?:(?!</foreignObject>).)*</foreignObject>', rep, svg, flags=re.S)


FIGURES = {"tv": stop_graph, "scale": scale, "vt": speed_graph, "Ft": force_graph, "title": title, "start": start, "speeds": speeds, "stop": stop, "brake": brake_scene, "brake-fbd": brake_fbd,
           "phone": phone, "phone-dims": phone_dims, "tyres": tyres, "crash": crash, "airbag": airbag}
