"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
cold blue, hot red, metal grey, dimension lines ink. Expansions are exaggerated."""
import importlib.util
import pathlib
import re
from figlib import (Fig, INK, MUTED, WHITE, COLD, COLD_LIGHT, HOT, HOT_LIGHT, ALUMINIUM, METAL_EDGE, IRON, ICE, ICE_EDGE,
                    WATER_LIGHT, WATER, GLASS, SAND, SAND_DARK, n)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def dim(f, x1, x2, y, color=INK, w=3):
    f.line(x1, y, x2, y, color, w)
    for x in (x1, x2): f.line(x, y - 14, x, y + 14, color, w)


def _comb(f, y, xl, xr):
    """A comb joint seen from above: two steel plates whose teeth interlock; xl and xr are the plates' edges."""
    tooth, h = 110, 36
    f.rect(20, y, xl - 20, 5 * h, ALUMINIUM, INK, 3)
    f.rect(xr, y, 580 - xr, 5 * h, ALUMINIUM, INK, 3)
    for k in range(5):
        if k % 2 == 0: f.rect(xl - 2, y + k * h + 4, tooth, h - 8, ALUMINIUM, INK, 3, 5)
        else: f.rect(xr - tooth + 2, y + k * h + 4, tooth, h - 8, ALUMINIUM, INK, 3, 5)


def title():
    f = Fig("k38-title", 540, "Sillan kampaliitos ylhäältä: pakkasella hampaiden päihin jää leveä rako, helteellä kapea.", size=40)
    f.tex(300, 30, r"\text{pakkasella}", "middle", COLD, 44, 320)
    _comb(f, 60, 190, 360)
    f.tex(300, 300, r"\text{helteellä}", "middle", HOT, 44, 320)
    _comb(f, 330, 236, 360)
    f.arrow(70, 420, 190, 420, INK, 9, 30)
    return f.svg()


def _opt(fid, cold, warm, r_warm=16):
    f = Fig(fid, 300, "Vaihtoehto: sauva kylmänä ylhäällä ja lämpimänä alhaalla, hiukkaset ympyröinä.", width=300, size=30)
    f.tex(150, 72, r"\text{kylmä}", "middle", COLD, 30, 200)
    f.rect(22, 96, 206, 56, COLD_LIGHT, INK, 3, 6)
    for x in cold: f.circle(x, 124, 16, COLD, INK, 2)
    f.tex(150, 190, r"\text{lämmin}", "middle", HOT, 30, 200)
    f.rect(22, 214, 256, 56, HOT_LIGHT, INK, 3, 6)
    for x in warm: f.circle(x, 242, r_warm, HOT, INK, 2)
    return f.svg()


COLD_X = [50, 100, 150, 200]


def opt_grow(): return _opt("k38-oa", COLD_X, [53, 115, 178, 247], 26)
def opt_apart(): return _opt("k38-ob", COLD_X, [50, 117, 183, 250])
def opt_more(): return _opt("k38-oc", COLD_X, [50, 100, 150, 200, 250])
def opt_ends(): return _opt("k38-od", COLD_X, [44, 78, 222, 256])


def particles():
    f = Fig("k38-particles", 460, "Sama hiukkasrivi kylmänä ja lämpimänä. Lämpimänä hiukkaset värähtelevät voimakkaammin ja "
            "niiden keskimääräinen etäisyys d on suurempi kuin kylmän rivin d₀. Hiukkaset ovat yhtä suuria.", size=38)
    for y, gap, amp, fill, col, name, d in ((150, 100, 10, COLD_LIGHT, COLD, r"\text{kylmä}", r"d_0"),
                                            (350, 140, 28, HOT_LIGHT, HOT, r"\text{lämmin}", r"d > d_0")):
        x0 = 90
        f.tex(580, y - 84, name, "end", col, 42, 260)
        dim(f, x0, x0 + gap, y - 50)
        f.tex(x0 + gap / 2, y - 84, d, "middle", INK, 38, 200)
        for i in range(4):
            cx = x0 + gap * i
            f.circle(cx, y, 26, fill, INK, 3)
            f.arrow(cx, y + 46, cx - amp - 14, y + 46, col, 4, 14)
            f.arrow(cx, y + 46, cx + amp + 14, y + 46, col, 4, 14)
    f.tex(300, 440, r"\text{välit liioiteltu}", "middle", MUTED, 34, 320)
    return f.svg()


