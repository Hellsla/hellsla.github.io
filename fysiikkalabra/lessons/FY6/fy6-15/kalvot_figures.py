"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>"). Circuit symbols and colours are those of
this chapter's figures.py."""
import importlib.util
import pathlib
import re
import figlib
from figlib import Fig, INK, MUTED, WHITE, RULE_LIGHT, SAND, SAND_LIGHT, SAND_DARK, IRON, ALUMINIUM, HEAT, HOT, COLD, GOOD

_spec = importlib.util.spec_from_file_location("fy615_page_figures", pathlib.Path(__file__).with_name("figures.py"))
P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)

def nobg(svg):
    """The figure without the wall or paper painted behind it: the slide's own colour shows (teacher B 825)."""
    svg, k = re.subn(r'<rect x="0" y="(?:0|-\d+)" width="(?:600|1200)" height="(?:[2-9]\d\d|1[5-9]\d|\d{4})"[^>]*/>', "", svg)
    assert k, "no background found"
    return svg



def title():
    """The page's opening illustration cut to the group panel, the kettle and the coffee maker."""
    svg = P.hero()
    svg = re.sub(r'<line[^>]*x1="600"[^>]*/>|<path[^>]*d="M560,96[^>]*/>', "", svg)   # the lamp would be cut in half
    return svg.replace('viewBox="0 0 1200 600"', 'viewBox="0 30 620 560"', 1)


def limits():
    f = Fig("kal615-limits", 380, "Kaksi sulaketta: 10 ampeerin ryhmässä laitteiden yhteisteho saa olla enintään 2300 wattia ja "
            "16 ampeerin ryhmässä enintään 3680 wattia.", size=36)
    for y, a, p in ((100, "10", "2300"), (280, "16", "3680")):
        P.wire(f, [(30, y), (570, y)], 4)
        f.rect(230, y - 28, 140, 56, WHITE, INK, 4)
        f.line(230, y, 370, y, INK, 3)
        f.tex(300, y - 62, r"%s\,\text{A}" % a, "middle", INK, w=140)
        f.tex(300, y + 66, r"P \le %s\,\text{W}" % p, "middle", INK, w=320)
    return f.svg()


def cord():
    f = Fig("kal615-cord", 340, "Ryhmäjohdon johdin, jonka resistanssi on R: johdossa kulkee virta I ja johto lämpenee.", size=40)
    P.cable(f, [(40, 200), (560, 200)], P.PHASE, 34)
    for x in (170, 300, 430):
        f.add(f'<path d="M{x},158 c-18,-22 18,-30 0,-56 s14,-30 0,-48" fill="none" stroke="{HEAT}" stroke-width="7" stroke-linecap="round"/>')
    P.i_arrow(f, 230, 258, 370, 258)
    f.tex(400, 262, "I", "start", P.CURRENT, w=50)
    f.tex(300, 310, r"R", "middle", INK, w=60)
    return f.svg()


def _group(fid, label, solved):
    f = Fig(fid, 420, label, size=32)
    T, B = 120, 330
    P.wire(f, [(70, 195), (70, T), (470, T), (470, 200)])
    P.wire(f, [(70, 255), (70, B), (470, B), (470, 250)])
    P.wire(f, [(310, T), (310, 200)]); P.wire(f, [(310, 250), (310, B)])
    P.node(f, 310, T); P.node(f, 310, B)
    P.ac_source(f, 70, 225, 30)
    P.fuse(f, 180, T)
    f.tex(180, 76, r"10\,\text{A}", "middle", w=130)
    f.tex(92, 380, r"230\,\text{V}", "middle", w=140)
    P.resistor(f, 310, 225); P.resistor(f, 470, 225)
    f.tex(286, 225, r"1{,}6\,\text{kW}", "end", w=140)
    f.tex(492, 225, r"0{,}90\,\text{kW}", "start", w=150)
    if solved:
        P.i_arrow(f, 230, 92, 290, 92)
        f.tex(262, 56, "I", "middle", P.CURRENT, w=40)
        for x, lab in ((310, "I_1"), (470, "I_2")):
            P.i_arrow(f, x + 24, 132, x + 24, 182)
            f.tex(x + 36, 157, lab, "start", P.CURRENT, w=60)
    f.tex(310, 372, r"\text{silitysrauta}", "middle", w=200)
    f.tex(500, 372, r"\text{imuri}", "middle", w=110)
    svg = f.svg()
    return svg.replace('viewBox="0 0 600 420"', 'viewBox="0 20 660 390"')


