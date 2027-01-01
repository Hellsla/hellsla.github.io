"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy3-12` writes them into lesson.md."""
import math
from figlib import (Fig, n, GOOD, GOOD_LIGHT, IRON, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT,
                    ALUMINIUM, METAL_EDGE, WATER, WATER_LIGHT, SAND, SAND_LIGHT, GRAIN, GLASS)

import herolib as H

def head(f, x, y, d, color, size=14):
    """A filled arrowhead with its tip at (x, y); d is the direction: up, down, left or right."""
    h = size * 0.5
    pts = {"up": [(x, y), (x - h, y + size), (x + h, y + size)], "down": [(x, y), (x - h, y - size), (x + h, y - size)],
           "right": [(x, y), (x - size, y - h), (x - size, y + h)], "left": [(x, y), (x + size, y - h), (x + size, y + h)]}[d]
    f.path("M" + " L".join(f"{a:g},{b:g}" for a, b in pts) + " Z", fill=color)


def heat_transfer():
    f = Fig("fy312-modes", 300, "Kolme lämmön siirtymistapaa, periaatekuva. Johtuminen: lämpö kulkee metallitangon läpi "
            "kuumasta päästä kylmään. Konvektio: lämmin vesi nousee kattilassa keskellä ja jäähtynyt vajoaa reunoilla, "
            "joten vesi kiertää. Säteily: kuuma kappale lähettää säteilyä, joka kulkee tyhjän tilan läpi.")
    f.defs_add(f'<linearGradient id="fy312-rod" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{HOT}"/>'
               f'<stop offset="0.35" stop-color="{HOT_LIGHT}"/><stop offset="0.7" stop-color="{ALUMINIUM}"/>'
               f'<stop offset="1" stop-color="{ALUMINIUM}"/></linearGradient>')
    f.defs_add(f'<linearGradient id="fy312-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/>'
               f'<stop offset="1" stop-color="{WATER}"/></linearGradient>')
    f.defs_add(f'<radialGradient id="fy312-hot" cx="0.4" cy="0.4" r="0.7"><stop offset="0" stop-color="{HOT_LIGHT}"/>'
               f'<stop offset="1" stop-color="{HOT}"/></radialGradient>')
    # separators
    for x in (200, 400):
        f.line(x, 20, x, 284, RULE, 1.5, "6 5")
    # 1 conduction
    f.rect(14, 130, 172, 36, "url(#fy312-rod)", INK, 2.5, 3)
    f.block_arrow(30, 96, 170, 96, HEAT, 14, 30, 24)
    f.tex(14, 192, r"\text{kuuma}", "start")
    f.tex(186, 192, r"\text{kylmä}", "end")
    f.tex(100, 262, r"\text{johtuminen}", "middle")
    # 2 convection
    f.path("M238,84 V206 Q238,222 254,222 H346 Q362,222 362,206 V84", fill="url(#fy312-water)", stroke=INK, w=3)
    f.rect(236, 84, 128, 3, WATER_LIGHT)  # water surface line
    f.rect(246, 230, 108, 12, HOT, INK, 2, 3)
    for cx_up, cx_dn, s in ((310, 344, 1), (290, 256, -1)):
        f.path(f"M{cx_up},206 V138 Q{cx_up},114 {300 + s * 11},114", stroke=HEAT, w=4)
        f.path(f"M{300 + s * 11},114 Q{cx_dn},114 {cx_dn},138 V186", stroke=COLD_LIGHT if False else WHITE, w=4)
        head(f, cx_up, 150, "up", HEAT)
        head(f, cx_dn, 196, "down", WHITE)
    f.tex(300, 262, r"\text{konvektio}", "middle")
    # 3 radiation
    f.circle(448, 150, 30, "url(#fy312-hot)", INK, 2.5)
    for y in (104, 150, 196):
        f.path(f"M494,{y} q10,-9 20,0 t20,0 t20,0", stroke=HEAT, w=3)
        head(f, 572, y, "right", HEAT)
    f.tex(500, 262, r"\text{säteily}", "middle")
    return f.svg()


