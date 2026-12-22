"""LUMA-tutor (teacher's brief 2026-11-09): Kiviruukin lukio's science-tutor course, done flexibly over the school year
along Perehdy → Tutustu → Suunnittele → Toteuta → Arvioi, in the school's colours like Kilparobotiikka (local-courses.json
LUMATUTOR, "theme": "kiviruukki"). Its own job: science education, guiding, events and science communication; not
tutoring in mathematics or physics.

Sources (Finnish first; a language without its own file shows the Finnish, as fi-easy does):
  jaksot/lumatutor/jakso.json                     the course: sections and their workload, the start page, the five
                                                  parts and the toolkit's ten templates
  jaksot/lumatutor/<lang>/jakso.json              the same shape in another language (scripts/jaksot.py has the layout)
  jaksot/lumatutor/[<lang>/]kohteet/<id>.json     one file per workshop: a new workshop is one new file and no code.
                                                  "status": "ready" (a whole guiding card with a page of its own,
                                                  not yet piloted) or "idea" (a development proposal, never shown
                                                  as ready)
  lessons/lumatutor/figures.py                    the workshops' figures (scripts/figlib.py), drawn in the page's
                                                  language (jaksot/lumatutor/<lang>/figures.json)
  lessons/lumatutor/ilmastodata.json              the climate workshop's measurements as published by NOAA and NASA
                                                  (its graphs and the tutor's answers are computed from it)

build.py renders, in every language that has the course: LUMATUTOR.html (the start page), a page per part
(lumatutor-perehdy/-tutustu/-suunnittele/-toteuta/-arvioi.html), the toolkit (lumatutor-tyokalut.html) and a page per
ready workshop (lumatutor-tyopaja-<id>.html). Nothing is stored: the templates are copied, downloaded as text or
printed, and the portfolio is returned in the school's own learning environment. No participant's personal data is
asked anywhere. In texts, [label](page.html#id) is a link and $...$ is LaTeX.

  python scripts/lumatutor.py   validate (also run by build.py)
"""
import json, re, sys, pathlib, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import i18n, jaksot

JAKSO = "lumatutor"                    # jaksot/lumatutor/ (scripts/jaksot.py)
SOURCE = jaksot.source(JAKSO)
CODE = "LUMATUTOR"
PAGE, TOOLS = "LUMATUTOR.html", "lumatutor-tyokalut.html"
WS_DIR = f"jaksot/{JAKSO}/{jaksot.ITEMS}"    # one file per workshop
FIG_FILE = ROOT / "lessons" / "lumatutor" / "figures.py"
DATA_FILE = ROOT / "lessons" / "lumatutor" / "ilmastodata.json"
SECTION_IDS = ["perehdy", "tutustu", "suunnittele", "toteuta", "arvioi"]
LESSONS_TOTAL = 23                 # 23 x 75 min, the brief's rounding of 38 x 45 min
EXACT_MINUTES, ROUNDED_MINUTES = 38 * 45, 23 * 75
STATUSES = ("ready", "idea")
READY_FIELDS = ("goals", "materials", "prep", "safety", "steps", "background", "questions", "problems", "variations", "closing", "self", "participant")
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZÅÄÖ"
esc = lambda s: _h.escape(str(s), quote=True)

ICONS = {
    "compass": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM15.5 8.5l-2 5-5 2 2-5z",
    "ticket": "M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4zM14 7v10",
    "flask": "M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3M7 15h10",
    "people": "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20v-1a6 6 0 0 1 12 0v1M16 11a2.5 2.5 0 1 0 0-5M17.5 14a4.5 4.5 0 0 1 3.5 4.4V20",
    "notebook": "M6 3h11a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6zM9 3v18M12 8h3.5M12 12h3.5",
    "tools": "M14.5 5.5a4 4 0 0 0 4.9 4.9L21 12l-2 2-1.6-1.6L8 21.8a2 2 0 0 1-2.8-2.8l9.4-9.4L13 8l2-2z",
    "shield": "M12 3l7 3v5c0 4.5-3 8.4-7 10-4-1.6-7-5.5-7-10V6zM9 12l2 2 4-4",
    "clock": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2",
    "copy": "M8 8h11v12H8zM5 16V4h11",
    "download": "M12 4v11M7 10l5 5 5-5M5 20h14",
    "print": "M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z",
    "ext": "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6",
    "spark": "M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6",
    "bulb": "M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z",
}


