"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy7-13` writes them into lesson.md.
FY7 optics colours (course brief): laser light and single-colour rays #e64980, normals and axes dashed grey; light of
one colour in a white-light spectrum in its own colour as in the chapter *Dispersio: prisma ja sateenkaari* (red
#c92a2a, orange #e8590c, yellow #f59f00, green #2b8a3e, blue #1971c2, violet #7048e8), every colour also named in a
label. Angles of the grating figures are computed from d sin θ = k λ (lesson-answers.py)."""
import math
from figlib import (Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, SAND_LIGHT, SAND, SAND_DARK, GRAIN,
                    HEAT_LIGHT, HOT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, GOOD, PAPER, n)
import herolib as H

RAY = "#e64980"          # light rays in FY7 (chapters 10–13)
RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET = HOT, "#e8590c", "#f59f00", GOOD, COLD, "#7048e8"
# the colour of light of wavelength λ (nm) in the spectrum figures: the nearest of the six named colours
BANDS = [(400, VIOLET), (450, BLUE), (500, GREEN), (570, YELLOW), (600, ORANGE), (640, RED)]


def colour(lam):
    return [c for l, c in BANDS if lam >= l][-1]


def dashed(f, x1, y1, x2, y2):
    f.line(x1, y1, x2, y2, MUTED, 1.5, "6 5")


def arc(f, cx, cy, r, a1, a2, color=INK, w=1.5):
    """An angle arc around (cx, cy) from direction a1 to a2 (degrees, 0 = right, 90 = down, SVG y down)."""
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    f.path(f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 {large},{sweep} {n(p2[0])},{n(p2[1])}", stroke=color, w=w)


def ray(f, x1, y1, x2, y2, color=RAY, w=3, head=True, opacity=1.0):
    """A light ray with a small filled arrowhead in its middle."""
    op = f' stroke-opacity="{opacity:g}"' if opacity < 1 else ""
    f.add(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{color}" stroke-width="{w:g}" stroke-linecap="round"{op}/>')
    if head:
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2 + ux * 6, (y1 + y2) / 2 + uy * 6
        h, hw = 13, 6
        f.path(f"M{n(mx)},{n(my)} L{n(mx - ux * h - uy * hw)},{n(my - uy * h + ux * hw)} "
               f"L{n(mx - ux * h + uy * hw)},{n(my - uy * h - ux * hw)} Z", fill=color)


def dim(f, x1, y1, x2, y2, color=INK):
    """A dimension line with filled arrowheads at both ends."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    f.arrow(mx, my, x1, y1, color, 1.5, 10); f.arrow(mx, my, x2, y2, color, 1.5, 10)


def laser_body(f, x, y, length=96):
    """A laser pointer lying along the x axis, its aperture at (x, y)."""
    f.rect(x - length, y - 13, length - 6, 26, IRON, INK, 2, 5)
    f.rect(x - 8, y - 9, 8, 18, ALUMINIUM, INK, 2, 2)
    f.rect(x - length + 18, y - 13, 12, 26, METAL_EDGE)


def slit():
    """Diffraction at a wide and at a narrow slit: plane wavefronts from the left, the wavefronts behind the slit."""
    f = Fig("fy713-slit", 360, "Periaatekuva, ei mittakaavassa: kaksi paneelia päällekkäin. Kummassakin vasemmalta tulee "
            "tasaisia aaltorintamia, jotka osuvat seinään, jossa on rako. Ylemmässä paneelissa rako on monta "
            "aallonpituutta leveä: raon takana aaltorintamat jatkuvat lähes suorina, vain reunoilta vähän kaartuen, ja "
            "valo etenee kapeana kimppuna. Alemmassa paneelissa rako on aallonpituuden levyinen: raon takana "
            "aaltorintamat ovat puoliympyröitä, ja valo leviää laajalle alueelle myös seinän taakse.")
    lam = 20
    for k, (y0, a, label) in enumerate(((22, 96, r"\text{leveä rako}"), (196, 16, r"\text{kapea rako}"))):
        h, yc, xs = 150, y0 + 75, 200
        f.defs_add(f'<clipPath id="fy713-slit-c{k}"><rect x="12" y="{y0}" width="576" height="{h}"/></clipPath>')
        f.rect(12, y0, 576, h, GLASS, RULE, 1.5, 6)
        f.add(f'<g clip-path="url(#fy713-slit-c{k})">')
        for j in range(8):                                   # incoming plane wavefronts
            x = xs - 14 - lam * j
            if x > 24: f.line(x, y0 + 8, x, y0 + h - 8, RAY, 2.5)
        top, bot = yc - a / 2, yc + a / 2
        for j in range(1, 20):                               # wavefronts behind the slit
            r = lam * j - 6
            op = max(0.25, 1 - j * 0.035)
            if a > 40:                                       # wide: straight middle, rounded ends around the edges
                e = 14 + 0.9 * j
                p1 = (xs + r * math.cos(math.radians(-e)), top + r * math.sin(math.radians(-e)))
                p2 = (xs + r * math.cos(math.radians(e)), bot + r * math.sin(math.radians(e)))
                d = (f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 0,1 {n(xs + r)},{n(top)} L{n(xs + r)},{n(bot)} "
                     f"A{r},{r} 0 0,1 {n(p2[0])},{n(p2[1])}")
            else:                                            # narrow: half circles
                p1 = (xs + r * math.cos(math.radians(-80)), yc + r * math.sin(math.radians(-80)))
                p2 = (xs + r * math.cos(math.radians(80)), yc + r * math.sin(math.radians(80)))
                d = f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 0,1 {n(p2[0])},{n(p2[1])}"
            f.add(f'<path d="{d}" fill="none" stroke="{RAY}" stroke-width="2.5" stroke-opacity="{op:.2f}"/>')
        f.add('</g>')
        f.rect(xs - 10, y0 + 1, 10, top - y0 - 1, IRON, INK, 2)          # the wall with the slit
        f.rect(xs - 10, bot, 10, y0 + h - 1 - bot, IRON, INK, 2)
        f.tex(30, y0 + 22, label, "start", bg=True)
    return f.svg()


def young():
    """Young's double slit: circular wavefronts from two slits overlap; bright and dark fringes on the screen."""
    f = Fig("fy713-young", 360, "Periaatekuva, ei mittakaavassa: Youngin kaksoiskoe ylhäältä nähtynä. Vasemmalta tulee "
            "tasaisia aaltorintamia seinään, jossa on kaksi kapeaa rakoa S1 ja S2. Kummastakin raosta lähtee "
            "ympyränmuotoisia aaltorintamia, jotka menevät päällekkäin. Oikealla varjostimella vuorottelevat kirkkaat "
            "ja tummat juovat; keskellä on kirkas juova. Kohtaan P, joka on ensimmäinen kirkas juova keskijuovan "
            "yläpuolella, on raosta S2 yhden aallonpituuden pidempi matka kuin raosta S1.")
    lam, xs, y1, y2, xr = 24, 150, 130, 210, 480
    yc = (y1 + y2) / 2
    f.defs_add('<clipPath id="fy713-young-c"><rect x="154" y="16" width="322" height="296"/></clipPath>')
    for j in range(4):
        x = xs - 14 - lam * j
        f.line(x, 30, x, 300, RAY, 2.5)
    f.add('<g clip-path="url(#fy713-young-c)">')
    for (sy) in (y1, y2):
        for j in range(1, 15):
            r = lam * j
            p1 = (xs + r * math.cos(math.radians(-86)), sy + r * math.sin(math.radians(-86)))
            p2 = (xs + r * math.cos(math.radians(86)), sy + r * math.sin(math.radians(86)))
            f.add(f'<path d="M{n(p1[0])},{n(p1[1])} A{r},{r} 0 0,1 {n(p2[0])},{n(p2[1])}" fill="none" stroke="{RAY}" '
                  f'stroke-width="2" stroke-opacity="0.55"/>')
    f.add('</g>')
    # the wall with two slits
    f.rect(xs - 4, 16, 10, y1 - 5 - 16, IRON, INK, 2)
    f.rect(xs - 4, y1 + 5, 10, y2 - y1 - 10, IRON, INK, 2)
    f.rect(xs - 4, y2 + 5, 10, 312 - y2 - 5, IRON, INK, 2)
    # the fringes on the screen: I ∝ cos²(π d sin θ / λ), d = 80, λ = 24 (schematic units)
    f.rect(xr, 16, 20, 296, INK)
    for k in range(148):
        y = 16 + 2 * k + 1
        th = math.atan((y - yc) / (xr - xs))
        I = math.cos(math.pi * (y2 - y1) * math.sin(th) / lam) ** 2
        if I > 0.04: f.rect(xr, y - 1, 20, 2, RAY, extra=f'fill-opacity="{I:.2f}"')
    f.rect(xr, 16, 20, 296, "none", INK, 2)
    # the path lengths to the first bright fringe above the centre (Δs = λ)
    th1 = math.asin(lam / (y2 - y1)); yp = yc - (xr - xs) * math.tan(th1)
    f.line(xs + 1, y1, xr, yp, INK, 2); f.line(xs + 1, y2, xr, yp, INK, 2)
    f.circle(xr, yp, 5, WHITE, INK, 2)
    f.tex(xs - 12, y1, r"S_1", "end", bg=True)
    f.tex(xs - 12, y2, r"S_2", "end", bg=True)
    f.tex(xr + 30, yp, r"P", "start")
    f.tex(xr + 30, yc, r"\text{kirkas}", "start")
    yd = yc + (xr - xs) * math.tan(math.asin(lam / 2 / (y2 - y1)))
    f.tex(xr + 30, yd + 4, r"\text{tumma}", "start")
    f.tex(300, 338, r"\text{kohdassa P}\ \ s_2 - s_1 = \lambda", "middle", w=330)
    return f.svg()


def pattern():
    """Graph: the brightness on the screen for a double slit and for a grating of 8 slits with the same d."""
    f = Fig("fy713-pattern", 340, "Kuvaaja mittakaavassa: valon intensiteetti varjostimella suhteessa suurimpaan arvoon "
            "naapurirakojen matkaeron funktiona, kun matkaero on ilmaistu aallonpituuksina nollasta 3,2:een. "
            "Kaksoisraon katkoviivakäyrä vaihtelee tasaisesti: huiput kohdissa 0, 1, 2 ja 3 ja nollakohdat niiden "
            "puolivälissä. Kahdeksan raon hilan käyrä on samoissa kohdissa olevia kapeita ja korkeita huippuja, ja "
            "niiden välissä intensiteetti on lähes nolla. Rakojen leveyden vaikutus on jätetty pois.")
    ax = Axes(f, (96, 290), (480, 70), x=(0, 3.2), y=(0, 1.36), xticks=[0.5 * k for k in range(1, 7)],
              yticks=[0.25, 0.5, 0.75, 1.0], xlabel=r"\Delta s / \lambda", ylabel=r"\text{intensiteetti}",
              xfmt=lambda v: fi(v) if v == int(v) else "", yfmt=lambda v: fi(v, 1) if v in (0.5, 1.0) else "")
    ax.curve(lambda u: math.cos(math.pi * u) ** 2, 0, 3.2, INK, 2.5, 320, "7 6")

    def grating(u, N=8):
        s = math.sin(math.pi * u)
        return 1.0 if abs(s) < 1e-9 else (math.sin(N * math.pi * u) / (N * s)) ** 2
    ax.curve(grating, 0, 3.2, RAY, 3, 1280)
    # legend in one row above the curves (they never exceed 1)
    lx1, lx2, ly = ax.X(0.1), ax.X(1.85), ax.Y(1.24)
    f.line(lx1, ly, lx1 + 40, ly, INK, 2.5, "7 6"); f.tex(lx1 + 50, ly, r"\text{kaksoisrako}", "start", bg=True)
    f.line(lx2, ly, lx2 + 40, ly, RAY, 3); f.tex(lx2 + 50, ly, r"\text{hila, 8 rakoa}", "start", color=RAY, bg=True)
    return f.svg()


def white():
    """White light through a grating of 300 lines/mm: the first-order fans (to scale) and the screen seen from the front."""
    f = Fig("fy713-white", 350, "Kaavakuva, kulmat ja varjostimen etäisyydet mittakaavassa hilalle, jossa on 300 viivaa "
            "millimetrillä. Ylhäällä tilanne ylhäältä nähtynä: valkoinen valo tulee vasemmalta hilaan. Suoraan läpi "
            "jatkaa valkoinen keskimaksimi, k = 0. Sen molemmin puolin ensimmäisen kertaluvun valo hajoaa väreiksi: "
            "violetti 400 nm poikkeaa vähiten, 6,9 astetta, ja punainen 700 nm eniten, 12,1 astetta. Alhaalla "
            "varjostin edestä nähtynä metrin etäisyydellä hilasta: keskellä valkoinen täplä ja kummallakin puolella "
            "ensimmäisen ja toisen kertaluvun spektri, violetti sisäreunalla ja punainen ulkoreunalla. Kolmannen "
            "kertaluvun spektri alkaa jo toisen kertaluvun spektrin sisältä, joten ne menevät osittain päällekkäin. Päällekkäisellä "
            "alueella, noin 39–46 senttimetrin päässä keskeltä, toisen kertaluvun värit on piirretty kaistan yläpuoliskoon ja "
            "kolmannen alapuoliskoon.")
    d = 1e-3 / 300
    gx, yc, sx = 150, 120, 490                               # grating, axis, screen in the top view
    f.line(24, yc, gx, yc, INK, 7); f.line(24, yc, gx, yc, WHITE, 4)
    for lam in (400, 450, 500, 550, 600, 650, 700):
        th = math.asin(lam * 1e-9 / d)
        for s in (-1, 1):
            ray(f, gx, yc, sx, yc + s * (sx - gx) * math.tan(th), colour(lam), 2.5, head=False)
    f.line(gx, yc, sx, yc, INK, 7); f.line(gx, yc, sx, yc, WHITE, 4)
    f.rect(gx - 4, yc - 52, 8, 104, GLASS, INK, 2, 2)                       # the grating
    for k in range(12): f.line(gx - 4, yc - 46 + 8.4 * k, gx + 4, yc - 46 + 8.4 * k, MUTED, 1)
    f.rect(sx, 20, 10, 200, IRON, INK, 2)                                    # the screen, edge on
    f.tex(24, 40, r"\text{valkoinen valo}", "start")
    f.tex(gx + 14, 196, r"\text{hila}", "start")
    for lam, name in ((700, r"700\,\text{nm}"), (400, r"400\,\text{nm}")):
        y = yc - (sx - gx) * math.tan(math.asin(lam * 1e-9 / d))
        f.tex(sx + 18, y, name, "start", w=82)
    f.tex(sx + 18, yc, r"k = 0", "start")
    # the screen from the front, 1,00 m from the grating, from −47 cm to +47 cm
    x0, x1, ys, hs = 40, 560, 248, 40
    cx, sc = (x0 + x1) / 2, (x1 - x0) / 2 / 47
    f.rect(x0, ys, x1 - x0, hs, INK, INK, 2, 3)
    f.defs_add(f'<clipPath id="fy713-white-c"><rect x="{x0}" y="{ys}" width="{x1 - x0}" height="{hs}"/></clipPath>')
    f.add('<g clip-path="url(#fy713-white-c)">')
    for k in (1, 2, 3):
        for s in (-1, 1):
            for lam in range(400, 701, 4):
                x = 100 * math.tan(math.asin(k * lam * 1e-9 / d))           # cm on the screen
                y, h = ys + 4, hs - 8
                if k == 3 and x < 100 * math.tan(math.asin(2 * 700e-9 / d)):   # overlap with k = 2: k = 3 in the lower half
                    y, h = ys + hs / 2, hs / 2 - 4
                f.rect(cx + s * x * sc - 1.5, y, 3.5, h, colour(lam), extra='fill-opacity="0.75"')
    f.add('</g>')
    f.circle(cx, ys + hs / 2, 9, WHITE)
    f.rect(x0, ys, x1 - x0, hs, "none", INK, 2, 3)
    for k, xcm in ((0, 0), (1, 16.8), (2, 31), (3, 43)):
        f.tex(cx + xcm * sc, ys + hs + 22, fr"k = {k}", "middle")
    return f.svg()


def geometry():
    """The path difference of the rays from two neighbouring slits: Δs = d sin θ."""
    f = Fig("fy713-geometry", 360, "Kaavakuva, ei mittakaavassa: hilan kaksi vierekkäistä rakoa suurennettuna. Rakojen "
            "etäisyys on hilavakio d. Valo tulee vasemmalta kohtisuoraan hilaan. Kummastakin raosta lähtee "
            "yhdensuuntainen säde kulmassa theeta alkuperäiseen suuntaan nähden, jota näyttää vaakasuora katkoviiva. "
            "Alemmasta raosta piirretty kohtisuora jana ylemmän raon säteeseen erottaa ylemmän raon säteestä "
            "ylimääräisen matkan, matkaeron delta s. Suorakulmaisessa kolmiossa, jonka hypotenuusa on d ja kulma "
            "theeta, matkaero on d kertaa sini theeta.")
    xs, ya, yb, th = 190, 70, 210, math.radians(24)
    u = (math.cos(th), math.sin(th))                         # the rays go down to the right at θ
    for y in (40, 120, 200, 280):
        f.arrow(36, y, 168, y, RAY, 3, 13)
    # the grating: a wall with two slits
    f.rect(xs - 5, 24, 10, ya - 7 - 24, IRON, INK, 2)
    f.rect(xs - 5, ya + 7, 10, yb - ya - 14, IRON, INK, 2)
    f.rect(xs - 5, yb + 7, 10, 316 - yb - 7, IRON, INK, 2)
    Lr = 200                                                 # the rays end above and left of the label "kohti varjostinta"
    ray(f, xs, ya, xs + Lr * u[0], ya + Lr * u[1]); ray(f, xs, yb, xs + Lr * u[0], yb + Lr * u[1])
    dashed(f, xs, yb, 430, yb)
    arc(f, xs, yb, 62, 0, 24)
    f.tex(xs + 84, yb + 15, r"\theta", "middle", w=26)
    # the perpendicular from the lower slit to the upper ray, its foot F and the right angle
    t = (yb - ya) * u[1]
    F = (xs + t * u[0], ya + t * u[1])
    dashed(f, xs, yb, F[0], F[1])
    q = 10; nx, ny = -u[1], u[0]                             # the right-angle mark at F
    f.path(f"M{n(F[0] - u[0] * q)},{n(F[1] - u[1] * q)} L{n(F[0] - u[0] * q - nx * q)},{n(F[1] - u[1] * q - ny * q)} "
           f"L{n(F[0] - nx * q)},{n(F[1] - ny * q)}", stroke=INK, w=1.5)
    # θ in the triangle at the lower slit, between the wall (up) and the perpendicular
    a2 = math.degrees(math.atan2(F[1] - yb, F[0] - xs))
    arc(f, xs, yb, 40, -90, a2)
    f.tex(xs + 13, yb - 62, r"\theta", "middle", w=26)
    # the path difference: a bracket beside the upper ray from the slit to F
    o = 16; pnx, pny = u[1], -u[0]
    A1 = (xs + pnx * o, ya + pny * o); F1 = (F[0] + pnx * o, F[1] + pny * o)
    f.line(A1[0], A1[1], F1[0], F1[1], INK, 2)
    f.line(xs + pnx * 8, ya + pny * 8, A1[0], A1[1], INK, 2); f.line(F[0] + pnx * 8, F[1] + pny * 8, F1[0], F1[1], INK, 2)
    f.tex(F1[0] + 14, F1[1] - 26, r"\Delta s = d\sin\theta", "start")
    # d beside the wall
    dim(f, xs - 16, ya, xs - 16, yb)
    f.tex(xs - 26, (ya + yb) / 2 + 20, r"d", "end", w=26)    # between the two incoming rays
    f.tex(xs, 338, r"\text{hila}", "middle")
    f.tex(588, 330, r"\text{kohti varjostinta}", "end")
    return f.svg()


def setup():
    """Measuring the angle on a screen: laser, grating, screen at distance L, tan θ1 = x1 : L (to scale)."""
    f = Fig("fy713-setup", 350, "Kaavakuva mittakaavassa ylhäältä nähtynä: vasemmalla laser, jonka säde osuu "
            "kohtisuoraan hilaan. Hilassa on 600 viivaa millimetrillä, ja laserin aallonpituus on 532 nm. Hilasta "
            "metrin päässä on varjostin. Suoraan läpi menevä valo osuu varjostimelle kohtaan k = 0, ja ensimmäisen "
            "kertaluvun säteet k = 1 ja k = −1 poikkeavat 18,6 asteen kulmassa ja osuvat varjostimelle 33,7 cm "
            "keskimaksimin kummallekin puolelle. Kulma theeta 1 on merkitty hilan kohdalle, etäisyys L hilasta "
            "varjostimelle ja etäisyys x1 keskimaksimista ensimmäiseen maksimiin.")
    sc = 300                                                 # px per metre
    gx, yc, L = 140, 170, 1.00
    sx = gx + sc * L
    th = math.asin(532e-9 / (1e-3 / 600)); x1 = L * math.tan(th)
    laser_body(f, gx - 30, yc, 92)
    ray(f, gx - 30, yc, gx, yc, head=False)
    dashed(f, gx, yc, sx, yc)
    for s in (-1, 0, 1):
        ray(f, gx, yc, sx, yc - s * sc * x1)
    f.rect(gx - 4, yc - 50, 8, 100, GLASS, INK, 2, 2)
    for k in range(11): f.line(gx - 4, yc - 44 + 8.8 * k, gx + 4, yc - 44 + 8.8 * k, MUTED, 1)
    f.rect(sx, 34, 10, 272, WHITE, INK, 2)
    for s in (-1, 0, 1):
        f.circle(sx + 5, yc - s * sc * x1, 6, RAY, INK, 1.5)
    arc(f, gx, yc, 70, -math.degrees(th), 0)
    f.tex(gx + 104, yc - 17, r"\theta_1", "middle", w=36)
    # x1 beside the screen, L under the drawing
    dim(f, sx + 26, yc, sx + 26, yc - sc * x1)
    f.tex(sx + 38, yc - sc * x1 / 2, r"x_1", "start", w=36)
    for s, lab in ((1, r"k = 1"), (0, r"k = 0"), (-1, r"k = -1")):
        f.tex(588, yc - s * sc * x1, lab, "end", w=72)
    dim(f, gx, 326, sx, 326)
    f.tex((gx + sx) / 2, 306, r"L", "middle", w=26, bg=True)
    f.tex(gx - 76, yc + 34, r"\text{laser}", "middle")
    f.tex(gx + 14, yc + 70, r"\text{hila}", "start")
    f.tex(sx - 8, 18, r"\text{varjostin}", "middle")
    return f.svg()


def setup_q():
    """Question-safe screen measurement (answers.py): a grating, screen at L = 1,20 m with a ruler; the maxima k = 0, ±1, ±2 are
    drawn at their true places, but only L and the ruler are given: the student reads the positions."""
    f = Fig("fy713-setupq", 460, "Kaavakuva mittakaavassa ylhäältä nähtynä: vasemmalla laser, jonka säde osuu kohtisuoraan "
            "hilaan. Hilasta 1,20 metrin päässä on varjostin, jonka reunaan on piirretty asteikko senttimetreinä "
            "keskimaksimin kohdasta nollasta, merkinnät kahdenkymmenen sentin välein ja pienet viivat kymmenen sentin "
            "välein. Varjostimella on viisi valopistettä: keskimaksimi k = 0 kohdassa nolla sekä k = 1 ja k = 2 "
            "kummallakin puolella. Toisen kertaluvun pisteet ovat asteikolla kohdissa 70 ja miinus 70 senttimetriä; "
            "ensimmäisen kertaluvun pisteet ovat lähempänä keskimaksimia. Etäisyys hilasta varjostimelle L on merkitty.")
    sc = 2.2                                                  # px per cm, both directions
    L = 120.0
    gx, yc = 120, 235
    sx = gx + sc * L
    lam, d = 629.7e-9, 2.5e-6
    pos = {k: L * math.tan(math.asin(k * lam / d)) for k in (0, 1, 2)}
    laser_body(f, gx - 30, yc, 80)
    ray(f, gx - 30, yc, gx, yc, head=False)
    dashed(f, gx, yc, sx, yc)
    for k in (1, 2):
        for s in (-1, 1):
            ray(f, gx, yc, sx, yc - s * sc * pos[k], w=2.5)
    ray(f, gx, yc, sx, yc, w=2.5)
    f.rect(gx - 4, yc - 46, 8, 92, GLASS, INK, 2, 2)
    for k in range(11): f.line(gx - 4, yc - 40 + 8 * k, gx + 4, yc - 40 + 8 * k, MUTED, 1)
    f.rect(sx, 52, 10, 366, WHITE, INK, 2)
    for k in (0, 1, 2):
        for s in ((1, -1) if k else (1,)):
            f.circle(sx + 5, yc - s * sc * pos[k], 6, RAY, INK, 1.5)
    # ruler on the screen: ticks every 10 cm, numbers every 20 cm
    for c in range(-80, 81, 10):
        y = yc - sc * c
        f.line(sx + 10, y, sx + (24 if c % 20 == 0 else 17), y, INK, 1.5)
        if c % 20 == 0:
            f.tex(sx + 30, y, fr"{c}", "start", w=44)
    f.tex(sx + 76, 235 - 80 * sc, r"\text{cm}", "start", w=40)
    dim(f, gx, 438, sx, 438)
    f.tex((gx + sx) / 2, 418, r"L = 1{,}20\,\text{m}", "middle", w=110, bg=True)
    f.tex(gx - 70, yc + 34, r"\text{laser}", "middle")
    f.tex(gx + 14, yc + 66, r"\text{hila}", "start")
    f.tex(sx - 8, 16, r"\text{varjostin}", "middle")
    return f.svg()


def spectrum_q():
    """Question-safe screen view (answers.py): the first-order white-light spectrum of an unknown grating at L = 1,00 m on a
    centimetre ruler; the edges of the spectrum are drawn at their true places and no number is written at them."""
    f = Fig("fy713-spectrumq", 200, "Kaavakuva mittakaavassa: varjostin edestä nähtynä metrin etäisyydellä hilasta. "
            "Valkoinen valo kulkee hilan läpi. Keskellä on valkoinen keskimaksimi, ja sen kummallakin puolella on "
            "ensimmäisen kertaluvun spektri, jossa violetti on sisäreunalla ja punainen ulkoreunalla. Varjostimen "
            "alla on senttimetriasteikko keskimaksimin kohdasta nollasta, merkinnät viiden sentin välein ja pienet "
            "viivat senttimetrin välein, vasemmalle ja oikealle 25 senttimetriin asti. Spektrin sisäreuna on noin "
            "kymmenen ja ulkoreuna noin 18 senttimetrin kohdalla. Hilan viivatiheyttä ei ole merkitty.")
    N, L = 250, 100.0
    d = 1e-3 / N
    x0, x1, ys, hs = 20, 580, 30, 60
    cx, sc = (x0 + x1) / 2, (x1 - x0) / 2 / 28
    f.rect(x0, ys, x1 - x0, hs, INK, INK, 2, 3)
    for s in (-1, 1):
        for lam in range(400, 701, 2):
            x = L * math.tan(math.asin(lam * 1e-9 / d))
            f.rect(cx + s * x * sc - 1.2, ys + 4, 3, hs - 8, colour(lam), extra='fill-opacity="0.85"')
    f.circle(cx, ys + hs / 2, 11, WHITE)
    f.rect(x0, ys, x1 - x0, hs, "none", INK, 2, 3)
    yr = ys + hs + 14
    f.line(cx - 25 * sc, yr, cx + 25 * sc, yr, INK, 1.5)
    for c in range(-25, 26):
        f.line(cx + c * sc, yr, cx + c * sc, yr + (12 if c % 5 == 0 else 6), INK, 1.5 if c % 5 == 0 else 1)
        if c % 5 == 0:
            f.tex(cx + c * sc, yr + 26, fr"{abs(c)}", "middle", w=30)
    f.tex(cx + 25 * sc + 20, yr + 2, r"\text{cm}", "start", w=28)
    f.tex(x0, 12, r"\text{varjostin edestä}", "start", w=150)
    f.tex(x1, 12, r"L = 1{,}00\,\text{m}", "end", w=110)
    return f.svg()


def hero():
    """The opening illustration, in true perspective (a pinhole camera), so that straight rays stay straight: a laser, a
    grating slide across the beam and a screen across it; k = 0 goes straight on, the orders ±1…±3 are symmetric about it
    (sin θ_k = 0.13 k, spot at L tan θ_k)."""
    f = H.hero("fy713-hero", "Kuvitus: pimeä luokkahuone. Pöydällä vasemmalla on laserosoitin pienellä telineellä, ja sen "
               "edessä diakehykseen kiinnitetty ohut läpinäkyvä kalvo. Laserin säde kulkee kalvoon, ja kalvosta lähtee "
               "viuhkana säteitä valkoiselle varjostimelle. Keskimmäinen säde jatkaa suoraan, ja muut taipuvat "
               "symmetrisesti sen molemmille puolille. Varjostimella on vaakasuora rivi punaisia valopisteitä; "
               "keskimmäinen on kirkkain, ja reunoja kohti pisteet himmenevät.")
    L, zb = 2.0, 0.42                                   # grating → screen, height of the beam above the table
    yaw, pitch, dist = math.radians(43), math.radians(17), 4.6
    fw = (math.cos(yaw) * math.cos(pitch), math.sin(yaw) * math.cos(pitch), -math.sin(pitch))
    rt = (math.sin(yaw), -math.cos(yaw), 0.0)
    up = (rt[1] * fw[2] - rt[2] * fw[1], rt[2] * fw[0] - rt[0] * fw[2], rt[0] * fw[1] - rt[1] * fw[0])
    C = tuple(t - dist * d for t, d in zip((0.55, 0.0, 0.3), fw))
    def raw(p):
        v = [a - b for a, b in zip(p, C)]
        z = sum(a * b for a, b in zip(v, fw))
        return sum(a * b for a, b in zip(v, rt)) / z, -sum(a * b for a, b in zip(v, up)) / z
    key = [raw(p) for p in ((-1.2, 0, zb + 0.1), (-1.2, 0, 0), (L, 1.02, 0.98), (L, -1.02, 0.98), (L, -1.02, 0.0), (L, 1.02, 0.0))]
    xs, ys = [k[0] for k in key], [k[1] for k in key]
    s = min(1090 / (max(xs) - min(xs)), 470 / (max(ys) - min(ys)))
    ox, oy = 600 - s * (max(xs) + min(xs)) / 2, 318 - s * (max(ys) + min(ys)) / 2
    def P(u, v, z):
        x, y = raw((u, v, z)); return ox + s * x, oy + s * y
    def poly(pts, fill, stroke=INK, w=3, extra=""):
        f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in (P(*p) for p in pts)) + " Z", fill, stroke, w, extra)
    def seg(a, b, color, w, extra=""):
        (x1, y1), (x2, y2) = P(*a), P(*b)
        f.path(f"M{n(x1)},{n(y1)} L{n(x2)},{n(y2)}", stroke=color, w=w, extra='stroke-linecap="round" ' + extra)
    def box(u0, u1, v0, v1, z0, z1, side, end, top):            # the three faces the camera sees
        poly([(u0, v0, z0), (u0, v1, z0), (u0, v1, z1), (u0, v0, z1)], end)
        poly([(u0, v0, z0), (u1, v0, z0), (u1, v0, z1), (u0, v0, z1)], side)
        poly([(u0, v0, z1), (u1, v0, z1), (u1, v1, z1), (u0, v1, z1)], top)

    # the dark room: wall, a night window and a blackboard shelf
    f.rect(0, 0, 1200, 600, H.grad(f, "fy713h-wall", "#1f2b3d", "#465468"))
    f.rect(80, 56, 190, 170, H.grad(f, "fy713h-night", "#172a4f", "#2f4f7f"), "#0f1826", 8, 3)
    f.line(175, 56, 175, 226, "#0f1826", 6); f.line(80, 141, 270, 141, "#0f1826", 6)
    for k in range(14): f.circle(92 + 166 * H.rnd(k, 11), 68 + 66 * H.rnd(k + 30, 11), 1.6, "#cfe0ff")
    f.rect(68, 226, 214, 12, "#5d6a7d", "#0f1826", 3, 3)
    # the table, its far edge behind the screen
    y_edge = P(L + 0.25, 0, 0)[1]
    y_edge = min(y_edge, 410)
    f.rect(0, y_edge, 1200, 600 - y_edge, H.grad(f, "fy713h-table", "#e2bb74", "#a97a3c", y1=y_edge, y2=600))
    f.line(0, y_edge, 1200, y_edge, INK, 3)
    f.rect(0, y_edge + 1, 1200, 600 - y_edge, "#111a2b", extra='fill-opacity="0.28"')
    for k in range(5):
        y = y_edge + 24 + k * k * 8 + k * 16
        f.path(f"M0,{n(y)} q300,{n(5 - k)} 600,0 t600,0", stroke="#6f4d24", w=1.6, extra='stroke-opacity="0.45"')
    def shadow(u, v, ru, rv):
        pts = [(u + ru * math.cos(a / 12 * math.pi), v + rv * math.sin(a / 12 * math.pi), 0) for a in range(24)]
        poly(pts, "#000000", None, 0, 'fill-opacity="0.24"')

    # the screen across the beam, on two feet
    shadow(L + 0.02, 0, 0.14, 1.0)
    for v in (-0.72, 0.72): box(L - 0.14, L + 0.1, v - 0.05, v + 0.05, 0, 0.05, "#5b6775", "#48525f", "#8994a3")
    for v in (-0.72, 0.72): seg((L, v, 0.04), (L, v, 0.14), "#5b6775", 9)
    scr = lambda w, z0, z1: [(L, w, z0), (L, -w, z0), (L, -w, z1), (L, w, z1)]
    poly(scr(1.0, 0.1, 0.95), "#cfc8ba", INK, 4)
    poly(scr(0.955, 0.14, 0.91), "#f4f3ef", "#b9b2a4", 2)

    # the orders on the screen: symmetric about the straight-on beam; −v is to the camera's right
    orders = [(k, L * math.tan(math.asin(0.13 * abs(k))) * (1 if k > 0 else -1)) for k in (-3, -2, -1, 0, 1, 2, 3)]
    bright = {0: (1.0, 0.150, 6.5), 1: (0.85, 0.120, 4.4), 2: (0.68, 0.100, 3.4), 3: (0.54, 0.084, 2.8)}
    f.defs_add(f'<radialGradient id="fy713h-glow"><stop offset="0" stop-color="{RAY}"/><stop offset="0.45" stop-color="{RAY}" '
               f'stop-opacity="0.75"/><stop offset="1" stop-color="{RAY}" stop-opacity="0"/></radialGradient>')
    def disc(v, r, fill, extra=""):
        poly([(L, v + r * math.cos(a / 16 * math.pi), zb + r * math.sin(a / 16 * math.pi)) for a in range(32)], fill, None, 0, extra)
    for k, v in orders:
        op, rg, _ = bright[abs(k)]
        disc(v, rg, "url(#fy713h-glow)", f'fill-opacity="{op}"')
    # rays behind the slide
    for k, v in sorted(orders, key=lambda o: -abs(o[0])):
        op, _, w = bright[abs(k)]
        seg((0, 0, zb), (L, v, zb), RAY, w * 2.6, f'stroke-opacity="{op * 0.16:.2f}"')
        seg((0, 0, zb), (L, v, zb), RAY, w, f'stroke-opacity="{op:.2f}"')
    for k, v in orders:
        op, rg, _ = bright[abs(k)]
        disc(v, rg * 0.36, RAY)
        disc(v, rg * 0.15, "#ffd6e6", f'fill-opacity="{op}"')

    # the grating slide across the beam
    shadow(0.02, 0, 0.14, 0.26)
    box(-0.09, 0.09, -0.19, 0.19, 0, 0.06, "#5b6775", "#48525f", "#8994a3")
    outer = [(0, 0.17, 0.06), (0, -0.17, 0.06), (0, -0.17, zb + 0.22), (0, 0.17, zb + 0.22)]
    hole = [(0, 0.11, zb - 0.13), (0, 0.11, zb + 0.14), (0, -0.11, zb + 0.14), (0, -0.11, zb - 0.13)]
    d = "".join("M" + " L".join(f"{n(x)},{n(y)}" for x, y in (P(*p) for p in q)) + " Z" for q in (outer, hole))
    f.path(d, "#f1f3f5", INK, 3, 'fill-rule="evenodd"')
    poly(hole, "#bfe3ff", INK, 2.5, 'fill-opacity="0.28"')
    for v in (-0.06, -0.02, 0.02, 0.06):
        seg((0, v, zb - 0.11), (0, v, zb + 0.12), "#e8f5ff", 1.4, 'stroke-opacity="0.5"')

    # the incoming beam, the laser and its stand
    seg((-0.66, 0, zb), (0, 0, zb), RAY, 17, 'stroke-opacity="0.18"')
    seg((-0.66, 0, zb), (0, 0, zb), RAY, 6.5)
    gx, gy = P(0, 0, zb); f.circle(gx, gy, 7, "#ffd6e6", RAY, 3)
    shadow(-0.92, 0, 0.22, 0.2)
    box(-1.04, -0.8, -0.13, 0.13, 0, 0.06, "#5b6775", "#48525f", "#8994a3")
    seg((-0.92, 0, 0.06), (-0.92, 0, zb - 0.07), INK, 19)
    seg((-0.92, 0, 0.06), (-0.92, 0, zb - 0.07), "#7d8896", 12)
    box(-1.2, -0.66, -0.07, 0.07, zb - 0.07, zb + 0.07, "#c3ccd6", "#8a95a3", "#e6ebf0")
    box(-0.72, -0.66, -0.075, 0.075, zb - 0.075, zb + 0.075, "#6b7685", "#55606e", "#97a2b0")
    seg((-0.98, -0.072, zb + 0.005), (-0.9, -0.072, zb + 0.005), "#e03a3a", 9)
    return f.svg()


