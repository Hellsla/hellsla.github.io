"""Jaksopohja (teacher 2026-11-12): one folder layout, one registry and one set of helpers for every study unit outside
the physics modules FY1–FY14 (Ahjo, Kilparobotiikka, LUMA-tutor and whatever comes next), so that updating
one is the same work as updating another.

  jaksot/<id>/jakso.json           the unit in Finnish. Its first key is the same in every unit:
                                     "jakso": {"id": <the folder's name>, "status": "live" | "planned",
                                               "theme": "ahjo" | "kiviruukki" | "ruukkilabra"}
                                   (and "course": "<CODE>" where the unit's first page is the page of a course of
                                   local-courses.json: its title block, photos and students' accounts come from there)
                                   a planned unit also has "front": {"icon", "title", "text"}: its greyed row on the
                                   front page (the icon is a code of module_icons.ICONS). The rest of the file is the
                                   unit's own content. Ahjo, Kilparobotiikka and LUMA-tutor have a page module
                                   each (ahjo.py, kilparobo.py, lumatutor.py) for what only they have; Ahjo's and
                                   LUMA-tutor's compose their pages as lists of blocks (lohko, draw). A unit
                                   without one is written as "pages" (below) and needs no code; a planned unit
                                   has neither.
  jaksot/<id>/lessons/lesson-NN.json  optional (work queue 71.10a): one page object per file, the same as an entry of
                                   "pages", appended after jakso.json's own pages in the order of NN (two digits). Its
                                   "file" is <id>-lesson-<N>.html with N the number of its file name; read() merges
                                   them, so one lesson is one file and parallel pull requests never share a file. A
                                   translation has its own <lang>/lessons/.
  jaksot/<id>/kohteet/             one file per item of the unit: a guide, a workshop, a project. A new item is a
                                   new file.
  jaksot/<id>/<lang>/jakso.json    the same in another language, with the same "jakso" header; a language without
  jaksot/<id>/<lang>/kohteet/      the file shows the Finnish one, item by item.
  jaksot/<id>/<lang>/…             other translated files of the unit (a figure's texts).

A unit without a page module (the generic pages, pages()): "title", "front" (its row on the front page) and
  "pages": [{"file": "<id>.html" for the first, "<id>-<name>.html" after it, "title", "nav" (its name in the unit's
             menu), "lead", "blocks": [...]}]
  a block is {"type", "id", "title", "lead" (optional)} and by its type:
    "teksti"   "text": [paragraphs]
    "lista"    "items": [lines]; "ordered": true numbers them (steps)
    "kortit"   "cards": [{"title", "text", "href" (optional, a page of the site)}], or "from": "kohteet": one card per
               file of kohteet/ ({"id", "title", "text", "status": "valmis" | "idea" | "luonnos", "order"}); a card that
               is not valmis shows its status in words ("ui": {"status": {"idea": …, "luonnos": …}})
    "linkit"   "links": [{"title", "href" (a page of the site) or "url" (https, opens in a new tab)}]
  The pages use the components Kilparobotiikka's pages are built of (site.css kr-head, kr-nav, kr-cards, kr-steps), in
  the unit's theme. A translation has the same files, ids, types and links.

This module is the only place that knows the layout: a unit's page module asks it for its files. It also holds the
helpers the page modules had each written for themselves (the line icon, the comparison of a translation's structure
with the source's, the list of a file's links).

Usage: python scripts/jaksot.py        list the units and check their headers"""
import json, re, sys, pathlib, html as _h
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from inquiry import plain_label   # a phone shows a table's head as a card label (site.css td::before): text, never LaTeX
import i18n

DIR = ROOT / "jaksot"
FILE = "jakso.json"
ITEMS = "kohteet"
STATUSES = ("live", "planned")
THEMES = ("ahjo", "kiviruukki", "ruukkilabra")


def _rel(f):
    """A file's name in messages: from the folder that holds jaksot/."""
    return pathlib.Path(f).relative_to(DIR.parent)


def ids():
    """The units, in the order of their folders' names."""
    return sorted(p.name for p in DIR.iterdir() if (p / FILE).is_file()) if DIR.is_dir() else []


def source(jid): return DIR / jid / FILE


def data_file(jid, lang=i18n.SOURCE):
    """The unit's file in `lang`, or the Finnish one where the language has none."""
    f = DIR / jid / lang / FILE
    return f if lang != i18n.SOURCE and f.is_file() else source(jid)


def translations(jid):
    """The unit's files in the other languages that have one."""
    return sorted(p for p in (DIR / jid).glob(f"*/{FILE}"))


LESSONS = "lessons"
SLIDES = "kalvot"       # the teacher's lesson slides of the unit (scripts/oppituntikalvot.py, work queue 120): no page is built from them
LESSON_RE = re.compile(r"lesson-(\d{2})\.json")


def lesson_files(f):
    """[(number, path)] of the page files next to a unit file `f` (jakso.json), in `lessons/`, by number; errors are raised by read()."""
    d = pathlib.Path(f).parent / LESSONS
    return sorted(((int(m.group(1)), p) for p in d.glob("*.json") if (m := LESSON_RE.fullmatch(p.name))), key=lambda x: x[0]) if d.is_dir() else []


def lesson_problems(f, pages=None):
    """Why the `lessons/` folder next to unit file `f` cannot be read, as messages: a file not named lesson-NN.json, a page
    whose `file` is not <unit>-lesson-<N>.html with N the number in its file name (so no number is missing or used twice)."""
    f = pathlib.Path(f); d = f.parent / LESSONS; out = []
    if not d.is_dir(): return out
    for p in sorted(d.iterdir()):
        if p.is_file() and not LESSON_RE.fullmatch(p.name): out.append(f"{_rel(p)}: a page file of {LESSONS}/ is named lesson-NN.json (two digits)")
    seen = {}
    for (n, p), page in zip(lesson_files(f), pages if pages is not None else [json.loads(q.read_text()) for _, q in lesson_files(f)]):
        want = f"{f.parent.name}-lesson-{n}.html"
        got = page.get("file") if isinstance(page, dict) else None
        if got != want: out.append(f"{_rel(p)}: file is {want} (the number of the file name), not {got!r}")
        if got in seen: out.append(f"{_rel(p)}: the lesson page {got} is also in {_rel(seen[got])}")
        seen.setdefault(got, p)
    return out


LESSON_PAGE = re.compile(r"(?P<unit>[a-z0-9-]+?)-lesson-(?P<n>\d+)\.html")
LESSON_STATUSES = ("live", "planned")


def lesson_number(file):
    """The lesson number of a page file name (<unit>-lesson-<N>.html), or None."""
    m = LESSON_PAGE.fullmatch(file or "")
    return int(m.group("n")) if m else None


def track_block(d):
    """The unit's Flight Plan block (type "rata"): its phases are the one place that says which lessons belong to which phase."""
    return next((b for p in d.get("pages", []) for b in p.get("blocks", []) if b.get("type") == "rata"), None)


def track_file(d):
    return next((p["file"] for p in d.get("pages", []) for b in p.get("blocks", []) if b.get("type") == "rata"), None)


def lessons(d):
    """{number: {n, file, title, question, status, phase}} derived from the page files of lessons/ (work queue 75.S2): the one
    source of which lessons exist and whether they are open. status is the page's "status" ("live" unless it says "planned");
    phase is the phase block's entry whose range holds the number. Cards, the track, the menu and previous/next all read this."""
    ph = (track_block(d) or {}).get("phases", [])
    out = {}
    for p in d.get("pages", []):
        n = lesson_number(p.get("file"))
        if n is None: continue
        q = next((b["text"][0] for b in p.get("blocks", []) if b.get("id") == "question" and b.get("text")), "")
        t = p.get("title", "")
        out[n] = {"n": n, "file": p["file"], "title": t.split(" \u00b7 ", 1)[1] if " \u00b7 " in t else t, "question": q,
                  "status": p.get("status", "live"), "phase": next((x for x in ph if x["lessons"][0] <= n <= x["lessons"][1]), None)}
    return out


def live_neighbours(d, n):
    """(previous, next) live lesson dicts around lesson n, skipping planned ones; None at either end."""
    L = lessons(d); live = sorted(k for k, v in L.items() if v["status"] == "live")
    return (next((L[k] for k in reversed(live) if k < n), None), next((L[k] for k in live if k > n), None))


def read(f):
    """A unit file as data: jakso.json and, after its own pages, the page files of lessons/ next to it by lesson number
    (work queue 71.10a: one file per lesson page, so parallel lesson pull requests never touch the same file)."""
    d = json.loads(pathlib.Path(f).read_text())
    extra = lesson_files(f)
    pages = [json.loads(p.read_text()) for _, p in extra]
    probs = lesson_problems(f, pages) if (pathlib.Path(f).parent / LESSONS).is_dir() else []
    if probs: raise ValueError("; ".join(probs))
    if extra and isinstance(d, dict) and isinstance(d.get("pages"), list): d["pages"] = d["pages"] + pages
    return d


def load(jid, lang=i18n.SOURCE):
    return read(data_file(jid, lang)) if source(jid).is_file() else None


def pic_file(jid, name, lang=i18n.SOURCE):
    """A picture of the unit's kuvat/ folder in `lang`, or the unit's own where the language has none; None if there is neither."""
    for f in ([DIR / jid / lang / PICS / name] if lang != i18n.SOURCE else []) + [DIR / jid / PICS / name]:
        if f.is_file(): return f
    return None


def raster_files(jid):
    """The raster pictures of the unit's kuvat/ folder (one set for every language)."""
    d = DIR / jid / PICS
    return sorted(f for f in d.rglob("*") if f.is_file() and f.suffix.lower() in RASTER) if d.is_dir() else []   # subfolders too (kumppanit/)


def svg_problem(text):
    """Why an SVG may not be put into a page as it is, or ''."""
    if not re.match(r"\s*(<\?xml[^>]*\?>\s*)?(<!--.*?-->\s*)*<svg\b", text, re.S): return "it is not an SVG"
    low = text.lower()
    if "<script" in low or re.search(r"\son[a-z]+\s*=", low) or "javascript:" in low or "<iframe" in low: return "it has a script"
    if re.search(r"(?:href|src)\s*=\s*[\"'](?!#)", low) or "url(http" in low or "@import" in low: return "it points outside itself"
    return ""


def item_dir(jid, lang=i18n.SOURCE):
    return DIR / jid / ITEMS if lang == i18n.SOURCE else DIR / jid / lang / ITEMS


def item_file(jid, name, lang=i18n.SOURCE, fallback=True):
    """An item's file in `lang`; with fallback the Finnish one where the language has none; None if there is neither."""
    for f in ([item_dir(jid, lang) / name] if lang != i18n.SOURCE else []) + ([item_dir(jid) / name] if fallback or lang == i18n.SOURCE else []):
        if f.is_file(): return f
    return None


def item_files(jid, pattern, lang=i18n.SOURCE):
    """{stem: path} of the unit's items matching `pattern`: the Finnish set, each in `lang` where that file exists."""
    return {f.stem: item_file(jid, f.name, lang) for f in sorted(item_dir(jid).glob(pattern))}


def lang_file(jid, name, lang):
    """Another translated file of the unit (jaksot/<id>/<lang>/<name>), or None; the Finnish has none."""
    f = DIR / jid / lang / name
    return f if lang != i18n.SOURCE and f.is_file() else None


def header(jid, lang=i18n.SOURCE):
    d = load(jid, lang)
    return (d or {}).get("jakso") or {}


def planned(lang=i18n.SOURCE):
    """The front page rows of the planned units: [{icon, title, text}], in the order of ids()."""
    out = []
    for jid in ids():
        d = load(jid, lang)
        if d.get("jakso", {}).get("status") == "planned" and d.get("front"): out.append(dict(d["front"]))
    return out


def validate(icons=()):
    """Errors in the units' headers: the same header in every unit and in every translation of it."""
    errs = []
    for jid in ids():
        where = f"jaksot/{jid}/{FILE}"
        try: d = read(source(jid))
        except Exception as e: errs.append(f"{where}: {e}"); continue
        h = d.get("jakso")
        if not isinstance(h, dict): errs.append(f'{where}: no "jakso" header'); continue
        if next(iter(d)) != "jakso": errs.append(f'{where}: "jakso" is the file\'s first key')
        if h.get("id") != jid: errs.append(f'{where}: jakso.id is {h.get("id")!r}, the folder is {jid!r}')
        if h.get("status") not in STATUSES: errs.append(f"{where}: jakso.status is one of {STATUSES}")
        if h.get("theme") not in THEMES: errs.append(f"{where}: jakso.theme is one of {THEMES}")
        if set(h) - {"course"} != {"id", "status", "theme"}: errs.append(f"{where}: the header has id, status and theme, and course where the unit's first page is a course page of the registry; nothing else")
        front = d.get("front")
        if h.get("status") == "planned":
            if not (isinstance(front, dict) and set(front) == {"icon", "title", "text"} and all(isinstance(v, str) and v for v in front.values())):
                errs.append(f'{where}: a planned unit has "front": icon, title and text')
            elif icons and front["icon"] not in icons: errs.append(f"{where}: front.icon {front['icon']!r} is not in module_icons.ICONS")
        for f in translations(jid):
            name = _rel(f)
            try: t = read(f)
            except Exception as e: errs.append(f"{name}: {e}"); continue
            if f.parent.name not in i18n.languages(): errs.append(f"{name}: {f.parent.name} is not a language of the site")
            if t.get("jakso") != h: errs.append(f"{name}: its header differs from {where}")
            if h.get("status") == "planned" and isinstance(front, dict) and (set(t.get("front", {})) != set(front) or t["front"].get("icon") != front.get("icon")):
                errs.append(f"{name}: front has the same keys and icon as {where}")
        for p in (DIR / jid).iterdir():
            if p.is_dir() and p.name not in (ITEMS, PICS, LESSONS, SLIDES) and p.name not in i18n.languages():
                errs.append(f"jaksot/{jid}/{p.name}/: a unit's folders are {ITEMS}/, {PICS}/, {LESSONS}/, {SLIDES}/ and a language's code")
        errs += validate_pages(jid)
    return errs


