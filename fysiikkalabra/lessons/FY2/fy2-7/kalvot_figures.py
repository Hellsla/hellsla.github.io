"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import importlib.util
import math
import pathlib
from figlib import Fig, INK, MUTED, HOT, HEAT_LIGHT, COPPER, COLD

GREEN = "#2b8a3e"


def _flows(fid, label, sent, kept, lost, part, keys=(None, None, None)):
    """keys: the step with which the sent, delivered and lost values appear."""
    def value(key, *args):
        if key: f.add(f'<g class="f" data-f="{key}">')
        f.tex(*args)
        if key: f.add("</g>")
    f = Fig(fid, 420, label, size=34)
    f.block_arrow(40, 200, 270, 200, COPPER, shaft=100, head=140, headlen=50)
    up = 100 * part  # widths to scale: sent 100, delivered and lost in proportion
    f.block_arrow(290, 150 + up / 2, 560, 150 + up / 2, GREEN, shaft=up, head=up + 30, headlen=56)
    f.block_arrow(290, 262, 420, 340, HOT, shaft=100 - up, head=100 - up + 30, headlen=34)
    f.tex(40, 90, r"\text{lähtevä}", "start", INK, 34, 230)
    value(keys[0], 40, 320, sent, "start", INK, 36, 230)
    f.tex(560, 60, r"\text{perille}", "end", GREEN, 34, 260)
    value(keys[1], 560, 100, kept, "end", GREEN, 36, 260)
    f.tex(590, 360, r"\text{häviö}", "end", HOT, 34, 160)
    value(keys[2], 590, 405, lost, "end", HOT, 36, 160)
    return f.svg()


def heat():
    return _flows("kal27-h", "Energiavirta: kaukolämpöverkkoon lähtee 245 MWh, häviö 9,0 %.",
                  r"245\,\text{MWh}", r"?", r"?", 0.91)


def heat_end():
    return _flows("kal27-h2", "Energiavirta: 245 MWh lähtee, 223 MWh tulee perille, 22 MWh häviää.",
                  r"245\,\text{MWh}", r"223\,\text{MWh}", r"22\,\text{MWh}", 0.91, (None, "a", "b"))


def block():
    return _flows("kal27-b", "Energiavirta: asiakkaille tarvitaan 410 MWh, häviö 12,0 %.",
                  r"?", r"410\,\text{MWh}", r"12{,}0\,\%", 0.88)


def block_end():
    return _flows("kal27-b2", "Energiavirta: 466 MWh lähtee, 410 MWh tulee perille, 55,9 MWh häviää.",
                  r"466\,\text{MWh}", r"410\,\text{MWh}", r"55{,}9\,\text{MWh}", 0.88, ("a", None, "b"))


def _vbars(fid, label, rows, top):
    f = Fig(fid, 600, label, size=42)
    base = 480
    for i, (name, val, text, color) in enumerate(rows):
        x = 90 + i * 260
        h = 360 * val / top
        f.rect(x, base - h, 160, h, color, INK, 3)
        f.tex(x + 80, base - h - 35, text, "middle", INK, 42, 250)
        f.tex(x + 80, base + 55, rf"\text{{{name}}}", "middle", INK, 40, 260)
    f.line(40, base, 560, base, INK, 4)
    return f.svg()


def _hbars(fid, label, rows, top, width=600):
    f = Fig(fid, 640, label, size=36, width=width)
    step = 600 / len(rows)
    for i, (name, val, text) in enumerate(rows):
        y = 25 + step * i
        w = max(330 * val / top, 4)
        f.tex(20, y + 14, rf"\text{{{name}}}", "start", INK, 36, 460)
        f.rect(20, y + 40, w, 40, HEAT_LIGHT, INK, 2.5)
        f.tex(36 + w, y + 60, text, "start", INK, 36, 200)
    return f.svg()


def _smoke(f, x, y, s=1.0, color="#adb5bd"):
    for dx, dy, r in ((0, 0, 34), (38, -28, 44), (90, -40, 52), (140, -20, 40)):
        f.circle(x + dx * s, y + dy * s, r * s, color, None, 0)


def _windmill(f, x, y, s=1.0):
    f.line(x, y, x, y + 190 * s, INK, 10 * s)
    for a in (-90, 30, 150):
        f.line(x, y, x + 100 * s * math.cos(math.radians(a)), y + 100 * s * math.sin(math.radians(a)), INK, 12 * s, cap="round")
    f.circle(x, y, 14 * s, HEAT_LIGHT, INK, 3)