def _wavy(f, x1, y1, x2, y2, color, w=3, waves=3.5, amp=7, head=14):
    """A ray of radiation: a wavy line from (x1, y1) with a filled arrowhead at (x2, y2). A copy of fy8-2's wavy(), so
    the greenhouse effect is drawn the same way in both courses (teacher 2026-11-11, illustration audit)."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    run = L - head
    pts = []
    for i in range(0, 81):
        s = run * i / 80
        o = amp * math.sin(2 * math.pi * waves * s / run) * min(1, s / 10, (run - s) / 10 + 0.2)
        pts.append(f"{n(x1 + ux * s + px * o)},{n(y1 + uy * s + py * o)}")
    f.path("M" + " L".join(pts), stroke=color, w=w, extra='stroke-linecap="round"')
    bx, by = x2 - ux * head, y2 - uy * head; hw = head * 0.5
    f.path(f"M{n(x2)},{n(y2)} L{n(bx + px * hw)},{n(by + py * hw)} L{n(bx - px * hw)},{n(by - py * hw)} Z", fill=color)


def energy_balance():
    """Drawn as fy8-2/greenhouse, the series' model of the greenhouse effect (teacher 2026-11-11, illustration audit):
    the sky as the atmosphere, the Sun as a disc, radiation as wavy rays, a greenhouse-gas molecule that sends part of
    the thermal radiation back down. The content is this chapter's: sunlight in, a part reflected, thermal radiation
    up, a part of it back."""
    f = Fig("fy312-balance", 340, "Maapallon energiatasapaino, periaatekuva. Auringosta tuleva säteily kulkee ilmakehän "
            "läpi maanpintaan; osa siitä heijastuu takaisin avaruuteen. Maanpinta säteilee lämpösäteilyä ylöspäin, ja "
            "ilmakehän kasvihuonekaasut säteilevät osan siitä takaisin alas.")
    f.defs_add(f'<linearGradient id="fy312-air" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{COLD_LIGHT}"/><stop offset="1" stop-color="{GLASS}"/></linearGradient>')
    f.rect(12, 12, 576, 262, "url(#fy312-air)")
    f.rect(12, 274, 576, 54, GOOD_LIGHT, None)
    f.line(12, 274, 588, 274, GOOD, 3)
    f.tex(300, 304, r"\text{maanpinta}", "middle", w=140)
    f.tex(24, 246, r"\text{ilmakehä}", "start", w=110)
    # sunlight: in to the ground, and the reflected part back out to space
    H.sun(f, "fy312-sun", 70, 66, r=30, rays=False)
    f.tex(122, 50, r"\text{Aurinko}", "start", w=110)
    _wavy(f, 98, 98, 190, 266, HEAT, 3.5, 4, 8)
    _wavy(f, 214, 266, 290, 40, HEAT_LIGHT, 3.5, 4, 8)
    f.tex(302, 52, r"\text{heijastuu}", "start", w=120)
    # thermal radiation up to a greenhouse-gas molecule (O=C=O), which sends it on up and back down
    _wavy(f, 330, 268, 416, 150, HOT, 3.5, 5, 9)
    f.tex(370, 250, r"\text{lämpösäteily}", "start", w=150)
    cx, cy = 450, 118
    f.circle(cx - 30, cy, 14, HOT_LIGHT, INK, 2); f.circle(cx + 30, cy, 14, HOT_LIGHT, INK, 2); f.circle(cx, cy, 16, IRON, INK, 2)
    f.tex(cx, cy - 40, r"\text{CO}_2", "middle")
    _wavy(f, cx + 34, cy + 22, 562, 266, HOT, 3.5, 5, 9)
    f.tex(486, 192, r"\text{takaisin}", "end", w=100)
    _wavy(f, cx + 40, cy - 10, 572, 40, HOT, 3.5, 3, 8)
    return f.svg()


def wall_temperature():
    f = Fig("fy312-wall", 300, "Seinän poikkileikkaus ja lämpötilan kulku, periaatekuva. Seinässä on ohut sisälevy, paksu "
            "eristekerros ja ohut ulkoverhous. Lämpötila laskee sisältä 21 asteesta ulos miinus 15 asteeseen eli "
            "36 kelviniä, ja suurin osa laskusta tapahtuu eristeessä. Lämpöteho P kulkee seinän läpi sisältä ulos.")
    f.defs_add(f'<pattern id="fy312-wool" width="14" height="14" patternUnits="userSpaceOnUse">'
               f'<path d="M1,4 q4,-5 6,0 t6,0 M1,11 q4,-5 6,0 t6,0" fill="none" stroke="{GRAIN}" stroke-width="1.5"/></pattern>')
    top, bot = 64, 222                        # 21 degC and -15 degC levels
    f.line(40, top, 570, top, MUTED, 1.5, "6 5")
    f.line(40, bot, 570, bot, MUTED, 1.5, "6 5")
    f.rect(220, 40, 36, 200, ALUMINIUM, INK, 2.5)
    f.rect(256, 40, 124, 200, SAND_LIGHT, INK, 2.5)
    f.rect(256, 40, 124, 200, "url(#fy312-wool)")
    f.rect(380, 40, 28, 200, ALUMINIUM, INK, 2.5)
    f.rect(302, 85, 68, 30, WHITE, None, 0, 4, 'fill-opacity="0.85"')
    f.tex(336, 100, r"\text{eriste}", "middle")
    f.path("M40,64 H220 L256,72 L380,214 L408,222 H570", stroke=HOT, w=4)
    f.tex(130, 40, r"21\,{}^\circ\text{C}", "middle")
    f.tex(130, 100, r"\text{sisällä}", "middle")
    f.tex(500, 196, r"-15\,{}^\circ\text{C}", "middle")
    f.tex(500, 150, r"\text{ulkona}", "middle")
    f.path("M30,64 H24 V222 H30", stroke=INK, w=2)
    f.tex(36, 143, r"\Delta T = 36\,\text{K}", "start", bg=True)
    f.block_arrow(120, 272, 470, 272, HEAT, 12, 32, 26)
    f.tex(484, 272, "P", "start", HEAT)
    return f.svg()


def hero():
    """The chapter's opening illustration: the Earth seen from space, the Sun at the edge of the picture."""
    f = H.hero("fy312-hero", "Kuvitus: Maa avaruudesta nähtynä, ympärillään ohut ilmakehä. Kuvan vasemmassa reunassa paistaa "
               "Aurinko, ja tähdet tuikkivat mustalla taivaalla.")
    H.space(f, seed=5, count=90)
    f.defs_add(f'<radialGradient id="fy312h-sun" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="{H.HEAT_LIGHT}"/>'
               f'<stop offset="0.8" stop-color="{H.HEAT}"/><stop offset="1" stop-color="{H.HEAT}" stop-opacity="0"/></radialGradient>')
    f.circle(-60, 300, 260, "url(#fy312h-sun)")
    for y in (180, 300, 420):                                         # sunlight in ...
        f.block_arrow(290, y, 460, y, H.HEAT_LIGHT, 12, 30, 24)
    for deg in (-34, 0, 34):                                          # ... and as much radiated out: equal arrows
        c, s_ = H.math.cos(H.math.radians(deg)), H.math.sin(H.math.radians(deg))
        f.block_arrow(800 + 222 * c, 300 + 222 * s_, 800 + 392 * c * (0.96 if deg else 1), 300 + 392 * s_, H.HEAT_LIGHT, 12, 30, 24)
    H.earth(f, "fy312h", 800, 300, 210)
    return f.svg()


