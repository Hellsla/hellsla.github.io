"""FY9-valmentaja, part 1: the task index (work queue 11b PR 2; docs/FY9_ADAPTIVE_PLAN.md sections 3, 4.1-4.2, 7.2 R9).

The adaptive exam coach is a static page that works on what the student has done on this device. It needs one machine-readable
list of every FY9 task, from one place; this script builds it. It shows nothing to a student and writes no page: the only
output is one JSON file per language (`valmentaja/fy9.json` beside the pages) that later pull requests read.

  python scripts/valmentaja.py check              validate kertaus/FY9.json against the units (CI)
  python scripts/valmentaja.py build [--lang L] [--out DIR]
                                                  write the index of the units reviewed in L (default: every language, into site/)
  python scripts/valmentaja.py report             the tasks per unit and competency; the cells with no automatically checked task

What is read, and what is inferred (plan 4.1: nothing new is added to inquiry.json or tasks.json):
  - a short task is a `choice`, `numeric`, `explain` or `interpret` activity of a FY9 unit's inquiry.json; its id is
    `<unit>#<activity id>` (the activity ids `lt-1`, `tarkistus-2` repeat in every unit, so a bare id is never a key)
  - a long task is a task of the unit's sovella/tasks.json; its id is the task's own id (`fy9-voimat-s1`, unique)
  - competency: a short task's default is its type (choice concept, numeric math, interpret graph, explain communication), a
    long task's is its criteria's competencies by points (competencies.json); kertaus/FY9.json `items` holds the exceptions
  - check: `auto` (a numeric or choice the page checks) or `self` (explain, long tasks: the student's own rubric)
  - minutes: choice 2, numeric 4, interpret 4, explain 5; a long task 3 per point (plan 4.1; provisional, teacher P9)
  - part of the exam: a long task of 15 points is Osa II type, of 20 points Osa III type; short tasks are Osa I type
  - review: the chapters (lesson ids) to revisit, from the task's skills, links, `practice` text and the lesson links in its feedback

Work queue 69.1 (plan docs/audits/2026-12-08-fy9-tehtavapankki-suunnitelma.md): every task has a `tier` (1 routine, 2 basic, 3 YO style;
default choice 1, number/interpret/explain 2, long 3, `items.<id>.tier` overrides) and a `src` (`hand`; `tmpl` joins with the routine templates).
The hand-written easy tasks of the bank (scripts/pankki.py, content/<lang>/FY9/pankki/<unit>.json, three reviews of its own) join the index
as `new` rows, with `fig` when they have a figure; `check` gates the picture share (at least 25 % of the new tasks, in all and per unit)
and `report` lists tiers and the share by tier and by unit x competency cell.

kertaus/FY9.json (outside the content folders, so it stales no review) holds only what cannot be inferred: `items`
(unit, competencies, minutes, followups), `misconceptions`, `minikokeet`, `plans` and `koetila` (the practice exam's exam mode, PR 6). `check` fails on a task that does
not exist, a diagnostic task without its unit, and a minikoe whose points or minutes do not add up.
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, lahtotaso, pankki, practice, units
from courses import ROOT

COURSE = "FY9"
SIDE = ROOT / "kertaus" / "FY9.json"
OUT_NAME = "valmentaja/fy9.json"
VERSION = 1
SHORT = ("choice", "numeric", "explain", "interpret")
TYPE_COMP = {"choice": ["concept"], "numeric": ["math"], "interpret": ["graph"], "explain": ["communication"]}
TYPE_MIN = {"choice": 2, "numeric": 4, "interpret": 4, "explain": 5}
TYPE_TIER = {"choice": 1, "numeric": 2, "interpret": 2, "explain": 2, "long": 3}   # plan 69 part b: 1 routine, 2 basic, 3 YO style; kertaus/FY9.json items.<id>.tier overrides it (work queue 69.1)
SRC_HAND = "hand"           # written by hand ("tmpl": a routine template's variant, work queue 46; they join the index in 69.6)
MIN_PER_POINT = 3          # plan 4.1 / P9: the exercise's sizing (6 h for 120 points is 3 min a point), not a claim about the real exam
SHORT_POINTS = 2           # what a short task counts for in a minikoe (plan 6.4: 6 short tasks, 5 answered, 10 points = 30 min)
STAGE_ORDER = ("herata", "ennusta", "tutki", "selita", "sovella", "tarkista")
LESSON_LINK = re.compile(r"\((fy\d+-\d+)\.html\)")
MINI_KINDS = ("osa1", "aihe", "osa2", "aineisto")     # plan 6.4: Osa I, one chapter's short tasks, Osa II type + short, Osa III type
ITEM_KEYS = {"unit", "competencies", "minutes", "followups", "tier"}
SIDE_KEYS = {"version", "items", "misconceptions", "minikokeet", "plans", "koetila"}
MINI_KEYS = {"id", "kind", "minutes", "points", "short", "answer", "long", "choose", "chapter"}
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fy9_units(lang=i18n.SOURCE):
    """[unit id] of the FY9 units this language holds, in course order."""
    return [u for u in units.ids(lang) if units.load(u, lang).get("course") == COURSE]


def side():
    return json.loads(SIDE.read_text(encoding="utf-8")) if SIDE.is_file() else {"version": VERSION}


def _lesson_links(*texts):
    found = set()
    for t in texts:
        if isinstance(t, str): found.update(LESSON_LINK.findall(t))
    return found


def _lesson_key(l):
    c = courses.course_of(l) or "FY99"
    return (int(c[2:]) if c[2:].isdigit() else 99, int(l.split("-")[1]))


def _activity_links(a):
    q = a.get("question") or {}
    texts = [a.get("practice"), q.get("practice")]
    for part in (a, q):
        texts += [c.get("feedback") for c in part.get("choices", [])]
        texts += [m.get("feedback") for m in part.get("mistakes", []) if isinstance(m, dict)]
    return _lesson_links(*texts)


def _short_tasks(uid, lang, items):
    """[task] of the unit's short tasks in page order, with the stage they sit in (the long tasks go in after sovella)."""
    inq = json.loads((units.folder(uid, lang) / "inquiry.json").read_text(encoding="utf-8"))
    out = []
    diag = lahtotaso.plan(uid, inq["activities"])   # the diagnostic's tasks are named "FY1 · 1/3 · Virheen laji" (33.2)
    for a in inq["activities"]:
        if a["type"] not in SHORT: continue
        q = a.get("question") or {}
        kind = a["type"]
        check = "auto" if kind in ("choice", "numeric") or q.get("type") in ("choice", "numeric") else "self"
        key = f"{uid}#{a['id']}"
        it = items.get(key, {})
        n_opt = len(a["choices"]) if kind == "choice" else len(a.get("mistakes", [])) if kind == "numeric" else len(q.get("choices", [])) or len(q.get("mistakes", []))
        t = {"id": key, "unit": it.get("unit", uid), "kind": kind, "stage": a["stage"], "check": check,
             "comp": it.get("competencies", TYPE_COMP[kind]), "min": it.get("minutes", TYPE_MIN[kind]),
             "tier": it.get("tier", TYPE_TIER[kind]), "src": SRC_HAND,
             "href": f"{uid}.html#{a['id']}", "part": "I", "title": lahtotaso.label(diag[a["id"]]) if a["id"] in diag else a.get("title") or a["id"],
             "review": sorted(_activity_links(a), key=_lesson_key)}
        if n_opt: t["options"] = n_opt
        if it.get("followups"): t["followups"] = it["followups"]
        out.append(t)
    return out


