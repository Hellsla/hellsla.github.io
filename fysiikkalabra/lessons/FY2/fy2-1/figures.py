"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy2-1` writes them into lesson.md.
Colours: the energy forms keep the colours of the simulation (potential green, kinetic orange, thermal red, hatched);
materials and arrows follow NOTES.md §3."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, GLASS, HEAT_LIGHT, HEAT, HOT, HOT_LIGHT, COLD, ALUMINIUM, METAL_EDGE,
                    IRON, COPPER, SAND, SAND_DARK, GRAIN, GOOD, n, fi)
from figlib import PAPER
import herolib as H
from figlib import COLD_LIGHT, ICE, RULE_LIGHT
from herolib import grad

POT, KIN, THM = GOOD, HEAT, HOT          # potential, kinetic and thermal energy: the same colours as in the simulation


def hero():
    """The chapter's opening illustration: a ball bouncing ever lower across a gym floor until it lies still."""
    f = H.hero("fy21-hero", "Kuvitus: liikuntasalin puulattialla pomppiva pallo vasemmalta oikealle. Katkoviivoin piirretyt kaaret madaltuvat "
               "pomppu pomppulta, ja lopussa pallo on levossa lattialla. Jokaisessa osumakohdassa pieni lämpöväre.")
    f.rect(0, 0, 1200, 440, grad(f, "fy21h-wall", WHITE, PAPER))
    for k in range(3): f.rect(0, 40 + k * 4, 1200, 2, RULE_LIGHT)
    for x0 in (60, 900):                                                     # wall bars
        for k in range(2): f.rect(x0 + k * 220, 60, 16, 380, SAND, INK, 2, 3)
        for k in range(12): f.rect(x0 + 16, 80 + k * 30, 204, 9, SAND_DARK, INK, 1.5, 4)
    f.rect(420, 70, 360, 170, grad(f, "fy21h-win", ICE, COLD_LIGHT), INK, 3, 4)
    for x in (540, 660): f.line(x, 70, x, 240, INK, 3)
    # wooden floor with boards in perspective and a court line
    f.rect(0, 440, 1200, 160, grad(f, "fy21h-floor", SAND_DARK, SAND, y1=440, y2=600))
    for k in range(-6, 19): f.line(k * 80, 600, 600 + (k * 80 - 600) * 0.55, 440, GRAIN, 1.5)
    f.path("M0,520 Q600,500 1200,520", stroke=HOT, w=5)
    f.line(0, 440, 1200, 440, INK, 3)
    r, y0 = 32, 420
    hs = [370, 240, 150, 90, 50, 24]; xa = 100
    d = f"M{xa},{y0 - hs[0]} Q{xa + 60},{y0 - hs[0]} {xa + 140},{y0}"; xa += 140; tops = [(100, y0 - hs[0])]
    widths = [270, 210, 160, 120, 84]
    for h, w in zip(hs[1:], widths):
        xb = xa + w; d += f" Q{n((xa + xb) / 2)},{n(y0 - 2 * h)} {n(xb)},{y0}"
        H.shimmer(f, [xa - 14, xa + 14], 436, 44); tops.append(((xa + xb) / 2, y0 - h)); xa = xb
    H.shimmer(f, [xa - 14, xa + 14], 436, 30)
    f.path(d, stroke=MUTED, w=3, extra='stroke-dasharray="10 10"')
    f.defs_add(f'<radialGradient id="fy21h-ball" cx="0.35" cy="0.3" r="0.75"><stop offset="0" stop-color="{HOT_LIGHT}"/><stop offset="1" stop-color="{HOT}"/></radialGradient>')
    def ball(x, y, op):
        f.add(f'<g opacity="{op}"><circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill="url(#fy21h-ball)" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M{n(x - r)},{n(y)} Q{n(x)},{n(y + 14)} {n(x + r)},{n(y)} M{n(x)},{n(y - r)} Q{n(x - 14)},{n(y)} {n(x)},{n(y + r)}" fill="none" stroke="{INK}" stroke-width="2"/></g>')
    for x, y in tops: ball(x, y, 0.3)
    xr = xa + 70
    f.add(f'<ellipse cx="{n(xr)}" cy="{y0 + 30}" rx="34" ry="7" fill="{GRAIN}" fill-opacity="0.5"/>')
    ball(xr, y0 + 2, 1)
    return f.svg()


