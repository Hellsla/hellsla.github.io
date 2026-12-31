"""Pictures of the slide deck of fy14-fr-nombres (work queue 120.2): the page's own pictures and drawings of its phrases."""
import base64, importlib.util, math, pathlib

_s = importlib.util.spec_from_file_location("fy14_fr_nombres_fr", pathlib.Path(__file__).parent.parent / "fy14-fr-bonjour" / "kalvot_figures.py")
fr = importlib.util.module_from_spec(_s); _s.loader.exec_module(fr)
page = fr.page_of("fy14-fr-nombres")
canvas, word, box, bubble, table, nested, H = fr.canvas, fr.word, fr.box, fr.bubble, fr.table, fr.nested, fr.H
INK, MUTED, WHITE, COLD, GOOD, HOT, IRON, METAL = fr.INK, fr.MUTED, fr.WHITE, fr.COLD, fr.GOOD, fr.HOT, fr.IRON, fr.METAL_EDGE


def hero():
    return nested(page.FIGURES["hero"]())


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw



small = table("The French numbers from 0 to 19 in words.",
              [["0 zéro", "5 cinq", "10 dix", "15 quinze"], ["1 un", "6 six", "11 onze", "16 seize"], ["2 deux", "7 sept", "12 douze", "17 dix-sept"],
               ["3 trois", "8 huit", "13 treize", "18 dix-huit"], ["4 quatre", "9 neuf", "14 quatorze", "19 dix-neuf"]], [270, 270, 330, 330], size=56, rh=112, colours=[INK, INK, COLD, HOT])
tens = table("The tens from 20 to 60: vingt, trente, quarante, cinquante, soixante, and 21 and 22: vingt et un, vingt-deux.",
             [["20 vingt", "21 vingt et un"], ["30 trente", "22 vingt-deux"], ["40 quarante", "35 trente-cinq"], ["50 cinquante", "61 soixante et un"], ["60 soixante", ""]],
             [500, 640], size=56, rh=108, colours=[INK, COLD])


def seventy():
    f = canvas(1200, 560, "The numbers 70, 75, 80, 81, 90 and 97 in French with their sums: for example 97 is quatre-vingt-dix-sept, four times twenty plus seventeen.")
    rows = (("70", "soixante-dix", r"60+10"), ("75", "soixante-quinze", r"60+15"), ("80", "quatre-vingts", r"4\cdot 20"),
            ("81", "quatre-vingt-un", r"4\cdot 20+1"), ("90", "quatre-vingt-dix", r"4\cdot 20+10"), ("97", "quatre-vingt-dix-sept", r"4\cdot 20+17"))
    for i, (num, name, how) in enumerate(rows):
        y = 45 + 92 * i
        word(f, 90, y, num, 56, COLD, 150, 80, True)
        word(f, 560, y, name, 56, INK, 700, 80)
        fr.tex(f, 1040, y, how, 50, HOT, 300, 80)
        f.line(10, y + 46, 1190, y + 46, METAL, 2)
    return f.svg()


def price():
    f = canvas(640, 560, "A price tag with 2,50 € and below it the words deux euros cinquante.")
    f.path("M60,60 H480 L610,190 L480,320 H60 Z", WHITE, INK, 8)
    f.circle(500, 190, 22, "none", INK, 6)
    word(f, 270, 190, "2,50 €", 100, HOT, 400, 180, True)
    word(f, 320, 420, "deux euros cinquante", 56, INK, 640, 90)
    return f.svg()


def liaisons():
    f = canvas(640, 720, "Liaison with euro: deux euros dö-zö-RO, trois euros trwa-zö-RO, six euros si-zö-RO, vingt euros vẽ-tö-RO.")
    for i, (a, say) in enumerate((("deux", "dö-zö-RO"), ("trois", "trwa-zö-RO"), ("six", "si-zö-RO"), ("vingt", "vẽ-tö-RO"))):
        y = 55 + 180 * i
        word(f, 320, y, a + r"\quad euros", 72, INK, 620, 100)
        x = {"deux": 295, "trois": 300, "six": 270, "vingt": 290}[a]
        f.add(f'<path d="M{x - 55},{y + 34} Q{x},{y + 76} {x + 55},{y + 34}" fill="none" stroke="{HOT}" stroke-width="7" stroke-linecap="round"/>')
        word(f, 320, y + 108, say, 50, COLD, 620, 70)
    return f.svg()


def zfig():
    f = canvas(640, 560, "deux euros with an arc and a z sound, and deux croissants with no link.")
    word(f, 320, 90, r"deux\quad euros", 76, INK, 620, 100)
    f.add(f'<path d="M240,124 Q295,170 350,124" fill="none" stroke="{HOT}" stroke-width="7" stroke-linecap="round"/>')
    word(f, 320, 210, "dö-zö-RO", 60, COLD, 620, 80)
    f.line(40, 290, 600, 290, METAL, 4)
    word(f, 320, 380, r"deux\quad croissants", 76, INK, 620, 100)
    word(f, 320, 480, "dö krwa-SÃ", 60, COLD, 620, 80)
    return f.svg()


FIGURES = {"z": zfig, "hero": hero, "small": small, "tens": tens, "seventy": seventy, "price": price, "liaisons": liaisons,
           "market": photo("french-market", "A busy outdoor market under plane trees, with stalls of fruit and vegetables under green and orange parasols.", 1262, 947)}