def _long_tasks(uid, lang, items):
    fw = practice.framework()
    if not units.has_tasks(uid, lang): return []
    out = []
    for t in practice.load(units.task_key(uid), lang)["tasks"]:
        if t.get("kind") == "own": continue
        pts = practice.total(t)
        comp = {c: 0 for c in fw["competencies"]}
        for p in t["parts"]:
            for c in p["criteria"]:
                k = c.get("tag") or fw["criteria"].get(c.get("key"))
                if k in comp: comp[k] += c["points"]
        it = items.get(t["id"], {})
        review = set(t.get("skills", [])) | set((t.get("links") or {}).values())
        r = {"id": t["id"], "unit": it.get("unit", uid), "kind": "long", "stage": "sovella", "check": "self",
             "comp": {k: v for k, v in comp.items() if v}, "min": it.get("minutes", pts * MIN_PER_POINT),
             "tier": it.get("tier", TYPE_TIER["long"]), "src": SRC_HAND,
             "href": f"{uid}.html#{t['id']}", "part": "II" if pts == 15 else "III" if pts == 20 else None, "points": pts,
             "title": t["title"], "parts": [{"id": p["id"], "kind": p["kind"], "points": p["points"]} for p in t["parts"]],
             "review": sorted(review, key=_lesson_key)}
        if it.get("followups"): r["followups"] = it["followups"]
        out.append(r)
    return out


