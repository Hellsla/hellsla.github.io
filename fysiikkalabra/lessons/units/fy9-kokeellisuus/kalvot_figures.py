"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"): measurement data ink and blue,
fitted lines orange, reference values green. A part that answers a slide's question is its own step ("x")."""
import math
import pathlib
import importlib.util
import re
from figlib import (Fig, Axes, INK, MUTED, WHITE, GOOD, GOOD_LIGHT, COLD, COLD_LIGHT, HOT, HEAT, HEAT_LIGHT,
                    ALUMINIUM, METAL_EDGE, COPPER)

OPEN, CLOSE = '<g class="f" data-f="x">', "</g>"


def chart(fid, label, rows, lw=600):
    """Recognition chart: what the task says (left) -> which law or method (right); a part starting with "$" is LaTeX."""
    f = Fig(fid, 16 + 96 * len(rows), label, width=1200, size=34)

    def t(x, y, s, w):
        f.tex(x, y, s[1:-1] if s.startswith("$") else r"\text{%s}" % s, "start", INK, 34, w)
    for k, (clue, how) in enumerate(rows):
        y = 12 + 96 * k
        f.rect(8, y, lw, 80, COLD_LIGHT, COLD, 3, 14)
        t(28, y + 40, clue, lw - 30)
        f.arrow(lw + 20, y + 40, lw + 76, y + 40, INK, 5, 20)
        f.rect(lw + 86, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 108, y + 40, how, 1070 - lw)
    return f.svg()


def tunnista():
    return chart("kal-ko-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("suunnittele koe", "kuusi kysymystä"),
        ("toistetut mittaukset", r"$\bar{x} \pm \Delta x,\ \ \Delta x = \frac{x_\text{max} - x_\text{min}}{2}$"),
        ("lineaarinen malli", "suora ja sen kulmakerroin"),
        ("pitäisi kulkea origosta, ei kulje", "systemaattinen virhe"),
        ("pieni tai lyhyt mitattava", "mittaa suurempi, esim. 10 jaksoa"),
        ("vertaa hypoteesiin", r"$\text{onko arvo välillä } \bar{x} \pm \Delta x?$"),
        ("arvioi luotettavuus", "lähde, laji, suunta, suuruus")], lw=520)


def target():
    f = Fig("kal-ko-hajonta", 420, "Kaksi lukusuoraa, joilla vertailuarvo on merkitty: ylemmässä tulokset hajoavat sen ympärillä, alemmassa ne ovat tiiviinä ryhmänä sen vieressä.", size=38)
    for y, xs, lab in ((130, (190, 250, 330, 390, 440), r"\text{satunnainen}"), (310, (420, 434, 448, 462, 476), r"\text{systemaattinen}")):
        f.arrow(30, y, 580, y, INK, 4, 20)
        f.line(300, y - 45, 300, y + 25, GOOD, 6)
        for x in xs:
            f.circle(x, y, 13, COLD, INK, 2)
        f.tex(60, y - 80, lab, "start", INK, 38, 320)
    f.tex(300, 385, r"\text{vertailuarvo}", "middle", GOOD, 36, 300)
    return f.svg()


def clock():
    f = Fig("kal-ko-kello", 420, "Sekuntikello näyttää ajan 2,47 sekuntia.", size=40)
    f.rect(276, 30, 48, 50, ALUMINIUM, INK, 4, 8)
    f.circle(300, 240, 165, WHITE, INK, 8)
    f.tex(300, 240, r"2{,}47\,\text{s}", "middle", INK, 60, 280)
    return f.svg()


def _points(f):
    ax = Axes(f, (90, 370), (520, 50), x=(0, 6), y=(0, 7), xticks=[], yticks=[], xlabel=r"x", ylabel=r"y", grid=False,
              arrow_room=28)
    ax.line([(0.2, 0.7), (5.6, 6.3)], HEAT, 6)
    for p in ((1, 1.8), (1.8, 2.1), (2.6, 3.4), (3.4, 3.8), (4.2, 5.1), (5, 5.4)):
        ax.point(*p, COLD, 10)
    return ax


def slope():
    f = Fig("kal-ko-suora", 440, "Mittauspisteitä ja niihin sovitettu suora. Vastauksessa merkitään suoralta kaksi kaukana toisistaan olevaa pistettä.", size=38)
    ax = _points(f)
    f.add(OPEN)
    for x in (0.6, 5.4):
        y = 0.7 + (x - 0.2) * 5.6 / 5.4
        f.circle(ax.X(x), ax.Y(y), 16, "none", INK, 6)
    f.add(CLOSE)
    return f.svg()


