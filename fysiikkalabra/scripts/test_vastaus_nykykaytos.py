"""Regression tests of the answer check as it is today (work queue 88.1a, 2026-12-13). Nothing here changes the check.
Usage: python scripts/test_vastaus_nykykaytos.py           run the checks
       python scripts/test_vastaus_nykykaytos.py --write   rewrite the observed columns of the table (only 88.1b may do this, with a reason)

The golden table `scripts/vastaus_nykykaytos.tsv` holds one row per typed answer: the typed text (JSON, so thin and no-break spaces
stay visible), the model answer, tolerance, unit, step and `exact` of the task, and what templates/virhe.js `flParse` and `flJudge`
do with it today: the number read (or null), the state ok | close | no | null (not a number) and the common mistake named.
Rows where the typed unit disagrees with the task's unit, judged by the proposed unit table of scripts/yksikot.py, are marked in the
`flag` column: `vaara-hyvaksynta` (the check accepts a wrong unit: 22,5 kg for 22,5 m) or `vaara-hylkays` (the check rejects a
correct answer written in another unit: 2250 cm for 22,5 m). Both are the CURRENT behaviour and change in 88.1b; this test fixes
them as they are so that 88.1b's change is a visible, reviewed diff of the table.

Three layers: (1) the table, run through flParse/flJudge in Node (no browser); (2) the same rows through a lesson page's answer
form in a browser (templates/lesson.js on a small page, so the page's own wiring and output state are covered); (3) a page built by
build.py (preview/<lesson>.html), a small sample of rows of its real tasks. Exit status 1 on any failure."""
import json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import yksikot

TABLE = ROOT / "scripts" / "vastaus_nykykaytos.tsv"
HEAD = ["typed", "answer", "tol", "unit", "step", "exact", "parse", "state", "mistake", "flag"]
NODE = r"""
const vm = require('vm'), fs = require('fs');
const rows = JSON.parse(fs.readFileSync(0, 'utf8'));
const ctx = { window: {} }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8'), ctx);
const w = ctx.window;
console.log(JSON.stringify(rows.map(([t, a, tol, u, st, ex]) => {
  const p = w.flParse(t), j = w.flJudge(t, a, tol, u, st, ex);
  return [Number.isFinite(p) ? p : null, j ? j.state : null, j ? j.mistake : null];
})));
"""
fails = 0


def expect(name, ok, detail=""):
    global fails
    if not ok:
        print("FAIL " + name + f"\n     {detail}")
    fails += not ok


def load():
    rows = []
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        c = line.split("\t")
        rows.append({"typed": json.loads(c[0]), "answer": float(c[1]), "tol": float(c[2]), "unit": json.loads(c[3]), "step": float(c[4]),
                     "exact": int(c[5]), "parse": json.loads(c[6]), "state": json.loads(c[7]), "mistake": json.loads(c[8]), "flag": c[9]})
    return rows


def run_node(rows):
    r = subprocess.run(["node", "-e", NODE, str(ROOT / "templates" / "virhe.js")], input=json.dumps(
        [[x["typed"], x["answer"], x["tol"], x["unit"], x["step"], bool(x["exact"])] for x in rows]), capture_output=True, text=True)
    if r.returncode:
        sys.exit("node failed: " + r.stderr[-400:])
    return json.loads(r.stdout)


def split_unit(typed):
    """number and the unit written after it, by the same reading as flParse; None when no unit follows (python mirror, only for the flag)."""
    m = re.match(r"^\s*(?:[^\d+\-−–.,=≈]*[=≈]\s*)?[+\-−–]?\s*[\d.,]+(?:\s*(?:[eE]\s*[+\-−]?\d+|[·⋅×xX*]\s*10\s*\^\s*\{?\s*[+\-−]?\d+\s*\}?))?\s*(.*)$", typed.replace(" ", " ").replace(" ", " "))
    return (m.group(1).strip() or None) if m else None


