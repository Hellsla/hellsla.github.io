"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy1-1` writes them into lesson.md."""
import math
from figlib import (Fig, INK, MUTED, RULE_LIGHT, WHITE, GLASS, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, ALUMINIUM, GOOD, GOOD_LIGHT,
                    WATER, WATER_LIGHT, ICE, SAND, SAND_LIGHT, IRON, PAPER, fi, n, translate, visible_len)
import herolib as H
from figstyle import Fig, Axes            # the house illustration style (docs/illustration-style.md)
import figstyle as S


def hero():
    """The chapter's opening illustration: five zoom lenses side by side, each showing a larger thing than the one on its left (a schematic, not to scale)."""
    f = S.hero("fy11-hero", "Kuvitus: viisi kehystä vierekkäin, joista jokainen näyttää edellistä suuremman kohteen. Vasemmalta oikealle: "
               "atomi, punasolu, ihminen, Maa ja galaksi. Kehysten välissä oranssit nuolet osoittavat oikealle: zoomaus ulospäin.")
    f.rect(0, 0, 1200, 600, PAPER)
    cy = 300
    lens = [(68, 40), (200, 62), (382, 90), (632, 130), (982, 190)]
    for k in range(4):
        x = (lens[k][0] + lens[k][1] + lens[k + 1][0] - lens[k + 1][1]) / 2
        f.path(f"M{n(x - 9)},{cy - 16} L{n(x + 11)},{cy} L{n(x - 9)},{cy + 16} Z", HEAT)
    # 1: hydrogen atom, a cloud around a tiny nucleus
    x, r = lens[0]
    f.circle(x, cy, r, COLD_LIGHT, INK, 3)
    for rr, op in ((32, 0.25), (22, 0.35), (12, 0.5)):
        f.circle(x, cy, rr, COLD, None).body[-1] = f'<circle cx="{n(x)}" cy="{n(cy)}" r="{rr}" fill="{COLD}" fill-opacity="{op}"/>'
    f.circle(x, cy, 5, HOT, WHITE, 2)
    # 2: a red blood cell
    x, r = lens[1]
    f.circle(x, cy, r, HOT_LIGHT, INK, 3)
    f.circle(x, cy, 42, HOT, INK, 3)
    f.add(f'<ellipse cx="{n(x)}" cy="{n(cy)}" rx="22" ry="22" fill="{HOT_LIGHT}" fill-opacity="0.7"/>')
    # 3: a person under the sky
    x, r = lens[2]
    f.add(f'<clipPath id="fy11h-l3"><circle cx="{n(x)}" cy="{cy}" r="{r}"/></clipPath>')
    f.circle(x, cy, r, ICE, None)
    skin, coat, jeans, hair = "#f1c9a5", "#2f74b5", "#3b4a5c", "#5a3d2b"
    person = (f'<rect x="{x - r}" y="{cy + 50}" width="{2 * r}" height="50" fill="{GOOD_LIGHT}"/>'
              f'<ellipse cx="{n(x)}" cy="{cy + 62}" rx="30" ry="5" fill="#7fae63"/>'
              f'<path d="M{n(x - 14)},{cy + 6} h12 l1,54 h-14 Z" fill="{jeans}"/><path d="M{n(x + 2)},{cy + 6} h12 l1,54 h-14 Z" fill="{jeans}"/>'
              f'<path d="M{n(x - 17)},{cy + 58} h17 v6 h-20 Z" fill="#2b2f36"/><path d="M{n(x + 1)},{cy + 58} h17 v6 h-20 Z" fill="#2b2f36"/>'
              f'<path d="M{n(x - 22)},{cy - 30} q22,-10 44,0 l4,40 q-26,8 -52,0 Z" fill="{coat}"/>'
              f'<path d="M{n(x + 8)},{cy - 33} q10,2 14,3 l4,40 q-8,3 -16,3 Z" fill="#245f96"/>'
              f'<path d="M{n(x - 22)},{cy - 26} q-10,18 -8,38" stroke="{coat}" stroke-width="10" fill="none" stroke-linecap="round"/>'
              f'<path d="M{n(x + 22)},{cy - 26} q10,18 8,38" stroke="#245f96" stroke-width="10" fill="none" stroke-linecap="round"/>'
              f'<circle cx="{n(x - 30)}" cy="{cy + 14}" r="5" fill="{skin}"/><circle cx="{n(x + 30)}" cy="{cy + 14}" r="5" fill="{skin}"/>'
              f'<rect x="{n(x - 5)}" y="{cy - 40}" width="10" height="10" fill="{skin}"/>'
              f'<ellipse cx="{n(x)}" cy="{cy - 54}" rx="15" ry="17" fill="{skin}"/>'
              f'<path d="M{n(x - 15)},{cy - 56} q2,-18 15,-18 q14,0 15,16 q-8,-8 -16,-8 q-8,0 -14,10 Z" fill="{hair}"/>')
    f.add(f'<g clip-path="url(#fy11h-l3)">{person}</g>')
    f.circle(x, cy, r, "none", INK, 3)
    # 4: the Earth
    x, r = lens[3]
    f.add(f'<clipPath id="fy11h-l4"><circle cx="{n(x)}" cy="{cy}" r="{r}"/></clipPath>')
    f.circle(x, cy, r, WATER, None)
    land = (f'<path d="M{n(x - 78)},{cy - 52} C{n(x - 60)},{cy - 92} {n(x - 6)},{cy - 96} {n(x + 14)},{cy - 70} C{n(x + 26)},{cy - 52} {n(x + 4)},{cy - 40} '
            f'{n(x - 10)},{cy - 24} C{n(x - 24)},{cy - 8} {n(x - 46)},{cy - 14} {n(x - 60)},{cy - 24} C{n(x - 74)},{cy - 32} {n(x - 86)},{cy - 38} {n(x - 78)},{cy - 52} Z" fill="#8cbf6a"/>'
            f'<path d="M{n(x + 14)},{cy - 22} C{n(x + 36)},{cy - 50} {n(x + 84)},{cy - 44} {n(x + 98)},{cy - 16} C{n(x + 108)},{cy + 8} {n(x + 82)},{cy + 30} '
            f'{n(x + 56)},{cy + 34} C{n(x + 36)},{cy + 38} {n(x + 22)},{cy + 22} {n(x + 26)},{cy + 6} C{n(x + 28)},{cy - 6} {n(x + 8)},{cy - 8} {n(x + 14)},{cy - 22} Z" fill="#a6c97a"/>'
            f'<path d="M{n(x - 34)},{cy + 22} C{n(x - 12)},{cy + 14} {n(x + 10)},{cy + 30} {n(x + 8)},{cy + 56} C{n(x + 6)},{cy + 78} {n(x - 12)},{cy + 100} '
            f'{n(x - 22)},{cy + 96} C{n(x - 30)},{cy + 80} {n(x - 26)},{cy + 62} {n(x - 36)},{cy + 46} C{n(x - 44)},{cy + 34} {n(x - 44)},{cy + 26} {n(x - 34)},{cy + 22} Z" fill="#8cbf6a"/>'
            f'<path d="M{n(x - r)},{cy + 10} C{n(x - 40)},{cy - 6} {n(x + 40)},{cy + 14} {n(x + r)},{cy - 4}" stroke="#ffffff" stroke-width="9" fill="none" opacity="0.55" stroke-linecap="round"/>'
            f'<circle cx="{n(x + 60)}" cy="{cy + 50}" r="{r * 1.15:.0f}" fill="#0f2a4a" opacity="0.28"/>')
    g = land
    f.add(f'<g clip-path="url(#fy11h-l4)">{g}<ellipse cx="{n(x)}" cy="{cy - r}" rx="70" ry="22" fill="{WHITE}"/><ellipse cx="{n(x)}" cy="{cy + r}" rx="60" ry="18" fill="{WHITE}"/></g>')
    f.circle(x, cy, r, "none", INK, 3)
    # 5: a spiral galaxy
    x, r = lens[4]
    f.add(f'<clipPath id="fy11h-l5"><circle cx="{n(x)}" cy="{cy}" r="{r}"/></clipPath>')
    f.circle(x, cy, r, INK, None)
    dots = []
    for arm in range(3):
        for i in range(60):
            t = i / 60; rad = 22 + 150 * t; th = arm * 2.094 + 3.2 * t * 2.2 + (H.rnd(i + arm * 60, 3) - 0.5) * 0.25 * (1 - t)
            d = 3 + 3 * H.rnd(i + arm * 60, 5)
            dots.append(f'<circle cx="{n(x + rad * math.cos(th))}" cy="{n(cy + rad * math.sin(th))}" r="{d:.1f}" fill="{ICE if i % 3 else WHITE}" fill-opacity="{0.9 - 0.4 * t:.2f}"/>')
    f.add(f'<g clip-path="url(#fy11h-l5)">{"".join(dots)}</g>')
    f.circle(x, cy, 26, HEAT_LIGHT, None); f.circle(x, cy, 13, WHITE, None)
    f.circle(x + 92, cy - 38, 7, HEAT, WHITE, 2)
    f.circle(x, cy, r, "none", INK, 3)
    return f.svg()


