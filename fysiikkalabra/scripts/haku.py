"""Hakuindeksi (work queue 86.1; suunnitelma docs/briefs/loydettavyys-2026-12-13-suunnitelma.md kohdat 3 ja 9, B 409):
the site search index, generated at build time from what the site already has. No interface (that is 86.2), no
storage, no request, no hand-kept copy of any content.

One file per language, `haku/<kieli>.json` in that language's output folder (fi at the root, `en/haku/en.json`,
`fi-easy/haku/fi-easy.json`); every `h` in it is relative to that folder. The interface loads it lazily on the first
focus of the search field (the mixer's `write_shards` pattern). Format version 1:

  {"v": 1, "lang": "fi",
   "st": {"tutki": "Tutki", "selita": "Teoria", "sovella": "Esimerkit", "exercises": "Tehtävät"},   label of an action
   "syn": {"nopeus": ["vauhti"], ...},       the synonym table (haku-synonyymit.tsv), stems to stems
   "r": [row, ...]}                          rows in curriculum order: modules, chapters, then concepts, formulas, simulations, pages

  row = {"t": type, "n": title, "c": module code, "h": href, "v": [stage ids], "a": primary stems, "b": secondary stems,
         "y": symbols, "z": symbols of a chapter's formulas, "u": [chapter ids], "x": first formula in LaTeX}      (only the keys that apply)
  type  m module or course page · l chapter or FY9 unit · k concept · f formula · s simulation · p other page

A chapter row's actions are its `v` stages, each an anchor of the chapter's own page (`<h>#<stage id>`); a concept's
or formula's own `h` already carries the anchor of the Teoria stage, a simulation's that of Tutki. Only a published
page and a stage the built page really has are ever linked (`check` proves it on the built site).

Sources, all existing: curriculum and lesson titles (`modules`), the built chapter pages (which stages exist), each
lesson's inquiry.json (`learn`, activity titles) and meta.json (`glossary`), example-names.json, kortit/*.json (concept
cards), glossary.json (Finnish terms and `see_also`), the formula list (kaavahakemisto.collect), the simulation gallery
(simulaatiogalleria.collect), the FY9 units and the local courses. Not indexed (plan, decision 12): single task texts,
solutions, YTL material, YO tasks.

Relevance (`search`, the reference the interface of 86.2 copies; `scripts/haku_golden.json` holds the cases both run):
a query word matches a row when its stem equals a stem of the row's title (100), starts the title's stem or word (60),
equals a stem of the secondary words (30), starts one (15); the prefix is the query's whole stem, so paino does not find paine and pain finds both, or, for one character, is one of the row's symbols (60) or of its formulas' symbols (40),
never a word through a synonym. In a query of several words a lone letter also matches the same letter standing alone in the
row's title (20): the s of "Newton's second law", the X of "X-ray imaging".
All words must match. Every query word in the title +40, the title exactly the query +25, the query starting the title +15; a
type adds a bonus (chapter 60, module 50, concept 15, formula 10, simulation 8, page 5), so a chapter with the word in its
title is above the concept of that name, which is above a chapter that only mentions it. Synonyms count 0,8 times. With no result at
all, a word of five letters or more may differ from a stem of the index by one edit (Damerau), at 0,5 times.

  python scripts/haku.py check [site]     every link of every `haku/<kieli>.json` of the built site leads to a page and an anchor that are there
  python scripts/haku.py stat [site]      the number of rows and the size of each index
  python scripts/haku.py try <fi|en|fi-easy> <query>   search the index made from the sources alone (no built site; every chapter counts as published)
"""
import gzip
import html as _html
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

