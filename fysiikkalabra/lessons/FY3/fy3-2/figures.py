"""Figures of this lesson (scripts/figlib.py); `python3 scripts/figures.py fy3-2` writes them into lesson.md."""
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, SAND_LIGHT, SAND, SAND_DARK, GRAIN, IRON, \
    ALUMINIUM, METAL_EDGE, WATER, WATER_LIGHT, GLASS, COPPER, fi
import herolib as H
import figlib, pathlib, sys

# found from scripts/'s place, so that a temporary project holding only this lesson's folder (test_inquiry.py) finds it too
sys.path.insert(0, str(pathlib.Path(figlib.__file__).resolve().parents[1] / "lessons/FY10"))
import people as P  # noqa: E402  (the detailed style of the people, B 1106)


def backpack(f, x, y):
    """A backpack seen from the side: body, flap, pocket and carrying loop; x, y its top left corner (80 by 80)."""
    f.rect(x, y, 80, 80, SAND, INK, 2.5, 14)
    f.rect(x + 12, y + 44, 56, 26, SAND_LIGHT, INK, 2, 6)
    f.path(f"M{x},{y + 30} Q{x + 40},{y + 52} {x + 80},{y + 30}", stroke=INK, w=2)
    f.path(f"M{x + 22},{y} Q{x + 40},{y - 26} {x + 58},{y}", stroke=INK, w=3)


def carry_lift():
    f = Fig("fy32-carry", 320, "Kaavakuva kahdesta tilanteesta. Vasemmalla reppua kannetaan vaakasuoraan: kannatteleva voima F "
            "osoittaa ylös, mutta liike on sivulle, joten voima ei tee työtä, W = 0. Oikealla reppu nostetaan ylös: voima F "
            "ja liike ovat samansuuntaiset, joten voima tekee työn W = F s.")
    f.tex(150, 30, r"\text{kanto sivulle}", "middle")
    f.tex(450, 30, r"\text{nosto ylös}", "middle")
    f.line(300, 20, 300, 300, RULE, 2, "6 6")
    # left: carrying, motion sideways, force up
    backpack(f, 110, 140)
    f.arrow(150, 127, 150, 75, HOT, 5, 22)                    # a force is red and starts on the body: the loop (teacher 2026-11-11)
    f.tex(166, 99, "F", "start", HOT)
    f.arrow(70, 240, 214, 240, MUTED, 3, 18)
    f.tex(142, 266, r"\text{liike}", "middle")
    f.tex(150, 306, r"W = 0", "middle")
    # right: lifting, motion upwards, force up
    backpack(f, 410, 140)
    f.arrow(450, 127, 450, 75, HOT, 5, 22)
    f.tex(434, 99, "F", "end", HOT)
    f.arrow(520, 232, 520, 86, MUTED, 3, 18)
    f.tex(534, 160, r"\text{liike}", "start")
    f.tex(450, 306, r"W = F\,s", "middle")
    return f.svg()


