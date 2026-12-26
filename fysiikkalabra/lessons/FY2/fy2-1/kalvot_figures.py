"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Energy colours as in the page's figures and
simulation: potential green, kinetic orange, thermal red and hatched."""
import math
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, SAND, SAND_DARK, ALUMINIUM, METAL_EDGE, COPPER, GLASS, HOT, HOT_LIGHT, COLD, HEAT_LIGHT, HEAT, GOOD, IRON, n

POT, KIN, THM = GOOD, HEAT, HOT


def _page():
    spec = importlib.util.spec_from_file_location("fy21_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


def _hatch(f, fid):
    f.defs_add(f'<pattern id="{fid}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<rect width="10" height="10" fill="{THM}"/><line x1="0" y1="0" x2="0" y2="10" stroke="#f2a69c" stroke-width="4"/></pattern>')
    return f"url(#{fid})"


def _ball(f, cx, cy, r=22):
    f.circle(cx, cy, r, HOT_LIGHT, INK, 3)
    f.path(f"M{n(cx - r)},{n(cy)} Q{n(cx)},{n(cy + 10)} {n(cx + r)},{n(cy)} M{n(cx)},{n(cy - r)} Q{n(cx - 10)},{n(cy)} {n(cx)},{n(cy + r)}", "none", INK, 2)


def title():
    f = Fig("kal21-title", 620, "Kuvitus: pomppiva pallo, jonka pomput madaltuvat ja joka lopulta jää lepoon lattialle.", size=30)
    _bounce(f, 620)
    return f.svg()


def _bounce(f, height):
    floor = height - 60
    f.rect(0, floor, 600, 60, SAND)
    f.line(0, floor, 600, floor, INK, 3)
    d = f"M40,{floor - 340} Q80,{floor - 340} 120,{floor}"
    x = 120
    tops = [(40, floor - 340)]
    for h, w in ((230, 150), (140, 125), (80, 95), (40, 65)):
        d += f" Q{n(x + w / 2)},{n(floor - 2 * h)} {n(x + w)},{floor}"
        tops.append((x + w / 2, floor - h)); x += w
    f.path(d, "none", MUTED, 3, 'stroke-dasharray="10 10"')
    for x1, y1 in tops[:4]:
        _ball(f, x1, y1 - 22 if y1 > floor - 300 else y1, 22)
    _ball(f, x + 14, floor - 22, 22)


def bounce():
    f = Fig("kal21-bounce", 440, "Kaavakuva: pallon pomput madaltuvat, ja lopussa pallo on levossa.", size=30)
    _bounce(f, 440)
    return f.svg()


def types():
    """The page's seven icons, larger, in three rows."""
    page = _page()
    f = Fig("kal21-types", 680, "Kaavakuva: seitsemän energialajia esimerkein: potentiaali-, liike-, lämpö-, kemiallinen, säteily-, sähkö- ja ydinenergia.", size=34)

    def place(cx, cy, k=1.7):
        f.add(f'<g transform="translate({cx},{cy}) scale({k})">')

    cells = ((100, 90), (300, 90), (500, 90), (100, 300), (300, 300), (500, 300), (100, 510))
    # potential: a ball on a ledge
    place(*cells[0])
    f.rect(-30, -8, 36, 44, ALUMINIUM, INK, 2); f.rect(-42, 36, 84, 7, SAND, INK, 1.5)
    page._ball(f, "kal21-tp", -12, -20, 12)
    f.arrow(22, -14, 22, 34, MUTED, 2, 9)
    f.add("</g>")
    # kinetic: a moving ball
    place(*cells[1])
    f.rect(-42, 36, 84, 7, SAND, INK, 1.5)
    page._ball(f, "kal21-tk", 2, 20, 16)
    for i in range(3): f.line(-42, 8 + i * 12, -22, 8 + i * 12, MUTED, 2)
    f.arrow(0, -14, 40, -14, HOT, 4, 13)
    f.add("</g>")
    # thermal: a hot mug
    place(*cells[2])
    f.path("M-26,-6 L-22,34 Q-22,42 -14,42 L14,42 Q22,42 22,34 L26,-6 Z", GLASS, INK, 2.5)
    f.path("M-24,6 L-21,34 Q-21,40 -14,40 L14,40 Q21,40 21,34 L24,6 Z", HOT_LIGHT, None, 0)
    f.path("M25,6 Q44,6 44,20 Q44,32 22,32", "none", INK, 2.5)
    for dx in (-12, 0, 12): f.path(f"M{dx},-14 q-7,-9 0,-18 q7,-9 0,-18", "none", HOT, 2.5)
    f.add("</g>")
    place(*cells[3]); page._battery(f, 0, -4); f.add("</g>")
    place(*cells[4])
    for i in range(12):
        c, sn = math.cos(math.radians(30 * i)), math.sin(math.radians(30 * i))
        f.line(c * 29, sn * 29, c * 43, sn * 43, HOT, 3)
    f.circle(0, 0, 21, HEAT_LIGHT, HOT, 2.5)
    f.add("</g>")
    place(*cells[5])
    f.path("M8,-42 L-20,4 L-3,4 L-10,42 L22,-8 L5,-8 Z", HEAT_LIGHT, INK, 2.5)
    f.add("</g>")
    place(*cells[6])
    pts = [(0, 0)] + [(18 * math.cos(math.radians(60 * i + 30)), 18 * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    for i, (dx, dy) in enumerate(pts): f.circle(dx, dy, 10, COPPER if i % 2 == 0 else ALUMINIUM, INK, 2)
    f.add("</g>")
    for (cx, cy), name in zip(cells, ("potentiaali", "liike", "lämpö", "kemiallinen", "säteily", "sähkö", "ydin")):
        if name == "lämpö":   # the mug's energy is thermal energy, not heat (slide kahvi)
            f.tex(cx - 4, cy + 112, r"\text{lämpöenergia}", "middle", INK, 32, 208)
            continue
        f.tex(cx, cy + 112, rf"\text{{{name}}}", "middle", INK, 34, 196)
    return f.svg()


def chain():
    page = _page()
    f = Fig("kal21-chain", 620, "Kaavakuva: taskulampussa pariston kemiallinen energia muuttuu sähköenergiaksi ja lamppu muuttaa sen valoksi ja lämpöenergiaksi. Kuva on kaavamainen: valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli, mutta valon osuus ei ole mittakaavassa.", size=34)
    f.add('<g transform="translate(120,180) scale(2.4)">'); page._battery(f, 0, -4); f.add("</g>")
    f.tex(120, 40, r"\text{paristo}", "middle", INK, 36, 220)
    f.tex(120, 340, r"\text{kemiallinen}", "middle", INK, 34, 240)
    f.block_arrow(230, 180, 350, 180, HEAT_LIGHT, shaft=44, head=90, headlen=46)
    f.tex(290, 100, r"\text{sähkö}", "middle", INK, 34, 160)
    f.circle(460, 180, 80, GLASS, INK, 5)
    f.path("M430,190 L445,160 L460,190 L475,160 L490,190", "none", HOT, 6)
    f.rect(432, 258, 56, 62, ALUMINIUM, INK, 4)
    for k in range(3): f.line(432, 274 + 16 * k, 488, 274 + 16 * k, INK, 3)
    f.block_arrow(430, 350, 250, 450, HEAT_LIGHT, shaft=12, head=40, headlen=34)
    f.block_arrow(490, 350, 490, 470, HOT, shaft=32, head=72, headlen=44)
    f.tex(200, 520, r"\text{valo}", "middle", INK, 40, 220)
    f.tex(440, 560, r"\text{lämpöenergia}", "middle", HOT, 40, 320)
    return f.svg()


def mug():
    f = Fig("kal21-mug", 560, "Kaavakuva: kuuma kahvikuppi, josta energiaa siirtyy lämpönä viileämpään ilmaan.", size=34)
    cx = 230
    f.path(f"M{cx - 160},200 L{cx - 138},470 Q{cx - 138},515 {cx - 90},515 L{cx + 90},515 Q{cx + 138},515 {cx + 138},470 L{cx + 160},200 Z", GLASS, INK, 5)
    f.path(f"M{cx - 150},245 L{cx - 133},468 Q{cx - 133},508 {cx - 90},508 L{cx + 90},508 Q{cx + 133},508 {cx + 133},468 L{cx + 150},245 Z", HOT_LIGHT, None, 0)
    f.path(f"M{cx + 152},245 Q{cx + 270},245 {cx + 270},330 Q{cx + 270},420 {cx + 140},420", "none", INK, 8)
    for dx in (-80, 0, 80):
        f.path(f"M{cx + dx},180 q-26,-32 0,-68 q26,-32 0,-68", "none", HOT, 7)
    f.line(30, 520, 570, 520, INK, 5)
    f.add('<g class="f" data-f="l">')
    f.block_arrow(430, 190, 560, 90, HEAT_LIGHT, shaft=30, head=70, headlen=46)
    f.tex(520, 210, r"\text{lämpö }", "middle", INK, 40, 150)
    f.add("</g>")
    return f.svg()


def bars():
    f = Fig("kal21-bars", 470, "Pylväskaavio: alussa koko energia on potentiaalienergiaa, lopussa osa on liike-energiaa ja osa lämpöenergiaa. Pylväät ovat yhtä korkeat.", size=34)
    hatch = _hatch(f, "kal21-h")
    base, H = 370, 280
    f.rect(100, base - H, 120, H, POT, INK, 3)
    f.tex(160, base + 35, r"\text{alussa}", "middle")
    y = base - 0.12 * H
    f.rect(330, y, 120, 0.12 * H, hatch, INK, 3)
    f.rect(330, base - H, 120, 0.88 * H, KIN, INK, 3)
    f.tex(390, base + 35, r"\text{lopussa}", "middle")
    f.line(70, base - H, 465, base - H, INK, 2.5, "8 6")
    f.line(70, base, 460, base, INK, 3)
    f.tex(160, base - H / 2, r"E_\text{p}", "middle", WHITE)
    f.tex(390, base - H / 2 - 25, r"E_\text{k}", "middle")
    f.tex(466, base - 0.06 * H, r"E_\text{lämpö}", "start", THM)
    f.tex(300, 45, r"\text{yhtä korkeat}", "middle", MUTED)
    return f.svg()


def conserve():
    f = Fig("kal21-cons", 520, "Pylväskaavio: skeittarin energiat alussa, välillä ja lopussa. Alussa potentiaalienergiaa on 800 J. Välillä potentiaalienergiaa on 300 J, "
            "liike-energiaa 450 J ja lämpöenergiaa 50 J. Lopussa liike-energiaa on 700 J ja lämpöenergiaa 100 J. Jokaisen pylvään kokonaiskorkeus on 800 J.", size=34)
    hatch = _hatch(f, "kal21-ch")
    base, per = 390, 0.34
    for x, cap, parts in ((40, "alussa", ((800, POT),)), (230, "välillä", ((50, hatch), (450, KIN), (300, POT))), (420, "lopussa", ((100, hatch), (700, KIN)))):
        y = base
        for val, fill in parts:
            h = val * per; f.rect(x, y - h, 70, h, fill, INK, 2.5); y -= h
            f.tex(x + 80, y + h / 2 - (6 if val == 450 else 0) - (8 if val == 50 else 0), rf"{val}\,\text{{J}}", "start", THM if fill == hatch else INK, 34, 110)
        f.tex(x + 35, base + 34, rf"\text{{{cap}}}", "middle", INK, 34, 160)
    top = base - 800 * per
    f.line(20, top, 580, top, INK, 2.5, "8 6")
    f.tex(300, 40, r"\text{yhteensä } 800\,\text{J}", "middle", INK, 34, 420)
    f.line(20, base, 580, base, INK, 3)
    for x, fill, sym in ((60, POT, r"E_\text{p}"), (230, KIN, r"E_\text{k}"), (400, hatch, r"E_\text{lämpö}")):
        f.rect(x, 486, 24, 24, fill, INK, 2); f.tex(x + 36, 498, sym, "start", INK, 34, 120)
    return f.svg()


def _skate(fid, label, end):
    page = _page()
    f = Fig(fid, 420, label, size=34)
    hatch = _hatch(f, fid + "h")
    W, top, HH, cx = 220, 110, 150, 300
    bottom = top + HH
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top} L{cx + W + 30},{bottom + 70} L{cx - W - 30},{bottom + 70} Z", ALUMINIUM)
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top}", "none", INK, 4)
    page._skater(f, cx - W + 4, top - 2, 0, 2.2)
    page._skater(f, cx, bottom - 3, 0, 2.2)
    f.tex(cx - W + 70, 40, r"E_\text{p} = 840\,\text{J}", "start", POT, 36, 300)
    f.tex(cx, bottom + 48, r"E_\text{k} = 0{,}72\,\text{kJ}", "middle", INK, 36, 300)
    if end:
        f.add('<g class="f" data-f="v">')
        f.rect(cx - 190, 362, 30, 30, hatch, INK, 2.5)
        f.tex(cx - 140, 378, r"E_\text{lämpö} = 120\,\text{J}", "start", THM, 38, 340)
        f.add("</g>")
    return f.svg()


