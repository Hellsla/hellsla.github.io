"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the unit's figures:
magnetic field green (x into the page), current violet, force red, velocity blue."""
import math
from figlib import (Fig, INK, MUTED, WHITE, GOOD, GOOD_LIGHT, COLD, COLD_LIGHT, HOT, HOT_LIGHT, COPPER, METAL_EDGE,
                    ALUMINIUM, SAND_LIGHT)

FIELD, FORCE, VEL, CUR = GOOD, HOT, COLD, "#7048e8"
RED_N, BLUE_S = "#ffd8d8", "#d8e6ff"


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
    return chart("kal-mv-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("hiukkanen tai johdin kentässä", r"$F_\text{M} = QvB_\perp,\ \ F_\text{M} = I\ell B_\perp$"),
        ("hiukkanen kiertää ympyrää", r"$QvB = m\frac{v^2}{r}$"),
        ("magneettivuo muuttuu", r"$e = -N\frac{\Delta\Phi}{\Delta t}$"),
        ("muuntaja tai siirtojohto", r"$\frac{N_1}{N_2} = \frac{U_1}{U_2},\ \ P_\text{h} = RI^2$"),
        ("valo aineesta toiseen", "Snellin laki"),
        ("valo ei pääse ulos aineesta", "kokonaisheijastus"),
        ("hila tai ohut kalvo", "interferenssi")], lw=560)


def _field(f, x0, y0, x1, y1, step=80, skip=()):
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            if not any(a <= x <= c and b <= y <= d for a, b, c, d in skip):
                f.line(x - 9, y - 9, x + 9, y + 9, FIELD, 3.5)
                f.line(x - 9, y + 9, x + 9, y - 9, FIELD, 3.5)
            x += step
        y += step


def _magnet(f, x, y):
    """A bar magnet with the north pole on the left (towards the coil or ring)."""
    f.rect(x, y, 80, 60, RED_N, INK, 3, 4)
    f.rect(x + 80, y, 80, 60, BLUE_S, INK, 3, 4)
    f.tex(x + 40, y + 30, "N", "middle", INK, 36)
    f.tex(x + 120, y + 30, "S", "middle", INK, 36)


def coil():
    f = Fig("kal-mv-kaami", 360, "Käämi, jonka päät on kytketty jännitemittariin, ja sen vieressä sauvamagneetti.", size=36)
    for x in range(90, 251, 40):
        f.path(f"M{x},80 Q{x + 36},160 {x},240", "none", COPPER, 9)
    f.line(90, 240, 90, 300, COPPER, 6)
    f.line(250, 240, 250, 300, COPPER, 6)
    f.line(90, 300, 134, 300, COPPER, 6)
    f.line(206, 300, 250, 300, COPPER, 6)
    f.circle(170, 300, 36, WHITE, INK, 4)
    f.tex(170, 300, "V", "middle", INK, 36)
    _magnet(f, 390, 130)
    return f.svg()


def electron():
    f = Fig("kal-mv-elektroni", 420, "Elektroni liikkuu oikealle magneettikentässä, joka osoittaa paperiin sisään.", size=38)
    _field(f, 60, 60, 540, 380, 100, skip=((100, 120, 520, 260),))
    f.circle(180, 210, 34, COLD_LIGHT, INK, 3)
    f.line(164, 210, 196, 210, INK, 5)
    f.arrow(218, 210, 410, 210, VEL, 9, 28)
    f.tex(430, 210, r"\overline{v}", "start", VEL, 46)
    f.tex(180, 156, r"\text{elektroni}", "middle", INK, 34, 200)
    return f.svg()


def ring():
    f = Fig("kal-mv-rengas", 360, "Alumiinirengas roikkuu langassa, ja sauvamagneetti vedetään nopeasti poispäin siitä.", size=36)
    f.line(160, 10, 160, 90, MUTED, 4)
    f.add(f'<ellipse cx="160" cy="190" rx="45" ry="100" fill="none" stroke="{METAL_EDGE}" stroke-width="18"/>')
    _magnet(f, 260, 160)
    f.arrow(320, 110, 500, 110, VEL, 9, 28)
    f.tex(410, 70, r"\overline{v}", "middle", VEL, 46)
    return f.svg()


def line_figure():
    f = Fig("kal-mv-johto", 360, "Siirtojohto voimalasta kylään: johdon resistanssi on R, johdossa kulkee virta I ja siirtojännite on U.", size=38)
    f.rect(20, 100, 110, 160, SAND_LIGHT, INK, 3, 8)
    f.rect(470, 100, 110, 160, SAND_LIGHT, INK, 3, 8)
    f.line(130, 130, 470, 130, INK, 6)
    f.line(130, 230, 470, 230, INK, 6)
    f.rect(240, 108, 120, 44, ALUMINIUM, INK, 3, 6)
    f.tex(300, 66, "R", "middle", INK, 44)
    f.arrow(150, 130, 220, 130, CUR, 8, 24)
    f.tex(185, 92, "I", "middle", CUR, 44)
    f.arrow(156, 180, 156, 224, INK, 3, 14)
    f.arrow(156, 180, 156, 136, INK, 3, 14)
    f.tex(176, 182, "U", "start", INK, 44)
    f.tex(100, 300, r"\text{voimala}", "middle", INK, 36, 200)
    f.tex(525, 300, r"\text{kylä}", "middle", INK, 36, 160)
    return f.svg()


def _rails(f, skip=()):
    _field(f, 150, 110, 470, 310, 80, skip=((322, 0, 400, 400),) + skip)
    for y in (60, 360):
        f.line(90, y, 540, y, METAL_EDGE, 12)
    f.line(90, 60, 90, 360, METAL_EDGE, 8)
    f.rect(66, 160, 48, 100, ALUMINIUM, INK, 3, 4)
    f.tex(40, 210, "R", "middle", INK, 44)
    f.rect(348, 40, 26, 340, COPPER, INK, 3, 6)


def rod():
    f = Fig("kal-mv-tanko", 420, "Metallitanko liukuu kiskoilla oikealle. Kiskojen vasemmat päät yhdistää vastus R, ja magneettikenttä osoittaa paperiin sisään.", size=38)
    _rails(f)
    f.arrow(378, 210, 540, 210, VEL, 9, 28)
    f.tex(556, 210, r"\overline{v}", "start", VEL, 46)
    return f.svg()


def rod_solved():
    f = Fig("kal-mv-tanko2", 420, "Tanko kiskoilla: induktiovirta kiertää vastapäivään, ja tankoon kohdistuva magneettinen voima osoittaa vasemmalle, liikettä vastaan.", size=38)
    _rails(f, skip=((100, 225, 340, 300), (340, 225, 580, 300)))
    f.arrow(378, 170, 540, 170, VEL, 9, 28)
    f.tex(556, 170, r"\overline{v}", "start", VEL, 46)
    f.arrow(361, 250, 213, 250, FORCE, 9, 28)
    f.tex(260, 298, r"\overline{F}_\text{M}", "middle", FORCE, 46)
    f.arrow(361, 250, 509, 250, FORCE, 9, 28)
    f.tex(452, 298, r"\overline{F}", "middle", FORCE, 46)
    f.arrow(280, 30, 200, 30, CUR, 8, 24)
    f.tex(300, 30, "I", "start", CUR, 44)
    return f.svg()


def bend():
    f = Fig("kal-mv-taipuma", 440, "Prisma ja hila, joihin kumpaankin tulee valkoista valoa.", size=38)
    f.tex(150, 36, r"\text{prisma}", "middle", INK, 40, 240)
    f.path("M150,100 L240,260 L60,260 Z", COLD_LIGHT, INK, 4)
    f.line(10, 210, 105, 180, INK, 5)
    f.tex(470, 36, r"\text{hila}", "middle", INK, 40, 240)
    for y in range(90, 300, 34):
        f.line(420, y, 420, y + 20, INK, 10)
    f.line(330, 190, 414, 190, INK, 5)
    f.add('<g class="f" data-f="x">')
    f.arrow(195, 180, 300, 230, "#c92a2a", 7, 24)
    f.arrow(195, 180, 290, 250, "#7048e8", 7, 24)
    f.tex(150, 370, r"\text{violetti}", "middle", INK, 36, 240)
    f.tex(150, 414, r"\text{eniten}", "middle", INK, 36, 240)
    f.arrow(426, 190, 575, 250, "#7048e8", 7, 24)
    f.arrow(426, 190, 540, 290, "#c92a2a", 7, 24)
    f.tex(450, 370, r"\text{punainen}", "middle", INK, 36, 240)
    f.tex(450, 414, r"\text{eniten}", "middle", INK, 36, 240)
    f.add('</g>')
    return f.svg()


def flux():
    f = Fig("kal-mv-vuo", 440, "Silmukka homogeenisessa magneettikentässä kahdessa asennossa: kun silmukan taso on kohtisuorassa kenttää vastaan, vuo on suurin, ja kun taso on kentän suuntainen, vuo on nolla.", size=38)
    for x0, tilt in ((20, False), (320, True)):
        for y in range(90, 331, 48):
            f.arrow(x0, y, x0 + 260, y, FIELD, 4, 16)
        rx, ry = (110, 16) if tilt else (30, 130)
        f.add(f'<ellipse cx="{x0 + 130}" cy="210" rx="{rx}" ry="{ry}" fill="none" stroke="{COPPER}" stroke-width="10"/>')
    f.tex(150, 394, r"\Phi = BA", "middle", INK, 44, 260)
    f.tex(450, 394, r"\Phi = 0", "middle", INK, 44, 260)
    f.tex(150, 36, r"\overline{B}", "middle", FIELD, 44, 80)
    return f.svg()


def critical():
    f = Fig("kal-mv-raja", 440, "Valo tiheämmästä aineesta: rajakulmalla taittunut säde kulkee pitkin rajapintaa, ja suuremmalla tulokulmalla valo heijastuu kokonaan.", size=38)
    f.rect(10, 200, 580, 220, COLD_LIGHT)
    f.line(10, 200, 590, 200, INK, 4)
    for hx, a, crit in ((170, 48.8, True), (410, 64, False)):
        t = math.radians(a)
        f.line(hx, 110, hx, 320, MUTED, 3, "8 6")
        dx, dy = 170 * math.sin(t), 170 * math.cos(t)
        f.arrow(hx - dx, 200 + dy, hx, 200, "#e64980", 7, 24)
        if crit:
            f.arrow(hx, 196, hx + 150, 196, "#e64980", 7, 24)
        else:
            f.arrow(hx, 200, hx + dx, 200 + dy, "#e64980", 7, 24)
    f.tex(130, 300, r"\alpha_\text{r}", "middle", INK, 44, 80)
    f.tex(410, 70, r"\alpha > \alpha_\text{r}", "middle", INK, 44, 260)
    f.tex(30, 160, r"n_2", "start", INK, 44, 80)
    f.tex(560, 390, r"n_1", "end", INK, 44, 80)
    return f.svg()


def cable():
    f = Fig("kal-mv-kaapeli", 420, "Sama 40 kilowatin teho kahdella siirtojännitteellä, 230 volttia ja 20 kilovolttia: virta ja häviöteho kummassakin.", size=38)
    rows = ((20, r"230\,\text{V}", r"I \approx 174\,\text{A}", r"15\,\text{kW}", 0.38),
            (230, r"20\,\text{kV}", r"I = 2{,}0\,\text{A}", r"2{,}0\,\text{W}", 0.004))
    for y, u, _, _, _ in rows:
        f.tex(20, y + 28, u, "start", INK, 46, 240)
        f.rect(20, y + 62, 560, 56, WHITE, INK, 4, 6)
    f.add('<g class="f" data-f="x">')
    for y, _, i, loss, share in rows:
        f.tex(580, y + 28, i, "end", CUR, 46, 320)
        w = max(560 * share, 4)
        f.rect(580 - w, y + 62, w, 56, "#8f3b1b")
        f.tex(580, y + 150, r"\text{häviö } " + loss, "end", "#8f3b1b", 42, 340)
    f.add('</g>')
    return f.svg()


FIGURES = {"tunnista": tunnista, "coil": coil, "electron": electron, "ring": ring, "line": line_figure, "rod": rod,
           "rod-solved": rod_solved, "bend": bend, "flux": flux, "critical": critical, "cable": cable}