def _ball(f, gid, cx, cy, r, light=ALUMINIUM, dark=IRON):
    f.defs_add(f'<radialGradient id="{gid}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{dark}"/></radialGradient>')
    f.circle(cx, cy, r, f"url(#{gid})", INK, 2.5)
    f.circle(cx - r * 0.35, cy - r * 0.38, max(2, r * 0.18), WHITE, None)


def _name(f, cx, y, first, second="energia", anchor="middle"):
    """A two-line name: the first part of the compound word, then 'energia'."""
    f.tex(cx, y, rf"\text{{{first}}}", anchor)
    f.tex(cx, y + 30, rf"\text{{{second}}}", anchor)


def _battery(f, cx, cy):
    f.rect(cx - 21, cy - 28, 42, 74, COPPER, INK, 2.5, rx=5)
    f.rect(cx - 21, cy - 28, 42, 22, ALUMINIUM, INK, 2.5, rx=5)
    f.rect(cx - 9, cy - 38, 18, 10, ALUMINIUM, INK, 2.5, rx=2)
    f.line(cx - 8, cy + 14, cx + 8, cy + 14, WHITE, 3); f.line(cx, cy + 6, cx, cy + 22, WHITE, 3)


# ---------------------------------------------------------------- the seven energy forms
def forms():
    f = Fig("fy21-forms", 396, "Kaavakuva: energialajit esimerkein. Mekaaninen energia on potentiaalienergiaa (korokkeen päällä oleva pallo) "
            "ja liike-energiaa (vierivä pallo). Lisäksi kuvassa ovat lämpöenergia (kuuma kahvikuppi), kemiallinen energia (paristo), "
            "säteilyenergia (Aurinko), sähköenergia (salama) ja ydinenergia (atomiydin). Kuva on kaavamainen, ei mittakaavassa.")
    f.line(30, 44, 270, 44, INK, 2); f.line(30, 44, 30, 54, INK, 2); f.line(270, 44, 270, 54, INK, 2)
    f.tex(150, 20, r"\text{mekaaninen energia}", "middle")
    r1, r2 = 96, 270
    xs1 = [75, 225, 375, 525]; xs2 = [150, 300, 450]
    # 1 potential energy: a ball on the edge of a cliff, the height above the ground level
    cx = xs1[0]
    f.rect(cx - 42, r1 - 14, 40, 54, ALUMINIUM, INK, 2.5)
    f.line(cx - 42, r1 + 10, cx - 2, r1 + 10, METAL_EDGE, 1.5); f.line(cx - 42, r1 + 26, cx - 2, r1 + 26, METAL_EDGE, 1.5)
    f.rect(cx - 52, r1 + 40, 104, 8, SAND, INK, 2)
    _ball(f, "fy21-pot", cx - 22, r1 - 26, 11)
    f.line(cx + 16, r1 - 26, cx + 16, r1 + 40, MUTED, 1.5, "6 5")
    f.arrow(cx + 16, r1 - 8, cx + 16, r1 + 38, MUTED, 2, 10)
    f.tex(cx + 24, r1 - 14, r"h", "start")
    # 2 kinetic energy: a rolling ball with speed lines and a velocity arrow
    cx = xs1[1]
    f.rect(cx - 52, r1 + 40, 104, 8, SAND, INK, 2)
    _ball(f, "fy21-kin", cx + 2, r1 + 24, 16)
    for i in range(3): f.line(cx - 48, r1 + 12 + i * 12, cx - 26 - (i % 2) * 4, r1 + 12 + i * 12, MUTED, 2)
    f.arrow(cx + 4, r1 - 12, cx + 50, r1 - 12, HEAT, 4, 14)
    f.tex(cx + 28, r1 - 34, r"v", "middle")
    # 3 thermal energy: a hot mug with steam
    cx = xs1[2]
    f.path(f"M{n(cx - 26)},{n(r1 - 8)} L{n(cx - 22)},{n(r1 + 38)} Q{n(cx - 22)},{n(r1 + 46)} {n(cx - 14)},{n(r1 + 46)} L{n(cx + 14)},{n(r1 + 46)} Q{n(cx + 22)},{n(r1 + 46)} {n(cx + 22)},{n(r1 + 38)} L{n(cx + 26)},{n(r1 - 8)} Z", GLASS, INK, 2.5)
    f.path(f"M{n(cx - 24.5)},{n(r1 + 4)} L{n(cx - 21)},{n(r1 + 38)} Q{n(cx - 21)},{n(r1 + 44)} {n(cx - 14)},{n(r1 + 44)} L{n(cx + 14)},{n(r1 + 44)} Q{n(cx + 21)},{n(r1 + 44)} {n(cx + 21)},{n(r1 + 38)} L{n(cx + 24.5)},{n(r1 + 4)} Z", HOT_LIGHT, None, 0)
    f.path(f"M{n(cx + 25)},{n(r1 + 4)} Q{n(cx + 46)},{n(r1 + 4)} {n(cx + 46)},{n(r1 + 20)} Q{n(cx + 46)},{n(r1 + 34)} {n(cx + 22)},{n(r1 + 34)}", "none", INK, 2.5)
    for dx in (-12, 0, 12):
        f.path(f"M{n(cx + dx)},{n(r1 - 16)} q-7,-9 0,-18 q7,-9 0,-18", "none", HOT, 2.5)
    # 4 chemical energy: a battery
    _battery(f, xs1[3], r1 + 2)
    # 5 radiant energy: the Sun with rays
    cx = xs2[0]
    for i in range(12):
        a = math.radians(i * 30)
        f.line(cx + math.cos(a) * 29, r2 + math.sin(a) * 29, cx + math.cos(a) * 43, r2 + math.sin(a) * 43, HEAT, 3, cap="round")
    f.circle(cx, r2, 21, HEAT_LIGHT, HEAT, 2.5)
    # 6 electrical energy: a lightning bolt between two wires
    cx = xs2[1]
    f.line(cx - 54, r2 + 40, cx - 20, r2 + 40, INK, 2.5); f.line(cx + 22, r2 - 40, cx + 54, r2 - 40, INK, 2.5)
    f.path(f"M{n(cx + 8)},{n(r2 - 42)} L{n(cx - 20)},{n(r2 + 4)} L{n(cx - 3)},{n(r2 + 4)} L{n(cx - 10)},{n(r2 + 42)} L{n(cx + 22)},{n(r2 - 8)} L{n(cx + 5)},{n(r2 - 8)} Z", HEAT_LIGHT, INK, 2.5)
    # 7 nuclear energy: a nucleus of protons and neutrons, three arrows out
    cx = xs2[2]
    pts = [(0, 0)] + [(18 * math.cos(math.radians(60 * i + 30)), 18 * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    for i, (dx, dy) in enumerate(pts):
        f.circle(cx + dx, r2 + dy, 10, COPPER if i % 2 == 0 else ALUMINIUM, INK, 2)
    for a in (-90, 30, 150):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        f.arrow(cx + ca * 40, r2 + sa * 40, cx + ca * 58, r2 + sa * 58, HEAT, 3, 10)
    for cx, first in zip(xs1, ["potentiaali-", "liike-", "lämpö-", "kemiallinen"]): _name(f, cx, r1 + 74, first)
    for cx, first in zip(xs2, ["säteily-", "sähkö-", "ydin-"]): _name(f, cx, r2 + 72, first)
    return f.svg()


# ---------------------------------------------------------------- energy changes form: a torch
def chain():
    f = Fig("fy21-chain", 250, "Kaavakuva: energian muuttuminen taskulampussa. Paristossa on kemiallista energiaa. Se muuttuu sähköenergiaksi, "
            "ja lamppu muuttaa sähköenergian valoksi ja lämpöenergiaksi. Suurin osa muuttuu lämpöenergiaksi, joten lämpönuoli on leveämpi. "
            "Kuva on kaavamainen: valon ja lämpöenergian nuolet ovat yhteensä yhtä leveät kuin sähköenergian nuoli, mutta valon osuus ei ole mittakaavassa.")
    cy = 118
    _name(f, 80, 26, "kemiallinen")
    _battery(f, 80, cy)
    f.tex(80, cy + 80, r"\text{paristo}", "middle")
    f.block_arrow(148, cy, 262, cy, HEAT_LIGHT, shaft=32, head=52, headlen=28)
    _name(f, 205, 26, "sähkö-")
    # a bulb: glass globe, filament, metal base
    bx = 322
    f.rect(bx - 15, cy + 28, 30, 26, ALUMINIUM, INK, 2.5, rx=3)
    f.line(bx - 15, cy + 38, bx + 15, cy + 38, METAL_EDGE, 1.5); f.line(bx - 15, cy + 46, bx + 15, cy + 46, METAL_EDGE, 1.5)
    f.circle(bx, cy - 6, 36, GLASS, INK, 2.5)
    f.path(f"M{n(bx - 12)},{n(cy + 28)} L{n(bx - 12)},{n(cy + 6)} L{n(bx - 6)},{n(cy - 6)} L{n(bx)},{n(cy + 6)} L{n(bx + 6)},{n(cy - 6)} L{n(bx + 12)},{n(cy + 6)} L{n(bx + 12)},{n(cy + 28)}", "none", HOT, 2.5)
    f.tex(bx, cy + 80, r"\text{lamppu}", "middle")
    f.block_arrow(366, cy - 22, 430, cy - 52, HEAT_LIGHT, shaft=8, head=26, headlen=22)
    f.block_arrow(366, cy + 22, 430, cy + 52, HEAT_LIGHT, shaft=24, head=40, headlen=26)
    f.tex(444, cy - 41, r"\text{valo}", "start")
    f.tex(444, cy + 36, r"\text{lämpö-}", "start"); f.tex(444, cy + 66, r"\text{energia}", "start")
    return f.svg()


# ---------------------------------------------------------------- conservation: the same total at the start, on the way and at the end
def _skater(f, x, y, ang, s=0.66):
    """A small skateboarder standing on the track at (x, y); ang in degrees follows the slope of the track."""
    body = (f'<g transform="translate({n(x)},{n(y)}) rotate({ang:.1f}) scale({s})" stroke-linecap="round" stroke-linejoin="round">'
            f'<rect x="-17" y="-9" width="34" height="4.2" rx="2.1" fill="{SAND}" stroke="{GRAIN}" stroke-width="1.5"/>'
            f'<circle cx="-10" cy="-3.4" r="3.4" fill="{INK}"/><circle cx="10" cy="-3.4" r="3.4" fill="{INK}"/>'
            f'<path d="M-8,-9.5 L-4,-19 L1,-28 M9,-9.5 L7,-19 L1,-28" fill="none" stroke="{IRON}" stroke-width="4.4"/>'
            f'<path d="M1,-28 L4,-44" fill="none" stroke="{COLD}" stroke-width="7"/>'
            f'<path d="M4,-41 L-6,-34 M4,-41 L14,-36" fill="none" stroke="{SAND_DARK}" stroke-width="3.2"/>'
            f'<circle cx="6" cy="-51" r="6.4" fill="{SAND_DARK}"/>'
            f'<path d="M-0.4,-52 A6.4,6.4 0 0 1 12.4,-52 Z" fill="{INK}"/></g>')
    f.add(body)


def conservation():
    f = Fig("fy21-conserve", 380, "Kaavakuva: skeittari half-pipessä kolmella hetkellä ja kunkin hetken energiat pylväinä. Alussa skeittari on reunalla levossa, "
            "ja koko energia 800 J on potentiaalienergiaa. Välillä potentiaalienergiaa on 300 J, liike-energiaa 450 J ja lämpöenergiaa 50 J. "
            "Pohjalla potentiaalienergiaa ei ole, liike-energiaa on 700 J ja lämpöenergiaa 100 J. Pylväiden korkeus on mittakaavassa, ja jokaisen "
            "pylvään kokonaiskorkeus vastaa 800 joulea eli kaikilla hetkillä energiaa on yhtä paljon.")
    f.defs_add(f'<pattern id="fy21-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<rect width="8" height="8" fill="{THM}"/><line x1="0" y1="0" x2="0" y2="8" stroke="#f2a69c" stroke-width="3"/></pattern>')
    cols = [100, 300, 500]
    W, HH, top = 80, 54, 38                        # half width of the half-pipe, its depth, y of the rims (figure units)
    bottom = top + HH
    for cx in cols:                                # the half-pipe: a parabola (a quadratic Bezier), a concrete wall under it
        f.path(f"M{cx - W - 10},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 10},{top} L{cx + W + 10},{bottom + 14} L{cx - W - 10},{bottom + 14} Z", ALUMINIUM, None, 0)
        f.path(f"M{cx - W - 10},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 10},{top}", "none", INK, 3)
    base, per = 292, 0.16                          # bar baseline and pixels per joule
    data = [(800, 0, 0, -1.0), (300, 450, 50, -math.sqrt(300 / 800)), (0, 700, 100, 0.0)]
    for cx, (ep, ek, eth, u) in zip(cols, data):
        _skater(f, cx + W * u, bottom - HH * u * u - 1, math.degrees(math.atan(2 * HH * u / W)) * -1 if u else 0)
        x0 = cx - 55; y = base
        for val, fill in ((eth, "url(#fy21-hatch)"), (ek, KIN), (ep, POT)):
            if val <= 0: continue
            h = val * per
            f.rect(x0, y - h, 44, h, fill, INK, 2); y -= h
        # values beside the segments
        y = base
        for val in (eth, ek, ep):
            if val <= 0: continue
            h = val * per
            f.tex(x0 + 54, min(y - h / 2, base - 15), rf"{fi(val)}\,\text{{J}}", "start"); y -= h
    for cx, cap in zip(cols, ["alussa", "välillä", "lopussa"]):
        f.tex(cx, base + 26, rf"\text{{{cap}}}", "middle")
    ytot = base - 800 * per
    f.line(24, ytot, 576, ytot, INK, 2, "8 6")
    f.tex(300, ytot - 20, r"\text{kokonaisenergia } E = 800\,\text{J}", "middle")
    f.line(30, base, 570, base, INK, 2.5)
    # legend
    ly = base + 66
    for lx, col, sym in ((120, POT, r"E_\text{p}"), (270, KIN, r"E_\text{k}"), (420, "url(#fy21-hatch)", r"E_\text{lämpö}")):
        f.rect(lx, ly - 10, 20, 20, col, INK, 2)
        f.tex(lx + 30, ly, sym, "start")
    return f.svg()


# ---------------------------------------------------------------- a task figure: the energies to read off, the thermal energy left out
FRICTION = [("A", 700, 0), ("B", 300, 300), ("C", 0, 500)]     # (point, E_p, E_k) in joules, on the 100 J gridlines


def friction_bars():
    f = Fig("fy21-friction", 470, "Kaavakuva ja pylväskaavio: skeittari lähtee levosta half-pipen reunalta kohdasta A, ohittaa kohdan B "
            "rinteessä ja tulee pohjalle kohtaan C. Half-pipessä on kitkaa. Pylväät näyttävät kussakin kohdassa potentiaalienergian ja "
            "liike-energian jouleina; energia-akselin ruudukon väli on 100 J. Kohdassa A potentiaalienergia on 700 J ja liike-energia 0 J, "
            "kohdassa B potentiaalienergia 300 J ja liike-energia 300 J, kohdassa C potentiaalienergia 0 J ja liike-energia 500 J. "
            "Lämpöenergiaa kuvassa ei ole.")
    # the half-pipe: A on the left rim, B on the slope, C at the bottom
    W, top, HH, cx = 150, 46, 74, 300
    bottom = top + HH
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top} L{cx + W + 30},{bottom + 16} "
           f"L{cx - W - 30},{bottom + 16} Z", ALUMINIUM, None, 0)
    f.path(f"M{cx - W - 30},{top} L{cx - W},{top} Q{cx},{2 * bottom - top} {cx + W},{top} L{cx + W + 30},{top}", "none", INK, 3)
    _skater(f, cx - W - 14, top - 1, 0)
    for lab, u in (("A", -1.0), ("B", -math.sqrt(300 / 700)), ("C", 0.0)):
        x, y = cx + W * u, bottom - HH * u * u
        f.circle(x, y, 6.5, INK, WHITE, 2)
        f.tex(x + (14 if lab != "A" else 6), y + 24, rf"\text{{{lab}}}", "start", w=30)
    # the energies at A, B and C
    ax = Axes(f, (120, 420), (470, 190), x=(0, 3), y=(0, 800), xticks=[], yticks=[100, 200, 300, 400, 500, 600, 700, 800],
              xlabel=None, ylabel=r"E\ (\text{J})")
    bw = 40
    for i, (lab, ep, ek) in enumerate(FRICTION):
        xc = ax.X(i + 0.5)
        for x0, val, col in ((xc - bw - 2, ep, POT), (xc + 2, ek, KIN)):
            if val > 0: f.rect(x0, ax.Y(val), bw, ax.Y(0) - ax.Y(val), col, INK, 2)
        f.tex(xc, ax.Y(0) + 26, rf"\text{{{lab}}}", "middle", w=30)
    for lx, col, sym in ((500, POT, r"E_\text{p}"), (500, KIN, r"E_\text{k}")):
        ly = 236 if sym.endswith("{p}") else 280
        f.rect(lx, ly - 10, 20, 20, col, INK, 2)
        f.tex(lx + 28, ly, sym, "start", w=60)
    return f.svg()


