"""Figures of the unit fy14-fusion-debate (scripts/figlib.py, herolib.py); `python3 scripts/units.py figures
fy14-fusion-debate` writes them into content/en/units/fy14-fusion-debate/unit.md. hero: a school debate seen from the
back of the audience; no text. The people are those of the FY10 and FY14 pictures (lessons/FY10/people.py)."""
import pathlib, sys
import figlib
from figlib import INK, WHITE, ALUMINIUM, METAL_EDGE, IRON, COLD, HOT, HEAT, GOOD, SAND_LIGHT, SAND, n
import herolib as H
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "FY10"))
import people

figlib.set_language({}, ".")
WALL, WALL_DARK, FLOOR, FLOOR_DARK = "#e8e1d2", "#d6ccb6", "#b98b5a", "#9a6f43"
WOOD, WOOD_DARK = "#a0703f", "#7a522b"
SCREEN, VIOLET = "#22313f", "#7048e8"


def lectern(f, x, ybase, colour):
    """A speaker's lectern: a tapered wooden stand with a coloured front panel and a sloping top."""
    f.path(f"M{n(x - 46)},{n(ybase)} L{n(x - 38)},{n(ybase - 120)} H{n(x + 38)} L{n(x + 46)},{n(ybase)} Z", WOOD, INK, 2.5)
    f.rect(x - 30, ybase - 104, 60, 60, colour, INK, 2)
    f.path(f"M{n(x - 50)},{n(ybase - 120)} L{n(x - 44)},{n(ybase - 136)} H{n(x + 44)} L{n(x + 50)},{n(ybase - 120)} Z", WOOD_DARK, INK, 2.5)


def hero():
    f = H.hero("fy14fd-hero", "Illustration: a school debate seen from the back of the classroom. On the left and on the "
               "right of the room stand two wooden lecterns facing each other, one with a blue front panel and one with an "
               "orange front panel. A speaker in a blue shirt stands behind the left lectern; a speaker in an orange shirt stands "
               "behind the right one. Between them, at a small table, the chair of the debate stands with a timer. Behind them, a "
               "large screen shows a simple bar chart and the outline of a ring-shaped fusion machine. In the foreground, "
               "the backs of the heads and shoulders of the audience fill two rows.")
    f.rect(0, 0, 1200, 600, WALL)
    f.rect(0, 0, 1200, 40, WALL_DARK)
    f.path("M0,400 H1200 V600 H0 Z", FLOOR)
    for k in range(9): f.line(-200 + 180 * k, 600, 120 + 120 * k, 400, FLOOR_DARK, 2)
    f.line(0, 400, 1200, 400, INK, 2)
    # the screen with a bar chart and a torus outline (no words or numbers)
    f.rect(380, 70, 440, 230, SCREEN, INK, 4, 6)
    f.line(420, 270, 600, 270, ALUMINIUM, 3); f.line(420, 270, 420, 110, ALUMINIUM, 3)
    for k, (h, c) in enumerate(((60, METAL_EDGE), (110, COLD), (80, HEAT), (140, GOOD))):
        f.rect(440 + 38 * k, 270 - h, 26, h, c)
    f.add(f'<ellipse cx="710" cy="185" rx="80" ry="52" fill="none" stroke="{VIOLET}" stroke-width="10"/>')
    f.add(f'<ellipse cx="710" cy="185" rx="34" ry="18" fill="{SCREEN}" stroke="{VIOLET}" stroke-width="4"/>')
    for a in (-60, -20, 20, 60):
        f.line(710 + a, 130 + abs(a) * 0.12, 710 + a * 1.1, 240 - abs(a) * 0.12, "#b9a6f7", 3)
    # the chair stands behind a small table with a timer
    f.add(people.front(590, 472, 262, people.look(skin="brown", hair="black", style="curly", shirt="green"),
                       arms=[((-52, -370), (-66, -298), (-60, -224), 80), ((52, -370), (84, -300), (64, -226), 130)], outline=2.6))
    f.rect(528, 372, 144, 16, WOOD_DARK, INK, 2)
    f.line(544, 388, 544, 452, INK, 4); f.line(656, 388, 656, 452, INK, 4)
    H.stopwatch(f, 634, 354, 17, 0.3)
    # the two teams' speakers, facing each other, and their lecterns
    f.add(people.side(236, 478, 340, people.look(skin="light", hair="blond", style="bob", shirt="blue"),
                      arm=((-2, -368), (44, -310), (100, -340), -30), mouth="open", outline=2.8))
    lectern(f, 240, 480, COLD)
    f.add(people.side(964, 478, 340, people.look(skin="tan", hair="brown", style="short", shirt="orange", collar=False),
                      arm=((-2, -368), (26, -296), (86, -300), -5), flip=True, outline=2.8))
    lectern(f, 960, 480, HEAT)
    # the audience from behind, two rows
    who = [("blue", "black", "short", "light"), ("red", "brown", "pony", "tan"), ("green", "black", "curly", "brown"),
           ("grey", "blond", "bob", "light"), ("orange", "auburn", "crop", "light"), ("navy", "black", "pony", "tan"),
           ("sand", "grey", "short", "light"), ("teal", "black", "crop", "brown"), ("violet", "brown", "curly", "tan")]
    def listener(x, y, r, k):
        shirt, hair, style, skin = who[k % len(who)]
        f.add(people.from_behind(x, y, r, people.look(skin=skin, hair=hair, style=style, shirt=shirt)))
    for k in range(9): listener(70 + 132 * k, 490, 27, k)
    for k in range(8): listener(130 + 136 * k, 546, 33, k + 4)
    return f.svg()


FIGURES = {"hero": hero}
