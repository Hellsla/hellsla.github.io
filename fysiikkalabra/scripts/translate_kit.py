"""Hand a translator only the texts of a lesson, and put the translated texts back (README "Languages").
Usage: python scripts/translate_kit.py extract <unit> <lang> <workdir>
       python scripts/translate_kit.py apply <unit> <lang> <workdir>
       python scripts/translate_kit.py changed <unit> <lang> <workdir>

<unit> is a lesson id (fy3-5), a course's module-end tasks (FY3-sovella) or a course unit (fy9-koe, scripts/units.py;
teacher 2026-11-04: FY9 in en and fi-easy; its course lists the language in local-courses.json "translations"): its
unit.json (title, description), inquiry.json, exit-ticket.json and sovella/tasks.json, unit.md, teacher.md and
sovella/solutions.md, translated from the unit's own language into content/<lang>/units/<id>/, the figures of both
its figures.py files in one figures.json there. extract writes <workdir>/<lang>/<unit>/:

  strings.json   {"<file>|<path>": "Finnish text"}: every text field of the lesson's JSON files (check_i18n.TEXT_KEYS;
                 practice.TEXT_KEYS for tasks.json). Translate the values; the keys and everything else stay as they are.
  lesson.md, solutions.md
                 the Finnish texts with each figure of figures.py cut to its empty placeholder
                 `<svg data-fig="name"></svg>` (apply draws it again in the language). Translate the text around them.
  figures.json   {"Finnish text figures.py draws": ""}: fill in the translations.
  key_concepts.json
                 an S2 language only (check_i18n.S2_LANGS, Selkeä suomi): {"candidates": the Finnish lesson's glossary
                 terms (a unit: the glossary.json terms its text uses), "key_concepts": [{"term", "explain"}]}: choose the 3–5 concepts the chapter needs most and
                 explain each in one short plain sentence (NOTES.md §12, "Luvun tärkeät käsitteet"); apply writes the
                 list into the translation's meta.json (a unit's unit.json).

apply copies the Finnish JSON files with the translated strings in place, writes the Markdown and figures.json into
content/<lang>/, draws the figures in the language (figures.py --lang, practice.figures) and prints the unit's
check_i18n / practice.py check errors. A translation already in content/<lang>/ is used as the starting point
of extract, so re-extracting after a Finnish change keeps the work done; `changed` lists the strings whose Finnish
text differs from what the translation was made from (the Finnish of the last extract, kept as source.json), so only
new or changed text is translated again."""
import copy, json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, figlib, importlib.util
import check_i18n
from check_i18n import TEXT_KEYS

ROOT = courses.ROOT
PRACTICE_KEYS = {"intro", "title", "text", "detail", "source_note"}
UNIT_KEYS = {"title", "description", "note"}            # unit.json: the unit's name and sentence, a source's note


def unit_id(unit):
    """The course unit (scripts/units.py) this id names, or None for a lesson or a Sovella set."""
    import units
    return unit if not unit.endswith("-sovella") and units.lang_of(unit) else None


def unit_files(unit, lang):
    """(name, source path, translation path, text keys) of the text files, its figures.py files and the translation's folder."""
    if unit_id(unit):
        import units
        fi, tr = units.folder(unit, units.lang_of(unit)), units.folder(unit, lang)
        keys = {"unit.json": UNIT_KEYS, "inquiry.json": TEXT_KEYS, "exit-ticket.json": TEXT_KEYS, "sovella/tasks.json": PRACTICE_KEYS}
        out = [(n, fi / n, tr / n, keys.get(n)) for n in ("unit.json", "inquiry.json", "exit-ticket.json", "unit.md", "teacher.md",
                                                          "sovella/tasks.json", "sovella/solutions.md") if (fi / n).is_file()]
        return out, [units.code_folder(unit) / "figures.py", units.code_folder(unit) / "sovella/figures.py"], tr
    if unit.endswith("-sovella"):
        code = unit.split("-")[0]
        fi, tr = ROOT / "content/fi" / code / "sovella", ROOT / "content" / lang / code / "sovella"
        return [("tasks.json", fi / "tasks.json", tr / "tasks.json", PRACTICE_KEYS),
                ("solutions.md", fi / "solutions.md", tr / "solutions.md", None)], [ROOT / "lessons" / code / "sovella/figures.py"], tr
    fi = courses.find_lesson(unit); tr = ROOT / "content" / lang / fi.parent.name / fi.name
    out = []
    for n in ("meta.json",) + courses.TEXT_FILES:
        if n in courses.CODE_FILES: continue
        a = courses.lesson_file(fi, n)
        if a.exists(): out.append((n, a, courses.lesson_file(tr, n), TEXT_KEYS if n.endswith(".json") else None))
    return out, [courses.lesson_file(fi, "figures.py")], tr


