"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red. Situation pictures carry no forces; forces are on force diagrams."""
import pathlib
import importlib.util
import figlib
from figlib import (Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, GLASS, COLD, COLD_LIGHT, HOT, HOT_LIGHT, HEAT_LIGHT,
                    GOOD, SAND_LIGHT, SAND, SAND_DARK, ALUMINIUM, METAL_EDGE, IRON, COPPER)
from fbd import FBD, ground, VELOCITY

_spec = importlib.util.spec_from_file_location("fy43_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)


def _v(f, x1, y1, x2, y2, lx, ly, size=34):
    f.arrow(x1, y1, x2, y2, VELOCITY, 6, 20)
    f.tex(lx, ly, r"\overline{v}", "middle", VELOCITY, size)


def title():
    """A curling stone gliding on the ice after the release; the thrower's hand stays behind."""
    f = Fig("kal-title", 560, "Curlingkivi liukuu jäällä oikealle irrotuksen jälkeen, ja heittäjän käsi on jäänyt taakse.", size=34)
    f.rect(0, 0, 600, 560, ICE, ICE_EDGE, 2, 18)
    for rx, ry, c in ((170, 56, COLD), (116, 38, WHITE), (68, 22, HOT), (24, 8, WHITE)):
        f.add(f'<ellipse cx="390" cy="465" rx="{rx}" ry="{ry}" fill="{c}" stroke="{INK}" stroke-width="2"/>')
    for k, (y, L) in enumerate(((290, 60), (330, 90), (370, 50))):
        f.path(f"M{150 - L},{y} h{L}", stroke=MUTED, w=5, extra='stroke-linecap="round"')
    page.stone(f, 325, 390, 300, HOT, "kal-title-granite")
    f.circle(48, 245, 20, SAND_LIGHT, INK, 2.5)
    f.path("M0,216 Q16,226 32,237", stroke=COLD, w=24, extra='stroke-linecap="round"')
    _v(f, 190, 115, 470, 115, 330, 70, 52)
    return f.svg().replace('viewBox="0 0 600 560"', 'viewBox="0 0 600 560"')


def box():
    f = Fig("kal-box", 340, "Käsi on juuri päästänyt laatikosta irti, ja laatikko liukuu lattialla oikealle.", size=30)
    ground(f, 20, 580, 260)
    f.path("M20,190 L120,205", stroke=COLD, w=30, extra='stroke-linecap="round"')
    f.circle(135, 208, 20, SAND_LIGHT, INK, 2.5)
    f.rect(260, 160, 130, 100, SAND, INK, 3, 6)
    f.rect(278, 178, 94, 64, SAND_LIGHT, SAND_DARK, 2)
    _v(f, 265, 115, 405, 115, 440, 118, 40)
    return f.svg()


def interactions():
    f = Fig("kal-inter", 600, "Kolme vuorovaikutusta: käsi työntää laatikkoa, naru vetää pulkkaa ja Maa vetää omenaa.", size=32)
    f.tex(20, 36, r"\text{käsi ja laatikko}", "start", INK, 32, 300)
    ground(f, 20, 440, 170)
    f.rect(250, 80, 120, 90, SAND, INK, 3, 6)
    f.path("M60,110 L215,125", stroke=COLD, w=28, extra='stroke-linecap="round"')
    f.circle(232, 126, 18, SAND_LIGHT, INK, 2.5)
    f.tex(20, 236, r"\text{naru ja pulkka}", "start", INK, 32, 300)
    ground(f, 20, 440, 370)
    f.path("M220,352 H390 Q420,352 420,326", stroke=INK, w=6)
    f.rect(230, 316, 150, 28, HOT, INK, 3, 8)
    f.line(230, 330, 80, 275, INK, 4)
    f.circle(78, 274, 14, SAND_LIGHT, INK, 2.5)
    f.tex(20, 436, r"\text{Maa ja omena}", "start", INK, 32, 300)
    f.circle(230, 500, 26, HOT, INK, 2.5)
    f.path("M230,474 q2,-10 14,-14", stroke=INK, w=4)
    f.path("M40,600 Q230,540 420,600 Z", GOOD, INK, 2.5)
    return f.svg()


def bike():
    f = Fig("kal-bike", 360, "Pyöräilijä rullaa suoralla tiellä polkematta oikealle, ja nopeus pienenee.", size=30)
    ground(f, 20, 480, 300)
    for x in (140, 350):
        f.circle(x, 240, 58, "none", INK, 8); f.circle(x, 240, 6, INK)
    f.path("M140,240 L220,240 L190,170 Z M220,240 L320,170 L190,170 M320,170 L350,240", stroke=HOT, w=8)
    f.line(178, 165, 205, 165, INK, 9, cap="round")
    f.path("M320,170 L312,145 h26", stroke=INK, w=7)
    f.path("M190,160 Q215,100 270,95", stroke=COLD, w=30, extra='stroke-linecap="round"')
    f.path("M190,160 L250,190 L222,240", stroke=INK, w=18, extra='stroke-linecap="round" stroke-linejoin="round"')
    f.path("M268,100 L318,142", stroke=COLD, w=14, extra='stroke-linecap="round"')
    f.circle(296, 70, 24, SAND_LIGHT, INK, 2.5)
    _v(f, 360, 90, 460, 90, 410, 62, 38)
    return f.svg()


def bike_fbd():
    f = Fig("kal-bikef", 420, "Voimakuvio: rullaavaan pyörään ja pyöräilijään vaikuttavat paino, tien tukivoima, vierimisvastus taaksepäin ja ilmanvastus taaksepäin.", size=36)
    cx, cy, w, h = 270, 200, 150, 90
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(-1, 0))
    d.force("G", (0, -135), (cx, cy), "gravity", lab=(30, -10))
    d.force("N", (0, 135), (cx - 40, cy + h / 2), "normal", surface=0, lab=(-32, 10))
    d.force("F_r", (-70, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, lab=(-18, 34), tex=r"\overline{F}_\text{r}")
    d.force("F_v", (-70, 0), (cx + w / 2, cy - 22), "drag", v_rel=(1, 0), tex=r"\overline{F}_\text{v}", lab=(100, -4))
    d.draw()
    return f.svg()


def pot():
    f = Fig("kal-pot", 420, "Kukkaruukku lepää paikallaan pöydällä.", size=30)
    f.rect(60, 270, 380, 24, SAND, INK, 3, 4)
    f.rect(90, 294, 18, 100, SAND_DARK, INK, 2); f.rect(392, 294, 18, 100, SAND_DARK, INK, 2)
    f.line(30, 394, 470, 394, INK, 3)
    f.path("M200,180 L300,180 L284,270 L216,270 Z", COPPER, INK, 3)
    f.rect(190, 164, 120, 22, COPPER, INK, 3, 4)
    for x, y, tx in ((250, 100, 250), (210, 112, 222), (292, 116, 280)):
        f.path(f"M{tx},164 L{x},{y}", stroke=GOOD, w=6)
        f.circle(x, y, 20, HOT_LIGHT, INK, 2); f.circle(x, y, 7, HEAT_LIGHT)
    return f.svg()


def pot_fbd():
    f = Fig("kal-potf", 420, "Voimakuvio: ruukkuun vaikuttavat paino alas ja pöydän tukivoima ylös, yhtä suurina.", size=36)
    cx, cy, w, h = 250, 200, 120, 90
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(0, 0))
    d.force("G", (0, -140), (cx, cy), "gravity", lab=(30, -12))
    d.force("N", (0, 140), (cx + 30, cy + h / 2), "normal", surface=0, lab=(32, 14))
    d.draw()
    return f.svg()