def scale_axis():
    f = Fig("fy11-axis", 346, "Kaavakuva, jossa koot on merkitty kymmenpotenssien akselille: vaaka-akselilla on koon d suuruusluokka "
            "kymmenpotensseina, akseli piirretty mittakaavassa. Vasemmalta oikealle protoni 10 potenssiin −15 metriä, vetyatomi −10, "
            "hius −4, ihminen 0, Maa 7, Aurinko 9, Linnunrata 21 ja havaittava maailmankaikkeus 27. Yksi asteikkoväli oikealle tarkoittaa viittä suuruusluokkaa eli satatuhatkertaista kokoa.")
    y0, x0, step = 236, 40, 11.8                      # the axis: exponent n at x0 + (n + 16) step
    X = lambda n: x0 + (n + 16) * step
    f.arrow(24, y0, 584, y0, INK, 2.5, 13)
    for n in range(-15, 28, 5):
        f.line(X(n), y0 - 4, X(n), y0 + (8 if n % 10 == 0 else 5), INK, 2 if n % 10 == 0 else 1.5)
    for n in (-10, 0, 10, 20):
        f.tex(X(n), y0 + 30, rf"10^{{{n}}}" if n else "10^{0}", "middle", MUTED)
    f.tex(584, y0 + 66, r"d\ (\text{m})", "end")
    marks = [(-15, 1, "protoni", "middle", 62), (-10, 3, "vetyatomi", "middle", 120), (-4, 1, "hius", "middle", 184),
             (0, 2, "ihminen", "middle", 232), (7, 1, "Maa", "middle", X(7) - (12 if visible_len(translate(r"\text{Maa}")) > 3 else 0)), (9, 2, "Aurinko", "middle", 352),
             (21, 1, "Linnunrata", "middle", X(21)), (27, 3, "havaittava maailmankaikkeus", "end", 586)]
    rows = {1: 188, 2: 138, 3: 88}
    for n, r, name, anchor, lx in marks:
        yl = rows[r]
        f.line(X(n), y0 - 6, X(n), yl + 18, MUTED, 1.5, "5 4")
        f.tex(lx, yl, rf"\text{{{name}}}", anchor)
        f.circle(X(n), y0, 7, INK, WHITE, 2)
    f.tex(300, 40, r"\text{yksi asteikkoväli oikealle} \Rightarrow \text{koko} \cdot 10^{5}", "middle", COLD)
    return f.svg()


