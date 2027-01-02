"""Courses: the one place that turns a course code or a lesson id into its configuration and folders.

  python scripts/courses.py show <FY4 | fy4-1>     the resolved configuration of a course or a lesson (JSON)
  python scripts/courses.py init-lesson <id>       write content/fi/<COURSE>/<id>/meta.json from its curriculum slot (once)
  python scripts/courses.py deps                   which lessons use which simulation folder and picture

`curriculum.json` is the single source of truth (the chemistry modules KE1–KE7 are in `kemia/curriculum.json`, same shape;
a chemistry lesson has the same folders, content/fi/KE1/ke1-7/, and its page is site/ke/ke1-7.html). Each module (FY1–FY8) holds the LOPS 2019 data from the texts in
`docs/lops2019/` (tavoitteet, keskeiset_sisallot, temaattiset_yhteydet, kokeet, laaja_alainen) and the lesson slots
(id, title, goals, prerequisites, sim, glossary). The pipeline adds per course only what it needs, all optional:

  "initialized": "2026-10-26"            set by scripts/new_course.py: content and asset folders exist
  "scope_notes": ["..."]                  what belongs in this course and what does not (packets carry them)
  "exercise_levels": {"level1": 5, ...}   the least per level, overriding the shared 5/4/3 (CLAUDE.md "Exercise levels")
  "exercise_total": 20                    the least in all (default: the levels' sum); teacher 2026-11-04, FY1–FY8 ≥ 20
  "shuffle_salt": 1                        re-seeds the course's option order (scripts/check_choices.py)
  "paths": {"pics": "...", "sims": "..."}  overrides of the derived folders (normally absent)

Folders derived from the code (FY4, slug fy4), each published under site/ at the same relative path, so a page at
site/fy4-1.html refers to them relatively and they work on GitHub Pages under any base path:

  content/fi/FY4/<lesson-id>/      the lesson folders: the texts a visitor reads (lesson.md, inquiry.json, exit-ticket.json,
                                   meta.json) and their reviews (review/); one tree per language,
                                   content/<lang>/FY4/<lesson-id>/, Finnish (fi) the source (README "Languages")
  content/fi/FY4/<lesson-id>/exercises/   the lesson's exercise set (EXERCISE_FILES: exercises.json, solutions.md) with
                                   reviews of its own (exercises/review/), so exercises are written and reviewed without
                                   the lesson text (teacher 2026-10-28, README "Exercises")
  lessons/FY4/<lesson-id>/         the lesson's language-neutral half, shared by every language: answers.py (the
                                   exercises' answers), lesson-answers.py (numbers of the lesson text and the inquiry,
                                   when it has any), figures.py, sim.js (FY3) and sim-spec.md (CODE_FILES)
  assets/pics/fy4/<file>           pictures of the course; lesson text refers to them as pics/fy4/<file>
  assets/sims/fy4/<name>/          one simulation per folder: sim.js and its own sim.css and images; published as
                                   sims/fy4/<name>/ and found by the sim at document.getElementById('sim-root').dataset.base
  assets/shared/pics/, assets/shared/sims/<name>/   genuinely shared across courses -> shared/pics/, shared/sims/<name>/

A lesson's simulation (meta.json "sim"): true is the lesson's own, `assets/sims/<slug>/<lesson-id>/`; a name reuses
another folder of the course (`"fy4-2"`), `"<slug>/<name>"` one of another course, `"shared/<name>"` a shared one.
FY3's simulations predate the folders and stay as `sim.js` in lessons/FY3/<id>/, published as `<id>-sim.js`;
they keep their URLs and their review hashes. A lesson's course is its id prefix (fy4-1 -> FY4)."""
import datetime, functools, json, os, pathlib, re, sys