def rocket_pair():
    f = Fig("kal-rocket", 460, "Vuorovaikutuspari erikseen: kaasut työntävät rakettia ylöspäin ja raketti kaasuja alaspäin yhtä suurella voimalla.", size=34)
    f.tex(110, 40, r"\text{raketti}", "middle", INK, 34, 180)
    f.tex(360, 40, r"\text{kaasut}", "middle", INK, 34, 180)
    a = FBD(f, 1.0, body=(110, 180, 90, 150), a_dir=(0, 1))
    a.force("F_KR", (0, 120), (110, 255), "applied", tex=r"\overline{F}_\text{KR}", lab=(86, 94))
    a.draw()
    b = FBD(f, 1.0, body=(360, 310, 130, 90), a_dir=(0, -1))
    b.force("F_RK", (0, -120), (360, 265), "applied", tex=r"\overline{F}_\text{RK}", lab=(110, -96))
    b.draw()
    return f.svg()


def astro():
    f = Fig("kal-astro", 420, "Astronautti on työntänyt työkalupakin irti: astronautti liukuu vasemmalle hitaasti ja pakki oikealle nopeammin.", size=34)
    f.rect(0, 0, 600, 420, "#101a2b", None, 0, 16)
    for k in range(36):
        f.circle((k * 137) % 590 + 5, (k * 83) % 410 + 5, 1.6, WHITE)
    f.rect(98, 180, 40, 100, METAL_EDGE, INK, 2, 10)
    f.path("M170,280 L150,350 M195,280 L215,350", stroke=ALUMINIUM, w=30, extra='stroke-linecap="round"')
    f.rect(130, 170, 100, 120, ALUMINIUM, INK, 3, 30)
    f.path("M205,205 L272,215", stroke=ALUMINIUM, w=26, extra='stroke-linecap="round"')
    f.circle(182, 130, 48, WHITE, INK, 3); f.rect(172, 108, 52, 42, "#245a7a", INK, 2, 18)
    f.rect(370, 190, 110, 70, HOT, WHITE, 3, 8); f.path("M400,190 v-18 h50 v18", stroke=WHITE, w=7)
    f.arrow(160, 60, 85, 60, "#6fb3f2", 7, 22)
    f.tex(195, 58, r"\overline{v}_\text{A}", "middle", "#6fb3f2", 40)
    f.arrow(375, 140, 545, 140, "#6fb3f2", 7, 22)
    f.tex(470, 105, r"\overline{v}_\text{P}", "middle", "#6fb3f2", 40)
    return f.svg()


