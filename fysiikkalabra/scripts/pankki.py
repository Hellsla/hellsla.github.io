#!/usr/bin/env python3
"""The FY9 task bank: the hand-written easy tasks (tier 1-2) added to the units (work queue 69.1; plan
docs/audits/2026-12-08-fy9-tehtavapankki-suunnitelma.md, parts b, c and h).

A unit's bank is one file per language, `content/<lang>/FY9/pankki/<unit id>.json`, beside the unit and not inside it: the unit's own
files (and so its three PASS reviews) never change when tasks are added. The bank is its own item for the review gate (scripts/reviews.py,
kind "pankki"): its reports are in `content/fi/FY9/pankki/<unit id>/review/` (science.md, pedagogy.md, visual.md) and its fingerprint is
the three language files and the bank version (`content_hash`); changing one of them stales all three reviews. Same practice as the
routine templates (scripts/rutiini_sivu.py, 46.3). Only a reviewed bank reaches the task index (scripts/valmentaja.py).

    { "v": 1, "tehtavat": [ { "id": "p-1", "tier": 1, "kind": "choice" | "numeric", "comp": ["math"], "min": 2,
                              "review": ["fy3-4"],                      # the chapters to revisit (lesson ids)
                              "nimi": "...", "kysymys": "...",
                              "choices": [{"text": "...", "correct": true, "feedback": "..."}, ...]       # choice: one correct
                              "answer": 12.5, "unit": "m/s", "tolerance": 0.02, "mistakes": [...],        # numeric
                              "ratkaisu": ["step", ...],
                              "figure": "fy3-4/some-figure" } ] }       # optional; counts toward the picture share (part h)

The language-neutral fields (EXACT) are the same in every language file. Picture share (teacher 2026-12-08, "25 % kuva"): of the new
tasks at least a quarter carry a `figure` (a figcat id, never a pasted SVG), in all and in every unit's bank.

  python scripts/pankki.py check       the bank files against the rules above (CI)
  python scripts/pankki.py hash|status [<unit id>]    the fingerprint and the gate of a unit's bank
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses
from courses import ROOT

VERSION = 1
COURSE = "FY9"
LANGS = ("fi", "en", "fi-easy")
SOURCE = "fi"
KINDS = ("choice", "numeric")
TIERS = (1, 2)                       # the hand-written bank holds the easy tiers; tier 3 (YO-style) are the existing long tasks
MAX_MIN = {1: 2, 2: 6}               # plan part c: a tier 1 task takes under two minutes
MIN_SHARE = 0.25                     # picture share of the new tasks
EXACT = ("id", "tier", "kind", "comp", "min", "review", "figure", "answer", "unit", "tolerance")
TASK_KEYS = set(EXACT) | {"nimi", "kysymys", "choices", "mistakes", "ratkaisu"}
ID_RE = re.compile(r"p-[1-9]\d*")
FIG_RE = re.compile(r"[a-z0-9]+-[a-z0-9]+/[a-z0-9-]+")


# The pages <unit>-pankki.html are built (build.py build_pankki, work queue 69.7) for every reviewed bank, and only for those: the coach's index takes
# a reviewed bank only while this is True, so that no recommendation, heat map pack or library row links to a missing page. False takes the
# banks out of the index and the pages out of the site together.
PAGES = True


def base(lang, root=None):
    return pathlib.Path(root or ROOT) / "content" / lang / COURSE / "pankki"


def texts_file(unit, lang, root=None):
    return base(lang, root) / f"{unit}.json"


def review_dir(unit, root=None):
    return base(SOURCE, root) / unit


def load(unit, lang, root=None):
    f = texts_file(unit, lang, root)
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None


def units_with_bank(root=None):
    """[unit id] whose Finnish bank file exists, sorted."""
    b = base(SOURCE, root)
    return sorted(p.stem for p in b.glob("*.json")) if b.is_dir() else []


# ---- fingerprint and gate (the same practice as the routine templates, rutiini_sivu.py) --------------------------------------------

def content_hash(unit, root=None):
    """The fingerprint: the three language files of the bank and the bank version. A missing language file is part of it as absent
    (the reviews cannot pass on it: see status)."""
    import hashlib
    from reviews import normalized
    h = hashlib.sha256(f"pankki {VERSION}".encode() + b"\0")
    for lang in LANGS:
        p = texts_file(unit, lang, root)
        data = p.read_text(encoding="utf-8") if p.is_file() else None
        h.update(f"{lang}/{unit}.json".encode() + b"\0" + (b"-" if data is None else normalized(data, p.name).encode()) + b"\0")
    return h.hexdigest()[:16]


def status(unit, root=None):
    """{'state': reviewed|draft, 'hash', 'reports': {science|pedagogy|visual: PASS|FAIL|stale|missing}, 'baseline'}: reviews.item_status
    (all three reviewers passed this very fingerprint). A bank that lacks a language file is never reviewed."""
    from reviews import item_status
    s = item_status("pankki", unit, SOURCE, review_dir(unit, root), content_hash(unit, root))
    if any(not texts_file(unit, l, root).is_file() for l in LANGS): s = dict(s, state="draft")
    return s


def report_problems(root=None):
    """reviews.py verify: every report of every bank is well formed (reviews.report raises on a malformed one)."""
    from reviews import report
    out = []
    for u in units_with_bank(root):
        for name in ("science", "pedagogy", "visual"):
            try: report(review_dir(u, root), name)
            except ValueError as e: out.append(str(e))
    return out


# ---- the tasks ---------------------------------------------------------------------------------------------------------------------

def _lesson(l):
    """True for a lesson id of curriculum.json (courses.course_of exits on an unknown one)."""
    return any(x.get("id") == l for m in courses.curriculum().values() if isinstance(m, dict) for x in m.get("lessons", []))


def task_problems(t, comps, where):
    out = []
    bad = lambda m: out.append(f"{where}: {m}")
    if not isinstance(t, dict): return [f"{where}: a task is an object"]
    if set(t) - TASK_KEYS: bad(f"unknown field {sorted(set(t) - TASK_KEYS)}")
    if not ID_RE.fullmatch(str(t.get("id", ""))): bad("id is p-<number>")
    if t.get("tier") not in TIERS: bad(f"tier is one of {TIERS}")
    elif not (isinstance(t.get("min"), int) and 1 <= t["min"] <= MAX_MIN[t["tier"]]): bad(f"min is an integer 1-{MAX_MIN[t['tier']]} for tier {t['tier']}")
    if t.get("kind") not in KINDS: bad(f"kind is one of {KINDS}")
    c = t.get("comp")
    if not (isinstance(c, list) and c and len(set(c)) == len(c) and set(c) <= comps): bad(f"comp is a list of {sorted(comps)}")
    rv = t.get("review")
    if not (isinstance(rv, list) and rv and all(isinstance(l, str) and _lesson(l) for l in rv)): bad("review is a list of lesson ids of curriculum.json")
    for k in ("nimi", "kysymys"):
        if not str(t.get(k, "")).strip(): bad(f"{k} is required")
    r = t.get("ratkaisu")
    if not (isinstance(r, list) and len(r) >= 2 and all(isinstance(x, str) and x.strip() for x in r)): bad("ratkaisu is a list of at least two steps")
    if "figure" in t and not (isinstance(t["figure"], str) and FIG_RE.fullmatch(t["figure"])): bad("figure is a figcat id <lesson>/<figure>")
    if t.get("kind") == "choice":
        ch = t.get("choices")
        if not (isinstance(ch, list) and 3 <= len(ch) <= 5 and all(isinstance(x, dict) and str(x.get("text", "")).strip() and str(x.get("feedback", "")).strip() for x in ch)): bad("choices are 3-5 options with text and feedback")
        elif sum(x.get("correct") is True for x in ch) != 1: bad("exactly one choice is correct")
        for k in ("answer", "unit", "tolerance", "mistakes"):
            if k in t: bad(f"{k} belongs to a numeric task")
    elif t.get("kind") == "numeric":
        if not (isinstance(t.get("answer"), (int, float)) and not isinstance(t.get("answer"), bool)): bad("answer is a number")
        if not str(t.get("unit", "")).strip(): bad("unit is required")
        if not (isinstance(t.get("tolerance"), (int, float)) and t["tolerance"] > 0): bad("tolerance is a number above 0")
        if "choices" in t: bad("choices belong to a choice task")
    return out


def problems(unit, comps, fy9_units, root=None):
    """Error lines of one unit's bank: the Finnish file, then every translation against it."""
    out = []; where = f"pankki/{unit}"
    if unit not in fy9_units: return [f"{where}: '{unit}' is not a {COURSE} unit"]
    fi = load(unit, SOURCE, root)
    if fi is None: return [f"{where}: no Finnish file"]
    def tasks_of(d, lang):
        if not (isinstance(d, dict) and d.get("v") == VERSION and isinstance(d.get("tehtavat"), list) and d["tehtavat"]): out.append(f"{lang}/{where}: v {VERSION} and a non-empty tehtavat list are required"); return []
        return d["tehtavat"]
    src = tasks_of(fi, SOURCE)
    ids = [t.get("id") for t in src if isinstance(t, dict)]
    out += [f"{where}: duplicate id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    for t in src: out += task_problems(t, comps, f"{where}/{t.get('id', '?') if isinstance(t, dict) else '?'}")
    for lang in LANGS[1:]:
        d = load(unit, lang, root)
        if d is None: continue
        tr = tasks_of(d, lang)
        if [t.get("id") for t in tr] != ids: out.append(f"{lang}/{where}: the tasks (ids, in order) differ from the Finnish file"); continue
        for a, b in zip(src, tr):
            out += [f"{lang}/{where}/{a['id']}: {m}" for m in task_problems(b, comps, "task")]
            for k in EXACT:
                if a.get(k) != b.get(k): out.append(f"{lang}/{where}/{a['id']}: {k} differs from the Finnish file")
            if a.get("kind") == "choice" and [c.get("correct") is True for c in a.get("choices", [])] != [c.get("correct") is True for c in b.get("choices", [])]:
                out.append(f"{lang}/{where}/{a['id']}: the correct option differs from the Finnish file")
            if len(a.get("mistakes", [])) != len(b.get("mistakes", [])) or len(a.get("ratkaisu", [])) != len(b.get("ratkaisu", [])):
                out.append(f"{lang}/{where}/{a['id']}: the number of mistakes or solution steps differs from the Finnish file")
    return out


# ---- the picture share (part h) -----------------------------------------------------------------------------------------------------

def share(tasks):
    """(with a picture, all) of the new tasks (index rows with "new"; a picture is the row's "fig")."""
    new = [t for t in tasks if t.get("new")]
    return sum(bool(t.get("fig")) for t in new), len(new)


def share_problems(tasks):
    """The gate of the picture share: the whole new set and every unit's bank hold at least MIN_SHARE (tier and unit x competency cuts
    are reported by valmentaja.py report, not gated; plan part h)."""
    out = []
    f, n = share(tasks)
    if n and f / n < MIN_SHARE: out.append(f"pictures: {f} of {n} new tasks have a picture ({f / n:.0%}); at least {MIN_SHARE:.0%} are required")
    for u in sorted({t["unit"] for t in tasks if t.get("new")}):
        f, n = share([t for t in tasks if t["unit"] == u])
        if f / n < MIN_SHARE: out.append(f"pictures: {u}: {f} of {n} new tasks have a picture ({f / n:.0%}); at least {MIN_SHARE:.0%} are required")
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] in (["hash"], ["status"]):
        for u in a[1:] or units_with_bank():
            print(content_hash(u) if a[0] == "hash" else f"{u}: {status(u)['state']} ({', '.join(f'{n}={v}' for n, v in status(u)['reports'].items())})")
        sys.exit(0)
    if a != ["check"]: sys.exit(__doc__)
    import valmentaja, aineisto
    errs = valmentaja.check() + report_problems() + aineisto.check()
    print("\n".join(errs) if errs else "pankki: ok")
    sys.exit(1 if errs else 0)
