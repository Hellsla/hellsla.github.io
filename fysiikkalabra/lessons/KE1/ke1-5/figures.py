"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py ke1-5` writes them into lesson.md.
Particle pictures are models ("ei mittakaavassa"): one colour and shape per element, never a letter that looks like
an element symbol. All drawings on the page's beige, no white cards."""
import math
from figlib import (Fig, Axes, INK, MUTED, WHITE, RULE, GLASS, WATER_LIGHT, WATER, HEAT, HEAT_LIGHT, HOT, COLD,
                    COLD_LIGHT, GOOD, GOOD_LIGHT, ICE, ICE_EDGE, METAL_EDGE, ALUMINIUM, SAND, SAND_LIGHT, GRAIN, n)
import herolib as H


# --- particles: one colour and shape per element ---
def disc(f, x, y, r=11): f.circle(x, y, r, COLD, INK, 2)                                  # element 1: blue circle
def square(f, x, y, r=10): f.rect(x - r, y - r, 2 * r, 2 * r, HEAT, INK, 2, 3)           # element 2: orange square
def triangle(f, x, y, r=13):                                                             # element 3: green triangle
    f.path(f"M{n(x)},{n(y - r)} L{n(x + r)},{n(y + r * 0.75)} L{n(x - r)},{n(y + r * 0.75)} Z", GOOD, INK, 2)


def pair(f, x, y, kind, ang):
    """A molecule of two equal atoms."""
    d = 11 if kind is disc else 10
    for s in (-1, 1):
        kind(f, x + s * d * math.cos(ang), y + s * d * math.sin(ang))


def compound(f, x, y, ang):
    """A molecule of one blue circle and two orange squares."""
    ux, uy = math.cos(ang), math.sin(ang)
    for s in (-1, 1):
        a = ang + s * 0.95
        square(f, x + 19 * math.cos(a), y + 19 * math.sin(a), 8)
    disc(f, x, y, 13)


def spots(x0, y0, cols, rows, dx, dy, seed):
    for j in range(rows):
        for i in range(cols):
            k = j * cols + i
            yield x0 + i * dx + 14 * (H.rnd(k, seed) - 0.5), y0 + j * dy + 14 * (H.rnd(k + 40, seed) - 0.5), k


def hero():
    f = Fig("ke15-hero", 600, "Kuvitus: lasi mehua ja appelsiinin puolikkaita. Lasista on suurennus, jossa näkyy monenlaisia "
            "hiukkasia: paljon sinisiä, joukossa oransseja neliöitä ja vihreitä kolmioita. Suurennos on malli eikä mittakaavassa.",
            width=1200, hero=True)
    f.defs_add(f'<linearGradient id="ke15h-juice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HEAT_LIGHT}"/><stop offset="1" stop-color="{HEAT}"/></linearGradient>')
    f.rect(130, 520, 520, 24, SAND, INK, 2.5, 6)
    f.path("M330,180 L355,510 Q357,520 369,520 H471 Q483,520 485,510 L510,180 Z", GLASS, INK, 4)
    f.path("M340,265 Q372,254 405,265 T470,265 T502,265 L485,510 Q483,520 471,520 H369 Q357,520 355,510 Z", "url(#ke15h-juice)")
    f.path("M330,180 L355,510 Q357,520 369,520 H471 Q483,520 485,510 L510,180", "none", INK, 4)
    f.line(455, 150, 405, 420, HOT, 12, cap="round")
    for cx, r in ((210, 70), (600, 52)):
        f.circle(cx, 520 - r, r, HEAT, INK, 3)
        f.circle(cx, 520 - r, r * 0.8, HEAT_LIGHT)
        for k in range(8):
            a = 2 * math.pi * k / 8
            f.line(cx, 520 - r, cx + r * 0.76 * math.cos(a), 520 - r + r * 0.76 * math.sin(a), WHITE, 4)
    f.circle(455, 370, 18, "none", INK, 4)
    f.line(465, 355, 760, 130, INK, 2.5, "8 8"); f.line(466, 385, 770, 500, INK, 2.5, "8 8")
    f.circle(890, 300, 215, HEAT_LIGHT, INK, 5)
    for x, y, k in spots(765, 165, 5, 5, 62, 66, 3):
        if (x - 890) ** 2 + (y - 300) ** 2 > 190 ** 2: continue
        if k in (3, 11, 17): square(f, x, y, 17)
        elif k in (7, 21): triangle(f, x, y, 21)
        else: disc(f, x, y, 19)
    return f.svg()


