"""Concept map of the unit fy9-lampo, Lämpö ja olomuodon muutokset (draft, work queue 95.0; correction round of
2026-12-15). `python3 render.py fy9-lampo` draws and checks it."""
from kasitekartta import *
from yhteiset_lampo import *

ARIA = ("Käsitekartta: sisäenergia muuttuu lämmön ja työn verran ja on eri suure kuin lämpötila, lämpö joko nostaa "
        "lämpötilaa tai muuttaa olomuotoa ja siirtyy kuumasta kylmään, ja lämpölaajeneminen on verrannollinen lämpötilan muutokseen.")


def p_paasaanto(f): first_law(f)
def p_lampotila(f): two_scales(f)


# ---- the heating curve: every corner comes from KAYRA, so the curve, the helper lines and the dimensions agree ----
KAYRA = [(9, 55), (15, 47), (43, 47), (81, 22), (106, 22), (111, 14.5)]     # solid warms, melts, liquid warms, boils, gas warms


def p_kayra(f):                      # (Q, T): rising parts are warming (cm dT), level parts are changes of state (sm, rm)
    x0, y0 = 9, 60
    vel(f, x0, y0, 118, y0, INK, 1.4); vel(f, x0, y0, x0, 4, INK, 1.4); t(f, 113.5, y0 - 8.5, "Q", INK, "middle", 12); t(f, x0 + 6, 10, "T", INK, "start", 12)
    for x, y in KAYRA[1:5]: helper(f, x, y, x, y0 + 8)
    for i in (1, 3): f.line(KAYRA[i][0], KAYRA[i][1], KAYRA[i + 1][0], KAYRA[i + 1][1], HEAT, 4.2)      # the temperature stays: a change of state
    curve(f, KAYRA, INK, 1.9)
    for (xa, _), (xb, _), tex in ((KAYRA[1], KAYRA[2], "sm"), (KAYRA[2], KAYRA[3], r"cm\Delta T"), (KAYRA[3], KAYRA[4], "rm")):
        f.line(xa, y0 + 6, xb, y0 + 6, INK, 1.2)                # the heat each part takes is its length along the Q axis
        for xx in (xa, xb): f.line(xx, y0 + 3, xx, y0 + 9, INK, 1.2)
        t(f, (xa + xb) / 2, y0 + 15, tex, INK, "middle", 12)
    t(f, (KAYRA[1][0] + KAYRA[2][0]) / 2, KAYRA[1][1] - 8.5, r"\text{sulaa}", INK, "middle", 12)
    t(f, (KAYRA[3][0] + KAYRA[4][0]) / 2 - 5, KAYRA[3][1] - 8.5, r"\text{kiehuu}", INK, "middle", 12)


def pot(f, x, yb, w=36, h=22, frac=.7):
    """A vessel of water on a stand over a flame; returns the level of the water."""
    vessel(f, x, yb, w, h, frac); f.line(x - 6, yb + 1.5, x + w + 6, yb + 1.5, INK, 1.8, cap="round")
    flame(f, x + w / 2 - 5, 57.5, 57.5 - yb - 3.5); return yb - h * frac


def p_cmdt(f):                       # water of mass m warms on a flame: the column of the thermometer rises by dT from its old level
    x, yb = 14, 40; pot(f, x, yb); t(f, x + 10, yb - 7, "m")
    xt, yt, ybulb, r = x + 26, 3, 32.5, 3.6          # the thermometer: its bulb is in the water, clear of the bottom
    thermometer(f, xt, yt, ybulb, .82, FORCE, r)
    lev = lambda fr: ybulb - r - (ybulb - r - yt - 3) * fr       # the level of the column, as thermometer() draws it
    y_old, y_new, xd = lev(.34), lev(.82), xt + 13
    f.line(xt - 4.5, y_old, xd + 3, y_old, INK, 1.1, "2.5 2"); f.line(xt + 2.5, y_new, xd + 3, y_new, INK, 1.1)
    f.line(xd, y_old, xd, y_new, INK, 1.2)
    for yy in (y_old, y_new): f.line(xd - 3, yy, xd + 3, yy, INK, 1.2)
    t(f, xd + 6, (y_old + y_new) / 2, r"\Delta T", INK, "start")
    heat(f, x + 31, 57, x + 31, yb + 4, 4); t(f, x + 43, 50, "Q")


