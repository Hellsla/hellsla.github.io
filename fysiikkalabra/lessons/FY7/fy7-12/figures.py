"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy7-12` writes them into lesson.md.
FY7 light chapters (course brief): rays #e64980, normals dashed grey; glass #eef5f9 / #d0e6fb, water #a9d1f0 -> #2f74b5."""
import math
from figlib import (Fig, Axes, fi, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, WATER_LIGHT, WATER, SAND_LIGHT, SAND,
                    SAND_DARK, GRAIN, HEAT_LIGHT, HEAT, COLD, COLD_LIGHT, ALUMINIUM, METAL_EDGE, IRON, ICE, GOOD,
                    GOOD_LIGHT, PAPER, HOT, n)
import herolib as H

RAY = "#e64980"          # light rays in FY7 (chapters 10–13)
CORE, CLAD = COLD_LIGHT, GLASS


def ray(f, pts, w=3, opacity=1.0, arrow_at=None):
    """A light ray along the points; a small filled arrowhead in the middle of segment arrow_at shows its direction."""
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts)
    op = f' stroke-opacity="{opacity:g}"' if opacity < 1 else ""
    f.add(f'<path d="{d}" fill="none" stroke="{RAY}" stroke-width="{w:g}" stroke-linejoin="round" stroke-linecap="round"{op}/>')
    for k in ([arrow_at] if isinstance(arrow_at, int) else (arrow_at or [])):
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2 + ux * 6, (y1 + y2) / 2 + uy * 6
        h, hw = 13, 6
        fo = f' fill-opacity="{opacity:g}"' if opacity < 1 else ""
        f.add(f'<path d="M{n(mx)},{n(my)} L{n(mx - ux * h - uy * hw)},{n(my - uy * h + ux * hw)} '
              f'L{n(mx - ux * h + uy * hw)},{n(my - uy * h - ux * hw)} Z" fill="{RAY}"{fo}/>')


def normal(f, x1, y1, x2, y2):
    f.line(x1, y1, x2, y2, MUTED, 1.5, "6 5")


def arc(f, cx, cy, r, a1, a2, color=INK, w=1.5):
    """An angle arc around (cx, cy) from direction a1 to a2 (degrees, 0 = right, 90 = down, SVG y down)."""
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 1 if a2 > a1 else 0
    f.path(f"M{n(p1[0])},{n(p1[1])} A{r},{r} 0 {large},{sweep} {n(p2[0])},{n(p2[1])}", stroke=color, w=w)


def lamp(f, x, y):
    f.rect(x - 16, y - 2, 32, 18, IRON, INK, 2, 3)
    f.circle(x, y - 4, 11, HEAT_LIGHT, INK, 2)


def water_rays():
    f = Fig("fy712-water", 360, "Periaatekuva: veden pohjalla oleva lamppu lähettää kolme valonsädettä vedenpintaan "
            "eri tulokulmissa. Jokaiseen osumakohtaan on piirretty pinnan normaali katkoviivana. Vasemmalla tulokulma "
            "30 astetta on pienempi kuin rajakulma: säde taittuu ilmaan normaalista poispäin, ja heikko osa heijastuu "
            "takaisin veteen. Keskellä tulokulma on rajakulma 48,8 astetta: taittunut säde kulkee pitkin pintaa. "
            "Oikealla tulokulma 65 astetta on suurempi kuin rajakulma: ilmaan ei pääse valoa, vaan koko säde "
            "heijastuu takaisin veteen, eli tapahtuu kokonaisheijastuminen.")
    ys, lx, ly = 150, 90, 312
    f.rect(12, ys, 576, 336 - ys, H.grad(f, "fy712w-water", WATER_LIGHT, WATER))
    f.line(12, ys, 588, ys, INK, 2)
    hits = []
    for deg in (30.0, math.degrees(math.asin(1 / 1.33)), 65.0):
        hx = lx + (ly - 10 - ys) * math.tan(math.radians(deg)); hits.append((hx, deg))
    for hx, deg in hits:
        normal(f, hx, 66, hx, 226)
    # incoming rays from the lamp
    for k, (hx, deg) in enumerate(hits):
        ray(f, [(lx, ly - 10), (hx, ys)], arrow_at=0)
    # 1: refracted into the air (41,7°) and a weak reflection
    h1, d1 = hits[0]
    b = math.asin(1.33 * math.sin(math.radians(d1)))
    ray(f, [(h1, ys), (h1 + 118 * math.sin(b), ys - 118 * math.cos(b))], arrow_at=0)
    ray(f, [(h1, ys), (h1 + 50 * math.sin(math.radians(d1)), ys + 50 * math.cos(math.radians(d1)))], w=2, opacity=0.45)
    # 2: at the critical angle the refracted ray runs along the surface; the rest reflects
    h2, d2 = hits[1]
    ray(f, [(h2, ys - 3), (h2 + 140, ys - 3)], arrow_at=0)
    ray(f, [(h2, ys), (h2 + 56 * math.sin(math.radians(d2)), ys + 56 * math.cos(math.radians(d2)))], w=2.5, opacity=0.7)
    # 3: total internal reflection
    h3, d3 = hits[2]
    L3 = (580 - h3) / math.sin(math.radians(d3))
    ray(f, [(h3, ys), (h3 + L3 * math.sin(math.radians(d3)), ys + L3 * math.cos(math.radians(d3)))], arrow_at=0)
    # angle arcs in the water between the normal (down) and the incoming ray
    for hx, deg in hits:
        arc(f, hx, ys, 34, 90 + deg, 90)
    lamp(f, lx, ly)
    f.tex(hits[0][0] - 36, 36, r"\alpha < \alpha_\text{r}", "middle", w=110)
    f.tex(hits[1][0] + 8, 36, r"\alpha = \alpha_\text{r}", "middle", w=110)
    f.tex(hits[2][0], 36, r"\alpha > \alpha_\text{r}", "middle", w=110)
    f.tex(584, 100, r"\text{ilma}", "end")
    f.tex(584, 246, r"\text{kokonaisheijastuminen}", "end", color=WHITE)
    f.tex(584, 306, r"\text{vesi},\ n = 1{,}33", "end", color=WHITE)
    return f.svg()


