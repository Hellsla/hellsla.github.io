"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The skydiver, the canopy and the ball are the
page's own drawings (figures.py); every force is on a rectangle in a force diagram (scripts/fbd.py), to scale, and the situation
pictures carry only velocity arrows. Velocity is blue, acceleration orange, forces red."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, GLASS, GOOD, GOOD_LIGHT, ALUMINIUM, METAL_EDGE, SAND_LIGHT, COLD_LIGHT, n
from fbd import FBD

_spec = importlib.util.spec_from_file_location("fy414_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
g = 9.81
FV_TEX = r"\overline{F}_\text{v}"


class _OnBody(FBD):
    """Every force starts on the body (teacher, B 815): an air resistance that a figure draws as a push from outside starts at the
    face the air presses on instead. A short one is labelled beside its tail, so that the label stays clear of the rectangle."""
    def force(self, sym, vec, at, kind="other", push=False, lab=None, **kw):
        L = abs(vec[1]) * self.s
        if push and L < self.body[3]: lab = (-28, L + 20 if vec[1] > 0 else -L - 18)
        elif push and lab: lab = (lab[0] - 6, lab[1] - 10)
        return super().force(sym, vec, at, kind, lab=lab, **kw)


class _Rise(_OnBody):
    """The thrown ball: the net force starts on the body, right of the weight, so the weight is labelled on the left."""
    def force(self, sym, vec, at, kind="other", **kw):
        if kind == "gravity": kw["lab"] = (-22, -2)
        return super().force(sym, vec, at, kind, **kw)

    def net(self, at, lab=None):
        if abs(sum(x["vec"][1] for x in self.forces)) * self.s < 60: lab = (36, -8)
        return super().net((self.body[0] + 20, self.body[1]), lab)


class _Chute(_OnBody):
    """The opening canopy: the net force starts on the body, beside the weight."""
    def net(self, at, lab=None):
        return super().net((self.body[0] + 15, self.body[1]), lab)


def _page(fig, cls):
    """A page figure (figures.py) drawn with the slide's force rules."""
    page.FBD = cls
    try: return fig()
    finally: page.FBD = FBD


def _sky(f, x, y, w, h):
    f.rect(x, y, w, h, ICE, None, 0, 16)


def _cloud(f, x, y, s=1.0):
    for dx, dy, r in ((-28, 4, 18), (0, -6, 26), (28, 4, 18), (6, 8, 22)):
        f.circle(x + dx * s, y + dy * s, r * s, WHITE)


def _air(f, x, y, k=4, gap=30):
    """Air streaming past a falling body."""
    for i in range(k):
        f.line(x + i * gap, y - (i % 2) * 10, x + i * gap, y + 42 - (i % 2) * 10, METAL_EDGE, 4, cap="round")


def _plane(f, x, y, s=1.0):
    f.add(f'<g transform="translate({n(x)},{n(y)}) scale({s:g})">')
    f.path("M-80,0 Q-60,-14 40,-12 Q70,-10 84,0 Q70,10 40,10 L-70,8 Z", ALUMINIUM, INK, 2.5)
    f.path("M-10,-6 L-34,-44 L-16,-44 L16,-6 Z", METAL_EDGE, INK, 2)
    f.path("M-70,-4 L-86,-30 L-74,-30 L-56,-4 Z", METAL_EDGE, INK, 2)
    for k in range(4): f.rect(-40 + k * 20, -8, 10, 7, GLASS, INK, 1.5, 2)
    f.add("</g>")


def _diagram(f, cx, cy, Fv_k, px=110, w=100, h=56, a_at=None, a_len=None):
    """A falling jumper's force diagram: G = px figure units, F_v = Fv_k times G from the lower face, to scale."""
    m = 80.0; G = m * g
    d = _OnBody(f, px / G, body=(cx, cy, w, h), m=m, a=(0, -(1 - Fv_k) * g))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(28, -4))
    if Fv_k: d.force("F_v", (0, Fv_k * G), (cx - 24, cy + h / 2), "drag", v_rel=(0, -1), tex=FV_TEX, lab=(-36, 0), push=True)
    d.draw()
    if a_len: d.motion(r"\overline{a}", (0, -1), a_at, a_len, lab=(28, -16))
    return d


