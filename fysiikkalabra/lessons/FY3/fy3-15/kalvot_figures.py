"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Numbers are those of the chapter's
own example plants (figures.py, lesson.md); widths and heights that show a power are to scale."""
import base64
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, ALUMINIUM, METAL_EDGE, IRON, HEAT, HEAT_LIGHT, COLD, COLD_LIGHT, GOOD_LIGHT, n

SCENE = pathlib.Path(__file__).resolve().parents[3] / "assets/pics/fy3/fy3-15-scene.webp"
ELEC = "#1f2933"
HOT = "#c92a2a"
BLUE = "#1971c2"
LOSS = "#ffc078"


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def box(f, x, y, w, h, lines, fill=RULE_LIGHT, size=32):
    f.rect(x, y, w, h, fill, INK, 3, 12)
    gap = size * 1.2
    y0 = y + h / 2 - gap * (len(lines) - 1) / 2
    for i, t in enumerate(lines):
        f.tex(x + w / 2, y0 + i * gap, t, "middle", INK, size, w)


def tx(s):
    return r"\text{%s}" % s


def _chain(fid, label, p_in, p_out, etas=None, extra=None):
    """The chain downwards: fuel, boiler, steam cycle, generator and transformer, electricity."""
    f = Fig(fid, 600, label, size=34)
    f.tex(300, 30, p_in, "middle", INK, 36, 580)
    names = [["kattila"], ["turbiini ja", "lauhdutin"], ["generaattori", "ja muuntaja"]]
    y = 62
    for i, name in enumerate(names):
        f.arrow(230, y, 230, y + 44, HEAT if i < 2 else INK, 10, 22)
        y += 48
        box(f, 70, y, 320, 108, [tx(s) for s in name])
        if etas:
            f.tex(415, y + 54, etas[i], "start", INK, 34, 185)
        y += 112
    f.arrow(230, y, 230, y + 44, ELEC, 10, 22)
    f.tex(300, y + 72, p_out, "middle", INK, 36, 580)
    return f.svg()


def chain_q():
    return _chain("kal-chq", "Lauhdevoimalaitoksen ketju: polttoaine 500 MW, kattila, turbiini ja lauhdutin, generaattori ja muuntaja, sähkö 200 MW.",
                  r"\text{polttoaine } 500\,\text{MW}", r"\text{sähkö } 200\,\text{MW}")


def chain_ex():
    return _chain("kal-chex", "Esimerkkilaitos: polttoaine 600 MW, vaiheiden hyötysuhteet 0,910, 0,440 ja 0,950, sähköteho kysytään.",
                  r"P_\text{o} = 600\,\text{MW}", r"P_3 = {?}", [r"\eta_1 = 0{,}910", r"\eta_2 = 0{,}440", r"\eta_3 = 0{,}950"])


def chain_up():
    return _chain("kal-chup", "Sama laitos: polttoaine 600 MW, hyötysuhteet 0,910, 0,440 ja 0,950. Yhtä niistä parannetaan 0,02.",
                  r"600\,\text{MW}", r"\text{sähkö } 228\,\text{MW}", [r"0{,}910", r"0{,}440", r"0{,}950"])


def eta_box():
    f = Fig("kal-etab", 460, "Laitos saa ottotehon P_o, antaa hyödyksi antotehon P_a, ja hukkalämmön teho P_h siirtyy ympäristöön.", size=40)
    box(f, 190, 130, 220, 170, [tx("laitos")], size=40)
    f.arrow(20, 215, 182, 215, HEAT, 26, 40)
    f.arrow(418, 215, 580, 215, ELEC, 18, 34)
    f.arrow(300, 306, 300, 390, HEAT, 18, 34)
    f.tex(96, 160, r"P_\text{o}", "middle", INK, 48, 120)
    f.tex(504, 160, r"P_\text{a}", "middle", INK, 48, 120)
    f.tex(300, 430, r"P_\text{h}", "middle", HEAT, 48, 120)
    return f.svg()


def chain_formula():
    f = Fig("kal-chf", 420, "Peräkkäiset vaiheet: ottoteho P_o kerrotaan vaihe kerrallaan hyötysuhteilla, jolloin saadaan P1, P2 ja P3.", size=38)
    ys = [40, 150, 260, 370]
    for i, t in enumerate([r"P_\text{o}", r"P_1", r"P_2", r"P_3"]):
        w = [400, 340, 190, 170][i]
        f.rect(200 - w / 2, ys[i] - 32, w, 64, HEAT if i < 3 else ELEC, INK, 2.5, 8)
        f.tex(200, ys[i], t, "middle", WHITE, 40, 150)
    for i in range(3):
        f.arrow(200, ys[i] + 36, 200, ys[i] + 76, INK, 7, 18)
        f.tex(430, ys[i] + 56, r"\cdot\,\eta_%d" % (i + 1), "start", INK, 46, 160)
    return f.svg()


def sankey(prefix="kalsk-", steps=True):
    """The page's Sankey bands (to scale, 100 MW = 40 px), new ids and larger labels."""
    spec = importlib.util.spec_from_file_location("fy315_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.sankey_lesson().replace("fy315-", prefix)
    svg = re.sub(r"<foreignObject.*?</foreignObject>", "", svg, flags=re.S)
    svg = re.sub(r'<path d="M20,386[^>]*/>', "", svg)
    f = Fig("kal-skl", 400, "x", size=34)
    f.tex(10, 34, r"\text{polttoaine } 500\,\text{MW}", "start", INK, 34, 340)
    f.tex(600, 34, r"\text{sähkö } 200\,\text{MW}", "end", INK, 34, 270)
    def a():
        f.tex(138, 318, r"\text{kattila}", "end", HEAT, 32, 130)
        f.tex(138, 358, r"40\,\text{MW}", "end", HEAT, 32, 130)
    def b():
        f.tex(310, 402, r"\text{lauhdutin } 248\,\text{MW}", "middle", HEAT, 34, 300)
    def c():
        f.tex(600, 290, r"\text{generaattori}", "end", HEAT, 30, 210)
        f.tex(600, 325, r"\text{ja muuntaja}", "end", HEAT, 30, 210)
        f.tex(600, 362, r"12\,\text{MW}", "end", HEAT, 32, 150)
    if steps:
        step(f, "h", a); step(f, "h", b); step(f, "h", c)
    else:
        a(); b(); c()
    inner = f.svg()
    inner = inner[inner.index(">") + 1:inner.rindex("</svg>")]
    inner = re.sub(r"<defs>.*?</defs>", "", inner, flags=re.S)
    svg = re.sub(r'viewBox="[^"]*"', 'viewBox="0 0 610 424"', svg, count=1)
    return svg.replace("</svg>", inner + "</svg>")


def sankey_end():
    return sankey("kalsk2-", False)


def room():
    """The page's drawing with its corners cut round, so the picture's pale corner pieces do not show on the slide."""
    f = Fig("kal15-room", 367.1, "Talvi-ilta kotona: ikkunan alla lämmin patteri, ulkona sataa lunta.")
    data = base64.b64encode(SCENE.read_bytes()).decode()
    f.add('<clipPath id="kal15-room-clip"><rect x="1" y="1" width="598" height="365.1" rx="15"/></clipPath>')
    f.add(f'<image href="data:image/webp;base64,{data}" x="0" y="0" width="600" height="367.1" preserveAspectRatio="none" clip-path="url(#kal15-room-clip)"/>')
    return f.svg()


def title():
    """The plant of the combined-production slide, as the title picture."""
    return chp().replace("kal-chp", "kal-title")


def hydro_vs_fuel():
    f = Fig("kal-hyd", 600, "Ylhäällä vesivoimala: pato, josta vesi virtaa turbiinin läpi. Alhaalla lauhdevoimalaitos: kattila ja turbiini, josta lämpöä siirtyy mereen.", size=34)
    f.tex(300, 26, tx("vesivoimala"), "middle", INK, 36, 400)
    f.path("M20,70 H250 V250 H20 Z", COLD_LIGHT)
    f.path("M250,56 H290 L330,250 H250 Z", ALUMINIUM, INK, 3)
    f.path("M245,200 C300,200 320,235 390,235", "none", BLUE, 18)
    f.circle(420, 235, 34, WHITE, INK, 4)
    for dx, dy in ((0, -28), (24, 14), (-24, 14)):
        f.line(420, 235, 420 + dx, 235 + dy, INK, 6)
    f.arrow(460, 235, 570, 235, ELEC, 10, 24)
    f.line(20, 252, 580, 252, INK, 3)
    f.tex(300, 310, tx("lauhdevoimalaitos"), "middle", INK, 36, 420)
    f.rect(40, 380, 130, 140, RULE_LIGHT, INK, 3, 8)
    f.path("M105,500 c-40,-25 -5,-50 -8,-85 c40,30 55,55 8,85 Z", HEAT)
    f.rect(130, 340, 30, 40, ALUMINIUM, INK, 3)
    f.arrow(174, 420, 280, 420, HEAT, 10, 24)
    f.circle(325, 420, 36, WHITE, INK, 4)
    for dx, dy in ((0, -30), (26, 15), (-26, 15)):
        f.line(325, 420, 325 + dx, 420 + dy, INK, 6)
    f.arrow(366, 420, 560, 420, ELEC, 10, 24)
    f.add('<g class="f" data-f="g2">')
    f.arrow(325, 460, 325, 520, HEAT, 14, 26)
    f.rect(200, 524, 380, 66, COLD_LIGHT, None, 0, 10)
    f.tex(390, 557, tx("lämpöä mereen"), "middle", INK, 34, 360)
    f.add("</g>")
    return f.svg()


def bars():
    f = Fig("kal-bars", 520, "Pylväät mittakaavassa: esimerkkilaitoksen teho 600 MW polttoaineessa, 546 MW kattilan jälkeen, 240 MW höyrykierron jälkeen ja 228 MW sähkönä.", size=32)
    base, k = 420, 0.6
    f.line(10, base, 590, base, INK, 3)
    for i, (v, name, lab) in enumerate(((600, r"P_\text{o}", 600), (546, "P_1", 546), (240.24, "P_2", 240), (228.228, "P_3", 228))):
        x = 30 + 145 * i
        def d(x=x, v=v, name=name, lab=lab, i=i):
            f.rect(x, base - v * k, 105, v * k, ELEC if i == 3 else HEAT, INK, 2)
            f.tex(x + 52, base - v * k - 26, r"%d" % lab, "middle", INK, 34, 130)
            f.tex(x + 52, base + 30, name, "middle", INK, 34, 130)
        if i: step(f, "p%d" % i, d)
        else: d()
    f.tex(300, 492, tx("teho (MW)"), "middle", MUTED, 30, 300)
    return f.svg()


def condenser():
    f = Fig("kal-cond", 450, "Lauhduttimen kaavio: höyry luovuttaa lämpöä teholla P_L läpi virtaavaan meriveteen ja tiivistyy. Veden lämpötila nousee. Kaaviokuva, ei mittakaavassa.", size=34)
    f.defs_add('<linearGradient id="kal-pipe" gradientUnits="userSpaceOnUse" x1="180" y1="0" x2="420" y2="0"><stop offset="0.2" stop-color="#1971c2"/><stop offset="0.8" stop-color="#c92a2a"/></linearGradient>')
    f.rect(160, 20, 280, 310, "#eef5f9", INK, 3, 18)
    f.rect(166, 278, 268, 46, "#a9d1f0", None, 0, 10)
    f.tex(300, 62, tx("höyry"), "middle", INK, 36, 200)
    f.arrow(280, 92, 280, 176, HEAT, 26, 40)
    f.tex(320, 132, r"P_\text{L}", "start", HEAT, 44, 110)
    f.rect(10, 185, 580, 36, "url(#kal-pipe)", INK, 2.5)
    for x in (70, 505):
        f.add(f'<polygon points="{x},189 {x},217 {x + 30},203" fill="#ffffff"/>')
    f.tex(300, 301, tx("lauhde"), "middle", INK, 32, 200)
    f.tex(8, 140, tx("sisään"), "start", INK, 32, 140)
    f.tex(592, 140, tx("ulos"), "end", INK, 32, 130)
    f.tex(8, 262, r"T_1", "start", BLUE, 44, 130)
    f.tex(592, 262, r"T_1 + \Delta T", "end", HOT, 34, 150)
    f.tex(300, 390, r"\text{merivesi: } q_m = \dfrac{m}{t}", "middle", INK, 36, 440)
    return f.svg()


def _house(f, x, y, w=60, h=60):
    f.rect(x, y, w, h, RULE_LIGHT, INK, 3)
    f.path(f"M{x - 6},{y} L{x + w / 2},{y - 34} L{x + w + 6},{y} Z", RULE, INK, 3)
    f.rect(x + w / 2 - 12, y + 16, 24, 22, HEAT_LIGHT, INK, 2)


def chp():
    f = Fig("kal-chp", 470, "Yhteistuotantolaitos: polttoaine voimalaitokseen, sähkö verkkoon ja lauhduttimen lämpö kaukolämpöputkia pitkin taloihin ja takaisin.", size=34)
    f.tex(10, 30, tx("polttoaine"), "start", INK, 34, 220)
    f.arrow(70, 58, 70, 145, HEAT, 14, 26)
    f.rect(20, 150, 230, 170, ALUMINIUM, INK, 3, 8)
    f.rect(180, 70, 36, 80, RULE_LIGHT, INK, 3)
    f.tex(135, 235, tx("voimalaitos"), "middle", INK, 32, 220)
    f.arrow(252, 180, 560, 180, ELEC, 12, 28)
    f.tex(590, 140, tx("sähkö"), "end", INK, 36, 200)
    f.path("M250,265 H420 V330", "none", HOT, 16)
    f.path("M250,300 H385 V360 H420", "none", BLUE, 16)
    for x in (420, 505):
        _house(f, x, 320)
    f.tex(590, 420, tx("kaukolämpö"), "end", HOT, 34, 260)
    f.tex(130, 370, tx("paluuvesi"), "middle", BLUE, 30, 200)
    return f.svg()


def chp_graph():
    f = Fig("kal-graph", 530, "Pinottu kuvaaja yhteistuotantolaitoksesta, polttoaineteho 400 MW. Kaukolämpötehon kasvaessa nollasta 232 MW:iin sähköteho pienenee 160 MW:sta 120 MW:iin ja hukkalämpö 240 MW:sta 48 MW:iin. Kuvaaja on mittakaavassa.", size=30)
    X = lambda p: 90 + p * 2.0
    Y = lambda p: 430 - p * 0.9
    f.path(f"M{X(0)},{Y(160)} L{X(232)},{Y(120)} V{Y(0)} H{X(0)} Z", "#c5cad1")
    f.path(f"M{X(0)},{Y(160)} L{X(232)},{Y(120)} V{Y(352)} Z", "#ffc078")
    f.path(f"M{X(0)},{Y(160)} L{X(232)},{Y(352)} V{Y(400)} H{X(0)} Z", "#efece4")
    f.line(X(0), Y(160), X(232), Y(120), ELEC, 5)
    f.line(X(0), Y(160), X(232), Y(352), HEAT, 5)
    f.line(X(0), Y(400), X(250), Y(400), MUTED, 3, "9 7")
    f.line(X(232), Y(0), X(232), Y(400), MUTED, 2, "6 6")
    f.arrow(X(0), Y(0), 596, Y(0), INK, 3, 16)
    f.arrow(X(0), Y(0), X(0), 30, INK, 3, 16)
    for v in (100, 200, 300, 400):
        f.line(X(0) - 8, Y(v), X(0), Y(v), INK, 3)
        f.tex(X(0) - 14, Y(v), str(v), "end", INK, 28, 70)
    for v in (0, 100, 200):
        f.line(X(v), Y(0), X(v), Y(0) + 8, INK, 3)
        f.tex(X(v), Y(0) + 28, str(v), "middle", INK, 28, 70)
    f.tex(596, 508, r"P_\text{k}\ (\text{MW})", "end", INK, 30, 180)
    f.tex(104, 22, r"P\ (\text{MW})", "start", INK, 30, 160)
    f.tex(X(140), Y(52), tx("sähkö"), "middle", INK, 34, 160)
    f.tex(X(168), Y(198), tx("kaukolämpö"), "middle", INK, 32, 210)
    f.tex(X(66), Y(325), tx("hukkalämpö"), "middle", INK, 32, 210)
    return f.svg()


FIGURES = {"room": room, "title": title, "chain-q": chain_q, "chain-ex": chain_ex, "chain-up": chain_up, "chain-formula": chain_formula, "eta-box": eta_box,
           "sankey": sankey, "sankey-end": sankey_end, "hydro": hydro_vs_fuel, "bars": bars, "condenser": condenser, "chp": chp, "chp-graph": chp_graph}