def hiukkaset():
    f = Fig("ke15-hiuk", 560, "Neljä hiukkasmallia, ei mittakaavassa. Alkuaine atomeina: vain samanlaisia yksittäisiä sinisiä ympyröitä. "
            "Alkuaine molekyyleinä: vain molekyylejä, joissa on kaksi samanlaista sinistä ympyrää. Yhdiste: vain molekyylejä, joissa on "
            "yksi sininen ympyrä ja kaksi oranssia neliötä. Seos: sinisten ympyröiden pareja ja yksittäisiä vihreitä kolmioita.")
    f.line(300, 20, 300, 540, RULE, 2, "6 6"); f.line(20, 280, 580, 280, RULE, 2, "6 6")
    for cx, cy, t1, t2 in ((150, 30, "alkuaine", "atomeina"), (450, 30, "alkuaine", "molekyyleinä"), (150, 305, "yhdiste", None), (450, 305, "seos", None)):
        f.tex(cx, cy, r"\text{%s}" % (t1 + (" " + t2 if t2 else "")), "middle", w=290, size=26)
    for x, y, k in spots(55, 90, 4, 3, 63, 66, 1): disc(f, x, y, 14)
    for x, y, k in spots(355, 90, 3, 3, 90, 66, 2): pair(f, x, y, disc, k * 1.7)
    for x, y, k in spots(55, 370, 3, 3, 90, 66, 5): compound(f, x, y, k * 2.1)
    for x, y, k in spots(355, 370, 4, 3, 63, 66, 4):
        if k % 2: pair(f, x, y, disc, k * 1.1)
        else: triangle(f, x, y, 15)
    return f.svg()


def luokittelu():
    f = Fig("ke15-puu", 500, "Luokittelukaavio: aine jakautuu puhtaaseen aineeseen ja seokseen. Puhdas aine on joko alkuaine "
            "(esimerkiksi helium) tai yhdiste (esimerkiksi vesi). Seos on homogeeninen (esimerkiksi suolavesi) tai heterogeeninen "
            "(esimerkiksi graniitti).")
    def box(x, y, w, h, fill): f.rect(x, y, w, h, fill, INK, 2.5, 10)
    f.line(300, 70, 300, 100, INK, 3); f.line(150, 100, 450, 100, INK, 3)
    for x in (150, 450): f.line(x, 100, x, 130, INK, 3)
    for x in (30, 330):
        f.line(x, 190, x, 390, INK, 3)
        for y in (265, 390): f.line(x, y, x + 20, y, INK, 3)
    box(230, 20, 140, 50, SAND_LIGHT); f.tex(300, 45, r"\text{aine}", "middle", w=130, size=28)
    box(30, 130, 240, 60, COLD_LIGHT); f.tex(150, 160, r"\text{puhdas aine}", "middle", w=230, size=28)
    box(330, 130, 240, 60, GOOD_LIGHT); f.tex(450, 160, r"\text{seos}", "middle", w=230, size=28)
    for x, fill, rows in ((50, "none", (("alkuaine", "helium"), ("yhdiste", "vesi"))), (350, "none", (("homogeeninen", "suolavesi"), ("heterogeeninen", "graniitti")))):
        for i, (name, ex) in enumerate(rows):
            y = 225 + 125 * i
            box(x, y, 220, 90, fill)
            f.tex(x + 110, y + 28, r"\text{%s}" % name, "middle", w=216)
            f.tex(x + 110, y + 63, r"\text{%s}" % ex, "middle", MUTED, w=216)
    return f.svg()


