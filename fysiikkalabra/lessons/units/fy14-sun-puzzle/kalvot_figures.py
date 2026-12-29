"""Pictures of the slide deck of fy14-sun-puzzle (work queue 120.2): new drawings beside the page's own figures. Facts and numbers are
the page's own. Gravity red and starting at the body; energy flowing out orange."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, HEAT, COLD, MUTED, WHITE

_spec = importlib.util.spec_from_file_location("fy14sp_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
SUN, SUN_EDGE, CORE, COAL, ROCK = "#ffd43b", "#e8a317", "#fff3bf", "#3b3b3b", "#c99a5b"


def tex(f, x, y, s, size=40, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def ring(f, x, y, r, colour, w, dash):
    f.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-dasharray="{dash}"/>')


def sun(f, x, y, r, fill=SUN):
    f.circle(x, y, r * 1.18, "#ffe8a3")
    f.circle(x, y, r, fill, SUN_EDGE, 5)


def rays(f, x, y, r0, r1, n=8, turn=0.0, colour=HEAT):
    for k in range(n):
        a = turn + 2 * math.pi * k / n
        arrow(f, x + r0 * math.cos(a), y + r0 * math.sin(a), x + r1 * math.cos(a), y + r1 * math.sin(a), colour, 8, 26)


def lumps(f, x, y, r):
    f.circle(x, y, r, COAL, INK, 4)
    for k in range(60):
        a, d = k * 2.4, r * .88 * math.sqrt((k + .5) / 60)
        cx, cy, s = x + d * math.cos(a), y + d * math.sin(a), r * .1
        f.path(f"M{cx - s:.0f},{cy:.0f} l{s * .7:.0f},{-s:.0f} l{s:.0f},{s * .3:.0f} l{s * .1:.0f},{s:.0f} l{-s * 1.2:.0f},{s * .3:.0f} Z", "#555555" if k % 3 else "#6b6b6b")


def flame(f, x, y, s):
    f.path(f"M{x},{y} c{-s},{-s * .2} {-s * .7},{-s * 1.2} {-s * .1},{-s * 1.9} c{0},{s * .7} {s * .45},{s * .5} {s * .35},{-s * .1} c{s * .8},{s * .8} {s * .7},{s * 1.8} {-s * .25},{s * 2} Z", HEAT)
    f.path(f"M{x},{y} c{-s * .45},{-s * .1} {-s * .3},{-s * .7} {s * .05},{-s} c{s * .5},{s * .45} {s * .3},{s} {-s * .05},{s} Z", SUN)


def coal():
    f = Fig("fy14sp-kv-coal", 460, "A Sun made of coal: a ball of black lumps with flames on top, giving off energy in all directions. A question mark asks how long it lasts.", width=1100)
    for k, dx in enumerate((-100, -40, 30, 95)): flame(f, 420 + dx * .8, 138 + abs(dx) * .3, 34)
    rays(f, 420, 250, 150, 205, 8, math.pi / 8)
    lumps(f, 420, 250, 125)
    tex(f, 920, 130, r"L = 3.83 \cdot 10^{26}\,\text{W}", 42, w=460)
    tex(f, 920, 260, r"t = \,?", 76, w=300, h=120)
    return f.svg()


def anthracite():
    f = Fig("fy14sp-kv-anth", 500, "A lump of coal burning. Mass of the Sun, heat of combustion of anthracite and the luminosity of the Sun are given.", width=700)
    flame(f, 350, 170, 80)
    f.path("M180,270 l60,-90 l110,-20 l120,40 l40,90 l-80,50 l-190,-5 Z", COAL, INK, 4)
    f.path("M240,180 l80,70 l150,-50 M320,250 l-10,80", "none", "#6b6b6b", 5)
    tex(f, 350, 390, r"M = 1.99 \cdot 10^{30}\,\text{kg}", 44, w=600)
    tex(f, 350, 460, r"q = 32.5\,\text{MJ/kg}", 44, w=600)
    return f.svg()


def shrink():
    f = Fig("fy14sp-kv-shr", 440, "The Sun slowly shrinking: a dashed outline shows the earlier, larger size; red gravity arrows start at the surface and point to the centre; heat flows out. Beside it a falling stone warms the ground.", width=1100)
    ring(f, 330, 220, 190, MUTED, 4, "14 10")
    sun(f, 330, 220, 130)
    for k in range(4):
        a = math.pi / 2 * k
        arrow(f, 330 + 130 * math.cos(a), 220 + 130 * math.sin(a), 330 + 55 * math.cos(a), 220 + 55 * math.sin(a), HOT, 10, 30)
    rays(f, 330, 220, 165, 215, 4, math.pi / 4)
    f.rect(660, 370, 380, 40, ROCK, INK, 3)
    f.path("M800,90 l55,-15 l35,35 l-20,50 l-55,5 l-30,-35 Z", "#8d8d8d", INK, 4)
    arrow(f, 840, 130, 840, 290, HOT, 10, 30)
    for x in (770, 850, 930): f.path(f"M{x},362 q-14,-16 0,-30 q14,-14 0,-30", "none", HEAT, 7)
    tex(f, 560, 60, r"\text{heat}", 40, HEAT, w=140)
    return f.svg()


def cliff():
    f = Fig("fy14sp-kv-lim", 420, "Two time bars: Kelvin's limit of about 20 million years is a short bar; the time geologists and biologists needed, hundreds of millions of years, is many times longer.", width=1100)
    for x, c in enumerate(("#e9c98a", "#c99a5b", "#a97a35", "#8a6a45")):
        f.rect(40, 70 + x * 70, 190, 70, c, INK, 3)
    cx, cy = 135, 245
    f.path("M" + " L".join(f"{cx + 1.5 * math.exp(.17 * a * .12 * 10) * math.cos(a * .12 * 10):.1f},{cy + .62 * 1.5 * math.exp(.17 * a * .12 * 10) * math.sin(a * .12 * 10):.1f}" for a in range(17)), "none", WHITE, 4)
    f.rect(290, 100, 70, 80, HEAT, INK, 3)
    tex(f, 680, 140, r"\text{Kelvin: about 20 million years}", 40, w=620)
    f.add('<g class="f" data-f="g1">')
    f.rect(290, 260, 780, 80, COLD, INK, 3)
    tex(f, 680, 385, r"\text{rocks and life: hundreds of millions}", 40, w=780)
    f.add("</g>")
    return f.svg()


def opt_shrink():
    f = Fig("fy14sp-kv-o1", 320, "A shrinking Sun with arrows pointing inward.", width=360)
    ring(f, 180, 160, 140, MUTED, 4, "12 9"); sun(f, 180, 160, 80)
    for k in range(4):
        a = math.pi / 2 * k
        arrow(f, 180 + 138 * math.cos(a), 160 + 138 * math.sin(a), 180 + 96 * math.cos(a), 160 + 96 * math.sin(a), INK, 8, 24)
    return f.svg()


def opt_cool():
    f = Fig("fy14sp-kv-o2", 320, "A glowing ball that slowly cools, with a thermometer.", width=360)
    sun(f, 150, 160, 100, "#ff922b")
    for x in (110, 160, 210): f.path(f"M{x - 20},52 q-12,-13 0,-24 q12,-11 0,-24", "none", HEAT, 6)
    f.rect(295, 60, 30, 170, WHITE, INK, 4, 15); f.circle(310, 240, 34, HOT, INK, 4); f.rect(303, 140, 14, 90, HOT)
    arrow(f, 345, 90, 345, 190, COLD, 8, 24)
    return f.svg()


def nucleons(f, x, y, r=34, kinds="pnpn"):
    for k, (dx, dy) in enumerate(((-r * .75, 0), (r * .75, 0), (0, -r * .8), (0, r * .8))):
        f.circle(x + dx, y + dy, r, "#c2255c" if kinds[k] == "p" else "#868e96", WHITE, 3)


def opt_nuclear():
    f = Fig("fy14sp-kv-o3", 320, "A nucleus of four particles sending out energy.", width=360)
    rays(f, 180, 160, 85, 150, 8, math.pi / 8)
    nucleons(f, 180, 160, 38)
    return f.svg()


def balance():
    f = Fig("fy14sp-kv-bal", 440, "A beam balance. Four hydrogen atoms on the left pan weigh more than one helium atom on the right pan, so the left side is lower.", width=900)
    f.path("M450,150 L395,400 L505,400 Z", "#adb5bd", INK, 4)
    f.line(160, 215, 740, 85, INK, 14)
    f.circle(450, 150, 16, INK)
    for x, y in ((160, 215), (740, 85)):
        f.line(x, y, x - 100, y + 110, INK, 3); f.line(x, y, x + 100, y + 110, INK, 3)
        f.path(f"M{x - 130},{y + 110} q130,60 260,0 Z", "#ced4da", INK, 4)
    for dx in (-78, -26, 26, 78): f.circle(160 + dx, 300, 25, "#c2255c", WHITE, 3)
    nucleons(f, 740, 165, 26)
    tex(f, 160, 405, r"4 \cdot m(^{1}\text{H})", 46, w=300)
    tex(f, 740, 285, r"m(^{4}\text{He})", 46, w=300)
    return f.svg()


def core():
    f = Fig("fy14sp-kv-core", 460, "The Sun cut open: a small hot core in the middle, about 10 percent of the mass, where hydrogen is turned into helium, and the large outer layers around it.", width=900)
    sun(f, 280, 230, 190)
    f.circle(280, 230, 105, CORE, HEAT, 8)
    tex(f, 280, 230, r"\text{H} \to \text{He}", 38, w=200)
    f.line(350, 300, 540, 350, INK, 4)
    tex(f, 730, 360, r"\text{core: } 10\,\% \text{ of } M", 40, w=360)
    rays(f, 280, 230, 228, 275, 3, -math.pi / 6 - .4)
    tex(f, 720, 90, r"M = 1.99 \cdot 10^{30}\,\text{kg}", 36, w=320)
    tex(f, 720, 160, r"L = 3.83 \cdot 10^{26}\,\text{W}", 36, w=320)
    return f.svg()


def loss():
    f = Fig("fy14sp-kv-loss", 420, "The Sun sending energy out in all directions; a one-second clock. How much mass leaves as energy in that second?", width=1100)
    sun(f, 340, 210, 120)
    rays(f, 340, 210, 150, 205, 10)
    f.circle(690, 160, 95, WHITE, INK, 8); f.line(690, 160, 690, 90, INK, 8); f.line(690, 160, 730, 190, INK, 8)
    tex(f, 690, 290, r"1\,\text{s}", 50, w=200)
    tex(f, 950, 160, r"\Delta m = \,?", 60, w=300, h=100)
    tex(f, 860, 385, r"L = 3.83 \cdot 10^{26}\,\text{W}", 42, w=460)
    return f.svg()


def whole():
    f = Fig("fy14sp-kv-all", 420, "The whole Sun marked as fuel: the student's estimate t equals M c squared over L gives 1.5 times ten to the 13 years.", width=1100)
    sun(f, 280, 210, 165)
    ring(f, 280, 210, 165, HOT, 10, "22 14")
    tex(f, 280, 210, r"\text{all of } M\,?", 52, w=320)
    tex(f, 760, 150, r"t = \dfrac{Mc^2}{L}", 70, w=420, h=170)
    tex(f, 760, 310, r"= 1.5 \cdot 10^{13}\,\text{years}", 50, w=520)
    return f.svg()


def giant():
    f = Fig("fy14sp-kv-rg", 440, "The Sun now, with a core of hydrogen fuel, and in about 5 billion years as a much larger red giant with an exhausted core but hydrogen left in the outer layers. Not to scale.", width=1100)
    sun(f, 190, 220, 80); f.circle(190, 220, 32, CORE, HEAT, 6)
    f.add('<g class="f" data-f="g1">')
    arrow(f, 330, 220, 560, 220, INK, 8, 28)
    tex(f, 445, 175, r"5 \cdot 10^{9}\,\text{a}", 40, w=260)
    f.circle(780, 220, 200, "#ff8787", "#c92a2a", 6)
    f.circle(780, 220, 45, "#adb5bd", INK, 4)
    tex(f, 780, 120, r"\text{hydrogen left}", 40, w=320)
    tex(f, 780, 305, r"\text{core: used up}", 36, w=320)
    f.add("</g>")
    tex(f, 190, 360, r"\text{now}", 40, w=200)
    tex(f, 1040, 420, r"\text{not to scale}", 28, MUTED, w=200, h=40)
    return f.svg()


def photo(name, w, h, label):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw


def estimates():
    """The page's own chart; on a slide its labels stay on one line."""
    return page.FIGURES["estimates"]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


FIGURES = {"coal": coal, "anthracite": anthracite, "shrink": shrink, "limits": cliff, "opt_shrink": opt_shrink, "opt_cool": opt_cool,
           "opt_nuclear": opt_nuclear, "balance": balance, "core": core, "loss": loss, "whole": whole, "giant": giant,
           "estimates": estimates,
           "eddington": photo("eddington", 1164, 1600, "Black-and-white portrait photograph of Arthur Eddington, a man in a suit and tie.")}
