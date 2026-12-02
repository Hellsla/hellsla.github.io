"""Model graphs of the fy9-koe Tehtävät (scripts/figlib.py); `python scripts/practice.py figures units/fy9-koe` writes
them into content/fi/units/fy9-koe/sovella/solutions.md. The data are those of tasks.json and answers.py."""
from figlib import Fig, Axes, INK, MUTED, COLD, n

L = [0.200, 0.400, 0.600, 0.800, 1.000, 1.200]                # m, wire length
R = [0.91, 1.38, 1.93, 2.39, 2.92, 3.38]                       # ohm


def _fit(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return k, my - k * mx


def wire():
    """fy9-koe-s2 b and c: R against L, the six points, the fitted line (not forced through the origin) and the two
    points of the line the slope is read from (L = 0,200 m and 1,000 m), with dashed guides to the axes."""
    k, b = _fit(L, R)
    f = Fig("fy9-koe-s2-graph", 430, "Kuvaaja: vastuslangan resistanssi R ohmeina langan pituuden L funktiona metreinä. "
            "Kuusi mittauspistettä pituuksilla 0,200–1,200 m nousee suoraan. Pisteisiin on sovitettu suora, joka leikkaa "
            "pystyakselin origon yläpuolella, noin arvossa 0,4 Ω. Suoralta on luettu kaksi pistettä katkoviivoin: "
            "(0,200 m; 0,91 Ω) ja (1,000 m; 2,90 Ω). Kulmakerroin on noin 2,49 Ω/m.")
    ax = Axes(f, (90, 380), (480, 60), x=(0, 1.2), y=(0, 4.0), xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
              yticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4], xlabel=r"L\ (\text{m})", ylabel=r"R\ (\Omega)",
              xfmt=lambda v: "0" if v == 0 else f"{v:.1f}".replace(".", "{,}"),
              yfmt=lambda v: "" if (v * 2) % 2 else str(int(v)))
    ax.line([(0, b), (1.2, b + k * 1.2)], COLD, 3)
    for x, y in ((0.200, 0.91), (1.000, 2.90)):
        ax.guide(x, y)
        f.circle(ax.X(x), ax.Y(y), 10, "none", INK, 1.5)
    for x, y in zip(L, R): ax.point(x, y)
    f.tex(ax.X(0.200) + 14, ax.Y(0.45), r"(0{,}200\,\text{m};\ 0{,}91\,\Omega)", "start", MUTED, size=20, bg=True)
    f.tex(ax.X(1.000) - 14, ax.Y(2.90) - 30, r"(1{,}000\,\text{m};\ 2{,}90\,\Omega)", "end", MUTED, size=20, bg=True)
    f.tex(ax.X(0.80), ax.Y(1.0), r"k \approx 2{,}49\,\tfrac{\Omega}{\text{m}}", "end", COLD, bg=True)
    return f.svg()


FIGURES = {"fy9-koe-s2-graph": wire}
REUSE = {"fy9-koe-s2-graph": "reveals: the model graph of task fy9-koe-s2 (its solution)"}
