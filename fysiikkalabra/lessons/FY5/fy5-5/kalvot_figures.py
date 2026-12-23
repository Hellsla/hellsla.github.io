"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): force red; bodies and distances ink or muted."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, ICE, GOOD, HOT, ALUMINIUM, METAL_EDGE, COPPER
import herolib as H
from fbd import FBD, FORCE, VELOCITY


def _page():
    spec = importlib.util.spec_from_file_location("fy55_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _slice(svg, x, y, w, h):
    """Cut to the box and fill it: the drawing covers its frame whatever the frame's shape."""
    return crop(svg, x, y, w, h).replace("<svg ", '<svg preserveAspectRatio="xMidYMid slice" style="overflow:hidden" ', 1)


def title():
    """The page's opening illustration, cut to the tree, the falling apple and the Moon."""
    svg = _page().hero()
    i = svg.index("<rect", svg.index("</linearGradient>") if "</linearGradient>" in svg else 0)
    svg = svg[:i] + f'<rect x="0" y="-60" width="1200" height="62" fill="{INK}"/>' + svg[i:]
    return _slice(svg, 388, -52, 642, 652)


def scene():
    """The same illustration as a wide band."""
    return _slice(_page().hero(), 0, 90, 1200, 450)


def _rock(f, cx, cy, r):
    f.circle(cx, cy, r, ALUMINIUM, INK, 3)
    f.circle(cx, cy, 6, INK)


def _opt(fid, label, big, small):
    """A 10 t boulder above a 2 t boulder; arrow lengths of the forces on the upper and the lower one."""
    f = Fig(fid, 370, label, width=320, size=40)
    _rock(f, 120, 72, 60)
    _rock(f, 120, 310, 36)
    if big:
        f.arrow(120, 72, 120, 72 + big, FORCE, 7, 24)
        f.tex(140, max(72 + big + 2, 160), r"\overline{F}_1", "start", FORCE, 44, 90)
    if small:
        f.arrow(120, 310, 120, 310 - small, FORCE, 7, 24)
        f.tex(100, min(310 - small + 2, 232), r"\overline{F}_2", "end", FORCE, 44, 90)
    f.tex(245, 60, r"10\,\text{t}", "middle", INK, 38, 120)
    f.tex(245, 326, r"2\,\text{t}", "middle", INK, 38, 120)
    return f.svg()


def opt_big():
    return _opt("kal-optbig", "Vaihtoehto: suurempaan lohkareeseen vaikuttava voima on suurempi.", 115, 50)


def opt_small():
    return _opt("kal-optsmall", "Vaihtoehto: pienempään lohkareeseen vaikuttava voima on suurempi.", 50, 115)


def opt_equal():
    return _opt("kal-opteq", "Vaihtoehto: kumpaankin lohkareeseen vaikuttaa yhtä suuri voima.", 82, 82)


def opt_one():
    return _opt("kal-optone", "Vaihtoehto: vain pienempään lohkareeseen vaikuttaa voima.", 0, 115)


def pair():
    """Earth and apple as on the page, with larger labels and no numbers."""
    f = Fig("kal-pair", 400, "Kaavakuva, ei mittakaavassa: Maa vetää omenaa voimalla F1 kohti Maata, ja omena vetää Maata yhtä "
            "suurella voimalla F2 kohti omenaa.", size=36)
    H.earth(f, "kal-pair", 160, 200, 115)
    f.circle(160, 200, 7, INK)
    f.arrow(160, 200, 300, 200, FORCE, 7, 24)
    f.tex(318, 160, r"\overline{F}_2", "middle", FORCE, 44, 100)
    f.circle(520, 200, 28, HOT, INK, 3)
    f.path("M520,173 l6,-16", stroke=INK, w=4)
    f.arrow(520, 200, 380, 200, FORCE, 7, 24)
    f.circle(520, 200, 7, INK)                  # the point of application: red arrow on a red apple
    f.tex(440, 160, r"\overline{F}_1", "middle", FORCE, 44, 100)
    f.tex(520, 270, r"\text{omena}", "middle", INK, 36, 160)
    f.tex(160, 376, r"\text{Maa}", "middle", INK, 36, 160)
    return f.svg()


def graph():
    """The page's graph without the two notes inside it (the slide says them beside it)."""
    svg = _page().kuvaaja()
    for key in (r"m_1 = m_2", r"2r \;"):
        i = svg.index(key)
        a, b = svg.rfind("<foreignObject", 0, i), svg.index("</foreignObject>", i) + len("</foreignObject>")
        j = svg.rfind("<rect", 0, a)
        if j >= 0 and not svg[svg.index(">", j) + 1:a].strip(): a = j
        svg = svg[:a] + svg[b:]
    return svg


def structures():
    """The page's figure with the in-flow arrows in the velocity colour: they show matter moving, not forces (a force arrow
    would have to start on a body; teacher's correction)."""
    return _page().rakenteet().replace(FORCE, VELOCITY)


def radius():
    """Which distance goes into the law: the lines and their labels appear as one step."""
    f = Fig("kal-radius", 460, "Maa, sen pinnalla seisova ihminen ja korkealla Maan yläpuolella oleva satelliitti, ei mittakaavassa. "
            "Etäisyys r mitataan Maan keskipisteestä: ihmisellä r on Maan säde R, satelliitilla R plus korkeus h.", size=34)
    cx, cy, R = 250, 290, 145
    H.earth(f, "kal-radius", cx, cy, R)
    f.circle(cx, cy, 7, INK)
    # the person on top
    x, y = cx, cy - R
    f.circle(x, y - 46, 11, COPPER, INK, 2.5)
    f.path(f"M{x},{y - 35} V{y - 16} M{x - 14},{y - 27} H{x + 14} M{x},{y - 16} L{x - 11},{y} M{x},{y - 16} L{x + 11},{y}", "none", INK, 4)
    sx, sy = 500, 120
    f.rect(sx - 14, sy - 14, 28, 28, ALUMINIUM, INK, 2.5, 4)
    for dx in (-50, 20): f.rect(sx + dx, sy - 9, 30, 18, "#4a7fc9", INK, 1.5, 2)
    f.add('<g class="f" data-f="r">')
    f.line(cx, cy, x, y, INK, 5)
    f.tex(cx - 18, cy - 70, r"r = R", "end", INK, 36, 160)
    f.line(cx, cy, sx, sy, INK, 3, "10 8")
    f.tex(440, 230, r"r = R + h", "start", INK, 36, 220)
    f.add("</g>")
    f.tex(500, 425, r"\text{ei mittakaavassa}", "middle", MUTED, 30, 280)
    return crop(f.svg(), 60, 50, 590, 400)


def fall():
    f = Fig("kal-fall", 420, "Tilannekuva: omena putoaa Maan pinnan lähellä kohti Maan keskipistettä.", size=34)
    f.path("M20,330 Q300,270 580,330 V410 H20 Z", "#a9d1f0", INK, 3)
    f.path("M20,330 Q300,270 580,330", "none", GOOD, 10)
    f.circle(300, 130, 34, HOT, INK, 3)
    f.path("M300,96 l8,-20", stroke=INK, w=4)
    for dx in (-22, 0, 22): f.line(300 + dx, 84 - abs(dx) / 3, 300 + dx, 34, MUTED, 4, cap="round")
    f.tex(348, 130, r"m", "start", INK, 40)
    f.tex(300, 370, r"\text{Maa, massa } M", "middle", INK, 34, 300)
    return f.svg()


def fall_fbd():
    f = Fig("kal-fallf", 340, "Voimakuvio: putoavaan omenaan vaikuttaa vain paino eli Maan gravitaatiovoima alaspäin.", size=36)
    f.tex(300, 32, r"\text{voimakuvio}", "middle", INK, 32)
    d = FBD(f, scale=1.0, body=(300, 125, 120, 100), a_dir=(0, -1))
    d.force("G", (0, -170), (300, 125), kind="gravity", tex=r"\overline{G}", lab=(34, -10))
    d.draw()
    f.circle(300, 125, 6, INK)
    return crop(f.svg(), 150, 0, 300, 320)


def _sat_scene(f, uid):
    cx, cy, R = 250, 345, 160
    H.earth(f, uid, cx, cy, R)
    f.circle(cx, cy, 7, INK)
    top, sy = cy - R, 70
    f.rect(cx - 16, sy - 16, 32, 32, ALUMINIUM, INK, 2.5, 4)
    for dx in (-56, 22): f.rect(cx + dx, sy - 10, 34, 20, "#4a7fc9", INK, 1.5, 2)
    f.line(cx, cy, cx, sy + 16, INK, 3, "9 7")
    for y in (cy, top, sy): f.line(cx - 12, y, cx + 12, y, INK, 3)
    f.tex(cx - 24, (cy + top) / 2 + 8, r"R", "end", INK, 40, 80)
    f.tex(cx - 24, (top + sy) / 2 + 4, r"h", "end", INK, 40, 80)


def sat(uid="kal-sat-a"):
    f = Fig("kal-sath", 570, "Satelliitti, massa 450 kilogrammaa, 800 kilometriä Maan pinnan yläpuolella; Maan säde R ja korkeus h, ei mittakaavassa.", size=34)
    _sat_scene(f, uid)
    f.tex(250, 541, r"\text{ei mittakaavassa}", "middle", MUTED, 32, 300)
    return crop(f.svg(), 85, 36, 330, 531)


def sat_again():
    """The same picture on the solution slide (its own gradient and clip ids)."""
    return sat("kal-sat-b")


def sat_fbd():
    f = Fig("kal-satf", 300, "Voimakuvio: satelliittiin vaikuttaa vain Maan gravitaatiovoima kohti Maan keskipistettä, kuvassa alaspäin.", size=36)
    f.tex(300, 30, r"\text{voimakuvio}", "middle", INK, 32)
    d = FBD(f, scale=1.0, body=(300, 115, 110, 90), a_dir=(0, -1))
    d.force("F", (0, -150), (300, 115), kind="gravity", tex=r"\overline{F}", lab=(34, -10))
    d.draw()
    f.circle(300, 115, 6, INK)
    return crop(f.svg(), 150, 0, 300, 290)


FIGURES = {"title": title, "scene": scene, "pair": pair, "graph": graph, "opt-big": opt_big, "opt-small": opt_small, "opt-equal": opt_equal, "opt-one": opt_one,
           "radius": radius, "fall": fall, "fall-fbd": fall_fbd, "sat": sat, "sat2": sat_again, "sat-fbd": sat_fbd, "structures": structures}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["sat2"] = _pad(FIGURES["sat2"], b=15)
