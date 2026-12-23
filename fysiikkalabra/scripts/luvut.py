"""Luvut: the page /luvut (and /en/luvut), whose numbers are counted in the build from the sources (work queue 73.1, teacher
2026-12-09, B 334: "tee sivu joka päivittää ruukkilab.fi/luvut tehtävien lkm ja luokittelut"; "Englanniksi myös"; "esimerkki eri
tehtävätyypeistä"). Nothing on it is typed by hand: every number is a count of what the site publishes (a lesson whose three reviews
are current, its exercise set as the page shows it, a reviewed Sovella set, a reviewed FY9 unit) or, in a separate line, of what is
written but not published yet. Every text is in lang/<lang>.json "luvut"; the Finnish and English pages are built, nothing links to
them (General UI line: no link in the menu or on the front page without the teacher's word). No request, no tracking, no student data.

Aineistotehtävä (teacher 2026-12-09): an exercise that gives material to read, fit or judge: a measurement table (kind data or a
`data` field), a graph or figure (kind graph or a `figure` field), an experiment's data (kind experiment), or text material as the
side file AINEISTO says (task id -> ["table","graph","figure","text","experiment"]; metadata only, it stales no review). Each
exercise is counted once in the total; the breakdown by material type overlaps.

Examples (scripts/luvut_esimerkit.json): one named exercise or FY9 task per type, from the published sets only, never an answer.

  python scripts/luvut.py          print the counts
  gather() reads the sources; compute(data) counts; body(stats, T) renders. test_luvut.py gives compute() a fixture.
"""
import datetime, html, json, os, re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, valmentaja, practice, units
from courses import ROOT

PAGE = "luvut.html"
PAGE_LANGS = ("fi", "en", "fi-easy")                # check_i18n and test_home need the language control to resolve on every page
AINEISTO = ROOT / "kertaus" / "aineisto.json"      # the side file of material types (queue 73.2); absent until the teacher's batch
EXAMPLES = pathlib.Path(__file__).with_name("luvut_esimerkit.json")
COURSES = ["FY1", "FY2", "FY3", "FY4", "FY5", "FY6", "FY7", "FY8"]
LEVELS = ("1", "2", "3")
KINDS = ("data", "graph", "experiment", "error", "concept", "reasoning", "model")
FY9_TYPES = ("choice", "numeric", "interpret", "explain", "long")
MATERIALS = ("table", "graph", "experiment", "text")          # a "figure" is a graph or figure
COMP_ORDER = ("concept", "math", "graph", "experiment", "communication", "transfer")


def esc(s): return html.escape(str(s), quote=True)


def n(x):
    """A count with a no-break space between thousands."""
    return f"{x:,}".replace(",", " ")


def today(lang=i18n.SOURCE):
    """The build's date: SOURCE_DATE_EPOCH when set (a reproducible build), else the day of the build."""
    e = os.environ.get("SOURCE_DATE_EPOCH")
    d = datetime.datetime.fromtimestamp(int(e), datetime.timezone.utc).date() if e else datetime.date.today()
    return d.isoformat() if lang != i18n.SOURCE else f"{d.day}.{d.month}.{d.year}"


def side_material():
    """{exercise id: [material types]} of the side file, {} while it is absent."""
    if not AINEISTO.is_file(): return {}
    return {k: v for k, v in json.loads(AINEISTO.read_text()).items() if not k.startswith("_") and isinstance(v, list)}


def materials_of(e, side=None):
    """The material types of one exercise: kind data or a `data` field → table; kind graph or a `figure` field → graph;
    kind experiment → experiment; the side file's list (or a `material` list on the exercise) adds its own."""
    kinds = e.get("kind") or []
    m = set()
    if "data" in kinds or e.get("data"): m.add("table")
    if "graph" in kinds or e.get("figure"): m.add("graph")
    if "experiment" in kinds: m.add("experiment")
    for x in list(e.get("material") or []) + list((side or {}).get(e.get("id"), [])):
        m.add({"figure": "graph", "table": "table", "graph": "graph", "text": "text", "experiment": "experiment"}.get(x, x))
    return m & set(MATERIALS)


# ---- reading the sources --------------------------------------------------------------------------------------------

