"""Concept map of the unit fy9-energia, Energia, teho ja hyötysuhde (draft, work queue 95.0; correction round of
2026-12-15). `python3 render.py fy9-energia` draws and checks it."""
from kasitekartta import *
from yhteiset_mekaniikka import *    # FAINT, helper() and the sliding crate with its friction force (kitka), as in fy9-voimat

ARIA = ("Käsitekartta: energia säilyy ja siirtyy työnä tai vapautuu polttoaineesta, teho on keskiteho tai hetkellinen teho "
        "ja sen aikakuvaajan pinta-ala on energia, ja hyötysuhde kertoo, kuinka suuri osa otetusta energiasta tulee hyödyksi.")
LIGHT, LIGHT_EDGE = "#ffe066", "#f08c00"     # light, the useful part of a lamp's energy


# ---- energia ----
XS, XE, YB, HH = 8, 44, 52, 42       # the smooth track: a parabola from (XS, YB - HH) down to (XE, YB), then level


def rata(x):
    u = max(0.0, (XE - x) / (XE - XS)); return YB - HH * u * u


def p_sailyy(f):                     # a small block slides down a smooth track: h is measured between the two positions of its centre
    a, U = 4, 0.85                                   # half the block's side; where on the parabola it starts
    curve(f, [(XS + i * (XE - XS) / 40, rata(XS + i * (XE - XS) / 40)) for i in range(41)] + [(72, YB)], INK, 1.9)
    x0 = XE - U * (XE - XS); th = math.atan(2 * HH * U / (XE - XS))      # the slope of the track at the start, from the drawn parabola
    cx, cy = x0 + math.sin(th) * (a + 2.4), rata(x0) - math.cos(th) * (a + 2.4)      # the centre: half a side out along the normal, and the dashed outline clear of the track line
    f.add(f'<rect x="{n(cx - a)}" y="{n(cy - a)}" width="{2 * a}" height="{2 * a}" rx="1.5" fill="none" stroke="{FAINT}" stroke-width="1.4" '
          f'stroke-dasharray="3 2.5" transform="rotate({math.degrees(th):.1f} {n(cx)} {n(cy)})"/>')
    bx, by = 54, YB - a - 1                          # the block now, on the level part: its velocity is along the track
    f.rect(bx - a, by - a, 2 * a, 2 * a, SAND, GRAIN, 1.6, 1.5)
    xd = 78; helper(f, cx + a + 2, cy, xd, cy); helper(f, bx + a + 1, by, xd, by)
    f.line(xd, cy, xd, by, INK, 1.2)
    for yy in (cy, by): f.line(xd - 3, yy, xd + 3, yy, INK, 1.2)
    t(f, xd + 4, (cy + by) / 2, "h", INK, "start")
    vel(f, bx - 10, by - a - 6, bx + 10, by - a - 6); t(f, bx, by - a - 15, r"\overline{v}", VELOCITY)      # over the middle of the block


def p_sisa(f):                       # a crate slides on a rough floor and slows down: the surfaces warm, the internal energy grows
    yf = 40; x, w, h = 42, 22, 15
    f.rect(18, yf, x + w - 18, 4.5, HEAT_LIGHT, None, 0)             # the warmed surfaces: behind and under the crate
    kitka(f, 26, r"\overline{F}_{\mu}", v=True, yf=yf, x0=x, w=w, h=h, rough=False, vy=7)      # the sliding crate of fy9-voimat: friction on the contact surface, against the motion
    t(f, 41, yf + 10.5, r"\Delta U")


def p_tyo(f):                        # a person pushes a crate the distance s with the force F along the displacement (compare 08.03, a slanting pull)
    yf = 36; x, w, h, s = 22.2, 20, 16, 34; yb = yf - 1.8
    floor(f, yf, x0=4, x1=88); person(f, x - 9.1, yf, 28, 1, "push"); crate(f, x, yb, w, h)
    f.rect(x + s, yb - h, w, h, "none", FAINT, 1.4, 2, 'stroke-dasharray="3 2.5"')          # where the crate ends up
    force(f, x + w / 2, yb - h / 2, x + s - 2, yb - h / 2); t(f, x + w + (s - w) / 2 - 1.5, yb - h - 3.5, r"\overline{F}", FORCE)
    for xx in (x + w, x + w + s): helper(f, xx, yf + 1.5, xx, yf + 7)                          # the same (front) face of the crate at the start and at the end
    dim_h(f, x + w, x + w + s, yf + 7, "s", 8)


