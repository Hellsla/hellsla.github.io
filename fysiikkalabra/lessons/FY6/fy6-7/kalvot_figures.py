"""Figures only the lesson slides use (scripts/oppituntikalvot.py, "kalvo/<name>") for fy6-7: simple drawings of the
devices the lesson text names. The electricity meter and the clock are the page figures' own (figures.py)."""
import re
import math
import pathlib
import importlib.util
import figlib
from figlib import Fig, Axes, fi, INK, MUTED, WHITE, ALUMINIUM, METAL_EDGE, IRON, HEAT, HEAT_LIGHT, HOT, COLD_LIGHT, COLD, \
    GOOD_LIGHT, SAND, SAND_LIGHT, PAPER, n

def nobg(svg):
    """The figure without the wall or paper painted behind it: the slide's own colour shows (teacher B 825)."""
    svg, k = re.subn(r'<rect x="0" y="(?:0|-\d+)" width="(?:600|1200)" height="(?:[2-9]\d\d|1[5-9]\d|\d{4})"[^>]*/>', "", svg)
    assert k, "no background found"
    return svg



def _page():
    spec = importlib.util.spec_from_file_location("fy67_page_figures", pathlib.Path(__file__).with_name("figures.py"))
    page = importlib.util.module_from_spec(spec); spec.loader.exec_module(page)
    return page


# --- the devices, each drawn around its centre ---------------------------------------------------------------------
def kettle(f, cx, cy, s=1.0):
    P = lambda x, y: f"{n(cx + x * s)},{n(cy + y * s)}"
    f.path(f"M{P(48, -40)} C{P(98, -34)} {P(92, 40)} {P(52, 46)}", "none", INK, 12 * s)
    f.path(f"M{P(-46, -30)} L{P(-86, -56)} L{P(-52, 4)} Z", ALUMINIUM, INK, 3)
    f.path(f"M{P(-58, 68)} L{P(-46, -48)} Q{P(0, -68)} {P(50, -48)} L{P(62, 68)} Z", ALUMINIUM, INK, 4)
    f.rect(cx - 16 * s, cy - 76 * s, 32 * s, 16 * s, INK, None, 0, 5)
    f.rect(cx - 72 * s, cy + 68 * s, 146 * s, 18 * s, INK, None, 0, 6)
    f.circle(cx + 36 * s, cy + 46 * s, 8 * s, HOT)


def fridge(f, cx, cy, s=1.0):
    x, y, w, h = cx - 55 * s, cy - 100 * s, 110 * s, 200 * s
    f.rect(x, y, w, h, WHITE, INK, 4, 12)
    f.line(x, y + 68 * s, x + w, y + 68 * s, INK, 4)
    f.rect(x + 14 * s, y + 22 * s, 10 * s, 32 * s, METAL_EDGE, None, 0, 4)
    f.rect(x + 14 * s, y + 88 * s, 10 * s, 60 * s, METAL_EDGE, None, 0, 4)


def tv(f, cx, cy, s=1.0):
    f.rect(cx - 85 * s, cy - 60 * s, 170 * s, 108 * s, INK, None, 0, 8)
    f.rect(cx - 75 * s, cy - 50 * s, 150 * s, 88 * s, COLD_LIGHT, None, 0, 3)
    f.rect(cx - 12 * s, cy + 48 * s, 24 * s, 20 * s, INK)
    f.rect(cx - 48 * s, cy + 66 * s, 96 * s, 10 * s, INK, None, 0, 4)


def bulb(f, cx, cy, s=1.0, glow=True):
    if glow: f.circle(cx, cy - 20 * s, 62 * s, HEAT_LIGHT)
    f.circle(cx, cy - 20 * s, 42 * s, WHITE, INK, 4)
    f.rect(cx - 22 * s, cy + 20 * s, 44 * s, 36 * s, METAL_EDGE, INK, 3, 5)
    for k in (1, 2): f.line(cx - 22 * s, cy + (20 + 12 * k) * s, cx + 22 * s, cy + (20 + 12 * k) * s, INK, 2.5)