ROOT = pathlib.Path(os.environ.get("FYSIIKKALABRA_ROOT") or pathlib.Path(__file__).resolve().parents[1])
DEFAULT_LEVELS = {"level1": 5, "level2": 4, "level3": 3}   # the least per level (CLAUDE.md "Exercise levels")
MAX_EXERCISES = 40   # a chapter's exercise set beyond this is a second chapter's worth of practice
# what an exercise practises, beyond its level ("kind": [...], optional; teacher 2026-11-04, scripts/exercise_bank.py):
# data = an aineistotehtävä (a table or a graph of measurements to read, fit or judge), graph = reading or drawing a graph,
# experiment = planning or judging an investigation, error = finding an error or judging uncertainty, concept = a
# conceptual question (often multiple choice), reasoning = a justified qualitative answer, model = building or testing a model
EXERCISE_KINDS = ("data", "graph", "experiment", "error", "concept", "reasoning", "model")
LESSON_ID = re.compile(r"^([a-z]+)(\d+)-([0-9][0-9a-z]*)$")
PIC_REF = re.compile(r"""(?:src=["']|href=["']|\]\()((?:pics/[a-z0-9]+|shared/pics)/[^"')\s]+)""")
CODE_FILES = ("answers.py", "lesson-answers.py", "figures.py", "sim.js", "sim-spec.md")
EXERCISE_FILES = ("exercises.json", "solutions.md")      # the texts of the exercise set, in <lesson folder>/exercises/
SOURCE_LANG = "fi"
BINARY = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".mp4", ".webm", ".woff2")


@functools.lru_cache(maxsize=None)
def curriculum():
    return json.loads((ROOT / "curriculum.json").read_text())


def codes():
    """The physics modules (FY1–FY8). The chemistry modules are apart: entry(), is_chemistry()."""
    return [k for k in curriculum() if not k.startswith("_")]


@functools.lru_cache(maxsize=None)
def chemistry():
    """kemia/curriculum.json (scripts/kemia.py; {} where a small test copy of the project has none)."""
    f = ROOT / "kemia/curriculum.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}


def all_codes():
    """The physics and the chemistry modules: for what both subjects have (module-end tasks, example exams, routine exercises)."""
    return codes() + [k for k in chemistry() if not k.startswith("_")]


def entry(code):
    """The curriculum entry of a module of either subject (FY4, KE1), or None."""
    if code.startswith("_"): return None
    return curriculum().get(code) or chemistry().get(code)


def is_chemistry(name):
    """True for a chemistry module code (KE1) or lesson id (ke1-7)."""
    m = LESSON_ID.match(name)
    code = f"{m.group(1)}{m.group(2)}".upper() if m else name
    return not code.startswith("_") and code in chemistry()


def slug(code): return code.lower()


def course(code):
    """The course's curriculum entry plus its code, slug and resolved folders. Exits on an unknown code."""
    if not entry(code): sys.exit(f"unknown course {code!r}: curriculum.json has {', '.join(codes())}; kemia/curriculum.json has the KE modules")
    c = dict(entry(code)); s = slug(code); p = c.get("paths", {})
    c.update(code=code, slug=s, paths={
        "content": ROOT / p.get("content", f"content/{SOURCE_LANG}/{code}"), "code": ROOT / p.get("code", f"lessons/{code}"),
        "pics": ROOT / p.get("pics", f"assets/pics/{s}"), "sims": ROOT / p.get("sims", f"assets/sims/{s}"),
        "shared_pics": ROOT / "assets/shared/pics", "shared_sims": ROOT / "assets/shared/sims"})
    c.setdefault("exercise_levels", DEFAULT_LEVELS)
    c.setdefault("exercise_total", sum(c["exercise_levels"].values()))
    return c


def course_of(lid):
    """FY4 for fy4-1, KE1 for ke1-7: the id prefix, which must name a module of curriculum.json or kemia/curriculum.json."""
    m = LESSON_ID.match(lid)
    code = f"{m.group(1).upper()}{m.group(2)}" if m else None
    if not (code and entry(code)): sys.exit(f"{lid!r} is not a lesson id of a known course (expected e.g. fy4-1; courses: {', '.join(codes())})")
    return code


def slot(lid):
    """The lesson's slot in curriculum.json ({} when the lesson is not planned there)."""
    return next((l for l in course(course_of(lid)).get("lessons", []) if l["id"] == lid), {})


def lessons(code=None, lang=SOURCE_LANG):
    """Lesson folders of a language (content/<lang>/<COURSE>/<id>/ with meta.json)."""
    out = [f.parent for f in sorted((ROOT / "content" / lang).glob("*/*/meta.json"))]
    return [f for f in out if code is None or f.parent.name == code]