def icon(name, cls="ahjo-icon"): return jaksot.icon_svg(ICONS, name, cls)


# --- data ------------------------------------------------------------------------------------------------------------
def data_file(lang=i18n.SOURCE): return jaksot.data_file(JAKSO, lang)
def load(lang=i18n.SOURCE): return jaksot.load(JAKSO, lang)


def ws_files(lang=i18n.SOURCE):
    """{id: path} of the workshops in `lang`, each falling back to the Finnish file (jaksot/lumatutor/kohteet/)."""
    return jaksot.item_files(JAKSO, "*.json", lang)


def workshops(lang=i18n.SOURCE):
    return sorted((json.loads(f.read_text()) for f in ws_files(lang).values()), key=lambda w: w["order"])


def ws_page(wid): return f"lumatutor-tyopaja-{wid}.html"


def section_pages(d): return [s["page"] for s in d["sections"]]


def all_pages(d, ws):
    return [PAGE] + section_pages(d) + [TOOLS] + [ws_page(w["id"]) for w in ws if w["status"] == "ready"]


def climate(): return json.loads(DATA_FILE.read_text())


# --- the pages: each a list of blocks (scripts/lohkot_lumatutor.py), drawn by scripts/jaksot.py --------------------------
SCRIPT = {"type": "skripti", "src": "lumatutor.js"}


def _blocks():
    import lohkot_lumatutor   # registers LUMA-tutor's block types; imported here because it imports this module
    return lohkot_lumatutor


def compose(*blocks):
    _blocks()
    return jaksot.draw(blocks)


def sec(id_, title, *blocks, lead="", cls=""):
    """A section of a page: the shared "osio" block; the [label](href) links of its lead become links."""
    return {"type": "osio", "id": id_, "title": title, "inner": list(blocks), "lead": lead, "cls": "lt-sec" + (" " + cls if cls else ""), "text": _blocks().tx}


def part(d, sid, p, *blocks, after=()):
    """One of the five parts: its heading, its blocks and the previous and next part."""
    return compose({"type": "lt-osan-otsake", "d": d, "id": sid, "title": p["title"], "lead": p["lead"]}, *blocks,
                   {"type": "lt-selaus", "d": d, "current": section_of(d, sid)["page"]}, *after)


# --- text ------------------------------------------------------------------------------------------------------------
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def lessons_label(d, n): return d["ui"]["lessons_value"].replace("{n}", str(n))


# --- the start page --------------------------------------------------------------------------------------------------
def hub_body(d, head, ws):
    u, h = d["ui"], d["hub"]
    note = lambda text: {"type": "lt-kappale", "value": text, "cls": "kr-note"}
    return compose(
        {"type": "lt-rekisteriotsake", "head": head},
        {"type": "lt-navi", "d": d, "current": PAGE},
        {"type": "lt-lyhyesti", "hub": h},
        {"type": "lt-suunnitelma", "value": h["plan_note"], "badge": u["plan_badge"], "label": u["status_ready"], "titles": [w["title"] for w in ws if w["status"] == "ready"]},
        sec("mika", h["intro_h"], {"type": "lt-kappaleet", "texts": h["intro"]}, {"type": "lt-ajatus", "idea": h["idea"], "note": h["idea_text"]}),
        sec("polku", h["path_h"], {"type": "lt-polku", "d": d}, lead=h["path_lead"]),
        sec("tavoitteet", h["goals_h"], {"type": "lt-kappale", "value": h["goals_lead"]}, {"type": "lt-lista", "items": h["goals"], "cls": "lt-goals"}),
        sec("tyomaara", h["workload_h"], {"type": "lt-tyomaara", "d": d}, note(h["workload_rounding"]), {"type": "lt-lista", "items": h["workload_points"]}, lead=h["workload_lead"]),
        sec("suoritus", h["requirements_h"], {"type": "lt-kappale", "value": h["requirements_lead"]}, {"type": "lt-numerolista", "cls": "lt-req", "items": h["requirements"]},
            {"type": "lt-arvioinnin-otsikko", "value": h["assessment_h"]}, {"type": "lt-kappale", "value": h["assessment_lead"]},
            {"type": "lt-kortit", "cls": "lt-criteria", "cards": h["criteria"]}),
        sec("vastuu", h["safety_h"], {"type": "lt-turvahuomio", "value": h["safety"]}),
        sec("yhteydet", h["links_h"], {"type": "lt-yhteyspalstat", "cols": h["links"]}, lead=h["links_lead"]),
        sec("esikuvat", h["models_h"], {"type": "lt-esikuvat", "d": d}, lead=h["models_lead"]),
        {"type": "lt-selaus", "d": d, "current": PAGE})


