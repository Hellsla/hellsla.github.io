"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange; water and materials as in figures.py."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, INK, MUTED, WHITE, SAND, GRAIN, GLASS, COLD, WATER, WATER_LIGHT, ALUMINIUM, IRON, ICE, METAL_EDGE, n
from fbd import FBD, FORCE
import herolib as H
from herolib import grad

FN = r"\overline{F}_\text{noste}"
# every force starts on the body (teacher, B 815): the buoyancy at the lower face, pointing up
_spec = importlib.util.spec_from_file_location("fy417_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


class _OnBody(FBD):
    """A page figure's buoyancy drawn as a push from below starts at the lower face instead; labelled below its tail."""
    def force(self, sym, vec, at, kind="other", push=False, lab=None, **kw):
        L = abs(vec[1]) * self.s
        if push: lab = (-28, L + 22)
        return super().force(sym, vec, at, kind, lab=lab, **kw)


def ydin():
    """The page's Ydinajatus figure (the simulation slides' poster) with the slide's force rules."""
    page.FBD = _OnBody
    try: return page.ydin()
    finally: page.FBD = FBD


def place(fi, other):
    """A force label's place: `other` when "noste" is translated to a longer word (the arrows stay where they are)."""
    return fi if figlib.TEXTS.get("noste", "noste") == "noste" else other


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def tank(f, x, y, w, h, top, gid):
    """A glass tank with its top left corner x, y; the water surface at height `top` (figure y)."""
    f.rect(x, y, w, h, GLASS, INK, 3)
    f.rect(x + 1.5, top, w - 3, y + h - top - 1.5, grad(f, gid, WATER_LIGHT, WATER), "none", 0)
    f.line(x + 1.5, top, x + w - 1.5, top, COLD, 2.5)
    f.path(f"M{n(x)},{n(y)} V{n(y + h)} H{n(x + w)} V{n(y)}", "none", INK, 3)


def wood(f, x, y, s):
    f.rect(x, y, s, s, SAND, INK, 3)
    for k in (1, 2, 3):
        f.path(f"M{n(x + 5)},{n(y + k * s / 4)} q{n(s / 4)},-5 {n(s / 2)},0 t{n(s / 2 - 10)},0", "none", GRAIN, 2)


def step(f, key, draw):
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def title():
    f = Fig("kal-title", 520, "Puukuutio kelluu vedessä levossa. Erillisessä voimakuviossa paino alas ja noste ylös, yhtä pitkinä.", size=34)
    tank(f, 30, 60, 320, 430, 200, "kal-t-w")
    wood(f, 100, 128, 180)          # 60 % of the height under the surface
    f.line(375, 30, 375, 505, "#c9c2b2", 2, "6 6")
    cx, cy = 490, 260
    def draw(sym):
        d = FBD(f, 1.0, body=(cx, cy, 120, 80), a_dir=None, wrong="one force at a time (a reveal step)", draw_body=False)
        if sym == "G": d.force("G", (0, -150), (cx, cy), "gravity", lab=(36, -8))
        else: d.force("F_noste", (0, 150), (cx - 32, cy + 40), "buoyancy", tex=FN, lab=place((-30, 178), (0, -24)))
        d.draw()
    f.rect(cx - 60, cy - 40, 120, 80, "#f6f1e6", INK, 3)
    step(f, "G", lambda: draw("G")); step(f, "F", lambda: draw("F"))
    return crop(f.svg(), 20, 30, 580, 490)


def _opt(name, desc, Fn, wrong):
    f = Fig(f"kal-opt-{name}", 340, desc, width=300, size=34)
    d = FBD(f, 1.0, body=(140, 130, 100, 60), a_dir=None, wrong=wrong)
    d.force("G", (0, -100), (140, 130), "gravity", lab=(34, -6))
    if Fn: d.force("F_noste", (0, Fn), (110, 160), "buoyancy", tex=FN, lab=place((-36, Fn + 24), (-44, Fn + 24)))
    d.draw()
    return f.svg()


def opt_a(): return _opt("a", "Voimakuvio: vain paino alas.", 0, "the buoyancy is missing")
def opt_b(): return _opt("b", "Voimakuvio: paino alas ja sitä lyhyempi noste ylös.", 37, None)
def opt_c(): return _opt("c", "Voimakuvio: paino alas ja yhtä pitkä noste ylös.", 100, "equal forces although the body starts to sink")
def opt_d(): return _opt("d", "Voimakuvio: paino alas ja sitä pidempi noste ylös.", 125, "buoyancy longer than weight although the body sinks")


def pressure():
    """Pressure forces on a submerged cube: longer the deeper (proportional to the depth from the surface)."""
    f = Fig("kal-press", 460, "Kokonaan veden alla oleva kuutio: veden painevoimat ovat sitä suurempia, mitä syvemmällä pinta on. Sivuvoimat kumoavat toisensa.", size=32)
    surf = 50
    tank(f, 40, 20, 520, 420, surf, "kal-p-w")
    f.rect(180, 130, 240, 200, SAND, INK, 3)
    k = 0.35                                        # each arrow starts on the face the water presses on and points into the cube
    for x in (270, 300, 330):
        f.arrow(x, 130, x, 130 + k * (130 - surf), FORCE, 6, 18)
        f.arrow(x, 330, x, 330 - k * (330 - surf), FORCE, 6, 18)
    for y in (180, 250):
        L = k * (y - surf)
        f.arrow(180, y, 180 + L, y, FORCE, 6, 18)
        f.arrow(420, y, 420 - L, y, FORCE, 6, 18)
    return f.svg()


def lump():
    """Body and a water lump of the same size, each with its force diagram: the same buoyancy."""
    f = Fig("kal-lump", 500, "Vasemmalla alumiinikappale veden alla, oikealla samankokoinen nestemöhkäle. Voimakuvioissa noste on kummallakin yhtä suuri; möhkäleen paino on nosteen suuruinen, kappaleen paino suurempi.", size=34)
    for ox, title, gid in ((0, r"\text{kappale}", "kal-l1"), (320, r"\text{vesimöhkäle}", "kal-l2")):
        f.tex(ox + 140, 26, title, "middle", INK, 34, 270)
        tank(f, ox + 60, 50, 160, 130, 70, gid)
        if ox == 0:
            f.rect(ox + 110, 100, 60, 60, ALUMINIUM, INK, 3, 3)
        else:
            f.rect(ox + 110, 100, 60, 60, "none", INK, 3, 3, extra='stroke-dasharray="7 5"')
        cx, cy = ox + 140, 290
        Gn = 162 if ox == 0 else 60
        d = FBD(f, 1.0, body=(cx, cy, 80, 46), a_dir=(0, -1) if ox == 0 else (0, 0))
        d.force("G", (0, -Gn), (cx, cy), "gravity", lab=(32, -6))
        d.force("F_noste", (0, 60), (cx - 26, cy + 23), "buoyancy", tex=FN, lab=place((-36, 88), (0, -24)))
        d.draw()
    f.line(300, 20, 300, 490, "#c9c2b2", 2, "6 6")
    return f.svg()


def depth():
    """Same rigid metal cube on a thread at two depths; the same three forces, so the same buoyancy."""
    f = Fig("kal-depth", 430, "Sama metallikuutio langassa kahdella syvyydellä. Molemmissa voimakuvioissa paino alas sekä jännitysvoima ja noste ylös, "
            "samanpituisina kuvioiden välillä.", width=750, size=34)
    tank(f, 30, 40, place(330, 310), 370, 90, "kal-d-w")
    for x, y, lab in ((100, 130, "1"), (240, 300, "2")):
        f.line(x + 30, 20, x + 30, y, INK, 3)
        f.rect(x, y, 60, 60, ALUMINIUM, INK, 3, 3)
        f.tex(x - 24, y + 30, lab, "middle", INK, 36, 40)
    for cx, lab in ((500, "1"), (680, "2")):
        f.tex(cx, 50, lab, "middle", INK, 36, 40)
        def arrows(cx=cx):
            d = FBD(f, 1.0, body=(cx, 200, 70, 44), a_dir=(0, 0))
            d.force("G", (0, -110), (cx, 200), "gravity", lab=(34, -8))
            d.force("T", (0, 70), (cx + 18, 178), "tension", rope=(0, 1), lab=(28, 0))
            d.force("F_noste", (0, 40), (cx - 20, 222), "buoyancy", tex=FN, lab=place((-42, 60), (-52, 60)))
            d.draw()
        step(f, "eq", arrows)
    return f.svg()


def states():
    """Sinking, floating and rising: the same forces as in the page's figure, with room for the large labels."""
    f = Fig("kal-states", 540, "Kolme tilannetta vedessä. Uppoava alumiinikappale: noste painoa pienempi. Kelluva puukappale: noste ja paino yhtä suuret. "
            "Nouseva puukappale kokonaan veden alla: noste painoa suurempi.", size=32)
    cols = ((0, r"\text{uppoaa}", 100, 37, 100, r"F_\text{noste} < G"), (200, r"\text{kelluu}", 60, 60, 40, r"F_\text{noste} = G"),
            (400, r"\text{nousee}", 60, 100, 106, r"F_\text{noste} > G"))
    for ox, title, Gn, Fn, by, rel in cols:
        f.tex(ox + 100, 24, title, "middle", INK, 32, 190)
        tank(f, ox + 30, 48, 140, 130, 80, f"kal-s{ox}")
        if ox == 0:
            f.rect(ox + 75, by, 50, 50, ALUMINIUM, INK, 3, 3)
        else:
            wood(f, ox + 75, by if ox == 400 else 60, 50)
        d = FBD(f, 1.0, body=(ox + 100, 300, 70, 44), a_dir=(0, -1) if ox == 0 else (0, 0) if ox == 200 else (0, 1))
        d.force("G", (0, -Gn), (ox + 100, 300), "gravity", lab=(38, -6))
        d.force("F_noste", (0, Fn), (ox + 78, 322), "buoyancy", tex=FN, lab=place((-32, Fn + 26), (0, -24 if Fn > 50 else -46)))
        d.draw()
        f.tex(ox + 100, 512, rel, "middle", INK, place(30, 26), 190)
    f.line(200, 40, 200, 520, "#c9c2b2", 2, "6 6"); f.line(400, 40, 400, 530, "#c9c2b2", 2, "6 6")
    return f.svg()


def floating():
    """A floating block with its whole and submerged height marked, and the force diagram."""
    f = Fig("kal-float", 430, "Puukuutio kelluu levossa: koko tilavuus V ja veden alla oleva tilavuus V syrj. Voimakuviossa paino ja noste yhtä pitkinä.", size=34)
    tank(f, 90, 40, 260, 340, 170, "kal-f-w")
    wood(f, 150, 114, 140)          # 60 % under the surface
    f.line(60, 114, 60, 254, MUTED, 2); f.line(50, 114, 70, 114, MUTED, 2); f.line(50, 254, 70, 254, MUTED, 2)
    f.tex(34, 184, "V", "middle", MUTED, 36, 40)
    f.line(375, 170, 375, 254, MUTED, 2); f.line(365, 170, 385, 170, MUTED, 2); f.line(365, 254, 385, 254, MUTED, 2)
    f.tex(420, 218, r"V_\text{syrj}", "middle", MUTED, 34, 90)
    d = FBD(f, 1.0, body=(530, 190, 90, 56), a_dir=(0, 0))
    d.force("G", (0, -110), (530, 190), "gravity", lab=(32, -8))
    d.force("F_noste", (0, 110), (504, 218), "buoyancy", tex=FN, lab=place((-64, -2), (0, -24)))
    d.draw()
    return crop(f.svg(), 14, 20, 570, 380)


def cube():
    f = Fig("kal-cube", 420, "Tilannekuva: puukuutio, jonka sivu on 10,0 senttimetriä, kelluu vedessä. Alapinnan syvyys h on kysytty.", size=34)
    tank(f, 60, 40, 340, 340, 170, "kal-c-w")
    wood(f, 140, 110, 168)           # 64 % of 168 = 108 px under the surface
    f.line(140, 30, 308, 30, INK, 2.5)
    for x in (140, 308): f.line(x, 18, x, 42, INK, 2.5)
    f.tex(224, -4, r"10{,}0\,\text{cm}", "middle", INK, 36, 220)
    f.line(335, 170, 335, 278, INK, 2.5); f.line(325, 170, 345, 170, INK, 2.5); f.line(325, 278, 345, 278, INK, 2.5)
    f.tex(372, 224, "h", "middle", INK, 40, 40)
    return crop(f.svg(), 40, -36, 380, 436)


def cube_fbd():
    f = Fig("kal-cubef", 360, "Voimakuvio: paino G alas ja noste F noste ylös, yhtä pitkinä.", size=36)
    d = FBD(f, 1.0, body=(300, 160, 130, 70), a_dir=(0, 0))
    d.force("G", (0, -100), (300, 160), "gravity", lab=(36, -8))
    d.force("F_noste", (0, 100), (262, 195), "buoyancy", tex=FN, lab=place((-30, 128), (0, -24)))
    d.draw()
    return crop(f.svg(), 140, 50, 320, 300)


def balloon():
    """Helium balloon pressed against the ceiling: situation and force diagram (N from the ceiling, down)."""
    f = Fig("kal-balloon", 440, "Heliumpallo painuu kattoa vasten. Voimakuviossa noste ylös on yhtä suuri kuin paino ja katon tukivoima yhteensä.", size=34)
    f.line(30, 60, 270, 60, INK, 5)
    for k in range(12): f.line(40 + 20 * k, 60, 54 + 20 * k, 42, MUTED, 2.5)
    f.add('<ellipse cx="150" cy="135" rx="62" ry="73" fill="#e0655a" stroke="#1f2933" stroke-width="3"/>')
    f.path("M140,206 L160,206 L150,218 Z", "#c0563a", INK, 2)
    f.path("M150,218 q-18,40 6,80 t-4,100", "none", INK, 2.5)
    f.line(300, 30, 300, 420, "#c9c2b2", 2, "6 6")
    cx, cy = 460, 220
    d = FBD(f, 1.0, body=(cx, cy, 100, 60), a_dir=(0, 0))
    d.force("G", (0, -70), (cx, cy), "gravity", lab=(34, -8))
    d.force("F_noste", (0, 140), (cx - 26, cy + 30), "buoyancy", tex=FN, lab=place((-34, 166), (0, -24)))
    d.force("N", (0, -70), (cx + 34, cy - 30), "normal", surface=0, outward=(0, -1), lab=(24, -88))
    d.draw()
    return f.svg()


def hang():
    """A stone on a thread under water: situation and force diagram, T + F_noste = G."""
    f = Fig("kal-hang", 440, "Kivi roikkuu langassa kokonaan veden alla levossa. Voimakuviossa jännitysvoima ja noste ylös ovat yhteensä yhtä pitkät kuin paino alas.", size=34)
    f.line(90, 40, 210, 40, INK, 5)
    tank(f, 40, 110, 220, 310, 170, "kal-h-w")
    f.line(150, 40, 150, 260, INK, 3)
    f.path("M118,268 Q112,250 140,246 Q176,240 188,266 Q196,300 168,310 Q126,318 112,296 Z", "#8d96a3", INK, 3)
    f.line(290, 20, 290, 430, "#c9c2b2", 2, "6 6")
    cx, cy = 450, 220
    d = FBD(f, 1.0, body=(cx, cy, 100, 60), a_dir=(0, 0))
    d.force("G", (0, -150), (cx, cy), "gravity", lab=(36, -8))
    d.force("T", (0, 90), (cx + 24, cy - 30), "tension", rope=(0, 1), lab=(32, 0))
    d.force("F_noste", (0, 60), (cx - 26, cy + 30), "buoyancy", tex=FN, lab=place((-42, 82), (-56, 82)))
    d.draw()
    return f.svg()


FIGURES = {"title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "pressure": pressure, "ydin": ydin,
           "lump": lump, "states": states, "depth": depth, "floating": floating, "cube": cube, "cube-fbd": cube_fbd, "balloon": balloon, "hang": hang}
