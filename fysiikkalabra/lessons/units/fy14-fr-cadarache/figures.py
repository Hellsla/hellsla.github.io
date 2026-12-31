"""Figures of the unit fy14-fr-cadarache (scripts/figlib.py, scripts/herolib.py); `python3 scripts/units.py figures
fy14-fr-cadarache` writes them into unit.md."""
import math
from figlib import (Fig, INK, MUTED, WHITE, GLASS, ICE, SAND_LIGHT, SAND, SAND_DARK, HOT, IRON, COLD, GOOD, METAL_EDGE,
                    ALUMINIUM, WATER, WATER_LIGHT, RULE, RULE_LIGHT, n)
import herolib as H

OLIVE, OLIVE_DARK, OAK, STONE_LIGHT, STONE = "#9aa86a", "#6f7f45", "#55703a", "#e9e2cf", "#d6ccb2"
LAND, SEA, ROAD = "#efe6cf", "#cfe4f5", "#b8a57a"


def oak(f, x, ybase, r):
    """A round holm oak of the garrigue."""
    f.rect(x - 5, ybase - r * 0.9, 10, r * 0.9, "#6b5232")
    f.circle(x, ybase - r * 1.2, r, OAK)
    f.circle(x - r * 0.35, ybase - r * 1.45, r * 0.5, OLIVE_DARK)


