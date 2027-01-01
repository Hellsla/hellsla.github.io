"""Luonnokset Sovellan kuvista (tehtävät 1, 6 ja 7), KE1:n lukujen kuvatyylillä (scripts/figlib.py).
Aja: python3 figures.py  -> kirjoittaa *.svg tähän kansioon. Kaikki tuotteet ja arvot ovat keksittyjä."""
import importlib.util, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import Fig, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, SAND, SAND_LIGHT, ALUMINIUM, METAL_EDGE, IRON, HOT


def lesson(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "lessons" / "KE1" / name / "figures.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


k1, k6 = lesson("ke1-1"), lesson("ke1-6")


def t(f, x, y, text, anchor="middle", w=300, color=INK):
    f.tex(x, y, rf"\text{{{text}}}", anchor, color=color, w=w)


def etiketti():
    f = Fig("ke1s-etiketti", 800, "Keksityn Terassipesu Kirkas -pesuaineen etiketti: massa 2,5 kg, natriumhydroksidin massaprosentti 4,0 %, syövyttävyyden varoitusmerkki, huomiosana Vaara, vaaralauseke ja kaksi turvalauseketta.")
    f.rect(20, 14, 560, 772, WHITE, INK, 3, 14)
    t(f, 300, 52, "Terassipesu Kirkas", w=400)
    f.line(44, 80, 556, 80, RULE, 2)
    t(f, 300, 108, "sisältää natriumhydroksidia,", w=520)
    f.tex(300, 142, r"\text{massaprosentti } 4{,}0\,\%", "middle", w=420)
    f.tex(300, 176, r"\text{pakkauksen massa } 2{,}5\,\text{kg}", "middle", w=420)
    k1.ghs(f, "acid", 245, 200, 110)
    t(f, 300, 338, "VAARA", w=140)
    y = 378
    for block in (("Voimakkaasti ihoa syövyttävää", "ja silmiä vaurioittavaa."),
                  ("Käytä suojakäsineitä/suojavaatetusta/", "silmiensuojainta/kasvonsuojainta."),
                  ("JOS KEMIKAALIA JOUTUU SILMIIN:", "Huuhdo huolellisesti vedellä usean", "minuutin ajan. Poista piilolinssit, jos",
                   "sen voi tehdä helposti. Jatka", "huuhtomista. Ota välittömästi yhteys", "MYRKYTYSTIETOKESKUKSEEN/", "lääkäriin.")):
        for line in block:
            t(f, 300, y, line, w=540)
            y += 32
        f.line(44, y - 8, 556, y - 8, RULE, 2)
        y += 20
    return f.svg()


def piece(f, x, y, letter, shape):
    if shape == "round":
        f.circle(x, y, 22, SAND_LIGHT, INK, 2.5)
    elif shape == "square":
        f.rect(x - 20, y - 20, 40, 40, WHITE, INK, 2.5, 4)
    else:
        f.path(f"M{x},{y - 24} L{x + 24},{y + 18} L{x - 24},{y + 18} Z", WATER_LIGHT, INK, 2.5)
    t(f, x, y + (5 if shape == "tri" else 0), letter, w=30)


def staple(f, x, y):
    f.path(f"M{x - 12},{y + 10} V{y - 6} H{x + 12} V{y + 10}", stroke=IRON, w=5)


def erottelu():
    f = Fig("ke1s-muovit", 590, "Kulhossa on sekaisin rautaniittejä ja muovipaloja A, B ja C. Vieressä on magneetti sekä kaksi astiaa: vettä, tiheys 1,00 g/cm³, ja kylläistä suolaliuosta, tiheys 1,20 g/cm³.")
    # bowl with the mixture
    f.path("M30,40 H400 Q392,240 215,240 Q38,240 30,40 Z", GLASS, INK, 3)
    # a heap resting on the bottom: bottom row first, so the upper pieces overlap the lower ones
    for x, y, l, shape, turn in ((178, 214, "B", "square", -12), (222, 216, "A", "round", 0), (258, 207, "C", "tri", 14),
                                 (122, 190, "C", "tri", -34), (160, 180, "A", "round", 0), (210, 182, "B", "square", 24),
                                 (260, 178, "A", "round", 0), (306, 184, "B", "square", -28), (220, 145, "C", "tri", -18)):
        f.add(f'<g transform="rotate({turn} {x} {y})">'); piece(f, x, y, l, shape); f.add("</g>")
    for x, y, turn in ((140, 162, -30), (188, 152, 12), (258, 148, -14), (300, 154, 32)):
        f.add(f'<g transform="rotate({turn} {x} {y})">'); staple(f, x, y); f.add("</g>")
    t(f, 215, 272, "niitit ja muovit A, B, C", w=400)
    # horseshoe magnet
    f.path("M450,70 V150 Q450,205 500,205 Q550,205 550,150 V70 H520 V148 Q520,172 500,172 Q480,172 480,148 V70 Z", HOT, INK, 3)
    f.rect(450, 70, 30, 30, ALUMINIUM, INK, 2.5); f.rect(520, 70, 30, 30, ALUMINIUM, INK, 2.5)
    t(f, 500, 272, "magneetti", w=160)
    # two liquids, no pieces in them
    for x, name, rho in ((70, "vesi", r"1{,}00"), (370, "kylläinen suolaliuos", r"1{,}20")):
        k6.beaker(f, x, 310, 160, 170, level=120)
        t(f, x + 80, 515, name, w=280)
        f.tex(x + 80, 555, rho + r"\,\text{g/cm}^3", "middle", w=200)
    return f.svg()


def patruuna():
    f = Fig("ke1s-patruuna", 560, "Hiilihapotuslaitteen patruuna on vaa'alla, jonka näytössä lukee 1160 g. Patruunan kyljessä lukee tyhjän patruunan massa 735 g. Vieressä on 1,0 litran vesipullo.")
    # scale
    f.rect(60, 408, 300, 16, ALUMINIUM, METAL_EDGE, 2.5, 4)
    f.rect(80, 424, 260, 100, WHITE, INK, 3, 10)
    f.rect(140, 448, 140, 50, GLASS, INK, 2.5, 6)
    f.tex(210, 473, r"1160\,\text{g}", "middle", w=130)
    # cartridge
    f.rect(190, 40, 40, 34, METAL_EDGE, INK, 2.5, 4)
    f.rect(178, 72, 64, 30, ALUMINIUM, INK, 2.5, 6)
    f.path("M210,100 Q120,100 120,150 V396 Q120,408 132,408 H288 Q300,408 300,396 V150 Q300,100 210,100 Z", ALUMINIUM, INK, 3)
    f.rect(126, 196, 168, 150, WHITE, INK, 2, 6)
    t(f, 210, 222, "tyhjän", w=160)
    t(f, 210, 254, "patruunan", w=160)
    t(f, 210, 286, "massa", w=160)
    f.tex(210, 322, r"735\,\text{g}", "middle", w=140)
    # bottle
    k1.bottle(f, 420, 524, 120, 330, WATER_LIGHT, WATER)
    f.tex(480, 420, r"1{,}0\,\textsf{l}", "middle", w=90)
    return f.svg()


if __name__ == "__main__":
    for name, draw in (("1-etiketti", etiketti), ("6-muovit", erottelu), ("7-patruuna", patruuna)):
        (HERE / f"{name}.svg").write_text(draw() + "\n")
        print(name)
