"""LUONNOS (ei sivuilla, ei hyväksytty): fy4-13 `esimerkki`, kaikki voimat samassa suuremmassa asteikossa.

    python3 luonnos-fy4-13-esimerkki.py <KOPIO fysiikkalabra-kansiosta>

Lisää luonnoksen kopion lessons/FY4/fy4-13/figures.py:n loppuun (korvaa FIGURES["esimerkki"]). Aja sen jälkeen
kopiossa scripts/figures.py fy4-13 ja scripts/build.py fy4-13. Vain kopioon: lukujen tiedostoja ei muuteta.

m1 = 1,5 kg, m2 = 0,60 kg, g = 9,81 m/s²: a = m2 g/(m1+m2) = 2,803 m/s², T1 = T2 = m1 a = 4,204 N,
G2 = 5,886 N, G1 = N = 14,715 N. Asteikko 12 yksikköä/N: T 50,4, G2 70,6, G1 ja N 176,6 yksikköä."""
import pathlib, sys

DRAFT = '''

def _esimerkki_luonnos():
    m1, m2, S = 1.5, 0.60, 12.0
    a = m2 * g / (m1 + m2); T = m1 * a
    label = esimerkki().split('aria-label="', 1)[1].split('"', 1)[0]      # vaihtoteksti ennallaan
    f = Fig("fy413-esimerkki", 610, label)
    f.tex(150, 22, r"\\text{tilannekuva}", "middle", MUTED)
    oy = 50                                                              # tilannekuva kärryn voimakuvion korkeudelle
    table_scene(f, 0, 6 + oy)
    FBD(f, 1).motion(r"\\overline{v}", (1, 0), (82, 124 + oy), 60)
    FBD(f, 1).motion(r"\\overline{a}", (1, 0), (82, 84 + oy), 40)
    f.tex(52, 150 + oy, r"m_1", "middle"); f.tex(214, 240 + oy, r"m_2", "middle")
    f.line(300, 12, 300, 600, RULE, 1.5, "6 6")
    f.line(310, 408, 590, 408, RULE, 1.5, "6 6")
    f.tex(312, 22, r"\\text{voimakuvio: kärry}", "start", MUTED)
    f.tex(312, 430, r"\\text{voimakuvio: punnus}", "start", MUTED)
    cx, cy = 440, 206
    d = FBD(f, S, body=(cx, cy, 80, 40), m=m1, a=(a, 0))
    d.force("G_1", (0, -m1 * g), (cx, cy), "gravity", lab=(22, -4))
    d.force("N", (0, m1 * g), (cx - 22, cy + 20), "normal", surface=0, lab=(-22, 2))
    d.force("T_1", (T, 0), (cx + 40, cy - 6), "tension", rope=(1, 0), lab=(22, 2))
    d.draw()
    cx, cy = 440, 516
    d = FBD(f, S, body=(cx, cy, 40, 20), m=m2, a=(0, -a))
    d.force("G_2", (0, -m2 * g), (cx, cy), "gravity", lab=(22, 2))
    d.force("T_2", (0, T), (cx, cy - 10), "tension", rope=(0, 1), lab=(22, 2))
    d.draw()
    return f.svg()


FIGURES["esimerkki"] = _esimerkki_luonnos
'''
p = pathlib.Path(sys.argv[1]).resolve() / "lessons/FY4/fy4-13/figures.py"
p.write_text(p.read_text(encoding="utf-8") + DRAFT, encoding="utf-8")
