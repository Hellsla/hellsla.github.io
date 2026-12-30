"""Pictures of the slide deck of fy14-fusion-debate (work queue 120.2): new drawings beside the page's own figures.
Facts and numbers are the page's own."""
import importlib.util, pathlib
from figlib import Fig, INK, WHITE

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

_here = pathlib.Path(__file__)
k = _load("fy14e5_kit_fusion_debate", _here.parents[1] / "fy14-fusion-society" / "kalvot_figures.py")     # the drawing helpers of erä 4
page = _load("fy14e5_page_fusion_debate", _here.with_name("figures.py"))
tex, word, arrow, box, table, cards, photo = k.tex, k.word, k.arrow, k.box, k.table, k.cards, k.photo
RED, BLUE, GREEN, VIOLET, SUN = k.RED, k.BLUE, k.GREEN, k.VIOLET, k.SUN


def hero():
    s = page.FIGURES["hero"]()
    i = s.index(">") + 1
    return s[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + s[i:].replace("</svg>", "</svg></svg>")


def own(name):
    return lambda: page.FIGURES[name]().replace('class="fig-tex" style="', 'class="fig-tex" style="white-space:nowrap;')


def motion():
    f = Fig("fy14db-kv-mo", 440, "A level balance with a box For on one side and a box Against on the other.", width=900)
    f.add(f'<path d="M450,230 L385,400 L515,400 Z" fill="#adb5bd" stroke="{INK}" stroke-width="5"/>')
    f.line(120, 230, 780, 230, INK, 14)
    for x, name, col in ((200, "For", BLUE), (700, "Against", SUN)):
        box(f, x - 130, 90, 260, 130, "none", col, 7); word(f, x, 155, name, 48, col, 250, 80)
    tex(f, 450, 90, "?", 100, INK, 100, 120)
    return f.svg()


def money():
    f = Fig("fy14db-kv-mn", 420, "A bar for all private fusion company funding of 14.24 billion dollars, and a question mark for the public part.", width=900)
    box(f, 60, 70, 780, 90, BLUE, BLUE, 4, 10)
    word(f, 450, 40, "raised in total", 40, INK, 500, 50)
    tex(f, 450, 200, r"14.24\ \text{billion USD}", 46, BLUE, 600, 70)
    box(f, 60, 290, 780, 90, "none", "#868e96", 5, 10)
    word(f, 340, 335, "public money:", 44, INK, 380, 70)
    tex(f, 660, 335, "?", 80, INK, 100, 90)
    return f.svg()


def origin():
    f = Fig("fy14db-kv-or", 420, "A company building with a question mark showing where it came from.", width=900)
    box(f, 560, 120, 280, 260, "none", BLUE, 7)
    for x in (600, 690, 780):
        for y in (160, 240):
            box(f, x - 25, y, 50, 45, "#d0ebff", INK, 3, 4)
    word(f, 700, 340, "company", 44, BLUE, 260, 60)
    box(f, 60, 120, 280, 260, "none", "#868e96", 6)
    tex(f, 200, 250, "?", 120, INK, 160, 160)
    arrow(f, 370, 250, 535, 250, INK, 9, 34)
    return f.svg()


def gain():
    f = Fig("fy14db-kv-gn", 330, "Electricity of about 300 megajoules drives the lasers, 2.05 megajoules of laser light hits the target and 3.15 megajoules of fusion energy comes out.", width=1100)
    for x, top, val, col in ((150, "electricity", r"\approx 300\ \text{MJ}", INK), (550, "laser light", r"2.05\ \text{MJ}", VIOLET), (950, "fusion", r"3.15\ \text{MJ}", RED)):
        box(f, x - 140, 60, 280, 200, "none", col, 6)
        word(f, x, 120, top, 44, col, 270, 60); tex(f, x, 200, val, 44, INK, 270, 70)
    arrow(f, 305, 160, 395, 160, INK, 9, 30); arrow(f, 705, 160, 795, 160, INK, 9, 30)
    return f.svg()


def cost():
    f = Fig("fy14db-kv-co", 380, "Bar chart of ITER cost estimates: 5.9 billion euros for construction in 2006 and 18 to 22 billion euros for construction and operation in later estimates.", width=1100)
    X = lambda v: 400 + v * 24
    for y, name, v in ((80, "2006: build", 5.9), (230, "later: build and run", 18)):
        word(f, 190, y, name, 36, INK, 390, 60)
        f.add(f'<rect x="{X(0)}" y="{y - 32}" width="{v * 24}" height="64" fill="{BLUE}"/>')
    f.add(f'<rect x="{X(18)}" y="198" width="{4 * 24}" height="64" fill="#a5d8ff"/>')
    tex(f, X(5.9) + 70, 80, "5.9", 40, INK, 110, 60)
    tex(f, X(22) + 90, 230, r"18\text{–}22", 40, INK, 150, 60)
    f.line(X(0), 20, X(0), 300, INK, 4)
    word(f, X(11), 345, "billion euros", 36, INK, 400, 50)
    return f.svg()


def climate():
    f = Fig("fy14db-kv-cl", 330, "Time line: 2030 emissions down about 45 per cent from 2010, 2040 the STEP prototype's first operations target, 2050 net zero.", width=1100)
    f.line(60, 170, 1040, 170, INK, 7)
    for x, year, text, col, up in ((200, "2030", r"emissions −45 \%", GREEN, True), (550, "2040", "STEP target", VIOLET, False), (900, "2050", "net zero", GREEN, True)):
        f.circle(x, 170, 16, col)
        tex(f, x, 225 if up else 115, year, 44, col, 160, 60)
        word(f, x, 95 if up else 275, text, 38, INK, 330, 60)
    return f.svg()


FIGURES = {"hero": hero, "motion": motion, "money": money, "origin": origin, "gain": gain, "cost": cost, "climate": climate, "vessel": k.vessel,
           "kinds": k.FIGURES["kinds"],
           "parts": cards("fy14db-kv-pa", "A debate argument has a claim, evidence and reasoning.",
                          [("claim", "what", "you say"), ("evidence", "fact, source", "and date"), ("reasoning", "why it", "supports")], bw=280, bh=240),
           "order": table("fy14db-kv-od", "The order of the debate.", ["step", "who", "time"],
                          [["vote 1", "audience", "1 min"], ["opening", "for, against", "2 min"], ["rebuttal", "against, for", "2 min"], ["open floor", "judges ask", "5 min"],
                           ["fact check", "checkers", "2 min"], ["closing", "against, for", "90 s"], ["vote 2, scores", "all", "2 min"]], [330, 330, 180], size=36, rh=66),
           "score": table("fy14db-kv-sc", "Judges' criteria, each from 0 to 3 points.", ["criterion", "look for"],
                          [["evidence", "two cards, dated"], ["accuracy", "result, plan, claim"], ["reasoning", "other side answered"], ["language", "clear and polite"]], [260, 440]),
           "roles": table("fy14db-kv-ro", "Roles of the debate.", ["role", "who", "task"],
                          [["chair", "1", "opens, keeps time"], ["for", "3", "argues for"], ["against", "3", "argues against"], ["checkers", "2", "check numbers"], ["judges", "rest", "score, vote"]], [240, 110, 430], rh=76)}
