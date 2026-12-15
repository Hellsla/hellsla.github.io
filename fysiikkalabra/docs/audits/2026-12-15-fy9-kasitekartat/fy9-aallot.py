"""Concept map of the unit fy9-aallot, Värähtely, aallot ja ääni (work queue 95.0; the teacher's corrections of 2026-12-15).
`python3 render.py fy9-aallot` draws and checks it. Every curve, node, antinode, path length and wave front of the
pictures is computed from the formula of its box; the numbers a picture is built on stand at the top of its function."""
from kasitekartta import *

SIG = COLD                                   # a wave, a signal, a wave front
pi, sin, cos = math.pi, math.sin, math.cos


def guide(f, x1, y1, x2, y2):
    """A helper line: thinner than a dimension line, dashed."""
    f.line(x1, y1, x2, y2, MUTED, 1, "2.5 2")


def dim_line(f, x1, y1, x2, y2, tex, off=7, tick=3):
    """A dimension line in any direction, with end ticks; its label off to the left of the direction of travel."""
    L = math.hypot(x2 - x1, y2 - y1); nx, ny = (y2 - y1) / L, -(x2 - x1) / L
    f.line(x1, y1, x2, y2, INK, 1.2)
    for x, y in ((x1, y1), (x2, y2)): f.line(x - nx * tick, y - ny * tick, x + nx * tick, y + ny * tick, INK, 1.2)
    t(f, (x1 + x2) / 2 + nx * off, (y1 + y2) / 2 + ny * off, tex)


# ---- värähtely ----
def p_jousivoima(f):                 # a block on a spring, pulled to the right of its equilibrium position: F points back
    xe, x, yb, w, h = 44, 18, 38, 22, 16; xc = xe + x                    # equilibrium centre, displacement, floor, the block
    f.line(6, 12, 6, yb, INK, 2.2); floor(f, yb, x0=6, x1=88)
    spring(f, 6, xc - w / 2, yb - 5, turns=7, amp=3)
    crate(f, xc - w / 2, yb, w, h)
    guide(f, xe, 13, xe, 50); guide(f, xc, 13, xc, 50)                   # the centre at equilibrium and the centre now
    t(f, xe, 8, "0", INK, "middle", 12)
    force(f, xc, yb - 12, xc - 26, yb - 12); t(f, xc - 30, 17, r"\overline{F}", FORCE)      # the restoring force starts on the block
    vel(f, xe, 46, xc, 46, INK, 1.5); t(f, xc + 5, 46, r"\overline{x}", INK, "start")       # the displacement, from 0 to the centre


GX0, GY0, GAMP, GPER = 10, 23, 9, 30        # the two sine pictures share their geometry: origin, amplitude, period (wavelength)
def _sine(f, xl, yl, mark):
    """A sine that starts downwards from the origin; the distance of two successive peaks is marked with the same
    helper lines in the time graph (T) and in the snapshot (lambda)."""
    vel(f, GX0, GY0, 89, GY0, INK, 1.4); vel(f, GX0, GY0 + GAMP + 2, GX0, 4, INK, 1.4)
    t(f, 88, GY0 + 7, xl, INK, "end", 12); t(f, GX0 + 5, 8, yl, INK, "start", 12)
    smooth(f, lambda x: GY0 + GAMP * sin(2 * pi * (x - GX0) / GPER), GX0, GX0 + 2.2 * GPER, SIG, 2, k=160)
    p1, p2 = GX0 + .75 * GPER, GX0 + 1.75 * GPER                         # two successive peaks
    for p in (p1, p2): guide(f, p, GY0 - GAMP, p, 43)
    dim_h(f, p1, p2, 43, mark, 8)


def p_jakso(f):                      # the (t, x) graph of the oscillator: one period from peak to peak
    _sine(f, "t", "x", "T")


