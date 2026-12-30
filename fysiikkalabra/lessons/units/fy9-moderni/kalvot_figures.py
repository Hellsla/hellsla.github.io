"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours: radiation orange, photons
by their colour, energies and axes ink."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, GOOD, GOOD_LIGHT, COLD, COLD_LIGHT, HOT, HEAT, HEAT_LIGHT,
                    ALUMINIUM, METAL_EDGE)

RAD = HEAT
VIOLET, RED = "#7048e8", "#c92a2a"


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
    return chart("kal-mo-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("valo irrottaa elektroneja", r"$hf = W + E_\text{k,max}$"),
        ("spektriviiva ja energiatasot", r"$hf = E_\text{y} - E_\text{a}$"),
        ("puoliintumisaika, aktiivisuus", r"$A = A_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}$"),
        ("ydinreaktion massat annettu", r"$E = \Delta m\,c^2$"),
        ("annos kudoksessa", r"$D = \frac{E}{m},\ \ H = w_\text{R}D$"),
        ("gammasäteilyn suojan paksuus", r"$I = I_0 e^{-\mu d}$"),
        ("etäisyys pistelähteestä", r"$\dot{H}_2 = \dot{H}_1 \left(\frac{r_1}{r_2}\right)^2$")], lw=560)


def _wave(f, x0, y0, x1, y1, col, waves, amp=12, w=6):
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = []
    for i in range(81):
        s = i / 80 * (L - 24)
        a = amp * math.sin(s / (L - 24) * waves * 2 * math.pi)
        pts.append(f"{x0 + ux * s - uy * a:.1f},{y0 + uy * s + ux * a:.1f}")
    f.path("M" + " L".join(pts), "none", col, w)
    f.arrow(x1 - ux * 30, y1 - uy * 30, x1, y1, col, w, 24)


def zinc():
    f = Fig("kal-mo-sinkki", 420, "Sinkkilevy, johon tulee kirkas punainen valo ja himmeä ultraviolettivalo.", size=38)
    f.rect(70, 300, 460, 50, ALUMINIUM, INK, 4, 6)
    for x in (70, 120, 170):
        _wave(f, x, 90, x + 90, 290, RED, 3)
    _wave(f, 410, 90, 450, 290, VIOLET, 6)
    f.tex(165, 40, r"\text{kirkas punainen}", "middle", RED, 36, 300)
    f.tex(450, 40, r"\text{himmeä UV}", "middle", VIOLET, 36, 250)
    f.tex(300, 390, r"\text{sinkkilevy}", "middle", INK, 36, 300)
    return f.svg()


def levels():
    f = Fig("kal-mo-tasot", 440, "Vetyatomin energiatasot yksi, kaksi ja kolme, ja siirtymässä tasolta kolme tasolle kaksi lähtevä fotoni.", size=38)
    for y, n, e in ((60, "3", r"-1{,}51\,\text{eV}"), (112, "2", r"-3{,}40\,\text{eV}"), (390, "1", r"-13{,}6\,\text{eV}")):
        f.line(110, y, 330, y, INK, 5)
        f.tex(94, y, "n = " + n, "end", INK, 34, 150)
        f.tex(350, y, e, "start", INK, 34, 190)
    f.arrow(180, 64, 180, 108, RED, 8, 26)
    _wave(f, 230, 130, 515, 260, RED, 5)
    f.tex(545, 290, r"hf", "middle", RED, 44, 90)
    return f.svg()


def _decay(f, t_max, label_y, y_ticks, x_ticks, xlabel, ylabel, fn, ymax):
    ax = Axes(f, (100, 360), (460, 50), x=(0, t_max), y=(0, ymax), xticks=x_ticks, yticks=y_ticks,
              xlabel=xlabel, ylabel=ylabel, grid=False, arrow_room=28)
    ax.curve(fn, 0, t_max * 0.96, RAD, 7)
    return ax


def decay():
    f = Fig("kal-mo-hajoaminen", 440, "Hajoamattomien ytimien osuus puoliintumisaikojen funktiona: yhden jälkeen puolet, kahden jälkeen neljäsosa.", size=36)
    ax = _decay(f, 3.4, None, [0.25, 0.5, 1], [1, 2, 3], r"t/T_{1/2}", r"N/N_0", lambda t: 0.5 ** t, 1.1)
    for k in (1, 2):
        ax.guide(k, 0.5 ** k)
        ax.point(k, 0.5 ** k, RAD, 10)
    return f.svg()


def nuclei():
    f = Fig("kal-mo-ytimet", 440, "Kuusitoista radioaktiivista ydintä neljän rivissä.", size=38)
    for i in range(4):
        for j in range(4):
            f.circle(150 + 100 * i, 70 + 100 * j, 34, HEAT_LIGHT, RAD, 5)
    return f.svg()