def title():
    f = Fig("kal-title", 620, "Laskuvarjohyppääjä putoaa vatsa alaspäin; erillisessä voimakuviossa paino alas ja pienempi ilmanvastus ylös.", size=34)
    _sky(f, 0, 0, 600, 620)
    _cloud(f, 500, 70, 1.1); _cloud(f, 80, 540, 1.0)
    _air(f, 100, 26, 5, 34)
    page.skydiver(f, 180, 170, 2.6, "belly")
    f.add('<g class="f" data-f="v">')
    page.vline(f, 360, 90, 220, sym=r"\overline{v}")
    f.add("</g>")
    f.rect(228, 300, 344, 296, "#fffdf8", RULE, 2, 14)
    f.tex(400, 332, r"\text{voimakuvio}", "middle", MUTED, 30, 220)
    cx, cy, w, h, px = 390, 455, 100, 56, 100
    m = 80.0; G = m * g
    f.rect(cx - w / 2, cy - h / 2, w, h, "#f6f1e6", INK, 2.5)
    d = _OnBody(f, px / G, body=(cx, cy, w, h), m=m, a=(0, -0.5 * g), draw_body=False)
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -4))
    d.force("F_v", (0, 0.5 * G), (cx - 24, cy + h / 2), "drag", v_rel=(0, -1), tex=FV_TEX, lab=(-36, 0), push=True)
    if d.conventions() + d.check(): raise ValueError("title diagram")
    f.add('<g class="f" data-f="G">'); d._arrow(d.forces[0], True, None); f.add("</g>")
    f.add('<g class="f" data-f="F">'); d._arrow(d.forces[1], True, None); f.add("</g>")
    f.add('<g class="f" data-f="F">')
    d.motion(r"\overline{a}", (0, -1), (500, 441), 56, lab=(28, -14))
    f.add("</g>")
    return f.svg()


def poster():
    f = Fig("kal-poster", 360, "Lentokoneesta hypännyt laskuvarjohyppääjä putoaa vatsa alaspäin korkealla maan yläpuolella.", size=30)
    _sky(f, 0, 0, 600, 360)
    f.path("M0,320 Q300,296 600,312 V360 H0 Z", GOOD_LIGHT)
    _cloud(f, 110, 220, 1.0); _cloud(f, 500, 240, 0.8)
    _plane(f, 480, 62, 0.9)
    _air(f, 240, 62, 4, 30)
    page.skydiver(f, 290, 180, 1.9, "belly")
    return f.svg()


def poster_chute():
    f = Fig("kal-posterc", 360, "Laskuvarjohyppääjän varjo on aukeamassa korkealla maan yläpuolella.", size=30)
    _sky(f, 0, 0, 600, 360)
    f.path("M0,320 Q300,296 600,312 V360 H0 Z", GOOD_LIGHT)
    _cloud(f, 110, 150, 1.0); _cloud(f, 500, 210, 0.8)
    page.canopy(f, 300, 230, 1.5, 120, "kal-pc")
    page.skydiver(f, 300, 230, 1.5, "hang")
    return f.svg()


def drag():
    f = Fig("kal-drag", 460, "Tilannekuva: hyppääjä putoaa, nopeus alas. Voimakuvio: paino alas ja ilmanvastus ylös nopeutta vastaan.", size=36)
    _sky(f, 10, 50, 280, 360)
    _air(f, 74, 90, 4, 34)
    page.skydiver(f, 135, 230, 1.9, "belly")
    page.vline(f, 244, 200, 340, sym=r"\overline{v}", lab_dx=8)
    f.tex(150, 436, r"\text{tilannekuva}", "middle", MUTED, 30, 220)
    f.tex(450, 436, r"\text{voimakuvio}", "middle", MUTED, 30, 220)
    _diagram(f, 440, 220, 0.5, px=140, w=110, h=60)
    return f.svg()


def terminal():
    f = Fig("kal-term", 460, "Rajanopeus: nopeus alas, voimakuviossa paino alas ja yhtä pitkä ilmanvastus ylös.", size=36)
    _sky(f, 10, 40, 280, 370)
    _air(f, 74, 66, 4, 34)
    page.skydiver(f, 135, 190, 1.9, "belly")
    page.vline(f, 244, 170, 380, sym=r"\overline{v}", lab_dx=8)
    f.tex(150, 436, r"\text{tilannekuva}", "middle", MUTED, 30, 220)
    f.tex(450, 436, r"\text{voimakuvio}", "middle", MUTED, 30, 220)
    _diagram(f, 430, 200, 1.0, px=145, w=110, h=60)
    f.tex(540, 200, r"a = 0", "middle", MUTED, 36, 110)
    return f.svg()