def gather(states=None, unit_pub=None):
    """The raw facts from the repository, in the form compute() takes. `states` is {lesson id: review status} when the build
    already has it; a lesson is on the site when its state is not draft and lesson.md and exit-ticket.json are there (build.py's
    own rule), and its exercise set is the one reviews.published_exercises gives (the working tree, or the last reviewed commit)."""
    from reviews import status as review_status, published_exercises
    lessons = []
    for folder in courses.lessons(lang=i18n.SOURCE):
        meta = json.loads((folder / "meta.json").read_text())
        if meta["course"] not in COURSES: continue
        rs = (states or {}).get(meta["id"]) or review_status(folder)
        written = (folder / "lesson.md").exists() and (folder / "exit-ticket.json").exists()
        if written and rs["state"] != "draft":
            src = published_exercises(folder)
            text = src.read(courses.lesson_rel(folder, "exercises.json")) if src else None
        else:
            f = courses.lesson_file(folder, "exercises.json")
            text = f.read_text() if f.exists() else None
        lessons.append({"course": meta["course"], "id": meta["id"], "written": written, "published": written and rs["state"] != "draft", "sim": bool(meta.get("sim")),
                        "exercises": json.loads(text) if text else None})
    sovella = []
    for code in practice.courses_with(i18n.SOURCE):
        if code not in COURSES: continue
        tasks = practice.load(code, i18n.SOURCE)["tasks"]
        sovella.append({"course": code, "tasks": len(tasks), "with_source": sum(1 for t in tasks if t.get("source")),
                        "published": practice.status(code, i18n.SOURCE)["state"] == "reviewed"})
    index = valmentaja.build(i18n.SOURCE, unit_pub)
    fy9 = {"units": index["units"], "tasks": index["tasks"], "written_units": len(valmentaja.fy9_units(i18n.SOURCE))}
    return {"lessons": lessons, "sovella": sovella, "fy9": fy9, "material": side_material()}


# ---- counting -------------------------------------------------------------------------------------------------------

def _count_exercises(sets, side):
    """{levels, kinds, with_kind, total, material: {total, table, graph, experiment, text}} of exercise sets ({levelN: [exercise]})."""
    out = {"levels": {l: 0 for l in LEVELS}, "kinds": {k: 0 for k in KINDS}, "with_kind": 0, "total": 0,
           "material": {"total": 0, **{m: 0 for m in MATERIALS}}}
    for ex in sets:
        for lvl, items in (ex or {}).items():
            for e in items:
                out["levels"][lvl[-1]] = out["levels"].get(lvl[-1], 0) + 1
                out["total"] += 1
                ks = e.get("kind") or []
                if ks: out["with_kind"] += 1
                for k in ks: out["kinds"][k] = out["kinds"].get(k, 0) + 1
                ms = materials_of(e, side)
                if ms: out["material"]["total"] += 1
                for m in ms: out["material"][m] += 1
    return out


def _primary_long(comp):
    """The primary competency of a long task: the one with most rubric points, a tie going to the framework's order."""
    return max(comp, key=lambda c: (comp[c], -COMP_ORDER.index(c) if c in COMP_ORDER else -99)) if comp else None


def compute(data):
    """All the numbers of the page from gather()'s facts. Pure: the same facts give the same numbers."""
    side = data.get("material") or {}
    per, wr = {}, {}
    for c in COURSES:
        pub = [l for l in data["lessons"] if l["course"] == c and l["published"]]
        unp = [l for l in data["lessons"] if l["course"] == c and l["written"] and not l["published"]]
        per[c] = {"chapters": len(pub), "ex": _count_exercises((l["exercises"] for l in pub), side),
                  "sovella": sum(s["tasks"] for s in data["sovella"] if s["course"] == c and s["published"]),
                  "sims": sum(1 for l in pub if l.get("sim")),
                  "source": sum(s.get("with_source", 0) for s in data["sovella"] if s["course"] == c and s["published"])}
        wr[c] = {"chapters": len(unp), "ex": _count_exercises((l["exercises"] for l in unp), side)["total"],
                 "sovella": sum(s["tasks"] for s in data["sovella"] if s["course"] == c and not s["published"])}
    tot = {"chapters": sum(p["chapters"] for p in per.values()), "sovella": sum(p["sovella"] for p in per.values()),
           "source": sum(p["source"] for p in per.values()), "sims": sum(p["sims"] for p in per.values()),
           "ex": _count_exercises((l["exercises"] for l in data["lessons"] if l["published"] and l["course"] in COURSES), side)}
    fy = data["fy9"]
    us = {u["id"]: {"n": u.get("n"), "title": u["title"], "types": {t: 0 for t in FY9_TYPES}} for u in fy["units"]}
    comps = {c: {"short": 0, "long": 0} for c in COMP_ORDER}
    for t in fy["tasks"]:
        if t["unit"] in us: us[t["unit"]]["types"][t["kind"]] = us[t["unit"]]["types"].get(t["kind"], 0) + 1
        c = _primary_long(t["comp"]) if isinstance(t["comp"], dict) else (t["comp"][0] if t["comp"] else None)
        if c: comps.setdefault(c, {"short": 0, "long": 0})["long" if t["kind"] == "long" else "short"] += 1
    return {"courses": per, "total": tot, "written": wr,
            "fy9": {"units": us, "comps": comps, "tasks": len(fy["tasks"]), "written_units": fy["written_units"]}}


