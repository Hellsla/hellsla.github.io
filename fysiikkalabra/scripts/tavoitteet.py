"""The goal map (work queue 115): tavoitteet/<course>.json ties each chapter's self-assessment statements (tavoite-n) to
its theory heading, experiments, worked example and exercises. No page reads it yet. Format: tavoitteet/README.md.

  python scripts/tavoitteet.py     checks every map; an error fails, a goal with few main tasks only warns

Errors: a malformed file, a repeated or wrong goal id, goals that do not match the chapter's statements (fi and en), a
task, heading, experiment or example that does not exist, a task listed twice in a goal, a chapter exercise in no goal."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEW = 4   # fewer main tasks than this: no strong recommendation and no fresh task for a review
KEYS = {"id", "theory", "sim", "example", "main", "secondary"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def statements(root, course, lid, lang):
    """The chapter's self-assessment statements as the pages show them (build.self_goals): the lesson's own extra ones,
    else itsearvio/<lang>.json, else the lesson's learn lines."""
    d = root / "content" / lang / course / lid / "inquiry.json"
    inq = read(d) if d.is_file() else {}
    f = root / "itsearvio" / f"{lang}.json"
    return inq.get("self_extra") or (read(f).get(lid) if f.is_file() else None) or inq.get("learn") or []


def chapter_facts(root, course, lid):
    """(exercise ids, ### headings, inquiry activity ids) of a chapter, or None when it does not exist."""
    d = root / "content/fi" / course / lid
    if not d.is_dir(): return None
    tasks = [e["id"] for items in read(d / "exercises/exercises.json").values() for e in items]
    heads = {l[4:].strip() for l in (d / "lesson.md").read_text(encoding="utf-8").split("\n") if l.startswith("### ")}
    acts = {a["id"] for a in read(d / "inquiry.json")["activities"] if a.get("id")}
    return tasks, heads, acts


def check_map(root, path):
    """(errors, warnings) of one map file."""
    errors, warnings, name = [], [], path.name
    try:
        data = read(path)
        course, goals = data["course"], data["goals"]
        if data["v"] != 1 or course.lower() != path.stem or not isinstance(goals, list): raise ValueError("v, course or goals")
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        return [f"{name}: not a goal map ({e})"], []
    chapters, seen = {}, set()
    for g in goals:
        gid = g.get("id") if isinstance(g, dict) else None
        m = re.fullmatch(rf"({path.stem}-\d+)-t([1-9])", gid or "")
        if not m or set(g) != KEYS:
            errors.append(f"{name}: goal {gid!r} has a wrong id or keys"); continue
        if gid in seen: errors.append(f"{name}: {gid} is there twice")
        seen.add(gid)
        chapters.setdefault(m[1], []).append((int(m[2]), g))
    for lid, items in chapters.items():
        facts = chapter_facts(root, course, lid)
        if facts is None:
            errors.append(f"{name}: no chapter {lid}"); continue
        tasks, heads, acts = facts
        for lang in ("fi", "en"):
            if sorted(n for n, _ in items) != list(range(1, len(statements(root, course, lid, lang)) + 1)):
                errors.append(f"{lid}: the goals do not match the {lang} statements")
        used = set()
        for _, g in items:
            gid, listed = g["id"], g["main"] + g["secondary"]
            used.update(listed)
            for t in listed:
                if t not in tasks: errors.append(f"{gid}: no task {t} in {lid}")
            if len(listed) != len(set(listed)): errors.append(f"{gid}: a task is listed twice")
            if g["theory"] is not None and g["theory"] not in heads: errors.append(f"{gid}: no heading {g['theory']!r}")
            for s in g["sim"]:
                if s not in acts: errors.append(f"{gid}: no experiment {s}")
            if g["example"] not in acts: errors.append(f"{gid}: no example {g['example']}")
            if len(g["main"]) < FEW: warnings.append(f"{gid}: only {len(g['main'])} main tasks")
        errors += [f"{lid}: task {t} is in no goal" for t in tasks if t not in used]
    return errors, warnings


def main(root=ROOT):
    files = sorted((root / "tavoitteet").glob("*.json"))
    errors, warnings = [], []
    for f in files:
        e, w = check_map(root, f)
        errors += e; warnings += w
    for w in warnings: print(f"WARNING {w}")
    for e in errors: print(f"ERROR {e}")
    print(f"tavoitteet: {len(files)} maps, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors or not files else 0


if __name__ == "__main__":
    sys.exit(main())