def p_heiluri(f):                    # a pendulum drawn at the small angle of 8 degrees: l from the pivot to the bob's centre
    px, py, l, a = 46, 7, 40, math.radians(8)
    bx, by = px + l * sin(a), py + l * cos(a)
    guide(f, px, py, px, 54)
    nx, ny, off = -cos(a), sin(a), 14                                                 # the dimension runs beside the string, on its left,
    for x, y in ((px, py), (bx, by)): f.line(x, y, x + (off + 2) * nx, y + (off + 2) * ny, MUTED, 1)      # from the pivot and from the bob's centre
    dim_line(f, bx + off * nx, by + off * ny, px + off * nx, py + off * ny, "l", 6)
    f.line(38, py, 62, py, INK, 2.2); f.line(px, py, bx, by, INK, 1.8); ball(f, bx, by, 4.5); f.circle(bx, by, 1, INK)
    r = 25; f.path(f"M{px},{py + r} A{r},{r} 0 0 0 {px + r * sin(a):.2f},{py + r * cos(a):.2f}", "none", INK, 1.3)
    mx, my = px + (r + 1.5) * sin(a / 2), py + (r + 1.5) * cos(a / 2)
    f.line(mx, my, 57, 26, MUTED, 1); t(f, 59, 24, r"\theta", INK, "start")          # the angle is named outside its narrow arc
    acc(f, 78, 30, 78, 48); t(f, 83, 39, "g", ACCEL, "start")


# ---- aalto ----
def p_aalto(f):                      # the snapshot of a wave travelling to the right: the wavelength from peak to peak
    _sine(f, "x", "y", r"\lambda")
    vel(f, 50, 7, 74, 7); t(f, 80, 7, "v", VELOCITY)


IF = (112, 64); S1, S2, LAM, A0 = (11, 21), (11, 53), 24, 4.5     # the frame, the two sources, the wavelength in the picture, the amplitude of each wave at the listening point
def _meet(d1, d2):
    """The point to the right of the sources that is d1 from the upper source and d2 from the lower one."""
    y = (d1 ** 2 - d2 ** 2 + S2[1] ** 2 - S1[1] ** 2) / (2 * (S2[1] - S1[1]))
    return S1[0] + math.sqrt(d1 ** 2 - (y - S1[1]) ** 2), y


def _interferenssi(f, n1, n2):
    """Two loudspeakers in phase and a listening point n1 and n2 wavelengths away from them. The ticks on the paths are a
    wavelength apart, counted from each source (a tick that would fall on the listening point is left out). Beside the point: what a microphone there records, the sum of the two waves,
    on the same scale in both pictures. The two waves have the same amplitude A0 at the point (teacher 2026-12-15, second check), so
    half a wavelength of path difference gives a straight line: the sum is zero."""
    d1, d2 = n1 * LAM, n2 * LAM; P = _meet(d1, d2)
    for S, d in ((S1, d1), (S2, d2)):
        ux, uy = (P[0] - S[0]) / d, (P[1] - S[1]) / d
        f.line(S[0], S[1], P[0], P[1], MUTED, 1.3)
        for k in range(1, int(d / LAM + 1e-6) + 1):
            if d - k * LAM < 1: continue                                  # the listening point itself marks this one
            x, y = S[0] + k * LAM * ux, S[1] + k * LAM * uy
            f.line(x + 2.8 * uy, y - 2.8 * ux, x - 2.8 * uy, y + 2.8 * ux, INK, 1.3)
        speaker(f, S[0] - 4, S[1], 1, .8)
    f.circle(P[0], P[1], 2.4, INK)
    g0, g1, per = 74, 110, 9.5                                           # the small time graph, clearly apart from the point
    f.line(g0, P[1] - 10.5, g0, P[1] + 10.5, INK, 1); vel(f, g0, P[1], g1, P[1], INK, 1)
    amp = [(A0, 2 * pi * d / LAM) for d in (d1, d2)]                     # (amplitude, phase lag) of each wave at the point
    smooth(f, lambda x: P[1] - sum(a * cos(2 * pi * (x - g0) / per - ph) for a, ph in amp), g0, g1 - 8, SIG, 1.8, k=120)
    t(f, g1 - 2, P[1] + 7, "t", INK, "middle", 12)


