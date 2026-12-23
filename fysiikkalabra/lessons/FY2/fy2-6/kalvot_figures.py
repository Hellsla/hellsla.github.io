"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER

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
    return _turbine("kal26-t2", r"P_\text{ka} = 1{,}6\,\text{MW}")


def _turbine(fid, result):
    f = Fig(fid, 420, "Kaavakuva: tuulivoimalan nimellisteho on 5,0 MW ja vuosituotanto 14 GWh.", size=34)
    f.path("M135,400 L148,160 L160,160 L173,400 Z", "#ffffff", INK, 3)
    for x2, y2 in ((154, 40), (50, 220), (258, 220)):
        f.line(154, 160, x2, y2, INK, 12)
    f.circle(154, 160, 16, COPPER, INK, 3)
    f.line(60, 400, 250, 400, INK, 3)
    f.tex(300, 110, r"P_\text{nim} = 5{,}0\,\text{MW}", "start", INK, 34, 300)
    f.tex(300, 190, r"E = 14\,\text{GWh}", "start", INK, 34, 300)
    f.tex(300, 270, r"t = 8760\,\text{h}", "start", INK, 34, 300)
    f.tex(300, 360, result, "start", HOT, 38, 300)
    return f.svg()


def solar():
    return _solar("kal26-s", r"P_\text{ka} = ?")


def solar_end():
    return _solar("kal26-s2", r"P_\text{ka} = 0{,}22\,\text{MW}")


def _solar(fid, result):
    f = Fig(fid, 420, "Kaavakuva: aurinkopuiston nimellisteho on 2,0 MW ja vuosituotanto 1,9 GWh.", size=34)
    f.circle(70, 80, 42, HEAT_LIGHT, HOT, 3)
    for x, y in ((40, 230), (140, 230), (90, 330)):
        f.path(f"M{x},{y} h90 l-22,70 h-90 Z", "#2f74b5", INK, 3)
    f.tex(300, 110, r"P_\text{nim} = 2{,}0\,\text{MW}", "start", INK, 34, 300)
    f.tex(300, 190, r"E = 1{,}9\,\text{GWh}", "start", INK, 34, 300)
    f.tex(300, 270, r"t = 8760\,\text{h}", "start", INK, 34, 300)
    f.tex(300, 360, result, "start", HOT, 38, 300)
    return f.svg()


FIGURES = {"week": week, "turbine": turbine, "turbine-end": turbine_end, "solar": solar, "solar-end": solar_end}
