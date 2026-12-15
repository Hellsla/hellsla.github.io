"""Concept map of the unit fy9-moderni, Kvantti-ilmiöt, ydin ja säteily (work queue 95.0; the teacher's corrections of 2026-12-15).
`python3 render.py fy9-moderni` draws and checks it. Radiation is orange in every picture: a photon is a wavy arrow, a beam a
wide outlined arrow whose width is its intensity. Curves, crossings, counts and widths are computed from the box's formula."""
from kasitekartta import *

RAD, RAD_LIGHT = HEAT, HEAT_LIGHT            # radiation: photons, beams, rays
pi, sin, cos = math.pi, math.sin, math.cos


def guide(f, x1, y1, x2, y2):
    """A helper line: thinner than a dimension line, dashed."""
    f.line(x1, y1, x2, y2, MUTED, 1, "2.5 2")


def photon(f, x1, y1, x2, y2, lam=8, amp=2.6, col=RAD, head=6):
    """A photon: a wavy line from (x1, y1) with an arrowhead at (x2, y2); a whole number of wavelengths near lam."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux
    body = L - head; lam = body / max(1, round(body / lam)); k = max(24, int(body * 3))
    curve(f, [(x1 + ux * s + nx * amp * sin(2 * pi * s / lam), y1 + uy * s + ny * amp * sin(2 * pi * s / lam)) for s in (body * i / k for i in range(k + 1))], col, 1.8)
    bx, by, hw = x2 - ux * head, y2 - uy * head, head * .45
    f.path(f"M{x2:.2f},{y2:.2f} L{bx + nx * hw:.2f},{by + ny * hw:.2f} L{bx - nx * hw:.2f},{by - ny * hw:.2f} Z", col)
    return lam


def proton(f, x, y, r=3.2):           # a proton carries a plus sign, so that it is told from a neutron without colour too
    f.circle(x, y, r, FORCE_LIGHT, FORCE, 1.2); f.line(x - 1.7, y, x + 1.7, y, FORCE, 1); f.line(x, y - 1.7, x, y + 1.7, FORCE, 1)


def neutron(f, x, y, r=3.2): f.circle(x, y, r, GREY, MUTED, 1.2)


# ---- fotoni ----
def p_fotoni(f):                     # two photons: half the wavelength, twice the energy (E = hc / lambda)
    for y, lam, e, lab, x1 in ((15, 24, "E", r"\lambda", 40), (41, 12, "2E", r"\lambda/2", 28)):
        lam = photon(f, 6, y, 66, y, lam, 4)
        a, b = 6 + lam * .75, 6 + lam * 1.75                             # two successive crests (the wave starts downwards on the page)
        for x in (a, b): guide(f, x, y - 4, x, y + 10)
        f.line(a, y + 10, b, y + 10, INK, 1.2)
        for x in (a, b): f.line(x, y + 7, x, y + 13, INK, 1.2)
        t(f, b + 4, y + 10, lab, INK, "start", 12); t(f, 78, y, e, RAD)


VS = (108, 60)
def p_valosahko(f):                  # a photon reaches the metal surface; an electron leaves from the same spot
    sx, sy = 40, 43; ex, ey = 58, 25; ux, uy = (ex - sx) / math.hypot(ex - sx, ey - sy), (ey - sy) / math.hypot(ex - sx, ey - sy)
    f.rect(6, sy, 96, 12, ALUMINIUM, INK, 1.6, 1); t(f, 92, sy + 6, "W", INK, "middle", 12)
    photon(f, 9, 7, sx, sy, 9, 2.8); t(f, 30, 14, "hf", RAD, "start")
    guide(f, sx, sy, ex, ey)                                             # the electron's track from where the photon arrived
    vel(f, ex, ey, ex + 19 * ux, ey + 19 * uy); t(f, ex + 19 * ux + 5, ey + 19 * uy - 1, "v", VELOCITY, "start")
    charge(f, ex, ey, -1, 4)
    t(f, ex + 7, ey + 7, r"E_\text{k,max}", INK, "start", 12)           # a scalar: written beside the electron, not on the arrow


def _tasot(f, x0, x1, lx, anchor):   # two energy levels of an atom, named at one end
    for y, lab in ((13, r"E_\text{y}"), (47, r"E_\text{a}")):
        f.line(x0, y, x1, y, INK, 2.2, cap="round"); t(f, lx, y, lab, INK, anchor)


def p_emissio(f):                    # the atom drops to the lower level; the photon leaves sideways, outside the levels
    _tasot(f, 24, 58, 21, "end")
    f.circle(41, 13, 2.6, INK); f.arrow(41, 16, 41, 45, INK, 1.5, 6.5)
    photon(f, 62, 30, 90, 30, 7); t(f, 75, 19, "hf", RAD)


def p_absorptio(f):                  # a photon of exactly the right energy arrives from outside; the atom rises to the upper level
    _tasot(f, 34, 68, 71, "start")
    photon(f, 2, 30, 30, 30, 7); t(f, 15, 19, "hf", RAD)
    f.circle(51, 47, 2.6, INK); f.arrow(51, 44, 51, 15, INK, 1.5, 6.5)


# ---- ydin ----
ORDER_OF_DECAY = (5, 14, 0, 11, 7, 2, 12, 9, 3, 13, 6, 8, 15, 1, 10, 4)       # the cells of a 4 x 4 sample in the order their nuclei decay
HL = (104, 60)
def p_hajoamislaki(f):               # the same sample at t = 0, T and 2T: every half-life halves the nuclei that are left
    for i, (lab, tl) in enumerate(((r"N_0", "0"), (r"N_0/2", r"T_{1/2}"), (r"N_0/4", r"2T_{1/2}"))):
        cx = 18 + 34 * i; left = round(16 * .5 ** i); gone = ORDER_OF_DECAY[:16 - left]
        for c in range(16):
            x, y = cx - 9 + 6 * (c % 4), 17.3 + 6 * (c // 4)
            if c in gone: f.circle(x, y, 1.1, MUTED)
            else: f.circle(x, y, 2.1, COLD_LIGHT, COLD, 1.2)
        t(f, cx, 7, lab, INK, "middle", 12); t(f, cx, 50, tl, INK, "middle", 12)
        if i: vel(f, cx - 20.5, 26.3, cx - 13.5, 26.3, INK, 1.2)


PA = (104, 66)
def p_puoliintuminen(f):             # N(t) = N0 e^(-lambda t): the dashed lines meet on the curve at (T, N0 / 2)
    x0, y0, h, T = 33, 48, 34, 24; lam = math.log(2) / T                 # the origin leaves room for the label N_0/2 on one line
    Y = lambda x: y0 - h * math.exp(-lam * (x - x0))
    vel(f, x0, y0, x0 + 69, y0, INK, 1.4); vel(f, x0, y0, x0, 3, INK, 1.4)
    t(f, x0 + 5, 7.5, "N", INK, "start", 12); t(f, x0 + 68, y0 + 8, "t", INK, "end", 12)
    guide(f, x0, Y(x0 + T), x0 + T, Y(x0 + T)); guide(f, x0 + T, Y(x0 + T), x0 + T, y0 + 6)
    smooth(f, Y, x0, x0 + 62, COLD, 2, k=80)
    f.circle(x0 + T, Y(x0 + T), 2, INK)
    for y, lab in ((Y(x0), "N_0"), (Y(x0 + T), "N_0/2")): f.line(x0 - 2.5, y, x0 + 2.5, y, INK, 1.2); t(f, x0 - 5, y, lab, INK, "end", 12)
    f.line(x0, y0 + 6, x0 + T, y0 + 6, INK, 1.2)
    for x in (x0, x0 + T): f.line(x, y0 + 3, x, y0 + 9, INK, 1.2)
    t(f, x0 + T + 4, y0 + 8, r"T_{1/2}", INK, "start", 12)


def p_aktiivisuus(f):                # a sample of N nuclei (the bracket along it); the ones that decay during the time dt are ringed
    x0, y0, dx, dy, r = 17, 24, 9.5, 8.4, 3.7; xl, xr, yt, yb = x0 - 6, x0 + 4 * dx + 6, y0 - 6, y0 + 3 * dy + 6      # the grid of 5 x 4 nuclei, a ring's radius, the sides of the sample
    f.rect(xl, yt, xr - xl, yb - yt, "none", INK, 1.5, 6)
    ringed = [(1, 0), (3, 2), (4, 1)]                                    # scattered: which nucleus decays is random
    for i in range(5):
        for j in range(4):
            x, y = x0 + dx * i, y0 + dy * j
            if (i, j) in ringed: f.circle(x, y, 1.6, RAD); f.circle(x, y, r, "none", RAD, 1.4)
            else: f.circle(x, y, 2.8, COLD_LIGHT, COLD, 1.3)
    y = yt - 8; f.circle(xl + 12, y, 1.6, RAD); f.circle(xl + 12, y, r, "none", RAD, 1.4)      # the key over the sample: there are A dt ringed nuclei
    t(f, xl + 19, y, r"\text{:}\ A\,\Delta t", RAD, "start", 12)
    dim_v(f, xr + 5, yt, yb, "N")                                        # N: every nucleus of the sample


MB = (120, 64)
def _pylvaat(f, lab1, lab2, h1=38, h2=27):
    """Two masses as bars from the same zero level; the difference of their heights is the mass difference. Really it is
    under one per cent of the masses, so both bars are cut near the base line (a double slash: the bar is drawn in two
    pieces) and only their tops are compared. Returns the places of the bars: (x, top, width)."""
    y0, w, xa, xb, xd = 48, 26, 29, 84, 69; yc, s, g = 41.6, 1.5, 2.4       # the cut: its middle level, half its slant, its width
    vel(f, 10, y0, 10, 4, INK, 1.4); t(f, 15, 8, "m", INK, "start", 12)
    for x, h in ((xa, h1), (xb, h2)):
        f.path(f"M{x},{y0 - h} H{x + w} V{yc - s - g / 2} L{x},{yc + s - g / 2} Z", SAND_DARK, GRAIN, 1.5, 'stroke-linejoin="round"')
        f.path(f"M{x},{yc + s + g / 2} L{x + w},{yc - s + g / 2} V{y0} H{x} Z", SAND_DARK, GRAIN, 1.5, 'stroke-linejoin="round"')
    f.line(6, y0, 114, y0, INK, 1.8, cap="round")
    guide(f, xa + w, y0 - h1, xd + 4, y0 - h1); guide(f, xd - 4, y0 - h2, xb, y0 - h2)
    dim_v(f, xd, y0 - h1, y0 - h2, r"\Delta m")
    t(f, 4, y0 + 8, lab1, INK, "start", 12); t(f, 116, y0 + 8, lab2, INK, "end", 12)
    return (xa, y0 - h1, w), (xb, y0 - h2, w)


def p_massavaje(f):                  # helium-4: two protons and two neutrons apart are heavier than the nucleus they form (the difference is drawn far larger than it is)
    (xa, ya, w), (xb, yb, _) = _pylvaat(f, r"Z\,m_\text{H} + N\,m_\text{n}", r"m_\text{atomi}")
    cx, cy = xa + w / 2, ya + 15
    proton(f, cx - 6, cy - 6); neutron(f, cx + 6, cy - 6); neutron(f, cx - 6, cy + 6); proton(f, cx + 6, cy + 6)
    cx, cy = xb + w / 2, yb + 9                                           # the nucleus stays above the cut of the bar
    proton(f, cx - 3.2, cy - 3.2); neutron(f, cx + 3.2, cy - 3.2); neutron(f, cx - 3.2, cy + 3.2); proton(f, cx + 3.2, cy + 3.2)


def p_massaero(f):                   # a nuclear reaction: the products weigh less than what the reaction started from
    _pylvaat(f, r"m_\text{lähtöaineet}", r"m_\text{tuotteet}")


# ---- säteily ----
def p_annos(f):                      # the energy E of the radiation stays in tissue of the mass m
    f.rect(44, 12, 38, 36, HOT_LIGHT, HOT, 1.6, 5); t(f, 70, 30, "m", INK)
    flow(f, 6, 30, 58, 30, RAD, RAD_LIGHT, 7); t(f, 22, 16, "E", RAD)


EK = (120, 60)
def p_ekviv(f):                      # the same absorbed dose D of two kinds of radiation: H is 20 squares for alpha, one for beta and gamma
    u = 5
    sq = lambda x, y: f.rect(x, y, u, u, RAD_LIGHT, RAD, 1)
    t(f, 34.5, 7, "D", INK, "middle", 12); t(f, 102.5, 7, "H", INK, "middle", 12)
    for y, lab, w in ((25, r"\alpha", 20), (48, r"\beta, \gamma", 1)):
        t(f, 4, y, lab, INK, "start"); sq(32, y - u / 2)
        t(f, 62, y, rf"w_\text{{R}} = {w}", INK, "middle", 12)
        rows = -(-w // 5)
        for k in range(w): sq(90 + u * (k % 5), y - rows * u / 2 + u * (k // 5))


def p_heikennys(f):                  # a beam through a slab of the thickness x: the width of the arrow is the intensity, I = I0 e^(-mu x)
    xa, xb, w0, mux = 36, 58, 8, math.log(3)                             # the two faces of the slab; here mu x = ln 3, so I = I0 / 3
    f.rect(xa, 5, xb - xa, 36, GREY, INK, 1.6, 1)
    flow(f, 4, 23, xa - 1, 23, RAD, RAD_LIGHT, w0); flow(f, xb + 1, 23, 89, 23, RAD, RAD_LIGHT, w0 * math.exp(-mux))
    t(f, 14, 8, "I_0", RAD); t(f, 74, 12, "I", RAD)
    dim_h(f, xa, xb, 45, "x", 6)


PL = (120, 60)
def p_pistemainen(f):                # a point source: r1 and r2 = 2 r1 are measured along the same ray, from the centre of the source to the two arcs
    sx, sy, r1, a = 9, 34, 24, math.radians(30); r2 = 2 * r1; ray = r2 + 5      # the outer arc is longer, but the dose rate there is a quarter: both marks say so (teacher 2026-12-15, second check)
    for ang in (0, a): f.line(sx, sy, sx + ray * cos(ang), sy - ray * sin(ang), RAD, 1.4)
    for r in (r1, r2): f.path(f"M{sx + r:.2f},{sy} A{r},{r} 0 0 0 {sx + r * cos(a):.2f},{sy - r * sin(a):.2f}", "none", INK, 1.6)
    f.line(sx, sy + 4, sx, sy + 18, INK, 1.2)                            # both distances start at the centre of the source
    for r, dy, lab in ((r1, 7, "r_1"), (r2, 15, "r_2 = 2r_1")):
        f.line(sx, sy + dy, sx + r, sy + dy, INK, 1.2); f.line(sx + r, sy + dy - 3, sx + r, sy + dy + 3, INK, 1.2)
        t(f, sx + r + 4, sy + dy, lab, INK, "start")
    f.circle(sx, sy, 3.2, RAD, INK, 1.3)
    t(f, sx + r1 + 3, sy - 8, r"\dot{H}_1", INK, "start", 12); t(f, sx + r2 + 3, sy - 13, r"\dot{H}_2 = \dot{H}_1/4", INK, "start", 12)


ARIA = ("Käsitekartta: fotoni (fotonin energia ja liikemäärä, valosähköinen ilmiö, emissio ja absorptio), atomiydin (hajoamislaki, puoliintumisaika, "
        "aktiivisuus, massavaje ja ydinreaktion massaero) ja ionisoiva säteily (absorboitunut annos, ekvivalenttiannos, heikennyslaki, pistemäinen lähde).")

MAINS = [
    {"title": ["FOTONI"], "branches": [
        {"label": [T("on valon kvantti, ja sen"), T("taajuudesta seuraa")], "boxes": [
            {"k": "concept", "n": "fotonin energia ja liikemäärä", "f": [r"E = hf = \frac{hc}{\lambda}", r"p = \frac{E}{c} = \frac{h}{\lambda}"], "pic": p_fotoni, "see": "fy9-aallot",
             "c": [T("samalla taajuudella suurempi intensiteetti:"), T("enemmän fotoneja pinta-alaa ja aikaa kohti")]}]},
        {"label": [T("irrottaa metallista elektronin,"), r"\text{kun }hf \geq W\text{, ja tapahtuu}"], "boxes": [
            {"k": "concept", "n": "valosähköinen ilmiö", "f": r"hf = W + E_\text{k,max}", "pic": p_valosahko, "frame": VS,
             "c": [r"W\text{ = irrotustyö: taulukko Irrotustöitä}", T("yksi fotoni antaa energiansa yhdelle elektronille")]}]},
        {"label": [T("syntyy tai häviää, kun atomin"), T("energiatila muuttuu ja tapahtuu")], "boxes": [      # one branch: the pair stands side by side (teacher 2026-12-15, second check)
            {"k": "concept", "n": "emissio", "f": r"hf = E_\text{y} - E_\text{a}", "pic": p_emissio,
             "c": [T("atomi siirtyy ylemmältä tilalta alemmalle"), T("fotoni syntyy; spektrissä kirkas viiva")]},
            {"k": "concept", "n": "absorptio", "f": r"hf = E_\text{y} - E_\text{a}", "pic": p_absorptio,
             "c": [r"\text{vain kun }hf\text{ on täsmälleen tasojen erotus}", T("fotoni häviää; spektrissä tumma viiva")]}]},
    ]},
    {"title": ["ATOMIYDIN"], "branches": [
        {"label": [T("voi hajota itsestään, ja"), T("suurta ydinjoukkoa kuvaa")], "boxes": [
            {"k": "law", "n": "hajoamislaki", "f": r"N = N_0 e^{-\lambda t}", "pic": p_hajoamislaki, "frame": HL,
             "c": [r"N\text{ = hajoamatta olevien ytimien määrä}", r"\text{jokainen }T_{1/2}\text{ puolittaa sen}"]},
            {"k": "concept", "n": "puoliintumisaika ja hajoamisvakio", "f": r"\lambda = \frac{\ln 2}{T_{1/2}}", "arrow": True, "pic": p_puoliintuminen, "frame": PA,
             "c": [r"T_{1/2}\text{: aika, jossa puolet ytimistä hajoaa}", r"\lambda\text{ = hajoamisvakio; suuri }\lambda\text{: lyhyt }T_{1/2}"]},
            {"k": "concept", "n": "aktiivisuus", "f": [r"A = \lambda N", r"A = A_0 e^{-\lambda t}"], "arrow": True, "pic": p_aktiivisuus,
             "c": [r"\text{hajoamisia aikayksikössä; }1\,\text{Bq} = 1/\text{s}", r"\text{renkaat: ajassa }\Delta t\text{ hajonneet ytimet}"]}]},
        {"label": [T("on erillisiä osiaan kevyempi;"), T("sidoksen lujuuden kertoo")], "boxes": [
            {"k": "concept", "n": "ytimen massavaje", "f": [r"\Delta m = Z\,m_\text{H} + N\,m_\text{n} - m_\text{atomi}", r"E_\text{b} = \Delta m\,c^2"], "pic": p_massavaje, "frame": MB,
             "c": [r"m_\text{H}\text{: vetyatomin massa (elektronit kumoutuvat)}", r"E_\text{b}\text{: sidosenergia, tarvitaan ytimen purkamiseen}"]}]},
        {"label": [T("muuttuu reaktiossa: nukleoniluku ja varaus"), T("säilyvät; vapautuvan energian kertoo")], "boxes": [
            {"k": "concept", "n": "ydinreaktion massaero", "f": [r"\Delta m = m_\text{lähtöaineet} - m_\text{tuotteet}", r"E = \Delta m c^2"], "pic": p_massaero, "frame": MB,
             "c": [T("kun energiaa vapautuu, tuotteiden lepomassa"), T("on yhteensä pienempi kuin lähtöhiukkasten")]}]},
    ]},
    {"title": ["IONISOIVA", "SÄTEILY"], "branches": [
        {"label": [T("luovuttaa kudokseen energiaa;"), T("altistusta mittaa")], "boxes": [
            {"k": "concept", "n": "absorboitunut annos", "f": r"D = \frac{E}{m}", "pic": p_annos,
             "c": [r"\text{yksikkö gray: }1\,\text{Gy} = 1\,\text{J/kg}", r"E\text{ = kudokseen absorboitunut energia}"]},
            {"k": "concept", "n": "ekvivalenttiannos", "f": r"H = w_\text{R} D", "arrow": True, "pic": p_ekviv, "frame": EK,
             "c": [r"w_\text{R}\text{ = painotuskerroin taulukosta}", r"\text{yksikkö Sv; sama }D\text{, eri säteilylaji: eri }H"]}]},
        {"label": [T("vaimenee väliaineessa"), T("eksponentiaalisesti; sen kertoo")], "boxes": [
            {"k": "law", "n": "heikennyslaki", "f": r"I = I_0 e^{-\mu x}", "pic": p_heikennys,
             "c": [T("nuolen leveys esittää intensiteettiä"), T("pätee fotonisäteilylle (gamma, röntgen)")]}]},
        {"label": [T("heikkenee kääntäen verrannollisesti"), T("etäisyyden neliöön, kun sen lähettää")], "boxes": [
            {"k": "concept", "n": "pistemäinen lähde", "f": r"\frac{\dot{H}_2}{\dot{H}_1} = \frac{r_1^2}{r_2^2}", "pic": p_pistemainen, "frame": PL, "see": "fy9-aallot",
             "c": [r"\text{etäisyys }2r \rightarrow \text{neljäsosa alkuperäisestä}", r"\text{annosnopeudesta }\dot{H}\text{; väliaine ei vaimenna}"]}]},
    ]},
]

POIKKEAMAT = {
    r"A = A_0 e^{-\lambda t}": "MAFY: hajoamislaki aktiivisuudelle A = A_0 e^{−λt} (A_0 on alkuaktiivisuus); ei jakson tekstissä. Opettaja 2026-12-15: lisätään olemassa olevaan laatikkoon",
    r"\frac{\dot{H}_2}{\dot{H}_1} = \frac{r_1^2}{r_2^2}": "jaksossa johdon osana: annosnopeuksien suhteen ketjun ensimmäinen ja viimeinen jäsen",
    r"E_\text{b} = \Delta m\,c^2": "MAFY: ytimen sidosenergia E_b = Δmc²; luvussa Massavaje ja ytimen sidosenergia (fy8-10) tunnus on E_B",
    r"\Delta m = Z\,m_\text{H} + N\,m_\text{n} - m_\text{atomi}": "ei jakson tekstissä; opettaja 2026-12-15: määrittele massavaje ja sen etumerkki. Muoto on luvun Massavaje ja ytimen sidosenergia (fy8-10) ja sanaston",
}