def walk(o, keys, path=(), key=None, parent=None):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, keys, path + (k,), k, check_i18n.value_words(key, parent))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, keys, path + (i,), key, parent)
    elif isinstance(o, str) and o.strip() and (key == "glossary" or (parent in ("names", "values") and check_i18n.ONE_WORD.fullmatch(o)) or not re.fullmatch(r"[a-z0-9_-]+", o)) and \
            (check_i18n.is_text(key, o, parent) if keys is TEXT_KEYS else key in keys): yield path, o   # not ids (a glossary word may look like one)


def follow(fi, old, path):
    """The text at `path` of the Finnish data in the old translation: list items with an id are matched by id, so
    an activity added or removed in Finnish does not shift the translations of the others."""
    a, b = fi, old
    try:
        for p in path:
            if isinstance(p, int) and isinstance(a[p], dict) and "id" in a[p]:
                b = next(x for x in b if isinstance(x, dict) and x.get("id") == a[p]["id"])
            else: b = b[p]
            a = a[p]
    except (KeyError, IndexError, TypeError, StopIteration): return None
    return b


def put(o, path, v):
    for p in path[:-1]: o = o[p]
    o[path[-1]] = v


def pathkey(name, path): return name + "|" + ".".join(map(str, path))


def figure_names(figpys):
    """{name: function} of every figures.py given (a unit has its own and its task set's)."""
    out = {}
    for figpy in figpys:
        if not figpy.is_file(): continue
        spec = importlib.util.spec_from_file_location("figs_" + "_".join(figpy.parts[-3:-1]).replace("-", "_"), figpy)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        out.update(mod.FIGURES)
    return out


def stub(text, names):
    for nm in names:
        text = re.sub(r'<svg\b[^>]*\bdata-fig="' + re.escape(nm) + r'"[^>]*>.*?</svg>', f'<svg data-fig="{nm}"></svg>', text, flags=re.S)
    return text


def figure_texts(figs, lang):
    """Every Finnish text the figures draw (figlib collects what has no translation)."""
    figlib.set_language({"\0": "\0"}, i18n.T(lang)("format.decimal"))
    for fn in figs.values(): fn()
    found = list(figlib.MISSING); figlib.set_language({}, ","); return found


def extract(unit, lang, work):
    files, figpy, tr = unit_files(unit, lang)
    out = pathlib.Path(work) / lang / unit; out.mkdir(parents=True, exist_ok=True)
    figs = figure_names(figpy)
    strings, source = {}, {}
    for name, a, b, keys in files:
        if keys is not None:
            fi = json.loads(a.read_text()); old = json.loads(b.read_text()) if b.exists() else None
            for path, s in walk(fi, keys):
                k = pathkey(name, path); source[k] = s
                prev = follow(fi, old, path) if old is not None else None
                strings[k] = prev if isinstance(prev, str) else s
        else:
            (out / name).parent.mkdir(parents=True, exist_ok=True)
            (out / name).write_text(stub((b if b.exists() else a).read_text(), figs))
    (out / "strings.json").write_text(json.dumps(strings, ensure_ascii=False, indent=1) + "\n")
    (out / "source.json").write_text(json.dumps(source, ensure_ascii=False, indent=1) + "\n")
    if lang in check_i18n.S2_LANGS and not unit.endswith("-sovella"):   # "Luvun tärkeät käsitteet" (NOTES.md §12)
        fi_meta = json.loads(files[0][1].read_text()); tr_meta = json.loads(files[0][2].read_text()) if files[0][2].exists() else {}
        cand = fi_meta.get("glossary", [])
        if unit_id(unit):                                # a unit has no glossary list: the glossary.json terms its text uses
            text = " ".join(a.read_text() for n, a, _, k in files if k is None).lower()
            cand = sorted(t for t in check_i18n.glossary_terms() if re.search(r"(?<![a-zäö])" + re.escape(t), text))
        (out / "key_concepts.json").write_text(json.dumps({"candidates": cand, "key_concepts": tr_meta.get("key_concepts", [])},
                                                          ensure_ascii=False, indent=1) + "\n")
    have = json.loads((tr / "figures.json").read_text()) if (tr / "figures.json").is_file() else {}
    ft = figure_texts(figs, lang)
    if ft: (out / "figures.json").write_text(json.dumps({t: have.get(t, "") for t in ft}, ensure_ascii=False, indent=1) + "\n")
    print(f"{out}: {len(strings)} strings, {len(ft)} figure texts, " + ", ".join(n for n, *_ , k in files if k is None))


