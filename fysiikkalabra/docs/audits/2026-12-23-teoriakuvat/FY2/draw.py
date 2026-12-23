"""Draft theory figures of FY2 (not on any page yet). `python draw.py` writes the SVGs beside this file."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT, ALUMINIUM, IRON, WATER_LIGHT, fi, n

P_NOM, P_AVE = 5.0, 1.5                                  # MW; 1,5 MW is given in the Pysähdy after the paragraph (1,6 would be the later example's answer)
def _raw(t): return math.sin(7.3 * t + 1) + 0.7 * math.sin(17 * t + 2) + 0.5 * math.sin(31 * t) + 0.6 * math.sin(67 * t + 4)
N = 240
def series():
    """An invented wind-turbine power series 0…5 MW whose mean is exactly 1,5 MW (bisection on the offset)."""
    lo, hi = -5.0, 8.0
    for _ in range(60):
        off = (lo + hi) / 2
        v = [min(P_NOM, max(0.0, off + 1.9 * _raw(i / (N - 1)))) for i in range(N)]
        m = (sum(v) - (v[0] + v[-1]) / 2) / (N - 1)          # trapezium mean = area under the drawn line
        lo, hi = (off, hi) if m < P_AVE else (lo, off)
    return v, m
V, MEAN = series()


def wind():
    f = Fig("d2-wind", 480, "Kaavakuva keksitystä tuulivoimalan vuodesta: teho ajan funktiona vaihtelee nollan ja "
            "nimellistehon 5 MW (katkoviiva) välillä. Vaakaviiva näyttää keskitehon 1,5 MW. Keskitehon yläpuolelle "
            "jäävät alueet (oranssi) ovat pinta-alaltaan yhtä suuret kuin alapuolelle jäävät aukot (sininen), joten "
            "käyrän alle ja keskitehon viivan alle jää yhtä suuri pinta-ala, sama energia.")
    ax = Axes(f, (80, 300), (520, 40), x=(0, 1), y=(0, 5), xticks=[], yticks=[1, 2, 3, 4, 5], xlabel="", ylabel=r"P\ (\text{MW})")
    pts = [(i / (N - 1), v) for i, v in enumerate(V)]
    fine = []                                            # split the segments where the curve crosses the mean
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        fine.append((a, va))
        if (va - P_AVE) * (vb - P_AVE) < 0: fine.append((a + (b - a) * (P_AVE - va) / (vb - va), P_AVE))
    fine.append(pts[-1])
    ax.area([(0, P_AVE)] + [(t, max(v, P_AVE)) for t, v in fine] + [(1, P_AVE)], HEAT, 0.55)
    ax.area([(0, P_AVE)] + [(t, min(v, P_AVE)) for t, v in fine] + [(1, P_AVE)], COLD, 0.3)
    ax.line(pts, INK, 2.5)
    f.line(ax.x0, ax.Y(5), ax.x1, ax.Y(5), INK, 2.5, "10 7")
    ax.line([(0, P_AVE), (1, P_AVE)], HOT, 4)
    f.tex(300, 322, r"\text{aika (yksi vuosi), keksitty esimerkki} \rightarrow", "middle")
    f.line(90, 364, 150, 364, INK, 2.5, "10 7"); f.tex(164, 364, r"\text{nimellisteho } 5\,\text{MW}", "start")
    f.line(90, 400, 150, 400, HOT, 4); f.tex(164, 400, r"\text{keskiteho } 1{,}5\,\text{MW}", "start", HOT)
    f.rect(90, 424, 26, 22, HEAT_LIGHT, HEAT, 2); f.tex(126, 436, r"\text{ylitykset}", "start")
    f.rect(280, 424, 26, 22, COLD_LIGHT, COLD, 2); f.tex(316, 436, r"\text{vajeet}", "start")
    f.tex(90, 466, r"\text{ylitykset ja vajeet: yhtä suuri ala}", "start", size=22)
    return f.svg()


def _wave(f, x, y, h):
    f.path(f"M{n(x)},{n(y)} q-9,{n(-h/6)} 0,{n(-h/3)} t0,{n(-h/3)} t0,{n(-h/3)}", stroke=HOT, w=3.5)
    f.path(f"M{n(x)},{n(y-h-14)} l-7,13 h14 Z", HOT)


def lines():
    f = Fig("d2-lines", 620, "Kaaviokuva, ei mittakaavassa: kaksi voimalinjaa, joissa on samanlainen johdin, siirtää saman tehon P. Ylemmässä jännite "
            "on pieni ja sähkövirta suuri (leveä nuoli), ja johdin lämpenee paljon (monta lämpönuolta). Alemmassa "
            "jännite on suuri ja sähkövirta pieni (kapea nuoli), ja johdin lämpenee vähän (yksi lämpönuoli).")
    f.tex(300, 24, r"\text{sama siirretty teho } P", "middle", size=28)
    for k, (top, wid, waves, t1, t2) in enumerate(((70, 46, 5, r"\text{pieni jännite, suuri virta}", r"\text{johdin lämpenee paljon}"),
                                                   (370, 12, 1, r"\text{suuri jännite, pieni virta}", r"\text{johdin lämpenee vähän}"))):
        yw = top + 120
        f.tex(300, top, t1, "middle")
        f.rect(20, yw - 45, 100, 90, ALUMINIUM, INK, 2.5, 8); f.tex(70, yw, r"\text{lähde}", "middle", size=22)
        f.rect(480, yw - 45, 100, 90, "#eef5f9", INK, 2.5, 8); f.tex(530, yw, r"\text{käyttö}", "middle", size=22)
        f.line(120, yw, 480, yw, IRON, 8)
        f.block_arrow(150, yw + 40, 450, yw + 40, INK, wid / 2 + 4, wid + 6, 30)
        f.tex(300, yw + 40 + wid / 2 + 26, r"\text{virta } I", "middle")
        for i in range(waves):
            x = 300 if waves == 1 else 170 + i * 65
            _wave(f, x, yw - 12, 48)
        f.tex(300, yw + wid / 2 + 100, t2, "middle", HOT)
    f.line(20, 340, 580, 340, RULE, 2, "8 6")
    return f.svg()


KUL = [11.3, 11.9, 12.6, 13.1, 12.7, 11.4, 10.8]; YDIN = 4.3; TUULI = [6.4, 5.1, 2.2, 0.4, 1.1, 3.6, 5.8]
MUU = [round(k - YDIN - t, 1) for k, t in zip(KUL, TUULI)]


def week():
    f = Fig("d2-week", 520, "Pinottu pylväskuva mittakaavassa: keksitty tammikuinen esimerkkiviikko, vuorokauden keskitehot gigawatteina. Jokaisen "
            "päivän pylvään korkeus on kulutus, ja se jakautuu ydinvoimaan (4,3 GW joka päivä), tuulivoimaan ja muulla "
            "tuotannolla katettavaan osaan. Muu tuotanto: ma 0,6, ti 2,5, ke 6,1, to 8,4, pe 7,3, la 3,5 ja su 0,7 GW. "
            "Torstaina tuulta on vähän ja muun tuotannon osuus suurin.")
    ax = Axes(f, (70, 390), (550, 60), x=(0, 7), y=(0, 14), xticks=[], yticks=[2, 4, 6, 8, 10, 12, 14],
              xlabel="", ylabel=r"P\ (\text{GW})")
    for i, day in enumerate(["ma", "ti", "ke", "to", "pe", "la", "su"]):
        x = ax.X(i + 0.5) - 24
        for lo, hi, col in ((0, YDIN, IRON), (YDIN, YDIN + TUULI[i], WATER_LIGHT), (YDIN + TUULI[i], KUL[i], HEAT_LIGHT)):
            f.rect(x, ax.Y(hi), 48, ax.Y(lo) - ax.Y(hi), col, INK, 2)
        f.tex(x + 24, ax.Y(KUL[i]) - 16, fi(MUU[i], 1), "middle", HOT, size=22)
        f.tex(x + 24, 414, r"\text{%s}" % day, "middle")
    for i, (col, lab) in enumerate(((HEAT_LIGHT, r"\text{muu tuotanto (luku pylvään päällä)}"), (WATER_LIGHT, r"\text{tuulivoima}"), (IRON, r"\text{ydinvoima}"))):
        y = 448 + i * 30
        f.rect(100, y - 11, 26, 22, col, INK, 2); f.tex(138, y, lab, "start", size=22)
    return f.svg()


def kwh():
    f = Fig("d2-kwh", 620, "Kaksi (t, P)-kuvaajaa samassa mittakaavassa. Ylemmässä 2 kW:n teho vaikuttaa puoli tuntia: "
            "kapea ja korkea suorakulmio. Alemmassa 0,1 kW:n teho vaikuttaa kymmenen tuntia: leveä ja matala "
            "suorakulmio. Kummankin pinta-ala on 1 kWh.")
    for k, (top, P, t, lab) in enumerate(((40, 2.0, 0.5, r"2\,\text{kW} \cdot 0{,}5\,\text{h} = 1\,\text{kWh}"),
                                          (350, 0.1, 10, r"0{,}1\,\text{kW} \cdot 10\,\text{h} = 1\,\text{kWh}"))):
        ax = Axes(f, (80, top + 220), (500, top + 20), x=(0, 10), y=(0, 2), xticks=[2, 4, 6, 8, 10], yticks=[1, 2],
                  xlabel=r"t\ (\text{h})", ylabel=r"P\ (\text{kW})")
        f.rect(ax.X(0), ax.Y(P), ax.X(t) - ax.X(0), ax.Y(0) - ax.Y(P), HEAT_LIGHT, HEAT, 2)
        f.tex(ax.X(5.5), ax.Y(1.4), lab, "middle", bg=True)
        f.line(ax.X(3.0), ax.Y(1.2), ax.X(t) + 4 if k == 0 else ax.X(3.0), ax.Y(1.0) if k == 0 else ax.Y(P) - 4, MUTED, 1.5)
    return f.svg()


# NOAA Mauna Loa annual means, whole ppm (2005-2020 and 1960/1980/2000 as in fy2-8 L2-05/L3-04)
CO2 = [(1960, 317), (1965, 320), (1970, 326), (1975, 331), (1980, 339), (1985, 346), (1990, 354), (1995, 361),
       (2000, 370), (2005, 380), (2010, 390), (2015, 401), (2020, 414)]


def co2():
    f = Fig("d2-co2", 440, "Kuvaaja: ilmakehän hiilidioksidipitoisuus Mauna Loan mittausasemalla vuosina 1960–2020 "
            "viiden vuoden välein. Pitoisuus kasvaa 317 ppm:stä 414 ppm:ään. Katkoviiva näyttää "
            "esiteollisen tason 280 ppm. Pystyakseli alkaa arvosta 260 ppm eikä nollasta.")
    ax = Axes(f, (96, 340), (500, 50), x=(1955, 2025), y=(260, 440), xticks=[1960, 1980, 2000, 2020],
              yticks=[280, 320, 360, 400, 440], xlabel="", ylabel=r"c\ (\text{ppm})", origin_label=False)
    f.line(ax.x0, ax.Y(280), ax.x1, ax.Y(280), HOT, 3, "10 7")
    f.tex(ax.X(2023), ax.Y(280) - 20, r"\text{esiteollinen taso } 280\,\text{ppm}", "end", HOT)
    ax.line(CO2, INK, 3.5)
    for y, c in CO2: ax.point(y, c, INK, 5)
    f.tex(ax.X(1960), ax.Y(317) - 24, r"317", "middle")
    f.tex(ax.X(2020) - 14, ax.Y(414) - 16, r"414", "end")
    f.tex(300, 396, r"\text{vuosi}", "middle")
    return f.svg()


META = {
 "wind": (wind, "Nimellisteho ja keskiteho", "fy2-6, ”Nimellisteho ja keskiteho” -kappaleen jälkeen (`lesson.md:163`), ennen Pysähdy-kysymystä.",
          "UUSI: ”Kuvassa keskitehon viivan alle jäävä ala on yhtä suuri kuin käyrän alle jäävä ala: kumpikin on vuoden energia.”"),
 "lines": (lines, "Pien- ja suurjännitejohto", "fy2-7, ”Miksi pitkä matka siirretään korkealla jännitteellä” -kappaleen jälkeen (`lesson.md:31`).", "UUSI: ”Kuva on kaaviokuva eikä mittakaavassa: johdin on kummassakin samanlainen.”"),
 "week": (week, "Viikon pinotut pylväät", "fy2-6, tutkimuksen data-viikko-kohdan ratkaisu (`inquiry.json`, `solution`), ei tehtävän näkyviin, koska torstain erotus on vastaus.",
          "NYT: (vain taulukko) → UUSI: ”Kuvassa pylvään korkeus on kulutus, ja ylin osa on se, mitä ydin- ja tuulivoima eivät kata.”"),
 "kwh": (kwh, "1 kWh pinta-aloina", "fy2-3, Kilowattitunti-kohta, kaavan $\\text{kW}\\cdot\\text{h} = \\text{kWh}$ jälkeen (`lesson.md:108`).",
         "UUSI: ”Kuvassa suorakulmion pinta-ala on energia: pienitehoinen laite voi pitkässä ajassa käyttää yhtä paljon energiaa kuin suuritehoinen lyhyessä.”"),
 "co2": (co2, "Hiilidioksidi 1960–2020", "fy2-8, hiilidioksidin pitoisuutta käsittelevän kappaleen jälkeen (`lesson.md:33`).",
         "UUSI: ”Kuvaaja näyttää Mauna Loan mittausaseman vuosikeskiarvoja viiden vuoden välein (NOAA); katkoviiva on esiteollinen taso.”"),
}
if __name__ == "__main__":
    here = pathlib.Path(__file__).parent
    for name, (fn, *_) in META.items(): (here / f"{name}.svg").write_text(fn() + "\n")
    print("wind mean", round(MEAN, 6), "max", max(V), "min", min(V), "muu", MUU)
