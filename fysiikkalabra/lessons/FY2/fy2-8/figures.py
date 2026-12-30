"""Figures of this lesson (scripts/figlib.py); `python scripts/figures.py fy2-8` writes them into lesson.md."""
import math
from figlib import (Fig, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, GLASS, SAND, SAND_LIGHT, GRAIN,
                    ALUMINIUM, METAL_EDGE, IRON, HOT, HOT_LIGHT, n)
from figlib import GOOD, GOOD_LIGHT, ICE
import herolib as H
from herolib import grad


def hero():
    """The chapter's opening illustration: one house, one socket, and two ways to make its electricity: a coal plant under smoke or wind turbines under a clear sky."""
    f = H.hero("fy28-hero", "Kuvitus: keskellä talo, johon sähkö tulee voimalinjaa pitkin. Vasemmalla hiilivoimala, jonka savupiipusta nousee "
               "tumma savu harmaalle taivaalle; oikealla tuulivoimaloita kirkkaan taivaan alla. Talon seinässä on pistorasia.")
    f.rect(0, 0, 600, 600, grad(f, "fy28h-grey", METAL_EDGE, ALUMINIUM)); f.rect(600, 0, 600, 600, grad(f, "fy28h-sky", ICE, GLASS))
    H.sun(f, "fy28h", 860, 90, 44)
    H.cloud(f, 1060, 70, 0.6)
    H.hills(f, "fy28h", 330, [ALUMINIUM, METAL_EDGE], amp=30, seed=11)
    H.forest(f, 380, 40, 26, GOOD, seed=9, depth=20)
    f.rect(0, 396, 1200, 204, grad(f, "fy28h-land", GOOD_LIGHT, SAND_LIGHT, y1=396, y2=600))
    # coal plant with a coal heap, conveyor and chimney
    f.rect(60, 290, 210, 120, grad(f, "fy28h-plant", IRON, METAL_EDGE), INK, 3)
    for k in range(4): f.rect(80 + k * 48, 316, 28, 34, GLASS, INK, 2)
    f.rect(200, 120, 40, 170, HOT_LIGHT, INK, 3)
    for k in range(3): f.rect(200, 136 + k * 50, 40, 12, WHITE, INK, 1.5)
    H.smoke(f, 222, 100, 1.1, INK, 0.6); H.smoke(f, 340, 60, 0.9, INK, 0.45); H.smoke(f, 450, 30, 0.7, INK, 0.3)
    f.path("M20,430 h80 l30,-46 h40 l30,46 h70 v14 h-250 Z", INK)
    f.line(150, 392, 230, 330, IRON, 6)
    # wind turbines
    for k, (x, h) in enumerate(((880, 220), (990, 190), (1110, 240))): H.wind_turbine(f, x, 420, h, 0.3 + 1.1 * k, 1.0)
    # the house with its socket
    H.red_house(f, 500, 480, 200, 120)
    f.rect(588, 430, 30, 30, WHITE, INK, 2, 5); f.circle(603, 445, 10, ALUMINIUM, INK, 2); f.circle(599, 445, 2.5, INK); f.circle(607, 445, 2.5, INK)
    a = H.pylon(f, 380, 520, 130, 0.72); b = H.pylon(f, 820, 520, 130, 0.72)
    for p in a[2:]: H.wire(f, (250, 330), p, 10, INK, 1.5); H.wire(f, p, (520, 380), 10, INK, 1.5)
    for p in b[2:]: H.wire(f, (880, 330), p, 10, INK, 1.5); H.wire(f, p, (680, 380), 10, INK, 1.5)
    return f.svg()


