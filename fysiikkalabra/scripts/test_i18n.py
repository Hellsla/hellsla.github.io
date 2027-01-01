"""Tests for a second language (README "Languages"). Usage: python scripts/test_i18n.py
Copies the project into a temporary folder, adds a language "en" made only of lang/en.json and content/en/ (one lesson,
its Finnish texts as the "translation"), and checks the language check, the review hash of the translation, the build
into site/en/ and the links between the languages. The real project is not touched."""
import hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
LESSON = "fy3-3"
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


def snapshot():
    files = sorted((SRC / "content").rglob("*")) + sorted((SRC / "lessons").rglob("*")) + sorted((SRC / "lang").rglob("*")) + sorted((SRC / "site").rglob("*.html"))
    return hashlib.sha256(b"".join(p.as_posix().encode() + p.read_bytes() for p in files if p.is_file() and "/review/" not in p.as_posix())).hexdigest()
REAL = snapshot()

T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-i18n-"))
for f in ("curriculum.json", "competencies.json", "glossary.json", "CLAUDE.md", "NOTES.md", "palautukset.json", "annetut.json"): shutil.copy(SRC / f, T / f)
for d in ("scripts", "templates", "content", "lessons", "lang", "assets", "tests", "kortit", "palautus", "tyokalut", "yo", "kemia", "tavoitteet"): shutil.copytree(SRC / d, T / d, ignore=shutil.ignore_patterns("__pycache__", "packet-*", "shots*"))
(T / "docs").mkdir(exist_ok=True); shutil.copy(SRC / "docs/visual-baseline.tsv", T / "docs")   # what is published under the visual baseline (2026-10-31)
shutil.copy(SRC / "example-names.json", T)   # the worked examples' short names (Esimerkki 1: …, 2026-11-06)
(T / "itsearvio").mkdir(exist_ok=True); shutil.copy(SRC / "itsearvio/fi.json", T / "itsearvio")   # the goal statements of Itsearvio (Finnish only, as the rest of this copy)
for p in [*(T / "lang").glob("*.json"), *(T / "content").iterdir()]:     # Finnish only: the test adds its own "en"
    if p.stem not in ("fi", "_gold"): shutil.rmtree(p) if p.is_dir() else p.unlink()
shutil.rmtree(T / "content/fi/units", ignore_errors=True)   # local-course units (FY9) need the registry, which this copy leaves out
ENV = {**os.environ, "FYSIIKKALABRA_ROOT": str(T)}


def run(script, *args):
    r = subprocess.run([sys.executable, str(T / "scripts" / script), *map(str, args)], capture_output=True, text=True, cwd=T, env=ENV, timeout=900)
    return r.returncode, r.stdout + r.stderr


fi_hash = run("reviews.py", "hash", LESSON)[1].strip()
code, out = run("check_i18n.py")
expect("one language: nothing to compare", code == 0 and "fi only" in out, out)
code, out = run("build.py")
fi_page = (T / "site" / f"{LESSON}.html").read_text()
site_page = re.sub(r'<details class="lang-menu">.*?</details>', "", (SRC / "site" / f"{LESSON}.html").read_text())  # the real site has languages
if "exercises: draft" in subprocess.run([sys.executable, str(SRC / "scripts/reviews.py"), "status", LESSON], capture_output=True, text=True, cwd=SRC).stdout:
    # an exercise set awaiting its reviews: the site keeps its last reviewed version from git, which this copy has no history for
    _ex = lambda h: re.sub(r'<section class="stage stage-practice" id="exercises".*?</section>', "", h, flags=re.S)
    fi_page, site_page = _ex(fi_page), _ex(site_page)
expect("one language: the build is the site CI built (site/ is not committed), without language links", code == 0 and fi_page == site_page and 'class="lang"' not in fi_page, out[-400:])

# a second language: lang/en.json and content/en/, nothing else
en = json.loads((T / "lang/fi.json").read_text())
en["format"].update(html_lang="en", og_locale="en_GB", decimal=".", language_name="English")
en["site"]["name"] = "Physics Lab"; en["lesson"]["check"] = "Check"
(T / "lang/en.json").write_text(json.dumps(en, ensure_ascii=False, indent=2) + "\n")
fi_dir = T / "content/fi/FY3" / LESSON; en_dir = T / "content/en/FY3" / LESSON
shutil.copytree(fi_dir, en_dir, ignore=shutil.ignore_patterns("review"))
_rows = next(l for l in json.loads((T / "curriculum.json").read_text())["FY3"]["lessons"] if l["id"] == LESSON).get("prior", [])   # the Pohjatiedot rows are translated in the translation's own meta.json (work queue 48, B 590)
if _rows:
    _meta = json.loads((en_dir / "meta.json").read_text()); _meta["prior"] = {r["to"]: r["use"] for r in _rows}
    (en_dir / "meta.json").write_text(json.dumps(_meta, ensure_ascii=False, indent=2) + "\n")
