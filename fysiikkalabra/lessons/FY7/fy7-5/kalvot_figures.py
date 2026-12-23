"""Figures only the lesson slides of fy7-5 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in figures.py:
force red, velocity blue, magnetic field and flux green, electric field brown, N pole and S pole; a cross is into the
page. The induced voltage is drawn in ink."""
import math
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, COPPER, IRON, ALUMINIUM, GOOD, GOOD_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, n

FORCE, VEL, FIELD, EFIELD, NPOLE, SPOLE = HOT, COLD, GOOD, "#8a5f22", HOT_LIGHT, COLD_LIGHT


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def cross(f, x, y, d=10, colour=FIELD, w=4):
    f.line(x - d, y - d, x + d, y + d, colour, w, cap="round"); f.line(x + d, y - d, x - d, y + d, colour, w, cap="round")


def magnet(f, x, y, w, h, size=40):
    """S on the left, N on the right."""
    f.rect(x, y, w / 2, h, SPOLE, INK, 3, 5); f.rect(x + w / 2, y, w / 2, h, NPOLE, INK, 3, 5)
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
    f = Fig("k75-title", 480, "Sauvamagneetti työnnetään pohjoisnapa edellä käämiin, ja käämiin kytketyn jännitemittarin neula kääntyy.", width=520, size=42)
    cy = 370
    def circuit():
        leads(f, 285, 480, cy - 75, 383, 110)
        meter(f, 383, 110, 82, 36)
    coil(f, 285, 480, cy, 75, 7, 7)
    def mag():
        magnet(f, 24, cy - 36, 210, 72, 44)
    def arrow():
        f.arrow(60, cy - 100, 215, cy - 100, VEL, 9, 32)
        f.tex(135, cy - 146, r"\overline{v}", "middle", VEL, 52)
    mag()
    step(f, "v", arrow)
    step(f, "e", circuit)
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


def opt_same(): return _option("k75-oa", 36, "kuin tullessa", "Mittarin neula on kääntynyt oikealle kuten kenttään tullessa.")
def opt_zero(): return _option("k75-ob", 0, "nolla", "Mittarin neula on nollassa.")
def opt_rev(): return _option("k75-oc", -36, "päinvastainen", "Mittarin neula on kääntynyt vasemmalle.")
def opt_max(): return _option("k75-od", 52, "suurin", "Mittarin neula on kääntynyt kokonaan oikealle.")


def faraday():
    f = Fig("k75-faraday", 650, "Faradayn koe kolmessa vaiheessa: magneetti työnnetään käämiin ja neula kääntyy oikealle, magneetti on paikallaan käämin sisällä ja neula on nollassa, magneetti vedetään pois ja neula kääntyy vasemmalle.", width=600, size=36)
    for k, (title_, mx, v, angle) in enumerate(((r"\text{sisään}", 20, 1, 36), (r"\text{paikallaan}", 249, 0, 0), (r"\text{ulos}", 20, -1, -36))):
        oy = 210 * k
        f.tex(20, oy + 40, title_, "start", INK, 40, 240)
        cy = oy + 130
        f.path(f"M260,{cy - 50} C300,{cy - 120} 440,{cy - 100} 470,{cy - 40}", stroke=INK, w=3)
        f.path(f"M370,{cy + 50} C420,{cy + 90} 500,{cy + 70} 524,{cy + 26}", stroke=INK, w=3)
        meter(f, 516, cy - 24, 62, angle)
        magnet(f, mx, cy - 24, 132, 48, 30)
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