def distance(ask=True):
    f = Fig("kal-mo-etaisyys" if ask else "kal-mo-etaisyys-t", 420, "Pistemäinen lähde ja mittari etäisyydellä r ja etäisyydellä kaksi r.", size=38)
    f.circle(70, 180, 30, RAD, INK, 4)
    for a in (-24, -8, 8, 24):
        t = math.radians(a)
        f.arrow(70 + 42 * math.cos(t), 180 + 42 * math.sin(t), 70 + 190 * math.cos(t), 180 + 190 * math.sin(t), RAD, 4, 16)
    for x, lab in ((300, r"\dot{H}_1"), (530, r"\dot{H}_2 = \,?" if ask else r"\dot{H}_2")):
        f.rect(x - 22, 140, 44, 80, ALUMINIUM, INK, 4, 8)
        f.tex(x, 95, lab, "middle", INK, 40, 160)
    for x1, y, lab in ((300, 300, "r"), (530, 370, "2r")):
        f.line(70, y, x1, y, INK, 3)
        for x in (70, x1):
            f.line(x, y - 14, x, y + 14, INK, 3)
        f.tex((70 + x1) / 2, y - 28, lab, "middle", INK, 40, 80)
    return f.svg()


def _tc(f, mark):
    ax = _decay(f, 24, None, [100, 250, 500], [6, 12, 18], r"t\,(\text{h})", r"A\,(\text{MBq})",
                lambda t: 500 * 0.5 ** (t / 6), 560)
    if mark:
        ax.guide(15, 500 * 0.5 ** 2.5)
        ax.point(15, 500 * 0.5 ** 2.5, INK, 11)
        f.tex(ax.X(15), ax.Y(88) - 40, r"15\,\text{h}", "middle", INK, 36, 160)


def tc():
    f = Fig("kal-mo-tc", 440, "Lyijysuojuksessa oleva näyteampulli: aktiivisuus alussa 500 megabecquereliä, puoliintumisaika 6,0 tuntia.", size=38)
    f.rect(180, 130, 240, 240, ALUMINIUM, INK, 4, 14)
    f.rect(260, 70, 80, 230, COLD_LIGHT, INK, 4, 16)
    f.rect(250, 46, 100, 40, METAL_EDGE, INK, 4, 8)
    f.rect(266, 200, 68, 94, HEAT_LIGHT, None, 0)
    f.tex(300, 410, r"A_0 = 500\,\text{MBq},\ T_{1/2} = 6{,}0\,\text{h}", "middle", INK, 40, 540)
    return f.svg()


def tc_solved():
    f = Fig("kal-mo-tc2", 440, "Aktiivisuuden kuvaaja, jossa on merkitty piste hetkellä 15 tuntia.", size=36)
    _tc(f, True)
    return f.svg()


def scale():
    f = Fig("kal-mo-asteikko", 440, "Fotonien energiat logaritmisella asteikolla ja veden ionisaatioenergia 12,6 elektronivolttia: kasvivalon ja röntgensäteilyn fotonit.", size=36)

    def X(e):
        return 60 + math.log10(e) * 480 / 5.3
    f.arrow(40, 230, 590, 230, INK, 5, 22)
    f.line(X(12.6), 60, X(12.6), 255, MUTED, 4, "12 8")
    f.tex(X(12.6), 34, r"12{,}6\,\text{eV}", "middle", INK, 36, 200)
    f.tex(X(12.6) + 14, 80, r"\text{veden ionisaatio}", "start", INK, 34, 300)
    f.tex(315, 390, r"\text{fotonin energia (log)}", "middle", INK, 36, 420)
    f.add('<g class="f" data-f="x">')
    for e, col in ((1.9, RED), (60000, VIOLET)):
        f.circle(X(e), 230, 16, col, INK, 3)
    f.tex(X(1.9), 160, r"1{,}9\,\text{eV}", "middle", RED, 36, 190)
    f.tex(X(1.9), 290, r"\text{kasvivalo}", "middle", RED, 34, 190)
    f.tex(X(60000) - 20, 160, r"60\,\text{keV}", "middle", VIOLET, 36, 190)
    f.tex(X(60000) - 20, 290, r"\text{röntgen}", "middle", VIOLET, 34, 190)
    f.add('</g>')
    return f.svg()


def binding():
    f = Fig("kal-mo-sidos", 440, "Sidosenergia nukleonia kohti massaluvun funktiona: käyrä nousee jyrkästi, on suurimmillaan lähellä rautaa ja laskee loivasti. Nuolet: fuusio kevyistä ytimistä ja fissio raskaista ytimistä kohti huippua.", size=36)
    ax = Axes(f, (80, 370), (520, 50), x=(0, 250), y=(0, 10), xticks=[56, 235], yticks=[8], xlabel=r"A", ylabel=r"E_\text{B}/A\ (\text{MeV})",
              grid=False, arrow_room=28)
    pts = [(2, 1.1), (4, 7.1), (8, 7.1), (12, 7.7), (16, 8.0), (30, 8.5), (56, 8.8), (90, 8.7), (140, 8.3), (200, 7.9), (235, 7.6)]
    ax.line(pts, INK, 6)
    f.add('<g class="f" data-f="x">')
    f.arrow(ax.X(10), ax.Y(4), ax.X(40), ax.Y(7), RAD, 9, 28)
    f.arrow(ax.X(225), ax.Y(6), ax.X(130), ax.Y(6.8), RAD, 9, 28)
    f.tex(ax.X(40), ax.Y(3.4), r"\text{fuusio}", "start", RAD, 38, 160)
    f.tex(ax.X(180), ax.Y(4.8), r"\text{fissio}", "middle", RAD, 38, 160)
    f.add('</g>')
    return f.svg()


FIGURES = {"tunnista": tunnista, "zinc": zinc, "levels": levels, "decay": decay, "nuclei": nuclei, "distance": distance, "distance-theory": lambda: distance(False),
           "tc": tc, "tc-solved": tc_solved, "scale": scale, "binding": binding}