def swing():
    f = Fig("k38-swing", 460, "Värähtelevä hiukkanen ja sen naapuri: hiukkanen heilahtaa naapuristaan kauemmas kuin lähemmäs sitä.", size=38)
    y = 230
    f.circle(80, y, 44, ALUMINIUM, INK, 3)
    f.tex(80, y + 90, r"\text{naapuri}", "middle", INK, 36, 180)
    f.circle(300, y, 44, HOT_LIGHT, INK, 3)
    def near():
        f.circle(240, y, 44, "none", MUTED, 3)
        f.arrow(300, y - 80, 240, y - 80, COLD, 9, 26)
        f.tex(235, y - 130, r"\text{vähän}", "middle", COLD, 38, 160)
    def far():
        f.circle(450, y, 44, "none", MUTED, 3)
        f.arrow(300, y - 80, 450, y - 80, HOT, 9, 26)
        f.tex(420, y - 130, r"\text{enemmän}", "middle", HOT, 38, 200)
    step(f, "r", near); step(f, "r", far)
    f.line(300, y - 100, 300, y + 70, INK, 2.5, "8 6")
    f.tex(300, y + 150, r"\text{tasapainoasema}", "middle", INK, 36, 360)
    return f.svg()


def rod():
    f = Fig("k38-rod", 430, "Sama sauva kylmänä ja lämpimänä: lämmin sauva on pidempi, pituuden muutos on Δl. Vasen pää on kiinni seinässä.", size=38)
    f.rect(20, 40, 24, 300, METAL_EDGE, INK, 3)
    f.tex(62, 42, r"\text{kylmä, } T_0", "start", COLD, 38, 300)
    f.rect(44, 76, 396, 70, COLD_LIGHT, INK, 3)
    f.tex(242, 111, r"l_0", "middle", INK, 42)
    f.tex(62, 204, r"T_0 + \Delta T", "start", HOT, 38, 300)
    f.rect(44, 238, 486, 70, HOT_LIGHT, INK, 3)
    f.tex(285, 273, r"l = l_0 + \Delta l", "middle", INK, 42, 300)
    f.line(440, 66, 440, 376, MUTED, 2.5, "8 6")
    f.line(530, 300, 530, 376, MUTED, 2.5, "8 6")
    dim(f, 440, 530, 362)
    f.tex(485, 406, r"\Delta l", "middle", INK, 42)
    f.tex(20, 406, r"\text{laajeneminen liioiteltu}", "start", MUTED, 32, 380)
    return f.svg()


def three_temps():
    f = Fig("k38-temps", 520, "Sama sauva kolmessa lämpötilassa: 20, 70 ja 120 celsiusastetta. Pidentymät on piirretty liioiteltuina.", size=38)
    f.line(30, 30, 30, 450, INK, 6)
    for y, t, add, fill in ((40, r"20\,{}^\circ\text{C}", 0, COLD_LIGHT), (185, r"70\,{}^\circ\text{C}", 60, "#f8cfc4"),
                            (330, r"120\,{}^\circ\text{C}", 120, HOT_LIGHT)):
        f.tex(50, y + 10, t, "start", INK, 40, 240)
        f.rect(33, y + 45, 390, 50, fill, INK, 3)
        if add: step(f, "r", lambda y=y, add=add, fill=fill: f.rect(33, y + 45, 390 + add, 50, fill, INK, 3))
    f.line(423, 70, 423, 440, MUTED, 2.5, "8 6")
    def first():
        dim(f, 423, 483, 300)
        f.tex(500, 300, r"\Delta l_1", "start", HOT, 40, 100)
    def second():
        dim(f, 423, 543, 446)
        f.tex(345, 446, r"\Delta l_2 = 2\,\Delta l_1", "end", HOT, 40, 300)
    step(f, "r", first); step(f, "r", second)
    f.tex(300, 498, r"\text{laajeneminen liioiteltu}", "middle", MUTED, 32, 420)
    return f.svg()


def wires():
    f = Fig("k38-wires", 560, "Sähköjohto kahden pylvään välissä: pakkasella johto on lyhyempi ja kireämpi, helteellä pidempi ja roikkuu alempana.", size=38)
    for y, sag, col, label in ((60, 30, COLD, r"\text{pakkasella}"), (320, 110, HOT, r"\text{helteellä}")):
        for x in (60, 540):
            f.rect(x - 9, y + 30, 18, 160, IRON, INK, 2)
            f.circle(x, y + 30, 9, INK)
        f.path(f"M60,{y + 30} Q300,{y + 30 + 2 * sag} 540,{y + 30}", "none", col, 7)
        f.tex(300, y - 2, label, "middle", col, 40, 300)
        f.line(20, y + 190, 580, y + 190, INK, 4)
    f.tex(300, 540, r"\text{laajeneminen liioiteltu}", "middle", MUTED, 32, 420)
    return f.svg()


