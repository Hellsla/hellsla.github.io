"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams: velocity blue, momentum purple, force red; arrow lengths follow the quoted values."""
import importlib.util
import pathlib
import re
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, COLD_LIGHT
from fbd import FBD, FORCE, VELOCITY

PURPLE = "#7048e8"
CART, CART_EDGE = "#76aad6", "#1e4a74"


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def track(f, y, x1=20, x2=580):
    f.rect(x1, y, x2 - x1, 14, ALUMINIUM, METAL_EDGE, 2)


def cart(f, x, y, w=120, h=56):
    """A cart standing on a track whose top is at y; x is its left end."""
    f.rect(x, y - h - 14, w, h, CART, CART_EDGE, 2.5, 8)
    for cx in (x + 24, x + w - 24):
        f.circle(cx, y - 13, 13, INK); f.circle(cx, y - 13, 5, ALUMINIUM)


def bumper(f, x, y, soft):
    """A bumper on the wall at x (its wall end at x + 70): a hard steel block or a thick soft foam block."""
    f.rect(x + 70, y - 100, 24, 114, "#cfc8b8", INK, 2.5)
    if soft:
        f.rect(x, y - 82, 70, 54, SAND_LIGHT, INK, 2.5, 4)
        for k in range(1, 5):
            f.line(x + 14 * k, y - 78, x + 14 * k, y - 32, SAND, 3)
    else:
        f.rect(x + 46, y - 82, 24, 54, IRON, INK, 2.5, 2)


def cart_start():
    f = Fig("kal49-cart", 300, "Laboratoriokärry liikkuu oikealle kitkattomalla radalla kohti seinän puskuria.", size=30)
    f.rect(0, 0, 600, 300, "#f7f3ec", None, 0, 14)
    track(f, 220)
    cart(f, 80, 220, 160, 74)
    bumper(f, 466, 220, False)
    f.arrow(100, 98, 250, 98, VELOCITY, 7, 22)
    f.tex(268, 98, r"\overline{v}", "start", VELOCITY, 40)
    f.arrow(230, 270, 370, 270, INK, 2.5, 14); f.tex(382, 270, "+x", "start")
    return f.svg()


def two_bumpers():
    f = Fig("kal49-two", 440, "Kaksi samanlaista kärryä liikkuu samalla nopeudella kohti puskuria: ylempi kohti kovaa, alempi kohti pehmeää puskuria.", size=34)
    for y, soft, name in ((170, False, r"\text{kova}"), (390, True, r"\text{pehmeä}")):
        track(f, y)
        cart(f, 70, y, 140, 66)
        bumper(f, 466, y, soft)
        f.arrow(230, y - 48, 370, y - 48, VELOCITY, 7, 22)
        f.tex(300, y - 82, r"\overline{v}", "middle", VELOCITY, 42)
        f.tex(505, y - 130, name, "middle", INK, 34)
    return f.svg()


def momentum():
    """Two equal carts (same mass), one to the right and one to the left at half the speed: v and p with the same sign."""
    f = Fig("kal49-mom", 470, "Kaksi samanlaista kärryä: toinen liikkuu oikealle, toinen vasemmalle puolella vauhdilla. Liikemäärän nuoli on nopeuden suuntainen ja verrannollinen nopeuteen.", size=36)
    for y, x0, d, ln, sgn in ((200, 40, 1, 200, r"p > 0"), (390, 440, -1, 100, r"p < 0")):
        track(f, y)
        cart(f, x0, y, 120, 66)
        xs = x0 + 130 if d > 0 else x0 - 10
        f.arrow(xs, y - 70, xs + d * ln, y - 70, VELOCITY, 7, 22)
        f.arrow(xs, y - 30, xs + d * ln * 1.2, y - 30, PURPLE, 9, 26)
        f.tex(xs + d * (ln / 2), y - 106, r"\overline{v}", "middle", VELOCITY, 44, 60)
        f.tex(xs + d * ln * 1.2 + d * 14, y - 30, r"\overline{p}", "start" if d > 0 else "end", PURPLE, 44)
        f.tex(520 if d > 0 else 80, y - 108, sgn, "middle", PURPLE, 36, 130)
    f.arrow(200, 445, 390, 445, INK, 3, 16); f.tex(404, 445, "+x", "start")
    return f.svg()