FORMAT = 1
DIR = "haku"
SYNONYMS = ROOT / "haku-synonyymit.tsv"
ACTIONS = ("tutki", "selita", "sovella", "exercises")     # the stages a chapter row offers, in the page's order (plan 3: Tutki · Teoria · Esimerkit · Tehtävät)
THEORY, SIM = "selita", "tutki"
TYPE_BONUS = {"l": 60, "m": 50, "k": 15, "f": 10, "s": 8, "p": 5}
STOP = {"fi": {"ja", "tai", "on", "ei", "se", "että", "kun", "miten", "mitä", "miksi", "voi", "ovat", "sen", "ne", "kuin", "eli", "myös", "niin", "joka", "jos", "vai"},
        "en": {"the", "and", "of", "a", "an", "to", "in", "is", "how", "what", "why", "are", "for", "on", "or", "it", "with", "that", "can", "do"}}
GREEK = {r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\delta": "δ", r"\Delta": "Δ", r"\epsilon": "ε", r"\varepsilon": "ε", r"\eta": "η",
         r"\theta": "θ", r"\lambda": "λ", r"\mu": "μ", r"\nu": "ν", r"\pi": "π", r"\rho": "ρ", r"\sigma": "σ", r"\Sigma": "Σ", r"\tau": "τ",
         r"\phi": "φ", r"\varphi": "φ", r"\omega": "ω", r"\Omega": "Ω", r"\Phi": "Φ"}
GREEK_NAMES = {"alfa": "α", "alpha": "α", "beeta": "β", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "eeta": "η", "eta": "η",
               "theeta": "θ", "teeta": "θ", "theta": "θ", "lambda": "λ", "mu": "μ", "myy": "μ", "ny": "ν", "nu": "ν", "pii": "π", "pi": "π",
               "rho": "ρ", "roo": "ρ", "sigma": "σ", "tau": "τ", "fii": "φ", "phi": "φ", "omega": "ω", "omega_": "Ω"}


# ---- words and stems -------------------------------------------------------------------------------------------------

def words(s):
    """Lower-case words of a text (letters and digits, Unicode-normalised; a hyphen or a space ends a word)."""
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFC", str(s)).lower())


_FI_END = sorted("iden itten ien jen issa issä ille ilta iltä ista istä ssa ssä sta stä lla llä lta ltä lle ksi ina inä ita itä tta ttä ja jä ta tä na nä a ä n t".split(), key=len, reverse=True)
_FOLD = (("mm", "mp"), ("nn", "nt"), ("ll", "lt"), ("rr", "rt"), ("ng", "nk"), ("pp", "p"), ("tt", "t"), ("kk", "k"))
_VOW = "aeiouyäö"


def stem_fi(w):
    """The key that inflected forms of a Finnish word share (paine, paineen, paineessa, paineita; lämpö, lämmön; nopeus, nopeuden;
    liike, liikkeen; hydrostaattinen, hydrostaattisen): the case ending off, a long final vowel short, consonant gradation
    folded. A final e or o stays, so paine and paino are two keys; a final a, ä or i goes (voima, voimia, voiman -> voim). A key is only for comparing."""
    if len(w) <= 3 or not w.isalpha(): return w
    if len(w) > 5 and w.endswith("nen"): w = w[:-3] + "s"                          # hydrostaattinen -> hydrostaattis
    if len(w) >= 7 and w.endswith(("utta", "yttä")): w = w[:-3] + "d"            # nopeutta, tiheyttä -> nopeud, tiheyd
    else:
        for e in _FI_END:
            if w.endswith(e) and len(w) - len(e) >= 3: w = w[:-len(e)]; break
    if len(w) > 3 and w[-1] in "aä": w = w[:-1]                                    # voima, voiman -> voim; energian -> energia -> energi
    if len(w) >= 5 and w.endswith("i"): w = w[:-1]                                # energi -> energ (so energia and voimia -> voim)
    if len(w) > 3 and w[-1] == w[-2] and w[-1] in _VOW: w = w[:-1]                # painee -> paine
    for x, y in _FOLD: w = w.replace(x, y)
    if len(w) >= 5 and w.endswith(("ude", "yde", "ise")): w = w[:-1]              # nopeude -> nopeud, hydrostaatise -> hydrostaatis
    if len(w) >= 5 and w.endswith(("us", "ys")): w = w[:-1] + "d"                 # nopeus -> nopeud
    if len(w) >= 5 and w.endswith(("uks", "yks")): w = w[:-2] + "d"               # nopeuksia -> nopeud
    return w