def p_vahvistaa(f):                  # the listening point is as far from both sources: the waves arrive in phase
    _interferenssi(f, 2, 2)
    t(f, 22, 15, r"s_1 = 2\lambda", INK, "start"); t(f, 32, 55, r"s_2 = 2\lambda", INK, "start")


def p_heikentaa(f):                  # the same sources, the point moved: the lower path is half a wavelength longer; equal amplitudes, so the record is a straight line
    _interferenssi(f, 1.5, 2)
    t(f, 13, 8, r"s_1 = 1{,}5\lambda", INK, "start"); t(f, 38, 46, r"s_2 = 2\lambda", INK, "start")


SW = (112, 62); XA, XB, YS, AS, WALL, AP = 14, 98, 27, 9.5, 12, 7.5     # the three standing waves: frame, the ends, the axis, the string's amplitude, a pipe's half width, the amplitude in a pipe (clear of its walls)
def _seisova(f, shape, amp=AS):
    """The two extreme positions of the fundamental: the displacement shape(u) along the length, u = 0 ... 1."""
    f.line(XA, YS, XB, YS, RULE, 1)
    for sg in (1, -1): smooth(f, lambda x: YS - sg * amp * shape((x - XA) / (XB - XA)), XA, XB, SIG, 1.9, k=90)
    dim_h(f, XA, XB, 45, "L", 7)


def _putki(f, closed):               # the side walls of a pipe; the ends stay open unless the right one is closed
    for y in (YS - WALL, YS + WALL): f.line(XA, y, XB, y, INK, 1.9, cap="round")
    if closed: f.rect(XB, YS - WALL - 1, 3.5, 2 * WALL + 2, INK, INK, 1, 1)


def _kohta(f, x, word, anchor="middle"): t(f, x, 7, T(word), INK, anchor, 12)


def p_kieli(f):                      # a string fixed at both ends: displacement nodes at the ends, an antinode in the middle
    _seisova(f, lambda u: sin(pi * u))
    for x in (XA - 4, XB): f.rect(x, YS - 9, 4, 18, INK, INK, 1, 1)
    _kohta(f, 6, "solmu", "start"); _kohta(f, (XA + XB) / 2, "kupu"); _kohta(f, 106, "solmu", "end")


def p_avoin(f):                      # a pipe open at both ends: antinodes of the air's displacement at the ends, a node in the middle
    _putki(f, False); _seisova(f, lambda u: cos(pi * u), AP)
    _kohta(f, 5, "kupu", "start"); _kohta(f, (XA + XB) / 2, "solmu"); _kohta(f, 107, "kupu", "end")


def p_suljettu(f):                   # a pipe closed at the right end: an antinode at the open end, a node at the closed one; a quarter wave
    _putki(f, True); _seisova(f, lambda u: cos(pi * u / 2), AP)
    _kohta(f, 5, "kupu", "start"); _kohta(f, 107, "solmu", "end")


# ---- ääni ----
def p_huojunta(f):                   # the sum of two tones of nearly the same frequency, and its envelope from the same two frequencies
    f1, f2, x0, y0, A = 11 / 72, 9 / 72, 10, 21, 6                     # cycles per unit of the time axis; the loudness peaks at x0 + 36 k
    f.line(5, y0, 89, y0, RULE, 1)
    smooth(f, lambda x: y0 - A * (cos(2 * pi * f1 * (x - x0)) + cos(2 * pi * f2 * (x - x0))), 5, 88, SIG, 1.3, k=660)
    for sg in (1, -1): smooth(f, lambda x: y0 - sg * 2 * A * abs(cos(pi * (f1 - f2) * (x - x0))), 5, 88, HEAT, 1.3, "3.5 2.5", k=330)
    m1, m2 = x0 + 1 / (f1 - f2), x0 + 2 / (f1 - f2)                      # two successive maxima of the loudness
    for m in (m1, m2): guide(f, m, y0 + 2 * A, m, 41)
    dim_h(f, m1, m2, 41, r"1/f_\text{H}", 8)