def balls():
    """Football and bowling ball with equal momenta (9,0 kg·m/s); the speeds (12 px per m/s) come on a click."""
    f = Fig("kal49-balls", 460, "Jalkapallolla (0,45 kg) ja keilapallolla (6,0 kg) on yhtä suuri liikemäärä: violetit nuolet ovat yhtä pitkät. Nopeudet 20 ja 1,5 metriä sekunnissa paljastetaan.", size=34)
    for y, kind, r, m in ((120, "j", 34, r"0{,}45\,\text{kg}"), (330, "k", 56, r"6{,}0\,\text{kg}")):
        x = 100
        if kind == "j":
            f.circle(x, y, r, WHITE, INK, 3)
            f.path(f"M{x},{y - 13} L{x + 12},{y - 4} L{x + 8},{y + 11} L{x - 8},{y + 11} L{x - 12},{y - 4} Z", INK)
        else:
            f.circle(x, y, r, IRON, INK, 3)
            for dx, dy in ((-14, -20), (7, -24), (-1, -3)):
                f.circle(x + dx, y + dy, 6, INK)
        f.tex(x, y + r + 28, m, "middle")
        f.arrow(190, y + 16, 190 + 9 * 16, y + 16, PURPLE, 9, 26)
        f.tex(350, y + 16, r"p = 9{,}0\,\text{kg}\cdot\text{m/s}", "start", PURPLE, 32, 250)
    def speeds():
        for y, v, t in ((120, 20, r"v = 20\,\text{m/s}"), (330, 1.5, r"v = 1{,}5\,\text{m/s}")):
            f.arrow(190, y - 30, 190 + v * 12, y - 30, VELOCITY, 6, 18 if v > 5 else 12)
            f.tex(190 + v * 12 + 14, y - 34, t, "start", VELOCITY, 32, 210)
    step(f, "v", speeds)
    return crop(f.svg(), 20, 50, 590, 400)


def push():
    """A 2,0 kg cart pushed by 4,0 N for 0,50 s: v0 = 1,0 m/s before, v = 2,0 m/s after (arrows 110 px per 1 m/s)."""
    f = Fig("kal49-push", 430, "Kärryä, jonka massa on 2,0 kilogrammaa, työnnetään 0,50 sekuntia: ennen työntöä nopeus on 1,0 ja jälkeen 2,0 metriä sekunnissa. Jälkimmäinen nopeusnuoli on kaksi kertaa niin pitkä.", size=34)
    for y, v, lab, name in ((170, 1.0, r"v_0 = 1{,}0\,\text{m/s}", r"\text{ennen}"), (370, 2.0, r"v = 2{,}0\,\text{m/s}", r"\text{jälkeen}")):
        track(f, y)
        cart(f, 60, y, 140, 66)
        f.tex(130, y - 114, name, "middle")
        f.arrow(214, y - 50, 214 + 140 * v, y - 50, VELOCITY, 7, 22)
        f.tex(230, y - 98, lab, "start", VELOCITY, 34, 260)
    f.arrow(180, 410, 390, 410, INK, 3, 16); f.tex(404, 410, "+x", "start")
    return f.svg()


def push_fbd():
    f = Fig("kal49-pushf", 440, "Voimakuvio: kärryyn vaikuttavat paino alaspäin, radan tukivoima ylöspäin ja työntövoima oikealle. Paino ja tukivoima ovat yhtä pitkät.", size=34)
    s = 8
    d = FBD(f, scale=s, body=(300, 230, 160, 90), a_dir=(1, 0))
    d.force("G", (0, -19.6), (300, 230), kind="gravity", lab=(34, -20))
    d.force("N", (0, 19.6), (340, 275), kind="normal", surface=0, lab=(34, 0))
    d.force("F", (4.0, 0), (220, 230), kind="other", lab=(-58, 0))       # the tail on the pushed face
    d.draw()
    return crop(f.svg(), 150, 80, 360, 320)


def _racket(f, cx, cy):
    f.line(cx - 44, cy + 80, cx - 12, cy + 44, INK, 12, cap="round")
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="30" ry="48" fill="none" stroke="#c92a2a" stroke-width="8" transform="rotate(12 {cx} {cy})"/>')
    for dx in (-14, 0, 14):
        f.line(cx + dx, cy - 40, cx + dx - 8, cy + 40, MUTED, 1.5)


def _ball(f, x, y):
    f.circle(x, y, 24, "#d9ed4a", INK, 3)
    f.path(f"M{x - 16},{y - 16} q18,16 0,34", "none", WHITE, 3)


def tennis():
    """Before and after the hit: speeds 25 m/s toward the racket, 35 m/s away (6 px per m/s); + is the way it leaves."""
    f = Fig("kal49-tennis", 520, "Tennispallo ennen lyöntiä liikkuu kohti mailaa nopeudella 25 metriä sekunnissa ja lyönnin jälkeen päinvastaiseen suuntaan 35 metriä sekunnissa. Positiivinen suunta on lähtösuunta, oikealle.", size=38)
    f.tex(10, 30, r"\text{ennen}", "start", INK, 38, 160)
    f.tex(10, 250, r"\text{jälkeen}", "start", INK, 38, 190)
    _racket(f, 70, 130)
    _ball(f, 330, 130)
    f.arrow(296, 130, 296 - 25 * 6, 130, VELOCITY, 8, 26)
    f.tex(225, 76, r"25\,\text{m/s}", "middle", VELOCITY, 40, 190)
    _racket(f, 70, 360)
    _ball(f, 150, 360)
    f.arrow(186, 360, 186 + 35 * 6, 360, VELOCITY, 8, 26)
    f.tex(290, 306, r"35\,\text{m/s}", "middle", VELOCITY, 40, 190)
    f.arrow(160, 476, 330, 476, INK, 3, 16); f.tex(344, 476, "+x", "start", INK, 38, 70)
    return crop(f.svg(), 0, 0, 440, 510)