# ---- the page -------------------------------------------------------------------------------------------------------

def table(caption, head, rows, foot=None):
    """A table with its caption, column headers and row headers (the first cell of a row is its header)."""
    def row(cells):
        return "<tr>" + f'<th scope="row">{esc(cells[0])}</th>' + "".join(f"<td>{esc(c)}</td>" for c in cells[1:]) + "</tr>"
    h = "<tr>" + "".join(f'<th scope="col">{esc(c)}</th>' for c in head) + "</tr>"
    f = f"<tfoot>{row(foot)}</tfoot>" if foot else ""
    return f"<table><caption>{esc(caption)}</caption><thead>{h}</thead><tbody>{''.join(row(r) for r in rows)}</tbody>{f}</table>"


def body(s, T, date, examples_html="", unit_titles=None):
    """The page's <main> content in the language of T; `date` is the build date as that language writes it."""
    L = lambda k, **v: T("luvut." + k, **v)
    c, t, w, fy = s["courses"], s["total"], s["written"], s["fy9"]
    total = L("total")
    out = [f'<h1>{esc(L("title"))}</h1><p class="lead">{esc(L("note"))} {esc(L("built", date=date))}</p>']
    unp = lambda what: f'<p class="luvut-huom"><small>{esc(L("unpub", what=what))}</small></p>'
    # (1) chapters
    out.append(f'<h2>{esc(L("h_chapters"))}</h2>')
    out.append(table(L("cap_chapters"), [L("th_course"), L("th_chapters")], [[k, n(c[k]["chapters"])] for k in COURSES], [total, n(t["chapters"])]))
    out.append(f'<p>{esc(T.count("luvut.fy9_units", len(fy["units"])))}</p>')
    parts = [L("unpub_chapters", n=n(sum(w[k]["chapters"] for k in COURSES)), list=", ".join(f'{k}: {n(w[k]["chapters"])}' for k in COURSES if w[k]["chapters"]))
             if any(w[k]["chapters"] for k in COURSES) else L("unpub_no_chapters")]
    if fy["written_units"] > len(fy["units"]): parts.append(L("unpub_fy9", n=n(fy["written_units"] - len(fy["units"]))))
    out.append(unp("; ".join(parts)))
    # (2) exercises by level
    out.append(f'<h2>{esc(L("h_exercises"))}</h2>')
    out.append(table(L("cap_levels"), [L("th_course"), *[L("th_level", n=l) for l in LEVELS], L("th_total")],
                     [[k, *[n(c[k]["ex"]["levels"][l]) for l in LEVELS], n(c[k]["ex"]["total"])] for k in COURSES],
                     [total, *[n(t["ex"]["levels"][l]) for l in LEVELS], n(t["ex"]["total"])]))
    out.append(unp(L("unpub_exercises", n=n(sum(w[k]["ex"] for k in COURSES)))))
    # (3) kinds
    out.append(f'<h2>{esc(L("h_kinds"))}</h2><p>{esc(L("kinds_overlap"))}</p>')
    out.append(table(L("cap_kinds"), [L("th_kind"), L("th_mark"), L("th_exercises")], [[L("kind_" + k), k, n(t["ex"]["kinds"].get(k, 0))] for k in KINDS],
                     [L("no_kind"), "–", n(t["ex"]["total"] - t["ex"]["with_kind"])]))
    # (3b) data-based exercises, the broad definition
    out.append(f'<h2>{esc(L("h_material"))}</h2><p>{esc(L("material_def"))}</p>')
    has_text = t["ex"]["material"]["text"] > 0
    cols = ["table", "graph", "experiment"] + (["text"] if has_text else [])
    mrow = lambda m: [n(m["total"]), *[n(m[x]) for x in cols]]
    out.append(table(L("cap_material"), [L("th_course"), L("th_material_total"), *[L("th_m_" + x) for x in cols]],
                     [[k, *mrow(c[k]["ex"]["material"])] for k in COURSES], [total, *mrow(t["ex"]["material"])]))
    out.append(f'<p><small>{esc(L("material_overlap"))}' + ("" if has_text else f' {esc(L("material_no_text"))}') + "</small></p>")
    # (4) Sovella
    out.append(f'<h2>{esc(T("practice.title"))}</h2>')
    out.append(table(L("cap_sovella"), [L("th_course"), L("th_tasks"), L("th_source")], [[k, n(c[k]["sovella"]), n(c[k]["source"])] for k in COURSES],
                     [total, n(t["sovella"]), n(t["source"])]))
    ws = sum(w[k]["sovella"] for k in COURSES)
    if ws: out.append(unp(L("unpub_tasks", n=n(ws))))
    # (4b) simulations: published chapters whose meta.json says "sim": true (the rule of the simulation gallery)
    out.append(f'<h2>{esc(L("h_sims"))}</h2>')
    out.append(table(L("cap_sims"), [L("th_course"), L("th_sims")], [[k, n(c[k]["sims"])] for k in COURSES], [total, n(t["sims"])]))
    # (5) FY9
    out.append(f'<h2>FY9</h2><p>{esc(L("fy9_intro", tasks=n(fy["tasks"]), units=n(len(fy["units"]))))}</p>')
    sums = {k: 0 for k in FY9_TYPES}; rows = []
    for uid, u in fy["units"].items():
        for k in sums: sums[k] += u["types"].get(k, 0)
        rows.append([(unit_titles or {}).get(uid, u["title"]), *[n(u["types"].get(k, 0)) for k in FY9_TYPES], n(sum(u["types"].values()))])
    out.append(table(L("cap_fy9_units"), [L("th_unit"), *[L("type_" + k) for k in FY9_TYPES], L("th_total")], rows,
                     [L("th_total"), *[n(sums[k]) for k in FY9_TYPES], n(sum(sums.values()))]))
    crow = [[T("competency." + k), n(v["short"]), n(v["long"]), n(v["short"] + v["long"])] for k, v in fy["comps"].items()]
    out.append(table(L("cap_comp"), [L("th_comp"), L("th_short"), L("th_long"), L("th_total")], crow,
                     [L("th_total"), n(sum(v["short"] for v in fy["comps"].values())), n(sum(v["long"] for v in fy["comps"].values())), n(fy["tasks"])]))
    out.append(f'<p><small>{esc(L("comp_note"))}</small></p>')
    return "".join(out) + examples_html


