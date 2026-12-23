"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as on the page: field and
flux green, velocity blue, voltage and current violet, N pole light red, S pole light blue. The end-on views have the
field to the right and the coil turning anticlockwise, as in the page's derivation figure."""
import math
from figlib import Fig, INK, MUTED, WHITE, COPPER, IRON, ALUMINIUM, METAL_EDGE, HOT_LIGHT, COLD_LIGHT, GOOD, COLD, HEAT_LIGHT, n

FIELD, VOLT, NPOLE, SPOLE = GOOD, "#7048e8", HOT_LIGHT, COLD_LIGHT


def _pole(f, x, y, w, h, kind, size=40):
    f.rect(x, y, w, h, NPOLE if kind == "N" else SPOLE, INK, 3, 8)
    f.tex(x + w / 2, y + h / 2, r"\text{%s}" % kind, "middle", INK, size)


def _coil_end(f, cx, cy, R, deg, w=9):
    """The coil seen along its axle; deg is the angle between the coil's normal and the field (0: plane upright)."""
    a = math.radians(deg); dx, dy = R * math.sin(a), R * math.cos(a)
    f.line(cx - dx, cy - dy, cx + dx, cy + dy, COPPER, w, cap="round")
    for x, y in ((cx - dx, cy - dy), (cx + dx, cy + dy)): f.circle(x, y, w * 1.4, INK)
    f.circle(cx, cy, w * 0.8, INK)


def title():
    f = Fig("kal-title", 520, "Käämi pyörii N- ja S-napojen välissä, ja sen jännite vaihtelee sinimuotoisesti.", size=36)
    f.w = 600
    _pole(f, 20, 30, 90, 270, "N"); _pole(f, 490, 30, 90, 270, "S")
    for y in (60, 120, 210, 270): f.arrow(130, y, 470, y, FIELD, 4, 18)
    _coil_end(f, 300, 165, 100, 40, 12)
    f.path("M392,120 A105,105 0 0 0 340,65", stroke=INK, w=4)
    f.path("M332,62 L350,58 L346,78 Z", INK)
    pts = " ".join(f"{'M' if k == 0 else 'L'}{n(60 + 4.8 * k)},{n(420 - 68 * math.sin(2 * math.pi * k / 50))}" for k in range(101))
    f.line(50, 420, 565, 420, INK, 3); f.line(60, 340, 60, 500, INK, 3)
    f.path(pts, "none", VOLT, 7)
    f.tex(84, 338, "e", "start", VOLT, 40)
    f.tex(562, 452, "t", "end", INK, 40)
    return f.svg()


def _opt(fid, deg):
    f = Fig(fid, 420, "Käämi akselin suunnasta katsottuna homogeenisessa magneettikentässä, joka osoittaa oikealle.", size=40)
    f.w = 360
    for y in (70, 160, 260, 350): f.arrow(20, y, 340, y, FIELD, 4, 20)
    _coil_end(f, 180, 210, 115, deg, 14)
    return f.svg().replace('viewBox="0 0 360 420"', 'viewBox="0 45 360 335"')    # no empty paper above and below


def flux():
    """The coil turned by φ: seen from the field's direction it is only A cos φ tall."""
    f = Fig("kal-flux", 460, "Käämi on kääntynyt kulman fii asennosta, jossa sen taso oli kohtisuorassa kenttää vastaan. "
            "Kentän suunnasta katsottuna pinta-alasta näkyy vain A kertaa kosini fii.", size=34)
    f.w = 560
    cx, cy, R, deg = 210, 240, 150, 45
    h = R * math.cos(math.radians(deg))
    for y in (cy - 70, cy, cy + 70, cy - 170, cy + 170):
        f.arrow(20, y, 400, y, FIELD, 3, 18)
    f.tex(46, 36, r"\overline{B}", "middle", FIELD, 40)
    f.line(cx, cy - R - 20, cx, cy + R + 20, MUTED, 3, "10 8")
    _coil_end(f, cx, cy, R, deg, 11)
    # angle between the upright position and the coil
    r = 100
    f.path(f"M{n(cx)},{n(cy + r)} A{r},{r} 0 0 0 {n(cx + r * math.sin(math.radians(deg)))},{n(cy + r * math.cos(math.radians(deg)))}", stroke=INK, w=3)
    f.tex(cx + 34, cy + 133, r"\varphi", "middle", INK, 40)
    # the height seen from the field's direction
    x = 440
    for y in (cy - h, cy + h): f.line(cx + (R * math.sin(math.radians(deg))) * (1 if y > cy else -1) + 14, y, x + 12, y, MUTED, 2, "6 6")
    f.line(x, cy - h, x, cy + h, INK, 4)
    f.tex(x + 14, cy - 36, r"A\cos\varphi", "start", INK, 32, 130)
    return f.svg()


