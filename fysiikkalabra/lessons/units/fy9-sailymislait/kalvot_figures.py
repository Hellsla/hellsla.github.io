"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The FY4 figures are reused as they
are; the new ones keep the page's colours: heat orange, useful energy green; velocity blue, momentum violet."""
import importlib.util
import pathlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    SAND, SAND_LIGHT, ALUMINIUM, IRON, Axes)
from fbd import FORCE, VELOCITY

MOMENTUM = "#7048e8"
_LESSONS = pathlib.Path(__file__).resolve().parents[2]


def _fy(lesson, name):
    """A figure of an FY lesson, drawn as on its page."""
    course = lesson.split("-")[0].upper()
    spec = importlib.util.spec_from_file_location("kal_" + lesson.replace("-", "_"), _LESSONS / course / lesson / "figures.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    # labels stay on one line: the slide draws them larger than the page does
    return lambda: mod.FIGURES[name]().replace("height:100%;font-size", "height:100%;white-space:nowrap;font-size")


def _t(f, x, y, s, col=INK, anchor="middle", size=34, w=None):
    return f.tex(x, y, s, anchor, col, size, w)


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
        t(28, y + 52 - 12, clue, INK, lw - 30)
        f.arrow(lw + 22, y + 40, lw + 80, y + 40, INK, 5, 20)
        f.rect(lw + 90, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 112, y + 40, how, INK, 1070 - lw)
    return f.svg()


def tunnista():
    return chart("kal-sl-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä lakia käytetään.", [
        ("nopeus tai korkeus eri kohdissa", r"$E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$"),
        ("törmäys tai työntö", r"$m_1v_1 + m_2v_2 = m_1v_1' + m_2v_2'$"),
        ("voima ja aika", r"$\overline{F}\,\Delta t = \Delta\overline{p}$"),
        ("reaktioaika ja jarrutus", r"$s_\text{p} = v_0 t_\text{r} + v_0^2 : (2a)$"),
        ("vesi tai tuuli ja hyötysuhde", r"$P = \eta P_\text{o}$")], lw=560)


def stopping():
    """The unit's stopping-distance graph, its labels kept on one line (the slide draws them larger than the page)."""
    f = Fig("kal-sl-pysahtyminen", 360, "Kaavakuva, ei lukuarvoja: auton nopeus v ajan t funktiona. Reaktioajan t r nopeus "
            "pysyy lähtönopeutena v 0, joten kuvaaja on vaakasuora, ja sen alla on sininen suorakulmio, reaktiomatka s r. "
            "Sitten jarrutuksen aikana t j nopeus pienenee tasaisesti nollaan, joten kuvaaja on laskeva suora, ja sen alla "
            "on hiekanvärinen kolmio, jarrutusmatka s j. Auto pysähtyy hetkellä t r + t j.", size=24)
    ax = Axes(f, (90, 300), (470, 70), x=(0, 10), y=(0, 6), xticks=[], yticks=[], xlabel=r"t", ylabel=r"v", grid=False)
    v0, tr, ts = 4.5, 2.5, 8.0
    ax.area([(0, 0), (0, v0), (tr, v0), (tr, 0)], COLD_LIGHT, 0.9)
    ax.area([(tr, 0), (tr, v0), (ts, 0)], SAND_LIGHT, 0.9)
    ax.line([(tr, 0), (tr, v0)], MUTED, 1.5, "6 5")
    ax.line([(0, v0), (tr, v0), (ts, 0)], INK, 3.5)
    f.tex(ax.X(0) - 12, ax.Y(v0), r"v_0", "end", INK)
    f.tex(ax.X(tr), ax.Y(0) + 26, r"t_\text{r}", "middle", INK)
    f.tex(ax.X(ts), ax.Y(0) + 26, r"t_\text{r} + t_\text{j}", "middle", INK)
    f.tex(ax.X(tr / 2), ax.Y(v0 / 2), r"s_\text{r}", "middle", COLD)
    f.tex(ax.X(tr + (ts - tr) / 3), ax.Y(v0 / 3), r"s_\text{j}", "middle", INK)
    f.tex(ax.X(tr / 2), ax.Y(v0) - 22, r"\text{reaktio}", "middle", MUTED, size=20)
    f.tex(ax.X(5.7), ax.Y(3.3), r"\text{jarrutus}", "start", MUTED, size=20)
    return f.svg().replace("height:100%;font-size", "height:100%;white-space:nowrap;font-size")


def wagons():
    f = Fig("kal-sl-vaunut", 560, "Ennen: vaunu liikkuu oikealle nopeudella 1,6 m/s ja törmää seisovaan samanlaiseen vaunuun. "
            "Jälkeen: vaunut liikkuvat yhdessä nopeudella 0,80 m/s.", size=34)
    def wagon(x, y):
        f.rect(x, y, 150, 80, "#c7735f", INK, 3, 8)
        for dx in (35, 115): f.circle(x + dx, y + 92, 14, INK)
    for y, head in ((60, r"\text{ennen}"), (340, r"\text{jälkeen}")):
        _t(f, 20, y - 30, head, INK, "start", w=240)
        f.line(10, y + 190, 590, y + 190, INK, 4)
    wagon(40, 140); wagon(410, 140)
    f.arrow(90, 100, 290, 100, VELOCITY, 10, 30)
    _t(f, 190, 62, r"1{,}6\,\text{m/s}", VELOCITY, w=260)
    _t(f, 485, 100, r"v = 0", INK, w=180)
    wagon(160, 420); wagon(312, 420)
    f.arrow(260, 385, 360, 385, VELOCITY, 10, 30)
    _t(f, 480, 340, r"0{,}80\,\text{m/s}", VELOCITY, w=260)
    return f.svg()


def balls():
    f = Fig("kal-sl-pallot", 560, "Kaksi samanmassaista palloa osuu lattiaan samalla nopeudella. Vasemmalla on kumipallo, joka kimpoaa takaisin ylös yhtä suurella vauhdilla. Oikealla on vahapallo, joka jää lattiaan.", size=34)
    for x, name, fill in ((150, r"\text{kumipallo}", "#c92a2a"), (450, r"\text{vahapallo}", SAND)):
        f.line(x - 130, 470, x + 130, 470, INK, 5)
        _t(f, x, 40, name, INK, w=280)
        f.circle(x, 430, 40, fill, INK, 3)
    f.arrow(100, 130, 100, 340, VELOCITY, 12, 34); f.arrow(200, 340, 200, 130, VELOCITY, 12, 34)
    _t(f, 40, 240, r"\overline{v}", VELOCITY, w=80, size=44); _t(f, 260, 240, r"-\overline{v}", VELOCITY, w=90, size=44)
    f.arrow(450, 130, 450, 340, VELOCITY, 12, 34)
    _t(f, 500, 240, r"\overline{v}", VELOCITY, w=80, size=44)
    _t(f, 450, 525, r"\text{jää lattiaan}", MUTED, w=280)
    return f.svg()


def ramp_cart():
    f = Fig("kal-sl-kouru", 460, "Kärry, jonka massa on 0,50 kg, lähtee levosta kitkattoman kourun päältä 0,45 metrin korkeudelta. "
            "Vaakasuoralla osalla seisoo toinen kärry, jonka massa on 0,30 kg.", size=34)
    f.path("M20,90 C90,90 130,340 270,340 L590,340", "none", INK, 6)
    f.line(20, 340, 590, 340, RULE, 3, "8 6")
    for x, y in ((45, 87), (440, 340)):
        f.rect(x - 38, y - 56, 76, 36, SAND_LIGHT if x < 100 else COLD_LIGHT, INK, 3, 6)
        for dx in (-22, 22): f.circle(x + dx, y - 14, 13, IRON, INK, 2)
    f.line(250, 90, 250, 340, INK, 3); f.line(236, 90, 264, 90, INK, 3); f.line(236, 340, 264, 340, INK, 3)
    f.line(90, 90, 236, 90, MUTED, 2, "6 6")
    _t(f, 270, 150, r"h = 0{,}45\,\text{m}", INK, "start", w=280, size=38)
    _t(f, 70, 390, r"0{,}50\,\text{kg}", INK, w=220)
    _t(f, 440, 390, r"0{,}30\,\text{kg}", INK, w=220)
    _t(f, 440, 250, r"v = 0", VELOCITY, w=160)
    return f.svg()


def after():
    f = Fig("kal-sl-jalkeen", 380, "Törmäyksen jälkeen kärryt liikkuvat yhdessä oikealle yhteisellä nopeudella.", size=34)
    f.line(20, 260, 590, 260, INK, 6)
    for x, fill in ((230, SAND_LIGHT), (330, COLD_LIGHT)):
        f.rect(x - 48, 190, 96, 46, fill, INK, 3, 6)
        for dx in (-28, 28): f.circle(x + dx, 246, 14, IRON, INK, 2)
    f.arrow(280, 140, 450, 140, VELOCITY, 12, 34)
    _t(f, 360, 80, r"\overline{v}'", VELOCITY, w=120, size=46)
    _t(f, 280, 320, r"0{,}80\,\text{kg}", INK, w=220)
    return f.svg()


def ramp_momentum():
    f = Fig("kal-sl-alamaki", 460, "Pallo vierii alamäkeä. Sen nopeus ja liikemäärä kasvavat koko ajan, koska paino ja tukivoima "
            "antavat sille impulssin.", size=34)
    f.path("M20,90 L580,400 H20 Z", SAND_LIGHT, INK, 3)
    for x, L in ((100, 60), (270, 106), (430, 136)):
        y = 90 + (x - 20) * 310 / 560 - 32
        f.circle(x, y, 28, "#c92a2a", INK, 3)
        ux, uy = 0.875, 0.484
        f.add('<g class="f" data-f="x">')
        f.arrow(x + 20 * ux, y - 60 + 20 * uy, x + (20 + L) * ux, y - 60 + (20 + L) * uy, "#7048e8", 9, 28)
        f.add('</g>')
    f.add('<g class="f" data-f="x">')
    _t(f, 500, 110, r"\overline{p}\ \text{kasvaa}", "#7048e8", w=240, size=40)
    f.add('</g>')
    return f.svg()


def speed():
    f = Fig("kal-sl-mittari", 440, "Auton nopeusmittari näyttää 90 km/h, mikä on 25 m/s.", size=34)
    f.circle(300, 250, 170, WHITE, INK, 6)
    f.path("M170,360 A170,170 0 1 1 430,360", "none", RULE, 16)
    f.line(300, 250, 390, 170, HEAT, 10, cap="round"); f.circle(300, 250, 16, INK)
    _t(f, 300, 320, r"90\,\text{km/h}", INK, w=260, size=46)
    f.add('<g class="f" data-f="x">')
    _t(f, 300, 40, r"\text{kaavaan } 25\,\text{m/s}", GOOD, w=420, size=38)
    f.add('</g>')
    return f.svg()


def rocket():
    f = Fig("kal-sl-raketti", 420, "Avaruudessa raketti puhaltaa kaasua taaksepäin. Kaasun liikemäärän muutos osoittaa vasemmalle ja raketin "
            "liikemäärän muutos oikealle.", size=34)
    f.rect(10, 10, 580, 400, "#24384d", None, 0, 18)
    for k in range(24):
        f.circle(30 + (k * 137) % 540, 30 + (k * 91) % 360, 2.5, WHITE)
    f.path("M250,170 H390 Q450,180 470,210 Q450,240 390,250 H250 Z", ALUMINIUM, INK, 4)
    f.circle(385, 210, 16, COLD_LIGHT, INK, 3)
    f.path("M250,185 L120,150 Q150,210 120,270 L250,235 Z", HEAT_LIGHT, HEAT, 3)
    f.add('<g class="f" data-f="x">')
    f.arrow(250, 90, 100, 90, "#b197fc", 14, 38)
    f.arrow(360, 90, 510, 90, "#b197fc", 14, 38)
    _t(f, 160, 340, r"\text{kaasu}", WHITE, w=200)
    _t(f, 430, 340, r"\text{raketti}", WHITE, w=200)
    _t(f, 160, 45, r"-\Delta\overline{p}", "#d0bfff", w=150, size=40)
    _t(f, 450, 45, r"\Delta\overline{p}", "#d0bfff", w=150, size=40)
    f.add('</g>')
    return f.svg()


def interaction():
    """Two carts pushed apart by a spring; each push comes from outside the cart, its tip on the cart (teacher, B 820)."""
    f = Fig("kal-sl-vuorovaikutus", 500, "Kaksi vaunua, joiden välissä on jousi. Jousi työntää vaunua 1 vasemmalle ja "
            "vaunua 2 oikealle yhtä suurella voimalla, ja vaunujen liikemäärät muuttuvat yhtä paljon vastakkaisiin suuntiin.",
            size=36)
    f.tex(300, 40, r"\Delta t", "middle", INK, 36, 120)
    for x, fill, name in ((30, SAND_LIGHT, "1"), (430, ALUMINIUM, "2")):
        f.rect(x, 110, 140, 80, fill, INK, 3, 6)
        f.tex(x + 70, 140, name, "middle", INK, 34, 60)
    f.path("M170,170 L200,170 " + " ".join(f"L{212 + 16 * k},{150 if k % 2 == 0 else 190}" for k in range(11)) + " L400,170 L430,170",
           "none", MUTED, 4)
    f.line(10, 194, 590, 194, INK, 5)
    f.arrow(266, 122, 170, 122, FORCE, 8, 24); f.tex(232, 90, r"-\overline{F}", "middle", FORCE, 38, 140)
    f.arrow(334, 122, 430, 122, FORCE, 8, 24); f.tex(368, 90, r"\overline{F}", "middle", FORCE, 38, 140)
    f.arrow(300, 280, 160, 280, MOMENTUM, 8, 24); f.arrow(300, 280, 440, 280, MOMENTUM, 8, 24)
    f.line(300, 262, 300, 298, INK, 4)
    f.tex(150, 340, r"\Delta\overline{p}_1 = -\overline{F}\,\Delta t", "middle", MOMENTUM, 34, 290)
    f.tex(450, 340, r"\Delta\overline{p}_2 = \overline{F}\,\Delta t", "middle", MOMENTUM, 34, 290)
    f.tex(300, 410, r"\Delta\overline{p}_1 + \Delta\overline{p}_2 = \overline{0}", "middle", INK, 36, 400)
    return f.svg()


def hero():
    """The topic's own title picture with its snow a shade bluer, so that no large near-white surface stands on the slide (B 825)."""
    spec = importlib.util.spec_from_file_location("kal_unit_hero", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES["hero"]().replace("#f8fbfd", "#e4eef6")


FIGURES = {"hero": hero, "tunnista": tunnista, "balls": balls, "ramp-cart": ramp_cart, "after": after, "ramp-momentum": ramp_momentum,
           "speed": speed, "wagons": wagons, "rocket": rocket, "stopping": stopping, "bars": _fy("fy4-8", "palkit"), "interaction": interaction,
           "types": _fy("fy4-10", "tyypit"), "valley": _fy("fy4-8", "laakso")}
