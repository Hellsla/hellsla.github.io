"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy2-4` writes them into lesson.md.

Energy-flow (Sankey) diagrams drawn to scale: the thickness of an arrow is proportional to the energy or power it carries.
Colours: warm grey = energy taken in, green = useful energy, orange = losses (heat); the same as in the simulation."""
from figlib import Fig, INK, MUTED, RULE, RULE_LIGHT, WHITE, GLASS, HEAT, HEAT_LIGHT, GOOD, GOOD_LIGHT, ALUMINIUM
from figlib import HOT, METAL_EDGE, translate
import herolib as H
from figlib import COLD, IRON, SAND_DARK
from herolib import steel


def hero():
    """The chapter's opening illustration: an incandescent bulb and an LED bulb shining equally bright, heat rising only from the first."""
    f = H.hero("fy24-hero", "Kuvitus: kaksi kattolamppua rinnakkain illalla huoneessa pöydän yllä. Vasemmalla hehkulamppu, jonka hehkulanka "
               "hohtaa ja jonka ympärillä väreilee lämpöä; oikealla ledilamppu. Molempien valokeilat pöydälle ovat yhtä kirkkaat.")
    f.rect(0, 0, 1200, 600, H.grad(f, "fy24h-wall", INK, IRON))
    f.rect(0, 0, 1200, 34, INK)
    H.wood(f, 80, 500, 1040, 28, "fy24h-table")
    f.rect(110, 528, 26, 72, SAND_DARK, INK, 2); f.rect(1064, 528, 26, 72, SAND_DARK, INK, 2)
    for cx, led in ((360, False), (840, True)):
        f.add(f'<path d="M{cx - 60},300 L{cx - 250},500 H{cx + 250} L{cx + 60},300 Z" fill="{HEAT_LIGHT}" fill-opacity="0.3"/>')
        f.add(f'<ellipse cx="{cx}" cy="502" rx="250" ry="16" fill="{HEAT_LIGHT}" fill-opacity="0.55"/>')
        f.circle(cx, 262, 150, H.glow(f, f"fy24h-g{cx}", HEAT_LIGHT, HEAT_LIGHT))
        f.line(cx, 34, cx, 156, ALUMINIUM, 4)
        f.rect(cx - 28, 154, 56, 58, steel(f, f"fy24h-cap{cx}"), INK, 3, 4)
        for k in range(4): f.path(f"M{cx - 28},{166 + 11 * k} L{cx + 28},{171 + 11 * k}", stroke=METAL_EDGE, w=2)
        if led:
            f.path(f"M{cx - 32},212 L{cx - 74},262 Q{cx - 82},346 {cx},352 Q{cx + 82},346 {cx + 74},262 L{cx + 32},212 Z", H.grad(f, "fy24h-led", WHITE, GLASS), INK, 3)
            f.path(f"M{cx - 56},270 Q{cx},250 {cx + 56},270 L{cx + 52},314 Q{cx},330 {cx - 52},314 Z", WHITE)
            for k in range(6): f.rect(cx - 46 + 16 * k, 284, 12, 12, HEAT_LIGHT, INK, 1.5, 2)
            f.rect(cx - 40, 214, 80, 24, ALUMINIUM, INK, 2)
            for k in range(5): f.line(cx - 32 + 16 * k, 216, cx - 32 + 16 * k, 236, METAL_EDGE, 2)      # the cool heat sink
        else:
            f.path(f"M{cx - 32},212 L{cx - 42},238 Q{cx - 96},272 {cx - 84},322 Q{cx - 62},362 {cx},362 Q{cx + 62},362 {cx + 84},322 Q{cx + 96},272 {cx + 42},238 L{cx + 32},212 Z", H.grad(f, "fy24h-bulb", WHITE, HEAT_LIGHT), INK, 3)
            f.path(f"M{cx - 10},214 L{cx - 24},294 M{cx + 10},214 L{cx + 24},294", stroke=METAL_EDGE, w=2.5)
            f.circle(cx, 296, 40, H.glow(f, "fy24h-fil", HEAT_LIGHT, HEAT))
            f.path(f"M{cx - 24},294 q6,-12 12,0 t12,0 t12,0 t12,0", stroke=HOT, w=4)
            H.shimmer(f, [cx - 150, cx - 112, cx + 112, cx + 150], 340, 140, HOT)
            H.shimmer(f, [cx - 30, cx + 30], 150, 90, HOT)
    # a book and a cup on the table, lit alike
    f.rect(230, 470, 140, 30, COLD, INK, 2.5, 3); f.rect(240, 474, 124, 8, WHITE)
    f.path("M800,456 h60 l-6,44 h-48 Z", WHITE, INK, 2.5); f.path("M860,466 q22,4 0,24", stroke=INK, w=4)
    return f.svg()