def ways():
    f = Fig("k75-ways", 520, "Neljä tapaa muuttaa silmukan läpi kulkevaa magneettivuota: magneetti liikkuu, silmukka kääntyy, silmukan pinta-ala muuttuu, sähkömagneetin virta kytketään.", width=520, size=34)
    f.line(260, 10, 260, 510, RULE, 3, "8 8"); f.line(10, 260, 510, 260, RULE, 3, "8 8")
    # magnet moves
    magnet(f, 20, 90, 130, 48, 32)
    f.arrow(40, 60, 130, 60, VEL, 6, 22)
    coil(f, 175, 225, 114, 55, 4, 5)
    f.tex(130, 225, r"\text{liike}", "middle", INK, 34, 200)
    # loop turns
    f.add(f'<ellipse cx="390" cy="112" rx="34" ry="76" fill="none" stroke="{COPPER}" stroke-width="8"/>')
    f.path("M312,70 A90,90 0 0 1 362,26", stroke=INK, w=5)
    f.path("M376,20 L354,18 L362,40 Z", INK)
    f.tex(390, 225, r"\text{kääntyminen}", "middle", INK, 34, 240)
    # area changes
    f.rect(40, 310, 180, 110, "none", COPPER, 8, 3)
    f.rect(70, 340, 80, 50, "none", COPPER, 5, 3, 'stroke-dasharray="9 7"')
    f.arrow(212, 365, 160, 365, VEL, 6, 20)
    f.tex(130, 475, r"\text{pinta-ala}", "middle", INK, 34, 220)
    # current switched: electromagnet and a coil beside it
    f.rect(285, 345, 120, 44, IRON, INK, 3, 4)
    for k in range(5):
        f.add(f'<ellipse cx="{305 + 20 * k}" cy="367" rx="8" ry="38" fill="none" stroke="{COPPER}" stroke-width="5"/>')
    coil(f, 440, 484, 367, 44, 3, 5)
    f.tex(390, 475, r"\text{virta päälle}", "middle", INK, 34, 240)
    return f.svg()


def flux():
    f = Fig("k75-flux", 600, "Kolme silmukan asentoa vaakasuorassa kentässä: kohtisuorassa vuo on B kertaa A, vinossa pienempi ja kentän suuntaisena nolla.", width=580, size=40)
    for k, (tilt, label) in enumerate(((0, r"\Phi = BA"), (55, r"\Phi < BA"), (90, r"\Phi = 0"))):
        cy = 100 + 200 * k
        # in the parallel case no line runs through the loop's outline
        ys = [cy + d for d in ((-75, -50, -30, 30, 50, 75) if tilt == 90 else (-75, -45, -15, 15, 45, 75))]
        for y in ys:
            f.line(20, y, 270, y, FIELD, 3.5)
            f.path(f"M284,{y} l-22,-9 v18 Z", FIELD)
        f.add(f'<ellipse cx="135" cy="{cy}" rx="20" ry="86" fill="{GOOD_LIGHT}" fill-opacity="0.35" stroke="{COPPER}" stroke-width="8" transform="rotate({-tilt} 135 {cy})"/>')
        f.tex(320, cy + 14, label, "start", INK, 44, 260)
        if k == 0: f.tex(320, cy - 62, r"\overline{B}", "start", FIELD, 44)
        if k < 2: f.line(20, cy + 100, 560, cy + 100, RULE, 3, "8 8")
    return f.svg()


def turn():
    f = Fig("k75-turn", 500, "Käämi voimakkaassa vaakasuorassa magneettikentässä: aluksi käämin taso on kohtisuorassa kenttää vastaan, lopuksi kentän suuntainen.", width=500, size=40)
    for y in (70, 140, 210, 290, 360, 430):
        f.line(20, y, 455, y, FIELD, 3.5)
        f.path(f"M478,{y} l-24,-10 v20 Z", FIELD)
    f.tex(470, 30, r"\overline{B}", "end", FIELD, 46)
    f.add(f'<ellipse cx="130" cy="250" rx="28" ry="150" fill="{GOOD_LIGHT}" fill-opacity="0.45" stroke="{COPPER}" stroke-width="10"/>')
    f.add(f'<ellipse cx="350" cy="250" rx="28" ry="100" fill="{GOOD_LIGHT}" fill-opacity="0.45" stroke="{COPPER}" stroke-width="10" transform="rotate(-90 350 250)"/>')
    f.path("M170,118 Q240,70 305,200", stroke=INK, w=6)
    f.path("M316,222 L290,204 L314,190 Z", INK)
    f.tex(130, 470, r"\text{aluksi}", "middle", INK, 38, 180)
    f.tex(350, 470, r"\text{lopuksi}", "middle", INK, 38, 180)
    return f.svg()


