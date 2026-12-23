"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in figures.py: force red,
velocity blue, current violet, magnetic field green. Into the page a cross, out of the page a dot. Directions: a
magnet's N pole approaching a ring from the left gives an induced field to the left (current into the page at the top,
out at the bottom); a magnet falling N down gives a field upwards below it and downwards above it."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, COPPER, IRON, METAL_EDGE, ALUMINIUM

_spec = importlib.util.spec_from_file_location("fy76_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
into, out, magnet_h = page.into, page.out, page.magnet_h
FORCE, VEL, CURRENT, FIELD, NPOLE, SPOLE = page.FORCE, page.VEL, page.CURRENT, page.FIELD, page.NPOLE, page.SPOLE


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def _magnet(f, x, y, w=200, h=90):
    """A bar magnet with its letters in the upper half, so a force arrow can start at its middle (the lower half)."""
    f.rect(x, y, w / 2, h, SPOLE, INK, 2.5, 3)
    f.rect(x + w / 2, y, w / 2, h, NPOLE, INK, 2.5, 3)
    f.tex(x + w / 4, y + 27, r"\text{S}", "middle")
    f.tex(x + 3 * w / 4, y + 27, r"\text{N}", "middle")


def _force_from(f, x, y, x_to):
    """A force on a magnet starts at the magnet (a dot marks the start)."""
    f.arrow(x, y, x_to, y, FORCE, 7, 22)
    f.circle(x, y, 7, FORCE)


def _ring_base(f):
    _magnet(f, 70, 175)
    f.add(f'<ellipse cx="450" cy="220" rx="30" ry="140" fill="none" stroke="{COPPER}" stroke-width="9"/>')


def _ring_v(f, approach):
    if approach: f.arrow(100, 145, 240, 145, VEL, 7, 22)
    else: f.arrow(240, 145, 100, 145, VEL, 7, 22)
    f.tex(265 if approach else 275, 135, r"\overline{v}", "start", VEL, 44)


def _ring_current(f, approach):
    (into if approach else out)(f, 450, 80, 22)
    (out if approach else into)(f, 450, 360, 22)
    f.tex(490, 75, "I", "start", CURRENT, 42)
    if approach: f.arrow(500, 220, 340, 220, FIELD, 6, 20)
    else: f.arrow(340, 220, 500, 220, FIELD, 6, 20)
    f.tex(375, 270, r"\overline{B}_\text{ind}", "middle", FIELD, 42, 120)
    f.tex(375, 160, r"\text{N}" if approach else r"\text{S}", "middle", INK, 44)


def _ring_force(f, approach):
    _force_from(f, 170, 243, 30 if approach else 310)
    f.tex(30 if approach else 215, 300, r"\overline{F}", "start", FORCE, 44)


def title():
    f = Fig("kal76-title", 420, "Magneetin N-napa lähestyy kuparirengasta nopeudella v.", size=40)
    _ring_base(f)
    step(f, "v", lambda: _ring_v(f, True))
    return page_crop(f.svg(), 5, 40, 550, 360)

def page_crop(svg, x, y, w, h):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def ring_near():
    f = Fig("kal76-near", 420, "Lähestyvä magneetti: renkaan magneetin puoleinen sivu on N-napa, ja rengas hylkii magneettia.", size=40)
    _ring_base(f)
    _ring_v(f, True)
    step(f, "i", lambda: _ring_current(f, True))
    step(f, "F", lambda: _ring_force(f, True))
    return page_crop(f.svg(), 5, 40, 550, 360)


def ring_away():
    f = Fig("kal76-away", 420, "Loittoneva magneetti: renkaan magneetin puoleinen sivu on S-napa, ja rengas vetää magneettia takaisin.", size=40)
    _ring_base(f)
    _ring_v(f, False)
    step(f, "i", lambda: _ring_current(f, False))
    step(f, "F", lambda: _ring_force(f, False))
    return page_crop(f.svg(), 5, 40, 550, 360)


def what_if():
    f = Fig("kal76-whatif", 420, "Ajatuskoe: magneetti lähestyy rengasta. Entä jos rengas vetäisi sitä puoleensa?", size=40)
    _ring_base(f)
    _ring_v(f, True)
    _force_from(f, 170, 243, 320)
    f.tex(285, 295, r"\overline{F}\,?", "start", FORCE, 44)
    return page_crop(f.svg(), 5, 60, 500, 310)


def _vtube(f, cx, top, bot, ro=62, wall=14):
    f.rect(cx - ro + wall, top, 2 * (ro - wall), bot - top, "#e9c7a4", extra='fill-opacity="0.45"')
    f.rect(cx - ro, top, wall, bot - top, COPPER, INK, 2.5, 2)
    f.rect(cx + ro - wall, top, wall, bot - top, COPPER, INK, 2.5, 2)


def _vmagnet(f, cx, cy, w=62, h=100, size=34):
    f.rect(cx - w / 2, cy - h / 2, w, h / 2, SPOLE, INK, 2.5, 3)
    f.rect(cx - w / 2, cy, w, h / 2, NPOLE, INK, 2.5, 3)
    f.tex(cx, cy - h / 4, r"\text{S}", "middle", INK, size); f.tex(cx, cy + h / 4, r"\text{N}", "middle", INK, size)


def two_bodies():
    f = Fig("kal76-two", 480, "Kaksi samanlaista pystysuoraa kupariputkea: toiseen pudotetaan magneetti, toiseen magnetoimaton teräskappale.", size=36)
    for cx in (150, 430):
        _vtube(f, cx, 150, 420)
    _vmagnet(f, 150, 75)
    f.rect(430 - 31, 25, 62, 100, METAL_EDGE, INK, 2.5, 4)
    f.tex(150, 455, r"\text{magneetti}", "middle", INK, 36, 250)
    f.tex(430, 455, r"\text{teräskappale}", "middle", INK, 36, 270)
    return page_crop(f.svg(), 25, 10, 540, 470)


def tube():
    f = Fig("kal76-tube", 520, "Kupariputkessa putoava magneetti, N-napa alaspäin: pyörrevirrat magneetin ala- ja yläpuolella sekä magneettiin kohdistuvat voimat.", size=36)
    cx = 205
    _vtube(f, cx, 10, 510, 125, 20)
    _vmagnet(f, cx - 20, 260, 70, 110, 36)
    def ring(y, below):
        (into if below else out)(f, cx + 115, y, 19); (out if below else into)(f, cx - 115, y, 19)
        if below: f.arrow(cx - 55, y + 45, cx - 55, y - 50, FIELD, 6, 20)
        else: f.arrow(cx - 55, y - 45, cx - 55, y + 50, FIELD, 6, 20)
        f.tex(cx - 145, y, "I", "end", CURRENT, 40)
        f.tex(cx - 40, y, r"\overline{B}_\text{ind}", "start", FIELD, 36, 90)
    def forces():
        x = cx + 6
        f.arrow(x, 260, x, 385, FORCE, 7, 22); f.tex(x + 20, 362, r"\overline{G}", "start", FORCE, 40)
        f.arrow(x, 260, x, 135, FORCE, 7, 22); f.tex(x + 20, 158, r"\overline{F}_\text{j}", "start", FORCE, 40)
        f.circle(x, 260, 7, FORCE)
        x = 365
        f.arrow(x + 95, 210, x + 95, 310, VEL, 6, 20); f.tex(x + 112, 262, r"\overline{v}", "start", VEL, 40)
    step(f, "b", lambda: ring(415, True)); step(f, "a", lambda: ring(105, False)); step(f, "F", forces)
    return page_crop(f.svg(), 20, 0, 500, 520)


def rod():
    f = Fig("kal76-rod", 460, "Tanko liukuu kiskoilla oikealle, vasemmalla vastus. Magneettikenttä osoittaa paperiin sisään.", size=38)
    top, bot, xr = 90, 380, 430
    for x in (150, 255, 360, 535):
        for y in (135, 335):
            into(f, x, y, 15, FIELD)
    f.line(70, top, 570, top, IRON, 8); f.line(70, bot, 570, bot, IRON, 8)
    f.line(70, top, 70, bot, INK, 5)
    f.rect(52, 190, 36, 90, WHITE, INK, 4, 3)
    f.line(xr, top - 25, xr, bot + 25, COPPER, 16)
    f.arrow(xr + 16, 235, xr + 130, 235, VEL, 7, 22)
    f.tex(xr + 100, 195, r"\overline{v}", "middle", VEL, 42)
    f.tex(300, 35, r"\overline{B}\ \text{paperiin}", "middle", FIELD, 38, 260)
    def bind():
        out(f, 220, 205, 24, FIELD)
        f.tex(258, 205, r"\overline{B}_\text{ind}", "start", FIELD, 40, 110)
    def cur():
        f.arrow(300, top, 200, top, CURRENT, 8, 28)
        f.arrow(200, bot, 300, bot, CURRENT, 8, 28)
        f.arrow(xr, 190, xr, 110, CURRENT, 8, 28)
        f.tex(xr + 34, 135, "I", "start", CURRENT, 42)
        _force_from(f, xr, 272, xr - 140)
        f.tex(xr - 165, 272, r"\overline{F}", "end", FORCE, 42)
    step(f, "k", bind); step(f, "s", cur)
    return page_crop(f.svg(), 35, 0, 560, 420)


def drop():
    f = Fig("kal76-drop", 560, "Magneetti, 25 grammaa, putoaa 1,20 metrin pituisen kupariputken läpi 8,0 sekunnissa.", size=36)
    cx = 190
    _vtube(f, cx, 30, 510)
    _vmagnet(f, cx, 180, 62, 100)
    f.line(70, 30, 70, 510, INK, 3)
    for y in (30, 510): f.line(56, y, 84, y, INK, 3)
    f.tex(52, 270, r"h", "end", INK, 40)
    f.tex(285, 90, r"h = 1{,}20\,\text{m}", "start", INK, 36, 230)
    f.tex(285, 180, r"m = 25\,\text{g}", "start", INK, 36, 230)
    f.tex(285, 270, r"t = 8{,}0\,\text{s}", "start", INK, 36, 230)
    return page_crop(f.svg(), 10, 10, 520, 520)


def _coil(f):
    _magnet(f, 20, 140, 190, 90)
    f.rect(320, 110, 220, 150, "#f3e3d0", INK, 2.5, 10)
    for k in range(7):
        f.add(f'<ellipse cx="{340 + 30 * k}" cy="185" rx="13" ry="82" fill="none" stroke="{COPPER}" stroke-width="8"/>')
    f.path("M340,267 L340,350 L395,350", "none", COPPER, 6)
    f.path("M520,267 L520,350 L465,350", "none", COPPER, 6)
    f.rect(395, 332, 70, 36, WHITE, INK, 4, 3)
    f.arrow(50, 105, 180, 105, VEL, 7, 22)
    f.tex(205, 98, r"\overline{v}", "start", VEL, 42)
    f.tex(430, 55, r"400\ \text{kierrosta}", "middle", INK, 38, 300)


def coil():
    f = Fig("kal76-coil", 400, "Magneetin N-napa työnnetään vastuksella suljettuun käämiin, jossa on 400 kierrosta.", size=38)
    _coil(f)
    return page_crop(f.svg(), 5, 15, 560, 370)


def coil_ans():
    f = Fig("kal76-coilans", 400, "Käämin magneetin puoleiseen päähän syntyy N-napa, ja käämi hylkii lähestyvää magneettia.", size=38)
    _coil(f)
    def pole():
        f.tex(280, 185, r"\text{N}", "middle", INK, 48)
        _force_from(f, 115, 208, 8)
        f.tex(20, 260, r"\overline{F}", "start", FORCE, 42)
    step(f, "p", pole)
    return page_crop(f.svg(), 5, 15, 560, 370)


def core():
    RULE = page.RULE
    FIELD = page.FIELD
    METAL_EDGE = page.METAL_EDGE
    IRON = page.IRON
    INK = page.INK
    CURRENT = page.CURRENT
    SAND_LIGHT = page.SAND_LIGHT
    H = page.H
    f = Fig("kal76-core", 340, "Kaksi periaatekuvaa muuntajan rautasydämen poikkileikkauksesta, ei mittakaavassa. "
            "Vaihtuva magneettikenttä osoittaa sydämen pituussuunnassa paperiin päin, mitä kuvaavat vihreät ristit. "
            "Vasemmalla umpinainen rautasydän: siinä kiertää yksi suuri pyörrevirtasilmukka koko poikkileikkauksen "
            "ympäri. Oikealla sydän on koottu ohuista levyistä, joiden välissä on eristekerros: pyörrevirrat kiertävät "
            "vain kunkin kapean levyn sisällä pieninä ja heikkoina silmukoina.")
    f.tex(150, 28, r"\text{umpinainen sydän}", "middle", w=220)
    f.tex(450, 28, r"\text{levyistä koottu sydän}", "middle", w=250)
    f.line(300, 20, 300, 330, RULE, 2, "6 6")
    def crosses(x0, y0, w, h):
        for i in range(3):
            for j in range(3):
                cx, cy = x0 + w * (i + 1) / 4, y0 + h * (j + 1) / 4
                f.line(cx - 7, cy - 7, cx + 7, cy + 7, FIELD, 2.5); f.line(cx + 7, cy - 7, cx - 7, cy + 7, FIELD, 2.5)
    # solid core: one big loop
    x0, y0, w, h = 50, 86, 200, 194
    f.rect(x0, y0, w, h, H.grad(f, "kal76c-iron", METAL_EDGE, IRON), INK, 2.5, 4)
    crosses(x0, y0, w, h)
    def big():
        f.rect(x0 + 18, y0 + 18, w - 36, h - 36, "none", CURRENT, 3.5, 22)
        f.path(f"M{x0 + 94},{y0 + 18} l14,-7 v14 Z", CURRENT)               # anticlockwise: on the top side to the left
        f.tex(x0 + 100, y0 + h + 30, r"\text{suuri pyörrevirta}", "middle", w=200)
    step(f, "a", big)
    # laminated core: five sheets with insulation between them, a thin loop in each
    x0 = 350
    sw = 32
    for k in range(5):
        xs = x0 + k * (sw + 10)
        f.rect(xs, y0, sw, h, H.grad(f, f"kal76c-sheet{k}", METAL_EDGE, IRON), INK, 2, 2)
        step(f, "b", lambda: f.rect(xs + 7, y0 + 16, sw - 14, h - 32, "none", CURRENT, 2, 8))
        if k < 4: f.rect(xs + sw, y0, 10, h, SAND_LIGHT, INK, 1, 0)
    for i in range(5):
        for j in range(3):
            cx, cy = x0 + (sw + 10) * i + sw / 2, y0 + h * (j + 1) / 4
            f.line(cx - 4, cy - 4, cx + 4, cy + 4, FIELD, 2); f.line(cx + 4, cy - 4, cx - 4, cy + 4, FIELD, 2)
    step(f, "b", lambda: f.tex(x0 + 100, y0 + h + 30, r"\text{eristetyt levyt}", "middle", w=190))
    f.tex(x0 + 100, y0 - 22, r"\overline{B}\ \text{paperiin}", "middle", FIELD, w=170)
    return f.svg()


FIGURES = {"core": core, "title": title, "ring-near": ring_near, "ring-away": ring_away, "what-if": what_if, "two-bodies": two_bodies,
           "tube": tube, "rod": rod, "drop": drop, "coil": coil, "coil-ans": coil_ans}