def p_sulaminen(f):                  # ice melts in water: heat goes in, the temperature stays at 0 degrees; the ice floats almost under the surface
    x, yb, w, h, fr = 38, 52, 42, 30, .66; vessel(f, x, yb, w, h, fr); lv = yb - h * fr
    ice(f, x + 6, lv + 9, 10); ice(f, x + 23, lv + 8.2, 9)           # a tenth of a floating cube is above the water
    heat(f, 5, 42, x - 2, 42, 5); t(f, 14, 30.5, "Q")
    t(f, x + w / 2, 11, r"0\,{}^\circ\text{C}")


def p_hoyrystys(f):                  # water boils: heat goes in, the temperature stays at 100 degrees
    x, yb = 12, 40; lv = pot(f, x, yb, 36, 20, .62)
    for bx, by in ((22, 35.5), (30, 32), (38, 36)): f.circle(bx, by, 1.6, WHITE, WATER, 1)
    steam(f, x + 18, 17.5, 3, 7)
    heat(f, x + 31, 57, x + 31, yb + 4, 4); t(f, x + 43, 50, "Q")
    t(f, 71, 26, r"100\,{}^\circ\text{C}")


def p_tasapaino(f):                  # a hot piece in cooler water in an insulated vessel: heat still flows from the piece to the water
    f.rect(13, 7, 66, 50, "none", MUTED, 1.4, 5, 'stroke-dasharray="4 3"')
    vessel(f, 21, 53, 50, 38, .82)
    f.rect(39, 36, 14, 14, HEAT_LIGHT, HEAT, 1.8, 1.5)
    heat(f, 54.5, 43, 66, 43, 3.4); heat(f, 37.5, 43, 26, 43, 3.4); t(f, 61, 31.5, "Q")


def p_pituus(f):                     # a rod before and after warming: the left ends are level, dl is the difference of the right ends
    x0, l0, l = 8, 46, 60
    f.rect(x0, 7, l0, 8, GREY, INK, 1.6, 2); t(f, x0 + l0 / 2, 22, "l_0")
    f.rect(x0, 30, l, 8, HEAT_LIGHT, INK, 1.6, 2); t(f, x0 + l0 / 2, 45, "l")
    helper(f, x0 + l0, 5, x0 + l0, 49); helper(f, x0 + l, 39, x0 + l, 49)
    f.line(x0 + l0, 46, x0 + l, 46, INK, 1.2)
    for xx in (x0 + l0, x0 + l): f.line(xx, 43, xx, 49, INK, 1.2)
    t(f, x0 + l + 4, 46, r"\Delta l", INK, "start")


def p_tilavuus(f):                   # an expansion flask: a round bulb and a narrow neck; the level rises along the straight neck
    xc, yc, R, a = 46, 41, 13, 3.4; yj = yc - math.sqrt(R * R - a * a)       # where the neck meets the bulb
    y0, y1 = 24, 11                                                            # the level at first and when warm: both on the straight neck
    body = f"M{xc - a},{yj:.2f} A{R},{R} 0 1 0 {xc + a},{yj:.2f}"
    f.path(body + f" V{y1} H{xc - a} Z", WATER_LIGHT, None, 0)                  # the liquid
    f.path(f"M{xc - a},4 V{yj:.2f} A{R},{R} 0 1 0 {xc + a},{yj:.2f} V4", "none", INK, 1.8, 'stroke-linecap="round"')
    f.line(xc - a, y1, xc + a, y1, WATER, 1.5)
    helper(f, xc - 20, y0, xc + a, y0, INK); f.line(xc + a, y1, xc + 20, y1, INK, 1.1)      # the first level (dashed) and the level now
    t(f, xc - 23, y0, "V_0", INK, "end"); t(f, xc + 23, y1, "V", INK, "start")


