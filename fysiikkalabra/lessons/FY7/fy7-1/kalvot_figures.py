"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours and helpers are the page's
own (figures.py): field green, N pole red-pink, S pole light blue; a compass needle's N half is arrow-shaped."""
import math
import re
import pathlib
import importlib.util
from figlib import Fig, INK, MUTED, WHITE, ALUMINIUM, IRON, RULE

_spec = importlib.util.spec_from_file_location("fy71_page_figures", pathlib.Path(__file__).with_name("figures.py"))
page = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(page)
FIELD, FORCE = page.FIELD, "#c92a2a"


def crop(svg, x, y, w, h):
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def title():
    f = Fig("kal71-title", 520, "Sauvamagneetin kenttäviivat kulkevat pohjoisnavasta N etelänapaan S, ja kompassit kääntyvät niiden suuntaisiksi.", size=42)
    cx, cy, hw, hh = 300, 260, 100, 30
    poles = [(cx + 78, cy, 1), (cx - 78, cy, -1)]
    inside = lambda x, y: cx - hw <= x <= cx + hw and cy - hh <= y <= cy + hh
    box = (14, 14, 586, 506)
    for deg in (20, 45, 72, 105, 140):
        for sg in (1, -1):
            a = math.radians(deg) * sg
            x, y = cx + 78 + 32 * math.cos(a), cy - 32 * math.sin(a)
            pts = page.trace(poles, x, y, inside, box)
            page.polyline(f, pts, w=3)
            if inside(*pts[-1]) or math.hypot(pts[-1][0] - (cx - 78), pts[-1][1] - cy) < 36:
                page.head_on(f, pts, 0.5, size=17)
            else:
                page.head_on(f, pts, 0.6, size=17)
                mirror = [(2 * cx - px, py) for px, py in reversed(pts)]
                page.polyline(f, mirror, w=3); page.head_on(f, mirror, 0.4, size=17)
    page.bar(f, cx - hw, cy - hh, 2 * hw, 2 * hh)
    for X, Y in ((540, 260), (300, 96), (300, 424), (60, 260)):
        bx, by = page.field_at(poles, X, Y)
        page.compass(f, X, Y, math.atan2(-by, bx), 30)
    return f.svg()


def _needle(f, cx, cy, ang, L, w, sw):
    """A broad compass needle (the page's thin one would disappear on a slide): the N half arrow-shaped, the S half blunt."""
    ux, uy = math.cos(ang), -math.sin(ang); nx, ny = -uy, ux
    f.path(f"M{cx + ux * L:.1f},{cy + uy * L:.1f} L{cx + nx * w:.1f},{cy + ny * w:.1f} L{cx - nx * w:.1f},{cy - ny * w:.1f} Z", page.NPOLE, INK, sw)
    f.path(f"M{cx + nx * w:.1f},{cy + ny * w:.1f} L{cx - ux * L + nx * w * .47:.1f},{cy - uy * L + ny * w * .47:.1f} "
           f"L{cx - ux * L - nx * w * .47:.1f},{cy - uy * L - ny * w * .47:.1f} L{cx - nx * w:.1f},{cy - ny * w:.1f} Z", page.SPOLE, INK, sw)


def _opt(fid, ang):
    f = Fig(fid, 250, "Vaihtoehto: kompassi sauvamagneetin pohjoispuolella, pohjoisnapa N oikealla.", width=300, size=36)
    page.bar(f, 40, 178, 220, 58)
    f.circle(150, 96, 60, WHITE, INK, 4)
    _needle(f, 150, 96, ang, 54, 19, 1)
    f.arrow(34, 100, 34, 36, MUTED, 4, 16)
    f.tex(34, 16, r"\text{P}", "middle", MUTED, 30, w=30)
    return f.svg()


def nail():
    f = Fig("kal71-nail", 300, "Sauvamagneetin pohjoisnavan viereen tuotu rautanaula magnetoituu: magneetin puoleinen pää on etelänapa S, ja magneetti vetää naulaa.", size=40)
    page.bar(f, 20, 120, 230, 66)
    # the nail: head at the right
    f.path("M300,153 L330,142 H535 V118 H565 V188 H535 V164 H330 Z", ALUMINIUM, INK, 3)
    f.tex(336, 108, r"\text{S}", "middle")
    f.tex(505, 108, r"\text{N}", "middle")
    f.arrow(440, 153, 262, 153, FORCE, 8, 26)  # the force starts on the body it acts on: the nail
    f.circle(440, 153, 7, FORCE)
    f.tex(400, 215, r"\overline{F}", "start", FORCE, 44)
    return crop(f.svg(), 8, 66, 572, 214)


