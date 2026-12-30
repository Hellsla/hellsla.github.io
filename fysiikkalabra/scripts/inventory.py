"""The inventory of the study material and its permanent ids (external review 2026-12-25, QA-01 and QA-02; work queue 110.9).

  python scripts/inventory.py            checks ids and fields of the FY1–FY8 material; prints the counts
  python scripts/inventory.py --list     every item: kind<TAB>course<TAB>unit<TAB>id<TAB>file (nothing is stored; made on demand)

Listed: lessons, their exercises, inquiry activities (worked examples are the lesson's "## Esimerkki" sections), Sovella
and example-exam tasks, concept cards and simulations. Checked (what no other check covers): an id is unique within its
kind, and every exercise has a text, a numeric one an answer, a unit key and a positive tolerance. Numbers, solutions,
LaTeX, links and figures have their own checks (answers_shown, check_solutions, check_latex, deploy_site, lint_lesson)."""
import collections, json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses

ROOT = courses.ROOT
CODES = [f"FY{i}" for i in range(1, 9)]


def rows():
    """(kind, course, unit, id, file) of every item, from the Finnish material (ids are the same in every language)."""
    base = ROOT / "content" / courses.SOURCE_LANG
    for code in CODES:
        for slot in courses.course(code).get("lessons", []):
            d = base / code / slot["id"]
            if not (d / "lesson.md").is_file(): continue
            rel = lambda f: f.relative_to(ROOT).as_posix()
            yield "lesson", code, slot["id"], slot["id"], rel(d / "lesson.md")
            for n, title in enumerate(re.findall(r"^## (Esimerkki[^\n]*)", (d / "lesson.md").read_text(), re.M), 1):
                yield "example", code, slot["id"], f"{slot['id']}#esimerkki-{n}", rel(d / "lesson.md")
            f = d / "inquiry.json"
            if f.is_file():
                for a in json.loads(f.read_text()).get("activities", []):
                    yield "activity", code, slot["id"], f"{slot['id']}#{a['id']}", rel(f)
            f = d / "exercises" / "exercises.json"
            if f.is_file():
                for level in json.loads(f.read_text()).values():
                    for e in level: yield "exercise", code, slot["id"], e["id"], rel(f)
        for kind, folder in (("practice", "sovella"), ("exam", "koe")):
            f = base / code / folder / "tasks.json"
            if f.is_file():
                data = json.loads(f.read_text())
                for t in data.get("tasks") or [t for s in data.get("sections", []) for t in s.get("tasks", [])]:
                    yield kind, code, folder, t["id"], f.relative_to(ROOT).as_posix()
        f = ROOT / "kortit" / f"{code.lower()}.json"
        if f.is_file():
            for c in json.loads(f.read_text())["kortit"]: yield "card", code, c.get("luku", ""), c["id"], f.relative_to(ROOT).as_posix()
        for s in sorted((ROOT / "assets" / "sims" / code.lower()).glob("*/")):
            yield "simulation", code, "", f"{code.lower()}/{s.name}", s.relative_to(ROOT).as_posix()


def field_problems():
    out = []
    for f in sorted((ROOT / "content").glob("*/FY[1-8]/*/exercises/exercises.json")):
        for level in json.loads(f.read_text()).values():
            for e in level:
                where = f"{f.relative_to(ROOT)} {e.get('id', '(no id)')}"
                if not e.get("id") or not str(e.get("text", "")).strip(): out.append(f"{where}: an id and a text are required")
                a = e.get("answer")
                if a is None or a == "": out.append(f"{where}: no answer")
                elif isinstance(a, (int, float)) and not isinstance(a, bool):
                    if "unit" not in e: out.append(f"{where}: no unit key (\"\" for a pure number)")
                    tol = e.get("tolerance")
                    if tol is None or tol < 0: out.append(f"{where}: no tolerance")
    return out


if __name__ == "__main__":
    items = list(rows())
    if "--list" in sys.argv:
        print("\n".join("\t".join(r) for r in items)); sys.exit(0)
    dup = [f"duplicate {k} id {i}" for (k, i), n in collections.Counter((r[0], r[3]) for r in items).items() if n > 1]
    problems = dup + field_problems()
    for p in problems: print(p)
    print(", ".join(f"{k}: {n}" for k, n in collections.Counter(r[0] for r in items).items()))
    print(f"{len(problems)} problems" if problems else "ids are unique and no required field is empty")
    sys.exit(1 if problems else 0)