def law():
    f = Fig("k75-law", 540, "Käämi, jossa on N kierrosta, magneettikentässä, joka on käämin akselin suuntainen. Magneettivuon tiheys kasvaa, ja käämin päihin kytketty jännitemittari näyttää jännitteen e.", width=520, size=40)
    for y in (300, 370, 440):
        f.line(30, y, 470, y, FIELD, 3.5)
        f.path(f"M494,{y} l-24,-10 v20 Z", FIELD)
    f.tex(370, 335, r"\overline{B}\ \text{kasvaa}", "start", FIELD, 38, 160)
    leads(f, 160, 340, 275, 250, 100)
    meter(f, 250, 100, 78, 36)
    coil(f, 160, 340, 370, 95, 8, 8)
    f.tex(360, 100, "e", "start", INK, 52)
    f.tex(250, 510, r"N\ \text{kierrosta}", "middle", INK, 38, 260)
    return f.svg()


def graph():
    f = Fig("k75-graph", 600, "Kuvaajat: kymmenen kierroksen käämin magneettivuo kasvaa tasaisesti nollasta arvoon 2,0 mWb, pysyy vakiona ja pienenee nollaan. Induktiojännite on miinus 20 mV vuon kasvaessa, nolla vuon pysyessä ja plus 20 mV vuon pienentyessä.", width=600, size=34)
    X = lambda t: 110 + 105 * t
    for t in (0.5, 1.5, 2.5, 3.5):
        f.line(X(t), 70, X(t), 228, MUTED, 2, "8 7")
        f.line(X(t), 300, X(t), 540, MUTED, 2, "8 7")
    P = lambda v: 220 - 70 * v
    f.line(110, 220, 560, 220, INK, 3); f.line(110, 220, 110, 55, INK, 3)
    f.line(100, P(2), 110, P(2), INK, 3)
    f.tex(92, P(2), "2", "end"); f.tex(92, 220, "0", "end")
    f.tex(20, 28, r"\Phi\ (\text{mWb})", "start", FIELD, 36, 220)
    pts = [(0, 0), (0.5, 0), (1.5, 2), (2.5, 2), (3.5, 0), (4, 0)]
    f.path("M" + " L".join(f"{X(t)},{P(v)}" for t, v in pts), stroke=FIELD, w=6)
    def e():
        E = lambda v: 420 - 5 * v
        f.line(110, 420, 560, 420, INK, 3); f.line(110, 540, 110, 290, INK, 3)
        for v, t in ((20, "20"), (-20, "-20")):
            f.line(100, E(v), 110, E(v), INK, 3); f.tex(92, E(v), t, "end")
        f.tex(92, 420, "0", "end")
        f.tex(20, 262, r"e\ (\text{mV})", "start", INK, 36, 200)
        ev = [(0, 0), (0.5, 0), (0.5, -20), (1.5, -20), (1.5, 0), (2.5, 0), (2.5, 20), (3.5, 20), (3.5, 0), (4, 0)]
        f.path("M" + " L".join(f"{X(t)},{E(v)}" for t, v in ev), stroke=INK, w=6)
    step(f, "e", e)
    for t in (1, 2, 3, 4):
        f.line(X(t), 540, X(t), 550, INK, 3); f.tex(X(t), 574, str(t), "middle")
    f.line(110, 540, 560, 540, RULE, 2)
    f.tex(596, 505, r"t\ (\text{s})", "end", INK, 34, 90)
    return f.svg()