_ex = en_dir / "exercises/exercises.json"      # a translation writes a unit that is a word ("kertaa") in its language
_ex.write_text(_ex.read_text().replace('"kertaa"', '"times"'))
code, out = run("check_i18n.py")
expect("a language without courses.json or figure texts is incomplete", code == 1 and "courses.json: no title for FY3" in out and "figures.json has no translation" in out and "not translated yet" in out, out)

cur = json.loads((T / "curriculum.json").read_text())
(T / "content/en/courses.json").write_text(json.dumps({c: {"title": m["title"] + " (en)", "tavoitteet": m.get("tavoitteet", []),
    "lessons": {l["id"]: l["title"] for l in m.get("lessons", [])}} for c, m in cur.items() if not c.startswith("_")}, ensure_ascii=False, indent=1))
sys.path.insert(0, str(T / "scripts")); os.environ["FYSIIKKALABRA_ROOT"] = str(T)
import importlib.util, figlib
spec = importlib.util.spec_from_file_location("figs", T / "lessons/FY3" / LESSON / "figures.py"); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
figlib.set_language({"_": "_"}, "."); [fn() for fn in mod.FIGURES.values()]
(en_dir / "figures.json").write_text(json.dumps({t: t for t in figlib.MISSING}, ensure_ascii=False, indent=1))
code, out = run("figures.py", LESSON, "--lang", "en")
en_md = (en_dir / "lesson.md").read_text()
expect("figures.py --lang en writes the figures with the language's decimal sign", code == 0 and "{,}" not in "".join(re.findall(r"<svg\b.*?</svg>", en_md, re.S)) and (fi_dir / "lesson.md").read_text() == (SRC / "content/fi/FY3" / LESSON / "lesson.md").read_text(), out)
code, out = run("check_i18n.py")
expect("translated lesson, course titles and figure texts: complete", code == 0 and "en: 0 error(s)" in out, out)
OTHER = next(f.name for f in sorted((T / "content/fi/FY3").iterdir()) if (f / "meta.json").is_file() and f.name != LESSON)
code, out = run("check_i18n.py", "--lesson", LESSON)
expect("check_i18n.py --lesson: the lesson's translation passes (check_lesson.py's step; teacher 2026-11-17)", code == 0 and f"{LESSON}: en 0 error(s)" in out, out)
code, out = run("check_i18n.py", "--lesson", OTHER)
expect("check_i18n.py --lesson: a lesson with no translation is not an error", code == 0 and "no translation yet" in out, out)
expect("check_lesson.py runs check_i18n.py --lesson as its step i18n",
       '("i18n", [PY, SCRIPTS / "check_i18n.py", "--lesson", lid])' in (T / "scripts/check_lesson.py").read_text())

ex = json.loads((en_dir / "exercises/exercises.json").read_text()); ex["level1"][0]["answer"] += 1; (en_dir / "exercises/exercises.json").write_text(json.dumps(ex, ensure_ascii=False))
code, out = run("check_i18n.py")
expect("a translation that changes an answer is an error", code == 1 and "answer" in out and "differs from Finnish" in out, out)
ex["level1"][0]["answer"] -= 1; (en_dir / "exercises/exercises.json").write_text(json.dumps(ex, ensure_ascii=False))
md = (en_dir / "lesson.md").read_text(); m = re.search(r"(?<!\$)\$([^$\n]+?)\$(?!\$)", re.sub(r"<svg\b.*?</svg>", "", md, flags=re.S))
(en_dir / "lesson.md").write_text(md.replace(m.group(0), m.group(0)[:-1] + "+1$", 1))
code, out = run("check_i18n.py")
expect("a translation that changes a formula is an error", code == 1 and "lesson.md: formulas differ" in out, out)
code, out = run("check_i18n.py", "--lesson", LESSON)
expect("check_i18n.py --lesson fails on the lesson's own changed formula", code == 1 and f"en/FY3/{LESSON}/lesson.md: formulas differ" in out, out)
code, out = run("check_i18n.py", "--lesson", OTHER)
expect("check_i18n.py --lesson checks only that lesson's pages", code == 0 and "ERROR" not in out, out)
(en_dir / "lesson.md").write_text(md)
import check_i18n
expect("a chapter reference's title is a name, not a formula of the text",
       check_i18n.formulas("$E = Pt$ (luku *Teho*)") == check_i18n.formulas("$E = Pt$ (chapter *Power: $P = \\Delta E/\\Delta t$*)")
       == check_i18n.formulas("$E = Pt$ (chapter Power: $P = \\Delta E/\\Delta t$)") == ["E=Pt"])

# ke1-2: "mrd €" is a Finnish abbreviation, so a translation may write the unit in its own words
errs = []; check_i18n.same_data({"unit": "mrd €"}, {"unit": "bn €"}, "d", errs)
expect("a unit in mrd is a word a translation translates", errs == [], errs)