# --- a unit written as pages of blocks: its pages from jakso.json alone -------------------------------------------------
# The blocks are the parts Kilparobotiikka's pages were first built of (teacher's brief 2026-11-09), lifted here on
# 2026-11-12 so that any unit can use them; site.css styles them (kr-*, ahjo-sec, ahjo-nav) in the unit's theme.
#   common to every block: "type"; a block that is a section also has "id", "title" and an optional "lead"
#   teksti        "text": [paragraphs]; optional "box": {"id", "title", "steps": [...], "note"}; optional "class"
#   lista         "items": [lines]; "ordered": true numbers them; optional "list_class", "class"
#   kortit        "cards": [{"title", "text", "icon"?, "href"?}] or "from": "kohteet"; optional "variant" (a class of the
#                 grid), "list" (lines under the cards) and "list_class"
#                 A card may have "image": {"file", "alt"} (a file of kuvat/ as for "kuva", with width and height for a raster file): the picture
#                 stands on top of the card (75.S3). On a page with a projektit block, a kortit block has "mission": "a".."d" (also a kuva block that
#                 belongs to a mission) and its cards get the anchor proj-<first word of the title>
#   projektit     "id", "title", "lead"?, "legend", "all", "missions": [{"id": "a".."d", "label"}] (exactly the page's missions, in order), "summary",
#                 "head": [project, mission, research question] or six names (then also duration, level, result: each card has "duration", "level" and "result"
#                 text, shown only in the table; "note"? is a line under the table, e.g. that the values are proposed), "count_one", "count_many" ("Showing {n} of {total} projects"): a filter by mission
#                 (radio buttons; works without script, `:has()` in site.css) and a table of every card, taken from the cards themselves
#   linkit        "links": [{"title", "href" | "url"}]
#   pikavalikko   "title" (read aloud only), "items": [{"q", "href"}]: numbered quick answers
#   nyt           "text", "phase" (0 or a phase's number of the unit's kausi block), "updated" (d.m.yyyy)
#   kokemukset    "past_h", "past": [{"id", "title", "text", "photos"?}], "experiences_h", "upcoming_h", "upcoming",
#                 "upcoming_links": the course's photos and its students' accounts come from the course registry
#   sarakkeet     "cols": [{"title", "href", "items"}], "note"
#   johdanto      "text"; "notice": {"icon", "text", "href", "link"}: no heading
#   polku         "stages": [{"id", "title", "goal", "topics", "note"?, "practice", "mentor", "show", "links", "inner"?,
#                 "refs": [chapter ids]}]: an index and one section per stage
#   ohjelinkit    "guides": [{"title", "url", "text"}], "note"
#   kausi         "phases": [{"title", "text", "questions", "output"}], "note"
#   paivakirja    "questions", "template": [lines], "template_name", "where", "notebook", "notebook_link",
#                 "more", "more_link": {"title", "href"} (shown where that page is built)
#   periaate      "text": one sentence set apart
#   rinnakkain    "blocks": [two blocks side by side]
#   kappale       "text", "class"
#   taidot        "skills": [{"title", "signs", "evidence"}], "how", "note", "after"
#   kuva          "file": a file of the unit's kuvat/ folder: an SVG (put into the page, no script, no outside address; a
#                 language may have its own file in <lang>/kuvat/) or a jpg, png or webp (a local file, with "width" and
#                 "height" in pixels, at most 1,5 MB, never hotlinked); "alt" (the whole text alternative), "caption";
#                 optional "id", "credit": {"text", "url"?, "short"?} (source, author, licence; the text is the link's when there is
#                 an https url. Under the caption: one short line "Image: <short>", with "short" given or taken from
#                 "Image credit: X." / "Photo credit: X." / "Credit: X." in the text, and the whole text in a closed details
#                 "Source and licence" (unit ui "credit_label", "credit_more"); a credit with no short is shown whole) and "wide": true (the picture over the whole width of the page, for
#                 a picture that opens a page), "size": "small" (at most 22,5 rem = 360 px wide on a wide screen) | "medium" (at most 32 rem) |
#                 "default" (as without it; 71.7a, B 348); full width on a phone; not with "wide". Labels in an SVG are LaTeX in foreignObject (NOTES.md §3)
#   kuvapari      (92.1) two pictures of one idea side by side on a wide screen (the same height, each in its own proportions) and one under the
#                 other on a phone: "title", optional "lead", "images": [two of {"file", "width", "height", "alt", "caption", "credit"} as
#                 for "kuva" and optionally "label" (a short heading over the picture) and "variants": [{"file", "width"}] (smaller copies of the
#                 file, put into a srcset)], optional "note" (one line under both, e.g. that the scales differ) and "question" (one question to
#                 the student). Only raster pictures (jpg, png, webp); every picture has its own credit and "Source and licence"
#   kuvapiste     (92.2) one picture whose subject is a point smaller than a pixel (the Pale Blue Dot), given room: "title", optional "lead", "text": [paragraphs],
#                 "image": as an image of "kuvapari" (a raster picture with "width", "height", "alt", "caption", "credit", optional "variants"), "marker":
#                 {"x", "y" (0..1 of the picture, from its top left), "label"}: a ring and a name at the point, in the same place at every width, and
#                 optional "zoom": {"file", "width", "height", "alt", "label"}: an enlarged crop of the point, small, in the picture's top left corner;
#                 optional "question". Only a raster picture; the picture's source is its own credit
#   taulukko      "head": [column heads], "rows": [[cells]] (the first cell of a row is its head), optional "caption" (read
#                 aloud only), "note"
#   vertailu      "head": [what is compared, one name per column], "rows": [{"label", "cells": [text | {"t", "rel"}]}] with
#                 "rel" 0..1 drawing a bar (the value relative to the largest of the row); a table without script, with ahjo.js
#                 one button per column (pressed = shown) to compare any of them; optional "note"
#   simulaatio    "sim": the name of a folder of assets/sims/<unit id>/ (sim.js, optional model.js and sim.css; published at
#                 sims/<unit id>/<name>/), "lead" (at most 30 words, under the boxes), "howto", "model", "calc": lists of
#                 paragraphs for the three closed boxes Käyttöohje, Mallin oletukset and Laskennan selitys (their titles are the
#                 lesson pages', lang inquiry.sim_*). The same card as a lesson page's (canvas, the sim's own speed choice, the
#                 sim's strings in lang "sims.<name>"); one on a page, and not inside rinnakkain or avattava
#   avattava      "summary" (the button's text), "blocks": [teksti | lista | taulukko | kappale]: a closed native <details>, no
#                 script; a display formula is a kappale of "$$…$$"; a table has "caption" (read aloud only); optional "id"
#   varoitukset   "draft", "stop"
#   roolit        "roles": [{"who": "mentor" | "teacher", "items"}], "note"
#   turva-aiheet  "topics": [{"id", "icon", "title", "do", "teacher"}]
#   loppulinkit   "text", "link": {"title", "href"} (shown where that page is built), "links": [{"title", "url"}]
# A page may be a lesson (71.8b, B 355): next to "blocks" it has "stages": [{"id", "title", "blocks": [entry, ...]}], 2..7 of them,
# the page's stage bar and its sections; every block of the page is in exactly one stage (nothing is dropped) and "blocks"
# stays the one list of content. An entry is a block id, or
#   [id, id]                       two blocks side by side on a wide screen
#   {"beside": [id, id]}           a picture and a short block (the objectives) side by side
#   {"task": [id, id], "extra": [id]}  an exercise: its text block, then its solution (an avattava) in one card; "extra" blocks
#                                  (example data) sit closed in the card between them
# and a block may have "open": false (a closed box with its title and, for a list, table or cards, the number of its items;
# print opens it), "class" (e.g. "jk-why": the question set apart) and, for an ordered lista, "list_class": "jk-strip" (the steps
# as numbered cards). A page without "stages" is drawn as before.
BLOCKS = ("teksti", "lista", "kortit", "linkit", "pikavalikko", "nyt", "kokemukset", "sarakkeet", "johdanto", "polku", "ohjelinkit",
          "kausi", "paivakirja", "periaate", "rinnakkain", "kappale", "taidot", "varoitukset", "roolit", "turva-aiheet", "loppulinkit", "kuva", "kuvapari", "kuvapiste", "taulukko", "vertailu", "simulaatio", "avattava", "rata", "projektit", "logi", "lokirivi", "hero")
SECTIONS = ("rata", "kuvapari", "kuvapiste", "teksti", "lista", "kortit", "linkit", "nyt", "kokemukset", "sarakkeet", "ohjelinkit", "kausi", "paivakirja", "taidot", "roolit", "taulukko", "vertailu", "simulaatio", "projektit", "logi")
OPEN_BLOCKS = ("teksti", "lista", "taulukko", "kappale")   # what an avattava may hold
SIM_LEAD_WORDS = 30   # a simulation card's visible lead (inquiry.LEAD_WORDS)
SIM_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SIMS = ROOT / "assets" / "sims"   # a unit's simulations: assets/sims/<unit id>/<name>/
PICS = "kuvat"
DOT_SIZES = "(min-width: 44rem) 40rem, 100vw"   # the Pale Blue Dot picture (92.2): at most 40 rem wide
PAIR_SIZES = "(min-width: 44rem) 60vw, 100vw"   # a pair's pictures: the wider one takes about 55 % of the page on a wide screen (CI check_tsc_audit: shown width must not pass the file's)
PIC_SIZES = ("small", "medium", "default")   # kuva "size" (71.7a): small ~22 rem, medium ~32 rem, default = as before
RASTER = (".jpg", ".jpeg", ".png", ".webp")
PIC_DIR = "pics/jaksot"        # where build.py puts a unit's raster pictures: pics/jaksot/<unit id>/<file>
MAX_RASTER = 1_500_000         # bytes   # blocks with id and title
ITEM_STATUSES = ("valmis", "idea", "luonnos")
FILE_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.html")
esc = lambda s: _h.escape(str(s), quote=True)

# 24 x 24 line icons in the text colour, decorative (the title beside each carries the meaning)
ICONS = {
    "tools": "M14.5 5.5a4 4 0 0 0 4.9 4.9L21 12l-2 2-1.6-1.6L8 21.8a2 2 0 0 1-2.8-2.8l9.4-9.4L13 8l2-2zM3.5 3.5l4 4M6 3l-3 3",
    "code": "M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16",
    "ruler": "M3 16.5L16.5 3 21 7.5 7.5 21zM7 12.5l2 2M10 9.5l2 2M13 6.5l2 2",
    "flag": "M5 21V4M5 4h11l-2 4 2 4H5",
    "notebook": "M6 3h11a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6zM9 3v18M12 8h3.5M12 12h3.5",
    "path": "M5 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM19 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM7 17h6a3 3 0 0 0 0-6h-2a3 3 0 0 1 0-6h6",
    "calendar": "M4 6h16v14H4zM4 10h16M8 3v4M16 3v4",
    "people": "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20v-1a6 6 0 0 1 12 0v1M16 11a2.5 2.5 0 1 0 0-5M17.5 14a4.5 4.5 0 0 1 3.5 4.4V20",
    "shield": "M12 3l7 3v5c0 4.5-3 8.4-7 10-4-1.6-7-5.5-7-10V6zM9 12l2 2 4-4",
    "gear": "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1",
    "battery": "M3 8h15v8H3zM18 10.5h2.5v3H18M7 10.5v3M10 10.5v3",
    "power": "M12 3v8M7 6.3a7 7 0 1 0 10 0",
    "download": "M12 4v11M7 10l5 5 5-5M5 20h14",
    "copy": "M8 8h11v12H8zM5 16V4h11",
    "ext": "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6",
}


def icon(name, cls="ahjo-icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
            f'<path d="{ICONS[name]}"/></svg>')


def generic(d): return isinstance(d, dict) and isinstance(d.get("pages"), list)


def cards_of(jid, lang=i18n.SOURCE):
    """The unit's items for a "kortit" block: every kohteet/*.json in `lang` (the Finnish as fallback), in their order."""
    return sorted((json.loads(f.read_text()) for f in item_files(jid, "*.json", lang).values()), key=lambda x: (x.get("order", 0), x["id"]))


def blocks_of(d, kind=None):
    """Every block of a unit, those inside a rinnakkain too, as (page, block); kind narrows to one type."""
    out = []
    for p in d.get("pages", []):
        for b in p.get("blocks", []):
            for x in [b] + (b.get("blocks", []) if b.get("type") == "rinnakkain" else []):
                if kind is None or x.get("type") == kind: out.append((p, x))
    return out


def block(d, kind):
    """The unit's first block of a type, or None."""
    found = blocks_of(d, kind)
    return found[0][1] if found else None


def _ul(items, cls="", text=esc):
    return f'<ul{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>' + "".join(f"<li>{text(x)}</li>" for x in items) + "</ul>"


def _sec(id_, title, inner, lead="", cls="", attrs="", base="ahjo-sec kr-sec", text=esc):
    return (f'<section class="{base}{" " + cls if cls else ""}" id="{id_}"{attrs} aria-labelledby="h-{id_}"><h2 id="h-{id_}">{esc(title)}</h2>'
            + (f'<p class="ahjo-sec-lead">{text(lead)}</p>' if lead else "") + inner + '</section>')


