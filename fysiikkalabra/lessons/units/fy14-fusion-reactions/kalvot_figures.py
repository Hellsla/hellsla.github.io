"""Pictures of the model slide deck of fy14-fusion-reactions (work queue 120): the photograph of Mark Oliphant that the
unit page shows, and one new drawing, the D–T reaction before and after, with the velocity arrows of the products (blue,
teacher B 815) in the ratio of the speeds that equal momenta give: 4 : 1."""
import figlib
from figlib import Fig, INK, COLD, HOT, MUTED, METAL_EDGE
import base64, importlib.util, pathlib, re

_spec = importlib.util.spec_from_file_location("fy14fr_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def oliphant():
    data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / "assets/units/fy14/pics/oliphant.jpg").read_bytes()).decode()
    return ('<svg viewBox="0 0 1164 1600" role="img" aria-label="Black-and-white photograph of Mark Oliphant, a man in a suit, '
            f'photographed at Berkeley."><image href="data:image/jpeg;base64,{data}" x="0" y="0" width="1164" height="1600"/></svg>')


def unwrapped(draw):
    """The page's own drawing; on a slide its labels stay on one line (the slide's type is wider than the page's)."""
    return lambda: draw().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def dt():
    f = Fig("fy14fr-kv-dt", 250, "Left: a deuterium nucleus and a tritium nucleus at rest. Right: after the reaction a neutron "
            "moves to the right and a helium-4 nucleus to the left; the neutron's velocity arrow is four times as long.", width=1000)
    page.nucleon_defs(f, "fy14fr-kv")
    def cluster(x, y, kinds):
        at = {2: ((-13, 0), (13, 0)), 3: ((-14, -9), (14, -9), (0, 15)), 4: ((-13, -13), (13, -13), (-13, 13), (13, 13)), 1: ((0, 0),)}[len(kinds)]
        for (dx, dy), k in zip(at, kinds): page.nucleon(f, "fy14fr-kv", x + dx, y + dy, 17, k)
    def arrow(x0, x1, y):
        d = 1 if x1 > x0 else -1
        f.line(x0, y, x1 - d * 14, y, COLD, 7)
        f.add(f'<path d="M{x1},{y} L{x1 - d * 22},{y - 13} L{x1 - d * 22},{y + 13} Z" fill="{COLD}"/>')
    def tex(x, y, s, size=30, colour=INK):
        f.add(f'<foreignObject x="{x - 110}" y="{y - 22}" width="220" height="44"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
              f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour}">${s}$</div></foreignObject>')
    cluster(70, 110, "pn"); cluster(175, 110, "pnn")
    tex(70, 190, r"{}^{2}_{1}\text{H}"); tex(175, 190, r"{}^{3}_{1}\text{H}")
    tex(300, 110, r"\to", 44)
    cluster(520, 110, "ppnn"); cluster(630, 110, "n")
    arrow(484, 438, 110); arrow(656, 840, 110)          # 46 : 184 = 1 : 4
    tex(520, 190, r"{}^{4}_{2}\text{He}"); tex(630, 190, r"{}^{1}_{0}\text{n}")
    tex(461, 68, r"\overline{v}_\alpha", colour=COLD); tex(750, 68, r"\overline{v}_\text{n}", colour=COLD)
    return f.svg()


def barrier0():
    """The page's barrier graph before tunnelling is taught (slide 4): without the blue fast nucleus and its arrow."""
    svg = unwrapped(page.barrier)()
    svg = re.sub(rf'<foreignObject(?:(?!</foreignObject>).)*?color:{COLD}(?:(?!</foreignObject>).)*</foreignObject>', "", svg, flags=re.S)
    svg = re.sub(rf'<(?:line|circle|path|polyline|polygon)\b[^>]*"{COLD}"[^>]*/>', "", svg)
    return re.sub(r" A horizontal line at 0\.10 MeV[^\"]*(?=\")", "", svg)