def seostyypit():
    f = Fig("ke15-seos", 390, "Kolme seosta piirroksena, ei mittakaavassa. Liuoksessa liuenneen aineen hiukkaset ovat tasaisesti "
            "nesteen joukossa. Suspensiossa nesteessä on kiinteitä rakeita, ja osa on painunut pohjalle. Emulsiossa nesteessä on pieniä "
            "toisen nesteen pisaroita.")
    for i, name in enumerate(("liuos", "suspensio", "emulsio")):
        x = 30 + 190 * i
        f.path(f"M{x},60 V300 Q{x},320 {x + 20},320 H{x + 140} Q{x + 160},320 {x + 160},300 V60", "none", INK, 3)
        f.path(f"M{x + 2},100 H{x + 158} V300 Q{x + 158},318 {x + 140},318 H{x + 20} Q{x + 2},318 {x + 2},300 Z", COLD_LIGHT)
        if i == 0:
            for a, b, k in spots(x + 25, 125, 5, 8, 27, 24, 6): f.circle(a, b, 3.5, HOT)
        if i == 1:
            for a, b, k in spots(x + 28, 130, 4, 4, 35, 38, 7):
                r = 8 + 5 * H.rnd(k, 8)
                f.path(f"M{n(a - r)},{n(b)} L{n(a - 2)},{n(b - r)} L{n(a + r)},{n(b - 3)} L{n(a + 3)},{n(b + r)} Z", GRAIN, INK, 1.5)
            for k in range(6):
                a = x + 20 + 24 * k
                f.path(f"M{n(a - 12)},312 L{n(a - 3)},{n(296 + 6 * H.rnd(k, 9))} L{n(a + 13)},312 Z", GRAIN, INK, 1.5)
        if i == 2:
            for a, b, k in spots(x + 27, 128, 4, 5, 36, 38, 10):
                f.circle(a, b, 7 + 7 * H.rnd(k, 11), HEAT_LIGHT, INK, 2)
        f.tex(x + 80, 352, r"\text{%s}" % name, "middle", w=170, size=28)
    f.tex(300, 25, r"\text{malli, ei mittakaavassa}", "middle", MUTED, w=380)
    return f.svg()


def cool_axes(f, ylo, yhi, xhi, yt, xt, xlabel=r"t\ (\text{min})", ylabel=r"T\ (^\circ\text{C})", top=50, bottom=310):
    return Axes(f, (96, bottom), (480, top), x=(0, xhi), y=(ylo, yhi), xticks=xt, yticks=yt, xlabel=xlabel, ylabel=ylabel)


def model_curve(salt, tmax=30, dt=0.01):
    """Temperature against time in the simulation's model (assets/sims/ke1/ke1-5/sim.js, curve()): (t, T) pairs."""
    bath, k, k_ice, c, latent = -20, 0.2, 0.4, 4.19, 334
    d = 2 * 1.86 * (salt / 58.44) / 0.1
    T, frozen, out = 10, 0.0, []
    for i in range(round(tmax / dt) + 1):
        out.append((i * dt, T))
        tf = -d / (1 - frozen) if frozen < 1 else 0
        if frozen < 1 and T <= tf + 1e-9:
            rate = k * c * (T - bath) / (latent + (c * d / (1 - frozen) ** 2 if d > 0 else 0))
            frozen = min(1, frozen + rate * dt)
            if frozen < 1: T = -d / (1 - frozen)
            if d > 0: T = max(bath, T)
        elif frozen >= 1: T += -k_ice * (T - bath) * dt
        else: T = max(tf, T - k * (T - bath) * dt)
    return out


def kayrat():
    f = Fig("ke15-kayrat", 390, "Kaksi jäähtymiskäyrää. Puhtaan veden lämpötila laskee nollaan celsiusasteeseen, pysyy siinä jäätymisen "
            "ajan ja laskee sitten taas. Suolaveden jäätyminen alkaa alle nollassa, ja lämpötila laskee koko jäätymisen ajan.")
    ax = cool_axes(f, -20, 10, 30, [-20, -10, 0, 10], [0, 10, 20, 30])
    ax.line(model_curve(0)[::10], COLD)
    ax.line(model_curve(3)[::10], HEAT)
    f.tex(ax.X(12), ax.Y(0) - 18, r"\text{puhdas vesi}", "middle", COLD, w=200)
    f.tex(ax.X(12), ax.Y(-8), r"\text{suolavesi}", "middle", HEAT, w=150)
    f.tex(ax.X(9), ax.Y(-16), r"\text{mallikäyrät}", "middle", MUTED, w=190)
    return f.svg()


