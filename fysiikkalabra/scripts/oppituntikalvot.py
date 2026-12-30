"""Lesson slides for the teacher's own lessons (work queue 87.20): one deck per chapter, built from a small source file.

  python scripts/oppituntikalvot.py                    check every source file (nothing written)
  python scripts/oppituntikalvot.py --write DIR        write the decks into DIR/kalvot/ (build.py does this into site/);
                                                       DIR gets the shared files a deck needs when it does not have them
  python scripts/oppituntikalvot.py fy5-3 --write DIR  one chapter

Source: content/<lang>/<COURSE>/<id>/kalvot.json, for a FY9 unit content/<lang>/units/<id>/kalvot.json (the only hand-written file; the English
figure words are kalvot_figures.json beside it; structure in
docs/briefs/oppituntikalvot-2026-12-23.md). Figures: "fy5-3/tangent" is the chapter's own figure (lessons/<COURSE>/<id>/
figures.py, the same as on the page); "kalvo/x" is a figure of lessons/<COURSE>/<id>/kalvot_figures.py. A number that the
page computes is written {n:<key>:<significant figures>} and comes from lesson-answers.py, answers.py or the source's own
"calc" (name: expression), never typed. The engine is assets/shared/esitykset/kalvot.js (the presentations' own);
the decks are not in the presentations' catalogue, have no link on the site and carry noindex.
EN+FI (work queue 116.1): <id>-en-fi.html is generated from the two sources (kalvot_parit.py pairs them), never written.
EN+FI only (work queue 120): a deck whose page has no Finnish version holds its Finnish lines itself, in kalvot_fi.json beside
the English source (content/en/…, or jaksot/<unit>/kalvot/<id>/ for a unit of jaksot/, with its kalvot_figures.py there). Only
<id>-en-fi.html is written and the teacher's list does not name it."""
import ast, base64, contextlib, html, importlib.util, io, json, math, os, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(os.environ.get("FYSIIKKALABRA_ROOT") or HERE.parent)   # the same root as courses.py: a temporary root has its own lessons
sys.path.insert(0, str(HERE))
import courses, figlib, i18n, kalvot_parit as parit, kalvot_sanasto as sanasto

SRC = "kalvot.json"
OWN_FI = "kalvot_fi.json"               # the Finnish lines of a deck with no Finnish page (work queue 120)
ASSETS = ROOT / "assets/shared/oppituntikalvot"
OUT_DIR = "kalvot"
# the paper colours a drawing may lay under itself: the opening illustrations' own (figlib.PAPER), its near twin and the
# page's cream. On a slide that sheet is left out, so the picture stands on the slide's colour (B 825).
PAPERS = (figlib.PAPER.lower(), "#f6f1e3", "#f7f3ec")
# the boxes: (class, name by language, pen). Each has its own colour, border and icon, so they differ without colour too.
# The third value is the pencil's default (teacher 2026-12-23: not on every slide, one worked example's solution only):
# a slide's own "pen": true|false decides. "teoria" is a note that is not copied.
def _k(cls, fi, en, pen=False): return (cls, {"fi": fi, "en": en}, pen)
KINDS = {"title": _k("", "", ""), "kokeile": _k("kokeile", "Kokeile", "Try it"), "ennusta": _k("ennusta", "Ennusta", "Predict"), "pohdi": _k("ennusta", "Pohdi", "Think"),
         "muistiinpano": _k("muisti", "Muistiinpano", "Notes", True), "teoria": _k("muisti", "Teoria", "Theory"), "tilanne": _k("tilanne", "Tilanne", "Situation"),
         "esimerkki": _k("esim", "Esimerkki", "Example"), "ratkaisu": _k("ratk", "Ratkaisu", "Solution"),
         # work queue 118.1: the kinds of the renewed decks (docs/KALVOT_DESIGN_GUIDE.md)
         "ilmio": _k("ilmio", "Ilmiö", "Phenomenon"), "havainnoi": _k("havainnoi", "Havainnoi", "Observe"), "oivalla": _k("oivalla", "Oivalla", "Insight"),
         "vertaa": _k("vertaa", "Vertaa", "Compare"), "tulkitse": _k("tulkitse", "Tulkitse", "Read the graph"), "sovella": _k("sovella", "Sovella", "Apply")}
# a slide's own "layout" (opt-in; without it a slide is as before): "hero" one large picture under a short question, "compare"
# the blocks side by side (picture above its caption), "graph" the graph takes three quarters,
# "pick" large picture options, "side" a few large words beside a picture
LAYOUTS = ("hero", "compare", "graph", "pick", "side")
# the template's own words (teacher 2026-12-23, B 810: the slides in English too); a deck's "box" and texts are its own
WORDS = {"fi": {"pen": "Kirjoita vihkoon", "answer": "Vastaus", "sim": "Simulaatio", "sim_lower": "simulaatio", "decks": "oppituntikalvot", "index": "Oppituntikalvot",
                "noscript": "Simulaatiot ja kaavat vaativat JavaScriptin."},
         "en": {"pen": "Write it down", "answer": "Answer", "sim": "Simulation", "sim_lower": "simulation", "decks": "lesson slides", "index": "Lesson slides",
                "noscript": "The simulations and formulas need JavaScript."}}
LANGS = tuple(WORDS)
NOW = {"lang": "fi"}                     # the language of the deck being written
BI = "en-fi"                             # not a language: the two shown together, English first (work queue 116.1)
# the chapters whose EN+FI deck has been looked through; the list links EN+FI for these only (116.3 adds the rest)
BILINGUAL = ("fy1-1", "fy1-2", "fy1-3", "fy1-4", "fy1-5", "fy1-6", "fy1-7", "fy1-8",
             "fy2-1", "fy2-2", "fy2-3", "fy2-4", "fy2-5", "fy2-6", "fy2-7", "fy2-8",
             "fy3-1", "fy3-2", "fy3-3", "fy3-4", "fy3-5", "fy3-6", "fy3-7", "fy3-8", "fy3-9", "fy3-10", "fy3-11", "fy3-12", "fy3-13", "fy3-14", "fy3-15", "fy3-16",
             "fy4-1", "fy4-2", "fy4-3", "fy4-4", "fy4-5", "fy4-6", "fy4-7", "fy4-8", "fy4-9", "fy4-10", "fy4-11", "fy4-12", "fy4-13", "fy4-14", "fy4-15", "fy4-16", "fy4-17",
             "fy5-1", "fy5-2", "fy5-3", "fy5-4", "fy5-5", "fy5-6", "fy5-7", "fy5-8", "fy5-9", "fy5-10", "fy5-11", "fy5-12", "fy5-13", "fy5-14", "fy5-15", "fy5-16", "fy5-17",
             "fy6-1", "fy6-2", "fy6-3", "fy6-4", "fy6-5", "fy6-6", "fy6-7", "fy6-8", "fy6-9", "fy6-10", "fy6-11", "fy6-12", "fy6-13", "fy6-14", "fy6-15", "fy6-16",
             "fy7-1", "fy7-2", "fy7-3", "fy7-4", "fy7-5", "fy7-6", "fy7-7", "fy7-8", "fy7-9", "fy7-10", "fy7-11", "fy7-12", "fy7-13", "fy7-14", "fy7-15", "fy7-16",
             "fy8-1", "fy8-2", "fy8-3", "fy8-4", "fy8-5", "fy8-6", "fy8-7", "fy8-8", "fy8-9", "fy8-10", "fy8-11", "fy8-12", "fy8-13", "fy8-14", "fy8-15", "fy8-16",
             "fy9-aallot", "fy9-energia", "fy9-kaasut", "fy9-kokeellisuus", "fy9-lampo", "fy9-liike", "fy9-magnetismi-valo", "fy9-mittaaminen", "fy9-moderni", "fy9-sahkokentta", "fy9-sailymislait", "fy9-tasavirta", "fy9-voimat", "fy9-ympyraliike")