def ladder():
    f = Fig("fy11-ladder", 372, "Kaaviokuva, ei mittakaavassa: kuusi pylvästä, joissa koko kymmenkertaistuu jokaisella askeleella. "
            "Ensimmäinen on 10 potenssiin −15 metriä, protoni, ja viimeinen 10 potenssiin −10 metriä, vetyatomi. "
            "Askelia on viisi, joten vetyatomi on noin 10 potenssiin 5 eli satatuhatta kertaa niin suuri kuin protoni.")
    bw, xs = 48, [24 + 100 * i for i in range(6)]
    hs = [30, 58, 86, 114, 142, 170]
    base = 236
    for i, (x, h) in enumerate(zip(xs, hs)):
        f.rect(x, base - h, bw, h, COLD_LIGHT, COLD, 2.5, rx=3)
        f.tex(x + bw / 2, base - h - 22, rf"10^{{{i - 15}}}\,\text{{m}}", "middle", INK, w=96)
    for i in range(5):
        f.arrow(xs[i] + bw + 6, base - 14, xs[i + 1] - 6, base - 14, MUTED, 2, 9)
        f.tex((xs[i] + bw + xs[i + 1]) / 2, base + 24, r"\cdot 10", "middle", HEAT, w=56)
    f.line(xs[0], base, xs[5] + bw, base, INK, 2)
    f.tex(xs[0], base + 64, r"\text{protoni}", "start")
    f.tex(xs[5] + bw, base + 64, r"\text{vetyatomi}", "end")
    f.tex(300, base + 112, r"5\ \text{askelta} \Rightarrow 10^{5} = 100\,000\ \text{kertaa niin suuri}", "middle")
    f.tex(16, 30, r"\text{ei mittakaavassa}", "start", MUTED)
    return f.svg()


# --- small pictures shared by the structure figures ---
def _ball(f, x, y, r, col, edge):
    f.circle(x, y, r, col, edge, 2)


def _proton(f, x, y, r):
    """A proton or neutron: a ball with three quarks inside."""
    f.circle(x, y, r, HEAT_LIGHT, HEAT, 2.5)
    for k, col in enumerate((HOT, GOOD, COLD)):
        a = math.radians(-90 + 120 * k)
        f.circle(x + 0.48 * r * math.cos(a), y + 0.48 * r * math.sin(a), max(3, 0.22 * r), col, WHITE, 1.5)


def _nucleus(f, x, y, r, N=12, Z=6):
    """A nucleus of 12 nucleons: an inner ring of 4 and an outer ring of 8, protons (red) and neutrons (grey)
    alternating in both rings and offset between them, so the two kinds are evenly mixed. N and Z are kept for the
    call sites; the drawing is always 6 + 6."""
    nr = r * 0.5
    outer = [(x + 1.32 * nr * math.cos(math.radians(22.5 + 45 * k)), y + 1.32 * nr * math.sin(math.radians(22.5 + 45 * k)), k % 2 == 0) for k in range(8)]
    inner = [(x + 0.62 * nr * math.cos(math.radians(45 + 90 * k)), y + 0.62 * nr * math.sin(math.radians(45 + 90 * k)), k % 2 == 1) for k in range(4)]
    for px, py, pr in outer + inner:
        f.circle(round(px, 1), round(py, 1), round(nr * 0.62, 1), HOT if pr else ALUMINIUM, INK, 1.5)


