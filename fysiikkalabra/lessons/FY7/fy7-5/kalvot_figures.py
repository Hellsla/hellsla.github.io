"""Figures only the lesson slides of fy7-5 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in figures.py:
force red, velocity blue, magnetic field and flux green, electric field brown, N pole and S pole; a cross is into the
page. The induced voltage is drawn in ink."""
import importlib.util
import math
import pathlib
import re
from figlib import Fig, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, COPPER, IRON, ALUMINIUM, GOOD, GOOD_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, n

FORCE, VEL, FIELD, EFIELD, NPOLE, SPOLE = HOT, COLD, GOOD, "#8a5f22", HOT_LIGHT, COLD_LIGHT
MARK, BAND = "#7a5200", "#ffc914"      # the slides' accent for the one thing in focus

# the graph's data are the lesson figure's own (figures.py): the same coil, field and speed
_spec = importlib.util.spec_from_file_location("fy75_lesson_figures", pathlib.Path(__file__).with_name("figures.py"))
_lesson = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_lesson)


def step_only(f, key, until, draw):
    """A group that is there during one step only (the next step takes its place; going back brings it back)."""
    f.add(f'<g class="f" data-f="{key}"><g data-until="{until}">'); draw(); f.add("</g></g>")


def _lesson_flux(t):
    """The flux (mWb) through one turn: B times the area inside the field, the lesson's own coil and field."""
    return _lesson.B_COIL * _lesson.SIDE * _lesson.coil_overlap(t) * 1e3


def flux_points():
    """The slide's flux graph, straight between these: the coil comes in during B and leaves in half that time (D)."""
    full = round(_lesson_flux(2.0), 9)
    return [(0.0, 0.0), (0.5, 0.0), (1.5, full), (2.5, full), (3.0, 0.0), (4.0, 0.0)]


def flux_mwb(t):
    pts = flux_points()
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t <= t1: return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return pts[-1][1]


def intervals():
    """[(letter, t0, t1, slope mWb/s, e mV)]: e = -N ΔΦ/Δt from the flux graph and the lesson's own N."""
    out, pts = [], flux_points()
    for letter, (t0, v0), (t1, v1) in zip("ABCDE", pts, pts[1:]):
        slope = round((v1 - v0) / (t1 - t0), 9)
        out.append((letter, t0, t1, slope, 0.0 if slope == 0 else round(-_lesson.N_COIL * slope, 9)))    # mWb/s · turns = mV
    return out


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def cross(f, x, y, d=10, colour=FIELD, w=4):
    f.line(x - d, y - d, x + d, y + d, colour, w, cap="round"); f.line(x + d, y - d, x - d, y + d, colour, w, cap="round")


def magnet(f, x, y, w, h, size=40, letters=True):
    """S on the left, N on the right."""
    f.rect(x, y, w / 2, h, SPOLE, INK, 3, 5); f.rect(x + w / 2, y, w / 2, h, NPOLE, INK, 3, 5)
    if not letters: return
    f.tex(x + w / 4, y + h / 2, r"\text{S}", "middle", INK, size); f.tex(x + 3 * w / 4, y + h / 2, r"\text{N}", "middle", INK, size)


def coil(f, x0, x1, cy, ry, turns, w=5):
    d = (x1 - x0) / (turns - 1)
    for k in range(turns):
        f.add(f'<ellipse cx="{n(x0 + k * d)}" cy="{n(cy)}" rx="12" ry="{n(ry)}" fill="none" stroke="{COPPER}" stroke-width="{w:g}"/>')


def meter(f, cx, cy, r, angle):
    f.circle(cx, cy, r, WHITE, INK, 3.5)
    px, py = cx, cy + r * 0.45
    for a in range(-50, 51, 25):
        t = math.radians(a)
        f.line(px + r * 0.72 * math.sin(t), py - r * 0.72 * math.cos(t), px + r * 0.9 * math.sin(t), py - r * 0.9 * math.cos(t),
               INK if a == 0 else MUTED, 3.5)
    t = math.radians(angle)
    f.line(px, py, px + r * 0.84 * math.sin(t), py - r * 0.84 * math.cos(t), HOT, 5, cap="round")
    f.circle(px, py, 6, INK)


def leads(f, x0, x1, ytop, mx, my):
    f.path(f"M{x0},{ytop} C{x0},{ytop - 50} {mx - 34},{my + 100} {mx - 26},{my + 48}", stroke=INK, w=3)
    f.path(f"M{x1},{ytop} C{x1},{ytop - 50} {mx + 34},{my + 100} {mx + 26},{my + 48}", stroke=INK, w=3)


def title():
    f = Fig("k75-title", 480, "Sauvamagneetti ja käämi, johon on kytketty jännitemittari.", width=520, size=42)
    cy = 370
    leads(f, 285, 480, cy - 75, 383, 110)
    f.circle(383, 110, 82, WHITE, INK, 4); f.tex(383, 110, r"\text{V}", "middle", INK, 70)
    coil(f, 285, 480, cy, 75, 7, 7)
    magnet(f, 24, cy - 36, 210, 72, 44)
    return crop(f.svg(), 14, 18, 496, 440)


