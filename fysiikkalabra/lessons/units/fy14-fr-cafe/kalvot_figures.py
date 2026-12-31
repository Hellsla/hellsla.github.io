"""Pictures of the slide deck of fy14-fr-cafe (work queue 120.2): the page's own pictures and drawings of its phrases."""
import base64, importlib.util, math, pathlib

_s = importlib.util.spec_from_file_location("fy14_fr_cafe_fr", pathlib.Path(__file__).parent.parent / "fy14-fr-bonjour" / "kalvot_figures.py")
fr = importlib.util.module_from_spec(_s); _s.loader.exec_module(fr)
page = fr.page_of("fy14-fr-cafe")
canvas, word, box, bubble, table, nested, H = fr.canvas, fr.word, fr.box, fr.bubble, fr.table, fr.nested, fr.H
INK, MUTED, WHITE, COLD, GOOD, HOT, IRON, METAL = fr.INK, fr.MUTED, fr.WHITE, fr.COLD, fr.GOOD, fr.HOT, fr.IRON, fr.METAL_EDGE


def hero():
    return nested(page.FIGURES["hero"]())


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw



def steps():
    f = canvas(640, 660, "Five steps of a café visit in order: Bonjour, Je voudrais, C'est combien ?, L'addition, Merci.")
    for i, s in enumerate(("Bonjour", "Je voudrais …", "C'est combien ?", "L'addition", "Merci")):
        y = 10 + 130 * i
        colour = (GOOD, COLD, "#7048e8", HOT, "#f59f00")[i]
        box(f, 70, y, 560, 100, "none", colour, 6)
        f.circle(36, y + 50, 32, colour)
        word(f, 36, y + 50, str(i + 1), 40, WHITE, 60, 60, True)
        word(f, 350, y + 50, s, 56, INK, 540, 90)
        if i < 4: f.line(350, y + 102, 350, y + 128, METAL, 8)
    return f.svg()


def cup(i, name, label):
    def draw():
        f = canvas(360, 270, label)
        cx = 180
        tall = 160 if i in (1, 3) else 100
        top = 200 - tall
        fill = ("#5c3a21", "#c49a6c", "#7b5233", "#8a5a34")[i]
        f.path(f"M{cx - 70},{top + 10} H{cx + 70} L{cx + 54},200 H{cx - 54} Z", WHITE, INK, 5)
        f.path(f"M{cx - 61},{top + 30} H{cx + 61} L{cx + 50},191 H{cx - 50} Z", fill)
        if i == 2: f.path(f"M{cx - 61},{top + 30} q61,-26 122,0 z", "#f1dfb5", INK, 3)
        f.path(f"M{cx + 66},{top + 34} q48,8 0,58", "none", INK, 7)
        f.line(cx - 96, 208, cx + 96, 208, INK, 7)
        word(f, cx, 242, name, 34, INK, 340, 54, True)
        return f.svg()
    return draw


def talk():
    f = canvas(640, 620, "Two friends at a café table; one asks: Tu prends quoi ?")
    H.person(f, 150, 590, shirt=COLD, trousers=INK, sc=1.05); H.person(f, 490, 590, shirt=HOT, trousers=IRON, sc=1.05)
    f.line(235, 450, 405, 450, INK, 14); f.line(320, 450, 320, 590, INK, 10)
    bubble(f, 70, 40, 440, 130, (170, 250), INK, ["Tu prends quoi ?"], 50)
    return f.svg()


def waiter():
    f = canvas(640, 620, "A guest and a waiter in a white shirt and a long apron holding up a tray with two cups, as in the page's picture; the waiter asks: Vous avez choisi ?")
    H.person(f, 140, 600, shirt=COLD, trousers=INK, sc=1.0)
    # the page's waiter: white shirt, arms up, apron, tray (outlined, the slide is white behind)
    for sgn in (-1, 1):
        f.line(470 + sgn * 27, 357, 470 + sgn * 42, 258, INK, 31)
    H.person(f, 470, 600, shirt=WHITE, trousers=INK, sc=1.05, arms="up")
    f.path("M434,352 Q430,337 470,331 Q510,337 506,352 L506,453 H434 Z", "none", INK, 3)
    f.path("M438,442 H502 L498,600 H442 Z", INK)
    f.add(f'<ellipse cx="470" cy="247" rx="74" ry="11" fill="{METAL}" stroke="{INK}" stroke-width="3"/>')
    for x in (446, 494):
        f.path(f"M{x - 15},218 H{x + 15} L{x + 11},244 H{x - 11} Z", WHITE, INK, 3)
    bubble(f, 70, 30, 500, 130, (420, 222), INK, ["Vous avez choisi ?"], 50)
    return f.svg()


FIGURES = {"hero": hero, "steps": steps, "cup1": cup(0, "un café", "A small cup of black coffee."), "cup2": cup(1, "un café crème", "A tall cup of coffee with milk."),
           "cup3": cup(2, "un café noisette", "A small cup of coffee with a little milk foam."), "cup4": cup(3, "un café allongé", "A tall cup of weaker coffee."), "talk": talk, "waiter": waiter,
           "terrace": photo("paris-cafe", "People sitting at tables on a café terrace on a Paris street.", 1600, 1093)}