def stem_en(w):
    """The same for English: plurals, -ing, -ed and a final -e off."""
    if len(w) <= 3 or not w.isalpha(): return w
    if w.endswith("ies") and len(w) > 4: w = w[:-3] + "y"
    elif w.endswith("sses"): w = w[:-2]
    elif w.endswith(("ing", "ed")) and len(w) - 3 >= 4: w = w[:-3] if w.endswith("ing") else w[:-2]
    elif w.endswith("es") and len(w) > 4: w = w[:-2]
    elif w.endswith("s") and not w.endswith("ss") and len(w) > 3: w = w[:-1]
    if w.endswith("e") and len(w) > 4: w = w[:-1]
    return w


def stem(w, lang):
    return stem_en(w) if lang == "en" else stem_fi(w)


MATH = re.compile(r"\$[^$]*\$")


def plain(text):
    """A title without its inline LaTeX (`Tiheys: $m = \\rho V$` -> `Tiheys:`): the formula's words are not words; its symbols go to `y`."""
    return MATH.sub(" ", str(text))


def stems(text, lang, stop=True):
    """The distinct stems of a text's words, in order; stop words and one-letter words stay out."""
    sw = STOP["en" if lang == "en" else "fi"] if stop else ()
    out = []
    for w in words(plain(text)):
        if w in sw or (len(w) < 2 and not w.isdigit()): continue
        s = stem(w, lang)
        if s not in out: out.append(s)
    return out


def symbols(tex):
    """The symbols of a formula in LaTeX: single letters and Greek letters, case kept, without units, indices and words
    (`p = \\frac{F}{A}` -> p F A; `\\rho` -> ρ; `\\text{...}`, `\\,` and `_\\text{...}` are left out)."""
    t = re.sub(r"\\text\{[^}]*\}|\\mathrm\{[^}]*\}|\\operatorname\{[^}]*\}", " ", tex)
    t = re.sub(r"_\{[^}]*\}|_[A-Za-z0-9]", " ", t)           # indices: G_Maa, v_0
    out = []
    for m in re.finditer(r"\\[A-Za-z]+|[A-Za-zα-ωΑ-Ω]", t):
        s = m.group(0)
        s = GREEK.get(s, None if s.startswith("\\") else s)
        if s and s not in out: out.append(s)
    return out


# ---- the synonym table --------------------------------------------------------------------------------------------------

def load_synonyms(lang, path=None):
    """{stem: [stem, ...]} from haku-synonyymit.tsv: columns kieli (fi, en or *), sana, vastineet (comma-separated).
    A query word that stems to `sana` also finds what `vastineet` find. One way: write both lines for both ways."""
    path = Path(path) if path else SYNONYMS
    out = {}
    if not path.is_file(): return out
    ln = "en" if lang == "en" else "fi"
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"): continue
        cols = line.split("\t")
        if len(cols) < 3 or cols[0] not in (ln, "*", lang): continue
        key = cols[1].strip() if len(cols[1].strip()) == 1 else stem(words(cols[1])[0], lang) if words(cols[1]) else ""
        vals = [v.strip() if len(v.strip()) == 1 else (stem(words(v)[0], lang) if words(v) else "") for v in cols[2].split(",")]
        vals = [v for v in vals if v and v != key]
        if key and vals: out.setdefault(key, [])[:] = list(dict.fromkeys(out.get(key, []) + vals))
    return out


# ---- the index --------------------------------------------------------------------------------------------------------

STAGE_RX = re.compile(r'<section\b[^>]*\bclass="[^"]*\bstage\b[^"]*"[^>]*\bid="([a-z]+)"')


def stage_ids(page_html):
    """The stage ids of a built chapter or unit page, in page order (`<section class="stage" id="tutki" ...>`)."""
    out = []
    for m in STAGE_RX.finditer(page_html):
        if m.group(1) not in out: out.append(m.group(1))
    return out


