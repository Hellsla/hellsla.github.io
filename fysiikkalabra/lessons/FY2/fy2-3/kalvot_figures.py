"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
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
    if end: f.tex(190, 390, r"E = 3{,}6\,\text{kWh}", "middle", HOT, 38, 320)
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


FIGURES = {"bars": bars, "coffee": coffee, "coffee-end": coffee_end, "tv": tv}
