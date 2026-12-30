"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Forces red as on the page; the
chapter writes them without the vector overline."""
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, ALUMINIUM, METAL_EDGE, IRON, ICE, SAND, SAND_LIGHT, COLD, COLD_LIGHT, GOOD, COPPER, GRAIN, WATER, GLASS, n
from fbd import FORCE


def spring(f, x, top, length, color=INK, coils=8):
    a, b = top + 14, top + length - 14
    pts = [(x, top), (x, a)] + [(x + (18 if i % 2 == 0 else -18), a + (b - a) * (i + 0.5) / coils) for i in range(coils)] + [(x, b), (x, top + length)]
    f.path("M" + " L".join(f"{n(p)},{n(q)}" for p, q in pts), stroke=color, w=4)


def title():
    f = Fig("kal31-title", 560, "Reppu riippuu voimamittarissa Maassa: jousi venyy, ja reppuun vaikuttaa paino G.", size=40)
    f.rect(0, 0, 300, 560, "#dceefb", None, 0, 16)
    f.path("M0,500 Q150,484 300,500 V560 H0 Z", SAND)
    for cx, stretch, ink, g, name in ((150, 120, INK, 150, "Maa"),):
        f.rect(cx - 90, 70, 180, 18, IRON, INK, 2, 4)
        length = 70 + stretch
        spring(f, cx, 88, length, ink)
        y = 88 + length + 10
        f.path(f"M{cx - 24},{y + 4} Q{cx},{y - 22} {cx + 24},{y + 4}", stroke=ink, w=5)
        f.rect(cx - 45, y, 90, 100, COLD, INK, 3, 20)
        cy = y + 50
        f.arrow(cx, cy, cx, cy + g, FORCE, 8, 24 if g > 40 else 18)
        f.circle(cx, cy, 6, INK)
        f.tex(cx, cy - 22, "m", "middle", WHITE, 40)
        f.tex(cx + 18, cy + max(g, 76) - 4, "G", "start", FORCE if name == "Maa" else "#ff8a80", 46)
        f.tex(cx, 36, r"\text{%s}" % name, "middle", INK if name == "Maa" else WHITE, 44)
    return re.sub(r'viewBox="[^"]*"', 'viewBox="0 0 300 560"', f.svg(), count=1)


def scene_again():
    """The chapter's figure for the second time in the deck: its own ids, so the gradients work on both slides."""
    spec = importlib.util.spec_from_file_location("fy31_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page.scene().replace("fy31s", "fy31s2").replace("fy31-scene", "fy31-scene2")


def apple():
    f = Fig("kal31-apple", 460, "Maa vetää omenaa puoleensa: omenan paino G on noin 1 newton ja osoittaa alaspäin.", size=38)
    f.path("M0,400 Q300,330 600,400 V460 H0 Z", "#8fbf6a", GOOD, 3)
    cx, cy = 230, 130
    f.path(f"M{cx},{cy - 52} C{cx - 90},{cy - 90} {cx - 100},{cy + 50} {cx - 30},{cy + 68} Q{cx},{cy + 56} {cx + 30},{cy + 68} "
           f"C{cx + 100},{cy + 50} {cx + 90},{cy - 90} {cx},{cy - 52} Z", "#d9483b", INK, 3)
    f.path(f"M{cx},{cy - 52} q2,-26 16,-38", stroke="#6b4a2a", w=7)
    f.path(f"M{cx + 8},{cy - 74} q34,-26 58,-4 q-28,26 -58,4 Z", GOOD, INK, 2)
    f.arrow(cx, cy, cx, cy + 180, FORCE, 9, 30)
    f.circle(cx, cy, 8, INK)
    f.tex(cx + 26, cy + 140, r"G \approx 1\,\text{N}", "start", FORCE, 46, w=300)
    f.tex(cx + 108, cy - 20, r"m \approx 100\,\text{g}", "start", INK, 40, w=260)
    f.tex(300, 425, r"\text{Maa}", "middle", INK, 42)
    return f.svg()


def two_springs():
    f = Fig("kal31-springs", 500, "Jousi venyy 3,0 senttimetriä 4,0 newtonin voimalla. Vastauksen paljastuessa toinen samanlainen jousi: 12 newtonin voima venyttää sitä kolme kertaa niin paljon.", size=36)
    f.rect(40, 20, 520, 18, IRON, INK, 2, 4)
    rest = 90

    def one(cx, ext, force, ftex, xtex):
        spring(f, cx, 38, rest + ext)
        y = 38 + rest + ext
        f.rect(cx - 38, y, 76, 56, ALUMINIUM, INK, 3, 8)
        f.arrow(cx, y + 56, cx, y + 56 + force, FORCE, 8, 24)
        f.tex(cx + 18, y + 56 + force / 2 + 2, ftex, "start", FORCE, 38)
        y0, y1, x = 38 + rest, y, cx + 56
        f.line(cx + 26, y0, x + 10, y0, MUTED, 2, "6 5")
        f.line(cx + 40, y1, x + 10, y1, MUTED, 2, "6 5")
        f.line(x, y0, x, y1, INK, 3)
        for yy in (y0, y1): f.line(x - 9, yy, x + 9, yy, INK, 3)
        f.tex(x + 14, (y0 + y1) / 2, xtex, "start", INK, 36)

    one(130, 50, 40, r"4{,}0\,\text{N}", r"3{,}0\,\text{cm}")
    f.add('<g class="f" data-f="v">')
    one(390, 150, 120, r"12\,\text{N}", r"9{,}0\,\text{cm}")
    f.add("</g>")
    return f.svg()


def bathroom():
    f = Fig("kal31-bath", 500, "Henkilö seisoo kylpyhuonevaa'alla, jonka näytössä lukee 70 kg.", size=40)
    f.line(30, 440, 570, 440, INK, 4)
    cx = 220
    f.circle(cx, 90, 44, "#f1c9a5", INK, 3)
    f.path(f"M{cx - 50},145 h100 q16,0 16,18 v120 h-132 v-120 q0,-18 16,-18 Z", COLD, INK, 3)
    f.path(f"M{cx - 44},283 h38 v110 h-38 Z M{cx + 6},283 h38 v110 h-38 Z", IRON, INK, 3)
    f.rect(cx - 100, 393, 200, 47, ALUMINIUM, INK, 3, 10)
    f.rect(cx - 55, 401, 110, 32, "#20262b", INK, 2, 6)
    f.tex(cx, 417, r"70\,\text{kg}", "middle", "#b2f2bb", 30)
    f.path("M330,110 h230 v90 h-200 l-44,34 l14,-34 Z", WHITE, INK, 3)
    f.tex(445, 138, r"\text{”Painan}", "middle", INK, 40, w=230)
    f.tex(445, 176, r"\text{70 kiloa.”}", "middle", INK, 40, w=230)
    return f.svg()


def bodies():
    f = Fig("kal31-bodies", 600, "Putoamiskiihtyvyys g Kuun, Marsin, Maan ja Jupiterin pinnalla: 1,62, 3,71, 9,81 ja 24,8 metriä sekunnissa toiseen. Pallot eivät ole mittakaavassa.", size=38)
    rows = (("Kuu", 26, ALUMINIUM, r"1{,}62"), ("Mars", 34, "#d9773f", r"3{,}71"), ("Maa", 46, WATER, r"9{,}81"), ("Jupiter", 62, SAND, r"24{,}8"))
    f.tex(470, 24, r"g\ (\text{m/s}^2)", "middle", INK, 38)
    y = 50
    for name, r, col, g in rows:
        cy = y + 63
        f.circle(90, cy, r, col, INK, 3)
        if name == "Maa": f.path(f"M{90 - 24},{cy - 18} q28,-14 40,6 q-6,18 -22,14 q2,22 -12,18 q-2,-20 -6,-38 Z", "#4c9a5b")
        if name == "Jupiter":
            for dy in (-24, 0, 26): f.line(90 - 52, cy + dy, 90 + 52, cy + dy, GRAIN, 9)
        f.tex(178, cy, r"\text{%s}" % name, "start", INK, 44)
        f.tex(470, cy, g, "middle", INK, 46)
        if name != "Jupiter": f.line(20, y + 126, 560, y + 126, "#c9c2b2", 2)
        y += 126
    f.tex(300, 578, r"\text{pallot eivät mittakaavassa}", "middle", MUTED, 34, w=520)
    return f.svg()


def _rover(f, cx, ground):
    for dx in (-95, 0, 95):
        f.circle(cx + dx, ground - 30, 30, IRON, INK, 4); f.circle(cx + dx, ground - 30, 9, ALUMINIUM)
    f.path(f"M{cx - 95},{ground - 30} L{cx - 40},{ground - 80} L{cx + 40},{ground - 80} L{cx + 95},{ground - 30}", stroke=INK, w=8)
    f.rect(cx - 110, ground - 150, 220, 72, ALUMINIUM, INK, 4, 10)
    f.rect(cx - 140, ground - 168, 280, 18, "#3b5f99", INK, 3, 4)
    f.line(cx + 70, ground - 168, cx + 70, ground - 240, INK, 7)
    f.rect(cx + 46, ground - 272, 62, 36, ALUMINIUM, INK, 3, 8)
    f.circle(cx + 90, ground - 254, 10, INK)


def robot():
    f = Fig("kal31-robot", 460, "Tutkimusrobotti Marsin pinnalla. Sen massa on 120 kilogrammaa.", size=40)
    f.rect(0, 0, 600, 460, "#f3d3bd", None, 0, 16)
    f.path("M0,370 Q180,330 330,366 T600,358 V460 H0 Z", "#c4673a", INK, 3)
    for x, y, r in ((90, 420, 22), (500, 410, 30), (300, 432, 14)):
        f.path(f"M{x - r},{y} q{r},{-r} {2 * r},0 Z", "#8f4526")
    _rover(f, 290, 376)
    f.tex(250, 55, r"m = 1{,}20 \cdot 10^2\,\text{kg}", "middle", INK, 44, w=480)
    return f.svg()


def weights():
    f = Fig("kal31-weights", 520, "Saman robotin paino Maassa ja Marsissa samassa mittakaavassa: Marsissa nuoli on noin 0,38-kertainen.", size=38)
    k = 250 / 1177.2
    for cx, name, g in ((160, "Maassa", 1177.2), (440, "Marsissa", 445.2)):
        f.tex(cx, 36, r"\text{%s}" % name, "middle", INK, 42)
        f.rect(cx - 80, 80, 160, 110, "#f6f1e6", INK, 3)
        f.arrow(cx, 135, cx, 135 + g * k, FORCE, 9, 30)
        f.circle(cx, 135, 7, INK)
        f.tex(cx + 22, 135 + g * k - 16, r"G_\text{Maa}" if name == "Maassa" else r"G_\text{Mars}", "start", FORCE, 44)
    f.tex(300, 480, r"\text{painot samassa mittakaavassa}", "middle", MUTED, 34)
    return f.svg()


def _stepped(draw, keys):
    """The page's figure with the named labels revealed by the slide's steps (keys: label source text -> step)."""
    orig = figlib.Fig.tex

    def tex(self, x, y, s, *a, **k):
        if s in keys: self.add(f'<g class="f" data-f="{keys[s]}">')
        orig(self, x, y, s, *a, **k)
        if s in keys: self.add("</g>")
    figlib.Fig.tex = tex
    try: svg = draw()
    finally: figlib.Fig.tex = orig
    first = "".join(f'<g class="f" data-f="{k}"></g>' for k in sorted(set(keys.values())))
    return re.sub(r"(<svg\b[^>]*>)", lambda m: m[1] + first, svg, count=1)


def force_ext():
    spec = importlib.util.spec_from_file_location("fy31_page_graph", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return _stepped(page.force_extension, {r"\text{suora origon kautta}": "g1"})


FIGURES = {"title": title, "apple": apple, "two-springs": two_springs, "bathroom": bathroom, "bodies": bodies,
           "robot": robot, "weights": weights, "scene-again": scene_again, "force-ext": force_ext}