def wholly():
    f = Fig("k75-wholly", 270, "Neliön muotoinen käämi on kokonaan magneettikentän alueella ja liikkuu oikealle. Kenttä osoittaa paperiin päin, ja käämin päät on kytketty jännitemittariin.", width=600, size=40)
    f.rect(100, 14, 390, 242, GOOD_LIGHT, FIELD, 3, 0, 'fill-opacity="0.4" stroke-dasharray="12 8"')
    for i in range(8):
        for j in range(4):
            if not (i in (5, 6) and j == 1):    # room for the velocity and its letter
                cross(f, 125 + 48 * i, 46 + 60 * j, 8, FIELD, 3.5)
    f.rect(197, 66, 144, 140, "none", COPPER, 10, 4)    # its sides run between the crosses
    f.arrow(354, 136, 462, 136, VEL, 8, 28)
    f.tex(420, 102, r"\overline{v}", "middle", VEL, 44)
    f.tex(518, 40, r"\overline{B}", "start", FIELD, 46)
    return f.svg()


def _option(fid, angle, text, label):
    f = Fig(fid, 270, label, width=330, size=34)
    meter(f, 165, 104, 96, angle)
    f.tex(165, 236, r"\text{" + text + "}", "middle", INK, 34, 320)
    return f.svg()


def opt_same(): return _option("k75-oa", -36, "kuin tullessa", "Mittarin neula on kääntynyt vasemmalle kuten kenttään tullessa.")
def opt_zero(): return _option("k75-ob", 0, "nolla", "Mittarin neula on nollassa.")
def opt_rev(): return _option("k75-oc", 36, "päinvastainen", "Mittarin neula on kääntynyt oikealle.")
def opt_max(): return _option("k75-od", -52, "suurin", "Mittarin neula on kääntynyt kokonaan vasemmalle.")


def faraday():
    f = Fig("k75-faraday", 650, "Faradayn koe kolmessa vaiheessa: magneetti työnnetään käämiin ja neula kääntyy oikealle, magneetti on paikallaan käämin sisällä ja neula on nollassa, magneetti vedetään pois ja neula kääntyy vasemmalle.", width=600, size=36)
    for k, (title_, mx, v, angle) in enumerate(((r"\text{sisään}", 20, 1, 36), (r"\text{paikallaan}", 249, 0, 0), (r"\text{ulos}", 20, -1, -36))):
        oy = 210 * k
        f.tex(20, oy + 40, title_, "start", INK, 40, 240)
        cy = oy + 130
        f.path(f"M260,{cy - 50} C300,{cy - 120} 440,{cy - 100} 470,{cy - 40}", stroke=INK, w=3)
        f.path(f"M370,{cy + 50} C420,{cy + 90} 500,{cy + 70} 524,{cy + 26}", stroke=INK, w=3)
        meter(f, 516, cy - 24, 62, angle)
        magnet(f, mx, cy - 24, 132, 48, 30, bool(v))    # inside the coil the letters come over the turns
        coil(f, 260, 370, cy, 50, 6, 5)
        if not v:    # the magnet is inside the coil: its letters are drawn again, over the turns
            for x, pole, colour in ((mx + 33, "S", SPOLE), (mx + 99, "N", NPOLE)):
                f.rect(x - 14, cy - 17, 28, 34, colour, "none", 0, 6)
                f.tex(x, cy, r"\text{%s}" % pole, "middle", INK, 30)
        if v:
            x1, x2 = (50, 160) if v > 0 else (160, 50)
            f.arrow(x1, cy - 48, x2, cy - 48, VEL, 7, 24)
            f.tex(188, cy - 52, r"\overline{v}", "middle", VEL, 40)
        if k < 2: f.line(10, oy + 204, 590, oy + 204, RULE, 3, "8 8")
    return f.svg()


