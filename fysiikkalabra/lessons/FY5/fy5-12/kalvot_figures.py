"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Colours as in the page's figures:
the first wave water blue, the second violet, their sum ink; velocity arrows blue."""
import math
import pathlib
import importlib.util
import re
from figlib import Fig, INK, MUTED, WHITE, RULE, WATER, WATER_LIGHT, GLASS, IRON, METAL_EDGE, n

VIOLET = "#7048e8"


def pulse(x, c, w):
    return 0.5 * (1 + math.cos(math.pi * (x - c) / w)) if abs(x - c) < w else 0.0


def poly(f, pts, color, w=4):
    f.add(f'<polyline points="{" ".join(f"{n(a)},{n(b)}" for a, b in pts)}" fill="none" stroke="{color}" stroke-width="{w:g}" '
          'stroke-linejoin="round" stroke-linecap="round"/>')


def string(f, y, x0, x1, pulses, color=INK, w=5):
    """A string at height y with pulses (centre, half-width, height; positive = upwards)."""
    xs = [x0 + (x1 - x0) * i / 240 for i in range(241)]
    poly(f, [(x, y - sum(h * pulse(x, c, hw) for c, hw, h in pulses)) for x in xs], color, w)


def title():
    f = Fig("kal12-title", 460, "Aaltoallas ylhäältä: kaksi vierekkäistä lähdettä, joista leviävät ympyränmuotoiset aallot menevät toistensa päälle.", size=34)
    f.defs_add('<clipPath id="kal12-title-clip"><rect x="70" y="0" width="460" height="460" rx="24"/></clipPath>')
    g = []
    for sx in (240, 360):
        for k in range(1, 11):
            g.append(f'<circle cx="{sx}" cy="230" r="{k * 46}" fill="none" stroke="{WATER}" stroke-width="5"/>')
    f.add('<g clip-path="url(#kal12-title-clip)">' + "".join(g) + "</g>")
    for sx, name in ((240, "S_1"), (360, "S_2")):
        f.circle(sx, 230, 14, INK, WHITE, 4)
        f.tex(sx, 276, name, "middle", INK, 36, 70, bg=True)
    return f.svg().replace('viewBox="0 0 600 460"', 'viewBox="70 0 460 460"')


def _page(name):
    """A figure of the page with its "Δs = …" labels given room, so that they stay on one line when the slide enlarges them."""
    spec = importlib.util.spec_from_file_location("fy512_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    tex = Fig.tex

    def wide(self, x, y, text, anchor="middle", *args, **kw):
        if text.startswith(r"\Delta s") and not args:       # each label centred on the top end of its own line
            kw["w"] = 220
            x, anchor = x - (8 if x < 380 else 6), "middle"
        elif y == 22 and not args:                           # "solmuviiva" ends at its dashed line, clear of Δs = 0
            anchor = "end"
        return tex(self, x, y, text, anchor, *args, **kw)
    Fig.tex = wide
    try:
        return getattr(page, name)()
    finally:
        Fig.tex = tex


def clear(svg):
    """The figure without its pale backdrop: the background is the slide's own colour (teacher, B 825)."""
    return re.sub(r'(<rect\b[^>]*?)fill="#eef5f9"', r'\1fill="none"', svg)


def pattern():
    return clear(_page("pattern"))


def conditions():
    return _page("conditions")


def _option(fid, label, pulses, arrows):
    f = Fig(fid, 560, label)
    xs = [20 + 560 * i / 240 for i in range(241)]
    poly(f, [(x, 280 - sum(h * pulse(x, c, hw) for c, hw, h in pulses)) for x in xs], INK, 14)
    for x, y, d in arrows:
        f.arrow(x - 70 * d, y, x + 80 * d, y, WATER, 16, 52)
    return f.svg()


def opt_flat():
    return _option("kal12-oa", "Naru on suora.", [], [])


def opt_pass():
    return _option("kal12-ob", "Ylöspäin poikkeava pulssi on oikealla ja kulkee oikealle; alaspäin poikkeava on vasemmalla ja kulkee vasemmalle.",
                   [(440, 110, 170), (160, 110, -170)], [(440, 60, 1), (160, 500, -1)])