def fibre():
    f = Fig("fy712-fibre", 340, "Periaatekuva valokuidusta, ei mittakaavassa. Ylhäällä kuitu pituussuunnassa leikattuna: "
            "keskellä ydin, jonka taitekerroin on n1, sen ympärillä kuori, jonka taitekerroin n2 on vähän pienempi, ja "
            "uloimpana muovinen suojapäällyste. Valonsäde etenee ytimessä siksakkia: se osuu ytimen ja kuoren "
            "rajapintaan tulokulmassa, joka on suurempi kuin rajakulma, ja kokonaisheijastuu joka kerta takaisin "
            "ytimeen. Alhaalla oikealla sama kuitu poikkileikkauksena: ydin, kuori ja päällyste sisäkkäisinä "
            "ympyröinä.")
    x0, x1 = 24, 576
    f.rect(x0, 40, x1 - x0, 160, IRON, INK, 2.5, 6)            # jacket
    f.rect(x0, 56, x1 - x0, 128, CLAD, INK, 2)                  # cladding
    f.rect(x0, 100, x1 - x0, 40, CORE, INK, 2)                  # core
    # zigzag ray at 20° to the axis (schematic): bounces between y = 100 and y = 140
    th = math.radians(20); step = 40 / math.tan(th)
    pts, x, y, down = [(x0, 120)], x0 + 20 / math.tan(th), 140, True
    while x < x1:
        pts.append((x, y)); x += step; y = 100 if down else 140; down = not down
    last = pts[-1]; rem = x1 - last[0]
    pts.append((x1, last[1] + (-1 if last[1] == 140 else 1) * rem * math.tan(th)))
    ray(f, pts, w=3, arrow_at=[1, 3])
    # the angle at the third bounce (on the top boundary): normal down into the core, arc to the incoming ray
    bx, by = next(p for p in pts[1:] if p[1] == 100 and p[0] > 250)
    normal(f, bx, 64, bx, 176)
    arc(f, bx, by, 30, 90, 180 - 20 + 0.0, INK)
    f.tex(bx - 60, 78, r"\alpha", "middle", w=30)
    f.line(bx - 52, 86, bx - 20, 110, MUTED, 1.5)
    f.tex(bx + 14, 78, r"\alpha > \alpha_\text{r}", "start", w=110)
    # labels with leaders below the fibre
    f.tex(132, 162, r"\text{kuori}\ n_2", "start", w=110)
    f.line(110, 136, 110, 246, MUTED, 1.5); f.tex(60, 262, r"\text{ydin}\ n_1", "start", w=110)
    f.line(260, 192, 260, 290, MUTED, 1.5); f.tex(210, 306, r"\text{suojapäällyste}", "start")
    # end-on cross-section
    cx, cy = 506, 270
    f.circle(cx, cy, 54, IRON, INK, 2.5); f.circle(cx, cy, 42, CLAD, INK, 2); f.circle(cx, cy, 14, CORE, INK, 2)
    f.circle(cx, cy, 4, RAY)
    f.tex(440, 270, r"n_1 > n_2", "end", w=110)
    return f.svg()


PHI = 38            # the back facets' angle to the girdle in the schematic stone (degrees)