def _induce(wide=True):
    """The magnet and the coil, one click a state; each state adds its observation row."""
    f = Fig("k75-induce" if wide else "k75-induce-n", 470 if wide else 840, "Magneetti ja käämi vaiheittain: magneetti on käämin ulkopuolella ja mittari näyttää nollaa; magneetti liikkuu käämiin ja neula kääntyy oikealle; magneetti on paikallaan käämin sisällä ja neula on nollassa; magneetti liikkuu ulos ja neula kääntyy vasemmalle; nopeampi liike sisään kääntää neulaa enemmän.", width=1300 if wide else 780, size=44)
    cy, ry, mw, mh = 340, 112, 270, 96
    x0, x1, mx, my, r = 450, 750, 600, 108, 105
    turns = lambda: coil(f, x0, x1, cy, ry, 8, 10)
    f.path(f"M{x0},{cy - ry} C{x0},{my + 40} {x0 + 10},{my} {mx - r},{my}", stroke=INK, w=4)
    f.path(f"M{x1},{cy - ry} C{x1},{my + 40} {x1 - 10},{my} {mx + r},{my}", stroke=INK, w=4)
    turns()

    def state(x, angle, vx, inside):
        meter(f, mx, my, r, angle)
        magnet(f, x, cy - mh / 2, mw, mh, 58, not inside)
        if inside:        # the turns cross the magnet: they are drawn again in front of it
            turns()
            for lx, pole, colour in ((x + mw / 4, "S", SPOLE), (x + 3 * mw / 4, "N", NPOLE)):
                f.rect(lx - 22, cy - 30, 44, 60, colour, "none", 0, 8)
                f.tex(lx, cy, r"\text{%s}" % pole, "middle", INK, 52)
        if vx:
            xa, xb = (x + 20, x + 20 + vx) if vx > 0 else (x + 20 - vx, x + 20)
            f.arrow(xa, cy - 92, xb, cy - 92, VEL, 12, 38)
            f.tex((xa + xb) / 2, cy - 145, r"\overline{v}", "middle", VEL, 60)

    # (magnet's x, needle angle, velocity arrow, inside the coil)
    states = [(20, 0, 0, False), (150, 30, 130, False), (465, 0, 0, True), (130, -30, -130, False), (150, 52, 250, False)]
    rows = ["paikallaan: 0", "sisään: oikealle", "paikallaan käämissä: 0", "ulos: vasemmalle", "nopeammin: enemmän"]

    def row(k):
        x, y = (810, 86 + 84 * k) if wide else (110, 530 + 68 * k)
        f.tex(x, y, r"\text{%s}" % rows[k], "start", INK, 52, 490 if wide else 660)
    keys = ["g1", "g2", "g3", "g4"]
    row(0)
    f.add('<g data-until="g1">'); state(*states[0]); f.add("</g>")
    for i, key in enumerate(keys):
        if i < len(keys) - 1:
            step_only(f, key, keys[i + 1], lambda s=states[i + 1]: state(*s))
        else:
            step(f, key, lambda s=states[i + 1]: state(*s))
        step(f, key, lambda k=i + 1: row(k))

    return f.svg()


def induce(): return _induce()
def induce_narrow(): return _induce(False)


def _ways(narrow):
    """Four ways to change the flux: a row on the wide slide, two by two on a phone."""
    f = Fig("k75-ways-n" if narrow else "k75-ways", 520 if narrow else 270, "Neljä tapaa muuttaa silmukan läpi kulkevaa magneettivuota: magneetti liikkuu, silmukka kääntyy, silmukan pinta-ala muuttuu, sähkömagneetin virta kytketään.", width=520 if narrow else 1080, size=34)
    if narrow:
        f.line(260, 10, 260, 510, RULE, 3, "8 8"); f.line(10, 260, 510, 260, RULE, 3, "8 8")
    else:
        for x in (270, 540, 810): f.line(x, 10, x, 260, RULE, 3, "8 8")
    at = ((0, 0), (0, 0), (0, 0), (0, 0)) if narrow else ((0, 0), (10, 0), (540, -250), (550, -250))
    f.add('<g transform="translate(%d %d)">' % at[0])
    # magnet moves
    magnet(f, 20, 90, 130, 48, 32)
    f.arrow(40, 60, 130, 60, VEL, 6, 22)
    coil(f, 175, 225, 114, 55, 4, 5)
    f.tex(130, 225, r"\text{liike}", "middle", INK, 34, 200)
    f.add("</g>")
    f.add('<g transform="translate(%d %d)">' % at[1])
    # loop turns
    for y in (70, 112, 154):
        f.line(300, y, 478, y, FIELD, 3); f.path(f"M496,{y} l-20,-8 v16 Z", FIELD)
    f.add(f'<ellipse cx="390" cy="112" rx="34" ry="76" fill="none" stroke="{COPPER}" stroke-width="8"/>')
    f.path("M312,70 A90,90 0 0 1 362,26", stroke=INK, w=5)
    f.path("M376,20 L354,18 L362,40 Z", INK)
    f.tex(390, 225, r"\text{kääntyminen}", "middle", INK, 34, 240)
    f.add("</g>")
    f.add('<g transform="translate(%d %d)">' % at[2])
    # area changes
    for x, y in ((55, 328), (55, 402), (122, 328), (122, 402), (190, 328), (190, 402)):
        cross(f, x, y, 8, FIELD, 3.5)
    f.rect(40, 310, 180, 110, "none", COPPER, 8, 3)
    f.rect(70, 340, 80, 50, "none", COPPER, 5, 3, 'stroke-dasharray="9 7"')
    f.arrow(212, 365, 160, 365, VEL, 6, 20)
    f.tex(130, 475, r"\text{pinta-ala}", "middle", INK, 34, 220)
    f.add("</g>")
    f.add('<g transform="translate(%d %d)">' % at[3])
    # current switched: electromagnet and a coil beside it
    f.rect(285, 345, 120, 44, IRON, INK, 3, 4)
    for k in range(5):
        f.add(f'<ellipse cx="{305 + 20 * k}" cy="367" rx="8" ry="38" fill="none" stroke="{COPPER}" stroke-width="5"/>')
    coil(f, 440, 484, 367, 44, 3, 5)
    f.tex(390, 475, r"\text{virta päälle}", "middle", INK, 34, 240)
    f.add("</g>")
    return f.svg()


