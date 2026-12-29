"""Pictures of the slide deck of fy14-photoelectric (work queue 120.2): new drawings beside the page's own figures. Facts and numbers
are the page's own. Electron velocities blue; red and violet are the colours of the light."""
import base64, importlib.util, math, pathlib
from figlib import Fig, INK, HOT, COLD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14pe_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
RED, VIOLET, GREEN, PLATE = "#e03131", "#7048e8", "#2f9e44", "#adb5bd"


def tex(f, x, y, s, size=42, colour=INK, w=300, h=64):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=40, colour=INK, w=300, h=64):
    tex(f, x, y, r"\text{" + s + "}", size, colour, w, h)


def arrow(f, x0, y0, x1, y1, colour, w=8, head=26):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def wave(f, x0, y0, x1, y1, lam, amp, colour, w=6):
    n = 80; L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = [(x0 + ux * L * i / n - uy * amp * math.sin(2 * math.pi * L * i / n / lam), y0 + uy * L * i / n + ux * amp * math.sin(2 * math.pi * L * i / n / lam)) for i in range(n + 1)]
    f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", colour, w)
    arrow(f, x1 - ux * 2, y1 - uy * 2, x1 + ux * 30, y1 + uy * 30, colour, w, 26)


def electron(f, x, y, r=18):
    f.circle(x, y, r, COLD, WHITE, 3); f.line(x - r * .5, y, x + r * .5, y, WHITE, 5)


def plate(f, x, y, w, h=50):
    f.rect(x, y, w, h, PLATE, INK, 4, 6)


def waves():
    """What the wave model predicts for brighter light; what happens comes with the answer."""
    f = Fig("fy14pe-kv-wa", 420, "Dim light and bright light, drawn as a small and a large wave, fall on two metal plates. With the answer: under brighter light more electrons leave, but not faster.", width=1100)
    for x, amp, t in ((100, 14, "dim violet"), (650, 40, "bright violet")):
        wave(f, x, 40, x + 160, 250, 46, amp, VIOLET)
        plate(f, x + 60, 300, 300)
        word(f, x + 210, 390, t, 44, w=360)
    f.add('<g class="f" data-f="g1">')
    for x, xs in ((100, (330,)), (650, (880, 940, 1000))):
        for e in xs:
            electron(f, e, 270); arrow(f, e, 252, e, 160, COLD, 8, 24)
    f.add("</g>")
    return f.svg()


def tube(f, lam_label, colour, question=True):
    f.rect(80, 40, 940, 330, "none", METAL_EDGE, 8, 140)
    f.rect(230, 110, 30, 200, PLATE, INK, 4); f.rect(840, 110, 30, 200, PLATE, INK, 4)
    wave(f, 380, 20, 285, 155, 40, 14, colour)


def p1():
    f = Fig("fy14pe-kv-p1", 620, "A photocell: light frees electrons from a sodium plate. The wavelength is changed from 500 to 300 nanometres. What happens to the stopping voltage?", width=1100)
    tube(f, "", GREEN)
    for x, y in ((330, 180), (380, 250)):
        electron(f, x, y); arrow(f, x + 18, y, x + 110, y, COLD, 8, 24)
    word(f, 245, 420, "sodium", 56, w=240, h=76)
    tex(f, 700, 440, r"500 \to 300\,\text{nm}", 66, w=560, h=90)
    tex(f, 550, 560, r"U_\text{s} \to \,?", 80, w=400, h=110)
    return f.svg()


def p2():
    f = Fig("fy14pe-kv-p2", 640, "A photocell lit by violet light of 400 nanometres, the intensity raised from 30 to 90 percent. What happens to the current and the largest kinetic energy?", width=1100)
    tube(f, "", VIOLET)
    wave(f, 450, 20, 355, 155, 40, 14, VIOLET); wave(f, 520, 20, 425, 155, 40, 14, VIOLET)
    for x, y in ((330, 200), (400, 265)):
        electron(f, x, y); arrow(f, x + 18, y, x + 110, y, COLD, 8, 24)
    tex(f, 550, 440, r"30\,\% \to 90\,\%", 70, w=500, h=90)
    tex(f, 300, 570, r"I \to \,?", 76, w=360, h=110)
    tex(f, 800, 570, r"E_\text{k,max} \to \,?", 76, w=440, h=110)
    return f.svg()


