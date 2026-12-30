"""Pictures of the slide decks of the French chapter of FY14 (work queue 120.2): the pages' own opening pictures and small
drawings of the pages' own phrases. The four other French decks load this file for the helpers."""
import importlib.util, pathlib
from figlib import Fig, INK, MUTED, WHITE, COLD, GOOD, HOT, IRON, METAL_EDGE
import herolib as H

SUN, NIGHT, FADE = "#f59f00", "#364fc7", "#adb5bd"


def page_of(lid):
    spec = importlib.util.spec_from_file_location(f"{lid}_page_figures".replace("-", "_"), pathlib.Path(__file__).parent.parent / lid / "figures.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def nested(svg):
    """The page's opening picture as a drawing of the slide (its clip and gradients stay inside it)."""
    i = svg.index(">") + 1
    return svg[:i] + '<svg x="0" y="0" width="1200" height="600" viewBox="0 0 1200 600">' + svg[i:].replace("</svg>", "</svg></svg>")


def canvas(w, h, label):
    return Fig(f"fr{w}x{h}", h, label, width=w)


def tex(f, x, y, s, size=44, colour=INK, w=400, h=80):
    f.add(f'<foreignObject x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" '
          f'style="display:flex;justify-content:center;align-items:center;height:100%;font-size:{size}px;color:{colour};white-space:nowrap">${s}$</div></foreignObject>')


def word(f, x, y, s, size=44, colour=INK, w=400, h=80, bold=False):
    tex(f, x, y, (r"\textbf{" if bold else r"\text{") + s + "}", size, colour, w, h)


def box(f, x, y, w, h, fill="none", edge=INK, sw=4, r=18):
    f.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{sw}"/>')


def bubble(f, x, y, w, h, tail, colour, lines, size=44):
    tx, ty = tail
    bx = min(max(tx, x + 50), x + w - 50)
    up = ty < y
    base = y if up else y + h
    box(f, x, y, w, h, WHITE, colour, 4)
    f.add(f'<path d="M{bx - 18},{base} L{tx},{ty} L{bx + 18},{base}" fill="{WHITE}" stroke="{colour}" stroke-width="4" stroke-linejoin="round"/>')
    f.line(bx - 16, base, bx + 16, base, WHITE, 6)
    for i, s in enumerate(lines):
        word(f, x + w / 2, y + h / 2 + (i - (len(lines) - 1) / 2) * size * 1.3, s, size, INK, w, size * 1.4)


def table(label, rows, widths, head=None, size=44, rh=92, colours=None):
    def draw():
        w = sum(widths); n = len(rows) + (1 if head else 0); h = rh * n + 8
        f = canvas(w, h, label)
        y = 4
        for i, r in enumerate(([head] if head else []) + rows):
            top = bool(head) and i == 0
            x = 0
            for j, (cw, s) in enumerate(zip(widths, r)):
                if s:
                    word(f, x + cw / 2, y + rh / 2, s, size, (colours[j] if colours else INK), cw, rh - 6, top)
                x += cw
            f.line(0, y + rh, w, y + rh, INK if top else METAL_EDGE, 4 if top else 2)
            y += rh
        return f.svg()
    return draw


def silent(label, words, size=84, w=700, rh=150):
    """Words as written, their silent letters grey, and the sound beside: words = [(heard, silent, sound)]."""
    def draw():
        f = canvas(w, rh * len(words), label)
        for i, (a, b, say) in enumerate(words):
            y = rh * i + rh / 2
            tex(f, w * .3, y, r"\text{" + a + r"}\textcolor{" + FADE + r"}{\text{" + b + "}}", size, INK, w * .6, rh)
            word(f, w * .8, y, say, size * .7, COLD, w * .4, rh)
        return f.svg()
    return draw


# ---- the pictures of this deck ----
def hero():
    return nested(page_of("fy14-fr-bonjour").FIGURES["hero"]())


def who():
    f = canvas(700, 700, "Two drawings. Above: one person greeting a friend, with the word tu. Below: one person facing a group of three, with the word vous.")
    H.person(f, 170, 310, shirt=COLD, trousers=INK, sc=.9); H.person(f, 320, 310, shirt=COLD, trousers=INK, sc=.9)
    word(f, 540, 160, "tu", 90, COLD, 260, 130, True)
    f.line(20, 342, 680, 342, METAL_EDGE, 3)
    H.person(f, 50, 690, shirt=GOOD, trousers=IRON, sc=.9)
    for x in (172, 272, 372):
        H.person(f, x, 690, shirt=HOT, trousers=IRON, sc=.9)
    word(f, 570, 540, "vous", 80, HOT, 220, 130, True)
    return f.svg()


def greetings():
    f = canvas(700, 660, "Three cards: a sun for bonjour, a moon for bonsoir and two friends for salut.")
    for i, (name, colour) in enumerate((("Bonjour", SUN), ("Bonsoir", NIGHT), ("Salut", GOOD))):
        y = 20 + i * 214
        box(f, 10, y, 680, 196, "none", colour, 5)
        word(f, 460, y + 98, name, 80, INK, 420, 120, True)
    f.circle(130, 118, 46, SUN)
    for k in range(8):
        import math
        a = k * math.pi / 4
        f.line(130 + 60 * math.cos(a), 118 + 60 * math.sin(a), 130 + 80 * math.cos(a), 118 + 80 * math.sin(a), SUN, 8)
    f.path("M160,270 a62,62 0 1 0 0,124 a46,62 0 0 1 0,-124 Z", NIGHT)
    H.person(f, 95, 620, shirt=COLD, trousers=INK, sc=.52); H.person(f, 170, 620, shirt=HOT, trousers=INK, sc=.52)
    return f.svg()


def change():
    f = canvas(700, 620, "A student with a backpack and an engineer with a staff badge, as in the page's picture. The engineer asks in a speech bubble: On peut se tutoyer ?")
    f.rect(122, 350, 40, 104, IRON, INK, 2, 10)          # the student's backpack
    H.person(f, 190, 610, shirt=COLD, trousers=INK, sc=1.15); H.person(f, 500, 610, shirt=GOOD, trousers=IRON, sc=1.15)
    f.rect(516, 382, 26, 34, WHITE, INK, 2, 3)           # the engineer's staff badge
    bubble(f, 80, 30, 540, 140, (490, 218), INK, ["On peut se tutoyer ?"], 46)
    return f.svg()


def silent_words():
    return silent("Four French words with their silent letters in grey and the sound beside each: salut sa-LY, vous VU, français frã-SÈ, appelles a-PEL.",
                  [("salu", "t", "sa-LY"), ("vou", "s", "VU"), ("françai", "s", "frã-SÈ"), ("appel", "les", "a-PEL")])()


def finland():
    f = canvas(1200, 300, "finlandais with a grey silent s, and finlandaise with a coloured s that sounds like z and a grey silent e.")
    tex(f, 300, 100, r"\text{finlandai}\textcolor{" + FADE + r"}{\text{s}}", 90, INK, 560, 140)
    tex(f, 900, 100, r"\text{finlandai}\textcolor{#e03131}{\textbf{s}}\textcolor{" + FADE + r"}{\text{e}}", 90, INK, 560, 140)
    word(f, 300, 230, "s is silent", 52, MUTED, 560)
    word(f, 900, 230, "s is heard: z", 52, "#e03131", 560)
    f.line(600, 40, 600, 270, METAL_EDGE, 3)
    return f.svg()


def nasal():
    f = canvas(700, 420, "bon-ŽUR with a clear n crossed out, and below it bõ-ŽUR with a nasal vowel.")
    word(f, 350, 110, "bon-ŽUR", 100, FADE, 660, 150)
    f.line(160, 112, 540, 112, "#e03131", 10)
    word(f, 350, 300, "bõ-ŽUR", 120, GOOD, 660, 170, True)
    return f.svg()


def liaison():
    f = canvas(700, 540, "vous êtes and vous habitez with an arc from the s to the next word, and their sounds vu-ZÈT and vu-za-bi-TE.")
    for y, a, b, say, x0, x1 in ((90, "vous", "êtes", "vu-ZÈT", 296, 406), (350, "vous", "habitez", "vu-za-bi-TE", 232, 344)):
        word(f, 350, y, a + r"\quad " + b, 90, INK, 680, 130)
        f.add(f'<path d="M{x0},{y + 42} Q{(x0 + x1) / 2},{y + 92} {x1},{y + 42}" fill="none" stroke="#e03131" stroke-width="8" stroke-linecap="round"/>')
        word(f, 350, y + 132, say, 60, COLD, 660)
    return f.svg()


ask = table("The questions with tu and with vous side by side.",
            [["Comment tu t'appelles ?", "Comment vous appelez-vous ?"], ["Comment ça va ?", "Comment allez-vous ?"], ["Tu viens d'où ?", "D'où venez-vous ?"],
             ["Tu habites où ?", "Où habitez-vous ?"], ["Tu parles anglais ?", "Parlez-vous anglais ?"]],
            [560, 640], head=["tu", "vous"], size=44, rh=82, colours=[COLD, HOT])

finnish = table("French letters and the Finnish sounds they are close to: u is the Finnish y, ou the Finnish u, eu close to ö, é a clear e.",
                [["u", "salut", "y"], ["ou", "vous", "u"], ["eu", "un peu", "ö"], ["é", "enchanté", "e"]], [200, 320, 180], size=64, rh=120, colours=[HOT, INK, COLD])


FIGURES = {"hero": hero, "who": who, "greetings": greetings, "change": change, "silent": silent_words, "finland": finland,
           "nasal": nasal, "liaison": liaison, "ask": ask, "finnish": finnish}
