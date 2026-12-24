"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>")."""
import importlib.util
import math
import pathlib
from figlib import Fig, INK, MUTED, COPPER, HOT, HEAT_LIGHT

def _page():
    spec = importlib.util.spec_from_file_location("fy22_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _split(fid, label, src, total, useful_name, useful, heat, part, key=None):
    """One energy stream splitting downwards into a useful part and heat: the widths are not to scale."""
    f = Fig(fid, 640, label, size=44)
    f.tex(300, 40, rf"\text{{{src}}}", "middle", INK, 46, 420)
    f.tex(300, 100, total, "middle", INK, 46, 420)
    f.block_arrow(300, 140, 300, 300, COPPER, shaft=150, head=200, headlen=60)
    w = 150 * part
    f.block_arrow(230, 320, 130, 470, HEAT_LIGHT, shaft=max(w, 20), head=max(w, 20) + 50, headlen=50)
    f.block_arrow(370, 320, 470, 470, HOT, shaft=max(150 - w, 20), head=max(150 - w, 20) + 50, headlen=50)
    f.tex(130, 520, rf"\text{{{useful_name}}}", "middle", INK, 44, 260)
    f.tex(130, 585, useful, "middle", INK, 46, 260)
    f.tex(450, 520, r"\text{lämpöenergia}", "middle", HOT, 40, 290)
    if key: f.add(f'<g class="f" data-f="{key}">')
    if heat: f.tex(450, 585, heat, "middle", HOT, 46, 260)
    if key: f.add("</g>")
    return f.svg()


def chain():
    page = _page()
    f = Fig("kal22-chain", 640, "Kaavakuva: Auringon säteily muuttuu puuron kemialliseksi energiaksi, pyöräilyn liike-energiaksi ja lopulta lämpöenergiaksi ympäristöön.", size=36)

    def icon(draw, cx, cy, k):
        f.add(f'<g transform="translate({cx},{cy}) scale({k})">'); draw(f, 0, 0); f.add("</g>")

    icon(page.sun, 130, 120, 2.6); f.tex(130, 265, r"\text{säteily}", "middle", INK, 40, 240)
    icon(page.porridge, 470, 120, 2.4); f.tex(470, 250, r"\text{kemiallinen}", "middle", INK, 40, 250)
    icon(page.bike, 470, 420, 2.4); f.tex(470, 540, r"\text{liike}", "middle", INK, 40, 240)
    icon(page.thermo, 130, 420, 2.6); f.tex(130, 570, r"\text{lämpöenergia}", "middle", HOT, 40, 270)
    f.block_arrow(240, 120, 340, 120, HEAT_LIGHT, shaft=28, head=64, headlen=40)
    f.block_arrow(530, 275, 530, 340, HEAT_LIGHT, shaft=28, head=64, headlen=34)
    f.block_arrow(345, 430, 215, 430, HOT, shaft=28, head=64, headlen=40)
    return f.svg()


def breakfast():
    page = _page()
    f = Fig("kal22-breakfast", 520, "Kaavakuva: puurokulho ja pyörä, jonka jarrut lämpenevät.", size=36)
    f.add('<g transform="translate(185,200) scale(3.2)">'); page.porridge(f, 0, 0); f.add("</g>")
    f.add('<g transform="translate(380,380) scale(3.2)">'); page.bike(f, 0, 0); f.add("</g>")
    for x in (370, 420, 470): f.path(f"M{x},250 q-20,-28 0,-56 q20,-28 0,-56", "none", HOT, 7)
    return f.svg()


def fuel():
    f = Fig("kal22-fuel", 640, "Pylväskaavio: litrassa bensiiniä on noin 32 MJ kemiallista energiaa, päivän ruoassa noin 10 MJ.", size=42)
    base, per = 500, 13
    for x, mj, color, name, extra in ((90, 32, COPPER, "bensiini", "1 litra"), (350, 10, HEAT_LIGHT, "ruoka", "1 päivä")):
        f.rect(x, base - mj * per, 160, mj * per, color, INK, 3)
        f.tex(x + 80, base - mj * per - 35, rf"{mj}\,\text{{MJ}}", "middle", INK, 46, 220)
        f.tex(x + 80, base + 45, rf"\text{{{name}}}", "middle", INK, 42, 240)
        f.tex(x + 80, base + 100, rf"\text{{{extra}}}", "middle", INK, 42, 240)
    f.line(40, base, 560, base, INK, 4)
    return f.svg()


def steps():
    f = Fig("kal22-steps", 560, "Portaat: joulesta kilojouleen, megajouleen, gigajouleen ja terajouleen; jokainen porras on tuhatkertainen.", size=38)
    for i, u in enumerate(("J", "kJ", "MJ", "GJ", "TJ")):
        x, top = 20 + 112 * i, 440 - 90 * i
        f.rect(x, top, 112, 500 - top, HEAT_LIGHT, INK, 3)
        f.tex(x + 56, top + 34, rf"\text{{{u}}}", "middle", INK, 44, 108)
        if i: f.tex(x + 20, top - 45, r"\cdot 1000", "middle", HOT, 34, 130)
    return f.svg()


def sun_earth():
    f = Fig("kal22-sun", 600, "Kaavakuva: Auringon säteilyä osuu Maahan tunnin ajan. Ei mittakaavassa.", size=42)
    f.circle(140, 170, 100, HEAT_LIGHT, HOT, 5)
    for i in range(12):
        c, sn = math.cos(math.radians(30 * i)), math.sin(math.radians(30 * i))
        f.line(140 + c * 115, 170 + sn * 115, 140 + c * 138, 170 + sn * 138, HOT, 6)
    for dy in (-40, 30, 100):
        f.block_arrow(290, 250 + dy, 390, 340 + dy * 0.7, HEAT_LIGHT, shaft=18, head=46, headlen=34)
    f.circle(470, 420, 110, "#a5d8ff", INK, 5)
    f.path("M400,360 q40,-20 70,10 q-10,40 -50,40 q-40,-10 -20,-50 Z M490,440 q50,-10 60,30 q-30,50 -60,20 Z", "#8ce99a", INK, 3)
    f.tex(140, 345, r"\text{Aurinko}", "middle", INK, 44, 260)
    f.tex(470, 570, r"\text{Maa}", "middle", INK, 44, 200)
    f.tex(440, 110, r"1\,\text{h}", "middle", INK, 56, 200)
    return f.svg()


def ladder():
    """The page's power-of-ten scale stood upright, so the names are large enough for the back row."""
    f = Fig("kal22-ladder", 640, "Mittakaavassa: energiat kymmenpotenssiasteikolla. Omena metrin ylös 1 J, tulitikku 1 kJ, päivän ruoka 10 MJ, bensiinitankki 1,6 GJ, Olkiluoto 3 vuorokaudessa 140 TJ.", size=34, width=760)
    Y = lambda k: 600 - 39 * k
    f.arrow(130, 625, 130, 15, INK, 3, 15)
    for k in range(15):
        f.line(122 if k % 3 == 0 else 126, Y(k), 130, Y(k), INK, 3)
    for k, u in ((0, "J"), (3, "kJ"), (6, "MJ"), (9, "GJ"), (12, "TJ")):
        f.tex(112, Y(k), rf"1\,\text{{{u}}}", "end", INK, 36, 110)
    for k, lab in ((0, r"\text{omena metrin ylös: }1\,\text{J}"), (3, r"\text{tulitikku: }1\,\text{kJ}"), (7, r"\text{päivän ruoka: }10\,\text{MJ}"),
                   (9.2, r"\text{bensiinitankki: }1{,}6\,\text{GJ}"), (14.14, r"\text{Olkiluoto 3, vrk: }140\,\text{TJ}")):
        f.circle(130, Y(k), 10, HOT, INK, 2)
        f.line(142, Y(k), 175, Y(k), MUTED, 2, "6 5")
        f.tex(185, Y(k), lab, "start", INK, 36, 560)
    return f.svg()