def joule():
    f = Fig("fy32-joule", 340, "Kaavakuva Joulen kokeesta. Putoava punnus vetää narua, joka kulkee väkipyörän yli ja pyörittää "
            "vesiastiassa olevaa siipipyörää. Punnuksen paino tekee työn pudotusmatkalla h, ja siipipyörä hämmentää vettä: työ "
            "kasvattaa veden sisäenergiaa.")
    f.defs_add('<linearGradient id="fy32-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/>'
               '<stop offset="1" stop-color="#2f74b5"/></linearGradient>')
    f.tex(250, 30, r"\text{työ} \to \text{sisäenergia}", "middle")
    # water vessel with a paddle wheel
    f.rect(62, 170, 196, 100, "url(#fy32-water)")
    f.line(62, 170, 258, 170, WATER, 2)
    f.path("M60,130 V272 H260 V130", stroke=INK, w=3)
    f.line(160, 84, 160, 246, IRON, 4)
    for y in (200, 236):
        f.rect(110, y, 100, 12, ALUMINIUM, INK, 2)
    f.circle(160, 84, 18, GLASS, INK, 3)
    f.circle(160, 84, 3, INK)
    # belt over to the weight
    f.circle(400, 84, 18, GLASS, INK, 3)
    f.circle(400, 84, 3, INK)
    f.line(160, 66, 400, 66, INK, 2)
    f.line(160, 102, 400, 102, INK, 2)
    f.line(418, 84, 418, 150, INK, 2)
    f.rect(388, 150, 60, 60, IRON, INK, 2.5, 3)
    f.tex(374, 180, r"\text{punnus}", "end")
    # the fall: ghost position and the distance h
    f.rect(388, 250, 60, 60, "none", MUTED, 2, 3, 'stroke-dasharray="6 5"')
    f.line(452, 150, 500, 150, MUTED, 1.5, "6 5")
    f.line(452, 250, 500, 250, MUTED, 1.5, "6 5")
    f.arrow(488, 200, 488, 150, INK, 2.5, 14)
    f.arrow(488, 200, 488, 250, INK, 2.5, 14)
    f.tex(500, 200, "h", "start")
    f.tex(160, 304, r"\text{vesi lämpenee}", "middle")
    return f.svg()


def work_graphs():
    """Two (s,F) graphs. The values F and s are drawn as dimension lines beside the axes (teacher 2026-11-11,
    illustration audit), so they read as the height and the width of the area, apart from the axes' names s and F at
    the arrow ends."""
    f = Fig("fy32-wgraphs", 346, "Kaavakuva kahdesta (s,F)-kuvaajasta. Vasemmalla voima on vakio, ja työ on suorakulmion "
            "pinta-ala F · s. Oikealla voima ensin kasvaa tasaisesti ja pysyy sitten vakiona; työ on kolmion pinta-ala A₁ "
            "plus suorakulmion pinta-ala A₂.")

    def dims(ax, xs, yf):
        """The value s as a dimension line under the s axis, the value F as one left of the F axis."""
        y = ax.y0 + 22
        f.line(ax.X(0), y, ax.X(xs), y, INK, 1.5)
        for x in (ax.X(0), ax.X(xs)): f.line(x, y - 7, x, y + 7, INK, 1.5)
        f.tex((ax.X(0) + ax.X(xs)) / 2, y + 24, "s", "middle")
        x = ax.x0 - 22
        f.line(x, ax.Y(0), x, ax.Y(yf), INK, 1.5)
        for yy in (ax.Y(0), ax.Y(yf)): f.line(x - 7, yy, x + 7, yy, INK, 1.5)
        f.tex(x - 12, (ax.Y(0) + ax.Y(yf)) / 2, "F", "end")
    # constant force
    a = Axes(f, (80, 240), (250, 80), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel="s", ylabel="F", grid=False,
             origin_label=False)
    a.area([(0, 0), (0, 6), (8, 6), (8, 0)], HEAT_LIGHT, 0.55)
    a.guide(8, 6)
    a.line([(0, 6), (8, 6)], HEAT, 4)
    dims(a, 8, 6)
    f.tex(a.X(4), a.Y(3), r"W = F\,s", "middle")
    f.tex(a.X(4), 322, r"\text{vakiovoima}", "middle")
    # force growing then constant
    b = Axes(f, (370, 240), (540, 80), x=(0, 10), y=(0, 10), xticks=[], yticks=[], xlabel="s", ylabel="F", grid=False,
             origin_label=False)
    b.area([(0, 0), (4, 6), (4, 0)], HEAT, 0.4)
    b.area([(4, 0), (4, 6), (9, 6), (9, 0)], HEAT_LIGHT, 0.55)
    b.guide(9, 6)
    b.line([(4, 6), (4, 0)], MUTED, 1.5, "6 5")
    b.line([(0, 0), (4, 6), (9, 6)], HEAT, 4)
    dims(b, 9, 6)
    f.tex(b.X(3), b.Y(1.6), "A_1", "middle")
    f.tex(b.X(6.5), b.Y(3), "A_2", "middle")
    f.tex(b.X(4.5), 322, r"\text{muuttuva voima}", "middle")
    return f.svg()