def _ex1(solved):
    f = Fig("k75-ex1s" if solved else "k75-ex1", 540, "Käämi sähkömagneetin napojen välissä, kenttä käämin akselin suuntainen. Magneettivuon tiheys pienenee 0,45 teslasta 0,15 teslaan.", width=520, size=40)
    f.rect(15, 80, 80, 230, NPOLE, INK, 3, 8); f.rect(425, 80, 80, 230, SPOLE, INK, 3, 8)
    f.tex(55, 195, r"\text{N}", "middle", INK, 46); f.tex(465, 195, r"\text{S}", "middle", INK, 46)
    for y in (115, 275):
        f.arrow(105, y, 410, y, FIELD, 5, 22)
    f.tex(130, 76, r"\overline{B}", "middle", FIELD, 46)
    coil(f, 205, 315, 195, 62, 6, 7)
    f.path("M205,257 C205,310 220,330 232,352", stroke=INK, w=3)
    f.path("M315,257 C315,310 300,330 288,352", stroke=INK, w=3)
    if solved:
        meter(f, 260, 390, 46, -36)    # the field weakens: the other way from a field that grows
    else:
        f.circle(260, 390, 46, WHITE, INK, 3.5); f.tex(260, 390, r"\text{V}", "middle", INK, 40)
    f.tex(260, 470, r"0{,}45\,\text{T} \to 0{,}15\,\text{T}", "middle", INK, 40, 420)
    if solved:
        f.tex(330, 390, r"|e| \approx 0{,}29\,\text{V}", "start", INK, 32, 205)
    else:
        f.tex(330, 390, "e = ?", "start", INK, 40, 130)
    f.tex(260, 24, r"a = 6{,}0\,\text{cm}", "middle", INK, 40, 300)
    return f.svg()


def ex1(): return _ex1(False)
def ex1s(): return _ex1(True)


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
    f.tex(rx + 30, 92, "+", "start", INK, 52); f.tex(rx + 30, 482, "-", "start", INK, 52)
    def E():
        f.arrow(262, 180, 262, 390, EFIELD, 6, 24); f.tex(244, 285, r"\overline{E}", "end", EFIELD, 46)
    def Fm():
        f.arrow(rx, 305, rx, 392, FORCE, 9, 30); f.tex(rx + 28, 368, r"\overline{F}_\text{m}", "start", FORCE, 46)
    def Fs():
        f.arrow(rx, 265, rx, 178, FORCE, 9, 30); f.tex(rx + 28, 206, r"\overline{F}_\text{s}", "start", FORCE, 46)
    step(f, "Fm", Fm)
    step(f, "Es", lambda: (E(), Fs()))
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
    r = 236
    a0, a1 = math.radians(60), math.radians(120)
    f.path(f"M{n(cx + r * math.cos(a0))},{n(cy - r * math.sin(a0))} A{r},{r} 0 0 0 {n(cx + r * math.cos(a1))},{n(cy - r * math.sin(a1))}", stroke=VEL, w=9)
    px, py = cx + r * math.cos(a1), cy - r * math.sin(a1)
    ux, uy = -math.sin(a1), -math.cos(a1)
    f.path(f"M{n(px + 30 * ux)},{n(py + 30 * uy)} L{n(px - 16 * uy)},{n(py + 16 * ux)} L{n(px + 16 * uy)},{n(py - 16 * ux)} Z", VEL)
    f.circle(540, 504, 34, "#ffd43b", INK, 3)
    f.tex(540, 444, r"\text{lamppu}", "middle", INK, 34, 130)
    f.tex(20, 540, r"\text{käämit}", "start", INK, 36, 130)
    f.line(82, 518, cx - 88 * math.cos(math.radians(67.5)) - 10, cy + 88 * math.sin(math.radians(67.5)) + 8, MUTED, 3)
    return f.svg()


FIGURES = {"title": title, "wholly": wholly, "opt-same": opt_same, "opt-zero": opt_zero, "opt-rev": opt_rev, "opt-max": opt_max,
           "faraday": faraday, "ways": ways, "flux": flux, "turn": turn, "law": law, "graph": graph, "ex1": ex1, "ex1s": ex1s,
           "rod": rod, "ex2": ex2, "ex2s": ex2s, "dynamo": dynamo}