def grad(f, gid, x0, x1, c0, c1):
    """A horizontal gradient along the flow, in figure coordinates."""
    f.defs_add(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{x1}" y2="0">'
               f'<stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>')
    return f"url(#{gid})"


def flow(f, tag, x0, ytop, H, eta, xs, xend, yloss, xhead_in=None, xtip=None):
    """The three arrows of one device. The input arrow (thickness H) runs from x0 to the split at xs (with an arrowhead
    pointing at the device box when xhead_in is given), the useful arrow (eta * H) stays on the top edge to xend and the
    loss arrow ((1 - eta) * H) bends down so that its top edge is at yloss. Returns (useful, loss) = (y centre, y bottom)."""
    Ta, Th = H * eta, H * (1 - eta)
    tip = xtip or xend + 30
    gi = grad(f, f"{tag}-in", x0, xs, RULE_LIGHT, RULE)
    go = grad(f, f"{tag}-ok", xs, tip, GOOD_LIGHT, GOOD)
    gl = grad(f, f"{tag}-loss", xs, tip, HEAT_LIGHT, HEAT)
    e = 8                                                              # an arrowhead is wider than its shaft by e on each side
    if xhead_in:
        f.path(f"M{x0},{ytop} L{xhead_in - 22},{ytop} L{xhead_in - 22},{ytop - e} L{xhead_in},{ytop + H / 2} L{xhead_in - 22},{ytop + H + e} "
               f"L{xhead_in - 22},{ytop + H} L{x0},{ytop + H} Z", fill=gi, stroke=INK, w=2)
    else:
        f.path(f"M{x0},{ytop} L{xs},{ytop} L{xs},{ytop + H} L{x0},{ytop + H} Z", fill=gi, stroke=INK, w=2)
    f.path(f"M{xs},{ytop} L{xend},{ytop} L{xend},{ytop - e} L{tip},{ytop + Ta / 2} L{xend},{ytop + Ta + e} L{xend},{ytop + Ta} L{xs},{ytop + Ta} Z",
           fill=go, stroke=INK, w=2)
    cx = xs + 90
    f.path(f"M{xs},{ytop + Ta} C{cx},{ytop + Ta} {xs + 30},{yloss} {cx + 40},{yloss} L{xend},{yloss} L{xend},{yloss - e} L{tip},{yloss + Th / 2} "
           f"L{xend},{yloss + Th + e} L{xend},{yloss + Th} L{cx + 40},{yloss + Th} C{xs + 30},{yloss + Th} {cx},{ytop + H} {xs},{ytop + H} Z",
           fill=gl, stroke=INK, w=2)
    return ytop + Ta / 2, yloss + Th


def bulb(f, cx, cy):
    """An incandescent lamp: glass bulb with a glowing filament and a metal base."""
    f.circle(cx, cy - 16, 34, GLASS, INK, 2.5)
    f.path(f"M{cx - 16},{cy - 16} L{cx - 8},{cy - 30} L{cx},{cy - 4} L{cx + 8},{cy - 30} L{cx + 16},{cy - 16}", stroke=HEAT, w=3)
    f.rect(cx - 16, cy + 18, 32, 30, ALUMINIUM, INK, 2.5, rx=4)
    f.line(cx - 16, cy + 28, cx + 16, cy + 28, INK, 1.5)
    f.line(cx - 16, cy + 38, cx + 16, cy + 38, INK, 1.5)