def greenhouse():
    f = Fig("fy28-gh", 440, "Periaatekuva, ei mittakaavassa: kasvihuoneilmiö. Auringon säteily (oranssi nuoli), näkyvä valo ja "
            "lähi-infrapuna, kulkee suurelta osin ilmakehän läpi ja lämmittää maanpinnan. Lämmin maanpinta lähettää "
            "lämpösäteilyä ylöspäin (punaiset nuolet), ja ilmakehän kasvihuonekaasut imevät sen. Kaasut säteilevät energian "
            "uudelleen: osa palaa takaisin alas maanpinnalle ja osa karkaa avaruuteen. Nuolten paksuudet "
            "eivät ole mittakaavassa.")
    f.defs_add(f'<linearGradient id="fy28-heat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HEAT_LIGHT}"/><stop offset="1" stop-color="{HEAT}"/></linearGradient>')
    f.defs_add(f'<linearGradient id="fy28-ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HOT_LIGHT}"/><stop offset="1" stop-color="{HOT}"/></linearGradient>')
    f.defs_add(f'<linearGradient id="fy28-ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND_LIGHT}"/><stop offset="1" stop-color="{SAND}"/></linearGradient>')
    # the Sun as a plain disc, without rays (teacher 2026-11-11, illustration audit group B; as fy8-2/greenhouse)
    H.sun(f, "fy28", 76, 70, r=32)
    # the atmosphere with its greenhouse gases (dashed: a layer of gas, not a lid), a few CO2 molecules drawn in
    f.rect(12, 160, 576, 60, GLASS, MUTED, 2, 10, 'stroke-dasharray="10 7"')
    for mx, my in ((46, 186), (98, 206), (512, 184), (555, 206)):
        f.circle(mx - 13, my, 5, MUTED)
        f.circle(mx + 13, my, 5, MUTED)
        f.circle(mx, my, 6.5, INK)
    f.tex(318, 190, r"\text{ilmakehä (kasvihuonekaasut)}", "middle", w=290)
    # the ground
    f.rect(12, 380, 576, 48, "url(#fy28-ground)", INK, 2.5, 6)
    f.tex(300, 404, r"\text{maanpinta}", "middle", w=140)
    # sunlight (orange) passes mostly through the layer and warms the ground
    f.block_arrow(120, 138, 196, 366, "url(#fy28-heat)", 18, 38, 30)
    f.tex(12, 292, r"\text{auringon}", "start", w=100)
    f.tex(12, 322, r"\text{säteily}", "start", w=100)
    # heat radiation of the ground (red): absorbed by the layer, then partly back and partly out
    f.block_arrow(290, 372, 290, 230, "url(#fy28-ir)", 22, 36, 28)
    f.tex(312, 300, r"\text{lämpö-}", "start", w=90)
    f.tex(312, 330, r"\text{säteily}", "start", w=100)
    f.block_arrow(460, 226, 460, 366, "url(#fy28-ir)", 14, 28, 24)
    f.tex(488, 290, r"\text{takaisin}", "start", w=100)
    f.tex(488, 320, r"\text{alas}", "start", w=60)
    f.block_arrow(460, 154, 460, 70, "url(#fy28-ir)", 8, 22, 20)
    f.tex(438, 112, r"\text{avaruuteen}", "end", w=150)
    return f.svg()


