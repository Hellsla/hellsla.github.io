#!/usr/bin/env python3
"""The material type of tasks (work queue 73.2, B 335; teacher: "Kyllä mutta ei itse materiaaliin").

Which material a task gives its student (`table`, `graph`, `figure`, `text`, `experiment`) is metadata only. It lives in the side file
`kertaus/aineisto.json` and nowhere else: never in `exercises.json` or a bank file, never shown to the student, and it stales no review
(the summaries of the reviews do not age when a mark changes). `scripts/luvut.py` (the page /luvut, 73.1) reads the file when it exists.

    { "_vanhat": ["fy9-aallot#p-1", ...],          # the tasks written before the rule: marked only when separately agreed
      "<task key>": ["table", "graph", ...], ... } # [] = the task gives no material

A task key is an exercise's id (`fy3-6-L1-01`) or a FY9 bank task's `<unit>#<id>` (the coach's own key, `fy9-aallot#p-1`).
The requirement (work queue 69.5-69.6): every task in a FY9 bank that is not listed in `_vanhat` has a mark. Marking an old task needs the
teacher's agreement; the check never asks for it.

  python scripts/aineisto.py check     the rules above (also run by `python scripts/pankki.py check`, so by CI)
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, pankki
from courses import ROOT

FILE = ROOT / "kertaus" / "aineisto.json"
TYPES = ("table", "graph", "figure", "text", "experiment")
OLD = "_vanhat"


def bank_keys(root=None):
    """{task key: task} of every FY9 bank (Finnish files)."""
    out = {}
    for u in pankki.units_with_bank(root):
        d = pankki.load(u, pankki.SOURCE, root)
        for t in (d or {}).get("tehtavat", []):
            if isinstance(t, dict) and "id" in t: out[f"{u}#{t['id']}"] = t
    return out


def exercise_sets():
    """[(where, exercise)] of every lesson's exercises.json (Finnish)."""
    out = []
    for folder in courses.lessons(lang=i18n.SOURCE):
        f = courses.lesson_file(folder, "exercises.json")
        if not f.exists(): continue
        for lvl, items in json.loads(f.read_text()).items():
            if isinstance(items, list): out += [(f"{folder.name}/{lvl}", e) for e in items if isinstance(e, dict)]
    return out


def problems(side, bank, exercises):
    """Error lines. `side` is the parsed file (or None when absent), `bank` {key: task}, `exercises` [(where, exercise)]."""
    out = []
    ex_ids = {e.get("id") for _, e in exercises}
    for where, e in exercises:                                   # the mark is never in the material itself
        if "material" in e: out.append(f"{where}/{e.get('id')}: `material` belongs in kertaus/aineisto.json, not in exercises.json")
    for k, t in bank.items():
        if "material" in t: out.append(f"{k}: `material` belongs in kertaus/aineisto.json, not in the bank file")
    if side is None:
        return out + ([f"kertaus/aineisto.json is missing: the tasks of the FY9 banks need their marks"] if bank else [])
    if not isinstance(side, dict): return out + ["kertaus/aineisto.json is an object"]
    old = side.get(OLD, [])
    if not (isinstance(old, list) and all(isinstance(x, str) for x in old)): out.append(f"{OLD} is a list of task keys"); old = []
    for k in old:
        if k not in bank: out.append(f"{OLD}: '{k}' is no task of a FY9 bank")
    for k, v in side.items():
        if k.startswith("_"): continue
        if not (isinstance(v, list) and len(set(v)) == len(v) and set(v) <= set(TYPES)): out.append(f"{k}: a list of different types from {TYPES}"); continue
        if k not in bank and k not in ex_ids: out.append(f"{k}: no such exercise or bank task (stale mark)")
        t = bank.get(k)
        if t and t.get("figure") and not {"figure", "graph"} & set(v): out.append(f"{k}: the task has a `figure`, so its marks hold 'figure' or 'graph'")
    for k in bank:
        if k not in side and k not in old: out.append(f"{k}: a new task needs its mark in kertaus/aineisto.json (a list; [] when it gives no material)")
    return out


def check(root=None):
    side = json.loads(FILE.read_text(encoding="utf-8")) if FILE.is_file() else None
    return problems(side, bank_keys(root), exercise_sets())


if __name__ == "__main__":
    if sys.argv[1:] != ["check"]: sys.exit(__doc__)
    errs = check()
    print("\n".join(errs) if errs else "aineisto: ok")
    sys.exit(1 if errs else 0)
