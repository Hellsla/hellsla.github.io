"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
velocity blue, acceleration orange, force red; paths and axes ink or muted."""
import math
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, SAND_LIGHT, SAND, GOOD_LIGHT, COLD_LIGHT, COLD, GOOD, IRON, HOT, WATER_LIGHT, WATER, n
from fbd import VELOCITY, ACCEL, FORCE


def page(chapter, name):
    """A figure of the FY5 chapter's own figures.py, unchanged."""
    path = pathlib.Path(__file__).resolve().parents[2] / "FY5" / chapter / "figures.py"
    spec = importlib.util.spec_from_file_location("fy9ym_" + chapter.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES[name]


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def chart(fid, label, rows, lw=620, height=None):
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
    return chart("kal-ym-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("kappale pysyy levossa", r"$\Sigma\overline{F} = \overline{0},\ \Sigma M = 0$"),
        ("vino voima vääntää", r"$M = Fr = Fd\sin\alpha$"),
        ("ympyrärata, mikä voima kaartaa?", r"$\Sigma F = m\frac{v^2}{r}$"),
        ("kierrosaika tai taajuus annettu", r"$\omega = \frac{2\pi}{T} = 2\pi f,\ v = \omega r$"),
        ("kaksi massaa vetää toisiaan", r"$F = \gamma\frac{m_1 m_2}{r^2}$"),
        ("satelliitti kiertää", r"$\gamma\frac{Mm}{r^2} = m\frac{v^2}{r}$")], lw=600)


def carousel():
    f = Fig("kal-ym-karuselli", 520, width=720, label="Karuselli ylhäältä. Lapsi A istuu lähellä keskipistettä ja lapsi B kaksi kertaa niin "
            "kaukana samalla säteellä.", size=40)
    cx, cy = 360, 260
    f.circle(cx, cy, 240, SAND_LIGHT, SAND, 4)
    f.circle(cx, cy, 110, "none", MUTED, 3)
    f.circle(cx, cy, 220, "none", MUTED, 3)
    f.line(cx, cy, cx + 220, cy, INK, 4)
    f.circle(cx, cy, 10, INK)
    for x, name in ((110, "A"), (220, "B")):
        f.circle(cx + x, cy, 26, COLD, INK, 3)
        f.tex(cx + x, cy - 58, r"\text{%s}" % name, "middle", INK, 44)
    f.tex(cx + 55, cy + 34, r"r", "middle", INK, 40)
    f.tex(cx + 165, cy + 34, r"r", "middle", INK, 40)
    pts = [(cx + 165 * math.cos(math.radians(a)), cy - 165 * math.sin(math.radians(a))) for a in range(100, 156, 5)]
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts[:-1]), "none", INK, 6)
    f.arrow(*pts[-3], *pts[-1], INK, 6, 24)
    f.tex(cx - 82, cy - 112, r"\omega", "middle", INK, 46)
    return f.svg()


def path_fig():
    f = Fig("kal-ym-rata", 520, "Kappale ympyräradalla: nopeus radan tangentin suuntaan ja normaalikiihtyvyys kohti "
            "keskipistettä.", size=44)
    cx, cy, R = 270, 290, 190
    f.circle(cx, cy, R, "none", MUTED, 3)
    f.circle(cx, cy, 8, INK)
    px, py = cx + R, cy
    f.line(cx, cy, px, py, MUTED, 3, "10 8")
    f.tex(cx + 55, cy + 34, r"r", "middle", INK, 44)
    f.circle(px, py, 22, INK)
    f.arrow(px, py - 24, px, py - 220, VELOCITY, 9, 30)
    f.tex(px + 24, py - 190, r"\overline{v}", "start", VELOCITY, 52)
    f.arrow(px - 24, py, px - 150, py, ACCEL, 9, 30)
    f.tex(px - 100, py - 50, r"\overline{a}_\text{n}", "middle", ACCEL, 52)
    return f.svg()


def _car(f, cx, road):
    """A car from behind as a rectangle on the road."""
    f.rect(cx - 90, road - 110, 180, 110, "#f6f1e6", INK, 4)


def centrifugal():
    f = Fig("kal-ym-keskipako", 470, "Kaarteessa ajavan auton voimakuvio, johon opiskelija on piirtänyt voiman ulospäin. "
            "Kaarteen keskipiste on vasemmalla.", size=40)
    road = 300
    f.line(20, road, 580, road, MUTED, 3, "10 8")
    f.tex(20, 40, r"\leftarrow\text{keskipiste}", "start", MUTED, 36, 300)
    _car(f, 300, road)
    f.arrow(300, road - 55, 300, road + 100, FORCE, 9, 30)
    f.tex(322, road + 80, r"\overline{G}", "start", FORCE, 46)
    f.arrow(340, road, 340, road - 155, FORCE, 9, 30)
    f.tex(362, road - 150, r"\overline{N}", "start", FORCE, 46)
    f.arrow(390, road - 55, 540, road - 55, FORCE, 9, 30)
    f.tex(480, road + 45, r"\overline{F}_\text{ulos}", "middle", FORCE, 44, 200)
    def answer():
        f.arrow(210, road, 90, road, FORCE, 9, 30)
        f.tex(130, road + 45, r"\overline{F}_\mu", "middle", FORCE, 46)
        f.line(440, road - 90, 490, road - 20, HOT, 9, cap="round"); f.line(490, road - 90, 440, road - 20, HOT, 9, cap="round")
        f.tex(500, road - 125, r"\text{ei ole!}", "middle", HOT, 40, 180)
    step(f, "x", answer)
    return f.svg()