def cap(s): return s[:1].upper() + s[1:] if s else s


def add(rows, row):
    """Append a row; empty lists and strings leave the row, so the index stays small."""
    rows.append({k: v for k, v in row.items() if v not in ("", None, [])})


def build_index(lang, src):
    """The index of one language from plain, already resolved sources (build.py `gather`):

    src = {
      "labels":   {stage id: label},                         the action labels, from the language's lang file
      "type_words": {"s": "Simulaatiot", "f": "Kaavat", "k": "Käsitetakomo"},   the word a student types for a kind of row
      "modules":  [(code, title, [(chapter id, title), ...])],   published chapters only, in curriculum order
      "local":    [(code, title, href)],                      the school's own courses and the FY9 course page
      "units":    [(unit id, title, href)],                   FY9 units (and other units) this language publishes
      "stages":   {chapter or unit id: [stage ids of its built page]},
      "learn":    {id: [goal strings]}, "acts": {id: [activity titles]}, "example": {id: name}, "gloss": {id: [term strings]},
      "cards":    [{"kasite", "luku"}] concept cards, "glossary": [{"term", "lessons", "see_also"}],
      "formulas": [{"code", "entries": [{"name", "forms", "links": [(label, href)]}]}],
      "sims":     [{"code", "tiles": [(n, title, id)]}],  "questions": {id: hook question},
      "pages":    [(title, href)],
      "synonyms": {...} }"""
    rows = []
    tw = src.get("type_words", {})
    stg = src.get("stages", {})
    href = {}                                                   # chapter id -> page name
    acts_of = lambda cid: [s for s in ACTIONS if s in stg.get(cid, ())]

    def anchored(cid, stage):
        return f"{cid}.html#{stage}" if stage in stg.get(cid, ()) else f"{cid}.html"

    def formula_symbols(forms):
        return list(dict.fromkeys(s for f in forms for s in symbols(f)))
    of_chapter = {}                                             # chapter id -> the symbols of the formulas that link it (not for FY9 units: they have nearly all)
    for m in src.get("formulas", ()):
        for e in m["entries"]:
            for _, h in e["links"]:
                if h.endswith(".html"):
                    of_chapter[h[:-5]] = list(dict.fromkeys(of_chapter.get(h[:-5], []) + formula_symbols(e["forms"])))
    for code, title, chapters in src["modules"]:
        add(rows, {"t": "m", "n": title, "c": code, "h": f"{code}.html", "a": " ".join(stems(code + " " + title, lang))})
    for code, title, h in src.get("local", ()):
        add(rows, {"t": "m", "n": title, "c": code, "h": h, "a": " ".join(stems(code + " " + title, lang))})
    for code, _, chapters in src["modules"]:
        for cid, title in chapters:
            href[cid] = f"{cid}.html"
            sec = []
            for part in (src["learn"].get(cid, ()), src["acts"].get(cid, ()), [src["example"].get(cid, "")], src["gloss"].get(cid, ())):
                sec += stems(" ".join(part), lang)
            prim = stems(title, lang)
            add(rows, {"t": "l", "n": title, "c": code, "h": f"{cid}.html", "v": acts_of(cid), "a": " ".join(prim), "y": [x for m in MATH.findall(title) for x in symbols(m.strip("$"))], "z": of_chapter.get(cid),
                       "b": " ".join(dict.fromkeys(s for s in sec if s not in prim))})
    for uid, title, h in src.get("units", ()):
        code = uid.split("-")[0].upper()
        add(rows, {"t": "l", "n": title, "c": code, "h": h, "v": [s for s in ACTIONS if s in stg.get(uid, ())], "a": " ".join(stems(title, lang))})
    chapter_title = {cid: t for _, _, cs in src["modules"] for cid, t in cs}
    seen = set()
    for c in src.get("cards", ()):
        cid = c.get("luku")
        if cid not in chapter_title: continue
        key = (" ".join(stems(c["kasite"], lang)), cid)
        if key in seen: continue
        seen.add(key)
        add(rows, {"t": "k", "n": c["kasite"], "c": cid.split("-")[0].upper(), "h": anchored(cid, THEORY), "u": [cid],
                   "a": " ".join(stems(c["kasite"], lang)), "b": " ".join(stems(tw.get("k", ""), lang))})
    for g in src.get("glossary", ()):
        ls = [l for l in g.get("lessons", ()) if l in chapter_title]
        if not ls: continue
        key = (" ".join(stems(g["term"], lang)), ls[0])
        if key in seen or any((key[0], l) in seen for l in ls): continue
        seen.add(key)
        add(rows, {"t": "k", "n": g["term"], "c": ls[0].split("-")[0].upper(), "h": anchored(ls[0], THEORY), "u": ls,
                   "a": " ".join(stems(g["term"], lang)), "b": " ".join(dict.fromkeys(stems(" ".join(g.get("see_also", ())) + " " + tw.get("k", ""), lang)))})
    for m in src.get("formulas", ()):
        for e in m["entries"]:
            links = [h for _, h in e["links"] if h.endswith(".html") and h[:-5] in chapter_title or h.endswith(".html") and h[:-5] in stg]
            if not links: continue
            cids = [h[:-5] for h in links]
            sy = formula_symbols(e["forms"])
            add(rows, {"t": "f", "n": cap(e["name"]), "c": m["code"], "h": anchored(cids[0], THEORY), "u": cids, "y": sy, "x": e["forms"][0] if e["forms"] else "",
                       "a": " ".join(stems(e["name"], lang)), "b": " ".join(stems(tw.get("f", ""), lang))})
    for m in src.get("sims", ()):
        for _, title, cid in m["tiles"]:
            add(rows, {"t": "s", "n": title, "c": m["code"], "h": anchored(cid, SIM), "u": [cid], "a": " ".join(stems(title, lang)),
                       "b": " ".join(dict.fromkeys(stems(src.get("questions", {}).get(cid, "") + " " + tw.get("s", ""), lang)))})
    for title, h in src.get("pages", ()):
        add(rows, {"t": "p", "n": title, "h": h, "a": " ".join(stems(title, lang))})
    return {"v": FORMAT, "lang": lang, "st": {s: src["labels"][s] for s in ACTIONS if s in src["labels"]}, "syn": src.get("synonyms", {}), "r": rows}


