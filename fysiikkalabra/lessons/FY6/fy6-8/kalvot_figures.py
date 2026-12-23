"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). The circuit symbols (wire, cell,
resistor, meter, terminals, outline, current arrowhead) and the colours are those of the page's figures.py."""
import re
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, INK, MUTED, WHITE, RULE

_spec = importlib.util.spec_from_file_location("fy68_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)
CUR, POT = P.CUR, P.POT


def crop(svg, x, y, w, h):
    """The same drawing with less empty paper around it, so it stands larger on the slide."""
    return re.sub(r'viewBox="[^"]*"', f'viewBox="{x} {y} {w} {h}"', svg, count=1)


def step(f, key, draw):
    """Draw inside a group that appears as one step of the slide."""
    f.add(f'<g class="f" data-f="{key}">'); draw(); f.add("</g>")


def fig(fid, h, label, size=34):
    f = Fig(fid, h, label, size=size)
    f.wcover = 10
    return f


TOP, BOT, XI, XT = 100, 370, 110, 230


def battery(f, labels=True, name=True):
    """The page's model of a battery, larger: E and R_s in series inside a dashed outline, terminals on the right."""
    P.outline(f, 20, 66, 216, 338)
    if name: f.tex(128, 34, r"\text{paristo}", "middle", w=160)
    P.wire(f, (XT, TOP), (XI, TOP), (XI, 143))
    P.cell(f, XI, 150, 14, 30)
    P.wire(f, (XI, 157), (XI, 240))
    P.resistor(f, XI, 280, True, length=80, width=32)
    P.wire(f, (XI, 320), (XI, BOT), (XT, BOT))
    P.terminal(f, XT, TOP); P.terminal(f, XT, BOT)
    f.tex(XI - 46, 130, "+", "middle", w=28); f.tex(XI - 46, 172, "-", "middle", w=28)
    if labels:
        f.tex(XI + 42, 150, "E", "start", w=36)
        f.tex(XI + 30, 280, r"R_\text{s}", "start", w=60)


def load(f, x=520):
    P.wire(f, (XT, TOP), (x, TOP), (x, BOT), (XT, BOT))
    P.resistor(f, x, (TOP + BOT) / 2, True, length=80, width=32)
    f.tex(x + 28, (TOP + BOT) / 2, "R", "start", w=36)


def voltmeter(f, x=370, label=True):
    mid = (TOP + BOT) / 2
    P.node(f, x, TOP); P.node(f, x, BOT)
    P.wire(f, (x, TOP), (x, mid - 28)); P.wire(f, (x, mid + 28), (x, BOT))
    f.circle(x, mid, 28, WHITE, INK, 3)
    f.tex(x, mid, r"\text{V}", "middle", w=40)
    if label: f.tex(x + 40, mid, "U", "start", POT, w=36)


def title():
    f = fig("kal68-title", 440, "Pariston malli ja kuormitusvastus: virta I, sisäisen resistanssin jännite Rs I ja napajännite U.", 36)
    battery(f, name=False); load(f)
    P.terminal(f, XT, TOP); P.terminal(f, XT, BOT)
    step(f, "1", lambda: (P.head(f, 385, TOP, "r"), P.head(f, 385, BOT, "l"), f.tex(385, TOP - 40, "I", "middle", CUR, w=36)))
    step(f, "2", lambda: f.tex(XI + 30, 330, r"R_\text{s} I", "start", POT, w=90))
    def u():
        voltmeter(f, 340)
    step(f, "3", u)
    return crop(f.svg(), 0, 25, 600, 400)


def circuit():
    f = fig("kal68-circ", 440, "Kytkentäkaavio: pariston malli, kuormitusvastus R ja jännitemittari pariston navoissa; virta I kiertää silmukkaa.")
    battery(f); load(f); voltmeter(f, 355)
    P.head(f, 440, TOP, "r"); P.head(f, 440, BOT, "l")
    f.tex(440, TOP - 40, "I", "middle", CUR, w=36)
    return crop(f.svg(), 0, 0, 600, 425)


def open_meter():
    f = fig("kal68-open", 440, "Pariston napoihin on kytketty pelkkä jännitemittari; paristosta ei oteta virtaa.", 36)
    battery(f)
    P.wire(f, (XT, TOP), (380, TOP), (380, 207)); P.wire(f, (380, 263), (380, BOT), (XT, BOT))
    P.terminal(f, XT, TOP); P.terminal(f, XT, BOT)
    f.circle(380, 235, 28, WHITE, INK, 3); f.tex(380, 235, r"\text{V}", "middle", w=40)
    f.tex(430, 235, "U", "start", POT, w=40)
    return crop(f.svg(), 0, 0, 490, 425)


def short():
    f = fig("kal68-short", 440, "Oikosulku: pariston navat on yhdistetty johtimella. Virta on oikosulkuvirta.", 36)
    battery(f)
    P.wire(f, (XT, TOP), (380, TOP), (380, BOT), (XT, BOT))
    P.terminal(f, XT, TOP); P.terminal(f, XT, BOT)
    P.head(f, 380, 240, "d")
    f.tex(405, 240, r"I_\text{k}", "start", CUR, w=60)
    return crop(f.svg(), 0, 0, 490, 425)


def parallel():
    f = fig("kal68-par", 440, "Paristoon on kytketty vastus 1,0 ohmia. Sen rinnalle on kytketty toinen samanlainen paristo, plusnapa plusnapaan ja miinusnapa miinusnapaan.", 36)
    P.boxed_cell(f, 120, 225)
    top, bot = 100, 350
    P.wire(f, (120, 175), (120, top), (530, top), (530, bot), (120, bot), (120, 275))
    P.resistor(f, 530, 225, True, length=80, width=32)
    f.tex(500, 225, r"1{,}0\,\Omega", "end", w=130)
    def second():
        P.wire(f, (300, 175), (300, top)); P.wire(f, (300, 275), (300, bot))
        P.node(f, 300, top); P.node(f, 300, bot)
        P.boxed_cell(f, 300, 225)
    second()
    return crop(f.svg(), 60, 75, 525, 300)


def _opt(key):
    """One graph of the prediction: the page's four shapes (figures.py OPT_SHAPES), large labels, no numbers."""
    desc, fn = P.OPT_SHAPES[key]
    f = fig("kal68-opt-" + key, 520, "Napajännite U virran I funktiona: pisteet " + desc + ".", 72)
    X = lambda i: 90 + i / 2.3 * 420
    Y = lambda u: 450 - u / 1.8 * 360
    f.arrow(90, 450, 550, 450, INK, 5, 24); f.arrow(90, 450, 90, 40, INK, 5, 24)
    f.tex(45, 70, "U", "middle", w=60); f.tex(560, 410, "I", "middle", w=50)
    pts = [(X(i), Y(fn(i))) for i in P.OPT_I]
    f.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), "none", POT, 5)
    for x, y in pts:
        f.circle(x, y, 13, INK)
    return crop(f.svg(), 5, 20, 595, 470)


