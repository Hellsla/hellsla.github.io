"""Pictures of the model slide deck of fy14-fusion-reactions (work queue 120): the photograph of Mark Oliphant that the
unit page shows, and one new drawing, the D–T reaction before and after, with the velocity arrows of the products (blue,
teacher B 815) in the ratio of the speeds that equal momenta give: 4 : 1."""
import figlib
from figlib import Fig, INK, COLD
import base64, importlib.util, pathlib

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


FIGURES = {"oliphant": oliphant, "dt": dt, "barrier": unwrapped(page.barrier), "ppchain": unwrapped(page.ppchain)}