# --- the five parts --------------------------------------------------------------------------------------------------
def section_of(d, sid): return next(s for s in d["sections"] if s["id"] == sid)


def perehdy_body(d):
    p = d["perehdy"]
    return part(d, "perehdy", p,
        sec("miten", p["how_h"], {"type": "lt-kappaleet", "texts": p["how"]}),
        sec("tapaamiset", p["meetings_h"], {"type": "lt-tapaamiset", "part": p}),
        {"type": "lt-aiheet", "part": p},
        {"type": "lt-valmis", "d": d, "part": p})


def tutustu_body(d):
    p = d["tutustu"]
    return part(d, "tutustu", p,
        sec("miksi", p["why_h"], {"type": "lt-kappaleet", "texts": p["why"]}),
        sec("tapahtumat", p["kinds_h"], {"type": "lt-lista", "items": p["kinds"], "cls": "lt-tags"}, {"type": "lt-kappale", "value": p["kinds_note"], "cls": "kr-note"}, lead=p["kinds_lead"]),
        sec("tavat", p["modes_h"], {"type": "lt-kortit", "cls": "lt-modes", "cards": p["modes"]}),
        sec("vaiheet", p["steps_h"], {"type": "lt-vaiheet", "steps": p["steps"]}),
        sec("havainnointi", p["observe_h"], {"type": "lt-numerolista", "cls": "lt-observe", "items": p["observe"]},
            {"type": "lt-kappale", "value": p["template_note"]}, {"type": "lt-pohjaviite", "d": d, "id": "havainnointi"}, lead=p["observe_lead"]),
        {"type": "lt-aika", "part": p},
        {"type": "lt-valmis", "d": d, "part": p})


def duration_key(m): return "short" if m <= 20 else "mid" if m <= 30 else "long"


def lesson_links(w, ref):
    refs = [r for r in (ref(x) for x in w.get("lessons", [])) if r]
    return refs


def suunnittele_body(d, ws, ref):
    p = d["suunnittele"]
    return part(d, "suunnittele", p,
        sec("pankki", p["bank_h"], {"type": "lt-tyopajapankki", "d": d, "ws": ws, "ref": ref}, lead=p["bank_lead"], cls="lt-bank"),
        sec("oma", p["own_h"], {"type": "lt-kysytyt", "cls": "lt-own", "items": p["own_steps"]}, {"type": "lt-pohjaviite", "d": d, "id": "suunnittelu"}, lead=p["own_lead"]),
        {"type": "lt-aika", "part": p},
        sec("lisaa", p["add_h"], {"type": "lt-kappale", "value": p["add"]}),
        {"type": "lt-valmis", "d": d, "part": p},
        after=(SCRIPT,))