def ways(): return _ways(False)
def ways_narrow(): return _ways(True)


def _flux(wide):
    """Three positions of a loop; each flux appears as a step, after the class has guessed."""
    f = Fig("k75-flux-w" if wide else "k75-flux", 330 if wide else 600, "Kolme silmukan asentoa vaakasuorassa kentässä: kohtisuorassa vuo on B kertaa A, vinossa pienempi ja kentän suuntaisena nolla.", width=1200 if wide else 580, size=40)
    for k, (tilt, label) in enumerate(((0, r"\Phi = BA"), (55, r"\Phi < BA"), (90, r"\Phi = 0"))):
        ox, cy = (400 * k, 135) if wide else (0, 100 + 200 * k)
        # in the parallel case no line runs through the loop's outline
        ys = [cy + d for d in ((-75, -50, -30, 30, 50, 75) if tilt == 90 else (-75, -45, -15, 15, 45, 75))]
        for y in ys:
            f.line(ox + 20, y, ox + 270, y, FIELD, 3.5)
            f.path(f"M{ox + 284},{y} l-22,-9 v18 Z", FIELD)
        f.add(f'<ellipse cx="{ox + 135}" cy="{cy}" rx="20" ry="86" fill="{GOOD_LIGHT}" fill-opacity="0.35" stroke="{COPPER}" stroke-width="8" transform="rotate({-tilt} {ox + 135} {cy})"/>')
        step(f, f"g{k + 1}", lambda: f.tex(ox + 150, 280, label, "middle", INK, 52, 300) if wide else f.tex(320, cy + 14, label, "start", INK, 44, 260))
        if k == 0: f.tex(ox + 296 if wide else 320, cy - 62, r"\overline{B}", "start", FIELD, 44)
        if k < 2:
            if wide: f.line(ox + 370, 20, ox + 370, 310, RULE, 3, "8 8")
            else: f.line(20, cy + 100, 560, cy + 100, RULE, 3, "8 8")
    return crop(f.svg(), 0, 32, 1200, 292) if wide else f.svg()


def flux(): return _flux(False)
def flux_wide(): return _flux(True)


def turn():
    f = Fig("k75-turn", 500, "Käämi voimakkaassa vaakasuorassa magneettikentässä: aluksi käämin taso on kohtisuorassa kenttää vastaan, lopuksi kentän suuntainen.", width=500, size=40)
    for y in (70, 140, 210, 290, 360, 430):
        f.line(20, y, 455, y, FIELD, 3.5)
        f.path(f"M478,{y} l-24,-10 v20 Z", FIELD)
    f.tex(470, 30, r"\overline{B}", "end", FIELD, 46)
    f.add(f'<ellipse cx="130" cy="250" rx="28" ry="100" fill="{GOOD_LIGHT}" fill-opacity="0.45" stroke="{COPPER}" stroke-width="10"/>')
    f.add(f'<ellipse cx="350" cy="250" rx="28" ry="100" fill="{GOOD_LIGHT}" fill-opacity="0.45" stroke="{COPPER}" stroke-width="10" transform="rotate(-90 350 250)"/>')
    f.path("M165,158 Q240,80 305,200", stroke=INK, w=6)
    f.path("M316,222 L290,204 L314,190 Z", INK)
    f.tex(130, 470, r"\text{aluksi}", "middle", INK, 38, 180)
    f.tex(350, 470, r"\text{lopuksi}", "middle", INK, 38, 180)
    return f.svg()


def law():
    f = Fig("k75-law", 540, "Käämi, jossa on N kierrosta, magneettikentässä, joka on käämin akselin suuntainen. Magneettivuon tiheys kasvaa, ja käämin päihin kytketty jännitemittari mittaa jännitteen suuruuden.", width=520, size=40)
    for y in (300, 370, 440):
        f.line(30, y, 470, y, FIELD, 3.5)
        f.path(f"M494,{y} l-24,-10 v20 Z", FIELD)
    f.tex(512, 252, r"\overline{B}\ \text{kasvaa}", "end", FIELD, 38, 200)
    leads(f, 160, 340, 275, 250, 100)
    f.circle(250, 100, 72, WHITE, INK, 3.5)
    f.tex(250, 100, r"\text{V}", "middle", INK, 56)
    coil(f, 160, 340, 370, 95, 8, 8)
    f.tex(345, 100, r"|e_\text{ka}|", "start", INK, 48, 160)
    f.tex(250, 510, r"N\ \text{kierrosta}", "middle", INK, 38, 260)
    return f.svg()