def _nav(cls, label, items, current, here="page"):
    """A unit's menu: [(href, title)], the entry of `current` marked aria-current="`here`"."""
    return (f'<nav class="{cls}" aria-label="{esc(label)}"><ul>'
            + "".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + here + chr(34) if h == current else ""}>{esc(t)}</a></li>' for h, t in items)
            + '</ul></nav>')


# --- blocks a page module composes (work queue 14): Ahjo's and LUMA-tutor's pages are lists of blocks built from their
# data; the block types are registered by the library's files lohkot_ahjo.py and lohkot_lumatutor.py, and the shared ones
# are here. A block is {"type": <registered type>, ...its values}; draw() joins them.
LIB = {}


def lohko(kind):
    def register(fn):
        assert kind not in LIB and kind not in BLOCKS, kind
        LIB[kind] = fn
        return fn
    return register


def draw(blocks):
    """The HTML of a list of composed blocks, in order; None and "" blocks are left out."""
    return "".join(LIB[b["type"]](b) for b in blocks if b)


@lohko("osio")
def _composed_section(b):
    """A section of a composed page: its title, lead and the blocks in it."""
    return _sec(b["id"], b["title"], draw(b["inner"]), b.get("lead", ""), b.get("cls", ""), text=b.get("text", esc))


@lohko("skripti")
def _script_block(b): return f'<script src="{b["src"]}"></script>'


def _ext(u, l):
    """A link to another site: marked external, opened in a new tab, and said so (with the language, where the unit's ui names it)."""
    said = ", ".join(esc(x) for x in (u.get("external", "avautuu uuteen välilehteen"), u.get("in_english")) if x)
    return (f'<a href="{esc(l["url"])}" rel="external noopener" target="_blank">{esc(l["title"])}{icon("ext", "ahjo-icon kr-ext")}'
            f'<span class="visually-hidden"> ({said})</span></a>')


def _table_html(b, caption):
    """A table of a taulukko block: a head, the first cell of a row its head, the caption read aloud only; used by the
    block itself and by an avattava."""
    rows = "".join("<tr>" + f'<th scope="row">{esc(r[0])}</th>' + "".join(f'<td data-label="{esc(plain_label(h))}"><span class="kr-cell">{esc(c)}</span></td>' for h, c in zip(b["head"][1:], r[1:])) + "</tr>" for r in b["rows"])
    return (f'<table class="kr-table"><caption class="visually-hidden">{esc(caption)}</caption><thead><tr>'
            + "".join(f'<th scope="col">{esc(h)}</th>' for h in b["head"]) + f'</tr></thead><tbody>{rows}</tbody></table>'
            + (f'<p class="kr-note">{esc(b["note"])}</p>' if b.get("note") else ""))


def _open_inner(b):
    """One block inside an avattava, without a heading or a section of its own (the existing renderers' parts)."""
    t = b["type"]
    if t == "teksti": return "".join(f"<p>{esc(x)}</p>" for x in b["text"])
    if t == "kappale": return f'<p{f" class={chr(34)}{b["class"]}{chr(34)}" if b.get("class") else ""}>{esc(b["text"])}</p>'
    if t == "lista":
        if b.get("ordered"): return '<ol class="kr-steps">' + "".join(f"<li>{esc(x)}</li>" for x in b["items"]) + "</ol>"
        return _ul(b["items"], b.get("list_class", ""))
    if t == "taulukko": return _table_html(b, b["caption"])
    raise ValueError(f"jaksot: an avattava holds {OPEN_BLOCKS}, not {t!r}")


def sim_folder(jid, name):
    """The folder of a unit's simulation: assets/sims/<unit id>/<name>/."""
    return SIMS / jid / name


def sim_pub(jid, name):
    """Where build.py publishes it, relative to the site: sims/<unit id>/<name>."""
    return f"sims/{jid}/{name}"


def sim_blocks(d):
    """The simulaatio blocks of a unit, as (page, block): the simulation of each page."""
    return [(p, b) for p in d.get("pages", []) for b in p.get("blocks", []) if b.get("type") == "simulaatio"] if generic(d) else []


def sim_uses():
    """{simulation name: [page file stems]} per unit {unit id: ...}: the simulations the live units' pages use, for the build (it
    publishes each folder) and for scripts/ci_scope.py (a changed folder tests those pages)."""
    out = {}
    for jid in ids():
        d = load(jid)
        if not generic(d) or d["jakso"].get("status") != "live": continue
        for p, b in sim_blocks(d): out.setdefault(jid, {}).setdefault(b["sim"], []).append(p["file"][:-5])
    return out


def _sim_card(jid, b, lang):
    """The card of a simulaatio block: the lesson page's markup (build.py, inquiry.py sim_parts): a section #sim with the
    canvas root, the page's strings, p5 and sim-embed.js, the sim's own files, the three closed boxes and the lead. The sim's
    strings come from lang "sims.<name>" (Finnish where the language has none)."""
    T = i18n.T(lang); name = b["sim"]; src, pub = sim_folder(jid, name), sim_pub(jid, name)
    Tb = i18n.T("en") if english_only(jid, lang) else T   # the box titles sit inside the lang="en" block: English there (TSC-7 P2-2)
    strings = {"js": T("js"), "format": {"decimal": T("format.decimal")}, "sim": i18n.sim_strings(name, lang) or i18n.sim_strings(name)}
    css = f'<link rel="stylesheet" href="{pub}/sim.css">' if (src / "sim.css").is_file() else ""
    model = f'<script src="{pub}/model.js"></script>' if (src / "model.js").is_file() else ""
    boxes = "".join(f'<details class="sim-box"><summary>{esc(Tb("inquiry.sim_" + k))}</summary><div>' + "".join(f"<p>{esc(x)}</p>" for x in b[k]) + "</div></details>"
                    for k in ("howto", "model", "calc"))
    return (f'<div class="kr-sim sim-card2" id="{esc(b["id"])}"><section id="sim" aria-labelledby="h-{esc(b["id"])}"><h2 id="h-{esc(b["id"])}">{esc(b["title"])}</h2>{css}'
            f'<div id="sim-root" data-base="{pub}/"></div>'
            '<script id="fl-strings" type="application/json">' + json.dumps(strings, ensure_ascii=False).replace("</", "<\\/") + "</script>"
            f'<script src="vendor/p5.min.js"></script><script src="sim-embed.js"></script>{model}<script src="{pub}/sim.js"></script>'
            f'<div class="sim-info">{boxes}</div><div class="sim-lead"><p>{esc(b["lead"])}</p></div></section></div>')


MISSIONS = ("a", "b", "c", "d")   # the missions (categories) a "kortit" or "kuva" block can belong to and the "projektit" filter shows (75.S3)


def _card_id(c):
    """The anchor of a project card: its title's first word, "A1 · Keep the habitat warm" -> "proj-a1"."""
    return "proj-" + re.sub(r"[^a-z0-9]", "", c["title"].split()[0].lower())


def _first_sentence(t):
    m = re.match(r".*?[.?!](?=\s|$)", t)
    return m.group(0) if m else t


def _projects(d, b):
    """The project filter and comparison table of a page (75.S3, "projektit"). Both work without script: the filter is a group of radio
    buttons and `:has()` hides the missions that are not chosen (site.css; a mission whose card is the target of a link stays shown; a
    browser without `:has()` shows everything and no filter); the table is one row per card of the page's "kortit" blocks that have a
    "mission", taken from the cards themselves (project, mission, the first sentence of its text), so nothing is written twice. projektit.js only
    says how many projects are shown and moves a link to a hidden mission."""
    page = next(p for p in d["pages"] if b in p.get("blocks", []))
    missions = [x for x in page["blocks"] if x.get("type") == "kortit" and x.get("mission")]
    cards = [(m["mission"], c) for m in missions for c in m["cards"]]
    label = {x["id"]: x["label"] for x in b["missions"]}
    chips = f'<input type="radio" name="kr-mission" id="kf-all" value="all" checked class="visually-hidden"><label for="kf-all">{esc(b["all"])}</label>'
    chips += "".join(f'<input type="radio" name="kr-mission" id="kf-{x["id"]}" value="{x["id"]}" class="visually-hidden"><label for="kf-{x["id"]}">{esc(x["label"])}</label>' for x in b["missions"])
    head = "".join(f'<th scope="col">{esc(h)}</th>' for h in b["head"])
    extra = ("duration", "level", "result") if len(b["head"]) == 6 else ()
    rows = "".join(f'<tr data-mission="{m}"><th scope="row"><a href="#{_card_id(c)}">{esc(c["title"])}</a></th>'
                   f'<td data-label="{esc(plain_label(b["head"][1]))}">{esc(label[m])}</td><td data-label="{esc(plain_label(b["head"][2]))}">{esc(_first_sentence(c["text"]))}</td>'
                   + "".join(f'<td data-label="{esc(plain_label(h))}">{esc(c[k])}</td>' for h, k in zip(b["head"][3:], extra)) + "</tr>" for m, c in cards)
    note = f'<p class="kr-table-note">{esc(b["note"])}</p>' if b.get("note") else ""
    table = (f'<details class="kr-open kr-compare"><summary>{esc(b["summary"])}</summary><div class="kr-open-body">'
             f'<table class="kr-table"><caption class="visually-hidden">{esc(b["summary"])}</caption><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>{note}</div></details>')
    inner = (f'<fieldset class="kr-filter"><legend>{esc(b["legend"])}</legend><div class="kr-chips">{chips}</div></fieldset>'
             f'<p class="kr-filter-status" role="status" data-one="{esc(b["count_one"])}" data-many="{esc(b["count_many"])}" data-total="{len(cards)}"></p>' + table
             + '<script src="projektit.js" defer></script>')
    return _sec(b["id"], b["title"], inner, b.get("lead", ""), "kr-projects")


def _pic(jid, b, lang, eager=False):
    """The picture of a "kuva" block or of a card's "image" ({"file", "alt"}, and width and height for a raster file): an SVG put into the
    page, or a local raster file."""
    name = b["file"]; f = pic_file(jid, name, lang)
    if f.suffix.lower() == ".svg":
        svg = re.sub(r"^\s*(<\?xml[^>]*\?>\s*)?(<!--.*?-->\s*)*", "", f.read_text(), flags=re.S).strip()
        return f'<div class="kr-fig-pic" role="img" aria-label="{esc(b["alt"])}">{svg}</div>'
    vs = sorted(b.get("variants") or [], key=lambda v: v["width"]) + [{"file": name, "width": int(b["width"])}]
    srcset = (f' srcset="' + ", ".join(f'{PIC_DIR}/{esc(jid)}/{esc(v["file"])} {int(v["width"])}w' for v in vs) + f'" sizes="{esc(b.get("sizes") or "100vw")}"') if len(vs) > 1 else ""
    return (f'<div class="kr-fig-pic"><img src="{PIC_DIR}/{esc(jid)}/{esc(name)}"{srcset} alt="{esc(b["alt"])}" width="{int(b["width"])}" '
            f'height="{int(b["height"])}" ' + ('fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"') + '></div>')


def _credit(u, c):
    """The source line of a picture: one short line, the whole source, author, licence and link in a closed native details (71.5, B3)."""
    if not c: return ""
    link = (f'<a href="{esc(c["url"])}" rel="external noopener" target="_blank">{esc(c["text"])}'
            f'<span class="visually-hidden"> ({esc(u.get("external", "avautuu uuteen välilehteen"))})</span></a>') if c.get("url") else esc(c["text"])
    short = credit_short(c)
    if short:
        return (f'<p class="kr-credit">{esc(u.get("credit_label", "Image"))}: {esc(short)}</p>'
                f'<details class="kr-credit-more"><summary>{esc(u.get("credit_more", "Source and licence"))}</summary><p>{link}</p></details>')
    return f'<p class="kr-credit">{link}</p>'


def _hero_count(d, page, src):
    """A number of the hero's figures, counted from the site's own data: the lessons, the project cards, or the cards of a block of the page."""
    if src == "lessons": return len(lessons(d))
    if src == "projects":
        pg = next(p for p in d["pages"] if any(b.get("type") == "projektit" for b in p.get("blocks", [])))
        return sum(len(b["cards"]) for b in pg["blocks"] if b.get("type") == "kortit" and b.get("mission"))
    return len(next(b for b in page["blocks"] if b.get("id") == src)["cards"])


def _hero(jid, d, b, lang, ctx):
    """The front page's hero (75.C1): the course's sentence, its picture (loaded at once: it is the first thing on the page), the source line
    and three figures that are counted from the pages, never written by hand."""
    u = d.get("ui", {})
    page = next(p for p in d["pages"] if b in p.get("blocks", []))
    im = b["image"]
    stats = "".join(f'<li><strong>{_hero_count(d, page, x["from"])}</strong> <span>{esc(x["label"])}</span></li>' for x in b["stats"])
    return (f'<section class="kr-hero" aria-label="{esc(b["label"])}"><div class="kr-hero-text"><p class="kr-hero-lead">{esc(b["text"])}</p>'
            f'<ul class="kr-hero-stats">{stats}</ul></div>'
            f'<figure class="kr-hero-fig">{_pic(jid, im, lang, eager=True)}<figcaption>{esc(im["caption"])}</figcaption>{_credit(u, im.get("credit"))}</figure></section>')