# the template's words where both languages are shown; what only one reader needs (a script-less browser, an iframe's name) is English
BI_PAIRED = ("pen", "answer")
MODES = {"fi": ("FI", "Suomenkieliset kalvot"), "en": ("EN", "Englanninkieliset kalvot"), BI: ("EN+FI", "Kaksikieliset kalvot: englanti ja suomi")}


def W(key):
    if NOW["lang"] != BI: return WORDS[NOW["lang"]][key]
    return parit.pair(WORDS["en"][key], WORDS["fi"][key]) if key in BI_PAIRED else WORDS["en"][key]


def suffix(lang): return "" if lang == i18n.SOURCE else f"-{lang}"


def is_unit(folder): return folder.parent.name == "units"


ICONS = {
    # the pen: a tilted fountain pen with its nib, drawn here (no emoji)
    "pen": '<g transform="rotate(45 20 20)"><rect x="14" y="0" width="12" height="7" rx="2.5" fill="#c56b4a"/><rect x="14" y="8" width="12" height="3.5" fill="#8d96a3"/><rect x="14" y="12.5" width="12" height="19" fill="currentColor"/><path d="M20 13v18" stroke="#fffdf8" stroke-width="1.4" opacity=".55"/><path d="M14 31.500H26L20 42Z" fill="#e9c99a"/><path d="M17.700 38H22.300L20 42Z" fill="#1f2933"/></g>',
    "kokeile": '<circle cx="20" cy="20" r="16" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M15 12 L29 20 L15 28 Z" fill="currentColor"/>',
    "ennusta": '<circle cx="20" cy="20" r="16" fill="none" stroke="currentColor" stroke-width="3.5" stroke-dasharray="6 4"/><path d="M15 15.5c0-7 11-7 11 0 0 4.500-6 4.500-6 9" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/><circle cx="20" cy="30" r="2.4" fill="currentColor"/>',
    "muisti": '<path d="M7 5h21l5 5v25H7z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M13 16h14M13 22h14M13 28h9" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>',
    "tilanne": '<circle cx="17" cy="17" r="11" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M25 25 L35 35" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>',
    "esim": '<rect x="6" y="6" width="28" height="28" rx="4" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M15 15h10M15 20h10M15 25h6" stroke="currentColor" stroke-width="3" stroke-linecap="round"/>',
    "ratk": '<circle cx="20" cy="20" r="16" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M12 21 L18 27 L29 14" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    # an eye (look at this), a magnifier's eye, a bulb, two scales, a graph, an arrow into a new place
    "ilmio": '<path d="M3 20Q20 3 37 20Q20 37 3 20Z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><circle cx="20" cy="20" r="6" fill="currentColor"/>',
    "havainnoi": '<circle cx="12" cy="24" r="8" fill="none" stroke="currentColor" stroke-width="3.5"/><circle cx="28" cy="24" r="8" fill="none" stroke="currentColor" stroke-width="3.5"/><path d="M12 16V8h6M28 16V8h-6M19 23h2" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/>',
    "oivalla": '<path d="M14 27c-4-3-6-7-6-11a12 12 0 0 1 24 0c0 4-2 8-6 11v3H14z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/><path d="M15 36h10" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>',
    "vertaa": '<rect x="4" y="8" width="13" height="24" rx="2" fill="none" stroke="currentColor" stroke-width="3.5"/><rect x="23" y="8" width="13" height="24" rx="2" fill="none" stroke="currentColor" stroke-width="3.5"/>',
    "tulkitse": '<path d="M6 5v29h29" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/><path d="M10 28L18 19L24 23L33 9" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
    "sovella": '<path d="M8 32L30 10M17 9h14v14" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
}


def icon(name, label=None):
    a = f'role="img" aria-label="{html.escape(label)}"' if label else 'aria-hidden="true"'
    return f'<svg class="ik ik-{name}" viewBox="0 0 40 40" {a}>{ICONS[name]}</svg>'


def module_of(path):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_") + "_" + path.parent.name.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


@contextlib.contextmanager
def frozen():
    """A unit's figures.py sets Finnish when it is imported; while a deck is drawn its language stays."""
    real = figlib.set_language
    figlib.set_language = lambda *a, **k: None
    try: yield
    finally: figlib.set_language = real


def computed(folder, calc):
    """Every number a source may quote: lesson-answers.py and answers.py (run, their last line is JSON) and "calc"."""
    out = {}
    for name in ("lesson-answers.py", "answers.py"):
        f = courses.lesson_file(folder, name)
        if f.is_file():
            r = subprocess.run([sys.executable, "-I", str(f)], capture_output=True, text=True, check=True)
            out.update(json.loads(r.stdout.strip().splitlines()[-1]))
    env = {"pi": math.pi, "sqrt": math.sqrt}
    for k, expr in (calc or {}).items():
        for node in ast.walk(ast.parse(expr, mode="eval")):
            if isinstance(node, (ast.Attribute, ast.Subscript, ast.Lambda)) or (isinstance(node, ast.Name) and node.id not in {*env, *out}):
                raise ValueError(f"calc {k}: {expr!r} uses something other than numbers, pi, sqrt and computed keys")
        out[k] = env[k] = eval(compile(ast.parse(expr, mode="eval"), k, "eval"), {"__builtins__": {}}, {**out, **env})
    return out