def _trace(poly, p, d, n_gem, maxb=5):
    """A ray inside a convex stone: from p in direction d to the first facet; total reflection while the angle of
    incidence exceeds the critical angle, else it leaves there. Returns the points, the hits (point, angle of
    incidence in degrees, outward normal, facet direction) and whether it left the stone."""
    pts, hits = [p], []
    for _ in range(maxb):
        best = None
        for i in range(len(poly)):
            a, b = poly[i], poly[(i + 1) % len(poly)]
            ex, ey = b[0] - a[0], b[1] - a[1]
            det = -d[0] * ey + d[1] * ex
            if abs(det) < 1e-12: continue
            rx, ry = a[0] - p[0], a[1] - p[1]
            s, t = (-rx * ey + ry * ex) / det, (d[0] * ry - d[1] * rx) / det
            if s > 1e-6 and -1e-9 <= t <= 1 + 1e-9 and (best is None or s < best[0]): best = (s, ex, ey)
        s, ex, ey = best
        q = (p[0] + s * d[0], p[1] + s * d[1]); L = math.hypot(ex, ey); u = (ex / L, ey / L)
        nrm = (u[1], -u[0])
        if nrm[0] * d[0] + nrm[1] * d[1] < 0: nrm = (-nrm[0], -nrm[1])
        cosi = nrm[0] * d[0] + nrm[1] * d[1]
        inc = math.degrees(math.acos(min(1.0, cosi)))
        pts.append(q); hits.append((q, inc, nrm, u, d))
        if n_gem * math.sin(math.radians(inc)) <= 1: return pts, hits, True
        d = (d[0] - 2 * cosi * nrm[0], d[1] - 2 * cosi * nrm[1]); p = q
    return pts, hits, False


def _refracted(n_gem, inc, nrm, d):
    """The ray leaving the stone: sin β = n sin α, on the far side of the normal with the incoming ray's tangential part."""
    b = math.asin(n_gem * math.sin(math.radians(inc)))
    cosi = nrm[0] * d[0] + nrm[1] * d[1]
    tx, ty = d[0] - cosi * nrm[0], d[1] - cosi * nrm[1]; tl = math.hypot(tx, ty) or 1
    return (math.cos(b) * nrm[0] + math.sin(b) * tx / tl, math.cos(b) * nrm[1] + math.sin(b) * ty / tl)


def _gem(f, cx, n_gem, name):
    """One brilliant-cut stone in cross-section (schematic, back facets at PHI to the girdle) and one vertical ray
    entering its table: total reflection where the angle of incidence exceeds the critical angle, else it leaks out."""
    yt, yg, half, table = 60, 110, 126, 62
    depth = half * math.tan(math.radians(PHI))
    poly = [(cx - table, yt), (cx + table, yt), (cx + half, yg - 8), (cx + half, yg), (cx, yg + depth), (cx - half, yg), (cx - half, yg - 8)]
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in poly) + " Z", COLD_LIGHT if n_gem > 2 else GLASS, INK, 2.5)
    f.line(cx - half, yg, cx + half, yg, INK, 1.5)
    pts, hits, out = _trace(poly, (cx - 30, yt), (0.0, 1.0), n_gem)
    q1, inc1, nrm1, u1, d1 = hits[0]
    normal(f, q1[0] - nrm1[0] * 36, q1[1] - nrm1[1] * 36, q1[0] + nrm1[0] * 46, q1[1] + nrm1[1] * 46)
    # the angle of incidence at the first back facet: between the inward normal and the way back up the ray
    a_n = math.degrees(math.atan2(-nrm1[1], -nrm1[0]))
    arc(f, q1[0], q1[1], 30, -90, a_n)
    ray(f, [(cx - 30, 20)] + pts, arrow_at=[0, 2] if len(pts) > 2 else [0])
    qe, ince, nrme, ue, de = hits[-1]
    dout = _refracted(n_gem, ince, nrme, de)
    ray(f, [qe, (qe[0] + 56 * dout[0], qe[1] + 56 * dout[1])], arrow_at=0)
    if len(hits) == 1:                                      # it leaked at the first facet: a weak reflection stays inside
        c = nrme[0] * de[0] + nrme[1] * de[1]
        r = (de[0] - 2 * c * nrme[0], de[1] - 2 * c * nrme[1])
        ray(f, [qe, (qe[0] + 50 * r[0], qe[1] + 50 * r[1])], w=2, opacity=0.45)
    f.tex(q1[0] + 6, q1[1] - 52, fr"{PHI}^\circ", "start", w=50)
    f.tex(cx, 280, name, "middle", w=250)


def diamond():
    f = Fig("fy712-diamond", 310, "Periaatekuva, ei mittakaavassa: kaksi samanmuotoista hiottua kiveä poikkileikkauksena. "
            f"Kummankin kiven yläpinnasta tulee pystysuoraan alas sama valonsäde, joka osuu alaviistopintaan {PHI} asteen "
            "tulokulmassa. Vasemmalla timantissa, jonka taitekerroin on 2,42 ja rajakulma 24,4 astetta, säde "
            "kokonaisheijastuu kahdesti ja palaa ylöspäin ulos kiven yläosasta. Oikealla lasissa, jonka taitekerroin on "
            "1,50 ja rajakulma 41,8 astetta, tulokulma on pienempi kuin rajakulma: suurin osa valosta taittuu ulos "
            "kiven alapuolelta, ja vain heikko osa heijastuu.")
    _gem(f, 150, 2.42, r"\text{timantti},\ \alpha_\text{r} = 24{,}4^\circ")
    _gem(f, 450, 1.50, r"\text{lasi},\ \alpha_\text{r} = 41{,}8^\circ")
    f.line(300, 20, 300, 290, RULE, 1.5, "6 5")
    return f.svg()