_stats = {}


def stats(states=None, unit_pub=None):
    """compute(gather()) once per build: the counts are those of the Finnish sources whatever language shows them."""
    if not _stats: _stats.update(compute(gather(states, unit_pub)))
    return _stats


# ---- examples ---------------------------------------------------------------------------------------------------------

def example_list():
    return json.loads(EXAMPLES.read_text())


def exercise_example(lang, eid, states=None):
    """The published exercise `eid` in `lang` as {exercise, level, lesson, title}, or None when its lesson, its exercise set or the
    exercise is not published in that language (an unpublished one is never shown)."""
    from reviews import status as review_status, published_exercises
    lid = eid.split("-L")[0]
    folder = next((f for f in courses.lessons(lang=lang) if f.name == lid), None)
    if folder is None or not (folder / "lesson.md").exists() or review_status(folder)["state"] == "draft": return None
    src = published_exercises(folder)
    text = src.read(courses.lesson_rel(folder, "exercises.json")) if src else None
    for lvl, items in (json.loads(text) if text else {}).items():
        for e in items:
            if e["id"] == eid: return {"exercise": e, "level": lvl[-1], "lesson": lid, "title": json.loads((folder / "meta.json").read_text())["title"]}
    return None


def fy9_example(lang, key, unit_pub=None):
    """The FY9 task `key` (unit#activity id, or a long task's id with its unit) in `lang`: {task, text, figure, unit, title}, or None."""
    idx = valmentaja.build(lang, unit_pub)
    t = next((x for x in idx["tasks"] if x["id"] == key), None)
    if t is None: return None
    uid = t["unit"]; title = next(u["title"] for u in idx["units"] if u["id"] == uid)
    if t["kind"] == "long":
        task = next(x for x in practice.load(units.task_key(uid), lang)["tasks"] if x["id"] == key.split("#")[-1])
        return {"task": t, "text": task["text"], "parts": [p["text"] for p in task["parts"]], "figure": task.get("figure"), "unit": uid, "title": title}
    inq = json.loads((units.folder(uid, lang) / "inquiry.json").read_text())
    a = next(x for x in inq["activities"] if x["id"] == key.split("#")[-1])
    q = a.get("question") or {}
    text = "\n\n".join(x for x in (a.get("text"), a.get("prompt") or q.get("prompt")) if x)
    opts = [c["text"] for c in (a.get("choices") or q.get("choices") or []) if isinstance(c, dict) and c.get("text")]   # the options only, never which is right or its feedback
    return {"task": t, "text": text, "parts": [], "options": opts, "figure": a.get("figure"), "unit": uid, "title": title}


