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


def cups():
    f = canvas(1200, 420, "Four coffees: a small cup of black coffee, a coffee with milk, a coffee with a little milk foam and a longer, weaker coffee.")
    names = ("un café", "un café crème", "un café noisette", "un café allongé")
    for i, name in enumerate(names):
        cx = 150 + 300 * i
        tall = 180 if i in (1, 3) else 110
        top = 290 - tall
        fill = ("#5c3a21", "#c49a6c", "#7b5233", "#8a5a34")[i]
        f.path(f"M{cx - 80},{top} H{cx + 80} L{cx + 62},290 H{cx - 62} Z", WHITE, INK, 6)
        f.path(f"M{cx - 70},{top + 24} H{cx + 70} L{cx + 57},280 H{cx - 57} Z", fill)
        if i == 2: f.path(f"M{cx - 70},{top + 24} q70,-30 140,0 z", "#f1dfb5", INK, 3)
        f.path(f"M{cx + 76},{top + 30} q56,10 0,70", "none", INK, 8)
        f.line(cx - 110, 300, cx + 110, 300, INK, 8)
        word(f, cx, 370, name, 36, INK, 300, 70)
    return f.svg()


def talk():
    f = canvas(640, 620, "Two friends at a café table; one asks: Tu prends quoi ?")
    H.person(f, 150, 590, shirt=COLD, trousers=INK, sc=1.05); H.person(f, 490, 590, shirt=HOT, trousers=INK, sc=1.05)
    f.line(235, 450, 405, 450, INK, 14); f.line(320, 450, 320, 590, INK, 10)
    bubble(f, 70, 40, 440, 130, (170, 250), INK, ["Tu prends quoi ?"], 50)
    return f.svg()


def waiter():
    f = canvas(640, 620, "A waiter and a guest; the waiter asks: Vous avez choisi ?")
    H.person(f, 150, 600, shirt=COLD, trousers=INK, sc=1.1); H.person(f, 490, 600, shirt="#343a40", trousers=INK, sc=1.2)
    bubble(f, 100, 30, 500, 130, (480, 250), INK, ["Vous avez choisi ?"], 50)
    return f.svg()


FIGURES = {"hero": hero, "steps": steps, "cups": cups, "talk": talk, "waiter": waiter,
           "terrace": photo("paris-cafe", "People sitting at tables on a café terrace on a Paris street.", 1600, 1093)}