def declination():
    f = Fig("kal71-decl", 520, "Ylhäältä nähty kompassi Lapissa: neulan pohjoispää osoittaa noin 15 astetta maantieteellisestä pohjoisesta itään.", size=36)
    cx, cy, R = 300, 300, 190
    f.circle(cx, cy, R, WHITE, INK, 5)
    for k in range(36):
        a = math.radians(10 * k)
        f.line(cx + (R - 16) * math.sin(a), cy - (R - 16) * math.cos(a), cx + (R - 4) * math.sin(a), cy - (R - 4) * math.cos(a), MUTED, 2.5)
    a = math.radians(15)
    f.line(cx, cy, cx, 50, INK, 4, "12 9")
    f.path(f"M{cx},38 l-13,26 h26 Z", INK)
    ux, uy = math.sin(a), -math.cos(a); nx, ny = -uy, ux
    L, w = 165, 26
    f.path(f"M{cx + ux * L:.1f},{cy + uy * L:.1f} L{cx + nx * w:.1f},{cy + ny * w:.1f} L{cx - nx * w:.1f},{cy - ny * w:.1f} Z", page.NPOLE, INK, 3)
    f.path(f"M{cx + nx * w:.1f},{cy + ny * w:.1f} L{cx - ux * L * .85 + nx * w * .5:.1f},{cy - uy * L * .85 + ny * w * .5:.1f} "
           f"L{cx - ux * L * .85 - nx * w * .5:.1f},{cy - uy * L * .85 - ny * w * .5:.1f} L{cx - nx * w:.1f},{cy - ny * w:.1f} Z", page.SPOLE, INK, 3)
    f.circle(cx, cy, 8, INK)
    r = 215
    f.path(f"M{cx},{cy - r} A{r},{r} 0 0 1 {cx + r * math.sin(a):.1f},{cy - r * math.cos(a):.1f}", stroke=INK, w=3)
    f.line(cx + 175 * ux, cy + 175 * uy, cx + 232 * ux, cy + 232 * uy, MUTED, 3, "7 6")
    f.tex(385, 60, r"15^\circ", "start", INK, 40)
    f.tex(272, 46, r"\text{pohjoinen}", "end", INK, 36, w=220)
    return crop(f.svg(), 45, 18, 510, 482)


def tesla():
    """The orders of magnitude on a logarithmic scale from 10 µT to 100 T, the scale drawn under the bars."""
    f = Fig("kal71-tesla", 620, "Magneettivuon tiheyden suuruusluokkia logaritmisella asteikolla 10 mikroteslasta 100 teslaan: Maa noin 52 mikroteslaa, jääkaappimagneetti noin 5 milliteslaa, neodyymimagneetti noin 0,5 teslaa, magneettikuvaus 1,5–3 teslaa ja laboratoriomagneetti noin 45 teslaa.", size=30)
    x0, W = 50, 500
    X = lambda B: x0 + (math.log10(B) + 5) / 7 * W
    rows = [(r"\text{Maa, Etelä-Suomi}", r"\text{noin }52\,\mu\text{T}", 52e-6), (r"\text{jääkaappimagneetti}", r"\text{noin }5\,\text{mT}", 5e-3),
            (r"\text{neodyymimagneetti}", r"\text{noin }0{,}5\,\text{T}", .5), (r"\text{magneettikuvaus}", r"1{,}5\text{–}3\,\text{T}", 3), (r"\text{laboratorio}", r"\text{noin }45\,\text{T}", 45)]
    for i, (name, val, B) in enumerate(rows):
        y = 30 + 92 * i
        f.tex(10, y, name, "start", INK, 30, w=340)
        f.tex(590, y, val, "end", INK, 30, w=230)
        f.rect(x0, y + 28, W, 20, "#e3dccb")
        f.rect(x0, y + 28, X(B) - x0, 20, FIELD)
    ay = 486
    f.line(x0, ay, x0 + W, ay, INK, 3)
    for k in range(8):
        x = x0 + k / 7 * W
        f.line(x, ay, x, ay + 12, INK, 3)
    for B, lab in ((1e-5, r"10\,\mu\text{T}"), (1e-3, r"1\,\text{mT}"), (.1, r"0{,}1\,\text{T}"), (100, r"100\,\text{T}")):
        f.tex(X(B), ay + 40, lab, "middle", INK, 28, w=110)
    f.tex(300, ay + 98, r"\text{logaritminen asteikko}", "middle", INK, 30, w=360)
    return crop(f.svg(), 0, 4, 600, 610)


