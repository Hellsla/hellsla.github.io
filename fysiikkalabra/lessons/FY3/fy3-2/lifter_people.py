# A copy of lessons/FY10/people.py (the detailed style of the people, B 1106), so that this lesson's figures need no
# other course's folder: temporary test projects copy one lesson only (test_inquiry.py, test_courses.py).
"""The people of the FY10 and FY14 pictures in one family (work queue 117.10, teacher 2026-12-26 "Use the detailed
style"): the style of fy10-aanennopeus's hero (face with eyes, nose and mouth, shaped hair, collar, hands, shoes, soft
shading, dark outline). Flat SVG groups for a figlib figure; no text.

A person is drawn in its own frame, 500 units from the top of the hair to the soles, feet on y = 0 and the body's middle
on x = 0, then placed with its feet at (x, yfeet) at height h. `flip` mirrors it (profile figures face right)."""
import math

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


def _shoe(x, y, sw, forward=True, tilt=0):
    """A sneaker seen from the side: its ankle at (x, y - 20), toe to the right (or left)."""
    s = 1 if forward else -1
    g = _p("M-20,-18 Q-24,-2 -20,0 L38,0 Q48,-2 44,-12 Q36,-20 22,-21 L8,-28 Q-8,-32 -20,-24 Z", SHOE, sw)
    g += _p("M-22,-4 L45,-6 Q48,3 38,5 L-18,5 Q-24,3 -22,-4 Z", SOLE, sw)
    g += _line("M10,-24 L18,-17 M3,-22 L11,-15", sw * 0.6, SOLE)
    return f'<g transform="translate({_n(x)},{_n(y)}) rotate({_n(tilt)}) scale({s},1)">{g}</g>'


def _shoe_front(x, y, sw, turn=1):
    g = _p("M-17,-22 Q-26,-14 -24,-2 Q-22,2 -12,2 L18,2 Q27,0 25,-8 Q22,-18 14,-23 Z", SHOE, sw)
    g += _p("M-24,-3 Q0,0 26,-5 Q28,5 18,6 L-16,6 Q-25,5 -24,-3 Z", SOLE, sw)
    g += _line("M-6,-19 L6,-19 M-5,-13 L7,-13", sw * 0.6, SOLE)
    return f'<g transform="translate({_n(x)},{_n(y)}) scale({turn},1)">{g}</g>'


# ------------------------------------------------------------------------------------------------- heads

def head_profile(lk, sw, mouth="smile"):
    """A head in profile facing right, centred at (0, 0), about 90 units high."""
    skin, hair = SKIN[lk["skin"]], HAIR[lk["hair"]]
    g = ""
    if lk["style"] == "pony":
        g += _p("M-30,-18 Q-66,-20 -64,14 Q-62,40 -48,54 Q-52,26 -40,14 Q-34,6 -28,4 Z", hair, sw)
    if lk["style"] == "bob":
        g += _p("M-4,-44 Q-48,-40 -44,6 Q-44,34 -52,48 Q-24,54 -8,40 L-4,0 Z", hair, sw)
    face = ("M-6,-40 C20,-44 36,-30 36,-12 Q36,-6 39,-1 L47,11 Q49,15 43,17 L36,18 Q38,23 35,25 Q38,29 34,32 "
            "Q34,42 22,44 Q6,46 -6,36 C-30,34 -40,14 -38,-6 C-36,-28 -24,-40 -6,-40 Z")
    g += _p(face, skin[0], sw)
    # eye, brow, mouth, cheek
    g += f'<ellipse cx="22" cy="-3" rx="3.4" ry="4.6" fill="{OUT}"/>'
    g += _line("M13,-13 Q22,-18 31,-13", sw * 1.15, hair if lk["hair"] != "blond" else "#8a6a2c")
    g += _line({"smile": "M24,27 Q30,30 35,26", "open": "M26,24 Q33,25 35,29 Q29,33 26,24", "flat": "M25,27 L34,26"}[mouth],
               sw * 0.9, OUT if mouth != "open" else "#7a2e2e")
    g += f'<ellipse cx="12" cy="16" rx="7" ry="4" fill="#e8806a" fill-opacity="0.3"/>'
    # ear
    g += _p("M-10,-2 Q-24,-8 -23,8 Q-22,20 -10,16 Z", skin[0], sw) + _line("M-17,2 Q-19,8 -13,11", sw * 0.6)
    hairs = {
        "short": "M36,-18 Q34,-36 16,-44 Q22,-52 30,-52 Q12,-62 -10,-54 Q-40,-52 -44,-20 Q-48,6 -30,26 Q-24,10 -26,2 Q-14,-4 -8,-14 Q-4,-24 4,-26 Q22,-28 36,-18 Z",
        "pony": "M37,-14 Q36,-36 18,-46 Q-6,-58 -30,-44 Q-46,-30 -40,8 Q-30,4 -22,-10 Q-6,-14 4,-30 Q18,-22 37,-14 Z",
        "bob": "M37,-14 Q36,-40 12,-48 Q-24,-58 -40,-30 Q-50,-6 -42,26 L-20,32 Q-14,8 -12,-6 Q4,-14 10,-28 Q22,-18 37,-14 Z",
        "curly": ("M36,-20 Q46,-34 30,-42 Q34,-58 14,-54 Q6,-66 -10,-56 Q-30,-62 -34,-44 Q-52,-40 -44,-22 "
                  "Q-58,-6 -42,6 Q-48,24 -28,22 Q-26,6 -14,-6 Q-10,-18 2,-24 Q14,-30 20,-22 Q30,-28 36,-20 Z"),
        "crop": "M36,-16 Q32,-40 6,-46 Q-32,-48 -40,-14 Q-40,4 -30,14 Q-26,2 -24,-2 Q-10,-6 -4,-20 Q16,-24 36,-16 Z",
    }
    g += _p(hairs[lk["style"]], hair, sw)
    g += _line("M-22,-38 Q-6,-48 12,-44", sw * 0.8, "#ffffff", 'stroke-opacity="0.25"')
    return g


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