def sankey_lamp():
    f = Fig("fy24-lamp", 350, "Energiavirtakuvio mittakaavassa: hehkulamppu ottaa sähköenergiaa 100 J. Sähkö kulkee vasemmalta lampun kuvaan. "
            "Oikealle jatkuu ohut vihreä nuoli, valon energia 5 J, ja paksu oranssi nuoli, lämmön energia 95 J. Nuolten paksuudet ovat "
            "suhteessa energioihin, joten valon osuus on 5 prosenttia tulevasta energiasta.")
    ytop, H, eta = 96, 120, 0.05
    flow(f, "fy24l", 30, ytop, H, eta, 292, 520, 196, xhead_in=190)
    f.rect(190, 70, 102, 172, WHITE, INK, 2.5, rx=12)
    bulb(f, 241, 126)
    f.tex(30, 28, r"\text{hehkulamppu}", "start")
    f.tex(30, 70, r"E_\text{o} = 100\,\text{J}", "start")
    f.tex(30, ytop + H + 32, r"\text{sähkö}", "start", MUTED)
    f.tex(412, ytop - 28, r"E_\text{a} = 5\,\text{J}\ (\text{valo})", "middle", GOOD, w=230)
    f.tex(412, 196 + 114 + 28, r"E_\text{h} = 95\,\text{J}\ (\text{lämpö})", "middle", w=250)
    f.tex(241, 270, r"\eta = 5\,\%", "middle", w=110)
    return f.svg()


def sankey_pair():
    f = Fig("fy24-pair", 450, "Kaksi energiavirtakuviota samassa mittakaavassa. Ylhäällä hehkulamppu ottaa tehon 60 W ja antaa valotehoa 3 W; "
            "hyötysuhde on 5 prosenttia, ja 57 W muuttuu lämmöksi. Alhaalla ledilamppu ottaa tehon 10 W ja antaa saman valotehon 3 W; "
            "hyötysuhde on 30 prosenttia, ja 7 W muuttuu lämmöksi. Molemmissa vihreä valoteho-nuoli on yhtä paksu, mutta ledilampun tuleva "
            "nuoli on kuudesosa hehkulampun tulevasta nuolesta.")
    s = 1.6                                                            # 1,6 px per watt in both diagrams
    # filament lamp, 60 W
    ytop, H = 84, 60 * s
    yl = ytop + 40
    flow(f, "fy24a", 30, ytop, H, 3.0 / 60, 200, 500, yl, xtip=532)
    f.tex(30, 26, r"\text{hehkulamppu}", "start")
    f.tex(30, 58, r"P_\text{o} = 60\,\text{W}", "start")
    f.tex(30, ytop + H + 30, r"\eta = 5\,\%", "start")
    f.tex(372, ytop - 28, r"P_\text{a} = 3\,\text{W}\ (\text{valo})", "middle", GOOD, w=230)
    f.tex(372, yl + 57 * s + 30, r"P_\text{h} = 57\,\text{W}\ (\text{lämpö})", "middle", w=250)
    rule = 268
    f.line(30, rule, 570, rule, RULE, 1.5, "6 5")
    # LED lamp, 10 W
    ytop2, H2 = rule + 84, 10 * s
    yl2 = ytop2 + 34
    f.tex(30, rule + 28, r"\text{ledilamppu}", "start")
    f.tex(30, rule + 60, r"P_\text{o} = 10\,\text{W}", "start")
    flow(f, "fy24b", 30, ytop2, H2, 3.0 / 10, 200, 500, yl2, xtip=532)
    f.tex(372, ytop2 - 28, r"P_\text{a} = 3\,\text{W}\ (\text{valo})", "middle", GOOD, w=230)
    f.tex(30, ytop2 + H2 + 30, r"\eta = 30\,\%", "start")
    f.tex(372, yl2 + 7 * s + 30, r"P_\text{h} = 7\,\text{W}\ (\text{lämpö})", "middle", w=230)
    return f.svg()