POIKKEAMAT = {
    r"T = \theta + 273{,}15\,\text{K}": "opettaja 2026-12-15: kelvinlämpötilan merkinnät yhtenäistetään kartan 5 (fy9-kaasut) kanssa; tämän jakson tekstissä kaava on ilman yksikköä, T = θ + 273,15",
}

MAINS = [
    {"title": ["SISÄENERGIA"], "branches": [
        {"label": [T("muuttuu systeemiin tuodun"), T("lämmön ja työn verran: pätee")], "boxes": [
            {"k": "law", "n": "lämpöopin 1. pääsääntö", "f": r"\Delta U = Q + W",
             "c": [r"Q > 0\text{: lämpöä siirtyy systeemiin;}", r"W > 0\text{: systeemiin tehdään työtä}"], "see": "fy9-kaasut", "pic": p_paasaanto}]},
        {"label": [T("on eri suure kuin hiukkasten"), T("lämpöliikettä kuvaava")], "boxes": [
            {"k": "concept", "n": "lämpötila", "f": r"T = \theta + 273{,}15\,\text{K}",
             "c": [r"\theta\text{ on celsiuslämpötilan lukuarvo;}", r"\Delta T\text{ on sama kelvineinä ja asteina}"], "pic": p_lampotila, "frame": SCALES_FRAME}]},
    ]},
    {"title": ["LÄMPÖ"], "branches": [
        {"label": [T("nostaa lämpötilaa tai muuttaa"), T("olomuotoa: sen näyttää")], "boxes": [
            {"k": "concept", "n": "lämmityskäyrä",
             "c": [T("nouseva osa: aine lämpenee;"), T("vaakasuora osa: olomuoto muuttuu")], "pic": p_kayra, "frame": (120, 84)}]},
        {"label": [T("on lämpötilan muuttuessa,"), T("kun olomuoto pysyy samana,")], "boxes": [
            {"k": "concept", "n": "siirtynyt lämpömäärä", "f": r"Q = cm\Delta T",
             "c": [r"c\text{ riippuu aineesta ja olomuodosta}"], "pic": p_cmdt}]},
        {"label": [T("on olomuodon muuttuessa,"), T("kun lämpötila pysyy vakiona,")], "boxes": [
            {"k": "concept", "n": "sulamislämpö", "f": r"Q = sm",
             "c": [r"\text{puhdas aine vakiopaineessa: }T\text{ ei muutu;}", T("kuvassa vesi normaalipaineessa")], "pic": p_sulaminen},
            {"k": "concept", "n": "höyrystymislämpö", "f": r"Q = rm",
             "c": [T("veden kiehuminen normaalipaineessa")], "pic": p_hoyrystys}]},
        {"label": [T("siirtyy eristetyssä astiassa"), T("kuumasta kylmään: kuljetaan")], "boxes": [
            {"k": "law", "n": "kohti lämpötasapainoa", "f": r"Q_\text{luovutettu} = Q_\text{vastaanotettu}",
             "c": [T("lopussa sama lämpötila,"), T("ei nettolämpövirtaa")], "see": "fy9-energia", "pic": p_tasapaino}]},
    ]},
    {"title": ["LÄMPÖLAAJENEMINEN"], "branches": [
        {"label": [T("on verrannollinen lämpötilan"), T("muutokseen: sauvalle pätee")], "boxes": [
            {"k": "concept", "n": "pituuden lämpölaajeneminen", "f": r"l = l_0(1 + \alpha\Delta T)",
             "c": [r"\text{kiinteä aine, }\Delta T\text{ enintään noin }100\,\text{K}"], "pic": p_pituus}]},
        {"label": [T("koskee kaikkia suuntia:"), T("nesteelle ja kappaleelle pätee")], "boxes": [
            {"k": "concept", "n": "tilavuuden lämpölaajeneminen", "f": r"V = V_0(1 + \gamma\Delta T)",
             "c": [r"\text{nesteen }\gamma\text{ vain taulukon lämpötilan}", T("lähellä; vesi on poikkeus")], "pic": p_tilavuus}]},
    ]},
]
