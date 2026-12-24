"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
heat and work (energy that moves) orange, hot particles red, cold blue, dimension and outline ink."""
import re
import importlib.util
import pathlib
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, ALUMINIUM, IRON, ICE, ICE_EDGE, WATER, WATER_LIGHT, SAND, n


def _particles(f, pts, color=HOT, r=9, k=1.0):
    for x, y, dx, dy in pts:
        f.arrow(x, y, x + dx * k, y + dy * k, color, 3, 12)
        f.circle(x, y, r, color, WHITE, 2)


def _pump(f, x, top, bottom, piston, w=160, gas=HOT_LIGHT):
    """An upright cylinder, closed at the bottom, with a piston at height `piston` and its rod and handle."""
    l, r = x - w / 2, x + w / 2
    f.rect(l, piston + 22, w, bottom - piston - 22, gas)
    f.path(f"M{n(l)},{n(top)} V{n(bottom)} H{n(r)} V{n(top)}", "none", INK, 5)
    f.rect(x - 9, piston - 90, 18, 90, ALUMINIUM, INK, 2.5)
    f.rect(x - 62, piston - 112, 124, 24, INK, rx=12)
    f.rect(l + 3, piston, w - 6, 22, IRON, INK, 2.5)


def title():
    f = Fig("k35-title", 540, "Pumpun sylinteri: mäntä puristaa ilmaa, jonka hiukkaset liikkuvat.", size=46)
    _pump(f, 270, 130, 500, 230, 210)
    _particles(f, [(215, 300, 30, -18), (320, 320, -26, 24), (250, 390, 34, 14), (335, 440, -10, -34), (205, 455, 28, -22), (285, 280, 4, 34)], r=11, k=1.1)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="120 90 300 430"', f.svg(), count=1)


def _card(fid, label, draw, lines):
    f = Fig(fid, 340, label, width=300, size=36)
    draw(f)
    for k, t in enumerate(lines):
        f.tex(150, 264 + 44 * k, r"\text{%s}" % t, "middle", INK, 36, 300)
    return f.svg()


def opt_a():
    def draw(f):
        _pump(f, 150, 40, 220, 120, 120)
        for x, y, dx in ((110, 170, -22), (190, 185, 22), (110, 200, -22), (190, 155, 22)):
            f.arrow(x - dx, y, x, y, HOT, 4, 12)
    return _card("k35-oa", "Seiniin osuvat hiukkaset: paine kasvaa.", draw, ["paine nousee,", "siksi kuumenee"])


def opt_b():
    def draw(f):
        _pump(f, 150, 40, 220, 120, 120)
        f.block_arrow(272, 40, 272, 180, HEAT, 20, 44, 34)
        f.tex(236, 66, "W", "middle", INK, 36, 44)
        _particles(f, [(120, 175, 20, -12), (180, 180, -18, 16), (140, 205, 24, 0)], r=7)
    return _card("k35-ob", "Mäntä tekee ilmaan työtä.", draw, ["mäntä tekee", "työtä ilmaan"])


def opt_c():
    def draw(f):
        _pump(f, 150, 40, 220, 120, 120)
        for x, y in ((125, 170), (150, 195), (175, 168), (130, 205), (170, 203)):
            f.circle(x, y, 13, HEAT_LIGHT, HEAT, 3)
    return _card("k35-oc", "Sama lämpö pakkautuu pienempään tilaan.", draw, ["sama lämpö", "tiivistyy"])


def opt_d():
    def draw(f):
        _pump(f, 150, 40, 220, 120, 120)
        for x0, x1 in ((30, 86), (270, 214)):
            f.block_arrow(x0, 180, x1, 180, HEAT, 18, 40, 30)
    return _card("k35-od", "Ympäristöstä siirtyy lämpöä ilmaan.", draw, ["lämpöä tulee", "ympäristöstä"])


def particles():
    f = Fig("k35-part", 500, "Kaasun hiukkaset astiassa: jokaisella on liike-energiaa, ja naapureiden välillä voi olla vuorovaikutusta.", size=40)
    f.rect(70, 30, 460, 360, GLASS, INK, 5, 14)
    _particles(f, [(140, 100, 50, 20), (300, 90, -34, 40), (450, 120, -30, -44), (190, 220, 40, -36), (350, 210, 46, 30),
                   (130, 330, 44, -16), (280, 320, -48, -10), (440, 310, 12, -52)], r=16)
    f.tex(300, 440, r"\text{liike + vuorovaikutukset}", "middle", INK, 42, 560)
    return f.svg()


def _thermo(f, x, y, column=True):
    f.rect(x - 9, y - 130, 18, 130, WHITE, INK, 3, 9)
    if column: f.rect(x - 4, y - 40, 8, 44, HOT)
    f.circle(x, y + 10, 18, HOT, INK, 3)


def ice():
    f = Fig("k35-ice", 500, "Kaksi astiaa, lämpötila 0 celsiusastetta: ensin jäätä ja sitten sulanutta vettä, kun jäähän on siirtynyt lämpöä.", size=42)
    for x in (20, 370):
        f.path(f"M{x},140 V370 H{x + 210} V140", "none", INK, 5)
    for x, y in ((40, 290), (112, 296), (78, 222), (150, 228)):
        f.rect(x, y, 66, 66, ICE, ICE_EDGE, 3, 8)
    f.rect(373, 290, 204, 78, WATER_LIGHT)
    f.line(373, 290, 577, 290, WATER, 4)
    for x in (186, 540): _thermo(f, x, 318, column=False)
    f.block_arrow(250, 260, 350, 260, HEAT, 22, 52, 36)
    f.tex(300, 205, "Q", "middle", INK, 46, 60)
    f.tex(125, 412, r"\text{jää}", "middle", INK, 40, 260)
    f.tex(475, 412, r"\text{vesi}", "middle", INK, 40, 260)
    f.add('<g class="f" data-f="vastaus">')
    for x in (186, 540): f.rect(x - 4, 278, 8, 44, HOT)
    for x in (125, 475):
        f.tex(x, 466, r"0\,{}^\circ\text{C}", "middle", INK, 40, 200)
    f.add("</g>")
    return f.svg()


def spark_lake():
    f = Fig("k35-spark", 500, "Tähtisädetikun hehkuva kipinä ja viileä järvi.", size=40)
    f.line(40, 320, 130, 190, IRON, 9)
    for dx, dy in ((0, -80), (60, -50), (80, 10), (45, 65), (-60, -55), (-75, 0), (15, 80)):
        f.line(150, 170, 150 + dx, 170 + dy, HEAT, 5)
    f.circle(150, 170, 14, HOT, HEAT, 4)
    f.path("M290,250 Q340,225 440,235 T590,250 V370 H290 Z", WATER_LIGHT, WATER, 4)
    for y in (290, 330):
        f.path(f"M330,{y} q25,-12 50,0 t50,0 t50,0 t50,0", "none", WATER, 4)
    f.tex(150, 400, r"\text{kipinä}", "middle", INK, 42, 220)
    f.tex(445, 400, r"\text{järvi}", "middle", INK, 42, 220)
    f.add('<g class="f" data-f="vastaus">')
    f.tex(150, 455, r"\text{tuhansia asteita}", "middle", INK, 40, 320)
    f.tex(445, 455, r"\text{viileä}", "middle", INK, 40, 220)
    f.add("</g>")
    return f.svg()


def teacup():
    f = Fig("k35-cup", 480, "Kuuma teekuppi, josta nousee höyryä.", size=40)
    for x in (230, 300, 370):
        f.path(f"M{x},150 q-30,-32 0,-64 t0,-64", "none", MUTED, 7)
    f.path("M160,200 H440 L410,390 Q405,420 370,420 H230 Q195,420 190,390 Z", ALUMINIUM, INK, 5)
    f.path("M436,235 C530,225 530,350 420,345", "none", INK, 14)
    f.path("M175,230 H425 L399,385 Q395,405 368,405 H232 Q205,405 201,385 Z", SAND)
    f.line(175, 230, 425, 230, HOT, 8)
    f.rect(120, 420, 360, 20, IRON, INK, 3, 8)
    return f.svg()


def expand():
    f = Fig("k35-exp", 420, "Sylinterin kaasu laajenee ja työntää mäntää ulos; kaasuun ei siirry lämpöä eikä siitä pois.", size=42)
    f.rect(60, 110, 280, 200, HOT_LIGHT)
    f.path("M520,110 H60 V310 H520", "none", INK, 5)
    f.rect(340, 114, 26, 192, IRON, INK, 3)
    f.rect(366, 198, 130, 24, ALUMINIUM, INK, 3)
    _particles(f, [(120, 160, 36, 14), (240, 190, 30, -24), (150, 260, -28, -20), (270, 265, 34, 6)], r=12)
    f.block_arrow(385, 160, 565, 160, HEAT, 26, 56, 42)
    f.tex(300, 55, r"\text{kaasu tekee työn }30\,\text{J}", "middle", INK, 42, 560)
    f.tex(200, 370, r"Q = 0", "middle", INK, 46, 200)
    return f.svg()


def isolated():
    f = Fig("k35-iso", 500, "Eristetty astia, jonka sisällä lämpöä siirtyy kuumasta kappaleesta kylmään; rajan yli ei siirry energiaa.", size=42)
    f.rect(30, 40, 540, 360, SAND, INK, 5, 26)
    f.rect(70, 80, 460, 280, GLASS, INK, 3, 14)
    f.rect(100, 160, 150, 150, HOT_LIGHT, INK, 4, 8)
    f.rect(350, 160, 150, 150, COLD_LIGHT, INK, 4, 8)
    f.tex(175, 235, r"\text{kuuma}", "middle", INK, 40, 150)
    f.tex(425, 235, r"\text{kylmä}", "middle", INK, 40, 150)
    f.block_arrow(262, 235, 340, 235, HEAT, 20, 48, 34)
    f.tex(300, 176, "Q", "middle", INK, 46, 60)
    f.tex(300, 455, r"\text{eriste: ei lämpöä, ei työtä}", "middle", INK, 40, 580)
    return f.svg()


def balance():
    f = Fig("k35-bal", 500, "Systeemiin tulee lämpöä Q ja työtä W, ja sisäenergia muuttuu niiden summan verran.", size=42)
    f.rect(330, 110, 250, 270, GLASS, INK, 5, 20)
    f.tex(455, 200, r"\text{systeemi}", "middle", INK, 42, 240)
    f.tex(455, 290, r"\Delta U", "middle", INK, 60, 240)
    f.block_arrow(40, 170, 322, 170, HEAT, 28, 62, 46)
    f.tex(160, 115, r"\text{lämpö }Q", "middle", INK, 46, 260)
    f.block_arrow(40, 320, 322, 320, HEAT, 28, 62, 46)
    f.tex(160, 388, r"\text{työ }W", "middle", INK, 46, 260)
    f.tex(300, 40, r"\text{sisään}\ (+),\quad\text{ulos}\ (-)", "middle", INK, 40, 560)
    return f.svg()


def signs():
    f = Fig("k35-signs", 520, "Puristuksessa ympäristö tekee kaasuun työn ja W on positiivinen; laajenemisessa W on negatiivinen.", size=42)
    for y0, word, expr, piston, a, b in ((0, "puristus", "W > 0", 230, 60, 210), (260, "laajeneminen", "W < 0", 230, 210, 60)):
        f.rect(piston + 22, y0 + 70, 370 - piston - 22, 130, HOT_LIGHT)
        f.path(f"M60,{y0 + 70} H370 V{y0 + 200} H60", "none", INK, 5)
        f.rect(piston, y0 + 73, 22, 124, IRON, INK, 3)
        f.block_arrow(a, y0 + 135, b, y0 + 135, HEAT, 24, 52, 38)
        f.tex(215, y0 + 35, r"\text{%s}" % word, "middle", INK, 42, 320)
        f.tex(490, y0 + 135, expr, "middle", INK, 52, 200)
    for x, y in ((290, 105), (345, 165), (285, 170), (335, 115), (290, 365), (345, 425), (285, 430), (335, 375)):
        f.circle(x, y, 10, HOT, WHITE, 2)
    f.line(20, 248, 580, 248, MUTED, 3, "10 8")
    return f.svg()


def pump_example():
    f = Fig("k35-ex", 540, "Pumpun sylinteri: mäntä tekee ilmaan työn 150 joulea, ja ilmasta siirtyy seinien kautta lämpöä 40 joulea.", size=42)
    _pump(f, 300, 150, 500, 260, 170)
    _particles(f, [(260, 330, 28, -16), (345, 360, -22, 24), (265, 430, 30, 12), (345, 450, -12, -32)], r=11)
    f.block_arrow(90, 70, 90, 260, HEAT, 30, 62, 46)
    f.tex(90, 312, r"150\,\text{J}", "middle", INK, 46, 170)
    f.tex(90, 366, r"\text{työtä}", "middle", INK, 40, 160)
    f.block_arrow(392, 380, 570, 380, HEAT, 20, 46, 34)
    f.tex(490, 310, r"40\,\text{J}", "middle", INK, 46, 160)
    f.tex(490, 445, r"\text{lämpönä}", "middle", INK, 40, 200)
    return f.svg()


def pump_example_a():
    """The same picture on the solution slide, with its own ids."""
    return pump_example().replace("k35-ex", "k35-ex-a")


FIGURES = {"pump-example-a": pump_example_a, "title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d,
           "particles": particles, "ice": ice, "spark-lake": spark_lake, "teacup": teacup, "expand": expand,
           "isolated": isolated, "balance": balance, "signs": signs, "pump-example": pump_example}


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("spark-lake", (50, 0, 0, 0)),):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