def sankey_grid():
    """A task figure: a motor's energy-flow diagram on squared paper, the input labelled, the outputs without values."""
    f = Fig("fy24-grid", 380, "Energiavirtakuvio mittakaavassa ruutupaperilla: sähkömoottoriin tulee sähköenergiaa 240 J. Tulevan "
            "nuolen paksuus on 8 ruutua. Moottorista lähtee oikealle vihreä hyötyenergian nuoli, liike-energia, jonka paksuus on "
            "2 ruutua, ja alas kaartuva oranssi häviöiden nuoli, lämpö, jonka paksuus on 6 ruutua. Nuolten paksuudet ovat suhteessa "
            "energioihin; hyötyenergian ja häviöiden arvoja ei ole merkitty.")
    sq = 20                                                            # one square of the paper, in figure units
    ytop, H, eta = 80, 8 * sq, 0.25
    flow(f, "fy24g", 30, ytop, H, eta, 310, 510, 200, xhead_in=190, xtip=550)
    grid = "".join(f'<line x1="30" y1="{y}" x2="570" y2="{y}"/>' for y in range(60, 341, sq))
    grid += "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="340"/>' for x in range(30, 571, sq))
    f.add(f'<g stroke="{INK}" stroke-opacity="0.22" stroke-width="1.2">{grid}</g>')   # over the arrows, so their squares can be counted
    f.rect(190, 64, 120, 192, WHITE, INK, 2.5, rx=12)
    f.circle(250, 150, 34, ALUMINIUM, INK, 2.5)                        # the motor: a housing, a shaft and a pulley
    f.circle(250, 150, 12, WHITE, INK, 2.5)
    f.rect(212, 186, 76, 14, ALUMINIUM, INK, 2, rx=3)
    f.tex(250, 228, r"\text{moottori}", "middle", w=120)
    f.tex(30, 20, r"\text{sähkömoottori}", "start", w=200)
    f.tex(36, 54, r"E_\text{o} = 240\,\text{J}", "start", w=180, bg=True)
    f.tex(36, 266, r"\text{sähkö}", "start", MUTED, w=90, bg=True)
    f.tex(430, 50, r"\text{liike-energia}", "middle", GOOD, w=190, bg=True)
    f.tex(430, 352, r"\text{lämpö (häviöt)}", "middle", w=210, bg=True)
    return f.svg()


# Kuvavaihtoehdot (work queue 61.6): the four percentages of Ennuste 1 and 2 as energy-flow arrows drawn to scale. The same box, the same
# input arrow and the same layout in every option; only the thickness of the green useful arrow and the orange loss arrow differs.
def _engine(f, cx, cy):
    """A petrol engine block with three cylinders and an exhaust pipe."""
    f.rect(cx - 36, cy - 8, 72, 36, IRON, INK, 2.5, rx=4)
    for k in (-24, 0, 24): f.rect(cx + k - 9, cy - 28, 18, 22, ALUMINIUM, INK, 2.5, rx=2)
    f.line(cx + 36, cy + 14, cx + 46, cy + 14, INK, 5)


def _eta_option(fid, label, eta, device, power):
    f = Fig(fid, 330, label)
    ytop, H, xs, xend = 54, 100, 292, 500
    y_ok, y_loss = flow(f, fid, 30, ytop, H, eta, xs, xend, ytop + H + 20, xhead_in=190)
    f.rect(190, ytop - 20, 102, H + 40, WHITE, INK, 2.5, rx=12)
    device(f, 241, ytop + H / 2)
    f.tex(30, ytop - 30, power, "start", w=130)
    f.tex(412, ytop - 28, r"\text{hyöty}", "middle", GOOD, w=110)
    f.tex(412, y_loss + 26, r"\text{häviö}", "middle", w=110)
    return f.svg()


def _lamp(f, cx, cy):
    bulb(f, cx, cy - 6)


_ETA = "Energiavirtakuvio mittakaavassa: laite ottaa tehon %s (harmaa nuoli vasemmalla). Oikealle jatkuvat vihreä hyötytehon nuoli ja oranssi häviötehon nuoli; nuolten paksuudet ovat suhteessa tehoihin. "


def opt_eta_90():
    return _eta_option("fy24-e90", _ETA % "60 kW" + "Hyötytehon nuoli on noin yhdeksän kymmenesosaa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kymmenesosa.", 0.9, _engine, r"60\,\text{kW}")


def opt_eta_60():
    return _eta_option("fy24-e60", _ETA % "60 kW" + "Hyötytehon nuoli on noin kolme viidesosaa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kaksi viidesosaa.", 0.6, _engine, r"60\,\text{kW}")


def opt_eta_25():
    return _eta_option("fy24-e25", _ETA % "60 kW" + "Hyötytehon nuoli on noin neljäsosa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kolme neljäsosaa.", 0.25, _engine, r"60\,\text{kW}")