def p_poltto(f):                     # a burning log of mass m: the heat Q goes to the surroundings
    f.rect(24, 44, 44, 9, "#c99a63", "#7a5524", 1.6, 4); f.circle(26.5, 48.5, 4.5, SAND, "#7a5524", 1.6)
    flame(f, 46, 44.5, 22); t(f, 14, 48.5, "m")
    flow(f, 55, 27, 78, 11, w=4); t(f, 80, 26, "Q")


# ---- teho: the same (t, P) curve read in two ways ----
GX0, GY0, TA, TB = 25, 37, 34, 75    # the origin of the graphs; the interval of the curve


def teho(x):
    """The height of the drawn power curve at x (a device whose power varies)."""
    s = (x - TA) / (TB - TA); return 5 + 15 * math.sin(math.pi * s) ** 2 + 6 * s


def kayra(f):
    curve(f, [(TA + i * (TB - TA) / 60, GY0 - teho(TA + i * (TB - TA) / 60)) for i in range(61)], HEAT, 1.9)


def p_keskiteho(f):                  # the area under the curve is the energy; the level P_ka gives the same area in the same time
    k = 400; mean = sum(teho(TA + (i + .5) * (TB - TA) / k) for i in range(k)) / k        # computed from the drawn curve
    f.path("M" + " L".join(f"{TA + i * (TB - TA) / 60:.2f},{GY0 - teho(TA + i * (TB - TA) / 60):.2f}" for i in range(61)) + f" L{TB},{GY0} L{TA},{GY0} Z", HEAT_LIGHT, None, 0)
    axes(f, "t", "P", GX0, GY0, 88, 4); kayra(f)
    for x in (TA, TB): f.line(x, GY0, x, GY0 - teho(x), INK, 1.1)
    f.line(GX0, GY0 - mean, TB, GY0 - mean, INK, 1.3, "4 2.5"); t(f, GX0 - 3, GY0 - mean, r"P_\text{ka}", INK, "end")
    t(f, 55, GY0 - 6.5, r"\Delta E", INK, "middle", 12); dim_h(f, TA, TB, GY0 + 5.5, r"\Delta t", 7.5)


def p_hetki(f):                      # the value of the same curve at one moment
    x1 = TA + 0.3 * (TB - TA); y1 = GY0 - teho(x1)
    axes(f, "t", "P", GX0, GY0, 88, 4); kayra(f)
    helper(f, x1, GY0, x1, y1, INK); helper(f, GX0, y1, x1, y1, INK); f.circle(x1, y1, 2.3, INK)
    f.line(x1, GY0 - 2.5, x1, GY0 + 2.5, INK, 1.2); f.line(GX0 - 2.5, y1, GX0 + 2.5, y1, INK, 1.2)
    t(f, x1, GY0 + 9, "t_1"); t(f, GX0 - 4, y1, "P_1", INK, "end")


def p_pt(f):                         # constant power: the energy of the interval from t_1 to t_2 is the rectangle under the line
    x1, x2, y = 34, 70, 19
    f.rect(x1, y, x2 - x1, GY0 - y, HEAT_LIGHT, None, 0)
    axes(f, "t", "P", GX0, GY0, 88, 4); f.line(GX0, y, 80, y, HEAT, 1.9)
    for x in (x1, x2): f.line(x, GY0 + 2.5, x, y, INK, 1.2, "3 2")
    t(f, (x1 + x2) / 2, (y + GY0) / 2, "E"); t(f, x1, GY0 + 9, "t_1"); t(f, x2, GY0 + 9, "t_2")


def p_kwh(f):                        # the same graph with numbers: 1 kW for 1 h is 1 kWh
    x0, x2, y = 35, 76, 18
    f.rect(x0, y, x2 - x0, GY0 - y, HEAT_LIGHT, None, 0)
    axes(f, "t", "P", x0, GY0, 90, 4); f.line(x0, y, x2, y, HEAT, 1.9); f.line(x2, GY0, x2, y, INK, 1.2, "3 2")
    f.line(x0 - 2.5, y, x0 + 2.5, y, INK, 1.2); t(f, x0 - 5, y, r"1\,\text{kW}", INK, "end", 12)
    t(f, (x0 + x2) / 2, (y + GY0) / 2, r"1\,\text{kWh}", INK, "middle", 12); dim_h(f, x0, x2, GY0 + 5.5, r"1\,\text{h}", 7.5)