def toteuta_body(d):
    p = d["toteuta"]
    note = lambda text: {"type": "lt-kappale", "value": text, "cls": "kr-note"}
    template = lambda tid: {"type": "lt-pohjaviite", "d": d, "id": tid}
    return part(d, "toteuta", p,
        sec("tapahtumat", p["kinds_h"], {"type": "lt-lista", "items": p["kinds"], "cls": "lt-tags"}, note(p["kinds_note"]), lead=p["kinds_lead"]),
        sec("tehtava", p["task_h"], {"type": "lt-kysytyt", "cls": "lt-task", "items": p["task"], "head": "q", "body": "a"}, template("valmistelu"), lead=p["task_lead"]),
        sec("roolit", p["roles_h"], {"type": "lt-kortit", "cls": "lt-roles", "cards": p["roles"]}, note(p["roles_note"])),
        sec("vastuu", p["responsibility_h"], {"type": "lt-vastuulista", "items": p["responsibility"]}, template("turvallisuus")),
        sec("vertaisohjaus", p["peer_h"], {"type": "lt-lista", "items": p["peer"], "cls": "lt-tags"}, note(p["peer_note"]), lead=p["peer_lead"]),
        {"type": "lt-aika", "part": p},
        {"type": "lt-valmis", "d": d, "part": p})


def arvioi_body(d):
    p, h = d["arvioi"], d["hub"]
    note = lambda text: {"type": "lt-kappale", "value": text, "cls": "kr-note"}
    para = lambda text: {"type": "lt-kappale", "value": text}
    template = lambda tid: {"type": "lt-pohjaviite", "d": d, "id": tid}
    return part(d, "arvioi", p,
        sec("portfolio", p["portfolio_h"], {"type": "lt-portfolio", "parts": p["parts"]}, para(p["portfolio_template"]), template("portfolio"), lead=p["portfolio_lead"]),
        sec("tyoaika", p["time_h"], {"type": "lt-tyoajat", "d": d, "part": p}, note(h["workload_rounding"]), para(p["time_template"]), template("tyoaika"), lead=p["time_lead"]),
        sec("itsearviointi", p["self_h"], {"type": "lt-kortit", "cls": "lt-criteria", "cards": h["criteria"]}, template("itsearviointi"), lead=p["self_lead"]),
        sec("palautus", p["return_h"], {"type": "lt-kappaleet", "texts": p["return"]}, {"type": "lt-suunnitelma", "value": h["assessment_lead"]}),
        {"type": "lt-tarkista", "part": p})


def tyokalut_body(d):
    p = d["tyokalut"]
    return compose(
        {"type": "lt-otsake", "d": d, "title": p["title"], "lead": p["lead"], "current": TOOLS},
        {"type": "lt-pohjat", "d": d},
        {"type": "lt-selaus", "d": d, "current": TOOLS},
        SCRIPT)


# --- a workshop's own page -------------------------------------------------------------------------------------------
def encrypt(s, k):
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % len(ALPHABET)] if c in ALPHABET else c for c in s)


def top_letters(s, n=3):
    from collections import Counter
    c = Counter(ch for ch in s if ch in ALPHABET)
    return [k for k, _ in sorted(c.items(), key=lambda kv: (-kv[1], ALPHABET.index(kv[0])))[:n]]


def decimal(lang): return i18n.T(lang)("format.decimal")


def num(v, digits, lang, sign=False):
    s = f"{v:+.{digits}f}" if sign else f"{v:.{digits}f}"
    return s.replace(".", "{,}" if decimal(lang) == "," else ".")


def join_and(items, d):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + f' {d["ui"]["and"]} ' + items[-1]