XS, YSRC, LAM0, BETA, EAR = 22, 32, 8, .4, 82      # the siren, the wavelength of the source at rest, v_L / v, the listener
def _doppler(f, d):
    """The ambulance and the listener, the same distance apart in every picture, and the wave fronts between them, on one scale:
    the front sent k periods ago is a circle of the radius k * LAM0 round the place where the siren then was.
    d = 1: the source moves towards the listener, -1: away from it, 0: it stands."""
    floor(f, 52); x = XS - (17.5 if d < 0 else 14.5)
    car(f, x, 52, -1 if d < 0 else 1, WHITE, 32); f.rect(XS - 2.5, 30.5, 5, 3.5, SIG, INK, .8, 1)
    f.path(f"M{x + 15},43 h4 m-2,-2 v4", "none", FORCE, 1.6)
    for k in range(1, 12):
        cx, R = XS - d * BETA * LAM0 * k, LAM0 * k
        if x + 32 + 5 < cx + R < EAR - 10:
            a = math.asin(min(13 / R, .59))                              # every arc stays clear of the road
            f.path(f"M{cx + R * cos(a):.2f},{YSRC - R * sin(a):.2f} A{R:.2f},{R:.2f} 0 0 1 {cx + R * cos(a):.2f},{YSRC + R * sin(a):.2f}", "none", SIG, 1.6, 'stroke-linecap="round"')
    person(f, EAR, 52, 28)
    if d: vel(f, x + 16 - 10 * d, 21, x + 16 + 10 * d, 21); t(f, x + 16, 9, r"v_\text{L}", VELOCITY)      # over the middle of the car


def p_kohti(f): _doppler(f, 1)       # the fronts ahead of the source are packed: (v - v_L) T apart


def p_pois(f): _doppler(f, -1)       # behind the source they are (v + v_L) T apart


def p_havaitsija(f):                 # the source stands, the fronts are v T apart; the listener walks towards it and meets them more often
    _doppler(f, 0)
    vel(f, EAR + 8, 17, EAR - 7, 17); t(f, EAR + 1, 8, r"v_\text{H}", VELOCITY)      # clear of the outermost front


def p_intensiteetti(f):              # the power P that passes through the area A, which stands at right angles to the direction of travel
    xa, y = 60, 30
    speaker(f, 11, y); fronts(f, 16, y, (9, 17), 24)
    flow(f, 38, y, 86, y, HEAT, HEAT_LIGHT, 6)
    f.path(f"M{xa - 5},{y - 17} L{xa + 5},{y - 22} V{y + 17} L{xa - 5},{y + 22} Z", COLD_LIGHT, SIG, 1.6, 'stroke-linejoin="round"')
    f.path(f"M{xa},{y + 3} H77 V{y + 6} L86,{y} L77,{y - 6} V{y - 3} H{xa}", HEAT_LIGHT, HEAT, 1.2)      # the arrow comes out of the area
    t(f, xa - 12, 11, "A", INK); t(f, 78, 17, "P", HEAT)


