"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import importlib.util
import pathlib
from figlib import Fig, INK, COPPER, COLD, HOT, HEAT_LIGHT


def _days(fid, label, end):
    f = Fig(fid, 420, label, size=36)
    f.path("M90,90 H290 V150 H150 V320 H290 V350 H90 Z", "#eef0f2", INK, 4)
    f.path("M165,210 H275 L262,318 H178 Z", "#eef0f2", INK, 4)
    f.path("M171,250 H269 L262,314 H178 Z", COPPER, INK, 2)
    f.path("M275,230 q40,6 -8,60", "none", INK, 6)
    f.tex(190, 50, r"\text{kahvinkeitin}", "middle", INK, 36, 320)
    f.tex(350, 130, r"P = 900\,\text{W}", "start", INK, 36, 250)
    f.tex(350, 210, r"8{,}0\,\text{min/vrk}", "start", INK, 36, 250)
    f.tex(350, 290, r"30\,\text{vrk}", "start", INK, 36, 250)
    if end:
        f.add('<g class="f" data-f="a">')
        f.tex(190, 390, r"E = 3{,}6\,\text{kWh}", "middle", HOT, 38, 320)
        f.add("</g>")
    return f.svg()


def coffee():
    return _days("kal23-c", "Kaavakuva: kahvinkeitin, teho 900 W, käytössä 8,0 minuuttia vuorokaudessa 30 vuorokautta.", False)


def coffee_end():
    return _days("kal23-c2", "Kaavakuva: kahvinkeitin kuluttaa kuukaudessa 3,6 kWh.", True)


def tv():
    f = Fig("kal23-tv", 420, "Kaavakuva: televisio, teho 80 W, päällä 4,0 h vuorokaudessa 30 vuorokautta.", size=36)
    f.rect(60, 90, 300, 190, INK, INK, 3, 10)
    f.rect(76, 106, 268, 158, COLD, None, 0, 4)
    f.line(210, 280, 210, 320, INK, 10); f.line(150, 325, 270, 325, INK, 8)
    f.tex(400, 130, r"P = 80\,\text{W}", "start", INK, 36, 200)
    f.tex(400, 210, r"4{,}0\,\text{h/vrk}", "start", INK, 36, 200)
    f.tex(400, 290, r"30\,\text{vrk}", "start", INK, 36, 200)
    return f.svg()


def bars():
    f = Fig("kal23-bars", 420, "Pylväskaavio: yhdessä sekunnissa vedenkeitin muuntaa 2000 J, tosteri 1000 J ja televisio 80 J.", size=34)
    f.tex(300, 30, r"\text{energiaa sekunnissa}", "middle", INK, 34, 500)
    for y, name, val in ((100, "vedenkeitin", 2000), (210, "tosteri", 1000), (320, "televisio", 80)):
        f.tex(40, y - 4, rf"\text{{{name}}}", "start", INK, 34, 300)
        w = max(val * 0.19, 16)
        f.rect(40, y + 22, w, 36, HEAT_LIGHT, INK, 2.5, 4)
        f.tex(52 + w, y + 40, rf"{val}\,\text{{J}}", "start", INK, 34, 130)
    return f.svg()


def devices():
    f = Fig("kal23-dev", 640, "Kaavakuva: hiustenkuivain, teho 1800 W, ja lamppu, teho 10 W.", size=44)
    f.path("M80,110 H340 Q390,110 390,170 Q390,230 340,230 H80 Z", COLD, INK, 6)
    f.path("M250,230 L290,230 L330,380 L270,390 Z", COLD, INK, 6)
    for y in (135, 170, 205): f.line(20, y, 62, y, HOT, 8)
    f.tex(495, 170, r"1800\,\text{W}", "middle", INK, 48, 220)
    f.circle(170, 480, 70, HEAT_LIGHT, INK, 6)
    f.rect(142, 548, 56, 55, "#c4cdd4", INK, 4)
    f.tex(400, 500, r"10\,\text{W}", "middle", INK, 48, 220)
    return f.svg()


def kettle():
    f = Fig("kal23-kettle", 600, "Kaavakuva: vedenkeitin, teho 2000 W. Olkiluoto 3:n sähköteho noin 1600 MW vastaa noin 800 000 vedenkeitintä.", size=42)
    f.path("M160,180 H380 L410,440 H130 Z", "#eef0f2", INK, 7)
    f.path("M152,270 H388 L404,434 H136 Z", COLD, None, 0)
    f.path("M400,210 q110,20 20,190", "none", INK, 16)
    f.rect(110, 440, 320, 36, INK, INK, 3, 8)
    for x in (210, 270, 330): f.path(f"M{x},160 q-22,-30 0,-60 q22,-30 0,-60", "none", HOT, 7)
    f.tex(270, 530, r"800\,000\text{ kpl} \approx \text{Olkiluoto 3}", "middle", INK, 42, 520)
    return f.svg()