def critical_graph():
    f = Fig("fy712-graph", 340, "Kuvaaja mittakaavassa: rajakulma asteina aineen taitekertoimen n1 funktiona, kun "
            "toinen aine on ilmaa, jonka taitekerroin on 1,00. Käyrä laskee 90 asteesta, kun n1 on 1,00, ensin "
            "jyrkästi ja sitten loivemmin. Merkityt pisteet: vesi, n1 = 1,33, rajakulma 48,8 astetta; lasi, n1 = 1,50, "
            "41,8 astetta; timantti, n1 = 2,42, 24,4 astetta.")
    ax = Axes(f, (96, 290), (520, 76), x=(1.0, 2.6), y=(0, 90), xticks=[1.2 + 0.2 * k for k in range(8)],
              yticks=[15 * k for k in range(1, 7)], xlabel=r"n_1", ylabel=r"\alpha_\text{r}\ (^\circ)",
              xfmt=lambda v: fi(round(v, 1), 1) if round(v * 5) % 2 == 0 else "",
              yfmt=lambda v: fi(v) if v % 30 == 0 else "")
    f.tex(ax.X(1.0), 314, r"1{,}0", "middle")
    f.tex(84, 282, r"0", "end")
    ax.curve(lambda x: math.degrees(math.asin(1 / x)), 1.0, 2.6, RAY, 3)
    for nn, name, dx, dy, anc in ((1.33, r"\text{vesi}", -12, 26, "end"), (1.50, r"\text{lasi}", 12, -22, "start"),
                                  (2.42, r"\text{timantti}", 0, -36, "middle")):
        v = math.degrees(math.asin(1 / nn))
        ax.point(nn, v, INK)
        f.tex(ax.X(nn) + dx, ax.Y(v) + dy, name, anc, bg=True)
    f.tex(520, 112, r"n_2 = 1{,}00\ (\text{ilma})", "end", w=200, bg=True)
    return f.svg()


def critical_curve():
    """The critical-angle curve against air on a fine grid and with no marked points: a question-safe variant of graph."""
    f = Fig("fy712-curve", 340, "Kuvaaja mittakaavassa: rajakulma asteina aineen taitekertoimen n1 funktiona, kun "
            "toinen aine on ilmaa, jonka taitekerroin on 1,00. Käyrä laskee 90 asteesta, kun n1 on 1,00, ensin "
            "jyrkästi ja sitten loivemmin. Ruudukon vaakaviivat ovat viiden asteen välein ja pystyviivat "
            "taitekertoimen yhden sadasosan kymmenen kerrannaisten välein, eli 0,1 välein. Kuvaajaan ei ole "
            "merkitty yhtään pistettä.")
    ax = Axes(f, (96, 290), (520, 76), x=(1.0, 2.6), y=(0, 90), xticks=[1.0 + 0.1 * k for k in range(1, 17)],
              yticks=[5 * k for k in range(1, 19)], xlabel=r"n_1", ylabel=r"\alpha_\text{r}\ (^\circ)",
              xfmt=lambda v: fi(round(v, 1), 1) if round(v * 10) % 2 == 0 else "",
              yfmt=lambda v: fi(v) if v % 15 == 0 and v != 15 else "")
    f.tex(ax.X(1.0), 314, r"1{,}0", "middle")
    f.tex(84, 282, r"0", "end")
    ax.curve(lambda x: math.degrees(math.asin(1 / x)), 1.0, 2.6, RAY, 3)
    f.tex(520, 112, r"n_2 = 1{,}00\ (\text{ilma})", "end", w=200, bg=True)
    return f.svg()