def skate():
    return _skate("kal21-skate", "Kaavakuva: skeittari half-pipen reunalla ja pohjalla. Reunalla potentiaalienergia 840 J, pohjalla liike-energia 0,72 kJ.", False)


def skate_end():
    return _skate("kal21-skate2", "Kaavakuva: skeittari half-pipen reunalla ja pohjalla; kitka on muuttanut 120 J lämpöenergiaksi.", True)


def _throw(fid, label, end):
    f = Fig(fid, 460, label, size=34)
    x = 150
    f.line(40, 420, 560, 420, INK, 4)
    f.line(x, 390, x, 90, MUTED, 3, "10 8")
    _ball(f, x, 396, 22)
    _ball(f, x, 66, 22)
    f.arrow(x, 364, x, 280, "#1971c2", 7, 22)
    f.tex(x + 14, 290, r"\overline{v}", "start", "#1971c2", 40)
    f.tex(x + 45, 66, r"E_\text{p} = 11{,}2\,\text{J}", "start", POT, 34, 330)
    f.tex(x + 45, 396, r"E_\text{k} = 12{,}0\,\text{J}", "start", INK, 34, 330)
    if end:
        f.add('<g class="f" data-f="a">')
        f.tex(x + 45, 120, r"E_\text{k} = 0\,\text{J}", "start", INK, 34, 260)
        f.add("</g>")
        f.add('<g class="f" data-f="b">')
        f.tex(x + 45, 172, r"E_\text{lämpö} = 0{,}8\,\text{J}", "start", THM, 36, 360)
        f.add("</g>")
    return f.svg()