def _block(jid, d, b, lang, ctx=None):
    ctx = ctx or {}
    u, t = d.get("ui", {}), b["type"]
    has = ctx.get("has") or (lambda href: True)
    if t == "teksti":
        inner = "".join(f"<p>{esc(p)}</p>" for p in b["text"])
        if b.get("box"):
            x = b["box"]
            inner += (f'<div class="kr-join" id="{x["id"]}"><h3>{esc(x["title"])}</h3><ol class="kr-steps">'
                      + "".join(f"<li>{esc(s)}</li>" for s in x["steps"]) + f'</ol><p class="kr-note">{esc(x["note"])}</p></div>')
        return _sec(b["id"], b["title"], inner, b.get("lead", ""), b.get("class", ""))
    if t == "lista":
        if b.get("ordered"): inner = f'<ol class="kr-steps{" " + b["list_class"] if b.get("list_class") else ""}">' + "".join(f"<li>{esc(x)}</li>" for x in b["items"]) + "</ol>"
        else: inner = _ul(b["items"], b.get("list_class", ""))
        return _sec(b["id"], b["title"], inner, b.get("lead", ""), b.get("class", ""))
    if t == "kortit":
        cards = cards_of(jid, lang) if b.get("from") == ITEMS else b["cards"]
        def card(c):
            if c.get("lesson"):   # a card of a lesson: its link and state come from lessons/ (75.S2), never by hand
                ls = lessons(d).get(c["lesson"])
                c = dict(c, href=ls["file"]) if ls and ls["status"] == "live" else dict(c, status="planned")
                c.pop("lesson")
            pic = icon(c["icon"], "ahjo-icon kr-card-icon") if c.get("icon") else ""
            fig = f'<div class="kr-card-fig">{_pic(jid, c["image"], lang)}</div>' if c.get("image") else ""   # 75.S3: an optional picture on top of the card
            cid = f' id="{_card_id(c)}"' if b.get("mission") else ""
            cls = " kr-card-pic" if fig else ""
            tag = (f' <span class="ahjo-tag">{esc(u.get("status", {}).get(c["status"], c["status"]))}</span>' if c.get("status", "valmis") != "valmis" else "")
            if c.get("href"):
                return (f'<li class="kr-card kr-link-card{cls}"{cid}><a href="{c["href"]}">{fig}{pic}<span class="kr-card-t">{esc(c["title"])}</span>'
                        f'<span class="kr-card-x">{esc(c["text"])}</span></a></li>')
            return f'<li class="kr-card{cls}"{cid}>{fig}{pic}<h3>{esc(c["title"])}{tag}</h3><p>{esc(c["text"])}</p></li>'
        inner = f'<ul class="kr-cards{" " + b["variant"] if b.get("variant") else ""}">' + "".join(card(c) for c in cards) + "</ul>"
        if b.get("list"): inner += _ul(b["list"], b.get("list_class", ""))
        m = b.get("mission")
        return _sec(b["id"], b["title"], inner, b.get("lead", ""), "kr-mission" if m else "", f' data-mission="{m}"' if m else "")
    if t == "projektit": return _projects(d, b)
    if t == "hero": return _hero(jid, d, b, lang, ctx)
    if t == "rata": return _track(d, b)
    if t == "logi": return _log(d, b)
    if t == "lokirivi": return _log_row(d, b, ctx.get("file"))
    if t == "linkit":
        def link(l):
            if l.get("url"):
                return (f'<a href="{esc(l["url"])}" rel="external noopener" target="_blank">{esc(l["title"])}'
                        f'<span class="visually-hidden"> ({esc(u.get("external", "avautuu uuteen välilehteen"))})</span></a>')
            return f'<a href="{esc(l["href"])}">{esc(l["title"])}</a>'
        return _sec(b["id"], b["title"], "<ul>" + "".join(f"<li>{link(l)}</li>" for l in b["links"]) + "</ul>", b.get("lead", ""))
    if t == "pikavalikko":
        return (f'<nav class="kr-quick" aria-labelledby="h-kr-quick"><h2 id="h-kr-quick" class="visually-hidden">{esc(b["title"])}</h2><ol>'
                + "".join(f'<li><a href="{esc(q["href"])}"><span class="kr-quick-n" aria-hidden="true">{i}</span><span>{esc(q["q"])}</span></a></li>'
                          for i, q in enumerate(b["items"], 1)) + '</ol></nav>')
    if t == "nyt":
        season = blocks_of(d, "kausi")
        phase = season[0][1]["phases"][b["phase"] - 1]["title"] if b["phase"] and season else ""
        body = (f'<p>{esc(b["text"])}</p>' if b["text"] else f'<p class="kr-empty">{esc(u["now_empty"])}</p>')
        body += (f'<p class="kr-now-phase"><strong>{esc(u["now_phase"])}</strong> <a href="{season[0][0]["file"]}#vaihe-{b["phase"]}">{esc(phase)}</a></p>' if phase else "")
        body += (f'<p class="kr-now-date">{esc(u["now_updated"])} {esc(b["updated"])}</p>' if b["text"] else "")
        return _sec(b["id"], b["title"], f'<div class="kr-now">{body}</div>')
    if t == "kokemukset":
        photos, quotes = ctx.get("photos", ""), ctx.get("quotes", "")
        past = "".join(f'<article class="kr-past" id="{p["id"]}" aria-labelledby="h-{p["id"]}"><h4 id="h-{p["id"]}">{esc(p["title"])}</h4><p>{esc(p["text"])}</p>'
                       + (photos if p.get("photos") else "") + '</article>' for p in b["past"])
        comp = (f'<h3 id="aiemmat">{esc(b["past_h"])}</h3>{past}'
                + (f'<h3 id="kokemuksia">{esc(b["experiences_h"])}</h3>{quotes}' if quotes else "")
                + f'<h3 id="tulevat">{esc(b["upcoming_h"])}</h3><div class="kr-upcoming"><p>{esc(b["upcoming"])}</p><ul>'
                + "".join(f"<li>{_ext(u, l)}</li>" for l in b["upcoming_links"]) + '</ul></div>')
        return _sec(b["id"], b["title"], comp, b.get("lead", ""))
    if t == "sarakkeet":
        cols = "".join(f'<div class="kr-ahjo-col"><h3>' + (f'<a href="{c["href"]}">{esc(c["title"])}</a>' if c["href"] else esc(c["title"])) + f'</h3>{_ul(c["items"])}</div>'
                       for c in b["cols"])
        return _sec(b["id"], b["title"], f'<div class="kr-ahjo">{cols}</div><p class="kr-note">{esc(b["note"])}</p>', b.get("lead", ""))
    if t == "johdanto":
        n = b["notice"]
        return (f'<p>{esc(b["text"])}</p><p class="notice kr-safety-first" role="note">{icon(n["icon"])}<span>{esc(n["text"])} '
                f'<a href="{n["href"]}">{esc(n["link"])}<span aria-hidden="true"> →</span></a></span></p>')
    if t == "polku":
        ref = ctx.get("ref") or (lambda rid: None)
        out = '<ol class="kr-stage-index">' + "".join(f'<li><a href="#{s["id"]}">{esc(s["title"])}</a></li>' for s in b["stages"]) + '</ol>'
        for i, s in enumerate(b["stages"], 1):
            refs = [r for r in (ref(x) for x in s["refs"]) if r]
            links = [_ext(u, l) for l in s["links"]]
            inner = [f'<a href="{x["href"]}">{esc(x["title"])}</a>' for x in s.get("inner", [])]
            side = ((f'<h4>{esc(u["official"])}</h4><ul>' + "".join(f"<li>{x}</li>" for x in links) + '</ul>' if links else "")
                    + (f'<h4>{esc(u["see_also"])}</h4><ul>' + "".join(f"<li>{x}</li>" for x in inner) + '</ul>' if inner else "")
                    + (f'<h4>{esc(u["physics"])}</h4><ul>' + "".join(f'<li><a href="{href}">{esc(title)}</a></li>' for title, href in refs) + '</ul>' if refs else ""))
            out += (f'<section class="kr-stage" id="{s["id"]}" aria-labelledby="h-{s["id"]}"><header class="kr-stage-head"><span class="kr-stage-n" aria-hidden="true">{i}</span>'
                    f'<h2 id="h-{s["id"]}"><span class="kr-stage-k">{esc(u["stage_n"].replace("{n}", str(i)))}</span> {esc(s["title"])}</h2></header>'
                    f'<p class="kr-goal"><strong>{esc(u["goal"])}:</strong> {esc(s["goal"])}</p>'
                    f'<div class="kr-stage-grid"><div><h3>{esc(u["topics"])}</h3>{_ul(s["topics"])}'
                    + (f'<p class="kr-note">{esc(s["note"])}</p>' if s.get("note") else "")
                    + f'</div><div class="kr-stage-do"><div class="kr-box kr-box-practice"><h3>{esc(u["practice"])}</h3><p>{esc(s["practice"])}</p></div>'
                    f'<div class="kr-box kr-box-mentor"><h3>{icon("people")}{esc(u["mentor_tip"])}</h3><p>{esc(s["mentor"])}</p></div>'
                    f'<div class="kr-box kr-box-show"><h3>{esc(u["show"])}</h3><p>{esc(s["show"])}</p></div></div></div>'
                    + (f'<div class="kr-stage-links">{side}</div>' if side else "") + '</section>')
        return out
    if t == "ohjelinkit":
        return _sec(b["id"], b["title"], '<ul class="kr-guides">' + "".join(f'<li>{_ext(u, g)}<span>{esc(g["text"])}</span></li>' for g in b["guides"]) + '</ul>'
                    + f'<p class="kr-note">{esc(b["note"])}</p>', b.get("lead", ""))
    if t == "kausi":
        phases = '<ol class="kr-phases">' + "".join(
            f'<li class="kr-phase" id="vaihe-{i}"><h3><span class="kr-phase-n" aria-hidden="true">{i}</span>{esc(ph["title"])}</h3><p>{esc(ph["text"])}</p>'
            f'<p class="kr-phase-q"><strong>{esc(u["phase_questions"])}:</strong> {esc(" ".join(ph["questions"]))}</p>'
            f'<p class="kr-phase-o"><strong>{esc(u["phase_output"])}:</strong> {esc(ph["output"])}</p></li>' for i, ph in enumerate(b["phases"], 1)) + '</ol>'
        return _sec(b["id"], b["title"], phases + f'<p class="kr-note">{esc(b["note"])}</p>')
    if t == "paivakirja":
        txt = template_text(b)
        more = b.get("more_link")
        diary = (f'<ol class="kr-diary-q">' + "".join(f"<li>{esc(q)}</li>" for q in b["questions"]) + '</ol>'
                 f'<div class="kr-template"><pre id="kr-pohja" tabindex="0">{esc(txt)}</pre><div class="kr-template-actions">'
                 f'<button type="button" class="kr-btn" data-copy="kr-pohja" data-copied="{esc(u["copied"])}" hidden>{icon("copy")}{esc(u["copy"])}</button>'
                 f'<a class="kr-btn" href="data:text/plain;charset=utf-8,{quote(txt)}" download="{esc(b["template_name"])}">{icon("download")}{esc(u["download"])} (.txt)</a>'
                 f'<span class="kr-copied" role="status" aria-live="polite"></span></div></div>'
                 f'<p>{esc(b["where"])}</p><p>{esc(b["notebook"])} {_ext(u, b["notebook_link"])}</p>'
                 + (f'<p>{esc(b["more"])} <a href="{more["href"]}">{esc(more["title"])}<span aria-hidden="true"> →</span></a></p>' if more and has(more["href"]) else ""))
        return _sec(b["id"], b["title"], diary, b.get("lead", ""))
    if t == "periaate":
        return f'<figure class="kr-principle"><blockquote><p>{esc(b["text"])}</p></blockquote></figure>'
    if t == "rinnakkain":
        return '<div class="kr-two">' + "".join(_block(jid, d, x, lang, ctx) for x in b["blocks"]) + '</div>'
    if t == "kappale":
        return f'<p{f" class={chr(34)}{b["class"]}{chr(34)}" if b.get("class") else ""}>{esc(b["text"])}</p>'
    if t == "taidot":
        skills = '<ul class="kr-cards kr-skills">' + "".join(
            f'<li class="kr-card"><h3>{esc(k["title"])}</h3><p class="kr-signs-h">{esc(u["signs"])}</p>{_ul(k["signs"])}'
            f'<p class="kr-evidence"><strong>{esc(u["evidence"])}:</strong> {esc(k["evidence"])}</p></li>' for k in b["skills"]) + '</ul>'
        return _sec(b["id"], b["title"], skills + f'<p>{esc(b["how"])}</p><p class="kr-note">{esc(b["note"])}</p><p>{esc(b["after"])}</p>', b.get("lead", ""))
    if t == "kuva":
        pic = _pic(jid, b, lang)
        credit = _credit(u, b.get("credit"))
        fid = (f' id="{esc(b["id"])}"' if b.get("id") else "") + (f' data-mission="{b["mission"]}"' if b.get("mission") else "")
        return f'<figure class="kr-fig{" kr-mission" if b.get("mission") else ""}{" kr-fig-wide" if b.get("wide") else ""}{" kr-fig-" + b["size"] if b.get("size") in ("small", "medium") else ""}"{fid}>{pic}<figcaption>{esc(b["caption"])}</figcaption>{credit}</figure>'
    if t == "kuvapari":
        figs = ""
        for im in b["images"]:
            im = dict(im, sizes=PAIR_SIZES)
            head = f'<h3 class="kr-pair-label">{esc(im["label"])}</h3>' if im.get("label") else ""
            figs += (f'<figure class="kr-fig kr-pair-fig" style="--ar:{im["width"] / im["height"]:.3f}">{head}{_pic(jid, im, lang)}'
                     f'<figcaption>{esc(im["caption"])}</figcaption>{_credit(u, im.get("credit"))}</figure>')
        cols = " ".join(f"minmax(0,{im['width'] / im['height']:.3f}fr)" for im in b["images"])
        inner = (f'<div class="kr-pair-grid" style="--cols:{cols}">{figs}</div>'
                 + (f'<p class="kr-pair-note">{esc(b["note"])}</p>' if b.get("note") else "")
                 + (f'<p class="kr-pair-q">{esc(b["question"])}</p>' if b.get("question") else ""))
        return _sec(b["id"], b["title"], inner, b.get("lead", ""), "kr-pair")
    if t == "kuvapiste":
        im, m, z = b["image"], b["marker"], b.get("zoom")
        zoom = (f'<div class="kr-dot-zoom"><img src="{PIC_DIR}/{esc(jid)}/{esc(z["file"])}" alt="{esc(z["alt"])}" width="{int(z["width"])}" height="{int(z["height"])}" '
                f'loading="lazy" decoding="async"><span>{esc(z["label"])}</span></div>') if z else ""
        mark = (f'<span class="kr-dot-mark" style="--x:{float(m["x"]) * 100:.2f}%;--y:{float(m["y"]) * 100:.2f}%"><span class="kr-dot-ring" aria-hidden="true"></span>'
                f'<span class="kr-dot-label">{esc(m["label"])}</span></span>')
        fig = (f'<figure class="kr-fig kr-dot-fig"><div class="kr-dot-frame">{_pic(jid, dict(im, sizes=DOT_SIZES), lang)}{mark}{zoom}</div>'
               f'<figcaption>{esc(im["caption"])}</figcaption>{_credit(u, im.get("credit"))}</figure>')
        inner = fig + "".join(f'<p class="kr-dot-text">{esc(x)}</p>' for x in b.get("text", [])) + (f'<p class="kr-pair-q">{esc(b["question"])}</p>' if b.get("question") else "")
        return _sec(b["id"], b["title"], inner, b.get("lead", ""), "kr-dot")
    if t == "taulukko":
        return _sec(b["id"], b["title"], _table_html(b, b.get("caption") or b["title"]), b.get("lead", ""))
    if t == "simulaatio": return _sim_card(jid, b, lang)
    if t == "avattava":
        oid = f' id="{esc(b["id"])}"' if b.get("id") else ""
        return (f'<details class="kr-open"{oid}><summary>{esc(b["summary"])}</summary>'
                f'<div class="kr-open-body">' + "".join(_open_inner(x) for x in b["blocks"]) + '</div></details>')
    if t == "vertailu":
        def cell(c, h):
            c = c if isinstance(c, dict) else {"t": c}
            bar = f'<span class="kr-cmp-bar" aria-hidden="true" style="--rel:{float(c["rel"]):.4g}"></span>' if "rel" in c else ""
            return f'<td data-label="{esc(plain_label(h))}"><span class="kr-cell">{esc(c["t"])}</span>{bar}</td>'
        rows = "".join(f'<tr><th scope="row">{esc(r["label"])}</th>' + "".join(cell(c, h) for h, c in zip(b["head"], r["cells"])) + "</tr>" for r in b["rows"])
        inner = (f'<table class="kr-table kr-cmp" data-cmp="{esc(b["title"])}"><caption class="visually-hidden">{esc(b["title"])}</caption><thead><tr><td></td>'
                 + "".join(f'<th scope="col">{esc(h)}</th>' for h in b["head"]) + f'</tr></thead><tbody>{rows}</tbody></table>'
                 + (f'<p class="kr-note">{esc(b["note"])}</p>' if b.get("note") else ""))
        return _sec(b["id"], b["title"], inner, b.get("lead", ""))
    if t == "varoitukset":
        return (f'<p class="notice" role="note"><span class="ahjo-badge planned">{esc(u["draft_badge"])}</span> {esc(b["draft"])}</p>'
                f'<p class="kr-stop" role="note">{icon("power")}<strong>{esc(b["stop"])}</strong></p>')
    if t == "roolit":
        roles = "".join(f'<div class="kr-role kr-role-{r["who"]}"><h3>{esc(u["mentor_side"] if r["who"] == "mentor" else u["teacher_side"])}</h3>{_ul(r["items"])}</div>' for r in b["roles"])
        return _sec(b["id"], b["title"], f'<div class="kr-roles">{roles}</div><p class="kr-note"><strong>{esc(b["note"])}</strong></p>')
    if t == "turva-aiheet":
        out = '<div class="kr-safety-grid">'
        for x in b["topics"]:
            out += (f'<section class="kr-safety" id="{x["id"]}" aria-labelledby="h-{x["id"]}"><h2 id="h-{x["id"]}">{icon(x["icon"])}{esc(x["title"])}</h2>{_ul(x["do"])}'
                    f'<p class="kr-teacher"><strong>{esc(u["teacher_side"])}:</strong> {esc(x["teacher"])}</p></section>')
        return out + '</div>'
    if t == "loppulinkit":
        l = b.get("link")
        return (f'<p>{esc(b["text"])}' + (f' <a href="{l["href"]}">{esc(l["title"])}<span aria-hidden="true"> →</span></a>' if l and has(l["href"]) else "") + '</p>'
                f'<p class="kr-links">{esc(u["official"])}: ' + ", ".join(_ext(u, x) for x in b["links"]) + '</p>')
    raise ValueError(f"jaksot: unknown block type {t!r}")


