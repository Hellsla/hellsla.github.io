"""Draft theory figures of FY3 (not on any page yet). `python draw.py` writes the SVGs beside this file."""
import math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "scripts"))
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, GLASS, COLD, COLD_LIGHT, HEAT, HEAT_LIGHT, HOT,
                    HOT_LIGHT, ALUMINIUM, WATER, WATER_LIGHT, ICE, ICE_EDGE, fi, n)

def psat(t): return 0.61121 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t)))   # kPa, water (Buck)
MAFY = [(10, 1.227), (20, 2.339), (30, 4.246), (100, 101.325)]


def saturation():
    f = Fig("d3-psat", 820, "Kaksi kuvaajaa mittakaavassa: kylläisen vesihöyryn paine lämpötilan funktiona. Ylempi: käyrä "
            "nousee jyrkästi, ja se saavuttaa normaalin ilmanpaineen 101,3 kPa (katkoviiva) lämpötilassa 100 °C, "
            "kiehumispisteessä. Alempi, suurennos välillä 0–40 °C: ilma, jonka lämpötila on 30 °C ja vesihöyryn "
            "osapaine 2,34 kPa, on käyrän alapuolella (suhteellinen kosteus 55 %). Kun ilma jäähtyy ja osapaine pysyy "
            "samana, piste siirtyy vasemmalle käyrälle 20 °C:ssa, joka on kastepiste.")
    ax = Axes(f, (96, 320), (480, 60), x=(0, 110), y=(0, 140), xticks=[20, 40, 60, 80, 100], yticks=[40, 80, 120],
              xlabel=r"T\ ({}^\circ\text{C})", ylabel=r"p\ (\text{kPa})")
    ax.curve(psat, 0, 108, COLD, 3.5)
    f.line(ax.x0, ax.Y(101.325), ax.x1, ax.Y(101.325), HOT, 2.5, "10 7")
    f.tex(ax.x0 + 12, ax.Y(101.325) - 20, r"\text{ilmanpaine } 101{,}3\,\text{kPa}", "start", HOT, size=22)
    ax.point(100, 101.325, HOT, 8)
    f.line(ax.X(89), ax.Y(88), ax.X(98.5), ax.Y(99), MUTED, 1.5)
    f.tex(ax.X(88), ax.Y(88), r"\text{kiehumispiste}", "end", size=22)
    f.tex(ax.X(52), ax.Y(45), r"\text{neste}", "middle", MUTED); f.tex(ax.X(90), ax.Y(18), r"\text{kaasu}", "middle", MUTED)
    # zoom
    f.tex(300, 402, r"\text{suurennos } 0\text{–}40\,{}^\circ\text{C}", "middle")
    z = Axes(f, (96, 720), (480, 470), x=(0, 40), y=(0, 8), xticks=[10, 20, 30, 40], yticks=[2, 4, 6, 8],
             xlabel=r"T\ ({}^\circ\text{C})", ylabel=r"p\ (\text{kPa})")
    z.curve(psat, 0, 39, COLD, 3.5)
    for t, p in MAFY[:3]: z.point(t, p, COLD, 6)
    f.line(z.X(30), z.Y(2.339), z.X(30), z.y0, MUTED, 1.5, "6 5")
    f.line(z.X(20), z.Y(2.339), z.X(20), z.y0, MUTED, 1.5, "6 5")
    f.arrow(z.X(30) - 8, z.Y(2.339), z.X(20) + 10, z.Y(2.339), INK, 3, 15)
    z.point(30, 2.339, INK, 8)
    f.tex(z.X(31), z.Y(1.55), r"\text{ilman höyry}", "start", size=22)
    f.tex(z.X(25), z.Y(1.55), r"\text{jäähtyy}", "middle", size=22)
    f.line(z.X(20), z.Y(2.339) - 8, z.X(15), z.Y(4.5), MUTED, 1.5)
    f.tex(z.X(15), z.Y(5.0), r"\text{kastepiste } 20\,{}^\circ\text{C}", "middle")
    f.tex(z.X(27), z.Y(6.4), r"\text{kylläinen höyry}", "end", COLD)
    f.tex(300, 796, r"\text{ilman suhteellinen kosteus: } 2{,}34 : 4{,}25 \approx 55\,\%", "middle", size=22)
    return f.svg()