def _graph(mode):
    """mode: "wide" (the slide), "narrow" (a phone: the direction and the law under the graphs)."""
    wide = mode == "wide"
    Sx = 180 if wide else 104
    f = Fig("k75-graph-" + mode, 702 if wide else 1455, "Kaksi kuvaajaa samalla aika-akselilla, nollasta neljään sekuntiin, väleinä A–E. Ylempi: kymmenen kierroksen käämin yhden kierroksen magneettivuo on nolla välillä A, kasvaa välillä B arvoon 2,0 mWb, pysyy vakiona välillä C, pienenee nollaan välillä D kaksi kertaa nopeammin kuin se kasvoi ja on nolla välillä E. Alempi: induktiojännite on nolla väleillä A, C ja E, miinus 20 mV välillä B ja plus 40 mV välillä D. Positiivinen suunta: vuo paperiin päin, jännite myötäpäivään.", width=1500 if wide else 700, size=34)
    X = lambda t: 160 + Sx * t
    P = lambda v: 250 - 82 * v                 # flux, mWb
    E = lambda v: 520 - 2.9 * v                # voltage, mV
    top, mid, bot = 46, 300, 630
    iv = intervals()
    for k, (letter, t0, t1, slope, e) in enumerate(iv):
        def band():
            f.rect(X(t0), top, X(t1) - X(t0), 252 - top, BAND, None, 0, 0, 'fill-opacity="0.22"')
            f.rect(X(t0), 390, X(t1) - X(t0), bot - 390, BAND, None, 0, 0, 'fill-opacity="0.22"')
        step_only(f, f"g{k + 1}", f"g{k + 2}", band)
    for t0 in (iv[1][1], iv[2][1], iv[3][1], iv[4][1]):
        f.line(X(t0), top, X(t0), bot, MUTED, 2, "8 7")
    for letter, t0, t1, *_ in iv:
        f.tex((X(t0) + X(t1)) / 2, 58, r"\text{%s}" % letter, "middle", INK, 50, 80)
    # flux graph
    for v in (1, 2):
        f.line(160, P(v), X(4), P(v), RULE_LIGHT, 2)
        f.line(150, P(v), 160, P(v), INK, 3); f.tex(142, P(v), fi(v), "end")
    f.arrow(158, P(0), X(4) + 36, P(0), INK, 3, 15); f.arrow(160, 253, 160, 56, INK, 3, 15)
    f.tex(142, P(0), "0", "end")
    f.tex(0, 24 if wide else -22, r"\Phi\ (\text{mWb})", "start", FIELD, 34, 115 if wide else 300)
    pts = [(t, flux_mwb(t)) for t in (0, iv[1][1], iv[2][1], iv[3][1], iv[4][1], 4)]
    f.path("M" + " L".join(f"{n(X(t))},{n(P(v))}" for t, v in pts), stroke=FIELD, w=8)
    # voltage axes: there from the start, empty
    for v in (40, 20, -20):
        f.line(160, E(v), X(4), E(v), RULE_LIGHT, 2)
        f.line(150, E(v), 160, E(v), INK, 3); f.tex(142, E(v), fi(v), "end")
    f.arrow(158, E(0), X(4) + 36, E(0), INK, 3, 15); f.arrow(160, bot, 160, 382, INK, 3, 15)
    f.tex(142, E(0), "0", "end")
    f.tex(0, 366, r"e\ (\text{mV})", "start", INK, 34, 115)
    for t in (1, 2, 3, 4):
        f.line(X(t), bot - 8, X(t), bot, INK, 3); f.tex(X(t), bot + 27, fi(t), "middle")
    f.line(160, bot, X(4), bot, RULE, 2)
    f.tex(X(4) + (90 if wide else 100), bot + 27, r"t\ (\text{s})", "end", INK, 34, 90)
    def direction(x, y):       # the positive direction: the square coil seen from the front
        f.rect(x, y, 130, 130, GOOD_LIGHT, COPPER, 9, 4, 'fill-opacity="0.45"')
        for dx in (35, 95):
            for dy in (35, 95):
                cross(f, x + dx, y + dy, 11, FIELD, 5)
        f.path(f"M{x - 25},{y + 88} C{x - 50},{y + 22} {x - 20},{y - 30} {x + 48},{y - 30}", stroke=INK, w=6)
        f.path(f"M{x + 70},{y - 29} L{x + 40},{y - 43} L{x + 41},{y - 15} Z", INK)

    def law(x, y, half):
        f.rect(x - half, y, 2 * half, 250, GOOD_LIGHT, None, 0, 14, 'fill-opacity="0.6"')
        f.tex(x, y + 78, r"e = -N\,\dfrac{\Delta\Phi}{\Delta t}", "middle", INK, 56, 900)
        f.tex(x, y + 195, r"\dfrac{\Delta\Phi}{\Delta t}\text{: kulmakerroin}", "middle", INK, 34, 900)

    def numbers():            # interval B with its numbers, between the graphs, and what the minus says
        letter, t0, t1, slope, e = iv[1]
        head = r"\text{B: }e = -%d \cdot %s\,\text{mWb} : %s\,\text{s}" % (_lesson.N_COIL, fi(slope * (t1 - t0), 1), fi(t1 - t0, 1))
        value = r" = -%s\,\text{mV}" % fi(abs(e))
        lines = [head + value] if wide else [head, value.strip()]
        lines.append(r"\text{Miinus kertoo suunnan.}")
        for k, line in enumerate(lines):
            f.tex(X(2) if wide else 350, mid - 18 + 46 * k if wide else 1338 + 44 * k, line, "middle", INK, 36 if wide else 30, 900, True)

    def block(x, y):          # turns, and the positive direction beside its coil
        f.tex(x + 250, y + 22, r"N = %d\ \text{kierrosta}" % _lesson.N_COIL, "middle", INK, 44, 500)
        f.tex(x + 250, y + 82, r"\text{positiivinen suunta}", "middle", INK, 34, 500)
        direction(x + 60, y + 150)
        f.tex(x + 225, y + 160, r"\Phi > 0:", "start", FIELD, 40, 200)
        f.tex(x + 225, y + 205, r"\text{paperiin päin}", "start", FIELD, 34, 300)
        f.tex(x + 225, y + 260, r"e > 0:", "start", INK, 40, 200)
        f.tex(x + 225, y + 305, r"\text{myötäpäivään}", "start", INK, 34, 300)
    if wide:
        f.line(975, 30, 975, 640, RULE, 2)
        block(990, 10)
    else:
        block(90, 695)
    for k, (letter, t0, t1, slope, e) in enumerate(iv):
        g = f"g{k + 1}"

        def seg():
            if k and iv[k - 1][4] != e:       # the jump from the previous interval's value
                f.line(X(t0), E(iv[k - 1][4]), X(t0), E(e), INK, 3, "4 6")
            f.line(X(t0), E(e), X(t1), E(e), INK, 9)
        step(f, g, seg)

        def focus():
            y0, y1 = P(flux_mwb(t0)), P(flux_mwb(t1))
            f.line(X(t0), y0, X(t1), y1, MARK, 14, cap="round")
            f.line(X(t0), E(e), X(t1), E(e), MARK, 15, cap="round")
            if slope:                          # the slope triangle, its time side on top
                up = slope > 0
                xa, xb, hi = X(t0), X(t1), min(y0, y1)
                xv = xa if up else xb
                f.line(xa, hi, xb, hi, MARK, 4, "10 6"); f.line(xv, max(y0, y1), xv, hi, MARK, 4, "10 6")
                f.tex((xa + xb) / 2 + (22 if up else 12), hi + 26, r"\Delta t", "middle", MARK, 34, 90)
                f.tex(xv + 14, hi + 78, r"\Delta\Phi", "start", MARK, 34, 90)      # beside its leg, clear of the line
            ev = "0" if not e else ("+" if e > 0 else "-") + fi(abs(e)) + r"\,\text{mV}"
            sign = "+" if slope > 0 else "-"
            sl = "0" if not slope else (r"\Delta\Phi : \Delta t = " + sign + fi(abs(slope * (t1 - t0)), 1) + r"\,\text{mWb} : "
                                        + fi(t1 - t0, 1) + r"\,\text{s}")
            size = 36 if wide else 30
            f.tex(X(2), mid - 18, r"\text{kulmakerroin }" + sl, "middle", MARK, size, 900, True)
            f.tex(X(2), mid + 28, r"\Rightarrow\ e = " + ev, "middle", MARK, size, 500, True)
        step_only(f, g, f"g{k + 2}", focus)
    step(f, "g6", lambda: (numbers(), law(1240, 370, 250) if wide else law(350, 1045, 300)))
    return f.svg()