def spring_work():
    f = Fig("fy32-spring", 320, "(s,F)-kuvaaja mittakaavassa: voima kasvaa suoraviivaisesti nollasta 40 newtoniin matkalla "
            "0–0,20 metriä; kolmion pinta-ala on työ.")
    ax = Axes(f, (92, 270), (470, 56), x=(0, 0.25), y=(0, 50), xticks=[0.05, 0.10, 0.15, 0.20], yticks=[10, 20, 30, 40],
              xlabel=r"s\ (\text{m})", ylabel=r"F\ (\text{N})", xfmt=lambda v: fi(v, 2))
    ax.area([(0, 0), (0.2, 40), (0.2, 0)], HEAT_LIGHT, 0.6)
    ax.guide(0.2, 40)
    ax.line([(0, 0), (0.2, 40)], HEAT, 3)
    ax.point(0.2, 40, HEAT)
    f.tex(ax.X(0.14), ax.Y(7), r"W = \text{pinta-ala}", "middle")
    return f.svg()


def lift_work():
    f = Fig("fy32-lift", 330, "Kaavakuva nostotyöstä, ei mittakaavassa. Laatikko nostetaan tasaisella nopeudella maasta "
            "korkeudelle h. Nostovoima F osoittaa ylös ja laatikon paino G alas, ja nuolet ovat yhtä pitkät, F = G. "
            "Nostotyö on W = F h = G h.")
    f.defs_add('<pattern id="fy32-ground" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
               f'<line x1="0" y1="0" x2="0" y2="12" stroke="{MUTED}" stroke-width="1.5"/></pattern>')
    f.rect(30, 292, 300, 12, "url(#fy32-ground)")
    f.line(30, 292, 330, 292, INK, 3)

    def crate(y, dashed=False):
        if dashed:
            f.rect(140, y, 80, 60, "none", MUTED, 2, 3, 'stroke-dasharray="6 5"')
            return
        f.rect(140, y, 80, 60, SAND, INK, 2.5, 3)
        f.rect(150, y + 10, 60, 40, SAND_LIGHT, INK, 1.5)
        f.line(150, y + 10, 210, y + 50, GRAIN, 1.5)
        f.line(210, y + 10, 150, y + 50, GRAIN, 1.5)
    crate(232, True)
    crate(92)
    # forces of equal length on the raised crate
    f.arrow(180, 92, 180, 34, HOT, 5, 22)                      # forces red (teacher 2026-11-11)
    f.tex(196, 54, "F", "start", HOT)
    f.arrow(180, 152, 180, 210, HOT, 5, 22)
    f.tex(196, 190, "G", "start", HOT)
    # the motion, and the height h between the crate's bottoms
    f.arrow(90, 262, 90, 126, MUTED, 3, 18)
    f.tex(78, 196, r"\text{liike}", "end")
    f.line(224, 152, 290, 152, MUTED, 1.5, "6 5")
    f.line(224, 292, 290, 292, MUTED, 1.5, "6 5")
    f.arrow(276, 222, 276, 152, INK, 2.5, 14)
    f.arrow(276, 222, 276, 292, INK, 2.5, 14)
    f.tex(290, 222, "h", "start")
    # the relations
    f.tex(372, 80, r"F = G", "start")
    f.tex(372, 150, r"W = F\,h", "start")
    f.tex(372, 200, r"W = G\,h", "start")
    f.tex(372, 250, r"W = m\,g\,h", "start")
    return f.svg()