def photon():
    f = Fig("fy14pe-kv-ph", 420, "A red photon and a violet photon, drawn as small wave packets. The violet one has the higher frequency and so more energy, E equals h f. Brighter light is more photons, not bigger ones.", width=1100)
    def packet(x, y, lam, colour):
        pts = [(x + i, y + 36 * math.exp(-((i - 100) / 62) ** 2) * math.sin(2 * math.pi * i / lam)) for i in range(0, 201, 3)]
        f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", colour, 6)
    packet(60, 100, 62, RED); arrow(f, 270, 100, 350, 100, RED, 8, 26)
    packet(60, 240, 30, VIOLET); arrow(f, 270, 240, 350, 240, VIOLET, 8, 26)
    word(f, 500, 100, "red: small", 44, RED, w=260); word(f, 500, 240, "violet: large", 44, VIOLET, w=280)
    tex(f, 670, 100, "hf", 50, RED, w=80); tex(f, 690, 240, "hf", 50, VIOLET, w=80)
    for k, (x, y) in enumerate(((780, 110), (900, 150), (790, 220), (920, 270), (780, 330), (900, 370))):
        packet_x = x
        pts = [(packet_x + i, y + 18 * math.exp(-((i - 60) / 36) ** 2) * math.sin(2 * math.pi * i / 22)) for i in range(0, 121, 2)]
        f.path("M" + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts), "none", VIOLET, 4)
    word(f, 860, 35, "brighter: more photons", 40, w=440, h=50)
    return f.svg()


def toosmall():
    f = Fig("fy14pe-kv-ts", 420, "Many red photons reach a metal plate; each is smaller than the work function. Does any electron leave?", width=1100)
    for k in range(7):
        wave(f, 120 + 130 * k, 30 + 40 * (k % 2), 170 + 130 * k, 200 + 40 * (k % 2), 44, 12, RED, 5)
    plate(f, 80, 290, 940, 80)
    for x in range(160, 961, 160): electron(f, x, 330, 20)
    tex(f, 550, 400, r"hf < W", 50, w=260, h=60)
    return f.svg()


def stopping():
    f = Fig("fy14pe-kv-st", 420, "A photocell with a retarding voltage U between the plate and the collector. Electrons slow down and turn back; at the stopping voltage even the fastest turns back and the current is zero.", width=1100)
    f.rect(120, 40, 36, 260, PLATE, INK, 4); f.rect(940, 40, 36, 260, PLATE, INK, 4)
    word(f, 140, 18, "metal plate", 40, w=260, h=44); word(f, 940, 18, "collector", 40, w=260, h=44)
    for y, x1, sp in ((90, 500, 130), (170, 680, 100), (250, 860, 60)):
        f.path(f"M180,{y} L{x1},{y} q45,0 45,22 q0,22 -45,22 L190,{y + 44}", "none", MUTED, 4, 'stroke-dasharray="12 9"')
        electron(f, x1 - 170, y); arrow(f, x1 - 152, y, x1 - 152 + sp, y, COLD, 8, 24)
    f.path("M138,300 V400 H470", "none", INK, 5); f.path("M958,300 V400 H630", "none", INK, 5)
    tex(f, 550, 445, r"U,\ I = 0", 48, w=240)
    return f.svg()


def energy():
    """The page's energy diagram, redrawn wide for a slide: sodium, W = 2.36 eV, red 1.91 eV and violet 3.10 eV (70 units per eV)."""
    f = Fig("fy14pe-kv-en", 420, "Energy diagram for sodium, work function 2.36 electronvolts. A red photon of 1.91 electronvolts does not reach the level of a free electron; a violet photon of 3.10 electronvolts does, and 0.74 electronvolts is left as kinetic energy.", width=1100)
    base, level = 340, 340 - 2.36 * 70
    f.line(30, level, 1070, level, MUTED, 4, "14 10")
    word(f, 500, level - 28, "free electron", 36, MUTED, w=260, h=50)
    for x, ev, colour, t in ((180, 1.91, RED, "1.91"), (860, 3.10, VIOLET, "3.10")):
        plate(f, x - 100, base, 200, 36)
        arrow(f, x, base, x, base - ev * 70, colour, 16, 40)
        tex(f, x, 402, r"hf = " + t + r"\,\text{eV}", 42, colour, w=360, h=50)
    tex(f, 310, 270, r"hf < W", 42, RED, w=200)
    tex(f, 970, level - 30, r"E_\text{k,max}", 40, w=200, h=50); tex(f, 975, level + 35, r"0.74\,\text{eV}", 38, w=200, h=50)
    f.line(470, level, 470, base, INK, 4); tex(f, 660, 260, r"W = 2.36\,\text{eV}", 40, w=360)
    return f.svg()