def supports():
    f = Fig("kal-ym-tuet", 420, "Tasa-aineinen palkki lepää kahden tuen varassa. Tuki A on lähempänä palkin keskikohtaa kuin "
            "tuki B.", size=40)
    f.rect(30, 150, 540, 50, SAND_LIGHT, INK, 4)
    f.circle(300, 175, 9, INK)
    f.line(300, 90, 300, 150, MUTED, 3, "8 6")
    f.tex(300, 66, r"\text{keskikohta}", "middle", MUTED, 34, 260)
    for x, name in ((220, "A"), (510, "B")):
        f.path(f"M{x},200 L{x - 45},290 L{x + 45},290 Z", "#d9b26a", INK, 3)
        f.tex(x, 340, r"\text{%s}" % name, "middle", INK, 46)
    f.line(10, 292, 590, 292, INK, 4)
    return f.svg()


def supports_fbd():
    f = Fig("kal-ym-tuet2", 420, "Palkin voimakuvio: paino keskikohdasta alas ja kaksi tukivoimaa ylös. Tuen A voima on "
            "selvästi suurempi.", size=40)
    f.rect(30, 190, 540, 50, "#f6f1e6", INK, 4)
    f.circle(300, 215, 9, INK)
    f.arrow(300, 215, 300, 385, FORCE, 9, 30)
    f.tex(320, 360, r"\overline{G}", "start", FORCE, 46)
    f.arrow(220, 240, 220, 117, FORCE, 9, 30)
    f.tex(196, 108, r"\overline{N}_\text{A}", "end", FORCE, 46)
    f.arrow(510, 240, 510, 193, FORCE, 9, 30)
    f.tex(510, 140, r"\overline{N}_\text{B}", "middle", FORCE, 46)
    return f.svg()


def bump():
    f = Fig("kal-ym-nyppyla", 430, "Auto nyppylän huipulla. Nyppylän kaarevuussäde r on 45 metriä ja auton nopeus on tangentin "
            "suuntainen.", size=40)
    f.path("M10,380 Q300,120 590,380 L590,420 L10,420 Z", SAND_LIGHT, SAND, 4)
    y = 250
    f.rect(225, y - 84, 150, 62, "#c92a2a", INK, 4, 16)
    for x in (258, 342): f.circle(x, y - 16, 22, INK); f.circle(x, y - 16, 8, WHITE)
    f.arrow(390, y - 60, 540, y - 60, VELOCITY, 9, 30)
    f.tex(470, y - 100, r"\overline{v}", "middle", VELOCITY, 50)
    f.tex(300, 345, r"r = 45\,\text{m}", "middle", INK, 40, 260)
    return f.svg()


def bump_fbd():
    f = Fig("kal-ym-nyppyvk", 500, "Voimakuvio nyppylän huipulla: paino alas, lyhyempi tukivoima ylös ja kiihtyvyys alas "
            "kohti kaaren keskipistettä.", size=42)
    f.rect(190, 170, 220, 130, "#f6f1e6", INK, 4)
    f.arrow(300, 235, 300, 450, FORCE, 10, 32)
    f.tex(322, 420, r"\overline{G}", "start", FORCE, 50)
    f.arrow(360, 300, 360, 195, FORCE, 10, 32)
    f.tex(360, 140, r"\overline{N}", "middle", FORCE, 50)
    f.arrow(110, 170, 110, 320, ACCEL, 9, 30)
    f.tex(85, 250, r"\overline{a}_\text{n}", "end", ACCEL, 50)
    return f.svg()


def bucket():
    f = Fig("kal-ym-ampari", 520, "Ämpäri, jossa on vettä, pyörii narussa pystysuorassa ympyrässä. Ylimmässä kohdassa ämpäri on "
            "ylösalaisin.", size=40)
    cx, cy, R = 300, 290, 190
    f.circle(cx, cy, R, "none", MUTED, 3)
    f.circle(cx, cy, 12, INK)
    top = cy - R
    f.line(cx, cy, cx, top + 55, INK, 4)
    f.path(f"M{cx - 62},{top + 55} L{cx - 46},{top - 40} L{cx + 46},{top - 40} L{cx + 62},{top + 55} Z", WHITE, INK, 4)
    f.path(f"M{cx - 52},{top - 2} L{cx - 46},{top - 38} L{cx + 46},{top - 38} L{cx + 52},{top - 2} Z", WATER_LIGHT, WATER, 3)
    f.arrow(cx + 70, top, cx + 190, top, VELOCITY, 8, 28)
    f.tex(cx + 165, top - 40, r"\overline{v}", "middle", VELOCITY, 46)
    f.tex(cx + 26, cy - 75, r"r", "start", INK, 44)
    return f.svg()