def scene():
    """A second everyday scene: a house on a winter night losing heat through its windows and roof."""
    f = H.scene("fy312-scene", "Kuvitus: omakotitalo talviyönä. Lämpöä karkaa ulos ikkunoiden ja katon kautta, mitä kuvaavat "
                "oranssit nuolet. Maassa on lunta.")
    f.rect(0, 0, 600, 360, H.grad(f, "fy312s-night", H.INK, H.COLD))
    for k in range(30): f.circle(H.rnd(k, 8) * 600, H.rnd(k + 40, 8) * 200, 1 + H.rnd(k + 2, 8), H.WHITE)
    f.path("M0,300 Q300,286 600,302 V360 H0 Z", H.WHITE)
    f.rect(170, 170, 260, 136, H.RULE_LIGHT, H.INK, 3)
    f.path("M150,172 L300,80 L450,172 Z", H.IRON, H.INK, 3)
    f.path("M150,172 L300,80 L450,172", stroke=H.WHITE, w=6)
    for x in (200, 340):
        f.rect(x, 200, 60, 54, H.HEAT_LIGHT, H.INK, 3, 3)
        f.line(x + 30, 200, x + 30, 254, H.INK, 2.5)
    f.rect(280, 230, 40, 76, H.SAND, H.INK, 3, 3)
    for x0, y0, x1, y1 in ((230, 226, 230 - 90, 226 + 10), (370, 226, 370 + 90, 226 + 10), (250, 120, 220, 50), (350, 120, 380, 50)):
        f.block_arrow(x0, y0, x1, y1, H.HEAT, 10, 24, 18)
    return f.svg()