def _bank_tasks(uid, lang, items, drafts):
    """The unit's bank tasks (scripts/pankki.py; work queue 69.1): the hand-written easy tasks, new ("new": 1) and with a picture ("fig": 1)
    when they have a `figure`. Only a reviewed bank is in the index; `drafts` (check, report) takes every bank file there is, in the language
    when it has one and in Finnish otherwise (the language-neutral fields are the same)."""
    if uid not in pankki.units_with_bank(): return []
    if not drafts and (not pankki.PAGES or pankki.status(uid)["state"] != "reviewed"): return []   # nor before its page is built (pankki.PAGES)
    d = pankki.load(uid, lang) or pankki.load(uid, pankki.SOURCE)
    out = []
    for t in d["tehtavat"]:
        key = f"{uid}#{t['id']}"; it = items.get(key, {})
        r = {"id": key, "unit": it.get("unit", uid), "kind": t["kind"], "stage": "pankki", "check": "auto", "comp": it.get("competencies", t["comp"]),
             "min": it.get("minutes", t["min"]), "tier": it.get("tier", t["tier"]), "src": SRC_HAND, "new": 1, "href": f"{uid}-pankki.html#{t['id']}",
             "part": "I", "title": t["nimi"], "review": sorted(t["review"], key=_lesson_key)}
        n_opt = len(t["choices"]) if t["kind"] == "choice" else len(t.get("mistakes", []))
        if n_opt: r["options"] = n_opt
        if t.get("figure"): r["fig"] = 1
        if it.get("followups"): r["followups"] = it["followups"]
        out.append(r)
    return out


def tasks_of(uid, lang, items, drafts=False):
    """Every task of one unit in page order: its short tasks, the long ones after the Sovella stage, then the checks, then the bank's."""
    short, long_ = _short_tasks(uid, lang, items), _long_tasks(uid, lang, items)
    before = [t for t in short if STAGE_ORDER.index(t["stage"]) <= STAGE_ORDER.index("sovella")]
    return before + long_ + [t for t in short if t not in before] + _bank_tasks(uid, lang, items, drafts)


HOME_SHARE = 0.4    # a unit belongs to a course when that course holds at least this share of its tasks' review chapters (PR 4b)


def home_course(unit_tasks):
    """The course (1-8) a unit revises, or None for a unit that spans the course (the exam unit, the practice exam): the course that holds
    at least HOME_SHARE of the review chapters of the unit's tasks, a tie going to the earlier course. Inferred, never written by hand."""
    n = {}
    for t in unit_tasks:
        for l in t.get("review", []):
            c = courses.course_of(l)
            if c and re.fullmatch(r"FY[1-8]", c): n[int(c[2:])] = n.get(int(c[2:]), 0) + 1
    total = sum(n.values())
    if not total: return None
    best = min(n, key=lambda c: (-n[c], c))
    return best if n[best] / total >= HOME_SHARE else None


