"""Figures of this lesson (scripts/figlib.py); `python3 scripts/figures.py fy3-2` writes them into lesson.md."""
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE, RULE_LIGHT, HEAT, HEAT_LIGHT, HOT, SAND_LIGHT, SAND, SAND_DARK, GRAIN, IRON, \
    ALUMINIUM, METAL_EDGE, WATER, WATER_LIGHT, GLASS, COPPER, fi
import herolib as H
import math, types


def _people():
    """The front-view person of lessons/FY10/people.py (B 1106), copied here: temporary test projects copy one
    lesson's figures.py alone (test_courses.py, test_inquiry.py)."""
    OUT = "#1f2a37"
    SKIN = {"light": ("#f8cfa8", "#e9b48a"), "tan": ("#d9a06f", "#c4875a"), "brown": ("#a86a44", "#8f5533")}
    HAIR = {"black": "#24272d", "brown": "#5a3a24", "auburn": "#8a4526", "blond": "#d3a84f", "grey": "#9aa0a8"}
    SHIRT = {"blue": ("#2a6cb3", "#215a97"), "green": ("#2f8f4e", "#267741"), "orange": ("#e8762c", "#c96220"),
             "red": ("#c2413b", "#a3332e"), "violet": ("#7252c4", "#5e41a8"), "grey": ("#6d7681", "#59616b"),
             "teal": ("#178a8a", "#127272"), "navy": ("#33506f", "#283f59"), "sand": ("#c99a5b", "#ad8148")}
    TROUSERS = {"dark": ("#2c3441", "#222933"), "jeans": ("#3f5f87", "#335075"), "khaki": ("#9c8361", "#86704f")}
    SHOE, SOLE = "#7d858e", "#f4f4f2"
    def look(skin="light", hair="black", style="short", shirt="blue", trousers="dark", collar=True):
        return dict(skin=skin, hair=hair, style=style, shirt=shirt, trousers=trousers, collar=collar)
    def _n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
    def _p(d, fill, sw, stroke=OUT, extra=""):
        s = f' stroke="{stroke}" stroke-width="{_n(sw)}" stroke-linejoin="round" stroke-linecap="round"' if stroke else ""
        return f'<path d="{d}" fill="{fill}"{s}{" " + extra if extra else ""}/>'
    def _line(d, sw, stroke=OUT, extra=""):
        return _p(d, "none", sw, stroke, extra)
    def _limb(pts, widths, fill, sw):
        """A tapered limb along the joints: the outline of circles of the given widths, rounded ends, one clean contour."""
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L; r = widths[i] / 2
            left.append((x + nx * r, y + ny * r)); right.append((x - nx * r, y - ny * r))
        f = lambda q: f"{_n(q[0])},{_n(q[1])}"
        r0, r1 = widths[0] / 2, widths[-1] / 2
        d = "M" + f(left[0]) + "".join(" L" + f(q) for q in left[1:])
        d += f" A{_n(r1)},{_n(r1)} 0 0 0 {f(right[-1])}" + "".join(" L" + f(q) for q in right[::-1][1:])
        d += f" A{_n(r0)},{_n(r0)} 0 0 0 {f(left[0])} Z"
        return _p(d, fill, sw)
    def _hand(x, y, angle, skin, sw, open_=False):
        """A hand at the end of an arm, pointing along angle (degrees, 0 = right, 90 = down), with a thumb and finger lines."""
        d = "M-4,-10 Q10,-13 20,-7 Q27,-2 24,4 Q22,9 12,10 L-4,10 Z"
        g = _p(d, skin[0], sw) + _p("M2,-9 Q8,-20 15,-16 Q18,-12 10,-6", skin[0], sw)
        g += _line("M13,0 Q18,0 23,-1 M12,5 Q17,6 22,4", sw * 0.55)
        return f'<g transform="translate({_n(x)},{_n(y)}) rotate({_n(angle)})">{g}</g>'
    def _shoe_front(x, y, sw, turn=1):
        g = _p("M-17,-22 Q-26,-14 -24,-2 Q-22,2 -12,2 L18,2 Q27,0 25,-8 Q22,-18 14,-23 Z", SHOE, sw)
        g += _p("M-24,-3 Q0,0 26,-5 Q28,5 18,6 L-16,6 Q-25,5 -24,-3 Z", SOLE, sw)
        g += _line("M-6,-19 L6,-19 M-5,-13 L7,-13", sw * 0.6, SOLE)
        return f'<g transform="translate({_n(x)},{_n(y)}) scale({turn},1)">{g}</g>'
    def head_front(lk, sw, mouth="smile", turn=0):
        """A head seen from the front (turn > 0 towards the viewer's right), centred at (0, 0)."""
        skin, hair = SKIN[lk["skin"]], HAIR[lk["hair"]]
        t = turn
        g = ""
        if lk["style"] == "bob":
            g += _p("M0,-52 Q-48,-50 -46,0 Q-46,30 -54,44 Q-30,54 -18,38 L18,38 Q30,54 54,44 Q46,30 46,0 Q48,-50 0,-52 Z", hair, sw)
        if lk["style"] == "pony":
            g += _p("M24,-34 Q60,-30 56,8 Q54,34 40,46 Q44,18 32,0 Z", hair, sw)
        for s in (-1, 1):
            g += f'<ellipse cx="{_n(s * 37 - t * 0.5)}" cy="4" rx="8" ry="11" fill="{skin[0]}" stroke="{OUT}" stroke-width="{_n(sw)}"/>'
        g += _p("M-36,-6 C-36,-52 36,-52 36,-6 C36,22 20,46 0,46 C-20,46 -36,22 -36,-6 Z", skin[0], sw)
        for s in (-1, 1):
            x = s * 14 + t
            g += f'<ellipse cx="{_n(x)}" cy="1" rx="3.6" ry="4.8" fill="{OUT}"/>'
            g += _line(f"M{_n(x - 8)},-11 Q{_n(x)},-16 {_n(x + 8)},-11", sw * 1.15, hair if lk["hair"] != "blond" else "#8a6a2c")
            g += f'<ellipse cx="{_n(s * 22 + t)}" cy="15" rx="7" ry="4" fill="#e8806a" fill-opacity="0.3"/>'
        g += _line(f"M{_n(t * 1.4)},3 Q{_n(t * 1.4 + 5)},15 {_n(t * 1.4 - 1)},16", sw * 0.8)
        g += _line({"smile": f"M{_n(t - 10)},27 Q{_n(t)},35 {_n(t + 10)},27", "flat": f"M{_n(t - 8)},29 L{_n(t + 8)},29",
                    "open": f"M{_n(t - 9)},26 Q{_n(t)},42 {_n(t + 9)},26 Z"}[mouth], sw)
        hairs = {
            "short": "M-37,0 Q-46,-30 -30,-44 Q-12,-62 16,-54 Q24,-60 30,-58 Q28,-52 32,-48 Q46,-30 37,0 Q34,-18 28,-24 Q6,-20 -10,-32 Q-18,-20 -30,-18 Q-35,-12 -37,0 Z",
            "crop": "M-37,-4 Q-42,-50 0,-52 Q42,-50 37,-4 Q34,-24 24,-30 Q0,-38 -24,-30 Q-34,-24 -37,-4 Z",
            "pony": "M-37,4 Q-46,-52 0,-52 Q46,-52 37,4 Q32,-22 14,-32 Q-4,-12 -34,-12 Q-36,-6 -37,4 Z",
            "bob": "M-38,6 Q-46,-52 0,-52 Q46,-52 38,6 Q34,-22 20,-30 Q-2,-14 -30,-14 Q-36,-8 -38,6 Z",
            "curly": ("M-38,4 Q-56,-6 -44,-22 Q-54,-40 -34,-42 Q-32,-62 -12,-54 Q0,-68 14,-54 Q34,-62 34,-42 Q54,-40 44,-22 "
                      "Q56,-6 38,4 Q38,-18 24,-24 Q10,-34 0,-24 Q-12,-36 -24,-24 Q-38,-18 -38,4 Z"),
        }
        g += _p(hairs[lk["style"]], hair, sw)
        g += _line("M-18,-44 Q-2,-52 16,-46", sw * 0.8, "#ffffff", 'stroke-opacity="0.25"')
        return g
    def _place(x, yfeet, h, body, flip=False):
        s = h / 500.0
        return f'<g transform="translate({_n(x)},{_n(yfeet)}) scale({"-" if flip else ""}{s:.4f},{s:.4f})">{body}</g>'
    def _sw(h): return max(2.2, 3.2 * 1.0) * 500.0 / h * 0.9
    def front(x, yfeet, h, lk, arms=None, legs=None, mouth="smile", turn=0, head_dy=0, flip=False, tilt_feet=False,
              outline=None):
        """A person facing the viewer. arms / legs: two lists of joints [(x, y), ...] in the 500 frame (left of the picture
        first): shoulder, elbow, wrist, hand angle; hip, knee, ankle."""
        sw = outline * 500.0 / h if outline else _sw(h)
        skin, sh, tr = SKIN[lk["skin"]], SHIRT[lk["shirt"]], TROUSERS[lk["trousers"]]
        arms = arms or [((-52, -370), (-66, -298), (-70, -232), 96), ((52, -370), (66, -298), (70, -232), 84)]
        legs = legs or [((-22, -250), (-26, -140), (-28, -26)), ((22, -250), (26, -140), (28, -26))]
        g = ""
        for i, leg in enumerate(legs):
            g += _limb(list(leg), [48, 38, 28], tr[0] if i == 0 else tr[0], sw)
        g += _p("M-50,-262 L50,-262 L44,-214 L4,-212 L0,-238 L-4,-212 L-44,-214 Z", tr[0], sw)
        for i, leg in enumerate(legs):
            ax, ay = leg[2]
            g += _shoe_front(ax, ay + 20, sw, -1 if i == 0 else 1)
        # neck, torso
        g += _p("M-16,-420 L16,-420 L18,-384 Q0,-372 -18,-384 Z", skin[1], sw)
        torso = "M-20,-398 Q-52,-394 -60,-372 L-50,-300 Q-46,-276 -50,-250 Q0,-240 50,-250 Q46,-276 50,-300 L60,-372 Q52,-394 20,-398 Q0,-384 -20,-398 Z"
        g += _p(torso, sh[0], sw)
        g += _p("M20,-350 Q46,-330 46,-254 Q30,-248 14,-247 Q30,-290 20,-350 Z", sh[1], sw, None)
        if lk["collar"]:
            g += _p("M-20,-400 L-2,-384 L-16,-370 L-28,-394 Z", "#ffffff", sw) + _p("M20,-400 L2,-384 L16,-370 L28,-394 Z", "#ffffff", sw)
        else:
            g += _line("M-18,-397 Q0,-378 18,-397", sw * 2.4, sh[1])
        for arm in arms:
            sx, ex, wx, ang = arm
            g += _hand(wx[0], wx[1], ang, skin, sw)
            g += _limb([sx, ex, wx], [34, 27, 19], sh[0], sw)
        g += f'<g transform="translate(0,{_n(-450 + head_dy)})">{head_front(lk, sw, mouth, turn)}</g>'
        return _place(x, yfeet, h, g, flip)
    return types.SimpleNamespace(look=look, front=front, _p=_p, _place=_place, OUT=OUT, SKIN=SKIN)


P = _people()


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
    """A person (_people above) holding a bar still overhead: the wide grip's fists are closed round the bar, which is drawn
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
