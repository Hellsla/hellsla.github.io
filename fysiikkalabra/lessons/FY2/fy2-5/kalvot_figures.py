"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, COPPER, HOT, HEAT_LIGHT

def _split(fid, label, src, total, useful_name, useful, heat):
    """One energy stream splitting into a useful part and losses; the widths are not to scale."""
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 210, 290, 210, COPPER, shaft=90, head=130, headlen=50)
    f.tex(40, 118, rf"\text{{{src}}}", "start", INK, 34, 260)
    f.tex(40, 310, total, "start", INK, 34, 260)
    f.block_arrow(310, 185, 450, 80, HEAT_LIGHT, shaft=30, head=62, headlen=40)
    f.block_arrow(310, 235, 450, 340, HOT, shaft=56, head=100, headlen=44)
    f.tex(580, 40, rf"\text{{{useful_name}}}", "end", INK, 34, 320)
    f.tex(580, 130, useful, "end", INK, 34, 220)
    f.tex(580, 270, heat, "end", HOT, 34, 220)
    f.tex(580, 398, r"\text{häviöt}", "end", HOT, 34, 320)
    return f.svg()


def mass():
    return _mass("kal25-m", r"E = ?")


def mass_end():
    return _mass("kal25-m2", r"E = 90\,\text{MJ}")


def _mass(fid, result):
    f = Fig(fid, 420, "Kaavakuva: takassa poltetaan 6,0 kg ilmakuivaa polttopuuta, jonka lämpöarvo on 15 MJ/kg.", size=34)
    for x, y in ((90, 260), (170, 260), (250, 260), (130, 192), (210, 192)):
        f.circle(x, y, 38, COPPER, INK, 3)
        f.circle(x, y, 24, "#e8c890", INK, 2)
        f.circle(x, y, 10, "none", INK, 1.5)
    f.tex(400, 130, r"m = 6{,}0\,\text{kg}", "start", INK, 34, 200)
    f.tex(400, 210, r"H = 15\,\tfrac{\text{MJ}}{\text{kg}}", "start", INK, 34, 200)
    f.tex(360, 310, result, "start", HOT, 38, 240)
    return f.svg()


def chocolate():
    f = Fig("kal25-c", 420, "Kaavakuva: 150 g maitosuklaata, energiasisältö 22 MJ/kg; kuinka suuri puun massa vastaa sitä.", size=34)
    f.rect(60, 120, 250, 150, COPPER, INK, 4, 10)
    for k in range(1, 4): f.line(60 + 62 * k, 120, 60 + 62 * k, 270, INK, 2)
    f.line(60, 195, 310, 195, INK, 2)
    f.tex(400, 140, r"m = 150\,\text{g}", "start", INK, 34, 200)
    f.tex(400, 220, r"e = 22\,\tfrac{\text{MJ}}{\text{kg}}", "start", INK, 34, 200)
    return f.svg()


def label():
    f = Fig("kal25-l", 360, "Ravintoarvomerkintä: 2200 kJ sadassa grammassa on 22 MJ/kg.", size=34)
    f.rect(100, 20, 400, 150, "#fffdf8", INK, 4, 12)
    f.tex(300, 75, r"2200\,\text{kJ}", "middle", INK, 40, 380)
    f.tex(300, 135, r"100\,\text{g kohti}", "middle", INK, 36, 380)
    f.block_arrow(300, 190, 300, 250, HEAT_LIGHT, shaft=28, head=60, headlen=28)
    f.tex(300, 315, r"e = 22\,\tfrac{\text{MJ}}{\text{kg}}", "middle", HOT, 44, 340)
    return f.svg()


FIGURES = {"label": label, "mass-end": mass_end, "mass": mass, "chocolate": chocolate}