def _motion(f, x0, x1, y):
    """A velocity arrow along x (blue, teacher B 815)."""
    d = 1 if x1 > x0 else -1
    f.line(x0, y, x1 - d * 14, y, COLD, 7)
    f.add(f'<path d="M{x1},{y} L{x1 - d * 22},{y - 13} L{x1 - d * 22},{y + 13} Z" fill="{COLD}"/>')


def _tex(f, x, y, s, size=30, colour=INK, w=220, h=60):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def dt_mass():
    """The two products with their masses (the worked example)."""
    f = Fig("fy14fr-kv-dtm", 300, "A helium-4 nucleus of mass 4.0015 u moves slowly to the left and a neutron of mass 1.0087 u "
            "four times as fast to the right.", width=600)
    page.nucleon_defs(f, "fy14fr-kvm")
    for dx, dy, k in ((-15, -15, "p"), (15, -15, "p"), (-15, 15, "n"), (15, 15, "n")): page.nucleon(f, "fy14fr-kvm", 150 + dx, 120 + dy, 20, k)
    page.nucleon(f, "fy14fr-kvm", 270, 120, 20, "n")
    _motion(f, 108, 54, 120); _motion(f, 298, 514, 120)          # 1 : 4
    _tex(f, 80, 70, r"\overline{v}_\alpha", colour=COLD); _tex(f, 420, 70, r"\overline{v}_\text{n}", colour=COLD)
    _tex(f, 150, 200, r"{}^{4}_{2}\text{He}", 34); _tex(f, 270, 200, r"{}^{1}_{0}\text{n}", 34)
    _tex(f, 130, 254, r"4.0015\,\text{u}"); _tex(f, 290, 254, r"1.0087\,\text{u}")
    return f.svg()


def escape():
    """Magnetic field lines along the wall: the charged alpha particle circles one and stays, the neutron crosses them."""
    f = Fig("fy14fr-kv-escape", 450, "Parallel magnetic field lines that run alongside the wall of a reactor. The charged helium nucleus, "
            "the alpha particle, circles around a field line and stays away from the wall. The neutron, without charge, moves in a "
            "straight line across the field lines into the wall.", width=1200)
    page.nucleon_defs(f, "fy14fr-kve")
    for y in (60, 140, 220, 300):
        f.line(0, y, 1200, y, MUTED, 3)
        for x in (90, 1060): f.add(f'<path d="M{x + 14},{y} L{x - 6},{y - 9} L{x - 6},{y + 9} Z" fill="{MUTED}"/>')
    f.rect(0, 380, 1200, 60, METAL_EDGE, INK, 3, 6)
    # a helix about the line y = 140, seen from the side: it drifts along the line and never leaves it
    d = "M190,140 " + " ".join(f"C{x + 10},60 {x + 110},60 {x + 90},140 C{x + 70},220 {x + 10},220 {x + 50},140" for x in range(190, 440, 50))
    f.add(f'<path d="{d}" fill="none" stroke="{HOT}" stroke-width="4"/>')
    for dx, dy, k in ((-13, -13, "p"), (13, -13, "p"), (-13, 13, "n"), (13, 13, "n")): page.nucleon(f, "fy14fr-kve", 490 + dx, 140 + dy, 17, k)
    f.line(660, 185, 900, 356, COLD, 5, "14 10")
    f.add(f'<path d="M924,374 L893,368 L910,344 Z" fill="{COLD}"/>')
    page.nucleon(f, "fy14fr-kve", 660, 185, 20, "n")
    _tex(f, 580, 100, r"{}^{4}_{2}\text{He}", 40, h=96); _tex(f, 720, 175, r"{}^{1}_{0}\text{n}", 40, h=96)
    _tex(f, 40, 30, r"\overline{B}", 36)
    return f.svg()


FIGURES = {"barrier0": barrier0, "dt-mass": dt_mass, "escape": escape, "oliphant": oliphant, "dt": dt, "barrier": unwrapped(page.barrier), "ppchain": unwrapped(page.ppchain)}