def stove(f, cx, cy, s=1.0):
    """An electric sauna heater with its stones."""
    f.rect(cx - 70 * s, cy - 10 * s, 140 * s, 100 * s, IRON, INK, 4, 10)
    for k, (dx, dy, r) in enumerate([(-44, -20, 24), (0, -26, 27), (44, -20, 23), (-22, -52, 21), (24, -54, 22)]):
        f.circle(cx + dx * s, cy + dy * s, r * s, METAL_EDGE if k % 2 else ALUMINIUM, INK, 3)
    f.rect(cx - 50 * s, cy + 34 * s, 100 * s, 14 * s, HOT, None, 0, 5)


def switch_off(f, cx, cy, s=1.0):
    """A socket strip with its rocker switched off."""
    f.rect(cx - 100 * s, cy - 36 * s, 200 * s, 72 * s, WHITE, INK, 4, 16)
    for dx in (-60, -5):
        f.circle(cx + dx * s, cy, 22 * s, ALUMINIUM, INK, 3)
        for d in (-8, 8): f.circle(cx + (dx + d) * s, cy, 4 * s, INK)
    f.rect(cx + 34 * s, cy - 22 * s, 46 * s, 44 * s, HOT, INK, 3, 6)
    f.circle(cx + 57 * s, cy, 9 * s, "none", WHITE, 3)
    f.path(f"M{n(cx - 100 * s)},{n(cy)} q{n(-34 * s)},0 {n(-30 * s)},{n(60 * s)}", "none", INK, 7)


def _cord(f, pts):
    f.path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), "none", MUTED, 5, 'stroke-linejoin="round"')


# --- title: the home's devices on one electricity meter ------------------------------------------------------------
def title():
    page = _page()
    f = Fig("kal67-title", 520, "Sähkömittari keskellä, ja siihen on liitetty vedenkeitin, jääkaappi, televisio ja sähkökiuas.")
    f.rect(0, 0, 600, 520, PAPER, None, 0, 18)
    for x, y in ((120, 226), (480, 226), (120, 290), (480, 290)):   # from the disc's edge: the disc shows the slide
        _cord(f, [(x, y), (x, 260), (300, 260)])
    for x, y in ((120, 118), (480, 118), (120, 398), (480, 398)):
        f.circle(x, y, 108, "none", METAL_EDGE, 2)
    kettle(f, 120, 112, 0.95)
    fridge(f, 480, 118, 0.85)
    tv(f, 120, 392, 1.0)
    stove(f, 480, 398, 0.95)
    page.meter(f, 228, 165, 144, 190)
    return f.svg()


# --- prediction 1: four option cards without words -----------------------------------------------------------------
def _card(fid, label):
    return Fig(fid, 330, label, width=300)


def opt_kettle():
    f = _card("kal67-o1", "Vedenkeitin"); kettle(f, 150, 155, 1.35); return f.svg()


def opt_fridge():
    f = _card("kal67-o2", "Jääkaappi"); fridge(f, 150, 165, 1.4); return f.svg()


def opt_equal():
    f = _card("kal67-o3", "Vedenkeitin ja jääkaappi yhtä paljon")
    kettle(f, 150, 70, 0.75); fridge(f, 150, 262, 0.62)
    for y in (149, 175): f.line(115, y, 185, y, INK, 9)
    return f.svg()


def opt_unknown():
    f = _card("kal67-o4", "Vedenkeitintä ja jääkaappia ei voi verrata")
    kettle(f, 150, 70, 0.75); fridge(f, 150, 262, 0.62)
    f.path("M132,144 C132,126 170,126 170,144 C170,158 150,157 150,172", "none", INK, 8, 'stroke-linecap="round"')
    f.circle(150, 188, 6, INK)
    return f.svg()


# --- prediction 2: the four ways to save ---------------------------------------------------------------------------
def save_standby():
    f = _card("kal67-s1", "Televisio ja sen jatkojohto kytkimellä pois päältä")
    tv(f, 150, 100, 1.2); switch_off(f, 164, 250, 1.1); return f.svg()