def masses():
    f = Fig("kal-mass", 460, "Kaksi hyppääjää samassa asennossa vatsa alaspäin: massat varusteineen 60 kg ja 100 kg.", size=36)
    _sky(f, 0, 0, 600, 460)
    _cloud(f, 300, 70, 1.2)
    for x, m in ((150, 60), (450, 100)):
        _air(f, x - 50, 110, 4, 30)
        page.skydiver(f, x, 250, 2.0, "belly")
        f.tex(x, 380, rf"{m}\,\text{{kg}}", "middle", INK, 40, 200)
    return f.svg()


def paper():
    f = Fig("kal-paper", 460, "Sileä paperiarkki ja samanlaisesta arkista rutistettu paperipallo pudotetaan yhtä aikaa levosta.", size=36)
    _sky(f, 0, 0, 600, 460)
    # the flat sheet, seen slightly from above
    f.path("M50,170 L230,140 L290,205 L110,238 Z", WHITE, INK, 3)
    for k in (1, 2, 3):
        f.line(72 + 15 * k, 172 + 13 * k, 215 + 15 * k, 148 + 13 * k, METAL_EDGE, 2)
    # the crumpled ball
    f.path("M420,150 L458,138 L492,158 L500,192 L478,224 L440,232 L408,212 L400,178 Z", WHITE, INK, 3)
    f.path("M420,150 L446,180 L492,158 M446,180 L478,224 M446,180 L408,212 M446,180 L458,138", "none", METAL_EDGE, 2)
    f.line(30, 100, 570, 100, MUTED, 2, "8 7")
    f.tex(300, 60, r"\text{sama massa, sama korkeus}", "middle", INK, 34, 540)
    f.path("M30,410 H570", "none", INK, 4)
    f.tex(170, 370, r"\text{arkki}", "middle", INK, 36, 200)
    f.tex(450, 370, r"\text{pallo}", "middle", INK, 36, 200)
    return f.svg()


def opening():
    f = Fig("kal-open", 460, "Hyppääjän varjo aukeaa. Hyppääjä putosi juuri ennen avaamista rajanopeudella.", size=36)
    _sky(f, 0, 0, 600, 460)
    _cloud(f, 100, 130, 1.0); _cloud(f, 500, 330, 1.0)
    page.canopy(f, 300, 300, 2.0, 100, "kal-op")
    page.skydiver(f, 300, 300, 2.0, "hang")
    return f.svg()


def ex_scene():
    f = Fig("kal-exs", 460, "Varjo on aukeamassa; hyppääjän nopeus osoittaa alas.", size=38)
    _sky(f, 0, 0, 600, 460)
    _cloud(f, 100, 340, 1.0)
    page.canopy(f, 270, 300, 2.0, 130, "kal-ex")
    page.skydiver(f, 270, 300, 2.0, "hang")
    page.vline(f, 440, 230, 380, sym=r"\overline{v}")
    return f.svg()


def ex_fbd():
    """The worked example to scale: m = 85,0 kg, F_v = 2,40 kN, G = 834 N, positive down."""
    m, Fv = page.EX["m"], page.EX["Fv"]
    G = m * g; s = 0.11
    f = Fig("kal-exf", 500, "Voimakuvio: paino G keskipisteestä alas, ilmanvastus F_v yläpinnasta ylös noin 2,9-kertaisena painoon; kiihtyvyys ylös, positiivinen suunta alas.", size=38)
    f.tex(250, 24, r"\text{voimakuvio}", "middle", MUTED, 34, 240)
    cx, cy, w, h = 220, 350, 130, 64
    d = FBD(f, s, body=(cx, cy, w, h), m=m, a=(0, (Fv - G) / m))
    d.force("F_v", (0, Fv), (cx - 26, cy - h / 2), "drag", v_rel=(0, -1), tex=FV_TEX, lab=(-42, 14))
    d.force("G", (0, -G), (cx, cy), "gravity", lab=(30, -4))
    d.draw()
    d.motion(r"\overline{a}", (0, 1), (370, 340), 120, lab=(34, 10))
    f.arrow(500, 260, 500, 390, MUTED, 3, 14)
    f.tex(500, 420, r"y", "middle", MUTED, 38, 60)
    return f.svg().replace('viewBox="0 0 600 500"', 'viewBox="60 0 480 440"')