def esim():
    return _group("kal615-esim", "Kytkentäkaavio: 10 ampeerin sulakkeen takana rinnan silitysrauta 1,6 kilowattia ja pölynimuri "
                  "0,90 kilowattia, jännite 230 volttia.", False)


def ratk():
    return _group("kal615-ratk", "Sama kytkentäkaavio, johon on merkitty kokonaisvirta I ja laitteiden virrat I1 ja I2.", True)


def boom():
    f = Fig("kal615-boom", 420, "Kaavakuva: nostokoneen puomi tuodaan lähelle paljasta suurjännitejohdinta, ja valokaari hyppää "
            "ilman kosketusta johtimesta puomiin.", size=34)
    f.rect(0, 370, 600, 50, SAND, None, 0)
    f.line(0, 370, 600, 370, INK, 3)
    f.rect(520, 40, 16, 330, IRON, INK, 2)
    f.line(30, 90, 520, 90, INK, 7)
    f.rect(60, 310, 130, 44, HEAT, INK, 3, rx=8)
    for x in (85, 165): f.circle(x, 356, 16, INK)
    P.wire(f, [(150, 310), (300, 140)], 14, IRON)
    P.spark(f, 312, 115, 26)
    f.tex(160, 46, r"\text{paljas johdin}", "middle", w=260)
    f.tex(355, 132, r"\text{valokaari}", "start", w=170)
    f.tex(250, 250, r"\text{puomi}", "start", w=130)
    return f.svg()


def bird():
    f = Fig("kal615-bird", 400, "Kaavakuva: lintu istuu paljaalla 20 kilovoltin johtimella, ja sen molemmat jalat ovat samalla "
            "johtimella lähekkäin.", size=36)
    f.line(0, 250, 600, 250, INK, 9)
    f.path("M225,160 Q245,95 315,110 Q340,70 375,92 L420,100 L378,114 Q385,185 305,200 Q260,206 240,190 L170,215 Z", COLD, INK, 4)
    f.circle(352, 94, 6, INK)
    for x in (270, 325): f.line(x, 198, x, 246, INK, 6)
    f.tex(470, 205, r"20\,\text{kV}", "middle", w=160)
    f.line(270, 280, 325, 280, INK, 3)
    f.line(270, 268, 270, 292, INK, 3); f.line(325, 268, 325, 292, INK, 3)
    f.tex(298, 325, r"\Delta V \approx 0", "middle", w=200)
    return f.svg()

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Kaavakuva: lintu istuu paljaalla 20 kilovoltin johtimella, ja sen molemmat jalat ovat samalla johtimella lähekkäin.': 'Diagram: a bird sits on a bare 20-kilovolt conductor, with both feet close together on the same conductor.',
    'Kaavakuva: nostokoneen puomi tuodaan lähelle paljasta suurjännitejohdinta, ja valokaari hyppää ilman kosketusta johtimesta puomiin.': 'Diagram: the boom of a crane is brought close to a bare high-voltage conductor, and an electric arc jumps from the conductor to the boom without contact.',
    'Kaksi sulaketta: 10 ampeerin ryhmässä laitteiden yhteisteho saa olla enintään 2300 wattia ja 16 ampeerin ryhmässä enintään 3680 wattia.': 'Two fuses: on a 10-ampere circuit the total power of the appliances may be at most 2300 watts, and on a 16-ampere circuit at most 3680 watts.',
    'Kytkentäkaavio: 10 ampeerin sulakkeen takana rinnan silitysrauta 1,6 kilowattia ja pölynimuri 0,90 kilowattia, jännite 230 volttia.': 'Circuit diagram: behind a 10-ampere fuse, an iron of 1.6 kilowatts and a vacuum cleaner of 0.90 kilowatts in parallel, voltage 230 volts.',
    'Ryhmäjohdon johdin, jonka resistanssi on R: johdossa kulkee virta I ja johto lämpenee.': 'A conductor of a branch circuit with resistance R: a current I flows in the cable and the cable warms up.',
    'Sama kytkentäkaavio, johon on merkitty kokonaisvirta I ja laitteiden virrat I1 ja I2.': 'The same circuit diagram, marked with the total current I and the appliance currents I1 and I2.',
    'imuri': 'vacuum',
    'paljas johdin': 'bare conductor',
    'puomi': 'boom',
    'silitysrauta': 'iron',
    'valokaari': 'arc',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "limits": limits, "cord": cord, "esim": esim, "ratk": ratk, "boom": boom, "bird": bird}

_title = FIGURES["title"]
FIGURES["title"] = lambda: nobg(_title())
FIGURES["hero"] = lambda: nobg(P.hero())
