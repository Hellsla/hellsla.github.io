"""Figures of the KE1 Esimerkkikoe (scripts/figlib.py): the model graphs of tasks 2 b, d and 6 a, b, written into solutions.md
by `python scripts/practice.py figures KE1/koe`. Every value is invented."""
from figlib import Fig, Axes, INK

V2 = [10.0, 20.0, 30.0, 40.0, 50.0]
M2 = [0.35, 0.69, 1.06, 1.39, 1.96]
K2 = sum(v * m for v, m in zip(V2[:4], M2[:4])) / sum(v * v for v in V2[:4])
C6 = [0.100, 0.200, 0.300, 0.400, 0.500]
M6 = [50.57, 51.19, 51.90, 52.53, 53.21]
DRINK = 52.17


def dec(d): return lambda v: f"{v:.{d}f}".replace(".", "{,}")


def suolat():
    f = Fig("ke1-koe-suola", 440, "Kuvaaja: jäljelle jääneen aineen massa m grammoina näytteen tilavuuden V funktiona millilitroina. Origosta "
            "lähtevä suora kulkee neljän ensimmäisen mittauspisteen kautta. Viides piste kohdassa 50 ml on suoran yläpuolella. "
            "Suoralta on luettu kohta 40,0 ml ja 1,40 g.")
    ax = Axes(f, (90, 380), (470, 60), x=(0, 55), y=(0, 2.2), xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.5, 1.0, 1.5, 2.0],
              xlabel=r"V\ (\textsf{ml})", ylabel=r"m\ (\text{g})", yfmt=dec(1))
    ax.line([(0, 0), (54, K2 * 54)], INK, 3)
    ax.guide(40, 1.40)
    for v, m in zip(V2, M2): ax.point(v, m)
    return f.svg()


def sokeri():
    f = Fig("ke1-koe-sokeri", 440, "Kuvaaja: 50,0 millilitran massa grammoina sakkaroosin konsentraation funktiona moolia litrassa. Viisi "
            "mittauspistettä on lähellä nousevaa suoraa. Suoralta on luettu, että massaa 52,17 g vastaa konsentraatio noin 0,34 mol/l.")
    ax = Axes(f, (100, 380), (470, 60), x=(0, 0.55), y=(49.5, 53.5), xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[49.5, 50.5, 51.5, 52.5, 53.5],
              xlabel=r"c\ (\text{mol/}\textsf{l})", ylabel=r"m\ (\text{g})", xfmt=dec(1), yfmt=dec(1), origin_label=False)
    n = len(C6); xm = sum(C6) / n; ym = sum(M6) / n
    k = sum((x - xm) * (y - ym) for x, y in zip(C6, M6)) / sum((x - xm) ** 2 for x in C6); b = ym - k * xm
    ax.line([(0, b), (0.54, b + k * 0.54)], INK, 3)
    ax.guide((DRINK - b) / k, DRINK)
    f.tex(ax.x0 - 12, ax.y0, "49{,}5", "end"); f.tex(ax.x0, ax.y0 + 24, "0", "middle")
    for x, y in zip(C6, M6): ax.point(x, y)
    return f.svg()


FIGURES = {"ke1-k2-graph": suolat, "ke1-k6-graph": sokeri}
