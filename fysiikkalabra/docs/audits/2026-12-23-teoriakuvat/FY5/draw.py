"""LUONNOKSET (ei sivuilla): FY5:n teoriakuvat. `python FY5/draw.py` kirjoittaa SVG:t tähän kansioon."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, SAND_LIGHT, SAND, SAND_DARK, GRAIN, COLD, COLD_LIGHT, WATER, WATER_LIGHT, IRON, ALUMINIUM, HOT, n
from fbd import FBD, ground, FORCE
g = 9.81


def arc(f, x, y, r, a0, a1, color=INK):
    p = lambda a: (x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    f.path(f"M{n(x0)},{n(y0)} A{r},{r} 0 0 0 {n(x1)},{n(y1)}", "none", color, 2)


def tikkaat():
    """fy5-2-L3-04 liukumisen rajalla: L = 5,00 m, 12,0 kg, 65°, henkilö 75,0 kg, μ0 = 0,40."""
    L, mt, mh, al, mu = 5.0, 12.0, 75.0, math.radians(65), 0.40
    Gt, Gh = mt * g, mh * g
    N = Gt + Gh; fr = mu * N; Ns = fr
    s = (Ns * L * math.sin(al) - Gt * L / 2 * math.cos(al)) / (Gh * math.cos(al))
    assert abs(s - 4.575) < 0.001
    k = 0.30                                 # kuvayksikköä / N
    px = 84.0                                # kuvayksikköä / m
    f = Fig("tk5-tikkaat", 580, "Seinää vasten nojaavien tikkaiden voimakuvio liukumisen rajalla, voimat mittakaavassa. Tikkaat "
            "ovat 65 asteen kulmassa lattiaan. Alapäässä lattian tukivoima N osoittaa ylös ja lepokitka vaakasuoraan kohti seinää. "
            "Yläpäässä seinän tukivoima N_s osoittaa vaakasuoraan seinästä poispäin ja on yhtä pitkä kuin kitka. Tikkaiden paino "
            "G_t osoittaa alas tikkaiden keskeltä ja henkilön paino G_h alas kohdasta, joka on matkan s = 4,58 m päässä "
            "alapäästä. Alla momenttipisteen O eli alapään suhteen varret: s kertaa cos α henkilön painolle ja L kertaa sin α "
            "seinän voimalle.", width=430, size=20)
    foot = (150.0, 440.0)
    u = (math.cos(al), math.sin(al))
    P = lambda d: (foot[0] + u[0] * d * px, foot[1] - u[1] * d * px)
    top = P(L); mid = P(L / 2); man = P(s)
    ground(f, 40, top[0], foot[1])
    # seinä
    wx = top[0] + 9 * math.sin(al)
    f.line(wx, 40, wx, foot[1], INK, 3)
    y = 48
    while y < foot[1] - 8: f.line(wx, y + 10, wx + 12, y, MUTED, 1.5); y += 16
    cx, cy = mid
    d = FBD(f, k, body=(cx, cy, L * px, 18, 65), m=mt + mh, a=(0, 0), draw_body=True)
    d.force("G_t", (0, -Gt), mid, kind="gravity", tex=r"\overline{G}_\text{t}", lab=(24, 6))
    d.force("G_h", (0, -Gh), man, kind="other", tex=r"\overline{G}_\text{h}", lab=(-28, -70))
    d.force("N", (0, N), foot, kind="normal", surface=0, tex=r"\overline{N}", lab=(-22, 8))
    d.force("F_mu", (fr, 0), foot, kind="friction", surface=0, tex=r"\overline{F}_{\mu}", lab=(24, -20))
    d.force("N_s", (-Ns, 0), top, kind="normal", surface=90, outward=(-1, 0), tex=r"\overline{N}_\text{s}", lab=(26, -22))
    d.draw()
    f.circle(foot[0], foot[1], 6, WHITE, INK, 2.5); f.tex(foot[0] - 24, foot[1] + 20, "O", "middle")
    arc(f, foot[0], foot[1], 40, 0, 65)
    f.tex(foot[0] + 52 * math.cos(al / 2) + 6, foot[1] - 52 * math.sin(al / 2) - 4, r"\alpha", "start")
    # s tikkaiden suuntaisesti
    off = (-u[1] * 40, -u[0] * 40)
    a0 = (foot[0] + off[0], foot[1] + off[1]); a1 = (man[0] + off[0], man[1] + off[1])
    f.line(a0[0], a0[1], a1[0], a1[1], MUTED, 2)
    for p in (a0, a1): f.line(p[0] - u[1] * 8, p[1] - u[0] * 8, p[0] + u[1] * 8, p[1] + u[0] * 8, MUTED, 2)
    f.tex((a0[0] + a1[0]) / 2 - 20, (a0[1] + a1[1]) / 2 - 8, "s", "end")
    # varret
    def dim(x1, x2, y, lab):
        f.line(x1, y, x2, y, INK, 2)
        for x in (x1, x2): f.line(x, y - 8, x, y + 8, INK, 2)
        f.tex((x1 + x2) / 2, y + 22, lab, "middle")
    f.line(man[0], man[1], man[0], 500, MUTED, 1.5, "6 5"); f.line(foot[0], foot[1] + 8, foot[0], 500, MUTED, 1.5, "6 5")
    dim(foot[0], man[0], 500, r"s\cos\alpha")
    vx = 36
    f.line(vx, top[1], top[0] - Ns * k - 4, top[1], MUTED, 1.5, "6 5")
    f.line(vx, top[1], vx, foot[1], INK, 2)
    for yy in (top[1], foot[1]): f.line(vx - 8, yy, vx + 8, yy, INK, 2)
    f.tex(vx + 12, (top[1] + foot[1]) / 2 - 40, r"L\sin\alpha", "start")
    return f.svg()


def huojunta():
    """fy5-14-L3-02: viritysääni 440 Hz, huojunta 4 Hz; kiristys nostaa taajuutta 2 Hz."""
    f0, fH, df = 440, 4, 2
    lo, hi = f0 - fH, f0 + fH
    assert abs(lo + df - f0) == 2 and abs(hi + df - f0) == 6
    f = Fig("tk5-huojunta", 340, "Taajuusakseli 434 hertsistä 448 hertsiin. Viritysääni on 440 Hz. Kielen taajuus voi olla joko "
            "436 Hz tai 444 Hz, koska kummankin ero viritysääneen on 4 Hz. Kiristäminen nostaa taajuutta 2 Hz. Taajuudesta 436 Hz "
            "kieli siirtyy 438 hertsiin ja ero pienenee 2 hertsiin, joten huojunta hidastuu. Taajuudesta 444 Hz kieli siirtyy 446 "
            "hertsiin ja ero kasvaa 6 hertsiin, joten huojunta nopeutuu, kuten havaittiin.")
    X = lambda v: 40 + (v - 434) * 37.0
    y = 200
    f.arrow(20, y, 586, y, INK, 2.5, 14)
    for v in range(434, 449):
        f.line(X(v), y - (8 if v % 2 == 0 else 5), X(v), y + (8 if v % 2 == 0 else 5), INK, 2)
        if v in (436, 440, 444): f.tex(X(v), y + 28, str(v), "middle")
    f.tex(586, y + 58, r"f\ (\text{Hz})", "end")
    f.line(X(f0), 80, X(f0), y, INK, 3, "7 5")
    f.tex(X(f0), 24, r"\text{viritysääni}", "middle")
    f.tex(X(f0), 56, r"440\,\text{Hz}", "middle")
    for v, col, good in ((lo, MUTED, False), (hi, COLD, True)):
        f.circle(X(v), y, 9, col, WHITE, 2)
        f.circle(X(v + df), y, 9, WHITE, col, 3)
        f.arrow(X(v), y - 28, X(v + df), y - 28, col, 4, 16)
        f.tex((X(v) + X(v + df)) / 2, y - 56, r"\text{kiristys}", "middle", col)
    def br(a, b, yy, lab, col):
        f.line(X(a), yy, X(b), yy, col, 2)
        for v in (a, b): f.line(X(v), yy - 8, X(v), yy + 8, col, 2)
        f.tex((X(a) + X(b)) / 2, yy + 22, lab, "middle", col)
    br(438, 440, 260, r"2\,\text{Hz}", MUTED); br(440, 446, 260, r"6\,\text{Hz}", COLD)
    f.tex(X(437), 316, r"\text{hidastuu}", "middle", MUTED)
    f.tex(X(443), 316, r"\text{nopeutuu: havainto}", "middle", COLD)
    return f.svg()


def matkaero():
    """fy5-12-L3-01: d = 3,0 m, λ = 1,0 m; polun etäisyys 4,0 m on kuvan oma oletus (vastaus ei riipu siitä)."""
    d, lam, D = 3.0, 340 / 340, 4.0
    ds = lambda x: abs(math.hypot(x + d / 2, D) - math.hypot(x - d / 2, D))
    xs = [math.sqrt((h / 2) ** 2 * (1 + D * D / ((d / 2) ** 2 - (h / 2) ** 2))) for h in (0.5, 1.5, 2.5)]
    assert all(abs(ds(x) - h) < 1e-9 for x, h in zip(xs, (0.5, 1.5, 2.5))) and xs[-1] < 10
    f = Fig("tk5-matkaero", 390, "Kuvaaja mittakaavassa: matkaero Δs metreinä kuulijan paikan x funktiona, kun x on mitattu "
            "keskinormaalilta polkua pitkin ja polku on 4,0 m kaiuttimien edessä. Käyrä on V-muotoinen: nolla kohdassa x = 0 ja "
            "nousee kummallakin puolella loiveten kohti kaiuttimien väliä 3,0 m, jota se ei saavuta. Vaakaviivat ovat matkaeroilla "
            "0,5 m, 1,5 m ja 2,5 m. Käyrä leikkaa kunkin kahdesti, yhteensä kuusi hiljaista kohtaa.")
    ax = Axes(f, (84, 310), (486, 60), x=(-10, 10), y=(0, 3.5), xticks=[-10, -5, 0, 5, 10], yticks=[1, 2, 3],
              xlabel=r"x\ (\text{m})", ylabel=r"\Delta s\ (\text{m})", grid=False, origin_label=False,
              xfmt=lambda v: str(int(v)).replace("-", "−") if False else str(int(v)))
    f.line(ax.X(-10), ax.Y(3), ax.X(10), ax.Y(3), INK, 2, "3 5")
    f.tex(ax.X(-4), ax.Y(3) - 20, r"d = 3{,}0\,\text{m}", "middle")
    for h, lab in ((0.5, r"\tfrac{1}{2}\lambda"), (1.5, r"\tfrac{3}{2}\lambda"), (2.5, r"\tfrac{5}{2}\lambda")):
        f.line(ax.X(-10), ax.Y(h), ax.X(10), ax.Y(h), MUTED, 1.5, "8 6")
        f.tex(ax.X(10) + 30, ax.Y(h), lab, "middle", MUTED)
    ax.curve(ds, -10, 10, COLD, 3.5, steps=400)
    for x, h in zip(xs, (0.5, 1.5, 2.5)):
        for sx in (-x, x): ax.point(sx, h, HOT, 7)
    f.tex(300, 368, r"\text{punaiset pisteet: hiljaiset kohdat}", "middle", HOT)
    return f.svg()


def tsunami_ranta():
    """Jaksonaika säilyy: λ = vT, v = √(gh). λ mittakaavassa, syvyydet ja aallonkorkeus eivät."""
    hs = [4000, 1000, 40]
    vs = [math.sqrt(g * h) for h in hs]
    T = 200e3 / vs[0]
    lams = [v * T / 1000 for v in vs]
    assert [round(l) for l in lams] == [200, 100, 20] and round(T / 60) == 17
    f = Fig("tk5-tsunami", 420, "Poikkileikkaus: tsunami tulee syvältä mereltä rantaan. Merenpohja nousee portaittain: syvyys on "
            "4000 m, sitten 1000 m ja lopuksi 40 m. Kullakin osuudella on piirretty yksi aallonpituus samassa vaakamittakaavassa: "
            "200 km, 100 km ja 20 km. Aalto etenee kohti rantaa, ja sen nopeus pienenee 198 metristä sekunnissa 99 ja 20 metriin sekunnissa, aallonpituus lyhenee "
            "samassa suhteessa ja aallonkorkeus kasvaa. Jaksonaika on kaikilla osuuksilla sama, noin 17 minuuttia. Syvyydet ja "
            "aallonkorkeudet eivät ole mittakaavassa.")
    k = 440 / sum(lams)                     # kuvayksikköä / km
    x0, sea = 30, 150
    depth = [190, 95, 34]
    amp = [10, 14, 30]                      # A ∝ h^(-1/4): 1 : 1,4 : 3,0
    xs = [x0]
    for l in lams: xs.append(xs[-1] + l * k)
    pts = []
    for i, l in enumerate(lams):
        w = l * k
        for j in range(61):
            u = j / 60
            A = amp[i] + ((amp[i + 1] - amp[i]) * max(0, (u - 0.8) / 0.2) if i < 2 else 0)
            pts.append((xs[i] + u * w, sea - A * math.sin(2 * math.pi * u)))
    bed = [(x0, sea + depth[0])]
    for i in range(3):
        bed += [(xs[i] + (14 if i else 0), sea + depth[i]), (xs[i + 1] - (14 if i < 2 else 0), sea + depth[i])]
    bed += [(590, sea + depth[2])]
    water = pts + [(590, sea)] + bed[::-1]
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in water) + " Z", WATER_LIGHT, None)
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in bed + [(590, 370), (x0, 370)]) + " Z", SAND, GRAIN, 2.5)
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts + [(590, sea)]), "none", WATER, 3.5)
    f.line(x0, sea, 590, sea, MUTED, 1.5, "6 5")
    for i in (0, 1):
        for x in (xs[i], xs[i + 1]): f.line(x, 62, x, sea, MUTED, 1.5, "4 5")
        f.line(xs[i], 84, xs[i + 1], 84, INK, 2)
        for x in (xs[i], xs[i + 1]): f.line(x, 76, x, 92, INK, 2)
        f.tex((xs[i] + xs[i + 1]) / 2, 62, [r"\lambda = 200\,\text{km}", r"\lambda = 100\,\text{km}"][i], "middle")
    f.line(xs[2], 84, xs[3], 84, INK, 2)
    for x in (xs[2], xs[3]): f.line(x, 76, x, 92, INK, 2)
    f.line(xs[3], 92, xs[3], sea, MUTED, 1.5, "4 5")
    f.tex(590, 40, r"\lambda = 20\,\text{km}", "end"); f.line(530, 56, (xs[2] + xs[3]) / 2, 80, INK, 1.5)
    f.tex(x0, 20, r"\text{jaksonaika sama:}\ T \approx 17\,\text{min}", "start", MUTED)
    def depthline(x, i):
        f.arrow(x, sea + depth[i] / 2, x, sea, INK, 2, 10); f.arrow(x, sea + depth[i] / 2, x, sea + depth[i], INK, 2, 10)
    depthline(56, 0); depthline(xs[1] + 4, 1); depthline(500, 2)
    f.tex(66, 300, r"h = 4000\,\text{m}", "start")
    f.tex(xs[1] + 8, 228, r"h = 1000\,\text{m}", "start")
    f.tex(535, 214, r"h = 40\,\text{m}", "middle")
    f.tex((xs[0] + xs[1]) / 2 + 20, 224, r"v = 198\,\text{m/s}", "middle", COLD)
    f.tex(xs[1] + 8, 198, r"v = 99\,\text{m/s}", "start", COLD)
    f.tex(532, 122, r"v = 20\,\text{m/s}", "middle", COLD)
    f.tex(150, 118, r"\text{aallon nopeus}\ v", "middle", COLD); f.arrow(250, 118, 320, 118, COLD, 3, 13)
    f.tex(300, 400, r"\text{syvyys ja korkeus eivät ole mittakaavassa}", "middle", MUTED)
    return f.svg()


def pulssit():
    """fy5-17-L2-03: d = 20 cm, v = 1540 m/s → t = 2d/v = 260 µs."""
    d, v = 0.20, 1540.0
    t = 2 * d / v * 1e6
    assert round(t) == 260
    f = Fig("tk5-pulssit", 440, "Ylhäällä ultraäänianturi iholla ja syvin kuvattava kohta 20 cm:n syvyydessä; pulssi kulkee "
            "20 cm alas ja kaiku 20 cm takaisin, yhteensä 40 cm. Alhaalla aikajana mittakaavassa: ensimmäinen pulssi lähtee "
            "hetkellä 0, sen kaiku syvimmästä kohdasta palaa 260 µs:n kuluttua, ja vasta silloin saa lähteä seuraava pulssi. "
            "Seuraava kaiku palaa hetkellä 520 µs. Kaiku 1 saapuu juuri ennen kuin pulssi 2 lähtee.")
    f.rect(30, 30, 540, 150, "#f2d8c9", None)
    f.line(30, 30, 570, 30, INK, 3)
    f.rect(120, 8, 70, 22, IRON, INK, 2.5, 4)
    f.tex(206, 14, r"\text{anturi}", "start")
    f.line(40, 160, 420, 160, INK, 3)
    f.tex(430, 160, r"\text{syvin kohta}", "start")
    f.arrow(140, 34, 140, 156, COLD, 4, 16); f.arrow(172, 156, 172, 34, HOT, 4, 16)
    f.tex(128, 96, r"\text{pulssi}", "end", COLD); f.tex(186, 96, r"\text{kaiku}", "start", HOT)
    f.line(330, 30, 330, 160, INK, 2)
    for y in (30, 160): f.line(322, y, 338, y, INK, 2)
    f.tex(344, 96, r"d = 20\,\text{cm}", "start")
    X = lambda us: 70 + us * 0.84
    ax_y = 330
    f.arrow(40, ax_y, 586, ax_y, INK, 2.5, 13)
    f.tex(590, ax_y - 22, r"t\ (\mu\text{s})", "end")
    for us, lab in ((0, "0"), (t, "260"), (2 * t, "520")):
        f.line(X(us), ax_y - 6, X(us), ax_y + 8, INK, 2); f.tex(X(us), ax_y + 28, lab, "middle")
    for us in (0, t):
        f.rect(X(us) - 5, ax_y - 82, 10, 82, COLD, INK, 1.5)
    for us in (t, 2 * t):
        f.rect(X(us) - (14 if us < 2 * t else 4), ax_y - 40, 8, 40, HOT, INK, 1.5)
    f.tex(X(0) - 6, ax_y - 102, r"\text{pulssi 1}", "start", COLD)
    f.tex(X(t), ax_y - 102, r"\text{pulssi 2}", "middle", COLD)
    f.tex(X(t) - 22, ax_y - 30, r"\text{kaiku 1}", "end", HOT)
    f.tex(X(2 * t) - 14, ax_y - 62, r"\text{kaiku 2}", "end", HOT)
    f.line(X(0), 384, X(t), 384, INK, 2)
    for us in (0, t): f.line(X(us), 376, X(us), 392, INK, 2)
    f.tex((X(0) + X(t)) / 2, 414, r"t = \tfrac{2d}{v} \approx 260\,\mu\text{s}", "middle")
    return f.svg()


FIGURES = {"tikkaat": tikkaat, "huojunta": huojunta, "matkaero": matkaero, "tsunami-ranta": tsunami_ranta, "pulssit": pulssit}
if __name__ == "__main__":
    for k, fn in FIGURES.items():
        (HERE / f"{k}.svg").write_text(fn() + "\n"); print(k)
