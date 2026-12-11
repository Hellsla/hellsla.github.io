"""YO-sekoitin: one page that mixes every published exam-style task of the site (teacher 2026-11-04, FY9 plan,
docs/FY9_PLAN.md). The page lists the Sovella itsenäisesti tasks of the modules and the task sets of the review units of
a local course that has `"mixer": true` in local-courses.json (FY9). Each task is a card: its title, where it is, its
points, and the chapters whose skills it uses (`skills`, shown by chapter name). A search field and three selects
(module, competency, kind of part) narrow the list in place, and "Arvo kolme tehtävää" picks a random set among the
matching tasks (templates/invfilter.js, the same component as the investigation bank). Nothing is written by hand:
the list comes from the published task sets, so a task appears here once its own page is published.

  build.py calls page_body(T, items(...)) for every language whose local courses include one with "mixer".

Library (work queue 69.4): the list is empty until the student searches or chooses a filter, shows 10 tasks at a time
(a button shows 10 more) and the FY9 short tasks (the coach's task index: tiers 1-3, hand-written bank tasks) come in
light parts (only tasks whose page is built), one JSON file per unit (`valmentaja/kirjasto/<unit>.json`, write_shards), which templates/invfilter.js
fetches only when the first search or filter is made, never with the page. Nothing is stored: the search word, the
filters and the count of shown tasks live in the page only; no request carries any of them.
"""
import sys, re, json, pathlib, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, practice, units

PAGE = "yo-sekoitin.html"
KINDS = ("calc", "graph", "word")
SHARD_DIR = "valmentaja/kirjasto"     # one light part per unit: the short tasks the library fetches on the first search
PAGE_SIZE = 10                        # tasks shown at a time; a button shows this many more
TIERS = (1, 2, 3)                     # 1 routine, 2 basic, 3 exam style (work queue 69.1; the coach's `tier`)
esc = lambda s: _h.escape(str(s), quote=True)


def _entry(task, href, where, own_module, fw, tier=3):
    tags = sorted({c.get("tag") or fw["criteria"].get(c.get("key"), "") for p in task["parts"] for c in p["criteria"]} - {""})
    mods = sorted(({own_module} | {courses.course_of(l) for l in task.get("skills", [])}) - {None}, key=lambda m: int(m[2:]) if m[2:].isdigit() else 99)
    return {"id": task["id"], "title": task["title"], "href": href, "where": where, "points": practice.total(task),
            "modules": mods, "tags": tags, "kinds": sorted({p["kind"] for p in task["parts"]} & set(KINDS)),
            "skills": task.get("skills", []), "text": task.get("text", ""), "tier": tier}


def items(lang, T, course_codes, unit_pub, tiers=None):
    """[entry] of every published task: the modules' Sovella sets (course_codes: the courses whose set this build
    published) and the review units' task sets (unit_pub: {unit id: languages that published it}). A unit's tasks are
    listed in this language only where the unit is published in it, as a module's Sovella set is (teacher 2026-11-04):
    never another language's tasks. tiers: {task id: tier} of the coach's index (a long task is exam style, 3, unless
    the index says otherwise)."""
    tiers = tiers or {}
    fw = practice.framework(); out = []
    for code in course_codes:
        for n, t in enumerate(practice.load(code, lang)["tasks"], 1):   # n: the task's number on its page (practice.number)
            if t.get("kind") == "own": continue
            out.append(_entry(t, f"{practice.page_name(code)}#{t['id']}", f"{code} · {T('practice.title')} · {T('practice.task_n', n=practice.number(n))}", code, fw))
    for uid, ls in unit_pub.items():
        if lang not in ls or not units.has_tasks(uid, lang): continue
        d = units.load(uid, lang)
        for n, t in enumerate(practice.load(units.task_key(uid), lang)["tasks"], 1):
            if t.get("kind") == "own": continue
            out.append(_entry(t, f"{uid}.html#{t['id']}", f"{d['course']} · {d['title']} · {T('practice.task_n', n=practice.number(n, units.number(uid)))}", None, fw, tiers.get(t["id"], 3)))
    return out


def _mod_key(m):
    return int(m[2:]) if m[2:].isdigit() else 99


def _plain(s):
    """A chapter name as plain words for a row of a part: a formula in it ("…: $Q = cm\\Delta T$") is left out, since the part's rows are set as text, not typeset."""
    return re.sub(r"\s*:?\s*\$[^$]*\$", "", s).strip()


def shards(index, T, exists=None):
    """{unit id: [row]} of the coach index's short tasks (every task but the long ones, which the page lists itself from their
    Sovella sets), easiest tier first, in the unit's page order. A row: id, t title, w where, h href, r tier, c competencies, m minutes,
    k kind, s review chapters' names, o their modules, f 1 when the task has a picture. Compact keys: 1 000 tasks stay light."""
    names = {u["id"]: u["title"] for u in index["units"]}
    out = {u["id"]: [] for u in index["units"]}
    for t in index["tasks"]:
        if t["kind"] == "long" or t["unit"] not in out: continue
        mods = sorted({courses.course_of(l) for l in t.get("review", [])} - {None}, key=_mod_key)
        r = {"id": t["id"], "t": t["title"], "w": names.get(t["id"].split("#")[0], names[t["unit"]]), "h": t["href"], "r": t["tier"], "c": sorted(t["comp"]), "m": t["min"],
             "k": t["kind"], "s": [_plain(practice.chapter(l)) for l in t.get("review", [])], "o": mods}
        if t.get("fig"): r["f"] = 1
        out[t["unit"]].append(r)
    if exists:                      # a task whose page is not built (yet) is not listed: a library link never ends in a missing page
        out = {u: [r for r in rows if exists(r["h"].split("#")[0])] for u, rows in out.items()}
    for rows in out.values(): rows.sort(key=lambda r: r["r"])        # stable: the page order stays inside a tier
    return {u: rows for u, rows in out.items() if rows}


