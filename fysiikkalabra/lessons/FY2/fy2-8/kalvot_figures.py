"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER

DARK, LIGHT = "#495057", "#ffc078"


def _bars(fid, label, rows, top, result=None):
    f = Fig(fid, 420, label, size=34)
    for i, (name, value, color, text) in enumerate(rows):
        y = 60 + 130 * i
        f.tex(40, y, rf"\text{{{name}}}", "start", INK, 34, 320)
        f.rect(40, y + 30, 400 * value / top, 52, color, INK, 2)
        f.tex(52 + 400 * value / top, y + 68, text, "start", INK, 34, 180)
    if result:
        f.tex(300, 370, result, "middle", HOT, 38, 560)
    return f.svg()


def family():
    return _bars("kal28-f", "Kaavakuva: perheen 4800 kWh sähköä maakaasulla, päästökerroin 490 g/kWh.",
                 [("maakaasu", 490, DARK, r"490\,\tfrac{\text{g}}{\text{kWh}}")], 490, r"E = 4800\,\text{kWh}, \ m = ?")


def family_end():
    return _bars("kal28-f2", "Pylväskaavio: maakaasulla 2,4 t ja tuulivoimalla 58 kg samasta sähköstä.",
                 [("maakaasu", 2352, DARK, r"2{,}4\,\text{t}"), ("tuulivoima", 58, LIGHT, r"58\,\text{kg}")], 2352)


def hall():
    return _bars("kal28-h", "Pylväskaavio: biomassan päästökerroin 230 g/kWh ja vesivoiman 24 g/kWh samassa mittakaavassa.",
                 [("biomassa", 230, DARK, r"230\,\tfrac{\text{g}}{\text{kWh}}"), ("vesivoima", 24, LIGHT, r"24\,\tfrac{\text{g}}{\text{kWh}}")], 230, r"E = 25\,\text{MWh}")


def hall_end():
    return _bars("kal28-h2", "Pylväskaavio: 25 MWh sähköä biomassalla 5,8 t ja vesivoimalla 0,60 t.",
                 [("biomassa", 5.75, DARK, r"5{,}8\,\text{t}"), ("vesivoima", 0.6, LIGHT, r"0{,}60\,\text{t}")], 5.75, r"\text{erotus } 5{,}2\,\text{t}")


FIGURES = {"family": family, "family-end": family_end, "hall": hall, "hall-end": hall_end}