def _slide_option(fid, label, forward, back):
    """The stone sliding to the right: weight, normal force and, per option, a forward and/or a backward force."""
    f = Fig(fid, 420, label, size=34)
    cx, cy, w, h = 160, 205, 100, 66
    wrong = None if (back and not forward) else "a misconception to choose against"
    d = FBD(f, 1.0, body=(cx, cy, w, h), a_dir=(-1, 0), wrong=wrong)
    d.force("G", (0, -135), (cx, cy), "gravity", lab=(-30, -6))
    d.force("N", (0, 135), (cx + 24, cy + h / 2), "normal", surface=0, lab=(30, 14))
    if forward:
        d.force("F", (88, 0), (cx + w / 2, cy), "applied", lab=(2, -30))
    if back:
        d.force("F_mu", (-50, 0), (cx - w / 2, cy + h / 2), "friction", surface=0, lab=(-22, 34))
    d.draw()
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="0 20 325 390"')


def opt_a():
    return _slide_option("kal-oa", "Vaihtoehto: vain paino ja tukivoima.", False, False)


def opt_b():
    return _slide_option("kal-ob", "Vaihtoehto: paino, tukivoima ja voima eteenpäin.", True, False)


def opt_c():
    return _slide_option("kal-oc", "Vaihtoehto: paino, tukivoima ja pieni kitka taaksepäin.", False, True)


def opt_d():
    return _slide_option("kal-od", "Vaihtoehto: paino, tukivoima, voima eteenpäin ja kitka taaksepäin.", True, True)


def _cart(fid, label, la, lb):
    f = Fig(fid, 420, label, size=34)
    wrong = None if la == lb else "the two forces of an interaction pair differ in length"
    f.tex(90, 62, r"\text{kärry A}", "start", INK, 34, 200)
    f.tex(90, 262, r"\text{kärry B}", "start", INK, 34, 200)
    f.line(20, 210, 280, 210, RULE, 2, "8 8")
    a = FBD(f, 1.0, body=(150, 135, 90, 50), a_dir=(-1, 0), wrong=wrong)
    if la:
        a.force("F_BA", (-la, 0), (195, 135), "applied", tex=r"\overline{F}_\text{BA}", lab=(la + 38, -2))
    a.draw()
    b = FBD(f, 1.0, body=(150, 345, 110, 70), a_dir=(1, 0), wrong=wrong)
    b.force("F_AB", (lb, 0), (95, 345), "applied", tex=r"\overline{F}_\text{AB}", lab=(-lb - 36, -2))
    b.draw()
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="0 20 300 380"')


def cart_a():
    return _cart("kal-ca", "Vaihtoehto: kärryyn A kohdistuva voima on pidempi kuin kärryyn B kohdistuva.", 130, 65)