def hero():
    """The chapter's opening illustration: a student carrying a heavy backpack along a level school corridor."""
    f = H.hero("fy32-hero", "Kuvitus: opiskelija kävelee koulun tasaista käytävää pitkin painava reppu selässään. Lattia on "
               "vaakasuora, ja katkoviivanuoli lattian suuntaisesti näyttää kulkusuunnan. Taustalla on kaappirivi ja ikkunoita.")
    f.rect(0, 0, 1200, 600, H.PAPER)
    for x in range(40, 1200, 300):
        f.rect(x, 60, 180, 150, H.grad(f, f"fy32h-win{x}", H.ICE, H.GLASS), H.INK, 3, 4)
        f.line(x + 90, 60, x + 90, 210, H.INK, 3)
    for x in range(0, 1200, 80):
        f.rect(x + 4, 250, 72, 230, H.COLD_LIGHT, H.INK, 2.5, 3)
        f.rect(x + 58, 350, 8, 30, H.METAL_EDGE, rx=3)
        for y in (266, 276, 286): f.line(x + 20, y, x + 60, y, H.METAL_EDGE, 2)
    f.rect(0, 480, 1200, 120, H.RULE)
    f.line(0, 480, 1200, 480, H.INK, 3)
    for x in range(0, 1200, 150): f.line(x, 480, x - 60, 600, H.RULE_LIGHT, 2)
    # side view of the walker: back leg, backpack, body, front leg, arm, head
    x, yf = 560, 540
    f.path(f"M{x},{yf - 160} L{x - 50},{yf - 6}", stroke=H.INK, w=30, extra='stroke-linecap="round"')
    f.path(f"M{x - 70},{yf} h44", stroke=H.IRON, w=16, extra='stroke-linecap="round"')
    f.rect(x - 112, yf - 330, 84, 130, H.SAND, H.INK, 3, 22)
    f.rect(x - 102, yf - 260, 64, 46, H.SAND_DARK, H.INK, 2, 10)
    f.path(f"M{x - 34},{yf - 320} Q{x + 40},{yf - 350} {x + 30},{yf - 260} L{x + 24},{yf - 150} H{x - 36} Z", H.COLD, H.INK, 3)
    f.path(f"M{x - 36},{yf - 316} Q{x - 10},{yf - 280} {x - 30},{yf - 210}", stroke=H.INK, w=6)
    f.path(f"M{x},{yf - 160} L{x + 50},{yf - 6}", stroke=H.INK, w=30, extra='stroke-linecap="round"')
    f.path(f"M{x + 34},{yf} h44", stroke=H.IRON, w=16, extra='stroke-linecap="round"')
    f.path(f"M{x + 8},{yf - 300} L{x + 44},{yf - 210}", stroke=H.COLD, w=24, extra='stroke-linecap="round"')
    f.circle(x + 46, yf - 202, 12, H.SAND_LIGHT)
    f.rect(x - 4, yf - 360, 20, 30, H.SAND_LIGHT)
    f.circle(x + 6, yf - 386, 34, H.SAND_LIGHT)
    f.path(f"M{x - 28},{yf - 380} Q{x - 30},{yf - 424} {x + 8},{yf - 422} Q{x + 40},{yf - 420} {x + 40},{yf - 396} Q{x + 6},{yf - 404} {x - 28},{yf - 380} Z", H.INK)
    # direction of travel: level, along the floor
    f.path("M720,560 H1000", stroke=H.INK, w=4, extra='stroke-dasharray="14 10"')
    f.path("M1030,560 L1000,546 L1000,574 Z", H.INK)
    return f.svg()


def pull_steps():
    """A pulling force that drops in one step, for a task (scripts/figcat.py variant): the student reads the two force
    levels and the two distances off the grid; the description lists the data, not the work."""
    f = Fig("fy32-pull-steps", 330, "(s,F)-kuvaaja mittakaavassa: liikkeen suuntainen vetovoima on 25 N matkalla 0–6 m ja "
            "putoaa sitten äkillisesti 10 N:iin, jossa se pysyy matkaan 10 m asti. Ruudukon väli on 1 m ja 5 N.")
    ax = Axes(f, (92, 290), (500, 56), x=(0, 11), y=(0, 30), xticks=list(range(1, 11)), yticks=[5, 10, 15, 20, 25],
              xlabel=r"s\ (\text{m})", ylabel=r"F\ (\text{N})",
              xfmt=lambda v: fi(v) if v % 2 == 0 else "", yfmt=lambda v: fi(v))
    ax.line([(0, 25), (6, 25)], HEAT, 3.5)
    ax.line([(6, 10), (10, 10)], HEAT, 3.5)
    ax.line([(6, 25), (6, 10)], HEAT, 3.5, "6 5")
    ax.point(0, 25, HEAT)
    ax.point(10, 10, HEAT)
    return f.svg()



