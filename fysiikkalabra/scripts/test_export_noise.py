"""Tests of the experiment export (work queue 52.1; templates/inquiry.js part 3c, scripts/export_noise.py, scripts/inquiry.py `export`).
Usage: python scripts/test_export_noise.py

1. No browser: the golden values of the plan (docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md 7.3) from the Python mirror;
   the file's form (header `h (m),p (kPa)`, decimal point, no meta row, LF, trailing newline); validation of `export`; the rendered
   button (one icon, `exp_csv` as its name, no data-export without `export`, the general CSV of 111.5 then).
2. Browser, on a copy of fy3-4 with an `exp-3` that has an `export` (the real lesson gets its own in 52.2): the button is off until a row
   exists, a click downloads `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv` whose content equals the Python mirror's, the file name follows
   the page's language, a table without scatter is named `…-simuloitu.csv`, and `window.flExport.noise` equals the Python value for EVERY
   state of the lesson (41 depths x 121 densities) and every deviation is within 2 sigma.
3. The task works for every student: a straight line fitted to 20 000 random subsets (at least 5 depths, spread at least 10 m, any density)
   gives the density within the task's 4 % tolerance."""
import copy, json, os, pathlib, random, shutil, subprocess, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import export_noise as X, inquiry
ROOT = pathlib.Path(__file__).resolve().parents[1]
PY = sys.executable
passed = failed = 0


def check(name, cond, detail=""):
    global passed, failed
    passed += bool(cond); failed += not cond
    print(("ok   " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))


P0, G = 101.0, 9.81
COLS = [{"key": "h", "name": "h", "unit": "m", "decimals": 1}, {"key": "pTotal", "name": "p", "unit": "kPa", "decimals": 1, "noise": 1.0}]
true_p = lambda rho, h: P0 + rho * G * h / 1000

# 1. golden values and the file form
gold = {4: "151.7", 8: "196.8", 12: "246.6", 16: "296.2", 20: "345.3"}
rows = [{"vary": h, "pTotal": true_p(1240, h)} for h in gold]
got = {h: X.fmt(X.noisy(true_p(1240, h), 1.0, X.key_of("fy3-4", "exp-3", "pTotal", {"rho": 1240}, "h", h)), 1) for h in gold}
check("golden: the plan's five scattered pressures (rho = 1240)", got == gold, str(got))
txt = X.csv_text("fy3-4", "exp-3", COLS, {"rho": 1240}, "h", rows)
check("file: the form the teacher tried (header 'h (m),p (kPa)', decimal point, LF, no meta row)",
      txt == "h (m),p (kPa)\n4,151.7\n8,196.8\n12,246.6\n16,296.2\n20,345.3\n", repr(txt))
check("file: exact values without noise are written exactly", X.csv_text("p", "e", [COLS[0], {**COLS[1], "noise": 0}], {}, "h", [{"vary": 2.5, "pTotal": 125.64}]) == "h (m),p (kPa)\n2.5,125.6\n")
holes = [{"vary": 4, "pTotal": 150.0}, {"vary": 8, "pTotal": None}, {"vary": 12}, {"vary": 16, "pTotal": float("nan")}]
plain_cols = [COLS[0], {**COLS[1], "noise": 0}]
check("file: a row without a number in every column is left out, never written as 0, NaN or an empty line",
      X.csv_text("p", "e", plain_cols, {}, "h", holes) == "h (m),p (kPa)\n4,150\n", repr(X.csv_text("p", "e", plain_cols, {}, "h", holes)))
check("fmt: half up like toFixed, no minus zero, no trailing zeros", X.fmt(0.25, 1) == "0.3" and X.fmt(-0.04, 1) == "0" and X.fmt(12.0, 1) == "12" and X.fmt(7.35, 2) == "7.35")
check("name: page, experiment number and the scatter tag", X.filename("fy3-4", 3, True, ("simuloitu", "simuloitu-hajonta")) == "ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv"
      and X.filename("fy3-4", 3, False, ("simulated", "simulated-scatter")) == "ruukkilabra-fy3-4-koe3-simulated.csv")