def hero():
    """The opening illustration: a sea cable on the bottom of the Baltic between two shores, and a magnified view of
    the glass fibre inside with light zigzagging along it."""
    f = H.hero("fy712-hero", "Kuvitus: meren poikkileikkaus. Vasemmalla ja oikealla rannalla on kaupungit, ja meren "
               "pohjassa kulkee merikaapeli rannalta toiselle. Keskellä suurennuslasin kaltaisessa ympyrässä näkyy "
               "kaapelin sisällä oleva lasikuitu, jonka ytimessä valonsäde etenee siksakkia heijastuen kuidun "
               "reunoilta.")
    H.sky(f, "fy712h", 240)
    H.cloud(f, 300, 80, 0.8); H.cloud(f, 960, 60, 0.6)
    f.rect(0, 230, 1200, 370, H.grad(f, "fy712h-sea", WATER_LIGHT, WATER))
    # sea bottom and the two shores
    f.path("M0,190 L120,190 Q200,200 250,300 Q300,470 420,520 Q600,560 800,530 Q930,500 980,330 Q1020,210 1080,200 "
           "L1200,200 L1200,600 L0,600 Z", H.grad(f, "fy712h-bed", SAND_LIGHT, SAND))
    for k in range(40):
        x = 300 + 640 * H.rnd(k, 7); f.circle(x, 560 + 30 * H.rnd(k + 50, 7), 3, GRAIN)
    # towns on the shores
    for x, w, h in ((14, 44, 70), (62, 52, 110), (120, 40, 60)):
        f.rect(x, 190 - h, w, h, SAND_LIGHT, INK, 2.5)
        for j in range(int(h // 30)):
            f.rect(x + 10, 190 - h + 12 + 30 * j, 12, 12, HEAT_LIGHT, INK, 1.5)
    for x, w, h in ((1090, 46, 64), (1142, 44, 90)):
        f.rect(x, 200 - h, w, h, SAND_LIGHT, INK, 2.5)
        for j in range(int(h // 30)):
            f.rect(x + 10, 200 - h + 12 + 30 * j, 12, 12, HEAT_LIGHT, INK, 1.5)
    # the cable on the bottom
    f.path("M150,190 Q210,205 252,300 Q302,470 420,515 Q600,553 800,524 Q928,494 976,330 Q1015,215 1080,200",
           stroke=INK, w=8, extra='stroke-linecap="round"')
    # the magnified view: a circle with the fibre and the zigzag ray, joined to the cable by two lines
    cx, cy, r = 600, 370, 130
    f.line(560, 548, cx - 86, cy + 98, WHITE, 3); f.line(640, 548, cx + 86, cy + 98, WHITE, 3)
    f.circle(600, 548, 12, "none", WHITE, 3)
    f.defs_add(f'<clipPath id="fy712h-lens"><circle cx="{cx}" cy="{cy}" r="{r - 3}"/></clipPath>')
    f.circle(cx, cy, r, PAPER, INK, 4)
    f.add('<g clip-path="url(#fy712h-lens)">')
    f.rect(cx - r, cy - 70, 2 * r, 140, IRON)
    f.rect(cx - r, cy - 54, 2 * r, 108, CLAD)
    f.rect(cx - r, cy - 22, 2 * r, 44, CORE)
    xs, y, pts, up = cx - r - 40, cy + 22, [], True
    while xs < cx + r + 60:
        pts.append((xs, y)); xs += 70; y = cy - 22 if up else cy + 22; up = not up
    ray(f, pts, w=5)
    f.add('</g>')
    f.circle(cx, cy, r, "none", INK, 4)
    return f.svg()


def scene():
    """A second everyday scene: a fibre-optic lamp on a shelf, its fibres glowing at the tips only."""
    f = H.scene("fy712-scene", "Kuvitus: hyllyllä on kuitulamppu. Sen jalustasta nousee kimppu ohuita läpinäkyviä "
                "muovikuituja, jotka kaartuvat joka suuntaan. Kuidut eivät hehku sivuiltaan, mutta jokaisen kuidun "
                "pää loistaa kirkkaana pisteenä.")
    f.rect(0, 0, 600, 360, PAPER)
    f.rect(0, 290, 600, 70, H.grad(f, "fy712s-shelf", SAND_LIGHT, SAND))
    f.line(0, 290, 600, 290, INK, 2.5)
    # the base
    f.path("M250,290 L262,236 H338 L350,290 Z", IRON, INK, 3)
    f.rect(270, 226, 60, 12, ALUMINIUM, INK, 2.5, 3)
    # the fibres: curves from the base fanning out, a bright tip at the end of each
    tips = []
    for k in range(15):
        a = math.radians(-160 + k * 140 / 14)
        L = 150 + 26 * H.rnd(k, 3)
        ex, ey = 300 + L * math.cos(a) * 1.25, 226 + L * math.sin(a) * 0.95
        f.path(f"M{n(292 + k)},226 Q{n(300 + (ex - 300) * 0.2)},{n(226 - L * 0.7)} {n(ex)},{n(ey)}", stroke=RULE, w=2.5)
        tips.append((ex, ey))
    f.defs_add(f'<radialGradient id="fy712s-glow"><stop offset="0" stop-color="{WHITE}"/><stop offset="0.35" '
               f'stop-color="{RAY}"/><stop offset="1" stop-color="{RAY}" stop-opacity="0"/></radialGradient>')
    for ex, ey in tips:
        f.circle(ex, ey, 13, "url(#fy712s-glow)")
    return f.svg()



# --- Kuvavaihtoehdot (työjono 61.7) ---
# Ennuste 2 (ennuste-kuori): the same glass-fibre core (n1 = 1,48) twice, with air (n2 = 1,00) and with cladding glass
# (n2 = 1,46) around it. A ray hits the end face at 30° to the axis and goes on in the core at 19,75° to the axis
# (sin r = sin 30° / 1,48), so it meets the wall at 70,25°. In a panel the ray either stays (a zigzag by total
# reflection) or leaks at its first wall hit (no reflected ray): the option's claim, drawn. The cladding leak is
# bent by Snell (n1 sin 70,25° = n2 sin r: r = 72,5° from the normal); the air leak has no Snell angle (sin r > 1),
# so it is drawn schematically away from the normal, as the option claims.
def _fibre_panel(f, y0, label, leaks, clad):
    H_, W, xe, xr = 140, 56, 70, 392
    yc = y0 + 70; wt, wb = yc - W / 2, yc + W / 2
    f.rect(8, y0, 384, H_, WHITE, RULE, 2)
    if clad:
        f.rect(xe, wb, xr - xe - 1, y0 + H_ - wb - 1, RULE_LIGHT)
        f.rect(xe, y0 + 1, xr - xe - 1, wt - y0 - 1, RULE_LIGHT)
    f.rect(xe, wt, xr - xe - 1, W, CORE)
    f.line(xe, wt, xr - 1, wt, INK, 2.5); f.line(xe, wb, xr - 1, wb, INK, 2.5); f.line(xe, wt, xe, wb, INK, 2.5)
    f.tex(xr - 4, y0 + 17, label, "end")
    r = math.asin(math.sin(math.radians(30)) / 1.48)              # 19,75° to the axis in the core
    slope = math.tan(r)
    ray(f, [(xe - 52, yc - 30), (xe, yc)], arrow_at=0)
    x1 = xe + (W / 2) / slope                                      # first hit, on the lower wall
    pts = [(xe, yc), (x1, wb)]
    if leaks:
        a = math.radians(72.5 if clad else 80.0)                  # from the wall's normal (vertical)
        dy = y0 + H_ - wb - 2
        pts.append((x1 + dy * math.tan(a), wb + dy))
    else:
        x2 = x1 + W / slope; pts.append((x2, wt))
        pts.append((xr - 2, wt + (xr - 2 - x2) * slope))
    ray(f, pts, arrow_at=[0, 1] if not leaks else [0, 1])


def _opt_kuori(fid, label, air_leaks, clad_leaks):
    f = Fig(fid, 340, label, width=400, size=26)
    _fibre_panel(f, 8, r"n_2 = 1{,}00\ (\text{ilma})", air_leaks, False)
    _fibre_panel(f, 188, r"n_2 = 1{,}46\ (\text{kuorilasi})", clad_leaks, True)
    return f.svg()


_KUORI = "Kuva: sama lasikuidun ydin kahdesti, ylhäällä ilmassa ja alhaalla kuorilasin ympäröimänä. Valonsäde tulee kuitua kohti 30 asteen kulmassa akseliin nähden ja menee ytimeen. Vaihtoehto: "


def opt_kuori_air():
    return _opt_kuori("fy712-opt-air", _KUORI + "ilmassa säde heijastuu seinästä ja pysyy ytimessä, kuorilasin ympäröimänä säde menee ensimmäisessä osumakohdassa seinän läpi ulos.", False, True)


def opt_kuori_clad():
    return _opt_kuori("fy712-opt-clad", _KUORI + "ilmassa säde menee ensimmäisessä osumakohdassa seinän läpi ulos, kuorilasin ympäröimänä säde heijastuu seinästä ja pysyy ytimessä.", True, False)


def opt_kuori_both():
    return _opt_kuori("fy712-opt-both", _KUORI + "molemmissa säde heijastuu seinistä ja pysyy ytimessä.", False, False)


def opt_kuori_none():
    return _opt_kuori("fy712-opt-none", _KUORI + "molemmissa säde menee ensimmäisessä osumakohdassa seinän läpi ulos.", True, True)


# Bank task fy7-12-L2-08: a laser at the bottom of an aquarium hits the surface from below at 40,0° to the surface,
# 50,0° to the normal (critical angle 48,8°). Same base in every option (water below, air above, dashed normal, the
# blue incident ray); the options differ only in the outcome rays drawn: reflected 50,0° from the normal, refracted
# into the air at about 75° (schematic, thinner), along the surface (90°).
def _pick_vesi(fid, label, refl, refr, along=False):
    f = Fig(fid, 300, label, width=400, size=26)
    ys, hx, L = 150, 200, 120
    f.rect(8, ys, 384, 142, WATER_LIGHT)
    f.line(8, ys, 392, ys, INK, 2.5)
    f.line(hx, 40, hx, 270, MUTED, 1.5, "6 5")
    f.tex(20, 28, r"\text{ilma}", "start"); f.tex(20, 276, r"\text{vesi}", "start")
    s, c = math.sin(math.radians(50)), math.cos(math.radians(50))
    f.line(hx - L * s, ys + L * c, hx, ys, COLD, 4)
    f.path(f"M{n(hx)},{n(ys)} L{n(hx - 14 * s - 6 * c)},{n(ys + 14 * c - 6 * s)} L{n(hx - 14 * s + 6 * c)},{n(ys + 14 * c + 6 * s)} Z", COLD)
    ax_ = (hx - L * s * 0.5, ys + L * c * 0.5)
    if refl:
        ray(f, [(hx, ys), (hx + L * s, ys + L * c)], w=4, arrow_at=0)
    if refr:
        a = math.radians(75)
        ray(f, [(hx, ys), (hx + L * math.sin(a), ys - L * math.cos(a))], w=2.5, arrow_at=0)
    if along:
        ray(f, [(hx, ys), (hx + L, ys)], w=4, arrow_at=0)
    return f.svg()


_VESI = "Kuva: akvaarion vedenpinta ja pinnan normaali katkoviivana; ilma on pinnan yläpuolella ja vesi alapuolella. Sininen säde tulee alhaalta vasemmalta pintaan 50 asteen kulmassa normaaliin nähden. Vaihtoehto: "


def pick_vesi_part():
    return _pick_vesi("fy712-pick-part", _VESI + "pinnasta lähtee sekä heijastunut säde veteen että taittunut säde ilmaan.", True, True)


def pick_vesi_all():
    return _pick_vesi("fy712-pick-all", _VESI + "pinnasta lähtee vain heijastunut säde takaisin veteen.", True, False)


def pick_vesi_refr():
    return _pick_vesi("fy712-pick-refr", _VESI + "pinnasta lähtee vain taittunut säde ilmaan, heijastunutta sädettä ei ole.", False, True)


def pick_vesi_along():
    return _pick_vesi("fy712-pick-along", _VESI + "pinnasta lähtee vain yksi säde pitkin vedenpintaa.", False, False, True)


# --- teoriakuvat (docs/audits/2026-12-23-teoriakuvat/FY7) ---
def head(f, x, y, ang, color, s=12):
    """Nuolenpää kulmaan ang (asteina, 0 = oikealle, 90 = ylös)."""
    a = math.radians(ang); u = (math.cos(a), -math.sin(a)); p = (-u[1], u[0])
    tip = (x + u[0] * s, y + u[1] * s)
    b1 = (x - u[0] * s + p[0] * s * .8, y - u[1] * s + p[1] * s * .8)
    b2 = (x - u[0] * s - p[0] * s * .8, y - u[1] * s - p[1] * s * .8)
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in (tip, b1, b2)) + " Z", color)


ANGLE = "#7048e8"        # the angle of incidence in the bend


def kuitu():
    """fy7-12-L3-05: sinα = (R − a)/(R + a). Kuvassa ydin on suurennettu (R = 6a), joten kulma on kaaviomainen."""
    a, R = 34.0, 6 * 34.0
    Ro, Ri, cl = R + a, R - a, 14
    O = (230.0, 390.0)
    f = Fig("fy712-kuitu", 470, "Periaatekuva, ei mittakaavassa: ydin on suurennettu. Suora optinen kuitu tulee vasemmalta ja "
            "kääntyy alaspäin ympyränkaarena, jonka keskipiste on O ja akselin säde R; ytimen säde on a. Sisäreunaa pitkin "
            "akselin suuntaisesti tuleva säde jatkaa mutkan alussa suoraan ja osuu ulkoreunaan pisteessä P. Keskipisteestä "
            "O säteen alkukohtaan T piirretty jana R − a on kohtisuorassa sädettä vastaan, ja jana OP on R + a. Kulma α "
            "pisteessä P säteen ja janan PO välissä on tulokulma.")

    def pt(r, deg): t = math.radians(deg); return (O[0] + r * math.sin(t), O[1] - r * math.cos(t))

    def band(r_out, r_in, fill, stroke=None):
        d = (f"M20,{n(O[1] - r_out)} L{n(O[0])},{n(O[1] - r_out)} A{n(r_out)},{n(r_out)} 0 0 1 {n(O[0] + r_out)},{n(O[1])} "
             f"L{n(O[0] + r_in)},{n(O[1])} A{n(r_in)},{n(r_in)} 0 0 0 {n(O[0])},{n(O[1] - r_in)} L20,{n(O[1] - r_in)} Z")
        f.path(d, fill, stroke, 2)

    band(Ro + cl, Ri - cl, "#d9dde2", IRON)
    band(Ro, Ri, "#e3f1fc", COLD)
    T = (O[0], O[1] - Ri - 2)
    px = math.sqrt(Ro ** 2 - (Ri + 2) ** 2)
    P = (O[0] + px, T[1])
    nrm = ((P[0] - O[0]) / Ro, (P[1] - O[1]) / Ro)
    d = (1.0, 0.0); dn = d[0] * nrm[0] + d[1] * nrm[1]
    r2 = (d[0] - 2 * dn * nrm[0], d[1] - 2 * dn * nrm[1])
    Q = (P[0] + r2[0] * 62, P[1] + r2[1] * 62)
    assert Ri <= math.dist(Q, O) <= Ro + 1e-6, "heijastunut säde pysyy ytimessä"
    # kolmio O T P
    f.line(O[0], O[1], T[0], T[1], INK, 2.5, "8 5")
    f.line(O[0], O[1], P[0], P[1], INK, 2.5, "8 5")
    f.line(24, T[1], P[0], P[1], HOT, 4)
    head(f, 120, T[1], 0, HOT, 13)
    f.line(P[0], P[1], Q[0], Q[1], HOT, 4)
    head(f, P[0] + r2[0] * 40, P[1] + r2[1] * 40, math.degrees(math.atan2(-r2[1], r2[0])), HOT, 12)
    f.path(f"M{n(T[0])},{n(T[1] + 20)} L{n(T[0] + 20)},{n(T[1] + 20)} L{n(T[0] + 20)},{n(T[1])}", "none", INK, 2.5)
    a0 = 180.0; a1 = math.degrees(math.atan2(-(O[1] - P[1]), -(P[0] - O[0])))     # P:stä T:hen ja O:hon (näytön kulmat)
    r = 46
    u1 = (-1.0, 0.0); u2 = (-nrm[0], -nrm[1])
    s = (P[0] + u1[0] * r, P[1] + u1[1] * r); e = (P[0] + u2[0] * r, P[1] + u2[1] * r)
    f.path(f"M{n(s[0])},{n(s[1])} A{r},{r} 0 0 0 {n(e[0])},{n(e[1])}", "none", ANGLE, 3)
    mid = (u1[0] + u2[0], u1[1] + u2[1]); L = math.hypot(*mid)
    f.tex(P[0] + mid[0] / L * 66, P[1] + mid[1] / L * 66, r"\alpha", "middle", ANGLE)
    for p in (O, T, P): f.circle(p[0], p[1], 5, INK)
    f.tex(O[0] - 14, O[1] + 4, "O", "end")
    f.tex(T[0] - 12, T[1] - 22, "T", "end"); f.tex(P[0] + 12, P[1] - 16, "P", "start")
    f.tex(T[0] - 12, (O[1] + T[1]) / 2 + 10, r"R - a", "end")
    f.tex((O[0] + P[0]) / 2 + 30, (O[1] + P[1]) / 2 + 24, r"R + a", "start")
    # ytimen halkaisija ja kuori
    xa = 56
    f.arrow(xa, O[1] - R, xa, O[1] - Ro, INK, 2.5, 11); f.arrow(xa, O[1] - R, xa, O[1] - Ri, INK, 2.5, 11)
    f.tex(xa + 10, O[1] - R + 6, r"2a", "start", bg=True)
    f.tex(24, O[1] - Ro - cl - 24, r"\text{ydin}\ n_1", "start", COLD)
    f.tex(24, O[1] - Ri + cl + 24, r"\text{kuori}\ n_2", "start", IRON)
    f.tex(590, 446, r"\text{ydin suurennettu, kulma ei mittakaavassa}", "end", MUTED)
    return f.svg()


FIGURES = {"opt-kuori-air": opt_kuori_air, "opt-kuori-clad": opt_kuori_clad, "opt-kuori-both": opt_kuori_both, "opt-kuori-none": opt_kuori_none, "pick-vesi-part": pick_vesi_part, "pick-vesi-all": pick_vesi_all, "pick-vesi-refr": pick_vesi_refr, "pick-vesi-along": pick_vesi_along, "hero": hero, "water": water_rays, "fibre": fibre, "diamond": diamond, "graph": critical_graph, "scene": scene,
           "graph-curve": critical_curve,
           "kuitu": kuitu}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "opt-kuori-air": "safe: one option of ennuste-kuori (air: stays, cladding: leaks), no verdict",
    "opt-kuori-clad": "safe: one option of ennuste-kuori (air: leaks, cladding: stays), no verdict",
    "opt-kuori-both": "safe: one option of ennuste-kuori (both stay), no verdict",
    "opt-kuori-none": "safe: one option of ennuste-kuori (both leak), no verdict",
    "pick-vesi-part": "safe: one option of task fy7-12-L2-08 (part refracts, part reflects), no verdict",
    "pick-vesi-all": "safe: one option of task fy7-12-L2-08 (all reflects back into the water), no verdict",
    "pick-vesi-refr": "safe: one option of task fy7-12-L2-08 (all refracts, none reflects), no verdict",
    "pick-vesi-along": "safe: one option of task fy7-12-L2-08 (runs along the surface), no verdict",
    "water": "reveals: below α_r light refracts out, at α_r it grazes the surface, above α_r it reflects totally (water 48,8°)",
    "fibre": "reveals: the ray stays in the core by total reflection at the core–cladding boundary (n1 > n2)",
    "diamond": "reveals: at 38° a diamond (α_r 24,4°) reflects totally and a glass stone (α_r 41,8°) leaks",
    "graph": "reveals: the critical angle against air for water 48,8°, glass 41,8°, diamond 24,4°",
    "graph-curve": "safe: the curve and a fine grid only, no marked points; REUSE of graph for reading α_r from n1 or n1 from α_r",
    "kuitu": "reveals: in a bend sin α = (R − a) / (R + a) (task fy7-12-L3-05), solution only",
}
