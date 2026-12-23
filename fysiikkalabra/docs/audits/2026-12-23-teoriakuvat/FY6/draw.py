"""LUONNOKSET (ei sivuilla): FY6:n teoriakuvat. `python FY6/draw.py` kirjoittaa SVG:t tähän kansioon."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, SAND, IRON, ALUMINIUM, HOT, HEAT, HEAT_LIGHT, COLD, COPPER, fi, n

CURRENT = "#7048e8"
GREEN = "#2b8a3e"


def lamp_U(I):
    """Luvun fy6-3 lampun malli käännettynä: R(U) = 1 + 11 (U/3)^0,6 Ω (sama kuin kuvassa `curves`)."""
    cur = lambda U: U / (1 + 11 * (U / 3.0) ** 0.6) if U > 0 else 0.0
    a, b = 0.0, 10.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if cur(m) < I else (a, m)
    return a


def bisect(fn, a, b):
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if fn(m) < 0 else (a, m)
    return a


def ominaiskayrat():
    R, E = 20.0, 5.0
    I = bisect(lambda i: R * i + lamp_U(i) - E, 0.001, 0.25)
    UR, UL = R * I, lamp_U(I)
    assert round(I, 2) == 0.18 and round(UR, 1) == 3.6 and round(UL, 1) == 1.4 and abs(UR + UL - E) < 1e-9
    f = Fig("tk6-ominais", 520, "Kuvaaja mittakaavassa: jännite U voltteina virran I funktiona ampeereina. Vastuksen (20 ohmia) "
            "ominaiskäyrä on origon kautta kulkeva suora ja hehkulampun ominaiskäyrä kaareva. Sarjaan kytkettyjen vastuksen ja "
            "lampun läpi kulkee sama virta, noin 0,18 ampeeria, joka on merkitty pystysuoralla katkoviivalla. Sen kohdalta "
            "luetaan lampun jännite noin 1,4 volttia ja vastuksen jännite noin 3,6 volttia. Oikealla nämä kaksi jännitettä "
            "on pinottu päällekkäin: yhteensä 5,0 volttia eli lähteen jännite.")
    ax = Axes(f, (80, 450), (370, 50), x=(0, 0.3), y=(0, 6), xticks=[0, 0.1, 0.2, 0.3], yticks=[1, 2, 3, 4, 5, 6],
              xlabel=r"I\ (\text{A})", ylabel=r"U\ (\text{V})", xfmt=lambda v: fi(v, 1))
    ax.curve(lambda i: R * i, 0, 0.29, INK, 3.5)
    ax.curve(lamp_U, 0, 0.29, HEAT, 3.5, steps=200)
    f.line(ax.X(I), ax.Y(0), ax.X(I), ax.Y(UR) , MUTED, 2, "7 5")
    for U, col in ((UR, INK), (UL, HEAT)):
        ax.point(I, U, col, 7.5)
        f.line(ax.X(0), ax.Y(U), ax.X(I), ax.Y(U), col, 2, "7 5")
    f.line(ax.X(0), ax.Y(E), 540, ax.Y(E), CURRENT, 2.5, "3 5")
    f.tex(ax.X(0) + 10, ax.Y(E) - 20, r"\text{lähde}\ 5{,}0\,\text{V}", "start", CURRENT)
    f.tex(ax.X(0.262), ax.Y(5.55), r"\text{vastus}", "end", INK)
    f.tex(ax.X(0.292), ax.Y(3.35), r"\text{lamppu}", "start", HEAT)
    f.tex(ax.X(I) + 12, ax.Y(0.35), r"I \approx 0{,}18\,\text{A}", "start", INK, bg=True)
    # pino: U_L alla, U_R päällä
    x, w = 470, 44
    f.rect(x, ax.Y(UL), w, ax.Y(0) - ax.Y(UL), HEAT_LIGHT, HEAT, 2.5)
    f.rect(x, ax.Y(E), w, ax.Y(UL) - ax.Y(E), "#dfe3e8", INK, 2.5)
    f.line(370, ax.Y(UL), x, ax.Y(UL), MUTED, 1.5, "2 6")
    f.tex(x + w + 8, ax.Y(UL / 2), r"U_\text{L}", "start", HEAT)
    f.tex(x + w + 8, ax.Y(UL / 2) + 30, r"1{,}4\,\text{V}", "start", HEAT)
    f.tex(x + w + 8, ax.Y(UL + UR / 2), r"U_R", "start")
    f.tex(x + w + 8, ax.Y(UL + UR / 2) + 30, r"3{,}6\,\text{V}", "start")
    f.tex(x + w / 2, ax.Y(E) - 24, r"U_R + U_\text{L}", "middle")
    f.tex(x + w / 2, ax.Y(0) + 26, r"\text{sarjassa}", "middle", MUTED)
    return f.svg()


def charge(f, x, y, sign, r=24):
    f.circle(x, y, r, "#f2a69c" if sign == "+" else "#d0e6fb", HOT if sign == "+" else COLD, 3)
    f.line(x - 10, y, x + 10, y, INK, 4)
    if sign == "+": f.line(x, y - 10, x, y + 10, INK, 4)


def kolme_varausta():
    """Varaukset +2q, +q ja ±q, välit yhtä suuret: F1 : F2 = 2 : 1 (Coulombin laki). Voimanuolet alkavat varauksen reunasta."""
    F1, F2, r = 110.0, 55.0, 24.0
    f = Fig("tk6-kolme", 470, "Kaksi tilannetta, voimanuolet mittakaavassa. Kummassakin kolme varausta on suoralla yhtä "
            "etäällä toisistaan: vasemmalla +2q, keskellä tarkasteltava varaus +q ja oikealla kolmas varaus. Voimanuolet "
            "alkavat keskimmäisestä varauksesta. Ylemmässä kolmas varaus on +q: vasemman varauksen voima F1 osoittaa "
            "oikealle ja oikean voima F2 vasemmalle. F1 on kaksi kertaa niin pitkä kuin F2. Alemmassa kolmas varaus on −q: "
            "molemmat voimat osoittavat oikealle. Kummankin tilanteen alla sama varaus on piirretty uudelleen ja siihen "
            "summavoima F, joka osoittaa oikealle: ylemmässä se on yhtä pitkä kuin F2, alemmassa voimien pituuksien summa.")
    xl, xm, xr = 70, 250, 430

    def panel(y, sign, title):
        f.tex(12, y + 14, title, "start")
        cy = y + 94
        f.line(30, cy, 570, cy, RULE, 2)
        charge(f, xl, cy, "+"); charge(f, xm, cy, "+"); charge(f, xr, cy, sign)
        f.tex(xl, cy - 44, r"+2q", "middle"); f.tex(xm, cy - 44, r"+q", "middle")
        f.tex(xr, cy - 44, r"+q" if sign == "+" else r"-q", "middle")
        if sign == "+":
            f.arrow(xm + r, cy, xm + r + F1, cy, INK, 5, 18)
            f.arrow(xm - r, cy, xm - r - F2, cy, IRON, 5, 18)
            f.tex(xm + r + F1 - 12, cy + 30, r"\overline{F}_1", "middle")
            f.tex(xm - r - F2 + 12, cy + 30, r"\overline{F}_2", "middle", IRON)
            total = F1 - F2
        else:
            dy = 9.0
            x0 = xm + math.sqrt(r * r - dy * dy)
            f.arrow(x0, cy - dy, x0 + F1, cy - dy, INK, 5, 16)
            f.arrow(x0, cy + dy, x0 + F2, cy + dy, IRON, 5, 16)
            f.tex(x0 + F1 - 8, cy - 36, r"\overline{F}_1", "middle")
            f.tex(x0 + F2 - 8, cy + 38, r"\overline{F}_2", "middle", IRON)
            total = F1 + F2
        sy = cy + 86
        charge(f, xm, sy, "+")
        f.arrow(xm + r, sy, xm + r + total, sy, GREEN, 7, 22)
        f.tex(xm + r + total + 14, sy, r"\overline{F}", "start", GREEN)

    panel(0, "+", r"\text{Vastakkaiset voimat}")
    f.line(12, 228, 588, 228, RULE, 1.5, "6 6")
    panel(244, "-", r"\text{Samansuuntaiset voimat}")
    return f.svg()


def lataus():
    """Luvun piirimalli: U_lat = 4,5 V, R + R_s = 0,50 Ω, E = 3,40 V + 0,40 V/Ah · q, 2,0 Ah. Silloin I = 2,2 A·e^(−0,8 t/h)."""
    Ul, Rt, E0, k = 4.5, 0.50, 3.40, 0.40
    tau = Rt / k
    I0 = (Ul - E0) / Rt
    I = lambda t: I0 * math.exp(-t / tau)
    E = lambda t: Ul - Rt * I(t)
    T = -tau * math.log((Ul - 4.20) / (Ul - E0))
    q = sum(I((i + 0.5) * T / 4000) * T / 4000 for i in range(4000))
    assert abs(I0 - 2.2) < 1e-9 and abs(E(T) - 4.20) < 1e-9 and abs(I(T) - 0.6) < 1e-9 and abs(q - 2.0) < 1e-3
    f = Fig("tk6-lataus", 620, "Kaksi kuvaajaa mittakaavassa, yhteinen aika-akseli tunteina; yksinkertaistettu piirimalli ilman "
            "ohjauselektroniikkaa. Ylempi: laturin jännite 4,5 volttia on vaakaviiva. Akun lähdejännite E kasvaa 3,40 voltista "
            "4,20 volttiin yhä hitaammin noin 1,6 tunnin aikana. Viivojen väli eli virtaa ajava jännite pienenee 1,1 voltista "
            "0,3 volttiin. Alempi: latausvirta I pienenee samalla 2,2 ampeerista 0,6 ampeeriin.")
    up = Axes(f, (96, 270), (500, 50), x=(0, 1.8), y=(3, 4.8), xticks=[0, 0.5, 1.0, 1.5], yticks=[3.5, 4.0, 4.5],
              xlabel=r"t\ (\text{h})", ylabel=r"U\ (\text{V})", origin_label=False, yfmt=lambda v: fi(v, 1),
              xfmt=lambda v: fi(v, 1))
    f.tex(up.x0 - 12, up.Y(3), r"3{,}0", "end")
    up.line([(0, Ul), (T, Ul)], INK, 3.5)
    up.curve(E, 0, T, COPPER, 3.5)
    f.arrow(up.X(0.25), up.Y((Ul + E(0.25)) / 2), up.X(0.25), up.Y(Ul), CURRENT, 2.5, 12)
    f.arrow(up.X(0.25), up.Y((Ul + E(0.25)) / 2), up.X(0.25), up.Y(E(0.25)), CURRENT, 2.5, 12)
    f.tex(up.X(0.29), up.Y((Ul + E(0.25)) / 2), r"U_\text{lat} - E", "start", CURRENT, bg=True)
    f.tex(up.X(1.0), up.Y(Ul) - 20, r"U_\text{lat} = 4{,}5\,\text{V}", "middle")
    f.tex(up.X(1.05), up.Y(E(1.05)) + 46, r"\text{akun lähdejännite}\ E", "middle", COPPER, bg=True)
    up.point(0, E0, COPPER); up.point(T, 4.20, COPPER)
    f.tex(up.X(0) + 10, up.Y(E0) + 20, r"3{,}40\,\text{V}", "start", COPPER)
    f.tex(up.X(T) + 12, up.Y(4.20) + 4, r"4{,}20\,\text{V}", "start", COPPER)
    lo = Axes(f, (96, 560), (500, 370), x=(0, 1.8), y=(0, 2.5), xticks=[0, 0.5, 1.0, 1.5], yticks=[1, 2],
              xlabel=r"t\ (\text{h})", ylabel=r"I\ (\text{A})", xfmt=lambda v: fi(v, 1))
    lo.curve(I, 0, T, CURRENT, 3.5)
    lo.point(0, I0, CURRENT); lo.point(T, I(T), CURRENT)
    f.tex(lo.X(0) + 14, lo.Y(I0) - 14, r"2{,}2\,\text{A}", "start", CURRENT)
    f.tex(lo.X(T) + 12, lo.Y(I(T)), r"0{,}6\,\text{A}", "start", CURRENT)
    f.tex(lo.X(0.95), lo.Y(1.55), r"\text{latausvirta}\ I", "middle", CURRENT)
    for t in (T,): f.line(up.X(t), up.y0, up.X(t), lo.Y(I(t)), MUTED, 1.2, "3 7")
    return f.svg()


def liitos():
    """fy6-16: kela 0,57 Ω, liitos 0,10 Ω, I = 10 A → R I² = 57 W ja 10 W."""
    I, Rk, Rj = 10.0, 0.57, 0.10
    assert abs(Rk * I * I - 57) < 1e-9 and abs(Rj * I * I - 10) < 1e-9
    f = Fig("tk6-liitos", 590, "Kaksi periaatekuvaa, ei mittakaavassa. Molemmissa virta on 10 ampeeria. Ylempi: kelalle "
            "kierretty 25 metrin jatkojohto, jonka johtimien resistanssi on 0,57 ohmia. Johtoon tuleva teho 57 wattia jakautuu "
            "koko pituudelle. Alempi: pistorasian löystynyt liitos, jonka kosketusresistanssi on 0,10 ohmia. Teho on vain "
            "10 wattia, mutta se keskittyy herneen kokoiseen kosketuskohtaan.")
    f.tex(12, 20, r"\text{Kelalla oleva jatkojohto}", "start")
    cx, cy = 150, 164
    f.circle(cx, cy, 112, "#e9ecef", IRON, 4)
    for r in (100, 89, 78, 67, 56):
        f.circle(cx, cy, r, "none", HEAT, 7)
    f.circle(cx, cy, 44, "#c4ccd4", IRON, 4); f.circle(cx, cy, 9, INK)
    f.path(f"M{cx + 100},{cy} C{cx + 118},{cy + 70} {cx + 60},{cy + 128} {cx - 40},{cy + 134}", "none", HEAT, 7)
    f.rect(cx - 80, cy + 122, 40, 24, INK, None, rx=5)
    f.tex(292, 76, r"25\,\text{m},\ R = 0{,}57\,\Omega", "start")
    f.tex(292, 118, r"I = 10\,\text{A}", "start")
    f.tex(292, 166, r"P = R I^2", "start")
    f.tex(292, 208, r"P \approx 57\,\text{W}", "start", HOT, size=30)
    f.tex(292, 252, r"\text{koko 25 m:n matkalle}", "start", HOT)
    f.line(12, 320, 588, 320, RULE, 1.5, "6 6")
    f.tex(12, 348, r"\text{Löystynyt liitos}", "start")
    # ruuviliitin, jossa johdin koskettaa vain pienestä kohdasta
    f.rect(52, 420, 196, 130, "#e9ecef", IRON, 4, 10)
    f.rect(72, 500, 156, 34, "#c4ccd4", IRON, 3, 3)
    f.rect(130, 380, 40, 72, "#c4ccd4", IRON, 3, 3)
    f.line(130, 392, 170, 402, IRON, 3); f.line(130, 412, 170, 422, IRON, 3); f.line(130, 432, 170, 442, IRON, 3)
    f.path("M20,478 L112,478 C140,478 140,492 150,494 C162,492 162,478 190,478 L228,478", "none", COPPER, 16)
    f.circle(150, 500, 22, HEAT_LIGHT, None)
    f.circle(150, 500, 11, HOT, None)
    f.tex(292, 390, r"R_\text{k} = 0{,}10\,\Omega", "start")
    f.tex(292, 432, r"I = 10\,\text{A}", "start")
    f.tex(292, 480, r"P = R_\text{k} I^2", "start")
    f.tex(292, 522, r"P = 10\,\text{W}", "start", HOT, size=30)
    f.tex(292, 562, r"\text{herneen kokoinen kohta}", "start", HOT)
    return f.svg()


FIGURES = {"ominaiskayrat": ominaiskayrat, "kolme-varausta": kolme_varausta, "lataus": lataus, "liitos": liitos}
if __name__ == "__main__":
    for k, fn in FIGURES.items():
        (HERE / f"{k}.svg").write_text(fn() + "\n"); print(k)
