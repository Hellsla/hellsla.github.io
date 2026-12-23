"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange. Force arrows are drawn to scale."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_DARK, GRAIN, COPPER, COLD, COLD_LIGHT, n
from fbd import FBD, ground

_spec = importlib.util.spec_from_file_location("fy413_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
g = 9.81


def crop(svg, x, y, w, h):
    import re
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def _cart(f, x, top, w=110, weights=1, dash=False):
    """A cart standing on the surface y = top, left end x; returns its right end."""
    if dash:
        f.rect(x, top - 52, w, 34, "none", MUTED, 2.5, 5, 'stroke-dasharray="7 6"')
        for wx in (x + 24, x + w - 24): f.circle(wx, top - 11, 11, "none", MUTED, 2.5)
        return x + w
    f.rect(x, top - 52, w, 34, COLD_LIGHT, INK, 2.5, 5)
    for wx in (x + 24, x + w - 24):
        f.circle(wx, top - 11, 11, INK); f.circle(wx, top - 11, 4.5, ALUMINIUM)
    for k in range(weights):
        f.rect(x + 14 + 46 * (k % 2), top - 70 - 18 * (k // 2), 36, 18, IRON, INK, 2.5, 3)
    return x + w


def _table(f, x1, x2, top, floor):
    f.rect(x1, top, x2 - x1, 14, SAND_DARK, GRAIN, 2.5, 2)
    f.rect(x1 + 14, top + 14, 15, floor - top - 14, SAND_DARK, GRAIN, 2.5)
    f.rect(x2 - 40, top + 14, 15, floor - top - 14, SAND_DARK, GRAIN, 2.5)
    f.line(x1 - 8, floor, x2 + 70, floor, INK, 3)


def _rig(f, cart_right, top, px, hang_y, hang_h=46):
    """Pulley at the table's end (centre px, top), the string from the cart and the hanging weight."""
    f.rect(px - 22, top, 20, 12, METAL_EDGE, INK, 2)
    f.line(px - 8, top + 4, px, top, IRON, 6)
    page.pulley(f, px, top, 18)
    f.path(f"M{n(cart_right)},{n(top - 18)} H{n(px)} A18,18 0 0 1 {n(px + 18)},{n(top)} V{n(hang_y)}", "none", COPPER, 3.5)
    f.rect(px - 2, hang_y, 40, hang_h, IRON, INK, 2.5, 4)


def _scene(f, motion="", weights=1):
    top = 170
    _table(f, 20, 326, top, 300)
    right = _cart(f, 70, top, weights=weights)
    _rig(f, right, top, 346, 232)
    f.tex(125, 134, r"m_1", "middle", INK, 26)
    f.tex(314, 256, r"m_2", "middle", INK, 28)


def scene():
    f = Fig("kal13-scene", 320, "Tilannekuva: kärry pöydällä, lanka väkipyörän yli riippuvaan punnukseen. Oranssit kiihtyvyysnuolet: kärryllä oikealle ja punnuksella alas, yhtä pitkät.", size=28)
    _scene(f)
    d = FBD(f, 1)
    d.motion(r"\overline{a}", (1, 0), (80, 62), 70, lab=(24, -6))
    d.motion(r"\overline{a}", (0, -1), (414, 205), 70, lab=(22, 0))
    return crop(f.svg(), 6, 22, 440, 292)


def plain():
    f = Fig("kal13-plain", 320, "Tilannekuva: kärry pöydällä, ja siihen sidottu lanka kulkee väkipyörän yli riippuvaan punnukseen.", size=28)
    _scene(f)
    return crop(f.svg(), 6, 72, 396, 240)


def title():
    f = Fig("kal13-title", 340, "Kärry pöydällä ja riippuva punnus langan päissä: ensin nopeudet, sitten yhtä suuret kiihtyvyydet.", size=28)
    _scene(f)
    d = FBD(f, 1)
    f.add('<g class="f" data-f="v">')
    d.motion(r"\overline{v}", (1, 0), (74, 40), 96, lab=(24, -4))
    d.motion(r"\overline{v}", (0, -1), (408, 186), 96, lab=(22, 0))
    f.add('</g><g class="f" data-f="a">')
    d.motion(r"\overline{a}", (1, 0), (74, 80), 64, lab=(24, -4))
    d.motion(r"\overline{a}", (0, -1), (448, 206), 64, lab=(22, 0))
    f.add("</g>")
    return crop(f.svg(), 8, 2, 484, 312)


def same_s():
    f = Fig("kal13-s", 360, "Kärry siirtyy matkan s oikealle ja punnus samassa ajassa matkan s alas. Alkuasemat on piirretty katkoviivalla.", size=28)
    top, s = 170, 80              # the cart and the weight move the same distance s
    _table(f, 20, 326, top, 340)
    _cart(f, 60, top, 80, dash=True)
    right = _cart(f, 60 + s, top, 80)
    f.rect(344, 276 - s, 40, 46, "none", MUTED, 2.5, 4, 'stroke-dasharray="7 6"')
    _rig(f, right, top, 346, 276)
    # the two equal distances
    f.arrow(60, 76, 60 + s, 76, INK, 2.5, 14); f.line(60, 66, 60, 112, MUTED, 2, "5 5"); f.line(60 + s, 66, 60 + s, 112, MUTED, 2, "5 5")
    f.tex(60 + s / 2, 50, "s", "middle", INK, 32)
    f.arrow(410, 276 - s, 410, 276, INK, 2.5, 14); f.line(388, 276 - s, 422, 276 - s, MUTED, 2, "5 5"); f.line(388, 276, 422, 276, MUTED, 2, "5 5")
    f.tex(436, 276 - s / 2, "s", "middle", INK, 32)
    return crop(f.svg(), 6, 24, 446, 328)



def _cart_fbd(f, cx, cy, S, m1, T, sym="T_1"):
    d = FBD(f, S, body=(cx, cy, 96, 48), m=m1, a=(T / m1, 0))
    d.force("G_1", (0, -m1 * g), (cx, cy), "gravity", lab=(30, -2))
    d.force("N", (0, m1 * g), (cx - 28, cy + 24), "normal", surface=0, lab=(-26, 8))
    d.force(sym, (T, 0), (cx + 48, cy), "tension", rope=(1, 0), lab=(4, -28))
    d.draw()


def _hang_fbd(f, cx, cy, S, m2, T, sym="2", wrong=None):
    d = FBD(f, S, body=(cx, cy, 64, 40), m=None if wrong else m2, a=None if wrong else (0, (T - m2 * g) / m2), wrong=wrong)
    d.force(f"G_{sym}", (0, -m2 * g), (cx, cy), "gravity", lab=(34, -4))
    if T: d.force(f"T_{sym}", (0, T), (cx, cy - 20), "tension", rope=(0, 1), lab=(34, 4))
    d.draw()


def pair():
    """Cart 1,0 kg and weight 0,50 kg, both diagrams to one scale (T1 = T2 = 3,27 N)."""
    m1, m2 = 1.0, 0.50; T = m1 * m2 * g / (m1 + m2)
    f = Fig("kal13-pair", 330, "Kärryn ja punnuksen voimakuviot samassa mittakaavassa. Kärry: paino G1 alas, yhtä pitkä tukivoima N ylös ja jännitysvoima T1 oikealle. Punnus: paino G2 alas ja lyhyempi jännitysvoima T2 ylös. T1 ja T2 ovat yhtä pitkät.", size=28)
    f.tex(130, 20, r"\text{kärry}", "middle", MUTED, 28)
    f.tex(460, 20, r"\text{punnus}", "middle", MUTED, 28)
    f.line(330, 8, 330, 322, RULE, 2, "7 7")
    _cart_fbd(f, 150, 180, 12, m1, T)
    _hang_fbd(f, 450, 180, 12, m2, T)
    return crop(f.svg(), 40, 0, 500, 330)


def rest_fall():
    m2 = 0.50
    f = Fig("kal13-rest", 380, "Punnuksen voimakuvio kahdessa tilanteessa. Kun kärryä pidetään paikallaan, jännitysvoima ja paino ovat yhtä pitkät. Kun punnus laskee kiihtyen, jännitysvoima on painoa lyhyempi.", size=28)
    f.tex(125, 24, r"\text{paikallaan}", "middle", INK, 30)
    f.tex(375, 24, r"\text{laskee kiihtyen}", "middle", INK, 30)
    f.line(250, 8, 250, 372, RULE, 2, "7 7")
    _hang_fbd(f, 100, 185, 22, m2, m2 * g)
    _hang_fbd(f, 350, 185, 22, m2, 1.0 * m2 * g / 1.5)
    f.tex(125, 355, r"T = m_2 g", "middle", INK, 30, 220)
    f.tex(375, 355, r"T < m_2 g", "middle", INK, 30, 220)
    return crop(f.svg(), 0, 0, 500, 380)


def _opt(name, T, wrong, label):
    f = Fig(f"kal13-opt-{name}", 300, label, size=24)
    cx, cy = 300, 170
    d = FBD(f, 17, body=(cx, cy, 70, 44), wrong=wrong, m=None if wrong else 0.5, a=None if wrong else (0, (T - 0.5 * g) / 0.5))
    d.force("G_2", (0, -0.5 * g), (cx, cy), "gravity", lab=(36, -8))
    if T: d.force("T_2", (0, T), (cx, cy - 22), "tension", rope=(0, 1), lab=(36, 8))
    d.draw()
    return crop(f.svg(), 210, 12, 180, 260)


def opt_equal():
    return _opt("eq", 0.5 * g, "tension equal to the weight although the body accelerates", "Vaihtoehto: jännitysvoima T2 ylös yhtä pitkä kuin paino G2 alas.")


def opt_less():
    return _opt("less", 0.5 * g / 1.5, None, "Vaihtoehto: jännitysvoima T2 ylös lyhyempi kuin paino G2 alas.")


def opt_more():
    return _opt("more", 0.5 * g * 1.45, "tension larger than the weight although the body accelerates down", "Vaihtoehto: jännitysvoima T2 ylös pidempi kuin paino G2 alas.")


def opt_none():
    return _opt("none", 0, "the string's tension is missing", "Vaihtoehto: vain paino G2 alas, ei jännitysvoimaa.")


def action():
    """The interaction pair of the cart and the string: the two forces on two different bodies (only this pair is drawn)."""
    f = Fig("kal13-act", 340, "Kärryn ja langan vuorovaikutus: lanka vetää kärryä oikealle, ja kärry vetää lankaa vasemmalle yhtä suurella voimalla. Vain tämä voimapari on piirretty.", size=30)
    f.tex(200, 26, r"\text{lanka vetää kärryä}", "middle", INK, 30, 360)
    d = FBD(f, 1, body=(150, 100, 130, 70))
    d.force("T_1", (110, 0), (215, 100), "tension", rope=(1, 0), lab=(0, -32))
    d.draw()
    f.tex(150, 160, r"\text{kärry}", "middle", MUTED, 28)
    f.add('<g class="f" data-f="F">')                    # the reaction: the slide's answer
    f.tex(200, 214, r"\text{kärry vetää lankaa}", "middle", INK, 30, 360)
    d = FBD(f, 1, body=(290, 280, 150, 22))
    d.force("F", (-110, 0), (215, 280), "applied", tex=r"\overline{F}", lab=(0, -32))
    d.draw()
    f.tex(290, 320, r"\text{lanka}", "middle", MUTED, 28)
    f.add("</g>")
    return crop(f.svg(), 10, 0, 390, 345)


def atwood_plain():
    f = Fig("kal13-atw", 300, "Tilannekuva: katosta riippuvan väkipyörän yli kulkevan langan päissä kevyempi kappale m1 ja raskaampi kappale m2.", size=28)
    page.atwood_scene(f, 0, 0, m1h=36, m2h=58)
    f.tex(66, 196, r"m_1", "middle", INK, 28)
    f.tex(202, 244, r"m_2", "middle", INK, 28)
    return crop(f.svg(), 34, 4, 204, 282)


def two_carts():
    f = Fig("kal13-two", 440, "Kaksi koetta: sama riippuva punnus vetää ylemmässä kevyttä kärryä ja alemmassa raskaammin kuormattua kärryä.", size=28)
    for k, (w, mtxt) in enumerate(((0, r"m_1 = 0{,}50\,\text{kg}"), (4, r"m_1 = 1{,}5\,\text{kg}"))):
        top = 110 + 215 * k
        f.rect(20, top, 306, 12, SAND_DARK, GRAIN, 2.5, 2)
        right = _cart(f, 70, top, weights=w)
        _rig(f, right, top, 346, top + 36, 40)
        f.tex(150, top + 46, mtxt, "middle", INK, 28, 290)
    f.line(10, 220, 440, 220, RULE, 2, "7 7")
    return crop(f.svg(), 6, 20, 402, 405)


def air():
    f = Fig("kal13-air", 320, "Tilannekuva: liuku ilmatyynyradalla, liukuun sidottu lanka kulkee radan päässä väkipyörän yli riippuvaan punnukseen.", size=28)
    top = 150
    f.rect(20, top, 310, 30, ALUMINIUM, INK, 2.5, 3)
    for k in range(15): f.circle(36 + 20 * k, top + 8, 2.6, METAL_EDGE)
    for x in (44, 280): f.rect(x, top + 30, 16, 110, METAL_EDGE, INK, 2)
    f.line(10, 290, 430, 290, INK, 3)
    # the glider floats just above the track
    f.path(f"M74,{top - 36} H186 L196,{top - 6} H64 Z", COLD_LIGHT, INK, 2.5)
    f.rect(96, top - 52, 68, 16, IRON, INK, 2.5, 3)
    f.path(f"M188,{top - 18} H346 A18,18 0 0 1 364,{top} V216", "none", COPPER, 3.5)
    page.pulley(f, 346, top, 18); f.line(330, top + 12, 346, top, IRON, 6)
    f.rect(344, 216, 40, 34, IRON, INK, 2.5, 4)
    f.tex(130, 68, r"0{,}25\,\text{kg}", "middle", INK, 28, 200)
    f.tex(364, 322, r"0{,}10\,\text{kg}", "middle", INK, 28, 200)
    return crop(f.svg(), 6, 46, 440, 296)


def air_fbd():
    m1, m2 = 0.25, 0.10; T = m1 * m2 * g / (m1 + m2)
    f = Fig("kal13-airf", 330, "Voimakuviot samassa mittakaavassa. Liuku: paino G1 alas, yhtä pitkä tukivoima N ylös ja jännitysvoima T1 oikealle. Punnus: paino G2 alas ja lyhyempi jännitysvoima T2 ylös.", size=28)
    f.tex(130, 20, r"\text{liuku}", "middle", MUTED, 28)
    f.tex(460, 20, r"\text{punnus}", "middle", MUTED, 28)
    f.line(330, 8, 330, 322, RULE, 2, "7 7")
    _cart_fbd(f, 150, 180, 48, m1, T)
    _hang_fbd(f, 450, 180, 48, m2, T)
    return crop(f.svg(), 40, 0, 500, 330)


def sleds():
    f = Fig("kal13-sled", 200, "Tilannekuva: kaksi kelkkaa jäällä narulla toisiinsa sidottuina. Etummaista kelkkaa, 4,0 kg, vedetään toisella narulla 18 newtonin voimalla; takimmaisen massa on 2,0 kg. Molemmat narut ovat vaakasuorat.", size=34)
    f.rect(0, 150, 600, 26, ICE, ICE_EDGE, 2)
    def sled(x, w):
        f.path(f"M{x},144 H{x + w} q22,0 22,-24", "none", INK, 5)
        for lx in (x + 16, x + w - 16): f.line(lx, 144, lx, 122, INK, 5)
        f.rect(x, 92, w, 30, SAND_DARK, GRAIN, 2.5, 4)
    sled(30, 120); sled(260, 160)
    f.path("M150,107 H260", "none", COPPER, 5)
    f.path("M420,107 H580", "none", COPPER, 5)
    f.tex(120, 56, r"m_2 = 2{,}0\,\text{kg}", "middle", INK, 30, 220)
    f.tex(354, 56, r"m_1 = 4{,}0\,\text{kg}", "middle", INK, 30, 220)
    f.tex(540, 56, r"18\,\text{N}", "middle", INK, 34, 130)
    return crop(f.svg(), 14, 24, 580, 160)


def sleds_fbd():
    F, m1, m2 = 18.0, 4.0, 2.0; a = F / (m1 + m2); T = m2 * a
    f = Fig("kal13-sledf", 400, "Kelkkojen voimakuviot samassa mittakaavassa. Takimmainen: paino, yhtä pitkä tukivoima ja narun jännitysvoima eteenpäin. Etummainen: paino, yhtä pitkä tukivoima, vetovoima F eteenpäin ja lyhyempi narun jännitysvoima taaksepäin.", size=30)
    f.tex(130, 22, r"\text{takimmainen}", "middle", MUTED, 30, 230)
    f.tex(420, 22, r"\text{etummainen}", "middle", MUTED, 30, 230)
    f.line(255, 8, 255, 392, RULE, 2, "7 7")
    S = 4.0
    for cx, m, sym, pulls in ((100, m2, "2", [("T_2", T)]), (410, m1, "1", [("F", F), ("T_1", -T)])):
        cy = 220
        d = FBD(f, S, body=(cx, cy, 80, 48), m=m, a=(a, 0))
        d.force(f"G_{sym}", (0, -m * g), (cx, cy), "gravity", lab=(32, -4))
        d.force(f"N_{sym}", (0, m * g), (cx - 22, cy + 24), "normal", surface=0, lab=(-28, 8), tex=rf"\overline{{N}}_{sym}")
        for name, v in pulls:
            tex = r"\overline{F}" if name == "F" else None
            d.force(name, (v, 0), (cx + (40 if v > 0 else -40), cy), "applied" if name == "F" else "tension",
                    rope=None if name == "F" else (1 if v > 0 else -1, 0), tex=tex, lab=(8, -28) if v > 0 else (-14, -28))
        d.draw()
    return crop(f.svg(), 20, 0, 540, 400)


FIGURES = {"title": title, "plain": plain, "scene": scene, "same-s": same_s, "pair": pair, "rest-fall": rest_fall, "opt-equal": opt_equal,
           "opt-less": opt_less, "opt-more": opt_more, "opt-none": opt_none, "action": action, "atwood": atwood_plain, "two-carts": two_carts,
           "air": air, "air-fbd": air_fbd, "sleds": sleds, "sleds-fbd": sleds_fbd}