def find_lesson(lid, lang=SOURCE_LANG):
    for f in sorted((ROOT / "content" / lang).glob(f"*/{lid}")):
        if (f / "meta.json").exists(): return f
    sys.exit(f"no lesson folder for {lid!r} in content/{lang}/ (python scripts/courses.py init-lesson {lid} creates it from the curriculum slot)")


def lang_of(folder):
    """fi for content/fi/FY3/fy3-2 (the language of a lesson folder)."""
    return folder.parent.parent.name


def code_dir(folder):
    """lessons/<COURSE>/<id>/: the lesson's answers.py, figures.py, sim.js and sim-spec.md, the same in every language."""
    return ROOT / "lessons" / folder.parent.name / folder.name


def exercise_dir(folder):
    """<lesson folder>/exercises/: the exercise set's texts and its own review/."""
    return folder / "exercises"


def lesson_file(folder, name):
    """A file of the lesson by its name: a CODE_FILES name in lessons/<COURSE>/<id>/, an EXERCISE_FILES name in the
    exercise folder, any other text in the lesson folder."""
    return (code_dir(folder) if name in CODE_FILES else exercise_dir(folder) if name in EXERCISE_FILES else folder) / name


def lesson_rel(folder, name):
    """lesson_file relative to ROOT, as a posix path (what reviews.py reads from git)."""
    return lesson_file(folder, name).relative_to(ROOT).as_posix()


def translation(folder, lang):
    """The same lesson's folder in another language (content/<lang>/<COURSE>/<id>/; it may not exist)."""
    return ROOT / "content" / lang / folder.parent.name / folder.name


def meta_of(folder):
    return json.loads((folder / "meta.json").read_text())


def sim_location(lid, sim, lesson_has_sim_js):
    """(kind, source folder relative to ROOT, published folder) for a lesson's meta "sim" value, or None. kind:
    'lesson' (FY3: sim.js in the lesson folder, published as <id>-sim.js), 'course' or 'shared' (a folder of its
    own under assets/sims/). Pure, so the content hash can ask it about any git commit."""
    if lesson_has_sim_js: return ("lesson", None, "")
    if not sim: return None
    c = course(course_of(lid)); rel = lambda p: p.relative_to(ROOT).as_posix()
    if sim is True: return ("course", f"{rel(c['paths']['sims'])}/{lid}", f"sims/{c['slug']}/{lid}")
    if not isinstance(sim, str): sys.exit(f"{lid} meta.json sim: true, false or a simulation folder name")
    if sim.startswith("shared/"): return ("shared", f"{rel(c['paths']['shared_sims'])}/{sim[7:]}", f"shared/sims/{sim[7:]}")
    if "/" in sim:
        other, name = sim.split("/", 1)
        return ("course", f"{rel(course(other.upper())['paths']['sims'])}/{name}", f"sims/{other}/{name}")
    return ("course", f"{rel(c['paths']['sims'])}/{sim}", f"sims/{c['slug']}/{sim}")


def sim_dir(folder, meta=None):
    """(kind, folder holding sim.js, published folder) or None; see sim_location."""
    loc = sim_location(folder.name, (meta if meta is not None else meta_of(folder)).get("sim"), lesson_file(folder, "sim.js").exists())
    if loc is None: return None
    return (loc[0], code_dir(folder) if loc[0] == "lesson" else ROOT / loc[1], loc[2])


def sim_script(folder, meta=None):
    """The published path of the lesson's sim.js, relative to site/ ('fy3-2-sim.js', 'sims/fy4/fy4-1/sim.js'), or None."""
    d = sim_dir(folder, meta)
    if d is None: return None
    return f"{folder.name}-sim.js" if d[0] == "lesson" else f"{d[2]}/sim.js"


def plain_tex(s):
    """A title with LaTeX ("Teho: $P = \\Delta E/\\Delta t$") as plain text for the browser tab and link previews,
    which cannot render maths: "Teho: P = ΔE/Δt"."""
    def one(m):
        f = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", m.group(1))
        for tex, uni in (("\\Delta", "Δ"), ("\\rho", "ρ"), ("\\mu", "µ"), ("\\cdot", "·")): f = f.replace(tex + " ", uni).replace(tex, uni)
        f = re.sub(r"\\[,;:!]", "", f)   # a thin space between factors is no comma in the tab: "v = g\\,t" -> "v = gt"
        return f.replace("\\", "")
    return re.sub(r"\$([^$]+)\$", one, s)