def _bridge(f, y):
    f.rect(0, y + 130, 600, 80, WATER_LIGHT)
    f.line(0, y + 130, 600, y + 130, WATER, 4)
    for x in (20, 530):
        f.rect(x, y + 30, 50, 150, SAND, INK, 3)
    f.rect(40, y, 500, 34, ALUMINIUM, INK, 3)
    f.rect(545, y, 55, 34, SAND, INK, 3)


def bridge():
    f = Fig("k38-bridge", 470, "Teräksisen sillan kansi, pituus 120 metriä. Kannen päässä on liikuntasauma. Lämpötila vaihtelee −30 ja +30 celsiusasteen välillä.", size=38)
    f.tex(20, 40, r"-30\,{}^\circ\text{C} \ldots +30\,{}^\circ\text{C}", "start", INK, 42, 460)
    _bridge(f, 210)
    dim(f, 40, 540, 160)
    f.tex(290, 120, r"l_0 = 120\,\text{m}", "middle", INK, 42, 300)
    f.arrow(542, 402, 542, 256, INK, 5, 18)
    f.tex(590, 430, r"\text{sauma}", "end", INK, 40, 180)
    return f.svg()


def joint():
    f = Fig("k38-joint", 470, "Liikuntasauma ylhäältä: kun kansi lämpenee ja pitenee, teräslevy siirtyy pituuden muutoksen Δl verran ja hampaiden rako kapenee.", size=38)
    f.tex(20, 40, r"\text{kansi}", "start", INK, 40, 200)
    f.tex(580, 40, r"\text{maatuki}", "end", INK, 40, 200)
    _comb(f, 90, 200, 370)
    f.arrow(60, 180, 180, 180, INK, 9, 30)
    f.line(200, 270, 200, 350, MUTED, 2.5, "8 6")
    f.line(246, 270, 246, 350, HOT, 2.5, "8 6")
    dim(f, 200, 246, 340)
    f.tex(223, 390, r"\Delta l", "middle", HOT, 44)
    f.tex(300, 445, r"\text{laajeneminen liioiteltu}", "middle", MUTED, 34, 420)
    return f.svg()


def volume():
    f = Fig("k38-volume", 470, "Sama nestemäärä kolvissa, jonka kaulana on ohut putki: lämpimänä neste on laajentunut ja pinta on noussut putkessa ΔV:n verran.", size=38)
    R, hw, cy, top = 100, 18, 340, 90
    join = cy - (R * R - hw * hw) ** 0.5
    for cx, level, col in ((150, 200, COLD_LIGHT), (430, 120, HOT_LIGHT)):
        outline = f"M{cx - hw},{top} V{join:.1f} A{R},{R} 0 1 0 {cx + hw},{join:.1f} V{top}"
        f.path(outline + " Z", GLASS)
        f.path(f"M{cx - hw},{level} V{join:.1f} A{R},{R} 0 1 0 {cx + hw},{join:.1f} V{level} Z", col)
        f.path(outline, stroke=INK, w=4)
        f.line(cx - hw, level, cx + hw, level, INK, 3)
    f.tex(150, 40, r"\text{kylmä}", "middle", COLD, 40, 220)
    f.tex(430, 40, r"\text{lämmin}", "middle", HOT, 40, 220)
    f.tex(150, 350, r"V_0", "middle", INK, 46)
    f.tex(430, 350, r"V_0 + \Delta V", "middle", INK, 42, 200)
    f.line(168, 200, 466, 200, MUTED, 2.5, "8 6")
    f.line(478, 120, 478, 200, HOT, 3)
    for y in (120, 200): f.line(462, y, 494, y, HOT, 3)
    f.tex(500, 160, r"\Delta V", "start", HOT, 44, 100)
    return f.svg()