def emissions():
    f = Fig("fy28-em", 480, "Vaakapylväskaavio sähköntuotannon elinkaaren päästökertoimista yksikössä g hiilidioksidiekvivalenttia "
            "kilowattituntia kohti (IPCC AR5, työryhmä III, liite III, pyöristetyt mediaanit): kivihiili 820, maakaasu 490, "
            "biomassa 230, aurinkosähkö 41–48, vesivoima 24, ydinvoima 12 ja tuulivoima 11–12. Pylväiden pituudet ovat "
            "mittakaavassa: kivihiilen pylväs on noin 70 kertaa ydinvoiman pylvään pituinen. Fossiilisten polttoaineiden "
            "pylväät ovat tummanharmaita, muiden tuotantotapojen vaaleanharmaita; selite on kuvan alla.")
    f.tex(542, 414, r"e\ \left(\text{g}\ \text{CO}_2\text{-ekv.}/\text{kWh}\right)", "end", w=360)     # the quantity of the horizontal axis
    x0, per = 150, 0.44
    for t in (200, 400, 600, 800):
        f.line(x0 + t * per, 52, x0 + t * per, 352, RULE_LIGHT, 1.5)
    rows = [("kivihiili", 820, "820", IRON, None), ("maakaasu", 490, "490", IRON, None),
            ("biomassa", 230, "230", ALUMINIUM, METAL_EDGE), ("aurinko", 45, r"41\text{–}48", ALUMINIUM, METAL_EDGE),
            ("vesivoima", 24, "24", ALUMINIUM, METAL_EDGE), ("ydinvoima", 12, "12", ALUMINIUM, METAL_EDGE),
            ("tuuli", 12, r"11\text{–}12", ALUMINIUM, METAL_EDGE)]
    for i, (name, e, label, fill, edge) in enumerate(rows):
        y = 56 + 42 * i
        w = e * per
        f.rect(x0, y, w, 28, fill, edge, 1.5, 2)
        f.tex(x0 - 10, y + 14, r"\text{" + name + "}", "end", w=125)
        f.tex(x0 + w + 8, y + 14, label, "start", w=80 if "text" in label else 50)
    f.arrow(x0, 352, x0 + 800 * per + 40, 352, INK, 2.5, 13)
    f.line(x0, 50, x0, 354, INK, 2.5)
    for t in (0, 200, 400, 600, 800):
        if t: f.line(x0 + t * per, 352, x0 + t * per, 359, INK, 2)
        f.tex(x0 + t * per, 380, str(t), "middle", MUTED, w=60)
    # legend: what the two shades mean
    f.rect(150, 443, 28, 22, IRON, None, 1.5, 2)
    f.tex(186, 454, r"\text{fossiilinen}", "start", w=140)
    f.rect(350, 443, 28, 22, ALUMINIUM, METAL_EDGE, 1.5, 2)
    f.tex(386, 454, r"\text{muu}", "start", w=60)
    return f.svg()


# Kuvavaihtoehdot (work queue 61.6): the four answers of exercise fy2-8-L1-06 (the natural greenhouse effect) as arrows between the Sun, the atmosphere
# and the ground. The same Sun, atmosphere layer and ground in every option; only the arrows differ (orange: sunlight, red: thermal radiation or heat).
def _gh_option(fid, label, arrows):
    f = Fig(fid, 340, label)
    H.sun(f, fid, 66, 52, r=30)
    f.rect(12, 150, 576, 58, GLASS, MUTED, 2, 10, 'stroke-dasharray="10 7"')
    for mx, my in ((52, 190), (230, 172), (360, 192)):
        f.circle(mx - 13, my, 5, MUTED); f.circle(mx + 13, my, 5, MUTED); f.circle(mx, my, 6.5, INK)
    f.tex(574, 166, r"\text{ilmakehä}", "end", w=140)
    f.rect(12, 292, 576, 40, SAND_LIGHT, INK, 2.5, 6)
    f.tex(574, 312, r"\text{maanpinta}", "end", w=140)
    for x1, y1, x2, y2, col, shaft in arrows:
        f.block_arrow(x1, y1, x2, y2, col, shaft, shaft + 16, 24)
    return f.svg()


_GH = "Kaavakuva, ei mittakaavassa: ylhäällä Aurinko, keskellä ilmakehän kerros ja alhaalla maanpinta. Oranssi nuoli on auringon säteilyä ja punainen lämpösäteilyä tai lämpöä. "


def pick_reflect():
    return _gh_option("fy28-pr", _GH + "Auringon säteily osuu ilmakehän yläreunaan ja kääntyy suurelta osin takaisin ylös avaruuteen; vain ohut nuoli jatkaa maanpinnalle.",
                      [(110, 82, 228, 146, HEAT, 20), (236, 146, 380, 36, HEAT, 20), (180, 210, 200, 286, HEAT, 8)])