def sim_files(folder, meta=None):
    """[(content name, path)] of the simulation's files, as the content hash and the packets see them."""
    d = sim_dir(folder, meta)
    if d is None: return []
    if d[0] == "lesson": return [("sim.js", lesson_file(folder, "sim.js"))]
    return [(f"{d[2]}/{p.relative_to(d[1]).as_posix()}", p) for p in sorted(d[1].rglob("*")) if p.is_file()]


TEXT_FILES = ("lesson.md", "inquiry.json", "exercises.json", "solutions.md", "exit-ticket.json", "sim-spec.md")
LESSON_TEXTS = tuple(n for n in TEXT_FILES if n not in EXERCISE_FILES)


def pic_refs_in(texts):
    """Picture paths (pics/fy4/x.webp, shared/pics/y.svg) referred to in some texts, in order, without repeats."""
    import figimage                                    # a figure referred to by id brings the picture it is drawn on (work queue 24)
    seen = []
    for t in texts:
        for r in PIC_REF.findall(t or "") + figimage.pics_of(t):
            if r not in seen: seen.append(r)
    return seen


def pic_refs(folder):
    """Pictures the lesson's text refers to."""
    return pic_refs_in(lesson_file(folder, n).read_text() for n in TEXT_FILES if lesson_file(folder, n).exists())


def pic_source(ref):
    """The file in assets/ that a picture reference names (pics/fy4/x -> assets/pics/fy4/x)."""
    return ROOT / "assets" / ref


def deps():
    """{simulation folder or picture: [lesson ids]} for every lesson."""
    out = {}
    for folder in lessons():
        d = sim_dir(folder)
        if d and d[0] != "lesson": out.setdefault(d[2], []).append(folder.name)
        for r in pic_refs(folder): out.setdefault(r, []).append(folder.name)
    return out


def init_lesson(lid):
    """content/fi/<COURSE>/<id>/meta.json from the curriculum slot; refuses a lesson that is not planned there."""
    code = course_of(lid); c = course(code); s = slot(lid)
    cur_file = "kemia/curriculum.json" if is_chemistry(code) else "curriculum.json"
    if not c.get("initialized"): sys.exit(f"{code} is not initialized: run python scripts/new_course.py {code} first")
    if not s: sys.exit(f"{lid} is not a lesson slot of {code} in {cur_file}; add the slot there first (the teacher decides the sequence)")
    folder = c["paths"]["content"] / lid
    if (folder / "meta.json").exists(): print(f"{folder.relative_to(ROOT)}/meta.json exists"); return folder
    folder.mkdir(parents=True, exist_ok=True)
    meta = {"id": lid, "course": code, "title": s["title"], "goals": s.get("goals", []), "prerequisites": s.get("prerequisites", []),
            "glossary": s.get("glossary", []), "sim": bool(s.get("sim")), "solutions": "all", "image": False}
    (folder / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print(f"wrote {(folder / 'meta.json').relative_to(ROOT)} from the {code} slot ({datetime.date.today()})")
    return folder


def _jsonable(x):
    if isinstance(x, pathlib.Path): return str(x.relative_to(ROOT)) if x.is_relative_to(ROOT) else str(x)
    if isinstance(x, dict): return {k: _jsonable(v) for k, v in x.items()}
    if isinstance(x, list): return [_jsonable(v) for v in x]
    return x


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "show" and len(a) == 2:
        if LESSON_ID.match(a[1]):
            folder = next((f for f in lessons() if f.name == a[1]), None)
            info = {"course": course_of(a[1]), "slot": slot(a[1]), "folder": folder}
            if folder: info.update(sim=sim_dir(folder) and _jsonable(sim_dir(folder)[1]), sim_script=sim_script(folder), pictures=pic_refs(folder))
            print(json.dumps(_jsonable(info), ensure_ascii=False, indent=1))
        else:
            c = course(a[1].upper()); c = {k: v for k, v in c.items() if k != "lessons"} | {"lessons": [l["id"] for l in c.get("lessons", [])]}
            print(json.dumps(_jsonable(c), ensure_ascii=False, indent=1))
    elif a[0] == "init-lesson" and len(a) == 2: init_lesson(a[1])
    elif a[0] == "deps": print(json.dumps(deps(), ensure_ascii=False, indent=1))
    else: sys.exit(__doc__)