def scene():
    """A second everyday scene: a CD on a desk under a lamp shows bands of rainbow colours."""
    f = H.scene("fy713-scene", "Kuvitus: pöydällä on CD-levy, jota valaisee pöytälamppu vasemmalta ylhäältä. Levyn "
                "hopeisella pinnalla näkyy keskiöstä reunalle ulottuvia sateenkaaren värisiä vyöhykkeitä, joissa värit "
                "ovat järjestyksessä violetista punaiseen.")
    f.rect(0, 0, 600, 360, PAPER)
    f.rect(0, 250, 600, 110, H.grad(f, "fy713s-desk", SAND_LIGHT, SAND))
    f.line(0, 250, 600, 250, INK, 2.5)
    # the desk lamp
    f.rect(40, 236, 90, 16, IRON, INK, 2.5, 4)
    f.path("M84,236 L104,110 L176,70", stroke=INK, w=6, extra='stroke-linecap="round"')
    f.path("M160,52 L222,84 L200,118 L140,88 Z", IRON, INK, 2.5)
    f.path("M200,118 L140,88", stroke=HEAT_LIGHT, w=6, extra='stroke-linecap="round"')
    # the CD lying on the desk (an ellipse in perspective)
    cx, cy, rx, ry = 380, 262, 170, 74
    f.add(f'<ellipse cx="{cx}" cy="{cy + 6}" rx="{rx}" ry="{ry}" fill="{GRAIN}" fill-opacity="0.35"/>')
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{ALUMINIUM}" stroke="{INK}" stroke-width="2.5"/>')
    f.defs_add(f'<clipPath id="fy713s-disc"><ellipse cx="{cx}" cy="{cy}" rx="{rx - 2}" ry="{ry - 2}"/></clipPath>')
    f.add('<g clip-path="url(#fy713s-disc)">')
    cols = [VIOLET, BLUE, GREEN, YELLOW, ORANGE, RED]
    for side, a0 in ((1, -40.0), (-1, 140.0)):               # two bands of colour on opposite sides of the centre
        for j, c in enumerate(cols):
            a1 = math.radians(a0 + 5 * j); a2 = math.radians(a0 + 5 * j + 5)
            p1 = (cx + 2 * rx * math.cos(a1), cy + 2 * ry * math.sin(a1))
            p2 = (cx + 2 * rx * math.cos(a2), cy + 2 * ry * math.sin(a2))
            f.path(f"M{cx},{cy} L{n(p1[0])},{n(p1[1])} L{n(p2[0])},{n(p2[1])} Z", c, extra='fill-opacity="0.75"')
    f.add('</g>')
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.24:.1f}" ry="{ry * 0.24:.1f}" fill="{GLASS}" stroke="{INK}" stroke-width="2"/>')
    f.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx * 0.09:.1f}" ry="{ry * 0.09:.1f}" fill="{SAND_LIGHT}" stroke="{INK}" stroke-width="2"/>')
    return f.svg()