def dump(index):
    return json.dumps(index, ensure_ascii=False, separators=(",", ":"))


# ---- reading the sources of the build -----------------------------------------------------------------------------------

def gather(lang, out, modules, built, kaava_mods, sim_mods, local, units, pages, labels, type_words):
    """src for build_index, read from what build.py has in hand and from the existing source files (never copied by hand).

    out: the language's output folder (the built pages say which stages exist); modules: [(code, {"title", "lessons": [{id, title}]})]
    in the language; built: published chapter ids; kaava_mods, sim_mods: the collect() results of the formula and simulation
    pages; local: {code: title} of the courses with a page here; units: [(id, title, href)]; pages: [(title, file name)] that exist."""
    import concept_cards, courses
    mods = [(code, mod["title"], [(l["id"], l["title"]) for l in mod.get("lessons", []) if l["id"] in built]) for code, mod in modules]
    mods = [m for m in mods if m[2]]
    ids = [cid for _, _, cs in mods for cid, _ in cs]
    stg = {}
    for i in ids + [u for u, _, _ in units]:
        f = out / f"{i}.html"
        if f.is_file(): stg[i] = stage_ids(f.read_text(encoding="utf-8"))
    learn, acts, example, gloss, questions = {}, {}, {}, {}, {}
    ex = json.loads((ROOT / "example-names.json").read_text(encoding="utf-8")) if (ROOT / "example-names.json").is_file() else {}
    ex_l = ex.get(lang) if lang in ex else ex.get("fi", {})
    for cid in ids:
        folder = next(iter(sorted((ROOT / "content" / lang).glob(f"*/{cid}"))), None) if (ROOT / "content" / lang).is_dir() else None
        if folder is None or not (folder / "inquiry.json").is_file(): folder = next(iter(sorted((ROOT / "content" / "fi").glob(f"*/{cid}"))), None)
        if folder is None: continue
        q = json.loads((folder / "inquiry.json").read_text(encoding="utf-8")) if (folder / "inquiry.json").is_file() else {}
        learn[cid] = list(q.get("learn") or [])
        acts[cid] = [a["title"] for a in q.get("activities", []) if a.get("title") and a.get("stage") in ("tutki", "selita", "sovella")]
        questions[cid] = next((a.get("question", "") for a in q.get("activities", []) if a.get("type") == "hook"), "")
        example[cid] = ex_l.get(cid) or ex.get("fi", {}).get(cid, "")
        meta = folder / "meta.json"
        gloss[cid] = list(json.loads(meta.read_text(encoding="utf-8")).get("glossary") or []) if meta.is_file() else []
    cards = [c for code, _ in modules for c in concept_cards.cards_of(code, lang)]   # of the modules given: physics or chemistry
    glossary = json.loads((ROOT / "glossary.json").read_text(encoding="utf-8")) if lang != "en" else []
    return {"labels": labels, "type_words": type_words, "modules": mods,
            "local": [(c, t, f"{c}.html") for c, t in local.items() if (out / f"{c}.html").is_file()],
            "units": [u for u in units if (out / u[2].split("#")[0]).is_file()],
            "stages": stg, "learn": learn, "acts": acts, "example": example, "gloss": gloss, "questions": questions,
            "cards": cards, "glossary": glossary, "formulas": kaava_mods, "sims": sim_mods, "pages": pages,
            "synonyms": load_synonyms(lang)}