def throw():
    return _throw("kal21-throw", "Kaavakuva: pallo heitetään suoraan ylöspäin. Alussa liike-energia 12,0 J, lakikorkeudella potentiaalienergia 11,2 J.", False)


def throw_end():
    return _throw("kal21-throw2", "Kaavakuva: ylöspäin heitetyn pallon lakikorkeudella liike-energia on nolla, ja 0,8 J on muuttunut lämpöenergiaksi.", True)


def _opt(fid, label, ek):
    """One option of the prediction: the bars of E_p and E_k at the bottom, to the same scale, with the starting energy dashed."""
    f = Fig(fid, 330, label, size=44, width=300)
    base, H = 265, 180 / 981
    f.line(20, base - 981 * H, 280, base - 981 * H, HOT, 4, "12 8")
    f.tex(85, 30, r"981\,\text{J}", "middle", HOT, 44, 170)
    f.line(20, base, 280, base, INK, 4)
    for x, val, col, sym in ((45, 0, POT, r"E_\text{p}"), (175, ek, KIN, r"E_\text{k}")):
        if val > 0: f.rect(x, base - val * H, 80, val * H, col, INK, 3)
        else: f.line(x, base - 3, x + 80, base - 3, INK, 8)
        f.tex(x + 40, base + 38, sym, "middle", INK, 44, 100)
    return f.svg()