def graph(): return _graph("wide")
def graph_narrow(): return crop(_graph("narrow"), 0, -50, 700, 1505)


def _ex1(solved):
    f = Fig("k75-ex1s" if solved else "k75-ex1", 540, "Käämi sähkömagneetin napojen välissä, kenttä käämin akselin suuntainen. Magneettivuon tiheys pienenee 0,45 teslasta 0,15 teslaan.", width=520, size=40)
    f.rect(15, 80, 80, 230, NPOLE, INK, 3, 8); f.rect(425, 80, 80, 230, SPOLE, INK, 3, 8)
    f.tex(55, 195, r"\text{N}", "middle", INK, 46); f.tex(465, 195, r"\text{S}", "middle", INK, 46)
    for y in (115, 275):
        f.arrow(105, y, 410, y, FIELD, 5, 22)
    f.tex(130, 76, r"\overline{B}", "middle", FIELD, 46)
    for y in (165, 225):
        f.arrow(105, y, 410, y, FIELD, 3.5, 18)
    for k in range(6):                                     # square turns, seen a little from the side
        f.rect(198 + 22 * k, 133, 14, 124, "none", COPPER, 7, 4)
    f.line(176, 133, 176, 257, INK, 3); f.line(166, 133, 186, 133, INK, 3); f.line(166, 257, 186, 257, INK, 3)
    f.tex(152, 195, "a", "middle", INK, 40)
    f.path("M205,257 C205,310 220,330 232,352", stroke=INK, w=3)
    f.path("M315,257 C315,310 300,330 288,352", stroke=INK, w=3)
    if solved:
        meter(f, 260, 390, 46, -36)    # the field weakens: the other way from a field that grows
    else:
        f.circle(260, 390, 46, WHITE, INK, 3.5); f.tex(260, 390, r"\text{V}", "middle", INK, 40)
    f.tex(260, 470, r"\overline{B}\text{:}\ 0{,}45\,\text{T} \to 0{,}15\,\text{T}", "middle", INK, 40, 420)
    if solved:
        f.tex(330, 390, r"|e| \approx 0{,}29\,\text{V}", "start", INK, 32, 205)
    else:
        f.tex(330, 390, "e = {?}", "start", INK, 40, 130)
    f.tex(260, 24, r"a = 6{,}0\,\text{cm}", "middle", INK, 40, 300)
    return f.svg()


