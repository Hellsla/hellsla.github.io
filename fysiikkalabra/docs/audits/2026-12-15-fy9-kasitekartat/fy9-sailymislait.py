"""Concept map of the unit fy9-sailymislait, Mekaaninen energia ja liikemäärä (work queue 95.0; rewritten after the
teacher's corrections of 2026-12-15, lists 8 and 08.01-08.10). `python3 render.py fy9-sailymislait` draws and checks it."""
from kasitekartta import *
from yhteiset_mekaniikka import *

ARIA = ("Käsitekartta: mekaaninen energia, työ, mekaniikan energiaperiaate ja mekaanisen energian säilyminen; liikemäärä, "
        "voiman impulssi, impulssi-liikemääräperiaate ja liikemäärän säilyminen; kimmoisan ja täysin kimmottoman törmäyksen vertailu.")
BLUE, YELLOW = COLD_LIGHT, "#ffe066"      # the two carts of the collision series (08.08-08.10); the blue one is also the cart of 08.01
U = 9                                     # the length of the velocity u in the collision series: 3u is drawn 27 long


def vaunu(f, x, yf, fill=BLUE, w=24, h=13, m=True, ghost=False):
    """The cart of every picture of this map: a body on two wheels that touch the track yf (08.01). Returns the middle of its body."""
    r = 3; yw = yf - 1.8 - r; cx, cy = x + w / 2, yw - h / 2
    if ghost:
        ghost_rect(f, x, yw - h, w, h)
        for wx in (x + 5.5, x + w - 5.5): f.circle(wx, yw, r, "none", FAINT, 1.2)
        return cx, cy
    f.rect(x, yw - h, w, h, fill, GRAIN, 1.6, 2)
    for wx in (x + 5.5, x + w - 5.5): f.circle(wx, yw, r, WHITE, INK, 1.6)
    if m: t(f, cx, cy - 2, "m", INK, "middle", 12)
    return cx, cy


def p_liike(f):                      # 08.01: the cart rolls: its mass and its velocity
    floor(f, 48); cx, cy = vaunu(f, 30, 48, BLUE, 32, 17)
    vel(f, cx - 13, 15, cx + 13, 15); t(f, cx + 21, 14, r"\overline{v}", VELOCITY)


def p_korkeus(f):                    # 08.02: the same crate lifted from the floor onto a ledge: h between the heights of its centre
    floor(f, 52); f.rect(52, 30, 26, 22, GREY, INK, 1.6)
    ghost_rect(f, 10, 36.2, 20, 14); crate(f, 55, 28.4, 20, 14); t(f, 84, 21, "m", INK)
    y0, y1 = 43.2, 21.4                                                        # the two heights of the centre
    helper(f, 20, y0, 42, y0); helper(f, 42, y1, 65, y1); f.circle(20, y0, 1.3, INK); f.circle(65, y1, 1.3, INK)
    dim_v(f, 42, y1, y0, "h", -1)


def p_tyo(f):                        # 08.03: a slanting pull moves the crate the distance s: only the component along s does work
    yf, a, F = 46, math.radians(35), 26
    floor(f, yf, x0=4, x1=96); crate(f, 8, on_floor(yf), 20, 18); ghost_rect(f, 64, yf - 19.8, 20, 18)
    x0, y0 = 28, 31; fx, fy = F * math.cos(a), F * math.sin(a)
    helper(f, x0 + fx, y0 - fy, x0 + fx, y0); comp(f, x0, y0, x0 + fx, y0); force(f, x0, y0, x0 + fx, y0 - fy)
    t(f, x0 + fx + 8, y0 - fy, r"\overline{F}", FORCE); t(f, x0 + fx + 7.5, y0 + 1, r"\overline{F}_{\parallel}", FORCE, "middle", 12)
    for x in (28, 84): helper(f, x, yf + 1.5, x, 53)                           # the same face of the crate at the start and at the end
    f.line(28, 53, 84, 53, INK, 1.2)
    for x in (28, 84): f.line(x, 50, x, 56, INK, 1.2)
    t(f, 91, 50.5, "s")


def p_periaate_e(f):                 # 08.04: a crate slides down a rough slope: the friction force does negative work
    S = Slope(8, 86, 54, 18); s0 = 36; fmu = 21
    S.draw(f, rough=True, gap=(s0 - fmu - 1.5, s0)); S.crate(f, s0, 22, 15)
    force(f, *S.at(s0), *S.at(s0 - fmu))                                       # on the contact surface, up the slope
    vel(f, *S.at(s0 - 12, 24), *S.at(s0 + 12, 24))                             # over the middle of the crate, down the slope
    x, y = S.at(s0 - fmu - 1, 11); t(f, x, y, r"\overline{F}_{\mu}", FORCE); x, y = S.at(s0 + 20, 23); t(f, x, y, r"\overline{v}", VELOCITY)


