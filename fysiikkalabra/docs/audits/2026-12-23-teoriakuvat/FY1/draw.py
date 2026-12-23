"""Draft theory figures of FY1 (not on any page yet). `python draw.py` writes the SVGs beside this file."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, GOOD, fi, n


def km2():
    f = Fig("d1-km2", 600, "Kaavakuva: neliö, jonka sivu on 1 km eli 1000 m, on jaettu ruutuihin, joiden sivu on 1 m. "
            "Yhdessä rivissä on 1000 ruutua ja rivejä on 1000, joten ruutuja on 1000 · 1000 = 1 000 000 = 10^6 eli "
            "1 km² = 10^6 m². Kuva ei ole mittakaavassa: ruutuja näytetään vain muutama.")
    x0, y0, s = 120, 80, 400
    xs = [x0, x0 + 56, x0 + 112, x0 + 168, x0 + s - 56, x0 + s]
    ys = [y0, y0 + 56, y0 + 112, y0 + 168, y0 + s - 56, y0 + s]
    f.rect(x0, y0, s, s, "#eef5f9")
    f.rect(x0, y0, s, 56, COLD_LIGHT)                       # one row
    f.rect(x0, y0, 56, 56, HEAT_LIGHT)                      # one square metre
    for x in xs[1:-1]: f.line(x, y0, x, y0 + s, MUTED, 1.5)
    for y in ys[1:-1]: f.line(x0, y, x0 + s, y, MUTED, 1.5)
    f.rect(x0, y0, s, s, "none", INK, 3)
    for x, y in ((x0 + 256, y0 + 28), (x0 + 256, y0 + 140)): f.tex(x, y, r"\cdots", "middle")
    for x in (x0 + 28, x0 + 140): f.tex(x, y0 + 256, r"\vdots", "middle")
    f.tex(x0 + 256, y0 + 256, r"\ddots", "middle")
    f.tex(x0 + 28, y0 + 28, r"1\,\text{m}^2", "middle", size=22)
    # sides
    f.arrow(x0 + 160, 50, x0 + 1, 50, INK, 2, 13); f.arrow(x0 + 240, 50, x0 + s - 1, 50, INK, 2, 13)
    f.tex(x0 + 200, 50, r"1000\,\text{m}", "middle")
    f.arrow(80, 232, 80, y0 + 1, INK, 2, 13); f.arrow(80, 328, 80, y0 + s - 1, INK, 2, 13)
    f.tex(80, 280, r"1000\,\text{m}", "middle")
    f.tex(x0 + s / 2, 510, r"1000\ \text{ruutua rivissä},\ 1000\ \text{riviä}", "middle")
    f.tex(x0 + s / 2, 558, r"1000 \cdot 1000 = 10^{6}\ \text{ruutua}", "middle", size=30)
    return f.svg()


def magnitude():
    f = Fig("d1-magnitude", 372, "Kymmenpotenssien väli 10^3–10^4 suurennettuna kymmenpotenssiakselilla, jossa akselin "
            "puoliväli on luvun 3,2 · 10^3 kohdalla (noin 3 · 10^3). Puolivälin vasemmalla puolella olevien lukujen "
            "suuruusluokka on 10^3 ja oikealla puolella olevien 10^4. Esimerkiksi 8,8 · 10^3 on oikealla puolella, "
            "joten sen suuruusluokka on 10^4. Akseli on mittakaavassa: kertoimet 2, 3, …, 9 eivät ole tasavälein.")
    x0, x1, y = 40, 560, 200
    X = lambda m: x0 + (x1 - x0) * math.log10(m)          # m is the coefficient 1…10
    mid = X(math.sqrt(10))
    f.rect(x0, y - 36, mid - x0, 36, COLD_LIGHT); f.rect(mid, y - 36, x1 - mid, 36, HEAT_LIGHT)
    f.line(x0 - 10, y, x1 + 10, y, INK, 3)
    for m in range(1, 11):
        f.line(X(m), y - 8 if 1 < m < 10 else y - 14, X(m), y + 8 if 1 < m < 10 else y + 14, INK, 2 if 1 < m < 10 else 3)
    for m in (2, 3, 4, 5, 7):
        f.tex(X(m), y + 28, str(m), "middle", MUTED, size=22)
    f.tex(x0, y + 46, r"10^{3}", "middle", size=30); f.tex(x1, y + 46, r"10^{4}", "middle", size=30)
    f.line(mid, 96, mid, y + 14, INK, 2.5, "7 5"); f.line(mid, y + 44, mid, y + 68, INK, 2.5, "7 5")
    f.tex(mid, y + 90, r"\text{akselin puoliväli}", "middle")
    f.tex(mid, y + 122, r"3{,}2 \cdot 10^{3} \approx 3 \cdot 10^{3}", "middle")
    f.tex((x0 + mid) / 2, 140, r"\text{lähin: } 10^{3}", "middle", COLD)
    f.tex((mid + x1) / 2 - 20, 140, r"\text{lähin: } 10^{4}", "middle", HEAT)
    px = X(8.8)
    f.circle(px, y, 8, INK, WHITE, 2)
    f.line(px, y - 10, px, 62, MUTED, 1.5)
    f.tex(px + 20, 42, r"8{,}8 \cdot 10^{3}", "end")
    f.arrow(px + 6, y - 16, x1 - 4, y - 16, INK, 3, 14)
    f.tex(x0 + 260, 355, r"8{,}8 \cdot 10^{3} \rightarrow \text{suuruusluokka } 10^{4}", "middle", size=28)
    return f.svg()


DATA = [(1, 0.75), (2, 1.40), (3, 1.80), (4, 2.30), (5, 2.60), (6, 3.50)]          # fy1-4-L3-05
STEEP, FLAT = [(1, 0.55), (6, 3.45)], [(1, 0.95), (6, 3.05)]
mx = sum(t for t, _ in DATA) / 6; my = sum(s for _, s in DATA) / 6
K = sum((t - mx) * (s - my) for t, s in DATA) / sum((t - mx) ** 2 for t, _ in DATA); B = my - K * mx


def three_lines():
    f = Fig("d1-lines", 520, "Kuvaaja mittakaavassa: kärryn matka s ajan t funktiona. Kuusi mittauspistettä, pisteiden "
            "keskeltä kulkeva sovitettu suora (kulmakerroin noin 0,51 m/s), jyrkempi suora pisteiden (1,0 s; 0,55 m) "
            "ja (6,0 s; 3,45 m) kautta (0,58 m/s) ja loivempi suora pisteiden (1,0 s; 0,95 m) ja (6,0 s; 3,05 m) kautta "
            "(0,42 m/s). Jyrkemmän ja loivemman suoran molemmin puolin on mittauspisteitä.")
    ax = Axes(f, (80, 360), (480, 50), x=(0, 7), y=(0, 4), xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4],
              xlabel=r"t\ (\text{s})", ylabel=r"s\ (\text{m})")
    ax.line(STEEP, HEAT, 3, "12 6")
    ax.line(FLAT, COLD, 3, "3 6")
    ax.line([(1, K + B), (6, 6 * K + B)], INK, 3)
    for t, s in DATA: ax.point(t, s, INK, 7)
    for i, (col, dash, label) in enumerate(((HEAT, "12 6", r"\text{jyrkempi: } 0{,}58\,\text{m/s}"),
                                             (INK, None, r"\text{keskeltä: noin } 0{,}51\,\text{m/s}"),
                                             (COLD, "3 6", r"\text{loivempi: } 0{,}42\,\text{m/s}"))):
        y = 425 + i * 36
        f.line(80, y, 140, y, col, 3, dash)
        f.tex(156, y, label, "start", col)
    return f.svg()


META = {
 "km2": (km2, "1 km² ruudukkona", "fy1-2 Kaava: Yksikkömuunnokset, neliökilometrin kappaleen jälkeen (`lesson.md:160`).",
         "Kun sivu on $1000$ kertaa pidempi, pinta-ala on $1000 \\cdot 1000$ kertaa suurempi."),
 "magnitude": (magnitude, "Suuruusluokan raja akselilla", "fy1-1, kohta ”Suuruusluokka kertoo karkean koon”, säännön ja Everest-esimerkin jälkeen (`lesson.md:67`).",
         "NYT: (ei perustelua rajalle) → UUSI: ”Raja on noin 3, koska kymmenpotenssiakselilla 3,2 on lukujen 1 ja 10 puolivälissä.”"),
 "three-lines": (three_lines, "fy1-4 L3-05: kolme suoraa", "fy1-4, tehtävän L3-05 ratkaisu, Kuvaajan lukeminen -kohdan jälkeen (`exercises/solutions.md`). Näkyy vain ratkaisussa.",
         "NYT: (ei mallikuvaa) → UUSI: ”Kuvassa ovat mittauspisteet ja kolme suoraa, joihin voit verrata omaa piirrostasi.”"),
}
if __name__ == "__main__":
    here = pathlib.Path(__file__).parent
    for name, (fn, *_) in META.items(): (here / f"{name}.svg").write_text(fn() + "\n")
    print("K", round(K, 3), "B", round(B, 3), "sqrt10", round(10 ** .5, 3))
