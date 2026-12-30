"""Pictures of the slide deck of fy14-nucleus (work queue 120): new drawings beside the page's own figures. Facts and
numbers are the page's own. Forces red and starting at the body, velocities blue, magnetic field green."""
import importlib.util, math, pathlib
from figlib import Fig, INK, COLD, HOT, GOOD, MUTED, METAL_EDGE, WHITE

_spec = importlib.util.spec_from_file_location("fy14nu_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FOCUS = "#7a5200"


def tex(f, x, y, s, size=34, colour=INK, w=300, h=70):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def unwrapped(name):
    """The page's own drawing; on a slide its labels stay on one line (the slide's type is wider than the page's)."""
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def arrow(f, x0, y0, x1, y1, colour, w=7, head=22):
    a = math.atan2(y1 - y0, x1 - x0); c, s = math.cos(a), math.sin(a)
    bx, by = x1 - head * c, y1 - head * s
    f.line(x0, y0, x1 - head * .6 * c, y1 - head * .6 * s, colour, w)
    f.add(f'<path d="M{x1:.1f},{y1:.1f} L{bx - head * .55 * s:.1f},{by + head * .55 * c:.1f} L{bx + head * .55 * s:.1f},{by - head * .55 * c:.1f} Z" fill="{colour}"/>')


def ring(f, x, y, r, colour=FOCUS, w=7, dash=""):
    f.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-dasharray="{dash}"/>')


def balls(f, pre, x, y, kinds, r=20, plus=True):
    f.seen = getattr(f, "seen", [])
    if not any(f'id="{pre}-p"' in d for d in f.seen):
        page.nucleon_defs(f, pre); f.seen.append(f'id="{pre}-p"')
    page.cluster(f, pre, x, y, r, kinds, plus)


def mix(z, n):
    """z protons and n neutrons, evenly mixed."""
    out, a = "", 0
    for _ in range(z + n):
        a += z
        if a >= z + n: a -= z + n; out += "p"
        else: out += "n"
    return out


def addn():
    f = Fig("fy14nu-kv-addn", 260, "A proton, a plus sign, a neutron, an arrow and a question mark.", width=900)
    balls(f, "fy14nu-ka", 110, 100, "p", 40); tex(f, 230, 100, "+", 60); balls(f, "fy14nu-ka", 350, 100, "n", 40)
    tex(f, 520, 100, r"\to", 60); ring(f, 700, 100, 75, MUTED, 5, "14 10"); tex(f, 700, 100, "?", 80)
    tex(f, 110, 200, r"\text{proton}"); tex(f, 350, 200, r"\text{neutron}")
    return f.svg()


def particles():
    f = Fig("fy14nu-kv-part", 400, "A proton, a neutron and a much smaller electron, each with its charge and its mass in atomic mass units.", width=1000)
    balls(f, "fy14nu-kp", 170, 110, "p", 70); balls(f, "fy14nu-kp", 500, 110, "n", 70)
    f.circle(830, 110, 16, COLD, INK, 2); f.line(821, 110, 839, 110, WHITE, 4)
    for x, a, b, c in ((170, "proton", "+e", "1.00728"), (500, "neutron", "0", "1.00866"), (830, "electron", "-e", "0.00055")):
        tex(f, x, 225, rf"\text{{{a}}}", 44); tex(f, x, 295, b, 44); tex(f, x, 362, c + r"\,\text{u}", 44)
    return f.svg()


def repel():
    f = Fig("fy14nu-kv-repel", 260, "Two protons close together, each with a red force arrow pointing away from the other.", width=900)
    page.nucleon_defs(f, "fy14nu-kr")
    arrow(f, 390, 120, 130, 120, HOT, 12, 36); arrow(f, 510, 120, 770, 120, HOT, 12, 36)
    page.nucleon(f, "fy14nu-kr", 390, 120, 55, "p"); page.nucleon(f, "fy14nu-kr", 510, 120, 55, "p")
    tex(f, 200, 60, r"\overline{F}", 46, HOT); tex(f, 700, 60, r"\overline{F}", 46, HOT)
    tex(f, 450, 220, r"1\text{–}2\,\text{fm apart}", 40, w=400)
    return f.svg()


def heavy():
    f = Fig("fy14nu-kv-heavy", 420, "A small carbon-12 nucleus with 6 protons and 6 neutrons and a large lead-208 nucleus drawn as a disc with a question mark.", width=1100)
    balls(f, "fy14nu-kh", 220, 160, mix(6, 6), 32)
    f.circle(780, 160, 150, "#e9e4d8", INK, 3); tex(f, 780, 160, "?", 110)
    tex(f, 220, 345, r"{}^{12}_{6}\text{C:}\ Z = 6,\ N = 6", 40, w=460); tex(f, 780, 360, r"{}^{208}_{82}\text{Pb:}\ Z = 82,\ N = \,?", 40, w=520)
    return f.svg()


def nz():
    f = Fig("fy14nu-kv-nz", 500, "Column chart of the neutron to proton ratio of stable nuclei: helium-4, carbon-12 and calcium-40 1.00, iron-56 1.15, "
            "tin-120 1.40, gold-197 1.49; the column of lead-208 is a question mark.", width=1200)
    y = lambda v: 420 - 230 * v
    f.line(70, 420, 1190, 420, INK, 4)
    f.line(70, y(1), 1190, y(1), MUTED, 3, "12 10"); tex(f, 40, y(1), "1", 34, w=60)
    for i, (n, v) in enumerate((("^{4}\\text{He}", 1), ("^{12}\\text{C}", 1), ("^{40}\\text{Ca}", 1), ("^{56}\\text{Fe}", 1.15), ("^{120}\\text{Sn}", 1.40), ("^{197}\\text{Au}", 1.49))):
        x = 150 + 150 * i
        f.rect(x - 45, y(v), 90, 230 * v, "#9aa1a9", INK, 2); tex(f, x, y(v) - 30, f"{v:.2f}", 36, w=150); tex(f, x, 462, "{}" + n, 36, w=150)
    f.add(f'<rect x="1005" y="{y(1.5)}" width="90" height="{230 * 1.5}" fill="none" stroke="{FOCUS}" stroke-width="5" stroke-dasharray="14 10"/>')
    tex(f, 1050, y(1.5) - 30, "?", 46, w=150); tex(f, 1050, 462, r"{}^{208}\text{Pb}", 36, w=150)
    tex(f, 110, 40, r"N/Z", 40, w=160)
    return f.svg()


def reach():
    f = Fig("fy14nu-kv-reach", 460, "Two copies of a large nucleus. Left: one nucleon with a small circle around it that holds only its neighbours. "
            "Right: one proton with red dashed lines to all the other protons.", width=1100)
    page.nucleon_defs(f, "fy14nu-kc")
    g = math.pi * (3 - math.sqrt(5))
    pts = [(math.sqrt(i + .5) * 25 * math.cos(i * g), math.sqrt(i + .5) * 25 * math.sin(i * g)) for i in range(48)]
    kinds = mix(20, 28)
    chosen = max((i for i in range(48) if kinds[i] == "p"), key=lambda i: pts[i][0] - abs(pts[i][1]))
    for cx in (260, 830):
        for (dx, dy), k in zip(pts, kinds): page.nucleon(f, "fy14nu-kc", cx + dx, 190 + dy, 25, k)
    x, y = pts[chosen]
    ring(f, 260 + x, 190 + y, 68)
    for (dx, dy), k in zip(pts, kinds):
        if k == "p" and (dx, dy) != (x, y): f.line(830 + x, 190 + y, 830 + dx, 190 + dy, HOT, 3, "8 6")
    ring(f, 830 + x, 190 + y, 29)
    tex(f, 260, 420, r"\text{strong force: neighbours}", 38, w=520); tex(f, 830, 420, r"\text{repulsion: every proton}", 38, w=520)
    return f.svg()


def iron():
    f = Fig("fy14nu-kv-iron", 460, "A nucleus with 26 protons and 30 neutrons and a line from its centre to its edge, the radius R.", width=520)
    page.nucleon_defs(f, "fy14nu-kf")
    page.cluster(f, "fy14nu-kf", 230, 190, 24, mix(26, 30), False)
    f.line(230, 190, 460, 190, INK, 7); f.circle(230, 190, 8, INK)
    tex(f, 475, 150, "R", 52, w=60); tex(f, 230, 415, r"{}^{56}_{26}\text{Fe}", 46)
    return f.svg()


def the3():
    f = Fig("fy14nu-kv-the", 340, "A tritium nucleus with one proton and two neutrons beside a helium-3 nucleus with two protons and one neutron.", width=900)
    balls(f, "fy14nu-k3", 230, 130, "npn", 48); balls(f, "fy14nu-k3", 670, 130, "pnp", 48)
    tex(f, 230, 290, r"{}^{3}_{1}\text{H}", 52); tex(f, 670, 290, r"{}^{3}_{2}\text{He}", 52)
    return f.svg()


def o17():
    f = Fig("fy14nu-kv-o", 260, "The nuclear notation of oxygen-17, drawn large.", width=600)
    tex(f, 300, 130, r"{}^{17}_{\ 8}\text{O}", 170, w=600, h=250)
    return f.svg()


FIGURES = {"addn": addn, "particles": particles, "repel": repel, "heavy": heavy, "nz": nz, "reach": reach, "iron": iron, "the3": the3, "o17": o17, "notation": unwrapped("notation"), "hydrogen": unwrapped("hydrogen"), "ranges": unwrapped("ranges")}