# 121.9: an experiment's one-word column name or option in lower case is a text, not an id
import translate_kit
data = {"names": {"tila": "vertailu", "m": "massa"}, "values": {"aine": {"al": "alumiini", "he": "helium"}}, "id": "koe", "x": {"var": "massa"}}
got = sorted(v for _, v in translate_kit.walk(data, translate_kit.TEXT_KEYS))
expect("translate_kit hands the one-word names and values to the translator", got == ["alumiini", "helium", "massa", "vertailu"], got)
def left(lang, b):
    errs = []; check_i18n.S2 = lang == "fi-easy"; check_i18n.same_data(data, b, "d", errs); check_i18n.S2 = False; return errs
en = {**data, "names": {"tila": "comparison", "m": "massa"}, "values": {"aine": {"al": "aluminium", "he": "helium"}}}
expect("check_i18n.py rejects a one-word name left in Finnish", len(left("en", en)) == 1 and "massa" in left("en", en)[0], left("en", en))
expect("an easy-Finnish version keeps its words", left("fi-easy", data) == [], left("fi-easy", data))

# reviews: the translation has its own hash and its own reports; the Finnish lesson is untouched
en_hash = run("reviews.py", "hash", LESSON)[1].strip()
expect("the Finnish hash does not change when a translation is added", en_hash == fi_hash, en_hash)
sys.path.insert(0, str(T / "scripts"))
import reviews, courses
h_en = reviews.content_hash(courses.find_lesson(LESSON, "en"))
expect("the translation has a hash of its own", h_en and h_en != fi_hash, h_en)
code, out = run("build.py")
expect("an unreviewed translation is not published", code == 0 and not (T / "site/en" / f"{LESSON}.html").exists() and (T / "site/en/index.html").is_file(), out[-400:])
for role in ("science", "pedagogy", "visual"):           # a new translation needs all three reviews
    (en_dir / "review").mkdir(exist_ok=True); (en_dir / "review" / f"{role}.md").write_text(f"VERDICT: PASS\nCONTENT-HASH: {h_en}\n\n## Blocking\nnone\n")
code, out = run("build.py")
page = (T / "site/en" / f"{LESSON}.html").read_text() if (T / "site/en" / f"{LESSON}.html").exists() else ""
expect("a reviewed translation is published at site/en/", code == 0 and page, out[-600:])
expect("the English page is in English", '<html lang="en"' in page and "Physics Lab" in page and ">Check<" in page, page[:400])
expect("its assets are the shared ones in site/", 'href="../site.css?v=' in page and 'src="../vendor/katex/katex.min.js"' in page and 'href="tietosuoja.html"' in page and 'rel="manifest" href="manifest.webmanifest"' in page and '../../../index.html' not in page
       and not re.search(r'(?:src|href)="(?!\.\./|https?:|#|[\w.-]+\.html|manifest\.webmanifest")', page), re.findall(r'(?:src|href)="[^"]*"', page)[:20])
expect("its lesson links stay in English", 'href="FY3.html"' in page and 'href="index.html"' in page)
expect("the numbers in the English page use a decimal point", re.search(r'data-answer="[\d.]+"', page) is not None and "{,}" not in "".join(re.findall(r"<svg\b.*?</svg>", page, re.S)))
fi_page = (T / "site" / f"{LESSON}.html").read_text()
expect("the pages link to each other's language", f'href="en/{LESSON}.html" hreflang="en"' in fi_page and f'href="../{LESSON}.html" hreflang="fi"' in page, re.findall(r'<a class="lang"[^>]*>[^<]*</a>', fi_page + page))
other = next(f.name for f in courses.lessons() if f.name != LESSON)
other_page = (T / "site" / f"{other}.html").read_text(); module = other.split("-")[0].upper()
expect("a page the other language lacks links to that language's module page, whose note says the page is not available (teacher 2026-10-29)",
       f'href="en/{module}.html#unavailable-{other}" hreflang="en"' in other_page and 'aria-describedby="lang-note-en"' in other_page
       and f'id="unavailable-{other}"' in (T / f"site/en/{module}.html").read_text())
expect("the English course page lists the translated lesson, the rest as coming", f'href="{LESSON}.html"' in (T / "site/en/FY3.html").read_text() and "(en)" in (T / "site/en/FY3.html").read_text())
ENV["CHECK_LAYOUT_NO_CLIPPED"] = "1"   # a temporary project: docs/clipped-formulas/<course>.tsv is not in it, and test_check_layout.py tests that check
code, out = run("check_layout.py", LESSON, "--site")  # the one translated lesson: the whole site took over the 900 s limit in CI
expect("the English pages pass the 360 px layout check", code == 0, "\n".join(l for l in out.splitlines() if not l.startswith("OK ")) or out[-600:])

shutil.rmtree(T, ignore_errors=True)
expect("the real project is untouched", snapshot() == REAL)
print("all i18n tests passed" if not failures else f"{len(failures)} failure(s): {', '.join(failures)}")
sys.exit(1 if failures else 0)