def write_shards(index, T, out):
    """Write one file per unit to <out>/valmentaja/kirjasto/<unit>.json; returns [{u, url, o}] of the files (urls relative to the page) and
    the modules their tasks revise (o), for the page's module filter."""
    parts = []
    d = pathlib.Path(out) / SHARD_DIR
    for uid, rows in shards(index, T, lambda page: (pathlib.Path(out) / page).is_file()).items():
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{uid}.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        parts.append({"u": uid, "url": f"{SHARD_DIR}/{uid}.json", "o": sorted({m for r in rows for m in r["o"]}, key=_mod_key)})
    return parts


def page_body(T, entries, parts=()):
    """The page: heading, lead, the filter form and the list of task cards (each a link to the task on its page)."""
    mods = sorted({m for e in entries for m in e["modules"]} | {m for p in parts for m in p.get("o", [])}, key=_mod_key)
    def opt(name, label, values):
        return (f'<div class="bank-field"><label for="bank-{name}">{label}</label><select id="bank-{name}" name="{name}">'
                f'<option value="">{T("investigation.filter_all")}</option>'
                + "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in values) + "</select></div>")
    lazy = bool(parts)       # the library: the list waits for a search, shows PAGE_SIZE at a time and fetches the units' parts on the first one
    tiers = [(str(i), T("coach.tier_" + str(i))) for i in TIERS]
    lz = ""
    if lazy:
        t = {"tier": {str(i): T("coach.tier_" + str(i)) for i in TIERS}, "comp": {c: T("competency." + c) for c in practice.framework()["competencies"]},
             "min": T("coach.min", n="{n}"), "fail": T("mixer.fail")}
        shard_list = json.dumps([{"url": p["url"], "o": p["o"]} for p in parts], separators=(",", ":"))
        lz = f' data-page="{PAGE_SIZE}" data-shards="{esc(shard_list)}" data-t="{esc(json.dumps(t, ensure_ascii=False))}"'
    form = (f'<form class="bank-filter" id="bank-filter" hidden role="search" aria-label="{T("mixer.filter_label")}"{lz}>'
            f'<div class="bank-field bank-search"><label for="bank-q">{T("mixer.search")}</label>'
            f'<input id="bank-q" name="q" type="search" autocomplete="off"></div>'
            + opt("module", T("mixer.module"), [(m, m) for m in mods])
            + opt("tag", T("mixer.competency"), [(c, T("competency." + c)) for c in practice.framework()["competencies"]])
            + opt("kind", T("mixer.kind"), [(k, T("mixer.kind_" + k)) for k in KINDS])
            + (opt("tier", T("mixer.tier"), tiers) if lazy else "")
            + f'<button type="button" class="bank-reset bank-random" data-random="3">{T("mixer.random")}</button>'
            f'<button type="reset" class="bank-reset">{T("investigation.filter_reset")}</button>'
            f'<p class="bank-count" id="bank-count" aria-live="polite" data-template="{esc(T("mixer.count"))}"></p></form>')
    rows = ""
    for e in entries:
        words = " ".join([e["title"], e["where"], e["text"]] + [practice.chapter(l) for l in e["skills"]]).lower()
        skills = (f'<span class="bank-mods">{T("practice.skills")} ' + ", ".join(esc(practice.chapter(l)) for l in e["skills"]) + "</span>") if e["skills"] else ""
        meta = (f'<span class="bank-topic">{esc(e["where"])}</span><span class="bank-level">{T.count("practice.task_points", e["points"])}</span>'
                f'<span class="bank-modes">{", ".join(T("competency." + t) for t in e["tags"])}</span>{skills}')
        tier_attr = ' data-tier="%d"' % e["tier"] if lazy else ""
        rows += (f'<li class="live bank-item" data-module="{" ".join(e["modules"])}" data-tag="{" ".join(e["tags"])}" data-kind="{" ".join(e["kinds"])}"{tier_attr} '
                 f'data-words="{esc(words)}"><a href="{e["href"]}">{esc(e["title"])}</a><span class="bank-meta">{meta}</span></li>')
    return (f'<h1>{T("mixer.title")}</h1><p class="lead">{T("mixer.lead")}</p><p class="section-lead">{T("mixer.howto")}</p>'
            + form + (f'<p class="bank-prompt" id="bank-prompt">{T("mixer.prompt")}</p>' if lazy else "") + f'<p class="bank-none" id="bank-none" hidden>{T("mixer.none")}</p>'
            f'<ol class="lessons local-inv bank-list" id="bank-list">{rows}</ol>'
            + (f'<p class="bank-more-row"><button type="button" class="bank-reset bank-more" id="bank-more" hidden>{T("mixer.more")}</button></p>' if lazy else ""))