_OPT = "Pylväskaavio: potentiaalienergia on nolla, katkoviiva on lähtöenergia 981 J. "


def opt_all():
    return _opt("kal21-o1", _OPT + "Liike-energian pylväs ulottuu katkoviivalle.", 981)


def opt_zero():
    return _opt("kal21-o2", _OPT + "Liike-energiaa ei ole.", 0)


def opt_more():
    return _opt("kal21-o3", _OPT + "Liike-energian pylväs ylittää katkoviivan.", 1150)


def opt_less():
    return _opt("kal21-o4", _OPT + "Liike-energian pylväs jää katkoviivan alapuolelle.", 650)


def gym():
    """The chapter's opening picture for a slide: the same gym with a tinted wall instead of a white one (teacher 2026-12-23, B 825)."""
    svg = _page().FIGURES["hero"]()
    return svg.replace('stop-color="#ffffff"/><stop offset="1" stop-color="#f6f1e6"', 'stop-color="#dbe8df"/><stop offset="1" stop-color="#c8dbcf"')

FIGURES = {"gym": gym, "types": types, "chain": chain, "opt-ek-all": opt_all, "opt-ek-zero": opt_zero, "opt-ek-more": opt_more, "opt-ek-less": opt_less, "title": title, "bounce": bounce, "mug": mug, "bars": bars, "conserve": conserve, "skate": skate, "skate-end": skate_end, "throw": throw, "throw-end": throw_end}