def flag_of(x, state):
    """vaara-hyvaksynta / vaara-hylkays by the proposed unit table; '' when the typed unit agrees, is missing, or either side is not read."""
    tu = split_unit(x["typed"])
    if not tu or not x["unit"] or x["exact"]:
        return ""
    k1, d1, f1 = yksikot.parse_unit(tu)
    k2, d2, f2 = yksikot.parse_unit(x["unit"])
    if k1 not in ("si", "power10") or k2 not in ("si", "power10"):
        return ""
    if d1 != d2:
        return "vaara-hyvaksynta" if state in ("ok", "close") else ""
    if abs(f1 / f2 - 1) > 1e-9:
        # the same quantity in another prefix or unit: a bare-number match is a wrong accept (22,5 km), a converted value a wrong reject (2250 cm)
        return "vaara-hyvaksynta" if state in ("ok", "close") else "vaara-hylkays"
    return ""


def table_layer():
    rows = load()
    got = run_node(rows)
    for x, (p, s, m) in zip(rows, got):
        want = (x["parse"], x["state"], x["mistake"])
        same = (p is None and want[0] is None or p is not None and want[0] is not None and abs(p - want[0]) <= 1e-12 * max(1, abs(p))) and (s, m) == want[1:]
        expect(f"table {x['typed']!r} for {x['answer']:g} {x['unit']}", same, f"today {(p, s, m)}, table {want}")
        expect(f"flag {x['typed']!r} for {x['answer']:g} {x['unit']}", flag_of(x, x["state"]) == x["flag"], f"{flag_of(x, x['state'])!r} vs {x['flag']!r}")
    flags = [x["flag"] for x in rows]
    expect("the table has the documented wrong accepts", flags.count("vaara-hyvaksynta") >= 10, str(flags.count("vaara-hyvaksynta")))
    expect("the table has the documented wrong rejects", flags.count("vaara-hylkays") >= 10, str(flags.count("vaara-hylkays")))
    states = {x["state"] for x in rows}
    expect("the table covers ok, close, no and not-a-number", states >= {"ok", "close", "no", None}, str(states))
    return rows


def table_of_units():
    """the proposed unit table reads the units the plan names, and not the counts (scripts/yksikot.py)."""
    for u, dim, fac in [("m", (1, 0, 0, 0, 0, 0, 0, 0), 1), ("kWh", (2, 1, -2, 0, 0, 0, 0, 0), 3.6e6), ("cm", (1, 0, 0, 0, 0, 0, 0, 0), 0.01), ("J/(kg·K)", (2, 0, -2, 0, -1, 0, 0, 0), 1)]:
        k, d, f = yksikot.parse_unit(u)
        expect(f"unit table reads {u}", k == "si" and d == dim and abs(f / fac - 1) < 1e-9, f"{k} {d} {f}")
    for u in ("kertaa", "kpl", "€", "dB", ""):
        expect(f"unit table does not read {u!r}", yksikot.parse_unit(u)[0] in ("unparsed", "empty"))
    ex, _ = yksikot.collect()
    expect("217 distinct unit strings in the numeric tasks", len(ex) == 217, str(len(ex)))


def write():
    old = load()
    rows = []
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            c = line.split("\t")
            rows.append({"typed": json.loads(c[0]), "answer": float(c[1]), "tol": float(c[2]), "unit": json.loads(c[3]), "step": float(c[4]), "exact": int(c[5])})
    got = run_node(rows)
    lines = ["# " + "\t".join(HEAD), "# 88.1a: today's behaviour of flParse/flJudge (templates/virhe.js); a `flag` row is current behaviour that changes in 88.1b"]
    for x, (p, s, m) in zip(rows, got):
        x["state"] = s
        lines.append("\t".join([json.dumps(x["typed"], ensure_ascii=False), f"{x['answer']:g}", f"{x['tol']:g}", json.dumps(x["unit"], ensure_ascii=False), f"{x['step']:g}",
                                str(x["exact"]), json.dumps(p), json.dumps(s), json.dumps(m, ensure_ascii=False), flag_of(x, s)]))
    TABLE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(rows)} rows")


