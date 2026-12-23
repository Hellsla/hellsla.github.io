"""Figures only the lesson slides of fy4-10 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: velocity blue, momentum purple, force red. Arrow lengths are to scale within each figure."""
import importlib.util
import pathlib
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, SAND_LIGHT, SAND, HOT, HOT_LIGHT, COLD, COLD_LIGHT, n
from fbd import VELOCITY

spec = importlib.util.spec_from_file_location("fy410_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)

PURPLE, RED = page.PURPLE, page.RED
glider, track, spring = page.glider, page.track, page.spring


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def vel(f, x, y, L, label=r"\overline{v}", size=34, color=VELOCITY):
    """A velocity (or momentum) arrow from (x, y) of signed length L, its label beyond the tip."""
    f.arrow(x, y, x + L, y, color, 6, 20)
    f.tex(x + L + (10 if L > 0 else -10), y, label, "start" if L > 0 else "end", color, size)


def title():
    f = Fig("kal410-title", 480, "Kaksi tapahtumaa ilmatyynyradalla: törmäyksessä vaunut liikkuvat toisiaan kohti, "
            "räjähdyksen jälkeen vaunut liikkuvat erilleen.", size=34)
    def row(y, key, draw):
        step(f, key, draw)
    def one():
        f.tex(300, 40, r"\text{törmäys: ennen}", "middle", INK, 34, 360)
        track(f, 30, 570, 190)
        glider(f, 150, 190, 120, 70, SAND_LIGHT); glider(f, 450, 190, 120, 70, ALUMINIUM)
        f.arrow(110, 92, 240, 92, VELOCITY, 7, 24); f.arrow(490, 92, 360, 92, VELOCITY, 7, 24)
    def two():
        f.tex(300, 280, r"\text{räjähdys: jälkeen}", "middle", INK, 34, 360)
        track(f, 30, 570, 440)
        glider(f, 150, 440, 120, 70, SAND_LIGHT); glider(f, 450, 440, 120, 70, ALUMINIUM)
        f.arrow(190, 342, 60, 342, VELOCITY, 7, 24); f.arrow(410, 342, 540, 342, VELOCITY, 7, 24)
    step(f, "a", one); step(f, "b", two)
    f.line(30, 232, 570, 232, RULE, 2, "8 7")
    return crop(f.svg(), 20, 10, 560, 456)


def _gliders(fid, label, v2_label=True, tarra=True):
    """Before: equal gliders 0,40 kg, glider 1 at 0,60 m/s, glider 2 at rest."""
    f = Fig(fid, 250, label, size=34)
    y = 210
    track(f, 20, 580, y)
    glider(f, 140, y, 130, 66, SAND_LIGHT, "1"); glider(f, 420, y, 130, 66, ALUMINIUM, "2")
    if tarra:
        f.rect(205, y - 56, 7, 46, IRON); f.rect(348, y - 56, 7, 46, IRON)
    f.arrow(65, 134, 215, 134, VELOCITY, 6, 20)
    f.tex(140, 100, r"0{,}60\,\text{m/s}", "middle", VELOCITY, 34, 220)
    f.tex(420, 100, r"\text{levossa}", "middle", INK, 34, 200)
    f.tex(140, 252, r"0{,}40\,\text{kg}", "middle", INK, 30, 180)
    f.tex(420, 252, r"0{,}40\,\text{kg}", "middle", INK, 30, 180)
    return crop(f.svg(), 10, 68, 580, 208)


def before_tarra():
    return _gliders("kal410-tarra", "Kaksi samanlaista 0,40 kilogramman vaunua ilmatyynyradalla. Vaunu 1 liikkuu 0,60 metriä sekunnissa oikealle, vaunu 2 on levossa. Vaunujen päissä on tarranauhat.")


def poster():
    f = Fig("kal410-poster", 340, "Ilmatyynyradan alkutilanne: vaunu 1 liikkuu kohti levossa olevaa vaunua 2.", size=34)
    y = 230
    track(f, 20, 580, y)
    glider(f, 140, y, 130, 66, SAND_LIGHT, "1"); glider(f, 420, y, 130, 66, ALUMINIUM, "2")
    vel(f, 90, 130, 150, r"\overline{v}_1")
    f.tex(420, 130, r"\overline{v}_2 = \overline{0}", "middle", VELOCITY, 34, 200)
    return f.svg()


def _opt(fid, label, v1, v2):
    """After the collision; velocities to scale (130 units per m/s), a narrow drawing so the four cards stay readable."""
    f = Fig(fid, 330, label, size=38)
    y = 270
    track(f, 8, 312, y)
    for x, num, col in ((100, "1", SAND_LIGHT), (220, "2", ALUMINIUM)):
        glider(f, x, y, 84, 60, col, num)
    spring(f, 142, 178, y - 30, 3, 7)
    for x, v, ly in ((100, v1, 62), (220, v2, 130)):
        text = "0" if v == 0 else f"{abs(v):.2f}".replace(".", "{,}")
        f.tex(x, ly, text + r"\,\text{m/s}", "middle", VELOCITY, 38, 190)
        if v: f.arrow(x, 180, x + 130 * v, 180, VELOCITY, 7, 22)
    return crop(f.svg(), 0, 24, 320, 280)


def opt_together(): return _opt("kal410-ot", "Törmäyksen jälkeen kumpikin vaunu liikkuu oikealle 0,30 metriä sekunnissa.", 0.30, 0.30)
def opt_stop(): return _opt("kal410-os", "Törmäyksen jälkeen vaunu 1 on levossa ja vaunu 2 liikkuu oikealle 0,60 metriä sekunnissa.", 0, 0.60)
def opt_back(): return _opt("kal410-ob", "Törmäyksen jälkeen vaunu 1 liikkuu vasemmalle 0,60 metriä sekunnissa ja vaunu 2 on levossa.", -0.60, 0)
def opt_apart(): return _opt("kal410-oa", "Törmäyksen jälkeen vaunu 1 liikkuu vasemmalle ja vaunu 2 oikealle, kumpikin 0,30 metriä sekunnissa.", -0.30, 0.30)


def widen(svg, factor=2.0):
    """The page figure with wider label boxes (same centre), so that an enlarged label stays on one line."""
    def rep(m):
        x, w = float(m[1]), float(m[3])
        return f'<foreignObject x="{x - w * (factor - 1) / 2:g}" y="{m[2]}" width="{w * factor:g}"'
    return re.sub(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"', rep, svg)


def vuorovaikutus():
    """The page's figure "vuorovaikutus" for the slide: a still, with room between the gliders so that each push arrow's
    tip touches its glider from outside (the teacher's rule for push forces). Equal lengths."""
    f = Fig("kal410-vv", 340, "Kaavakuva, ei mittakaavassa: kaksi ilmatyynyradan vaunua törmäyksen aikana. Punainen voimanuoli F koskee "
            "vaunun 2 vasenta reunaa ja osoittaa oikealle, yhtä pitkä voimanuoli −F koskee vaunun 1 oikeaa reunaa ja osoittaa vasemmalle. "
            "Alhaalla violetit liikemäärien muutokset ovat yhtä pitkät ja vastakkaissuuntaiset.", size=34)
    y, h, x1, x2, L = 172, 96, 190, 410, 150                 # inner faces of gliders 1 and 2, the arrows' length
    track(f, 20, 580, y)
    for x, num, col in ((x1 - 80, "1", SAND_LIGHT), (x2 + 80, "2", ALUMINIUM)):
        glider(f, x, y, 160, h, col)
        f.tex(x, y - h / 2, num, "middle", INK, 34, 60)
    spring(f, x1, x2, y - 49, 5, 9)
    f.arrow(x2 - L, y - 80, x2, y - 80, RED, 6, 20)          # on glider 2: the tip on its left face
    f.arrow(x1 + L, y - 18, x1, y - 18, RED, 6, 20)          # on glider 1: the tip on its right face
    f.tex(x2 - L - 30, y - 80, r"\overline{F}", "middle", RED, 36, 60)
    f.tex(x1 + L + 34, y - 18, r"-\overline{F}", "middle", RED, 36, 68)
    f.tex(300, 22, r"\Delta t", "middle", INK, 36, 80)
    f.line(20, 214, 580, 214, RULE, 2, "6 6")
    f.arrow(300, 240, 170, 240, PURPLE, 6, 20); f.arrow(300, 240, 430, 240, PURPLE, 6, 20)
    f.line(300, 226, 300, 254, INK, 2)
    f.tex(160, 278, r"\Delta\overline{p}_1 = -\overline{F}\,\Delta t", "middle", PURPLE, 34, 280)
    f.tex(440, 278, r"\Delta\overline{p}_2 = \overline{F}\,\Delta t", "middle", PURPLE, 34, 280)
    f.tex(300, 322, r"\Delta\overline{p}_1 + \Delta\overline{p}_2 = \overline{0}", "middle", INK, 34, 420)
    return crop(f.svg(), 10, 0, 580, 346)


def tarra():
    """The page's figure "tarra" with the lower velocity arrow and its label a little higher: the fraction clears the glider."""
    svg = page.tarra()
    def lift(m):
        return f'<g transform="translate(0,-10)">{m[0]}</g>'
    y = 318 - 66
    svg, k1 = re.subn(rf'<line [^>]*y1="{y}" [^>]*/>\s*<path d="M{n(200 + 0.30 * 220)},{y} [^>]*/>', lift, svg)
    svg, k2 = re.subn(r'<foreignObject (?:(?!</foreignObject>).)*tfrac(?:(?!</foreignObject>).)*</foreignObject>', lift, svg, flags=re.S)
    assert k1 == 1 and k2 == 1
    return svg


def tyypit():
    svg = widen(page.tyypit(), 1.7)
    return svg


def signs():
    f = Fig("kal410-signs", 330, "Kaksi vaunua liikkuu toisiaan kohti. Positiivinen suunta on oikealle: vaunun 1 nopeus on positiivinen ja vaunun 2 nopeus negatiivinen.", size=36)
    f.arrow(200, 46, 400, 46, INK, 4, 16)
    f.tex(300, 20, r"\text{positiivinen suunta}", "middle", INK, 30, 360)
    y = 270
    track(f, 20, 580, y)
    glider(f, 140, y, 140, 74, SAND_LIGHT, "1"); glider(f, 460, y, 140, 74, ALUMINIUM, "2")
    f.arrow(90, 160, 240, 160, VELOCITY, 7, 22); f.arrow(510, 160, 410, 160, VELOCITY, 7, 22)
    f.tex(160, 112, r"v_1 > 0", "middle", VELOCITY, 40, 200)
    f.tex(460, 112, r"v_2 < 0", "middle", VELOCITY, 40, 200)
    return crop(f.svg(), 10, 0, 580, 300)


def cars():
    f = Fig("kal410-cars", 300, "Kaksi autoa törmää: törmäyksen aikana puskurit painuvat toisiaan vasten.", size=34)
    y = 230
    f.line(10, y, 590, y, INK, 3)
    def car(x, color, d):
        f.rect(x, y - 80, 200, 52, color, INK, 3, 14)
        f.rect(x + 45, y - 126, 105, 48, color, INK, 3, 16)
        f.rect(x + 58, y - 116, 36, 32, COLD_LIGHT, None, 0, 6); f.rect(x + 102, y - 116, 36, 32, COLD_LIGHT, None, 0, 6)
        for dx in (44, 156):
            f.circle(x + dx, y - 24, 24, INK); f.circle(x + dx, y - 24, 9, ALUMINIUM)
    car(92, HOT, 1); car(308, ALUMINIUM, -1)
    f.rect(292, y - 74, 8, 40, IRON); f.rect(300, y - 74, 8, 40, IRON)
    for dx, dy in ((0, -96), (-26, -108), (26, -108), (0, -122)):
        f.line(300 + dx * 0.4, y + dy + 14, 300 + dx, y + dy - 8, INK, 4)
    return crop(f.svg(), 70, 90, 460, 150)


def _skater(f, x, y, color, h, arm):
    """A skater on the ice, feet at y; arm: +1 reaches right, -1 left."""
    top = y - h
    f.circle(x, top + 22, 22, SAND, INK, 3)
    f.path(f"M{n(x - 22)},{n(top + 48)} h44 l-6,{n(h * 0.34)} h-32 Z", color, INK, 3)
    hip = top + 48 + h * 0.34
    for d in (-1, 1):
        f.line(x + d * 9, hip, x + d * 20, y - 6, INK, 9, cap="round")
        f.line(x + d * 20 - 14, y, x + d * 20 + 14, y, IRON, 5)
    f.line(x + arm * 16, top + 62, x + arm * 58, top + 66, INK, 8, cap="round")


def skaters():
    f = Fig("kal410-skate", 620, "Kaksi luistelijaa jäällä, ennen ja jälkeen työnnön. Ennen työntöä molemmat ovat levossa. Jälkeen 80 kilogramman luistelija liukuu vasemmalle ja 50 kilogramman luistelija oikealle nopeammin.", size=36)
    f.tex(20, 28, r"\text{ennen: levossa}", "start", INK, 34, 340)
    y = 230
    f.rect(0, y + 3, 600, 14, ICE, ICE_EDGE, 2, 3)
    _skater(f, 244, y, COLD, 170, 1); _skater(f, 356, y, HOT, 155, -1)
    f.line(10, 254, 590, 254, RULE, 2, "8 7")
    f.tex(20, 280, r"\text{jälkeen}", "start", INK, 34, 200)
    y = 540
    f.rect(0, y + 3, 600, 14, ICE, ICE_EDGE, 2, 3)
    _skater(f, 180, y, COLD, 170, 1); _skater(f, 420, y, HOT, 155, -1)
    f.tex(180, 590, r"80\,\text{kg}", "middle", INK, 34, 180)
    f.tex(420, 590, r"50\,\text{kg}", "middle", INK, 34, 180)
    # to scale: 100 units per m/s
    f.arrow(430, 368, 430 + 160, 368, VELOCITY, 7, 22)
    f.tex(440, 334, r"1{,}6\,\text{m/s}", "start", VELOCITY, 34, 180)
    def heavy():
        f.arrow(150, 368, 150 - 100, 368, VELOCITY, 7, 22)
        f.tex(100, 334, r"\overline{v}_1'", "middle", VELOCITY, 36, 80)
    step(f, "v", heavy)
    return crop(f.svg(), 0, 0, 600, 616)


def _wagon(f, x, y, w, color, name):
    f.rect(x, y - 82, w, 62, color, INK, 3, 8)
    for dx in (34, w - 34):
        f.circle(x + dx, y - 14, 14, INK); f.circle(x + dx, y - 14, 5, ALUMINIUM)
    f.tex(x + w / 2, y - 51, name, "middle", INK, 34, 80)


def _rail(f, y):
    f.line(0, y, 600, y, IRON, 5)
    for x in range(12, 600, 40): f.line(x, y + 3, x - 8, y + 12, MUTED, 3)


def _wagons_before(f, y):
    _rail(f, y)
    _wagon(f, 20, y, 200, SAND_LIGHT, r"\text{A}"); _wagon(f, 340, y, 150, ALUMINIUM, r"\text{B}")
    # to scale: 100 units per m/s
    f.arrow(60, y - 112, 60 + 150, y - 112, VELOCITY, 7, 22)
    f.tex(60, y - 148, r"1{,}5\,\text{m/s}", "start", VELOCITY, 34, 180)
    f.arrow(380, y - 112, 380 + 50, y - 112, VELOCITY, 7, 22)
    f.tex(380, y - 148, r"0{,}50\,\text{m/s}", "start", VELOCITY, 34, 190)


def wagons():
    f = Fig("kal410-wagons", 240, "Ratapiha ennen kytkeytymistä: vaunu A, 32 000 kilogrammaa, liikkuu 1,5 metriä sekunnissa ja saavuttaa samaan suuntaan 0,50 metriä sekunnissa liikkuvan vaunun B, 18 000 kilogrammaa.", size=34)
    y = 200
    _wagons_before(f, y)
    f.tex(120, 232, r"32\,000\,\text{kg}", "middle", INK, 32, 220)
    f.tex(415, 232, r"18\,000\,\text{kg}", "middle", INK, 32, 220)
    return crop(f.svg(), 0, 28, 600, 228)


def wagons_after():
    f = Fig("kal410-wagonsa", 440, "Ratapiha ennen ja jälkeen kytkeytymisen: ennen A liikkuu 1,5 ja B 0,50 metriä sekunnissa, jälkeen kytketyt vaunut liikkuvat yhdessä samaan suuntaan.", size=34)
    f.tex(10, -14, r"\text{ennen}", "start", INK, 32, 160)
    _wagons_before(f, 200)
    f.line(10, 240, 590, 240, RULE, 2, "8 7")
    f.tex(10, 270, r"\text{jälkeen}", "start", INK, 32, 160)
    y = 410
    _rail(f, y)
    _wagon(f, 130, y, 200, SAND_LIGHT, r"\text{A}"); _wagon(f, 340, y, 150, ALUMINIUM, r"\text{B}")
    f.line(330, y - 51, 340, y - 51, INK, 8)
    def v():
        f.arrow(240, y - 112, 240 + 114, y - 112, VELOCITY, 7, 22)
        f.tex(364, y - 112, r"\overline{v}'", "start", VELOCITY, 40, 80)
    step(f, "ans", v)
    return crop(f.svg(), 0, -40, 600, 468)


def head_on():
    f = Fig("kal410-head", 330, "Ilmatyynyradalla 0,50 kilogramman vaunu liikkuu oikealle 0,40 metriä sekunnissa ja 0,30 kilogramman vaunu vasemmalle 0,60 metriä sekunnissa.", size=34)
    f.arrow(220, 56, 380, 56, INK, 4, 16)
    f.tex(300, 14, r"\text{positiivinen suunta}", "middle", INK, 30, 360)
    y = 250
    track(f, 20, 580, y)
    glider(f, 140, y, 150, 74, SAND_LIGHT, "1"); glider(f, 460, y, 110, 74, ALUMINIUM, "2")
    # to scale: 250 units per m/s
    f.arrow(90, 150, 190, 150, VELOCITY, 7, 22); f.arrow(520, 150, 370, 150, VELOCITY, 7, 22)
    f.tex(150, 108, r"0{,}40\,\text{m/s}", "middle", VELOCITY, 34, 200)
    f.tex(445, 108, r"0{,}60\,\text{m/s}", "middle", VELOCITY, 34, 200)
    f.tex(140, 298, r"0{,}50\,\text{kg}", "middle", INK, 34, 200)
    f.tex(460, 298, r"0{,}30\,\text{kg}", "middle", INK, 34, 200)
    return crop(f.svg(), 10, -8, 580, 332)


FIGURES = {"title": title, "before-tarra": before_tarra, "poster": poster, "signs": signs,
           "cars": cars, "opt-together": opt_together, "opt-stop": opt_stop, "opt-back": opt_back, "opt-apart": opt_apart,
           "vuorovaikutus": vuorovaikutus, "tarra": tarra, "tyypit": tyypit, "skaters": skaters, "wagons": wagons, "wagons-after": wagons_after, "head-on": head_on}