def haude():
    f = Fig("ke15-haude", 450, "Koejärjestely: lasiastiassa on jään ja suolan seos. Siinä seisoo kaksi koeputkea, toisessa tislattua "
            "vettä ja toisessa suolavettä. Kummassakin putkessa on digitaalilämpömittarin anturi, johto näyttöön ja sekoitussauva. "
            "Vieressä on sekuntikello.")
    f.path("M70,200 L90,370 Q93,385 110,385 H370 Q387,385 390,370 L410,200", "none", INK, 3.5)
    f.path("M80,240 H400 L389,368 Q386,381 372,381 H108 Q94,381 91,368 Z", ICE)
    for k in range(34):
        x, y = 100 + 280 * H.rnd(k, 12), 250 + 115 * H.rnd(k, 13)
        f.rect(x, y, 20, 17, WHITE, ICE_EDGE, 1.5, 4)
    for k in range(60):
        f.circle(100 + 280 * H.rnd(k, 14), 250 + 118 * H.rnd(k, 15), 2, MUTED)
    for tx, fill in ((170, COLD_LIGHT), (300, COLD_LIGHT)):
        f.path(f"M{tx - 24},130 V325 Q{tx - 24},350 {tx},350 Q{tx + 24},350 {tx + 24},325 V130", GLASS, INK, 3)
        f.path(f"M{tx - 22},250 H{tx + 22} V325 Q{tx + 22},348 {tx},348 Q{tx - 22},348 {tx - 22},325 Z", fill)
        f.line(tx + 9, 105, tx + 9, 322, METAL_EDGE, 7, cap="round")
        f.path(f"M{tx + 9},105 Q{tx + 9},70 {tx + 40},72", "none", INK, 2.5)
        f.line(tx - 10, 100, tx - 10, 320, INK, 4, cap="round")
        f.path(f"M{tx - 18},318 H{tx - 2}", "none", INK, 4)
        f.rect(tx + 38, 52, 66, 44, ALUMINIUM, INK, 2.5, 7)
        f.rect(tx + 46, 60, 50, 24, GOOD_LIGHT, INK, 1.5, 3)
        f.tex(tx + 71, 72, r"^\circ\text{C}", "middle", w=44)
    f.tex(170, 420, r"\text{vesi}", "middle", w=100)
    f.tex(312, 420, r"\text{suolavesi}", "middle", w=150)
    f.line(392, 340, 440, 395, INK, 2)
    f.tex(505, 415, r"\text{jää ja suola}", "middle", w=180)
    f.tex(470, 140, r"\text{lämpömittari}", "middle", w=190)
    f.line(400, 130, 380, 98, INK, 2)
    f.tex(95, 30, r"\text{sekoitussauva}", "middle", w=180)
    f.line(100, 50, 159, 150, INK, 2)
    f.circle(500, 275, 42, WHITE, INK, 3)
    f.rect(492, 222, 16, 12, INK)
    f.line(500, 275, 500, 247, HOT, 4, cap="round"); f.line(500, 275, 520, 285, INK, 3, cap="round")
    f.tex(500, 340, r"\text{kello}", "middle", w=90)
    return f.svg()


# --- the worked example's curves ---
def esim_kayrat():
    f = Fig("ke15-esim", 390, "Kahden kirkkaan nesteen jäähtymiskäyrät. Näytteen 1 lämpötila pysyy jäätymisen ajan arvossa 17 "
            "celsiusastetta. Näytteen 2 jäätyminen alkaa 12 celsiusasteessa, ja lämpötila laskee jäätymisen aikana 9 asteeseen.")
    ax = cool_axes(f, 0, 30, 12, [0, 5, 10, 15, 20, 25, 30], [0, 4, 8, 12])
    for t, T in ((3, 17), (4, 12), (8.5, 9)):
        f.line(ax.X(0), ax.Y(T), ax.X(t), ax.Y(T), MUTED, 1.5, "6 5")
    ax.line([(0, 28), (3, 17), (9, 17), (11.5, 6)], COLD)
    ax.line([(0, 24), (4, 12), (8.5, 9), (10, 2)], HEAT)
    f.tex(ax.X(6), ax.Y(17) - 18, r"\text{näyte 1}", "middle", COLD, w=140)
    f.tex(ax.X(6), ax.Y(8.5), r"\text{näyte 2}", "middle", HEAT, w=140)
    return f.svg()