def template_text(b): return "\n".join(b["template"]) + "\n"


def _lesson_range(u, ph):
    a, z = ph["lessons"]
    return f'{u.get("lessons", "Lessons")} {a}\u2013{z}'


def _track(d, b):
    """The Flight Plan: a track of the phases (a row on a wide screen, a column on a phone) and under it each phase's lesson
    cards (number, phase, title, state, link), all from lessons/ (75.S2)."""
    u = d.get("ui", {}); L = lessons(d); st = u.get("state", {})
    stops = "".join(f'<li><a href="#{x["id"]}"><b class="fp-roman" aria-hidden="true">{esc(x["roman"])}</b><span class="fp-name">{esc(x["name"])}</span>'
                    f'<span class="fp-range">{esc(_lesson_range(u, x))}</span></a></li>' for x in b["phases"])
    out = f'<nav class="fp-track" id="{b["id"]}" aria-label="{esc(b["title"])}"><ol>{stops}</ol></nav>'
    for x in b["phases"]:
        cards = ""
        for n in range(x["lessons"][0], x["lessons"][1] + 1):
            ls = L.get(n)
            if not ls: continue
            live = ls["status"] == "live"
            body = (f'<span class="fp-card-n">{esc(u.get("lesson", "Lesson"))} {n}</span>'
                    + ("" if live else f'<span class="fp-card-state">{esc(st.get(ls["status"], ls["status"]))}</span>') +   # only a lesson that is not open says its state; an open one is a link
                    f'<span class="fp-card-t">{esc(ls["title"])}</span><span class="fp-card-q">{esc(ls["question"])}</span>')
            cards += (f'<li class="fp-card"><a href="{ls["file"]}">{body}</a></li>' if live
                      else f'<li class="fp-card fp-planned"><div>{body}</div></li>')
        out += (f'<section class="ahjo-sec kr-sec fp-phase" id="{x["id"]}" aria-labelledby="h-{x["id"]}"><h2 id="h-{x["id"]}">{esc(x["title"])} '
                f'<span class="fp-h-range">{esc(_lesson_range(u, x))}</span></h2><p class="ahjo-sec-lead">{esc(x["lead"])}</p>'
                f'<ol class="fp-cards">{cards}</ol></section>')
    return out


def log_block(d):
    """The unit's Mission Log block (type "logi"), or None: the one place that says what the printable log is made of."""
    return next((b for p in d.get("pages", []) for b in p.get("blocks", []) if b.get("type") == "logi"), None)


def log_file(d):
    return next((p["file"] for p in d.get("pages", []) for b in p.get("blocks", []) if b.get("type") == "logi"), None)


def log_entries(d, b=None):
    """[{id, title, lessons: [numbers]}]: the entries of the printable Mission Log (work queue 75.S4). A block with "milestones"
    ({id, title, lessons: [first, last]}) names them; one without has one entry for each open lesson, taken from lessons/."""
    b = b or log_block(d) or {}; L = lessons(d); u = d.get("ui", {})
    if b.get("milestones"):
        return [{"id": m["id"], "title": m["title"], "lessons": [n for n in range(m["lessons"][0], m["lessons"][1] + 1) if n in L and L[n]["status"] == "live"]} for m in b["milestones"]]
    return [{"id": f"log-{n}", "title": f'{u.get("lesson", "Lesson")} {n} \u00b7 {v["title"]}', "lessons": [n]} for n, v in sorted(L.items()) if v["status"] == "live"]


def log_prompts(d, n):
    """The Mission Log questions a lesson itself asks: the items of its page's "wrapup" block (nothing is written twice)."""
    p = next((x for x in d.get("pages", []) if lesson_number(x.get("file")) == n), {})
    w = next((x for x in p.get("blocks", []) if x.get("id") == "wrapup" and isinstance(x.get("items"), list)), None)
    return [str(i) for i in w["items"]] if w else []


def _log(d, b):
    """The Mission Log as a printable list: for each entry its lessons (linked), the questions those lessons ask, and ruled boxes to write in
    (date, what I did, what I learned, evidence or link). Plain text and empty boxes: no input, no form, no script; it saves and sends nothing."""
    u = d.get("ui", {}); L = lessons(d); out = ""
    for e in log_entries(d, b):
        ns = e["lessons"]
        links = "".join(f'<a href="{L[n]["file"]}">{esc(u.get("lesson", "Lesson"))} {n}</a>' for n in ns)
        qs = "".join(f'<li><span class="ml-q-n">{esc(u.get("lesson", "Lesson"))} {n}.</span> {esc(q)}</li>' for n in ns for q in log_prompts(d, n))
        fields = "".join(f'<div class="ml-field"><p class="ml-label">{esc(f)}</p><div class="ml-box ml-box-{k}" aria-hidden="true"></div></div>' for k, f in enumerate(b["fields"]))
        out += (f'<li class="ml-entry" id="{esc(e["id"])}"><h3>{f'<a href="{L[ns[0]]["file"]}">{esc(e["title"])}</a>' if len(ns) == 1 else esc(e["title"])}</h3>'
                + (f'<p class="ml-from">{esc(u.get("lessons", "Lessons"))}: {links}</p>' if len(ns) > 1 else "")
                + (f'<div class="ml-prompts"><p class="ml-k">{esc(b.get("prompts", ""))}</p><ul>{qs}</ul></div>' if qs else "")
                + f'<div class="ml-fields">{fields}</div></li>')
    note = f'<p class="ml-note">{esc(b["note"])}</p>' if b.get("note") else ""
    return _sec(b["id"], b["title"], note + f'<ol class="ml-list">{out}</ol>', b.get("lead", ""), "ml")


def _log_row(d, b, file):
    """\"Add this to your Mission Log\": a row on a lesson page with what to write down and a link to the entry that holds this lesson."""
    u = d.get("ui", {}); lf = log_file(d)
    n = lesson_number(file)
    e = next((x for x in log_entries(d) if n in x["lessons"]), None)
    href = f"{lf}#{e['id']}" if lf and e else (lf or "")
    return (f'<aside class="ml-add" id="{esc(b["id"])}" aria-label="{esc(u.get("log_add", "Add this to your Mission Log"))}">'
            f'<p class="ml-add-k">{esc(u.get("log_add", "Add this to your Mission Log"))}</p><p class="ml-add-t">{esc(b["text"])}</p>'
            + (f'<a class="ml-add-a" href="{href}">{esc(u.get("log_open", "Open the Mission Log"))}</a>' if href else "") + '</aside>')


def _lesson_where(d, file):
    """The line under a lesson page's menu: its phase and its number."""
    n = lesson_number(file); ls = lessons(d).get(n) if n else None
    if not ls or not ls["phase"]: return ""
    u = d.get("ui", {}); total = len(lessons(d))
    return (f'<p class="fp-where">{esc(u.get("phase", "Phase"))} {esc(ls["phase"]["roman"])} \u00b7 {esc(ls["phase"]["name"])} \u00b7 '
            f'{esc(u.get("lesson", "Lesson"))} {n} {esc(u.get("of", "of"))} {total}</p>')


def _lesson_pager(d, file):
    """Previous and next live lesson and a link back to the Flight Plan, under a lesson page."""
    n = lesson_number(file)
    if n is None: return ""
    u = d.get("ui", {}); prev, nxt = live_neighbours(d, n)
    def side(ls, rel, label):
        if not ls: return '<span class="fp-pager-gap"></span>'
        return (f'<a rel="{rel}" class="fp-pager-{rel}" href="{ls["file"]}"><span class="fp-pager-l">{esc(label)}</span>'
                f'<span class="fp-pager-t">{esc(u.get("lesson", "Lesson"))} {ls["n"]} \u00b7 {esc(ls["title"])}</span></a>')
    up = track_file(d)
    mid = f'<a class="fp-pager-up" href="{up}">{esc(u.get("flight_plan", "Flight Plan"))}</a>' if up else ""
    return (f'<nav class="fp-pager" aria-label="{esc(u.get("pager_label", "Lesson navigation"))}">{side(prev, "prev", u.get("prev", "Previous lesson"))}{mid}'
            f'{side(nxt, "next", u.get("next", "Next lesson"))}</nav>')