def weightlifter(f, x, floor, h, bar_y):
    """A person (people.py) holding a bar still overhead: the wide grip's fists are closed round the bar, which is drawn
    between the arms and the fingers. Returns the x of the two hands."""
    s = h / 500.0
    by = (bar_y - floor) / s                                   # the bar in the person's own frame
    lk = P.look("light", "brown", "short", "blue", "dark", collar=False)
    arms = [((-52, -370), (-94, -446), (-92, by + 20), -90), ((52, -370), (94, -446), (92, by + 20), -90)]
    f.add(P.front(x, floor, h, lk, arms=arms, outline=2.4))
    f.line(x - 100, bar_y, x + 100, bar_y, INK, 6, cap="round")
    for px in (x - 88, x + 74):
        f.rect(px, bar_y - 30, 14, 60, IRON, INK, 2, 3)
    skin, sw = P.SKIN[lk["skin"]], 2.2 / s
    g = ""
    for sgn in (-1, 1):
        # the fist: back of the hand below the bar, four fingers curled over it, the thumb across them from the inside
        g += P._p(f"M{sgn * 92 - 19},{by - 12} Q{sgn * 92 - 21},{by + 18} {sgn * 92 - 10},{by + 24} H{sgn * 92 + 10} "
                  f"Q{sgn * 92 + 21},{by + 18} {sgn * 92 + 19},{by - 12} Z", skin[0], sw)
        for k in range(4):
            g += f'<rect x="{sgn * 92 - 20 + 10 * k}" y="{by - 20}" width="10" height="24" rx="5" fill="{skin[0]}" stroke="{P.OUT}" stroke-width="{sw:.1f}"/>'
        g += P._p(f"M{sgn * 92 - sgn * 19},{by + 14} Q{sgn * 92 - sgn * 22},{by - 2} {sgn * 92 - sgn * 8},{by + 2} "
                  f"Q{sgn * 92 + sgn * 6},{by + 10} {sgn * 92 - sgn * 4},{by + 16} Z", skin[0], sw)
    f.add(P._place(x, floor, h, g))
    return x - 92 * s, x + 92 * s