def clock_part(f, cx, cy, r, turn):
    """A clock whose minute hand and arrow cover only the given part of one hour."""
    f.circle(cx, cy, r, WHITE, INK, 3)
    for k in range(12):
        b = k * math.pi / 6
        f.line(cx + (r - 12) * math.sin(b), cy - (r - 12) * math.cos(b), cx + (r - 4) * math.sin(b), cy - (r - 4) * math.cos(b), INK, 3 if k % 3 == 0 else 2)
    end = 2 * math.pi * turn
    f.line(cx, cy, cx + (r - 18) * math.sin(end), cy - (r - 18) * math.cos(end), INK, 4, cap="round")
    f.circle(cx, cy, 5, INK)
    R = r + 12
    pts = [(cx + R * math.sin(end * i / 30), cy - R * math.cos(end * i / 30)) for i in range(31)]
    f.add('<polyline points="' + " ".join(f"{x:g},{y:g}" for x, y in pts) + f'" fill="none" stroke="{COLD}" stroke-width="5"/>')


def save_kettle():
    page = _page()
    f = _card("kal67-s2", "Vedenkeitin ja kello")
    kettle(f, 150, 100, 1.1); clock_part(f, 150, 253, 54, 10 / 60); return f.svg()


def save_led():
    f = _card("kal67-s3", "Viisi lamppua")
    for x, y in ((60, 100), (150, 100), (240, 100), (105, 230), (195, 230)): bulb(f, x, y, 0.7)
    return f.svg()


def save_sauna():
    f = _card("kal67-s4", "Sähkökiuas")
    for x in (100, 150, 200):
        f.path(f"M{x},100 c-18,-20 18,-34 0,-56", "none", MUTED, 6, 'stroke-linecap="round"')
    stove(f, 150, 190, 1.55); return f.svg()


# --- the page's (t, P) graph drawn again with room for large labels -------------------------------------------------
def power_time():
    f = Fig("kal67-pt", 470, "Kuvaaja mittakaavassa: vedenkeittimen 2,0 kW ajan 0,10 h ja television 0,10 kW ajan 2,0 h. Kummankin pinta-ala on 0,20 kWh.", size=34)
    ax = Axes(f, (90, 400), (475, 90), x=(0, 2.25), y=(0, 2.25), xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1, 1.5, 2],
              xlabel=r"t\ (\text{h})", ylabel=r"P\ (\text{kW})", xfmt=lambda v: fi(v), yfmt=lambda v: fi(v))
    f.rect(ax.X(0), ax.Y(0.10), ax.X(2.0) - ax.X(0), ax.Y(0) - ax.Y(0.10), HEAT_LIGHT, INK, 2)
    f.rect(ax.X(0), ax.Y(2.0), ax.X(0.10) - ax.X(0), ax.Y(0) - ax.Y(2.0), HEAT, INK, 2)
    f.tex(ax.X(0.10) + 20, ax.Y(1.85), r"\text{vedenkeitin}", "start", INK, 34, 240)
    f.tex(ax.X(0.10) + 20, ax.Y(1.55), r"0{,}20\,\text{kWh}", "start", INK, 34, 240)
    f.tex(ax.X(1.25), ax.Y(0.75), r"\text{televisio}", "middle", INK, 34, 220)
    f.tex(ax.X(1.25), ax.Y(0.43), r"0{,}20\,\text{kWh}", "middle", INK, 34, 220)
    return f.svg()


# --- E = P t as a rectangle in a (t, P) graph ----------------------------------------------------------------------
def area():
    f = Fig("kal67-area", 420, "Kaavakuva: teho P pystyakselilla ja aika t vaaka-akselilla. Vakioteholla energia E on suorakulmion pinta-ala.", size=40)
    f.rect(100, 140, 360, 220, HEAT_LIGHT, INK, 3)
    f.arrow(100, 360, 540, 360, INK, 4, 20)
    f.arrow(100, 360, 100, 50, INK, 4, 20)
    f.tex(70, 140, "P", "end", INK, 44)
    f.line(88, 140, 100, 140, INK, 3)
    f.tex(460, 394, "t", "middle", INK, 44)
    f.tex(280, 250, "E = Pt", "middle", INK, 52, 240)
    return f.svg()