# Kuvavaihtoehdot (work queue 61.6): the four answers of Ennuste 1 as energy bars at the bottom of the half-pipe. Same axes and the same dashed
# line of the starting energy in every option; only the height of the kinetic-energy bar differs (the potential energy is zero at the bottom by the task's own zero level).
def _bottom_option(fid, label, ek):
    f = Fig(fid, 330, label)
    ax = Axes(f, (130, 270), (430, 30), x=(0, 2), y=(0, 1200), xticks=[], yticks=[400, 800, 1200], xlabel=None, ylabel=r"E\ (\text{J})")
    bw = 76
    for xc, val, col in ((ax.X(0.5), 0, POT), (ax.X(1.5), ek, KIN)):
        if val > 0: f.rect(xc - bw / 2, ax.Y(val), bw, ax.Y(0) - ax.Y(val), col, INK, 2)
        else: f.line(xc - bw / 2, ax.Y(0) - 2, xc + bw / 2, ax.Y(0) - 2, INK, 4)       # a zero bar: a thick line on the axis, so "nothing" is drawn, not left out
    f.line(ax.x0, ax.Y(981), ax.x1 + 8, ax.Y(981), HOT, 2.5, "9 7")
    f.tex(ax.x1 + 14, ax.Y(981) - 4, r"981\,\text{J}", "start", HOT, w=110)
    f.tex(ax.X(0.5), ax.Y(0) + 28, r"E_\text{p}", "middle", w=40)
    f.tex(ax.X(1.5), ax.Y(0) + 28, r"E_\text{k}", "middle", w=40)
    return f.svg()


