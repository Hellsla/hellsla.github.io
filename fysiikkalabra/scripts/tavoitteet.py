"""The goal map (work queue 115): tavoitteet/<course>.json ties each chapter's self-assessment statements (tavoite-n) to
its theory heading, experiments, worked example and exercises. No page reads it yet. Format: tavoitteet/README.md.

  python scripts/tavoitteet.py     checks every map; an error fails, a goal with few main tasks only warns

Errors: a malformed file, a repeated or wrong goal id, goals that do not match the chapter's statements (fi and en), a
task, heading, experiment or example that does not exist, a task listed twice in a goal, a chapter exercise in no goal."""
import json, pathlib, re, sys
import inquiry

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


# A goal's "theory" names where "Lue teoria" lands: a ### heading word for word, or {"para": the start of a paragraph}.
# Both are given in Finnish; a translation is found by place, so it must be cut into the same headings.
def layout(md):
    """[(heading level, heading, offset of the heading line's end, [(offset, paragraph)])] of a lesson.md, one per heading."""
    masked = re.sub(r"<(svg|figure)\b.*?</\1>|^```.*?^```", lambda m: "<" * len(m.group(0)), md, flags=re.S | re.M)
    out = []
    for m in re.finditer(r"^(#+) +(.+?)[ \t]*$|^(?=(?:\*|\$(?!\$)|[^\W\d_]))(.+)$", masked, re.M):
        if m[1]:
            out.append((len(m[1]), md[m.start(2):m.end(2)], m.end(2), []))
        elif out and (masked[m.start() - 2:m.start()] == "\n\n" or m.start() == out[-1][2] + 1):   # after a blank line or right under its heading
            out[-1][3].append((m.start(), md[m.start():m.end()]))
    return out


def place(fi, own, theory):
    """(offset in the text of layout `own` for the mark, "head" or "para"), or None. `fi` is the Finnish layout."""
    if isinstance(theory, str):
        hits, same = [(i, None) for i, h in enumerate(fi) if h[0] == 3 and h[1] == theory], None
    else:
        hits = [(i, j) for i, h in enumerate(fi) for j, p in enumerate(h[3]) if p[1].startswith(theory["para"])]
    if len(hits) != 1 or [h[0] for h in fi] != [h[0] for h in own]: return None
    i, j = hits[0]
    if j is None: return own[i][2], "head"
    if len(own[i][3]) == len(fi[i][3]): return own[i][3][j][0], "para"
    # the section is cut differently here: its start. A mark on a # or ## line would change the section's key (build.py
    # finds its sections by that text), so there it goes before the first paragraph.
    if own[i][0] == 3: return own[i][2], "head"
    return (own[i][3][0][0], "para") if own[i][3] else None


def recut(fi, own, theory):
    """(heading, Finnish paragraphs, own paragraphs) when the theory paragraph's section is cut differently, else None."""
    if isinstance(theory, str): return None
    for h, o in zip(fi, own):
        if any(p[1].startswith(theory["para"]) for p in h[3]) and len(h[3]) != len(o[3]): return h[1], len(h[3]), len(o[3])


def anchored(fi_md, md, goals):
    """`md` (a lesson.md, `fi_md` its Finnish one) with a span teoria-tN at the place each of the chapter's goals names."""
    fi, own = layout(fi_md), layout(md)
    marks = {}                                              # two goals may name the same place
    for g in goals:
        at = g["theory"] and place(fi, own, g["theory"])
        if at: marks[at] = marks.get(at, "") + f'<span id="teoria-t{g["id"].rsplit("-t", 1)[1]}"></span>'
    for (i, kind), spans in sorted(marks.items(), reverse=True):
        md = md[:i] + (" " if kind == "head" else "") + spans + md[i:]
    return md


def chapter_facts(root, course, lid):
    """(exercise ids, {language: layout of lesson.md}, inquiry activity ids, example box ids) of a chapter, or None."""
    d = root / "content/fi" / course / lid
    if not d.is_dir(): return None
    tasks = [e["id"] for items in read(d / "exercises/exercises.json").values() for e in items]
    texts = {l: root / "content" / l / course / lid / "lesson.md" for l in ("fi", "en", "fi-easy")}
    texts = {l: layout(f.read_text(encoding="utf-8")) for l, f in texts.items() if f.is_file()}
    acts = read(d / "inquiry.json")["activities"]
    boxes = [a["id"] for a, _ in inquiry.example_boxes(lid, [a for a in acts if a.get("stage") == "sovella"])]
    return tasks, texts, {a["id"] for a in acts if a.get("id")}, boxes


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
        tasks, texts, acts, boxes = facts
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
            spec = g["theory"]
            if spec is not None and not (isinstance(spec, str) or (isinstance(spec, dict) and set(spec) == {"para"} and spec["para"])):
                errors.append(f"{gid}: theory is a heading, {{\"para\": …}} or null")
            elif spec is not None:
                for lang, own in texts.items():
                    if place(texts["fi"], own, spec) is None:
                        errors.append(f"{gid}: no one place for theory {spec!r} in {lang}"); break
                    cut = recut(texts["fi"], own, spec)
                    if cut: warnings.append(f"{gid}: in {lang} the section {cut[0]!r} has {cut[2]} paragraphs, in Finnish {cut[1]}: "
                                            f"\"Lue teoria\" lands at the start of the section")
            for s in g["sim"]:
                if s not in acts: errors.append(f"{gid}: no experiment {s}")
            if g["example"] is not None and g["example"] not in boxes: errors.append(f"{gid}: no example {g['example']}")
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