def interval():
    f = Fig("kal-ko-vali", 420, "Lukusuora, jolla on tulos 9,7 ja vertailuarvo 9,81 metriä sekunnissa toiseen; vastauksessa piirretään epävarmuusväli.", size=38)

    def X(g):
        return 300 + (g - 9.7) * 600
    f.arrow(30, 260, 590, 260, INK, 4, 20)
    f.add(OPEN)
    f.rect(X(9.4), 230, X(10.0) - X(9.4), 60, COLD_LIGHT, COLD, 4, 8)
    f.tex(X(9.4), 330, r"9{,}4", "middle", COLD, 38, 110)
    f.tex(X(10.0), 330, r"10{,}0", "middle", COLD, 38, 110)
    f.add(CLOSE)
    f.circle(X(9.7), 260, 14, COLD, INK, 3)
    f.line(X(9.81), 200, X(9.81), 290, GOOD, 6)
    f.tex(X(9.7) - 30, 190, r"9{,}7", "end", COLD, 40, 120)
    f.tex(X(9.81) + 10, 170, r"9{,}81\,\text{m/s}^2", "start", GOOD, 40, 230)
    return f.svg()


def pendulum():
    f = Fig("kal-ko-heiluri", 440, "Heiluri: ohuen langan päässä punnus, pituus L ripustuspisteestä punnuksen keskipisteeseen, punnus heilahtaa pienessä kulmassa.", size=40)
    f.rect(150, 30, 300, 26, ALUMINIUM, INK, 4, 4)
    f.line(300, 56, 300, 340, MUTED, 3, "10 8")
    f.circle(366, 350, 30, COPPER, INK, 4)
    f.line(300, 56, 366, 350, INK, 4)
    f.circle(366, 350, 6, INK, None, 0)
    f.path("M234,352 Q300,372 362,352", "none", MUTED, 3)
    f.tex(355, 190, r"L", "start", INK, 46, 60)
    f.tex(300, 415, r"L = 0{,}505\,\text{m}", "middle", INK, 40, 400)
    return f.svg()


def times():
    f = Fig("kal-ko-ajat", 440, "Viisi mitattua aikaa lukusuoralla, keskiarvo ja virhearvio.", size=38)

    def X(t):
        return 300 + (t - 14.27) * 2400
    f.arrow(30, 250, 590, 250, INK, 4, 20)
    f.rect(X(14.19), 232, X(14.35) - X(14.19), 36, COLD_LIGHT, None, 0)
    for t in (14.21, 14.35, 14.28, 14.19, 14.32):
        f.circle(X(t), 250, 12, COLD, INK, 2)
    f.add('<g class="f" data-f="ka">')
    f.line(X(14.27), 190, X(14.27), 290, GOOD, 6)
    f.tex(X(14.27), 160, r"\bar{t} = 14{,}27\,\text{s}", "middle", GOOD, 40, 300)
    f.add("</g>")
    f.tex(X(14.19), 330, r"14{,}19", "middle", INK, 36, 130)
    f.tex(X(14.35), 330, r"14{,}35", "middle", INK, 36, 130)
    return f.svg()


def spring():
    f = Fig("kal-ko-jousi", 440, "Teline, josta riippuu jousi ja punnus, ja jousen vieressä pystysuora viivain.", size=38)
    f.rect(100, 390, 300, 24, METAL_EDGE, INK, 4, 4)
    f.line(130, 390, 130, 40, INK, 10)
    f.line(130, 40, 260, 40, INK, 10)
    pts = [(260, 40), (260, 70)] + [(232 if i % 2 else 288, 80 + 17 * i) for i in range(10)] + [(260, 252), (260, 280)]
    f.path("M" + " L".join(f"{x},{y}" for x, y in pts), "none", INK, 5)
    f.rect(230, 280, 60, 60, COPPER, INK, 4, 6)
    f.rect(360, 60, 50, 320, HEAT_LIGHT, INK, 4, 4)
    for y in range(80, 372, 20):
        f.line(360, y, 385, y, INK, 3)
    return f.svg()


def intercept():
    f = Fig("kal-ko-leikkaus", 440, "Massan kuvaaja tilavuuden funktiona: suora, joka leikkaa pystyakselin kohdassa 85 grammaa.", size=36)
    ax = Axes(f, (100, 370), (400, 50), x=(0, 220), y=(0, 320), xticks=[100, 200], yticks=[85, 200],
              xlabel=r"V\,(\text{cm}^3)", ylabel=r"m\,(\text{g})", grid=False, arrow_room=28)
    ax.line([(0, 85), (210, 295)], HEAT, 6)
    for v in (40, 80, 120, 160, 200):
        ax.point(v, 85 + v, COLD, 10)
    return f.svg()


def hero():
    """The unit's opening picture without its wall: a slide picture has no background of its own (teacher, B 825)."""
    spec = importlib.util.spec_from_file_location("kal_hero_kokeellisuus", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    svg, n_walls = re.subn(r'(<rect x="0" y="0" width="1200" height="600" fill=")#\w+(")', r"\1none\2", mod.FIGURES["hero"]())
    assert n_walls == 1
    svg, n_shade = re.subn(r'fill="url\(#[\w-]+-wall\)"', 'fill="none"', svg)
    assert n_shade == 1
    return svg


FIGURES = {"hero": hero, "tunnista": tunnista, "target": target, "clock": clock, "slope": slope, "interval": interval,
           "pendulum": pendulum, "times": times, "spring": spring, "intercept": intercept}