def cycle():
    f = Fig("d3-cycle", 440, "(V, p)-kaaviokuva lämpövoimakoneen kierrosta: (1) kaasua lämmitetään, ja se laajenee suuremmassa paineessa, "
            "(2) kaasu jäähdytetään samassa tilavuudessa pienempään paineeseen, (3) kaasua jäähdytetään, ja se puristetaan takaisin "
            "pienemmässä paineessa ja (4) kaasu lämmitetään samassa tilavuudessa takaisin suurempaan paineeseen. "
            "Kierron rajaama suorakulmion ala on kaasun nettotyö: laajenemisessa tehty työ on suurempi kuin "
            "paluuseen kuluva työ.")
    ax = Axes(f, (80, 360), (500, 60), x=(0, 10), y=(0, 6), xticks=[], yticks=[], xlabel=r"V", ylabel=r"p", origin_label=True)
    a, b, lo, hi = 3, 8, 1.6, 4.6
    ax.area([(a, lo), (b, lo), (b, hi), (a, hi)], HEAT, 0.3)
    ax.line([(a, hi), (b, hi), (b, lo), (a, lo), (a, hi)], INK, 4)
    m = (a + b) / 2
    for x1, y1, x2, y2 in ((m - .3, hi, m + .3, hi), (b, 3.4, b, 2.8), (m + .3, lo, m - .3, lo), (a, 2.8, a, 3.4)):
        f.arrow(ax.X(x1), ax.Y(y1), ax.X(x2), ax.Y(y2), INK, 4, 22)
    f.tex(ax.X(m), ax.Y(hi) - 52, r"\text{1. laajeneminen}", "middle"); f.tex(ax.X(m), ax.Y(hi) - 22, r"\text{lämmitys}", "middle", HOT, size=22)
    f.tex(ax.X(b) + 10, ax.Y(3.3), r"\text{2.}", "start"); f.tex(ax.X(b) + 10, ax.Y(2.55) + 6, r"\text{jäähdytys}", "start", COLD, size=22)
    f.tex(ax.X(m), ax.Y(lo) + 24, r"\text{3. puristus}", "middle"); f.tex(ax.X(m), ax.Y(lo) + 54, r"\text{jäähdytys}", "middle", COLD, size=22)
    f.tex(ax.X(a) - 10, ax.Y(3.3), r"\text{4.}", "end"); f.tex(ax.X(a) - 10, ax.Y(2.55) + 6, r"\text{lämmitys}", "end", HOT, size=22)
    f.tex(ax.X(m), ax.Y(3.1), r"\text{nettotyö}", "middle", size=28)
    f.tex(300, 420, r"\text{ala = laajenemisen työ} - \text{paluun työ}", "middle")
    return f.svg()


def _cup(f, y, spots, water):
    """A beaker 100 wide, top y; water height and the ice cubes' places (they float, or lie on the bottom)."""
    x = 260
    if water: f.rect(x, y + 90 - water, 100, water, WATER_LIGHT)
    for dx, dy in spots: f.rect(x + dx, y + dy, 30, 28, ICE, ICE_EDGE, 2.5, 4)
    f.path(f"M{x},{y} V{y+90} H{x+100} V{y}", stroke=INK, w=3)


def states():
    f = Fig("d3-states", 820, "Kaavakuva, ei mittakaavassa: pystyakselilla lämpö Q_v, jonka vesi luovuttaa jäähtyessään 0 °C:seen ja joka kasvaa "
            "ylöspäin. Kolme rajaa jakaa akselin neljään lopputilaan. Rajan Q_j yläpuolella: kaikki jää sulaa ja "
            "astiassa on vettä yli 0 °C:ssa. Rajojen Q_j,läm ja Q_j välissä: 0 °C, jäätä ja vettä, jäätä vähemmän "
            "kuin alussa. Rajojen Q_j,läm − s·m_v ja Q_j,läm välissä: 0 °C, jäätä ja vettä, jäätä enemmän kuin "
            "alussa, koska osa vedestä jäätyy. Alimman rajan alapuolella: pelkkää jäätä alle 0 °C:ssa (mahdollista "
            "vain, kun kylmää jäätä on paljon veteen verrattuna). Jos jää on alussa 0 °C:ssa, kahta alinta aluetta ei ole.")
    f.arrow(200, 730, 200, 30, INK, 3, 16)
    f.tex(188, 40, r"Q_\text{v}", "end", size=30)
    bounds = (200, 380, 560)
    for y, lab in zip(bounds, (r"Q_\text{j}", r"Q_\text{j,läm}", r"Q_\text{j,läm} - s m_\text{v}")):
        f.line(186, y, 580, y, INK, 2.5, "9 6")
        f.tex(176, y, lab, "end")
    rows = ((60, [], 62, r"\text{vain vettä}", r"T > 0\,{}^\circ\text{C}", r"\text{kaikki jää sulaa}"),
            (238, [(12, 32), (56, 32)], 55, r"\text{jäätä ja vettä}", r"T = 0\,{}^\circ\text{C}", r"\text{jäätä sulaa}"),
            (418, [(17, 62), (53, 62), (2, 36), (35, 36), (68, 36)], 45, r"\text{jäätä ja vettä}", r"T = 0\,{}^\circ\text{C}", r"\text{vettä jäätyy}"),
            (600, [(2, 62), (35, 62), (68, 62), (17, 34), (53, 34), (35, 6)], 0, r"\text{vain jäätä}", r"T < 0\,{}^\circ\text{C}", r"\text{kaikki vesi jäätyy}"))
    for y, spots, water, a, b, c in rows:
        _cup(f, y, spots, water)
        f.tex(380, y + 16, a, "start"); f.tex(380, y + 50, b, "start"); f.tex(380, y + 84, c, "start", MUTED, size=22)
    f.tex(300, 744, r"\text{alku: vesi } {>}\,0\,{}^\circ\text{C},\ \text{jää } {\le}\,0\,{}^\circ\text{C}", "middle", MUTED, size=22)
    f.tex(300, 774, r"\text{alimmat alueet ovat mahdollisia vain,}", "middle", size=22)
    f.tex(300, 802, r"\text{kun jää on kylmää (alin: myös paljon)}", "middle", size=22)
    return f.svg()