TASO = (116, 70)
def p_taso(f):                       # L = 10 lg(I / I0) dB against a linear I axis, drawn only for I > 0: L = 0 at I0, 10 dB at 10 I0
    x0, y0, ui, ul = 16, 48, 8.6, 3.3                                      # the origin (I = 0, L = 0 dB); units per I0 and per decibel
    X, Y = lambda i: x0 + ui * i, lambda i: y0 - ul * 10 * math.log10(i)
    vel(f, x0, y0, 113, y0, INK, 1.4); vel(f, x0, 64, x0, 4, INK, 1.4)
    t(f, 113, y0 - 8, "I", INK, "end", 12); t(f, x0 + 5, 7, "L", INK, "start", 12); t(f, x0 - 4, y0, "0", INK, "end", 12)
    guide(f, x0, Y(10), X(10), Y(10)); guide(f, X(10), Y(10), X(10), y0)
    curve(f, [(X(i / 20), Y(i / 20)) for i in range(9, 213)], SIG, 2)    # from 0,45 I0 to 10,6 I0
    for i in (1, 10): f.circle(X(i), Y(i), 2.2, INK); f.line(X(i), y0 - 2.5, X(i), y0 + 2.5, INK, 1.2)
    t(f, X(1) + 2, y0 + 9, "I_0", INK, "start", 12); t(f, X(10), y0 + 9, "10I_0", INK, "middle", 12)
    t(f, X(6.2), Y(10) - 7, r"10\,\text{dB}", INK, "middle", 12)


ARIA = ("Käsitekartta: värähtely (harmoninen voima, jousen ja heilurin jaksonaika), aalto (perusyhtälö, interferenssin ehdot, "
        "kielen ja putkien seisovat aallot) ja ääni (huojunta, Dopplerin ilmiö, intensiteetti ja intensiteettitaso).")

NOLLASTA = r"n = 0, 1, 2, \ldots"                                           # the second formula row of the two interference boxes
VIIVAT = r"\Delta s = |s_2 - s_1|\text{; viivat aallonpituuden välein}"      # their second small row: what the ticks on the paths are