def source_index(lang):
    """The index from the sources alone, with no built site: every chapter that has a lesson folder counts as published and has all
    four actions. For the relevance tests and for `haku.py try <query>`; the real index (`write`) reads the built pages instead."""
    import courses, kaavahakemisto, simulaatiogalleria, i18n
    cur = courses.curriculum()
    tr = {}
    f = ROOT / "content" / lang / "courses.json"
    if lang != i18n.SOURCE and f.is_file(): tr = json.loads(f.read_text(encoding="utf-8"))
    modules = []
    for code, mod in cur.items():
        if code.startswith("_"): continue
        t = tr.get(code, {})
        lessons = [dict(l, title=t.get("lessons", {}).get(l["id"], l["title"])) for l in mod.get("lessons", [])
                   if (ROOT / "content" / (lang if (ROOT / "content" / lang / code / l["id"]).is_dir() else "fi") / code / l["id"] / "meta.json").is_file()]
        if lessons: modules.append((code, {"title": t.get("title", mod["title"]), "lessons": lessons}))
    ids = {l["id"] for _, m in modules for l in m["lessons"]}
    T = i18n.T(lang) if hasattr(i18n, "T") and callable(i18n.T) else None
    def tx(key, default):
        try:
            return i18n.strings(lang if lang in i18n.languages() else i18n.SOURCE) and (T(key) if T else default)
        except Exception: return default
    pub = {i: (i, f"{i}.html") for i in ids}
    kaava = kaavahakemisto.collect(lang, pub, {c: m["title"] for c, m in modules})
    sims = simulaatiogalleria.collect(modules, ids, simulaatiogalleria.sim_ids(courses.lessons()))
    stages = {i: list(ACTIONS) for i in ids}
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        src = gather(lang, Path(d), modules, ids, kaava, sims, {}, [], [], {"tutki": "Tutki", "selita": "Teoria", "sovella": "Esimerkit", "exercises": "Tehtävät"},
                     {"s": "Simulaatiot" if lang != "en" else "Simulations", "f": "Kaavat" if lang != "en" else "Formulas", "k": "Käsitetakomo" if lang != "en" else "Concept cards"})
    src["stages"] = stages
    return build_index(lang, src)