def work_cases():
    """Task figure (fy3-2-L1-10, no lesson.md block): four situations A–D. The named force is red (it touches the body it
    acts on, B 820), the motion arrow muted. A: the barbell is held still, B: a satellite on a circular orbit, C: a sled
    sliding to the right on ice, friction against it, D: a lift car going up, the cable force."""
    f = Fig("fy32-work-cases", 640, "Neljä piirrosta. A: painonnostaja pitää tankoa paikallaan pään yläpuolella; käsien "
            "kannatteleva voima F osoittaa ylöspäin tankoa vasten. B: satelliitti kiertää Maata ympyräradalla; Maan painovoima "
            "F osoittaa satelliitista kohti Maata ja liike radan suuntaan. C: kelkka liukuu jäällä oikealle; jään kelkkaan "
            "kohdistama kitkavoima F osoittaa vasemmalle. D: hissikori nousee ylöspäin; vaijerin voima F osoittaa koriin "
            "kiinnitetystä vaijerista ylöspäin.")
    f.line(300, 12, 300, 628, RULE, 2, "6 6")
    f.line(12, 320, 588, 320, RULE, 2, "6 6")
    for x, y, t in ((14, 30, "A"), (314, 30, "B"), (14, 352, "C"), (314, 352, "D")):
        f.tex(x, y, r"\textbf{" + t + "}", "start", size=32)
    # A: the bar held still above the head
    bar = 44                                                 # the plates stay clear of the letter A
    weightlifter(f, 150, 276, 214, bar)
    for x in (95, 205):                                     # beside each hand, where it pushes the bar up
        f.arrow(x, bar + 74, x, bar + 3, HOT, 5, 20)
    f.tex(83, bar + 52, "F", "end", HOT)
    f.tex(217, bar + 52, "F", "start", HOT)
    f.tex(150, 300, r"\text{paikallaan}", "middle", size=26)
    # B: the satellite at the top of its orbit
    H.earth(f, "fy32wc", 450, 202, 44)
    f.circle(450, 202, 110, "none", MUTED, 2)
    f.add(f'<circle cx="450" cy="202" r="110" fill="none" stroke="{WHITE}" stroke-width="3" stroke-dasharray="9 8"/>')
    sy = 92
    f.rect(440, sy - 10, 20, 20, ALUMINIUM, INK, 2, 3)
    for x in (412, 464):
        f.rect(x, sy - 7, 24, 14, COLD if False else WATER, INK, 2)
    f.arrow(450, sy + 10, 450, sy + 60, HOT, 5, 20)
    f.tex(464, sy + 42, "F", "start", HOT)
    f.arrow(496, sy - 22, 568, sy - 22, MUTED, 3, 16)
    f.tex(532, sy - 44, r"\text{liike}", "middle", size=26)
    # C: the sled on ice; friction comes from outside, its tip touches the front of the runner
    ice = 520
    f.rect(20, ice, 260, 34, WATER_LIGHT)
    f.line(20, ice, 280, ice, WATER, 3)
    f.path(f"M50,{ice - 3} H170 Q194,{ice - 4} 192,{ice - 30}", stroke=INK, w=5, extra='stroke-linecap="round"')
    for x in (70, 150):
        f.line(x, ice - 5, x, ice - 38, INK, 4)
    f.rect(46, ice - 52, 130, 16, SAND, INK, 2.5, 4)
    f.arrow(274, ice - 3, 193, ice - 3, HOT, 5, 20)
    f.tex(240, ice - 30, "F", "middle", HOT)
    f.arrow(60, ice - 96, 180, ice - 96, MUTED, 3, 18)
    f.tex(120, ice - 122, r"\text{liike}", "middle", size=26)
    f.tex(150, ice + 60, r"\text{jää}", "middle", size=26)
    # D: the lift car; the cable force starts at the car's roof and runs along the cable
    f.line(401, 360, 401, 626, MUTED, 3)
    f.line(509, 360, 509, 626, MUTED, 3)
    f.line(455, 356, 455, 500, INK, 2)
    f.rect(405, 500, 100, 100, ALUMINIUM, INK, 3, 4)
    f.line(455, 506, 455, 594, INK, 2)
    f.rect(450, 494, 10, 8, IRON, INK, 2)
    f.arrow(455, 494, 455, 408, HOT, 5, 20)
    f.tex(470, 440, "F", "start", HOT)
    f.arrow(552, 590, 552, 496, MUTED, 3, 18)
    f.tex(552, 476, r"\text{liike}", "middle", size=26)
    return f.svg()


FIGURES = {"hero": hero, "carry-lift": carry_lift, "joule": joule, "work-graphs": work_graphs, "spring-work": spring_work,
           "lift-work": lift_work, "pull-steps": pull_steps, "work-cases": work_cases}
# What each figure would give away if put into a task (scripts/figcat.py; the catalog's "reuse"): safe | reveals: … | decorative
REUSE = {
    "carry-lift": "reveals: carrying horizontally does no work",
    "joule": "safe: Joule's setup, no values",
    "work-graphs": "reveals: the work is the area under the graph",
    "spring-work": "reveals: the triangle area under F = 0–40 N over 0,20 m",
    "lift-work": "reveals: W = Gh at constant speed",
    "pull-steps": "safe: a force of 25 N over 6 m then 10 N to 10 m, no work values; the description lists the levels",
    "work-cases": "safe: four situations with the named force and the motion, no verdict",
}
