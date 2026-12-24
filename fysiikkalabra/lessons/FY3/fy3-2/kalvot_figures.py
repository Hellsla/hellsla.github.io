"""Figures only the lesson slides of fy3-2 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: force red, motion and distance muted or ink."""
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, SAND, SAND_LIGHT, IRON, METAL_EDGE, ALUMINIUM, COLD_LIGHT, HEAT, HEAT_LIGHT, fi
from fbd import FBD, FORCE, dashed_arrow


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def page_module():
    spec = importlib.util.spec_from_file_location("fy32_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def page_figure(name, wider=2.0):
    """The page's figure with wider label boxes about the same anchor, so that an enlarged label stays on one line."""
    svg = page_module().FIGURES[name]()

    def widen(m):
        x, w, just = float(m[1]), float(m[3]), m[5]
        new = w * wider + 20
        x -= (new - w) * {"center": 0.5, "flex-end": 1}.get(just, 0)
        return f'<foreignObject x="{x:g}" y="{m[2]}" width="{new:g}"{m[4]}justify-content:{just}'
    return re.sub(r'<foreignObject x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)"(.*?)justify-content:([\w-]+)', widen, svg)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def ground(f, x1, x2, y):
    f.line(x1, y, x2, y, INK, 4)
    for x in range(int(x1) + 14, int(x2), 30):
        f.line(x, y + 3, x - 14, y + 18, MUTED, 2)


def crate(f, x, y, w=110, h=90):
    """x, y: top left corner."""
    f.rect(x, y, w, h, SAND, INK, 3, 5)
    f.rect(x + 12, y + 12, w - 24, h - 24, SAND_LIGHT, INK, 2)
    f.line(x + 12, y + 12, x + w - 12, y + h - 12, INK, 2)


def dim(f, x1, x2, y, tex, size=42, w=None):
    f.line(x1, y, x2, y, INK, 2.5)
    for x in (x1, x2):
        f.line(x, y - 13, x, y + 13, INK, 2.5)
    f.tex((x1 + x2) / 2, y + 36, tex, "middle", INK, size, w)


def person(f, x, y, hand=None, color=INK):
    """A simple standing figure, x its centre line, y the floor; hand: where the arms reach."""
    f.circle(x, y - 172, 24, SAND_LIGHT, color, 4)
    f.line(x, y - 148, x, y - 70, color, 9, cap="round")
    f.line(x, y - 70, x - 28, y, color, 9, cap="round")
    f.line(x, y - 70, x + 28, y, color, 9, cap="round")
    if hand:
        f.line(x, y - 128, hand[0], hand[1], color, 8, cap="round")


def title():
    f = Fig("k32-title", 460, "Laatikkoa vedetään lattialla: voima F on liikkeen suuntainen ja matka on s.", size=40)
    ground(f, 40, 560, 300)
    f.rect(70, 190, 130, 108, "none", MUTED, 2.5, 5, 'stroke-dasharray="9 8"')
    crate(f, 310, 190, 130, 108)
    def F():
        f.arrow(442, 244, 576, 244, FORCE, 9, 30)
        f.tex(522, 200, r"\overline{F}", "middle", FORCE, 46)
    def s():
        dim(f, 135, 375, 340, "s", 46)
    def W():
        f.tex(300, 90, r"W = F\,s", "middle", INK, 46, 300)
    step(f, "F", F); step(f, "s", s); step(f, "W", W)
    return crop(f.svg(), 30, 40, 570, 380)


def _opt(fid, label, caption):
    f = Fig(fid, 380, label, size=40, width=420)
    ground(f, 20, 400, 290)
    f.tex(210, 345, r"\text{%s}" % caption, "middle", INK, 40, 410)
    return f


def opt_hold():
    f = _opt("k32-oa", "Henkilö pitää kirjaa paikallaan ojennetulla kädellä.", "kirja paikallaan")
    person(f, 150, 290, (252, 160))
    f.rect(232, 130, 90, 30, "#c0563a", INK, 3, 4)
    f.arrow(277, 145, 277, 45, FORCE, 8, 26)
    return f.svg()


def opt_carry():
    f = _opt("k32-ob", "Henkilö kantaa reppua vaakasuoraan.", "reppu käytävällä")
    person(f, 190, 290, (224, 205))
    f.rect(112, 140, 64, 88, SAND, INK, 3, 16)
    f.arrow(144, 160, 144, 50, FORCE, 8, 26)
    f.arrow(250, 250, 385, 250, MUTED, 5, 22)
    return f.svg()


def opt_lift():
    f = _opt("k32-oc", "Henkilö nostaa laatikkoa ylöspäin.", "laatikko ylös")
    person(f, 130, 290, (222, 180))
    crate(f, 200, 145, 100, 80)
    f.arrow(250, 160, 250, 45, FORCE, 8, 26)
    f.arrow(345, 250, 345, 110, MUTED, 5, 22)
    return f.svg()


def opt_wall():
    f = _opt("k32-od", "Henkilö työntää seinää, joka ei liiku.", "seinä ei liiku")
    f.rect(300, 40, 70, 248, ALUMINIUM, INK, 3)
    for y in range(80, 280, 40):
        f.line(300, y, 370, y, METAL_EDGE, 2)
    person(f, 160, 290, (298, 162))
    f.arrow(205, 162, 300, 162, FORCE, 8, 26)
    return f.svg()


def component():
    f = Fig("k32-comp", 400, "Voima vetää laatikkoa vinosti ylöspäin; voimalla on siirtymän suuntainen komponentti.", size=40)
    ground(f, 30, 570, 300)
    crate(f, 90, 210, 130, 90)
    f.arrow(220, 235, 420, 100, FORCE, 9, 30)
    f.tex(385, 80, r"\overline{F}", "end", FORCE, 46)
    dashed_arrow(f, 220, 235, 420, 235, FORCE, 4)
    f.line(420, 108, 420, 228, MUTED, 2, "7 6")
    f.tex(365, 270, r"\text{komponentti}", "middle", INK, 34, 260)
    f.arrow(150, 355, 430, 355, INK, 4, 22)
    f.tex(450, 355, r"\text{siirtymä}", "start", INK, 36, 160)
    return crop(f.svg(), 20, 40, 610, 345)


def double():
    f = Fig("k32-double", 460, "Sama 60 newtonin voima vetää laatikkoa ensin 10 metriä ja sitten 20 metriä.", size=38)
    for y, x2, tex in ((150, 250, r"10\,\text{m}"), (355, 430, r"20\,\text{m}")):
        ground(f, 20, 590, y)
        f.rect(30, y - 72, 80, 70, "none", MUTED, 2.5, 4, 'stroke-dasharray="8 7"')
        crate(f, x2 - 40, y - 72, 80, 70)
        f.arrow(x2 + 42, y - 36, x2 + 140, y - 36, FORCE, 8, 26)
        dim(f, 70, x2, y + 34, tex, 38, 150)
    f.tex(345, 60, r"60\,\text{N}", "middle", FORCE, 40, 140)
    return crop(f.svg(), 10, 30, 590, 420)


def spring():
    f = Fig("k32-spring", 420, "Jousta venytetään 20 senttimetriä: venyttävä voima F osoittaa venytyksen suuntaan.", size=40)
    f.rect(30, 70, 30, 270, ALUMINIUM, INK, 3)
    def coil(y, x2, color):
        x1, turns = 60, 10
        d = f"M{x1},{y} h20 " + " ".join(f"l{(x2 - x1 - 40) / turns / 2:g},{-28 if k % 2 == 0 else 28}" + f" l{(x2 - x1 - 40) / turns / 2:g},{28 if k % 2 == 0 else -28}" for k in range(turns)) + " h20"
        f.path(d, "none", color, 5)
    coil(130, 280, MUTED)
    f.circle(280, 130, 10, MUTED)
    coil(260, 420, INK)
    f.circle(420, 260, 11, INK)
    f.arrow(432, 260, 560, 260, FORCE, 9, 30)
    f.tex(505, 215, r"\overline{F}", "middle", FORCE, 46)
    f.line(280, 145, 280, 345, MUTED, 2, "7 6")
    f.line(420, 275, 420, 345, MUTED, 2, "7 6")
    dim(f, 280, 420, 335, r"20\,\text{cm}", 40, 170)
    return crop(f.svg(), 20, 60, 560, 350)


def lift():
    """Lifting at constant speed: the page's lift figure without its column of formulas."""
    f = Fig("k32-lift", 340, "Laatikko nostetaan tasaisella nopeudella korkeudelle h. Nostovoima F osoittaa ylös ja paino G alas, "
            "ja nuolet ovat yhtä pitkät.", size=36, width=420)
    ground(f, 20, 400, 290)
    page_module().backpack(f, 155, 90)
    f.arrow(195, 77, 195, 8, FORCE, 7, 24)
    f.tex(212, 34, r"\overline{F}", "start", FORCE, 40, 90)
    f.arrow(195, 170, 195, 240, FORCE, 7, 24)
    f.tex(212, 210, r"\overline{G}", "start", FORCE, 40, 90)
    f.arrow(105, 270, 105, 130, MUTED, 4, 20)
    f.tex(92, 200, r"\text{liike}", "end", INK, 34, 110)
    f.line(245, 170, 345, 170, MUTED, 2, "7 6")
    f.line(245, 290, 345, 290, MUTED, 2, "7 6")
    f.arrow(320, 230, 320, 170, INK, 3, 16); f.arrow(320, 230, 320, 290, INK, 3, 16)
    f.tex(336, 230, "h", "start", INK, 40, 50)
    return crop(f.svg(), 0, 0, 420, 315)


def graph():
    f = Fig("k32-graph", 500, "(s,F)-kuvaaja: voima kasvaa suoraviivaisesti nollasta 40 newtoniin matkalla 0–0,20 metriä; "
            "kolmion pinta-ala on työ.", size=34)
    ax = Axes(f, (100, 420), (440, 90), x=(0, 0.25), y=(0, 50), xticks=[0.10, 0.20], yticks=[20, 40],
              xlabel=r"s\ (\text{m})", ylabel=r"F\ (\text{N})", grid=False, xfmt=lambda v: fi(v, 2), yfmt=lambda v: fi(v))
    ax.area([(0, 0), (0.2, 40), (0.2, 0)], HEAT_LIGHT, 0.6)
    ax.guide(0.2, 40)
    ax.line([(0, 0), (0.2, 40)], HEAT, 5)
    ax.point(0.2, 40, HEAT)
    f.tex(ax.X(0.14), ax.Y(9), "W", "middle", INK, 44, 80)
    return crop(f.svg(), 25, 45, 540, 430)


def clocks():
    f = Fig("k32-clocks", 460, "Sama veto, 60 newtonia ja 10 metriä, tehdään 5 sekunnissa tai 20 sekunnissa.", size=40)
    for cx, frac, tex in ((160, 0.25, r"5\,\text{s}"), (440, 1.0, r"20\,\text{s}")):
        f.circle(cx, 130, 95, WHITE, INK, 6)
        if frac < 1:
            f.path(f"M{cx},130 L{cx},48 A82,82 0 0 1 {cx + 82},130 Z", HEAT_LIGHT)
        else:
            f.circle(cx, 130, 82, HEAT_LIGHT)
        f.line(cx, 130, cx + (75 if frac < 1 else 0), 130 if frac < 1 else 55, INK, 6, cap="round")
        f.circle(cx, 130, 9, INK)
        f.tex(cx, 265, tex, "middle", INK, 46, 180)
    ground(f, 30, 570, 400)
    crate(f, 90, 318, 100, 80)
    f.arrow(192, 358, 310, 358, FORCE, 8, 26)
    f.tex(330, 345, r"60\,\text{N},\ 10\,\text{m}", "start", INK, 40, 260)
    return crop(f.svg(), 30, 20, 560, 405)


def stairs():
    f = Fig("k32-stairs", 440, "Samat portaat kävellen ja juosten: sama nousukorkeus h, eri aika.", size=40)
    pts, x, y = "M40,400", 40, 400
    for _ in range(6):
        pts += f" v-48 h70"; x += 70; y -= 48
    f.path(pts + f" V400 Z", ALUMINIUM, INK, 3)
    person(f, 145, 304, (175, 200), MUTED)
    person(f, 355, 160, (400, 20))
    for k in range(3):
        f.line(280, 40 + 24 * k, 320, 40 + 24 * k, INK, 4)
    f.line(470, 112, 560, 112, MUTED, 2, "7 6")
    f.line(470, 400, 560, 400, MUTED, 2, "7 6")
    f.arrow(530, 256, 530, 112, INK, 3, 18); f.arrow(530, 256, 530, 400, INK, 3, 18)
    f.tex(548, 256, "h", "start", INK, 46)
    return crop(f.svg(), 25, -40, 570, 460)


def forces():
    f = Fig("k32-forces", 440, "Voimakuvio: tasaisella vauhdilla vedettävään laatikkoon vaikuttavat paino G alas, lattian tukivoima N "
            "ylös, vetävä voima F liikkeen suuntaan ja kitka liikettä vastaan.", size=40)
    d = FBD(f, scale=1.0, body=(300, 210, 140, 100), a_dir=(0, 0))
    d.force("G", (0, -130), (300, 210), kind="gravity", tex=r"\overline{G}")
    d.force("N", (0, 130), (330, 260), kind="normal", surface=0, tex=r"\overline{N}")
    d.force("F", (150, 0), (370, 210), kind="applied", tex=r"\overline{F}")
    d.force("F_mu", (-150, 0), (230, 260), kind="friction", surface=0, tex=r"\overline{F}_\mu")
    d.draw()
    f.arrow(230, 405, 390, 405, MUTED, 5, 22)
    f.tex(405, 405, r"\text{liike}", "start", INK, 36, 120)
    return f.svg()


def _stepped(draw, keys):
    """The page's figure with the named labels revealed by the slide's steps (keys: label source text -> step)."""
    orig = figlib.Fig.tex

    def tex(self, x, y, s, *a, **k):
        if s in keys: self.add(f'<g class="f" data-f="{keys[s]}">')
        orig(self, x, y, s, *a, **k)
        if s in keys: self.add("</g>")
    figlib.Fig.tex = tex
    try: svg = draw()
    finally: figlib.Fig.tex = orig
    first = "".join(f'<g class="f" data-f="{k}"></g>' for k in sorted(set(keys.values())))
    return re.sub(r"(<svg\b[^>]*>)", lambda m: m[1] + first, svg, count=1)


FIGURES = {"carry-lift": lambda: page_figure("carry-lift"), "joule": lambda: _stepped(lambda: page_figure("joule", 1.6), {r"\text{vesi lämpenee}": "g1", r"\text{työ} \to \text{sisäenergia}": "g2"}),
           "work-graphs": lambda: page_figure("work-graphs", 1.6), "lift": lift, "graph": graph, "title": title, "opt-hold": opt_hold, "opt-carry": opt_carry, "opt-lift": opt_lift, "opt-wall": opt_wall,
           "component": component, "double": double, "spring": spring, "clocks": clocks, "stairs": stairs, "forces": forces}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


def _longer(name, left, right):
    """Room for "motion" at the edge, only where the word for "liike" is longer (checked when the figure is drawn)."""
    draw = FIGURES[name]
    return lambda: _padded(draw, left, 0, right, 0)() if figlib.TEXTS.get("liike", "liike") != "liike" else draw()


for _name, _pad in (("component", (0, 0, 50, 0)),):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
for _name, _pad in (("carry-lift", (0, 45)), ("lift", (40, 0))):
    FIGURES[_name] = _longer(_name, *_pad)
