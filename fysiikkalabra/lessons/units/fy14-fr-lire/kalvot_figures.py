"""Pictures of the slide deck of fy14-fr-lire (work queue 120.2): the page's own pictures and drawings of its phrases."""
import base64, importlib.util, math, pathlib

_s = importlib.util.spec_from_file_location("fy14_fr_lire_fr", pathlib.Path(__file__).parent.parent / "fy14-fr-bonjour" / "kalvot_figures.py")
fr = importlib.util.module_from_spec(_s); _s.loader.exec_module(fr)
page = fr.page_of("fy14-fr-lire")
canvas, word, box, bubble, table, nested, H = fr.canvas, fr.word, fr.box, fr.bubble, fr.table, fr.nested, fr.H
INK, MUTED, WHITE, COLD, GOOD, HOT, IRON, METAL = fr.INK, fr.MUTED, fr.WHITE, fr.COLD, fr.GOOD, fr.HOT, fr.IRON, fr.METAL_EDGE


def hero():
    return nested(page.FIGURES["hero"]())


def photo(name, label, w, h):
    def draw():
        data = base64.b64encode((pathlib.Path(__file__).resolve().parents[3] / f"assets/units/fy14/pics/{name}.jpg").read_bytes()).decode()
        return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><image href="data:image/jpeg;base64,{data}" width="{w}" height="{h}"/></svg>'
    return draw



chain = table("The word engineer from French through Swedish to Finnish: ingénieur, ingenjör, insinööri.",
              [["ingénieur", "ingenjör", "insinööri"]], [420, 380, 380], head=["français", "svenska", "suomi"], size=60, rh=120, colours=[COLD, HOT, GOOD])
endings = table("French word endings and their English partners: -ité is -ity, -ique is -ic, -eur is -or, -ment is -ly.",
                [["électric-ité", "-ité", "-ity"], ["scientif-ique", "-ique", "-ic"], ["réact-eur", "-eur", "-or"], ["seule-ment", "-ment", "-ly"]],
                [460, 260, 220], size=58, rh=118, colours=[INK, COLD, HOT])


def members():
    f = canvas(1200, 260, "ITER's power goal: 500 megawatts of fusion power with only 50 megawatts of heating.")
    box(f, 20, 70, 280, 120, "none", COLD, 8); word(f, 160, 130, "50 MW", 54, COLD, 280, 80, True)
    f.line(330, 130, 520, 130, INK, 12); f.path("M560,130 L510,100 L510,160 Z", INK)
    box(f, 590, 20, 560, 220, "none", HOT, 8); word(f, 870, 130, "500 MW", 110, HOT, 540, 150, True)
    word(f, 440, 190, "ITER", 50, MUTED, 220, 70)
    return f.svg()


FIGURES = {"hero": hero, "chain": chain, "endings": endings, "power": members}