def menu(d, current):
    """The unit's own menu: its pages by their "nav" names, this page marked; nothing for a unit of one page."""
    items = [(p["file"], p.get("nav") or p["title"]) for p in d["pages"] if lesson_number(p["file"]) is None and p.get("menu", True)]   # the lessons are on the Flight Plan, not in the menu; a page with "menu": false (a project page) is reached from its card
    if len(items) < 2: return ""
    here = "page"
    if lesson_number(current) is not None: current, here = track_file(d), "true"   # on a lesson page the Flight Plan is the page it belongs to
    label = d.get("ui", {}).get("nav_label") or d.get("_course_title") or d.get("title", "")
    return _nav("ahjo-nav kr-nav", label, items, current, here)


STAGE_MIN, STAGE_MAX = 2, 7
_SEC_RE = re.compile(r'^<section class="([^"]*)" id="([^"]*)" aria-labelledby="[^"]*"><h2 id="[^"]*">(.*?)</h2>(.*)</section>$', re.S)
_ITEMS = {"lista": "items", "taulukko": "rows", "kortit": "cards"}


def _stage_block(jid, d, b, lang, ctx, cls=""):
    """One block of a lesson's stage: the block as before, its heading one level down (the stage has the h2), and as a closed
    box (title and the number of its items; print opens it) when the block says "open": false."""
    h = _block(jid, d, b, lang, ctx)
    if b["type"] == "simulaatio": return h.replace("<h2 ", "<h3 ", 1).replace("</h2>", "</h3>", 1)
    m = _SEC_RE.match(h)
    if not m: return h
    c, id_, title, rest = m.groups()
    if b.get("open") is False:
        n = len(b.get(_ITEMS.get(b["type"], ""), [])) if b["type"] in _ITEMS else 0
        cnt = f'<span class="jk-cnt">{n}</span>' if n else ""
        return f'<details class="jk-more {cls}" id="{id_}"><summary>{title}{cnt}</summary><div class="jk-more-body">{rest}</div></details>'.replace("  ", " ")
    return f'<section class="{c} jk-blk {cls}" id="{id_}" aria-labelledby="h-{id_}"><h3 id="h-{id_}">{title}</h3>{rest}</section>'.replace("  ", " ")


def _entry_ids(e):
    if isinstance(e, str): return [e]
    if isinstance(e, list): return list(e)
    if isinstance(e, dict): return [x for k in ("beside", "task", "extra") for x in e.get(k, [])]
    return []


def _stage_entry(jid, d, by, e, lang, ctx):
    one = lambda i, cls="": _stage_block(jid, d, by[i], lang, ctx, cls)
    if isinstance(e, str): return one(e)
    if isinstance(e, list): return '<div class="jk-pair">' + "".join(one(i) for i in e) + "</div>"
    if "beside" in e:
        pic, side = e["beside"]
        return f'<div class="jk-open"><div class="jk-open-pic">{one(pic)}</div><aside class="jk-goals">{one(side)}</aside></div>'
    q, sol = e["task"]
    task = one(q, "jk-task-q")
    extra = "".join(one(i) for i in e.get("extra", []))
    return f'<article class="jk-task">{task}{extra}{_block(jid, d, by[sol], lang, ctx)}</article>'


def _stages_html(jid, d, p, lang, ctx):
    by = {b["id"]: b for b in p["blocks"] if b.get("id")}
    bar = "".join(f'<li><a href="#s-{esc(s["id"])}"><b aria-hidden="true">{i}</b><span>{esc(s["title"])}</span></a></li>' for i, s in enumerate(p["stages"], 1))
    n = len(p["stages"])
    label = d.get("ui", {}).get("stage_label") or i18n.T("en" if english_only(jid, lang) else lang)("units.stage_label")   # not nav_label: that names the unit's menu, and two navs may not share a name (TSC-7 P2-1)
    nav = (f'<nav class="jk-stagebar" aria-label="{esc(label)}" data-total="{n}"><ol class="jk-chips">{bar}</ol>'
           f'<button type="button" class="jk-phone" aria-expanded="false" hidden><span class="jk-phone-n">1/{n}</span> <span class="jk-phone-t">{esc(p["stages"][0]["title"])}</span></button></nav>')
    out = ""
    for i, s in enumerate(p["stages"], 1):
        body = "".join(_stage_entry(jid, d, by, e, lang, ctx) for e in s["blocks"])
        out += (f'<section class="jk-stage" id="s-{esc(s["id"])}" aria-labelledby="h-s-{esc(s["id"])}"><h2 id="h-s-{esc(s["id"])}">'
                f'<b class="jk-stage-n" aria-hidden="true">{i}</b>{esc(s["title"])}</h2>{body}</section>')
    return nav + out + '<script src="jakso-vaiheet.js" defer></script>'


def _partners(jid, d, edge=False):
    """The unit's partner logos ("partners": [{"file", "alt", "width", "height"}], files of kuvat/, shown unaltered, no link, no text): a strip
    at the foot of every page; on the first page also at the right edge of the hero's row (75.I, teacher 2026-12-13)."""
    ps = d.get("partners")
    if not ps: return ""
    imgs = "".join(f'<li><img src="{PIC_DIR}/{esc(jid)}/{esc(x["file"])}" alt="{esc(x["alt"])}" width="{int(x["width"])}" height="{int(x["height"])}" loading="lazy" decoding="async"></li>' for x in ps)
    return f'<aside class="kr-partners{" kr-partners-edge" if edge else ""}" lang="en" aria-label="{esc(d.get("ui", {}).get("partners", "Partners"))}"><ul>{imgs}</ul></aside>'


def page_body(jid, d, file, lang=i18n.SOURCE, ctx=None):
    """The body HTML of one page of a unit written as pages. ctx (all optional): "head" (the title block of a page that
    is also a course page of the registry: it stands in place of the unit's own heading), "ref" (chapter id -> (title,
    href) where the chapter is published), "has" (href -> whether that page is built), "photos", "quotes" (the
    course's, as HTML)."""
    ctx = {**(ctx or {}), "file": file}
    p = next(x for x in d["pages"] if x["file"] == file)
    notes = ctx.get("notes", "")       # a course page's status and language notice (71.5, B2): below the first text block, not above the picture
    if ctx.get("head") is not None:
        head = re.sub(r'<p class="local-desc">.*?</p>', "", ctx["head"])   # the description is the page's meta line; the intro says it on the page
    else:
        head = (f'<header class="kr-head"><p class="ahjo-eyebrow">{esc(d.get("_course_title") or d.get("title", ""))}</p><h1>{esc(p["title"])}</h1>'
                f'<p class="lead">{esc(p["lead"])}</p></header>')
    if file == d["pages"][0]["file"]: head = _partners(jid, d, edge=True) + head   # the front page's right edge (wide screens only; CSS)
    blocks = [] if p.get("stages") else [_block(jid, d, b, lang, ctx) for b in p["blocks"]]
    if notes and blocks:
        at = next((i for i, b in enumerate(p["blocks"]) if b["type"] in ("johdanto", "teksti", "kappale", "hero")), None)
        if at is None: at = next((i for i, b in enumerate(p["blocks"]) if b["type"] == "kuva"), -1)
        blocks.insert(at + 1, notes)
    inner = menu(d, file) + _lesson_where(d, file) + ("".join(blocks) if blocks else _stages_html(jid, d, p, lang, ctx)) + _lesson_pager(d, file)
    inner += _partners(jid, d)
    if english_only(jid, lang):   # the unit is written in English and served as it is in every site language: its words are English (71.5, B1)
        inner = f'<div class="kr-en" lang="en">{inner}</div>'
    return head + inner


CREDIT_SHORT = re.compile(r"(?:Image credit|Photo credit|Credit):\s*([^.]+?)\s*\.(?:\s|$)")


def credit_short(c):
    """The short line of a picture's credit: the credit's own "short", else the name after "Image credit:", "Photo credit:"
    or "Credit:" in its text ("NASA/JPL-Caltech/MSSS"); "" for a credit that has neither (it is then shown whole, as before)."""
    if c.get("short"): return c["short"]
    m = CREDIT_SHORT.search(c["text"])
    return m.group(1) if m else ""


def english_only(jid, lang=i18n.SOURCE):
    """True when the unit's header course is taught in English, the site's `lang` is another one and the unit has no
    translation file for it: the page is the unit's English text inside a Finnish (or fi-easy) site. Such content is
    marked lang="en" and never gets Finnish soft hyphens (scripts/tablefit.py)."""
    import local_courses
    code = (header(jid) or {}).get("course")
    c = local_courses.load().get(code) if code else None
    L = c.get("language") if c else None
    return L == "en" and lang != "en" and data_file(jid, lang) == source(jid)


def pages(jid, lang=i18n.SOURCE, ctx=None):
    """[(file, title, lead, body HTML)] of a unit written as "pages", in `lang`."""
    d = load(jid, lang)
    if not generic(d): return []
    return [(p["file"], p.get("title", ""), p.get("lead", ""), page_body(jid, d, p["file"], lang, ctx)) for p in d["pages"]]


def course_unit(code):
    """The id of the unit whose header names `code` as the course whose page is its first page, or None (71.1 PR 2.2:
    a course of the registry drawn from a unit's blocks, as Kilparobotiikka is, without a page module of its own)."""
    return next((j for j in ids() if (header(j) or {}).get("course") == code), None)


def front_row(jid, lang=i18n.SOURCE):
    """{icon, title, text, href} of a live generic unit's row on the front page, or None (a unit that is a course of
    the registry has its row from there)."""
    d = load(jid, lang)
    if not generic(d) or d["jakso"].get("status") != "live" or d["jakso"].get("course") or not d.get("front"): return None
    return dict(d["front"], href=d["pages"][0]["file"])


NEEDS = {   # what each block type must have (a list unless said otherwise), beyond id and title for a section
    "teksti": ("text",), "lista": ("items",), "linkit": ("links",), "pikavalikko": ("items",), "kokemukset": ("past", "upcoming_links"),
    "sarakkeet": ("cols",), "polku": ("stages",), "ohjelinkit": ("guides",), "kausi": ("phases",), "paivakirja": ("questions", "template"),
    "rinnakkain": ("blocks",), "taidot": ("skills",), "roolit": ("roles",), "turva-aiheet": ("topics",), "loppulinkit": ("links",), "taulukko": ("head", "rows"), "vertailu": ("head", "rows"),
    "simulaatio": ("howto", "model", "calc"), "avattava": ("blocks",), "projektit": ("missions", "head"), "logi": ("fields",),
}


def _hero_problems(jid, d, p, b, bw):
    """Errors in a hero block (75.C1): text, label, an image with alt, caption, size and source, and figures counted from the pages."""
    errs = []
    if not (b.get("text") and b.get("label")): errs.append(f"{bw}: a hero has text and label")
    im = b.get("image")
    if not (isinstance(im, dict) and im.get("alt") and im.get("caption") and im.get("file")): errs.append(f"{bw}: image is {{file, alt, caption, width, height, credit}}"); return errs
    f = DIR / jid / PICS / im["file"]
    if pathlib.Path(im["file"]).suffix.lower() not in RASTER or not f.is_file(): errs.append(f"{bw}: image file is a raster file of jaksot/{jid}/{PICS}/")
    elif f.stat().st_size > MAX_RASTER: errs.append(f"{bw}: {im['file']} is over {MAX_RASTER // 1000} kB")
    if not all(isinstance(im.get(k), int) and im[k] > 0 for k in ("width", "height")): errs.append(f"{bw}: the image has width and height in pixels")
    if not (isinstance(im.get("credit"), dict) and im["credit"].get("text")): errs.append(f"{bw}: a hero photo has its source (credit)")
    st = b.get("stats")
    if not (isinstance(st, list) and st and all(isinstance(x, dict) and x.get("label") and x.get("from") for x in st)): errs.append(f"{bw}: stats is a list of {{from, label}}"); return errs
    for x in st:
        try: n = _hero_count(d, p, x["from"])
        except Exception: errs.append(f"{bw}: stat {x['from']!r} is lessons, projects or the id of a block with cards on the page"); continue
        if n < 1: errs.append(f"{bw}: stat {x['from']!r} counts nothing")
    return errs


def _sim_problems(jid, b, bw, on_page, inside):
    """Errors in a simulaatio block: the folder and its sim.js, the strings, the lead, the three boxes, one card on a page."""
    errs = []
    name = b.get("sim") or ""
    if not SIM_NAME.fullmatch(name): errs.append(f"{bw}: sim is the name of a folder of assets/sims/{jid}/ (lower case, digits, hyphens)")
    elif not (sim_folder(jid, name) / "sim.js").is_file(): errs.append(f"{bw}: no simulation assets/sims/{jid}/{name}/sim.js")
    else:
        if "__(" in (sim_folder(jid, name) / "sim.js").read_text() and name not in i18n.strings(i18n.SOURCE).get("sims", {}):
            errs.append(f'{bw}: the simulation\'s texts are lang/fi.json "sims" -> "{name}", which has no such block')
    if b.get("id") == "sim": errs.append(f'{bw}: id "sim" is the card\'s own')
    if not (isinstance(b.get("lead"), str) and b["lead"].strip()): errs.append(f"{bw}: a lead of at most {SIM_LEAD_WORDS} words")
    elif len(b["lead"].split()) > SIM_LEAD_WORDS: errs.append(f"{bw}: the lead is over {SIM_LEAD_WORDS} words; the longer text goes in howto, model or calc")
    for k in ("howto", "model", "calc"):
        if isinstance(b.get(k), list) and not all(isinstance(x, str) and x.strip() for x in b[k]): errs.append(f"{bw}: {k} is a list of paragraphs")
    if len(on_page) > 1: errs.append(f"{bw}: one simulation on a page")
    if inside: errs.append(f"{bw}: a simulation is not inside rinnakkain")
    return errs