def earth_flows():
    """Task figure (no lesson.md block): the radiation power per square metre at the top of the atmosphere, with the
    thermal radiation to space left as a question mark. In 341 W/m², reflected 102 W/m² (balance: 239 W/m² out).
    Redrawn (teacher 2026-11-11, illustration audit): the Earth of the opening illustration, the Sun as a plain disc,
    and the two given arrows to scale (shaft 1 unit per 10 W/m²); the asked arrow is a dashed outline, not to scale."""
    f = Fig("fy312-flows", 280, "Kaavakuva maapallon energiavirroista neliömetriä kohti ilmakehän ylärajalla. Auringosta tulee maapalloon "
            "säteilyä 341 W/m², ja siitä 102 W/m² heijastuu takaisin avaruuteen. Näiden kahden nuolen leveydet ovat mittakaavassa. "
            "Avaruuteen lähtevän lämpösäteilyn tehoa ei ole annettu: sen nuoli on katkoviivalla eikä mittakaavassa. "
            "Maapallo on energiatasapainossa, joten sen lämpötila pysyy vakiona.", width=640)
    f.defs_add(f'<radialGradient id="fy312f-glow"><stop offset="0.62" stop-color="{HEAT_LIGHT}" stop-opacity="0.7"/>'
               f'<stop offset="1" stop-color="{HEAT_LIGHT}" stop-opacity="0"/></radialGradient>')
    f.circle(-4, 150, 84, "url(#fy312f-glow)"); f.circle(-4, 150, 52, HEAT_LIGHT, HEAT, 2.5)
    f.tex(8, 232, r"\text{Aurinko}", "start")
    H.earth(f, "fy312f", 304, 150, 62)
    f.tex(304, 236, r"\text{Maa}", "middle")
    f.block_arrow(84, 150, 234, 150, HEAT, 34, 58, 34)
    f.tex(140, 202, r"341\,\text{W/m}^2", "middle")
    f.block_arrow(262, 102, 176, 50, HEAT_LIGHT, 10, 26, 22)
    f.tex(168, 34, r"102\,\text{W/m}^2", "end")
    f.tex(168, 64, r"\text{heijastuu}", "end")
    x1, x2, y, sh, hd, hl = 376, 560, 150, 24, 46, 32
    f.path(f"M{x1},{y - sh / 2} H{x2 - hl} V{y - hd / 2} L{x2},{y} L{x2 - hl},{y + hd / 2} V{y + sh / 2} H{x1} Z", WHITE, HOT, 2.5,
           extra='stroke-dasharray="7 5" stroke-linejoin="round"')
    f.tex(468, 104, r"?\,\text{W/m}^2", "middle", HOT)
    f.tex(468, 198, r"\text{lämpösäteily}", "middle", HOT)
    return f.svg()


# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "balance": "reveals: the 150 W/m² the atmosphere sends down (tase-ennusta)",
    "heat-transfer": "reveals: which mechanism is which",
    "energy-balance": "safe: the Earth's energy flows, no values",
    "wall-temperature": "reveals: the temperature drop is mostly in the insulation",
    "earth-flows": "safe: incoming 341 and reflected 102 W/m2 as labels and arrows to scale; the outgoing thermal radiation is a question mark on a dashed arrow that is not to scale",
    "pick-wall-cold": "safe: one option of task fy3-12-L1-08 (a blue arrow through the wall from outside in), no verdict",
    "pick-wall-equal": "safe: one option of task fy3-12-L1-08 (two equal arrows through the wall), no verdict",
    "pick-wall-net": "reveals: the right option of task fy3-12-L1-08 (a thick arrow out and a thin arrow in)",
    "pick-wall-hole": "safe: one option of task fy3-12-L1-08 (an arrow through a gap only), no verdict",
    "opt-cond": "safe: one option of Tarkista 2 (conduction through air particles), no verdict",
    "opt-conv": "safe: one option of Tarkista 2 (a curved air flow from fire to face), no verdict",
    "opt-rad": "safe: one option of Tarkista 2 (straight rays from fire to face), no verdict",
    "opt-radair": "safe: one option of Tarkista 2 (rays absorbed by the air and passed on to the face), no verdict",
    "pot-modes": "safe: a pot on a hot plate with the places A (handle), B (water) and C (hand), no mechanism named",
}


# Kuvavaihtoehdot (work queue 61.5): options of the bank task fy3-12-L1-08 (four cross-sections of a wall with arrows)
# and of Tarkista 2 (four drawings of how the heat of a fire reaches a face).
from figlib import SAND, SAND_LIGHT, ICE


def _wall_option(name, desc, kind):
    f = Fig(f"fy312-pick-{name}", 230, desc, width=300, size=26)
    f.rect(15, 55, 100, 140, HEAT_LIGHT, None, 0, 0, 'fill-opacity="0.3"')
    f.rect(185, 55, 100, 140, COLD_LIGHT, None, 0, 0, 'fill-opacity="0.6"')
    if kind == "hole":
        f.rect(115, 55, 70, 45, SAND, INK, 3); f.rect(115, 150, 70, 45, SAND, INK, 3)
    else:
        f.rect(115, 55, 70, 140, SAND, INK, 3)
    f.tex(65, 30, r"21\,{}^\circ\text{C}", "middle"); f.tex(235, 30, r"-15\,{}^\circ\text{C}", "middle")
    if kind == "cold": f.arrow(272, 125, 28, 125, COLD, 4, 18)
    elif kind == "equal":
        f.arrow(28, 100, 272, 100, HEAT, 4, 18); f.arrow(272, 150, 28, 150, HEAT, 4, 18)
    elif kind == "net":
        f.arrow(28, 125, 272, 125, HEAT, 4, 18)
    elif kind == "hole": f.arrow(28, 125, 272, 125, HEAT, 4, 18)
    return f.svg()


