"""Tests for the teacher's page "Ydinpolku ja työmäärä" (scripts/tyomaara.py, work queue 117.6, B 1201).
Run: python scripts/test_tyomaara.py [built site folder]"""
import json, pathlib, re, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ast, courses, tyomaara
_src = (courses.ROOT / "scripts/build.py").read_text()      # build.py's own core_ids, without running the build
_ns = {}; exec(ast.get_source_segment(_src, next(n for n in ast.parse(_src).body if getattr(n, "name", "") == "core_ids")), _ns)

passed = failed = 0
def check(name, ok, info=""):
    global passed, failed
    if ok: passed += 1
    else: failed += 1; print("FAIL", name, info)

def lesson(tmp, words, level1=3, level2=3, level3=2):
    d = pathlib.Path(tmp) / "fy9-9"; (d / "exercises").mkdir(parents=True)
    (d / "lesson.md").write_text(f"# T\n## Ydinajatus\n{'sana ' * words}\n## Esimerkki\n{'ohi ' * 500}\n")
    acts = [{"type": "hook", "stage": "herata", "text": "sana " * 120},
            {"type": "choice", "stage": "herata", "optional": True}, {"type": "choice", "stage": "herata"},
            {"type": "choice", "stage": "ennusta"}, {"type": "choice", "stage": "ennusta"},
            {"type": "experiment", "stage": "tutki"}, {"type": "experiment", "stage": "tutki"},
            {"type": "theory", "stage": "sovella"},
            {"type": "choice", "stage": "tarkista"}, {"type": "numeric", "stage": "tarkista"}, {"type": "explain", "stage": "tarkista", "optional": True}]
    (d / "inquiry.json").write_text(json.dumps({"activities": acts}))
    ex = {f"level{n}": [{"id": f"{n}-{i}"} for i in range(k)] for n, k in ((1, level1), (2, level2), (3, level3))}
    (d / "exercises/exercises.json").write_text(json.dumps(ex))
    return d

with tempfile.TemporaryDirectory() as tmp:
    e = tyomaara.estimate(lesson(tmp, 1200), _ns["core_ids"])
    # hook 120 words 1 + pre-task 2 + 2 predictions 4 + one investigation 8 + theory 1200 words 10 + example 5 + 2x3 + 2x5 + 2 checks 4 = 50
    check("the core tasks are the first two of levels 1 and 2", (e["core"], e["other"]) == (4, 4), e)
    check("the estimate is the parts' sum, rounded to 5 minutes", e["minutes"] == 50, e)
with tempfile.TemporaryDirectory() as tmp:
    e = tyomaara.estimate(lesson(tmp, 1200 + 360), _ns["core_ids"])       # 3 more minutes: 53 -> 55
    check("53 minutes are shown as 55", e["minutes"] == 55, e)

body = tyomaara.body([("FY1", "Fysiikka", [("fy1-1.html", "Luku yksi", {"core": 4, "other": 19, "minutes": 50})])])
check("the approved title, lead and columns", all(x in body for x in ["<h1>Ydinpolku ja työmäärä</h1>",
      "Aika on esimerkkirajaus, ei määräys: ryhmät etenevät eri tahtiin.", ">Luku<", ">Ydin&shy;<span class=\"nw\">tehtävät</span><", ">Muut <span class=\"nw\">tehtävät</span><", ">Arvio (min)<"]), body)
check("every table's number columns have the same widths", body.count('<table class="tyomaara">') == 1, body)
check("a row links to its chapter", '<a href="fy1-1.html">Luku yksi</a>' in body and ">19<" in body and ">50<" in body, body)

site = pathlib.Path(sys.argv[1] if sys.argv[1:] else courses.ROOT / "preview")
page = site / tyomaara.PAGE
if (site / "tyokalut.html").is_file():
    check("the build writes the page", page.is_file(), page)
    if page.is_file():
        h = page.read_text()
        check("its chapters link to pages that exist", all((site / a).is_file() for a in re.findall(r'<th[^>]*><a href="([^"#]+\.html)"', h)) and "fy1-1.html" in h and "ke/ke1-3.html" in h)
    check("the teacher page links it", f'href="{tyomaara.PAGE}"' in (site / "tyokalut.html").read_text())
    check("only the teacher page links it", not [p.name for p in site.glob("*.html") if p.name not in ("tyokalut.html", tyomaara.PAGE) and f'href="{tyomaara.PAGE}"' in p.read_text()])
    check("no page in another language (the texts are approved in Finnish)", not (site / "en" / tyomaara.PAGE).exists()
          and f'href="{tyomaara.PAGE}"' not in (site / "en/tyokalut.html").read_text())
    for lang in ("en", "fi-easy"):
        if not (site / lang / "index.html").is_file(): continue
        link = f'href="{lang}/index.html#unavailable-tyomaara"'
        check(f"its {lang} link leads to the note on that front page", link in page.read_text() and 'id="unavailable-tyomaara"' in (site / lang / "index.html").read_text())

print(f"test_tyomaara: {passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