def manometer():
    f = Fig("d3-mano", 490, "Kaavakuva: U-putkimanometri. Vasen haara on yhdistetty suljettuun kaasusäiliöön, jonka "
            "paine on p, ja oikea haara on avoin ilmakehään, jonka paine on p_0. Kaasun puoleinen vedenpinta on "
            "alempana kuin avoimen haaran pinta. Vaakasuora katkoviiva kaasun puoleisen pinnan tasolla on "
            "vertailutaso, ja pintojen korkeusero Δh mitataan sen yläpuolelta avoimen haaran pintaan.")
    xl, xr, w, bottom = 200, 360, 56, 420
    lv_g, lv_o = 300, 190
    # tube: outer and inner walls as one U
    outer = f"M{xl},110 V{bottom-40} Q{xl},{bottom+20} {xl+60},{bottom+20} H{xr+w-60} Q{xr+w},{bottom+20} {xr+w},{bottom-40} V90"
    inner = f"M{xl+w},110 V{bottom-50} Q{xl+w},{bottom-36} {xl+w+20},{bottom-36} H{xr-20} Q{xr},{bottom-36} {xr},{bottom-50} V90"
    water = (f"M{xl},{lv_g} V{bottom-40} Q{xl},{bottom+20} {xl+60},{bottom+20} H{xr+w-60} Q{xr+w},{bottom+20} {xr+w},{bottom-40} "
             f"V{lv_o} H{xr} V{bottom-50} Q{xr},{bottom-36} {xr-20},{bottom-36} H{xl+w+20} Q{xl+w},{bottom-36} {xl+w},{bottom-50} V{lv_g} Z")
    f.path(water, WATER_LIGHT)
    f.path(outer, stroke=INK, w=3); f.path(inner, stroke=INK, w=3)
    f.line(xl, lv_g, xl + w, lv_g, WATER, 3); f.line(xr, lv_o, xr + w, lv_o, WATER, 3)
    # gas tank on the left arm
    f.rect(40, 24, 216, 90, ALUMINIUM, INK, 3, 14)
    f.tex(148, 48, r"\text{kaasusäiliö}", "middle"); f.tex(148, 92, r"p", "middle", size=30)
    f.tex(xr + w / 2, 30, r"\text{ilmakehä}", "middle"); f.tex(xr + w / 2, 68, r"p_0", "middle", size=30)
    f.line(120, lv_g, 500, lv_g, MUTED, 2.5, "10 7")
    f.tex(40, lv_g + 30, r"\text{vertailutaso}", "start")
    f.line(xr + w, lv_o, 500, lv_o, MUTED, 1.5)
    f.arrow(470, (lv_g + lv_o) / 2, 470, lv_o + 1, INK, 2.5, 14); f.arrow(470, (lv_g + lv_o) / 2, 470, lv_g - 1, INK, 2.5, 14)
    f.tex(486, (lv_g + lv_o) / 2, r"\Delta h", "start", size=30)
    f.tex(300, 466, r"\text{vesi}", "middle")
    return f.svg()


