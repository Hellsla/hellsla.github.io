"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): forces red, the displacement x a thin ink dimension arrow. Spring, wall, cart and hand
are the page figures' own (figures.py)."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, IRON, GLASS, COLD_LIGHT, WATER, WATER_LIGHT, METAL_EDGE, n
from fbd import FBD, ground, FORCE
from herolib import grad

_spec = importlib.util.spec_from_file_location("fy58_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def nowrap(svg):
    """A label stays on one line when the slide draws it larger."""
    return svg.replace('style="display:flex;', 'style="white-space:nowrap;display:flex;')


def suunta():
    """The page's figure with more room between the word and the condition on the right, and no label broken in two.
    Redrawn so that in the compressed case too the force starts on the cart (where the spring meets it)."""
    xeq = 300
    f = Fig("kal58-suunta", 390, "Kolme tilannetta allekkain: kun jousi on venynyt, jousen voima F kärryyn osoittaa vasemmalle; "
            "lepopituudessa voimaa ei ole; kun jousi on puristunut, voima osoittaa oikealle kohti tasapainoasemaa.")
    f.tex(xeq, 18, r"\text{tasapainoasema } x = 0", "middle")
    f.line(xeq, 34, xeq, 372, MUTED, 1.5, "6 5")
    for (y, d, word) in ((100, 70, r"\text{venytetty}"), (220, 0, r"\text{lepopituus}"), (340, -70, r"\text{puristettu}")):
        page.wall(f, 44, y - 42, y + 36)
        f.line(44, y + 36, 470, y + 36, INK, 2.5)
        cx = xeq + d
        page.spring(f, 44, cx - 45, y + 5, coils=9, amp=8)
        page.cart(f, cx, y)
        f.tex(585, y - 12, word, "end")
        f.tex(585, y + 20, r"x > 0" if d > 0 else (r"x = 0" if d == 0 else r"x < 0"), "end", MUTED)
        if d:
            page.dim(f, xeq, cx, y - 46, "x")
            f.arrow(cx - 45, y - 12, cx - 45 - d, y - 12, FORCE, 4, 18)      # tail where the spring meets the cart
            f.circle(cx - 45, y - 12, 4, FORCE)
            f.tex(cx - 45 - d - 18 if d > 0 else cx - 50, y - 32, r"\overline{F}", "end", FORCE)
        else:
            f.tex(cx - 60, y - 34, r"F = 0", "end", FORCE)
    svg = f.svg()
    for word in ("venytetty", "lepopituus", "puristettu"):
        m = re.search(r'<foreignObject x="[\d.]+" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\text\{%s\})' % re.escape(figlib.TEXTS.get(word, word)), svg)
        assert m, word
        svg = svg[:m.start(1)] + f"{float(m[1]) - 10:g}" + svg[m.end(1):]
    for cond in ("x &gt; 0", "x = 0", "x &lt; 0", "x > 0", "x < 0"):
        m = re.search(r'<foreignObject x="[\d.]+" y="([\d.]+)"(?=(?:(?!</foreignObject>).)*color:[^>]*>\$%s\$)' % re.escape(cond), svg)
        if m: svg = svg[:m.start(1)] + f"{float(m[1]) + 14:g}" + svg[m.end(1):]
    return nowrap(svg)


def pari():
    """The page's figure fy5-8/pari with both arrows starting on their own body: F_v at the spring's end, F in the hand."""
    f = Fig("kal58-pari", 330, "Kaksi kuvaa allekkain. Ylhäällä käsi venyttää seinään kiinnitettyä jousta. Alhaalla jousi ja käsi on "
            "piirretty erilleen: käden voima F v vaikuttaa jousen päähän oikealle ja jousen voima F käteen vasemmalle, yhtä suurina.")
    page.wall(f, 44, 40, 130)
    page.spring(f, 44, 330, 86, coils=11, amp=9)
    f.circle(336, 86, 6, WHITE, INK, 2.5)
    page.hand(f, 344, 86, -1)
    f.tex(585, 86, r"\text{tilanne}", "end", MUTED)
    f.line(20, 160, 580, 160, RULE, 2, "6 6")
    y = 236
    page.wall(f, 44, 196, 276)
    page.spring(f, 44, 250, y, coils=9, amp=9)
    f.circle(256, y, 6, WHITE, INK, 2.5)
    f.arrow(256, y, 351, y, FORCE, 4, 18)
    f.circle(256, y, 4, FORCE)
    f.tex(307, y - 30, r"\overline{F}_\text{v}", "middle", FORCE)
    f.tex(160, y + 54, r"\text{käsi vetää jousta}", "middle")
    page.hand(f, 470, y, -1)
    f.arrow(470, y, 375, y, FORCE, 4, 18)
    f.circle(470, y, 4, FORCE)
    f.tex(421, y - 30, r"\overline{F}", "middle", FORCE)
    f.tex(470, y + 54, r"\text{jousi vetää kättä}", "middle")
    return nowrap(f.svg())


def slope(): return nowrap(page.kulmakerroin())
def area(): return nowrap(page.pinta_ala())


def title():
    f = Fig("kal58-title", 460, "Kärry jousen päässä venytettynä: poikkeama x tasapainoasemasta.", size=36)
    y, xeq, cx = 290, 300, 430
    page.wall(f, 56, y - 90, y + 60)
    f.line(56, y + 40, 560, y + 40, INK, 3)
    page.spring(f, 56, cx - 65, y, coils=10, amp=17, w=4)
    page.cart(f, cx, y, 130, 64)
    f.line(xeq, 100, xeq, y + 90, MUTED, 2.5, "8 7")
    f.tex(xeq, y + 118, r"x = 0", "middle")
    def xdim():
        page.dim(f, xeq, cx, 140, "x")
    def energy():
        f.tex(300, 40, r"E_\text{p} = \tfrac{1}{2}kx^2", "middle", INK, 48, 400)
    step(f, "x", xdim); step(f, "E", energy)
    return nowrap(page_crop(f.svg(), 30, 0, 550, 440))


def page_crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _opt(fid, label, pts):
    """A small (x, F) graph: axes through the middle, one line."""
    f = Fig(fid, 390, label, size=48)
    ox, oy = 280, 230
    f.arrow(80, oy, 500, oy, INK, 3, 16)
    f.arrow(ox, 405, ox, 62, INK, 3, 16)
    f.tex(495, oy + 40, "x", "middle", INK, 48)
    f.tex(ox + 34, 76, "F", "middle", INK, 48)
    f.path("M" + " L".join(f"{n(ox + 150 * a)},{n(oy - 140 * b)}" for a, b in pts), "none", FORCE, 6)
    return f.svg()


def opt_up(): return _opt("kal58-oa", "Nouseva suora origon kautta.", [(-1, -1), (1, 1)])
def opt_down(): return _opt("kal58-ob", "Laskeva suora origon kautta.", [(-1, 1), (1, -1)])
def opt_v(): return _opt("kal58-oc", "V-muotoinen murtoviiva vaaka-akselin yläpuolella, kärki origossa.", [(-1, 1), (0, 0), (1, 1)])
def opt_iv(): return _opt("kal58-od", "Ylösalaisin V-muotoinen murtoviiva vaaka-akselin alapuolella, kärki origossa.", [(-1, -1), (0, 0), (1, -1)])


def cart_held():
    f = Fig("kal58-held", 340, "Tilannekuva: käsi pitää jousessa kiinni olevaa kärryä paikallaan tasapainoaseman oikealla puolella.", size=36)
    y, xeq, cx = 210, 185, 275
    page.wall(f, 44, 120, 260)
    f.line(44, 252, 440, 252, INK, 3)
    page.spring(f, 44, cx - 55, y, coils=10, amp=13, w=3.5)
    page.cart(f, cx, y, 110, 56)
    page.hand(f, cx + 63, y, -1)
    f.line(xeq, 100, xeq, 268, MUTED, 2.5, "8 7")
    f.tex(xeq, 295, r"x = 0", "middle")
    page.dim(f, xeq, cx, 130, "x")
    return nowrap(page_crop(f.svg(), 20, 80, 425, 245))


def cart_fbd():
    f = Fig("kal58-heldf", 430, "Kärryn voimakuvio: paino G alas, radan tukivoima N ylös, jousen voima F vasemmalle ja käden voima F k oikealle. "
            "Vastakkaiset voimat ovat yhtä pitkät.", size=40)
    bx, by, w, h = 300, 215, 150, 90
    d = FBD(f, 1.0, body=(bx, by, w, h), a_dir=(0, 0))
    d.force("G", (0, -135), (bx, by), "gravity", lab=(30, -4))
    d.force("N", (0, 135), (bx - 45, by + h / 2), "normal", surface=0, lab=(-32, 16))
    d.force("F", (-150, 0), (bx - w / 2, by), "spring", lab=(8, -38))
    d.force("F_k", (150, 0), (bx + w / 2, by), "applied", tex=r"\overline{F}_\text{k}", lab=(-8, -38))
    d.draw()
    return page_crop(f.svg(), 45, 85, 510, 295)


def hidden_spring():
    f = Fig("kal58-hidden", 330, "Kärryn jousi on peitetty laatikolla. Jousen voima F osoittaa x-akselin positiiviseen suuntaan.", size=40)
    y, cx = 210, 390
    page.wall(f, 44, 120, 260)
    f.line(44, 252, 580, 252, INK, 3)
    f.rect(46, y - 45, cx - 55 - 46, 84, RULE_LIGHT, INK, 2.5, 10)
    f.tex((46 + cx - 55) / 2, y, "?", "middle", INK, 52)
    page.cart(f, cx, y, 110, 56)
    f.arrow(cx - 55, y, cx + 180, y, FORCE, 7, 24)       # acts where the spring meets the cart: its left face
    f.circle(cx - 55, y, 6, FORCE)
    f.tex(cx + 130, y - 42, r"\overline{F}", "middle", FORCE, 48)
    f.arrow(230, 80, 390, 80, MUTED, 3, 16)
    f.tex(415, 80, "x", "middle", MUTED, 44)
    return page_crop(f.svg(), 20, 50, 565, 230)


def fish():
    f = Fig("kal58-fish", 340, "Jousivaaka riippuu koukusta, ja sen alapään koukussa riippuu 1,20 kilogramman kala. Vaa'an jousi on venynyt 3,0 senttimetriä.", size=30)
    f.line(60, 22, 200, 22, INK, 3)
    f.path("M130,22 v14 q0,10 -8,10", stroke=INK, w=2.5)
    f.rect(108, 48, 44, 120, GLASS, INK, 2.5, 6)
    pts = [(130, 52)] + [(130 + (11 if i % 2 else -11), 58 + i * 7) for i in range(14)] + [(130, 160)]
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), stroke=INK, w=2)
    for yy in range(70, 166, 16): f.line(152, yy, 160, yy, MUTED, 1.5)
    f.line(130, 168, 130, 186, INK, 2.5)
    f.path("M130,186 q8,0 8,8 q0,8 -8,8", stroke=INK, w=2.5)
    f.path("M72,250 Q130,196 190,250 Q130,300 72,250 Z", grad(f, "kal58-fishg", WATER_LIGHT, WATER), INK, 2.5)
    f.path("M190,250 L224,226 L220,274 Z", WATER, INK, 2.5)
    f.circle(92, 244, 4, INK)
    f.path("M130,202 L130,225", stroke=INK, w=2.5)
    f.tex(190, 106, r"x = 3{,}0\,\text{cm}", "start", INK, 30, 240)
    f.tex(245, 250, r"m = 1{,}20\,\text{kg}", "start", INK, 30, 240)
    return page_crop(f.svg(), 40, 4, 390, 314)