def _pylon(f, x, y=120):
    f.path(f"M{x - 60},500 L{x - 15},{y} H{x + 15} L{x + 60},500 M{x - 46},380 L{x + 35},260 M{x + 46},380 L{x - 35},260 M{x - 30},{y + 120} H{x + 30}", "none", INK, 6)
    f.line(x - 70, y + 40, x + 70, y + 40, INK, 7)


def pylons():
    f = Fig("kal27-pylons", 600, "Kaavakuva: voimajohto kahden pylvään välillä; osa energiasta lämmittää johtimia.", size=44)
    _pylon(f, 90); _pylon(f, 510)
    f.path("M90,160 Q300,250 510,160", "none", COPPER, 7)
    for x in (250, 300, 350): f.path(f"M{x},190 q-18,-26 0,-52 q18,-26 0,-52", "none", HOT, 7)
    f.line(20, 500, 580, 500, INK, 5)
    f.tex(300, 565, r"\text{häviö: ?}", "middle", INK, 46, 300)
    return f.svg()


def voltages():
    return _hbars("kal27-volt", "Vaakapylväät: 10 MW:n siirron häviö 20 kV:lla 8,0 %, 110 kV:lla 0,26 % ja 400 kV:lla 0,020 %.",
                  ((r"20 kV: häviö 0,80 MW", 8.0, r"8{,}0\,\%"), (r"110 kV: häviö 0,026 MW", 0.26, r"0{,}26\,\%"), (r"400 kV: häviö 0,0020 MW", 0.020, r"0{,}020\,\%")), 8.0)


def heatnet():
    return _vbars("kal27-heatnet", "Pylväät: kaukolämpöverkkoon hankittiin 36,0 TWh ja asiakkaat käyttivät 32,7 TWh.",
                  (("verkkoon", 36.0, r"36{,}0\,\text{TWh}", COPPER), ("asiakkaille", 32.7, r"32{,}7\,\text{TWh}", HEAT_LIGHT)), 36.0)


def leaks():
    f = Fig("kal27-leaks", 600, "Kaavakuva: johtimesta ja kaukolämpöputkesta siirtyy energiaa lämpönä ympäristöön.", size=42)
    f.line(40, 170, 560, 170, COPPER, 14)
    f.rect(40, 390, 520, 90, "#ced4da", INK, 6, 20)
    f.rect(60, 415, 480, 40, HOT, None, 0)
    for x in (150, 300, 450):
        f.path(f"M{x},140 q-16,-22 0,-44 q16,-22 0,-44", "none", HOT, 7)
        f.path(f"M{x},370 q-16,-22 0,-44 q16,-22 0,-44", "none", HOT, 7)
    f.tex(300, 225, r"\text{sähköjohto}", "middle", INK, 44, 340)
    f.tex(300, 540, r"\text{kaukolämpöputki}", "middle", INK, 44, 420)
    return f.svg()


def grid():
    """The chapter's grid figure; a longer word for "muuntaja" (English) is raised above the chimney and the pylon."""
    spec = importlib.util.spec_from_file_location("fy27_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)

    class Moved(page.Fig):
        raised = False

        def tex(self, x, y, s, *a, **k):
            if s == r"\text{muuntaja}" and k.get("size") == 20: x, y, self.raised = 135, 30, True
            return super().tex(x, y, s, *a, **k)

        def line(self, x1, y1, *a, **k):
            if self.raised and (x1, y1) == (130, 118): y1 = 48      # its leader line reaches up to the raised word
            return super().line(x1, y1, *a, **k)

    page.Fig = Moved
    wire = page.wire

    def fed(f, x1, y1, x2, y2, *a):      # the chapter figure leads a wire from the plant past the transformer to the pylon
        if (x1, y1, x2, y2) == (106, 160, 164, 124): return wire(f, 106, 182, 118, 182, 2)
        return wire(f, x1, y1, x2, y2, *a)

    page.wire = fed
    return page.grid()


FIGURES = {"grid": grid, "pylons": pylons, "voltages": voltages, "heatnet": heatnet, "leaks": leaks, "heat": heat, "heat-end": heat_end, "block": block, "block-end": block_end}