# ------------------------------------------------------------------------------------------------- whole bodies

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


def side(x, yfeet, h, lk, arm=None, back_arm=None, legs=None, mouth="smile", flip=False, lean=0, outline=None, drop=0):
    """A person in profile facing right (flip: left). arm / back_arm: (shoulder, elbow, wrist, hand angle);
    legs: [(hip, knee, ankle), (hip, knee, ankle)] back leg first. lean: the upper body turned about the hips (degrees);
    drop: the upper body lowered (a crouch, with the legs bent to match)."""
    sw = outline * 500.0 / h if outline else _sw(h)
    skin, sh, tr = SKIN[lk["skin"]], SHIRT[lk["shirt"]], TROUSERS[lk["trousers"]]
    arm = arm or ((-2, -368), (2, -298), (8, -228), 88)
    legs = legs or [((-6, -250), (-18, -138), (-30, -26)), ((6, -250), (14, -138), (22, -26))]
    g = ""
    def one_arm(a, back):
        sx, ex, wx, ang = a
        return _hand(wx[0], wx[1], ang, skin, sw) + _limb([sx, ex, wx], [36, 28, 19], sh[1] if back else sh[0], sw)
    turn = f'translate(0,{_n(drop)}) rotate({_n(lean)},0,-255)'
    upper_back = f'<g transform="{turn}">{one_arm(back_arm, True)}</g>' if back_arm else ""
    g += upper_back
    for i, leg in enumerate(legs):
        g += _limb(list(leg), [52, 38, 27], tr[1] if i == 0 else tr[0], sw)
        ax, ay = leg[2]
        g += _shoe(ax, ay + 21, sw)
    up = _p("M-12,-420 L16,-418 L22,-384 L-20,-380 Z", skin[1], sw)
    torso = "M-14,-398 Q-42,-386 -40,-336 Q-28,-300 -32,-248 Q0,-236 32,-248 Q30,-290 40,-336 Q46,-386 16,-398 Z"
    up += _p(torso, sh[0], sw)
    up += _p("M-30,-372 Q-40,-340 -32,-310 Q-24,-290 -28,-252 Q-14,-246 -6,-246 Q-14,-300 -30,-372 Z", sh[1], sw, None)
    up += _p("M-26,-258 L30,-258 L32,-238 Q0,-226 -30,-238 Z", tr[0], sw)
    if lk["collar"]:
        up += _p("M-14,-398 L14,-404 L30,-384 L12,-380 L0,-392 Z", "#ffffff", sw)
    up += f'<g transform="translate(6,-450)">{head_profile(lk, sw, mouth)}</g>'
    up += one_arm(arm, False)
    g += f'<g transform="{turn}">{up}</g>'
    return _place(x, yfeet, h, g, flip)


def from_behind(x, y, r, lk, sw=2.6):
    """A listener seen from behind: the head's centre at (x, y), r the head's radius; shoulders below, to y + 2.8 r."""
    skin, hair, sh = SKIN[lk["skin"]], HAIR[lk["hair"]], SHIRT[lk["shirt"]]
    k = r / 40.0; s = sw / k
    g = _p("M-90,112 Q-92,62 -44,50 Q-20,44 -16,34 L16,34 Q20,44 44,50 Q92,62 90,112 Z", sh[0], s)
    g += _p("M-16,20 L16,20 L18,44 Q0,52 -18,44 Z", skin[1], s)
    if lk["collar"]:
        g += _line("M-20,44 Q0,56 20,44", s * 3, "#ffffff")
    for sgn in (-1, 1):
        g += f'<ellipse cx="{sgn * 37}" cy="6" rx="8" ry="11" fill="{skin[0]}" stroke="{OUT}" stroke-width="{_n(s)}"/>'
    g += f'<ellipse cx="0" cy="-2" rx="37" ry="41" fill="{skin[0]}" stroke="{OUT}" stroke-width="{_n(s)}"/>'
    shapes = {
        "short": "M-38,8 Q-44,-46 0,-48 Q44,-46 38,8 Q34,26 16,28 Q14,20 0,22 Q-14,20 -16,28 Q-34,26 -38,8 Z",
        "crop": "M-37,2 Q-42,-46 0,-46 Q42,-46 37,2 Q30,14 0,16 Q-30,14 -37,2 Z",
        "bob": "M-42,30 Q-52,-52 0,-50 Q52,-52 42,30 Q26,40 16,32 Q0,38 -16,32 Q-26,40 -42,30 Z",
        "pony": "M-38,8 Q-44,-48 0,-48 Q44,-48 38,8 Q30,24 0,24 Q-30,24 -38,8 Z",
        "curly": ("M-38,14 Q-56,0 -44,-16 Q-52,-38 -32,-40 Q-30,-60 -10,-52 Q2,-66 16,-52 Q36,-58 34,-38 Q54,-32 44,-14 "
                  "Q56,4 38,14 Q40,30 20,28 Q10,40 0,28 Q-12,40 -22,28 Q-42,32 -38,14 Z"),
    }
    g += _p(shapes[lk["style"]], hair, s)
    if lk["style"] == "pony":
        g += _p("M-10,8 Q-22,36 -6,60 Q6,52 14,62 Q24,34 10,8 Z", hair, s)
    g += _line("M-18,-36 Q0,-46 18,-36", s * 1.2, "#ffffff", 'stroke-opacity="0.25"')
    return f'<g transform="translate({_n(x)},{_n(y)}) scale({k:.4f})">{g}</g>'
