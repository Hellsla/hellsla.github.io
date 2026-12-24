"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py). Situation pictures carry no force arrows; forces are in the force diagrams only."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, GLASS, METAL_EDGE, IRON, SAND_LIGHT, HOT, HOT_LIGHT, COLD
from fbd import FBD, VELOCITY

SKIN, MITT, ROPE, WOOD = "#f3d2b3", "#3a4350", "#a97a35", "#a97a35"
g = 9.81


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def page():
    spec = importlib.util.spec_from_file_location("fy45_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def ice(f, x1, x2, y, h=34, snow=False):
    f.rect(x1, y, x2 - x1, h, GLASS if snow else ICE, None, 0, 6)
    f.line(x1, y, x2, y, METAL_EDGE if snow else ICE_EDGE, 4, cap="round")


def sled(f, x, y, w=190):
    """A plastic sled seen from the side, front to the right, standing on the line y. Returns the front and rear top points."""
    h = 58; top = y - h
    f.path(f"M{x - w / 2},{top + 8} Q{x - w / 2 - 4},{y} {x - w / 2 + 24},{y} H{x + w / 2 - 34} Q{x + w / 2 + 12},{y} {x + w / 2 + 16},{top - 8} "
           f"L{x + w / 2 - 6},{top - 8} Q{x + w / 2 - 16},{top + 16} {x + w / 2 - 44},{top + 16} H{x - w / 2 + 20} L{x - w / 2 + 16},{top} Z", HOT, INK, 3)
    f.path(f"M{x - w / 2 + 22},{top + 32} H{x + w / 2 - 48}", stroke=HOT_LIGHT, w=5, extra='stroke-linecap="round"')
    return (x + w / 2 + 6, top - 6), (x - w / 2 + 14, top + 2)


def mitt(f, x, y):
    f.circle(x, y, 14, MITT, INK, 2)


def pulled(f, x, y, al=35, L=180):
    front, _ = sled(f, x, y)
    hx, hy = front[0] + L * math.cos(math.radians(al)), front[1] - L * math.sin(math.radians(al))
    f.line(*front, hx, hy, ROPE, 6, cap="round"); mitt(f, hx, hy)
    return front, (hx, hy)


def pushed(f, x, y, al=40, L=170):
    _, rear = sled(f, x, y)
    hx, hy = rear[0] - L * math.cos(math.radians(al)), rear[1] - L * math.sin(math.radians(al))
    f.line(*rear, hx, hy, IRON, 9, cap="round"); mitt(f, hx, hy)
    return rear, (hx, hy)


def motion(f, x, y, L=110, label=True):
    FBD(f, 1).motion(r"\overline{v}", (1, 0), (x, y), L)


def title():
    """The force diagram of a pulled sled: the arrows appear one at a time."""
    f = Fig("kal45-title", 470, "Pulkan voimakuvio: pulkka suorakulmiona, paino alas, tukivoima ylös, narun voima vaakasuoraan eteenpäin ja kitka taaksepäin.", size=34, width=500)
    cx, cy, w, h = 230, 240, 200, 80
    G, T, Fm = 118.0, 80.0, 30.0        # a horizontal pull, so N = G: the next slide asks about an oblique one
    N = G
    s = 1.55
    forces = [("G", (0, -G), (cx, cy), "gravity", dict(lab=(34, -6))),
              ("N", (0, N), (cx + 30, cy + h / 2), "normal", dict(surface=0, lab=(-32, 8))),
              ("T", (T, 0), (cx + w / 2, cy), "tension", dict(rope=(1, 0), lab=(-4, -26))),
              ("F_mu", (-Fm, 0), (cx - w / 2, cy + h / 2), "friction", dict(surface=0, lab=(-10, -28)))]
    check = FBD(Fig("kal45-chk", 470, "x"), s, body=(cx, cy, w, h), a_dir=(1, 0))
    for sym, vec, at, kind, kw in forces:
        check.force(sym, vec, at, kind, **kw)
    check.draw()
    f.rect(cx - w / 2, cy - h / 2, w, h, "#f6f1e6", INK, 3)
    for sym, vec, at, kind, kw in forces:
        d = FBD(f, s, body=(cx, cy, w, h), draw_body=False, wrong="one arrow per step; the whole set is checked above")
        d.force(sym, vec, at, kind, **kw)
        step(f, sym, lambda: d.draw())
    return crop(f.svg(), 20, 50, 460, 400)


def pull_push():
    """The simulation's poster: the two situations, no forces."""
    f = Fig("kal45-poster", 560, "Kaksi tilannekuvaa: pulkkaa vedetään narusta vinosti ylöspäin, ja pulkkaa työnnetään kahvasta vinosti alaspäin.", size=34, width=900)
    f.tex(450, 40, r"\text{veto narusta}", "middle", MUTED, 34, 360)
    ice(f, 40, 860, 240)
    pulled(f, 370, 240)
    f.tex(620, 330, r"\text{työntö kahvasta}", "middle", MUTED, 34, 360)
    ice(f, 40, 860, 520)
    pushed(f, 500, 520)
    return f.svg()


def interact():
    f = Fig("kal45-inter", 420, "Tilannekuva: pulkkaa vedetään lumella narusta vinosti ylöspäin, ja pulkka liikkuu oikealle.", size=34)
    ice(f, 10, 590, 300, 60, snow=True)
    front, hand = pulled(f, 220, 300)
    f.tex(hand[0] - 20, hand[1] - 40, r"\text{naru}", "middle", INK, 34, 120)
    f.tex(300, 334, r"\text{lumi}", "middle", INK, 34, 120)
    f.tex(300, 400, r"\text{Maa}", "middle", INK, 34, 120)
    motion(f, 140, 190, 110)
    return crop(f.svg(), 0, 90, 600, 330)


def puck():
    f = Fig("kal45-puck", 260, "Tilannekuva: jääkiekko liukuu jäällä tasaisella nopeudella oikealle.", size=40)
    ice(f, 20, 580, 190, 50)
    f.rect(200, 140, 170, 50, INK, INK, 2, 12)
    f.line(210, 154, 360, 154, MUTED, 3)
    motion(f, 250, 95, 190)
    return crop(f.svg(), 10, 45, 580, 205)


def puck_fbd():
    f = Fig("kal45-puckf", 380, "Kiekon voimakuvio: paino alas ja tukivoima ylös, yhtä pitkät.", size=38)
    cx, cy, w, h = 300, 190, 170, 70
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, 0))
    d.force("G", (0, -130), (cx, cy), "gravity", lab=(30, -6))
    d.force("N", (0, 130), (cx + 40, cy + h / 2), "normal", surface=0, lab=(32, 8))
    d.draw()
    return crop(f.svg(), 120, 40, 360, 300)