def write(lang, out, **kw):
    """Write haku/<lang>.json into the language's output folder; the path relative to `out` (build.py's `expected` list)."""
    index = build_index(lang, gather(lang, out, **kw))
    d = out / DIR
    d.mkdir(exist_ok=True)
    (d / f"{lang}.json").write_text(dump(index), encoding="utf-8")
    return f"{DIR}/{lang}.json"


# ---- search (the reference of the interface) ------------------------------------------------------------------------------

def damerau1(a, b):
    """True when a and b differ by one insertion, deletion, substitution or swap of two neighbours."""
    if a == b: return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1: return False
    i = 0
    while i < min(la, lb) and a[i] == b[i]: i += 1
    if la == lb:
        if a[i + 1:] == b[i + 1:]: return True
        return i + 1 < la and a[i] == b[i + 1] and a[i + 1] == b[i] and a[i + 2:] == b[i + 2:]
    if la > lb: a, b = b, a
    return a[i:] == b[i + 1:]


def query_terms(q, lang):
    """[(raw word, stem)] of a query: Greek letters by name become the letter; a one-letter symbol keeps its case (F is not f);
    stop words go unless nothing else is left."""
    ws = re.findall(r"[^\W_]+", unicodedata.normalize("NFC", str(q)))
    ws = [GREEK_NAMES.get(w.lower(), w if len(w) == 1 else w.lower()) if len(ws) == 1 else w if len(w) == 1 else w.lower() for w in ws]   # "rho" alone is ρ; in "beta radiation" it is a word
    sw = STOP["en" if lang == "en" else "fi"]
    keep = [w for w in ws if w not in sw] or ws
    return [(w, w if len(w) == 1 else stem(w, lang)) for w in keep]


def _word_score(raw, st, row, syn_weight=1.0):
    """The best score of one query word against a row, or 0."""
    a, b, y = row.get("a", "").split(), row.get("b", "").split(), row.get("y", ())
    if len(raw) == 1:                                        # a symbol: the row's own symbols only, its formulas' after its title's
        return 60 if raw in y else 40 if raw in row.get("z", ()) else 0
    if st in a: return 100 * syn_weight
    lo = st
    if any(x.startswith(lo) for x in a) or any(w.startswith(raw) for w in words(plain(row.get("n", "")))): return 60 * syn_weight
    if st in b: return 30 * syn_weight
    if any(x.startswith(lo) for x in b): return 15 * syn_weight
    return 0


def _score(row, terms, syn, fuzzy):
    total, in_title = 0.0, 0
    a = row.get("a", "").split()
    for raw, st in terms:
        best = _word_score(raw, st, row)
        for alt in syn.get(st, ()) if len(raw) > 1 else ():   # a symbol is never widened to words that name it
            best = max(best, _word_score(alt, alt, row, 0.8))
        for alt in fuzzy.get(st, ()):
            best = max(best, _word_score(alt, alt, row, 0.5))
        if not best and len(raw) == 1 and len(terms) > 1 and raw.lower() in words(plain(row.get("n", ""))): best = 20   # a letter of the title among other words: Newton's, X-ray
        if not best: return 0
        total += best
        in_title += st in a or (len(raw) == 1 and (raw in row.get("y", ()) or raw in row.get("z", ())))   # a chapter's formulas count: chapter before formula
    n = len(terms)
    if in_title == n: total += 40
    if a and len(a) == n and in_title == n: total += 25          # the title is exactly the query
    if a and terms and terms[0][1] == a[0]: total += 15          # and the title's first word is the query's first
    return total + TYPE_BONUS.get(row["t"], 0) - min(len(a), 12) * 0.1       # of two equal matches the shorter title is nearer