def _open_problems(b, bw):
    """Errors in an avattava block: the button text and the blocks it holds (no nested avattava or simulaatio)."""
    errs = []
    if not (isinstance(b.get("summary"), str) and b["summary"].strip()): errs.append(f"{bw}: summary is the button's text")
    for k, x in enumerate(b.get("blocks", []) if isinstance(b.get("blocks"), list) else []):
        xw = f"{bw} blocks[{k}]"
        if not isinstance(x, dict) or x.get("type") not in OPEN_BLOCKS: errs.append(f"{xw}: type is one of {OPEN_BLOCKS}"); continue
        t = x["type"]
        if t == "teksti" and not (isinstance(x.get("text"), list) and x["text"] and all(isinstance(y, str) for y in x["text"])): errs.append(f"{xw}: text is a list of paragraphs")
        if t == "kappale" and not (isinstance(x.get("text"), str) and x["text"]): errs.append(f"{xw}: text is a paragraph")
        if t == "lista" and not (isinstance(x.get("items"), list) and x["items"] and all(isinstance(y, str) for y in x["items"])): errs.append(f"{xw}: items is a list of lines")
        if t == "taulukko":
            if not (isinstance(x.get("head"), list) and x["head"] and isinstance(x.get("rows"), list) and x["rows"] and all(isinstance(r, list) and len(r) == len(x["head"]) for r in x["rows"])):
                errs.append(f"{xw}: a table has a head and rows with as many cells as the head has columns")
            if not x.get("caption"): errs.append(f"{xw}: a table has a caption (read aloud only)")
    return errs


def _track_problems(d, b, bw):
    """A Flight Plan block: phases with id, roman, name, title, lead and a range [first, last]; the ranges follow each other from
    lesson 1 and cover every lesson file exactly once (so no lesson is in two phases or in none)."""
    errs = []; ph = b.get("phases")
    if not (isinstance(ph, list) and ph): return [f"{bw}: phases is a list with something in it"]
    nxt = 1; seen = set()
    for x in ph:
        if not (isinstance(x, dict) and all(isinstance(x.get(k), str) and x[k] for k in ("id", "roman", "name", "title", "lead")) and isinstance(x.get("lessons"), list) and len(x["lessons"]) == 2 and all(isinstance(v, int) for v in x["lessons"])):
            errs.append(f"{bw}: a phase has id, roman, name, title, lead and lessons [first, last]"); return errs
        if x["id"] in seen: errs.append(f"{bw}: phase id {x['id']} twice")
        seen.add(x["id"])
        if x["lessons"][0] != nxt or x["lessons"][1] < x["lessons"][0]: errs.append(f"{bw}: phase {x['id']} lessons {x['lessons']} do not follow lesson {nxt - 1}")
        nxt = x["lessons"][1] + 1
    have = set(lessons(d))
    if have != set(range(1, nxt)): errs.append(f"{bw}: the phases cover lessons 1..{nxt - 1}, the files of {LESSONS}/ are {sorted(have)}")
    return errs


def _log_problems(d, b, bw):
    """Why a Mission Log block (logi) cannot be drawn."""
    errs = []; L = lessons(d)
    if not (isinstance(b.get("fields"), list) and len(b["fields"]) >= 3 and all(isinstance(x, str) and x.strip() for x in b["fields"])): errs.append(f"{bw}: fields are the names of the boxes to write in (three or more)")
    if not (isinstance(b.get("prompts"), str) and b["prompts"].strip()): errs.append(f"{bw}: prompts is the line over each entry's questions")
    ms = b.get("milestones")
    if ms is None: return errs
    if not (isinstance(ms, list) and ms and all(isinstance(m, dict) for m in ms)): return errs + [f"{bw}: milestones is a list of entries (id, title, lessons: [first, last])"]
    seen = []
    for m in ms:
        r = m.get("lessons")
        if not (re.fullmatch(r"[a-z][a-z0-9-]*", str(m.get("id"))) and m.get("title") and isinstance(r, list) and len(r) == 2 and all(isinstance(x, int) for x in r) and r[0] <= r[1]):
            errs.append(f"{bw}: an entry has an id, a title and lessons [first, last]"); continue
        miss = [n for n in range(r[0], r[1] + 1) if n not in L]
        if miss: errs.append(f"{bw}: entry {m['id']} names lessons {miss}, which have no file in {LESSONS}/")
        seen += list(range(r[0], r[1] + 1))
    ids_ = [m.get("id") for m in ms if isinstance(m, dict)]
    if len(set(ids_)) != len(ids_): errs.append(f"{bw}: entry ids are their own")
    if len(set(seen)) != len(seen): errs.append(f"{bw}: a lesson is in one entry only")
    return errs


def _stage_problems(pw, p):
    """Errors in a lesson page's stages: 2..7 of them with their own ids and titles, every block of the page in exactly one."""
    errs = []; st = p["stages"]
    if not (isinstance(st, list) and STAGE_MIN <= len(st) <= STAGE_MAX): return [f"{pw}: stages are {STAGE_MIN} to {STAGE_MAX}"]
    blocks = p.get("blocks", []); ids = [b.get("id") for b in blocks]
    if not all(ids) or len(set(ids)) != len(ids): errs.append(f"{pw}: a page with stages has an id on every block, each its own")
    if any(b.get("type") == "rinnakkain" for b in blocks): errs.append(f"{pw}: a page with stages has no rinnakkain (an entry [id, id] puts two side by side)")
    used = []
    for j, s in enumerate(st):
        sw = f"{pw} stages[{j}]"
        if not (isinstance(s, dict) and set(s) == {"id", "title", "blocks"} and re.fullmatch(r"[a-z][a-z0-9-]*", str(s.get("id"))) and s.get("title") and isinstance(s["blocks"], list) and s["blocks"]):
            errs.append(f"{sw}: id (lower case), title and blocks"); continue
        for e in s["blocks"]:
            ok = (isinstance(e, str) or (isinstance(e, list) and len(e) == 2 and all(isinstance(x, str) for x in e))
                  or (isinstance(e, dict) and (set(e) == {"beside"} and len(e["beside"]) == 2 or set(e) - {"extra"} == {"task"} and len(e["task"]) == 2 and isinstance(e.get("extra", []), list))))
            if not ok: errs.append(f"{sw}: an entry is an id, [id, id], {{\"beside\": [id, id]}} or {{\"task\": [id, id], \"extra\": [ids]}}"); continue
            used += _entry_ids(e)
        t = [e for e in s["blocks"] if isinstance(e, dict) and "task" in e]
        by = {b.get("id"): b for b in blocks}
        for e in t:
            if by.get(e["task"][1], {}).get("type") != "avattava": errs.append(f"{sw}: a task's second block is its solution, an avattava")
    if [s["id"] for s in st if isinstance(s, dict)] and len({s.get("id") for s in st if isinstance(s, dict)}) != len(st): errs.append(f"{pw}: each stage has its own id")
    for i in ids:
        if i and used.count(i) != 1: errs.append(f"{pw}: block {i!r} is in {used.count(i)} stages' entries (it is in exactly one)")
    errs += [f"{pw}: stages name block {i!r}, which the page does not have" for i in sorted(set(used) - set(ids))]
    return errs