def push_sled():
    f = Fig("kal45-push", 420, "Tilannekuva: pulkkaa työnnetään jäällä kahvasta vinosti alaspäin, ja pulkka liikkuu oikealle.", size=34)
    ice(f, 10, 590, 330, 50)
    rear, hand = pushed(f, 340, 330, 40, 190)
    f.tex(hand[0] + 6, hand[1] - 38, r"\text{kahva}", "middle", INK, 34, 130)
    motion(f, 370, 220, 120)
    return crop(f.svg(), 40, 80, 540, 310)


def push_fbd():
    f = Fig("kal45-pushf", 440, "Pulkan voimakuvio työnnössä: paino alas, tukivoima ylös ja painoa pidempi, kahvan voima vinosti alas eteenpäin takayläkulmaan.", size=36)
    cx, cy, w, h = 330, 220, 170, 70
    al = math.radians(40); G, F = 100.0, 70.0
    d = FBD(f, 1.35, body=(cx, cy, w, h), a_dir=(1, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -8))
    d.force("N", (0, G + F * math.sin(al)), (cx + 40, cy + h / 2), "normal", surface=0, lab=(32, 8))
    d.force("F", (F * math.cos(al), -F * math.sin(al)), (cx - w / 2, cy - h / 2), "applied", push=True, lab=(-22, -10))
    d.draw()
    return crop(f.svg(), 140, 30, 300, 350)


def components():
    """The page's component figure without the two formulas (they are on the slide as text)."""
    svg = page().komponentit()
    svg, k = re.subn(r'<foreignObject x="3[89]\d[^>]*>(?:(?!</foreignObject>).)*</foreignObject>', "", svg)
    assert k == 2, k
    return crop(svg, 30, 55, 290, 230)