def cart_b():
    return _cart("kal-cb", "Vaihtoehto: kärryyn B kohdistuva voima on pidempi kuin kärryyn A kohdistuva.", 65, 130)


def cart_eq():
    return _cart("kal-ce", "Vaihtoehto: kärryihin kohdistuvat voimat ovat yhtä pitkät.", 100, 100)


def cart_0():
    return _cart("kal-c0", "Vaihtoehto: vain kärryyn B kohdistuu voima.", 0, 100)


def magnets():
    """Two repelling magnets, then each alone with only the force of the other on it."""
    f = Fig("kal-magnets", 440, "Kaksi magneettia hylkivät toisiaan. Erillisissä voimakuvioissa A:han kohdistuva voima osoittaa vasemmalle ja B:hen kohdistuva yhtä suuri voima oikealle.", size=38)
    for x, name, c1, c2 in ((120, "A", COLD, HOT), (360, "B", HOT, COLD)):
        f.rect(x - 0, 40, 60, 60, c1, INK, 3); f.rect(x + 60, 40, 60, 60, c2, INK, 3)
        f.tex(x + 60, 135, r"\text{%s}" % name, "middle", INK, 38, 60)
    f.line(20, 195, 580, 195, RULE, 2, "8 8")
    a = FBD(f, 1.0, body=(200, 320, 110, 80), a_dir=(-1, 0))
    a.force("F_BA", (-140, 0), (200, 320), "other", tex=r"\overline{F}_{BA}", lab=(-6, -40))
    a.draw()
    b = FBD(f, 1.0, body=(400, 320, 110, 80), a_dir=(1, 0))
    b.force("F_AB", (140, 0), (400, 320), "other", tex=r"\overline{F}_{AB}", lab=(6, -40))
    b.draw()
    f.tex(200, 405, r"\text{A}", "middle", INK, 38, 60); f.tex(400, 405, r"\text{B}", "middle", INK, 38, 60)
    return f.svg()


def skaters():
    f = Fig("kal-skaters", 460, "Aikuinen A ja lapsi B seisovat jäällä vastakkain ja työntävät toisiaan kämmenillä.", size=38)
    f.rect(0, 400, 500, 60, ICE, None)
    f.line(0, 400, 500, 400, ICE_EDGE, 3)
    page.skater(f, 150, 400, 1.5, 1, COLD, hand=(280, 200))
    page.skater(f, 380, 400, 1.15, -1, HOT, hand=(296, 200))
    f.tex(55, 130, r"\text{A}", "middle", INK, 44, 60); f.tex(450, 200, r"\text{B}", "middle", INK, 44, 60)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="0 0 500 460"')


def skaters_fbd():
    """The page's two force diagrams (same forces and drawn lengths), larger."""
    f = Fig("kal-skf", 560, "Voimakuviot: kummallekin paino, jään tukivoima ja toisen työntö. Työntövoimat ovat yhtä suuret ja vastakkaiset.", size=34)
    G_A, G_B, F = 140, 80, 85
    ax, ay, aw, ah = 190, 165, 110, 90
    a = FBD(f, 1.0, body=(ax, ay, aw, ah), a_dir=(-1, 0))
    a.force("G_A", (0, -G_A), (ax, ay), "gravity", tex=r"\overline{G}_A", lab=(-36, -6))
    a.force("N_A", (0, G_A), (ax + 28, ay + ah / 2), "normal", surface=0, tex=r"\overline{N}_A", lab=(40, 14))
    a.force("F_BA", (-F, 0), (ax, ay), "applied", tex=r"\overline{F}_{BA}", lab=(-2, -30))
    a.draw()
    bx, by, bw, bh = 400, 415, 90, 66
    b = FBD(f, 1.0, body=(bx, by, bw, bh), a_dir=(1, 0))
    b.force("G_B", (0, -G_B), (bx, by), "gravity", tex=r"\overline{G}_B", lab=(38, -6))
    b.force("N_B", (0, G_B), (bx - 22, by + bh / 2), "normal", surface=0, tex=r"\overline{N}_B", lab=(-36, -8))
    b.force("F_AB", (F, 0), (bx, by), "applied", tex=r"\overline{F}_{AB}", lab=(-4, -34))
    b.draw()
    f.tex(ax - aw / 2 - 24, ay + 24, r"\text{A}", "end", MUTED, 34, 60); f.tex(bx + bw / 2 + 24, by + 34, r"\text{B}", "start", MUTED, 34, 60)
    return f.svg().replace('viewBox="0 0 600 560"', 'viewBox="40 0 480 540"')


