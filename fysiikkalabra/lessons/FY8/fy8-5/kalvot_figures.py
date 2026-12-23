"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
electron blue, nucleus red, photon red."""
import math
import random
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, COLD, COLD_LIGHT, HOT, IRON, METAL_EDGE, ALUMINIUM, n

spec = importlib.util.spec_from_file_location("fy85_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)


def nucleus(f, cx, cy, r=9):
    f.circle(cx, cy, r, HOT, WHITE, 2)


def cloud(f, cx, cy, sc, N, seed, rad=3.2, lim=240, grey=MUTED):
    """N position measurements of the 1s electron (projected), sc px per Bohr radius."""
    rng = random.Random(seed)
    k = 0
    while k < N:
        x, z, r = page.sample_1s(rng)
        if math.hypot(x, z) * sc > lim:
            continue
        k += 1
        f.circle(cx + x * sc, cy - z * sc, rad, COLD if r < 2.66116 else grey)


def title():
    f = Fig("kal85-title", 560, "Pistekuva: 2p-orbitaalin paikanmittausten tulokset muodostavat kaksi lohkoa ytimen ylä- ja alapuolelle.", size=30)
    rng = random.Random(5)
    k = 0
    while k < 1800:
        r = -sum(math.log(1 - rng.random()) for _ in range(5))
        u = 2 * rng.random() - 1
        mu = math.copysign(abs(u) ** (1 / 3), u)
        x = r * math.sqrt(1 - mu * mu) * math.cos(2 * math.pi * rng.random())
        px, py = 300 + x * 29, 280 - r * mu * 29
        if not (25 < px < 575 and 12 < py < 548):
            continue
        k += 1
        f.circle(px, py, 3.2, COLD)
    nucleus(f, 300, 280, 12)
    return f.svg().replace('viewBox="0 0 600 560"', 'viewBox="60 0 480 560"')


def hook():
    f = Fig("kal85-hook", 360, "Kaksi kuvaa samasta atomista: elektroni ympyräradalla ytimen ympärillä ja sininen pistepilvi ytimen ympärillä.", size=30)
    f.circle(145, 150, 105, "none", MUTED, 3)
    nucleus(f, 145, 150, 14)
    f.circle(219, 76, 13, COLD, INK, 2)
    cloud(f, 450, 150, 30, 600, 11, 2.8, 135, COLD)
    nucleus(f, 450, 150, 9)
    f.tex(145, 302, r"\text{rata?}", "middle", INK, 32, 200)
    f.tex(450, 302, r"\text{pilvi?}", "middle", INK, 32, 200)
    f.tex(300, 338, r"\text{ei mittakaavassa}", "middle", MUTED, 26, 260)
    return f.svg()


def boundary():
    f = Fig("kal85-bound", 460, "1s-orbitaalin 90 prosentin raja on ympyrä, jonka säde on 0,14 nanometriä. Osa mittauspisteistä on rajan ulkopuolella. Läpivalaisukuva.", size=30)
    cx, cy, sc = 300, 205, 60
    R = 2.66116 * sc
    f.circle(cx, cy, R, COLD_LIGHT)
    cloud(f, cx, cy, sc, 500, 85, 4.2, 195)
    f.circle(cx, cy, R, "none", COLD, 3.5)
    f.line(cx, cy, cx + R, cy, INK, 3)
    nucleus(f, cx, cy, 10)
    f.tex(cx, 430, r"R = 0{,}14\,\text{nm}\ \ (90\,\%)", "middle", INK, 36, 420)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="95 5 410 455"')


def shells():
    f = Fig("kal85-shells", 460, "Periaatekuva: aivan ytimen ympärillä oleva pieni pallo ja kauempana oleva ohut pallokuori. Pallokuoreen mahtuu enemmän tilavuutta.", size=30)
    cx, cy = 300, 245
    f.circle(cx, cy, 160, "none", COLD_LIGHT, 34)
    f.circle(cx, cy, 177, "none", COLD, 2.5); f.circle(cx, cy, 143, "none", COLD, 2.5)
    f.circle(cx, cy, 36, COLD_LIGHT, COLD, 2.5)
    nucleus(f, cx, cy, 8)
    f.tex(cx, cy + 72, r"\text{pieni pallo}", "middle", INK, 34, 260)
    f.tex(cx, 26, r"\text{ohut pallokuori}", "middle", INK, 34, 320)
    f.line(cx, 46, cx, cy - 162, INK, 2.5)
    f.tex(cx, 448, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 280)
    return f.svg()


def _transition(fid, label, lam):
    f = Fig(fid, 440, label, size=32)
    y3, y2 = 110, 340
    for y, e, q in ((y3, r"-1{,}51\,\text{eV}", "n = 3"), (y2, r"-3{,}40\,\text{eV}", "n = 2")):
        f.line(150, y, 370, y, INK, 4)
        f.tex(135, y, q, "end", INK, 32, 120)
        f.tex(375, y - 26, e, "start", INK, 30, 190)
    f.tex(260, y3 - 32, r"\text{3d}", "middle", INK, 32, 80)
    f.tex(260, y2 + 34, r"\text{2p}", "middle", INK, 32, 80)
    f.circle(200, y3, 14, COLD, INK, 2)
    f.arrow(200, y3 + 18, 200, y2 - 6, INK, 5, 18)
    page.wavy(f, 230, 225, 480, 225, HOT, waves=6, amp=10, w=4, head=20)
    f.tex(385, 272, lam, "middle", HOT, 34, 240)
    f.tex(385, 185, r"\text{fotoni}", "middle", HOT, 30, 160)
    return f.svg()


def transition_q():
    return _transition("kal85-trq", "Vetyatomin elektroni siirtyy 3d-tilalta 2p-tilalle ja atomi lähettää fotonin, jonka aallonpituutta kysytään. Ei mittakaavassa.", r"\lambda = ?")


def transition():
    return _transition("kal85-tr", "Vetyatomin elektroni siirtyy 3d-tilalta 2p-tilalle ja atomi lähettää fotonin. Ei mittakaavassa.", r"hf = E_3 - E_2")


def levels():
    f = Fig("kal85-levels", 560, "Vetyatomin kolme alinta energiatasoa ja niiden orbitaalit laatikoina: kuorella 1 yksi, kuorella 2 neljä ja kuorella 3 yhdeksän orbitaalia. Ei mittakaavassa.", size=34)
    f.arrow(30, 500, 30, 50, INK, 3, 16)
    f.tex(30, 24, "E", "middle", INK, 40, 40)
    for y, q, e, groups in ((440, 1, r"-13{,}6\,\text{eV}", (("s", 1),)), (275, 2, r"-3{,}40\,\text{eV}", (("s", 1), ("p", 3))),
                            (110, 3, r"-1{,}51\,\text{eV}", (("s", 1), ("p", 3), ("d", 5)))):
        x = 70
        for sub, cnt in groups:
            for j in range(cnt):
                f.rect(x, y - 24, 46, 48, WHITE, INK, 3, 5); x += 50
            f.tex(x - (cnt * 50 + 4) / 2, y - 52, r"\text{" + f"{q}{sub}" + "}", "middle", INK, 36, 80)
            x += 26
        f.tex(70, y + 58, f"n = {q}:\\ \\ " + e, "start", INK, 34, 380)
    f.tex(460, 544, r"\text{ei mittakaavassa}", "middle", MUTED, 28, 280)
    return f.svg()


def carbon():
    f = Fig("kal85-carbon", 440, "Monen elektronin atomin orbitaalit energiajärjestyksessä: alimpana yksi 1s-orbitaali, sen yläpuolella yksi 2s-orbitaali ja ylimpänä kolme 2p-orbitaalia. Hiilen kuusi elektronia: kaksi kullakin alikuorella. Ei mittakaavassa.", size=32)
    f.arrow(60, 400, 60, 30, INK, 3, 16)
    f.tex(80, 36, "E", "start", INK, 36, 40)
    for y, name, cnt in ((355, "1s", 1), (225, "2s", 1), (110, "2p", 3)):
        f.tex(175, y, r"\text{" + name + "}", "end", INK, 34, 70)
        for j in range(cnt):
            f.rect(195 + j * 70, y - 28, 58, 56, WHITE, INK, 3, 6)
        tx = 195 + cnt * 70 + 20
        f.add(f'<g class="f" data-f="c{name}">')
        f.tex(tx, y, r"2\ e^-", "start", COLD, 36, 110)
        f.add("</g>")
    f.tex(300, 426, r"\text{ei mittakaavassa}", "middle", MUTED, 26, 260)
    return f.svg()


def fan():
    f = Fig("kal85-fan", 420, "Nopeasti pyörivä tuuletin, jonka lavat näkyvät sumeana kiekkona.", size=30)
    cx, cy = 300, 190
    f.circle(cx, cy, 160, ALUMINIUM, METAL_EDGE, 3)
    f.circle(cx, cy, 130, "#dde1e6")
    for k in range(3):
        a = k * 2 * math.pi / 3
        for off, op in ((0, 0.75), (0.25, 0.4), (0.5, 0.18)):
            b = a - off
            pt = lambda ang, r: f"{n(cx + r * math.cos(ang))},{n(cy - r * math.sin(ang))}"
            f.path(f"M{cx},{cy} L{pt(b - 0.28, 135)} Q{pt(b, 165)} {pt(b + 0.28, 135)} Z", IRON, None, 0, f'opacity="{op}"')
    f.circle(cx, cy, 24, INK)
    f.line(cx, 352, cx, 395, INK, 12)
    f.line(cx - 90, 398, cx + 90, 398, INK, 12)
    return f.svg()


FIGURES = {"title": title, "hook": hook, "boundary": boundary, "shells": shells, "transition-q": transition_q,
           "transition": transition, "carbon": carbon, "levels": levels, "fan": fan}


# no white tags behind labels: the slide's own colour shows through
FIGURES = {name: (lambda draw=draw: draw().replace("background:#ffffff;", "")) for name, draw in FIGURES.items()}


# the page's figure without white label tags
def _plain():
    spec = importlib.util.spec_from_file_location("page_figures_fy8_5", pathlib.Path(__file__).with_name("figures.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.FIGURES["string"]().replace("background:#ffffff;", "")


FIGURES["string-plain"] = _plain