# --- the kettle in the socket --------------------------------------------------------------------------------------
def socket():
    f = Fig("kal67-socket", 420, "Vedenkeitin, jonka teho on 2000 wattia, on kytketty 230 voltin pistorasiaan.", size=36)
    kettle(f, 180, 190, 1.55)
    f.rect(428, 130, 130, 130, WHITE, INK, 4, 18)
    f.circle(493, 195, 46, ALUMINIUM, INK, 3)
    for dx in (-17, 17): f.circle(493 + dx, 195, 8, INK)
    f.path("M292,318 C360,340 380,250 452,205", "none", INK, 9)
    f.tex(180, 368, r"P = 2000\,\text{W}", "middle", INK, 36, 300)
    f.tex(493, 80, r"U = 230\,\text{V}", "middle", INK, 36, 210)
    return f.svg()


# --- sauna against television: the same 9,0 kWh --------------------------------------------------------------------
def sauna_tv():
    f = Fig("kal67-saunatv", 500, "Kiuas, jonka teho on 6,0 kW, käy 1,5 tuntia, ja televisio, jonka teho on 100 W, käy 90 tuntia: sama energia.", size=36)
    stove(f, 150, 140, 1.35)
    tv(f, 450, 145, 1.35)
    f.tex(150, 310, r"6{,}0\,\text{kW}", "middle", INK, 40, 240)
    f.tex(150, 362, r"1{,}5\,\text{h}", "middle", INK, 40, 200)
    f.tex(450, 310, r"100\,\text{W}", "middle", INK, 40, 240)
    f.tex(450, 362, r"90\,\text{h}", "middle", INK, 40, 200)
    f.line(40, 400, 560, 400, METAL_EDGE, 2)
    f.tex(300, 450, r"E = 9{,}0\,\text{kWh}", "middle", INK, 44, 360)
    return f.svg()


# --- the bill: two meter readings, no numbers ----------------------------------------------------------------------
def _once(svg):
    """The page's meter() writes its gradient on every call; with two meters in one drawing keep the first only."""
    seen = set()
    def one(m):
        if m[1] in seen: return ""
        seen.add(m[1]); return m[0]
    return re.sub(r'<(?:linear|radial)Gradient id="([^"]+)".*?</(?:linear|radial)Gradient>', one, svg, flags=re.S)


def readings():
    page = _page()
    f = Fig("kal67-read", 420, "Sähkömittari laskutuskauden alussa ja lopussa: kauden energia on lukemien erotus.", size=36)
    page.meter(f, 60, 90, 170, 224)
    page.meter(f, 370, 90, 170, 224)
    f.block_arrow(252, 200, 348, 200, HEAT, 20, 46, 34)
    f.tex(145, 52, r"\text{kauden alussa}", "middle", INK, 34, 280)
    f.tex(455, 52, r"\text{lopussa}", "middle", INK, 34, 200)
    f.tex(300, 376, r"E = \text{lukemien erotus}", "middle", INK, 38, 480)
    return _once(f.svg())


# --- the bathroom floor heating of the worked example --------------------------------------------------------------
def floor():
    f = Fig("kal67-floor", 420, "Kylpyhuoneen leikkauskuva: lattian sisällä kulkee lämmityskaapeli, ja lämpöä siirtyy lattiasta ylös.", size=36)
    f.rect(30, 30, 540, 250, COLD_LIGHT, None, 0, 10)
    for x in range(90, 570, 60): f.line(x, 30, x, 280, WHITE, 3)
    for y in range(90, 280, 60): f.line(30, y, 570, y, WHITE, 3)
    for x in (170, 300, 430): f.block_arrow(x, 262, x, 150, HEAT, 18, 46, 36)
    f.rect(30, 280, 540, 26, ALUMINIUM, INK, 3)
    f.rect(30, 306, 540, 80, SAND_LIGHT, INK, 3)
    for k in range(11):
        f.circle(72 + 45.6 * k, 332, 13, HOT, INK, 3)
    return f.svg()


# --- the unit mistake: kettle and its use time ----------------------------------------------------------------------
def kettle_time():
    page = _page()
    f = Fig("kal67-ktime", 420, "Vedenkeitin, jonka teho on 2000 wattia, on päällä 15 minuuttia.", size=40)
    kettle(f, 165, 185, 1.6)
    clock_part(f, 445, 185, 90, 15 / 60)
    f.tex(165, 374, r"2000\,\text{W}", "middle", INK, 40, 260)
    f.tex(445, 374, r"15\,\text{min}", "middle", INK, 40, 260)
    return f.svg()


