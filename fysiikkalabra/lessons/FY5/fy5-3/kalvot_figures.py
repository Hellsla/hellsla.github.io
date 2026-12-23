"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures and
force diagrams (scripts/fbd.py): velocity blue, force red, acceleration orange; path and radius ink or muted."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, ICE, ICE_EDGE, IRON, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, GOOD_LIGHT, COLD_LIGHT, n
from fbd import FBD, FORCE, VELOCITY, ACCEL


def pos(cx, cy, R, deg):
    a = math.radians(deg)
    return cx + R * math.cos(a), cy - R * math.sin(a)


def circle_path(f, cx, cy, R, dash="9 8", color=MUTED):
    f.circle(cx, cy, R, "none", color, 2.5) if not dash else f.path(
        f"M{n(cx + R)},{n(cy)} A{R},{R} 0 1 0 {n(cx - R)},{n(cy)} A{R},{R} 0 1 0 {n(cx + R)},{n(cy)} Z", "none", color, 2.5, f'stroke-dasharray="{dash}"')


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def two_radii():
    """The page's figure with the letters A and B under the line instead of on it."""
    spec = importlib.util.spec_from_file_location("fy53_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.two_radii()
    for name in "AB":
        m = re.search(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?=(?:(?!</foreignObject>).)*\\text\{%s\})' % name, svg)
        assert m, name
        x, y, w = float(m[1]), float(m[2]), float(m[3])
        svg = svg[:m.start()] + f'<foreignObject x="{x - 20:g}" y="{y + 20:g}" width="{m[3]}"' + svg[m.end():]
    return svg


def title():
    f = Fig("kal-title", 460, "Kappale ympyräradalla: nopeus tangentin suuntaan, kokonaisvoima ja kiihtyvyys kohti keskipistettä.", size=28)
    cx, cy, R = 250, 250, 165
    circle_path(f, cx, cy, R)
    f.circle(cx, cy, 7, INK)
    px, py = pos(cx, cy, R, 30)
    f.line(cx, cy, px, py, MUTED, 2.5)
    f.tex(cx + 28, cy - 42, "r", "middle")
    f.circle(px, py, 17, INK)
    ux, uy = -math.sin(math.radians(30)), -math.cos(math.radians(30))
    def v():
        f.arrow(px, py, px + 150 * ux, py + 150 * uy, VELOCITY, 8, 26)
        f.tex(px + 150 * ux - 46, py + 150 * uy + 6, r"\overline{v}", "middle", VELOCITY, 46)
    inx, iny = -math.cos(math.radians(30)), math.sin(math.radians(30))
    def F():
        f.arrow(px, py, px + 108 * inx, py + 108 * iny, FORCE, 8, 26)
        f.tex(px + 60 * inx - 24, py + 60 * iny - 34, r"\overline{F}", "middle", FORCE, 46)
    def a():
        # beside the force, drawn as its own arrow a little below it
        ox, oy = px + 30 * 0.5, py + 30 * 0.87
        f.arrow(ox, oy, ox + 108 * inx, oy + 108 * iny, ACCEL, 6, 22)
        f.tex(ox + 108 * inx + 4, oy + 108 * iny + 34, r"\overline{a}", "middle", ACCEL, 46)
    step(f, "v", v); step(f, "F", F); step(f, "a", a)
    return crop(f.svg(), 55, -6, 390, 451)


def _top_puck(f, cx, cy, R, deg, v_len=115):
    circle_path(f, cx, cy, R)
    px, py = pos(cx, cy, R, deg)
    f.line(cx, cy, px, py, INK, 4)
    f.circle(cx, cy, 10, IRON, INK, 2.5)
    f.circle(px, py, 24, INK); f.circle(px, py, 13, "none", WHITE, 2.5)
    a = math.radians(deg); ux, uy = -math.sin(a), -math.cos(a)
    f.arrow(px + 24 * ux, py + 24 * uy, px + (24 + v_len) * ux, py + (24 + v_len) * uy, VELOCITY, 6, 20)
    return px, py, ux, uy


def puck():
    f = Fig("kal-puck", 420, "Tilannekuva ylhäältä: jäällä naruun sidottu kiekko kiertää tappia, ja nopeus on radan tangentin suuntainen.", size=30)
    f.rect(0, 0, 600, 420, ICE, ICE_EDGE, 2, 14)
    px, py, ux, uy = _top_puck(f, 300, 225, 150, 0)
    f.tex(px + 26, py - 130, r"\overline{v}", "start", VELOCITY, 40)
    f.tex(375, 250, r"\text{naru}", "middle")
    return f.svg()


def _fbd(fid, label, sym, texname, m_dir=(-1, 0)):
    f = Fig(fid, 420, label, size=34)
    f.tex(300, 40, r"\text{voimakuvio (ylhäältä)}", "middle", INK, 30)
    d = FBD(f, scale=1.0, body=(330, 230, 120, 120), a_dir=m_dir)
    d.force(sym, (-190, 0), (330, 230), kind="other", tex=texname, lab=(-8, -40))
    d.draw()
    f.circle(330, 230, 6, INK)
    return f.svg()


def puck_fbd():
    return _fbd("kal-puckf", "Voimakuvio: kiekkoon vaikuttaa vaakasuunnassa vain narun jännitysvoima kohti tappia.", "T", r"\overline{T}")


def car():
    f = Fig("kal-car", 420, "Tilannekuva ylhäältä: auto ajaa liikenneympyrää vastapäivään, ja nopeus on tangentin suuntainen.", size=30)
    cx, cy = 300, 225
    f.circle(cx, cy, 190, METAL_EDGE); f.circle(cx, cy, 108, GOOD_LIGHT, WHITE, 6)
    f.circle(cx, cy, 190, "none", INK, 2.5)
    circle_path(f, cx, cy, 149, "14 12", WHITE)
    f.circle(cx, cy, 6, INK)
    f.path(f"M{n(cx)},{n(cy)} L{n(cx + 149)},{n(cy)}", "none", MUTED, 2, 'stroke-dasharray="6 6"')
    # the car at the right-hand point, heading up
    x, y = cx + 149, cy
    f.rect(x - 24, y - 40, 48, 80, "#c92a2a", INK, 2.5, 12)
    f.rect(x - 17, y - 24, 34, 20, COLD_LIGHT, None, 0, 4)
    for dx in (-30, 22):
        for dy in (-32, 16): f.rect(x + dx, y + dy, 8, 18, INK, None, 0, 3)
    f.arrow(x, y - 46, x, y - 160, VELOCITY, 6, 20)
    f.tex(x + 18, y - 130, r"\overline{v}", "start", VELOCITY, 40)
    return f.svg()


def car_fbd():
    return _fbd("kal-carf", "Voimakuvio: auton renkaisiin vaikuttava lepokitka osoittaa kohti liikenneympyrän keskipistettä.", "F_mu", r"\overline{F}_\mu")


def sat():
    f = Fig("kal-sat", 420, "Tilannekuva: satelliitti kiertää Maata ympyrärataa, ja nopeus on radan tangentin suuntainen.", size=30)
    f.rect(0, 0, 600, 420, "#101a2b", None, 0, 14)
    for k in range(40):
        f.circle((k * 137) % 590 + 5, (k * 83) % 410 + 5, 1.4, WHITE)
    cx, cy, R = 260, 230, 160
    f.circle(cx, cy, 68, "#2f6fbf", COLD_LIGHT, 3)
    f.path(f"M{cx - 40},{cy - 30} q30,-20 52,-2 q22,14 0,28 q-30,8 -20,34 q-28,6 -34,-22 q-14,-18 2,-38 Z", "#3d7a46")
    circle_path(f, cx, cy, R, "9 8", "#b8c4d6")
    x, y = pos(cx, cy, R, 0)
    f.rect(x - 14, y - 14, 28, 28, ALUMINIUM, INK, 2, 4)
    for dx in (-52, 20): f.rect(x + dx, y - 9, 32, 18, "#4a7fc9", WHITE, 1.5, 2)
    f.arrow(x, y - 22, x, y - 140, "#6fb3f2", 6, 20)
    f.tex(x + 18, y - 110, r"\overline{v}", "start", "#6fb3f2", 40)
    f.tex(cx, cy + 100, r"\text{Maa}", "middle", WHITE, 30)
    return f.svg()


def sat_fbd():
    return _fbd("kal-satf", "Voimakuvio: satelliittiin vaikuttaa vain Maan vetovoima kohti Maan keskipistettä.", "G", r"\overline{G}")


def _drum(f, cx, cy, R):
    f.circle(cx, cy, R + 22, ALUMINIUM, INK, 3)
    f.circle(cx, cy, R, "#eef0f2", METAL_EDGE, 3)
    for k in range(24):
        x, y = pos(cx, cy, R - 14, 15 * k); f.circle(x, y, 4.5, METAL_EDGE)
    for k in range(12):
        x, y = pos(cx, cy, R - 46, 30 * k + 15); f.circle(x, y, 4.5, METAL_EDGE)
    f.circle(cx, cy, 8, INK)
    # the sock pressed against the wall at the right
    sx, sy = pos(cx, cy, R - 18, 0)
    f.path(f"M{n(sx - 10)},{n(sy - 40)} h22 v46 q0,20 -26,22 q-20,0 -18,-18 q2,-10 22,-10 Z", "#c0563a", INK, 2.5)
    f.rect(sx - 8.5, sy - 38, 19, 9, "#e08a6c", "#e08a6c", 0, 2)
    f.circle(cx, cy, R - 6, "none", "#dde1e6", 9)
    return sx, sy


def drum():
    f = Fig("kal-drum", 420, "Pesukoneen rumpu edestä: halkaisija 46 senttimetriä ja sukka rummun seinää vasten.", size=30)
    cx, cy, R = 300, 200, 150
    sx, sy = _drum(f, cx, cy, R)
    y = cy + R + 45
    f.line(cx - R, y, cx + R, y, INK, 2.5)
    for x in (cx - R, cx + R): f.line(x, y - 12, x, y + 12, INK, 2.5)
    f.tex(cx, y + 30, r"d = 46\,\text{cm}", "middle", INK, 30, 260)
    return crop(f.svg(), 104, 20, 392, 440)


def drum_v():
    f = Fig("kal-drumv", 420, "Pesukoneen rumpu edestä: säde r ja sukan nopeus tangentin suuntaan.", size=34)
    cx, cy, R = 270, 225, 150
    sx, sy = _drum(f, cx, cy, R)
    f.line(cx, cy, sx, sy, INK, 2.5)
    f.tex(cx + 66, cy - 30, "r", "middle", INK, 40)
    f.arrow(sx, sy, sx, sy - 170, VELOCITY, 7, 22)
    f.circle(sx, sy, 6, INK)
    f.tex(sx + 18, sy - 146, r"\overline{v}", "start", VELOCITY, 46)
    return crop(f.svg(), 92, 40, 376, 362)


def wheel():
    f = Fig("kal-wheel", 460, "Maailmanpyörä, halkaisija 30 metriä, gondolin nopeus radan tangentin suuntaan.", size=30)
    cx, cy, R = 280, 225, 160
    f.path(f"M{cx - 110},430 L{cx},{cy} L{cx + 110},430", "none", IRON, 10)
    f.line(cx - 160, 430, cx + 160, 430, INK, 4)
    f.circle(cx, cy, R, "none", IRON, 6); f.circle(cx, cy, R - 24, "none", METAL_EDGE, 2)
    for k in range(10):
        x, y = pos(cx, cy, R, 36 * k)
        f.line(cx, cy, x, y, METAL_EDGE, 2.5)
        f.rect(x - 14, y, 28, 22, "#c0563a" if k % 2 else "#d8a843", INK, 2, 6)
    f.circle(cx, cy, 11, INK)
    x, y = pos(cx, cy, R, 0)
    f.arrow(x, y - 12, x, y - 130, VELOCITY, 6, 20)
    f.tex(x + 16, y - 100, r"\overline{v}", "start", VELOCITY, 40)
    f.line(cx - R, 20, cx + R, 20, INK, 2.5)
    for xx in (cx - R, cx + R): f.line(xx, 10, xx, 30, INK, 2.5)
    f.tex(cx, -14, r"d = 30\,\text{m}", "middle", INK, 30, 220)
    return crop(f.svg(), 100, -44, 396, 482)


FIGURES = {"two-radii": two_radii, "title": title, "puck": puck, "puck-fbd": puck_fbd, "car": car, "car-fbd": car_fbd, "sat": sat, "sat-fbd": sat_fbd,
           "drum": drum, "drum-v": drum_v, "wheel": wheel}
