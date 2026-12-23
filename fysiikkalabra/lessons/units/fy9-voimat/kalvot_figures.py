"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Forces as rectangles (scripts/fbd.py),
velocity blue, acceleration orange."""
from figlib import Fig, INK, MUTED, WHITE, GOOD_LIGHT, COLD_LIGHT, COLD, GOOD, SAND_LIGHT
from fbd import FBD, FORCE, VELOCITY, ACCEL, ground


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


def _floor(f, y, x0=20, x1=580):
    f.line(x0, y, x1, y, INK, 5)
    for x in range(x0 + 10, x1, 36):
        f.line(x, y, x - 14, y + 14, INK, 2)


def _draw(f, d, body, gated=True):
    """The object first, its force arrows as the answer's step."""
    cx, cy, w, h = body
    f.rect(cx - w / 2, cy - h / 2, w, h, SAND_LIGHT, INK, 3, 6)
    if gated: f.add('<g class="f" data-f="v">')
    d.draw()
    if gated: f.add("</g>")


def _diagram(fid, label, a_dir=(0, 0), size=36, height=460):
    f = Fig(fid, height, label, size=size)
    return f


def book():
    f = _diagram("kal-vo-kirja", "Kirja pöydällä. Kirjaan vaikuttavat paino alaspäin ja pöydän tukivoima ylöspäin, yhtä suurina.")
    _floor(f, 290)
    d = FBD(f, scale=1.0, body=(300, 258, 220, 60), a_dir=(0, 0))
    d.force("N", (0, 160), (322, 288), kind="normal", surface=0, tex=r"\overline{N}", lab=(44, 0))
    d.force("G", (0, -160), (300, 258), kind="gravity", tex=r"\overline{G}", lab=(44, 0))
    d.draw()
    return f.svg()


def car_trailer():
    f = _diagram("kal-vo-kytkin", "Auto vetää kärryä voimalla F1 eteenpäin, ja kärry vetää autoa yhtä suurella voimalla F2 taaksepäin.", height=430)
    _floor(f, 290)
    for x, w, col, name in ((80, 170, COLD_LIGHT, r"\text{kärry}"), (350, 210, "#c92a2a", r"\text{auto}")):
        f.rect(x, 170, w, 90, col, INK, 3, 12)
        for dx in (30, w - 30):
            f.circle(x + dx, 268, 22, INK)
        f.tex(x + w / 2, 224, name, "middle", INK if name.endswith("kärry}") else WHITE, 36, 200)
    f.line(250, 215, 350, 215, INK, 6)
    f.add('<g class="f" data-f="v">')
    f.arrow(248, 196, 338, 196, FORCE, 9, 26); f.tex(292, 150, r"\overline{F}_1", "middle", FORCE, 40)
    f.circle(248, 196, 7, FORCE)
    f.arrow(352, 240, 262, 240, FORCE, 9, 26); f.tex(300, 330, r"\overline{F}_2", "middle", FORCE, 40)
    f.circle(352, 240, 7, FORCE)
    f.tex(300, 395, r"\overline{F}_2 = -\overline{F}_1", "middle", FORCE, 40, 360)
    f.add("</g>")
    return f.svg()


def friction_box():
    f = _diagram("kal-vo-veto", "Voimakuvio: vaakasuoralla lattialla vedettävä laatikko. Paino alas, tukivoima ylös, vetovoima oikealle ja liukukitka vasemmalle.")
    _floor(f, 300)
    d = FBD(f, scale=1.0, body=(300, 250, 140, 100), a_dir=(1, 0))
    d.force("N", (0, 177), (322, 300), kind="normal", surface=0, tex=r"\overline{N}", lab=(44, 0))
    d.force("G", (0, -177), (300, 250), kind="gravity", tex=r"\overline{G}", lab=(44, 0))
    d.force("F", (68, 0), (370, 250), kind="other", tex=r"\overline{F}", lab=(0, -34))
    d.force("F_mu", (-44, 0), (230, 300), kind="friction", surface=0, tex=r"\overline{F}_{\mu}", lab=(0, -40))
    d.draw()
    f.arrow(420, 70, 530, 70, ACCEL, 8, 24); f.tex(545, 70, r"\overline{a}", "start", ACCEL, 40)
    return f.svg()