def earth():
    """The page's figure with the geographic axis broken at the imagined magnet, so it does not cross the letters S and N."""
    svg = page.earth_field()
    line = re.search(r'<line [^>]*stroke-dasharray="8 6"[^>]*/>', svg)
    assert line
    top, bottom = (re.sub(r'y1="[\d.]+"', f'y1="{a}"', re.sub(r'y2="[\d.]+"', f'y2="{b}"', line[0])) for a, b in ((54, 130), (254, 330)))
    return svg[:line.start()] + top + bottom + svg[line.end():]


def vsum():
    f = Fig("kal71-vsum", 440, "Kaksi kohtisuoraa kenttää B1 ylös ja B2 oikealle sekä niiden vektorisumma B; kulma theta on B:n ja B1:n välissä.", size=30)
    ox, oy, a, b = 140, 370, 290, 320
    f.line(ox, oy - a, ox + b, oy - a, MUTED, 3, "10 8")
    f.line(ox + b, oy, ox + b, oy - a, MUTED, 3, "10 8")
    f.arrow(ox, oy, ox, oy - a, FIELD, 7, 28)
    f.arrow(ox, oy, ox + b, oy, FIELD, 7, 28)
    f.arrow(ox, oy, ox + b, oy - a, FIELD, 9, 32)
    ang = math.atan2(a, b); rr = 100
    f.path(f"M{ox},{oy - rr} A{rr},{rr} 0 0 1 {ox + rr * math.cos(ang):.1f},{oy - rr * math.sin(ang):.1f}", stroke=INK, w=3)
    f.circle(ox, oy, 9, INK)
    f.tex(ox + 45, oy - 140, r"\theta", "middle")
    f.tex(ox - 22, oy - a / 2, r"\overline{B}_1", "end")
    f.tex(ox + b / 2, oy + 42, r"\overline{B}_2", "middle")
    f.tex(ox + b * .62 + 30, oy - a * .62 + 26, r"\overline{B}", "start")
    return crop(f.svg(), 40, 50, 440, 390)


def setup1():
    f = Fig("kal71-set1", 420, "Ylhäältä: kompassin itäpuolella sauvamagneetti, etelänapa S kompassia kohti; neula on kääntynyt 30 astetta pohjoisesta itään.", size=40)
    ox, oy = 150, 280
    f.circle(ox, oy, 90, WHITE, INK, 4)
    f.line(ox, oy, ox, 80, INK, 3, "10 8")
    _needle(f, ox, oy, math.radians(60), 82, 17, 2.5)
    f.circle(ox, oy, 6, INK)
    r = 160
    a = math.radians(30)
    f.line(ox + 90 * math.sin(a), oy - 90 * math.cos(a), ox + 195 * math.sin(a), oy - 195 * math.cos(a), INK, 3, "10 8")
    f.path(f"M{ox},{oy - r} A{r},{r} 0 0 1 {ox + r * math.sin(a):.1f},{oy - r * math.cos(a):.1f}", stroke=INK, w=3)
    f.tex(200, 85, r"30^\circ", "start")
    f.tex(92, 60, r"\text{P}", "middle", MUTED)
    f.arrow(60, 110, 60, 45, MUTED, 4, 18)
    page.bar(f, 310, 245, 270, 70, n_right=True)
    return crop(f.svg(), 35, 25, 555, 355)


def tri1():
    f = Fig("kal71-tri1", 440, "Vektorikuvio mittakaavassa: Maan kentän vaakakomponentti B_h pohjoiseen, magneetin kenttä B_m itään ja niiden summa B, jonka kulma pohjoisesta on 30 astetta.", size=34)
    ox, oy, a = 190, 390, 320
    b = a * math.tan(math.radians(30))
    f.line(ox, oy - a, ox + b, oy - a, MUTED, 3, "10 8")
    f.line(ox + b, oy, ox + b, oy - a, MUTED, 3, "10 8")
    f.arrow(ox, oy, ox, oy - a, FIELD, 7, 28)
    f.arrow(ox, oy, ox + b, oy, FIELD, 7, 28)
    f.arrow(ox, oy, ox + b, oy - a, FIELD, 9, 32)
    rr = 130; t = math.radians(30)
    f.path(f"M{ox},{oy - rr} A{rr},{rr} 0 0 1 {ox + rr * math.sin(t):.1f},{oy - rr * math.cos(t):.1f}", stroke=INK, w=3)
    f.circle(ox, oy, 9, INK)
    f.tex(ox + 8, oy - 185, r"30^\circ", "start", INK, 36)
    f.tex(ox - 22, oy - a / 2, r"\overline{B}_\text{h}", "end")
    f.tex(ox + b / 2, oy + 36, r"\overline{B}_\text{m}", "middle")
    f.tex(ox + b + 14, oy - a + 40, r"\overline{B}", "start")
    return crop(f.svg(), 70, 45, 390, 400)