def tennis_solution():
    """The moment of the hit (racket on the ball) above the ball's force diagram: only the racket's force, weight neglected."""
    f = Fig("kal49-tsol", 520, "Ylhäällä maila osuu palloon. Alla voimakuvio: palloon vaikuttaa vain mailan voima oikealle, lähtösuuntaan.", size=38)
    _racket(f, 190, 120)
    _ball(f, 244, 120)
    f.arrow(300, 120, 420, 120, INK, 3, 16); f.tex(434, 120, "+x", "start", INK, 38, 70)
    f.tex(320, 260, r"\text{voimakuvio}", "middle", INK, 38, 260)
    d = FBD(f, scale=1.0, body=(320, 390, 130, 130), a_dir=(1, 0))
    d.force("F_ka", (170, 0), (255, 390), kind="other", tex=r"\overline{F}_\text{ka}", lab=(24, -38))
    d.draw()
    return crop(f.svg(), 50, 50, 450, 420)


def wall():
    """A ball to the wall and straight back with the same speed: equal blue arrows; + toward the wall."""
    f = Fig("kal49-wall", 440, "Pallo liikkuu kohti seinää nopeudella 5,0 metriä sekunnissa ja kimpoaa takaisin yhtä suurella vauhdilla. Positiivinen suunta on kohti seinää.", size=34)
    f.rect(500, 20, 40, 350, "#cfc8b8", INK, 2.5)
    for y, name in ((130, r"\text{ennen}"), (300, r"\text{jälkeen}")):
        f.circle(460, y, 36, WHITE, INK, 3)
        f.path(f"M460,{y - 14} L473,{y - 4} L468,{y + 12} L452,{y + 12} L447,{y - 4} Z", INK)
        f.tex(60, y - 68, name, "start")
    f.arrow(200, 130, 400, 130, VELOCITY, 8, 26); f.tex(300, 84, r"5{,}0\,\text{m/s}", "middle", VELOCITY, 38, 180)
    f.arrow(400, 300, 200, 300, VELOCITY, 8, 26); f.tex(300, 254, r"5{,}0\,\text{m/s}", "middle", VELOCITY, 38, 180)
    f.arrow(200, 405, 390, 405, INK, 3, 16); f.tex(404, 405, "+x", "start")
    return f.svg()


def kick():
    """A kick's force as a triangle: peak 800 N at 5 ms, over at 10 ms (the area is not shaded)."""
    f = Fig("kal49-kick", 340, "Kuvaaja mittakaavassa: potkun voima ajan funktiona. Voima kasvaa tasaisesti nollasta 800 newtoniin 5 millisekunnissa ja pienenee tasaisesti nollaan hetkellä 10 millisekuntia.")
    ax = Axes(f, (100, 286), (478, 52), x=(0, 12), y=(0, 1000), xticks=[0, 2, 4, 6, 8, 10, 12], yticks=list(range(0, 1001, 200)),
              xlabel=r"t\ (\text{ms})", ylabel=r"F\ (\text{N})")
    ax.line([(0, 0), (5, 800), (10, 0)], FORCE, 3)
    return f.svg()


def _page():
    spec = importlib.util.spec_from_file_location("fy49_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The chapter's high jumper, cut to the jumper, bar and mat."""
    # without the dashed flight path: it runs below the jumper and does not match the jump
    svg, count = re.subn(r'<path [^>]*stroke-dasharray="10 9"[^>]*/>', "", _page().hero())
    assert count == 1
    return crop(svg, 370, 20, 570, 590)


def bounce():
    """The page's bounce figure with a wider box for its last label, so that it does not wrap."""
    svg = _page().kimpoaminen()
    m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\overline\{I\} = )', svg, re.S)
    assert m
    x, w = float(m[1]), float(m[3])
    svg = svg[:m.start()] + f'<foreignObject x="{x + w / 2 - 80:g}" y="{m[2]}" width="160"' + svg[m.end():]
    return crop(svg, 30, 8, 556, 304)


FIGURES = {"title": title, "bounce": bounce, "cart": cart_start, "two-bumpers": two_bumpers, "momentum": momentum, "balls": balls, "push": push,
           "push-fbd": push_fbd, "tennis": tennis, "tennis-sol": tennis_solution, "wall": wall, "kick": kick}