# validation and markup
folder = ROOT / "content/fi/FY3/fy3-4"
good = json.loads((folder / "inquiry.json").read_text())
lesson_md = (folder / "lesson.md").read_text()
EXP = {"columns": COLS}


def exp3():
    a = copy.deepcopy(next(x for x in good["activities"] if x["id"] == "exp-1"))
    for k in ("question", "predict", "units", "names"): a.pop(k, None)
    a.update({"id": "exp-3", "title": "Lisätutkimus: nesteen tiheys sovituksesta", "initial": {"h": 4, "rho": 1240}, "locked": ["rho"], "vary": "h",
              "measure": [{"key": "pTotal", "label": "p (kPa)"}], "min": 5, "optional": True, "export": copy.deepcopy(EXP)})
    return a


def with_exp3(mut=None):
    d = copy.deepcopy(good); a = exp3()
    if mut: mut(a)
    d["activities"] = [x for x in d["activities"] if x["id"] != "exp-3"]   # the lesson has its own exp-3 now; the test's one takes its place
    i = next(i for i, x in enumerate(d["activities"]) if x["id"] == "exp-2")
    d["activities"].insert(i + 1, a)
    return d


errs = lambda mut: [e for e in inquiry.validate(folder, with_exp3(mut), lesson_md) if "export" in e]
check("validate: a good export has no error", errs(None) == [], str(errs(None)))
check("validate: the first column is the varied parameter", errs(lambda a: a["export"]["columns"].reverse()) != [])
check("validate: a column must be a measured key", errs(lambda a: a["export"]["columns"].append({"key": "rho", "name": "r", "unit": "x", "decimals": 1})) != [])
check("validate: no comma, quote, LaTeX or non-ASCII in a header", all(errs(lambda a, v=v: a["export"]["columns"][1].__setitem__("unit", v)) != [] for v in ("m/s²", "a,b", '"x"', "$m$")))
check("validate: noise is a number >= 0 and not on the varied column", errs(lambda a: a["export"]["columns"][1].__setitem__("noise", -1)) != []
      and errs(lambda a: a["export"]["columns"][0].__setitem__("noise", 1)) != [] and errs(lambda a: a["export"]["columns"][1].__setitem__("noise", True)) != [])
check("validate: decimals 0-6 and every field present", errs(lambda a: a["export"]["columns"][1].__setitem__("decimals", 9)) != [] and errs(lambda a: a["export"]["columns"][1].pop("unit")) != []
      and errs(lambda a: a["export"].__setitem__("columns", [])) != [])
html = inquiry.experiment_html(exp3(), lambda t: f"<p>{t}</p>", "fy3-4")
plain = inquiry.experiment_html({k: v for k, v in exp3().items() if k != "export"}, lambda t: f"<p>{t}</p>", "fy3-4")
check("markup: one disabled icon button named by exp_csv, the columns in data-export, no visible text",
      html.count('class="exp-export exp-icon"') == 1 and 'aria-label="Lataa CSV"' in html and "disabled><svg" in html.split('class="exp-export exp-icon"')[1] and "data-export='" in html
      and "</svg></button>" in html.split('class="exp-export exp-icon"')[1])
check("markup: an experiment without export has the button and no data-export (111.5: the general CSV)", plain.count('class="exp-export exp-icon"') == 1 and "data-export" not in plain)