def sig(x, digits, decimal):
    """x with `digits` significant figures as LaTeX text (no exponent form; large numbers are not used here)."""
    if x == 0: return "0"
    exp = math.floor(math.log10(abs(x)))
    exp = math.floor(math.log10(abs(round(x, digits - 1 - exp))))
    d = max(0, digits - 1 - exp)
    return f"{round(x, digits - 1 - exp):.{d}f}".replace(".", decimal)


def fill_numbers(text, nums, decimal):
    def rep(m):
        key, digits = m.group(1), int(m.group(2))
        if key not in nums: raise ValueError(f"no computed number {key!r}")
        return sig(nums[key], digits, decimal)
    return re.sub(r"\{n:([\w\-*/.]+):(\d)\}", rep, text)


def walk(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [walk(x, f) for x in o]
    if isinstance(o, dict): return {k: walk(v, f) for k, v in o.items()}
    return o


def attr(tag, name, default=None):
    m = re.search(rf'\s{name}="([^"]*)"', tag)
    return m[1] if m else default


def clear_paper(svg):
    """The drawing without the paper sheet under it: a paper-coloured rect (no stroke) that spans its <svg>'s width, when
    such rects together span its height (a photo-shaped title has two). Walls, floors and bodies are smaller and stay."""
    open_, cut = [], []
    for m in re.finditer(r"<(/?)(svg|rect)\b([^>]*?)(/?)>", svg):
        closing, tag, attrs, empty = m.groups()
        if tag == "svg" and not closing and not empty:
            box = [float(v) for v in re.split(r"[ ,]+", attr(attrs, "viewBox", "0 0 0 0").strip())]
            open_.append((box, []))
        elif tag == "svg" and closing and open_:
            (vx, vy, vw, vh), sheets = open_.pop()
            top = vy
            for y0, y1, *_ in sorted(sheets):
                if y0 <= top + .5: top = max(top, y1)
            if sheets and top >= vy + vh - .5: cut += [s[2:] for s in sheets]
        elif tag == "rect" and not closing and open_:
            (vx, vy, vw, vh), sheets = open_[-1]
            fill = attr(attrs, "fill", "")
            if fill.lower() not in PAPERS or attr(attrs, "stroke", "none") != "none": continue
            num = lambda name, whole, default: whole if attr(attrs, name) == "100%" else float(attr(attrs, name, default))
            x, y, w, h = num("x", vx, 0), num("y", vy, 0), num("width", vw, 0), num("height", vh, 0)
            if x <= vx + .5 and x + w >= vx + vw - .5: sheets.append((y, y + h, m.start(), m.end()))
    for a, b in sorted(cut, reverse=True):
        svg = svg[:a] + re.sub(r'(\sfill=")[^"]*"', r'\1none"', svg[a:b]) + svg[b:]
    return svg


def sheet_of(href):
    """The colour of a raster picture's own sheet (its margin one light colour: cream or white), None for a scene."""
    from PIL import Image
    if href.startswith("data:"): src = io.BytesIO(base64.b64decode(href.split(",", 1)[1]))
    elif href.startswith(("pics/", "shared/pics/")): src = courses.pic_source(href)
    else: return None
    with Image.open(src) as im:
        im = im.convert("RGB"); w, h = im.size
        at = [8 + i * (w - 17) // 40 for i in range(41)], [8 + i * (h - 17) // 40 for i in range(41)]
        px = [im.getpixel((x, y)) for x in at[0] for y in (8, h - 9)] + [im.getpixel((x, y)) for y in at[1] for x in (8, w - 9)]
    mid = [sorted(c)[len(px) // 2] for c in zip(*px)]
    near = sum(max(abs(a - b) for a, b in zip(p, mid)) <= 6 for p in px)
    return mid if near >= .9 * len(px) and sum(mid) > 675 else None


def blend_rasters(svg):
    """A raster picture's cream or white sheet takes the slide's colour, as on the lesson pages (site.css): the sheet's
    colour is lifted to white, and "darken" then shows the slide wherever the picture is lighter than it."""
    out = []

    def one(m):
        mid = sheet_of(attr(m[0], "href", ""))
        if not mid: return m[0]
        fid = f"kv-sheet{len(out)}"
        r, g, b = (f"{256 / max(c, 1):.4f}" for c in mid)
        out.append(f'<filter id="{fid}" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" '
                   f'values="{r} 0 0 0 0 0 {g} 0 0 0 0 0 {b} 0 0 0 0 0 1 0"/></filter>')
        return m[0].replace("<image ", f'<image filter="url(#{fid})" style="mix-blend-mode:darken" ', 1)

    svg = re.sub(r"<image\b[^>]*>", one, svg)
    return re.sub(r"(<svg\b[^>]*>)", lambda m: f"{m[1]}<defs>{''.join(out)}</defs>", svg, count=1) if out else svg


class Figures:
    """The chapter's own figures (figures.py) and the deck's (kalvot_figures.py), by "<id>/<name>" or "kalvo/<name>"."""
    def __init__(self, folder, lang):
        self.T = i18n.T(lang)
        md_file = folder / ("unit.md" if is_unit(folder) else "lesson.md")
        self.text = md_file.read_text(encoding="utf-8") if md_file.is_file() else ""
        code = courses.code_dir(folder)
        with frozen():
            drawn = folder / "kalvot_figures.py"      # a unit of jaksot/ keeps its drawings in its own folder
            if not drawn.is_file(): drawn = code / "kalvot_figures.py"
            self.sets = {folder.name: module_of(code / "figures.py").FIGURES if (code / "figures.py").is_file() else {},
                         "kalvo": module_of(drawn).FIGURES if drawn.is_file() else {}}

    def __call__(self, ref, steps=None):
        own, name = ref.split("/", 1)
        if own not in self.sets or name not in self.sets[own]: raise ValueError(f"no figure {ref!r}")
        with frozen(): svg = self.sets[own][name]()
        svg = blend_rasters(clear_paper(svg))
        # a figure may stand on several slides: its ids are its own each time, or the copy on a hidden slide takes the
        # clip paths and arrow heads away from the one in sight
        self.n = getattr(self, "n", 0) + 1
        ids = set(re.findall(r'\sid="([^"]+)"', svg))
        if ids:
            svg = re.sub(r'(\sid="|url\(#|href="#)([^")]+)', lambda m: m[1] + (f"{m[2]}-k{self.n}" if m[2] in ids else m[2]), svg)
        # a picture drawn on a photograph: the slide is a folder down from it, and the photograph's credit goes under it
        refs = re.findall(r'href="((?:pics|shared/pics)/[^"]+)"', svg)
        svg = re.sub(r'href="((?:pics|shared/pics)/)', r'href="../\1', svg)
        by = [c for c in (credit(r, self.T) for r in refs) if c]
        svg = re.sub(r"<svg ", '<svg class="sfig" ', svg, count=1)
        return svg + "".join(f'<p class="credit">{c}</p>' for c in by)


INLINE = re.compile(r"\*\*(.+?)\*\*")
ITALIC = re.compile(r"(?<![\*\w])\*(\w+)\*(?![\*\w])")


GLUED = re.compile(r"(\$[^$]+\$(?:[:;,.!?][^\s<]*)+)")   # a formula keeps its punctuation or case ending on its line


def md(text, lang=None):
    """Text with $…$ maths and **bold**; the rest is escaped (maths is typeset in the page by KaTeX). A Pair (the EN+FI
    deck) is the English line and the Finnish one under it; lang: the side, whose key terms are marked."""
    if isinstance(text, parit.Pair):
        fi = f'<span class="fi" lang="fi">{md(text.fi, "fi")}</span>' if text.fi else ""
        return f'<span class="en">{md(text.en, None if text.bar else "en")}</span>{fi}'
    bold = r"<b>\1</b>"
    if lang: bold = lambda m: f'<b class="key-term">{m[1]}</b>' if parit.term_of(m[1], lang, parit.terms()) else f"<b>{m[1]}</b>"
    out = GLUED.sub(r'<span class="nw">\1</span>', ITALIC.sub(r"<i>\1</i>", INLINE.sub(bold, html.escape(text, quote=False))))
    return out.replace(sanasto.MARK[0], '<b class="key-term">').replace(sanasto.MARK[1], "</b>")


def english_of(text):
    """The text of an attribute or a title: a Pair's English side."""
    return text.en if isinstance(text, parit.Pair) else text


def both(text, sep=" / "):
    """A Pair as one plain string (an accessible name): "Write it down / Kirjoita vihkoon"."""
    return text.en + (sep + text.fi if text.fi else "") if isinstance(text, parit.Pair) else text


def each(f, text):
    return parit.Pair(f(text.en), f(text.fi)) if isinstance(text, parit.Pair) else f(text)


def f_attr(b, default=True):
    """A block is a step of its own unless it says "f": false; "f": "g1" groups blocks into one step."""
    f = b.get("f", default)
    if f is False: return ""
    return ' class="f"' if f is True else f' class="f" data-f="{html.escape(str(f))}"'


def cropped(svg, b):
    """"crop": "x y width height" cuts the empty paper away, so the drawing stands larger."""
    return re.sub(r'viewBox="[^"]*"', 'viewBox="' + b["crop"] + '"', svg, count=1) if "crop" in b else svg


def credit(ref, T):
    """The creator and licence of a photograph, from the folder's photos.json (the record the pages use); None for a
    picture that is not listed there."""
    f = courses.pic_source(ref).parent / "photos.json"
    c = (json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}).get(ref.rsplit("/", 1)[1])
    if not c: return None
    if c.get("computed"): return f'{T("lesson.computed_by")}: {html.escape(c["creator"])}'
    return f'{T("lesson.photo_by")}: {html.escape(c["creator"])}, {html.escape(c["licence"])}'


def photo(b, at, figs):
    """A photograph with its credit. The drawn illustration a chapter's figure stands on (its lesson.md has it as
    <image href>) is the site's own picture and has none; any other picture without a record is refused."""
    by = credit(b["img"], figs.T)
    if not by and f'href="{b["img"]}"' not in figs.text: raise ValueError(f'{b["img"]}: a photograph needs its credit in photos.json')
    if by: at = at.replace("fig photo", "fig photo credited")
    return f'<figure{at}><img src="../{html.escape(b["img"])}" alt="{html.escape(b["alt"])}">' + (f"<figcaption>{by}</figcaption>" if by else "") + "</figure>"


def sized(svg):
    """The picture's own proportion as --ar, so that the title's box can be exactly as large as the picture."""
    box = re.search(r'viewBox="\s*[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)[ ,]+([\d.]+)', svg)
    return re.sub(r"<svg ", f'<svg style="--ar:{float(box[1]) / float(box[2]):.4f}" ', svg, count=1) if box else svg


def block(b, figs, in_list=False):
    # "read": true is text for reading mode (and the page without a script): the class never sees it, it is never a step
    if b.get("read"): return '<div class="read">' + block({**b, "read": False, "f": False}, figs) + "</div>"
    at = f_attr(b)
    add = lambda cls: (at.replace('class="f', f'class="{cls} f') if at else f' class="{cls}"')
    if "p" in b: return f"<p{at}>{md(b['p'])}</p>"
    if "h" in b: return f'<p{add("h")}>{md(b["h"])}</p>'
    if "math" in b:
        gloss = f'<p class="gloss" lang="fi">{md(b["gloss"], "fi")}</p>' if b.get("gloss") else ""
        tex = lambda t: "$$" + html.escape(t, quote=False) + "$$"
        shown = tex(b["math"])
        comma = re.sub(r"(?<=\d)\.(?=\d)", "{,}", b["math"])
        if NOW["lang"] == BI and comma != b["math"]:      # the translation (key T) shows the Finnish formula: a decimal comma
            shown = f'<span class="en-m">{shown}</span><span class="fi-m" lang="fi">{tex(comma)}</span>'
        return f'<div{add("math key" if b.get("main") else "math")}>{shown}{gloss}</div>'
    if "answer" in b: return f'<div{add("ans")}><span class="ans-l">{md(W("answer"))}</span> <span class="ul2">{md(b["answer"])}</span></div>'
    if "symbols" in b:
        long = any(len(x) > 26 for _, v in b["symbols"] for x in ((v.en, v.fi) if isinstance(v, parit.Pair) else (v,)))
        return f'<dl{add("sym long" if long else "sym")}>' + "".join(f"<div><dt>{md(k)}</dt><dd>{md(each(lambda x: x.replace(" (", chr(160) + "("), v))}</dd></div>" for k, v in b["symbols"]) + "</dl>"
    if "list" in b: return f"<ul>" + "".join(f"<li{f_attr({'f': b.get('item_f', {}).get(i, b.get('f', True))})}>{md(x)}</li>" for i, x in enumerate(b["list"], 1)) + "</ul>"
    if "fig" in b and "narrow" in b:        # "narrow": another drawing of the same thing for a phone, where a wide one is too small
        wide = block({k: v for k, v in b.items() if k != "narrow"}, figs)
        small = block({"fig": b["narrow"], **({"f": b["f"]} if "f" in b else {})}, figs)
        return wide.replace('class="fig', 'class="fig wide-only', 1) + small.replace('class="fig', 'class="fig narrow-only', 1)
    if "fig" in b:                          # "credit": the source line of a picture that photos.json does not list
        by = f'<p class="credit">{md(b["credit"])}</p>' if b.get("credit") else ""
        return f'<figure{add("fig")}>{cropped(figs(b["fig"]), b)}{by}</figure>'
    if "img" in b: return photo(b, add("fig photo"), figs)
    if "options" in b:
        out = []
        for i, o in enumerate(b["options"]):
            right = ' data-right="1"' if o.get("right") else ""
            body = cropped(figs(o["fig"]), b) if "fig" in o else f'<span class="opt-t">{md(o["text"])}</span>'
            out.append(f'<li{right}><span class="opt-k">{"ABCD"[i]}</span>{body}</li>')
        cls = "opts" + ("" if "fig" in b["options"][0] else " text") + (" thick" if b.get("thick") else "") + (" row" if b.get("row") else "")
        return f'<ol class="{cls}">' + "".join(out) + "</ol>"
    raise ValueError(f"unknown block {sorted(b)}")


STEP = re.compile(r"^([a-z])\) ")


def stack(blocks, figs):
    """A column; a subheading "a) …" opens a step that holds what follows it up to the next step or the answer."""
    out, open_step = [], False
    for b in blocks:
        m = STEP.match(english_of(b.get("h", "")))
        if open_step and (m or "answer" in b): out.append("</div>"); open_step = False
        if m:
            out.append(f'<div class="step"><span class="sk" aria-hidden="true">{m[1]}</span>'); open_step = True
            b = {**b, "h": each(lambda x: STEP.sub("", x), b["h"])}
        out.append(block(b, figs))
    return "".join(out) + ("</div>" if open_step else "")


def vocab_bar(s):
    """The bar under a slide (work queue 119): the slide's terms, English and Finnish; a term of a later step keeps its room."""
    if not s.get("vocab"): return ""
    out = ""
    for v in s["vocab"]:
        step = f' f" data-f="{html.escape(v["step"])}' if v["step"] else ""
        out += f'<span class="vt{step}"><span class="ve key-term">{md(v["en"])}</span> <span class="vf" lang="fi">{md(v["fi"])}</span></span>'
    long = sum(len(v["en"]) + len(v["fi"]) for v in s["vocab"]) > 60          # too long for one row: English above Finnish; at 60 no pair breaks after its dash (122)
    said = "".join(f'<span><b>{html.escape(n)}</b> {html.escape(" · ".join(w))}</span>' for n, *w in s.get("choices", []))
    if said: out += f'<span class="vc" lang="fi">{said}</span>'
    return f'<div class="vbar{" two" if long else ""}">{out}</div>'


def badge(s, deck, lang):
    """The name on the box of a slide: the source's own "box", else the kind's; a deck's only example has no number."""
    kind = s["type"]
    name = s.get("box", KINDS[kind][1][lang])
    if kind in ("esimerkki", "ratkaisu") and sum(x["type"] == "esimerkki" for x in deck["slides"]) == 1:
        name = re.sub(r"\s*\d+$", "", name)
    return name


def slide(n, s, figs, deck):
    kind = s["type"]
    if kind not in KINDS: raise ValueError(f"slide {n}: unknown type {kind!r}")
    cls, _, pen = KINDS[kind]
    sid = s.get("id") or f"k{n}"
    pen = s.get("pen", pen)
    bi = s.get("pairs")                  # a slide of the EN+FI deck: its box name is already the pair of the two decks'
    name = s["box"] if bi else badge(s, deck, NOW["lang"])
    label = md(name) if bi else html.escape(name)
    notes = f'<aside class="notes"><p>{md(s["notes"])}</p></aside>' if s.get("notes") else ""
    pen_svg = f'<span class="pen">{icon("pen", both(W("pen")))}</span>' if pen else ""
    own = (" sb" if s.get("bar") else " bi" if bi else "") + (f' {s["class"]}' if s.get("class") else "")
    bar = vocab_bar(s)

    def with_bar(body):
        for v in s.get("vocab", []):
            if v["step"] and f'data-f="{html.escape(v["step"])}"' not in body: raise ValueError(f'slide {n} {sid}: {sanasto.FILE}: no step {v["step"]!r} on the slide')
        return body + bar
    if kind == "title":
        keys = "".join(f"<li>{md(k)}</li>" for k in s["keys"])
        note = each(str.lower, W("pen"))
        return (f'<section class="slide dark k-title{own}" id="{sid}"><div class="title-grid"><div><p class="eyebrow">{md(s["eyebrow"])}</p>'
                f'<h1>{md(deck["title"])}</h1><ul class="keys">{keys}</ul><p class="penline">{icon("pen", both(W("pen")))}<span>= {md(note) if bi else note}</span></p></div>'
                f'<figure class="fig">{sized(cropped(figs(s["fig"]), s))}</figure></div>{with_bar("")}{notes}</section>')
    if kind == "kokeile":
        head = (f'<header class="kh"><span class="badge">{icon("kokeile")}{label}</span>' + (f"<h2>{md(s['title'])}</h2>" if s.get("title") else f'<h2 class="vh">{W("sim")}</h2>') + "</header>")
        src = sim_name(deck, s, "en" if NOW["lang"] == BI else NOW["lang"])    # one simulation, the English one
        # "start": the state the title and the notes speak of, by the controls' labels; simu.js sets it (106.2)
        start = f' data-start="{html.escape(json.dumps(s["start"], ensure_ascii=False))}"' if s.get("start") else ""
        return (f'<section class="slide k-kokeile{"" if s.get("title") else " bare"}{own}" id="{sid}">{head}<div class="simbox">'
                f'<figure class="poster-fig">{figs(s["poster"])}</figure><iframe data-src="{src}"{start} title="{html.escape(english_of(s.get("title") or W("sim")))}"></iframe></div>{with_bar("")}{notes}</section>')
    left = stack(s.get("left", []), figs)
    right = stack(s.get("right", []), figs)
    cols = f'<div class="cols {s.get("cols", "")}"><div class="stack">{left}</div>' + (f'<div class="stack side">{right}</div>' if right else "") + "</div>"
    if not right: cols = f'<div class="stack one">{left}</div>'
    head = (f'<header class="bh"><span class="badge">{icon(cls if cls in ICONS else "muisti")}{label}</span><h2>{md(s["title"])}</h2>{pen_svg}</header>')
    extra = (" haspen" if pen else "") + (" k-teoria" if kind == "teoria" else "")
    layout = s.get("layout")
    if layout:
        if layout not in LAYOUTS: raise ValueError(f"slide {n} {sid}: unknown layout {layout!r}")
        extra += f" lay lay-{layout}"
    of = f' data-kv-of="{s["of"]}"' if s.get("of") else ""          # the second half of a split EN+FI slide
    box = f'<div class="kbox">{head}{cols}</div>'
    return f'<section class="slide k-{cls}{extra}{own}" id="{sid}"{of}>{with_bar(box)}{notes}</section>'


KATEX_CONFIG = r"""<script>(function(){var M={'\\qv':'\\htmlClass{qv}{#1}','\\qa':'\\htmlClass{qa}{#1}','\\qf':'\\htmlClass{qf}{#1}','\\qn':'\\htmlClass{qn}{#1}'};
renderMathInElement(document.getElementById('stage'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false,macros:M,strict:'ignore',
trust:function(c){return c.command==='\\htmlClass';}});
document.querySelectorAll('.opts').forEach(function(o){o.closest('.slide').classList.add('has-opts');});})();</script>"""


def sim_name(deck, s, lang):
    """The simulation page of a kokeile slide; a slide's "sim": "fy4-3" names the chapter it comes from (a FY9 unit has
    none of its own)."""
    other = f'-{s["sim"]}' if s.get("sim") else ""
    return f'{deck["id"]}{suffix(lang)}-sim{other}.html'


def sim_folder(folder, s, lang):
    if not s.get("sim"):
        if is_unit(folder): raise ValueError(f'{folder.name}: a unit\'s kokeile slide names the chapter of its simulation ("sim": "fy4-3")')
        return folder
    found = sorted((ROOT / "content" / lang).glob(f'*/{s["sim"]}/meta.json'))
    if not found: raise ValueError(f'{folder.name}: no chapter {s["sim"]!r} in {lang}')
    return found[0].parent


def deck_html(deck, figs, lang):
    NOW["lang"] = lang
    slides = "\n".join(slide(n, s, figs, deck) for n, s in enumerate(deck["slides"], 1))
    main = "en" if lang == BI else lang          # the page's language; EN+FI is a way of showing it, not a language
    title = plain(f'{english_of(deck["title"])} ({W("decks")})')
    lesson = deck.get("page") or f'../{"" if main == i18n.SOURCE else main + "/"}{deck["id"]}.html'     # the chapter's (or the unit's) own page
    extra = '\n<script src="sanasto.js"></script>' if any(s.get("bar") for s in deck["slides"]) else ""     # the translation, key T
    modes = ""
    if deck["id"] in BILINGUAL:          # the switch inside the deck: the same slide and step in the other mode
        modes = f' data-kv-mode="{lang}" data-kv-modes="' + " ".join(f'{m}={deck["id"]}{suffix(m)}.html' for m in MODES) + '"'
    return f"""<!doctype html>
<html lang="{main}" data-kalvot="notes window" data-kv-index="index.html" data-kv-lesson="{lesson}"{modes}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta name="theme-color" content="#f7f3ec">
<title>Ruukkilabra | {html.escape(title)}</title>
<link rel="icon" href="../brand/ruukkilabra-32.png">
<link rel="stylesheet" href="../vendor/katex/katex.min.css">
<link rel="stylesheet" href="../esitykset/kalvot.css">
<link rel="stylesheet" href="oppitunti.css">
<script>document.documentElement.className+=' js'</script>
</head><body>
<div class="wrap" id="wrap"><div class="stagebox"><main class="stage" id="stage">
{slides}
</main></div></div>
<noscript><p>{W("noscript")}</p></noscript>
<script src="../vendor/katex/katex.min.js"></script>
<script src="../vendor/katex/contrib/auto-render.min.js"></script>
{KATEX_CONFIG}
<script src="../esitykset/kalvot.js"></script>
<script src="nimiot.js"></script>{extra}
</body></html>
"""


def sim_page(deck, folder, meta, lang):
    """The chapter's simulation alone, for the slide's frame: the lesson's own sim.js, sim-embed.js and strings."""
    kind, src, pub = courses.sim_dir(folder, meta)
    script, base = f"../{pub}/sim.js", f"../{pub}/"
    if kind == "lesson": script, base = f"../{folder.name}-sim.js", "../"     # FY3: published as <id>-sim.js beside the pages
    T = i18n.T(lang)
    data = {"js": T("js"), "format": {"decimal": T("format.decimal")}, "sim": i18n.sim_strings(i18n.sim_key(src / "sim.js"), lang) or i18n.sim_strings(i18n.sim_key(src / "sim.js"))}
    model = f'<script src="../{pub}/model.js"></script>' if kind != "lesson" and (src / "model.js").is_file() else ""
    css = f'<link rel="stylesheet" href="../{pub}/sim.css">' if kind != "lesson" and (src / "sim.css").is_file() else ""
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Ruukkilabra | {html.escape(plain(deck["title"]))}: {WORDS[lang]["sim_lower"]}</title>
<link rel="stylesheet" href="../vendor/katex/katex.min.css"><link rel="stylesheet" href="../site.css">{css}<link rel="stylesheet" href="simu.css">
</head><body class="simpage">
<script id="fl-strings" type="application/json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
<section id="sim" class="sim-expanded"><div id="sim-root" data-base="{base}"></div></section>
<script src="../vendor/katex/katex.min.js"></script><script src="../vendor/katex/contrib/auto-render.min.js"></script>
<script src="../vendor/p5.min.js"></script><script src="../sim-embed.js"></script>{model}<script src="{script}"></script>
<script src="simu.js"></script>
</body></html>
"""


def sources(lesson=None, lang=i18n.SOURCE):
    """Every deck's source of a language: the chapters' (content/<lang>/<COURSE>/<id>/) and the FY9 units' (content/<lang>/units/<id>/)."""
    base = ROOT / "content" / lang
    found = sorted(base.glob(f"*/*/{SRC}"))
    return [p for p in found if lesson in (None, p.parent.name) and not (p.parent / OWN_FI).is_file()]


def solo(lesson=None):
    """The English sources of the decks that are EN+FI only (work queue 120)."""
    found = sorted([*(ROOT / "content/en").glob(f"*/*/{SRC}"), *(ROOT / "jaksot").glob(f"*/kalvot/*/{SRC}")])
    return [p for p in found if lesson in (None, p.parent.name) and (p.parent / OWN_FI).is_file()]


def finnish_of(path):
    """The Finnish source that pairs with the English source `path`."""
    own = path.parent / OWN_FI
    return own if own.is_file() else ROOT / "content/fi" / path.relative_to(ROOT / "content/en")


def load(path, lang):
    folder = path.parent
    deck = json.loads(path.read_text(encoding="utf-8"))
    nums = computed(folder, deck.get("calc"))
    decimal = "{,}" if lang != "en" else "."   # inside maths a bare comma would be spaced as punctuation
    deck = walk(deck, lambda t: fill_numbers(t, nums, decimal))
    deck["id"] = folder.name
    return folder, deck


def words_of(folder):
    """The figure words of another language: the page's figures.json, and the slides' own kalvot_figures.json over it."""
    out = {}
    for name in ("figures.json", "kalvot_figures.json"):
        if (folder / name).is_file(): out.update(json.loads((folder / name).read_text(encoding="utf-8")))
    return out


def bilingual(path):
    """(English folder, the EN+FI deck) of the English source `path` and its Finnish one (kalvot_parit.py)."""
    folder, en = load(path, "en")
    fi_path = finnish_of(path)
    _, fi = load(fi_path, "fi")
    choice = sanasto.of(folder)
    adjust = parit.adjustments(folder) if choice is None else sanasto.layout_free(parit.adjustments(folder))
    # an adjustment's own "{n:…}" numbers are filled as the source's are
    for own in adjust["slides"].values():
        for lang, deck, decimal in (("en", en, "."), ("fi", fi, "{,}")):
            nums = computed(folder if lang == "en" else fi_path.parent, deck.get("calc"))
            if lang in own: own[lang] = {fill_numbers(k, nums, decimal): fill_numbers(v, nums, decimal) if v is not None else None for k, v in own[lang].items()}
        if "split" in own: own["split"] = fill_numbers(own["split"], computed(folder, en.get("calc")), ".")
        if "side" in own: own["side"] = [fill_numbers(x, computed(folder, en.get("calc")), ".") for x in own["side"]]
        if "gloss" in own:
            nums = computed(fi_path.parent, fi.get("calc"))
            own["gloss"] = {fill_numbers(k, nums, "{,}"): v for k, v in own["gloss"].items()}
    deck = parit.merge(en, fi, adjust, lambda s, l: badge(s, {"slides": (en if l == "en" else fi)["slides"]}, l))
    if "page" in en: deck["page"] = en["page"]     # the chapter's page under another name (a unit of jaksot/)
    return folder, deck if choice is None else sanasto.apply(deck, choice, sanasto.table(), sanasto.picture_words(folder))


def render(path, lang=i18n.SOURCE, missing=None):
    """{file name: text} of one deck. missing: a list that gets the figure words without a translation. lang "en-fi": the
    bilingual deck of the English source `path`; its figures and simulation pages are the English deck's."""
    folder, deck = bilingual(path) if lang == BI else load(path, lang)
    drawn = "en" if lang == BI else lang
    figlib.set_language(words_of(folder), i18n.T(drawn)("format.decimal"))
    try:
        figs = Figures(folder, drawn)
        out = {f"{folder.name}{suffix(lang)}.html": deck_html(deck, figs, lang)}
        if missing is not None: missing.extend(figlib.MISSING)
        for s in deck["slides"]:
            if s["type"] != "kokeile" or lang == BI: continue
            src = sim_folder(folder, s, lang)
            out[sim_name(deck, s, lang)] = sim_page(deck, src, courses.meta_of(src), lang)
    finally:
        figlib.set_language({}, ",")
    return out


def plain(text):
    """A title without maths markup, for a place that typesets none (the list, a browser tab): "$G = mg$" -> "G = mg"."""
    def maths(m):
        t = re.sub(r"\\(?:text|mathrm|mathbf)\{([^{}]*)\}|\\overline\{([^{}]*)\}", lambda x: x[1] or x[2], m[1])
        for old, new in (("{,}", ","), ("\\,", " "), ("\\cdot", "·"), ("\\Delta", "Δ"), ("\\lambda", "λ"), ("\\mu", "μ"), ("\\Sigma", "Σ"), ("\\%", "%"), ("^2", "²"), ("^3", "³")):
            t = t.replace(old, new)
        return re.sub(r"\\([A-Za-z]+)", r"\1", t).replace("{", "").replace("}", "").replace("_", "")
    return re.sub(r"\$([^$]*)\$", maths, text)


INDEX_STYLE = """
.kl-bar{height:.55rem;background:linear-gradient(90deg,#1a4b2e 0 58%,#44af4d 58% 72%,#b5d92d 72% 83%,#ffc914 83% 92%,#d76a10 92%)}
body{margin:0}
main{max-width:76rem;margin:0 auto;padding:1rem clamp(.75rem,3vw,2rem) 3rem}
h1{margin:.4rem 0 .2rem}
.kl-nav{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);display:flex;flex-wrap:wrap;gap:.35rem;padding:.5rem 0}
.kl-nav a{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;padding:0 .7rem;border:1px solid var(--line);border-radius:.5rem;background:var(--surface);text-decoration:none;font-weight:700}
section{scroll-margin-top:7.5rem}
h2{margin:1.6rem 0 .6rem;font-size:1.35rem}
.kl-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,21rem),1fr));gap:.5rem;max-width:none}
.kl-list li{display:flex;align-items:stretch;gap:.5rem;margin:0;padding:.15rem .6rem;border:1px solid var(--line);border-radius:.6rem;background:var(--surface);line-height:1.3}
.kl-list a{display:flex;align-items:center;min-height:44px;text-decoration:none}
.kl-list a:hover,.kl-list a:focus-visible{text-decoration:underline}
.kl-name{flex:1;gap:.6rem;min-width:0;padding:.3rem 0;overflow-wrap:break-word;hyphens:manual}
.kl-n{flex:none;min-width:2rem;font-weight:800;color:var(--hot-text,var(--accent));font-variant-numeric:tabular-nums}
.kl-langs{display:flex;flex:none;align-items:center;gap:.25rem;white-space:nowrap}
.kl-list a.kl-lang{justify-content:center;min-width:44px;min-height:44px;padding:0 .35rem;border:1px solid var(--line);border-radius:.45rem;font-size:.85rem;font-weight:700}
@media (max-width:30rem){.kl-list li{flex-wrap:wrap}.kl-name{flex-basis:100%}.kl-langs{margin-left:2.6rem;padding-bottom:.3rem}}
"""


def index_html(decks):
    """The teacher's own list of the decks, by course and chapter, each in the languages it has: a sticky row of courses
    and the chapters as compact rows, several columns on a wide screen. No page links it (work queue 87.20, B 748).
    decks: [(folder, deck, lang)]."""
    by = {}
    for folder, deck, lang in decks:
        if is_unit(folder):
            u = json.loads((folder / "unit.json").read_text(encoding="utf-8"))
            code, key, label = u["course"], (u["chapter"], u.get("order", 0)), f'{u["chapter"]}.{u.get("order", 1)}'
        else:
            code = courses.course_of(folder.name); n = int(folder.name.rsplit("-", 1)[1]); key, label = (n, 0), str(n)
        by.setdefault(code, {}).setdefault((key, label, folder.name), {})[lang] = plain(english_of(deck["title"]))
    order = sorted(by, key=lambda c: int(c[2:]))

    def item(label, lid, titles):
        first = next(l for l in MODES if l in titles)
        href = lambda l: f"{lid}{suffix(l)}.html"

        def link(l):
            short, tip = MODES[l]
            return f'<a class="kl-lang" href="{href(l)}" title="{tip}" aria-label="{html.escape(f"{short}: {titles[first]}, {tip.lower()}")}">{short}</a>'
        links = '<span class="kl-langs">' + "".join(link(l) for l in MODES if l in titles) + "</span>" if len(titles) > 1 else ""
        return f'<li><a class="kl-name" href="{href(first)}"><span class="kl-n">{label}</span><span>{html.escape(titles[first])}</span></a>{links}</li>'

    def head(code):
        local = json.loads((ROOT / "local-courses.json").read_text(encoding="utf-8")) if (ROOT / "local-courses.json").is_file() else {}       # FY9 is a local course, not in curriculum.json; the copy of test_courses.py has no local courses
        title = (courses.curriculum().get(code) or local.get(code) or {}).get("title", "")
        return f"{code} · {html.escape(title)}" if title else code

    nav = "".join(f'<a href="#{c}">{c}</a>' for c in order)
    body = "".join(f'<section id="{c}"><h2>{head(c)}</h2><ul class="kl-list">' + "".join(item(label, lid, t) for (_, label, lid), t in sorted(by[c].items())) + "</ul></section>" for c in order)
    return f"""<!doctype html>
<html lang="fi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Ruukkilabra | Oppituntikalvot</title>
<link rel="icon" href="../brand/ruukkilabra-32.png"><link rel="stylesheet" href="../site.css">
<style>{INDEX_STYLE}</style>
</head><body><div class="kl-bar" aria-hidden="true"></div><main><h1>Oppituntikalvot</h1><nav class="kl-nav" aria-label="Kurssit">{nav}</nav>{body}</main></body></html>
"""


def pics_of(text):
    return sorted(set(re.findall(r'(?:src|href)="\.\./((?:pics|shared/pics)/[^"]+)"', text)))


def write(out, lesson=None, lang=None):
    """Write the decks into out/kalvot/ and copy the files they need when out does not have them (a build already does).
    lang: one language; None: every language that has a source."""
    out = pathlib.Path(out); dest = out / OUT_DIR
    todo = [(p, l) for l in ([lang] if lang else LANGS) for p in sources(lesson, l) if l != BI]
    if lang in (None, BI): todo += [(p, BI) for p in [*(q for q in sources(lesson, "en") if q.parent.name in BILINGUAL), *solo(lesson)]]
    if not todo: return []
    if not ASSETS.is_dir():                                        # a test's copy of the tree without the slides' own files
        print(f"WARNING no lesson slides: {ASSETS} is missing", file=sys.stderr); return []
    dest.mkdir(parents=True, exist_ok=True)
    for f in ("oppitunti.css", "simu.css", "simu.js", "nimiot.js", "sanasto.js"): shutil.copy(ASSETS / f, dest / f)
    made, decks = [], []
    for p, l in todo:
        folder, deck = bilingual(p) if l == BI else load(p, l)
        # the list takes the chapter's number and course from the folder; the EN+FI deck has no folder of its own
        if not (folder / OWN_FI).is_file(): decks.append((folder, deck, l))     # an EN+FI-only deck is not listed yet (work queue 120)
        for name, text in render(p, l).items():
            (dest / name).write_text(text, encoding="utf-8"); made.append(f"{OUT_DIR}/{name}")
            for ref in pics_of(text):
                (out / ref).parent.mkdir(parents=True, exist_ok=True); shutil.copy(courses.pic_source(ref), out / ref)
        for s in deck["slides"]:
            if s["type"] != "kokeile" or l == BI: continue
            src_lesson = sim_folder(folder, s, l)
            kind, src, pub = courses.sim_dir(src_lesson, courses.meta_of(src_lesson)) or (None, None, None)
            if kind == "lesson":
                if not (out / f"{src_lesson.name}-sim.js").is_file(): shutil.copy(courses.lesson_file(src_lesson, "sim.js"), out / f"{src_lesson.name}-sim.js")
            elif src and not (out / pub / "sim.js").is_file(): shutil.copytree(src, out / pub, dirs_exist_ok=True)
    if not lesson:
        (dest / "index.html").write_text(index_html(decks), encoding="utf-8"); made.append(f"{OUT_DIR}/index.html")
    for src, rel in ((ROOT / "templates/vendor", "vendor"), (ROOT / "assets/shared/brand", "brand")):
        if not (out / rel).is_dir(): shutil.copytree(src, out / rel, ignore=shutil.ignore_patterns("supertonic3-v1", "ort", "digabi"))
    for src, rel in ((ROOT / "templates/site.css", "site.css"), (ROOT / "templates/sim-embed.js", "sim-embed.js"),
                     (ROOT / "assets/shared/esitykset/kalvot.css", "esitykset/kalvot.css"), (ROOT / "assets/shared/esitykset/kalvot.js", "esitykset/kalvot.js")):
        if not (out / rel).is_file():
            (out / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, out / rel)
    return made


def main():
    args = sys.argv[1:]
    out = args[args.index("--write") + 1] if "--write" in args else None
    lesson = next((a for a in args if re.fullmatch(r"[a-z]+\d*-\d+", a)), None)
    if out:
        for name in write(out, lesson): print("wrote", name)
        return
    for lang in LANGS:
        for p in sources(lesson, lang):
            files = render(p, lang)
            print(p.relative_to(ROOT).as_posix(), "->", ", ".join(files))
            if lang == "en" and p.parent.name in BILINGUAL: print(p.relative_to(ROOT).as_posix(), "->", ", ".join(render(p, BI)))
    for p in solo(lesson): print(p.relative_to(ROOT).as_posix(), "->", ", ".join(render(p, BI)))


if __name__ == "__main__":
    main()