def pick_absorb():
    return _gh_option("fy28-pa", _GH + "Auringon säteily päättyy ilmakehän kerrokseen, ja ilmakehästä lähtee punaisia nuolia alas maanpinnalle.",
                      [(110, 82, 232, 176, HEAT, 20), (330, 214, 330, 286, HOT, 18), (450, 214, 450, 286, HOT, 18)])


def pick_source():
    return _gh_option("fy28-ps", _GH + "Auringosta ei lähde nuolta maanpinnalle. Ilmakehän kerroksesta lähtee punaisia nuolia alas maanpinnalle.",
                      [(200, 214, 200, 286, HOT, 18), (330, 214, 330, 286, HOT, 18), (460, 214, 460, 286, HOT, 18)])


def pick_pass():
    return _gh_option("fy28-pp", _GH + "Auringon säteily kulkee ilmakehän läpi maanpinnalle. Maanpinnalta nousee paksu punainen nuoli ilmakehään; sieltä osa palaa paksuna nuolena alas ja osa jatkaa ohuena nuolena avaruuteen.",
                      [(110, 82, 216, 284, HEAT, 20), (330, 286, 330, 212, HOT, 22), (470, 210, 470, 286, HOT, 16), (470, 146, 470, 56, HOT, 8)])

# Theory figures the teacher approved as drawn (B 781; docs/audits/2026-12-23-teoriakuvat)
import math
import figlib as _fl
from figlib import HOT, INK


CO2 = [(1960, 317), (1965, 320), (1970, 326), (1975, 331), (1980, 339), (1985, 346), (1990, 354), (1995, 361),
       (2000, 370), (2005, 380), (2010, 390), (2015, 401), (2020, 414)]
def co2():
    f = _fl.Fig("d2-co2", 440, "Kuvaaja: ilmakehän hiilidioksidipitoisuus Mauna Loan mittausasemalla vuosina 1960–2020 "
            "viiden vuoden välein. Pitoisuus kasvaa 317 ppm:stä 414 ppm:ään. Katkoviiva näyttää "
            "esiteollisen tason 280 ppm. Pystyakseli alkaa arvosta 260 ppm eikä nollasta.")
    ax = _fl.Axes(f, (96, 340), (500, 50), x=(1955, 2025), y=(260, 440), xticks=[1960, 1980, 2000, 2020],
              yticks=[280, 320, 360, 400, 440], xlabel="", ylabel=r"c\ (\text{ppm})", origin_label=False)
    f.line(ax.x0, ax.Y(280), ax.x1, ax.Y(280), HOT, 3, "10 7")
    f.tex(ax.X(2023), ax.Y(280) - 20, r"\text{esiteollinen taso } 280\,\text{ppm}", "end", HOT)
    ax.line(CO2, INK, 3.5)
    for y, c in CO2: ax.point(y, c, INK, 5)
    f.tex(ax.X(1960), ax.Y(317) - 24, r"317", "middle")
    f.tex(ax.X(2020) - 14, ax.Y(414) - 16, r"414", "end")
    f.tex(300, 396, r"\text{vuosi}", "middle")
    return f.svg()


FIGURES = {"co2": co2, "hero": hero, "greenhouse": greenhouse, "emissions": emissions,
           "pick-reflect": pick_reflect, "pick-absorb": pick_absorb, "pick-source": pick_source, "pick-pass": pick_pass}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "emissions": "safe: the lifecycle emission factors printed at the bars; the description gives coal/nuclear ≈ 70, so do not ask that ratio",
    "pick-reflect": "safe: one option of exercise fy2-8-L1-06 (sunlight reflected back by the atmosphere), no verdict",
    "pick-absorb": "safe: one option of exercise fy2-8-L1-06 (sunlight absorbed by the atmosphere), no verdict",
    "pick-source": "safe: one option of exercise fy2-8-L1-06 (atmosphere as a heat source), no verdict",
    "pick-pass": "safe: one option of exercise fy2-8-L1-06 (sunlight through, ground radiation slowed), no verdict",
}
