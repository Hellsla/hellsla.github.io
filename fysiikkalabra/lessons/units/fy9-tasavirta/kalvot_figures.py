"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Circuits in ink; current violet,
potential and voltage blue-green; no forces."""
from figlib import Fig, Axes, INK, MUTED, WHITE, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT

CURRENT = "#6d3df0"


def chart(fid, label, rows, lw=620, height=None):
    """Recognition chart: what the task says (left) -> which law or method (right). A part starting with "$" is LaTeX."""
    H = height or 20 + 96 * len(rows)
    f = Fig(fid, H, label, width=1200, size=34)
    def t(x, y, s, col, w):
        f.tex(x, y, s[1:-1] if s.startswith("$") else r"\text{%s}" % s, "start", col, 32, w)
    for k, (clue, how) in enumerate(rows):
        y = 20 + 96 * k
        f.rect(8, y, lw, 80, COLD_LIGHT, COLD, 3, 14)
        t(28, y + 40, clue, INK, lw - 30)
        f.arrow(lw + 22, y + 40, lw + 80, y + 40, INK, 5, 20)
        f.rect(lw + 90, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 112, y + 40, how, INK, 1070 - lw)
    return f.svg()


def tunnista():
    return chart("kal-ts-tunnista", "Tunnistuskaavio: mitä tehtävässä kerrotaan ja mitä käytetään.", [
        ("vastukset sarjassa", r"$R = R_1 + R_2,\ \text{sama } I$"),
        ("vastukset rinnan", r"$1/R = 1/R_1 + 1/R_2,\ \text{sama } U$"),
        ("useita haaroja tai silmukoita", "Kirchhoffin lait"),
        ("johtimen mitat ja aine", r"$R = \rho\,\ell/A$"),
        ("teho, aika, hinta", r"$P = UI,\ W = Pt\ (\text{kWh})$"),
        ("paristo, napajännite laskee", r"$U = E - R_\text{s}I$"),
        ("akun kapasiteetti Ah", r"$t = Q/I,\ W = UQ$")], lw=540)


def _wire(f, *pts):
    for (a, b), (c, d) in zip(pts, pts[1:]): f.line(a, b, c, d, INK, 5, cap="round")


def _source(f, x, y):
    """Source on a vertical wire, centred at (x, y): the long plate is plus (top)."""
    f.line(x - 40, y - 14, x + 40, y - 14, INK, 7)
    f.line(x - 20, y + 14, x + 20, y + 14, INK, 9)


def _res(f, cx, cy, label="", vertical=False, ly=None):
    if vertical: f.rect(cx - 22, cy - 55, 44, 110, WHITE, INK, 5)
    else:
        f.rect(cx - 55, cy - 22, 110, 44, WHITE, INK, 5)
        if label: f.tex(cx, cy - 56 if ly is None else ly, label, "middle", INK, 40, 200)


def _lamp(f, cx, cy, label="", lx=0, ly=0):
    f.circle(cx, cy, 36, "#fff3bf", INK, 5)
    f.line(cx - 25, cy - 25, cx + 25, cy + 25, INK, 4); f.line(cx - 25, cy + 25, cx + 25, cy - 25, INK, 4)
    if label: f.tex(lx, ly, label, "middle", INK, 40, 90)


def switch():
    f = Fig("kal-ts-kytkin", 440, "Ihanteellinen jännitelähde, lamppu 1 ja sen rinnalla lamppu 2, jonka haarassa on avoin kytkin.", size=40)
    _wire(f, (100, 80), (500, 80)); _wire(f, (100, 380), (500, 380))
    _wire(f, (100, 80), (100, 216)); _wire(f, (100, 244), (100, 380))
    _source(f, 100, 230); f.tex(48, 230, r"U", "end", INK, 44, 60)
    _wire(f, (300, 80), (300, 380)); _lamp(f, 300, 230, r"\text{L}_1", 370, 230)
    _wire(f, (500, 80), (500, 120)); f.circle(500, 120, 8, INK); f.line(500, 120, 548, 172, INK, 5); f.circle(500, 190, 8, INK)
    _wire(f, (500, 190), (500, 380)); _lamp(f, 500, 280, r"\text{L}_2", 432, 280)
    return f.svg()


def meters():
    f = Fig("kal-ts-mittarit", 460, "Virtapiiri: virtamittari A sarjassa vastuksen kanssa ja jännitemittari V vastuksen rinnalla.", size=40)
    _wire(f, (100, 120), (500, 120), (500, 380), (100, 380)); _wire(f, (100, 120), (100, 236)); _wire(f, (100, 264), (100, 380))
    _source(f, 100, 250); f.tex(48, 250, r"U", "end", INK, 44, 60)
    f.circle(230, 120, 34, WHITE, INK, 5); f.tex(230, 120, r"\text{A}", "middle", INK, 40, 60)
    _wire(f, (310, 120), (310, 240), (470, 240), (470, 120))
    _res(f, 390, 120); f.tex(390, 60, r"R", "middle", INK, 44, 60)
    f.circle(390, 240, 34, WHITE, INK, 5); f.tex(390, 240, r"\text{V}", "middle", INK, 40, 60)
    f.arrow(300, 380, 180, 380, CURRENT, 8, 26)
    f.tex(240, 425, r"I", "middle", CURRENT, 44, 60)
    return f.svg()


def joins():
    f = Fig("kal-ts-kytkennat", 640, "Ylhäällä kaksi vastusta sarjassa, alhaalla rinnan.", size=40)
    f.tex(20, 40, r"\text{sarjassa: sama } I", "start", INK, 40, 560)
    _wire(f, (40, 140), (560, 140)); _res(f, 200, 140, r"R_1", ly=200); _res(f, 400, 140, r"R_2", ly=200)
    f.tex(20, 300, r"\text{rinnan: sama } U", "start", INK, 40, 560)
    _wire(f, (40, 470), (150, 470)); _wire(f, (450, 470), (560, 470))
    _wire(f, (150, 390), (150, 550)); _wire(f, (450, 390), (450, 550))
    _wire(f, (150, 390), (450, 390)); _wire(f, (150, 550), (450, 550))
    _res(f, 300, 390, r"R_1", ly=445); _res(f, 300, 550, r"R_2", ly=605)
    return f.svg()


def series_meters():
    f = Fig("kal-ts-virta", 440, "Sarjapiiri, jossa lampun molemmin puolin on virtamittari.", size=40)
    _wire(f, (100, 100), (500, 100), (500, 360), (100, 360)); _wire(f, (100, 100), (100, 216)); _wire(f, (100, 244), (100, 360))
    _source(f, 100, 230)
    for x, lab in ((200, r"\text{A}_1"), (420, r"\text{A}_2")):
        f.circle(x, 100, 36, WHITE, INK, 5); f.tex(x, 100, lab, "middle", INK, 36, 70)
        if x > 300: f.add('<g class="f" data-f="x">')
        f.tex(x, 34, r"0{,}30\,\text{A}", "middle", CURRENT, 40, 170)
        if x > 300: f.add("</g>")
    _lamp(f, 310, 100)
    f.arrow(380, 360, 220, 360, CURRENT, 8, 26)
    f.tex(300, 410, r"I", "middle", CURRENT, 44, 60)
    return f.svg()


def series_voltage():
    f = Fig("kal-ts-jannite", 440, "Lähde 12 V ja sarjassa vastukset 20 ohmia ja 40 ohmia.", size=40)
    _wire(f, (110, 120), (520, 120), (520, 380), (110, 380)); _wire(f, (110, 120), (110, 236)); _wire(f, (110, 264), (110, 380))
    _source(f, 110, 250)
    f.tex(170, 320, r"12\,\text{V}", "start", INK, 40, 130)
    _res(f, 260, 120, r"20\,\Omega", ly=60); _res(f, 430, 120, r"40\,\Omega", ly=60)
    f.add('<g class="f" data-f="x">')
    f.tex(260, 195, r"4{,}0\,\text{V}", "middle", COLD, 40, 160); f.tex(430, 195, r"8{,}0\,\text{V}", "middle", COLD, 40, 160)
    f.add("</g>")
    return f.svg()


def lamp_curve():
    f = Fig("kal-ts-lamppu", 460, "Hehkulampun ja vastuksen virta jännitteen funktiona: vastuksella suora, lampulla kaartuva käyrä.", size=40)
    ax = Axes(f, (100, 380), (510, 40), x=(0, 6.6), y=(0, 6.6), xticks=[], yticks=[], xlabel=r"U", ylabel=r"I", grid=False, arrow_room=28)
    ax.line([(0, 0), (6, 3.6)], MUTED, 7)
    ax.curve(lambda u: 3.0 * u / (1 + 0.35 * u), 0, 6, COLD, 7)
    f.tex(ax.X(2.5), ax.Y(5.4), r"\text{lamppu}", "end", COLD, 40, 190)
    f.tex(ax.X(4.2), ax.Y(1.3), r"\text{vastus}", "start", MUTED, 40, 170)
    return f.svg()


def mixed():
    f = Fig("kal-ts-esim", 460, "18 V:n lähde, vastus 4,0 ohmia sarjassa ja sen jälkeen rinnan vastukset 10 ohmia ja 15 ohmia.", size=40)
    _wire(f, (90, 90), (500, 90)); _wire(f, (90, 390), (500, 390)); _wire(f, (90, 90), (90, 216)); _wire(f, (90, 244), (90, 390))
    _source(f, 90, 230)
    f.tex(110, 290, r"18\,\text{V}", "start", INK, 40, 130)
    _res(f, 230, 90, r"4{,}0\,\Omega", ly=38)
    _wire(f, (340, 90), (340, 390)); _wire(f, (500, 90), (500, 390))
    _res(f, 340, 240, vertical=True); _res(f, 500, 240, vertical=True)
    f.tex(308, 240, r"10\,\Omega", "end", INK, 40, 130); f.tex(470, 240, r"15\,\Omega", "end", INK, 40, 100)
    return f.svg()


def cabin():
    f = Fig("kal-ts-mokki", 460, "12 V:n akku, johon LED-valot 6,0 W ja kylmälaukku 48 W on kytketty rinnan.", size=40)
    _wire(f, (90, 100), (500, 100)); _wire(f, (90, 370), (500, 370)); _wire(f, (90, 100), (90, 216)); _wire(f, (90, 244), (90, 370))
    _source(f, 90, 230)
    f.tex(110, 290, r"12\,\text{V}", "start", INK, 40, 130)
    _wire(f, (320, 100), (320, 370)); _wire(f, (500, 100), (500, 370))
    _lamp(f, 320, 230)
    _res(f, 500, 230, vertical=True)
    f.tex(320, 420, r"\text{valot } 6{,}0\,\text{W}", "middle", INK, 36, 260)
    f.tex(440, 45, r"\text{laukku } 48\,\text{W}", "middle", INK, 36, 300)
    return f.svg()


FIGURES = {"tunnista": tunnista, "kytkin": switch, "mittarit": meters, "kytkennat": joins, "virta": series_meters,
           "jannite": series_voltage, "lamppu": lamp_curve, "esim": mixed, "mokki": cabin}
