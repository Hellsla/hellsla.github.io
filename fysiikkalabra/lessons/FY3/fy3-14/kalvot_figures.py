"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
warm water and heat orange, cold water blue, ice light blue, outlines ink."""
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, WATER, WATER_LIGHT, GLASS, ICE, ICE_EDGE, IRON, ALUMINIUM, HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, fi

C_V, C_J, S = 4190, 2100, 334e3


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def cube(f, x, y, s):
    f.rect(x, y, s, s, ICE, ICE_EDGE, 3, s * 0.18)
    f.path(f"M{x + s * .2},{y + s * .45} V{y + s * .2} H{x + s * .45}", "none", WHITE, 3)


def glass(f, cx, top, w, h, level, water=WATER_LIGHT, ice=(), sw=4):
    """A tapered glass; level is the water surface as a fraction of the height; ice = (dx, dy from surface, size)."""
    b = w * 0.78
    x = lambda y: (w - (w - b) * (y - top) / h) / 2
    f.path(f"M{cx - w / 2},{top} H{cx + w / 2} L{cx + b / 2},{top + h} H{cx - b / 2} Z", GLASS)
    ys = top + h * (1 - level)
    if level > 0:
        f.path(f"M{cx - x(ys)},{ys} H{cx + x(ys)} L{cx + b / 2},{top + h} H{cx - b / 2} Z", water)
    for dx, dy, s in ice:
        cube(f, cx + dx, ys + dy, s)
    f.path(f"M{cx - w / 2},{top} L{cx - b / 2},{top + h} H{cx + b / 2} L{cx + w / 2},{top}", "none", INK, sw)


def title():
    """The page's opening illustration cut to the glass and the ice tray."""
    spec = importlib.util.spec_from_file_location("fy314_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg, n = re.subn(r'<rect x="0" y="0" width="1200" height="(?:600|430)" fill="(?:#[0-9a-f]{6}|url\(#fy314h-wall\))"[^>]*/>', "", page.hero())
    assert n == 2    # the two wall surfaces behind the glass (teacher B 825)
    return crop(svg, 395, 50, 665, 515)


def _opt(fid, temp, ice, more=None):
    f = Fig(fid, 330, "Vaihtoehto: lasi lopputilassa, jäätä tai ei, ja lämpötila.", width=300, size=40)
    glass(f, 150, 20, 190, 230, 0.7, ice=ice)
    f.tex(150, 295 if more is None else 278, temp, "middle", INK, 42, 290)
    if more: f.tex(150, 316, more, "middle", INK, 36, 298)
    return f.svg()


ICE3 = ((-62, -18, 46), (-12, -8, 46), (30, -22, 42))


def opt_a(): return _opt("k314-oa", r"15\,{}^\circ\text{C}", ())
def opt_b(): return _opt("k314-ob", r"\text{yli }0\,{}^\circ\text{C}", (), r"\text{mutta alle }15\,{}^\circ\text{C}")
def opt_c(): return _opt("k314-oc", r"0\,{}^\circ\text{C}", ((-40, -10, 34), (8, -14, 32)))
def opt_d(): return _opt("k314-od", r"\text{alle }0\,{}^\circ\text{C}", ICE3)


def two_glasses():
    f = Fig("k314-two", 500, "Kaksi samanlaista lasia mehua: toiseen lisätään nollan asteen jäätä, toiseen yhtä paljon nollan asteen vettä.", size=38)
    for cx in (150, 450):
        glass(f, cx, 170, 200, 250, 0.55, HEAT_LIGHT)
    cube(f, 100, 60, 58); cube(f, 170, 40, 58)
    f.arrow(160, 120, 160, 220, INK, 5, 20)
    f.path("M462,92 Q448,120 450,286", "none", WATER, 14, 'stroke-linecap="round"')
    f.path("M462,92 L545,35 L580,88 L497,145 Z", GLASS, INK, 4)
    f.path("M462,92 L520,95 L551,108 L497,145 Z", WATER_LIGHT, INK, 3)
    f.tex(150, 455, r"\text{jäätä }0\,{}^\circ\text{C}", "middle", INK, 38, 260)
    f.tex(450, 455, r"\text{vettä }0\,{}^\circ\text{C}", "middle", INK, 38, 260)
    return crop(f.svg(), 20, 15, 580, 470)


def vessel():
    f = Fig("k314-vessel", 500, "Eristetty astia, jossa on lämmintä vettä ja jäätä: lämpöä Q siirtyy vedestä jäähän.", size=40)
    f.rect(70, 70, 460, 360, ALUMINIUM, INK, 5, 34)
    f.rect(105, 70, 390, 325, GLASS, INK, 3, 16)
    f.rect(108, 190, 384, 202, HEAT_LIGHT, None, 0, 12)
    f.line(108, 190, 492, 190, HEAT, 5)
    cube(f, 320, 160, 90); cube(f, 400, 205, 66)
    f.block_arrow(175, 300, 308, 244, HOT, 30, 62, 44)
    f.tex(215, 232, "Q", "middle", INK, 46, 60)
    f.tex(300, 355, r"\text{lämmin vesi}", "middle", INK, 36, 270)
    f.tex(385, 130, r"\text{jää}", "middle", INK, 38, 100)
    f.tex(300, 465, r"\text{eristetty astia}", "middle", INK, 38, 320)
    return crop(f.svg(), 45, 45, 510, 450)


def ice_path():
    f = Fig("k314-path", 500, "Kaavakuva: jään lämpötila siirretyn lämmön funktiona. Jää lämpenee nollaan asteeseen, sulaa vakiolämpötilassa ja sulamisvesi lämpenee.", size=36)
    f.arrow(80, 440, 80, 30, INK, 3.5, 18)
    f.arrow(80, 440, 590, 440, INK, 3.5, 18)
    f.tex(100, 40, "T", "start", INK, 40, 40)
    f.tex(565, 470, "Q", "middle", INK, 40, 50)
    f.line(80, 270, 560, 270, MUTED, 2.5, "8 7")
    f.tex(68, 270, r"0\,{}^\circ\text{C}", "end", INK, 32, 80)
    f.tex(68, 390, r"T_\text{j}", "end", INK, 36, 60)
    f.tex(68, 150, "T", "end", INK, 36, 50)
    f.line(80, 390, 160, 270, COLD, 8)
    f.line(160, 270, 440, 270, ICE_EDGE, 8)
    f.line(440, 270, 540, 150, HEAT, 8)
    f.line(80, 150, 540, 150, MUTED, 1.5, "4 8")
    for x, y in ((80, 390), (160, 270), (440, 270), (540, 150)):
        f.circle(x, y, 8, INK)
    f.tex(150, 365, r"\text{jää lämpenee}", "start", INK, 34, 260)
    f.add('<g class="f" data-f="melt">')
    f.tex(300, 235, r"\text{jää sulaa}", "middle", INK, 36, 240)
    f.add('</g><g class="f" data-f="warm">')
    f.tex(550, 100, r"\text{sulamisvesi lämpenee}", "end", INK, 34, 370)
    f.add("</g>")
    return crop(f.svg(), -12, 10, 612, 485)


def balance():
    f = Fig("k314-bal", 500, "Kaavakuva: veden luovuttama lämpö yhtenä pylväänä ja jään tarvitsema lämpö kahtena osana, lämmitys ja sulatus.", size=40)
    f.line(40, 390, 560, 390, INK, 4)
    f.rect(90, 110, 150, 280, HEAT_LIGHT, INK, 4)
    f.rect(360, 300, 150, 90, COLD_LIGHT, INK, 4)
    f.rect(360, 110, 150, 190, ICE, INK, 4)
    f.tex(165, 250, r"Q_\text{v}", "middle", INK, 46, 110)
    f.tex(435, 205, r"s\,m_\text{j}", "middle", INK, 44, 130)
    f.tex(435, 345, r"Q_\text{j,läm}", "middle", INK, 40, 140)
    f.tex(165, 430, r"\text{vesi luovuttaa}", "middle", INK, 36, 270)
    f.tex(435, 430, r"\text{jää tarvitsee}", "middle", INK, 36, 270)
    f.tex(300, 55, r"Q_\text{v} = Q_\text{j}\text{: jää juuri sulaa}", "middle", INK, 36, 500)
    return crop(f.svg(), 30, 20, 540, 440)


def cases():
    f = Fig("k314-cases", 640, "Kolme lopputilaa veden luovuttaman lämmön mukaan: pelkkää lämmintä vettä, jäätä ja vettä nollassa asteessa, tai osa vedestä on jäätynyt.", width=460, size=38)
    rows = ((110, 0.7, (), r"T > 0\,{}^\circ\text{C}", r"\text{vain vettä}"),
            (320, 0.7, ((-40, -12, 38), (8, -8, 36)), r"T = 0\,{}^\circ\text{C}", r"\text{jäätä ja vettä}"),
            (530, 0.7, ((-48, -14, 46), (0, -10, 48), (-30, 34, 48), (14, 38, 34)), r"T = 0\,{}^\circ\text{C}", r"\text{osa vedestä}|\text{jäätyy}"))
    for cy, level, ice, t, name in rows:
        glass(f, 90, cy - 85, 140, 170, level, ice=ice)
        f.tex(190, cy - 26, t, "start", INK, 40, 260)
        for i, line in enumerate(name.split("|")):
            f.tex(190, cy + 28 + 42 * i, line, "start", INK, 36, 270)
    return crop(f.svg(), 10, 15, 450, 630)


def compare():
    """To scale: 0,30 kg water from 20 °C gives 25,1 kJ; melting 0,10 kg ice needs 33,4 kJ."""
    qv, qj = C_V * 0.30 * 20 / 1000, S * 0.10 / 1000
    f = Fig("k314-cmp", 500, "Pylväskuvaaja mittakaavassa: vesi voi luovuttaa 25,1 kJ, mutta kaiken jään sulattaminen vaatisi 33,4 kJ.", size=38)
    k = 8.5
    f.line(40, 390, 560, 390, INK, 4)
    for x, q, c, name in ((165, qv, HEAT_LIGHT, r"\text{vesi luovuttaa}"), (435, qj, ICE, r"\text{sulatus vaatii}")):
        f.rect(x - 75, 390 - k * q, 150, k * q, c, INK, 4)
        f.tex(x, 390 - k * q - 35, fi(round(q, 1), 1) + r"\,\text{kJ}", "middle", INK, 40, 220)
        f.tex(x, 430, name, "middle", INK, 36, 270)
    return crop(f.svg(), 30, 50, 540, 410)


def _calorimeter(fid):
    f = Fig(fid, 500, "Kalorimetri: 0,250 kg vettä lämpötilassa 24,0 °C, ja siihen pudotetaan 0,040 kg jäätä lämpötilassa −8,0 °C.", size=38)
    f.rect(70, 190, 300, 290, ALUMINIUM, INK, 5, 26)
    f.rect(98, 190, 244, 262, GLASS, INK, 3, 12)
    f.rect(101, 270, 238, 179, HEAT_LIGHT, None, 0, 10)
    f.line(101, 270, 339, 270, HEAT, 5)
    cube(f, 180, 60, 80)
    f.arrow(220, 155, 220, 245, INK, 5, 20)
    f.tex(285, 70, r"0{,}040\,\text{kg}", "start", INK, 38, 230)
    f.tex(285, 125, r"-8{,}0\,{}^\circ\text{C}", "start", INK, 38, 230)
    f.tex(390, 320, r"0{,}250\,\text{kg}", "start", INK, 38, 210)
    f.tex(390, 375, r"24{,}0\,{}^\circ\text{C}", "start", INK, 38, 210)
    f.line(382, 345, 325, 345, INK, 2.5)
    return crop(f.svg(), 50, 40, 540, 460)


def calorimeter(): return _calorimeter("k314-cal")
def calorimeter2(): return _calorimeter("k314-cal2")


def melt():
    f = Fig("k314-melt", 500, "Ennen ja jälkeen: aluksi lasissa on 0,30 kg 20-asteista vettä ja 0,10 kg 0-asteista jäätä; lopuksi lämpötila on 0 °C ja jäätä on jäljellä 24,7 g.", size=36)
    glass(f, 130, 90, 220, 260, 0.62, HEAT_LIGHT, ((-80, -30, 62), (-12, -22, 62), (50, -36, 52)))
    f.tex(130, 40, r"\text{alussa}", "middle", INK, 38, 200)
    f.tex(130, 395, r"0{,}30\,\text{kg},\ 20\,{}^\circ\text{C}", "middle", INK, 32, 270)
    f.tex(130, 448, r"\text{jää }0{,}10\,\text{kg}", "middle", INK, 32, 270)

    def end():
        f.arrow(262, 215, 338, 215, INK, 7, 24)
        glass(f, 470, 90, 220, 260, 0.62, WATER_LIGHT, ((-25, -18, 51),))
        f.tex(470, 40, r"\text{lopussa}", "middle", INK, 38, 200)
        f.tex(470, 395, r"0\,{}^\circ\text{C}", "middle", INK, 36, 200)
        f.tex(470, 448, r"\text{jäätä }24{,}7\,\text{g}", "middle", INK, 34, 270)
    step(f, "end", end)
    return crop(f.svg(), 0, 10, 600, 465)


def freeze():
    f = Fig("k314-freeze", 500, "Lasi, jossa on vähän vettä ja paljon hyvin kylmää jäätä.", size=38)
    glass(f, 230, 80, 300, 340, 0.3, WATER_LIGHT, ((-105, -115, 100), (8, -108, 100), (-100, -10, 100), (6, -4, 96)))
    f.tex(500, 130, r"\text{paljon}", "middle", INK, 38, 180)
    f.tex(500, 180, r"\text{kylmää jäätä}", "middle", INK, 36, 200)
    f.tex(500, 330, r"\text{vähän}", "middle", INK, 38, 180)
    f.tex(500, 380, r"\text{vettä}", "middle", INK, 38, 180)
    f.line(398, 196, 325, 232, INK, 2.5)
    f.line(450, 360, 340, 390, INK, 2.5)
    return crop(f.svg(), 60, 55, 570, 390)


def drink():
    f = Fig("k314-drink", 500, "Lasi mehua, jossa kelluu jäätä, vaikka lämpötilat ovat tasoittuneet.", size=40)
    glass(f, 220, 60, 280, 390, 0.75, HEAT_LIGHT, ((-90, -30, 76), (0, -18, 74)))
    f.path("M290,20 L235,400", "none", COLD, 16, 'stroke-linecap="round"')
    f.tex(480, 140, r"\text{jäätä}", "middle", INK, 42, 170)
    f.line(425, 145, 298, 148, INK, 2.5)
    f.tex(480, 300, r"0\,{}^\circ\text{C}", "middle", INK, 46, 170)
    return crop(f.svg(), 60, 10, 520, 460)


FIGURES = {"title": title, "opt-a": opt_a, "opt-b": opt_b, "opt-c": opt_c, "opt-d": opt_d, "two": two_glasses, "vessel": vessel,
           "path": ice_path, "balance": balance, "cases": cases, "compare": compare, "cal": calorimeter, "cal2": calorimeter2,
           "melt": melt, "freeze": freeze, "drink": drink}