def opt_back():
    return _option("kal12-oc", "Ylöspäin poikkeava pulssi on vasemmalla ja kulkee vasemmalle; alaspäin poikkeava on oikealla ja kulkee oikealle.",
                   [(160, 110, 170), (440, 110, -170)], [(160, 60, -1), (440, 500, 1)])


def opt_merge():
    return _option("kal12-od", "Yksi leveämpi pulssi narun keskellä kulkee eteenpäin.", [(300, 260, 140)], [(300, 80, 1)])


def two_pulses():
    f = Fig("kal12-two", 420, "Kaksi pulssia narussa kulkee toisiaan kohti: vasemmalta tuleva poikkeaa ylöspäin 4,0 senttimetriä ja oikealta tuleva alaspäin 1,5 senttimetriä.", size=36)
    y, k = 215, 36
    f.line(20, y, 580, y, MUTED, 2)
    string(f, y, 20, 580, [(170, 90, 4.0 * k), (430, 90, -1.5 * k)])
    f.arrow(130, 40, 240, 40, WATER, 6, 20)
    f.arrow(470, 140, 360, 140, WATER, 6, 20)
    f.tex(170, 370, r"+4{,}0\,\text{cm}", "middle", INK, 36, 220)
    f.tex(430, 370, r"-1{,}5\,\text{cm}", "middle", INK, 36, 220)
    return f.svg().replace('viewBox="0 0 600 420"', 'viewBox="0 10 600 400"')


def _speaker(f, x, y):
    f.rect(x - 38, y - 24, 26, 48, IRON, INK, 3, 4)
    f.path(f"M{n(x - 12)},{n(y - 16)} L{n(x + 14)},{n(y - 36)} V{n(y + 36)} L{n(x - 12)},{n(y + 16)} Z", METAL_EDGE, INK, 3)


def _listen(fid, label, scale, s1, s2, t1, t2):
    """Two loudspeakers and a listener seen from above; the distances are to scale."""
    f = Fig(fid, 470, label, size=34)
    S1, S2 = (90, 70), (90, 370)
    a, b = s1 * scale, s2 * scale
    y = (a * a - b * b + S2[1] ** 2 - S1[1] ** 2) / (2 * (S2[1] - S1[1]))
    P = (90 + math.sqrt(b * b - (y - S2[1]) ** 2), y)
    f.line(*S1, *P, INK, 3.5)
    f.line(*S2, *P, INK, 3.5)
    for x, yy in (S1, S2):
        _speaker(f, x, yy)
    f.circle(*P, 17, WHITE, INK, 4)
    f.circle(P[0], P[1], 5, INK)
    f.tex((S1[0] + P[0]) / 2 + 22, (S1[1] + P[1]) / 2 - 24, t1, "start", INK, 34, 260)
    f.tex((S2[0] + P[0]) / 2, (S2[1] + P[1]) / 2 + 46, t2, "middle", INK, 34, 260)
    f.tex(P[0] + 28, P[1], r"\text{P}", "start", INK, 34, 60)
    return f.svg()


def listen1():
    return _listen("kal12-l1", "Kaksi kaiutinta ja kuulija pisteessä P ylhäältä: toisesta kaiuttimesta on matkaa 4,25 metriä ja toisesta 3,00 metriä.",
                   110, 4.25, 3.00, r"s_1 = 4{,}25\,\text{m}", r"s_2 = 3{,}00\,\text{m}")


def listen2():
    return _listen("kal12-l2", "Kaksi kaiutinta ja kuulija pisteessä P ylhäältä: toisesta kaiuttimesta on matkaa 5,76 metriä ja toisesta 4,40 metriä.",
                   80, 5.76, 4.40, r"s_1 = 5{,}76\,\text{m}", r"s_2 = 4{,}40\,\text{m}")


FIGURES = {"title": title, "opt-flat": opt_flat, "opt-pass": opt_pass, "opt-back": opt_back, "opt-merge": opt_merge,
           "two-pulses": two_pulses, "pattern": pattern, "conditions": conditions, "listen1": listen1, "listen2": listen2}