def p_sailyy_e(f):                   # 08.05: a ball in a smooth bowl: it rises on the other side to the height it started from
    cx, cy, R, r = 46, 12, 38, 5; k = R - r - 1.8; th = math.radians(72)
    x0 = cx - math.sqrt(R * R - 4); f.path(f"M{n(x0)},{cy - 2} A{R},{R} 0 0 0 {n(2 * cx - x0)},{cy - 2}", "none", INK, 1.9, 'stroke-linecap="round"')
    xs, ys = cx - k * math.sin(th), cy + k * math.cos(th); xe = 2 * cx - xs                     # the start, and the end at exactly the same height
    helper(f, xs, ys, xe, ys); ghost_ball(f, xs, ys, r, GRAIN); ghost_ball(f, xe, ys, r, FAINT)
    ball(f, cx, cy + k, r); vel(f, cx - 12, cy + k - 12, cx + 12, cy + k - 12); t(f, cx + 19, cy + k - 13, r"\overline{v}", VELOCITY)


def p_impulssi(f):                   # 08.06: a force that changes: the impulse is the area, and the mean force gives the same area
    x0, y0, t0, dt, Fm = 12, 40, 32, 42, 30
    F = lambda x: Fm * math.sin(math.pi * (x - t0) / dt) ** 2                 # its area is exactly Fm dt / 2: the mean force is Fm / 2
    pts = [(t0 + i * dt / 60, y0 - F(t0 + i * dt / 60)) for i in range(61)]
    curve(f, pts, FORCE, 1.6, fill=FORCE_LIGHT)
    f.line(x0, y0 - Fm / 2, t0, y0 - Fm / 2, INK, 1, "2 2.2")
    f.rect(t0, y0 - Fm / 2, dt, Fm / 2, "none", INK, 1.2, 0, 'stroke-dasharray="3 2"')        # the rectangle of the same area
    axes(f, "t", "F", x0, y0, 88, 4); t(f, 14.5, y0 - Fm / 2 + 7, r"F_\text{ka}", INK, "start", 12); t(f, t0 + dt / 2, y0 - 7, "I")
    m = t0 + dt / 2
    for a, b in ((t0, m - 9), (m + 9, t0 + dt)): f.line(a, 49.5, b, 49.5, INK, 1.2)
    for x in (t0, t0 + dt): f.line(x, 46.5, x, 52.5, INK, 1.2)
    t(f, m, 49.5, r"\Delta t", INK, "middle", 12)


def p_periaate_p(f):                 # 08.07: a ball comes to a wall and leaves it at the same speed: two stages on one line
    f.rect(80, 8, 7, 44, ALUMINIUM, INK, 1.6, 1); L = 18
    ghost_ball(f, 26, 34, 6, MUTED); vel(f, 26 - L / 2, 22, 26 + L / 2, 22); t(f, 26, 12, r"\overline{v}", VELOCITY)             # coming in
    ball(f, 64, 34, 6); vel(f, 64 + L / 2, 22, 64 - L / 2, 22); t(f, 64, 12, r"\overline{v}'", VELOCITY)                      # going out
    vel(f, 63, 50, 63 - 2 * L, 50, INK); t(f, 23, 49.5, r"\Delta\overline{p}", INK, "end")                                      # m(v' - v): to the left, 2mv long


def plus(f, x=44, y=53):             # the positive direction of the collision series: to the right
    vel(f, x, y, x + 18, y, INK, 1.1); t(f, x + 25, y - 0.5, "+", INK, "middle", 12)


def p_ennen(f):                      # 08.08: before: the blue cart 3u to the right, the yellow one u to the left (arrows 3 : 1)
    floor(f, 44, x0=6, x1=106); b, _ = vaunu(f, 15, 44, BLUE); y, _ = vaunu(f, 71, 44, YELLOW)
    vel(f, b - 1.5 * U, 19, b + 1.5 * U, 19); t(f, b, 9.5, r"v_1 = 3u", VELOCITY)
    vel(f, y + U / 2, 19, y - U / 2, 19); t(f, y + 2, 9.5, r"v_2 = -u", VELOCITY); plus(f)


def p_kimmoisa(f):                   # 08.09: after an elastic collision: equal masses exchange velocities, a gap between the carts
    floor(f, 44, x0=6, x1=106); b, _ = vaunu(f, 24, 44, BLUE); y, _ = vaunu(f, 66, 44, YELLOW)
    vel(f, b + U / 2, 19, b - U / 2, 19); t(f, b - 6, 9.5, r"v_1' = -u", VELOCITY)
    vel(f, y - 1.5 * U, 19, y + 1.5 * U, 19); t(f, y + 4, 9.5, r"v_2' = 3u", VELOCITY); plus(f)


def p_kimmoton(f):                   # 08.10: after a perfectly inelastic collision: the carts coupled, the common velocity u to the right
    floor(f, 44, x0=6, x1=106); b, cy = vaunu(f, 31, 44, BLUE); y, _ = vaunu(f, 57, 44, YELLOW)
    f.line(55, cy + 2, 57, cy + 2, INK, 2.2)                                   # the coupling
    m = (b + y) / 2; vel(f, m - U / 2, 19, m + U / 2, 19); t(f, m, 9.5, r"v' = u", VELOCITY); plus(f)


