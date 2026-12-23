"""LUONNOKSET (ei sivuilla): FY8:n teoriakuvat. `python FY8/draw.py` kirjoittaa SVG:t tähän kansioon."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, HOT_LIGHT, COLD, COLD_LIGHT, IRON, ALUMINIUM, GLASS, fi, n

CURRENT = "#7048e8"
GREEN = "#2b8a3e"


def add_poly(f, pts, color, w=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f.add('<polyline points="' + " ".join(f"{n(a)},{n(b)}" for a, b in pts)
          + f'" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/>')


def head(f, x, y, ang, color, s=11):
    a = math.radians(ang); u = (math.cos(a), -math.sin(a)); p = (-u[1], u[0])
    pts = [(x + u[0] * s, y + u[1] * s), (x - u[0] * s + p[0] * s * .8, y - u[1] * s + p[1] * s * .8),
           (x - u[0] * s - p[0] * s * .8, y - u[1] * s - p[1] * s * .8)]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", color)


def photon(f, x0, y0, x1, y1, color, lam=22.0, amp=8.0):
    """Aaltoviiva ja nuolenpää: fotoni. Pidempi lam = pienempi energia."""
    L = math.hypot(x1 - x0, y1 - y0); u = ((x1 - x0) / L, (y1 - y0) / L); p = (-u[1], u[0])
    end = L - 18
    cyc = max(1, round(end / lam)); l = end / cyc
    pts = []
    for i in range(int(end) + 1):
        s = min(i, end); o = amp * math.sin(2 * math.pi * s / l)
        pts.append((x0 + u[0] * s + p[0] * o, y0 + u[1] * s + p[1] * o))
    add_poly(f, pts + [(x0 + u[0] * end, y0 + u[1] * end)], color, 3)
    head(f, x1 - u[0] * 10, y1 - u[1] * 10, math.degrees(math.atan2(-u[1], u[0])), color)


def particle(f, x, y, sign):
    col, fill = (COLD, COLD_LIGHT) if sign == "-" else (HOT, HOT_LIGHT)
    f.circle(x, y, 13, fill, col, 3)
    f.line(x - 6, y, x + 6, y, INK, 3)
    if sign == "+": f.line(x, y - 6, x, y + 6, INK, 3)


def nucleus(f, x, y):
    for dx, dy, c in ((-9, -6, HOT_LIGHT), (8, -8, ALUMINIUM), (0, 2, HOT_LIGHT), (-8, 9, ALUMINIUM), (10, 7, HOT_LIGHT)):
        f.circle(x + dx, y + dy, 9, c, IRON, 2)


def pysaytys():
    """Valokenno vastajännitteellä ja (U, I)-kuvaaja kahdella valoteholla: sama −U_s, virta verrannollinen tehoon."""
    f = Fig("tk8-pysaytys", 800, "Ylhäällä valokenno: valo irrottaa katodista elektroneja, jotka lentävät anodille. Ulkoisessa "
            "piirissä on virtamittari ja säädettävä jännitelähde, jonka plusnapa on katodin puolella ja miinusnapa anodin "
            "puolella, joten jännite hidastaa elektroneja. Alhaalla periaatekuvaaja virrasta I jännitteen U funktiona samataajuisella valolla kahdella "
            "valoteholla. Kirkkaammalla valolla virta on kaksinkertainen, mutta kumpikin käyrä päättyy nollaan samassa "
            "kohdassa U = −U_s eli pysäytysjännitteellä. Kiihdyttävällä puolella lähteen navat on vaihdettu.")
    # valokenno
    f.add(f'<ellipse cx="300" cy="140" rx="190" ry="78" fill="{GLASS}" stroke="{IRON}" stroke-width="3"/>')
    f.rect(160, 92, 16, 96, ALUMINIUM, INK, 2.5, 4)     # katodi
    f.rect(424, 92, 16, 96, ALUMINIUM, INK, 2.5, 4)     # anodi
    photon(f, 284, 22, 180, 128, HEAT, 18, 6)
    for x, y in ((230, 120), (290, 160)):
        particle(f, x, y, "-"); f.arrow(x + 16, y, x + 64, y, COLD, 3, 12)
    f.tex(290, 26, r"\text{valo}", "start", HEAT)
    f.line(102, 140, 156, 140, MUTED, 1.5); f.line(444, 140, 498, 140, MUTED, 1.5)   # sanat putken ulkopuolelle
    f.tex(96, 140, r"\text{katodi}", "end")
    f.tex(504, 140, r"\text{anodi}", "start")
    f.tex(370, 118, r"e^-", "middle", COLD)
    # piiri
    yw = 290
    add_poly(f, [(168, 188), (168, yw), (196, yw)], INK, 3)
    f.circle(220, yw, 24, WHITE, INK, 3); f.tex(220, yw, r"\text{A}", "middle")
    add_poly(f, [(244, yw), (330, yw)], INK, 3)
    f.line(330, yw - 30, 330, yw + 30, INK, 3); f.line(350, yw - 15, 350, yw + 15, INK, 8)
    add_poly(f, [(350, yw), (432, yw), (432, 188)], INK, 3)
    f.arrow(308, yw + 34, 378, yw - 36, CURRENT, 3, 14)
    f.tex(318, yw - 34, "+", "end"); f.tex(366, yw + 26, "-", "start")
    f.tex(340, yw + 56, r"\text{säädettävä jännite}\ U", "middle")
    f.tex(196, yw + 56, r"\text{virta}\ I", "end")
    f.line(12, 372, 588, 372, RULE, 1.5, "6 6")
    # kuvaaja
    X = lambda u: 300 + u * 120          # u = U / U_s
    Y = lambda i: 720 - i * 140
    f.arrow(40, 720, 560, 720, INK, 2.5, 13); f.arrow(300, 721, 300, 392, INK, 2.5, 13)
    f.tex(568, 720, "U", "start"); f.tex(314, 398, "I", "start")

    def I(u, m):
        t = (u + 1) / 2.0
        return 0.0 if t <= 0 else m * (1 - (1 - min(t, 1)) ** 2)
    for m, w in ((2.0, 6), (1.0, 2.5)):              # yksi väri: sama taajuus, eri teho
        add_poly(f, [(X(-1 + i * 3 / 150), Y(I(-1 + i * 3 / 150, m))) for i in range(151)], HEAT, w)
    f.circle(X(-1), Y(0), 7, INK, WHITE, 2)
    f.line(X(-1), 720, X(-1), 732, INK, 2.5)
    f.tex(X(-1), 752, r"-U_\text{s}", "middle")
    f.tex(312, 746, "0", "start")
    f.tex(X(1.9), Y(2) - 24, r"\text{kirkas valo}", "end", INK)
    f.tex(X(1.9), Y(1) - 24, r"\text{himmeä valo}", "end", INK)
    f.tex(40, 752, r"\text{hidastava}", "start", MUTED)
    f.tex(560, 752, r"\text{kiihdyttävä}", "end", MUTED)
    f.tex(40, 640, r"\text{sama}\ -U_\text{s}", "start")
    f.line(100, 658, X(-1) - 6, 712, INK, 1.5)
    f.h = 776
    return f.svg()


def vuorovaikutukset():
    f = Fig("tk8-fotoni", 700, "Kolme tapaa, joilla fotoni vuorovaikuttaa aineen kanssa, allekkain; periaatekuvat. "
            "Valosähköisessä absorptiossa fotoni tulee atomin elektroniin, häviää kokonaan, ja elektroni lähtee. Comptonin "
            "sironnassa fotoni tulee elektroniin, elektroni lähtee yhteen suuntaan ja pienempienerginen, pidempiaaltoinen "
            "fotoni toiseen. Parinmuodostuksessa fotoni tulee ytimen lähelle ja muuttuu elektroniksi ja positroniksi; "
            "fotonin energian on oltava vähintään 1,022 MeV.")

    def title(y, t): f.tex(12, y, t, "start")

    title(20, r"\text{Valosähköinen absorptio}")
    f.circle(300, 122, 58, "#f0f1f3", IRON, 2); nucleus(f, 300, 122)
    photon(f, 24, 84, 328, 84, HEAT)
    particle(f, 344, 84, "-"); f.arrow(358, 72, 460, 30 + 8, COLD, 4, 15)
    f.tex(24, 56, r"\text{fotoni}", "start", HEAT)
    f.tex(470, 50, r"e^-", "start", COLD)
    f.tex(400, 158, r"\text{fotoni häviää}", "start", MUTED)
    f.line(12, 208, 588, 208, RULE, 1.5, "6 6")

    title(236, r"\text{Comptonin sironta}")
    photon(f, 24, 340, 282, 340, HEAT)
    particle(f, 300, 340, "-")
    f.arrow(312, 350, 430, 408, COLD, 4, 15)
    photon(f, 310, 328, 480, 260, HEAT, 38)
    f.tex(24, 310, r"\text{fotoni}", "start", HEAT)
    f.tex(438, 420, r"e^-", "start", COLD)
    f.tex(590, 236, r"\text{pienempienerginen fotoni}", "end", HEAT)
    f.line(12, 448, 588, 448, RULE, 1.5, "6 6")

    title(476, r"\text{Parinmuodostus}")
    nucleus(f, 300, 590)
    photon(f, 24, 568, 286, 568, HEAT)
    f.arrow(296, 566, 440, 512, COLD, 4, 15); particle(f, 458, 505, "-")
    f.arrow(318, 576, 440, 634, HOT, 4, 15); particle(f, 458, 643, "+")
    f.tex(24, 536, r"\text{fotoni}", "start", HEAT)
    f.tex(480, 505, r"e^-", "start", COLD); f.tex(480, 643, r"e^+", "start", HOT)
    f.tex(300, 626, r"\text{ydin}", "middle", IRON)
    f.tex(24, 676, r"E \geq 2 m_\text{e} c^2 = 1{,}022\,\text{MeV}", "start")
    return f.svg()


C = 2.998e8
PTS = [(C / (l * 1e-9) / 1e14, u) for l, u in ((625, 1.91), (590, 2.07), (525, 2.31), (470, 2.62), (430, 2.84))]
STEEP = ((5.08, 2.02), (6.97, 2.89))
SHALLOW = ((4.80, 1.96), (6.38, 2.57))


def line_of(p):
    (x0, y0), (x1, y1) = p
    k = (y1 - y0) / (x1 - x0)
    return k, y0 - k * x0


def suorat():
    """fy8-k2 c: jyrkin ja loivin suora. Akselin leikkaukset −0,32 V ja +0,11 V."""
    (k1, b1), (k2, b2) = line_of(STEEP), line_of(SHALLOW)
    assert round(b1, 2) == -0.32 and round(b2, 2) == 0.11
    for fr, u in PTS:                     # kumpikin kulkee virhepalkkien sisällä (pyöristysvara 0,006 V)
        for k, b in ((k1, b1), (k2, b2)): assert abs(k * fr + b - u) <= 0.056, (fr, k * fr + b - u)
    f = Fig("tk8-suorat", 950, "Kaksi kuvaajaa LEDien kynnysjännitteestä taajuuden funktiona, mittakaavassa. Ylempi näyttää "
            "mittausalueen: viisi pistettä virhepalkkeineen plus miinus 0,05 volttia sekä jyrkin ja loivin suora, jotka "
            "kulkevat kaikkien palkkien sisällä. Alemmassa suorat on jatkettu katkoviivoina pystyakselille taajuuteen nolla: "
            "jyrkin leikkaa akselin kohdassa −0,32 volttia ja loivin kohdassa +0,11 volttia, joten origo on niiden välissä.")
    f.tex(12, 16, r"\text{Mittausalue}", "start")
    up = Axes(f, (100, 430), (540, 100), x=(4.5, 7.2), y=(1.7, 3.0), xticks=[4.5, 5.0, 5.5, 6.0, 6.5, 7.0],
              yticks=[1.8, 2.2, 2.6, 3.0], xlabel="", ylabel=r"U_\text{k}\ (\text{V})", origin_label=False,
              yfmt=lambda v: fi(v, 1), xfmt=lambda v: fi(v, 1))
    for k, b, col in ((k1, b1, HOT), (k2, b2, COLD)):
        up.line([(4.65, k * 4.65 + b), (7.1, k * 7.1 + b)], col, 2.5)
    for fr, u in PTS:
        f.line(up.X(fr), up.Y(u - .05), up.X(fr), up.Y(u + .05), INK, 2.5)
        for d in (-.05, .05): f.line(up.X(fr) - 7, up.Y(u + d), up.X(fr) + 7, up.Y(u + d), INK, 2.5)
        up.point(fr, u, INK, 5)
    f.tex(up.X(5.9), up.Y(2.78), r"\text{jyrkin}", "end", HOT, bg=True)
    f.tex(up.X(6.35), up.Y(2.28), r"\text{loivin}", "start", COLD, bg=True)
    f.tex(590, 484, r"f\ (10^{14}\,\text{Hz})", "end")
    f.line(12, 508, 588, 508, RULE, 1.5, "6 6")
    f.tex(12, 534, r"\text{Jatkettuina pystyakselille}", "start")
    lo = Axes(f, (100, 856), (540, 616), x=(0, 7.2), y=(-0.6, 3.0), xticks=[0, 2, 4, 6], yticks=[1, 2, 3],
              xlabel="", ylabel=r"U_\text{k}\ (\text{V})", origin_label=False, x_at=0, ticks_below=True)
    for k, b, col in ((k1, b1, HOT), (k2, b2, COLD)):
        lo.line([(0, b), (4.65, k * 4.65 + b)], col, 2.5, "9 7")
        lo.line([(4.65, k * 4.65 + b), (7.0, k * 7.0 + b)], col, 3)
        lo.point(0, b, col, 7)
    f.tex(lo.x0 - 14, lo.Y(0), "0", "end")
    f.tex(lo.x0 + 26, lo.Y(b2) - 40, r"+0{,}11\,\text{V}", "start", COLD, bg=True)
    f.line(lo.x0 + 36, lo.Y(b2) - 26, lo.x0 + 5, lo.Y(b2) - 5, COLD, 1.5)
    f.tex(lo.x0 + 28, lo.Y(b1) + 14, r"-0{,}32\,\text{V}", "start", HOT, bg=True)
    f.tex(590, lo.y0 + 58, r"f\ (10^{14}\,\text{Hz})", "end")
    return f.svg()


def liikemaarat():
    """fy8-4-L3-05 b: p = 9,32, p' = 8,86 (·10⁻²⁴), θ = 120°; p_e = p − p' = 15,75."""
    p, q, th = 6.626e-34 / 0.07110e-9 / 1e-24, 6.626e-34 / 0.07476e-9 / 1e-24, 120.0
    pe = math.sqrt(p * p + q * q - 2 * p * q * math.cos(math.radians(th)))
    assert round(p, 2) == 9.32 and round(q, 2) == 8.86 and round(pe, 1) == 15.7
    k = 30.0
    O = (270.0, 320.0)
    P = (O[0] + p * k, O[1])
    Q = (O[0] + q * k * math.cos(math.radians(th)), O[1] - q * k * math.sin(math.radians(th)))
    assert abs(math.dist(P, Q) - pe * k) < 1e-6
    f = Fig("tk8-kolmio", 500, "Liikemäärien vektorikolmio mittakaavassa. Tulevan fotonin liikemäärä p osoittaa pisteestä "
            "oikealle. Sironneen fotonin liikemäärä p' lähtee samasta pisteestä 120 asteen kulmassa ylös vasemmalle. "
            "Elektronin liikemäärä p_e piirretään vektorin p' kärjestä vektorin p kärkeen, koska p = p' + p_e; se on "
            "kolmion pisin sivu ja osoittaa oikealle alas.")
    f.line(O[0], O[1], 60, O[1], MUTED, 1.5, "6 5")
    f.arrow(O[0], O[1], P[0], P[1], HEAT, 5, 18)
    f.arrow(O[0], O[1], Q[0], Q[1], CURRENT, 5, 18)
    f.arrow(Q[0], Q[1], P[0], P[1], COLD, 5, 18)
    r = 56
    f.path(f"M{n(O[0] + r)},{n(O[1])} A{r},{r} 0 0 0 {n(O[0] - r / 2)},{n(O[1] - r * math.sin(math.radians(60)))}", "none", INK, 2)
    f.tex(O[0] + 68, O[1] - 28, r"\theta = 120^\circ", "start")
    f.circle(O[0], O[1], 6, INK)
    f.tex((O[0] + P[0]) / 2, O[1] + 30, r"\overline{p}", "middle", HEAT)
    f.tex((O[0] + Q[0]) / 2 - 16, (O[1] + Q[1]) / 2 + 6, r"\overline{p}'", "end", CURRENT)
    f.tex((Q[0] + P[0]) / 2 + 14, (Q[1] + P[1]) / 2 - 22, r"\overline{p}_\text{e}", "start", COLD)
    f.tex(20, 396, r"p = 9{,}32 \cdot 10^{-24}\,\text{kg}\cdot\text{m/s}", "start", HEAT)
    f.tex(20, 432, r"p' = 8{,}86 \cdot 10^{-24}\,\text{kg}\cdot\text{m/s}", "start", CURRENT)
    f.tex(20, 468, r"p_\text{e} = 15{,}7 \cdot 10^{-24}\,\text{kg}\cdot\text{m/s}", "start", COLD)
    return f.svg()


def gm_putki():
    """fy8-s3 b: etäisyys r lähteestä ikkunaan, d ikkunasta teholliseen havaintokohtaan. d:n arvoa ei näytetä."""
    f = Fig("tk8-gm", 368, "Periaatekuva, ei mittakaavassa. Vasemmalla pieni cesium-137-lähde, oikealla GM-putki, jonka "
            "vasemmassa päässä on ikkuna. Säteily leviää lähteestä ja osuu ikkunaan. Havaitseminen tapahtuu keskimäärin "
            "putken sisällä, tehollisessa havaintokohdassa ikkunan takana. Mittanauha näyttää etäisyyden r lähteestä ikkunaan, "
            "etäisyyden d ikkunasta havaintokohtaan ja niiden summan r + d.")
    sx, wx, ex, y = 80.0, 320.0, 420.0, 130.0
    for dy in (-60, -30, 0, 30, 60):
        k = 1.0
        x1, y1 = sx + (wx - sx) * k, y + dy * .9
        ang = math.atan2(y1 - y, x1 - sx)
        f.arrow(sx + 26 * math.cos(ang), y + 26 * math.sin(ang), sx + 232 * math.cos(ang), y + 232 * math.sin(ang), HEAT, 2.5, 12)
    f.circle(sx, y, 20, "#ffe3c4", HEAT, 3); f.circle(sx, y, 6, HOT)
    f.rect(wx, y - 62, 240, 124, "#e9ecef", INK, 3, 10)
    f.line(wx, y - 56, wx, y + 56, COLD, 8)
    f.line(wx + 20, y, wx + 230, y, IRON, 4)
    f.circle(ex, y, 10, CURRENT, WHITE, 2)
    f.tex(sx, 40, r"\text{lähde}", "middle")
    f.tex(wx, 40, r"\text{ikkuna}", "middle", COLD)
    f.tex(470, 40, r"\text{GM-putki}", "middle")
    f.tex(ex + 4, y - 34, r"\text{havaintokohta}", "middle", CURRENT, bg=True)

    def dim(x1, x2, yy, lab, col=INK):
        f.line(x1, yy, x2, yy, col, 2.5)
        for x in (x1, x2): f.line(x, yy - 9, x, yy + 9, col, 2.5)
        f.tex((x1 + x2) / 2, yy - 18, lab, "middle", col)
    f.tex(590, 346, r"\text{ei mittakaavassa}", "end", MUTED)
    for x in (sx, wx, ex): f.line(x, y + 24 if x != wx else y + 62, x, 318 if x != wx else 250, MUTED, 1.5, "5 5")
    dim(sx, wx, 248, "r"); dim(wx, ex, 248, "d", CURRENT)
    dim(sx, ex, 316, r"r + d", CURRENT)
    return f.svg()


FIGURES = {"pysaytys": pysaytys, "vuorovaikutukset": vuorovaikutukset, "suorat": suorat, "liikemaarat": liikemaarat,
           "gm-putki": gm_putki}
if __name__ == "__main__":
    for k, fn in FIGURES.items():
        (HERE / f"{k}.svg").write_text(fn() + "\n"); print(k)