def sliding_puck():
    f = _diagram("kal-vo-kiekko", "Kiekko liukuu jäällä oikealle. Kiekkoon vaikuttavat vain paino ja tukivoima, ei voimaa eteenpäin.")
    _floor(f, 300)
    d = FBD(f, scale=1.0, body=(280, 275, 150, 50), a_dir=(0, 0))
    d.force("N", (0, 150), (302, 300), kind="normal", surface=0, tex=r"\overline{N}", lab=(44, 0))
    d.force("G", (0, -150), (280, 275), kind="gravity", tex=r"\overline{G}", lab=(44, 0))
    _draw(f, d, (280, 275, 150, 50))
    f.arrow(380, 240, 520, 240, VELOCITY, 8, 24); f.tex(450, 200, r"\overline{v}", "middle", VELOCITY, 40)
    return f.svg()


def lift():
    f = _diagram("kal-vo-hissi", "Voimakuvio kiihtyvästi ylöspäin lähtevässä hississä: tukivoima on pidempi kuin paino.", height=480)
    d = FBD(f, scale=1.0, body=(260, 270, 110, 110), a_dir=(0, 1))
    d.force("N", (0, 165), (282, 325), kind="normal", surface=0, tex=r"\overline{N}", lab=(44, 0))
    d.force("G", (0, -120), (260, 270), kind="gravity", tex=r"\overline{G}", lab=(44, 0))
    _draw(f, d, (260, 270, 110, 110))
    f.arrow(430, 330, 430, 130, ACCEL, 8, 24); f.tex(455, 210, r"\overline{a}", "start", ACCEL, 40)
    return f.svg()


def net_zero():
    f = _diagram("kal-vo-nopeus", "Putoajan voimakuvio: ilmanvastus on aluksi painoa pienempi ja kasvaa lopulta painon suuruiseksi.", height=480)
    f.rect(255, 160, 90, 120, "#f5f1e6", INK, 3)
    # drag comes from outside, its tip on the body (teacher, B 820); fbd.py still starts it at the body
    f.arrow(278, 355, 278, 280, FORCE, 6, 22); f.tex(250, 340, r"\overline{F}_\text{v}", "end", FORCE, 40)
    # the drag grows to the weight's length only on the step where the speed is terminal
    f.add('<g class="f" data-f="t">'); f.arrow(278, 430, 278, 280, FORCE, 6, 22); f.add("</g>")
    f.arrow(308, 220, 308, 370, FORCE, 6, 22); f.tex(334, 370, r"\overline{G}", "start", FORCE, 40)
    f.arrow(440, 140, 440, 290, VELOCITY, 8, 24); f.tex(465, 215, r"\overline{v}", "start", VELOCITY, 40)
    return f.svg()


def tunnista():
    return chart("kal-vo-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("levossa tai nopeus vakio", r"$\Sigma\overline{F} = \overline{0}$"),
        ("kappale kiihtyy", r"$\Sigma\overline{F} = m\overline{a}$"),
        ("pinnat liukuvat", r"$F_{\mu} = \mu N$"),
        ("laatikko ei liiku", r"$F_{\mu} \le \mu_0 N$"),
        ("alkaa juuri liukua", r"$F_{\mu_0} = \mu_0 N$"),
        ("kaksi kappaletta, lanka", "oma kuvio ja yhtälö kullekin"),
        ("rajanopeus", r"$F_\text{v} = G$")])


FIGURES = {"book": book, "car-trailer": car_trailer, "friction-box": friction_box, "puck": sliding_puck, "lift": lift, "net-zero": net_zero, "tunnista": tunnista}