def opt_eta_5():
    return _eta_option("fy24-e5", _ETA % "60 kW" + "Hyötytehon nuoli on hyvin ohut, noin kahdeskymmenesosa otetun tehon nuolen paksuudesta, ja häviötehon nuoli lähes yhtä paksu kuin otetun tehon nuoli.", 0.05, _engine, r"60\,\text{kW}")


def opt_lamp_90():
    return _eta_option("fy24-l90", _ETA % "40 W" + "Hyötytehon nuoli on noin yhdeksän kymmenesosaa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kymmenesosa.", 0.9, _lamp, r"40\,\text{W}")


def opt_lamp_60():
    return _eta_option("fy24-l60", _ETA % "40 W" + "Hyötytehon nuoli on noin kolme viidesosaa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kaksi viidesosaa.", 0.6, _lamp, r"40\,\text{W}")


def opt_lamp_30():
    return _eta_option("fy24-l30", _ETA % "40 W" + "Hyötytehon nuoli on noin kolmasosa otetun tehon nuolen paksuudesta ja häviötehon nuoli noin kaksi kolmasosaa.", 0.3, _lamp, r"40\,\text{W}")


def opt_lamp_5():
    return _eta_option("fy24-l5", _ETA % "40 W" + "Hyötytehon nuoli on hyvin ohut, noin kahdeskymmenesosa otetun tehon nuolen paksuudesta, ja häviötehon nuoli lähes yhtä paksu kuin otetun tehon nuoli.", 0.05, _lamp, r"40\,\text{W}")


def motor_thermal():
    """Task figure: a running electric motor seen by a thermal camera (a drawing with example values)."""
    f = Fig("fy24-thermal", 380, "Piirros lämpökamerakuvasta, esimerkkiarvot: käynnissä oleva sähkömoottori viileässä huoneessa. "
            "Moottorin runko on noin 55 astetta ja akselin laakerin kohta noin 70 astetta, huone 21 astetta. Moottorin ottama teho on "
            "1,0 kW ja antama teho 0,80 kW.")
    f.rect(20, 20, 560, 290, "#1c2c5b", INK, 2.5, rx=8)                    # the cool room, as the camera colours it
    f.path("M21,262 H579 V302 Q579,309 572,309 H28 Q21,309 21,302 Z", "#263a75")     # the floor, inside the rounded frame
    body = grad(f, "fy24t-body", 130, 390, "#d9480f", "#f08c00")
    f.rect(130, 140, 260, 120, body, INK, 2.5, rx=22)
    for k in range(9): f.line(158 + 24 * k, 148, 158 + 24 * k, 252, "#a8360b", 4)          # cooling fins
    f.rect(160, 260, 40, 14, "#c2410c", INK, 2); f.rect(320, 260, 40, 14, "#c2410c", INK, 2)
    f.rect(390, 172, 34, 56, "#ffd43b", INK, 2.5, rx=6)                    # the bearing, the warmest spot
    f.rect(424, 190, 70, 20, "#f08c00", INK, 2.5)                          # the shaft
    f.line(150, 140, 150, 100, WHITE, 1.5); f.tex(44, 84, r"\text{runko } 55\,{}^\circ\text{C}", "start", w=200, bg=True)
    f.line(407, 172, 407, 100, WHITE, 1.5); f.tex(330, 84, r"\text{laakeri } 70\,{}^\circ\text{C}", "start", w=220, bg=True)
    f.tex(556, 44, r"\text{huone } 21\,{}^\circ\text{C}", "end", w=220, bg=True)
    f.block_arrow(30, 200, 128, 200, RULE, 18, 40, 30)
    f.block_arrow(496, 200, 576, 200, GOOD, 16, 36, 28)
    f.tex(30, 342, r"\text{ottoteho } 1{,}0\,\text{kW}", "start", w=250)
    f.tex(570, 342, r"\text{antoteho } 0{,}80\,\text{kW}", "end", GOOD, w=270)
    return f.svg()


