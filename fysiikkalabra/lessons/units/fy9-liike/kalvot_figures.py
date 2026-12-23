"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
velocity blue, acceleration orange, force red, area green; paths and axes ink or muted."""
import re
from figlib import Fig, Axes, INK, MUTED, WHITE, GOOD_LIGHT, COLD_LIGHT, COLD, GOOD, IRON
from fbd import VELOCITY, ACCEL


def _ax(f, origin, corner, x, y, xl="t", yl="v", xt=(), yt=(), **kw):
    return Axes(f, origin, corner, x=(0, x), y=(0, y), xticks=list(xt), yticks=list(yt), xlabel=xl, ylabel=yl, grid=False,
                arrow_room=28, **kw)


def chart(fid, label, rows, lw=580, height=None):
    """Recognition chart: what the task says (left) -> which law or method (right). rows = [(clue, method_latex_or_text)];
    a part starting with "$" is LaTeX, else plain text."""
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
    return chart("kal-li-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("nopeus pysyy samana", r"$x = x_0 + vt$"),
        ("kiihtyvyys pysyy samana", r"$x = x_0 + v_0 t + \tfrac{1}{2}at^2$"),
        ("paikan kuvaaja, kysytään nopeutta", "kulmakerroin (tangentti)"),
        ("nopeuskuvaaja, kysytään siirtymää", "kuvaajan alle jäävä pinta-ala"),
        ("kaksi kappaletta kohtaa", r"$x_\text{A}(t) = x_\text{B}(t)$")])


def models():
    f = Fig("kal-li-mallit", 700, "Kaksi paikan kuvaajaa: tasaisessa liikkeessä suora, tasaisesti kiihtyvässä liikkeessä ylöspäin "
            "kaartuva käyrä. Kummankin kulmakerroin on nopeus.", size=34)
    a = _ax(f, (80, 280), (540, 50), 6, 6, r"t", r"x")
    a.line([(0, 1), (5.4, 5.2)], COLD, 7)
    f.tex(a.X(3.0), a.Y(1.4), r"\text{tasainen}", "start", COLD, 36, 300)
    b = _ax(f, (80, 650), (540, 420), 6, 6, r"t", r"x")
    b.curve(lambda t: 0.6 + 0.17 * t * t, 0, 5.4, ACCEL, 7)
    f.tex(b.X(3.4), b.Y(0.9), r"\text{kiihtyvä}", "start", ACCEL, 36, 300)
    return f.svg()


def racers():
    f = Fig("kal-li-kisa", 420, "Kahden kärryn nopeuskuvaajat samassa koordinaatistossa: kärry A kulkee vakionopeudella, "
            "kärry B lähtee levosta ja nopeus kasvaa tasaisesti. Suorat leikkaavat.", size=34)
    ax = _ax(f, (60, 360), (540, 50), 6, 6, r"t", r"v")
    ax.line([(0, 3), (5.4, 3)], COLD, 7)
    ax.line([(0, 0), (5.4, 5.4)], ACCEL, 7)
    ax.point(3, 3, INK, 10)
    f.tex(ax.X(1.2), ax.Y(3) - 22, r"\text{A}", "middle", COLD, 40)
    f.tex(ax.X(5.0), ax.Y(5.0) - 26, r"\text{B}", "end", ACCEL, 40)
    f.line(ax.X(3), ax.Y(3), ax.X(3), ax.y0, MUTED, 2.5, "8 6")
    f.tex(ax.X(3), ax.y0 + 36, r"t_1", "middle", INK, 34)
    return f.svg()


def not_a_map():
    f = Fig("kal-li-kartta", 420, "Vasemmalla paikan kuvaaja ajan funktiona, joka nousee ja pysyy sitten vaakasuorana. "
            "Oikealla sama liike tiellä: auto ajaa suoraan eteenpäin ja pysähtyy.", size=34)
    ax = _ax(f, (60, 240), (540, 40), 8, 6, r"t", r"x")
    ax.line([(0, 1), (4, 4.6), (7.4, 4.6)], INK, 6)
    f.add('<g class="f" data-f="v">')
    f.line(40, 340, 560, 340, INK, 5)
    for k, x in enumerate((110, 330, 420)):
        if k < 2:
            f.rect(x - 40, 296, 80, 30, WHITE if k == 0 else "#c92a2a", INK, 3, 8, 'stroke-dasharray="7 5"' if k == 0 else "")
            f.circle(x - 22, 326, 10, INK); f.circle(x + 22, 326, 10, INK)
    f.arrow(160, 270, 280, 270, VELOCITY, 7, 22)
    f.tex(300, 396, r"\text{suora tie, ei mäkeä}", "middle", INK, 30, 420)
    f.add("</g>")
    return f.svg()


def braking():
    f = Fig("kal-li-jarru", 420, "Kaksi autoa suoralla tiellä, positiivinen suunta oikealle. Molempien kiihtyvyys osoittaa "
            "vasemmalle. Yläauton nopeus osoittaa oikealle, joten se hidastuu; ala-auton nopeus vasemmalle, joten se kiihtyy.", size=34)
    f.arrow(380, 30, 560, 30, INK, 4, 18); f.tex(360, 30, "+", "end", INK, 40)
    for y, d, name in ((130, 1, r"\text{hidastuu}"), (310, -1, r"\text{vauhti kasvaa}")):
        f.line(30, y + 40, 570, y + 40, INK, 4)
        f.rect(240, y - 5, 120, 40, "#c92a2a", INK, 3, 10)
        f.circle(265, y + 38, 12, INK); f.circle(335, y + 38, 12, INK)
        start = 360 if d > 0 else 240
        f.arrow(start, y - 22, start + d * 140, y - 22, VELOCITY, 8, 24)
        f.tex(start + d * 150, y - 40, r"\overline{v}", "start" if d > 0 else "end", VELOCITY, 40)
        f.arrow(300, y - 70, 180, y - 70, ACCEL, 8, 24)
        f.tex(170, y - 70, r"\overline{a}", "end", ACCEL, 40)
        f.add('<g class="f" data-f="v">'); f.tex(300, y + 74, name, "middle", INK, 32, 420); f.add("</g>")
    return f.svg()


def top_of_throw():
    f = Fig("kal-li-laki", 420, "Vinoon heitetty pallo radan korkeimmalla kohdalla: nopeus on vaakasuora. Vastauksessa "
            "kiihtyvyys g osoittaa alaspäin.", size=34)
    f.path("M90,390 Q130,100 300,90", "none", MUTED, 4, 'stroke-dasharray="10 8"')
    f.path("M300,90 Q470,100 510,390", "none", MUTED, 4, 'stroke-dasharray="10 8"')
    f.circle(300, 90, 30, "#c0563a", INK, 3)
    f.arrow(335, 90, 480, 90, VELOCITY, 9, 26)
    f.tex(505, 90, r"\overline{v}", "start", VELOCITY, 44)
    f.tex(300, 32, r"v_y = 0", "middle", VELOCITY, 40, 200)
    f.add('<g class="f" data-f="v">')
    f.arrow(300, 125, 300, 270, ACCEL, 10, 28)
    f.tex(324, 210, r"\overline{g}", "start", ACCEL, 44)
    f.add("</g>")
    return f.svg()


def bus(answer=False):
    f = Fig("kal-li-bussi", 420, "Bussin nopeuskuvaaja: nopeus kasvaa nollasta tasaisesti 25 sekunnin ajan ja pysyy sen "
            "jälkeen vakiona hetkeen 75 sekuntia.", size=34)
    ax = _ax(f, (80, 340), (500, 50), 86, 19, r"t\,(\text{s})", r"v\,(\text{m/s})", xt=(25, 75), yt=())
    ax.line([(0, 0), (25, 15), (75, 15)], COLD, 7)
    f.line(ax.X(25), ax.Y(15), ax.X(25), ax.y0, MUTED, 2.5, "8 6"); f.line(ax.X(75), ax.Y(15), ax.X(75), ax.y0, MUTED, 2.5, "8 6")
    return f.svg()


def bus_area():
    f = Fig("kal-li-bussi2", 420, "Bussin nopeuskuvaaja, jonka alle jäävä alue on jaettu kolmioon ja suorakulmioon.", size=34)
    ax = _ax(f, (80, 340), (500, 50), 86, 19, r"t\,(\text{s})", r"v\,(\text{m/s})", xt=(25, 75), yt=(15,))
    ax.area([(0, 0), (25, 15), (25, 0)], GOOD_LIGHT, 0.95); ax.area([(25, 0), (25, 15), (75, 15), (75, 0)], COLD_LIGHT, 0.9)
    ax.line([(0, 0), (25, 15), (75, 15)], COLD, 7)
    f.tex(ax.X(17), ax.Y(3.5), r"A_1", "middle", INK, 40); f.tex(ax.X(50), ax.Y(7), r"A_2", "middle", INK, 40)
    return f.svg()


def cyclists():
    f = Fig("kal-li-pyora", 420, "Kahden pyöräilijän paikan kuvaajat: A:n suora on koko ajan B:n suoran yläpuolella, ja "
            "molemmat laskevat.", size=34)
    ax = _ax(f, (70, 360), (540, 40), 8, 10, r"t", r"x")
    ax.line([(0, 9.2), (7, 4.0)], COLD, 7)
    ax.line([(0, 6.2), (7, 1.0)], ACCEL, 7)
    f.tex(ax.X(2.0), ax.Y(7.7) - 28, r"\text{A}", "start", COLD, 40)
    f.tex(ax.X(2.0), ax.Y(4.7) + 34, r"\text{B}", "end", ACCEL, 40)
    return f.svg()


FIGURES = {"tunnista": tunnista, "models": models, "racers": racers, "not-a-map": not_a_map, "braking": braking, "top": top_of_throw, "bus": bus, "bus-area": bus_area, "cyclists": cyclists}
