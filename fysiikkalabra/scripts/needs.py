"""The prerequisite map (work queue 48, plan docs/audits/2026-12-04-esitietokartta-suunnitelma.md): what a chapter needs.

  python scripts/needs.py check [--from-prior]   every check below; exit 1 on an error (CI runs `check --from-prior` and `check`)
  python scripts/needs.py graph [--from-prior]   the edges chapter -> chapter (JSON): direct, through a card, through `prerequisites`
  python scripts/needs.py cross [--from-prior]   the references between modules (no FY1…FY8 order is assumed; only a cycle is an error)
  python scripts/needs.py reverse <target> [--from-prior]   which chapters need a lesson id, `card:<id>` or `math:<id>`
  python scripts/needs.py report [--from-prior]  counts, hub targets, unused registry topics
  python scripts/needs.py propose <COURSE>       write docs/esitiedot/<COURSE>-ehdotus.md (evidence per chapter; generated, git-ignored)
  python scripts/needs.py migrate <COURSE> [--write] [--drop]   report, or move the Pohjatiedot lines into the field (--drop: out of inquiry.json)

The map is the optional field `prior` of a chapter's entry in curriculum.json (read by courses.curriculum(), beside
`prerequisites`), at most five items in order of importance:

  "prior": [ {"to": "<fy4-1 | card:<card id> | math:<topic>>", "use": "<one line: what this chapter uses it for>"} ]

`to` is a chapter (kortit/ card ids are permanent; a card brings the chapter it belongs to), a concept card, or a topic of
upper-secondary mathematics in esitiedot-matematiikka.json (no link, not on the site). Everyday and lower-secondary facts are no
prerequisites (P4 A) and have no kind. A module may set `"prior_ready": true`: then every chapter of it has a `prior` list or
`"prior_none": "<reason>"` (check 14). The translations are in the chapter's meta.json as `"prior": {"<to>": "<use in that language>"}`
(check_i18n.py; `lang_problems` below). No student data, no tracking; the map is read by scripts and the learning path only.

`--from-prior` reads the existing free-text *Pohjatiedot* (content/fi/<COURSE>/<id>/inquiry.json `prior`, a line that names its chapter
as "(luku *Title*)" or "luvusta *Title*") as the same kind of rows and runs the same graph checks on the whole present material, before
a single row has moved. A row without a chapter (mathematics, everyday knowledge) is counted as dropped, not an error.

Checks (the plan's numbers): 1 structure, 2 at most five, 3 the target exists, 4 no self-reference, 5 no cycle (every module together,
`prerequisites` included), 6 inside a module a target comes earlier in the module's lesson list (not by id number), 7 references between
modules are allowed and listed, 8 inside a module a target's chapter is in the `prerequisites` closure (a `prerequisites` item no row
supports is a warning), 9 a target already inside another target's closure is a warning, 10 no target twice, no card with its own chapter,
11 translations (check_i18n.py), 14 coverage of a `prior_ready` module, 15 an unused registry topic is a warning."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses
from courses import ROOT

MAX_PRIOR = 5
MAX_USE = 90                      # characters of the Finnish line (plan 3.2); two lines at 360 px
MATH_FILE = "esitiedot-matematiikka.json"
LANGS = ("en", "fi-easy")         # the translations of a `use` line (Finnish is the source)
LESSON = courses.LESSON_ID


def modules():
    """{code: module entry} of the modules that have lessons, in the order of curriculum.json."""
    return {k: v for k, v in courses.curriculum().items() if not k.startswith("_") and isinstance(v, dict) and v.get("lessons")}


def lesson_list():
    """[(lesson id, module code, position in the module's lesson list)]: the order of the list, not of the id's number."""
    return [(l["id"], code, i) for code, m in modules().items() for i, l in enumerate(m["lessons"])]


def lesson_slots():
    return {l["id"]: l for m in modules().values() for l in m["lessons"]}


def cards():
    """{card id: chapter id} of the Finnish concept cards (kortit/fy*.json; a card's id is permanent)."""
    out = {}
    for f in sorted((ROOT / "kortit").glob("fy*.json")):
        for c in json.loads(f.read_text()).get("kortit", []): out[c["id"]] = c.get("luku")
    return out


def math_topics():
    """{topic id: entry} of the registry of upper-secondary mathematics topics (esitiedot-matematiikka.json)."""
    f = ROOT / MATH_FILE
    return {a["id"]: a for a in json.loads(f.read_text()).get("aiheet", [])} if f.is_file() else {}


def kind_of(to):
    if not isinstance(to, str): return None
    if to.startswith("card:"): return "card"
    if to.startswith("math:"): return "math"
    return "lesson" if LESSON.match(to) else None


# ------------------------------------------------------------------ the rows

def field_rows():
    """{lesson id: [row]} from curriculum.json `prior`; a lesson without the field is absent."""
    return {l["id"]: l["prior"] for l in lesson_slots().values() if "prior" in l}


def _norm(t): return re.sub(r"\s+", " ", t.strip().lower())


def title_index():
    """{normalised title: lesson id}: the full title or its part before ':' (the rule of inquiry.chapter_href); the first lesson wins a repeated title."""
    out = {}
    for lid, l in lesson_slots().items():
        full = _norm(l.get("title", ""))
        for t in (full, _norm(full.split(":")[0])): out.setdefault(t, lid)
    return out


REF = re.compile(r"\(luku\s+\*?([^*()]+?)\*?\)|\*([^*]+)\*")


def prior_lines(lid):
    """The Finnish Pohjatiedot lines of a lesson (content/fi/<COURSE>/<id>/inquiry.json `prior`), [] when it has none."""
    f = ROOT / "content" / courses.SOURCE_LANG / courses.course_of(lid) / lid / "inquiry.json"
    return json.loads(f.read_text()).get("prior", []) if f.is_file() else []


def from_prior_rows():
    """({lesson id: [row]}, [(lesson id, line) with no chapter]) from the existing free-text *Pohjatiedot* of every curriculum lesson."""
    idx, rows, dropped = title_index(), {}, []
    for lid, slot in lesson_slots().items():
        for line in prior_lines(lid):
            hits = []
            for m in REF.finditer(line):
                t = idx.get(_norm(m.group(1) or m.group(2)))
                if t and t not in hits: hits.append(t)
            if not hits: dropped.append((lid, line))
            have = {r["to"] for r in rows.get(lid, [])}   # two lines about one chapter are one target here
            rows.setdefault(lid, []).extend({"to": t, "use": line} for t in hits if t not in have)
    return rows, dropped


# ------------------------------------------------------------------ the graph

def closure(lid, slots=None):
    """The chapters `prerequisites` reach from lid (not lid itself)."""
    slots, seen, todo = slots or lesson_slots(), set(), list((slots.get(lid) or {}).get("prerequisites", []))
    while todo:
        x = todo.pop()
        if x in seen or x not in slots: continue
        seen.add(x); todo += slots[x].get("prerequisites", [])
    return seen


def target_lesson(to, card_map=None):
    """The chapter a target belongs to: itself, a card's chapter, None for mathematics."""
    k = kind_of(to)
    return to if k == "lesson" else (card_map if card_map is not None else cards()).get(to[5:]) if k == "card" else None


def edges(rows, with_prerequisites=True):
    """{chapter: {chapter it needs}} from the rows (a card by its chapter), and from `prerequisites`."""
    cm, out = cards(), {}
    for lid, rs in rows.items():
        for r in rs:
            t = target_lesson(r.get("to"), cm)
            if t: out.setdefault(lid, set()).add(t)
    if with_prerequisites:
        for lid, l in lesson_slots().items():
            for p in l.get("prerequisites", []): out.setdefault(lid, set()).add(p)
    return out


def find_cycle(g):
    """One cycle of {node: {nodes}} as a list [a, b, ..., a], or None (depth-first, colours)."""
    colour, stack = {}, []
    def visit(n):
        colour[n] = 1; stack.append(n)
        for m in sorted(g.get(n, ())):
            if colour.get(m) == 1: return stack[stack.index(m):] + [m]
            if m not in colour and (c := visit(m)): return c
        stack.pop(); colour[n] = 2
    for n in sorted(g):
        if n not in colour and (c := visit(n)): return c
    return None


def cross_edges(rows):
    """[(consumer, target chapter, consumer module, target module)] of the rows that cross a module."""
    pos, cm, out = {l: c for l, c, _ in lesson_list()}, cards(), []
    for lid, rs in sorted(rows.items()):
        for r in rs:
            t = target_lesson(r.get("to"), cm)
            if t and t in pos and lid in pos and pos[t] != pos[lid]: out.append((lid, t, pos[lid], pos[t]))
    return out


# ------------------------------------------------------------------ the checks

def check_rows(rows, strict=True):
    """(errors, warnings, info) for {lesson id: [row]}. strict False (`--from-prior`): free text is no `use` line, and a lesson that
    has no row of its own for a `prerequisites` item is not warned."""
    errs, warns, info = [], [], []
    slots, cm, topics = lesson_slots(), cards(), math_topics()
    where = {l: (c, i) for l, c, i in lesson_list()}
    for lid, rs in sorted(rows.items()):
        w = lambda m: f"{lid}: {m}"
        if lid not in slots: errs.append(w("not a lesson slot of curriculum.json")); continue
        if not isinstance(rs, list): errs.append(w("`prior` is a list")); continue
        if len(rs) > MAX_PRIOR: errs.append(w(f"{len(rs)} prerequisites, at most {MAX_PRIOR}"))                       # 2
        seen, targets = set(), []
        for r in rs:
            if not isinstance(r, dict) or set(r) != {"to", "use"}: errs.append(w(f"a prerequisite is {{\"to\", \"use\"}} only: {r!r}")); continue   # 1
            to, use = r["to"], r["use"]
            if not isinstance(use, str) or not use.strip() or "\n" in use: errs.append(w(f"{to}: `use` is one non-empty line")); continue
            if strict and len(use) > MAX_USE: errs.append(w(f"{to}: `use` is {len(use)} characters, at most {MAX_USE}"))
            k = kind_of(to)
            if k is None: errs.append(w(f"{to!r}: a chapter id, `card:<id>` or `math:<topic>` (everyday and lower-secondary facts are not prerequisites)")); continue
            if to in seen: errs.append(w(f"{to}: twice in the list")); continue                                          # 10
            seen.add(to)
            t = target_lesson(to, cm)
            if k == "lesson" and to not in slots: errs.append(w(f"{to}: no such chapter in curriculum.json")); continue   # 3
            if k == "card" and to[5:] not in cm: errs.append(w(f"{to}: no such card in kortit/")); continue
            if k == "math" and to[5:] not in topics: errs.append(w(f"{to}: no such topic in {MATH_FILE}")); continue
            if t == lid: errs.append(w(f"{to}: the chapter itself or one of its own cards")); continue                  # 4
            if t: targets.append((to, t))
        for to, t in targets:
            if kind_of(to) == "card" and any(o == t for o, _ in targets): errs.append(w(f"{to}: and its chapter {t} both in the list"))
            if t not in where or lid not in where: continue
            (cl, il), (ct, it) = where[lid], where[t]
            if cl == ct:
                if it >= il: errs.append(w(f"{to}: chapter {t} is not earlier than {lid} in {cl}'s lesson list"))      # 6
                elif strict and t not in closure(lid, slots): errs.append(w(f"{to}: chapter {t} is not in the `prerequisites` closure of {lid}"))   # 8
                elif not strict and t not in closure(lid, slots): warns.append(w(f"{to}: chapter {t} is not in the `prerequisites` closure"))
        ts = [t for _, t in targets]
        for _, a in targets:
            if any(a != b and a in closure(b, slots) for b in ts): warns.append(w(f"{a}: already inside another target's `prerequisites` closure")); break   # 9
        if strict and lid in where:
            support = set().union(*(({t} | closure(t, slots)) for t in ts)) if ts else set()
            miss = [p for p in slots[lid].get("prerequisites", []) if p not in support and rs]
            if miss: warns.append(w(f"`prerequisites` {', '.join(miss)} supported by no row"))                         # 8
    cyc = find_cycle(edges(rows))                                                                                      # 5
    if cyc: errs.append("a cycle: " + " -> ".join(cyc))
    for a, b, ma, mb in cross_edges(rows): info.append(f"{a} ({ma}) needs {b} ({mb})")                               # 7
    return errs, warns, info


def check_modules():
    """Check 14: a module with `"prior_ready": true` has `prior` or `prior_none` on every chapter; `prior_none` is a reason."""
    errs = []
    for code, m in modules().items():
        if not m.get("prior_ready"): continue
        for l in m["lessons"]:
            if "prior" in l and l["prior"]: continue
            if not (isinstance(l.get("prior_none"), str) and l["prior_none"].strip()): errs.append(f"{l['id']}: {code} is prior_ready, so a `prior` list or `prior_none` with its reason")
    return errs


def lang_problems(lid, lang, tr_meta, rows=None):
    """Check 11: the translation's meta.json `prior` has exactly the Finnish targets, each with a non-empty one-line text.
    `tr_meta` is the parsed meta.json of the translation; `rows` the chapter's curriculum rows (default: curriculum.json)."""
    rows = field_rows().get(lid) if rows is None else rows
    if rows is None: return [f"meta.json prior: curriculum.json has no `prior` for {lid}"] if "prior" in tr_meta else []
    want, have = [r["to"] for r in rows], tr_meta.get("prior")
    if not isinstance(have, dict): return [f"meta.json prior: an object {{target: line}} for {', '.join(want) or 'no rows'}"] if want else []
    errs = []
    if set(have) != set(want): errs.append(f"meta.json prior: keys {sorted(set(have) ^ set(want))} differ from curriculum.json")
    errs += [f"meta.json prior.{k}: one non-empty line" for k, v in have.items() if not isinstance(v, str) or not v.strip() or "\n" in v]
    return errs


def lang_check():
    """Check 11 for every translated chapter that has `prior` in curriculum.json."""
    errs, rows = [], field_rows()
    for lang in LANGS:
        for folder in courses.lessons(lang=lang):
            lid = folder.name
            if lid not in rows: continue
            try: meta = courses.meta_of(folder)
            except (OSError, json.JSONDecodeError) as e: errs.append(f"{lang}/{lid}: meta.json: {e}"); continue
            errs += [f"{lang}/{lid}: {e}" for e in lang_problems(lid, lang, meta, rows[lid])]
    return errs


def unused_topics(rows):
    used = {r["to"][5:] for rs in rows.values() for r in rs if isinstance(r, dict) and kind_of(r.get("to")) == "math"}
    return sorted(set(math_topics()) - used)


def run_check(from_prior=False):
    """(errors, warnings, info lines, summary line)."""
    if from_prior:
        rows, dropped = from_prior_rows()
        errs, warns, info = check_rows(rows, strict=False)
        n = sum(len(v) for v in rows.values())
        return errs, warns, info, f"from-prior: {n} rows in {len(rows)} chapters, {len(dropped)} lines without a chapter dropped, {len(info)} references between modules"
    rows = field_rows()
    errs, warns, info = check_rows(rows)
    errs += check_modules() + lang_check()
    if rows: warns += [f"registry topic {t} is used by no chapter" for t in unused_topics(rows)]                      # 15
    return errs, warns, info, f"field: {sum(len(v) for v in rows.values())} rows in {len(rows)} chapters, {len(info)} references between modules"


# ------------------------------------------------------------------ the page and needs.json (PR 2)

def _meta_lang(lid, lang):
    """The parsed meta.json of a chapter in a translation, {} when there is none."""
    try: return courses.meta_of(courses.translation(courses.find_lesson(lid), lang))
    except (SystemExit, OSError, ValueError): return {}


def lesson_name(lid, lang):
    """The chapter's name as a student reads it: its title before ':' (the way a chapter is cited), in the page's language."""
    t = (_meta_lang(lid, lang).get("title") if lang != courses.SOURCE_LANG else None) or (lesson_slots().get(lid) or {}).get("title", lid)
    return t.split(":")[0].strip()


def card_info(cid, lang):
    """(concept name in the page's language, chapter id) of a card; fi-easy pages use the Finnish cards."""
    chapter = cards().get(cid)
    f = ROOT / "kortit" / ("en" if lang == "en" else "") / f"{cid.split('-')[0]}.json"
    name = cid
    if f.is_file():
        for c in json.loads(f.read_text()).get("kortit", []):
            if c["id"] == cid: name = c.get("kasite", cid); break
    return name, chapter


def page_row(row, lang, lid=None):
    """{to, kind, name, href, use} of one `prior` row for a page in `lang`: the name from the target, the line in the page's language
    (Finnish from curriculum.json, en and fi-easy from the chapter's meta.json `prior`). href is None for mathematics and an unknown chapter."""
    to, k = row["to"], kind_of(row["to"])
    use = row["use"]
    if lang != courses.SOURCE_LANG and lid:
        tr = (_meta_lang(lid, lang).get("prior") or {}).get(to)
        if isinstance(tr, str) and tr.strip(): use = tr
    if k == "lesson": name, href = lesson_name(to, lang), f"{to}.html"
    elif k == "card":
        name, ch = card_info(to[5:], lang)
        href = f"{ch}.html" if ch else None
    else:
        t = math_topics().get(to[5:]) or {}
        name, href = t.get(lang) or t.get(courses.SOURCE_LANG) or to[5:], None
    return {"to": to, "kind": k, "name": name, "href": href, "use": use}


def page_rows(lid, lang=courses.SOURCE_LANG):
    """The rows a chapter's page shows from curriculum.json `prior`, or None when the chapter has no field (the page then shows the old free-text list)."""
    rows = field_rows().get(lid)
    return None if rows is None else [page_row(r, lang, lid) for r in rows]


def needs_json(lang=courses.SOURCE_LANG):
    """The published map (site/needs.json, site/<lang>/needs.json): {chapter id: [{to, kind, href, name, use}]}, direct rows only (the closure is
    computed in the browser). Chapters without a field are absent. Carries no student data."""
    return {lid: [{k: v for k, v in page_row(r, lang, lid).items()} for r in rs] for lid, rs in sorted(field_rows().items())}


def fix_links(html, folder, lang_has=None):
    """Check 12 on a built page: a row's link must lead to a built page. Returns (html, warnings, errors).
    A link whose page is not in `folder` (its reviews are stale or the chapter is not built) is unwrapped and warned about; a row
    that names a built chapter (data-page) but came without a link is an error. `lang_has` replaces the file test (a test)."""
    has = lang_has or (lambda name: (pathlib.Path(folder) / name).is_file())
    warns, errs = [], []
    def unwrap(m):
        href = m.group(2)
        if has(href): return m.group(0)
        warns.append(f"the prior-knowledge link to {href} leads to no built page; shown without a link")
        return m.group(3)
    html = re.sub(r'<a class="prior-link"( [^>]*?)?href="([^"#?]+\.html)"[^>]*>(.*?)</a>', unwrap, html, flags=re.S)
    for m in re.finditer(r'<li class="prior-row"[^>]* data-page="([^"]+)"[^>]*>(.*?)</li>', html, re.S):
        if has(m.group(1)) and 'class="prior-link"' not in m.group(2): errs.append(f"a prior-knowledge row names the built page {m.group(1)} but has no link")
    return html, warns, errs


def fatal_errors(errs, page, left):
    """The errors of fix_links that stop the build. `left` is {page: st_mtime_ns} of the pages that were in the output folder before this
    run (preview/ is never wiped): one this run has not written again may predate a page the run builds, so its row has no link yet.
    A page written by this run, and every page of the site build (it starts from an empty folder), keeps its errors."""
    return [] if left.get(page) == page.stat().st_mtime_ns else errs


def removed_targets(base_rows, head_ids):
    """Check 13: the targets (chapter ids and card ids) the base's rows named that the head no longer has. head_ids: every chapter id and `card:<id>`."""
    seen = {r["to"] for rs in base_rows.values() for r in rs if kind_of(r["to"]) in ("lesson", "card")}
    return sorted(t for t in seen if t not in head_ids)


def head_ids():
    return set(lesson_slots()) | {"card:" + c for c in cards()}


def base_rows(ref):
    """{chapter id: [row]} of curriculum.json at a git ref (what the base of a pull request relied on)."""
    import subprocess
    out = subprocess.run(["git", "show", f"{ref}:fysiikkalabra/curriculum.json"], capture_output=True, text=True, cwd=ROOT)
    if out.returncode: sys.exit(f"git show {ref}:fysiikkalabra/curriculum.json: {out.stderr.strip()}")
    d = json.loads(out.stdout)
    return {l["id"]: l["prior"] for m in d.values() if isinstance(m, dict) for l in m.get("lessons", []) if "prior" in l}


def base_cards(ref):
    import subprocess
    ids = set()
    for f in sorted((ROOT / "kortit").glob("fy*.json")):
        out = subprocess.run(["git", "show", f"{ref}:fysiikkalabra/kortit/{f.name}"], capture_output=True, text=True, cwd=ROOT)
        if not out.returncode: ids |= {c["id"] for c in json.loads(out.stdout).get("kortit", [])}
    return ids


# ------------------------------------------------------------------ propose and migrate (PR 3a)

PROPOSAL_DIR = ROOT / "docs" / "esitiedot"
MATH_HITS = [("trigonometria", r"\\sin|\\cos|\\tan|sini|kosini|tangentti"), ("vektorit", r"\\overline|vektori|komponent"),
             ("juuret ja potenssit", r"\\sqrt|10\^\{"), ("toisen asteen yhtälö", r"toisen asteen yhtälö|\\pm\s*\\sqrt"),
             ("logaritmi", r"\\ln|\\log"), ("derivaatta ja tangentti", r"derivaatt|tangentti|kulmakerroin"), ("integraali", r"\\int")]


def _stem(word):
    w = word.lower()
    return w[:-2] if len(w) > 6 else w


def _lesson_text(lid):
    """The Finnish lesson text of a chapter (lesson.md and its exercises' solutions), "" when there is none."""
    folder = ROOT / "content" / courses.SOURCE_LANG / courses.course_of(lid) / lid
    return "\n".join(f.read_text() for f in (folder / "lesson.md", folder / "exercises" / "solutions.md") if f.is_file())


def card_hits(lid, text=None):
    """[(card id, chapter, concept, count)] of concept cards of OTHER chapters whose concept (its stem, so a case ending still matches)
    appears in this chapter's text, most often first. A candidate is only evidence: the chapter must come earlier (checked by the author
    and by `check`)."""
    text, cm = (text if text is not None else _lesson_text(lid)).lower(), cards()
    names = {}
    for f in sorted((ROOT / "kortit").glob("fy*.json")):
        for c in json.loads(f.read_text()).get("kortit", []): names[c["id"]] = c.get("kasite", "")
    out = []
    for cid, ch in cm.items():
        k = names.get(cid, "")
        if not k or ch == lid or ch is None: continue
        n = text.count(" ".join(_stem(w) if i == len(k.split()) - 1 else w.lower() for i, w in enumerate(k.split())))
        if n: out.append((cid, ch, k, n))
    return sorted(out, key=lambda x: (-x[3], x[0]))


def math_hits(text):
    return [(name, len(re.findall(rx, text, re.I))) for name, rx in MATH_HITS if re.search(rx, text, re.I)]


def propose_md(code):
    """The proposal of a course as Markdown (docs/esitiedot/<code>-ehdotus.md; generated, not committed): for every chapter its present
    Pohjatiedot with the chapter each names, the concept cards of other chapters its text uses, the mathematics its text shows and
    the goals and scope notes that name earlier knowledge. Evidence only: the author chooses at most five and writes the lines (plan 4.2)."""
    m = modules().get(code)
    if not m: sys.exit(f"{code}: no such module with lessons in curriculum.json")
    rows, dropped = from_prior_rows()
    gone = {}
    for lid, line in dropped: gone.setdefault(lid, []).append(line)
    notes = m.get("scope_notes") or []
    out = [f"# {code}: esitiedot, ehdotus (generoitu `needs.py propose {code}`, ei sitoutettu)", "",
           "Todisteet, ei päätöksiä: valitse luvulle enintään viisi kohdetta tärkeysjärjestykseen (suunnitelma 4.2), kirjoita `use`-rivi (≤90 merkkiä).", ""]
    if notes: out += ["## Kurssin `scope_notes`", ""] + [f"- {n}" for n in (notes if isinstance(notes, list) else [notes])] + [""]
    for l in m["lessons"]:
        lid, text = l["id"], _lesson_text(l["id"])
        out += [f"## {lid}: {l.get('title', '')}", ""]
        out += [f"- `prerequisites`: {', '.join(l.get('prerequisites', [])) or 'ei mitään'}"]
        out += [f"- Nykyinen Pohjatiedot → luku `{r['to']}`: {r['use']}" for r in rows.get(lid, [])]
        out += [f"- Nykyinen Pohjatiedot ilman lukua (matematiikka tai arki): {x}" for x in gone.get(lid, [])]
        out += [f"- Tavoite: {g}" for g in l.get("goals", []) if g.startswith("Taidot") or re.search(r"\bFY[1-8]\b", g)]
        hits = card_hits(lid, text)[:8]
        out += [f"- Kortti `card:{c}` (luku {ch}, *{k}*): {n} esiintymää" for c, ch, k, n in hits]
        out += [f"- Matematiikka *{name}*: {n} osumaa" for name, n in math_hits(text)]
        out += [""]
    return "\n".join(out)


def _insert_after_prerequisites(text, lid, rows):
    """curriculum.json text with `"prior": [...]` added to the chapter lid, right after its `prerequisites` list, in the file's own layout
    (the file is not what json.dumps writes, so it is edited as text). Returns None when the chapter has the field already or is not found."""
    lines = text.split("\n")
    try: i = next(n for n, x in enumerate(lines) if x.strip() == f'"id": "{lid}",')
    except StopIteration: return None
    ind = lines[i][: len(lines[i]) - len(lines[i].lstrip())]
    j = i
    while j < len(lines) and not lines[j].startswith(ind + "}"):
        if lines[j].startswith(ind + '"prior"'): return None
        j += 1
    k = next((n for n in range(i, j) if lines[n].startswith(ind + '"prerequisites"')), None)
    if k is None: return None
    end = k if lines[k].rstrip().endswith(("],", "]")) else next(n for n in range(k, j) if lines[n].startswith(ind + "]"))
    block = json.dumps(rows, ensure_ascii=False, indent=2).split("\n")
    block = [ind + (x if n else f'"prior": {x}') for n, x in enumerate(block)]
    block[-1] += ","
    if not lines[end].rstrip().endswith(","): lines[end] = lines[end].rstrip() + ","
    return "\n".join(lines[: end + 1] + block + lines[end + 1:])


def migrate_plan(code):
    """{lesson id: {"rows": [{to, use}] (the old line word for word), "long": [use over MAX_USE], "tr": {lang: {to: line}}, "dropped": [line]}}
    for the chapters of a course that have Pohjatiedot lines naming a chapter. The translations are taken by position when the
    translation has as many lines as the Finnish one (otherwise left out and reported)."""
    rows, dropped = from_prior_rows()
    plan = {}
    for l in modules()[code]["lessons"]:
        lid = l["id"]
        old = prior_lines(lid)
        if not old: continue
        mine = rows.get(lid, [])
        plan[lid] = {"rows": mine, "long": [r["to"] for r in mine if len(r["use"]) > MAX_USE],
                     "dropped": [x for i, x in dropped if i == lid], "tr": {}, "tr_missing": []}
        for lang in LANGS:
            f = ROOT / "content" / lang / code / lid / "inquiry.json"
            tl = json.loads(f.read_text()).get("prior", []) if f.is_file() else []
            if len(tl) != len(old):
                if tl: plan[lid]["tr_missing"].append(lang)
                continue
            by_line = dict(zip(old, tl))
            plan[lid]["tr"][lang] = {r["to"]: by_line[next(x for x in old if x == r["use"] or r["use"] in x)] for r in mine if any(x == r["use"] for x in old)}
    return plan


def _write_json(f, d, rep):
    """Write a JSON file in the repository's layout (indent 2, UTF-8, final newline); a file that does not already round-trip through that layout
    is left alone and reported, so a migration never reformats a file."""
    old = f.read_text()
    if json.dumps(json.loads(old), ensure_ascii=False, indent=2) + "\n" != old and json.dumps(json.loads(old), ensure_ascii=False, indent=2) != old:
        rep.append(f"  {f.relative_to(ROOT)}: not in the standard layout, left as it is (edit by hand)"); return
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + ("\n" if old.endswith("\n") else ""))


def migrate(code, write=False, drop=False):
    """Move a course's Pohjatiedot into the field (plan 12, PR 3): rows into curriculum.json `prior` (the old line word for word, the plan's
    `prior-moved`), the translations into the chapters' meta.json `prior`; drop=True also removes `prior` from the three languages'
    inquiry.json. A row longer than MAX_USE is written as it is and reported: the author shortens it (a changed line is a new text). Returns
    the report lines."""
    plan, rep = migrate_plan(code), []
    path = ROOT / "curriculum.json"
    text = path.read_text()
    for lid, p in plan.items():
        rep.append(f"{lid}: {len(p['rows'])} rows, {len(p['dropped'])} lines without a chapter (mathematics or everyday: the author writes `math:` rows or drops them)"
                   + (f"; over {MAX_USE} characters: {', '.join(p['long'])}" if p["long"] else "")
                   + (f"; no translation by position: {', '.join(p['tr_missing'])}" if p["tr_missing"] else ""))
        if not write: continue
        if p["rows"]:
            t = _insert_after_prerequisites(text, lid, p["rows"])
            if t is None: rep.append(f"  {lid}: curriculum.json already has `prior` or no place found; left as it is")
            else: text = t
            for lang, tr in p["tr"].items():
                mf = ROOT / "content" / lang / code / lid / "meta.json"
                if mf.is_file() and tr:
                    meta = json.loads(mf.read_text()); meta["prior"] = tr
                    _write_json(mf, meta, rep)
        if drop:
            for lang in (courses.SOURCE_LANG,) + LANGS:
                f = ROOT / "content" / lang / code / lid / "inquiry.json"
                if f.is_file():
                    d = json.loads(f.read_text())
                    if "prior" in d: d.pop("prior"); _write_json(f, d, rep)
    if write: path.write_text(text)
    return rep


# ------------------------------------------------------------------ command line

def rows_for(argv):
    return from_prior_rows()[0] if "--from-prior" in argv else field_rows()


def reverse(rows, target):
    """[chapter] that need `target` (a chapter id, card:<id> or math:<topic>); a card also counts for its chapter's id."""
    cm, out = cards(), []
    for lid, rs in sorted(rows.items()):
        for r in rs:
            if r["to"] == target or (kind_of(target) == "lesson" and target_lesson(r["to"], cm) == target): out.append(lid); break
    return out


def main(a):
    if not a: sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == "check":
        errs, warns, info, summary = run_check("--from-prior" in rest)
        for m in errs: print("ERROR  ", m)
        for m in warns: print("WARNING", m)
        print(summary); print(f"{len(errs)} errors, {len(warns)} warnings")
        return 1 if errs else 0
    if cmd == "removed" and rest:    # check 13: python scripts/needs.py removed <base ref>
        gone = removed_targets(base_rows(rest[0]), head_ids())
        for t in gone: print(f"ERROR   {t}: a target the map at {rest[0]} named is gone; remove the rows that name it in an earlier pull request")
        print(f"{len(gone)} errors"); return 1 if gone else 0
    if cmd == "json":                # python scripts/needs.py json <lang>: print the published map
        print(json.dumps(needs_json(rest[0] if rest else courses.SOURCE_LANG), ensure_ascii=False, indent=1)); return 0
    if cmd == "propose" and rest:     # python scripts/needs.py propose <COURSE>: write docs/esitiedot/<COURSE>-ehdotus.md
        PROPOSAL_DIR.mkdir(parents=True, exist_ok=True)
        f = PROPOSAL_DIR / f"{rest[0]}-ehdotus.md"; f.write_text(propose_md(rest[0]) + "\n"); print(f"wrote {f.relative_to(ROOT)}"); return 0
    if cmd == "migrate" and rest:     # python scripts/needs.py migrate <COURSE> [--write] [--drop]: report, or move Pohjatiedot into the field
        print("\n".join(migrate(rest[0], "--write" in rest, "--drop" in rest))); return 0
    if cmd == "graph":
        print(json.dumps({k: sorted(v) for k, v in sorted(edges(rows_for(rest)).items())}, ensure_ascii=False, indent=1)); return 0
    if cmd == "cross":
        for x, y, mx, my in cross_edges(rows_for(rest)): print(f"{x} ({mx}) needs {y} ({my})")
        return 0
    if cmd == "reverse" and rest:
        print("\n".join(reverse(rows_for(rest), rest[0]))); return 0
    if cmd == "report":
        rows = rows_for(rest); cnt = {}
        for rs in rows.values():
            for r in rs: cnt[r["to"]] = cnt.get(r["to"], 0) + 1
        print(f"{sum(len(v) for v in rows.values())} rows in {len(rows)} of {len(lesson_slots())} chapters")
        print("most needed:", ", ".join(f"{t} ({n})" for t, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0]))[:10]))
        print("unused registry topics:", ", ".join(unused_topics(rows)) or "none"); return 0
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
