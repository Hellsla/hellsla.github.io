"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The FY2 figures are reused as they
are; the new ones keep the page's colours: heat orange, useful energy green."""
import importlib.util
import pathlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT,
                    SAND, SAND_LIGHT, WATER, WATER_LIGHT, IRON, ALUMINIUM)

_LESSONS = pathlib.Path(__file__).resolve().parents[2]


def _fy(lesson, name):
    """A figure of an FY lesson, drawn as on its page."""
    course = lesson.split("-")[0].upper()
    spec = importlib.util.spec_from_file_location("kal_" + lesson.replace("-", "_"), _LESSONS / course / lesson / "figures.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return lambda: mod.FIGURES[name]()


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
    return chart("kal-en-tunnista", "Tunnistuskaavio: mitä tehtävä kertoo ja mitä käytetään.", [
        ("teho ja käyttöaika", r"$E = P\,t$"),
        ("kuinka suuri osa hyödyksi", r"$\eta = W_\text{a} : W_\text{o}$"),
        ("monta vaihetta peräkkäin", r"$\eta = \eta_1\,\eta_2\,\eta_3$"),
        ("polttoaineen massa ja lämpöarvo", r"$Q = Hm$"),
        ("voima siirtää, nosto", r"$W = Fs,\ \ W = mgh$"),
        ("alussa ja lopussa eri muodot", r"$E_\text{alussa} = E_\text{lopussa}$")], lw=640)


def devices():
    f = Fig("kal-en-laitteet", 560, "Kaksi laitetta: sähkökiuas, jonka teho on 6,0 kW ja joka on päällä 1,0 tuntia, ja pieni "
            "akvaarion lämmitin, jonka keskiteho on 100 W ja joka on päällä koko viikon.", size=34)
    for y, head, p, t, col, fill in ((10, r"\text{sähkökiuas}", r"6{,}0\,\text{kW}", r"1{,}0\,\text{h}", HEAT, HEAT_LIGHT),
                                     (290, r"\text{akvaarion lämmitin}", r"100\,\text{W}", r"\text{1 viikko}", COLD, COLD_LIGHT)):
        f.rect(10, y, 580, 250, fill, col, 4, 20)
        _t(f, 300, y + 50, head, INK, w=520, size=38)
        _t(f, 150, y + 130, r"\text{teho}", MUTED, w=200)
        _t(f, 440, y + 130, r"\text{aika}", MUTED, w=200)
        _t(f, 150, y + 190, p, INK, w=260, size=44)
        _t(f, 440, y + 190, t, INK, w=260, size=44)
    return f.svg()


def unit_area():
    f = Fig("kal-en-yksikot", 440, "Tehon kuvaaja ajan funktiona: vaakasuoran viivan korkeus on teho kilowatteina, ja viivan "
            "alle jäävä suorakulmio on energia kilowattitunteina.", size=34)
    f.rect(100, 130, 380, 240, GOOD_LIGHT)
    f.arrow(100, 370, 560, 370, INK, 4, 18); f.arrow(100, 372, 100, 40, INK, 4, 18)
    f.line(100, 130, 480, 130, HEAT, 8); f.line(480, 130, 480, 370, MUTED, 3, "8 6")
    _t(f, 120, 36, r"P\,(\text{kW})", anchor="start", w=200)
    _t(f, 560, 412, r"t\,(\text{h})", anchor="end", w=160)
    _t(f, 85, 130, r"P", HEAT, "end", 40)
    f.add('<g class="f" data-f="x">')
    _t(f, 290, 230, r"E = P\,t", INK, w=260, size=44)
    _t(f, 290, 300, r"\text{kWh}", INK, w=200, size=40)
    _t(f, 300, 100, r"\text{teho: kuinka nopeasti}", HEAT, w=420, size=30)
    f.add('</g>')
    return f.svg()


def bars_in_out():
    f = Fig("kal-en-moottori", 420, "Energiavirtakuvio: moottoriin tulee energia W o. Siitä 600 J lähtee hyötyenergiana ja 200 J "
            "häviöinä.", size=34)
    f.path("M20,120 H250 V300 H20 Z", RULE_LIGHT, INK, 3)
    f.path("M250,120 H480 V100 L580,187 L480,275 V255 H250 Z", GOOD_LIGHT, INK, 3)
    f.path("M250,255 H325 Q370,255 370,300 V320 H390 L347.5,380 L305,320 H325 V300 H250 Z", HEAT_LIGHT, INK, 3)
    _t(f, 135, 210, r"W_\text{o}", INK, w=200, size=46)
    _t(f, 370, 176, r"600\,\text{J}", INK, w=220, size=42)
    _t(f, 370, 60, r"\text{hyöty}", GOOD, w=200)
    _t(f, 410, 345, r"200\,\text{J häviö}", INK, "start", w=190)
    return f.svg()


def flows():
    f = Fig("kal-en-virta", 440, "Energiavirtakuvio: laite ottaa energian W o, siitä saadaan hyötyenergia W a ja häviöinä W h lämpönä "
            "ympäristöön.", size=34)
    f.path("M20,100 H250 V320 H20 Z", RULE_LIGHT, INK, 3)
    f.path("M250,100 H470 V80 L580,170 L470,260 V240 H250 Z", GOOD_LIGHT, INK, 3)
    f.path("M250,240 H320 Q360,240 360,285 V320 H380 L332,375 L285,320 H305 V320 H250 Z", HEAT_LIGHT, INK, 3)
    _t(f, 135, 210, r"W_\text{o}", INK, w=200, size=50)
    _t(f, 370, 170, r"W_\text{a}", INK, w=200, size=50)
    _t(f, 370, 46, r"\text{hyöty}", GOOD, w=200)
    _t(f, 400, 350, r"W_\text{h}", INK, "start", w=120, size=46)
    _t(f, 135, 370, r"\text{otettu}", MUTED, w=200)
    return f.svg()


def chain():
    f = Fig("kal-en-ketju", 620, "Kolme vaihetta peräkkäin: kattila, höyrykierto sekä generaattori ja muuntaja. Polttoaineteho 500 MW "
            "pienenee vaihe vaiheelta 450 ja 203 megawattiin ja lopulta 198 megawatin sähkötehoksi.", size=34)
    for y, p, col in ((20, r"500\,\text{MW}", RULE_LIGHT), (180, r"450\,\text{MW}", RULE_LIGHT), (340, r"203\,\text{MW}", RULE_LIGHT),
                      (500, r"198\,\text{MW}", GOOD_LIGHT)):
        f.rect(10, y, 250, 80, col, INK, 3, 14)
        if y: f.add('<g class="f" data-f="x">')
        _t(f, 135, y + 40, p, INK, w=240, size=40)
        if y: f.add('</g>')
    for y, name, eta in ((100, r"\text{kattila}", r"\eta_1 = 0{,}90"), (260, r"\text{höyrykierto}", r"\eta_2 = 0{,}45"),
                         (420, r"\text{generaattori}", r"\eta_3 = 0{,}98")):
        f.arrow(135, y + 4, 135, y + 76, INK, 7, 24)
        _t(f, 290, y + 22, name, MUTED, "start", w=300)
        f.add('<g class="f" data-f="x">')
        _t(f, 290, y + 64, eta, HEAT, "start", w=300, size=40)
        f.add('</g>')
    return f.svg()


def hydro():
    f = Fig("kal-en-voimala", 520, "Pieni vesivoimala: pato, josta vettä virtaa putkea pitkin 6,0 m alempana olevaan turbiiniin. "
            "Virtaus on 0,80 kuutiometriä sekunnissa.", size=34)
    f.rect(10, 120, 240, 110, WATER_LIGHT)
    f.line(10, 120, 250, 120, WATER, 5)
    f.path("M250,100 L310,100 L360,470 L250,470 Z", "#adb5bd", INK, 3)
    f.path("M250,200 C330,210 340,330 392,398", "none", WATER, 26)
    f.circle(420, 420, 46, ALUMINIUM, INK, 4)
    for dx, dy in ((0, -34), (30, 17), (-30, 17)): f.line(420, 420, 420 + dx, 420 + dy, INK, 8, cap="round")
    f.rect(250, 470, 340, 30, WATER_LIGHT)
    f.line(360, 470, 590, 470, WATER, 5)
    f.line(545, 120, 545, 470, INK, 3, "9 7")
    f.line(250, 120, 565, 120, MUTED, 2, "6 6")
    f.line(525, 470, 565, 470, INK, 3)
    f.line(525, 120, 565, 120, INK, 3)
    _t(f, 532, 220, r"6{,}0\,\text{m}", INK, "end", w=180, size=36)
    _t(f, 20, 60, r"0{,}80\,\text{m}^3/\text{s}", WATER, "start", w=300, size=36)
    _t(f, 400, 340, r"\text{turbiini}", INK, "start", w=140, size=30)
    return f.svg()


def hydro_flow():
    f = Fig("kal-en-voimala2", 440, "Vesivoimalan energiavirtakuvio: veden potentiaalienergiasta vapautuu teho P o, josta P a saadaan "
            "sähkönä ja loput häviää.", size=34)
    f.path("M20,100 H250 V320 H20 Z", WATER_LIGHT, INK, 3)
    f.path("M250,100 H470 V80 L580,190 L470,300 V280 H250 Z", GOOD_LIGHT, INK, 3)
    f.path("M250,280 H320 Q360,280 360,320 V340 H380 L340,395 L300,340 H320 V320 H250 Z", HEAT_LIGHT, INK, 3)
    _t(f, 135, 185, r"P_\text{o}", INK, w=200, size=46)
    _t(f, 135, 245, r"\text{vesi}", MUTED, w=200)
    _t(f, 370, 185, r"P_\text{a}", INK, w=200, size=46)
    _t(f, 370, 46, r"\text{sähkö}", GOOD, w=200)
    _t(f, 400, 370, r"\text{häviöt}", INK, "start", w=190)
    return f.svg()


def fridge():
    f = Fig("kal-en-jaakaappi", 480, "Keittiössä jääkaappi, jonka ovi on auki. Jääkaappi ottaa sähköä, imee lämpöä edestä ja "
            "luovuttaa lämpöä takaa keittiöön.", size=34)
    f.rect(20, 20, 560, 440, "none", RULE, 3, 14)
    f.rect(230, 80, 150, 300, WHITE, INK, 4, 12)
    f.path("M230,90 L120,130 L120,380 L230,370 Z", ALUMINIUM, INK, 4)
    for y in (160, 240, 320): f.line(240, y, 370, y, MUTED, 3)
    f.block_arrow(70, 230, 220, 230, COLD_LIGHT, 22, 46, 34)
    f.add('<g class="f" data-f="x">')
    f.block_arrow(390, 230, 540, 230, HEAT_LIGHT, 34, 60, 34)
    _t(f, 120, 60, r"\text{lämpöä}", COLD, w=180)
    _t(f, 480, 60, r"\text{lämpöä}", HEAT, w=180)
    f.add('</g>')
    f.path("M380,350 Q430,355 440,400", "none", INK, 5)
    _t(f, 440, 430, r"\text{sähköä}", INK, w=200)
    return f.svg()


def hero():
    """The topic's own title picture with its snow a shade bluer, so that no large near-white surface stands on the slide (B 825)."""
    spec = importlib.util.spec_from_file_location("kal_unit_hero", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES["hero"]().replace("#f8fbfd", "#e4eef6")


FIGURES = {"hero": hero, "tunnista": tunnista, "devices": devices, "unit-area": unit_area, "motor": bars_in_out, "hydro": hydro,
           "hydro-flow": hydro_flow, "fridge": fridge,
           "flows": flows, "chain": chain, "graph": _fy("fy2-3", "graph"), "heating": _fy("fy2-5", "lampoarvot")}