# 2. the page
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _browser import launch
with tempfile.TemporaryDirectory() as tmp:
    troot = pathlib.Path(tmp)
    for n in ("templates", "lang", "yo", "curriculum.json", "competencies.json", "glossary.json"):
        src = ROOT / n
        if src.is_dir(): shutil.copytree(src, troot / n)
        elif src.exists(): shutil.copy(src, troot / n)
    shutil.copytree(folder, troot / "content/fi/FY3/fy3-4", ignore=shutil.ignore_patterns("review", "packet-*"))
    shutil.copytree(ROOT / "lessons/FY3/fy3-4", troot / "lessons/FY3/fy3-4", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / "assets/pics", troot / "assets/pics")   # every build draws all courses' routine pages and their pictures
    (troot / "content/fi/FY3/fy3-4/inquiry.json").write_text(json.dumps(with_exp3(), ensure_ascii=False))
    env = {**os.environ, "FYSIIKKALABRA_ROOT": tmp}
    r = subprocess.run([PY, ROOT / "scripts/build.py", "fy3-4"], capture_output=True, text=True, cwd=ROOT, env=env)
    check("page: the copy of fy3-4 with exp-3 builds", r.returncode == 0, (r.stdout + r.stderr)[-400:])
    url = (troot / "preview/fy3-4.html").as_uri()
    with sync_playwright() as pw:
        b = launch(pw)
        ctx = b.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True)
        pg = ctx.new_page(); errors = []; pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(url); pg.evaluate("try { localStorage.clear() } catch (e) {}"); pg.goto(url)
        pg.wait_for_function("window.simState && window.simAdapter && window.flExport", timeout=6000); pg.wait_for_timeout(300)
        pg.evaluate("document.querySelectorAll('details').forEach((d) => { d.open = true; })")
        ex = pg.locator("#exp-3"); btn = ex.locator(".exp-export")
        check("page: the button is there and off before any measurement", btn.count() == 1 and btn.is_disabled())
        check("page: the icon is 40 px and has no text", btn.bounding_box()["width"] >= 40 and btn.inner_text().strip() == "")
        for width in (390, 360):
            pg.set_viewport_size({"width": width, "height": 900}); pg.wait_for_timeout(300)
            tops = ex.locator(".exp-controls button").evaluate_all("(bs) => bs.map((b) => Math.round(b.getBoundingClientRect().top))")
            check(f"page: the five buttons share one row at {width} px", len(tops) == 5 and len(set(tops)) == 1, str(tops))
        pg.set_viewport_size({"width": 1280, "height": 900}); pg.wait_for_timeout(300)
        ex.locator(".exp-start").click()
        for h in (4, 8, 12, 16, 20):
            pg.evaluate(f"window.simAdapter.set({{ h: {h} }})"); ex.locator(".exp-record").click()
        check("page: five rows recorded, the button on", ex.locator("tbody tr").count() == 5 and btn.is_enabled())
        with pg.expect_download() as dl: btn.click()
        d = dl.value
        body = pathlib.Path(d.path()).read_bytes().decode("utf-8")
        check("download: named after the page, the experiment's number and the scatter", d.suggested_filename == "ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv", d.suggested_filename)
        check("download: the file is the Python mirror's, as the plan's model answer", body == "h (m),p (kPa)\n4,151.7\n8,196.8\n12,246.6\n16,296.2\n20,345.3\n", repr(body))
        check("download: the icon shows a tick for a moment, the name stays", btn.get_attribute("data-done") == "1" and btn.get_attribute("aria-label") == "Lataa CSV")
        pg.wait_for_timeout(1800)
        check("download: the icon is back", btn.get_attribute("data-done") is None)
        # every state: the page's scatter = the mirror's
        allk = [(h / 2, rho) for h in range(0, 41) for rho in range(700, 1301, 5)]
        keys = [X.key_of("fy3-4", "exp-3", "pTotal", {"rho": rho}, "h", h) for h, rho in allk]
        js = pg.evaluate("(ks) => ks.map((k) => window.flExport.noise(k, 1))", keys)
        bad = [(k, a, X.noisy(0, 1.0, k)) for k, a in zip(keys, js) if abs(a - X.noisy(0, 1.0, k)) > 1e-9]
        check(f"every state: window.flExport.noise equals the mirror for all {len(keys)} points", not bad, str(bad[:3]))
        check("every state: no deviation over 2 sigma", max(abs(a) for a in js) <= 2.0 + 1e-12)
        pairs = [(true_p(rho, h) + X.noisy(0, 1.0, k), 1) for (h, rho), k in zip(allk, keys)]
        shown = pg.evaluate("(ps) => ps.map(([x, d]) => window.flExport.num(x, d))", pairs)
        check("every state: the page writes every number as the mirror does", all(s == X.fmt(x, 1) for s, (x, _) in zip(shown, pairs)))
        same = pg.evaluate("(c) => window.flExport.csv('p', 'e', c, {}, 'h', [{vary: 4, pTotal: 150}, {vary: 8, pTotal: null}, {vary: 12}, {vary: 16, pTotal: NaN}, {vary: 20, pTotal: ''}])", plain_cols)
        check("file: the page leaves out a row without a number too", same == "h (m),p (kPa)\n4,150\n", repr(same))
        # the language of the tag
        check("page: no script error", not errors, str(errors[:2]))
        b.close()
    # the English page's tag
    r = r_build = r
    en_pages = [p for p in (troot / "preview").rglob("fy3-4.html") if "en" in p.parts]
    if en_pages:
        with sync_playwright() as pw:
            b = launch(pw); ctx = b.new_context(accept_downloads=True); pg = ctx.new_page()
            pg.goto(en_pages[0].as_uri()); pg.wait_for_function("window.simState && window.simAdapter", timeout=6000)
            pg.evaluate("document.querySelectorAll('details').forEach((d) => { d.open = true; })")
            ex = pg.locator("#exp-3"); ex.locator(".exp-start").click(); pg.evaluate("window.simAdapter.set({ h: 4 })"); ex.locator(".exp-record").click()
            with pg.expect_download() as dl: ex.locator(".exp-export").click()
            check("English page: the file name carries the English tag", dl.value.suggested_filename == "ruukkilabra-fy3-4-koe3-simulated-scatter.csv", dl.value.suggested_filename)
            b.close()
    else:
        print("note: no English page built here; the tag is checked by the lang files below")