def validate_pages(jid, taken=()):
    """Errors in a generic unit's pages and items. taken: the site's other page names, which a unit may not reuse."""
    where = f"jaksot/{jid}/{FILE}"; errs = []
    try: d = read(source(jid))
    except Exception as e: return [f"{where}: {e}"]
    if not generic(d): return errs
    course = d["jakso"].get("course")
    if not course:
        if not d.get("title"): errs.append(f"{where}: a unit with pages has a title")
        if not isinstance(d.get("front"), dict) or set(d["front"]) != {"icon", "title", "text"}: errs.append(f'{where}: a unit with pages has "front": icon, title and text')
    files = [p.get("file") for p in d["pages"]]
    if not files: errs.append(f"{where}: pages is empty")
    ids = []
    for k, p in enumerate(d["pages"]):
        pw = f"{where} pages[{k}]"
        f = p.get("file") or ""
        first = f"{course}.html" if course else f"{jid}.html"
        if not (f == first if k == 0 else FILE_RE.fullmatch(f) and f.startswith(f"{jid}-")): errs.append(f"{pw}: file is {first} for the first page and {jid}-<name>.html after it, lower case")
        if f in taken or files.count(f) > 1: errs.append(f"{pw}: the page name {f} is already in use")
        for key in () if course and k == 0 else ("title", "lead"):
            if not p.get(key): errs.append(f"{pw}: no {key}")
        if not p.get("blocks"): errs.append(f"{pw}: no blocks")
        here = [x for b in p.get("blocks", []) for x in [b] + (b.get("blocks", []) if b.get("type") == "rinnakkain" else [])]
        nested = [x for b in p.get("blocks", []) if b.get("type") == "rinnakkain" for x in b.get("blocks", [])]
        page_ids = [b.get("id") for b in here if b.get("id")] + [s.get("id") for b in here for s in b.get("stages", []) + b.get("topics", []) if isinstance(s, dict)]
        ids += page_ids
        for b in here:
            bw = f"{pw} block {b.get('id') or b.get('type')!r}"
            if b.get("type") not in BLOCKS: errs.append(f"{bw}: type is one of {BLOCKS}"); continue
            if b["type"] in SECTIONS:
                if not re.fullmatch(r"[a-z][a-z0-9-]*", b.get("id") or "") or page_ids.count(b.get("id")) > 1: errs.append(f"{bw}: id is lower case and its own on the page")
                if not b.get("title"): errs.append(f"{bw}: no title")
            for need in NEEDS.get(b["type"], ()):
                if not (isinstance(b.get(need), list) and b[need]): errs.append(f"{bw}: {need} is a list with something in it")
            if b["type"] == "rata": errs += _track_problems(d, b, bw)
            if b["type"] == "hero": errs += _hero_problems(jid, d, p, b, bw)
            if b["type"] == "logi": errs += _log_problems(d, b, bw)
            if b["type"] == "lokirivi":
                if not (isinstance(b.get("text"), str) and b["text"].strip()): errs.append(f"{bw}: text is what to write down, one sentence")
                if not re.fullmatch(r"[a-z][a-z0-9-]*", b.get("id") or "") or page_ids.count(b.get("id")) > 1: errs.append(f"{bw}: id is lower case and its own on the page")
                if lesson_number(p.get("file")) is None: errs.append(f"{bw}: a Mission Log row belongs on a lesson page")
                if not log_block(d): errs.append(f"{bw}: the unit has no Mission Log (a logi block) to point to")
                elif not any(lesson_number(p.get("file")) in e["lessons"] for e in log_entries(d)): errs.append(f"{bw}: no entry of the Mission Log holds this lesson")
            for c in b.get("cards", []) if b["type"] == "kortit" else []:
                if isinstance(c, dict) and c.get("lesson") is not None and c["lesson"] not in lessons(d): errs.append(f"{bw}: a card names lesson {c['lesson']}, which has no file in {LESSONS}/")
                if isinstance(c, dict) and c.get("lesson") is not None and c.get("href"): errs.append(f"{bw}: a card of a lesson has no href (it comes from {LESSONS}/)")
            if b["type"] == "kortit":
                if b.get("from") == ITEMS:
                    if not list(item_dir(jid).glob("*.json")): errs.append(f"{bw}: from {ITEMS}, but jaksot/{jid}/{ITEMS}/ has no .json file")
                elif not (isinstance(b.get("cards"), list) and b["cards"] and all(c.get("title") and c.get("text") for c in b["cards"])): errs.append(f'{bw}: cards with title and text, or "from": "{ITEMS}"')
            if b["type"] == "kuvapari":
                ims = b.get("images")
                if not (isinstance(ims, list) and len(ims) == 2): errs.append(f"{bw}: a picture pair has exactly two images")
                for k, im in enumerate(ims if isinstance(ims, list) else []):
                    iw = f"{bw} image {k + 1}"
                    if not (isinstance(im, dict) and im.get("alt") and im.get("caption") and im.get("credit")): errs.append(f"{iw}: alt, caption and credit are required (92.1: every picture has its source)"); continue
                    names = [im.get("file") or ""] + [v.get("file", "") for v in im.get("variants", []) if isinstance(v, dict)]
                    for nm in names:
                        f = DIR / jid / PICS / nm
                        if pathlib.Path(nm).suffix.lower() not in RASTER or not f.is_file(): errs.append(f"{iw}: {nm!r} is a jpg, png or webp of jaksot/{jid}/{PICS}/")
                        elif f.stat().st_size > MAX_RASTER: errs.append(f"{iw}: {nm} is over {MAX_RASTER // 1000} kB")
                    if not all(isinstance(im.get(k2), int) and im[k2] > 0 for k2 in ("width", "height")): errs.append(f"{iw}: a raster picture has width and height in pixels")
                    if not all(isinstance(v, dict) and isinstance(v.get("width"), int) and v["width"] > 0 for v in im.get("variants", [])): errs.append(f"{iw}: a variant is {{file, width}}")
                    c = im["credit"]
                    if not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"] and set(c) <= {"text", "url", "short"} and str(c.get("url") or "https://").startswith("https://")
                            and (c.get("short") is None or (isinstance(c["short"], str) and c["short"].strip() and len(c["short"]) <= 60))):
                        errs.append(f'{iw}: credit is {{"text", "url"?, "short"?}} with an https url and a short name of at most 60 characters')
            if b["type"] == "kuvapiste":
                im, m, z = b.get("image"), b.get("marker"), b.get("zoom")
                if not (isinstance(im, dict) and im.get("alt") and im.get("caption") and im.get("credit")): errs.append(f"{bw}: image needs alt, caption and credit (92.2: the picture has its source)"); continue
                for nm in [im.get("file") or ""] + [v.get("file", "") for v in im.get("variants", []) if isinstance(v, dict)] + ([z.get("file", "")] if isinstance(z, dict) else []):
                    f = DIR / jid / PICS / nm
                    if pathlib.Path(nm).suffix.lower() not in RASTER or not f.is_file(): errs.append(f"{bw}: {nm!r} is a jpg, png or webp of jaksot/{jid}/{PICS}/")
                    elif f.stat().st_size > MAX_RASTER: errs.append(f"{bw}: {nm} is over {MAX_RASTER // 1000} kB")
                if not all(isinstance(im.get(k2), int) and im[k2] > 0 for k2 in ("width", "height")): errs.append(f"{bw}: the image has width and height in pixels")
                if not (isinstance(m, dict) and all(isinstance(m.get(k2), (int, float)) and 0 <= m[k2] <= 1 for k2 in ("x", "y")) and isinstance(m.get("label"), str) and m["label"].strip()):
                    errs.append(f'{bw}: marker is {{"x", "y" (0..1), "label"}}: the point must be marked at every width')
                if z is not None and not (isinstance(z, dict) and z.get("alt") and z.get("label") and all(isinstance(z.get(k2), int) and z[k2] > 0 for k2 in ("width", "height"))):
                    errs.append(f"{bw}: zoom has file, width, height, alt and label")
                c = im["credit"]
                if not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"] and set(c) <= {"text", "url", "short"} and str(c.get("url") or "https://").startswith("https://")
                        and (c.get("short") is None or (isinstance(c["short"], str) and c["short"].strip() and len(c["short"]) <= 60))):
                    errs.append(f'{bw}: credit is {{"text", "url"?, "short"?}} with an https url and a short name of at most 60 characters')
            if b["type"] == "kuva":
                nm = b.get("file") or ""; ext = pathlib.Path(nm).suffix.lower()
                if not (b.get("alt") and b.get("caption")): errs.append(f"{bw}: a picture has alt (its text alternative) and a caption")
                if ext != ".svg" and ext not in RASTER: errs.append(f"{bw}: file is an .svg, .jpg, .png or .webp of jaksot/{jid}/{PICS}/")
                elif ext == ".svg":
                    for lg in [i18n.SOURCE] + i18n.languages():
                        f = pic_file(jid, nm, lg)
                        if not f: errs.append(f"{bw}: no file jaksot/{jid}/{PICS}/{nm}"); break
                        if svg_problem(f.read_text()): errs.append(f"{bw}: {_rel(f)}: {svg_problem(f.read_text())}")
                else:
                    f = DIR / jid / PICS / nm
                    if not f.is_file(): errs.append(f"{bw}: no file jaksot/{jid}/{PICS}/{nm}")
                    elif f.stat().st_size > MAX_RASTER: errs.append(f"{bw}: {nm} is over {MAX_RASTER // 1000} kB")
                    if not all(isinstance(b.get(k), int) and b[k] > 0 for k in ("width", "height")): errs.append(f"{bw}: a raster picture has width and height in pixels")
                c = b.get("credit")
                if c is not None and not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"] and set(c) <= {"text", "url", "short"}
                                          and (c.get("short") is None or (isinstance(c["short"], str) and c["short"].strip() and len(c["short"]) <= 60))
                                          and (c.get("url") is None or str(c["url"]).startswith("https://"))):
                    errs.append(f'{bw}: credit is {{"text", "url"?, "short"?}} with an https url and a short name of at most 60 characters')
                if "wide" in b and not isinstance(b["wide"], bool): errs.append(f"{bw}: wide is true or false")
                if "size" in b and b["size"] not in PIC_SIZES: errs.append(f'{bw}: size is one of {", ".join(PIC_SIZES)} (71.7a)')
                if b.get("size") and b.get("wide"): errs.append(f"{bw}: a picture is either wide or has a size")
            if b.get("mission") is not None and not (b["type"] in ("kortit", "kuva") and b["mission"] in MISSIONS): errs.append(f'{bw}: "mission" is one of {MISSIONS} and only on a kortit or kuva block')
            for c in [c for c in b.get("cards", []) if isinstance(c, dict)] if b["type"] == "kortit" else []:   # a card's optional picture (75.S3)
                im = c.get("image")
                if im is None: continue
                if not (isinstance(im, dict) and im.get("file") and im.get("alt")): errs.append(f'{bw}: a card\'s image is {{"file", "alt"}} (and width and height for a raster file)'); continue
                ext = pathlib.Path(im["file"]).suffix.lower()
                if ext == ".svg":
                    for lg in [i18n.SOURCE] + i18n.languages():
                        f = pic_file(jid, im["file"], lg)
                        if not f: errs.append(f"{bw}: no file jaksot/{jid}/{PICS}/{im['file']}"); break
                        if svg_problem(f.read_text()): errs.append(f"{bw}: {_rel(f)}: {svg_problem(f.read_text())}")
                elif ext in RASTER:
                    f = DIR / jid / PICS / im["file"]
                    if not f.is_file() or f.stat().st_size > MAX_RASTER: errs.append(f"{bw}: {im['file']} is a file of jaksot/{jid}/{PICS}/ of at most {MAX_RASTER // 1000} kB")
                    if not all(isinstance(im.get(k), int) and im[k] > 0 for k in ("width", "height")): errs.append(f"{bw}: a raster picture has width and height in pixels")
                else: errs.append(f"{bw}: a card's image is an .svg, .jpg, .png or .webp")
            if b["type"] == "projektit":
                used = [x["mission"] for x in p.get("blocks", []) if x.get("type") == "kortit" and x.get("mission")]
                ids_ = [x.get("id") for x in b.get("missions", []) if isinstance(x, dict)]
                if ids_ != used or len(set(used)) != len(used): errs.append(f"{bw}: its missions are exactly the missions of the page's kortit blocks, in their order ({used})")
                if not all(isinstance(x, dict) and x.get("label") for x in b.get("missions", [])): errs.append(f"{bw}: every mission has an id and a label")
                if len(b.get("head", [])) not in (3, 6): errs.append(f"{bw}: head names three columns (project, mission, research question) or six (and duration, level, result)")
                if len(b.get("head", [])) == 6 and not all(isinstance(c.get(k), str) and c[k] for x in p.get("blocks", []) if x.get("type") == "kortit" and x.get("mission") for c in x["cards"] for k in ("duration", "level", "result")):
                    errs.append(f"{bw}: with six columns every project card has duration, level and result")
                for k in ("all", "legend", "summary", "count_one", "count_many"):
                    if not (isinstance(b.get(k), str) and b[k]): errs.append(f"{bw}: {k} is the text of the filter")
                if "{n}" not in str(b.get("count_many")) or "{total}" not in str(b.get("count_many")): errs.append(f"{bw}: count_many has {{n}} and {{total}}")
                if sum(1 for x in p.get("blocks", []) if x.get("type") == "projektit") > 1: errs.append(f"{bw}: one projektit block on a page")
            if b["type"] == "taulukko" and not all(isinstance(r, list) and len(r) == len(b.get("head", [])) for r in b.get("rows", [])):
                errs.append(f"{bw}: every row has as many cells as the head has columns")
            if b["type"] == "vertailu":
                n = len(b.get("head", []))
                if not all(isinstance(r, dict) and r.get("label") and isinstance(r.get("cells"), list) and len(r["cells"]) == n for r in b.get("rows", [])):
                    errs.append(f"{bw}: every row has a label and one cell for each name in head")
                for r in b.get("rows", []):
                    for c in r.get("cells", []) if isinstance(r, dict) else []:
                        if isinstance(c, dict) and not (isinstance(c.get("t"), str) and (c.get("rel") is None or isinstance(c["rel"], (int, float)) and 0 <= c["rel"] <= 1)):
                            errs.append(f"{bw}: a cell is text or {{t, rel 0..1}}")
            if b["type"] == "simulaatio": errs += _sim_problems(jid, b, bw, [x for x in here if x.get("type") == "simulaatio"], b in nested)
            if b["type"] == "avattava": errs += _open_problems(b, bw)
            if "open" in b and not (b["open"] is False and b["type"] in SECTIONS and b["type"] != "simulaatio"): errs.append(f'{bw}: "open" is false, on a section that is not a simulation')
            for l in b.get("links", []) if b["type"] == "linkit" else []:
                if not l.get("title") or bool(l.get("href")) == bool(l.get("url")) or (l.get("url") and not l["url"].startswith("https://")):
                    errs.append(f"{bw}: a link has a title and either href (a page of the site) or an https url")
            for x in [c for c in b.get("cards", []) if isinstance(c, dict)] + b.get("topics", []) + ([b["notice"]] if isinstance(b.get("notice"), dict) else []):
                if x.get("icon") and x["icon"] not in ICONS: errs.append(f"{bw}: unknown icon {x['icon']!r} (jaksot.ICONS)")
    for k, p in enumerate(d["pages"]):
        if lesson_number(p.get("file")) is not None and p.get("status", "live") not in LESSON_STATUSES: errs.append(f'{where} pages[{k}]: status is one of {LESSON_STATUSES}')
        if "menu" in p and not isinstance(p["menu"], bool): errs.append(f'{where} pages[{k}]: menu is true or false')
        if lesson_number(p.get("file")) is None and "status" in p: errs.append(f"{where} pages[{k}]: only a lesson page has a status")
    if sum(1 for p in d["pages"] for b in p.get("blocks", []) if b.get("type") == "logi") > 1: errs.append(f"{where}: one Mission Log (logi) block at most")
    if sum(1 for p in d["pages"] for b in p.get("blocks", []) if b.get("type") == "rata") > 1: errs.append(f"{where}: one Flight Plan (rata) block at most")
    for k, p in enumerate(d["pages"]):
        if "stages" in p: errs += _stage_problems(f"{where} pages[{k}]", p)
    for u in urls(d):
        if not str(u).startswith("https://"): errs.append(f"{where}: {u} is not an https address")
    seen = set()
    for f in sorted(item_dir(jid).glob("*.json")) if item_dir(jid).is_dir() else []:
        name = _rel(f)
        try: x = json.loads(f.read_text())
        except Exception as e: errs.append(f"{name}: {e}"); continue
        if x.get("id") != f.stem or x["id"] in seen: errs.append(f"{name}: id is the file's name")
        seen.add(x.get("id"))
        if not (x.get("title") and x.get("text")): errs.append(f"{name}: title and text")
        if x.get("status") not in ITEM_STATUSES: errs.append(f"{name}: status is one of {ITEM_STATUSES}")
    for f in translations(jid):
        name = _rel(f); t = read(f)
        errs += [f"{name}: differs from {where} at {p}" for p in shape_diff(d, t)]
        if generic(t) and len(t["pages"]) == len(d["pages"]):
            def same(x):   # what a translation keeps: files, types, ids, links, icons, chapter references
                KEEP = ("file", "type", "id", "sim", "from", "ordered", "href", "url", "icon", "refs", "who", "phase", "variant", "class", "list_class", "photos")
                def keep(v):
                    if isinstance(v, dict): return {k: (w if k in KEEP else keep(w)) for k, w in v.items() if k in KEEP or isinstance(w, (dict, list))}
                    return [keep(w) for w in v if isinstance(w, (dict, list))]
                return keep(x["pages"])
            if same(t) != same(d): errs.append(f"{name}: files, block types, ids, links, icons and chapter references stay as in {where}")
        for g in sorted((f.parent / ITEMS).glob("*.json")) if (f.parent / ITEMS).is_dir() else []:
            src = item_dir(jid) / g.name
            if not src.is_file(): errs.append(f"{_rel(g)}: no such item in jaksot/{jid}/{ITEMS}/"); continue
            a, b = read(src), read(g)
            if set(a) != set(b) or any(a.get(k) != b.get(k) for k in ("id", "status", "order")): errs.append(f"{_rel(g)}: id, status and order stay as in the Finnish file")
    return errs


# --- helpers the page modules share ----------------------------------------------------------------------------------
def icon_svg(icons, name, cls="ahjo-icon"):
    """A 24 x 24 line icon in the text colour, decorative: the text beside it carries the meaning."""
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
            f'<path d="{icons[name]}"/></svg>')


def shape_diff(a, b, path=""):
    """Where a translation's structure differs from the source's (keys, list lengths): a list of paths."""
    if isinstance(a, dict):
        if not isinstance(b, dict) or set(a) != set(b): return [path or "/"]
        return [p for k in a for p in shape_diff(a[k], b[k], f"{path}/{k}")]
    if isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b): return [path]
        return [p for i, (x, y) in enumerate(zip(a, b)) for p in shape_diff(x, y, f"{path}[{i}]")]
    return []


def urls(x):
    """Every value under a key "url" in a unit's data."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "url": yield v
            else: yield from urls(v)
    elif isinstance(x, list):
        for v in x: yield from urls(v)


if __name__ == "__main__":
    import module_icons
    for jid in ids():
        h = header(jid)
        print(f"{jid:12} {h.get('status', '?'):8} {h.get('theme', '?'):12} items: {len(list(item_dir(jid).glob('*'))) if item_dir(jid).is_dir() else 0:3}  languages: {', '.join(f.parent.name for f in translations(jid)) or '-'}")
    e = validate(module_icons.ICONS)
    print("\n".join(e) or "jaksot OK"); sys.exit(1 if e else 0)