def kwh():
    f = Fig("kal23-kwh", 560, "Kuvaaja: tasainen teho 1 kW yhden tunnin ajan. Suorakulmion ala on energia 1 kWh.", size=42)
    f.rect(150, 160, 330, 280, HEAT_LIGHT, INK, 4)
    f.arrow(150, 440, 570, 440, INK, 4, 18)
    f.arrow(150, 440, 150, 60, INK, 4, 18)
    f.tex(130, 160, r"1\,\text{kW}", "end", INK, 42, 130)
    f.tex(480, 490, r"1\,\text{h}", "middle", INK, 42, 130)
    f.tex(315, 300, r"1\,\text{kWh}", "middle", INK, 56, 260)
    f.tex(170, 50, r"P", "start", INK, 42, 60)
    f.tex(565, 490, r"t", "middle", INK, 42, 60)
    return f.svg()


def powers():
    f = Fig("kal23-powers", 640, "Vaakapylväät: tyypillisiä tehoja LED-lampusta 8 W sähkökiukaaseen 8 kW. Pienimmät pylväät on piirretty näkyvään vähimmäisleveyteen.", size=36, width=800)
    for i, (name, val, lab) in enumerate((("LED-lamppu", 8, r"8\,\text{W}"), ("kannettava", 50, r"50\,\text{W}"), ("televisio", 80, r"80\,\text{W}"),
            ("jääkaappi", 100, r"100\,\text{W}"), ("hiustenkuivain", 1800, r"1800\,\text{W}"), ("vedenkeitin", 2000, r"2000\,\text{W}"), ("sähkökiuas", 8000, r"8\,\text{kW}"))):
        y = 30 + 88 * i
        w = max(val * 0.045, 4)
        f.tex(290, y + 22, rf"\text{{{name}}}", "end", INK, 36, 290)
        f.rect(305, y, w, 44, HEAT_LIGHT, INK, 2.5)
        f.tex(320 + w, y + 22, lab, "start", INK, 36, 190)
    return f.svg()


def compare():
    f = Fig("kal23-compare", 600, "Pylväskaavio: hiustenkuivain 5 minuutissa 0,15 kWh, 10 W:n lamppu vuorokaudessa 0,24 kWh.", size=42)
    base, per = 440, 1400
    for x, val, color, name, lab in ((90, 0.15, COPPER, ("kuivain", "5 min"), r"0{,}15\,\text{kWh}"), (350, 0.24, HEAT_LIGHT, ("lamppu", "24 h"), r"0{,}24\,\text{kWh}")):
        f.rect(x, base - val * per, 160, val * per, color, INK, 3)
        f.tex(x + 80, base - val * per - 35, lab, "middle", INK, 44, 230)
        for i, line in enumerate(name):
            f.tex(x + 80, base + 50 + 52 * i, rf"\text{{{line}}}", "middle", INK, 40, 270)
    f.line(40, base, 560, base, INK, 4)
    return f.svg()


def pair():
    f = Fig("kal23-pair", 560, "Kaavakuva: vedenkeitin käy kaksi minuuttia, lamppu palaa tuntikausia.", size=44)
    f.path("M50,190 H230 L256,420 H24 Z", "#eef0f2", INK, 7)
    f.path("M44,270 H238 L250,414 H30 Z", COLD, None, 0)
    f.path("M246,220 q90,20 14,160", "none", INK, 14)
    for x in (90, 140, 190): f.path(f"M{x},170 q-20,-28 0,-56 q20,-28 0,-56", "none", HOT, 7)
    f.tex(140, 490, r"\text{2 min}", "middle", INK, 46, 220)
    f.path("M390,200 H510 L550,310 H350 Z", HEAT_LIGHT, INK, 6)
    f.line(450, 310, 450, 420, INK, 10)
    f.line(390, 420, 510, 420, INK, 12)
    f.tex(450, 490, r"\text{tuntikausia}", "middle", INK, 44, 270)
    return f.svg()


def kitchen():
    """The chapter's opening picture for a slide: the same kitchen with tinted wall tiles instead of white ones (teacher 2026-12-23, B 825)."""
    spec = importlib.util.spec_from_file_location("fy23_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page.FIGURES["hero"]().replace('height="400" fill="#ffffff"', 'height="400" fill="#f3e6d0"')

FIGURES = {"kitchen": kitchen, "pair": pair, "devices": devices, "kettle": kettle, "kwh": kwh, "powers": powers, "compare": compare, "bars": bars, "coffee": coffee, "coffee-end": coffee_end, "tv": tv}