def browser_layer(rows):
    from _browser import launch
    from playwright.sync_api import sync_playwright
    sample = rows[::3]
    js = (ROOT / "templates" / "lesson.js").read_text(encoding="utf-8")
    virhe = (ROOT / "templates" / "virhe.js").read_text(encoding="utf-8")
    forms = "".join(f'<form class="check" id="f{i}" data-answer="{x["answer"]!r}" data-tol="{x["tol"]}" data-step="{x["step"]:g}" data-unit="{x["unit"]}"'
                    f'{" data-exact=1" if x["exact"] else ""} novalidate><input type="text"><button>Tarkista</button><output></output></form>' for i, x in enumerate(sample))
    page = ('<!doctype html><html lang="fi"><head><meta charset="utf-8"></head><body><main><script type="application/json" id="fl-strings">'
            + json.dumps({"js": {k: k for k in ("correct", "check_near", "check_number", "check_retry", "check_give_up", "check_magnitude", "check_mistake_sign",
                                                 "check_mistake_magnitude", "check_mistake_time", "check_mistake_kelvin")}}) + "</script>" + forms + "</main></body></html>")
    with sync_playwright() as pw:
        b = launch(pw); pg = b.new_page(); errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.route("https://test.invalid/p.html", lambda r: r.fulfill(status=200, content_type="text/html", body=page))
        pg.route("https://test.invalid/lesson.js", lambda r: r.fulfill(status=200, content_type="text/javascript", body=js))
        pg.route("https://test.invalid/virhe.js", lambda r: r.fulfill(status=200, content_type="text/javascript", body=virhe))
        pg.goto("https://test.invalid/p.html"); pg.add_script_tag(url="https://test.invalid/virhe.js"); pg.add_script_tag(url="https://test.invalid/lesson.js")
        expect("lesson.js loads without errors", not errors, "; ".join(errors))
        for i, x in enumerate(sample):
            pg.fill(f"#f{i} input", x["typed"]); pg.click(f"#f{i} button")
            got = pg.eval_on_selector(f"#f{i} output", "(o) => o.dataset.state || null")
            want = x["state"] if x["state"] in ("ok", "close", "no") else None
            expect(f"page form {x['typed']!r} for {x['answer']:g} {x['unit']}", got == want or (want is None and got in (None, "hint")), f"page {got}, table {want}")
        b.close()


def built_page_layer():
    """A page built by build.py: the real task fy4-2-L1-07 (answer 22,5 m). The page is built here when preview/ has no copy."""
    from _browser import launch
    from playwright.sync_api import sync_playwright
    html = ROOT / "preview" / "fy4-2.html"
    if not html.exists():
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "fy4-2"], capture_output=True, text=True, cwd=ROOT)
        expect("fy4-2 builds", r.returncode == 0, (r.stdout + r.stderr)[-300:])
    if not html.exists():
        return
    src = html.read_text(encoding="utf-8")
    expect("the built page has the task fy4-2-L1-07", "fy4-2-L1-07" in src)
    # (typed, state today): the documented current behaviour; the rows marked 88.1b change there
    cases = [("22,5", "ok"), ("22.5", "ok"), ("22,5 m", "ok"), ("22.5 kg", "ok"), ("22.5 km", "ok"), ("22.5 s", "ok"), ("2250 cm", "no"), ("22,5 banaania", "ok"), ("23", "close"), ("20", "no")]
    with sync_playwright() as pw:
        b = launch(pw); pg = b.new_page(); errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(html.as_uri() + "?ratkaisut=1")
        expect("the built page loads without errors", not errors, "; ".join(errors))
        sel = "li[id='fy4-2-L1-07'] form.check"
        expect("the task's answer form is found on the built page", pg.locator(sel).count() == 1, f"{pg.locator(sel).count()} forms")
        if pg.locator(sel).count() == 1:
            expect("the built form carries the model answer 22,5 and unit m", pg.get_attribute(sel, "data-answer") in ("22.5", "22,5") and pg.get_attribute(sel, "data-unit") in ("m", None, ""), str(pg.evaluate(f"(s) => document.querySelector(s).dataset", sel)))
            for typed, want in cases:
                pg.fill(f"{sel} input[type=text]", typed); pg.click(f"{sel} button")
                got = pg.eval_on_selector(f"{sel} output", "(o) => o.dataset.state || null")
                expect(f"built page: {typed!r} is {want} today (88.1b changes the unit rows)", got == want, f"got {got}")
        b.close()


def main():
    if "--write" in sys.argv:
        return write()
    rows = table_layer()
    table_of_units()
    browser_layer(rows)
    if "--no-built" not in sys.argv:
        built_page_layer()
    print("ok" if not fails else f"{fails} failure(s)")
    sys.exit(1 if fails else 0)


main()
