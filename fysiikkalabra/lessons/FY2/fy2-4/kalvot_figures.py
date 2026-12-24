"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import math
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER, COLD

def _split(fid, label, src, total, useful_name, useful, heat, part, later=()):
    """One energy stream splitting into a useful part and losses; the widths are to scale."""
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 210, 290, 210, COPPER, shaft=90, head=130, headlen=50)
    f.tex(40, 118, rf"\text{{{src}}}", "start", INK, 34, 260)
    if total: f.tex(40, 310, total, "start", INK, 34, 260)
    f.block_arrow(310, 185, 450, 80, HEAT_LIGHT, shaft=max(90 * part, 8), head=max(90 * part, 8) + 34, headlen=36)
    f.block_arrow(310, 235, 450, 340, HOT, shaft=max(90 * (1 - part), 8), head=max(90 * (1 - part), 8) + 34, headlen=36)
    f.tex(580, 40, rf"\text{{{useful_name}}}", "end", INK, 34, 320)
    f.tex(580, 130, useful, "end", INK, 34, 220)
    if heat: f.tex(580, 270, heat, "end", HOT, 34, 220)
    f.tex(580, 398, r"\text{häviöt}", "end", HOT, 34, 320)
    for key, x, y, text, anchor, color in later:     # the solution's values, each with its step
        f.add(f'<g class="f" data-f="{key}">'); f.tex(x, y, text, anchor, color, 34, 220); f.add("</g>")
    return f.svg()


def kettle():
    return _split("kal24-k", "Kaavakuva: vedenkeitin, otettu teho 2,0 kW ja hyötysuhde 90 %, häviöt kysytään.",
                  "vedenkeitin", r"2{,}0\,\text{kW}", "veteen", r"90\,\%", r"?", 0.900)


def kettle_end():
    return _split("kal24-k2", "Kaavakuva: vedenkeittimen otettu energia 360 kJ jakautuu veteen 324 kJ ja häviöihin 36 kJ.",
                  "vedenkeitin", r"2{,}0\,\text{kW}", "veteen", r"90\,\%", "", 0.900,
                  (("a", 40, 358, r"360\,\text{kJ}", "start", INK), ("b", 580, 178, r"324\,\text{kJ}", "end", INK), ("b", 580, 270, r"36\,\text{kJ}", "end", HOT)))


def drill():
    return _split("kal24-d", "Kaavakuva: porakoneen moottori antaa 96 kJ hyötyenergiaa hyötysuhteella 80 %.",
                  "sähkö", r"?", "liike", r"96\,\text{kJ}", r"?", 0.800)


def drill_end():
    return _split("kal24-d2", "Kaavakuva: porakoneen moottori ottaa 120 kJ, antaa 96 kJ liikettä, ja häviöt ovat 24 kJ.",
                  "sähkö", "", "liike", r"96\,\text{kJ}", "", 0.800,
                  (("a", 40, 310, r"120\,\text{kJ}", "start", INK), ("b", 580, 270, r"24\,\text{kJ}", "end", HOT)))


GREEN = "#2b8a3e"


def _flow(f, y, total_w, part, name, inp, out, loss, key=None):
    """A Sankey strip: widths to scale (input total_w, useful part, the rest)."""
    up = total_w * part
    f.rect(40, y, 190, total_w, "#d9d2c3", INK, 2)
    f.block_arrow(230, y + up + (total_w - up) / 2, 500, y + up + (total_w - up) / 2, HOT,
                  shaft=total_w - up, head=(total_w - up) + 24, headlen=34)
    f.rect(230, y, 250, max(up, 4), GREEN, INK, 1.5)
    f.tex(40, y - 66, rf"\text{{{name}}}", "start", INK, 34, 320)
    f.tex(40, y - 26, inp, "start", INK, 34, 220)
    f.tex(590, y - 26, out, "end", GREEN, 34, 300)
    if key: f.add(f'<g class="f" data-f="{key}">')
    f.tex(590, y + total_w + 62, loss, "end", HOT, 34, 320)
    if key: f.add("</g>")


