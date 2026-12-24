"""Figures only the lesson slides of fy5-11 use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's
figures: wavefronts water blue, rays ink, the direction of travel velocity blue, the normal dashed muted, the angles
green. Water seen from above unless said otherwise."""
import math
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, WATER, GOOD, GLASS, ALUMINIUM, METAL_EDGE, IRON, ICE_EDGE, n
from fbd import VELOCITY

ROPE = "#8a5f22"


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def arc(f, cx, cy, r, a0, a1, color, w=3, dash=None):
    """Counter-clockwise on the page from a0 to a1 degrees (0 = right)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.add(f'<path d="M{n(x0)},{n(y0)} A{n(r)},{n(r)} 0 {1 if a1 - a0 > 180 else 0} 0 {n(x1)},{n(y1)}" fill="none" stroke="{color}" stroke-width="{w:g}"{d}/>')


def front(f, x0, y0, x1, y1, w=4, op=1.0):
    f.add(f'<line x1="{n(x0)}" y1="{n(y0)}" x2="{n(x1)}" y2="{n(y1)}" stroke="{WATER}" stroke-width="{w:g}" stroke-opacity="{op:.2f}"/>')


def half(f, cx, cy, r, op=1.0, w=4):
    """A half circle below (cx, cy)."""
    f.add(f'<path d="M{n(cx - r)},{n(cy)} A{n(r)},{n(r)} 0 0 0 {n(cx + r)},{n(cy)}" fill="none" stroke="{WATER}" stroke-width="{w:g}" stroke-opacity="{op:.2f}"/>')


def wall_h(f, x0, x1, y, h=20):
    f.rect(x0, y, x1 - x0, h, ALUMINIUM, INK, 2.5)


def _page(name):
    """A figure of the page (figures.py), as it is."""
    spec = importlib.util.spec_from_file_location("fy511_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page.FIGURES[name]()


def _move(svg, has, dx=0, dy=0, dw=0, every=False):
    """Move or widen only the labels whose text contains `has`, so that the larger type of the slide fits."""
    hit = 0
    def rep(m):
        nonlocal hit
        if has not in m[0] or (hit and not every): return m[0]
        hit += 1
        head = m[0]
        for attr, d in (("x", dx), ("y", dy), ("width", dw)):
            head = re.sub(rf' {attr}="(-?[\d.]+)"', lambda a: f' {attr}="{float(a[1]) + d:g}"', head, count=1)
        return head
    svg = re.sub(r"<foreignObject .*?</foreignObject>", rep, svg, flags=re.S)
    assert hit, has
    return svg


def diffraction():
    svg = _page("diffraktio").replace("fy511-diffclip", "kal-diffclip")
    svg = _move(svg, "approx", dx=-50, dy=-8, dw=100)
    return _move(svg, "b &lt; \\lambda" if "b &lt; \\lambda" in svg else "b < \\lambda", dx=-50, dy=-8, dw=100)


def law():
    return _move(_page("heijastuslaki"), "90^", dx=-90, dw=90)


def rope_ends():
    svg = _page("koysi")
    svg = _move(svg, figlib.TEXTS.get("ennen", "ennen"), dy=-14, every=True)
    for word in (figlib.TEXTS.get("kiinteä pää", "kiint"), figlib.TEXTS.get("vapaa pää", "vapaa")):
        svg = _move(svg, word, dy=-14)
    return crop(svg, 0, -18, 600, 398)


def huygens_why():
    svg = _move(_page("huygens"), "\\alpha", dx=24, dy=-8)
    return _move(svg, "\\beta", dx=-24, dy=-8)


def title():
    f = Fig("kal-title", 470, "Aaltoallas ylhäältä: suorat aaltorintamat tulevat seinän rakoon; kysymysmerkki raon takana.", width=460, size=36)
    f.rect(0, 0, 460, 470, "none", None, 0, 16)
    for y in (40, 90, 140, 190):
        front(f, 20, y, 440, y, 5)
    f.tex(230, 345, r"\text{?}", "middle", INK, 120, 100)
    wall_h(f, 0, 205, 214, 24); wall_h(f, 255, 460, 214, 24)
    f.arrow(52, 25, 52, 170, VELOCITY, 8, 26)
    f.tex(92, 165, r"\overline{v}", "middle", VELOCITY, 50)
    return f.svg()


def _rope(f, x0, x1, y, centre, height, width=22, w=4):
    f.line(x0, y, x1, y, MUTED, 1.5, "6 6")
    pts = [(x, y - height * math.exp(-((x - centre) / width) ** 2)) for x in range(x0, x1 + 1, 2)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), stroke=ROPE, w=w)


def _fixed_end(f, x, y, h=70):
    f.rect(x, y - h, 24, 2 * h, IRON, INK, 2.5, 3)
    f.circle(x, y, 7, ALUMINIUM, INK, 2)


def _option(k, height, label, arrow=True):
    f = Fig(f"kal-opt{k}", 300, label, width=300, size=34)
    _fixed_end(f, 256, 170, 90)
    _rope(f, 16, 256, 170, 105, height, 30)
    if arrow and height:
        ya = 170 - height - 24 if height > 0 else 170 - height + 30
        f.arrow(140, ya, 70, ya, VELOCITY, 6, 20)
    return f.svg()


def opt_up(): return _option("a", 75, "Ylöspäin suuntautunut yhtä korkea pulssi etenee seinältä poispäin.")
def opt_down(): return _option("b", -75, "Alaspäin suuntautunut yhtä korkea pulssi etenee seinältä poispäin.")
def opt_none(): return _option("c", 0, "Köysi on suora: pulssia ei palaa.", False)
def opt_small(): return _option("d", 36, "Ylöspäin suuntautunut matalampi pulssi etenee seinältä poispäin.")


def rope_start():
    f = Fig("kal-rope", 260, "Köyden pää on sidottu seinään, ja ylöspäin suuntautuva pulssi etenee seinää kohti.", size=34)
    _fixed_end(f, 550, 170, 80)
    _rope(f, 20, 550, 170, 190, 85, 40, 6)
    f.circle(20, 170, 12, INK)
    f.arrow(160, 55, 290, 55, VELOCITY, 7, 24)
    f.tex(318, 55, r"\overline{v}", "middle", VELOCITY, 44)
    f.tex(590, 40, r"\text{seinä}", "end", INK, 34, 140)
    return f.svg()


def huygens_front():
    """A plane front, wavelet sources on it, and the new front touching every wavelet."""
    f = Fig("kal-huyg", 470, "Huygensin periaate: tasoaallon rintaman pisteistä lähtee alkeisaaltoja, ja uusi rintama sivuaa niitä.", size=34)
    f.rect(0, 0, 600, 470, "none", None, 0, 14)
    x0, r = 170, 170
    front(f, x0, 30, x0, 390, 5)
    for y in (90, 150, 210, 270, 330):
        arc(f, x0, y, r, -32, 32, ICE_EDGE, 3, "8 6")
        f.circle(x0, y, 8, INK)
    front(f, x0 + r, 30, x0 + r, 390, 5)
    f.arrow(x0, 210, x0 + r - 4, 210, INK, 3, 16)
    f.rect(x0 + 36, 158, 66, 40, "none", None, 0, 6)
    f.tex(x0 + 69, 178, "vt", "middle", INK, 36, 70)
    f.tex(140, 430, r"\text{rintama nyt}", "middle", INK, 34, 240)
    f.tex(430, 430, r"\text{uusi rintama}", "middle", INK, 34, 260)
    return f.svg()


def breakwater():
    """The example: crests at 50° to the wall (screen angles; the fronts move towards the wall, down and to the right)."""
    f = Fig("kal-bw", 420, "Aallonmurtaja ylhäältä: suorat aaltorintamat lähestyvät seinää ja muodostavat sen kanssa 50 asteen kulman.", size=34)
    yw, a = 330, 50
    f.defs_add('<clipPath id="kal-bwclip"><rect x="0" y="0" width="600" height="330"/></clipPath>')
    f.rect(0, 0, 600, yw, "none", None, 0, 14)
    wall_h(f, 0, 600, yw, 32)
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
    f.add('<g clip-path="url(#kal-bwclip)">')
    # each crest meets the wall at X and rises towards the right, the wall angle 50° on its right side
    for X in (20, 120, 220, 320, 420):
        front(f, X, yw, X + 500 * c, yw - 500 * s, 5)
    f.add("</g>")
    arc(f, 220, yw, 56, 0, a, GOOD, 4)
    f.tex(305, yw - 28, r"50^\circ", "middle", GOOD, 36, 80)
    # travel direction: perpendicular to the crests, down and to the right
    f.arrow(70, 70, 70 + 130 * s, 70 + 130 * c, VELOCITY, 8, 26)
    f.tex(70 + 130 * s + 2, 70 + 130 * c + 36, r"\overline{v}", "middle", VELOCITY, 46)
    f.tex(590, 392, r"\text{aallonmurtaja}", "end", INK, 32, 270)
    return f.svg()


def breakwater_sol():
    f = Fig("kal-bwsol", 420, "Seinä, pinnan normaali sekä seinään tuleva ja siitä heijastuva säde; kulmat on merkitty kaarilla.", size=36)
    O, a, R = (300, 330), 50, 290
    s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
    wall_h(f, 0, 600, O[1], 32)
    f.line(O[0], O[1], O[0], 60, MUTED, 3, "9 7")
    f.arrow(O[0] - R * s, O[1] - R * c, O[0] - 4 * s, O[1] - 4 * c, INK, 4, 20)
    f.arrow(O[0], O[1], O[0] + R * s, O[1] - R * c, INK, 4, 20)
    arc(f, *O, 84, 90, 90 + a, GOOD, 4); arc(f, *O, 100, 90 - a, 90, GOOD, 4)
    arc(f, *O, 150, 0, 90 - a, MUTED, 3, "7 5")
    m = math.radians(90 + a / 2); f.tex(O[0] + 122 * math.cos(m), O[1] - 122 * math.sin(m), r"\alpha", "middle", GOOD, 44)
    m = math.radians(90 - a / 2); f.tex(O[0] + 134 * math.cos(m), O[1] - 134 * math.sin(m), r"\beta", "middle", GOOD, 44)
    m = math.radians((90 - a) / 2); f.tex(O[0] + 188 * math.cos(m), O[1] - 188 * math.sin(m), r"\gamma", "middle", INK, 44)
    f.tex(O[0], 30, r"\text{normaali}", "middle", INK, 34, 180)
    f.tex(590, 392, r"\text{seinä}", "end", INK, 34, 120)
    return f.svg()


def _gap_panel(f, x0, half_w, label, q):
    xc, yw = x0 + 145, 190
    f.rect(x0, 56, 290, 374, "none", None, 0, 10)
    for y in (66, 118, 170):   # spacing 52 = 2,0 cm at 26 units per cm, as the gaps
        front(f, x0 + 10, y, x0 + 280, y, 5)
    wall_h(f, x0, xc - half_w, yw - 9, 18); wall_h(f, xc + half_w, x0 + 290, yw - 9, 18)
    f.tex(xc, 26, label, "middle", INK, 36, 280)
    if q:
        f.tex(xc, 320, r"\text{?}", "middle", INK, 90, 80)


def gap_setup():
    f = Fig("kal-gaps", 440, "Sama tasoaalto kahdessa raossa: leveässä 8,0 senttimetrin raossa ja kapeassa 1,0 senttimetrin raossa.", size=34)
    _gap_panel(f, 4, 104, r"b = 8{,}0\,\text{cm}", False)
    xc, yw, half_w = 4 + 145, 190, 104
    f.defs_add('<clipPath id="kal-gapclip"><rect x="4" y="199" width="290" height="231" rx="10"/></clipPath>')
    f.add('<g clip-path="url(#kal-gapclip)">')
    for r in (32, 84, 136, 188):
        f.path(f"M{n(xc - half_w - r)},{n(yw)} A{r},{r} 0 0 0 {n(xc - half_w)},{n(yw + r)} L{n(xc + half_w)},{n(yw + r)} "
               f"A{r},{r} 0 0 0 {n(xc + half_w + r)},{n(yw)}", "none", WATER, 5)
    f.add("</g>")
    _gap_panel(f, 306, 13, r"b = 1{,}0\,\text{cm}", True)
    return f.svg()


def _harbour(f, spread):
    f.rect(0, 0, 600, 440, "none", None, 0, 14)
    for y in (30, 110, 190):
        front(f, 20, y, 580, y, 5)
    f.arrow(60, 40, 60, 176, VELOCITY, 8, 26)
    f.tex(102, 150, r"\overline{v}", "middle", VELOCITY, 42)
    if spread:   # part b's answer: appears with the answer line
        f.add('<g class="f" data-f="vast">')
        for k, r in enumerate((38, 118)):
            half(f, 300, 232, r, 1 - 0.18 * k, 5)
        f.add("</g>")
    wall_h(f, 0, 288, 218, 28); wall_h(f, 312, 600, 218, 28)


def harbour():
    f = Fig("kal-harb", 440, "Aallonmurtaja ylhäältä: suorat aallot tulevat 15 metrin levyiseen aukkoon.", size=36)
    _harbour(f, False)
    for x in (288, 312):
        f.line(x, 254, x, 286, INK, 3)
    f.line(288, 270, 312, 270, INK, 3)
    f.tex(300, 312, r"b = 15\,\text{m}", "middle", INK, 36, 220)
    f.tex(300, 405, r"\text{ei mittakaavassa}", "middle", INK, 34, 320)
    return f.svg()


def harbour_sol():
    f = Fig("kal-harbs", 440, "Aallonmurtaja ylhäältä: suorat aallot tulevat aukkoon, ja aukon taakse on piirretty aaltorintamia.", size=36)
    _harbour(f, True)
    f.add('<g class="f" data-f="vast">')
    f.tex(525, 410, r"b < \lambda", "middle", INK, 40, 140)
    f.add("</g>")
    f.tex(160, 418, r"\text{ei mittakaavassa}", "middle", INK, 30, 300)
    return f.svg()


def clear(svg):
    """The figure without its pale backdrop: the background is the slide's own colour (teacher, B 825)."""
    return re.sub(r'(<rect\b[^>]*?)fill="#eef5f9"', r'\1fill="none"', svg)


def rintamat():
    """The page's figure with "säde" pointing at a ray's tip and a pointer from "aaltorintama" to a straight front."""
    svg, k = re.subn(r'<line x1="540(?:\.0+)?" y1="304(?:\.0+)?" x2="536(?:\.0+)?" y2="252(?:\.0+)?"', '<line x1="540" y1="304" x2="497" y2="272"', _page("rintamat"))
    assert k == 1, k
    front_line = f'<line x1="250" y1="300" x2="250" y2="267" stroke="{MUTED}" stroke-width="1.5"/>'
    return clear(svg.replace("</svg>", front_line + "</svg>"))


FIGURES = {"title": title, "opt-up": opt_up, "opt-down": opt_down, "opt-none": opt_none, "opt-small": opt_small, "rope-start": rope_start,
           "huygens-front": huygens_front, "breakwater": breakwater, "breakwater-sol": breakwater_sol, "gap-setup": gap_setup,
           "harbour": harbour, "harbour-sol": harbour_sol, "diffraction": diffraction, "law": law, "rope-ends": rope_ends, "huygens-why": huygens_why, "rintamat": rintamat}
FIGURES = {name: (lambda draw=draw: clear(draw())) for name, draw in FIGURES.items()}