_WG = "Vaihtoehto: kaavakuva seinän poikkileikkauksesta. Vasemmalla sisällä on 21 °C ja oikealla ulkona -15 °C. "
def pick_wall_cold(): return _wall_option("wall-cold", _WG + "Sininen nuoli kulkee seinän läpi ulkoa sisälle.", "cold")
def pick_wall_equal(): return _wall_option("wall-equal", _WG + "Kaksi yhtä paksua oranssia nuolta kulkee seinän läpi, toinen sisältä ulos ja toinen ulkoa sisälle.", "equal")
def pick_wall_net(): return _wall_option("wall-net", _WG + "Yksi oranssi nuoli kulkee umpinaisen seinän läpi sisältä ulos.", "net")
def pick_wall_hole(): return _wall_option("wall-hole", _WG + "Seinässä on aukko. Yksi oranssi nuoli kulkee aukon kautta sisältä ulos; umpinaisessa seinän osassa ei ole nuolia.", "hole")


def _fire_scene(f):
    f.rect(25, 180, 70, 14, "#8a5a2b", INK, 2, 3)
    f.path("M60,176 C38,150 52,128 60,100 C66,122 84,126 82,152 C80,164 74,170 60,176 Z", fill=HEAT, stroke=INK, w=2)
    f.path("M62,174 C52,160 58,148 62,134 C70,146 72,160 62,174 Z", fill=HEAT_LIGHT)
    f.circle(285, 125, 32, HEAT_LIGHT, INK, 2.5)
    f.line(318, 132, 318, 132, INK, 1)
    f.tex(60, 212, r"\text{tuli}", "middle"); f.tex(285, 212, r"\text{kasvot}", "middle")


def _heat_option(name, desc, kind):
    f = Fig(f"fy312-opt-{name}", 230, desc, width=330, size=26)
    _fire_scene(f)
    if kind == "cond":
        pts = [(112, 140), (140, 112), (168, 142), (196, 114), (222, 140)]
        for i, (x, y) in enumerate(pts):
            f.circle(x, y, 8, COLD_LIGHT, INK, 2)
            if i < len(pts) - 1:
                x2, y2 = pts[i + 1]; f.arrow(x + 9, y, x + 20, y + (y2 - y) * 0.15, MUTED, 2.5, 7)
        f.arrow(100, 128, 110, 140, MUTED, 2.5, 7)
    elif kind == "conv":
        arc = [(70 + 192 * t, 100 - 70 * math.sin(math.pi * t) + 2 * t) for t in [i / 24 for i in range(25)]]
        for (x1, y1), (x2, y2) in zip(arc, arc[1:-1]): f.line(x1, y1, x2, y2, HEAT, 4, cap="round")
        f.arrow(*arc[-2], *arc[-1], HEAT, 4, 16)
    elif kind == "rad":
        for y in (105, 130, 155): f.arrow(95, y, 246, y, HEAT, 3.5, 16)
    elif kind == "radair":
        f.rect(140, 80, 56, 100, GLASS, MUTED, 2, 8, 'stroke-dasharray="6 5"')
        for x, y in [(155, 105), (180, 118), (158, 140), (182, 158)]: f.circle(x, y, 7, COLD_LIGHT, INK, 2)
        for y in (105, 130, 155): f.arrow(95, y, 134, y, HEAT, 3.5, 14)
        for y in (105, 130, 155): f.arrow(202, y, 246, y, MUTED, 3, 14)
    return f.svg()


_FG = "Vaihtoehto: kaavakuva, jossa vasemmalla on tuli ja oikealla kasvot (ympyrä); välissä on huoneen ilma. "
def opt_cond(): return _heat_option("cond", _FG + "Tulen ja kasvojen välissä on rivi ilman hiukkasia, ja niiden välillä pieniä nuolia hiukkaselta toiselle.", "cond")
def opt_conv(): return _heat_option("conv", _FG + "Oranssi kaareva nuoli nousee tulesta ylös ja kaartuu alas kasvoille.", "conv")
def opt_rad(): return _heat_option("rad", _FG + "Kolme suoraa oranssia nuolta kulkee tulesta suoraan kasvoille ilman välissä olevia merkintöjä.", "rad")
def opt_radair(): return _heat_option("radair", _FG + "Kolme oranssia nuolta kulkee tulesta ilma-alueeseen ja sieltä kolme harmaata nuolta kasvoille.", "radair")

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import COLD_LIGHT, GLASS, HEAT, HOT, HOT_LIGHT, INK, RULE