def potassium():
    f = Fig("fy14pe-kv-k", 440, "A violet laser pointer of wavelength 405 nanometres shines on a potassium plate in a vacuum tube; the work function of potassium is 2.29 electronvolts.", width=700)
    f.rect(30, 40, 200, 70, "#495057", INK, 4, 14)
    wave(f, 235, 90, 420, 270, 34, 13, VIOLET)
    plate(f, 300, 320, 320, 60)
    electron(f, 540, 290); arrow(f, 540, 272, 540, 160, COLD, 8, 24); tex(f, 590, 210, r"?", 60, w=60)
    tex(f, 480, 60, r"\lambda = 405\,\text{nm}", 44, w=360)
    tex(f, 460, 415, r"\text{potassium, } W = 2.29\,\text{eV}", 40, w=500, h=50)
    return f.svg()


def two_points():
    f = Fig("fy14pe-kv-2p", 480, "Stopping voltage against frequency: two measured points, at 5.49 times ten to the 14 hertz 0.37 volts, and at 8.21 times ten to the 14 hertz 1.49 volts. A line passes through them.", width=700)
    X = lambda v: 90 + (v - 5.0) * 160; Y = lambda u: 370 - u * 200
    arrow(f, 90, 370, 690, 370, INK, 4, 22); arrow(f, 90, 370, 90, 20, INK, 4, 22)
    f.line(X(5.2), Y(0.37 - .29 * 1.12 / 2.72), X(8.5), Y(1.49 + .29 * 1.12 / 2.72), COLD, 6)
    for v, u in ((5.49, .37), (8.21, 1.49)):
        f.circle(X(v), Y(u), 13, HOT, WHITE, 3)
        f.line(X(v), Y(u), X(v), 370, MUTED, 2, "8 7"); f.line(90, Y(u), X(v), Y(u), MUTED, 2, "8 7")
        tex(f, X(v), 405, str(v), 36, w=130, h=48); tex(f, 48, Y(u), str(u), 36, w=90, h=48)
    tex(f, 190, 40, r"U_\text{s}\,(\text{V})", 40, w=200); tex(f, 590, 450, r"f\,(10^{14}\,\text{Hz})", 36, w=220)
    return f.svg()


def mistake():
    f = Fig("fy14pe-kv-mi", 360, "A student's calculation: photon energy 3.97 times ten to the minus 19 joules, then 3.97 minus 2.14 equals 1.83 electronvolts.", width=1100)
    f.rect(80, 20, 940, 320, "none", METAL_EDGE, 4, 20)
    tex(f, 550, 80, r"E = \dfrac{hc}{\lambda} = 3.97 \cdot 10^{-19}\,\text{J}", 46, w=900, h=110)
    tex(f, 550, 200, r"E_\text{k,max} = E - W", 46, w=900)
    tex(f, 550, 285, r"= 3.97 - 2.14 = 1.83\,\text{eV}", 46, w=900)
    return f.svg()


def photo(name, w, h, label):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


FIGURES = {"waves": waves, "p1": p1, "p2": p2, "photon": photon, "toosmall": toosmall, "stopping": stopping, "potassium": potassium,
           "points": two_points, "mistake": mistake, "energy": energy, "usf": own("usf"),
           "planck": photo("planck", 1288, 1600, "Black-and-white portrait photograph of Max Planck, an elderly man with a bald head and round glasses."),
           "einstein": photo("einstein", 1218, 1600, "Black-and-white photograph of Albert Einstein in a suit, standing at a desk in front of a blackboard.")}