# ---- hyötysuhde ----
def p_haviot(f):                     # a lamp: the energy taken in splits into light (useful) and into warming the surroundings (losses)
    wo, wa = 7, 2.6; wh = wo - wa                    # the widths of the flows: taken = useful + losses
    flow(f, 4, 36, 33, 36, w=wo); t(f, 12, 22, r"W_\text{o}")
    flow(f, 45, 25, 45, 5, w=wh); t(f, 60, 12, r"W_\text{h}")      # the losses warm the surroundings: the colours of heat (grey is work in the maps of heat and gases)
    flow(f, 56, 36, 84, 36, LIGHT_EDGE, LIGHT, wa); t(f, 71, 47, r"W_\text{a}")
    bulb(f, 45, 35, 8.5, lit=False); f.circle(45, 35, 8.5, LIGHT, INK, 1.8)


def p_tehot(f):                      # two bars from the same zero level: the power taken and the smaller useful power given
    f.rect(16, 8, 24, 44, HEAT_LIGHT, HEAT, 1.6, 2); f.rect(52, 24, 24, 28, LIGHT, LIGHT_EDGE, 1.6, 2)
    f.line(8, 52, 84, 52, INK, 1.9, cap="round")
    t(f, 28, 30, r"P_\text{o}"); t(f, 64, 38, r"P_\text{a}")


def turbine(f, x, y, r=8):
    """A turbine wheel: a rim, a hub and curved blades."""
    f.circle(x, y, r, GREY, INK, 1.6)
    for k in range(6):
        a = math.radians(60 * k); b = a + 0.9
        f.path(f"M{x + 2 * math.cos(a):.2f},{y + 2 * math.sin(a):.2f} Q{x + r * .62 * math.cos(a):.2f},{y + r * .62 * math.sin(a):.2f} {x + (r - 1.2) * math.cos(b):.2f},{y + (r - 1.2) * math.sin(b):.2f}", "none", INK, 1.3, 'stroke-linecap="round"')
    f.circle(x, y, 2, INK)


def p_ketju(f):                      # turbine, generator, lamp: every stage has its own efficiency, written under it
    y = 22
    turbine(f, 15, y, 9.5); f.circle(46, y, 9.5, GREY, INK, 1.6); t(f, 46, y, r"\text{G}")
    f.rect(73, y + 5.5, 6, 6, GREY, INK, 1.4, 1); f.circle(76, y, 6.5, LIGHT, INK, 1.6)
    flow(f, 27, y, 35, y, w=3.6); flow(f, 58, y, 67, y, w=2.8)
    for k, cx in enumerate((15, 46, 76)): t(f, cx, 46, rf"\eta_{k + 1}")


POIKKEAMAT = {
    r"P = Fv": "MAFY: hetkellinen teho P = Fv (F on nopeuden suuntainen voima); ei jakson tekstissä. Opettaja 2026-12-15: lisätään olemassa olevaan laatikkoon",
    r"W = Fs\cos\alpha": "opettaja 2026-12-15: työn yhtälö täsmennetään muotoon W = Fs cos α; jakson tekstissä on MAFY:n W = Fs (voima liikkeen suuntainen)",
    r"P_\text{ka} = \frac{\Delta E}{\Delta t}": "opettaja 2026-12-15: keskiteho erotetaan hetkellisestä tehosta; jakson tekstissä sama kaava on P = ΔE/Δt ja lause 'epätasaisessa käytössä kaava antaa keskitehon', eikä keskiteholla ole siinä omaa tunnusta. Alaindeksi ka kuten keskivoimassa F_ka jakson fy9-sailymislait kartassa; P_k sekoittuisi liike-energian tunnukseen E_k (riippumaton arvio 2026-12-15)",
    r"E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k} + \Delta U": "opettaja 2026-12-15: kokonaisenergia säilyy, vaikka mekaaninen energia vähenee; jakson tekstissä tämä on sanoina ('kaikkien energialajien summa, myös sisäenergian'). Tunnukset kuten jaksossa fy9-sailymislait ja ΔU kuten jaksossa fy9-lampo",
}

