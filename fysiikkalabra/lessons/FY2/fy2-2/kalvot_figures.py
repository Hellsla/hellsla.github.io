"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, COPPER, HOT, HEAT_LIGHT

def _split(fid, label, src, total, useful_name, useful, heat, part):
    """One energy stream splitting into a useful part and heat: the widths are not to scale."""
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 210, 290, 210, COPPER, shaft=90, head=130, headlen=50)
    f.tex(40, 118, rf"\text{{{src}}}", "start", INK, 34, 260)
    f.tex(40, 310, total, "start", INK, 36, 260)
    f.block_arrow(310, 185, 450, 80, HEAT_LIGHT, shaft=max(90 * part, 8), head=max(90 * part, 8) + 34, headlen=36)
    f.block_arrow(310, 235, 450, 340, HOT, shaft=max(90 * (1 - part), 8), head=max(90 * (1 - part), 8) + 34, headlen=36)
    f.tex(580, 40, rf"\text{{{useful_name}}}", "end", INK, 34, 320)
    f.tex(580, 130, useful, "end", INK, 36, 200)
    f.tex(580, 270, heat, "end", HOT, 36, 200)
    f.tex(580, 398, r"\text{lämpöenergia}", "end", HOT, 34, 320)
    return f.svg()


def banana():
    return _split("kal22-b", "Kaavakuva: banaanin kemiallinen energia 0,45 MJ jakautuu liikkeeksi 110 kJ ja lämpöenergiaksi.",
                  "banaani", r"0{,}45\,\text{MJ}", "liike", r"110\,\text{kJ}", r"?", 0.244)


def banana_end():
    return _split("kal22-b2", "Kaavakuva: banaanin kemiallinen energia 450 kJ jakautuu liikkeeksi 110 kJ ja lämpöenergiaksi 340 kJ.",
                  "banaani", r"450\,\text{kJ}", "liike", r"110\,\text{kJ}", r"340\,\text{kJ}", 0.244)


def stove():
    return _split("kal22-s", "Kaavakuva: kaasupullon energia 11,0 MJ jakautuu veteen siirtyvään energiaan 4,4 MJ ja lämpöenergiaan ympäristöön.",
                  "kaasupullo", r"11{,}0\,\text{MJ}", "veteen", r"4{,}4\,\text{MJ}", r"?", 0.400)


def stove_end():
    return _split("kal22-s2", "Kaavakuva: kaasupullon energia 11,0 MJ jakautuu veteen 4,4 MJ ja ympäristöön 6,6 MJ.",
                  "kaasupullo", r"11{,}0\,\text{MJ}", "veteen", r"4{,}4\,\text{MJ}", r"6{,}6\,\text{MJ}", 0.400)


FIGURES = {"banana": banana, "banana-end": banana_end, "stove": stove, "stove-end": stove_end}