def incl():
    f = Fig("kal71-incl", 440, "Sivulta nähtynä: Maan magneettikenttä B = 52 mikroteslaa osoittaa pohjoiseen ja 74 astetta vaakatason alapuolelle.", size=40)
    gy, ox = 100, 180
    f.rect(20, gy, 560, 320, "#f1dfb5")
    f.line(20, gy, 580, gy, INK, 4)
    I = math.radians(74); L = 300
    ex, ey = ox + L * math.cos(I), gy + L * math.sin(I)
    f.arrow(ox, gy, ex, ey, FIELD, 9, 32)
    rr = 80
    f.path(f"M{ox + rr},{gy} A{rr},{rr} 0 0 1 {ox + rr * math.cos(I):.1f},{gy + rr * math.sin(I):.1f}", stroke=INK, w=3)
    f.tex(ox + 76, gy + 76, r"I = 74^\circ", "start", w=200)
    f.tex(ex + 24, ey - 40, r"B = 52\,\mu\text{T}", "start", w=260)
    f.tex(230, 45, r"\text{pohjoinen}", "end", w=220)
    f.arrow(260, 45, 370, 45, INK, 4, 20)
    return f.svg()


def incl_sol():
    """The same field with its components, drawn tall for the narrow column beside the solution."""
    f = Fig("kal71-incls", 515, "Sivulta nähtynä: kenttä B jaettuna vaakakomponenttiin B_h pohjoiseen ja pystykomponenttiin B_v alas; inklinaatio I on B:n ja vaakatason välinen kulma.", size=34)
    gy, ox = 140, 150
    f.rect(20, gy, 380, 370, "#f1dfb5")
    f.line(20, gy, 400, gy, INK, 4)
    I = math.radians(74); L = 320
    ex, ey = ox + L * math.cos(I), gy + L * math.sin(I)
    f.line(ex, gy, ex, ey, MUTED, 3, "9 7")
    f.line(ox, ey, ex, ey, MUTED, 3, "9 7")
    f.arrow(ox, gy, ex, gy, FIELD, 8, 24)
    f.arrow(ox, gy, ox, ey, FIELD, 8, 28)
    f.arrow(ox, gy, ex, ey, FIELD, 9, 30)
    rr = 70
    f.path(f"M{ox + rr},{gy} A{rr},{rr} 0 0 1 {ox + rr * math.cos(I):.1f},{gy + rr * math.sin(I):.1f}", stroke=INK, w=3)
    f.tex(ox + 40, gy + 28, "I", "middle")
    f.tex(ox + 46, gy - 40, r"\overline{B}_\text{h}", "middle")
    f.tex(ox - 18, gy + 180, r"\overline{B}_\text{v}", "end")
    f.tex(ex + 4, ey + 34, r"\overline{B}", "middle")
    f.tex(200, 36, r"\text{pohjoinen}", "end", w=200)
    f.arrow(230, 36, 340, 36, INK, 4, 20)
    return crop(f.svg(), 10, 0, 400, 515)


def field():
    """The page's bar-magnet figure with the compasses above and below moved off the arrowheads (on that axis the field
    stays horizontal, so the needles keep their direction)."""
    draw = page.compass
    page.compass = lambda f, x, y, *a: draw(f, x, {82: 62, 300: 318}.get(y, y) if x == 300 else y, *a)
    try:
        return page.bar_field()
    finally:
        page.compass = draw


FIGURES = {"field": field, "title": title, "opt-west": lambda: _opt("kal71-ow", math.pi), "opt-south": lambda: _opt("kal71-os", -math.pi / 2),
           "opt-north": lambda: _opt("kal71-on", math.pi / 2), "opt-east": lambda: _opt("kal71-oe", 0.0), "nail": nail,
           "declination": declination, "earth": earth, "tesla": tesla, "vsum": vsum, "setup1": setup1, "tri1": tri1, "incl": incl, "incl-sol": incl_sol}