def matter_ladder():
    f = Fig("fy11-matter", 432, "Kaaviokuva, ei mittakaavassa: aineen rakenne portaittain ylhäältä alas. Vesimolekyyli, noin 3 · 10 potenssiin −10 metriä, "
            "koostuu atomeista. Atomi, noin 10 potenssiin −10 metriä, koostuu ytimestä ja elektroneista. Ydin, 10 potenssiin −15 … −14 metriä, "
            "koostuu protoneista ja neutroneista. Protoni ja neutroni, noin 10 potenssiin −15 metriä, koostuvat kolmesta kvarkista. "
            "Kvarkit ja elektroni ovat alkeishiukkasia, pienempiä kuin noin 10 potenssiin −18 metriä. Kuvat ovat suurennoksia edellisen rivin pienestä kohdasta; kvarkki on suurennos protonista tai neutronista, ja elektroni on yhdistetty erillisellä haaralla atomin riviin.")
    xi, r, ys = 66, 30, [76, 154, 232, 310, 388]
    # zoom wedges: from a small spot in the picture above to the next picture
    spots = [(xi - 2, ys[0] - 4, 9), (xi, ys[1], 5), (xi - 6, ys[2] - 6, 7), (xi + 9, ys[3] - 8, 6)]
    for (sx, sy, sr), y2 in zip(spots, ys[1:]):
        f.line(sx - sr, sy, xi - r, y2, MUTED, 1.5, "4 3"); f.line(sx + sr, sy, xi + r, y2, MUTED, 1.5, "4 3")
    for (sx, sy, sr) in spots:
        f.circle(sx, sy, sr, "none", HEAT, 2)
    # 1 water molecule
    y = ys[0]
    for sg in (-1, 1):
        f.circle(xi + sg * 19, y + 13, 12, WHITE, INK, 2)
    f.circle(xi, y - 2, 19, HOT, INK, 2)
    # 2 atom: an electron cloud around a nucleus drawn far too large
    y = ys[1]
    f.circle(xi, y, r, COLD_LIGHT, COLD, 2.5)
    f.add(f'<circle cx="{n(xi)}" cy="{n(y)}" r="20" fill="{COLD}" fill-opacity="0.18"/>')
    f.circle(xi, y, 4, HOT, WHITE, 1.5)
    f.circle(xi + 21, y - 12, 4, COLD, WHITE, 1.5); f.circle(xi - 18, y + 15, 4, COLD, WHITE, 1.5)
    # 3 nucleus
    _nucleus(f, xi, ys[2], 27, 12, 6)
    # 4 proton with three quarks
    _proton(f, xi, ys[3], r)
    # 5 quark and electron: points
    y = ys[4]
    f.circle(xi, y, 6, HOT, WHITE, 1.5)
    # the electron is not part of a nucleon: its own branch from the atom row
    f.add(f'<path d="M{n(xi - 22)} {n(ys[1] + 15)} H20 V{n(y - 6)}" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    f.circle(20, y, 6, COLD, WHITE, 1.5)
    rows = [(r"\text{vesimolekyyli: kolme atomia yhdessä}", r"3\cdot10^{-10}\,\text{m}"),
            (r"\text{atomi: ydin ja elektronit}", r"10^{-10}\,\text{m}"),
            (r"\text{ydin: protonit ja neutronit}", r"10^{-15}\text{–}10^{-14}\,\text{m}"),
            (r"\text{protoni tai neutroni: 3 kvarkkia}", r"10^{-15}\,\text{m}"),
            (r"\text{kvarkki, elektroni: alkeishiukkasia}", r"{<}\,10^{-18}\,\text{m}")]
    for (name, size), y in zip(rows, ys):
        f.tex(116, y - 15, name, "start")
        f.tex(116, y + 17, size, "start", COLD)
    f.tex(584, 20, r"\text{ei mittakaavassa}", "end", MUTED)
    return f.svg()


def atom_stadium():
    f = Fig("fy11-stadium", 330, "Vertauskuva atomista ja sen ytimestä: jos atomi olisi jalkapallostadionin kokoinen, noin 200 metriä, "
            "sen ydin olisi keskellä herneen kokoinen, noin 5 millimetriä. Herne on kuvassa piirretty aivan liian suureksi; "
            "oikeassa suhteessa se olisi alle pikselin kokoinen. Atomin halkaisija on noin 10 potenssiin −10 metriä ja ytimen noin 10 potenssiin −15 metriä.")
    cx, cy = 300, 172
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="122" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="2.5"/>')
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="214" ry="96" fill="{GOOD_LIGHT}" stroke="{GOOD}" stroke-width="2"/>')
    f.rect(cx - 150, cy - 70, 300, 140, "none", WHITE, 2.5)
    f.line(cx, cy - 70, cx, cy + 70, WHITE, 2.5)
    f.add(f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{WHITE}" stroke-width="2.5"/>')
    f.circle(cx, cy, 5, HOT, WHITE, 1.5)
    f.leader(cx + 4, cy - 3, cx + 118, cy - 40)
    f.tex(cx + 124, cy - 48, r"\text{ydin} \approx \text{herne}", "start", INK, bg=True)
    f.tex(cx - 196, cy + 40, r"\text{atomi} \approx \text{stadion}", "start", INK, bg=True)
    f.line(cx - 250, 312, cx + 250, 312, INK, 2); f.line(cx - 250, 304, cx - 250, 320, INK, 2); f.line(cx + 250, 304, cx + 250, 320, INK, 2)
    f.tex(cx, 312, r"\approx 200\,\text{m}", "middle", INK, bg=True)
    f.tex(584, 22, r"\text{herne piirretty liian suureksi}", "end", MUTED)
    return f.svg()


def cosmic_address():
    f = Fig("fy11-address", 400, "Kaaviokuva, ei mittakaavassa: sisäkkäiset laatikot näyttävät Maan osoitteen maailmankaikkeudessa. "
            "Uloimpana havaittava maailmankaikkeus, noin 10 potenssiin 27 metriä, sen sisällä Virgon superjoukko noin 10 potenssiin 24 metriä, "
            "sen sisällä Paikallinen ryhmä noin 10 potenssiin 23 metriä, sen sisällä Linnunrata noin 10 potenssiin 21 metriä, sen sisällä "
            "Aurinkokunnan planeettojen alue noin 10 potenssiin 13 metriä ja sisimpänä Maa ja Kuun rata noin 10 potenssiin 9 metriä.")
    levels = [("havaittava maailmankaikkeus", "10^{27}", WHITE), ("Virgon superjoukko", "10^{24}", GLASS),
              ("Paikallinen ryhmä", "10^{23}", COLD_LIGHT), ("Linnunrata", "10^{21}", ICE),
              ("Aurinkokunnan planeettojen alue", "10^{13}", HEAT_LIGHT), ("Maa ja Kuu", "10^{9}", WHITE)]
    step, dx = 56, 3
    for i, (name, size, col) in enumerate(levels):
        x0, y0 = 12 + i * dx, 12 + i * step
        x1, y1 = 588 - i * dx, 388 - (0 if i == 0 else 0)
        f.rect(x0, y0, x1 - x0, y1 - y0 - i * 6, col, COLD if i < 4 else (HEAT if i == 4 else COLD), 2, rx=10)
        f.tex(x0 + 14, y0 + 26, rf"\text{{{name}}}", "start")
        f.tex(x1 - 14, y0 + 26, size + r"\,\text{m}", "end", MUTED)
    # the Earth and the Moon in the innermost box
    ex, ey = 318, 324
    f.add(f'<ellipse cx="{ex}" cy="{ey}" rx="44" ry="13" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    f.circle(ex, ey, 11, WATER, INK, 2); f.circle(ex + 44, ey, 5, ALUMINIUM, INK, 1.5)
    return f.svg()


def object_types():
    f = Fig("fy11-types", 340, "Kaaviokuva: tähtitieteellisten kohteiden tyyppejä kokoakselilla, jossa yksi asteikkoväli tarkoittaa satakertaista kokoa. "
            "Neutronitähti noin 2 · 10 potenssiin 4 metriä, planeetta Maa 1,3 · 10 potenssiin 7 metriä, tähti Aurinko 1,4 · 10 potenssiin 9 metriä, "
            "musta aukko Sgr A* (tapahtumahorisontin halkaisija) 2,5 · 10 potenssiin 10 metriä, Orionin sumu 2 · 10 potenssiin 17 metriä ja "
            "galaksi Linnunrata 10 potenssiin 21 metriä. Akselin paikat ovat mittakaavassa, kuvakkeiden koot eivät.")
    y0, x0, st = 250, 36, 26.0
    X = lambda e: x0 + (e - 3) * st
    f.arrow(24, y0, 584, y0, INK, 2.5, 13)
    for e in range(4, 24, 2):
        f.line(X(e), y0 - 4, X(e), y0 + (8 if e % 4 == 0 else 5), INK, 2 if e % 4 == 0 else 1.5)
    for e in (4, 8, 12, 16, 20):
        f.tex(X(e), y0 + 28, rf"10^{{{e}}}", "middle", MUTED)
    f.tex(584, y0 + 64, r"d\ (\text{m})", "end")
    iy = 200
    # name labels: (exponent, name, label row y, anchor, label x); a leader runs from under the label down to the icon
    items = [(4.38, "neutronitähti", 50, "start", 14), (7.10, "planeetta", 104, "start", 96), (9.14, "tähti", 152, "end", 222),
             (10.40, "musta aukko", 104, "start", 246), (17.36, "sumu", 50, "middle", None), (20.98, "galaksi", 104, "middle", None)]
    for e, name, ly, anchor, lx in items:
        x = X(e)
        f.line(x, y0 - 6, x, iy + 12, MUTED, 1.5, "4 3")
        f.circle(x, y0, 6, INK, WHITE, 2)
        tip = iy - 18
        if name == "musta aukko": f.line(lx + 4, ly + 16, x + 4, tip, MUTED, 1.5)
        elif ly + 16 < tip - 2: f.line(x, ly + 16, x, tip, MUTED, 1.5)
        f.tex(lx if lx is not None else x, ly, rf"\text{{{name}}}", anchor)
    # icons (not to scale)
    x = X(4.38); f.circle(x, iy, 10, COLD_LIGHT, COLD, 2.5)
    x = X(7.10); f.circle(x, iy, 14, WATER, INK, 2); f.path(f"M{n(x - 7)},{iy - 5} L{n(x + 2)},{iy - 9} L{n(x + 6)},{iy - 2} L{n(x - 2)},{iy + 4} Z", GOOD_LIGHT, GOOD, 1.5)
    x = X(9.14); f.circle(x, iy, 13, HEAT_LIGHT, HEAT, 2.5)
    x = X(10.40); f.circle(x, iy, 15, HEAT_LIGHT, None); f.circle(x, iy, 10, INK, None)
    x = X(17.36); f.add(f'<ellipse cx="{n(x)}" cy="{iy}" rx="22" ry="13" fill="{HOT_LIGHT}" fill-opacity="0.8"/><ellipse cx="{n(x + 6)}" cy="{iy - 3}" rx="13" ry="8" fill="{ICE}" fill-opacity="0.8"/>')
    x = X(20.98); f.add(f'<ellipse cx="{n(x)}" cy="{iy}" rx="24" ry="8" fill="{ICE}" stroke="{COLD}" stroke-width="1.5"/>'); f.circle(x, iy, 4, HEAT_LIGHT, None)
    f.tex(16, 322, r"\text{kuvakkeet eivät ole mittakaavassa}", "start", MUTED)
    return f.svg()


def interactions():
    f = Fig("fy11-forces", 420, "Kaaviokuva, ei mittakaavassa, neljä paneelia. Gravitaatio: Maa kiertää Aurinkoa, ja voima osoittaa Maasta kohti Aurinkoa. "
            "Sähkömagneettinen vuorovaikutus: positiivinen ydin ja negatiivinen elektroni vetävät toisiaan. Vahva vuorovaikutus: protonit ja neutronit "
            "pysyvät ytimessä, ja protonin sisällä on kolme kvarkkia. Heikko vuorovaikutus: beetamiinushajoamisessa neutroni muuttuu protoniksi, ja "
            "syntyy elektroni ja antineutriino.")
    W, H, g = 282, 196, 12
    panels = [(12, 12, "gravitaatio"), (12 + W + g, 12, "sähkömagneettinen"), (12, 12 + H + g, "vahva"), (12 + W + g, 12 + H + g, "heikko")]
    f.line(300, 16, 300, 404, MUTED, 1.25, "5 4"); f.line(16, 210, 584, 210, MUTED, 1.25, "5 4")
    for x, y, name in panels:
        f.tex(x + 4, y + 22, rf"\text{{{name}}}", "start")
    # gravitation: Sun, Earth on its orbit, the force towards the Sun
    x, y = 12, 12
    sx, sy = x + 120, y + 104
    f.add(f'<ellipse cx="{sx}" cy="{sy}" rx="96" ry="44" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    f.circle(sx, sy, 20, HEAT_LIGHT, HEAT, 2.5)
    ex, ey = sx + 96, sy
    f.circle(ex, ey, 10, WATER, INK, 2)
    f.arrow(ex - 9, ey, sx + 32, sy, HOT, 3, 12)
    f.tex(sx + 66, sy + 24, r"\overline{F}", "middle", HOT, w=30)
    f.tex(x + W / 2, y + 176, r"\text{Maa kiertää Aurinkoa}", "middle")
    # electromagnetic: a nucleus (+) and an electron (−) attract
    x, y = 12 + W + g, 12
    nx, ny = x + 92, y + 92
    f.circle(nx, ny, 18, HOT, INK, 2); f.tex(nx - 3, ny + 4, r"+", "middle", WHITE, w=24)
    ex = x + 210
    f.circle(ex, ny, 11, COLD, INK, 2); f.tex(ex - 5, ny + 4, r"-", "middle", WHITE, w=20)
    f.arrow(ex - 10, ny, ex - 52, ny, HOT, 3, 12); f.arrow(nx + 17, ny, nx + 59, ny, HOT, 3, 12)
    f.tex(nx, ny + 38, r"\text{ydin}", "middle"); f.tex(ex, ny + 36, r"\text{elektroni}", "middle")
    f.tex(x + W / 2, y + 176, r"\text{atomi pysyy koossa}", "middle")
    # strong: a nucleus and, magnified, a proton with its quarks
    x, y = 12, 12 + H + g
    _nucleus(f, x + 78, y + 110, 34, 12, 6)
    f.line(x + 92, y + 96, x + 168, y + 66, MUTED, 1.5, "4 3"); f.line(x + 92, y + 104, x + 168, y + 146, MUTED, 1.5, "4 3")
    f.circle(x + 90, y + 100, 6, "none", HEAT, 2)
    _proton(f, x + 210, y + 106, 40)
    f.tex(x + W / 2, y + 174, r"\text{ydin pysyy koossa}", "middle")
    # weak: beta decay n -> p + e- + antineutrino
    x, y = 12 + W + g, 12 + H + g
    f.circle(x + 50, y + 104, 18, ALUMINIUM, INK, 2); f.tex(x + 50, y + 104, r"\text{n}", "middle", INK, w=24)
    f.arrow(x + 74, y + 104, x + 132, y + 104, INK, 2.5, 12)
    f.circle(x + 160, y + 104, 18, HOT, INK, 2); f.tex(x + 160, y + 104, r"\text{p}", "middle", WHITE, w=24)
    f.arrow(x + 176, y + 92, x + 226, y + 62, COLD, 2.5, 11); f.circle(x + 236, y + 56, 9, COLD, INK, 2)
    f.tex(x + 254, y + 56, r"\text{e}^-", "start", INK, w=34)
    f.add(f'<line x1="{n(x + 176)}" y1="{n(y + 116)}" x2="{n(x + 222)}" y2="{n(y + 144)}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="4 3"/>')
    f.tex(x + 240, y + 150, r"\bar{\nu}", "middle", MUTED, w=30)
    f.tex(x + W / 2, y + 178, r"\beta^{-}\text{-hajoaminen}", "middle")
    return f.svg()


def helium_parts():
    """Task figure (fy1-1-L2-08): a schematic helium atom, parts marked A–D without their names; C's magnification shows three parts."""
    f = Fig("fy11-helium", 380, "Kaavakuva heliumatomista, ei mittakaavassa. Keskellä on neljä hiukkasta yhdessä: kaksi plusmerkkistä ja kaksi "
            "merkitöntä. Kauempana on kaksi pientä miinusmerkkistä hiukkasta. Nuoli A osoittaa koko keskellä olevaan ryppääseen, nuoli B yhteen "
            "miinusmerkkiseen hiukkaseen ja nuoli C yhteen ryppään plusmerkkiseen hiukkaseen. C:stä on suurennos, jossa on kolme pienempää osaa; "
            "nuoli D osoittaa yhteen niistä.")
    cx, cy, R = 190, 205, 150
    f.circle(cx, cy, R, GLASS, MUTED, 1.5)
    cr = 25
    plus = [(cx + 22, cy - 22), (cx - 22, cy + 22)]
    for x, y in ((cx - 22, cy - 22), (cx + 22, cy + 22)):
        f.circle(x, y, cr, ALUMINIUM, INK, 2)
    for x, y in plus:
        f.circle(x, y, cr, HOT, INK, 2)
        f.line(x - 9, y, x + 9, y, WHITE, 4); f.line(x, y - 9, x, y + 9, WHITE, 4)
    electrons = [(cx - 95, cy - 88), (cx + 40, cy + 120)]
    for x, y in electrons:
        f.circle(x, y, 14, COLD, INK, 2)
        f.line(x - 7, y, x + 7, y, WHITE, 3.5)
    # magnification of C
    px, py = plus[0]
    mx, my, mr = 470, 205, 100
    f.line(px + 4, py - cr + 1, mx - 12, my - mr + 1, MUTED, 1.5, "5 4")
    f.line(px + 4, py + cr - 1, mx - 12, my + mr - 1, MUTED, 1.5, "5 4")
    f.circle(px, py, cr + 5, "none", HEAT, 2)
    _proton(f, mx, my, mr)
    # A: the whole cluster
    f.add(f'<circle cx="{n(cx)}" cy="{n(cy)}" r="62" fill="none" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>')
    f.arrow(48, cy, cx - 64, cy, INK, 2.5, 13); f.tex(32, cy, r"\text{A}", "middle", size=30)
    # B: one electron
    ex, ey = electrons[1]
    f.arrow(ex - 100, ey + 22, ex - 18, ey + 4, INK, 2.5, 13); f.tex(ex - 118, ey + 25, r"\text{B}", "middle", size=30)
    # C: one plus particle
    f.arrow(cx + 75, 50, px + 7, py - 18, INK, 2.5, 13); f.tex(cx + 86, 34, r"\text{C}", "middle", size=30)
    # D: one part in the magnification
    qx, qy = mx, my - 0.48 * mr
    f.arrow(558, 75, qx + 18, qy - 16, INK, 2.5, 13); f.tex(568, 58, r"\text{D}", "middle", size=30)
    f.tex(584, 360, r"\text{ei mittakaavassa}", "end", MUTED)
    return f.svg()


def scale_marks():
    """A task-only variant of `scale-axis`: a power-of-ten axis from 10^-12 to 10^2 with two named objects and no values;
    the student reads the exponents off the gridlines (scripts/figcat.py variant)."""
    f = Fig("fy11-marks", 250, "Kaavakuva: koon d kymmenpotenssiakseli, jolla on kaksi nimettyä kohdetta. Akseli kulkee arvosta 10 potenssiin −12 metriä "
            "arvoon 10 potenssiin 2 metriä, ja jokaisen kymmenpotenssin kohdalla on pystyviiva. Numerot on merkitty joka toisen viivan kohdalle "
            "(−12, −10, −8, …, 2). Kohteet ovat vetyatomi ja muurahainen, kumpikin viivan kohdalla, ja askelten väli on mittakaavassa.")
    y0, x0, step = 170, 36, 36.0                      # exponent n at x0 + (n + 12) step
    X = lambda e: x0 + (e + 12) * step
    for e in range(-12, 3):
        f.line(X(e), y0, X(e), 64, RULE_LIGHT, 1.5)
    f.arrow(24, y0, 584, y0, INK, 2.5, 13)
    for e in range(-12, 3):
        f.line(X(e), y0, X(e), y0 + 7, INK, 2)
        if e % 2 == 0:
            f.tex(X(e), y0 + 28, rf"10^{{{e}}}" if e else "10^{0}", "middle")
    f.tex(584, y0 + 62, r"d\ (\text{m})", "end")
    for e, name, ly in ((-10, "vetyatomi", 40), (-2, "muurahainen", 40)):
        f.line(X(e), y0 - 6, X(e), ly + 18, MUTED, 1.5, "5 4")
        f.tex(X(e), ly, rf"\text{{{name}}}", "middle")
        f.circle(X(e), y0, 7, COLD, WHITE, 2)
    return f.svg()


def eclipse():
    """Task illustration (fy1-1-L1-09): a total solar eclipse over a lake at dusk; the Moon's disc just covers the Sun's."""
    f = S.scene("fy11-eclipse", "Kuvitus: täydellinen auringonpimennys järven yllä. Kuun musta kiekko peittää Auringon juuri ja juuri kokonaan, "
                "ja kiekon ympärillä näkyy Auringon vaalea kehä. Taivas on hämärä, ja rannalla on havumetsää.")
    f.defs_add('<radialGradient id="fy11e-sky" cx="0.5" cy="0.35" r="0.8"><stop offset="0" stop-color="#3b4f7a"/><stop offset="1" stop-color="#141b30"/></radialGradient>')
    f.defs_add('<radialGradient id="fy11e-corona" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="#ffffff" stop-opacity="0.95"/>'
               '<stop offset="0.7" stop-color="#fff3d0" stop-opacity="0.55"/><stop offset="1" stop-color="#fff3d0" stop-opacity="0"/></radialGradient>')
    f.rect(0, 0, 600, 360, "url(#fy11e-sky)")
    for k in range(40):
        f.add(f'<circle cx="{n(H.rnd(k, 11) * 600)}" cy="{n(H.rnd(k + 70, 11) * 200)}" r="{0.6 + 1.2 * H.rnd(k + 9, 11):.1f}" fill="#ffffff" opacity="0.6"/>')
    sx, sy = 330, 120
    f.circle(sx, sy, 86, "url(#fy11e-corona)")
    for k in range(10):                                       # streamers of the corona
        a = k * 0.628 + 0.2; L = 70 + 40 * H.rnd(k, 2)
        f.add(f'<path d="M{n(sx + 44 * math.cos(a))},{n(sy + 44 * math.sin(a))} L{n(sx + L * math.cos(a))},{n(sy + L * math.sin(a))}" stroke="#ffffff" stroke-width="2" opacity="0.35" stroke-linecap="round"/>')
    f.add(f'<circle cx="{sx + 32}" cy="{sy - 32}" r="3.5" fill="#ff8f6b"/>')     # a red prominence: behind the Moon, only the part past the edge shows
    f.circle(sx, sy, 44, "#0b0f1a")
    f.path("M0,250 L40,226 L60,236 L90,204 L120,232 L150,212 L190,238 L230,220 L260,240 L600,240 L600,262 L0,262 Z", "#1c2a24")
    for x in range(10, 600, 26):                              # spruce silhouettes on the far shore
        h = 26 + 22 * H.rnd(x, 6)
        f.path(f"M{x},{n(246 - h)} L{x + 11},246 H{x - 11} Z", "#16211c")
    f.rect(0, 258, 600, 102, "#26355a")
    f.add(f'<ellipse cx="{sx}" cy="300" rx="34" ry="5" fill="#fff3d0" opacity="0.35"/><ellipse cx="{sx}" cy="318" rx="20" ry="3" fill="#fff3d0" opacity="0.25"/>')
    f.path("M0,360 L0,322 C80,314 160,326 240,336 C300,344 360,350 420,360 Z", "#121a2b")
    return f.svg()


def rain_field():
    """Task illustration (fy1-1-L3-04): a rain shower over a football field; no numbers."""
    f = S.scene("fy11-rain", "Kuvitus: sadekuuro jalkapallokentän yllä. Harmaa pilvi peittää taivaan, ja vinot sadeviivat putoavat "
                "vihreälle kentälle, jolla on valkoiset rajaviivat ja maalit.")
    f.rect(0, 0, 600, 360, "#c9d3dc")
    H.cloud(f, 150, 70, 1.6, "#9aa6b2"); H.cloud(f, 420, 60, 1.9, "#8d99a6"); H.cloud(f, 300, 96, 1.4, "#a4b0bb")
    f.path("M30,330 L130,180 H470 L570,330 Z", "#6fae55")                  # the field in perspective
    for k in range(6):
        t0, t1 = k / 6, (k + 0.5) / 6
        y0, y1 = 180 + 150 * t0, 180 + 150 * t1
        f.path(f"M{n(130 - 100 * t0)},{n(y0)} L{n(470 + 100 * t0)},{n(y0)} L{n(470 + 100 * t1)},{n(y1)} L{n(130 - 100 * t1)},{n(y1)} Z", "#7cba60")
    f.path("M30,330 L130,180 H470 L570,330 Z", stroke="#ffffff", w=2.5)
    f.line(80, 255, 520, 255, "#ffffff", 2.5)
    f.add('<ellipse cx="300" cy="255" rx="58" ry="16" fill="none" stroke="#ffffff" stroke-width="2.5"/>')
    for x0, y0, x1, w_ in ((290, 180, 310, 0), (288, 330, 312, 0)):
        pass
    f.path("M276,182 v-16 h48 v16", stroke="#ffffff", w=3); f.path("M266,330 v-26 h68 v26", stroke="#ffffff", w=3.5)
    for k in range(140):                                     # rain streaks
        x, y = H.rnd(k, 21) * 640 - 20, 80 + H.rnd(k + 200, 21) * 270
        f.add(f'<line x1="{n(x)}" y1="{n(y)}" x2="{n(x - 6)}" y2="{n(y + 18)}" stroke="#4f6f8f" stroke-width="1.5" opacity="0.55" stroke-linecap="round"/>')
    return f.svg()

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, INK, MUTED, WHITE


def magnitude():
    f = _fl.Fig("d1-magnitude", 372, "Kymmenpotenssien väli 10^3–10^4 suurennettuna kymmenpotenssiakselilla, jossa akselin "
            "puoliväli on luvun 3,2 · 10^3 kohdalla (noin 3 · 10^3). Puolivälin vasemmalla puolella olevien lukujen "
            "suuruusluokka on 10^3 ja oikealla puolella olevien 10^4. Esimerkiksi 8,8 · 10^3 on oikealla puolella, "
            "joten sen suuruusluokka on 10^4. Akseli on mittakaavassa: kertoimet 2, 3, …, 9 eivät ole tasavälein.")
    x0, x1, y = 40, 560, 200
    X = lambda m: x0 + (x1 - x0) * math.log10(m)          # m is the coefficient 1…10
    mid = X(math.sqrt(10))
    f.rect(x0, y - 36, mid - x0, 36, COLD_LIGHT); f.rect(mid, y - 36, x1 - mid, 36, HEAT_LIGHT)
    f.line(x0 - 10, y, x1 + 10, y, INK, 3)
    for m in range(1, 11):
        f.line(X(m), y - 8 if 1 < m < 10 else y - 14, X(m), y + 8 if 1 < m < 10 else y + 14, INK, 2 if 1 < m < 10 else 3)
    for m in (2, 3, 4, 5, 7):
        f.tex(X(m), y + 28, str(m), "middle", MUTED, size=24)
    f.tex(x0, y + 46, r"10^{3}", "middle", size=30); f.tex(x1, y + 46, r"10^{4}", "middle", size=30)
    f.line(mid, 96, mid, y + 14, INK, 2.5, "7 5"); f.line(mid, y + 44, mid, y + 68, INK, 2.5, "7 5")
    f.tex(mid, y + 90, r"\text{akselin puoliväli}", "middle")
    f.tex(mid, y + 122, r"3{,}2 \cdot 10^{3} \approx 3 \cdot 10^{3}", "middle")
    f.tex((x0 + mid) / 2, 140, r"\text{lähin: } 10^{3}", "middle", COLD)
    f.tex((mid + x1) / 2 - 20, 140, r"\text{lähin: } 10^{4}", "middle", HEAT)
    px = X(8.8)
    f.circle(px, y, 8, INK, WHITE, 2)
    f.line(px, y - 10, px, 62, MUTED, 1.5)
    f.tex(px + 20, 42, r"8{,}8 \cdot 10^{3}", "end")
    f.arrow(px + 6, y - 16, x1 - 4, y - 16, INK, 3, 14)
    f.tex(x0 + 260, 355, r"8{,}8 \cdot 10^{3} \rightarrow \text{suuruusluokka } 10^{4}", "middle", size=28)
    return f.svg()


FIGURES = {"magnitude": magnitude, "hero": hero, "scale-axis": scale_axis, "ladder": ladder, "eclipse": eclipse, "rain-field": rain_field,
           "matter-ladder": matter_ladder, "atom-stadium": atom_stadium, "cosmic-address": cosmic_address,
           "object-types": object_types, "interactions": interactions, "scale-marks": scale_marks, "helium-parts": helium_parts}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "eclipse": "safe: the situation only, a total solar eclipse; no sizes or distances",
    "rain-field": "safe: the situation only, rain over a football field; no numbers",
    "scale-axis": "reveals: the sizes from proton to universe as powers of ten",
    "ladder": "reveals: a hydrogen atom is about 10^5 times a proton",
    "matter-ladder": "reveals: the sizes of molecule, atom, nucleus and proton",
    "atom-stadium": "reveals: the atom-to-nucleus size ratio",
    "cosmic-address": "reveals: the sizes of the nested structures",
    "object-types": "reveals: the sizes of the objects",
    "interactions": "safe: the four interactions, no values",
    "helium-parts": "safe: a schematic helium atom with parts marked A–D, no part names",
    "scale-marks": "safe: a power-of-ten axis with two named marks, exponents to be read off the gridlines (scale-axis is the lesson figure)",
}
