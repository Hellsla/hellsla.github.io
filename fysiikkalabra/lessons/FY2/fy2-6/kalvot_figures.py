"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import math
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER, IRON, COLD, WHITE, HEAT, GLASS, n, translate, visible_len

NUCLEAR, WIND, OTHER = "#ffc078", "#2f74b5", "#d9d2c3"


def week():
    """The chapter's invented January week: nuclear, wind and the rest add up to the consumption."""
    f = Fig("kal26-w", 545, "Esimerkkiviikko: ydinvoima 4,3 GW joka päivä, tuulivoima vaihtelee 6,4 GW:sta 0,4 GW:iin, muut lähteet täydentävät kulutuksen.", size=30)
    use = [11.3, 11.9, 12.6, 13.1, 12.7, 11.4, 10.8]
    wind = [6.4, 5.1, 2.2, 0.4, 1.1, 3.6, 5.8]
    base, k = 400, 26
    for i, (u, w, d) in enumerate(zip(use, wind, ("ma", "ti", "ke", "to", "pe", "la", "su"))):
        x = 80 + 74 * i
        y = base
        for value, color in ((4.3, NUCLEAR), (w, WIND), (u - 4.3 - w, OTHER)):
            f.rect(x, y - value * k, 50, value * k, color, INK, 1.5)
            y -= value * k
        f.tex(x + 25, 440, rf"\text{{{d}}}", "middle", INK, 32, 60)
    f.line(70, base, 590, base, INK, 3)
    f.tex(0, 30, r"P\,(\text{GW})", "start", INK, 30, 160)
    for v in (0, 5, 10):
        f.line(70, base - v * k, 80, base - v * k, INK, 2)
        f.tex(62, base - v * k + 10, str(v), "end", MUTED, 30, 50)
    for x, color, name in ((20, NUCLEAR, "ydin"), (200, WIND, "tuuli"), (390, OTHER, "muut")):
        f.rect(x, 482, 30, 30, color, INK, 1.5)
        f.tex(x + 42, 509, rf"\text{{{name}}}", "start", INK, 32, 130)
    return f.svg()


def turbine():
    return _turbine("kal26-t", r"P_\text{ka} = ?")


def turbine_end():
    return _turbine("kal26-t2", r"P_\text{ka} = 1{,}6\,\text{MW}", "v")


def _turbine(fid, result, key=None):
    f = Fig(fid, 420, "Kaavakuva: tuulivoimalan nimellisteho on 5,0 MW ja vuosituotanto 14 GWh.", size=34)
    f.path("M135,400 L148,160 L160,160 L173,400 Z", "#ffffff", INK, 3)
    for x2, y2 in ((154, 40), (50, 220), (258, 220)):
        f.line(154, 160, x2, y2, INK, 12)
    f.circle(154, 160, 16, COPPER, INK, 3)
    f.line(60, 400, 250, 400, INK, 3)
    f.tex(300, 110, r"P_\text{nim} = 5{,}0\,\text{MW}", "start", INK, 34, 300)
    f.tex(300, 190, r"E = 14\,\text{GWh}", "start", INK, 34, 300)
    f.tex(300, 270, r"t = 8760\,\text{h}", "start", INK, 34, 300)
    if key: f.add(f'<g class="f" data-f="{key}">')
    f.tex(300, 360, result, "start", HOT, 38, 300)
    if key: f.add("</g>")
    return f.svg()


def solar():
    return _solar("kal26-s", r"P_\text{ka} = ?")


def solar_end():
    return _solar("kal26-s2", r"P_\text{ka} = 0{,}22\,\text{MW}", "a")


def _solar(fid, result, key=None):
    f = Fig(fid, 420, "Kaavakuva: aurinkopuiston nimellisteho on 2,0 MW ja vuosituotanto 1,9 GWh.", size=34)
    f.circle(70, 80, 42, HEAT_LIGHT, HOT, 3)
    for x, y in ((40, 230), (140, 230), (90, 330)):
        f.path(f"M{x},{y} h90 l-22,70 h-90 Z", "#2f74b5", INK, 3)
    f.tex(300, 110, r"P_\text{nim} = 2{,}0\,\text{MW}", "start", INK, 34, 300)
    f.tex(300, 190, r"E = 1{,}9\,\text{GWh}", "start", INK, 34, 300)
    f.tex(300, 270, r"t = 8760\,\text{h}", "start", INK, 34, 300)
    if key: f.add(f'<g class="f" data-f="{key}">')
    f.tex(300, 360, result, "start", HOT, 38, 300)
    if key: f.add("</g>")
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