def decade_means(lang=None):
    import importlib
    s = climate()["temp"]["series"]; out = {}
    for y, v in s:
        if y >= 1880: out.setdefault(y // 10 * 10, []).append(v)
    return {k: (round(sum(v) / len(v), 2), len(v), min(y for y, _ in s if y // 10 * 10 == k), max(y for y, _ in s if y // 10 * 10 == k)) for k, v in sorted(out.items())}


def tokens(w, d, lang):
    """{token: value} of a workshop's computed texts: ciphers from their plain texts, climate answers from the data."""
    t = {"retrieved": climate()["retrieved"]}
    for c in w.get("ciphers", []):
        enc = encrypt(c["plain"], c["shift"])
        t[f"cipher:{c['id']}"] = enc; t[f"plain:{c['id']}"] = c["plain"]; t[f"shift:{c['id']}"] = str(c["shift"])
        top = top_letters(enc)
        t[f"top:{c['id']}"] = join_and(top, d)
        t[f"topplain:{c['id']}"] = join_and([encrypt(x, -c["shift"]) for x in top], d)
    if w.get("data"):
        cd = climate(); co2 = dict((y, v) for y, v in cd["co2"]["series"]); temp = dict((y, v) for y, v in cd["temp"]["series"])
        ppm = lambda v: f"${round(v)}\\,\\text{{ppm}}$"
        deg = lambda v, sign=True: f"${num(v, 2, lang, sign)}\\,{{}}^\\circ\\text{{C}}$"
        for y in co2: t[f"co2:{y}"] = ppm(co2[y])
        for a in co2:
            for b in (1990, 2020):
                if a < b and b in co2: t[f"co2diff:{a}-{b}"] = ppm(co2[b] - co2[a])
        warm = sorted(temp, key=temp.get, reverse=True)
        t["warmest:3"] = join_and([str(y) for y in warm[:3]], d)
        cool = max(y for y in temp if y - 1 in temp and temp[y] < temp[y - 1])
        t["cooler"] = d["ui"]["cooler"].replace("{y}", str(cool)).replace("{p}", str(cool - 1))
        dm = decade_means()
        for k, (m, _, _, _) in dm.items(): t[f"decade:{k}"] = deg(m)
        t["decadediff:1960-2010"] = deg(dm[2010][0] - dm[1960][0], False)
    return t


TOKEN = re.compile(r"\{((?:retrieved|cooler)|(?:cipher|plain|shift|top|topplain|co2|co2diff|warmest|decade|decadediff):[A-Za-z0-9-]+)\}")


def fill(s, t):
    def sub(m):
        if m.group(1) not in t: raise KeyError(f"unknown token {{{m.group(1)}}}")
        return t[m.group(1)]
    return TOKEN.sub(sub, s)


def figure_module():
    import importlib.util
    spec = importlib.util.spec_from_file_location("lumatutor_figures", FIG_FILE)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def figure_texts(lang):
    f = jaksot.lang_file(JAKSO, "figures.json", lang)
    return json.loads(f.read_text()) if f else None


def draw(name, lang, mod=None):
    """(svg, Finnish texts drawn without a translation) of a figure in `lang`."""
    import figlib
    mod = mod or figure_module(); texts = figure_texts(lang)
    if texts is not None: figlib.set_language(texts, decimal(lang))
    try: return mod.FIGURES[name](), list(figlib.MISSING)
    finally:
        if texts is not None: figlib.set_language({}, ",")


def csv_text(series, header):
    return header + "\n" + "\n".join(f"{y},{v}" for y, v in series) + "\n"


def decades_text(d, lang):
    u = d["ui"]; out = [u["decade_h"], f'{u["decade_col"]} | {u["mean_col"]}']
    for k, (m, n_, a, b) in decade_means().items():
        label = u["decade_label"].replace("{d}", str(k)) if n_ == 10 else u["decade_partial"].replace("{a}", str(a)).replace("{b}", str(b))
        out.append(f'{label} | {f"{m:+.2f}".replace(".", decimal(lang))} °C')
    return "\n".join(out)


def tl_time(t):
    a, b = t.split("–")
    return f"${a}\\text{{–}}{b}\\,\\text{{min}}$"


def big(n): return f"{n:,}".replace(",", "\u00a0")


def workshop_body(d, w, lang, ref):
    page = {"d": d, "w": w, "lang": lang}
    return compose(
        {"type": "lt-tp-otsake", **page},
        {"type": "lt-tp-sisallys", "d": d},
        {"type": "lt-tp-ohjaajalle", **page, "ref": ref},
        {"type": "lt-tp-osallistujille", **page},
        {"type": "lt-tp-paluu", "d": d},
        SCRIPT)


# --- what build.py writes --------------------------------------------------------------------------------------------
def subpages(d, ws, lang, ref):
    """[(file name, title, body, lead)] of the course's pages after its start page."""
    out = [(section_of(d, "perehdy")["page"], d["perehdy"]["title"], perehdy_body(d), d["perehdy"]["lead"]),
           (section_of(d, "tutustu")["page"], d["tutustu"]["title"], tutustu_body(d), d["tutustu"]["lead"]),
           (section_of(d, "suunnittele")["page"], d["suunnittele"]["title"], suunnittele_body(d, ws, ref), d["suunnittele"]["lead"]),
           (section_of(d, "toteuta")["page"], d["toteuta"]["title"], toteuta_body(d), d["toteuta"]["lead"]),
           (section_of(d, "arvioi")["page"], d["arvioi"]["title"], arvioi_body(d), d["arvioi"]["lead"]),
           (TOOLS, d["tyokalut"]["title"], tyokalut_body(d), d["tyokalut"]["lead"])]
    out += [(ws_page(w["id"]), w["title"], workshop_body(d, w, lang, ref), w["short"]) for w in ws if w["status"] == "ready"]
    return out


# --- validation ------------------------------------------------------------------------------------------------------
_shape = jaksot.shape_diff


def _strings(x):
    if isinstance(x, dict):
        for v in x.values(): yield from _strings(v)
    elif isinstance(x, list):
        for v in x: yield from _strings(v)
    elif isinstance(x, str): yield x


KEEP = ("id", "order", "status", "audience", "topic", "minutes", "equipment", "lessons", "data", "figures", "href", "page", "icon", "lessons", "url", "shift", "file", "section", "cards", "log", "topics")


def _same_keys(a, b, path=""):
    """The fields a translation keeps as they are (ids, numbers, links)."""
    errs = []
    if isinstance(a, dict):
        for k in a:
            text = path.startswith("/ui") or isinstance(a[k], dict) or (isinstance(a[k], list) and a[k] and isinstance(a[k][0], dict))
            if k in KEEP and not text and a[k] != b.get(k): errs.append(f"{path}/{k}")
            elif isinstance(a[k], (dict, list)): errs += _same_keys(a[k], b[k], f"{path}/{k}")
    elif isinstance(a, list):
        for i, (x, y) in enumerate(zip(a, b)): errs += _same_keys(x, y, f"{path}[{i}]")
    return errs


def validate(lesson_ids):
    """Errors in lumatutor.json, the workshops and their translations."""
    if not SOURCE.is_file(): return []
    errs, d = [], load()
    ws = workshops()
    if [s["id"] for s in d["sections"]] != SECTION_IDS: errs.append(f"lumatutor.json: sections must be {SECTION_IDS} in this order (the brief)")
    if sum(s["lessons"] for s in d["sections"]) != LESSONS_TOTAL: errs.append(f"lumatutor.json: the sections' lessons add up to {sum(s['lessons'] for s in d['sections'])}, not {LESSONS_TOTAL}")
    for s in d["sections"]:
        if s["icon"] not in ICONS: errs.append(f"lumatutor.json: unknown icon {s['icon']}")
    tpl_ids = [t["id"] for t in d["tyokalut"]["templates"]]
    if len(tpl_ids) != 10 or len(set(tpl_ids)) != 10: errs.append("lumatutor.json: the toolkit has ten templates with their own ids (the brief)")
    for t in d["tyokalut"]["templates"]:
        if not t["file"].endswith(".txt"): errs.append(f"lumatutor.json: template {t['id']} file must be .txt")
        for b in t["blocks"]:
            if not re.match(r"(#|##|\?|\?\?|\[ \]|\.|-|>|=) |\{", b): errs.append(f"lumatutor.json: template {t['id']}: a block without a known prefix: {b[:40]!r}")
    pages = set(all_pages(d, ws))
    for s in _strings(d):
        for m in LINK.finditer(s):
            page, _, frag = m.group(2).partition("#")
            if page.startswith("lumatutor") or page == PAGE:
                if page not in pages: errs.append(f"lumatutor.json: link to {m.group(2)} (no such LUMA-tutor page)")
                if page == TOOLS and frag and frag not in tpl_ids: errs.append(f"lumatutor.json: link to {m.group(2)} (no such template)")
    ids = [w["id"] for w in ws]
    if len(set(ids)) != len(ids): errs.append("lumatutor workshops: ids repeat")
    tax = d["taxonomy"]; figs = set(figure_module().FIGURES) if FIG_FILE.is_file() else set()
    for w in ws:
        where = f"{WS_DIR}/{w['id']}.json"
        if w["status"] not in STATUSES: errs.append(f"{where}: status must be one of {STATUSES}")
        if w["audience"] not in tax["audience"] or w["topic"] not in tax["topic"] or any(e not in tax["equipment"] for e in w["equipment"]):
            errs.append(f"{where}: audience, topic or equipment not in lumatutor.json taxonomy")
        bad = [r for r in w.get("lessons", []) if r not in lesson_ids]
        if bad: errs.append(f"{where}: lessons names unknown chapters {bad}")
        if w["status"] == "ready":
            miss = [f for f in READY_FIELDS if not w.get(f)]
            if miss: errs.append(f"{where}: a ready workshop needs {miss}")
            if len(w.get("questions", [])) != 3: errs.append(f"{where}: exactly three questions for the participants (the brief)")
            t0 = 0
            for st in w.get("steps", []):
                m = re.fullmatch(r"(\d+)–(\d+)", st["time"])
                if not m or int(m.group(1)) != t0: errs.append(f"{where}: step {st['title']!r} should start at {t0} min"); break
                t0 = int(m.group(2))
            if t0 != w["minutes"]: errs.append(f"{where}: the steps end at {t0} min, the workshop lasts {w['minutes']} min")
            for f in w.get("figures", []) + [b[8:-1] for b in w.get("participant", {}).get("blocks", []) if b.startswith("{figure:")]:
                if f not in figs: errs.append(f"{where}: no figure {f!r} in lessons/lumatutor/figures.py")
            try:
                t = tokens(w, d, i18n.SOURCE)
                for s in _strings({k: w[k] for k in w if k != "ciphers"}): fill(s, t) if "{" in s and not s.startswith("{figure:") and s != "{decades}" else None
            except KeyError as e: errs.append(f"{where}: {e}")
            for c in w.get("ciphers", []):
                if any(ch.isalpha() and ch not in ALPHABET for ch in c["plain"]): errs.append(f"{where}: cipher {c['id']} plain text must be in capitals A–Ö")
        else:
            for f in ("idea", "open", "safety", "short"):
                if not w.get(f): errs.append(f"{where}: an idea needs {f}")
        for x in w.get("sources", []):
            if not x.get("url", "").startswith("https://"): errs.append(f"{where}: source {x.get('title')!r} needs an https url")
    if sum(w["status"] == "ready" for w in ws) < 5 or sum(w["status"] == "idea" for w in ws) < 5: errs.append("lumatutor workshops: at least five ready and five ideas (the brief)")
    for m in d["hub"]["models"]:
        if not m["url"].startswith("https://"): errs.append(f"lumatutor.json: model {m['name']} needs an https url")
    for lang in i18n.languages():
        f = data_file(lang)
        if f != SOURCE:
            t = json.loads(f.read_text())
            errs += [f"{f.relative_to(ROOT)}: differs from lumatutor.json at {p}" for p in _shape(d, t)]
            errs += [f"{f.relative_to(ROOT)}: {p} must stay as in lumatutor.json" for p in _same_keys(d, t)]
        for wid, wf in ws_files(lang).items():
            if wf.parent.parts[-3] == i18n.SOURCE: continue
            a = json.loads(jaksot.item_file(JAKSO, f"{wid}.json").read_text()); b = json.loads(wf.read_text())
            errs += [f"{wf.relative_to(ROOT)}: differs from the Finnish at {p}" for p in _shape(a, b)]
            errs += [f"{wf.relative_to(ROOT)}: {p} must stay as in the Finnish" for p in _same_keys(a, b)]
            for c in b.get("ciphers", []):
                if any(ch.isalpha() and ch not in ALPHABET for ch in c["plain"]): errs.append(f"{wf.relative_to(ROOT)}: cipher {c['id']} plain text must be in capitals A–Ö")
    return errs


if __name__ == "__main__":
    cur = json.loads((ROOT / "curriculum.json").read_text())
    ids = {l["id"] for k, m in cur.items() if not k.startswith("_") for l in m.get("lessons", [])}
    e = validate(ids)
    print("\n".join(e) or "lumatutor.json OK")
    sys.exit(1 if e else 0)