def thermometer():
    f = Fig("k38-thermo", 500, "Kaksi nestelämpömittaria, joissa on samanlainen säiliö mutta eri paksuinen putki. Sama nesteen tilavuuden kasvu "
            "nostaa pintaa ohuessa putkessa paljon enemmän.", size=38)
    base, top = 300, 90
    for cx, hw, rise, label in ((160, 32, 32, r"\text{leveä putki}"), (440, 16, 160, r"\text{ohut putki}")):
        f.rect(cx - hw, top, 2 * hw, 270, GLASS, INK, 4, hw)
        f.circle(cx, 385, 62, HOT, INK, 4)
        f.rect(cx - hw + 3, base, 2 * hw - 6, 40, HOT)
        def warm(cx=cx, hw=hw, rise=rise):
            f.rect(cx - hw + 3, base - rise, 2 * hw - 6, rise + 2, HOT)
            x = cx + hw + 24
            f.line(x, base - rise, x, base, INK, 3)
            for y in (base - rise, base): f.line(x - 14, y, x + 14, y, INK, 3)
        step(f, "r", warm)
        f.line(cx - hw - 20, base, cx + hw + 40, base, MUTED, 2.5, "8 6")
        f.tex(cx, 40, label, "middle", INK, 40, 280)
    f.tex(300, 480, r"\text{sama } \Delta V", "middle", INK, 40, 260)
    return f.svg()


def lake():
    f = Fig("k38-lake", 470, "Järvi talvella poikkileikkauksena: pinnalla jää, sen alla noin 0-asteista vettä ja pohjalla noin 4-asteista vettä.", size=38)
    f.path("M0,80 H600 V470 H0 Z", SAND_DARK)
    shore = "M20,80 H580 Q520,420 300,430 Q80,420 20,80 Z"
    f.defs_add(f'<clipPath id="k38-lake-clip"><path d="{shore}"/></clipPath>')
    f.add('<g clip-path="url(#k38-lake-clip)">')
    f.rect(0, 80, 600, 130, "#d8ecfa")
    f.rect(0, 210, 600, 100, WATER_LIGHT)
    f.rect(0, 310, 600, 130, "#7db3df")
    f.rect(0, 80, 600, 44, ICE, ICE_EDGE, 3)
    f.add("</g>")
    f.path(shore, "none", INK, 3)
    f.tex(300, 40, r"\text{jää}", "middle", INK, 42, 160)
    f.tex(300, 168, r"\text{noin } 0\,{}^\circ\text{C}", "middle", INK, 40, 300)
    f.tex(300, 262, r"2\,{}^\circ\text{C}", "middle", INK, 40, 200)
    f.tex(300, 362, r"\text{noin } 4\,{}^\circ\text{C}", "middle", INK, 42, 300)
    return f.svg()


def _page():
    spec = importlib.util.spec_from_file_location("fy38_page_bg", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _no_wall(svg):
    """Without the white wall painted behind the picture (teacher B 825)."""
    svg, n = re.subn(r'<rect x="0" y="0" width="1200" height="600" fill="#ffffff"[^>]*/>', "", svg)
    assert n == 1
    return svg


def _snow(svg):
    """Snow and the foot of the sky in a light blue instead of white (teacher B 825)."""
    svg = svg.replace('stop-color="#ffffff"', 'stop-color="#cfe3f7"')
    svg, n = re.subn(r'(<path d="M0,(?:250|300) [^"]*" fill=)"#ffffff"', r'\1"#dbe9f7"', svg)
    assert n >= 1
    return svg


def hole_smaller():
    return _page().opt_hole_smaller().replace('fill="#ffffff"', 'fill="#fffdf8"')


def hole_same():
    return _page().opt_hole_same().replace('fill="#ffffff"', 'fill="#fffdf8"')


def hole_larger():
    return _page().opt_hole_larger().replace('fill="#ffffff"', 'fill="#fffdf8"')


def hole_oval():
    return _page().opt_hole_oval().replace('fill="#ffffff"', 'fill="#fffdf8"')


FIGURES = {"hole-smaller": hole_smaller, "hole-same": hole_same, "hole-larger": hole_larger, "hole-oval": hole_oval, "title": title, "opt-grow": opt_grow, "opt-apart": opt_apart, "opt-more": opt_more, "opt-ends": opt_ends,
           "particles": particles, "swing": swing, "rod": rod, "three-temps": three_temps, "wires": wires, "bridge": bridge,
           "joint": joint, "volume": volume, "thermometer": thermometer, "lake": lake}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("swing", (12, 0, 0, 0)), ("wires", (0, 0, 0, 8))):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