def plants():
    """The page's figure with more space between the rows, so a plant's heat arrow is not read as feeding the next one."""
    f = Fig("kal26-pl", 406, "Kaavakuva: viisi tapaa tuottaa sähköä. Putoava vesi pyörittää vesiturbiinia, tuuli roottoria, ja kummankin "
            "akseli pyörittää generaattoria G. Auringonsäteily osuu aurinkopaneeliin, joka tuottaa sähköä suoraan ilman generaattoria. "
            "Uraanin ydinenergialla tuotetaan höyryä reaktorissa ja polttoaineen kemiallisella energialla kattilassa, ja höyry pyörittää "
            "turbiinia ja generaattoria. Harmaat nuolet ovat luonnonvaran energiaa, paksu viiva laitteen ja generaattorin välissä on pyörivä akseli, tummat nuolet ovat sähköä, ja jokaisesta laitoksesta "
            "lähtee alaspäin oranssi nuoli: osa energiasta päätyy lämpönä ympäristöön. Kuva on kaavamainen, nuolten pituus ei kuvaa tehoa.")
    rows = [("vesi", "vesiturbiini", True), ("tuuli", "roottori", True), ("säteily", "aurinkopaneeli", False),
            ("uraani", "reaktori, turbiini", True), ("polttoaine", "kattila, turbiini", True)]
    top, step, bh = 14, 76, 44
    f.rect(496, top, 88, step * 4 + bh, GLASS, INK, 3, 10)
    cy_e = top + (step * 4 + bh) / 2
    if visible_len(translate(r"\text{sähkö}")) * 24 * 0.52 + 8 <= 80:     # the Finnish word fits across the narrow box
        f.tex(540, cy_e, r"\text{sähkö}", "middle", size=24, w=80)
    else:                                                                   # a longer word (en "electricity") runs up the box
        f.body.append(f'<g transform="rotate(-90 540 {n(cy_e)})">'); f.tex(540, cy_e, r"\text{sähkö}", "middle", size=24, w=step * 4 + bh - 24); f.body.append("</g>")
    for i, (src, dev, gen) in enumerate(rows):
        y = top + step * i; cy = y + bh / 2
        f.rect(16, y, 132, bh, WHITE, INK, 2.5, 10)
        f.tex(82, cy, r"\text{" + src + "}", "middle", size=24, w=124)
        f.block_arrow(150, cy, 174, cy, MUTED, 12, 24, 14)
        f.rect(176, y, 236, bh, GLASS, INK, 2.5, 10)
        f.tex(294, cy, r"\text{" + dev + "}", "middle", size=24, w=228)
        f.block_arrow(390, y + bh + 1, 390, y + bh + 19, HEAT, 8, 18, 10)
        if gen:
            f.line(413, cy, 440, cy, IRON, 8)          # the shaft: no electricity yet
            f.circle(456, cy, 16, WHITE, INK, 2.5)
            f.tex(456, cy, "G", "middle", size=24, w=26)
            f.arrow(474, cy, 494, cy, INK, 3, 12)
        else:
            f.arrow(414, cy, 494, cy, INK, 3, 12)
    yb = top + step * 4 + bh + 28
    f.tex(16, yb, r"G\text{: generaattori}", "start", size=24, w=200)
    f.tex(380, yb, r"\text{lämpö}", "end", size=24, w=80)
    return f.svg()


def sources():
    f = Fig("kal26-src", 640, "Kuvakkeet: tuulivoima, ydinvoima, vesivoima ja fossiiliset polttoaineet.", size=40)
    _windmill(f, 150, 110, 0.9)
    f.path("M390,260 V170 A60,80 0 0 1 510,170 V260 Z", "#ced4da", INK, 5)
    f.path("M60,370 L120,370 L190,530 H60 Z", "#adb5bd", INK, 5)
    f.path("M63,390 H128 M63,390", "none", INK, 3)
    f.rect(160, 500, 100, 30, COLD, INK, 3)
    f.rect(15, 385, 45, 145, COLD, INK, 3)
    f.rect(380, 440, 130, 90, "#ced4da", INK, 5)
    f.rect(470, 400, 30, 40, "#ced4da", INK, 5)
    _smoke(f, 472, 385, 0.3)
    for x, y, t in ((150, 320, "A: tuuli"), (450, 320, "B: ydin"), (150, 590, "C: vesi"), (450, 590, "D: fossiiliset")):
        f.tex(x, y, rf"\text{{{t}}}", "middle", INK, 40, 290)
    return f.svg()


def area():
    f = Fig("kal26-area", 560, "Kuvaaja: tasainen teho P ajan t funktiona; pinta-ala on energia E = Pt.", size=46)
    f.rect(120, 160, 380, 280, HEAT_LIGHT, INK, 4)
    f.arrow(120, 440, 570, 440, INK, 4, 18)
    f.arrow(120, 440, 120, 60, INK, 4, 18)
    f.tex(95, 160, r"P", "end", INK, 52, 60)
    f.tex(310, 300, r"E = Pt", "middle", INK, 60, 320)
    f.tex(500, 495, r"8760\,\text{h}", "middle", INK, 46, 200)
    f.tex(160, 50, r"P", "start", INK, 46, 60)
    f.tex(570, 405, r"t", "middle", INK, 46, 40)
    return f.svg()


def average():
    f = Fig("kal26-avg", 560, "Kuvaaja: voimalan teho vaihtelee nimellistehon alla; katkoviiva on keskiteho.", size=42)
    f.line(90, 110, 560, 110, INK, 4)
    f.path("M90,400 C130,200 170,180 210,300 S280,460 320,330 S390,130 430,220 S510,440 550,300", "none", COPPER, 7)
    f.line(90, 300, 560, 300, HOT, 5, "16 10")
    f.arrow(90, 460, 575, 460, INK, 4, 18)
    f.arrow(90, 460, 90, 40, INK, 4, 18)
    f.tex(330, 75, r"P_\text{nim}", "middle", INK, 50, 200)
    f.tex(330, 510, r"P_\text{ka}\text{ (katkoviiva)}", "middle", HOT, 42, 420)
    f.tex(45, 60, r"P", "middle", INK, 46, 50)
    f.tex(570, 505, r"t", "middle", INK, 46, 40)
    return f.svg()


FIGURES = {"plants": plants, "sources": sources, "area": area, "average": average, "week": week, "turbine": turbine, "turbine-end": turbine_end, "solar": solar, "solar-end": solar_end}
