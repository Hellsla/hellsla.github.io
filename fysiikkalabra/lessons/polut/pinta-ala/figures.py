"""The figure of the theme path "Mitä pinta-ala kertoo?" (work queue 88.6, kertaus/polut.json): the flow rate of the water
tank of the transfer question. Its label is the text equivalent, translated in content/<lang>/polut/pinta-ala/figures.json."""
from figlib import Fig, Axes, COLD, INK, MUTED


def tank():
    f = Fig("polku-tank", 310, "Kuvaaja: tilavuusvirta on välillä 0–5 min 12 litraa minuutissa ja välillä 5–15 min −4 litraa minuutissa.")
    ax = Axes(f, (92, 260), (470, 56), x=(0, 15), y=(-4, 16), xticks=[5, 10, 15], yticks=[-4, 4, 8, 12, 16], x_at=0,
              xlabel=r"t\ (\text{min})", ylabel=r"q_V\ (\text{l/min})", ticks_below=True)
    ax.line([(0, 12), (5, 12)], COLD, 4)
    ax.line([(5, -4), (15, -4)], COLD, 4)
    ax.line([(5, 12), (5, -4)], MUTED, 2, dash="6 6")
    f.tex(ax.X(0) - 12, ax.Y(0), "0", "end")   # the y axis starts below zero, so Axes labels no origin
    return f.svg()


FIGURES = {"tank": tank}
