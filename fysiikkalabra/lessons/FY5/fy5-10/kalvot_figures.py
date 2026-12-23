"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"), fy5-10. Colours as on the page's
figures: the wave's propagation (a velocity) is blue, the rope brown, a point's displacement ink."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, RULE, SAND_DARK, SAND_LIGHT, GRAIN, COLD, n

ROPE = GRAIN


def wave(f, x0, x1, y0, A, lam, x_start, front=None, step=2, w=6, color=ROPE, dash=""):
    """y = y0 - A sin(2 pi (x - x_start)/lam); the rope is at rest past `front`."""
    pts, x = [], x0
    while x <= x1 + 1e-9:
        y = y0 - (A * math.sin(2 * math.pi * (x - x_start) / lam) if front is None or x <= front else 0)
        pts.append(f"{n(x)},{n(y)}"); x += step
    f.path("M" + " L".join(pts), "none", color, w, 'stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ""))


def hand(f, x, y):
    f.rect(x - 26, y - 14, 26, 28, SAND_DARK, INK, 2.5, 5)


def dim(f, x1, x2, y, label, size=34, below=True, width=240):
    f.line(x1, y, x2, y, INK, 2.5)
    for x in (x1, x2): f.line(x, y - 12, x, y + 12, INK, 2.5)
    f.tex((x1 + x2) / 2, y + (34 if below else -30), label, "middle", INK, size, width)


def both_ways(f, x, y1, y2, color=INK):
    m = (y1 + y2) / 2
    f.arrow(x, m, x, y1, color, 4, 16); f.arrow(x, m, x, y2, color, 4, 16)


def vel(f, x1, x2, y, label=r"\overline{v}", size=40):
    f.arrow(x1, y, x2, y, COLD, 7, 24)
    f.tex(x1 - 14, y, label, "end", COLD, size, 80)


def title():
    f = Fig("kal-title", 500, "Narussa etenevä aalto: sininen nuoli näyttää etenemissuunnan ja mittajana aallonpituuden.", size=34)
    vel(f, 360, 540, 60)
    y0, A, lam, xs = 250, 85, 300, 46
    f.line(xs, y0, 575, y0, RULE, 2, "8 7")
    wave(f, xs, 575, y0, A, lam, xs, w=9)
    hand(f, xs, y0)
    xp = xs + lam             # a point at the equilibrium position
    f.circle(xp, y0, 13, INK, WHITE, 3)
    f.tex(xp + 36, y0 + 30, r"\text{P}", "middle", INK, 34, 60)
    dim(f, xs + lam / 4, xs + 5 * lam / 4, 135, r"\lambda", 42, below=False)
    return f.svg()


def pulse():
    f = Fig("kal-pulse", 440, "Pulssi narussa kahdella hetkellä. Ensin kumpu on lähellä kättä ja kohta P on levossa, myöhemmin kumpu on kohdassa P.", size=34)
    xs, xe, xp = 60, 570, 390
    for y0, c, label in ((150, 170, r"\text{hetki 1}"), (350, xp, r"\text{hetki 2}")):
        pts = [f"{x},{n(y0 - 80 * math.exp(-((x - c) / 52) ** 2))}" for x in range(xs, xe + 1, 3)]
        f.tex(30, y0 - 110, label, "start", MUTED, 34, 160)
        f.line(xs, y0, xe, y0, RULE, 2, "8 7")
        f.path("M" + " L".join(pts), "none", ROPE, 8, 'stroke-linecap="round"')
        hand(f, xs, pts and y0)
        yp = y0 - 80 * math.exp(-((xp - c) / 52) ** 2)
        f.circle(xp, yp, 12, INK, WHITE, 3)
        f.tex(xp, y0 + 34, r"\text{P}", "middle", INK, 34, 60)
    vel(f, 320, 470, 40)
    return f.svg()


def lam():
    f = Fig("kal-lambda", 420, "Narun valokuva: aallonpituus on kahden peräkkäisen harjan väli.", size=34)
    y0, A, L, xs = 240, 80, 260, 40
    vel(f, 390, 540, 48)
    f.line(xs, y0, 575, y0, RULE, 2, "8 7")
    wave(f, xs, 575, y0, A, L, xs, w=8)
    hand(f, xs, y0)
    for x in (xs + L / 4, xs + 5 * L / 4):
        f.line(x, y0 - A - 4, x, 100, MUTED, 2, "6 6")
    dim(f, xs + L / 4, xs + 5 * L / 4, 112, r"\lambda", 46, below=False)
    f.tex(xs + L / 4, y0 + A + 52, r"\text{harja}", "middle", INK, 32, 130)
    f.tex(xs + 5 * L / 4, y0 + A + 52, r"\text{harja}", "middle", INK, 32, 130)
    return f.svg()


def _opt(fid, label, amp, wl):
    f = Fig(fid, 340, label, width=260, size=30)
    y0, xs = 170, 24
    f.line(xs, y0, 252, y0, RULE, 2, "8 7")
    wave(f, xs, 252, y0, 68, 120, xs, w=4, color=MUTED, dash="7 8")
    wave(f, xs, 252, y0, amp, wl, xs, w=6)
    f.rect(xs - 18, y0 - 12, 18, 24, SAND_DARK, INK, 2, 4)
    return f.svg()


def opt_same():
    return _opt("kal-opt-same", "Vaihtoehto: aalto on samanmuotoinen kuin ennen kiristystä.", 68, 120)


def opt_long():
    return _opt("kal-opt-long", "Vaihtoehto: aallonpituus on pidempi kuin ennen, amplitudi sama.", 68, 204)


def opt_short():
    return _opt("kal-opt-short", "Vaihtoehto: aallonpituus on lyhyempi kuin ennen, amplitudi sama.", 68, 76)


def opt_amp():
    return _opt("kal-opt-amp", "Vaihtoehto: aallonpituus on sama kuin ennen, amplitudi suurempi.", 135, 120)


def media():
    f = Fig("kal-media", 500, "Kaksi narua, joita heilutetaan samalla taajuudella. Löysässä narussa aalto etenee hitaammin ja aallonpituus on lyhyt, kireässä narussa nopeammin ja aallonpituus on pitkä.", size=34)
    for y0, L, label, v in ((140, 150, r"\text{löysä naru}", 90), (390, 300, r"\text{kireä naru}", 180)):
        f.tex(30, y0 - 100, label, "start", INK, 34, 220)
        f.arrow(375, y0 - 100, 375 + v, y0 - 100, COLD, 7, 24)
        f.tex(361, y0 - 100, r"\overline{v}", "end", COLD, 40, 70)
        f.line(50, y0, 575, y0, RULE, 2, "8 7")
        wave(f, 50, 575, y0, 50, L, 50, w=7)
        hand(f, 50, y0)
        dim(f, 50 + L / 4, 50 + 5 * L / 4, y0 + 66, r"\lambda", 36, below=True)
    return f.svg()


S_EX1, T_EX1, F_EX1 = 6.0, 2.5, 3.0


def yard():
    f = Fig("kal-yard", 380, "Pitkä naru pihan poikki: yksi pulssi kulkee 6,0 metriä 2,5 sekunnissa.", size=34)
    x0, x1, y0 = 50, 560, 180
    pts = [f"{x},{n(y0 - 75 * math.exp(-((x - 210) / 42) ** 2))}" for x in range(x0, x1 + 1, 3)]
    f.path("M" + " L".join(pts), "none", ROPE, 8, 'stroke-linecap="round"')
    hand(f, x0, y0)
    f.rect(x1, y0 - 70, 20, 190, SAND_DARK, INK, 3, 3)
    vel(f, 290, 420, 90)
    dim(f, x0, x1, 280, rf"s = {S_EX1:.1f}".replace(".", "{,}") + r"\,\text{m}", 36)
    f.tex(300, 355, rf"t = {T_EX1:.1f}".replace(".", "{,}") + r"\,\text{s}", "middle", INK, 36, 220)
    return f.svg()


def yard_wave():
    """The same 6,0 m to scale with the continuous wave: lambda = s/(f t) = 0,80 m."""
    lam_m = S_EX1 / (F_EX1 * T_EX1)
    f = Fig("kal-yardw", 450, "Sama naru, kun sitä heilutetaan taajuudella 3,0 hertsiä: aallonpituus on 0,80 metriä.", size=34)
    x0, x1, y0 = 50, 560, 210
    L = lam_m * (x1 - x0) / S_EX1
    f.line(x0, y0, x1, y0, RULE, 2, "8 7")
    wave(f, x0, x1, y0, 45, L, x0, w=6)
    hand(f, x0, y0)
    f.rect(x1, y0 - 70, 20, 190, SAND_DARK, INK, 3, 3)
    f.tex(300, 408, rf"f = {F_EX1:.1f}".replace(".", "{,}") + r"\,\text{Hz}", "middle", INK, 38, 260)
    dim(f, x0 + 2.25 * L, x0 + 3.25 * L, 120, rf"\lambda = {lam_m:.2f}".replace(".", "{,}") + r"\,\text{m}", 38, below=False, width=300)
    dim(f, x0, x1, 320, rf"{S_EX1:.1f}".replace(".", "{,}") + r"\,\text{m}", 36)
    return f.svg()


V2, F2, T2 = 2.4, 1.5, 3.0


def start():
    f = Fig("kal-start", 380, "Hetkellä nolla naru on levossa ja käsi alkaa heilua taajuudella 1,5 hertsiä. Aalto etenee narussa nopeudella 2,4 metriä sekunnissa.", size=34)
    x0, y0 = 90, 200
    f.tex(300, 46, r"\text{hetki } t = 0", "middle", INK, 36, 260)
    f.line(x0, y0, 575, y0, ROPE, 8, None, "round")
    hand(f, x0, y0)
    both_ways(f, 40, y0 - 85, y0 + 85)
    f.tex(62, 320, rf"f = {F2:.1f}".replace(".", "{,}") + r"\,\text{Hz}", "start", INK, 38, 260)
    vel(f, 320, 450, 130)
    f.tex(470, 130, rf"{V2:.1f}".replace(".", "{,}") + r"\,\tfrac{\text{m}}{\text{s}}", "start", COLD, 36, 130)
    return f.svg()


def front():
    """To scale: after t = 3,0 s the front is at s = v t = 7,2 m, lambda = v/f = 1,6 m, 4,5 wavelengths."""
    s, L_m = V2 * T2, V2 / F2
    f = Fig("kal-front", 450, "Narun valokuva hetkellä 3,0 sekuntia: aalto on edennyt 7,2 metriä, ja matkalla on neljä ja puoli aallonpituutta, kukin 1,6 metriä.", size=34)
    x0, y0 = 40, 210
    scale = 480 / s
    xf, L = x0 + s * scale, L_m * scale
    f.tex(300, 408, r"\text{hetki } t = " + f"{T2:.1f}".replace(".", "{,}") + r"\,\text{s}", "middle", INK, 36, 280)
    f.line(x0, y0, 580, y0, RULE, 2, "8 7")
    # y = A sin(2 pi f (t - x/v)) for x <= v t
    pts = [(x0 + k * (xf - x0) / 300) for k in range(301)]
    f.path("M" + " L".join(f"{n(x)},{n(y0 - 50 * math.sin(2 * math.pi * F2 * (T2 - (x - x0) / scale / V2)))}" for x in pts)
           + f" L580,{y0}", "none", ROPE, 7, 'stroke-linecap="round"')
    hand(f, x0, y0)
    f.line(xf, y0 - 80, xf, y0 + 90, MUTED, 2.5, "7 6")
    dim(f, x0 + 1.25 * L, x0 + 2.25 * L, 110, rf"\lambda = {L_m:.1f}".replace(".", "{,}") + r"\,\text{m}", 38, below=False, width=280)
    dim(f, x0, xf, 325, rf"s = {s:.1f}".replace(".", "{,}") + r"\,\text{m}", 38)
    return f.svg()


def birth():
    """The page's "birth" rows as a still with labels on one line (the page's figure is animated and labels wrap here)."""
    f = Fig("kal-birth", 460, "Narun neljä kuvaa hetkillä T/4, T/2, 3T/4 ja T: aalto on edennyt neljäsosan, puolet, kolme neljäsosaa ja koko aallonpituuden.", size=32)
    xs, L, A, xe = 190, 300, 30, 575
    for label, frac, y0 in ((r"t = \tfrac{T}{4}", 0.25, 55), (r"t = \tfrac{T}{2}", 0.5, 150), (r"t = \tfrac{3T}{4}", 0.75, 245), (r"t = T", 1.0, 340)):
        front = xs + frac * L
        pts = [f"{x},{n(y0 - (A * math.sin(2 * math.pi * (frac - (x - xs) / L)) if x <= front else 0))}" for x in range(xs, xe + 1, 3)]
        f.tex(150, y0, label, "end", INK, 34, 150)
        f.line(front, y0 - 40, front, y0 + 40, MUTED, 2, "6 5")
        f.path("M" + " L".join(pts), "none", ROPE, 6, 'stroke-linecap="round"')
        hand(f, xs, float(pts[0].split(",")[1]))
    dim(f, xs, xs + L, 398, r"\lambda", 40)
    return f.svg()


def graphs():
    """The page's figure with the letter A to the left of its arrow, clear of the curve."""
    spec = importlib.util.spec_from_file_location("fy510_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    svg = page.graphs()
    found = list(re.finditer(r'<foreignObject x="([\d.]+)"(?=[^>]*><div[^>]*>\$A\$</div>)', svg))
    assert len(found) == 2, len(found)
    for m in reversed(found):
        svg = svg[:m.start(1)] + f"{float(m[1]) - 32:g}" + svg[m.end(1):]
    # and a little higher, so that it does not stand on the time / place axis
    svg, k = re.subn(r'(<foreignObject x="[\d.]+" y=")([\d.]+)("(?=[^>]*><div[^>]*>\$A\$</div>))', lambda m: f"{m[1]}{float(m[2]) - 7:g}{m[3]}", svg)
    assert k == 2, k
    return svg


FIGURES = {"birth": birth, "graphs": graphs, "title": title, "pulse": pulse, "lambda": lam, "opt-same": opt_same, "opt-long": opt_long, "opt-short": opt_short,
           "opt-amp": opt_amp, "media": media, "yard": yard, "yard-wave": yard_wave, "start": start, "front": front}


def _pad(draw, l=0, t=0, r=0, b=0):
    """The same figure with a little more room round it, so that no label is cut at the edge on a slide."""
    def wide():
        def grow(m):
            x, y, w, h = map(float, m[1].split())
            return f'viewBox="{x - l:g} {y - t:g} {w + l + r:g} {h + t + b:g}"'
        return re.sub(r'viewBox="([^"]+)"', grow, draw(), count=1)
    return wide


FIGURES["graphs"] = _pad(FIGURES["graphs"], b=8)