MAINS = [
    {"title": ["VÄRÄHTELY"], "f": r"f = \frac{1}{T}", "branches": [
        {"label": [T("on harmonista, kun"), T("kappaleeseen vaikuttaa")], "boxes": [
            {"k": "concept", "n": "harmoninen voima", "f": r"\overline{F} = -k\overline{x}", "pic": p_jousivoima,
             "c": [r"\overline{x}\text{ = poikkeama tasapainoasemasta}", T("voima osoittaa kohti tasapainoasemaa")]}]},
        {"label": [T("toistuu samanlaisena,"), T("kun on kulunut")], "boxes": [
            {"k": "concept", "n": "harmonisen värähtelijän jaksonaika", "f": r"T = 2\pi\sqrt{\frac{m}{k}}", "pic": p_jakso,
             "c": [T("punnus jousessa; ei riipu amplitudista"), r"\text{aikakuvaaja: }T\text{ huipusta huippuun}"]},
            {"k": "concept", "n": "matemaattisen heilurin jaksonaika", "f": r"T = 2\pi\sqrt{\frac{l}{g}}", "pic": p_heiluri, "see": "fy9-kokeellisuus",
             "c": [r"\text{pieni heilahduskulma (kuvassa }8^\circ\text{)}", T("ei riipu massasta")]}]},
    ]},
    {"title": ["AALTO"], "branches": [
        {"label": [T("etenee väliaineen määräämällä"), T("nopeudella; suureet sitoo yhteen")], "boxes": [
            {"k": "law", "n": "aaltoliikkeen perusyhtälö", "f": r"v = f\lambda", "pic": p_aalto, "see": "fy9-magnetismi-valo",
             "c": [T("taajuuden määrää lähde"), r"\text{tilannekuva: }\lambda\text{ huipusta huippuun}"]}]},
        {"label": [T("kohtaa toisen aallon, ja"), T("matkaeron mukaan seuraa")], "boxes": [
            {"k": "concept", "n": "vahvistuminen", "f": [r"\Delta s = n\lambda", NOLLASTA], "pic": p_vahvistaa, "frame": IF,
             "c": [T("lähteillä sama taajuus ja alkuvaihe"), VIIVAT]},
            {"k": "concept", "n": "heikkeneminen", "f": [r"\Delta s = \left(n + \frac{1}{2}\right)\lambda", NOLLASTA], "pic": p_heikentaa, "frame": IF,
             "c": [T("lähteillä sama taajuus ja alkuvaihe"), T("yhtä suuret amplitudit: aallot kumoutuvat")]}]},
        {"label": [T("jää seisovaksi; kielen ja ilmapatsaan"), T("ominaistaajuudet riippuvat reunaehdoista:")], "boxes": [
            {"k": "concept", "n": "molemmista päistä kiinnitetty kieli", "f": r"f_n = n \cdot \frac{v}{2L}", "pic": p_kieli, "frame": SW,
             "c": [r"n = 1, 2, 3, \ldots\text{; perusmuoto: }L \approx \lambda/2", r"v\text{ = aallon nopeus kielessä; käyrä: siirtymä}"]},
            {"k": "concept", "n": "molemmista päistä avoin putki", "f": r"f_n = n \cdot \frac{v}{2L}", "pic": p_avoin, "frame": SW,
             "c": [r"n = 1, 2, 3, \ldots\text{; perusmuoto: }L \approx \lambda/2", r"v\text{ = äänen nopeus; käyrä: ilman siirtymä}"]},
            {"k": "concept", "n": "toisesta päästä suljettu putki", "f": r"f_n = n \cdot \frac{v}{4L}", "pic": p_suljettu, "frame": SW,
             "c": [r"n = 1, 3, 5, \ldots\text{; perusmuoto: }L \approx \lambda/4", r"v\text{ = äänen nopeus; käyrä: ilman siirtymä}"]}]},
    ]},
    {"title": ["ÄÄNI"], "branches": [
        {"label": [T("voimistuu ja heikkenee vuorotellen,"), T("kun kaksi lähes samaa taajuutta soi:")], "boxes": [
            {"k": "concept", "n": "huojunta", "f": r"f_\text{H} = |f_1 - f_2|", "pic": p_huojunta,
             "c": [r"1/f_\text{H}\text{: voimakkuuden huipusta seuraavaan}"]}]},
        {"label": [T("kuuluu Dopplerin ilmiössä"), T("eri taajuudella, kun")], "boxes": [
            {"k": "concept", "n": "lähde lähestyy", "f": r"f = f_0\,\frac{v}{v - v_\text{L}}", "pic": p_kohti,
             "c": [r"\text{havaitsija levossa ilman suhteen, }v_\text{L} < v", r"\text{rintamat tiheässä: }f > f_0"]},
            {"k": "concept", "n": "lähde loittonee", "f": r"f = f_0\,\frac{v}{v + v_\text{L}}", "pic": p_pois,
             "c": [T("havaitsija levossa ilman suhteen"), r"\text{rintamat harvassa: }f < f_0"]},
            {"k": "concept", "n": "havaitsija lähestyy", "f": [r"f = f_0\,\frac{v + v_\text{H}}{v}", r"f = f_0\,\frac{v - v_\text{H}}{v}"], "pic": p_havaitsija,
             "c": [T("lähde levossa ilman suhteen; liike suoraan kohti"), r"\text{kuva: ylempi kaava }(+)\text{; loitotessa alempi }(-)"]}]},
        {"label": [T("on sitä voimakkaampi,"), T("mitä suurempi on")], "boxes": [
            {"k": "concept", "n": "intensiteetti", "f": r"I = \frac{P}{A}", "pic": p_intensiteetti, "see": "fy9-moderni",
             "c": [r"P\text{ = pinnan }A\text{ läpi kulkeva teho}", r"A\text{ kohtisuorassa etenemissuuntaan}"]},
            {"k": "concept", "n": "äänen intensiteettitaso", "f": r"L = 10\lg\left(\frac{I}{I_0}\right)\,\text{dB}", "arrow": True, "pic": p_taso, "frame": TASO,
             "c": [r"I = I_0\text{: }L = 0\,\text{dB}\text{ (kuulokynnys)}", r"10\text{-kertainen }I\text{: }+10\,\text{dB}"]}]},
    ]},
]

POIKKEAMAT = {}          # every formula of the map is in the unit's text in the same form