def dynamo():
    f = Fig("kal-dynamo", 372, "Periaatekuva: kestomagneetti pyörii paikallaan olevan käämin sisällä. Käämi on piirretty halkileikkauksena, sen akseli on vaakasuorassa, ja se on kytketty lamppuun.", size=34)
    f.w = 560
    # the coil seen from the side, cut open: its axis lies level in the picture, the wires are cut above and below the
    # magnet. The magnet turns in the plane of the picture, so the flux through the coil changes.
    for y in (48, 70, 270, 292):
        for k in range(7): f.circle(134 + 22 * k, y, 10, COPPER, INK, 2)
    f.line(70, 170, 330, 170, MUTED, 2.5, "12 8")
    f.rect(120, 140, 80, 60, NPOLE, INK, 3, 6); f.rect(200, 140, 80, 60, SPOLE, INK, 3, 6)
    f.tex(160, 170, r"\text{N}", "middle"); f.tex(240, 170, r"\text{S}", "middle")
    f.circle(200, 170, 8, INK)
    f.path("M250,115 A75,75 0 0 0 160,105", stroke=INK, w=4)
    f.path("M148,113 L157,93 L170,112 Z", INK)
    f.path("M278,59 H470 V145", stroke=INK, w=4); f.path("M278,281 H470 V195", stroke=INK, w=4)
    f.circle(470, 170, 26, HEAT_LIGHT, INK, 3)
    f.line(452, 152, 488, 188, INK, 3); f.line(488, 152, 452, 188, INK, 3)
    f.tex(200, 346, r"\text{käämi paikallaan}", "middle", INK, 34, 320)
    return f.svg()


def coil_dims():
    f = Fig("kal-dims", 520, "Suorakulmainen käämi, sivut 4,0 cm ja 5,0 cm, pyörii N- ja S-napojen välissä.", size=36)
    f.w = 630
    _pole(f, 60, 10, 520, 66, "N"); _pole(f, 60, 444, 520, 66, "S")
    for x in (90, 560): f.arrow(x, 92, x, 428, FIELD, 4, 20)
    f.tex(600, 150, r"\overline{B}", "middle", FIELD, 40)
    f.line(24, 260, 160, 260, INK, 5); f.line(360, 260, 430, 260, INK, 5)
    f.rect(160, 180, 200, 160, "none", COPPER, 9)
    f.path("M52,226 A18,36 0 1 0 62,292", stroke=INK, w=4)
    f.path("M66,300 L48,290 L66,280 Z", INK)
    f.line(160, 130, 360, 130, INK, 3)
    for x in (160, 360): f.line(x, 118, x, 142, INK, 3)
    f.tex(260, 104, r"5{,}0\,\text{cm}", "middle", INK, 34, 160)
    f.line(392, 180, 392, 340, INK, 3)
    for y in (180, 340): f.line(380, y, 404, y, INK, 3)
    f.tex(416, 308, r"4{,}0\,\text{cm}", "start", INK, 34, 140)
    f.tex(260, 380, r"250\ \text{kierrosta}", "middle", INK, 34, 240)
    return f.svg()


def load():
    f = Fig("kal-load", 400, "Kytkentä: generaattori, jonka huippujännite on 18 V, ja 12 ohmin vastus.", size=40)
    f.w = 520
    f.path("M110,160 V70 H410 V140", stroke=INK, w=5); f.path("M110,240 V330 H410 V260", stroke=INK, w=5)
    f.circle(110, 200, 50, WHITE, INK, 5)
    f.path("M82,200 q14,-30 28,0 t28,0", stroke=VOLT, w=6)
    f.rect(382, 140, 56, 120, WHITE, INK, 5, 4)
    f.tex(180, 200, r"e_0 = 18\,\text{V}", "start", INK, 40, 195)
    f.tex(410, 372, r"R = 12\,\Omega", "middle", INK, 40, 220)
    return f.svg()


FIGURES = {"title": title, "opt-45": lambda: _opt("kal-o45", 45), "opt-0": lambda: _opt("kal-o0", 0),
           "opt-90": lambda: _opt("kal-o90", 90), "opt-135": lambda: _opt("kal-o135", 135), "flux": flux,
           "dynamo": dynamo, "coil-dims": coil_dims, "load": load}
