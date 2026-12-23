"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, COPPER, HOT, HEAT_LIGHT

def _split(fid, label, src, total, useful_name, useful, heat, part):
    """One energy stream splitting into a useful part and losses; the widths are not to scale."""
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 210, 290, 210, COPPER, shaft=90, head=130, headlen=50)
    f.tex(40, 118, rf"\text{{{src}}}", "start", INK, 34, 260)
    f.tex(40, 310, total, "start", INK, 34, 260)
    f.block_arrow(310, 185, 450, 80, HEAT_LIGHT, shaft=max(90 * part, 8), head=max(90 * part, 8) + 34, headlen=36)
    f.block_arrow(310, 235, 450, 340, HOT, shaft=max(90 * (1 - part), 8), head=max(90 * (1 - part), 8) + 34, headlen=36)
    f.tex(580, 40, rf"\text{{{useful_name}}}", "end", INK, 34, 320)
    f.tex(580, 130, useful, "end", INK, 34, 220)
    f.tex(580, 270, heat, "end", HOT, 34, 220)
    f.tex(580, 398, r"\text{häviöt}", "end", HOT, 34, 320)
    return f.svg()


def kettle():
    return _split("kal24-k", "Kaavakuva: vedenkeitin, otettu teho 2,0 kW ja hyötysuhde 90 %, häviöt kysytään.",
                  "vedenkeitin", r"2{,}0\,\text{kW}", "veteen", r"90\,\%", r"?", 0.900)


def kettle_end():
    return _split("kal24-k2", "Kaavakuva: vedenkeittimen otettu energia 360 kJ jakautuu veteen 324 kJ ja häviöihin 36 kJ.",
                  "vedenkeitin", r"360\,\text{kJ}", "veteen", r"324\,\text{kJ}", r"36\,\text{kJ}", 0.900)


def drill():
    return _split("kal24-d", "Kaavakuva: porakoneen moottori antaa 96 kJ hyötyenergiaa hyötysuhteella 80 %.",
                  "sähkö", r"?", "liike", r"96\,\text{kJ}", r"?", 0.800)


def drill_end():
    return _split("kal24-d2", "Kaavakuva: porakoneen moottori ottaa 120 kJ, antaa 96 kJ liikettä, ja häviöt ovat 24 kJ.",
                  "sähkö", r"120\,\text{kJ}", "liike", r"96\,\text{kJ}", r"24\,\text{kJ}", 0.800)


GREEN = "#2b8a3e"


def _flow(f, y, total_w, part, name, inp, out, loss):
    """A Sankey strip: widths to scale (input total_w, useful part, the rest)."""
    up = total_w * part
    f.rect(40, y, 190, total_w, "#d9d2c3", INK, 2)
    f.rect(230, y, 250, max(up, 4), GREEN, INK, 1.5)
    f.block_arrow(230, y + up + (total_w - up) / 2, 500, y + up + (total_w - up) / 2, HOT,
                  shaft=total_w - up, head=(total_w - up) + 24, headlen=34)
    f.tex(40, y - 66, rf"\text{{{name}}}", "start", INK, 34, 320)
    f.tex(40, y - 26, inp, "start", INK, 34, 220)
    f.tex(590, y - 26, out, "end", GREEN, 34, 300)
    f.tex(590, y + total_w + 62, loss, "end", HOT, 34, 320)


def lamp():
    f = Fig("kal24-lamp", 420, "Energiavirtakuvio: hehkulamppu ottaa 100 J, valoksi muuttuu 5 J ja häviöiksi 95 J.", size=34)
    _flow(f, 110, 160, 0.05, "hehkulamppu", r"E_\text{o} = 100\,\text{J}", r"E_\text{a} = 5\,\text{J (valo)}", r"E_\text{h} = 95\,\text{J (lämpö)}")
    return f.svg()


def pair():
    f = Fig("kal24-pair", 620, "Kaksi energiavirtakuviota samassa mittakaavassa: hehkulamppu 60 W ja ledilamppu 10 W antavat kumpikin 3 W valoa.", size=34)
    _flow(f, 100, 180, 0.05, "hehkulamppu", r"60\,\text{W}", r"3\,\text{W valoa}", r"57\,\text{W lämpöä}")
    _flow(f, 470, 30, 0.30, "ledilamppu", r"10\,\text{W}", r"3\,\text{W valoa}", r"7\,\text{W lämpöä}")
    return f.svg()


FIGURES = {"lamp": lamp, "pair": pair, "kettle": kettle, "kettle-end": kettle_end, "drill": drill, "drill-end": drill_end}