def examples_html(T, lang, render, unit_pub=None):
    """The examples section: one closed box per type, the task text with its tag and a link to its chapter or unit; no answer, no
    solution. `render` has md(text), data_table(data) and figure(id) from build.py."""
    L = lambda k, **v: T("luvut." + k, **v)
    ex = example_list()
    out = [f'<h2>{esc(L("h_examples"))}</h2><p>{esc(L("examples_lead"))}</p><h3>{esc(L("h_ex_chapters"))}</h3>']
    for kind, eid in ex["exercises"].items():
        r = exercise_example(lang, eid)
        if r is None:      # a partial tree (a test's one-course site) has no such chapter: the page leaves the example out; test_luvut.py fails on the real tree
            print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} luvut: example {kind} {eid} is not published in {lang}"); continue
        e = r["exercise"]
        fig = (render["data_table"](e["data"]) if e.get("data") else "") + (render["figure"](e["figure"]) if e.get("figure") else "")
        tag = f'{T("lesson.level", n=r["level"])} · {T("lesson.level_kind_" + r["level"])}'
        out.append(f'<details class="luvut-esim"><summary>{esc(L("ex_" + kind))}</summary><div class="luvut-esim-body">'
                   f'<p class="luvut-tag">{esc(tag)}</p>{render["md"](e["text"])}{fig}'
                   f'<p class="luvut-linkki"><a href="{esc(r["lesson"])}.html#{esc(eid)}">{esc(L("in_chapter", title=r["title"]))}</a></p></div></details>')
    out.append(f'<h3>{esc(L("h_ex_fy9"))}</h3>')
    for typ, key in ex["fy9"].items():
        r = fy9_example(lang, key, unit_pub)
        if r is None:
            print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} luvut: example {typ} {key} is not published in {lang}"); continue
        parts = ("<ol type=\"a\">" + "".join(f"<li>{render['md'](p)}</li>" for p in r["parts"]) + "</ol>") if r["parts"] else ""
        fig = render["figure"](r["figure"]) if r["figure"] else ""
        parts += ("<ul>" + "".join(f"<li>{render['md'](o)}</li>" for o in r.get("options", [])) + "</ul>") if r.get("options") else ""
        out.append(f'<details class="luvut-esim"><summary>{esc(L("type_" + typ))}</summary><div class="luvut-esim-body">'
                   f'{render["md"](r["text"])}{fig}{parts}<p class="luvut-linkki"><a href="{esc(r["task"]["href"])}">{esc(L("in_unit", title=r["title"]))}</a></p></div></details>')
    return "".join(out)


if __name__ == "__main__":
    print(json.dumps(compute(gather()), ensure_ascii=False, indent=1)[:6000])
