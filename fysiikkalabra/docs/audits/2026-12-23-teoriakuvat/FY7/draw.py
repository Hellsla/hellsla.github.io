"""LUONNOKSET (ei sivuilla): FY7:n teoriakuvat. `python FY7/draw.py` kirjoittaa SVG:t tähän kansioon."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from figlib import Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, COLD, COLD_LIGHT, IRON, ALUMINIUM, COPPER, GLASS, fi, n

CURRENT = "#7048e8"
GREEN = "#2b8a3e"


def add(a, b): return (a[0] + b[0], a[1] + b[1])


def cross_mark(f, x, y, r=8, color=MUTED, w=3):
    f.line(x - r, y - r, x + r, y + r, color, w); f.line(x - r, y + r, x + r, y - r, color, w)


def dot_mark(f, x, y, color):
    f.circle(x, y, 12, WHITE, color, 2.5); f.circle(x, y, 4, color)


def poly(f, pts, color, w, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.add('<polyline points="' + " ".join(f"{n(a)},{n(b)}" for a, b in pts)
          + f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')


def head(f, x, y, ang, color, s=12):
    """Nuolenpää kulmaan ang (asteina, 0 = oikealle, 90 = ylös)."""
    a = math.radians(ang); u = (math.cos(a), -math.sin(a)); p = (-u[1], u[0])
    tip = (x + u[0] * s, y + u[1] * s)
    b1 = (x - u[0] * s + p[0] * s * .8, y - u[1] * s + p[1] * s * .8)
    b2 = (x - u[0] * s - p[0] * s * .8, y - u[1] * s - p[1] * s * .8)
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in (tip, b1, b2)) + " Z", color)


def induktio():
    """Kiskot, vastus vasemmalla, tanko liikkuu oikealle, B sisään. v × B = x̂ × (−ẑ) = +ŷ: virta tangossa ylös,
    eli vastapäivään; F = I L × B = ŷ × (−ẑ) = −x̂: voima vasemmalle. Induktiovirran kenttä ulos (oikean käden sääntö)."""
    f = Fig("tk7-induktio", 880, "Kolme kuvaa allekkain. Kussakin vaakasuorat kiskot, joiden vasemmat päät yhdistää vastus, ja "
            "kiskoilla oikealle liukuva tanko; magneettikenttä B osoittaa paperiin sisään. Ensimmäisessä silmukan ala kasvaa, "
            "joten vuo paperiin sisään kasvaa. Toisessa induktiovirran kenttä osoittaa silmukan sisällä paperista ulos ja "
            "vastustaa vuon kasvua. Kolmannessa virta kiertää silmukassa vastapäivään eli kulkee tangossa ylöspäin, ja tankoon "
            "vaikuttaa voima vasemmalle, liikettä vastaan.")

    def panel(y0, step):
        top, bot, xl, xr = y0 + 76, y0 + 206, 90, 390
        f.rect(xl, top, xr - xl, bot - top, "#e7f0fb" if step != 2 else "#f0ecfd", None)
        for x in (150, 240, 330, 490, 550):
            for y in (top + 34, bot - 34):
                if step == 3 and x in (240, 330): continue
                cross_mark(f, x, y, color=MUTED)
        if step == 2:
            for x in (150, 240, 330):
                for y in (top + 34, bot - 34): dot_mark(f, x + 38, y, CURRENT)
        f.line(xl, top, 580, top, INK, 4); f.line(xl, bot, 580, bot, INK, 4)
        f.line(xl, top, xl, bot, INK, 4)
        f.rect(xl - 13, y0 + 111, 26, 60, WHITE, INK, 3)
        f.tex(xl - 22, y0 + 141, "R", "end")
        f.rect(xr - 7, top - 14, 14, bot - top + 28, ALUMINIUM, INK, 2.5, 3)

    f.tex(12, 18, r"1.\ \text{Vuo sisään kasvaa}", "start")
    panel(0, 1)
    f.arrow(397, 141, 448, 141, COLD, 5, 18); f.tex(452, 141, r"\overline{v}", "start", COLD, bg=True)
    cross_mark(f, 24, 56, color=MUTED); f.tex(40, 56, r"\overline{B}\ \text{sisään}", "start", MUTED)
    f.tex(240, 141, r"\Phi\ \text{kasvaa}", "middle")
    f.line(12, 234, 588, 234, RULE, 1.5, "6 6")

    f.tex(12, 268, r"2.\ \text{Induktiovirran kenttä vastustaa}", "start")
    panel(250, 2)
    f.arrow(397, 391, 448, 391, COLD, 5, 18); f.tex(452, 391, r"\overline{v}", "start", COLD, bg=True)
    dot_mark(f, 24, 306, CURRENT); f.tex(44, 306, r"\overline{B}_\text{ind}\ \text{ulos}", "start", CURRENT)
    f.line(12, 484, 588, 484, RULE, 1.5, "6 6")

    f.tex(12, 518, r"3.\ \text{Virta vastapäivään, voima vasemmalle}", "start")
    y0 = 500
    panel(y0, 3)
    top, bot, xl, xr = y0 + 76, y0 + 206, 90, 390
    head(f, 240, top, 180, CURRENT, 14)          # ylhäällä vasemmalle
    head(f, 240, bot, 0, CURRENT, 14)            # alhaalla oikealle
    head(f, xl, bot - 16, 270, CURRENT, 14)      # vasemmalla alas
    head(f, xr, y0 + 100, 90, CURRENT, 14)       # tangossa ylös
    f.tex(240, top + 24, r"I", "middle", CURRENT)
    f.arrow(397, y0 + 122, 448, y0 + 122, COLD, 5, 18); f.tex(452, y0 + 122, r"\overline{v}", "start", COLD, bg=True)
    f.arrow(383, y0 + 160, 282, y0 + 160, HOT, 6, 20); f.tex(276, y0 + 160, r"\overline{F}", "end", HOT, bg=True)
    f.tex(300, 750, r"\text{Virta: oikea käsi, koukistetut sormet}", "middle", MUTED)
    f.tex(300, 790, r"\text{Voima: oikea käsi ojennettuna}", "middle", MUTED)
    f.h = 816
    return f.svg()


def polarisaattorit(ratkaisu=False):
    """Kalvot 0°, vino, 90° (0° = pystysuora). Teoriaversiossa ei kulmaa eikä osuuksia (ne ovat tehtävien fy7-15-L3-01 ja -04
    vastauksia); ratkaisuversiossa 45°: E1, E1·cos45, E1·cos²45 eli intensiteetit 1/2, 1/4, 1/8."""
    A = 56.0
    mid = 45 if ratkaisu else 30
    alku = ("Valo katsottuna etenemissuuntaan, ihanteelliset kalvot; polarisoituneen valon sähkökentän vektorit mittakaavassa. "
            "Polarisoimattoman valon intensiteetti on I0, ja sen sähkökenttä värähtelee kaikkiin kohtisuoriin suuntiin. "
            "Ensimmäisen kalvon (0 astetta, pystysuora) jälkeen kenttä värähtelee pystysuoraan ja intensiteetti on puolet I0:sta. ")
    loppu = ("Toisen kalvon (45 astetta) jälkeen kenttä on vinossa ja lyhyempi, intensiteetti neljännes. Kolmannen kalvon "
             "(90 astetta, vaakasuora) jälkeen kenttä on vaakasuora ja vielä lyhyempi, intensiteetti kahdeksasosa."
             if ratkaisu else
             "Toisen, vinon kalvon jälkeen kenttä on kalvon suuntainen ja lyhyempi. Kolmannen kalvon (vaakasuora) jälkeen kenttä "
             "on vaakasuora ja vielä lyhyempi, mutta valoa pääsee yhä läpi.")
    f = Fig("tk7-polar-r" if ratkaisu else "tk7-polar", 720, alku + loppu + " Ilman keskimmäistä kalvoa mitään ei pääsisi läpi.")

    def dbl(cx, cy, ang, L, color=INK, w=4):
        a = math.radians(ang); dx, dy = math.sin(a) * L, -math.cos(a) * L   # kulma pystysuorasta
        f.arrow(cx, cy, cx + dx, cy + dy, color, w, 13); f.arrow(cx, cy, cx - dx, cy - dy, color, w, 13)

    def disc(cx, cy, ang):
        f.circle(cx, cy, 58, COLD_LIGHT, IRON, 3)
        a = math.radians(ang); u = (math.sin(a), -math.cos(a)); p = (-u[1], u[0])
        for k in range(-3, 4):
            o = k * 15; h = math.sqrt(58 ** 2 - o ** 2) - 4
            f.line(cx + p[0] * o - u[0] * h, cy + p[1] * o - u[1] * h, cx + p[0] * o + u[0] * h, cy + p[1] * o + u[1] * h, MUTED, 2)
        dbl(cx, cy, ang, 46, INK, 4)

    def field(cx, cy): f.circle(cx, cy, 68, WHITE, RULE, 2)

    f.tex(150, 18, r"\text{kalvo}", "middle", MUTED); f.tex(430, 18, r"\text{valo kalvon jälkeen}", "middle", MUTED)
    field(430, 108)
    for ang in (0, 45, 90, 135): dbl(430, 108, ang, A, INK, 3)
    f.tex(150, 90, r"\text{polarisoimaton}", "middle"); f.tex(150, 126, r"\text{valo}", "middle")
    f.tex(550, 108, r"I_0", "middle")
    ys = [270, 440, 610]
    angs = [0, mid, 90]
    amps = [A, A * math.cos(math.radians(mid)), A * math.cos(math.radians(mid)) * math.sin(math.radians(mid))]
    labs = ([r"\tfrac{1}{2} I_0", r"\tfrac{1}{4} I_0", r"\tfrac{1}{8} I_0"] if ratkaisu else
            [r"\tfrac{1}{2} I_0", r"I_2", r"I_3"])
    for i, (y, ang, amp, lab) in enumerate(zip(ys, angs, amps, labs)):
        f.arrow(430, y - 100, 430, y - 72, MUTED, 4, 16)
        disc(150, y, ang); f.tex(36, y, r"\text{vino}" if i == 1 and not ratkaisu else rf"{ang}^\circ", "middle")
        f.arrow(232, y, 340, y, MUTED, 4, 16)
        field(430, y)
        if i:                                                   # edellinen kenttä katkoviivana ja sen projektio
            prev, pang = amps[i - 1], angs[i - 1]
            pa, a = math.radians(pang), math.radians(ang)
            tip = (430 + math.sin(pa) * prev, y - math.cos(pa) * prev)
            new = (430 + math.sin(a) * amp, y - math.cos(a) * amp)
            f.line(430, y, tip[0], tip[1], MUTED, 2.5, "6 4")
            f.line(tip[0], tip[1], new[0], new[1], CURRENT, 2, "3 4")
        dbl(430, y, ang, amp, COLD, 5)
        f.tex(550, y, lab, "middle")
    f.tex(300, 700, r"\text{katkoviiva: kentän suunta ennen kalvoa}", "middle", MUTED)
    if not ratkaisu:
        f.tex(300, 736, r"I_3 < I_2 < \tfrac{1}{2} I_0", "middle")
        f.h = 756
    return f.svg()


def kuitu():
    """fy7-12-L3-05: sinα = (R − a)/(R + a). Kuvassa ydin on suurennettu (R = 6a), joten kulma on kaaviomainen."""
    a, R = 34.0, 6 * 34.0
    Ro, Ri, cl = R + a, R - a, 14
    O = (230.0, 390.0)
    f = Fig("tk7-kuitu", 470, "Periaatekuva, ei mittakaavassa: ydin on suurennettu. Suora optinen kuitu tulee vasemmalta ja "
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
    f.path(f"M{n(s[0])},{n(s[1])} A{r},{r} 0 0 0 {n(e[0])},{n(e[1])}", "none", CURRENT, 3)
    mid = (u1[0] + u2[0], u1[1] + u2[1]); L = math.hypot(*mid)
    f.tex(P[0] + mid[0] / L * 66, P[1] + mid[1] / L * 66, r"\alpha", "middle", CURRENT)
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


def syklotroni():
    """Positiivinen hiukkanen, B paperista ulos → v × B kääntää myötäpäivään. Raossa E kiihdyttää; säde r_n = r_1·√n."""
    r1, g, cx, cy, Rd = 50.0, 40.0, 300.0, 300.0, 196.0
    rs = [r1 * math.sqrt(k) for k in range(1, 7)]
    ys = [0.0]
    for k, r in enumerate(rs): ys.append(ys[-1] + (2 * r if k % 2 == 0 else -2 * r))
    shift = cy - (min(ys) + max(ys)) / 2
    ys = [y + shift for y in ys]
    f = Fig("tk7-syklotroni", 620, "Periaatekuva ylhäältä, ei mittakaavassa. Kaksi puoliympyrän muotoista D-elektrodia, joiden "
            "välissä on rako. Magneettikenttä osoittaa paperista ulos. Positiivinen hiukkanen lähtee raon vasemmasta reunasta läheltä keskustaa ja kiertää "
            "myötäpäivään puoliympyrä kerrallaan: oikeassa D:ssä ylhäältä alas, vasemmassa alhaalta ylös. Jokaisella raon "
            "ylityksellä sähkökenttä kasvattaa sen vauhtia, joten puoliympyrän säde kasvaa. Raon sähkökentän suunta vaihtuu "
            "puolen kierroksen välein; kuvassa kenttä osoittaa oikealle.")
    xl, xr = cx - g / 2, cx + g / 2
    for x, sweep in ((xr, 1), (xl, 0)):
        f.path(f"M{n(x)},{n(cy - Rd)} A{Rd:g},{Rd:g} 0 0 {sweep} {n(x)},{n(cy + Rd)} Z", "#eef0f2", IRON, 3)
    for x in (cx - 160, cx - 80, cx + 80, cx + 160):
        for y in (cy - 80, cy + 40, cy + 120):
            if math.hypot(x - cx, y - cy) < Rd - 12:
                f.circle(x, y, 8, WHITE, MUTED, 2); f.circle(x, y, 3, MUTED)
    f.arrow(xl + 2, cy - 160, xr - 2, cy - 160, CURRENT, 3.5, 13)
    f.arrow(xl + 2, cy + 160, xr - 2, cy + 160, CURRENT, 3.5, 13)
    # rata: vuorotellen rako ja puoliympyrä
    x = xl
    pts_path = f"M{n(xl)},{n(ys[0])}"
    for k, r in enumerate(rs):
        a, b = (xl, xr) if k % 2 == 0 else (xr, xl)
        pts_path += f" L{n(b)},{n(ys[k])} A{r:.1f},{r:.1f} 0 0 1 {n(b)},{n(ys[k + 1])}"
    pts_path += f" L{n(xr)},{n(ys[6])}"
    f.path(pts_path, "none", HOT, 3.5)
    head(f, xr - 8, ys[6], 0, HOT, 11)
    for k in (0, 2, 4):
        head(f, xr + rs[k], (ys[k] + ys[k + 1]) / 2, 270, HOT, 12)
    for k in (1, 3, 5):
        head(f, xl - rs[k], (ys[k] + ys[k + 1]) / 2, 90, HOT, 12)
    f.circle(xl, ys[0], 10, HOT, INK, 2)
    f.line(xl - 5, ys[0], xl + 5, ys[0], WHITE, 3); f.line(xl, ys[0] - 5, xl, ys[0] + 5, WHITE, 3)
    # vaihtojännite
    f.line(cx - 80, cy + Rd * math.cos(math.asin((80 - g / 2) / Rd)), cx - 80, 550, INK, 3)
    f.line(cx + 80, cy + Rd * math.cos(math.asin((80 - g / 2) / Rd)), cx + 80, 550, INK, 3)
    f.line(cx - 80, 550, cx - 26, 550, INK, 3); f.line(cx + 26, 550, cx + 80, 550, INK, 3)
    f.circle(cx, 550, 26, WHITE, INK, 3)
    f.path(f"M{n(cx - 15)},550 q8,-16 15,0 t15,0", "none", INK, 3)
    f.tex(cx, 600, r"\text{vaihtojännite}", "middle")
    f.tex(cx, 30, r"\overline{E}\ \text{raossa vaihtaa suuntaa}", "middle", CURRENT)
    f.line(cx, 46, cx, cy - 168, CURRENT, 1.5)
    f.tex(104, 72, r"\text{D-elektrodi}", "middle")
    f.circle(470, 72, 9, WHITE, MUTED, 2); f.circle(470, 72, 3.5, MUTED)
    f.tex(486, 72, r"\overline{B}\ \text{ulos}", "start", MUTED)
    f.tex(xl - 16, ys[0] - 20, r"q > 0", "end", HOT, bg=True)
    return f.svg()


def ilmakiila():
    """fy7-14-L3-05: asetelma. Korkeus liioiteltu; aallon kääntymistä ei merkitä (se on tehtävän a-kohta)."""
    f = Fig("tk7-kiila", 450, "Sivukuva, korkeus liioiteltu. Kaksi lasilevyä: alempi vaakasuora ja ylempi hieman vino. Vasemmassa "
            "reunassa levyt koskettavat toisiaan koskettumisviivalla, ja oikeassa reunassa niiden välissä on folio, jonka paksuus "
            "on D, etäisyydellä L koskettumisviivasta. Väliin jää ilmakiila. Valo tulee ylhäältä; yksi osa heijastuu ilmakerroksen "
            "yläpinnasta (säde 1) ja toinen alapinnasta (säde 2). Ilmakerroksen paksuus säteiden kohdalla on d.")
    x0, xf = 60.0, 520.0
    yb, h = 320.0, 84.0
    top = lambda x: yb - h * (x - x0) / (xf - x0)        # ylemmän levyn alapinta
    f.rect(30, yb, 540, 52, GLASS, COLD, 2.5)
    f.path(f"M{n(x0)},{n(yb)} L{n(xf + 30)},{n(top(xf + 30))} L{n(xf + 30)},{n(top(xf + 30) - 52)} L{n(x0)},{n(yb - 52)} Z", GLASS, COLD, 2.5)
    f.rect(xf, top(xf), 14, yb - top(xf), ALUMINIUM, INK, 2.5)
    xs = 300.0
    f.arrow(xs, 30, xs, top(xs) - 66, INK, 3.5, 14)
    f.line(xs, top(xs) - 66, xs, yb, INK, 3.5)
    f.arrow(xs + 22, top(xs + 22), xs + 22, 52, COLD, 3.5, 14)
    f.arrow(xs + 46, yb, xs + 46, 52, HOT, 3.5, 14)
    for x, y in ((xs, top(xs)), (xs, yb), (xs + 22, top(xs + 22)), (xs + 46, yb)): f.circle(x, y, 4.5, INK)
    f.tex(xs - 12, 40, r"\text{valo}", "end")
    f.tex(xs + 22, 30, "1", "middle", COLD); f.tex(xs + 46, 30, "2", "middle", HOT)
    xd = 280.0
    f.arrow(xd, (top(xd) + yb) / 2, xd, top(xd), INK, 2, 9); f.arrow(xd, (top(xd) + yb) / 2, xd, yb, INK, 2, 9)
    f.tex(xd - 10, (top(xd) + yb) / 2, "d", "end")
    f.tex(400, (top(400) + yb) / 2 + 4, r"\text{ilma}", "middle")
    f.tex(150, top(150) - 26, r"\text{lasi}", "middle", COLD)
    f.tex(150, yb + 26, r"\text{lasi}", "middle", COLD)
    f.tex(xf + 22, (top(xf) + yb) / 2 - 8, "D", "start")
    f.tex(590, yb + 82, r"\text{folio}", "end")
    f.line(568, yb + 66, xf + 12, yb - 12, INK, 1.5)
    f.line(x0, yb - 2, x0, yb + 108, MUTED, 2, "6 5"); f.line(xf, yb + 52, xf, yb + 108, MUTED, 2, "6 5")
    f.arrow((x0 + xf) / 2, yb + 98, x0, yb + 98, INK, 2, 10); f.arrow((x0 + xf) / 2, yb + 98, xf, yb + 98, INK, 2, 10)
    f.tex((x0 + xf) / 2, yb + 76, "L", "middle", bg=True)
    f.tex(20, 180, r"\text{koskettumisviiva}", "start")
    f.line(70, 198, x0, yb - 56, INK, 1.5)
    return f.svg()


FIGURES = {"induktio": induktio, "polarisaattorit": polarisaattorit, "kuitu": kuitu, "syklotroni": syklotroni,
           "polarisaattorit-ratkaisu": lambda: polarisaattorit(True), "ilmakiila": ilmakiila}
if __name__ == "__main__":
    for k, fn in FIGURES.items():
        (HERE / f"{k}.svg").write_text(fn() + "\n"); print(k)