def lamp_purpose():
    """The same strip on the slide about the heater: the lamp's heat comes with its sentence."""
    return lamp("kal24-lamp2", "h")


def lamp(fid="kal24-lamp", key=None):
    f = Fig(fid, 420, "Energiavirtakuvio: hehkulamppu ottaa 100 J, valoksi muuttuu 5 J ja häviöiksi 95 J.", size=34)
    _flow(f, 110, 160, 0.05, "hehkulamppu", r"E_\text{o} = 100\,\text{J}", r"E_\text{a} = 5\,\text{J (valo)}", r"E_\text{h} = 95\,\text{J (lämpö)}", key)
    return f.svg()


def pair():
    f = Fig("kal24-pair", 620, "Kaksi energiavirtakuviota samassa mittakaavassa: hehkulamppu 60 W ja ledilamppu 10 W antavat kumpikin 3 W valoa.", size=34)
    _flow(f, 100, 180, 0.05, "hehkulamppu", r"60\,\text{W}", r"3\,\text{W valoa}", r"57\,\text{W lämpöä}")
    _flow(f, 470, 30, 0.30, "ledilamppu", r"10\,\text{W}", r"3\,\text{W valoa}", r"7\,\text{W lämpöä}")
    return f.svg()


def _vbars(fid, label, rows, top):
    f = Fig(fid, 600, label, size=42)
    base = 480
    for i, (name, val, text, color) in enumerate(rows):
        x = 90 + i * 260
        h = 360 * val / top
        f.rect(x, base - h, 160, h, color, INK, 3)
        f.tex(x + 80, base - h - 35, text, "middle", INK, 42, 250)
        f.tex(x + 80, base + 55, rf"\text{{{name}}}", "middle", INK, 40, 260)
    f.line(40, base, 560, base, INK, 4)
    return f.svg()


def _hbars(fid, label, rows, top, width=600):
    f = Fig(fid, 640, label, size=36, width=width)
    step = 600 / len(rows)
    for i, (name, val, text) in enumerate(rows):
        y = 25 + step * i
        w = max(330 * val / top, 4)
        f.tex(20, y + 14, rf"\text{{{name}}}", "start", INK, 36, 460)
        f.rect(20, y + 40, w, 40, HEAT_LIGHT, INK, 2.5)
        f.tex(36 + w, y + 60, text, "start", INK, 36, 200)
    return f.svg()


def _smoke(f, x, y, s=1.0, color="#adb5bd"):
    for dx, dy, r in ((0, 0, 34), (38, -28, 44), (90, -40, 52), (140, -20, 40)):
        f.circle(x + dx * s, y + dy * s, r * s, color, None, 0)


def _windmill(f, x, y, s=1.0):
    f.line(x, y, x, y + 190 * s, INK, 10 * s)
    for a in (-90, 30, 150):
        f.line(x, y, x + 100 * s * math.cos(math.radians(a)), y + 100 * s * math.sin(math.radians(a)), INK, 12 * s, cap="round")
    f.circle(x, y, 14 * s, HEAT_LIGHT, INK, 3)


def car():
    f = Fig("kal24-car", 520, "Kaavakuva: auto, jonka bensiinimoottorin ottoteho on 60 kW.", size=44)
    f.path("M60,330 L90,240 L190,225 L250,140 H410 L470,230 L550,250 V370 H60 Z", COLD, INK, 7)
    f.path("M262,165 H325 V225 H220 Z M345,165 H398 L435,225 H345 Z", "#fffdf8", INK, 4)
    for x in (170, 450):
        f.circle(x, 375, 55, "#495057", INK, 6)
        f.circle(x, 375, 20, "#ced4da", INK, 3)
    f.line(20, 434, 580, 434, INK, 5)
    f.tex(300, 70, r"60\,\text{kW}", "middle", INK, 52, 300)
    f.tex(300, 490, r"\text{liikkeeseen: ?}", "middle", INK, 44, 400)
    f.add('<g class="f" data-f="v">')
    f.rect(90, 456, 420, 62, "#fffefa", None, 0)     # covers the question mark with the answer
    f.tex(300, 490, r"\text{liikkeeseen: }15\,\text{kW}", "middle", INK, 44, 420)
    f.add("</g>")
    return f.svg()


