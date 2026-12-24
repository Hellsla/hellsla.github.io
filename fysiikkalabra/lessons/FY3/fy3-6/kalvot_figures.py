"""Figures only the lesson slides of fy3-6 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Flat fills (no gradient ids),
so one drawing can stand on several slides. Colours as in the page's figures: hot red, cold blue, heat orange."""
import importlib.util
import pathlib
import re
from figlib import (Fig, INK, MUTED, WHITE, HEAT, HOT, COLD, GOOD_LIGHT, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, COPPER,
                    ICE, ICE_EDGE, WATER, WATER_LIGHT, SAND, SAND_LIGHT, GRAIN, HOT_LIGHT, GLASS, n)


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _page():
    spec = importlib.util.spec_from_file_location("fy36_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def title():
    """The page's opening illustration (the beach), cut closer with more sky so that it fills the title's box."""
    svg = _page().hero().replace("</defs>", f'</defs><rect x="0" y="-210" width="1200" height="211" fill="{ICE}"/>', 1)
    return crop(svg, 150, -210, 790, 810)


def water_sand():
    """The page's figure with the specific heats on one line each (the enlarged fraction does not fit its box)."""
    svg = _page().water_sand()
    for value, cx in (("4190", 192), ("800", 512)):
        old = r"c = %s\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}" % value
        assert old in svg, value
        svg = svg.replace(old, r"c = %s\,\text{J/(kg}\cdot\text{K)}" % value)
        svg, hits = re.subn(r'<foreignObject x="[\d.]+" y="317" width="170"(?=(?:(?!</foreignObject>).)*c = %s\\)' % value,
                            f'<foreignObject x="{cx - 150}" y="317" width="300"', svg)
        assert hits == 1, value
    svg, hits = re.subn(r'<foreignObject x="307" y="168.5" width="70"', '<foreignObject x="227" y="168.5" width="150"', svg)
    assert hits == 1
    svg, hits = re.subn(r'<line x1="300" y1="56" [^>]*/>', "", svg)      # the divider would run through "≈ 5 ΔT"
    assert hits == 1
    return crop(svg, -6, 0, 650, 384)


def _sun(f, x, y, r=42):
    f.circle(x, y, r + 16, "#ffe8a3")
    f.circle(x, y, r, "#f4b400")


def beach():
    f = Fig("kal36-beach", 450, "Uimaranta: aurinko paistaa yhtä kauan hiekkaan ja veteen.", size=34)
    f.rect(0, 0, 600, 450, ICE, None, 0, 14)
    _sun(f, 300, 92)
    f.rect(0, 250, 600, 200, WATER)
    f.path("M0,230 C150,240 270,290 330,450 H0 Z", SAND)
    f.path("M0,230 C150,240 270,290 330,450", stroke=WHITE, w=5)
    for x, y in ((30, 290), (50, 390), (110, 420), (180, 400), (230, 380), (200, 330)):
        f.circle(x, y, 4, GRAIN)
    for x, y in ((380, 300), (460, 360), (370, 420), (500, 290)):
        f.path(f"M{x},{y} q18,-9 36,0 t36,0", stroke=WHITE, w=4)
    for dx in (-1, 1):
        f.block_arrow(300 + 62 * dx, 130, 300 + 150 * dx, 225, HEAT, 14, 34, 28)
    f.tex(105, 340, r"\text{hiekka}", "middle", INK, 40, 180)
    f.tex(480, 400, r"\text{vesi}", "middle", WHITE, 40, 140)
    return f.svg()


def _block(name, fill, edge):
    def draw():
        f = Fig(f"kal36-b-{fill[1:]}", 250, f"Yksi kilogramma ainetta: {name}.", size=46)
        f.rect(70, 14, 160, 118, fill, edge, 3, 12)
        f.tex(150, 73, r"1\,\text{kg}", "middle", WHITE if fill in (IRON, COPPER, WATER) else INK, 40, 130)
        f.tex(150, 168, r"\text{" + name + "}", "middle", INK, 46, 290)
        f.block_arrow(20, 73, 66, 73, HEAT, 18, 40, 24)
        f.tex(30, 30, "Q", "middle", HEAT, 40, 50)
        return crop(f.svg(), 0, 0, 300, 200)
    return draw


def _pot(f, cx, top, w, h, water=True):
    """A pot with water standing on a flame."""
    x = cx - w / 2
    if water: f.rect(x + 4, top + 18, w - 8, h - 22, WATER_LIGHT)
    f.path(f"M{n(x)},{n(top)} V{n(top + h - 14)} Q{n(x)},{n(top + h)} {n(x + 14)},{n(top + h)} H{n(x + w - 14)} Q{n(x + w)},{n(top + h)} {n(x + w)},{n(top + h - 14)} V{n(top)}", stroke=INK, w=5)
    f.line(x - 24, top + 22, x, top + 22, INK, 8, cap="round")
    f.line(x + w, top + 22, x + w + 24, top + 22, INK, 8, cap="round")
    for k in (-1, 0, 1):
        fx = cx + k * w * 0.28
        f.path(f"M{n(fx - 16)},{n(top + h + 46)} q-4,-20 16,-36 q20,16 16,36 Z", HEAT)


def heating():
    f = Fig("kal36-heat", 470, "Kattilassa on vettä, ja liedeltä veteen siirtyy lämpömäärä Q. Veden massa on m, ominaislämpökapasiteetti c ja lämpötilan muutos delta T.", size=40)
    _pot(f, 180, 140, 250, 210)
    f.tex(180, 220, "c,\\ m", "middle", INK, 46, 140)
    f.tex(180, 440, "Q", "middle", HEAT, 46, 60)
    # thermometer: start and end level
    f.rect(470, 80, 26, 270, WHITE, INK, 3, 13)
    f.circle(483, 366, 30, HOT, INK, 3)
    f.rect(477, 150, 12, 200, HOT)
    f.line(455, 270, 505, 270, INK, 3, "7 5"); f.line(455, 150, 505, 150, INK, 3, "7 5")
    f.tex(448, 270, r"T_\text{alku}", "end", COLD, 36, 100)
    f.tex(448, 150, r"T_\text{loppu}", "end", HOT, 36, 110)
    f.arrow(540, 270, 540, 152, HOT, 6, 20)
    f.tex(550, 212, r"\Delta T", "start", HOT, 40, 80)
    return crop(f.svg(), 10, 60, 630, 410)


def three_pots():
    f = Fig("kal36-three", 300, "Kolme kattilaa: 1 kg vettä lämpenee 10 K, 2 kg vettä lämpenee 10 K ja 1 kg vettä lämpenee 20 K.", size=40)
    for cx, w, mass, dt in ((100, 120, "1{,}0", "10"), (340, 200, "2{,}0", "10"), (580, 120, "1{,}0", "20")):
        _pot(f, cx, 80, w, 110)
        f.tex(cx, 135, mass + r"\,\text{kg}", "middle", INK, 36, 140)
        f.tex(cx, 34, r"+" + dt + r"\,\text{K}", "middle", HOT, 42, 140)
    for cx, k in ((100, "A"), (340, "B"), (580, "C")):
        f.tex(cx, 272, r"\text{" + k + "}", "middle", INK, 44, 60)
    return crop(f.svg(), 5, 0, 670, 300)


def pot_glass():
    f = Fig("kal36-pg", 420, "Saunan kiukaalla on 10 kg:n rautapata, ja pöydällä on lasi, jossa on 0,20 kg vettä.", size=40)
    # iron pot on stones
    for k, x in enumerate((60, 110, 165, 220, 270)):
        f.circle(x, 300 + (k % 2) * 10, 32, METAL_EDGE if k % 2 else IRON, INK, 2.5)
    f.path("M62,130 H268 L252,240 Q248,268 215,268 H115 Q82,268 78,240 Z", IRON, INK, 4)
    f.path("M70,130 Q165,20 260,130", stroke=INK, w=7)
    f.line(52, 130, 278, 130, INK, 10, cap="round")
    f.tex(165, 370, r"10\,\text{kg rautaa}", "middle", INK, 40, 270)
    # glass of water on a table
    f.rect(360, 290, 230, 18, SAND, INK, 2.5)
    f.rect(455, 192, 62, 96, WATER_LIGHT)
    f.path("M448,160 L456,290 H516 L524,160", stroke=INK, w=4)
    f.tex(475, 370, r"0{,}20\,\text{kg vettä}", "middle", INK, 40, 280)
    return crop(f.svg(), 20, 60, 600, 340)


def thermo():
    f = Fig("kal36-th", 420, "Kaksi lämpömittaria: alussa 20 celsiusastetta, lopussa 30 celsiusastetta.", size=44)
    for x, level, t, lab, col in ((140, 100, "20", "alussa", COLD), (400, 170, "30", "lopussa", HOT)):
        f.rect(x - 18, 40, 36, 270, WHITE, INK, 4, 18)
        f.circle(x, 318, 38, col, INK, 4)
        f.rect(x - 8, 300 - level, 16, level, col)
        for y in range(60, 280, 35): f.line(x + 18, y, x + 32, y, MUTED, 3)
        f.tex(x + 45, 300 - level, t + r"\,{}^\circ\text{C}", "start", col, 44, 140)
        f.tex(x, 390, r"\text{" + lab + "}", "middle", INK, 40, 170)
    return f.svg()


def exchange():
    f = Fig("kal36-ex", 440, "Eristetyssä astiassa kuuma kappale 1 luovuttaa lämpöä kylmälle nesteelle 2, kunnes lämpötila on sama.", size=42)
    f.rect(30, 30, 540, 380, SAND_LIGHT, INK, 4, 24)
    f.rect(70, 70, 460, 300, COLD_LIGHT, INK, 3, 8)
    f.rect(82, 150, 186, 140, HOT_LIGHT, HOT, 5, 14)
    f.tex(175, 190, r"\text{1: kuuma}", "middle", INK, 30, 180)
    f.tex(175, 250, "T_1", "middle", HOT, 46, 80)
    f.block_arrow(280, 220, 370, 220, HEAT, 28, 64, 44)
    f.tex(322, 155, "Q", "middle", HEAT, 50, 60)
    f.tex(440, 190, r"\text{2: kylmä}", "middle", INK, 28, 150)
    f.tex(440, 250, "T_2", "middle", COLD, 46, 80)
    f.tex(300, 335, r"\text{lopuksi molemmat } T", "middle", INK, 38, 420)
    return f.svg()


def mix():
    f = Fig("kal36-mix", 430, "1,0 kg 80-asteista ja 3,0 kg 20-asteista vettä kaadetaan samaan eristettyyn astiaan.", size=40)
    for x, w, h, col, T, m in ((60, 110, 100, HOT_LIGHT, "80", "1{,}0"), (350, 190, 160, COLD_LIGHT, "20", "3{,}0")):
        top = 200 - h
        f.rect(x, top + 16, w, h - 16, col)
        f.path(f"M{x},{top} V200 H{x + w} V{top}", stroke=INK, w=5)
        f.tex(x + w / 2, top + h / 2 + 8, m + r"\,\text{kg}", "middle", INK, 38, 140)
        f.tex(x + w / 2, top - 30, T + r"\,{}^\circ\text{C}", "middle", HOT if T == "80" else COLD, 44, 140)
    f.rect(154, 343, 292, 125, WATER_LIGHT)     # 4,0 kg: 4/3 of the 3,0 kg area
    f.path("M150,285 V472 H450 V285", stroke=INK, w=8)
    f.tex(300, 405, r"T = \,?", "middle", INK, 46, 150)
    f.arrow(120, 212, 195, 290, INK, 6, 22)
    f.arrow(445, 212, 405, 290, INK, 6, 22)
    return crop(f.svg(), 30, 0, 540, 485)


def lever():
    f = Fig("kal36-lever", 340, "Lämpötila-akseli: 20 asteessa 3,0 kg vettä ja 80 asteessa 1,0 kg. Tasapainolämpötila 35 astetta on tasapainopiste, lähempänä suurempaa massaa.", size=40)
    X = lambda T: 80 + (T - 20) * 440 / 60
    f.line(50, 180, 550, 180, INK, 7, cap="round")
    f.rect(X(20) - 60, 90, 120, 86, COLD_LIGHT, COLD, 4, 8)
    f.tex(X(20), 133, r"3{,}0\,\text{kg}", "middle", INK, 36, 120)
    f.rect(X(80) - 40, 120, 80, 56, HOT_LIGHT, HOT, 4, 8)
    f.tex(X(80), 85, r"1{,}0\,\text{kg}", "middle", INK, 36, 130)
    f.path(f"M{n(X(35))},184 L{n(X(35) - 30)},236 H{n(X(35) + 30)} Z", INK)
    for T, c in ((20, COLD), (80, HOT)):
        f.tex(X(T), 225, str(T) + r"\,{}^\circ\text{C}", "middle", c, 40, 130)
    f.add('<g class="f">')
    f.tex(X(35), 272, r"T = 35\,{}^\circ\text{C}", "middle", INK, 42, 220)
    f.add("</g>")
    return crop(f.svg(), 10, 50, 580, 250)


def _vessel(f, cx, top, bot, w):
    x0, x1 = cx - w / 2, cx + w / 2
    f.rect(x0 - 16, top, w + 32, bot - top + 16, SAND_LIGHT, INK, 3, 14)
    f.rect(x0, top, w, bot - top, "none", INK, 3)
    f.rect(x0 + 2, top + 40, w - 4, bot - top - 42, WATER_LIGHT)


def cal():
    f = Fig("kal36-cal", 460, "Kalorimetri ennen upotusta: eristetyssä astiassa 0,300 kg vettä 20,0 celsiusasteessa ja sen yläpuolella 0,200 kg:n metallikappale 100,0 celsiusasteessa.", size=34)
    _vessel(f, 220, 210, 370, 240)
    f.line(170, 10, 170, 80, INK, 3)
    f.rect(130, 80, 80, 80, "#b4bac2", INK, 3, 8)
    f.arrow(170, 170, 170, 232, INK, 6, 20)
    f.tex(235, 100, r"100{,}0\,{}^\circ\text{C}", "start", HOT, 38, 220)
    f.tex(235, 145, r"0{,}200\,\text{kg}", "start", INK, 38, 200)
    f.tex(220, 296, r"\text{vesi } 0{,}300\,\text{kg}", "middle", INK, 34, 232)
    f.tex(220, 418, r"20{,}0\,{}^\circ\text{C}", "middle", COLD, 38, 200)
    return crop(f.svg(), 60, 0, 420, 450)


def cal_after():
    f = Fig("kal36-cala", 440, "Kalorimetri lopussa: metallikappale on vedessä, ja molempien lämpötila on 24,5 celsiusastetta. Metalli on luovuttanut lämpöä veteen.", size=40)
    _vessel(f, 270, 40, 300, 340)
    f.rect(140, 205, 90, 90, "#b4bac2", INK, 3, 8)
    f.block_arrow(240, 250, 360, 250, HEAT, 24, 56, 38)
    f.tex(322, 184, r"\text{siirtynyt } Q", "middle", HEAT, 34, 200)
    f.tex(270, 130, r"T = 24{,}5\,{}^\circ\text{C}", "middle", INK, 42, 300)
    f.tex(270, 360, r"\text{metalli ja vesi}", "middle", INK, 36, 320)
    return crop(f.svg(), 75, 25, 390, 365)


def lake():
    f = Fig("kal36-lake", 430, "Syksyinen järvenranta yöllä: järvestä siirtyy lämpöä rannan ilmaan.", size=40)
    f.rect(0, 0, 600, 430, "#243457", None, 0, 14)
    f.circle(500, 70, 36, "#fdf3c4"); f.circle(486, 60, 32, "#243457")
    f.rect(0, 270, 600, 160, WATER)
    f.path("M330,430 C350,330 450,270 600,255 V430 Z", "#3d5c3a")
    f.rect(450, 225, 90, 70, "#a8432f", INK, 3)
    f.path("M440,228 L495,182 L550,228 Z", IRON, INK, 3)
    f.rect(478, 250, 30, 26, "#ffd966")
    f.add('<g class="f" data-f="g1"></g><g class="f" data-f="g2">')
    for x in (80, 170, 260):
        f.path(f"M{x},262 q-18,-24 0,-48 t0,-48 t0,-40", stroke=HEAT, w=8)
        f.path(f"M{x - 14},132 L{x},108 L{x + 14},132", stroke=HEAT, w=8)
    f.tex(175, 70, r"\text{lämpöä ilmaan}", "middle", WHITE, 40, 340)
    f.add("</g>")
    f.tex(150, 350, r"\text{järvi}", "middle", WHITE, 44, 130)
    return f.svg()


FIGURES = {"water-sand": water_sand, "title": title, "beach": beach, "b-water": _block("vesi", WATER, INK), "b-alu": _block("alumiini", ALUMINIUM, METAL_EDGE),
           "b-sand": _block("hiekka", SAND, GRAIN), "b-copper": _block("kupari", COPPER, INK), "heating": heating, "three-pots": three_pots,
           "pot-glass": pot_glass, "thermo": thermo, "exchange": exchange, "mix": mix, "lever": lever, "cal": cal, "cal-after": cal_after, "lake": lake}


def _page_c_bars():
    spec = importlib.util.spec_from_file_location("fy36_page_bars", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page.c_bars()


FIGURES["c-bars"] = _page_c_bars


def _padded(draw, left, top, right, bottom):
    """The same figure with a little more room at its edges, so that no label is cut off."""
    def wider():
        def box(m):
            x, y, w, h = map(float, m.group(1).split())
            return f'viewBox="{x - left:g} {y - top:g} {w + left + right:g} {h + top + bottom:g}"'
        return re.sub(r'viewBox="([^"]*)"', box, draw(), count=1)
    return wider


for _name, _pad in (("c-bars", (16, 0, 0, 0)), ("pot-glass", (0, 0, 8, 0))):
    FIGURES[_name] = _padded(FIGURES[_name], *_pad)