FIGURES = {"hero": hero, "slit": slit, "young": young, "pattern": pattern, "white": white, "geometry": geometry,
           "setup": setup, "scene": scene, "setup-q": setup_q, "spectrum-q": spectrum_q}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "slit": "reveals: a narrower slit spreads the light more (diffraction)",
    "young": "reveals: two slits give alternating bright and dark fringes; at the first bright fringe s2 − s1 = λ",
    "pattern": "reveals: a grating's maxima are at the same Δs = kλ as a double slit's but narrow and bright",
    "white": "reveals: in a grating red deviates most (300 lines/mm: 400 nm 6,9°, 700 nm 12,1°), the 2nd and 3rd orders overlap",
    "geometry": "reveals: the path difference of neighbouring slits is Δs = d sin θ",
    "setup": "reveals: 600 lines/mm, 532 nm, L = 1,00 m: θ1 = 18,6°, x1 = 33,7 cm; tan θ1 = x1 : L",
    "setup-q": "safe: L = 1,20 m and a ruler, spots k = 0, ±1, ±2 at their true places (no x or λ written); REUSE: a task asks the wavelength from the k = 2 spot, the grating's lines/mm given in the task",
    "spectrum-q": "safe: first-order white-light spectrum at L = 1,00 m on a cm ruler, edges at their true places (no number written, no lines/mm); REUSE: a task asks the grating's lines/mm from the red edge",
}