def build(lang, unit_pub=None):
    """The index of one language: the FY9 units it holds and has published (unit_pub: {unit id: languages}; default the
    units with three current reviews), their tasks, and the fixed minikokeet and plans whose tasks are all there."""
    s = side(); items = s.get("items", {})
    pub = [u for u in fy9_units(lang) if (lang in unit_pub.get(u, ()) if unit_pub is not None else units.status(u, lang)["state"] == "reviewed")]
    tasks = [t for u in pub for t in tasks_of(u, lang, items)]
    out_units = [{"id": u, "chapter": units.load(u, lang)["chapter"], "title": units.load(u, lang)["title"], "n": units.number(u)} for u in pub]
    for o in out_units:       # PR 4b: the course a unit revises (the student's courses decide which units show)
        c = home_course([t for t in tasks if t["unit"] == o["id"]])
        if c: o["course"] = c
    have = {t["id"] for t in tasks}
    mini = [m for m in s.get("minikokeet", []) if set(m.get("short", [])) | set(m.get("long", [])) <= have]
    return {"version": VERSION, "course": COURSE, "lang": lang, "units": out_units, "tasks": tasks,
            "misconceptions": {k: v for k, v in s.get("misconceptions", {}).items() if all(i.split("/")[0] in have for i in v["items"])},
            "minikokeet": mini, "plans": s.get("plans", {}),
            "koetila": {u: {"minutes": c["minutes"], "points": c["minutes"] // MIN_PER_POINT} for u, c in s.get("koetila", {}).items() if u in pub}}   # the exam mode of a unit (PR 6)


def dumps(index):
    return json.dumps(index, ensure_ascii=False, separators=(",", ":")) + "\n"


def write(lang, out, unit_pub=None):
    """Write the language's index to <out>/valmentaja/fy9.json; returns the file's path relative to out, or None."""
    index = build(lang, unit_pub)
    if not index["units"]: return None
    f = pathlib.Path(out) / OUT_NAME
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(dumps(index), encoding="utf-8")
    return OUT_NAME


def languages():
    return [l for l in units.languages() if fy9_units(l)]


# ---- the pages (work queue 11b PR 4; plan 6.1-6.2): the coach page and the row and tile on the course page ---------------
PAGE = "FY9-valmentaja.html"
UI_KEYS = ("heat_h", "heat_one", "heat_n", "open_pack", "one_h", "one_n", "one_more", "one_go", "skip", "cont", "right_n", "tier_1", "tier_2", "tier_3", "diag", "min", "why_stale", "why_wrong", "why_new", "why_more", "basis", "own", "note", "row_one", "row_n", "go", "resume", "clear", "clear_confirm", "nostore", "goal_h", "goal_lead", "goal_none", "goal_LE", "goal_MC", "goal_BA", "courses_h", "courses_lead", "courses_none", "set_note", "steps_h", "mistakes_h", "mistakes_n", "mini_item", "mini_exam") + ("path_h", "path_len", "path_14", "path_28", "path_exam", "path_per", "path_min", "path_mins", "path_save", "path_del", "path_today", "path_over", "path_note", "path_chapters", "path_done", "path_all", "path_one") + ("tab_train", "tab_know", "tab_plan", "set_h", "one_start", "sum_none", "map_h", "ladder_h", "free", "start", "path_create", "path_change", "path_edit", "path_sum", "path_del_confirm", "day_go", "go", "mini_h") + ("focus_h1", "focus_h2", "focus_h3", "focus_same", "focus_same2", "focus_step", "focus_wrong", "focus_low", "focus_help", "focus_goal_LE", "focus_goal_MC", "focus_goal_BA", "focus_set_goal", "focus_next", "focus_empty")
STATES = ("none", "few", "practise", "growing", "strong", "strongdue")


def _esc(s):
    import html
    return html.escape(str(s), quote=True)


STEP_IDS = ("tulkinta", "annettu", "periaate", "kaava", "muunnokset", "sijoitus", "vastaus", "jarkevyys", "kuvaaja")
STEP_NAMES = {"annettu": "Annettu", "periaate": "Periaate", "kaava": "Kaava", "muunnokset": "Muunnokset", "sijoitus": "Sijoitus",
              "vastaus": "Vastaus", "jarkevyys": "Järkevyys", "kuvaaja": "Kuvaaja"}   # the page's own names of a solution's steps (practice.step_names)


def step_labels(T):
    """{step id: label} of the fixed list of "the hardest step" (PR 5): the names the solution itself shows, and one new one, the reading of the task."""
    names = T("practice.step_names")
    return {i: (T("coach.step_tulkinta") if i == "tulkinta" else names.get(STEP_NAMES[i], STEP_NAMES[i])) for i in STEP_IDS}


def unit_json(T):
    """The texts of the "Mikä vaihe oli vaikein?" row on a unit page (data-t of its script tag)."""
    return _esc(json.dumps({"q": T("coach.hard_q"), "steps": step_labels(T), "day_h": T("coach.day_h"), "day_next": T("coach.one_h"), "day_end": T("coach.day_end"), "day_back": T("coach.go")}, ensure_ascii=False))


def ui_json(T):
    """The texts the script shows, as the JSON in data-t (T: the build's translator)."""
    t = {k: T("coach." + k) for k in UI_KEYS}
    t["steps"] = step_labels(T)
    t.update({"state_" + s: T("coach.state_" + s) for s in STATES})
    t["comp"] = {c: T("competency." + c) for c in practice.framework()["competencies"]}
    t["heat_comp"] = T("coach.heat_comp"); t["heat_unit"] = T("coach.heat_unit")   # the short names of the heat map's columns and rows (69.2)
    t["chapter"] = T("site.chapter_n", n="{n}")
    return _esc(json.dumps(t, ensure_ascii=False))


def index_script(index):
    """The task index inside the page (works offline and from a file; the page makes no request for it)."""
    return '<script type="application/json" id="fy9-index">' + dumps(index).strip().replace("</", "<\\/") + "</script>"


def page_body(T, index, course_page, lang=None, mini=None, topics=None):
    """The coach page (work queue 78.2): the heading, a link to the settings and three views in tabs, Harjoittele (the one next task and the other
    ways to practise), Osaaminen (a short summary, the detailed views closed) and Lukusuunnitelma; one panel shows at a time and all are filled
    once by templates/valmentaja.js, so a change of tab resets nothing. The ids of the former page stay (coach-one, coach-mini, coach-heat,
    coach-areas, coach-steps, coach-mistakes, coach-path, coach-set, coach-data) and the old anchors #coach-path and #coach-mini open their view.
    Without the script it says so (plan 7.3)."""
    tab = lambda k, sel: f'<button type="button" role="tab" id="coach-tab-{k}" aria-controls="{"coach-path" if k == "plan" else "coach-p-" + k}" aria-selected="{"true" if sel else "false"}" data-tab="{k}"{"" if sel else " tabindex=-1"}>{T("coach.tab_" + {"train": "train", "know": "know", "plan": "plan"}[k])}</button>'
    mini_box = (f'<details class="coach-mini-box" id="coach-mini" data-mini="{_esc(json.dumps(mini, ensure_ascii=False))}"><summary>{T("coach.mini_h")}</summary><div class="coach-mini-body"></div></details>' if mini else '')
    return (f'<div class="coach-head"><h1>{T("coach.title")}</h1><a class="coach-setlink" id="coach-setlink" href="#asetukset">{T("coach.set_h")}</a></div>'
            f'<div class="coach" id="fy9-coach" data-t="{ui_json(T)}" data-diag="fy9-koe.html#testi-ohje">'
            f'<noscript><p class="notice" role="note">{T("coach.nojs")}</p></noscript>'
            f'<div class="coach-main" id="coach-main">'
            f'<div class="coach-tabs" role="tablist" aria-label="{T("coach.title")}">{tab("train", True)}{tab("know", False)}{tab("plan", False)}</div>'
            f'<div role="tabpanel" id="coach-p-train" aria-labelledby="coach-tab-train" tabindex="0">'
            f'<section class="coach-one" id="coach-one" aria-labelledby="coach-one-h" hidden><h2 id="coach-one-h" class="visually-hidden">{T("coach.one_h")}</h2><div class="coach-one-body" aria-live="polite"></div></section>'
            f'<p class="coach-todayrow" id="coach-todayrow" hidden></p>'
            f'<ul class="coach-more"><li><a href="#coach-ladder" id="coach-free">{T("coach.free")}</a></li><li><a href="yo-sekoitin.html">{T("mixer.title")}</a></li>'
            + (f'<li>{mini_box}</li>' if mini else '') + '</ul></div>'
            f'<div role="tabpanel" id="coach-p-know" aria-labelledby="coach-tab-know" tabindex="0" hidden><h2 class="visually-hidden">{T("coach.tab_know")}</h2>'
            f'<div class="coach-sum" id="coach-sum" data-topics="{_esc(json.dumps(topics or {}, ensure_ascii=False))}"></div>'
            f'<div class="coach-views">'
            f'<details class="coach-view" id="coach-heat" hidden><summary id="coach-heat-h">{T("coach.map_h")}</summary><div class="coach-heat-body"></div></details>'
            f'<details class="coach-view" id="coach-ladder" hidden><summary>{T("coach.ladder_h")}</summary><div class="coach-ladder-holder"></div></details>'
            f'<details class="coach-view" id="coach-areas" hidden><summary>{T("coach.areas")}</summary><div class="coach-areas-body"></div></details>'
            f'<details class="coach-view" id="coach-steps" hidden><summary>{T("coach.steps_h")}</summary><div class="coach-steps-body"></div></details>'
            f'<details class="coach-view" id="coach-mistakes" hidden><summary>{T("coach.mistakes_h")}</summary><div class="coach-mistakes-body"></div></details></div></div>'
            f'<div role="tabpanel" id="coach-path" aria-labelledby="coach-tab-plan" tabindex="0" hidden><h2 class="visually-hidden">{T("coach.tab_plan")}</h2><div class="coach-path-body"></div></div></div>'
            f'<section class="coach-settings" id="coach-settings" aria-labelledby="coach-settings-h" hidden><h2 id="coach-settings-h">{T("coach.set_h")}</h2>'
            f'<div class="coach-set-body" id="coach-set"></div><div class="coach-data" id="coach-data"></div>'
            f'<p><a href="#harjoittele" id="coach-setback">&larr; {T("coach.go")}</a></p></section></div>'
            + index_script(index) + (mistakes_script(lang, index) if lang else "") + '<script src="valmentaja.js"></script>')


def mistakes_data(lang, index):
    """{task id: [feedback of the option logged as number i]}: the existing, reviewed feedback of every wrong option and common mistake of the
    index's tasks (plan 4.2: no new text). A number task's number i is its i-th common mistake; a choice's is the position the option was shown in
    (inquiry.choice_order). Embedded in the coach page so that it shows the feedback again without a request."""
    import inquiry
    have = {t["id"] for t in index["tasks"]}
    out = {}
    for u in index["units"]:
        uid = u["id"]
        for a in json.loads((units.folder(uid, lang) / "inquiry.json").read_text(encoding="utf-8"))["activities"]:
            key = f"{uid}#{a['id']}"
            if key not in have: continue
            if a["type"] == "choice":
                fb = [c["feedback"] for c in inquiry.choice_order(a["choices"], uid, a["id"])]
            elif a["type"] == "numeric":
                fb = [m.get("feedback", "") if isinstance(m, dict) else "" for m in a.get("mistakes", [])]
            else:
                continue
            if any(fb): out[key] = fb
    return out


def mistakes_script(lang, index):
    return ('<script type="application/json" id="fy9-mistakes">' + json.dumps(mistakes_data(lang, index), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")


BTN_ICONS = {   # the start block's 20 px icons (68.1, mockup C9): decorative, drawn on a 24 grid with the text colour
    "start": '<circle cx="12" cy="12" r="9"/><path d="m8 12.5 3 3 5-6"/>',
    "topic": '<path d="M12 6.5C10 5 7 4.5 4 5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5V5c-3-.5-6 0-8 1.5zM12 6.5v13"/>',
    "yo": '<path d="m4 20 1-4L16 5l3 3L8 19zM14 7l3 3"/>',
    "mini": '<rect x="4" y="4" width="16" height="12" rx="1.5"/><path d="M12 16v4M8 20h8M8 9h8M8 12h5"/>',
    "takomo": '<path d="M4 7h4c4 0 5 10 9 10h3M4 17h4c1.5 0 2.5-2 3.5-4M13 8c1-1 2-1 4-1h3M17 4l3 3-3 3M17 14l3 3-3 3"/>',
    "mixer": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="m8 9 1.5 1.5L12 8M8 15l1.5 1.5L12 14M14 9.5h3M14 15.5h3"/>',
    "coach": '<path d="M4 4v16h16M8 15l3-4 3 2 5-6"/>',
    "rutiini": '<path d="M4 7h10M4 12h10M4 17h10M17 6.5l1.5 1.5 2.5-3M17 11.5l1.5 1.5 2.5-3M17 16.5l1.5 1.5 2.5-3"/>',
    "plan": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>',
}


def btn_icon(name):
    return f'<svg class="fy9-ico" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{BTN_ICONS[name]}</svg>'


def row_html(T, index, rutiini=""):
    """The start block under the course page's heading (33.1; 68.1; 78.2): the one main button (the diagnostic until this browser holds evidence, then the
    coach's next task or an exam in progress; the script fills the line under it) and one quiet row of links: the coach, the task mixer, the minikokeet
    and the concept cards. The study plan and the topic list are not separate routes any more (the plan is a view of the coach, the chapters are below)."""
    import concept_cards
    return (f'<section class="fy9-start" id="fy9-start">'
            f'<a class="fy9-main" id="fy9-main" href="fy9-koe.html#testi-ohje">{btn_icon("start")}{T("coach.start")}</a>'
            f'<p class="fy9-next" id="fy9-coach-row" data-href="{PAGE}" data-t="{ui_json(T)}" hidden></p>'
            f'<nav class="fy9-links" aria-label="{T("coach.title")}">'
            f'<a href="{PAGE}">{btn_icon("coach")}{T("coach.title")}</a>'
            f'<a href="yo-sekoitin.html">{btn_icon("mixer")}{T("mixer.title")}</a>'
            f'<a href="{PAGE}#coach-mini">{btn_icon("mini")}{T("coach.route_mini")}</a>'
            f'<a href="{concept_cards.APP}">{btn_icon("takomo")}{T("cards.app_title")}</a>'
            + (f'<a href="{rutiini}">{btn_icon("rutiini")}{T("rutiini.title")}</a>' if rutiini else "") + '</nav></section>'
            + index_script(index) + '<script src="valmentaja.js"></script>')


# ---- check ----------------------------------------------------------------------------------------------------------

def _all_tasks():
    """{id: task} of every FY9 task in the source language, published or not (a sidecar may name a draft's task)."""
    items = side().get("items", {})
    return {t["id"]: t for u in fy9_units() for t in tasks_of(u, i18n.SOURCE, items, True)}


def check():
    errs = []
    if not SIDE.is_file(): return [f"{SIDE.relative_to(ROOT)} is missing"]
    s = side(); tasks = _all_tasks(); fw = practice.framework(); comps = set(fw["competencies"])
    ids = [t["id"] for u in fy9_units() for t in tasks_of(u, i18n.SOURCE, {}, True)]
    errs += [f"duplicate task id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    if s.get("version") != VERSION: errs.append(f"version must be {VERSION}")
    errs += [f"unknown key '{k}'" for k in sorted(set(s) - SIDE_KEYS)]
    fy9 = set(fy9_units())
    for k, it in s.get("items", {}).items():
        if k not in tasks: errs.append(f"items: '{k}' is not a task of {COURSE}"); continue
        errs += [f"items.{k}: unknown field '{f}'" for f in sorted(set(it) - ITEM_KEYS)]
        if "unit" in it and it["unit"] not in fy9: errs.append(f"items.{k}: unit '{it['unit']}' is not a {COURSE} unit")
        if "competencies" in it:
            c = it["competencies"]
            if not (isinstance(c, list) and c and set(c) <= comps and len(set(c)) == len(c)): errs.append(f"items.{k}: competencies must be a list of {sorted(comps)}")
            if tasks[k]["kind"] == "long": errs.append(f"items.{k}: a long task's competencies come from its criteria")
        if "tier" in it and it["tier"] not in (1, 2, 3): errs.append(f"items.{k}: tier must be 1, 2 or 3")
        if "minutes" in it and not (isinstance(it["minutes"], int) and 1 <= it["minutes"] <= 120): errs.append(f"items.{k}: minutes must be an integer 1-120")
        for f in it.get("followups", []):
            if f not in tasks: errs.append(f"items.{k}: followup '{f}' is not a task of {COURSE}")
            elif f == k: errs.append(f"items.{k}: a task is not its own followup")
    for t in tasks.values():    # the diagnostic tasks review other units' content: they must say which
        if t["id"].startswith("fy9-koe#testi-") and t["unit"] == "fy9-koe": errs.append(f"items: the diagnostic task {t['id']} needs its \"unit\" (the unit whose content it revises)")
        for l in t["review"]:
            if not courses.course_of(l): errs.append(f"{t['id']}: review lesson '{l}' is not a lesson of curriculum.json")
    for name, m in s.get("misconceptions", {}).items():
        if not ID_RE.match(name): errs.append(f"misconceptions: '{name}' is not a slug")
        if len(m.get("items", [])) < 2: errs.append(f"misconceptions.{name}: needs at least two items")
        for ref in m.get("items", []):
            tid, _, n = ref.rpartition("/")
            if tid not in tasks or not n.isdigit() or int(n) >= tasks[tid].get("options", 0): errs.append(f"misconceptions.{name}: '{ref}' is not <task>/<option index>")
    seen = set()
    for m in s.get("minikokeet", []):
        errs += _check_mini(m, tasks, seen)
    for k, p in s.get("plans", {}).items():
        if not (k.isdigit() and isinstance(p.get("days"), int) and p["days"] == int(k) * 7): errs.append(f"plans.{k}: needs \"days\" = {k} weeks in days")
    comps_ = set(fw["competencies"])      # the bank (work queue 69.1): its files, the picture share of the new tasks, a file with no Finnish one
    for u in pankki.units_with_bank(): errs += pankki.problems(u, comps_, fy9)
    errs += [f"pankki: {l}/{p.name} has no Finnish file" for l in pankki.LANGS[1:] for p in sorted(pankki.base(l).glob("*.json")) if p.stem not in pankki.units_with_bank()]
    errs += pankki.share_problems([t for t in tasks.values() if t.get("new")])
    for lang in units.languages():     # a translation has the same tasks as its source (ids are language-neutral keys)
        if lang == i18n.SOURCE: continue
        for u in fy9_units(lang):
            a = {t["id"] for t in tasks_of(u, lang, {}, True)}; b = {t["id"] for t in tasks_of(u, i18n.SOURCE, {}, True)}
            if a != b: errs.append(f"{lang}/{u}: task ids differ from the source: {sorted(a ^ b)[:4]}")
    return errs


def _chapter(uid):
    return units.load(uid, i18n.SOURCE)["chapter"] if (units.folder(uid, i18n.SOURCE) / "unit.json").is_file() else None


def _check_mini(m, tasks, seen):
    mid = m.get("id", "?"); errs = []
    def bad(msg): errs.append(f"minikokeet.{mid}: {msg}")
    errs_before = len(errs)
    bad_keys = sorted(set(m) - MINI_KEYS)
    if bad_keys: bad(f"unknown field {bad_keys}")
    if not ID_RE.match(str(mid)) or mid in seen: bad("id must be a unique slug")
    seen.add(mid)
    if m.get("kind") not in MINI_KINDS: bad(f"kind must be one of {MINI_KINDS}")
    short, long_ = m.get("short", []), m.get("long", [])
    for i in short:
        if i not in tasks or tasks[i]["kind"] == "long": bad(f"short task '{i}' is not a short task of {COURSE}")
    for i in long_:
        if i not in tasks or tasks[i]["kind"] != "long": bad(f"long task '{i}' is not a long task of {COURSE}")
    if len(set(short)) != len(short) or len(set(long_)) != len(long_): bad("a task is listed twice")
    if len(errs) > errs_before: return errs
    answer = m.get("answer", len(short)); choose = m.get("choose") or len(long_)
    if short and not 1 <= answer <= len(short): bad("answer is the number of short tasks answered, at most the number listed")
    if long_ and not 1 <= choose <= len(long_): bad("choose must be 1 to the number of long tasks")
    if len({tasks[i]["points"] for i in long_}) > 1: bad("the long tasks of one minikoe are worth the same points, so a choice between them costs the same")
    points = answer * SHORT_POINTS * bool(short) + (choose * tasks[long_[0]]["points"] if long_ else 0)
    if m.get("points") != points: bad(f"points {m.get('points')} differ from the budget {points} ({answer} short x {SHORT_POINTS} + {choose} long)")
    want = points * MIN_PER_POINT
    if not isinstance(m.get("minutes"), int) or abs(m["minutes"] - want) > max(3, want // 10): bad(f"minutes {m.get('minutes')} differ from {points} points x {MIN_PER_POINT} min = {want}")
    kind = m.get("kind")
    if kind == "osa1" and (long_ or len(short) < 2): bad("Osa I is short tasks only")
    if kind == "aihe":
        if long_ or m.get("chapter") not in range(1, 8): bad("a topic minikoe is short tasks of one chapter (\"chapter\" 1-7)")
        elif {_chapter(tasks[i]["unit"]) for i in short} != {m["chapter"]}: bad("its short tasks are not all of its chapter")
    if kind == "osa2" and not (short and long_ and {tasks[i]["part"] for i in long_} == {"II"}): bad("Osa II type: short tasks and long tasks of 15 points")
    if kind == "aineisto" and (short or {tasks[i]["part"] for i in long_} != {"III"}): bad("Osa III type: long tasks of 20 points only")
    return errs


# ---- report ---------------------------------------------------------------------------------------------------------

def _pct(f, n):
    return f"{f}/{n}" + (f" ({f / n:.0%})" if n else "")


def report():
    """Text: tasks per unit by kind, and the unit x competency cells (a short task counts to the unit it revises) with
    the number of automatically checked tasks; the cells with none are where PR 4's recommender has no quick feedback.
    Then (work queue 69.1) the same by tier (1 routine, 2 basic, 3 YO style) and the picture share of the new tasks (the bank's;
    teacher 2026-12-08, at least 25 %): all, by tier and by unit x competency cell. Only the whole set and each unit's bank are gated (`check`)."""
    fw = practice.framework(); comps = list(fw["competencies"]); tasks = list(_all_tasks().values())
    out = []
    kinds = ("choice", "numeric", "interpret", "explain", "long")
    out.append("tasks per unit: " + " ".join(f"{k}" for k in kinds))
    for u in fy9_units():
        mine = [t for t in tasks if t["href"].startswith(u + ".html") or t.get("new") and t["unit"] == u]
        out.append(f"  {u:20} " + " ".join(f"{sum(t['kind'] == k for t in mine):3}" for k in kinds) + f"   {len(mine)} tasks, {sum(t['min'] for t in mine)} min")
    out.append(f"\nunit x competency: automatic tasks (self-assessed tasks) ; {len(tasks)} tasks in all")
    out.append(f"  {'':20} " + " ".join(f"{c[:6]:>9}" for c in comps))
    empty = []
    for u in fy9_units():
        row = []
        for c in comps:
            mine = [t for t in tasks if t["unit"] == u and c in t["comp"]]
            auto = sum(t["check"] == "auto" for t in mine)
            row.append(f"{auto:3} ({len(mine) - auto:3})")
            if not auto: empty.append((u, c, len(mine)))
        out.append(f"  {u:20} " + " ".join(f"{r:>9}" for r in row))
    out.append(f"\ncells without an automatically checked task: {len(empty)} of {len(fy9_units()) * len(comps)}")
    out += [f"  {u} x {c}: {'no task at all' if not n else f'{n} self-assessed'}" for u, c, n in empty]
    tiers = (1, 2, 3)
    out.append("\ntier 1 / 2 / 3 per unit (automatic + self-assessed in all; tier = routine, basic, YO style)")
    for u in fy9_units():
        mine = [t for t in tasks if t["unit"] == u]
        out.append(f"  {u:20} " + " ".join(f"{sum(t['tier'] == r for t in mine):4}" for r in tiers) + "   automatic: " + " ".join(f"{sum(t['tier'] == r and t['check'] == 'auto' for t in mine):3}" for r in tiers))
    out.append("cells (unit x competency) with no automatically checked task of tier 1: " + str(sum(not any(t["unit"] == u and c in t["comp"] and t["tier"] == 1 and t["check"] == "auto" for t in tasks) for u in fy9_units() for c in comps)) + f" of {len(fy9_units()) * len(comps)}")
    new = [t for t in tasks if t.get("new")]
    f, n = pankki.share(tasks)
    out.append(f"\nnew tasks with a picture (gate: at least {pankki.MIN_SHARE:.0%} of all and of each unit's bank): {_pct(f, n)}")
    for r in (1, 2):
        out.append(f"  tier {r}: {_pct(*pankki.share([t for t in new if t['tier'] == r]))}")
    for u in sorted({t["unit"] for t in new}):
        cells = " ".join(f"{c[:6]} {_pct(*pankki.share([t for t in new if t['unit'] == u and c in t['comp']]))}" for c in comps if any(t["unit"] == u and c in t["comp"] for t in new))
        out.append(f"  {u:20} {_pct(*pankki.share([t for t in new if t['unit'] == u]))}   {cells}")
    return "\n".join(out)


if __name__ == "__main__":
    argv = sys.argv[1:]
    cmd = argv[0] if argv else "check"
    if cmd == "check":
        e = check()
        for x in e: print("ERROR", x)
        print(f"valmentaja: {len(e)} error(s)" if e else f"valmentaja: ok ({len(_all_tasks())} tasks)")
        sys.exit(1 if e else 0)
    elif cmd == "build":
        only = argv[argv.index("--lang") + 1] if "--lang" in argv else None
        base = pathlib.Path(argv[argv.index("--out") + 1]) if "--out" in argv else ROOT / "site"
        for l in ([only] if only else languages()):
            f = write(l, base if l == i18n.SOURCE else base / l)
            print(f"{l}: {f or 'no reviewed FY9 unit'}")
    elif cmd == "report":
        print(report())
    else:
        sys.exit(__doc__)