def systems():
    """The same push with two choices of system (the page's figure, laid out wider)."""
    f = Fig("kal-systems", 600, "Vasemmalla systeeminä A: voimakuviossa paino, tukivoima ja B:n voima. Oikealla systeeminä A ja B: vain yhteispaino ja yhteinen tukivoima.", size=30)
    f.tex(170, 30, r"\text{systeemi: A}", "middle", INK, 30, 300); f.tex(530, 30, r"\text{systeemi: A ja B}", "middle", INK, 30, 300)
    for x0 in (40, 400):
        f.rect(x0, 235, 260, 8, ICE_EDGE, None)
        page.skater(f, x0 + 80, 235, 0.65, 1, COLD, hand=(x0 + 129, 138))
        page.skater(f, x0 + 190, 235, 0.48, -1, HOT, hand=(x0 + 143, 138))
    f.add(f'<rect x="72" y="62" width="88" height="190" rx="16" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>')
    f.add(f'<rect x="415" y="62" width="240" height="190" rx="16" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>')
    f.line(355, 20, 355, 580, RULE, 2, "8 8")
    a = FBD(f, 1.0, body=(180, 420, 100, 80), a_dir=(-1, 0))
    a.force("G_A", (0, -100), (180, 420), "gravity", tex=r"\overline{G}_A", lab=(-34, -8))
    a.force("N_A", (0, 100), (206, 460), "normal", surface=0, tex=r"\overline{N}_A", lab=(-32, -8))
    a.force("F_BA", (-60, 0), (180, 420), "applied", tex=r"\overline{F}_{BA}", lab=(-28, -6))
    a.draw()
    b = FBD(f, 1.0, body=(530, 420, 130, 80), a_dir=(0, 0))
    b.force("G", (0, -157), (530, 420), "gravity", tex=r"\overline{G}_{A+B}", lab=(-62, -14))
    b.force("N", (0, 157), (560, 460), "normal", surface=0, tex=r"\overline{N}_{A+B}", lab=(60, 14))
    b.draw()
    return f.svg().replace('viewBox="0 0 600 600"', 'viewBox="0 0 700 600"')


def _from_body(name, moves):
    """The page's figure with every push drawn from its point of application on the body (teacher B 815); moves changes a
    force's point of application or label offset so that the arrows do not cross."""
    real = page.FBD

    class Body(real):
        def force(self, sym, vec, at, kind="other", **kw):
            kw.pop("push", None)
            new_at, kw["lab"] = moves.get(sym, (at, kw.get("lab")))
            return super().force(sym, vec, new_at or at, kind, **kw)
    page.FBD = Body
    try:
        return page.FIGURES[name]()
    finally:
        page.FBD = real


def auto():
    svg = _from_body("auto", {"F_v": (None, (72, 0))})
    old, new = (figlib.TEXTS.get(s, s) for s in ("nuoli tulee edestä, ja sen kärki on etupinnassa, johon ilma painaa",
                                               "nuoli lähtee etupinnasta, johon ilma painaa, ja osoittaa taaksepäin"))
    assert old in svg
    return svg.replace(old, new)


def kone():
    svg = _from_body("kone", {"F_v": (None, (106, 0)), "F_nosto": ((374, 176), (-46, 4))})
    old, new = (figlib.TEXTS.get(s, s) for s in ("nuoli tulee edestä, sen kärki on etureunassa, johon ilma painaa,",
                                               "nuoli lähtee etureunasta, johon ilma painaa,"))
    assert old in svg
    return svg.replace(old, new)


FIGURES = {"auto": auto, "kone": kone, "magnets": magnets, "skaters": skaters, "skaters-fbd": skaters_fbd, "systems": systems, "title": title, "box": box, "interactions": interactions, "bike": bike, "bike-fbd": bike_fbd, "pot": pot,
           "pot-fbd": pot_fbd, "rocket-pair": rocket_pair, "astro": astro, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c,
           "opt-d": opt_d, "cart-a": cart_a, "cart-b": cart_b, "cart-eq": cart_eq, "cart-0": cart_0}