_BOTTOM = "Pylväskaavio mittakaavassa: energia-akseli 0–1200 J, ja katkoviiva kohdassa 981 J on lähtöenergia. Vasemmassa pylväässä on potentiaalienergia, oikeassa liike-energia pohjalla. Potentiaalienergia on nolla. "


def opt_ek_all():
    return _bottom_option("fy21-opt-all", _BOTTOM + "Liike-energian pylvään yläreuna on katkoviivan kohdalla, 981 J.", 981)


def opt_ek_zero():
    return _bottom_option("fy21-opt-zero", _BOTTOM + "Myös liike-energia on nolla: pylvästä ei ole.", 0)


def opt_ek_more():
    return _bottom_option("fy21-opt-more", _BOTTOM + "Liike-energian pylväs ulottuu katkoviivan yläpuolelle, noin 1150 J:iin.", 1150)


def opt_ek_less():
    return _bottom_option("fy21-opt-less", _BOTTOM + "Liike-energian pylväs jää katkoviivan alapuolelle, noin 650 J:iin.", 650)


FIGURES = {"hero": hero, "energialajit": forms, "energian-muuttuminen": chain, "sailyminen": conservation, "kitka-pylvaat": friction_bars,
           "opt-ek-all": opt_ek_all, "opt-ek-zero": opt_ek_zero, "opt-ek-more": opt_ek_more, "opt-ek-less": opt_ek_less}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "sailyminen": "reveals: every energy value at the three moments, the thermal energy included, and the total 800 J",
    "kitka-pylvaat": "safe: E_p and E_k at A, B and C on 100 J gridlines; no thermal energy, no total, no value labels (other data than sailyminen)",
    "opt-ek-all": "safe: one option of Ennuste 1 (kinetic energy bar at the dashed 981 J line, potential zero), no verdict",
    "opt-ek-zero": "safe: one option of Ennuste 1 (both energies zero), no verdict",
    "opt-ek-more": "safe: one option of Ennuste 1 (kinetic energy bar above the 981 J line), no verdict",
    "opt-ek-less": "safe: one option of Ennuste 1 (kinetic energy bar below the 981 J line), no verdict",
}