def ex1(): return _ex1(False)


def _rails(f, ytop, ybot, rx):
    for y in (ytop, ybot):
        f.rect(60, y - 8, 440, 16, ALUMINIUM, INK, 2.5, 3)
    f.line(60, ytop, 36, ytop, INK, 3); f.line(60, ybot, 36, ybot, INK, 3)
    mid = (ytop + ybot) / 2
    f.line(36, ytop, 36, mid - 30, INK, 3); f.line(36, mid + 30, 36, ybot, INK, 3)
    f.circle(36, mid, 30, WHITE, INK, 3); f.tex(36, mid, r"\text{V}", "middle", INK, 34)
    f.rect(rx - 11, ytop - 22, 22, ybot - ytop + 44, COPPER, INK, 2.5, 4)


def rod():
    f = Fig("k75-rod", 560, "Kuva ylhäältä: tanko liikkuu kiskoilla oikealle, kenttä paperiin päin. Elektroniin magneettinen voima alaspäin ja sähköinen voima ylöspäin. Tangon yläpää on positiivinen, alapää negatiivinen, sähkökenttä alaspäin.", width=600, size=40)
    ytop, ybot, rx = 130, 440, 340
    for x in (100, 160, 475):
        for y in (190, 285, 380):
            cross(f, x, y, 12, FIELD, 4.5)
    f.tex(130, 70, r"\overline{B}", "middle", FIELD, 48)
    _rails(f, ytop, ybot, rx)
    f.arrow(rx - 30, 50, rx + 120, 50, VEL, 8, 28); f.tex(rx + 140, 50, r"\overline{v}", "start", VEL, 48)
    def E():
        f.arrow(262, 180, 262, 390, EFIELD, 6, 24); f.tex(244, 285, r"\overline{E}", "end", EFIELD, 46)
    def Fm():
        f.arrow(rx, 305, rx, 398, WHITE, 17, 42); f.arrow(rx, 305, rx, 392, FORCE, 9, 30); f.tex(rx + 28, 368, r"\overline{F}_\text{m}", "start", FORCE, 46)
    def Fs():
        f.arrow(rx, 265, rx, 172, WHITE, 17, 42); f.arrow(rx, 265, rx, 178, FORCE, 9, 30); f.tex(rx + 28, 206, r"\overline{F}_\text{s}", "start", FORCE, 46)
    step(f, "Fm", Fm)
    def signs():
        f.tex(rx + 30, 92, "+", "start", INK, 52); f.tex(rx + 30, 482, "-", "start", INK, 52)
    step(f, "Es", lambda: (E(), Fs(), signs()))
    f.circle(rx, 285, 20, WHITE, INK, 3); f.line(rx - 10, 285, rx + 10, 285, INK, 4)
    f.line(540, ytop, 540, ybot, INK, 3); f.line(528, ytop, 552, ytop, INK, 3); f.line(528, ybot, 552, ybot, INK, 3)
    f.tex(562, 285, "l", "start", INK, 48)
    return f.svg()


def _ex2(solved):
    f = Fig("k75-ex2s" if solved else "k75-ex2", 500, "Kuva ylhäältä: tanko liukuu kiskoilla oikealle, kenttä paperiin päin. Kiskojen väli 0,60 m, vauhti 1,6 m/s, magneettivuon tiheys 0,35 T.", width=600, size=40)
    ytop, ybot, rx = 120, 390, 320
    for x in (110, 185, 260, 385, 455):
        for y in (175, 255, 335):
            cross(f, x, y, 11, FIELD, 4.5)
    if solved:
        f.rect(rx, ytop + 8, 100, ybot - ytop - 16, GOOD_LIGHT, FIELD, 3, 0, 'fill-opacity="0.75" stroke-dasharray="10 7"')
        f.tex(rx + 50, 455, r"\Delta A = l\,v\,\Delta t", "middle", INK, 40, 320)
    else:
        f.tex(rx, 455, r"B = 0{,}35\,\text{T}", "middle", INK, 40, 300)
    _rails(f, ytop, ybot, rx)
    f.arrow(rx + 25, 56, rx + 135, 56, VEL, 8, 28)
    f.tex(rx, 56, r"1{,}6\,\text{m/s}", "end", VEL, 40, 200)
    f.line(530, ytop, 530, ybot, INK, 3); f.line(518, ytop, 542, ytop, INK, 3); f.line(518, ybot, 542, ybot, INK, 3)
    f.tex(548, 225, "l", "start", INK, 48)
    return f.svg()


