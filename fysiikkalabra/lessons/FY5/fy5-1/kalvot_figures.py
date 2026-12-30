"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The wrench, the arrows and the
right-angle mark are the page figures' own (figures.py): force red, the line of action dashed, the arm r in ink."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, IRON, RULE, RULE_LIGHT, SAND_LIGHT, SAND, GRAIN, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, GOOD_LIGHT, n

_spec = importlib.util.spec_from_file_location("fy51_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FORCE = page.FORCE


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def dim(f, x0, x1, y, tex, below=True, w=200):
    """A dimension line from x0 to x1 with its label."""
    f.line(x0, y, x1, y, INK, 2.5)
    for x in (x0, x1): f.line(x, y - 11, x, y + 11, INK, 2.5)
    f.tex((x0 + x1) / 2, y + (32 if below else -30), tex, "middle", INK, None, w)


def title(still=False):
    """still: every part drawn at once, as the poster under the simulation (no reveal steps to click through)."""
    f = Fig("kal-still" if still else "kal-title", 520, "Kiintoavain mutterin ympärillä: voima vetää vartta, voiman varsi r on akselin etäisyys vaikutussuorasta, ja mutteri kiertyy vastapäivään.", size=34)
    O, L = (130, 340), 300
    end = (O[0] + L, O[1])
    page.wrench(f, O, L + 8, 0, 30, gid="kal-still-steel" if still else "kal-title-steel")
    f.circle(end[0], end[1], 6, INK)
    def F():
        page.dashed(f, (end[0], end[1] + 80), (end[0], 40), MUTED, 2.5)
        page.force(f, end, (end[0], end[1] - 230), 9, 30)
        f.tex(end[0] + 20, end[1] - 200, r"\overline{F}", "start", FORCE, 48)
    def r():
        dim(f, O[0], end[0], O[1] + 75, "r")
    def M():
        page.turn(f, O, 110, 25, 155, INK, 7, 28)
        f.tex(O[0], O[1] - 165, "M", "middle", INK, 48)
    for key, draw in (("F", F), ("r", r), ("M", M)):
        if still: draw()
        else: step(f, key, draw)
    return crop(f.svg(), 25, 40, 490, 450)


def _angle(al):
    def draw():
        f = Fig(f"kal-al{al}", 360, f"Avainta vedetään voimalla, joka on {al} asteen kulmassa varren jatkeeseen nähden.", size=40)
        O, L = (110, 220), 120
        end = (O[0] + L, O[1])
        page.dashed(f, end, (end[0] + 100, end[1]), MUTED, 3)
        page.wrench(f, O, L + 8, 0, 26, gid=f"kal-al{al}-steel")
        tip = page.P(end, al, 105)
        page.force(f, end, tip, 9, 32)
        f.circle(end[0], end[1], 7, INK)
        if al:
            a = page.P(end, 0, 52); b = page.P(end, al, 52)
            f.path(f"M{n(a[0])},{n(a[1])} A52,52 0 0 0 {n(b[0])},{n(b[1])}", "none", INK, 2.5)
        f.tex(205, 312, r"\alpha = %d^\circ" % al, "middle", INK, 46, 270)
        return crop(f.svg(), 68, 90, 275, 265)
    return draw


def door():
    """The page's figure fy5-1/ovi with F3's tip touching the door's end (a push from outside, teacher B 820)."""
    orig, gap = page.force, 4.5                       # the page's tip stops 6 units short of the end; the stroke is 1,25 wide

    def f3(f, a, b, *args):
        if a[1] == b[1] == 250: a, b = (a[0] - gap, a[1]), (b[0] - gap, b[1])
        orig(f, a, b, *args)
    page.force = f3
    try: return page.door_hinge_view()
    finally: page.force = orig


def door_arms():
    f = Fig("kal-door", 470, "Ovi ylhäältä: kolme yhtä suurta voimaa. F1 vaikuttaa kahvan puolella, F2 lähellä saranaa ja F3 oven päässä oven suuntaisesti.", size=34)
    hx, y, D = 70, 190, 360
    f.rect(16, y - 40, 34, 100, RULE_LIGHT, INK, 2)
    f.rect(hx, y - 9, D, 18, SAND, GRAIN, 2.5, 3)
    page.dashed(f, (hx, y), (hx + D + 10, y), MUTED, 2.5)
    f.circle(hx, y, 13, IRON, INK, 2.5)
    x1, x2 = hx + 330, hx + 90
    for x, name in ((x1, "1"), (x2, "2")):
        page.force(f, (x, y - 9), (x, y - 119), 7, 24)
        f.tex(x + 14, y - 100, r"\overline{F}_%s" % name, "start", FORCE, 40)
    page.force(f, (hx + D + 111.5, y), (hx + D + 1.5, y), 7, 24)       # the tip touches the door's end (B 820)
    f.tex(hx + D + 70, y - 34, r"\overline{F}_3", "middle", FORCE, 40)
    def r1():
        dim(f, hx, x1, y + 140, "r_1")
    def r2():
        dim(f, hx, x2, y + 62, "r_2")
    def r3():
        f.tex(hx + D + 80, y + 45, "r_3 = 0", "middle", INK, 40, 190)
    step(f, "r1", r1); step(f, "r2", r2); step(f, "r3", r3)
    return crop(f.svg(), 8, 55, 592, 340)


def perp():
    f = Fig("kal-perp", 420, "Voima kohtisuorassa avaimen vartta vastaan: voiman varsi r on sama kuin otekohdan etäisyys d.", size=36)
    O, L = (110, 260), 330
    end = (O[0] + L, O[1])
    page.dashed(f, (end[0], end[1] + 100), (end[0], 40), MUTED, 2.5)
    page.wrench(f, O, L + 8, 0, 28, gid="kal-perp-steel")
    page.force(f, end, (end[0], end[1] - 170), 8, 28)
    f.circle(end[0], end[1], 6, INK)
    f.tex(end[0] + 20, end[1] - 140, r"\overline{F}", "start", FORCE, 46)
    page.right_angle(f, (end[0], end[1]), (-1, 0), (0, -1), 24)
    dim(f, O[0], end[0], O[1] + 80, "r = d", w=240)
    return crop(f.svg(), 60, 45, 460, 345)


def nut_situation():
    """The worked example: hand 0,35 m from the nut's axis, 240 N at 65° to the handle's extension."""
    f = Fig("kal-nut", 460, "Kiintoavain mutterissa: käsi tarttuu varteen 0,35 metrin päässä akselista ja vetää 240 newtonin voimalla 65 asteen kulmassa varren jatkeeseen nähden.", size=36)
    O, L, al = (100, 270), 300, 65
    end = (O[0] + L, O[1])
    page.dashed(f, end, (end[0] + 130, end[1]), MUTED, 2.5)
    page.wrench(f, O, L + 8, 0, 28, gid="kal-nut-steel")
    tip = page.P(end, al, 180)
    page.force(f, end, tip, 8, 28)
    f.circle(end[0], end[1], 7, INK)
    f.tex(tip[0] + 18, tip[1] + 14, r"240\,\text{N}", "start", FORCE, None, 180)
    a = page.P(end, 0, 56); b = page.P(end, al, 56)
    f.path(f"M{n(a[0])},{n(a[1])} A56,56 0 0 0 {n(b[0])},{n(b[1])}", "none", INK, 2.5)
    f.tex(end[0] + 66, end[1] - 38, r"65^\circ", "start", INK, None, 120)
    dim(f, O[0], end[0], O[1] + 75, r"0{,}35\,\text{m}")
    f.tex(O[0], O[1] - 62, "O", "middle")
    return crop(f.svg(), 50, 70, 550, 330)


def _child(f, x, y, shirt):
    f.path(f"M{x - 22},{y} q0,-70 22,-70 q22,0 22,70 Z", shirt, INK, 2.5)
    f.circle(x, y - 92, 24, SAND_LIGHT, INK, 2.5)


def seesaw():
    f = Fig("kal-seesaw", 460, "Keinulauta, jonka keskellä on akseli. Aino, 25 kilogrammaa, istuu 1,8 metrin päässä akselista vasemmalla ja Eetu, 32 kilogrammaa, 1,5 metrin päässä oikealla.", size=32)
    cx, y, s = 300, 230, 130
    xa, xe = cx - 1.8 * s, cx + 1.5 * s
    f.path(f"M{cx},{y + 10} l-52,90 h104 Z", IRON, INK, 2.5)
    f.line(20, y + 100, 580, y + 100, INK, 4)
    f.rect(36, y - 8, 528, 18, SAND, GRAIN, 2.5, 4)
    _child(f, xa, y - 8, COLD_LIGHT); _child(f, xe, y - 8, HEAT_LIGHT)
    f.circle(cx, y + 1, 9, INK)
    f.tex(xa, y - 150, r"25\,\text{kg}", "middle", INK, None, 160)
    f.tex(xe, y - 150, r"32\,\text{kg}", "middle", INK, None, 160)
    f.tex(xa, y + 40, r"\text{Aino}", "middle", INK, None, 120)
    f.tex(xe, y + 40, r"\text{Eetu}", "middle", INK, None, 120)
    dim(f, xa, cx, y + 140, r"1{,}8\,\text{m}")
    dim(f, cx, xe, y + 140, r"1{,}5\,\text{m}")
    return crop(f.svg(), 10, 50, 580, 370)


def seesaw_forces():
    f = Fig("kal-seesawf", 470, "Lasten painot laudan päissä: Ainon paino kiertää vastapäivään ja Eetun paino myötäpäivään.", size=36)
    cx, y, s = 300, 160, 130
    xa, xe = cx - 1.8 * s, cx + 1.5 * s
    f.rect(36, y - 9, 528, 18, SAND, GRAIN, 2.5, 4)
    f.circle(cx, y, 11, IRON, INK, 2.5)
    k = 0.56                                             # one scale for both forces: figure units per newton
    for x, G, name, dx, anchor in ((xa, 25 * 9.81, "A", 16, "start"), (xe, 32 * 9.81, "E", -16, "end")):
        page.force(f, (x, y), (x, y + k * G), 8, 28)
        f.circle(x, y, 6, INK)
        f.tex(x + dx, y + 110, r"\overline{G}_\text{%s}" % name, anchor, FORCE, None, 110)
    dim(f, xa, cx, y - 55, r"1{,}8\,\text{m}", below=False)
    dim(f, cx, xe, y - 55, r"1{,}5\,\text{m}", below=False)
    f.tex(cx, y + 56, r"\text{akseli}", "middle", INK, None, 160)
    return crop(f.svg(), 20, 45, 560, 320)


def suunta():
    """The page's sign figure with the labels M > 0 and M < 0 wide enough to stay on one line at the slide's text size."""
    svg = page.suunta()
    for x in (re.findall(r'<foreignObject [^>]*>(?:(?!</foreignObject>).)*?M (?:&gt;|&lt;|>|<) 0(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S)):
        svg = svg.replace(x, re.sub(r'width="[\d.]+"', 'width="150"', x, count=1))
    return svg


def kulma():
    """The page's figure fy5-1/kulma without its formula: the slide's own text reveals r = d sin α as a later step."""
    svg, k = re.subn(r"<foreignObject (?:(?!</foreignObject>).)*?d(?:\\,)?\\sin(?:(?!</foreignObject>).)*</foreignObject>", "", page.FIGURES["kulma"](), flags=re.S)
    assert k == 1, k
    return svg


def two_wrenches():
    f = Fig("kal-two", 520, "Lyhyt ja pitkä kiintoavain mutterissa; kummankin päähän on piirretty voimanuoli F, ja alla on mittajana.", size=36)
    for y, L, tag in ((160, 170, r"r"), (390, 340, r"2r")):
        O = (90, y); end = (O[0] + L, y)
        page.wrench(f, O, L + 8, 0, 28, gid=f"kal-two-{L}")
        page.force(f, end, (end[0], y - 110), 8, 28)
        f.circle(end[0], y, 6, INK)
        f.tex(end[0] + 18, y - 90, r"\overline{F}", "start", FORCE, 46)
        dim(f, O[0], end[0], y + 58, tag)
    return crop(f.svg(), 40, 30, 450, 470)


FIGURES = {"title": title, "title-still": lambda: title(still=True), "al0": _angle(0), "al30": _angle(30), "al90": _angle(90), "al150": _angle(150), "door": door, "door-arms": door_arms,
           "perp": perp, "nut": nut_situation, "seesaw": seesaw, "seesaw-forces": seesaw_forces, "two-wrenches": two_wrenches, "suunta": suunta, "kulma": kulma}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["two-wrenches"] = _pad(FIGURES["two-wrenches"], b=8)