# --- task figures ---
def t_yhdiste():
    f = Fig("ke15-tyhd", 280, "Aine hiukkasmallina, ei mittakaavassa: kahdeksan molekyyliä, joista jokaisessa on yksi oranssi neliö "
            "ja yksi vihreä kolmio.")
    for x, y, k in spots(95, 70, 4, 2, 135, 110, 20):
        a = k * 1.3
        square(f, x - 12 * math.cos(a), y - 12 * math.sin(a), 13)
        triangle(f, x + 13 * math.cos(a), y + 13 * math.sin(a), 16)
    return f.svg()


def t_kolme():
    f = Fig("ke15-tkolme", 300, "Näyte hiukkasmallina, ei mittakaavassa: yksittäisiä sinisiä ympyröitä, kahden oranssin neliön "
            "molekyylejä ja molekyylejä, joissa on yksi sininen ympyrä ja yksi oranssi neliö.")
    for x, y, k in spots(80, 62, 5, 3, 110, 90, 21):
        a = k * 2.3
        if k % 3 == 0: disc(f, x, y, 15)
        elif k % 3 == 1: pair(f, x, y, square, a)
        else:
            disc(f, x - 12 * math.cos(a), y - 12 * math.sin(a), 13)
            square(f, x + 13 * math.cos(a), y + 13 * math.sin(a), 12)
    return f.svg()


def t_emulsio():
    f = Fig("ke15-tem", 330, "Astia, jossa on kahden nesteen seos, ja suurennus seoksesta: nesteessä on erillisiä pyöreitä "
            "toisen nesteen pisaroita. Suurennos ei ole mittakaavassa.")
    f.path("M50,50 V270 Q50,292 72,292 H198 Q220,292 220,270 V50", "none", INK, 3.5)
    f.path("M52,110 H218 V270 Q218,290 198,290 H72 Q52,290 52,270 Z", COLD_LIGHT)
    for k in range(60):
        f.circle(68 + 134 * H.rnd(k, 22), 125 + 150 * H.rnd(k, 23), 3.5, HEAT_LIGHT, INK, 1)
    f.circle(160, 190, 18, "none", INK, 2.5)
    f.line(172, 176, 350, 60, INK, 2, "6 6"); f.line(172, 205, 350, 265, INK, 2, "6 6")
    f.circle(440, 165, 135, COLD_LIGHT, INK, 4)
    for x, y, r in ((390, 100, 26), (460, 90, 17), (505, 135, 30), (380, 175, 18), (440, 155, 34), (415, 232, 30), (492, 215, 22), (470, 265, 13), (350, 140, 13)):
        f.circle(x, y, r, HEAT_LIGHT, INK, 2.5)
    f.tex(135, 315, r"\text{seos}", "middle", w=100)
    return f.svg()


def t_puu():
    f = Fig("ke15-tpuu", 500, "Luokittelukaavio, jossa on kysymykset ja neljä numeroitua lokeroa. Ensin kysytään, onko aineessa vain "
            "yhtä ainetta. Jos on, kysytään, onko siinä vain yhtä alkuainetta: kyllä johtaa lokeroon 1 ja ei lokeroon 2. Jos aineita "
            "on useita, kysytään, onko koostumus sama joka kohdassa: kyllä johtaa lokeroon 3 ja ei lokeroon 4.")
    def box(x, y, w, h, fill="none"): f.rect(x, y, w, h, fill, INK, 2.5, 10)
    box(100, 15, 400, 62, SAND_LIGHT)
    f.tex(300, 46, r"\text{vain yksi aine?}", "middle", w=380)
    for x in (150, 450): f.line(300, 77, x, 150, INK, 3)
    f.tex(168, 108, r"\text{kyllä}", "middle", w=80); f.tex(432, 108, r"\text{ei}", "middle", w=60)
    for x, a, b in ((30, "vain yhtä", "alkuainetta?"), (330, "sama koostumus", "joka kohdassa?")):
        box(x, 150, 240, 80, SAND_LIGHT)
        f.tex(x + 120, 175, r"\text{%s}" % a, "middle", w=234); f.tex(x + 120, 208, r"\text{%s}" % b, "middle", w=234)
    for i, (x, parent) in enumerate(((15, 150), (160, 150), (315, 450), (460, 450))):
        cx = x + 62
        f.line(parent, 230, cx, 345, INK, 3)
        f.tex(cx + (-28 if i % 2 == 0 else 28), 280, r"\text{%s}" % ("kyllä" if i % 2 == 0 else "ei"), "middle", w=70)
        box(x, 345, 125, 100)
        f.tex(cx, 385, r"\text{lokero}", "middle", w=120); f.tex(cx, 420, r"%d" % (i + 1), "middle", size=30, w=60)
    return f.svg()