def car_sankey():
    """Task figure: a petrol car's energy-flow diagram on squared paper, widths to scale (squares), no percentages."""
    sq = 18
    parts = [("auton liikuttaminen", 5), ("pakokaasut", 7), ("jäähdytys", 6), ("voimansiirron kitka", 2)]
    top, y = 54, 54 + 0
    f = Fig("fy24-car", 590, "Bensiiniauton energiavirtakuvio mittakaavassa ruutupaperilla. Tulevan nuolen, bensiinin energian, leveys on "
            "20 ruutua. Se haarautuu neljäksi nuoleksi: auton liikuttaminen 5 ruutua, pakokaasut 7 ruutua, jäähdytys 6 ruutua ja "
            "voimansiirron kitka 2 ruutua. Nuolissa ei ole prosentteja.")
    x0, xs, xe, tip = 36, 126, 324, 396
    src = 54 + 3 * sq                                       # top of the input arrow, on a grid line
    out = [54]
    for _, w in parts[:-1]: out.append(out[-1] + (w + 2) * sq)
    a = src
    for (name, w), yt in zip(parts, out):
        h = w * sq; m = (xs + xe) / 2
        f.path(f"M{x0},{a} L{xs},{a} C{m},{a} {m},{yt} {xe},{yt} L{tip - 24},{yt} L{tip},{yt + h / 2} L{tip - 24},{yt + h} "
               f"L{xe},{yt + h} C{m},{yt + h} {m},{a + h} {xs},{a + h} L{x0},{a + h} Z", RULE, "#8d8570", 1.5)
        a += h
    grid = "".join(f'<line x1="36" y1="{y}" x2="414" y2="{y}"/>' for y in range(54, 54 + 26 * sq + 1, sq))
    grid += "".join(f'<line x1="{x}" y1="54" x2="{x}" y2="{54 + 26 * sq}"/>' for x in range(36, 415, sq))
    f.add(f'<g stroke="{INK}" stroke-opacity="0.22" stroke-width="1.2">{grid}</g>')
    f.tex(36, 24, r"\text{bensiinin energia}", "start", w=250)
    for (name, w), yt in zip(parts, out):
        cy = yt + w * sq / 2
        words = name.split(" ")
        label = translate(r"\text{%s}" % name)[6:-1]
        words = label.split(" ")
        lines = [label] if len(label) <= 12 else [words[0], " ".join(words[1:])]
        for k, t in enumerate(lines):
            f.tex(420, cy + (k - (len(lines) - 1) / 2) * 28, r"\text{%s}" % t, "start", w=178, size=23)
    return f.svg()


FIGURES = {"motor-thermal": motor_thermal, "car-sankey": car_sankey, "hero": hero, "lamp": sankey_lamp, "pair": sankey_pair, "grid": sankey_grid,
           "opt-eta-90": opt_eta_90, "opt-eta-60": opt_eta_60, "opt-eta-25": opt_eta_25, "opt-eta-5": opt_eta_5,
           "opt-lamp-90": opt_lamp_90, "opt-lamp-60": opt_lamp_60, "opt-lamp-30": opt_lamp_30, "opt-lamp-5": opt_lamp_5}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "motor-thermal": "safe: temperatures 55 and 70 °C, room 21 °C and powers 1,0 and 0,80 kW; no efficiency or losses printed",
    "car-sankey": "safe: input 20 squares and branches 5, 7, 6, 2 squares on squared paper, no percentages or verdict on which is useful",
    "lamp": "reveals: the useful and wasted energy and the efficiency 5 %, printed",
    "pair": "reveals: every power and both efficiencies, printed",
    "grid": "safe: input 240 J labelled, output arrows 2 and 6 squares thick on squared paper, no output values or efficiency",
    "opt-eta-90": "safe: one option of Ennuste 1 (energy-flow arrows, useful share 90 %), no verdict",
    "opt-eta-60": "safe: one option of Ennuste 1 (energy-flow arrows, useful share 60 %), no verdict",
    "opt-eta-25": "safe: one option of Ennuste 1 (energy-flow arrows, useful share 25 %), no verdict",
    "opt-eta-5": "safe: one option of Ennuste 1 (energy-flow arrows, useful share 5 %), no verdict",
    "opt-lamp-90": "safe: one option of Ennuste 2 (energy-flow arrows, useful share 90 %), no verdict",
    "opt-lamp-60": "safe: one option of Ennuste 2 (energy-flow arrows, useful share 60 %), no verdict",
    "opt-lamp-30": "safe: one option of Ennuste 2 (energy-flow arrows, useful share 30 %), no verdict",
    "opt-lamp-5": "safe: one option of Ennuste 2 (energy-flow arrows, useful share 5 %), no verdict",
}
