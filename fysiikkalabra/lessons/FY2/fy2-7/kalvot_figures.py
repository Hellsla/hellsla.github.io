"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER

GREEN = "#2b8a3e"


def _flows(fid, label, sent, kept, lost, part):
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 200, 270, 200, COPPER, shaft=100, head=140, headlen=50)
    up = 100 * part  # widths to scale: sent 100, delivered and lost in proportion
    f.block_arrow(290, 150 + up / 2, 560, 150 + up / 2, GREEN, shaft=up, head=up + 30, headlen=56)
    f.block_arrow(290, 262, 420, 340, HOT, shaft=100 - up, head=100 - up + 30, headlen=34)
    f.tex(40, 90, r"\text{lähtevä}", "start", INK, 34, 230)
    f.tex(40, 320, sent, "start", INK, 36, 230)
    f.tex(560, 60, r"\text{perille}", "end", GREEN, 34, 260)
    f.tex(560, 100, kept, "end", GREEN, 36, 260)
    f.tex(590, 360, r"\text{häviö}", "end", HOT, 34, 160)
    f.tex(590, 405, lost, "end", HOT, 36, 160)
    return f.svg()


def heat():
    return _flows("kal27-h", "Energiavirta: kaukolämpöverkkoon lähtee 245 MWh, häviö 9,0 %.",
                  r"245\,\text{MWh}", r"?", r"?", 0.91)


def heat_end():
    return _flows("kal27-h2", "Energiavirta: 245 MWh lähtee, 223 MWh tulee perille, 22 MWh häviää.",
                  r"245\,\text{MWh}", r"223\,\text{MWh}", r"22\,\text{MWh}", 0.91)


def block():
    return _flows("kal27-b", "Energiavirta: asiakkaille tarvitaan 410 MWh, häviö 12,0 %.",
                  r"?", r"410\,\text{MWh}", r"12{,}0\,\%", 0.88)


def block_end():
    return _flows("kal27-b2", "Energiavirta: 466 MWh lähtee, 410 MWh tulee perille, 55,9 MWh häviää.",
                  r"466\,\text{MWh}", r"410\,\text{MWh}", r"55{,}9\,\text{MWh}", 0.88)


FIGURES = {"heat": heat, "heat-end": heat_end, "block": block, "block-end": block_end}