def ex2(): return _ex2(False)
def ex2s(): return _ex2(True)


def dynamo():
    f = Fig("k75-dynamo", 570, "Periaatekuva napadynamosta: rengasmagneetti, jossa N- ja S-navat vuorottelevat, pyörii navan mukana. Keskellä on kiinteät käämit säteittäisten rautasydänten ympärillä, jokaisen käämin akseli kohti magneettinapaa. Käämeiltä lähtee kaksi johdinta lamppuun.", width=600, size=38)
    cx, cy = 250, 270
    pt = lambda r, a: f"{n(cx + r * math.cos(a))},{n(cy - r * math.sin(a))}"
    for k in range(8):
        a0, a1 = math.radians(45 * k), math.radians(45 * (k + 1))
        f.path(f"M{pt(210, a0)} A210,210 0 0 0 {pt(210, a1)} L{pt(146, a1)} A146,146 0 0 1 {pt(146, a0)} Z", NPOLE if k % 2 == 0 else SPOLE, INK, 3)
        am = (a0 + a1) / 2
        f.tex(cx + 178 * math.cos(am), cy - 178 * math.sin(am), r"\text{N}" if k % 2 == 0 else r"\text{S}", "middle", INK, 36)
    # the fixed iron cores, one towards each pole, with a coil round each
    for k in range(8):
        deg = 22.5 + 45 * k
        f.add(f'<g transform="rotate({-deg} {cx} {cy})">')
        f.rect(cx + 20, cy - 11, 112, 22, IRON, INK, 2.5, 2)
        f.rect(cx + 124, cy - 21, 12, 42, IRON, INK, 2.5, 3)
        for j in range(5):
            x = cx + 62 + 12 * j
            f.line(x - 3, cy - 20, x + 3, cy + 20, COPPER, 7, cap="round")
        f.add("</g>")
    f.circle(cx, cy, 34, IRON, INK, 3)
    # two leads from two coils to the lamp, in front of the ring, between the letters
    leads_ = []
    for coil_deg, lead_deg, end in ((-22.5, -41.5, "C420,490 450,480 510,490"), (-67.5, -48.5, "C380,500 420,535 510,522")):
        leads_.append(f"M{pt(100, math.radians(coil_deg))} L{pt(146, math.radians(lead_deg))} L{pt(214, math.radians(lead_deg))} {end}")
    for d in leads_:
        f.path(d, stroke=WHITE, w=9)
    for d in leads_:
        f.path(d, stroke=INK, w=4)
    f.circle(540, 504, 34, WHITE, INK, 3)
    f.add('<g class="f" data-f="g2">')
    r = 236
    a0, a1 = math.radians(60), math.radians(120)
    f.path(f"M{n(cx + r * math.cos(a0))},{n(cy - r * math.sin(a0))} A{r},{r} 0 0 0 {n(cx + r * math.cos(a1))},{n(cy - r * math.sin(a1))}", stroke=VEL, w=9)
    px, py = cx + r * math.cos(a1), cy - r * math.sin(a1)
    ux, uy = -math.sin(a1), -math.cos(a1)
    f.path(f"M{n(px + 30 * ux)},{n(py + 30 * uy)} L{n(px - 16 * uy)},{n(py + 16 * ux)} L{n(px + 16 * uy)},{n(py - 16 * ux)} Z", VEL)
    for k in range(8):                    # the lamp is lit only while the magnet turns
        t = math.radians(45 * k)
        f.line(540 + 42 * math.cos(t), 504 + 42 * math.sin(t), 540 + 58 * math.cos(t), 504 + 58 * math.sin(t), "#e8a800", 5, cap="round")
    f.circle(540, 504, 34, "#ffd43b", INK, 3)
    f.add("</g>")
    f.tex(596, 424, r"\text{lamppu}", "end", INK, 34, 170)
    f.tex(20, 540, r"\text{käämit}", "start", INK, 36, 130)
    f.line(82, 518, cx - 88 * math.cos(math.radians(67.5)) - 10, cy + 88 * math.sin(math.radians(67.5)) + 8, MUTED, 3)
    return f.svg()


FIGURES = {"induce-narrow": induce_narrow, "title": title, "wholly": wholly, "opt-same": opt_same, "opt-zero": opt_zero, "opt-rev": opt_rev, "opt-max": opt_max,
           "faraday": faraday, "ways": ways, "ways-narrow": ways_narrow, "flux": flux, "flux-wide": flux_wide, "turn": turn, "law": law, "graph": graph, "graph-narrow": graph_narrow, "induce": induce, "ex1": ex1, 
           "rod": rod, "ex2": ex2, "ex2s": ex2s, "dynamo": dynamo}