def battery():
    f = Fig("kal22-battery", 600, "Kaavakuva: tyhjenevä akku, josta energia päätyy lämpöenergiana ympäristöön.", size=42, width=660)
    f.rect(100, 150, 200, 380, "#fffdf8", INK, 8, rx=20)
    f.rect(160, 110, 80, 40, INK, INK, 4, rx=8)
    f.rect(120, 430, 160, 80, HEAT_LIGHT, INK, 3, rx=8)
    f.tex(200, 570, r"\text{akku}", "middle", INK, 44, 200)
    f.add('<g class="f" data-f="v">')
    f.block_arrow(330, 340, 470, 340, HOT, shaft=44, head=100, headlen=54)
    for x in (410, 470, 530): f.path(f"M{x},250 q-22,-30 0,-60 q22,-30 0,-60", "none", HOT, 7)
    f.tex(486, 430, r"\text{lämpöenergia}", "middle", HOT, 40, 320)
    f.add("</g>")
    return f.svg()


def banana():
    return _split("kal22-b", "Kaavakuva: banaanin kemiallinen energia 0,45 MJ jakautuu liikkeeksi 110 kJ ja lämpöenergiaksi.",
                  "banaani", r"0{,}45\,\text{MJ}", "liike", r"110\,\text{kJ}", r"?", 0.244)


def banana_end():
    return _split("kal22-b2", "Kaavakuva: banaanin kemiallinen energia 450 kJ jakautuu liikkeeksi 110 kJ ja lämpöenergiaksi 340 kJ.",
                  "banaani", r"450\,\text{kJ}", "liike", r"110\,\text{kJ}", r"340\,\text{kJ}", 0.244, "v")


def stove():
    return _split("kal22-s", "Kaavakuva: kaasupullon energia 11,0 MJ jakautuu veteen siirtyvään energiaan 4,4 MJ ja lämpöenergiaan ympäristöön.",
                  "kaasupullo", r"11{,}0\,\text{MJ}", "veteen", r"4{,}4\,\text{MJ}", r"?", 0.400)


def stove_end():
    return _split("kal22-s2", "Kaavakuva: kaasupullon energia 11,0 MJ jakautuu veteen 4,4 MJ ja ympäristöön 6,6 MJ.",
                  "kaasupullo", r"11{,}0\,\text{MJ}", "veteen", r"4{,}4\,\text{MJ}", r"6{,}6\,\text{MJ}", 0.400, "b")


def title():
    """The chapter's opening picture without the Sun and the arrows: they answer the next slide's question."""
    page = _page()
    hero, sun = page.H.hero, page.H.sun

    def bare(fid, label, *a, **k):
        f = hero(fid, "Kuvitus: viljapelto, leipä leikkuulaudalla ja pyöräilijä maantiellä.", *a, **k)
        f.block_arrow = lambda *a, **k: f
        return f

    page.H.hero, page.H.sun = bare, lambda *a, **k: None
    try: return page.hero()
    finally: page.H.hero, page.H.sun = hero, sun


FIGURES = {"title": title, "chain": chain, "breakfast": breakfast, "fuel": fuel, "steps": steps, "sun": sun_earth, "ladder": ladder, "battery": battery, "banana": banana, "banana-end": banana_end, "stove": stove, "stove-end": stove_end}
