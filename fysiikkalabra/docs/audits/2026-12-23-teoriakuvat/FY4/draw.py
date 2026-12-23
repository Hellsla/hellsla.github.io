"""LUONNOKSET (ei sivuilla): FY4:n teoriakuvat. `python FY4/draw.py` kirjoittaa SVG:t tähän kansioon."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, SAND, GRAIN, GLASS, WATER, WATER_LIGHT, COLD, ICE, n
from fbd import FBD, ground, FORCE, ACCEL, VELOCITY, BODY, open_head
g = 9.81


def noste():
    """Painevoima pinnalla ∝ syvyys (vain veden aiheuttama osa): F = ρ g h A."""
    f = Fig("tk4-noste", 420, "Vesiastiaan kokonaan upotettu kuutio ja veden siihen kohdistamat painevoimat punaisina nuolina; "
            "nuolen pituus on verrannollinen syvyyteen. Yläpintaan kohdistuu lyhyt voima alas ja alapintaan pidempi voima ylös. "
            "Kummallakin sivulla on kaksi nuolta kuutiota kohti, alemmat pidempiä, ja vastakkaiset nuolet ovat yhtä pitkät. "
            "Ylä- ja alapinnalle on piirretty kolme nuolta. Oikealla noste ylös: sen pituus on yhden alapinnan nuolen ja yhden yläpinnan nuolen erotus.")
    ys, x0, a = 56, 130, 150            # pinta, kuution vasen reuna, särmä
    top = 150; bot = top + a
    k = 0.36                            # nuolen pituus / syvyys (kuvayksikköinä)
    L = lambda y: k * (y - ys)
    f.rect(14, 30, 382, 376, GLASS, None)
    f.rect(14, ys, 382, 350, WATER_LIGHT, None)
    f.line(14, ys, 396, ys, WATER, 3)
    f.path("M14,30 V406 H396 V30", "none", INK, 3)
    f.rect(x0, top, a, a, "#c4ccd4", INK, 2.5)
    for x in (x0 + 25, x0 + a / 2, x0 + a - 25):
        f.arrow(x, top - L(top), x, top, FORCE, 4, 16)
        f.arrow(x, bot + L(bot), x, bot, FORCE, 4, 16)
    for y in (top + 35, bot - 35):
        f.arrow(x0 - L(y), y, x0, y, FORCE, 4, 16)
        f.arrow(x0 + a + L(y), y, x0 + a, y, FORCE, 4, 16)
    f.tex(x0 + a + 4, top - 26, r"\overline{F}_\text{ylä}", "start", FORCE)
    f.tex(x0 + a + 4, bot + 40, r"\overline{F}_\text{ala}", "start", FORCE)
    f.tex(24, ys + 22, r"\text{veden pinta}", "start", INK)
    # tulos
    net = L(bot) - L(top)
    f.tex(498, 150, r"\text{yhteensä:}", "middle", MUTED)
    f.arrow(498, 251 + net / 2, 498, 251 - net / 2, FORCE, 5, 18)
    f.tex(498, 251 - net / 2 - 26, r"\overline{F}_\text{noste}", "middle", FORCE)
    f.tex(498, 312, r"\text{sivuvoimat}", "middle", MUTED)
    f.tex(498, 342, r"\text{kumoutuvat}", "middle", MUTED)
    return f.svg()


def ohitus():
    """fy4-12-L3-04: kuorma-auton suhteen 10 + 12 + 5,0 = 27 m; tiellä d = 147 + 120 = 267 m."""
    a, v0, t_gap, Lk, Lh, vv = 1.5, 20.0, 10.0, 12.0, 5.0, 20.0
    s_rel = t_gap + Lk + Lh
    t = math.sqrt(2 * s_rel / a); sh = v0 * t + a * t * t / 2; sv = vv * t
    assert (round(t, 6), round(sh, 6), round(sv, 6), round(sh + sv)) == (6, 147, 120, 267)
    f = Fig("tk4-ohitus", 500, "Kaksi mittakaavapiirrosta ohituksesta. Ylemmässä autoja katsotaan kuorma-auton suhteen, jolloin "
            "kuorma-auto pysyy paikallaan. Alussa henkilöauton etupää on 10 m kuorma-auton takapään takana; lopussa henkilöauton "
            "takapää on kuorma-auton etupään kohdalla. Henkilöauton etupää on siirtynyt kuorma-auton suhteen 10 m + 12 m + 5,0 m "
            "eli 27 m. Alempi piirros näyttää tien: henkilöauto ajaa 147 m oikealle ja vastaantuleva auto 120 m vasemmalle, ja ne "
            "ovat ohituksen päättyessä juuri kohtaamassa, joten alkuetäisyys d on vähintään 267 m.")
    X = lambda x: 40 + (x + 15) * 16.0            # kuorma-auton suhteen: takapää x = 0
    def truck(y): f.rect(X(0), y - 34, X(Lk) - X(0), 34, SAND, INK, 2.5, 3)
    def car(front, y, fill=COLD): f.rect(X(front - Lh), y - 22, Lh * 16.0, 22, fill, INK, 2.5, 7)
    f.tex(14, 20, r"\text{kuorma-auton suhteen}", "start", MUTED)
    f.tex(14, 62, r"\text{alku}", "start"); f.tex(14, 140, r"\text{loppu}", "start")
    for y in (100, 178): f.line(30, y, 590, y, INK, 2.5); truck(y)
    car(-t_gap, 100); car(-t_gap + s_rel, 178)
    f.line(X(-t_gap), 78, X(-t_gap), 228, MUTED, 1.5, "6 5")
    f.line(X(-t_gap + s_rel), 156, X(-t_gap + s_rel), 228, MUTED, 1.5, "6 5")
    for x in (0, Lk): f.line(X(x), 178, X(x), 228, MUTED, 1.5, "6 5")
    def dim(x1, x2, y, lab, col=INK):
        f.line(x1, y, x2, y, col, 2)
        for x in (x1, x2): f.line(x, y - 8, x, y + 8, col, 2)
        f.tex((x1 + x2) / 2, y + 22, lab, "middle", col)
    dim(X(-10), X(0), 214, r"10\,\text{m}"); dim(X(0), X(12), 214, r"12\,\text{m}"); dim(X(12), X(17), 214, r"5{,}0\,\text{m}")
    dim(X(-10), X(17), 266, r"27\,\text{m}", COLD)
    f.line(14, 312, 586, 312, RULE, 1.5, "6 6")
    f.tex(14, 336, r"\text{tiellä}", "start", MUTED)
    M = lambda s: 50 + s * 500 / 267.0
    y = 404
    f.line(30, y, 580, y, INK, 2.5)
    f.arrow(M(0), y - 20, M(147), y - 20, COLD, 4, 16)
    f.arrow(M(267), y - 20, M(147), y - 20, INK, 4, 16)
    for s in (0, 147, 267): f.line(M(s), y - 32, M(s), y + 10, INK, 2.5)
    f.tex((M(0) + M(147)) / 2, y - 46, r"\text{henkilöauto}\ 147\,\text{m}", "middle", COLD)
    f.tex((M(147) + M(267)) / 2 + 10, y - 46, r"\text{vastaantuleva}\ 120\,\text{m}", "middle")
    dim(M(0), M(267), 444, r"d_\text{min} = 267\,\text{m}")
    return f.svg()


def heitto():
    """Ylös heitetty pallo, v0 = 10 m/s, ylöspäin positiivinen; kolme hetkeä t_huippu − 0,60 s, t_huippu, t_huippu + 0,60 s."""
    v0 = 10.0; tt = v0 / g; dt = 0.60
    ts = [tt - dt, tt, tt + dt]; vs = [v0 - g * t for t in ts]; hs = [v0 * t - g * t * t / 2 for t in ts]
    f = Fig("tk4-heitto", 690, "Ylös heitetty pallo kolmella hetkellä ja sen kuvaajat. Ylhäällä pallo nousussa, lakipisteessä ja "
            "laskussa. Nopeusnuoli osoittaa nousussa ylös, lakipisteessä nopeus on nolla ja laskussa nuoli osoittaa alas yhtä "
            "pitkänä kuin nousussa. Kiihtyvyysnuoli osoittaa kaikissa kolmessa alas ja on yhtä pitkä. Keskellä (t, v)-kuvaaja: "
            "laskeva suora arvosta 10 m/s arvoon −10 m/s, ja se leikkaa aika-akselin lakipisteen hetkellä 1,02 s. Alhaalla "
            "(t, a)-kuvaaja: vaakasuora suora arvossa −9,81 m/s² koko lennon ajan, myös lakipisteessä. Kuvaajissa suunta ylös on positiivinen.")
    xs = [110, 300, 490]; base = 232; Y = lambda h: base - h * 30
    f.line(30, base + 16, 570, base + 16, INK, 2.5)
    for x, v, h, name in zip(xs, vs, hs, ("nousu", "lakipiste", "lasku")):
        y = Y(h)
        f.circle(x, y, 14, SAND, INK, 2.5)
        if abs(v) > 0.01:
            f.arrow(x - 34, y + v * 4.5, x - 34, y - v * 4.5, VELOCITY, 3, 13)
            f.tex(x - 56, y, r"\overline{v}", "middle", VELOCITY)
        else:
            f.tex(x - 52, y, r"\overline{v} = \overline{0}", "end", VELOCITY, w=90)
        f.arrow(x + 34, y - 26, x + 34, y + 30, ACCEL, 3, 13)
        f.tex(x + 56, y, r"\overline{a}", "middle", ACCEL)
        f.tex(x, base + 40, r"\text{" + name + "}", "middle")
    T = 2 * tt
    ax = Axes(f, (96, 432), (500, 342), x=(0, 2.2), y=(-10, 10), xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[-10, 0, 10],
              xlabel=r"t\ (\text{s})", ylabel=r"v\ (\text{m/s})", x_at=0, xfmt=lambda s: "", origin_label=False)
    ax.line([(0, v0), (T, -v0)], VELOCITY, 3.5)
    for t, v in zip(ts, vs): ax.point(t, v, VELOCITY)
    Ya = lambda a: 544 - a * 9.0; Xa = ax.X
    f.line(96, Ya(-10), 500, Ya(-10), RULE_LIGHT, 1.5)
    f.arrow(95, Ya(0), 526, Ya(0), INK, 2.5, 13); f.arrow(96, 664, 96, 516, INK, 2.5, 13)
    f.line(89, Ya(-10), 96, Ya(-10), INK, 2)
    f.tex(84, Ya(0), "0", "end"); f.tex(84, Ya(-10), "-10", "end")
    f.tex(110, 492, r"a\ (\text{m/s}^2)", "start"); f.tex(532, Ya(0), r"t\ (\text{s})", "start")
    for t in (0.5, 1.0, 1.5, 2.0):
        f.line(Xa(t), Ya(0), Xa(t), Ya(0) + 7, INK, 2); f.tex(Xa(t), Ya(0) - 20, f"{t:.1f}".replace(".", "{,}"), "middle")
    f.line(Xa(0), Ya(-g), Xa(T), Ya(-g), ACCEL, 3.5)
    for t in ts: f.circle(Xa(t), Ya(-g), 6.5, ACCEL, WHITE, 2)
    f.tex(Xa(1.0), Ya(-g) + 30, r"a = -9{,}81\,\text{m/s}^2", "middle", ACCEL)
    return f.svg()


def rinne():
    """Liukuva kappale 20°:n rinteessä, liukukitkakerroin 0,25 (kuten fy4-6-L3-02)."""
    deg, mu, G = 20.0, 0.25, 150.0
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    N, Fm = G * c, mu * G * c
    a_up, a_down = g * (s + mu * c), g * (s - mu * c)
    assert a_down > 0
    f = Fig("tk4-rinne", 390, "Sama kappale 20 asteen rinteessä kahdessa tilanteessa, voimat mittakaavassa (liukukitkakerroin 0,25). "
            "Vasemmalla kappale liukuu ylös: kitka osoittaa alas rinnettä. Oikealla se liukuu alas: kitka osoittaa ylös rinnettä. "
            "Paino ja tukivoima ovat kummassakin samat, ja kitka on yhtä suuri. Sininen nopeusnuoli näyttää liikkeen suunnan ja "
            "oranssi kiihtyvyysnuoli osoittaa kummassakin alas rinnettä; ylös liu'ussa se on noin viisinkertainen.")
    t = (c, s); nr = (-s, c)          # y ylös
    f.line(300, 34, 300, 376, RULE, 1.5, "6 6")
    for i, (ox, name, up) in enumerate(((0, "liukuu ylös", True), (300, "liukuu alas", False))):
        f.tex(ox + 150, 22, r"\text{" + name + "}", "middle")
        x0, y0 = ox + 20, 290
        ground(f, x0, ox + 284, y0, deg)
        run = 140; bx, by = x0 + run * c, y0 - run * s          # pohjan keskikohta
        w, h = 90, 56
        cx, cy = bx + nr[0] * h / 2, by - nr[1] * h / 2
        d = FBD(f, 1.0, body=(cx, cy, w, h, deg), m=G / g, a_dir=(-c, -s))
        d.force("G", (0, -G), (cx, cy), kind="gravity", lab=(20, 4))
        d.force("N", (N * nr[0], N * nr[1]), (bx + t[0] * 18, by - t[1] * 18), kind="normal", surface=deg, lab=(-16, -10))
        sgn = -1 if up else 1
        corner = (bx + sgn * t[0] * w / 2, by - sgn * t[1] * w / 2)
        d.force("F_mu", (sgn * Fm * c, sgn * Fm * s), corner, kind="friction", surface=deg, lab=(-6, 28) if up else (8, -24))
        d.draw()
        # nopeus ja kiihtyvyys kappaleen yläpuolella
        vdir = 1 if up else -1
        vx, vy = ox + 186, 62
        L = 70
        d.motion(r"\overline{v}", (vdir * c, vdir * s), (vx - vdir * c * L / 2, vy + vdir * s * L / 2), L)
        La = (a_up if up else a_down) * 12.0
        ax_, ay_ = ox + 256, 116
        d.motion(r"\overline{a}", (-c, -s), (ax_ + c * La / 2, ay_ - s * La / 2), La, lab=(2, 24))
    return f.svg()


def pulkat():
    """Kaksi pulkkaa, vain etumaista vedetään. Mallimassat 2,5 kg (etu) ja 1,5 kg (taka), F = 16 N → a = 4,0 m/s², T = 6,0 N."""
    m1, m2, F = 2.5, 1.5, 16.0
    a = F / (m1 + m2); T = m2 * a
    assert (a, T) == (4.0, 6.0)
    k = 5.0                          # kuvayksikköä / N
    f = Fig("tk4-pulkat", 520, "Kaksi narulla yhdistettyä pulkkaa jäällä; kitka ja ilmanvastus jätetään huomiotta. Ylhäällä tilannekuva: oikeanpuoleista etupulkkaa, massa "
            "m1, vedetään oikealle voimalla F, ja sen perässä kulkee takapulkka, massa m2. Alhaalla kummankin oma voimakuvio "
            "mittakaavassa. Takapulkkaan vaikuttavat paino G2, tukivoima N2 ja eteenpäin narun jännitysvoima T2. Etupulkkaan "
            "vaikuttavat paino G1, tukivoima N1, eteenpäin vetävä voima F ja taaksepäin narun jännitysvoima T1, yhtä suuri kuin T2 "
            "ja selvästi lyhyempi kuin F. Vetävä voima F on vain etupulkan kuviossa.")
    f.tex(14, 22, r"\text{tilannekuva}", "start", MUTED)
    ground(f, 40, 560, 108)
    for x, lab in ((110, "m_2"), (320, "m_1")):
        f.rect(x, 68, 90, 30, SAND, INK, 2.5, 4)
        f.path(f"M{x-6},104 H{x+94} q14,0 14,-14", "none", INK, 3)
        f.tex(x + 45, 83, lab, "middle")
    f.line(200, 84, 320, 84, INK, 2.5)
    f.arrow(410, 84, 500, 84, FORCE, 4, 18); f.tex(520, 84, r"\overline{F}", "middle", FORCE)
    d0 = FBD(f, 1, body=(65, 55, 1, 1), draw_body=False)
    f.arrow(230, 40, 300, 40, ACCEL, 2.5, 13); f.tex(318, 40, r"\overline{a}", "middle", ACCEL)
    f.line(14, 134, 586, 134, RULE, 1.5, "6 6")
    f.tex(14, 158, r"\text{voimakuvio: takapulkka}", "start", MUTED)
    f.tex(586, 158, r"\text{voimakuvio: etupulkka}", "end", MUTED)
    f.line(300, 178, 300, 500, RULE, 1.5, "6 6")
    for cx, m, front in ((135, m2, False), (425, m1, True)):
        cy, w, h = 340, 90, 56
        G = m * g
        d = FBD(f, k, body=(cx, cy, w, h), m=m, a=(a, 0))
        i = "1" if front else "2"
        d.force("G_" + i, (0, -G), (cx, cy), kind="gravity")
        d.force("N_" + i, (0, G), (cx - 28, cy + h / 2), kind="normal", surface=0, lab=(-24, -6))
        if front:
            d.force("F", (F, 0), (cx + w / 2, cy), kind="applied")
            d.force("T_1", (-T, 0), (cx - w / 2, cy), kind="tension", rope=(-1, 0), lab=(-4, 30))
        else:
            d.force("T_2", (T, 0), (cx + w / 2, cy), kind="tension", rope=(1, 0), lab=(10, 30))
        d.draw()
    return f.svg()


FIGURES = {"noste": noste, "ohitus": ohitus, "heitto": heitto, "rinne": rinne, "pulkat": pulkat}
if __name__ == "__main__":
    for k, fn in FIGURES.items():
        (HERE / f"{k}.svg").write_text(fn() + "\n"); print(k)