def p_maki(f):                       # a hill and then a collision: energy gives the speed at the foot, momentum the speed after
    S = Slope(6, 50, 50, math.degrees(math.atan(32 / 44))); S.draw(f); floor(f, 50, x0=6, x1=114)
    gx, gy = S.at(15, 0); f.add(f'<g transform="translate({n(gx)},{n(gy)}) rotate({n(S.deg)})">'); vaunu(f, -12, 0.1, ghost=True); f.add("</g>")
    hx, hy = S.at(15, 11.3)                                                    # the middle of the cart's body at the start
    b, cy = vaunu(f, 62, 50, BLUE); vaunu(f, 90, 50, YELLOW)
    vel(f, b - 12, 25, b + 12, 25); t(f, b + 19, 24, r"\overline{v}", VELOCITY)
    f.circle(hx, hy, 1.2, MUTED); helper(f, hx, hy, 44, hy); helper(f, 44, cy, 62, cy); dim_v(f, 44, hy, cy, "h")


MAINS = [
    {"title": ["MEKAANINEN", "ENERGIA"], "branches": [
        {"label": [T("koostuu kahdesta osasta,"), T("joista toinen on")], "boxes": [
            {"k": "concept", "n": "liike-energia", "f": r"E_\text{k} = \frac{1}{2}mv^2", "pic": p_liike},
            {"k": "concept", "n": "potentiaalienergia", "f": r"E_\text{p} = mgh", "c": [r"h\text{: korkeus valitusta nollatasosta}"], "pic": p_korkeus}]},
        {"label": [T("muuttuu sen verran kuin on"), T("muiden voimien kuin painon")], "boxes": [
            {"k": "concept", "n": "työ", "f": r"W = F_\parallel\,s", "c": [r"F_\parallel\text{: komponentti siirtymän suuntaan}"], "pic": p_tyo, "frame": (100, 60)}]},
        {"label": [T("lasketaan alussa ja lopussa;"), T("tilat yhdistää")], "boxes": [
            {"k": "law", "n": "mekaniikan energiaperiaate", "f": r"E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}",
             "c": [r"W\text{: muiden voimien kuin painon työ;}", T("kitkan työ on negatiivinen")], "pic": p_periaate_e}]},
        {"label": [T("säilyy, kun vain paino tekee"), T("työtä, kuten sanoo")], "boxes": [
            {"k": "law", "n": "mekaanisen energian säilymislaki", "f": r"E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}",
             "c": [r"\text{ehto: }W = 0\text{, ei kitkaa eikä ilmanvastusta}"], "see": "fy9-energia", "pic": p_sailyy_e}]},
    ]},
    {"title": ["LIIKEMÄÄRÄ"], "f": r"\overline{p} = m\overline{v}", "branches": [
        {"label": [T("muuttuu yhdellä kappaleella"), T("määrän, jonka kertoo")], "boxes": [
            {"k": "concept", "n": "voiman impulssi", "f": r"\overline{I} = \overline{F}\Delta t",
             "c": [r"(t, F)\text{-kuvaajan pinta-ala; muuttuvalle}", r"\text{voimalle }F\text{ on keskivoima }F_\text{ka}"], "see": "fy9-mittaaminen", "pic": p_impulssi},
            {"k": "law", "n": "impulssi-liikemääräperiaate", "f": r"\overline{I} = \Delta\overline{p}", "arrow": True,
             "c": [r"\text{sama vauhti takaisin: }\Delta p = -2mv"], "pic": p_periaate_p}]},
        {"label": [T("säilyy systeemin kappaleiden"), T("summana, kuten sanoo")], "boxes": [
            {"k": "law", "n": "liikemäärän säilymislaki", "f": r"m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'",
             "c": [T("törmäyksessä: ulkoisten voimien"), T("impulssi on merkityksettömän pieni")], "pic": p_ennen, "frame": (112, 60)}]},
    ]},
    {"title": ["TÖRMÄYS"], "branches": [
        {"label": [T("säilyttää liikemäärän lisäksi"), T("liike-energian, jos se on")], "boxes": [
            {"k": "concept", "n": "kimmoisa törmäys", "f": r"\Delta E_\text{k} = 0",
             "c": [r"\text{liikemäärä }2mu\text{ säilyy}", r"\text{liike-energia }5mu^2\text{ säilyy}"], "pic": p_kimmoisa, "frame": (112, 60)}]},
        {"label": [T("muuttaa liike-energiaa eniten"), T("sisäenergiaksi, jos se on")], "boxes": [
            {"k": "concept", "n": "täysin kimmoton törmäys", "f": r"v_1' = v_2' = v'",
             "c": [r"\text{liikemäärä }2mu\text{ säilyy}", r"\text{liike-energia }5mu^2 \rightarrow mu^2"], "pic": p_kimmoton, "frame": (112, 60)}]},
        {"label": [T("lasketaan liikemäärällä, mäki"), T("energialla, kun tehtävässä on")], "boxes": [
            {"k": "concept", "n": "mäki ja törmäys peräkkäin",
             "c": [T("mäessä mekaaninen energia säilyy,"), T("törmäyksessä vain liikemäärä")], "pic": p_maki, "frame": (120, 58)}]},
    ]},
]