def orbit():
    f = Fig("kal-ym-sat", 520, "Satelliitti Maan ympäri ympyräradalla: nopeus radan tangentin suuntaan ja gravitaatiovoima kohti "
            "Maan keskipistettä. Radan säde r on Maan säde R lisättynä korkeudella h.", size=42)
    cx, cy, R = 270, 290, 200
    f.circle(cx, cy, R, "none", MUTED, 3)
    f.circle(cx, cy, 80, "#2f6fbf", INK, 3)
    f.circle(cx, cy, 8, WHITE)
    f.line(cx + 80, cy, cx + R, cy, INK, 4)
    f.line(cx, cy, cx + 80, cy, WHITE, 4)
    f.tex(cx + 40, cy + 36, r"R", "middle", WHITE, 40)
    f.tex(cx + 138, cy + 36, r"h", "middle", INK, 42)
    f.rect(cx + R - 24, cy - 24, 48, 48, "#adb5bd", INK, 3, 6)
    f.arrow(cx + R, cy - 28, cx + R, cy - 220, VELOCITY, 9, 30)
    f.tex(cx + R + 22, cy - 190, r"\overline{v}", "start", VELOCITY, 52)
    f.arrow(cx + R - 4, cy, cx + 100, cy, FORCE, 9, 30)
    f.tex(cx + 130, cy - 52, r"\overline{F}", "middle", FORCE, 52)
    return f.svg()


def weightless():
    f = Fig("kal-ym-paino", 500, "Kaksi voimakuviota. Vasemmalla astronautti Maan pinnalla: gravitaatiovoima alas ja tukivoima ylös. "
            "Oikealla avaruusasemalla: vain gravitaatiovoima alas ja kiihtyvyys alas.", size=40)
    f.line(300, 20, 300, 480, RULE, 3, "10 8")
    f.tex(150, 40, r"\text{Maan pinnalla}", "middle", INK, 34, 290)
    f.tex(450, 40, r"\text{asemalla}", "middle", INK, 34, 290)
    for x in (130, 430):
        f.rect(x - 45, 150, 90, 130, "#f6f1e6", INK, 4)
    f.line(55, 280, 205, 280, IRON, 8)
    def answer():
        f.arrow(130, 215, 130, 380, FORCE, 9, 30)
        f.arrow(160, 278, 160, 113, FORCE, 9, 30)
        f.tex(108, 355, r"\overline{F}", "end", FORCE, 46)
        f.tex(185, 115, r"\overline{N}", "start", FORCE, 46)
        f.arrow(430, 215, 430, 380, FORCE, 9, 30)
        f.tex(408, 355, r"\overline{F}", "end", FORCE, 46)
        f.arrow(520, 150, 520, 300, ACCEL, 9, 30)
        f.tex(545, 225, r"\overline{a}", "start", ACCEL, 46)
        f.tex(150, 440, r"a = 0", "middle", INK, 40, 260)
        f.tex(450, 440, r"N = 0", "middle", INK, 40, 260)
    step(f, "x", answer)
    return f.svg()


def satellites():
    f = Fig("kal-ym-kaksi", 500, "Kaksi satelliittia samalla ympyräradalla Maan ympäri: pieni ja suuri.", size=40)
    cx, cy, R = 300, 250, 190
    f.circle(cx, cy, R, "none", MUTED, 3, )
    f.circle(cx, cy, 75, "#2f6fbf", INK, 3)
    f.tex(cx, cy, r"\text{Maa}", "middle", WHITE, 40, 130)
    for x, y, s, name in ((cx, cy - R, 26, "1"), (cx, cy + R, 56, "2")):
        f.rect(x - s / 2, y - s / 2, s, s, "#adb5bd", INK, 3, 4)
    f.tex(cx + 35, cy - R - 26, r"m", "start", INK, 42)
    f.tex(cx + 50, cy + R + 30, r"10\,m", "start", INK, 42, 120)
    return f.svg()


FIGURES = {"tunnista": tunnista, "karuselli": carousel, "rata": path_fig, "keskipako": centrifugal, "tuet": supports,
           "tuet-voimat": supports_fbd, "nyppyla": bump, "nyppyla-voimat": bump_fbd, "ampari": bucket, "satelliitit": satellites,
           "varsi": page("fy5-1", "kulma"), "painottomuus": weightless, "rata-satelliitti": orbit}