def apply(unit, lang, work):
    files, figpy, tr = unit_files(unit, lang)
    src = pathlib.Path(work) / lang / unit
    strings = json.loads((src / "strings.json").read_text())
    for name, a, b, keys in files:
        b.parent.mkdir(parents=True, exist_ok=True)
        if keys is not None:
            data = json.loads(a.read_text()); new = copy.deepcopy(data)
            for path, s in walk(data, keys):
                k = pathkey(name, path)
                if k in strings: put(new, path, strings[k])
            kc = src / "key_concepts.json"
            if name in ("meta.json", "unit.json") and lang in check_i18n.S2_LANGS and kc.is_file(): new["key_concepts"] = json.loads(kc.read_text())["key_concepts"]
            b.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n")
        else:
            b.write_text((src / name).read_text())
    if (src / "figures.json").is_file():
        figs = {k: v for k, v in json.loads((src / "figures.json").read_text()).items() if v}
        (tr / "figures.json").write_text(json.dumps(figs, ensure_ascii=False, indent=1) + "\n")
    if unit_id(unit):                                   # a course unit: its figures and task set in the language, the unit's checks
        import practice, units
        units.figures(unit, lang)
        if units.has_tasks(unit, lang): practice.figures(units.task_key(unit), lang)
        errs = []; check_i18n.check_unit(unit, lang, errs)
        errs += [e for e in units.check(unit, lang) if e not in errs]
    elif unit.endswith("-sovella"):
        code = unit.split("-")[0]
        import practice
        practice.figures(code, lang)
        errs = practice.check(code, lang)
    else:
        if figpy[0].is_file(): subprocess.run([sys.executable, str(ROOT / "scripts/figures.py"), unit, "--lang", lang])
        errs = []; check_i18n.check_lesson(courses.find_lesson(unit), tr, lang, errs)
        import inquiry
        if (tr / "inquiry.json").is_file():                # the build's own checks of the page, in the language
            i18n.set_lang(lang)
            errs += [f"inquiry.json: {e}" for e in inquiry.validate(tr, json.loads((tr / "inquiry.json").read_text()), (tr / "lesson.md").read_text())]
            i18n.set_lang(i18n.SOURCE)
    same = [k for k, v in strings.items() if v == json.loads((src / "source.json").read_text()).get(k) and
            (len(re.findall(r"[a-zäö]{3,}", v)) >= 3 if lang == "en" else len(v) > 160)]
    if same: print(f"note: {len(same)} string(s) still as in Finnish: " + ", ".join(same[:20]))
    print("\n".join(errs) if errs else f"{unit} ({lang}): checks pass")
    return not errs


def changed(unit, lang, work):
    src = pathlib.Path(work) / lang / unit
    before = json.loads((src / "source.json").read_text())
    files, *_ = unit_files(unit, lang)
    for name, a, b, keys in files:
        if keys is None: continue
        for path, s in walk(json.loads(a.read_text()), keys):
            if before.get(pathkey(name, path)) != s: print(pathkey(name, path))


if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[1] not in ("extract", "apply", "changed"): sys.exit(__doc__)
    r = {"extract": extract, "apply": apply, "changed": changed}[sys.argv[1]](*sys.argv[2:])
    sys.exit(0 if r is not False else 1)
