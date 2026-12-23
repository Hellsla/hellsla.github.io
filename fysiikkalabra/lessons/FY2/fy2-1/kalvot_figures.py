"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Energy colours as in the page's figures and
simulation: potential blue, kinetic light orange, thermal red and hatched."""
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, SAND, SAND_DARK, ALUMINIUM, METAL_EDGE, COPPER, GLASS, HOT, HOT_LIGHT, COLD, HEAT_LIGHT, IRON, n

POT, KIN, THM = COLD, HEAT_LIGHT, HOT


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
    f = Fig("kal21-title", 480, "Kuvitus: pomppiva pallo, jonka pomput madaltuvat ja joka lopulta jää lepoon lattialle.", size=30)
    _bounce(f, 480)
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


def mug():
    f = Fig("kal21-mug", 420, "Kaavakuva: kuuma kahvikuppi, josta energiaa siirtyy lämpönä viileämpään ilmaan.", size=34)
    cx = 250
    f.path(f"M{cx - 110},170 L{cx - 95},340 Q{cx - 95},370 {cx - 60},370 L{cx + 60},370 Q{cx + 95},370 {cx + 95},340 L{cx + 110},170 Z", GLASS, INK, 4)
    f.path(f"M{cx - 104},205 L{cx - 92},338 Q{cx - 92},364 {cx - 60},364 L{cx + 60},364 Q{cx + 92},364 {cx + 92},338 L{cx + 104},205 Z", HOT_LIGHT, None, 0)
    f.path(f"M{cx + 104},205 Q{cx + 190},205 {cx + 190},260 Q{cx + 190},320 {cx + 96},320", "none", INK, 6)
    for dx in (-55, 0, 55):
        f.path(f"M{cx + dx},150 q-18,-22 0,-46 q18,-22 0,-46", "none", HOT, 5)
    f.line(40, 374, 560, 374, INK, 4)
    f.block_arrow(410, 150, 540, 90, HEAT_LIGHT, shaft=20, head=44, headlen=34)
    f.tex(470, 185, r"\text{lämpö}", "middle", INK, 34)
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
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top} L{cx + W + 30},{bottom + 30} L{cx - W - 30},{bottom + 30} Z", ALUMINIUM)
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top}", "none", INK, 4)
    page._skater(f, cx - W - 2, top - 2, 0, 1.0)
    page._skater(f, cx, bottom - 3, 0, 1.0)
    f.tex(cx - W + 30, 40, r"E_\text{p} = 840\,\text{J}", "start", POT, 36, 300)
    f.tex(cx, top + 50, r"E_\text{k} = 0{,}72\,\text{kJ}", "middle", INK, 36, 300)
    if end:
        f.rect(cx - 190, 330, 30, 30, hatch, INK, 2.5)
        f.tex(cx - 140, 346, r"E_\text{lämpö} = 120\,\text{J}", "start", THM, 38, 340)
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
        f.tex(x + 45, 120, r"E_\text{k} = 0\,\text{J}", "start", INK, 34, 260)
        f.tex(x + 45, 172, r"E_\text{lämpö} = 0{,}8\,\text{J}", "start", THM, 36, 360)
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
    f.tex(175, 30, r"981\,\text{J}", "middle", HOT, 44, 180)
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


FIGURES = {"opt-ek-all": opt_all, "opt-ek-zero": opt_zero, "opt-ek-more": opt_more, "opt-ek-less": opt_less, "title": title, "bounce": bounce, "mug": mug, "bars": bars, "conserve": conserve, "skate": skate, "skate-end": skate_end, "throw": throw, "throw-end": throw_end}