def balance():
    f = _fl.Fig("d3-balance", 740, "Maanpinnan energiatase neliömetriä kohti, nuolten leveys mittakaavassa. Ilman "
            "ilmakehää: maanpintaan imeytyy Auringosta 240 W/m² ja pinta säteilee 240 W/m². Ilmakehän kanssa: "
            "maanpintaan tulee Auringosta 240 W/m² ja ilmakehästä alas 150 W/m², ja pinta säteilee ylös 390 W/m². "
            "Kummassakin tuleva teho on yhtä suuri kuin lähtevä. Kuva näyttää vain maanpinnan omat energiavirrat yksinkertaisessa mallissa.")
    k = 0.2                                            # units per W/m²
    def ground(y): f.rect(20, y, 560, 40, "#d9b26a", INK, 2.5); f.tex(300, y + 20, r"\text{maanpinta}", "middle", size=24)
    f.tex(300, 24, r"\text{ilman ilmakehää}", "middle", size=28)
    ground(250)
    f.block_arrow(170, 56, 170, 248, HEAT, 240 * k, 240 * k + 22, 30)
    f.block_arrow(430, 248, 430, 56, HOT, 240 * k, 240 * k + 22, 30)
    f.tex(135, 120, r"240", "end"); f.tex(135, 152, r"\text{Aurinko}", "end", size=24)
    f.tex(475, 120, r"240", "start"); f.tex(475, 152, r"\text{säteily}", "start", size=24)
    f.line(20, 320, 580, 320, RULE, 2, "8 6")
    f.tex(300, 350, r"\text{ilmakehän kanssa}", "middle", size=28)
    f.rect(20, 420, 560, 100, GLASS, COLD_LIGHT, 2.5)
    ground(660)
    f.block_arrow(100, 384, 100, 658, HEAT, 240 * k, 240 * k + 22, 30)
    f.block_arrow(254, 510, 254, 658, HOT_LIGHT, 150 * k, 150 * k + 22, 30)
    f.block_arrow(450, 658, 450, 510, HOT, 390 * k, 390 * k + 22, 34)
    f.tex(330, 445, r"\text{ilmakehä}", "middle")
    f.tex(135, 580, r"240", "start"); f.tex(135, 610, r"\text{Aurinko}", "start", size=24)
    f.tex(282, 580, r"150", "start"); f.tex(282, 610, r"\text{alas}", "start", size=24)
    f.tex(505, 580, r"390", "start"); f.tex(505, 610, r"\text{ylös}", "start", size=24)
    f.tex(300, 726, r"\text{W/m}^2,\ \text{yksinkertaisen mallin esimerkkiarvot}", "middle", size=24)
    return f.svg()