# --- the exit questions --------------------------------------------------------------------------------------------
def lamp_meter():
    page = _page()
    f = Fig("kal67-exit", 420, "Lamppu ja sähkömittari.", size=36)
    bulb(f, 160, 200, 2.0)
    page.meter(f, 350, 90, 180, 240)
    return f.svg()

# English labels of these figures; the page's own strings come from the chapter's figures.json.
EN = {
    'Jääkaappi': 'Fridge',
    'Kaavakuva: teho P pystyakselilla ja aika t vaaka-akselilla. Vakioteholla energia E on suorakulmion pinta-ala.': 'Diagram: power P on the vertical axis and time t on the horizontal axis. At constant power the energy E is the area of a rectangle.',
    'Kiuas, jonka teho on 6,0 kW, käy 1,5 tuntia, ja televisio, jonka teho on 100 W, käy 90 tuntia: sama energia.': 'A sauna heater of 6.0 kW runs for 1.5 hours, and a television of 100 W runs for 90 hours: the same energy.',
    'Kuvaaja mittakaavassa: vedenkeittimen 2,0 kW ajan 0,10 h ja television 0,10 kW ajan 2,0 h. Kummankin pinta-ala on 0,20 kWh.': "Graph to scale: a kettle's 2.0 kW for 0.10 h and a television's 0.10 kW for 2.0 h. The area of each is 0.20 kWh.",
    'Kylpyhuoneen leikkauskuva: lattian sisällä kulkee lämmityskaapeli, ja lämpöä siirtyy lattiasta ylös.': 'Cross-section of a bathroom: a heating cable runs inside the floor, and heat is transferred upwards from the floor.',
    'Lamppu ja sähkömittari.': 'A lamp and an electricity meter.',
    'Sähkökiuas': 'Sauna heater',
    'Sähkömittari keskellä, ja siihen on liitetty vedenkeitin, jääkaappi, televisio ja sähkökiuas.': 'An electricity meter in the middle, with a kettle, a fridge, a television and a sauna heater connected to it.',
    'Sähkömittari laskutuskauden alussa ja lopussa: kauden energia on lukemien erotus.': 'An electricity meter at the start and at the end of a billing period: the energy of the period is the difference of the readings.',
    'Televisio ja sen jatkojohto kytkimellä pois päältä': 'Television and its extension cord switched off',
    'Vedenkeitin': 'Kettle',
    'Vedenkeitin ja jääkaappi yhtä paljon': 'Kettle and fridge equally',
    'Vedenkeitin ja kello': 'Kettle and clock',
    'Vedenkeitin, jonka teho on 2000 wattia, on kytketty 230 voltin pistorasiaan.': 'A kettle with a power of 2000 watts is connected to a 230-volt socket.',
    'Vedenkeitin, jonka teho on 2000 wattia, on päällä 15 minuuttia.': 'A kettle with a power of 2000 watts is on for 15 minutes.',
    'Vedenkeitintä ja jääkaappia ei voi verrata': 'Kettle and fridge cannot be compared',
    'Viisi lamppua': 'Five lamps',
    'kauden alussa': 'at the start',
    'lopussa': 'at the end',
    'lukemien erotus': 'reading difference',
}
if figlib.DECIMAL != "{,}":
    for k, v in EN.items(): figlib.TEXTS.setdefault(k, v)


FIGURES = {"title": title, "opt-kettle": opt_kettle, "opt-fridge": opt_fridge, "opt-equal": opt_equal, "opt-unknown": opt_unknown,
           "save-standby": save_standby, "save-kettle": save_kettle, "save-led": save_led, "save-sauna": save_sauna,
           "area": area, "power-time": power_time, "socket": socket, "sauna-tv": sauna_tv, "readings": readings, "floor": floor,
           "kettle-time": kettle_time, "lamp-meter": lamp_meter}

_title = FIGURES["title"]
FIGURES["title"] = lambda: nobg(_title())