# the tags in all three lang files, and a table without scatter
for lang, tags in (("fi", ("simuloitu", "simuloitu-hajonta")), ("fi-easy", ("simuloitu", "simuloitu-hajonta")), ("en", ("simulated", "simulated-scatter"))):
    js = json.loads((ROOT / "lang" / f"{lang}.json").read_text())["js"]
    check(f"lang {lang}: export_tag and export_tag_noise", (js.get("export_tag"), js.get("export_tag_noise")) == tags, str((js.get("export_tag"), js.get("export_tag_noise"))))
check("a table without scatter is named …-simuloitu.csv", X.filename("fy3-4", 1, any(c.get("noise") and c["key"] != "h" for c in [COLS[0], {**COLS[1], "noise": 0}]), ("simuloitu", "simuloitu-hajonta")) == "ruukkilabra-fy3-4-koe1-simuloitu.csv")

# 3. every student can solve it: a fitted line on random subsets
rng = random.Random(52)
worst = 0.0
depths = [h / 2 for h in range(0, 41)]
for _ in range(20000):
    rho = rng.choice(range(700, 1301, 5)); n = rng.randint(5, 12)
    hs = sorted(rng.sample(depths, n))
    if hs[-1] - hs[0] < 10: continue
    ps = [float(X.fmt(true_p(rho, h) + X.noisy(0, 1.0, X.key_of("fy3-4", "exp-3", "pTotal", {"rho": rho}, "h", h)), 1)) for h in hs]
    mh, mp = sum(hs) / n, sum(ps) / n
    slope = sum((h - mh) * (p - mp) for h, p in zip(hs, ps)) / sum((h - mh) ** 2 for h in hs)
    worst = max(worst, abs(slope * 1000 / G - rho) / rho)
check(f"fit: 20 000 random subsets give the density within 4 % (worst {worst:.1%})", worst <= 0.04, f"{worst:.3f}")

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