def t_kayra():
    f = Fig("ke15-tkayra", 420, "Erään kirkkaan nesteen jäähtymiskäyrä: lämpötila laskee, pysyy välillä 3 minuuttia 7 minuuttia "
            "vakiona ja laskee sitten taas. Ruudukon vaakaviivojen väli on yksi celsiusaste.")
    ax = Axes(f, (96, 340), (480, 50), x=(0, 10), y=(20, 45), xticks=[0, 2, 4, 6, 8, 10], yticks=[20, 25, 30, 35, 40, 45],
              xlabel=r"t\ (\text{min})", ylabel=r"T\ (^\circ\text{C})")
    for T in range(21, 45):
        if T % 5: f.line(ax.X(0), ax.Y(T), ax.X(10), ax.Y(T), RULE, 1)
    ax.line([(0, 43), (3, 31), (7, 31), (9.6, 22)], COLD)
    return f.svg()


def t_vesi():
    f = Fig("ke15-tvesi", 320, "Opiskelijan piirros, jonka otsikko on puhdas vesi: kahden oranssin neliön molekyylejä ja kahden "
            "sinisen ympyrän molekyylejä sekaisin. Selitteen mukaan neliö on vetyatomi ja ympyrä happiatomi.")
    for x, y, k in spots(80, 60, 5, 2, 110, 100, 24):
        pair(f, x, y, square if k % 3 else disc, k * 1.4)
    square(f, 150, 275, 11); f.tex(172, 275, r"\text{vetyatomi}", "start", w=150)
    disc(f, 370, 275, 13); f.tex(392, 275, r"\text{happiatomi}", "start", w=160)
    f.line(20, 235, 580, 235, RULE, 2, "6 6")
    return f.svg()


def t_kiehuminen():
    f = Fig("ke15-tkieh", 390, "Kuumennettavan kirkkaan nesteen lämpötila ajan funktiona. Lämpötila nousee, ja kohdassa 4 minuuttia "
            "neste alkaa kiehua 101 celsiusasteessa. Kiehumisen aikana lämpötila nousee edelleen 105 celsiusasteeseen.")
    ax = cool_axes(f, 60, 110, 12, [60, 70, 80, 90, 100, 110], [0, 2, 4, 6, 8, 10, 12])
    ax.line([(0, 62), (4, 101), (11, 105)], HOT)
    ax.guide(4, 101)
    f.line(ax.X(0), ax.Y(105), ax.X(11), ax.Y(105), MUTED, 1.5, "6 5")
    f.tex(ax.X(4) + 16, ax.Y(101) + 40, r"\text{kiehuminen alkaa}", "start", w=250)
    return f.svg()


def t_alijaahtyminen():
    f = Fig("ke15-tali", 390, "Sulan aineen jäähtymiskäyrä: lämpötila laskee, käy hetkeksi 40 celsiusasteessa, nousee nopeasti "
            "takaisin 44 asteeseen, pysyy siinä jonkin aikaa ja laskee sitten taas.")
    ax = cool_axes(f, 30, 60, 12, [30, 35, 40, 45, 50, 55, 60], [0, 2, 4, 6, 8, 10, 12])
    ax.line([(0, 58), (3, 44), (4.2, 40), (4.8, 44), (9, 44), (11.5, 33)], COLD)
    return f.svg()


FIGURES = {"hero": hero, "hiukkaset": hiukkaset, "luokittelu": luokittelu, "seostyypit": seostyypit, "kayrat": kayrat,
           "haude": haude, "esim-kayrat": esim_kayrat, "yhdiste": t_yhdiste, "kolme": t_kolme, "emulsio": t_emulsio,
           "puu": t_puu, "tkayra": t_kayra, "vesi": t_vesi, "kiehuminen": t_kiehuminen, "alijaahtyminen": t_alijaahtyminen}