def balance():
    f = Fig("d3-balance", 740, "Maanpinnan energiatase neliömetriä kohti, nuolten leveys mittakaavassa. Ilman "
            "ilmakehää: maanpintaan imeytyy Auringosta 240 W/m² ja pinta säteilee 240 W/m². Ilmakehän kanssa: "
            "maanpintaan tulee Auringosta 240 W/m² ja ilmakehästä alas 150 W/m², ja pinta säteilee ylös 390 W/m². "
            "Kummassakin tuleva teho on yhtä suuri kuin lähtevä. Kuva näyttää vain maanpinnan omat energiavirrat yksinkertaisessa mallissa.")
    k = 0.2                                            # units per W/m²
    def ground(y): f.rect(20, y, 560, 40, "#d9b26a", INK, 2.5); f.tex(300, y + 20, r"\text{maanpinta}", "middle", size=22)
    f.tex(300, 24, r"\text{ilman ilmakehää}", "middle", size=28)
    ground(250)
    f.block_arrow(170, 56, 170, 248, HEAT, 240 * k, 240 * k + 22, 30)
    f.block_arrow(430, 248, 430, 56, HOT, 240 * k, 240 * k + 22, 30)
    f.tex(135, 120, r"240", "end"); f.tex(135, 152, r"\text{Aurinko}", "end", size=22)
    f.tex(475, 120, r"240", "start"); f.tex(475, 152, r"\text{säteily}", "start", size=22)
    f.line(20, 320, 580, 320, RULE, 2, "8 6")
    f.tex(300, 350, r"\text{ilmakehän kanssa}", "middle", size=28)
    f.rect(20, 420, 560, 100, GLASS, COLD_LIGHT, 2.5)
    ground(660)
    f.block_arrow(100, 384, 100, 658, HEAT, 240 * k, 240 * k + 22, 30)
    f.block_arrow(240, 510, 240, 658, HOT_LIGHT, 150 * k, 150 * k + 22, 30)
    f.block_arrow(450, 658, 450, 510, HOT, 390 * k, 390 * k + 22, 34)
    f.tex(330, 445, r"\text{ilmakehä}", "middle")
    f.tex(135, 580, r"240", "start"); f.tex(135, 610, r"\text{Aurinko}", "start", size=22)
    f.tex(268, 580, r"150", "start"); f.tex(268, 610, r"\text{alas}", "start", size=22)
    f.tex(505, 580, r"390", "start"); f.tex(505, 610, r"\text{ylös}", "start", size=22)
    f.tex(300, 726, r"\text{W/m}^2,\ \text{yksinkertaisen mallin esimerkkiarvot}", "middle", size=22)
    return f.svg()


META = {
 "saturation": (saturation, "Kylläisen vesihöyryn paine ja kastepiste", "fy3-7, ”Kylläinen höyry”, taulukon ja lähderivin jälkeen (`lesson.md:92`).",
     "NYT: ”Höyrynpainekäyrä on sama käyrä kuin…” → UUSI ensin: ”Kuvan ylempi käyrä on höyrynpainekäyrä. Alemmassa suurennoksessa $30\\,{}^\\circ\\text{C}$:n ilma jäähtyy kastepisteeseen.”"),
 "cycle": (cycle, "Lämpövoimakoneen kierto", "fy3-11, ”Lämpövoimakone toistaa liikettään” -kappaleen jälkeen (`lesson.md:28`).",
     "UUSI: ”Kuvassa on yksinkertaistettu kierros. Kierron rajaama ala on nettotyö.”"),
 "states": (states, "Neljä lopputilaa", "fy3-14, mahdollisten lopputilanteiden listan jälkeen (`lesson.md:78–85`).",
     "UUSI: ”Kuvassa sama vertailu näkyy akselilla: etsi ensin, minkä rajojen väliin $Q_\\text{v}$ jää.”"),
 "manometer": (manometer, "U-putkimanometri", "fy3-4, tehtävän L2-07 tehtävänanto (`exercises.json`, `\"figure\"`). Ei näytä lukuja eikä vastausta.", ""),
 "balance": (balance, "Maanpinnan energiatase", "fy3-12, tutkimuksen ”tase”-tehtävä, ennusteen ”tase-ennusta” jälkeen (`inquiry.json`).", ""),
}
if __name__ == "__main__":
    here = pathlib.Path(__file__).parent
    for name, (fn, *_) in META.items(): (here / f"{name}.svg").write_text(fn() + "\n")
    for t, p in MAFY: print(t, round(psat(t), 3), p)
