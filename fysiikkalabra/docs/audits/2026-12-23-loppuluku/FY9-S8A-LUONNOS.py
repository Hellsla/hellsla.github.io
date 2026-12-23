"""Luonnos, ei käytössä millään sivulla: harjoituskokeen s8 a:n mallivastauksen voimakuvio.
Aja kansiossa fysiikkalabra: python3 docs/audits/2026-12-23-loppuluku/FY9-S8A-LUONNOS.py > kuva.svg
Hyväksynnän jälkeen funktio siirretään tiedostoon lessons/units/fy9-harjoituskoe/sovella/figures.py."""
import sys
sys.path.insert(0, "scripts")
from figlib import Fig, MUTED
from fbd import FBD

g, m = 9.81, 4 * 1.20e-3            # neljän pussin pino (b-kohta)
G = m * g                           # 0,0471 N
K = 0.0107                          # kg/m, d-kohdan kulmakerroin


def phase(f, cx, title, v, Fv, below):
    a = (G - Fv) / m
    cy, w, h = 118, 120, 56
    f.tex(cx, 26, title, "middle", MUTED, size=24)
    d = FBD(f, 2600, body=(cx, cy, w, h), m=m, a=(0, -a))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(26, -8))
    d.force("F_v", (0, Fv), (cx - 34, cy + h / 2), "drag", v_rel=(0, -1), tex=r"\overline{F}_\text{v}", lab=(-30, -8 if Fv < G else -50), push=True)
    d.draw()
    d.motion(r"\overline{v}", (0, -1), (cx + 88, cy - 28), 36 * v, lab=(20, -10))
    if a > 0.01: d.motion(r"\overline{a}", (0, -1), (cx - 88, cy - 28), 60, lab=(-20, -10))
    else: f.tex(cx - 104, cy, r"a = 0", "middle", MUTED)
    f.tex(cx, 306, below, "middle")


def filters_fbd():
    """s8 a: the falling stack of four filters soon after the release (1,00 m/s) and at its terminal speed (2,08 m/s)."""
    f = Fig("fy9-harjoituskoe-s8-fbd", 330, "Kaksi voimakuviota neljän suodatinpussin pinosta, joka putoaa alaspäin. Vasemmalla nopeus on "
            "vielä pieni: paino G osoittaa pinon keskipisteestä alas, ja ilmanvastus F v työntää pinoa alhaalta ylöspäin. Ilmanvastuksen "
            "nuoli on paljon lyhyempi kuin painon, joten kiihtyvyys a osoittaa alas. Oikealla nopeus on vakio: nopeusnuoli v on pidempi, "
            "ilmanvastuksen nuoli on yhtä pitkä kuin painon nuoli ja kiihtyvyys on nolla.")
    phase(f, 150, r"\text{nopeus kasvaa}", 1.00, K * 1.00 ** 2, r"F_\text{v} < G")
    phase(f, 450, r"\text{vakionopeus}", 2.08, G, r"F_\text{v} = G")
    return f.svg()


if __name__ == "__main__": print(filters_fbd())