def pot_modes():
    """Task figure (fy3-12-L1-10, no lesson.md block): a pot of water on a hot plate with three places to ask about:
    A the metal handle (not touching the plate), B the circulating water, C a hand beside the plate. No heat arrows at A
    or C, and no name of a transfer mechanism."""
    f = Fig("fy312-pot", 416, "Kaavakuva: kattilallinen vettä kuumalla levyllä. Kohta A on kattilan metallikahva, joka ei "
            "kosketa levyä. Kohta B on vesi kattilassa: nuolet näyttävät, että lämmin vesi nousee keskeltä ja viileämpi "
            "vesi laskeutuu reunoilta. Kohta C on käsi kuuman levyn vieressä sivulla.")
    f.defs_add(f'<linearGradient id="fy312p-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WATER_LIGHT}"/><stop offset="1" stop-color="{WATER}"/></linearGradient>')
    # stove and hot plate
    f.rect(140, 320, 330, 60, ALUMINIUM, INK, 2.5, 6)
    f.rect(180, 300, 250, 20, HOT, INK, 2.5, 4)
    f.rect(205, 306, 200, 7, HEAT_LIGHT, None, 0, 3)
    # the pot: water, walls, handle
    f.path("M204,140 V280 Q204,298 222,298 H388 Q406,298 406,280 V140 Z", fill="url(#fy312p-water)")
    f.line(204, 140, 406, 140, WATER, 3)
    f.path("M204,120 V280 Q204,298 222,298 H388 Q406,298 406,280 V120", stroke=INK, w=5)
    f.path("M406,150 H500 Q518,150 518,164 Q518,178 500,178 H406 Z", IRON, INK, 2.5)
    # B: circulation, warm up in the middle, cooler down at the sides
    for cx_up, cx_dn, s in ((316, 378, 1), (294, 232, -1)):
        f.path(f"M{cx_up},270 V200 Q{cx_up},168 {cx_up + s * 24},168 H{cx_dn - s * 24} Q{cx_dn},168 {cx_dn},200 V236", stroke=INK, w=5)
        f.path(f"M{cx_up},270 V200 Q{cx_up},168 {cx_up + s * 24},168", stroke=HEAT, w=4)
        f.path(f"M{cx_up + s * 24},168 H{cx_dn - s * 24} Q{cx_dn},168 {cx_dn},200 V236", stroke=WHITE, w=4)
        head(f, cx_up, 214, "up", HEAT, 20)
        head(f, cx_dn, 256, "down", WHITE, 20)
    # C: an open hand beside the plate, palm towards it: drawn as round strokes, ink first, skin on top
    f.add('<g transform="translate(22,388) scale(0.82) translate(-22,-388)">')     # clear of the stove and the plate
    f.path("M22,388 L64,350", stroke=INK, w=40)
    f.path("M24,386 L62,352", stroke=COLD, w=35)
    strokes = (("M80,332 L90,316", 46), ("M68,316 L70,270", 14), ("M83,310 L86,256", 14), ("M98,310 L104,260", 14),
               ("M111,316 L120,276", 13), ("M94,336 L130,308", 15))
    for d, w in strokes:
        f.path(d, stroke=INK, w=w + 5, extra='stroke-linecap="round"')
    for d, w in strokes:
        f.path(d, stroke=SAND_LIGHT, w=w, extra='stroke-linecap="round"')
    f.add("</g>")
    # letters on white discs with leaders
    def mark(x, y, t, to):
        f.line(x, y, to[0], to[1], INK, 1.5)
        f.circle(to[0], to[1], 4, INK)
        f.circle(x, y, 22, WHITE, INK, 2.5)
        f.tex(x, y, r"\textbf{" + t + "}", "middle", size=30)
    mark(520, 84, "A", (500, 152))
    mark(150, 70, "B", (236, 170))
    mark(40, 190, "C", (70, 313))
    f.tex(510, 40, r"\text{metallikahva}", "middle", size=28)
    f.tex(305, 396, r"\text{kuuma levy}", "middle", size=28)
    return f.svg()


FIGURES = {"balance": balance, "hero": hero, "scene": scene, "heat-transfer": heat_transfer, "energy-balance": energy_balance, "wall-temperature": wall_temperature, "earth-flows": earth_flows,
           "pick-wall-cold": pick_wall_cold, "pick-wall-equal": pick_wall_equal, "pick-wall-net": pick_wall_net, "pick-wall-hole": pick_wall_hole,
           "opt-cond": opt_cond, "opt-conv": opt_conv, "opt-rad": opt_rad, "opt-radair": opt_radair, "pot-modes": pot_modes}
