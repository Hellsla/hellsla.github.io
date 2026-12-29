"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
wavefronts ink/muted, velocity and propagation arrows blue, spectrum peaks orange."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, ICE, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, GOOD_LIGHT, COLD_LIGHT, HEAT, GLASS, WATER_LIGHT, COLD, n
from fbd import VELOCITY


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _page():
    spec = importlib.util.spec_from_file_location("fy514_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _shift(svg, tex, dx):
    """Move one label of a page figure sideways."""
    for m in re.finditer(r'<foreignObject x="(-?[\d.]+)"(?:(?!</foreignObject>).)*</foreignObject>', svg, re.S):
        if tex in m[0]:
            return svg[:m.start(1)] + f"{float(m[1]) + dx:g}" + svg[m.end(1):]
    raise AssertionError(tex)


def wave():
    """The page's figure with the small double arrow moved right, so "harventuma" stays at the rarefaction."""
    svg = _page().longitudinal()
    def move(m):
        el = re.sub(r'x([12])="([\d.]+)"', lambda a: f'x{a[1]}="{float(a[2]) + 18:g}"', m[0])
        return re.sub(r'([ML])([\d.]+),', lambda a: f"{a[1]}{float(a[2]) + 18:g},", el)
    svg, count = re.subn(r'<(?:line x1="(?:327|305)" y1="160"|path d="M(?:299|333),160)[^>]*>', move, svg)
    assert count == 4, count
    return svg


def doppler():
    """The page's figure with clip ids of its own: the hidden poster of the simulation slide holds the same ids."""
    svg = _page().doppler().replace("fy514-clip", "k14-clip")
    halo = "text-shadow:" + ",".join(["0 0 4px #fffdf8"] * 6) + ";"   # the velocity labels stand on the wavefronts
    return svg.replace('color:#1971c2', halo + 'color:#1971c2')


def bands():
    """The page's figure with "20 kHz" moved a little right. Nothing moves inward: that laid one limit on the other."""
    return _shift(_page().ranges(), r"20\,\text{kHz}", 14)     # clear of the dashed line of "puhe"


def speaker(f, x, y, s=1.0):
    f.rect(x - 22 * s, y - 12 * s, 12 * s, 24 * s, INK, rx=2)
    f.path(f"M{n(x - 10 * s)},{n(y - 12 * s)} L{n(x + 6 * s)},{n(y - 26 * s)} V{n(y + 26 * s)} L{n(x - 10 * s)},{n(y + 12 * s)} Z", METAL_EDGE, INK, 2)


def person(f, x, yf, s=1.0, coat=IRON):
    f.line(x, yf - 26 * s, x - 9 * s, yf, INK, 4 * s); f.line(x, yf - 26 * s, x + 9 * s, yf, INK, 4 * s)
    f.rect(x - 11 * s, yf - 58 * s, 22 * s, 34 * s, coat, INK, 2.5, 7 * s)
    f.circle(x, yf - 70 * s, 12 * s, SAND_LIGHT, INK, 2.5)


def title():
    f = Fig("k14-title", 600, "Kaiuttimesta leviää ääniaaltoja kuulijalle, ja alla on äänen spektri: kolme piikkiä.", size=34)
    sx, sy = 90, 170
    for k in range(1, 7):
        r = 52 * k
        a = math.radians(26)
        x, y = sx + r * math.cos(a), r * math.sin(a)
        f.path(f"M{n(x)},{n(sy - y)} A{r},{r} 0 0 1 {n(x)},{n(sy + y)}", "none", INK if k % 2 else MUTED, 5)
    speaker(f, sx, sy, 2.4)
    person(f, 530, 270, 2.0)
    base = 560
    f.arrow(60, base, 560, base, INK, 3, 16)
    f.arrow(62, base + 1, 62, 345, INK, 3, 16)
    for k, h in enumerate((180, 110, 62)):
        x = 180 + 120 * k
        f.rect(x - 9, base - h, 18, h, HEAT)
    f.tex(550, base - 34, "f", "middle", INK, 36)
    return crop(f.svg(), 20, 5, 560, 575)


def echo():
    f = Fig("k14-echo", 420, "Ääni kulkee iskukohdasta seinään, heijastuu ja palaa takaisin: matka on kaksi kertaa etäisyys d.", size=34)
    f.rect(500, 60, 60, 290, SAND_LIGHT, INK, 3)
    for y in range(100, 350, 40): f.line(500, y, 560, y, MUTED, 2)
    f.line(30, 350, 570, 350, INK, 4)
    person(f, 90, 350, 2.0)
    f.arrow(130, 170, 488, 170, VELOCITY, 7, 22)
    f.arrow(488, 250, 130, 250, VELOCITY, 7, 22)
    f.tex(310, 130, r"\text{ääni}", "middle", VELOCITY, 36)
    f.tex(310, 290, r"\text{kaiku}", "middle", VELOCITY, 36)
    for x in (90, 500): f.line(x, 372, x, 400, INK, 3)
    f.line(90, 386, 500, 386, INK, 3)
    f.tex(295, 415, "d", "middle", INK, 36)
    return crop(f.svg(), 20, 50, 560, 390)


def spectrum():
    f = Fig("k14-spec", 420, "Äänen spektri: piikit taajuuksilla 250, 500 ja 750 hertsiä.", size=30)
    ax = Axes(f, (80, 340), (470, 60), x=(0, 1000), y=(0, 1.15), xticks=[250, 500, 750], yticks=[],
              xlabel=r"f\ (\text{Hz})", ylabel=r"\text{voimakkuus}")
    for fr, h in ((250, 1.0), (500, 0.6), (750, 0.35)):
        f.rect(ax.X(fr) - 9, ax.Y(h), 18, ax.Y(0) - ax.Y(h), HEAT)
    return f.svg()


def _opt(fid, label, centers):
    """One prediction card: a source moving right and six wavefronts; centers(m) = (dx, radius) of the m-th front."""
    f = Fig(fid, 420, label, width=440, size=30)
    xs, ys = 220, 230
    for m in range(1, 6):
        dx, r = centers(m)
        f.circle(xs + dx, ys, r, "none", INK, 3)
    speaker(f, xs, ys, 1.1)
    f.arrow(xs - 30, 40, xs + 70, 40, VELOCITY, 8, 24)
    return f.svg()


def opt_same():
    return _opt("k14-oa", "Vaihtoehto: rintamat ovat samankeskisiä ympyröitä kaiuttimen ympärillä.", lambda m: (0, 30 * m))


def opt_front():
    return _opt("k14-ob", "Vaihtoehto: rintamat ovat tiheässä kaiuttimen edessä ja harvassa sen takana.", lambda m: (-12 * m, 30 * m))


def opt_back():
    return _opt("k14-oc", "Vaihtoehto: rintamat ovat tiheässä kaiuttimen takana ja harvassa sen edessä.", lambda m: (12 * m, 30 * m))


def opt_tight():
    return _opt("k14-od", "Vaihtoehto: rintamat ovat samankeskisiä ja tasaisesti tiheämmässä joka suuntaan.", lambda m: (0, 19 * m))


def boat():
    f = Fig("k14-boat", 440, "Vene lähettää kaikuluotaimella ultraäänen pohjaan, ja kaiku palaa veneeseen. Syvyys d.", size=34)
    f.rect(0, 100, 600, 290, WATER_LIGHT)
    f.line(0, 100, 600, 100, COLD, 4)
    f.path("M0,390 Q150,372 300,385 T600,380 V440 H0 Z", SAND, INK, 3)
    f.path("M170,70 H430 L395,120 H210 Z", ALUMINIUM, INK, 3)
    f.rect(250, 30, 90, 40, WHITE, INK, 3, 6)
    for k in range(1, 6):
        y = 120 + 45 * k
        f.path(f"M{n(300 - 20 - 14 * k)},{n(y)} Q300,{n(y + 30)} {n(300 + 20 + 14 * k)},{n(y)}", "none", INK, 3)
    f.arrow(150, 140, 150, 362, VELOCITY, 7, 22)
    f.arrow(450, 362, 450, 140, VELOCITY, 7, 22)
    f.line(65, 120, 65, 380, INK, 3)
    for y in (120, 380): f.line(50, y, 80, y, INK, 3)
    f.tex(38, 250, "d", "middle", INK, 36)
    f.tex(525, 250, r"\text{kaiku}", "middle", VELOCITY, 34, 120)
    return f.svg()


def _train(f, x, y):
    """A train heading right: nose at x + 230, wheels on y."""
    f.path(f"M{x},{y - 14} V{y - 100} H{x + 180} Q{x + 225},{y - 95} {x + 232},{y - 50} V{y - 14} Z", "#c0563a", INK, 3)
    for k in range(4): f.rect(x + 14 + 44 * k, y - 84, 32, 30, GLASS, INK, 2.5, 4)
    for dx in (35, 75, 160, 200): f.circle(x + dx, y - 12, 14, INK)


def train():
    f = Fig("k14-train", 420, "Juna lähestyy laiturilla seisovaa matkustajaa nopeudella 108 kilometriä tunnissa; äänimerkin taajuus 311 hertsiä.", size=34)
    f.line(0, 330, 600, 330, INK, 4)
    _train(f, 20, 330)
    person(f, 520, 330, 2.0, "#2b8a3e")
    f.arrow(120, 190, 290, 190, VELOCITY, 7, 22)
    f.tex(80, 190, r"\overline{v}_\text{L}", "middle", VELOCITY, 40, 80)
    f.tex(200, 385, r"v_\text{L} = 108\,\text{km/h}", "middle", INK, 34, 300)
    f.tex(200, 130, r"f_0 = 311\,\text{Hz}", "middle", INK, 34, 300)
    return crop(f.svg(), 0, 90, 600, 330)


def passing():
    f = Fig("k14-pass", 440, "Ylhäällä juna lähestyy matkustajaa, alhaalla juna on ohittanut matkustajan ja loittonee.", size=34)
    for y, x, px, lab in ((180, 30, 500, r"\text{lähestyy: } f_1"), (400, 320, 80, r"\text{loittonee: } f_2")):
        f.line(0, y, 600, y, INK, 4)
        _train(f, x, y)
        person(f, px, y, 1.5, "#2b8a3e")
        f.arrow(x + 50, y - 120, x + 190, y - 120, VELOCITY, 7, 22)
        f.tex(150 if y < 300 else 430, y - 160, lab, "middle", INK, 34, 300)
    return crop(f.svg(), 0, 0, 600, 420)


FIGURES = {"doppler": doppler, "wave": wave, "bands": bands, "title": title, "echo": echo, "spectrum": spectrum, "opt-same": opt_same, "opt-front": opt_front,
           "opt-back": opt_back, "opt-tight": opt_tight, "boat": boat, "train": train, "passing": passing}