def car():
    f = fig("kal68-car", 440, "Auton akun malli, jonka napoihin on kytketty rinnan ajovalo ja käynnistysmoottori; moottorin haarassa on suljettu kytkin.", 34)
    battery(f, name=False)
    f.tex(128, 34, r"\text{akku}", "middle", w=120)
    P.wire(f, (XT, TOP), (520, TOP), (520, BOT), (XT, BOT))
    P.wire(f, (340, TOP), (340, 207)); P.wire(f, (340, 263), (340, BOT))
    P.node(f, 340, TOP); P.node(f, 340, BOT)
    P.terminal(f, XT, TOP); P.terminal(f, XT, BOT)
    f.circle(340, 235, 28, WHITE, INK, 3)
    f.line(320, 215, 360, 255, INK, 3); f.line(320, 255, 360, 215, INK, 3)
    f.tex(340, 440, r"\text{ajovalo}", "middle", w=170)
    f.circle(520, 290, 30, WHITE, INK, 3); f.tex(520, 290, r"\text{M}", "middle", w=44)
    f.rect(504, 160, 32, 56, WHITE)
    P.node(f, 520, 164); P.node(f, 520, 214)
    f.line(520, 214, 520, 164, INK, 3)
    f.tex(520, 440, r"\text{moottori}", "middle", w=190)
    return crop(f.svg(), 0, 0, 620, 465)

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Auton akun malli, jonka napoihin on kytketty rinnan ajovalo ja käynnistysmoottori; moottorin haarassa on suljettu kytkin.': 'A model of a car battery with a headlight and a starter motor connected in parallel to its terminals; there is a closed switch in the motor branch.',
    'Kytkentäkaavio: pariston malli, kuormitusvastus R ja jännitemittari pariston navoissa; virta I kiertää silmukkaa.': 'Circuit diagram: the battery model, a load resistor R and a voltmeter across the battery terminals; the current I goes round the loop.',
    'Napajännite U virran I funktiona: pisteet käyrällä, joka laskee ensin hitaasti ja sitten yhä jyrkemmin, ja pisteet päättyvät äkkiä suurimman virran kohdalla.': 'Terminal voltage U as a function of current I: points on a curve that first falls slowly and then ever more steeply, and the points end abruptly at the maximum current.',
    'Napajännite U virran I funktiona: pisteet nousevalla suoralla, napajännite kasvaa virran kasvaessa.': 'Terminal voltage U as a function of current I: points on a rising straight line, the terminal voltage grows as the current grows.',
    'Napajännite U virran I funktiona: pisteet tasaisesti laskevalla suoralla, napajännite pienenee saman verran jokaista virran lisäampeeria kohti.': 'Terminal voltage U as a function of current I: points on a steadily falling straight line, the terminal voltage decreases by the same amount for each additional ampere of current.',
    'Napajännite U virran I funktiona: pisteet tasaisesti vaakasuoralla suoralla, napajännite ei muutu virran kasvaessa.': 'Terminal voltage U as a function of current I: points evenly on a horizontal line, the terminal voltage does not change as the current grows.',
    'Oikosulku: pariston navat on yhdistetty johtimella. Virta on oikosulkuvirta.': 'Short circuit: the battery terminals are joined by a wire. The current is the short-circuit current.',
    'Pariston malli ja kuormitusvastus: virta I, sisäisen resistanssin jännite Rs I ja napajännite U.': 'The battery model and a load resistor: current I, the voltage Rs I across the internal resistance and the terminal voltage U.',
    'Pariston napoihin on kytketty pelkkä jännitemittari; paristosta ei oteta virtaa.': 'Only a voltmeter is connected to the battery terminals; no current is drawn from the battery.',
    'Paristoon on kytketty vastus 1,0 ohmia. Sen rinnalle on kytketty toinen samanlainen paristo, plusnapa plusnapaan ja miinusnapa miinusnapaan.': 'A 1.0-ohm resistor is connected to a battery. A second similar battery is connected in parallel with it, positive terminal to positive and negative to negative.',
    'ajovalo': 'headlight',
    'akku': 'battery',
    'moottori': 'motor',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "circuit": circuit, "open": open_meter, "short": short, "parallel": parallel, "car": car,
           "opt-flat": lambda: _opt("flat"), "opt-line-down": lambda: _opt("line-down"), "opt-rise": lambda: _opt("rise"),
           "opt-cliff": lambda: _opt("cliff")}
