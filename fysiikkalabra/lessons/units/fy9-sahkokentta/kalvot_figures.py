"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
field green, forces red, velocity blue; a positive charge is a light red ball with +, a negative one light blue with a minus."""
import math
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, IRON, SAND, SAND_LIGHT, HOT, ALUMINIUM, n
from fbd import FORCE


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
    return chart("kal-sk-tunnista", "Tunnistuskaavio: mitä tehtävässä kerrotaan ja mitä käytetään.", [
        ("kaksi varausta vetää tai hylkii", r"$F = k\,Q_1 Q_2 / r^2$"),
        ("varaus levyjen välissä", r"$F = QE,\ E = U/d$"),
        ("levosta, jännite, nopeus", r"$\tfrac{1}{2}mv^2 = |Q|U$"),
        ("varautunut kondensaattori", r"$Q = CU,\ W = \tfrac{1}{2}CU^2$"),
        ("lähde irrotettu vai kytketty?", r"$\text{vakio: } Q \text{ vai } U$"),
        ("LED ja etuvastus", r"$R = (U - U_\text{D})/I$"),
        ("turvallisuus, kehon läpi virta", r"$I = U/R$")], lw=560)


def _charge(f, x, y, sign, r=30):
    f.circle(x, y, r, "#ffc9c9" if sign > 0 else COLD_LIGHT, HOT if sign > 0 else COLD, 4)
    f.line(x - 14, y, x + 14, y, INK, 5)
    if sign > 0: f.line(x, y - 14, x, y + 14, INK, 5)


def two_charges():
    f = Fig("kal-sk-kaksi", 300, "Kaksi yhtä suurta positiivista varausta ja niiden puolivälissä piste P.", size=40)
    _charge(f, 90, 150, 1); _charge(f, 510, 150, 1)
    f.line(120, 150, 480, 150, MUTED, 3, "10 8")
    f.circle(300, 150, 10, INK)
    f.tex(300, 105, r"\text{P}", "middle", INK, 44, 80)
    f.tex(90, 230, r"+Q", "middle", INK, 44, 90); f.tex(510, 230, r"+Q", "middle", INK, 44, 90)
    return f.svg()


def field_force(q=False):
    f = Fig("kal-sk-voima-q" if q else "kal-sk-voima", 460, "Homogeeninen kenttä osoittaa oikealle. Positiiviseen varaukseen voima osoittaa oikealle ja "
            "negatiiviseen vasemmalle.", size=40)
    for y in (90, 230, 370):
        f.arrow(30, y, 570, y, GOOD, 4, 22)
    f.tex(550, 45, r"\overline{E}", "end", GOOD, 44, 80)
    _charge(f, 180, 160, 1); _charge(f, 420, 300, -1)
    if q: f.add('<g class="f" data-f="x">')
    f.arrow(208, 160, 330, 160, FORCE, 10, 28)
    f.tex(340, 125, r"\overline{F}", "start", FORCE, 44, 80)
    f.arrow(392, 300, 270, 300, FORCE, 10, 28)
    f.tex(260, 265, r"\overline{F}", "end", FORCE, 44, 80)
    if q: f.add("</g>")
    return f.svg()


def inverse_square():
    f = Fig("kal-sk-neliö", 460, "Coulombin voima etäisyyden funktiona: kaksinkertaisella etäisyydellä voima on neljäsosa.", size=40)
    ax = Axes(f, (100, 370), (550, 40), x=(0, 3.4), y=(0, 1.15), xticks=[], yticks=[], xlabel=r"r", ylabel=r"F", grid=False, arrow_room=28)
    ax.curve(lambda x: 1 / (x * x), 0.95, 3.2, FORCE, 7)
    for x, y in ((1, 1), (2, 0.25)):
        if x == 2: f.add('<g class="f" data-f="x">')
        f.line(ax.X(x), ax.Y(y), ax.X(x), ax.y0, MUTED, 3, "8 6"); f.line(ax.x0, ax.Y(y), ax.X(x), ax.Y(y), MUTED, 3, "8 6")
        ax.point(x, y, INK, 9)
        if x == 2: f.add("</g>")
    f.tex(ax.X(1), 410, r"r", "middle", INK, 40, 60); f.add('<g class="f" data-f="x">')
    f.tex(ax.X(2), 410, r"2r", "middle", INK, 40, 80)
    f.tex(ax.x0 - 14, ax.Y(1), r"F_1", "end", INK, 40, 70); f.tex(ax.x0 - 14, ax.Y(0.25), r"F_1/4", "end", INK, 36, 90)
    f.add("</g>")
    return f.svg()


def qu_area():
    f = Fig("kal-sk-pinta", 460, "Kondensaattorin jännite varauksen funktiona on suora. Varastoitunut energia on suoran alle "
            "jäävän kolmion pinta-ala.", size=40)
    ax = Axes(f, (100, 370), (520, 40), x=(0, 1.2), y=(0, 1.2), xticks=[], yticks=[], xlabel=r"Q", ylabel=r"U", grid=False, arrow_room=28)
    f.add('<g class="f" data-f="x">')
    ax.area([(0, 0), (1, 1), (1, 0)], GOOD_LIGHT, 0.95)
    f.add("</g>")
    ax.line([(0, 0), (1, 1)], INK, 7)
    f.line(ax.X(1), ax.Y(1), ax.X(1), ax.y0, MUTED, 3, "8 6"); f.line(ax.x0, ax.Y(1), ax.X(1), ax.Y(1), MUTED, 3, "8 6")
    f.add('<g class="f" data-f="x">')
    f.tex(ax.X(0.68), ax.Y(0.27), r"W", "middle", INK, 48, 70)
    f.add("</g>")
    f.tex(ax.X(1), 410, r"Q", "middle", INK, 40, 60); f.tex(ax.x0 - 14, ax.Y(1), r"U", "end", INK, 40, 60)
    return f.svg()


def capacitor():
    f = Fig("kal-sk-konde", 460, "Levykondensaattori: kaksi yhdensuuntaista levyä, pinta-ala A ja etäisyys d, välissä "
            "homogeeninen kenttä.", size=40)
    f.rect(100, 80, 36, 300, ALUMINIUM, INK, 4); f.rect(400, 80, 36, 300, ALUMINIUM, INK, 4)
    for y in (130, 200, 270, 340): f.arrow(150, y, 390, y, GOOD, 5, 22)
    for y in (130, 230, 330):
        f.tex(70, y, "+", "middle", HOT, 48, 50); f.tex(468, y, "-", "middle", COLD, 48, 50)
    f.tex(268, 165, r"\overline{E}", "middle", GOOD, 44, 80)
    f.tex(118, 45, r"A", "middle", INK, 44, 60)
    f.line(136, 415, 400, 415, INK, 3)
    for x in (136, 400): f.line(x, 402, x, 428, INK, 3)
    f.tex(268, 445, r"d", "middle", INK, 44, 60)
    return f.svg()


def flash():
    f = Fig("kal-sk-salama", 460, "Kameran salamalaite: ladattu kondensaattori C purkautuu salamaputken kautta.", size=40)
    f.line(120, 100, 450, 100, INK, 5); f.line(120, 380, 450, 380, INK, 5)
    f.line(120, 100, 120, 215, INK, 5); f.line(120, 265, 120, 380, INK, 5)
    f.line(70, 215, 170, 215, INK, 8); f.line(70, 265, 170, 265, INK, 8)
    f.line(450, 100, 450, 170, INK, 5); f.line(450, 310, 450, 380, INK, 5)
    f.rect(420, 170, 60, 140, "#fff3bf", INK, 5, 28)
    f.path("M440,190 L462,232 L440,246 L462,292", "none", "#e67700", 8)
    f.tex(195, 240, r"C", "start", INK, 46, 60)
    f.tex(300, 60, r"U = 300\,\text{V}", "middle", INK, 40, 320)
    f.tex(300, 425, r"C = 150\,\mu\text{F}", "middle", INK, 40, 320)
    f.tex(400, 240, r"\text{salama}", "end", INK, 40, 180)
    return f.svg()


def plates():
    f = Fig("kal-sk-levyt", 560, "Kaksi levyä, ylempi jännitteessä 200 V ja alempi 0 V. Kenttä osoittaa alaspäin. Protoniin "
            "vaikuttava voima osoittaa alas ja elektroniin vaikuttava ylös.", size=40)
    f.rect(130, 60, 440, 30, ALUMINIUM, INK, 4); f.rect(130, 430, 440, 30, ALUMINIUM, INK, 4)
    f.tex(115, 75, r"200\,\text{V}", "end", INK, 40, 130); f.tex(115, 445, r"0\,\text{V}", "end", INK, 40, 130)
    for x in (170, 350, 530): f.arrow(x, 100, x, 420, GOOD, 4, 22)
    f.tex(545, 260, r"\overline{E}", "start", GOOD, 44, 60)
    _charge(f, 260, 200, 1); f.arrow(260, 228, 260, 350, FORCE, 10, 28)
    _charge(f, 440, 320, -1); f.arrow(440, 292, 440, 170, FORCE, 10, 28)
    f.tex(285, 300, r"\overline{F}", "start", FORCE, 44, 60); f.tex(465, 215, r"\overline{F}", "start", FORCE, 44, 60)
    f.tex(260, 510, r"\text{protoni}", "middle", INK, 40, 200); f.tex(450, 510, r"\text{elektroni}", "middle", INK, 40, 220)
    return f.svg()


def spark():
    f = Fig("kal-sk-kipina", 460, "Sormen ja metallikahvan välissä noin 3 mm:n ilmaväli, jonka yli kipinä hyppää.", size=40)
    f.path("M20,120 H190 Q260,120 260,190 Q260,260 190,260 H20", "#f1c9a5", INK, 4)
    f.rect(420, 90, 150, 200, "#d9b26a", INK, 4, 10)
    f.path("M262,190 L300,170 L330,205 L370,180 L418,192", "none", "#1971c2", 8)
    f.line(262, 330, 418, 330, INK, 3)
    for x in (262, 418): f.line(x, 316, x, 344, INK, 3)
    f.tex(340, 380, r"d \approx 3\,\text{mm}", "middle", INK, 40, 280)
    f.tex(110, 70, r"\text{sormi}", "middle", INK, 40, 200)
    f.tex(495, 50, r"\text{kahva}", "middle", INK, 40, 200)
    return f.svg()


FIGURES = {"levyt": plates, "kipina": spark, "tunnista": tunnista, "kaksi": two_charges, "voima": field_force, "voima-q": lambda: field_force(True), "nelio": inverse_square, "pinta": qu_area,
           "konde": capacitor, "salama": flash}