def directions():
    """The page's direction figure with two labels moved off their arrows (larger on the slide than on the page)."""
    m = page()

    class Attached(m.FBD):
        """The page draws the ceiling's N as an outside arrow; on the slide it starts on the body (teacher, B 815)."""
        def force(self, *a, **kw):
            if kw.get("push"): kw.update(push=False, lab=(-24, -4))
            return super().force(*a, **kw)

    m.FBD = Attached
    svg = m.suunnat()
    for text, dx, dy in ((r"\overline{F}_{\mu}", 16, 10), (r"\overline{F}_\text{noste}", 24, -4),
                         (r"\text{lamppu}", 30, 0), (r"\text{heliumpallo}", 40, 0)):
        text = figlib.translate(text)     # the subscript is a word (noste) in Finnish, b in English
        m = [m for m in re.finditer(r'<foreignObject x="([\d.]+)" y="([\d.]+)"(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S) if text in m[0]]
        assert len(m) == 1, (text, len(m))
        a = m[0]
        moved = a[0].replace(f'x="{a[1]}" y="{a[2]}"', f'x="{float(a[1]) + dx:g}" y="{float(a[2]) + dy:g}"', 1)
        svg = svg[:a.start()] + moved + svg[a.end():]
    return svg


def doubled():
    """The error: the force and both of its components drawn as solid forces."""
    f = Fig("kal45-double", 420, "Virheellinen voimakuvio: narun voiman T lisäksi sen komponentit on piirretty erillisinä voimina yhtenäisillä nuolilla.", size=36)
    cx, cy, w, h = 210, 230, 160, 64
    al = math.radians(35); T = 150.0; P = (cx + w / 2, cy - h / 2)
    d = FBD(f, 1.2, body=(cx, cy, w, h), wrong="the force and its components drawn as three forces (the error to find)")
    d.force("T", (T * math.cos(al), T * math.sin(al)), P, "tension", rope=(math.cos(al), math.sin(al)), lab=(20, -12))
    d.force("T_x", (T * math.cos(al), 0), P, "other", lab=(4, 32))
    d.force("T_y", (0, T * math.sin(al)), P, "other", lab=(-34, 0))
    d.draw()
    return crop(f.svg(), 110, 60, 390, 236)


def dashed():
    f = Fig("kal45-dashed", 420, "Oikein piirretty: narun voima T yhtenäisellä nuolella ja sen komponentit katkoviivoilla.", size=36)
    cx, cy, w, h = 210, 230, 160, 64
    al = math.radians(35); T = 150.0; P = (cx + w / 2, cy - h / 2)
    d = FBD(f, 1.2, body=(cx, cy, w, h))
    d.force("T", (T * math.cos(al), T * math.sin(al)), P, "tension", rope=(math.cos(al), math.sin(al)), lab=(20, -12))
    d.component("T_x", "T", (1, 0), lab=(4, 32)); d.component("T_y", "T", (0, 1), lab=(-34, 0))
    d.draw()
    return crop(f.svg(), 110, 60, 390, 236)


def example():
    f = Fig("kal45-ex", 420, "Tilannekuva: 12 kilogramman pulkkaa vedetään lumella narulla, joka on 35 asteen kulmassa vaakatasoon nähden.", size=36)
    ice(f, 10, 590, 330, 50, snow=True)
    front, hand = pulled(f, 200, 330, 35, 230)
    f.line(front[0], front[1], front[0] + 150, front[1], MUTED, 2.5, "8 6")
    r = 80; a = math.radians(35)
    f.path(f"M{front[0] + r},{front[1]} A{r},{r} 0 0 0 {front[0] + r * math.cos(a):.1f},{front[1] - r * math.sin(a):.1f}", "none", INK, 2.5)
    f.tex(front[0] + 130, front[1] - 30, r"35^\circ", "middle", INK, 36, 110)
    f.tex(200, 232, r"12\,\text{kg}", "middle", INK, 36, 150)
    f.tex(hand[0] - 110, hand[1] - 20, r"T = 80\,\text{N}", "middle", INK, 36, 220)
    motion(f, 100, 180, 110)
    return crop(f.svg(), 60, 80, 500, 300)


def example_fbd():
    """The worked example's force diagram (the page's data), drawn larger for the slide."""
    f = Fig("kal45-exf", 460, "Pulkan voimakuvio: paino alas, tukivoima ylös ja painoa lyhyempi, narun voima T vinosti ylös eteenpäin katkoviivakomponentteineen ja kitka taaksepäin. Akselit: x oikealle, y ylös.", size=38)
    cx, cy, w, h = 250, 230, 180, 70
    al = math.radians(35); m, T, Fm = 12.0, 80.0, 30.0
    G = m * g; N = G - T * math.sin(al)
    d = FBD(f, 1.8, body=(cx, cy, w, h), m=m, a=((T * math.cos(al) - Fm) / m, 0))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(34, -10))
    d.force("N", (0, N), (cx + 34, cy + h / 2), "normal", surface=0, lab=(-30, 0))
    d.force("T", (T * math.cos(al), T * math.sin(al)), (cx + w / 2, cy - h / 2), "tension", rope=(math.cos(al), math.sin(al)), lab=(26, -12))
    d.force("F_mu", (-Fm, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, lab=(-20, -34))
    d.component("T_x", "T", (1, 0), lab=(8, 34)); d.component("T_y", "T", (0, 1), lab=(38, -2))
    d.draw()
    for x2, y2, name, lx, ly in ((110, 440, "x", 134, 440), (50, 380, "y", 50, 350)):
        f.arrow(50, 440, x2, y2, MUTED, 3, 12); f.tex(lx, ly, name, "middle", MUTED, 38)
    return crop(f.svg(), 20, 60, 560, 410)


def three():
    """Three sleds on ice: the situation is revealed first, the force diagram under each with the answer."""
    f = Fig("kal45-three", 520, "Kolme tilannetta jäällä: pulkka lepää, sitä vedetään vinosti ylöspäin ja työnnetään vinosti alaspäin. Alla kunkin voimakuvio.", size=34, width=1500)
    al = math.radians(35); G = 90.0
    for x, name in ((250, "levossa"), (750, "veto ylöspäin"), (1250, "työntö alaspäin")):
        f.tex(x, 0, r"\text{%s}" % name, "middle", INK, 36, 400)
        ice(f, x - 220, x + 220, 170, 24)
    sled(f, 250, 170, 150)
    pulled(f, 690, 170, 35, 100)
    pushed(f, 1310, 170, 35, 100)
    f.line(500, 10, 500, 510, RULE, 2, "8 8"); f.line(1000, 10, 1000, 510, RULE, 2, "8 8")
    for x, kind, rel in ((250, "rest", r"N = G"), (750, "pull", r"N < G"), (1250, "push", r"N > G")):
        cx, cy, w, h = x, 330, 180, 90
        F = 0 if kind == "rest" else 60.0
        Fy = F * math.sin(al) * (1 if kind == "pull" else -1)
        d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, 0) if kind == "rest" else (1, 0))
        d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -8))
        d.force("N", (0, G - Fy), (cx - 40, cy + h / 2), "normal", surface=0, lab=(-28, -2) if kind == "push" else (-28, 28))
        if kind == "pull":
            d.force("T", (F * math.cos(al), F * math.sin(al)), (cx + w / 2, cy - h / 2), "tension", rope=(math.cos(al), math.sin(al)), lab=(20, -10))
        if kind == "push":
            d.force("F", (F * math.cos(al), -F * math.sin(al)), (cx - w / 2, cy - h / 2), "applied", push=True, lab=(-20, -10))

        def draw(d=d, x=x, rel=rel):
            d.draw()
            f.tex(x, 485, rel, "middle", INK, 40, 220)
        step(f, "s", draw)
    return crop(f.svg(), 0, -30, 1500, 550)


def option(name):
    """The page's prediction options for the slide: the force diagram without the ground line (only the chosen body and
    the forces), and the lift's N label clear of the body."""
    m = page()

    class Clear(m.FBD):
        def force(self, *a, **kw):
            if name.startswith("hissi") and a and a[0] == "N": kw.update(lab=(-32, 6))
            return super().force(*a, **kw)

    m.FBD = Clear
    m.ground = lambda *a, **kw: None
    return getattr(m, name.replace("-", "_"))()


FIGURES = {**{k: (lambda k=k: option(k)) for k in ("opt-normal-equal", "opt-normal-less", "opt-normal-more", "opt-normal-half",
                                                  "hissi-a", "hissi-b", "hissi-c", "hissi-d")},
           "title": title, "pull-push": pull_push, "interact": interact, "puck": puck, "puck-fbd": puck_fbd, "push": push_sled,
           "push-fbd": push_fbd, "directions": directions, "components": components, "doubled": doubled, "dashed": dashed, "example": example, "ex-fbd": example_fbd, "three": three}