def search(index, q, limit=20):
    """The rows that answer a query, best first: [(score, row)]. See the module's Relevance paragraph."""
    lang, rows, syn = index["lang"], index["r"], index.get("syn", {})
    terms = query_terms(q, lang)
    if not terms: return []
    def run(fuzzy):
        res = [(s, i, r) for i, r in enumerate(rows) if (s := _score(r, terms, syn, fuzzy))]
        res.sort(key=lambda x: (-x[0], x[1]))
        return [(s, r) for s, _, r in res[:limit]]
    hits = run({})
    if hits: return hits
    vocab = {w for r in rows for k in ("a", "b") for w in r.get(k, "").split() if len(w) >= 4}
    fuzzy = {st: [v for v in vocab if damerau1(st, v)] for raw, st in terms if len(raw) >= 5}
    return run({k: v for k, v in fuzzy.items() if v})


# ---- the check on the built site ------------------------------------------------------------------------------------------

def check(site):
    """[error] for every index of the built site: each row's `h` is a page of the language's folder with its anchor, each
    `v` stage and each `u` chapter exists, the file is small and valid. A language folder is a folder with an index.html."""
    site = Path(site)
    errors, n = [], 0
    for folder in [site] + sorted(p for p in site.iterdir() if p.is_dir() and (p / DIR).is_dir()):
        for f in sorted((folder / DIR).glob("*.json")) if (folder / DIR).is_dir() else []:
            n += 1
            idx = json.loads(f.read_text(encoding="utf-8"))
            who = f.relative_to(site).as_posix()
            if idx.get("v") != FORMAT: errors.append(f"{who}: unknown format {idx.get('v')}")
            pages = {}

            def ids_of(page):
                if page not in pages:
                    p = folder / page
                    pages[page] = set(re.findall(r'\bid="([^"]+)"', p.read_text(encoding="utf-8"))) if p.is_file() else None
                return pages[page]
            for r in idx["r"]:
                h = r["h"]
                page, _, anchor = h.partition("#")
                ids = ids_of(page) if not page.startswith("..") else ids_of_outside(folder, page)
                if ids is None: errors.append(f"{who}: {r['n']!r} links to {h}: no such page"); continue
                if anchor and anchor not in ids: errors.append(f"{who}: {r['n']!r} links to {h}: no such anchor")
                for s in r.get("v", ()):
                    if s not in ids: errors.append(f"{who}: {r['n']!r} offers the stage {s} that {page} does not have")
                for cid in r.get("u", ()):
                    if ids_of(f"{cid}.html") is None: errors.append(f"{who}: {r['n']!r} names the chapter {cid} that is not a page here")
            if f.stat().st_size == 0: errors.append(f"{who}: empty")
    if not n: errors.append("no haku/<kieli>.json found")
    return errors


def ids_of_outside(folder, page):
    p = (folder / page.split("#")[0]).resolve()
    return set(re.findall(r'\bid="([^"]+)"', p.read_text(encoding="utf-8"))) if p.is_file() else None


def stat(site):
    site = Path(site)
    for f in sorted(site.glob(f"**/{DIR}/*.json")):
        raw = f.read_bytes()
        idx = json.loads(raw)
        by = {}
        for r in idx["r"]: by[r["t"]] = by.get(r["t"], 0) + 1
        print(f"{f.relative_to(site).as_posix()}: {len(idx['r'])} rows {sorted(by.items())}, {len(raw) // 1024} kB, gzip {len(gzip.compress(raw)) // 1024} kB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    site = ROOT / (sys.argv[2] if len(sys.argv) > 2 else "site")
    if cmd == "stat": stat(site)
    elif cmd == "try":                                    # python scripts/haku.py try fi "paine"
        lang, q = sys.argv[2], " ".join(sys.argv[3:])
        for sc, r in search(source_index(lang), q, 12): print(f"{sc:6.0f} {r['t']} {r.get('c', ''):4} {r['n']}  ->  {r['h']}")
    elif cmd == "check":
        errs = check(site)
        for e in errs[:50]: print("FAIL", e)
        print(f"{len(errs)} errors" if errs else "haku: every link leads to a page and an anchor that are there")
        sys.exit(1 if errs else 0)
    else: sys.exit(__doc__)