def hero():
    f = H.hero("fy14frca-hero", "Illustration: a sunny morning among dry limestone hills and dark green oak trees in Provence. "
               "A long, low, modern research building with a glass front stands at the end of a road. In front of it a "
               "signpost with four blank arrow-shaped boards points in different directions. Two simple figures without "
               "faces stand by the signpost: a student with a blue shirt and a backpack, and a researcher with a green "
               "shirt and a badge.")
    H.sky(f, "frca", 600, ICE, GLASS)
    H.sun(f, "frca", 1060, 96, 48)
    H.cloud(f, 260, 74, 0.6)
    H.hills(f, "frca", 270, [STONE_LIGHT, STONE], amp=50, seed=11)
    H.hills(f, "frca2", 330, [OLIVE, OLIVE_DARK], amp=26, seed=5)
    for x, r in ((60, 34), (130, 26), (980, 30), (1050, 38), (1140, 28), (700, 22)):
        oak(f, x, 352 + (x % 7), r)
    # the research building: long and low, with a glass band and a flat roof
    f.rect(420, 240, 700, 140, WHITE, INK, 3)
    f.rect(440, 262, 660, 70, H.grad(f, "frca-glass", "#cfe4f5", "#7fb0d8"), INK, 2.5)
    for x in range(440 + 60, 1100, 60):
        f.line(x, 262, x, 332, METAL_EDGE, 3)
    f.rect(400, 226, 740, 18, ALUMINIUM, INK, 3)
    f.rect(740, 332, 80, 48, H.grad(f, "frca-door", "#a7c8e6", WATER), INK, 2.5)
    # the ground and the road leading to the entrance
    f.path("M0,380 H1200 V600 H0 Z", H.grad(f, "frca-ground", SAND_LIGHT, SAND_DARK))
    f.path("M700,380 H860 L1060,600 H420 Z", "#c9c2b2", INK, 2)
    f.line(780, 384, 740, 600, WHITE, 4, dash="26 22")
    # the signpost with blank boards (the opening illustration has no text)
    f.rect(296, 210, 12, 360, IRON, INK, 1.5)
    for y, d, w in ((236, 1, 170), (290, -1, 150), (344, 1, 140), (398, -1, 160)):
        x0 = 302
        tip = x0 + d * w
        f.path(f"M{n(x0)},{n(y - 20)} L{n(tip - d * 24)},{n(y - 20)} L{n(tip)},{n(y)} L{n(tip - d * 24)},{n(y + 20)} L{n(x0)},{n(y + 20)} Z",
               [GOOD, COLD, "#e8590c", "#6c4fa8"][(y - 236) // 54], INK, 2)
    # the student (blue, with a backpack) and the researcher (green, with a badge)
    f.rect(152, 396, 28, 74, IRON, INK, 2, 8)
    H.person(f, 210, 590, shirt=COLD, trousers=INK, sc=0.8)
    H.person(f, 440, 590, shirt=GOOD, trousers=IRON, sc=0.8)
    f.rect(450, 430, 18, 22, WHITE, INK, 1.5, 2)
    return f.svg()


# --------------------------------------------------------------------------------------------- the regional map
LON0, LON1, LAT0, LAT1 = 4.65, 6.05, 43.0, 44.0
KX = 111.32 * math.cos(math.radians(43.6))        # km per degree of longitude at 43.6° N
KY = 111.13                                       # km per degree of latitude
PX = 7.0                                          # pixels per km
W = round((LON1 - LON0) * KX * PX)
HGT = round((LAT1 - LAT0) * KY * PX)


def P(lon, lat):
    return (lon - LON0) * KX * PX, (LAT1 - lat) * KY * PX


def poly(pts):
    return " L".join(f"{n(a)},{n(b)}" for a, b in (P(*p) for p in pts))


# Coastline (with the Étang de Berre): Natural Earth 1:10m land, public domain, via the npm package world-atlas 2.0.2
# (land-10m.json), points from east to west. The rivers are drawn by hand through the towns they pass.
COAST = [(6.597, 43.179), (6.593, 43.188), (6.583, 43.184), (6.565, 43.184), (6.539, 43.183), (6.536, 43.172),
         (6.525, 43.161), (6.507, 43.15), (6.478, 43.156), (6.453, 43.152), (6.421, 43.152), (6.403, 43.147),
         (6.377, 43.135), (6.367, 43.118), (6.37, 43.105), (6.374, 43.091), (6.341, 43.091), (6.331, 43.1),
         (6.327, 43.105), (6.305, 43.11), (6.28, 43.118), (6.255, 43.12), (6.219, 43.117), (6.194, 43.108),
         (6.179, 43.103), (6.161, 43.093), (6.154, 43.073), (6.154, 43.047), (6.172, 43.042), (6.187, 43.046),
         (6.179, 43.036), (6.154, 43.034), (6.097, 43.031), (6.089, 43.036), (6.104, 43.041), (6.118, 43.046),
         (6.133, 43.053), (6.129, 43.071), (6.111, 43.085), (6.093, 43.083), (6.046, 43.078), (6.028, 43.078),
         (6.017, 43.098), (5.992, 43.103), (5.96, 43.101), (5.935, 43.113), (5.938, 43.12), (5.938, 43.129),
         (5.942, 43.134), (5.924, 43.134), (5.909, 43.132), (5.881, 43.12), (5.895, 43.115), (5.909, 43.093),
         (5.927, 43.088), (5.953, 43.08), (5.942, 43.071), (5.917, 43.073), (5.888, 43.073), (5.877, 43.069),
         (5.855, 43.044), (5.819, 43.054), (5.791, 43.069), (5.783, 43.08), (5.801, 43.09), (5.819, 43.1), (5.812,
         43.107), (5.801, 43.112), (5.783, 43.115), (5.78, 43.123), (5.776, 43.13), (5.762, 43.132), (5.74,
         43.132), (5.697, 43.147), (5.686, 43.169), (5.675, 43.179), (5.654, 43.186), (5.636, 43.188), (5.621,
         43.177), (5.611, 43.161), (5.589, 43.167), (5.571, 43.169), (5.56, 43.181), (5.546, 43.194), (5.539,
         43.208), (5.524, 43.213), (5.513, 43.208), (5.503, 43.206), (5.459, 43.208), (5.441, 43.208), (5.409,
         43.211), (5.395, 43.213), (5.369, 43.208), (5.348, 43.216), (5.351, 43.233), (5.355, 43.243), (5.362,
         43.253), (5.369, 43.27), (5.359, 43.28), (5.355, 43.292), (5.351, 43.297), (5.341, 43.335), (5.294,
         43.355), (5.24, 43.328), (5.164, 43.329), (5.125, 43.326), (5.063, 43.328), (5.035, 43.336), (5.013,
         43.358), (5.006, 43.382), (5.027, 43.409), (5.056, 43.422), (5.146, 43.422), (5.175, 43.429), (5.193,
         43.439), (5.215, 43.458), (5.225, 43.48), (5.222, 43.503), (5.193, 43.49), (5.164, 43.483), (5.139,
         43.486), (5.117, 43.503), (5.11, 43.519), (5.11, 43.529), (5.107, 43.534), (5.085, 43.539), (5.078,
         43.539), (5.053, 43.539), (5.049, 43.542), (5.035, 43.556), (5.027, 43.559), (5.024, 43.552), (5.017,
         43.539), (5.009, 43.525), (5.009, 43.517), (5.013, 43.498), (5.024, 43.49), (5.035, 43.485), (5.049,
         43.476), (5.063, 43.451), (5.053, 43.429), (5.027, 43.417), (4.999, 43.414), (4.984, 43.417), (4.93,
         43.441), (4.901, 43.432), (4.894, 43.426), (4.869, 43.421), (4.858, 43.416), (4.851, 43.402), (4.855,
         43.397), (4.865, 43.378), (4.869, 43.365), (4.901, 43.367), (4.876, 43.351), (4.855, 43.341), (4.851,
         43.358), (4.833, 43.382), (4.793, 43.399), (4.757, 43.422), (4.743, 43.449), (4.747, 43.507), (4.743,
         43.525), (4.736, 43.539), (4.725, 43.557), (4.711, 43.571), (4.696, 43.579), (4.696, 43.573), (4.725,
         43.539), (4.729, 43.529), (4.729, 43.456), (4.743, 43.422), (4.768, 43.402), (4.801, 43.387), (4.822,
         43.367), (4.819, 43.346), (4.79, 43.345), (4.667, 43.348), (4.592, 43.36), (4.567, 43.372), (4.567,
         43.389), (4.585, 43.404), (4.588, 43.417), (4.581, 43.431), (4.556, 43.443), (4.513, 43.456), (4.408,
         43.448), (4.207, 43.459), (4.181, 43.465), (4.16, 43.471), (4.131, 43.486), (4.117, 43.51), (4.131,
         43.532), (4.106, 43.552), (4.048, 43.556)]
DURANCE = [(5.93, 44.02), (5.90, 43.93), (5.83, 43.85), (5.82, 43.79), (5.805, 43.735), (5.78, 43.715), (5.72, 43.70),
           (5.66, 43.705), (5.60, 43.69), (5.52, 43.67), (5.45, 43.68), (5.37, 43.72), (5.31, 43.73), (5.18, 43.735),
           (5.09, 43.78), (5.04, 43.82), (4.95, 43.875), (4.86, 43.895), (4.735, 43.92)]
RHONE = [(4.84, 44.02), (4.80, 43.985), (4.81, 43.955), (4.775, 43.93), (4.735, 43.92), (4.70, 43.88), (4.66, 43.83),
         (4.65, 43.81), (4.65, 43.78)]
PLACES = [  # name, lon, lat, label anchor, dx, dy
    ("Marseille", 5.370, 43.296, "start", 16, -26),
    ("Aix-en-Provence", 5.447, 43.530, "start", 16, 0),
    ("Manosque", 5.791, 43.836, "end", -16, 0),
    ("Avignon", 4.806, 43.949, "start", 16, 6),
    ("Toulon", 5.928, 43.124, "middle", -4, -48),
]
ITER = (5.765, 43.704)


def map_():
    f = Fig("fy14frca-map", HGT, "Simplified map of the region around ITER, drawn to scale (scale bar 20 km). The Mediterranean "
            "Sea is at the bottom, with Marseille on the coast and Toulon further east. Aix-en-Provence lies about 25 km north of "
            "Marseille. The river Durance flows from the north-east past Manosque, then past the ITER and Cadarache site, and "
            "then west to Avignon, where it joins the Rhône. A lagoon, the Étang de Berre, lies north-west of Marseille. The ITER and Cadarache site is marked with a red star, about 35 km "
            "north of Aix-en-Provence and about 15 km south of Manosque.", width=W, size=30)
    f.rect(0, 0, W, HGT, SEA)
    # the land is everything north of the coast; the part outside the map is cut off by the SVG's own frame
    f.defs_add(f'<clipPath id="fy14frca-clip"><rect x="0" y="0" width="{W}" height="{HGT}"/></clipPath>')
    f.add('<g clip-path="url(#fy14frca-clip)">')
    f.path("M" + poly(COAST + [(4.0, 44.6), (6.7, 44.6)]) + " Z", LAND)
    f.path("M" + poly(COAST), stroke=WATER, w=2.5, extra='stroke-linejoin="round"')
    f.path("M" + poly(RHONE), stroke=WATER, w=8, extra='stroke-linejoin="round"')
    f.path("M" + poly(DURANCE), stroke=WATER, w=6, extra='stroke-linejoin="round"')
    f.add("</g>")
    for name, lon, lat, anchor, dx, dy in PLACES:
        x, y = P(lon, lat)
        f.circle(x, y, 9, INK)
        f.tex(x + dx, y + dy, r"\text{" + name + "}", anchor)
    x, y = P(*ITER)
    pts = []
    for k in range(10):
        r = 22 if k % 2 == 0 else 9
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", HOT, INK, 1.5)
    f.tex(x + 150, y + 74, r"\text{ITER et Cadarache}", "end", color=HOT)
    f.tex(*P(5.28, 43.09), r"\text{mer Méditerranée}", "middle", color=WATER)
    lx, ly = P(5.24, 43.86)
    f.tex(lx, ly, r"\text{la Durance}", "middle", color=WATER)
    f.tex(*P(4.72, 43.82), r"\text{le Rhône}", "start", color=WATER)
    f.tex(*P(5.13, 43.61), r"\text{l'étang de Berre}", "middle", color=WATER)
    # scale bar (over the sea, clear of the frame) and north arrow (over land)
    x0, y0 = 44, HGT - 132
    f.rect(x0, y0, 20 * PX, 10, INK)
    f.tex(x0 + 10 * PX, y0 + 38, r"20\ \text{km}", "middle")
    ax, ay = P(5.90, 43.27)
    f.arrow(ax, ay, ax, ay - 92, INK, 4, 20)
    f.tex(ax, ay - 118, r"\text{N}", "middle")
    return f.svg()


# --------------------------------------------------------------------------------------------- the building plan
def plan():
    f = Fig("fy14frca-plan", 940, "Plan of the ground floor of an invented research building. The entrance is at the bottom "
            "in the middle. Just inside is the reception desk with a star: you are here, facing a long corridor that runs "
            "straight up. On the left of the corridor, first comes the cafeteria and then the library. On the right, first "
            "comes the lift and then the toilets, opposite the library. At the end of the corridor is the conference room. "
            "A separate strip below the plan shows the first floor, one level up by the lift, where the laboratory is.",
            width=800, size=32)
    wall, room, corr = INK, "#fbf8f1", "#eee6d3"
    f.rect(20, 20, 760, 660, room, wall, 4)
    f.rect(300, 140, 200, 540, corr)                                  # the corridor
    f.rect(20, 20, 760, 120, "#e3eef8", wall, 3)                      # conference room
    f.tex(400, 80, r"\text{la salle de conférence}", "middle")
    f.rect(20, 140, 280, 230, "#e6f2e1", wall, 3)                      # library (left, far)
    f.tex(160, 255, r"\text{la bibliothèque}", "middle")
    f.rect(20, 370, 280, 210, "#fdebd3", wall, 3)                      # cafeteria (left, near)
    f.tex(160, 475, r"\text{la cafétéria}", "middle")
    f.rect(500, 140, 280, 260, "#eef0f3", wall, 3)                     # toilets (right, far)
    f.tex(640, 270, r"\text{les toilettes}", "middle")
    f.rect(500, 400, 280, 180, "#e9e4f4", wall, 3)                     # lift (right, near)
    f.tex(640, 460, r"\text{l'ascenseur}", "middle")
    f.arrow(640, 548, 640, 500, INK, 4, 16)                            # the lift goes up
    # doors: gaps in the corridor walls
    for x, y in ((300, 520), (300, 300), (500, 500), (500, 300)):
        f.line(x, y - 30, x, y + 30, corr, 8)
    f.line(370, 140, 430, 140, corr, 8)
    # reception desk, star and entrance
    f.rect(330, 600, 140, 34, "#d9b26a", INK, 2)
    f.tex(400, 576, r"\text{l'accueil}", "middle")
    xs, ys = 400, 660
    pts = []
    for k in range(10):
        r = 16 if k % 2 == 0 else 7
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((xs + r * math.cos(a), ys + r * math.sin(a)))
    f.path("M" + " L".join(f"{n(a)},{n(b)}" for a, b in pts) + " Z", HOT, INK, 1.5)
    f.line(350, 680, 450, 680, room, 10)
    f.tex(400, 712, r"\text{l'entrée}", "middle")
    f.tex(400, 330, r"\text{le couloir}", "middle")
    # the first floor, one level up
    f.rect(20, 770, 760, 150, "#f4f0fa", wall, 3)
    f.tex(40, 800, r"\text{au premier étage}", "start", color=MUTED)
    f.rect(500, 770, 280, 150, "#e9e4f4", wall, 3)
    f.tex(640, 845, r"\text{l'ascenseur}", "middle")
    f.rect(40, 826, 420, 80, "#e1f0f5", wall, 2.5)
    f.tex(250, 866, r"\text{le laboratoire}", "middle")
    return f.svg()


FIGURES = {"hero": hero, "map": map_, "plan": plan}
