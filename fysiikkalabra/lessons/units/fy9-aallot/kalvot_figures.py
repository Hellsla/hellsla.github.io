"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
velocity blue, wave blue-green, force red; axes ink or muted."""
import importlib.util, math, pathlib
import pathlib
import importlib.util
import re
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, COLD, COLD_LIGHT, GOOD, GOOD_LIGHT, IRON, SAND, SAND_LIGHT, WATER, WATER_LIGHT, n
from fbd import VELOCITY


def xt():
    f = Fig("kal-aa-xt", 350, "Harmonisen värähtelyn paikka x ajan t funktiona on sinimuotoinen käyrä, joka alkaa kohdasta x = A. "
            "Amplitudi A on merkitty tasapainoasemasta huippuun ja jaksonaika T kahden huipun väliin.", size=30)
    f.arrow(80, 310, 80, 30, INK, 3, 16); f.arrow(80, 191, 560, 191, INK, 3, 16)
    f.tex(62, 30, "x", "end", INK, 30, 40); f.tex(575, 191, "t", "start", INK, 30, 30)
    f.line(80, 96, 500, 96, MUTED, 2, "8 6")
    pts = " ".join(f"{80 + i},{191 - 95 * math.cos(2 * math.pi * i / 150):.1f}" for i in range(0, 376, 3))
    f.path("M" + pts, "none", INK, 4)
    f.tex(68, 96, "A", "end", INK, 30, 40); f.tex(68, 286, "-A", "end", INK, 30, 60)
    f.line(80, 70, 230, 70, INK, 2.5)
    for x in (80, 230): f.line(x, 60, x, 80, INK, 2.5)
    f.tex(155, 45, "T", "middle", INK, 30, 40)
    f.arrow(500, 191, 500, 98, INK, 3, 16); f.tex(516, 144, "A", "start", INK, 30, 40)
    return f.svg()


def _fy5(chapter, name):
    path = pathlib.Path(__file__).resolve().parents[2] / "FY5" / chapter / "figures.py"
    spec = importlib.util.spec_from_file_location(f"kal_aa_{chapter.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES[name]


def chart(fid, label, rows, lw=620, height=None):
    """Recognition chart: what the task says (left) -> which law or method (right). A part starting with "$" is LaTeX."""
    H = height or 20 + 96 * len(rows)
    f = Fig(fid, H, label, width=1200, size=34)
    def t(x, y, s, col, w):
        f.tex(x, y, s[1:-1] if s.startswith("$") else r"\text{%s}" % s, "start", col, 32, w)
    for k, (clue, how) in enumerate(rows):
        y = 20 + 96 * k
        f.rect(8, y, lw, 80, COLD_LIGHT, COLD, 3, 14)
        t(28, y + 40, clue, INK, lw - 30)
        f.arrow(lw + 22, y + 40, lw + 80, y + 40, INK, 5, 20)
        f.rect(lw + 90, y, 1100 - lw, 80, GOOD_LIGHT, GOOD, 3, 14)
        t(lw + 112, y + 40, how, INK, 1070 - lw)
    return f.svg()


def tunnista():
    return chart("kal-aa-tunnista", "Tunnistuskaavio: mitä tehtävässä kerrotaan ja mitä käytetään.", [
        ("jousi tai heiluri (pieni kulma)", r"$T = 2\pi\sqrt{m/k},\ T = 2\pi\sqrt{l/g}$"),
        ("aallon nopeus, taajuus, pituus", r"$v = f\lambda$"),
        ("kaksi lähdettä samassa vaiheessa", r"$\text{matkaero } \Delta s \text{ ja } \lambda$"),
        ("kieli tai putki soi", "seisova aalto: päiden ehdot"),
        ("lähde tai kuulija liikkuu", "Dopplerin ilmiö"),
        ("desibelit tai etäisyys lähteestä", r"$L = 10\lg(I/I_0)\,\text{dB},\ I = P/A$"),
        ("kaiku palaa ajan kuluttua", r"$d = vt/2$")], lw=560)


def _sine(f, x0, x1, y, amp, cycles, col, w, dash=None):
    pts = [(x0 + (x1 - x0) * i / 160, y - amp * math.sin(2 * math.pi * cycles * i / 160)) for i in range(161)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", col, w, f'stroke-dasharray="{dash}"' if dash else "")


def _option(k, cycles):
    f = Fig(f"kal-aa-opt{k}", 240, "Aalto narussa: harmaa katkoviiva on alkuperäinen aalto ja sininen uusi aalto.", size=34)
    f.line(30, 120, 570, 120, RULE, 2)
    _sine(f, 30, 570, 120, 80, 2, MUTED, 5, "12 10")
    _sine(f, 30, 570, 120, 80, cycles, COLD, 8)
    return f.svg()


def opt_same(): return _option(1, 2)
def opt_half(): return _option(2, 4)
def opt_double(): return _option(3, 1)


def graphs():
    f = Fig("kal-aa-kuvaajat", 710, "Kaksi samannäköistä kuvaajaa: ylempi on yhden kohdan poikkeama ajan funktiona, josta luetaan "
            "jaksonaika T. Alempi on narun muoto yhdellä hetkellä, josta luetaan aallonpituus lambda.", size=40)
    for y0, xl, lab, title, col in ((200, r"t", r"T", r"\text{yksi kohta, aika kuluu}", COLD),
                                    (540, r"x", r"\lambda", r"\text{koko naru, yksi hetki}", VELOCITY)):
        f.add('<g class="f" data-f="x">')
        f.tex(60, y0 - 170, title, "start", INK, 36, 500)
        f.add("</g>")
        f.arrow(60, y0, 570, y0, INK, 3, 18); f.arrow(60, y0 + 90, 60, y0 - 130, INK, 3, 18)
        f.tex(580, y0 + 36, xl, "end", INK, 40)
        f.tex(44, y0 - 112, r"y", "end", INK, 40)
        _sine(f, 60, 540, y0, 80, 2, col, 7)
        c1, c2, yd = 120, 360, y0 + 96
        f.add('<g class="f" data-f="x">')
        f.line(c1, yd, c2, yd, INK, 3)
        for x in (c1, c2): f.line(x, yd - 12, x, yd + 12, INK, 3)
        f.tex((c1 + c2) / 2, yd + 34, lab, "middle", INK, 40)
        f.add("</g>")
    return f.svg()


def echo(q=False):
    f = Fig("kal-aa-kaiku-q" if q else "kal-aa-kaiku", 440, "Huutaja seisoo vastapäätä kalliota. Ääni kulkee kalliolle ja kaikuna takaisin: matka on kaksi kertaa etäisyys d.", size=40)
    f.line(10, 330, 590, 330, INK, 4)
    f.path("M500,330 L470,240 L505,170 L480,80 L590,40 L590,330 Z", "#cfc8b8", INK, 3)
    f.circle(70, 210, 24, SAND_LIGHT, INK, 4)
    f.line(70, 234, 70, 285, INK, 6); f.line(70, 285, 50, 328, INK, 6); f.line(70, 285, 92, 328, INK, 6); f.line(70, 250, 104, 265, INK, 6)
    if q: f.add('<g class="f" data-f="x">')
    f.arrow(120, 130, 450, 130, COLD, 8, 26)
    f.arrow(450, 220, 120, 220, VELOCITY, 8, 26)
    f.tex(285, 100, r"\text{huuto}", "middle", COLD, 40, 300)
    f.tex(285, 190, r"\text{kaiku}", "middle", VELOCITY, 40, 300)
    if q: f.add("</g>")
    f.line(70, 375, 480, 375, INK, 3)
    for x in (70, 480): f.line(x, 362, x, 388, INK, 3)
    f.tex(275, 412, r"d", "middle", INK, 44)
    return f.svg()


def doppler():
    f = Fig("kal-aa-doppler", 480, "Liikkuvan äänilähteen aaltorintamat: liikkeen edessä tiheämmässä ja takana harvemmassa.", size=40)
    for k, (cx, r) in enumerate(((330, 55), (290, 115), (250, 175))):
        f.circle(cx, 220, r, "none", COLD, 5)
    f.circle(370, 220, 16, INK)
    f.arrow(388, 220, 470, 220, VELOCITY, 8, 26)
    f.tex(480, 190, r"\overline{v}_\text{L}", "start", VELOCITY, 40)
    f.tex(150, 440, r"\text{takana } f < f_0", "middle", INK, 36, 290)
    f.tex(450, 440, r"\text{edessä } f > f_0", "middle", INK, 36, 290)
    return f.svg()


def spring():
    f = Fig("kal-aa-jousi", 440, "Vaunu on kiinnitetty jousella seinään vaakasuoralla kitkattomalla alustalla. Vaunu vedetään "
            "tasapainoasemasta amplitudin A verran ja päästetään irti.", size=40)
    f.rect(20, 120, 26, 180, IRON, INK, 3)
    f.line(20, 300, 580, 300, INK, 4)
    pts = [(46, 250), (60, 250)] + [(60 + 24 * k + 12, 250 + (28 if k % 2 else -28)) for k in range(12)] + [(360, 250), (400, 250)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", INK, 4)
    f.rect(400, 200, 110, 100, SAND_LIGHT, "#a97a35", 4, 4)
    f.tex(455, 250, r"m", "middle", INK, 44)
    f.tex(200, 190, r"k", "middle", INK, 44)
    f.line(345, 110, 345, 330, MUTED, 3, "10 8")
    f.line(455, 110, 455, 196, MUTED, 3, "10 8")
    f.line(345, 130, 455, 130, INK, 3)
    for x in (345, 455): f.line(x, 118, x, 142, INK, 3)
    f.tex(400, 96, r"A", "middle", INK, 44)
    f.tex(345, 370, r"x = 0", "middle", INK, 40, 160)
    return f.svg()


def tubes():
    f = Fig("kal-aa-putket", 500, "Kaksi samanlaista koeputkea, joiden suulle puhalletaan. Vasemmassa on vähän vettä ja pitkä "
            "ilmapatsas, oikeassa paljon vettä ja lyhyt ilmapatsas.", size=40)
    for x0, water, lab in ((140, 340, r"L_1"), (400, 210, r"L_2")):
        path = f"M{x0},60 V370 Q{x0},425 {x0 + 50},425 Q{x0 + 100},425 {x0 + 100},370 V60"
        f.path(f"M{x0 + 3},{water} V370 Q{x0 + 3},422 {x0 + 50},422 Q{x0 + 97},422 {x0 + 97},370 V{water} Z", WATER_LIGHT, "none", 0)
        f.path(path, "none", INK, 5)
        f.line(x0 + 3, water, x0 + 97, water, WATER, 5)
        f.line(x0 - 30, 60, x0 - 30, water, INK, 3)
        for y in (60, water): f.line(x0 - 42, y, x0 - 18, y, INK, 3)
        f.tex(x0 - 40, (60 + water) / 2, lab, "end", INK, 44)
    f.add('<g class="f" data-f="x">')
    f.tex(300, 470, r"\text{ilmapatsas soi, vesi ei}", "middle", INK, 36, 500)
    f.add("</g>")
    return f.svg()


def standing():
    f = Fig("kal-aa-seisova", 620, "Kolme seisovaa aaltoa perustaajuudella, kaikki pituudeltaan L: kieli, avoin putki ja toisesta "
            "päästä suljettu putki. S on solmu ja K kupu.", size=40)
    x0, x1 = 40, 380
    for y, name, rel in ((90, "kieli", r"L = \lambda/2"), (290, "avoin putki", r"L = \lambda/2"), (490, "suljettu putki", r"L = \lambda/4")):
        f.tex(415, y - 28, r"\text{%s}" % name, "start", INK, 36, 300)
        f.tex(415, y + 28, rel, "start", INK, 36, 220)
    f.circle(x0, 90, 8, INK); f.circle(x1, 90, 8, INK)
    for s_, dash in ((1, None), (-1, "10 8")):
        pts = [(x0 + (x1 - x0) * i / 80, 90 - s_ * 50 * math.sin(math.pi * i / 80)) for i in range(81)]
        f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", COLD, 6, f'stroke-dasharray="{dash}"' if dash else "")
    for y, env, closed in ((290, lambda t: abs(math.cos(math.pi * t)), False), (490, lambda t: math.sin(math.pi * t / 2), True)):
        f.line(x0, y - 55, x1, y - 55, INK, 5); f.line(x0, y + 55, x1, y + 55, INK, 5)
        if closed: f.rect(x0 - 16, y - 60, 16, 120, IRON, INK, 3)
        for s_ in (1, -1):
            pts = [(x0 + (x1 - x0) * i / 80, y - s_ * 45 * env(i / 80)) for i in range(81)]
            f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts), "none", COLD, 6)
        marks = [(x0, "S"), (x1, "K")] if closed else [(x0, "K"), ((x0 + x1) / 2, "S"), (x1, "K")]
        for x, m in marks: f.tex(x, y + 86, r"\text{%s}" % m, "middle", MUTED, 36, 60)
    return f.svg()


def interference():
    f = Fig("kal-aa-interf", 540, "Kaksi aaltoa ja niiden summa. Vasemmalla aallot ovat samassa vaiheessa ja summa on kaksinkertainen, "
            "oikealla vastakkaisessa vaiheessa ja summa on nolla.", size=40)
    for x, ph, lab, head in ((20, 1, "vahvistuu", r"\Delta s = \lambda"), (320, -1, "heikkenee", r"\Delta s = \lambda/2")):
        f.tex(x + 130, 30, head, "middle", INK, 40, 260)
        _sine(f, x, x + 260, 130, 40, 2, COLD, 6)
        _sine(f, x, x + 260, 250, 40 * ph, 2, VELOCITY, 6)
        if ph > 0: _sine(f, x, x + 260, 400, 80, 2, INK, 7)
        else: f.line(x, 400, x + 260, 400, INK, 7)
        f.line(x, 310, x + 260, 310, RULE, 3)
        f.tex(x + 130, 500, r"\text{%s}" % lab, "middle", INK, 40, 260)
    return f.svg()


def media():
    f = Fig("kal-aa-aineet", 520, "Sama 3,0 kHz vihellys ilmassa ja vedessä yhden metrin matkalla. Ilmassa aallonpituus on lyhyt, "
            "vedessä pitkä.", size=40)
    for y, cycles, lab, back in ((150, 8.82, r"\text{ilma } 340\,\text{m/s}: \lambda \approx 0{,}11\,\text{m}", "none"),
                                 (390, 2, r"\text{vesi } 1500\,\text{m/s}: \lambda \approx 0{,}50\,\text{m}", WATER_LIGHT)):
        f.rect(20, y - 70, 560, 140, back, RULE, 3, 10)
        if cycles > 3: _sine(f, 40, 560, y, 45, cycles, INK, 6)
        f.add('<g class="f" data-f="x">')
        if cycles <= 3: _sine(f, 40, 560, y, 45, cycles, INK, 6)
        f.tex(300, y - 105, lab, "middle", INK, 40, 560)
        f.add("</g>")
    f.add('<g class="f" data-f="x">')
    f.tex(300, 495, r"f = 3{,}0\,\text{kHz}\ \text{molemmissa}", "middle", COLD, 40, 560)
    f.add("</g>")
    return f.svg()


def hero():
    """The unit's opening picture without its wall: a slide picture has no background of its own (teacher, B 825)."""
    spec = importlib.util.spec_from_file_location("kal_hero_aallot", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    svg, n_walls = re.subn(r'(<rect x="0" y="0" width="1200" height="330" fill=")#\w+(")', r"\1none\2", mod.FIGURES["hero"]())
    assert n_walls == 1
    return svg


FIGURES = {"hero": hero, "seisova": standing, "interf": interference, "aineet": media, "tunnista": tunnista, "opt-same": opt_same, "opt-half": opt_half, "opt-double": opt_double, "kuvaajat": graphs,
           "kaiku": echo, "kaiku-q": lambda: echo(True), "doppler": doppler, "jousi": spring, "putket": tubes,
           "xt": xt}
