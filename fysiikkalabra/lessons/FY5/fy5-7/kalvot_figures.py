"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The motion is ink, velocity blue;
amplitude and period are ink dimension arrows, as in the page's figures (figures.py)."""
import math
import pathlib
import figlib
import re
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, IRON, METAL_EDGE, COLD, n
from fbd import VELOCITY

_spec = importlib.util.spec_from_file_location("fy57_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def ceiling(f, cx, y=20, half=55):
    f.rect(cx - half, y, 2 * half, 13, METAL_EDGE, INK, 2, 2)
    for k in range(int(2 * half // 16)):
        f.line(cx - half + 8 + 16 * k, y, cx - half + 16 * k, y - 10, INK, 1.5)


def hung(f, cx, y, top=33, ghost=False, wd=62, ht=44):
    if not ghost:
        page.spring(f, cx, top, y - ht / 2)
    page.weight(f, cx, y, ghost=ghost, wd=wd, ht=ht)


def title():
    f = Fig("kal57-title", 520, "Jousessa värähtelevä punnus ja sen poikkeama ajan funktiona: jaksonaika T kahden huipun "
            "välillä ja amplitudi A tasapainoasemasta huippuun.", size=30, width=640)
    cx, yeq, amp = 90, 290, 110
    ceiling(f, cx)
    f.line(20, yeq, 625, yeq, MUTED, 2, "9 7")
    hung(f, cx, yeq - amp)
    x0, per = 190, 220
    pts = [(x0 + u * per / 100, yeq - amp * math.cos(2 * math.pi * u / 100)) for u in range(0, 196)]
    f.line(cx + 36, yeq - amp, x0, yeq - amp, MUTED, 1.5, "5 5")
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), "none", INK, 4.5)
    f.tex(625, yeq + 24, "t", "end")

    def T():
        y = yeq - amp - 40
        for x in (x0, x0 + per):
            f.line(x, yeq - amp - 5, x, y - 14, MUTED, 1.5)
        page.darrow(f, x0, y, x0 + per, y, INK, 3.5, 16)
        f.tex(x0 + per / 2, y - 34, "T", "middle", INK, 46)

    def A():
        x = x0 + per
        page.darrow(f, x, yeq, x, yeq - amp + 4, INK, 3.5, 16)
        f.tex(x + 14, yeq - 26, "A", "start", INK, 46, bg=True)

    step(f, "T", T); step(f, "A", A)
    return f.svg()


def offset():
    f = Fig("kal57-off", 420, "Jousessa riippuva punnus on 2,5 senttimetriä tasapainoaseman alapuolella, ja positiivinen "
            "suunta x on ylöspäin.", size=30)
    cx, yeq, d = 250, 210, 100
    ceiling(f, cx)
    f.line(120, yeq, 450, yeq, MUTED, 2, "9 7")
    f.tex(458, yeq, r"x = 0", "start", INK, 30, 150)
    hung(f, cx, yeq, ghost=True)
    hung(f, cx, yeq + d)
    f.line(cx + 36, yeq + d, 400, yeq + d, MUTED, 1.5, "5 5")
    page.darrow(f, 385, yeq, 385, yeq + d, INK, 3, 14)
    f.tex(400, yeq + d / 2, r"2{,}5\,\text{cm}", "start", INK, 32, 160)
    f.arrow(105, 340, 105, 70, INK, 3.5, 16)
    f.tex(122, 80, "x", "start", INK, 36)
    return crop(f.svg(), 85, 0, 475, 345)


def extremes():
    f = Fig("kal57-ext", 440, "Jousessa värähtelevän punnuksen ylimmän ja alimman aseman välinen etäisyys on 12 senttimetriä. Tasapainoasema on merkitty katkoviivalla.", size=30)
    cx, yeq, amp = 130, 240, 120
    ceiling(f, cx)
    f.line(60, yeq, 450, yeq, MUTED, 2, "9 7")
    hung(f, cx, yeq - amp, ghost=True)
    hung(f, cx, yeq + amp, ghost=True)
    hung(f, cx, yeq)
    for y in (yeq - amp, yeq + amp):
        f.line(cx + 36, y, 330, y, MUTED, 1.5, "5 5")
    page.darrow(f, 310, yeq - amp, 310, yeq + amp, INK, 3, 14)
    f.tex(296, yeq - 26, r"12\,\text{cm}", "end", INK, 34, 110)

    def A():
        page.darrow(f, 370, yeq, 370, yeq - amp, VELOCITY, 4, 16)
        f.tex(386, yeq - amp / 2, r"A = 6{,}0\,\text{cm}", "start", VELOCITY, 34, 190)

    step(f, "vast", A)
    return crop(f.svg(), 50, 0, 540, 395)


def cycle():
    f = Fig("kal57-cyc", 430, "Yksi värähdys viitenä peräkkäisenä kuvana: punnus lähtee tasapainoasemasta ylöspäin, käy "
            "ylimmässä asemassa, ohittaa tasapainoaseman alaspäin, käy alimmassa asemassa ja ohittaa tasapainoaseman taas "
            "ylöspäin. Koko sarjan kesto on jaksonaika T.", size=28)
    yeq, amp = 190, 90
    xs = [70, 185, 300, 415, 530]
    f.line(20, yeq, 580, yeq, MUTED, 2, "9 7")
    ys = [yeq, yeq - amp, yeq, yeq + amp, yeq]
    vs = [-1, 0, 1, 0, -1]
    for k, (x, y, v) in enumerate(zip(xs, ys, vs)):
        ceiling(f, x, 16, 34)
        hung(f, x, y, 29, wd=48, ht=38)
        if v:
            f.arrow(x + 40, y - 40 * v, x + 40, y + 45 * v, VELOCITY, 6, 18)
        f.circle(x, 340, 17, INK)
        f.tex(x, 340, r"\text{%d}" % (k + 1), "middle", WHITE, 26)
    f.line(xs[0], 362, xs[0], 392, MUTED, 1.5); f.line(xs[-1], 362, xs[-1], 392, MUTED, 1.5)
    page.darrow(f, xs[0], 380, xs[-1], 380, INK, 3.5, 16)
    f.tex(300, 412, "T", "middle", INK, 40)
    return f.svg()


def ex_setup():
    f = Fig("kal57-ex", 440, "Jousessa värähtelevän punnuksen ääriasemat ovat 5,0 senttimetriä tasapainoaseman ylä- ja "
            "alapuolella. Ajanotto alkaa, kun punnus ohittaa tasapainoaseman ylöspäin.", size=30)
    cx, yeq, amp = 180, 230, 115
    ceiling(f, cx)
    f.line(60, yeq, 430, yeq, MUTED, 2, "9 7")
    hung(f, cx, yeq - amp, ghost=True)
    hung(f, cx, yeq + amp, ghost=True)
    hung(f, cx, yeq)
    f.arrow(cx - 55, yeq + 30, cx - 55, yeq - 60, VELOCITY, 7, 20)
    f.tex(cx - 68, yeq - 40, r"t = 0", "end", INK, 34, 110)
    for y in (yeq - amp, yeq + amp):
        f.line(cx + 36, y, 320, y, MUTED, 1.5, "5 5")
        page.darrow(f, 300, yeq, 300, y, INK, 3, 14)
        f.tex(316, (yeq + y) / 2, r"5{,}0\,\text{cm}", "start", INK, 34, 130)
    return crop(f.svg(), 30, 0, 430, 385)


def ex_graph():
    def marks(f, ax):
        step(f, "x", lambda: answer(f, ax))

    def answer(f, ax):
        x, y = ax.X(0.50), ax.Y(-5.0 * math.sqrt(2) / 2)
        f.line(x, ax.Y(0), x, y, COLD, 2.5, "6 5")
        f.line(ax.X(0), y, x, y, COLD, 2.5, "6 5")
        f.circle(x, y, 8, COLD, WHITE, 2)
        f.tex(ax.X(0.48), ax.Y(2.5), r"x \approx -3{,}5\,\text{cm}", "start", COLD, 26, 170, bg=True)
    return page.sine_graph("kal57-exg", "Kuvaaja: punnuksen poikkeama ajan funktiona, amplitudi 5,0 senttimetriä ja jaksonaika 0,80 sekuntia.", 5.0, 0.80,
                           1.0, 0.2, 0.2, 6.0, 1.0, 2.0, marks=marks, height=520)


def amplitude():
    f = Fig("kal57-amp", 420, "Jousessa värähtelevä punnus: tasapainoasema x = 0, ääriasemat katkoviivalla ja amplitudi A "
            "tasapainoasemasta kumpaankin ääriasemaan. Akseli x osoittaa ylöspäin.", size=34)
    cx, yeq, amp = 200, 225, 115
    ceiling(f, cx)
    f.line(90, yeq, 345, yeq, MUTED, 2, "9 7")
    f.tex(355, yeq, r"x = 0", "start", INK, 36, 160)
    hung(f, cx, yeq - amp, ghost=True)
    hung(f, cx, yeq + amp, ghost=True)
    hung(f, cx, yeq)
    for y in (yeq - amp, yeq + amp):
        f.line(cx + 36, y, 320, y, MUTED, 1.5, "5 5")
        page.darrow(f, 300, yeq, 300, y, INK, 3.5, 15)
        f.tex(318, (yeq + y) / 2, "A", "start", INK, 44)
    f.arrow(80, 360, 80, 80, INK, 3.5, 16)
    f.tex(96, 90, "x", "start", INK, 40)
    return crop(f.svg(), 55, 0, 465, 380)


def sovitus():
    pts = page.simulated(3.0, 1.20, 4.0, seed=53)

    def marks(f, ax):
        y = ax.Y(-4.4)
        step(f, "T", lambda: period(f, ax, y))
        step(f, "A", lambda: amp(f, ax))

    def period(f, ax, y):
        for t in (0, 3.6):
            f.line(ax.X(t), ax.Y(0), ax.X(t), y - 8, MUTED, 1.5)
        page.darrow(f, ax.X(0), y, ax.X(3.6), y)
        f.tex(ax.X(1.8), y - 4, r"3T = 3{,}6\,\text{s}", "middle", INK, 24, 230, bg=True)

    def amp(f, ax):
        xa = ax.X(3.9) + 20
        f.line(ax.X(3.3), ax.Y(3.0), xa + 8, ax.Y(3.0), MUTED, 1.5, "6 5")
        page.darrow(f, xa, ax.Y(0), xa, ax.Y(3.0))
        f.tex(xa + 10, ax.Y(1.5), "A", "start")
    return page.sine_graph("kal57-sov", "Kuvaaja: simuloidut mittauspisteet, punnuksen poikkeama ajan funktiona, ja niihin sovitettu sinikäyrä.", 3.0, 1.20, 4.0, 0.4, 1.2, 6.0, 1.0, 2.0,
                           points=pts, height=440, marks=marks)


def _opt(key, label, amp, period):
    f = Fig(f"kal57-{key}", 420, label, width=300, size=30)
    x0, x1, y0, k = 46, 272, 215, 20
    X = lambda t: x0 + t / 5 * (x1 - x0)
    for v in (-8, -4, 4, 8):
        f.line(x0, y0 - k * v, x1, y0 - k * v, RULE, 1.5)
        f.tex(x0 - 6, y0 - k * v, str(v), "end", INK, 24, 44)
    f.line(x0, y0 + 185, x0, y0 - 185, INK, 2.5)
    f.line(x0, y0, x1, y0, INK, 2.5)
    for a, T, col, w, dash in ((4, 0.8, MUTED, 2.5, "7 6"), (amp, period, COLD, 4, None)):
        d = "M" + " L".join(f"{n(X(i / 80))},{n(y0 - k * a * math.sin(2 * math.pi * i / 80 / T))}" for i in range(401))
        f.path(d, "none", col, w, f'stroke-dasharray="{dash}"' if dash else "")
    f.tex(x1 + 8, y0, "t", "start", INK, 30, 24)
    f.tex(x0 + 10, 16, r"x\,(\text{cm})", "start", INK, 24, 120)
    return f.svg()


def opt_high():
    return _opt("high", "Sininen käyrä: amplitudi 8 cm, jaksonaika 0,80 s; harmaa alkuperäinen.", 8, 0.8)


def opt_fast():
    return _opt("fast", "Sininen käyrä: amplitudi 4 cm, jaksonaika 0,40 s; harmaa alkuperäinen.", 4, 0.4)


def opt_slow():
    return _opt("slow", "Sininen käyrä: amplitudi 4 cm, jaksonaika 1,60 s; harmaa alkuperäinen.", 4, 1.6)


def opt_low():
    return _opt("low", "Sininen käyrä: amplitudi 2 cm, jaksonaika 0,80 s; harmaa alkuperäinen.", 2, 0.8)


def sovitus_poster():
    """The page's figure fy5-7/sovitus as a poster: its label does not tell the answer of the slides' question."""
    label = "Kuvaaja: simuloidut mittauspisteet ja niiden läpi piirretty sinikäyrä."
    label = figlib.TEXTS.get(label, label)
    return re.sub(r'aria-label="[^"]*"', lambda m: f'aria-label="{label}"', page.FIGURES["sovitus"](), count=1)


FIGURES = {"sovitus-poster": sovitus_poster, "title": title, "offset": offset, "extremes": extremes, "cycle": cycle, "ex-setup": ex_setup, "ex-graph": ex_graph,
           "amplitude": amplitude, "sovitus": sovitus, "opt-high": opt_high, "opt-fast": opt_fast, "opt-slow": opt_slow, "opt-low": opt_low}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["opt-high"] = _pad(FIGURES["opt-high"], t=7)
FIGURES["opt-fast"] = _pad(FIGURES["opt-fast"], t=7)
FIGURES["opt-slow"] = _pad(FIGURES["opt-slow"], t=7)
FIGURES["opt-low"] = _pad(FIGURES["opt-low"], t=7)