def eta():
    f = Fig("kal24-eta", 640, "Kaavakuva: otettu energia jakautuu hyötyenergiaksi ja häviöiksi.", size=46)
    f.tex(300, 45, r"E_\text{o}", "middle", INK, 56, 200)
    f.block_arrow(300, 90, 300, 270, COPPER, shaft=170, head=230, headlen=60)
    f.block_arrow(235, 300, 130, 480, HEAT_LIGHT, shaft=60, head=120, headlen=50)
    f.block_arrow(365, 300, 470, 480, HOT, shaft=110, head=170, headlen=50)
    f.tex(130, 540, r"E_\text{a}", "middle", INK, 56, 200)
    f.tex(130, 600, r"\text{hyöty}", "middle", INK, 42, 240)
    f.tex(470, 540, r"E_\text{h}", "middle", HOT, 56, 200)
    f.tex(470, 600, r"\text{häviöt}", "middle", HOT, 42, 240)
    return f.svg()


def balance():
    f = Fig("kal24-balance", 620, "Pylväät: otettu energia on yhtä suuri kuin hyötyenergia ja häviöt yhteensä.", size=46)
    f.rect(90, 80, 160, 440, COPPER, INK, 3)
    f.rect(350, 80, 160, 310, HOT, INK, 3)
    f.rect(350, 390, 160, 130, HEAT_LIGHT, INK, 3)
    f.line(40, 80, 560, 80, INK, 3, "10 8")
    f.line(40, 520, 560, 520, INK, 4)
    f.tex(170, 565, r"E_\text{o}", "middle", INK, 52, 200)
    f.tex(430, 565, r"E_\text{a} + E_\text{h}", "middle", INK, 48, 260)
    f.tex(540, 455, r"E_\text{a}", "start", INK, 46, 60)
    f.tex(540, 235, r"E_\text{h}", "start", HOT, 46, 60)
    return f.svg()


def lampbar():
    f = Fig("kal24-lampbar", 620, "Pylväs: hehkulampun 60 W:sta 3 W on valotehoa ja 57 W lämpötehoa.", size=44)
    per = 8
    f.rect(100, 540 - 57 * per, 180, 57 * per, HOT, INK, 3)
    f.rect(100, 540 - 60 * per, 180, 3 * per, HEAT_LIGHT, INK, 3)
    f.line(40, 540, 340, 540, INK, 4)
    f.tex(310, 48, r"\text{valo }3\,\text{W}", "start", INK, 46, 280)
    f.tex(310, 310, r"\text{lämpö }57\,\text{W}", "start", HOT, 46, 280)
    f.tex(190, 590, r"60\,\text{W}", "middle", INK, 46, 200)
    return f.svg()


def efficiencies():
    return _hbars("kal24-eff", "Vaakapylväät: tyypillisiä hyötysuhteita.", (("Hehkulamppu (valo)", 5, r"5\,\%"), ("Ledilamppu (valo)", 30, r"30\,\%"),
        ("Vedenkeitin (veden lämpö)", 90, r"90\,\%"), ("Sähkömoottori (liike)", 90, r"90\,\%"), ("Bensiinimoottori (liike)", 25, r"25\,\%"), ("Aurinkopaneeli (sähkö)", 20, r"20\,\%")), 100)


FIGURES = {"efficiencies": efficiencies, "car": car, "eta": eta, "balance": balance, "lampbar": lampbar, "lamp": lamp, "lamp-purpose": lamp_purpose, "pair": pair, "kettle": kettle, "kettle-end": kettle_end, "drill": drill, "drill-end": drill_end}