def pogo():
    f = Fig("kal58-pogo", 460, "Hyppykeppi, jonka jousi on puristunut 14 senttimetriä lepopituudestaan. Jousen jousivakio on 4500 newtonia metriä kohti.", size=32)
    cx = 230
    f.line(80, 430, 420, 430, INK, 4)
    for x in range(96, 420, 24): f.line(x, 431, x - 12, 445, MUTED, 2)
    f.line(cx, 430, cx, 345, IRON, 14)                              # the rod below
    f.rect(cx - 20, 414, 40, 16, INK, INK, 2, 6)
    f.rect(cx - 30, 180, 60, 190, GLASS, INK, 3, 8)                 # the tube with the spring
    pts = [(cx, 230)] + [(cx + (21 if i % 2 else -21), 240 + i * 11) for i in range(10)] + [(cx, 352)]
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), stroke=INK, w=3.5)
    f.line(cx, 180, cx, 228, IRON, 14)                              # the upper rod reaches into the tube
    f.rect(cx - 25, 224, 50, 9, IRON, INK, 2.5, 2)                 # and its plate holds the spring's upper end
    f.rect(cx - 25, 352, 50, 14, IRON, INK, 2.5, 2)                 # the lower plate under the spring
    f.rect(cx - 70, 366, 140, 16, IRON, INK, 2.5, 6)                # footrests
    f.line(cx, 180, cx, 60, IRON, 14)
    f.line(cx - 70, 58, cx + 70, 58, INK, 14)
    f.tex(cx + 62, 268, r"x = 14\,\text{cm}", "start", INK, 32, 240)
    f.tex(cx + 62, 222, r"k = 4500\,\text{N/m}", "start", INK, 32, 280)
    return page_crop(f.svg(), 70, 30, 470, 425)


FIGURES = {"title": title, "opt-up": opt_up, "opt-down": opt_down, "opt-v": opt_v, "opt-iv": opt_iv, "cart-held": cart_held,
           "cart-fbd": cart_fbd, "suunta": suunta, "pari": pari, "slope": slope, "area": area, "hidden-spring": hidden_spring, "fish": fish, "pogo": pogo}