MAINS = [
    {"title": ["ENERGIA"], "branches": [
        {"label": [T("ei synny eikä katoa:"), T("eristetyssä systeemissä pätee")], "boxes": [
            {"k": "law", "n": "energian säilyminen", "f": r"E_\text{alussa} = E_\text{lopussa}",
             "c": [T("summassa kaikki energialajit;"), T("kitkaton liuku: mekaaninen energia säilyy")], "see": "fy9-sailymislait", "pic": p_sailyy}]},
        {"label": [T("säilyy: mekaanisen energian"), T("vähetessä kasvaa yhtä paljon")], "boxes": [
            {"k": "concept", "n": "sisäenergia", "f": r"E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k} + \Delta U",
             "c": [T("kitka ja ilmanvastus muuttavat"), T("mekaanista energiaa sisäenergiaksi")], "pic": p_sisa}]},
        {"label": [T("siirtyy, kun työtä tekee voiman"), T("siirtymän suuntainen komponentti:")], "boxes": [
            {"k": "concept", "n": "voiman tekemä työ", "f": r"W = Fs\cos\alpha",
             "c": [r"\alpha\text{ on voiman ja siirtymän välinen kulma;}", r"\text{kuvassa }\alpha = 0\text{, joten }W = Fs"], "see": "fy9-sailymislait", "pic": p_tyo}]},
        {"label": [T("saadaan polttoaineesta:"), T("sen määrä on")], "boxes": [
            {"k": "concept", "n": "palamisessa vapautuva lämpö", "f": r"Q = Hm",
             "c": [T("kun polttoaine palaa täydellisesti;"), r"H\text{: taulukko Polttoaineiden lämpöarvoja}"], "pic": p_poltto}]},
    ]},
    {"title": ["TEHO"], "branches": [      # no general formula under the title: P = dE/dt is the mean power, and it stands in its own box with the index ka (teacher 2026-12-15, second check)
        {"label": [T("laskettuna koko aikavälin"), T("energiasta on")], "boxes": [
            {"k": "concept", "n": "keskiteho", "f": r"P_\text{ka} = \frac{\Delta E}{\Delta t}",
             "c": [T("sama energia samassa ajassa"), r"\text{kuin tasaisella teholla }P_\text{ka}"], "pic": p_keskiteho}]},
        {"label": [T("luettuna kuvaajalta"), T("yhdellä hetkellä on")], "boxes": [
            {"k": "concept", "n": "hetkellinen teho", "f": r"P = Fv",
             "c": [r"F\text{ = nopeuden suuntainen voima;}", r"\text{kuvaajasta: lue }P_1 = P(t_1)\text{ käyrältä}"], "see": "fy9-tasavirta", "pic": p_hetki}]},
        {"label": [T("ajan funktiona piirrettynä:"), T("kuvaajan alle jäävä ala on")], "boxes": [
            {"k": "concept", "n": "energia", "f": r"E = P\,t",
             "c": [r"\text{tasainen teho: suorakulmio, }t = t_2 - t_1\text{;}", T("muuten ala lasketaan paloina")], "see": "fy9-mittaaminen", "pic": p_pt},
            {"k": "concept", "n": "energia kilowattitunteina", "f": [r"1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s}", r"= 3{,}6\,\text{MJ}"],
             "c": [T("teho kilowatteina, aika tunteina;"), T("kWh on energian yksikkö, ei tehon")], "arrow": True, "pic": p_kwh}]},
    ]},
    {"title": ["HYÖTYSUHDE"], "f": r"\eta = \frac{W_\text{a}}{W_\text{o}}", "branches": [
        {"label": [r"\text{on alle }100\,\%\text{, koska osan}", T("otetusta energiasta vievät")], "boxes": [
            {"k": "concept", "n": "häviöt", "f": r"W_\text{o} = W_\text{a} + W_\text{h}",
             "c": [T("energia säilyy: häviöt muuttuvat"), T("sisäenergiaksi, eivät katoa")], "pic": p_haviot}]},
        {"label": [T("on tasaisesti käyvällä"), T("laitteella sama kuin")], "boxes": [
            {"k": "concept", "n": "tehojen suhde", "f": r"\eta = \frac{P_\text{a}}{P_\text{o}}",
             "c": [r"P_\text{a}\text{ = annettu hyötyteho, }P_\text{o}\text{ = otettu teho}"], "pic": p_tehot}]},
        {"label": [T("on energiaketjussa vaiheiden"), T("hyötysuhteiden tulo:")], "boxes": [
            {"k": "concept", "n": "koko ketjun hyötysuhde", "f": r"\eta = \eta_1\eta_2\eta_3",
             "c": [T("vaiheen antama teho on"), T("seuraavan vaiheen ottama teho")], "pic": p_ketju}]},
    ]},
]