def video():
    f = Fig("kal-video", 460, "Kaksi hyppääjää: kuvaaja putoaa ilman avattua varjoa, toisen varjo on auki. Kummankin nopeus on alas.", size=36)
    _sky(f, 0, 0, 600, 460)
    page.skydiver(f, 130, 170, 1.8, "belly")
    f.rect(206, 148, 34, 24, INK, None, 0, 5); f.circle(240, 160, 9, COLD_LIGHT, INK, 2)
    long = figlib.TEXTS.get("kuvaaja", "kuvaaja") != "kuvaaja"   # "camera operator" needs a wider box
    f.tex(150 if long else 135, 45, r"\text{kuvaaja}", "middle", INK, 36, 290 if long else 220)
    page.canopy(f, 450, 330, 1.6, 110, "kal-vd")
    page.skydiver(f, 450, 330, 1.6, "hang")
    f.tex(450, 45, r"\text{hyppääjä}", "middle", INK, 36, 220)
    f.add('<g class="f" data-f="v">')
    page.vline(f, 135, 240, 440, sym=r"\overline{v}")
    page.vline(f, 540, 290, 370, sym=r"\overline{v}", lab_dx=8)
    f.add("</g>")
    return f.svg()


def _t(text):
    """A string of a page figure as it reads in the language being drawn."""
    if "\\text{" in text: return re.sub(r"(\\text\{)([^{}]*)\}", lambda m: m[1] + figlib.TEXTS.get(m[2], m[2]) + "}", text)
    return figlib.TEXTS.get(text, text)


def _widen(svg, text, w, dx=0, dy=0):
    """The label holding `text` in a page figure: a wider box (so it does not wrap when enlarged), moved by dx, dy."""
    text = _t(text)
    for m in re.finditer(r'<foreignObject x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)"[^>]*>(?:(?!</foreignObject>).)*</foreignObject>', svg):
        if text in m[0]:
            x, width = float(m[1]), float(m[3])
            align = "flex-start" if "justify-content:flex-start" in m[0] else "center"
            nx = x if align == "flex-start" else x - (w - width) / 2
            new = m[0].replace(f'x="{m[1]}" y="{m[2]}" width="{m[3]}"', f'x="{nx + dx:g}" y="{float(m[2]) + dy:g}" width="{w}"')
            svg = svg.replace(m[0], new)
    return svg


def phases():
    svg = _page(page.pudotus, _OnBody)
    svg = _widen(svg, r"\text{alussa}", 180); svg = _widen(svg, r"\text{kiihtyy}", 180); svg = _widen(svg, r"\text{rajanopeus}", 196)
    for t in (r"$F_\text{v} = 0$", r"$F_\text{v} &lt; G$", r"$F_\text{v} < G$", r"$F_\text{v} = G$", r"$a = 0$", r"$v = 0$"):
        svg = _widen(svg, t, 150)
    return svg


def vt():
    svg = page.vt()
    svg = _widen(svg, r"m = 100", 200); svg = _widen(svg, r"m = 60", 200)
    svg = _widen(svg, "ilman ilmanvastusta", 380)
    svg = _widen(svg, r"v\ (\text{m/s})", 160); svg = _widen(svg, r"t\ (\text{s})", 100)
    return svg.replace('viewBox="0 0 600 360"', 'viewBox="0 -8 660 376"')


def ylos():
    svg = _page(page.ylos, _Rise).replace(_t("Erillään vihreä ontto"), _t("Keskipisteestä vihreä ontto"))
    svg = _widen(svg, r"\text{nousee}", 180); svg = _widen(svg, r"\text{putoaa}", 180)
    return svg


def chute():
    svg = _page(page.varjo, _Chute).replace(
        _t("Erillään vihreä ontto kokonaisvoiman nuoli ylös ja oranssi"), _t("Keskipisteestä vihreä ontto kokonaisvoiman nuoli ylös, erillään oranssi"))
    svg = _widen(svg, r"$\text{rajanopeus}$", 190); svg = _widen(svg, r"\text{varjo aukeaa}", 196); svg = _widen(svg, r"\text{uusi rajanopeus}", 200)
    svg = _widen(svg, r"$a = 0$", 110, 8)
    # the first column's "a = 0" clear of the column divider
    m = re.search(r'<foreignObject x="([\d.-]+)"(?=(?:(?!</foreignObject>).)*\$a = 0\$)', svg)
    svg = svg[:m.start(1)] + f"{float(m[1]) - 10:g}" + svg[m.end(1):]
    return svg.replace('viewBox="0 0 600 500"', 'viewBox="0 0 632 500"')


FIGURES = {"title": title, "poster": poster, "poster-chute": poster_chute, "drag": drag, "terminal": terminal, "masses": masses,
           "paper": paper, "opening": opening, "ex-scene": ex_scene, "ex-fbd": ex_fbd, "video": video, "phases": phases,
           "vt": vt, "ylos": ylos, "chute": chute}
