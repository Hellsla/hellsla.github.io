"""Regression tests of the answer check (work queue 88.1a, 2026-12-13; updated by 88.1b, the unit check). 
Usage: python scripts/test_vastaus_nykykaytos.py           run the checks
       python scripts/test_vastaus_nykykaytos.py --write   rewrite the observed columns of the table (a change of the check's behaviour only, with a reason)

The golden table `scripts/vastaus_nykykaytos.tsv` holds one row per typed answer: the typed text (JSON, so thin and no-break spaces
stay visible), the model answer, tolerance, unit, step and `exact` of the task, and what templates/virhe.js `flParse` and `flJudge`
do with it: the number read (or null), the state ok | close | no | hint | null (not a number) and the mistake named (sign, magnitude, time,
kelvin; since 88.1b also unit and dim). Nothing that was accepted as a bare number changed in 88.1b: every row without a unit after the
number is identical to the 88.1a table (`git diff` of the TSV shows exactly the rows with a unit).
The `flag` column is the unit case the row belongs to, worked out independently of virhe.js by this file from scripts/yksikot.py:
'' (no unit typed, or the task's unit is not read: judged as the bare number, the safety valve), same (the typed unit is the task's),
conv (the same quantity in another prefix or unit: the value is converted, then judged), dim (another quantity: wrong, mistake dim),
unknown (a unit the table does not read: no attempt, state hint) and kelvin (Celsius against kelvin). The test fails when virhe.js
disagrees with that reading: a wrong unit that is accepted (22,5 kg for 22,5 m) or a right answer in another unit that is rejected (2250 cm).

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
    inv = re.match(r"^.*\d[.,]?\s+(1\s*/\s*\(?\s*(?:[^\W\d_]|°).*)$", typed)
    if inv:
        return inv.group(1).strip().rstrip(".").strip()
    m = re.match(r"^\s*(?:[^\d+\-−–.,=≈]*[=≈]\s*)?[+\-−–]?\s*[\d.,]+(?:\s*(?:[eE]\s*[+\-−]?\d+|(?:[·⋅×xX*]|\\cdot|\\times)\s*10\s*\^\s*\{?\s*[+\-−]?\d+\s*\}?))?\s*(.*)$", re.sub(r"(\d)[ \u00a0\u2009\u202f]+(?=\d)", r"\1", typed.replace("\u00a0", " ").replace("\u2009", " ").replace("\u202f", " ")))
    return (m.group(1).strip().rstrip(".").strip() or None) if m else None


def flag_of(x):
    """the unit case of a row, from the proposed unit table of yksikot.py and not from virhe.js (see the docstring)."""
    tu = split_unit(x["typed"])
    if not tu or not x["unit"] or (not re.match(r"1\s*/\s*\(?\s*(?:[^\W\d_]|°)", tu) and re.match(r"[\d.,/:*·⋅×^+\-=⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹]", tu)):   # no unit, or what follows is not a unit (2/3, 2,5,3): not one number
        return ""
    k2, d2, f2 = yksikot.parse_unit(x["unit"])
    if k2 not in ("si", "offset"):
        return ""
    k1, d1, f1 = yksikot.parse_unit(tu) if not (k2 == "offset" and tu in ("C", "oC", "ºC")) else ("offset", d2, 1.0)
    if k1 not in ("si", "offset"):
        return "unknown"
    if d1 != d2:
        return "dim"
    if (k1 == "offset") != (k2 == "offset"):
        return "kelvin"
    return "same" if abs(f1 / f2 - 1) <= 1e-9 else "conv"


def expect_row(x, p, st, m):
    """what flag_of says the judge must do, against what virhe.js did: the independent check of 88.1b."""
    flag, what = flag_of(x), f"{x['typed']!r} for {x['answer']:g} {x['unit']}"
    if flag == "dim":
        expect(f"dim {what}", (st, m) == ("no", "dim"), f"{(st, m)}")
    elif flag == "kelvin":
        expect(f"kelvin {what}", (st, m) == ("no", "kelvin"), f"{(st, m)}")
    elif flag == "unknown":
        expect(f"unknown unit {what}", st == "hint", f"{(st, m)}")
    elif flag in ("same", "conv"):
        k2, d2, f2 = yksikot.parse_unit(x["unit"])
        tu = split_unit(x["typed"])
        k1, d1, f1 = ("offset", d2, 1.0) if k2 == "offset" and tu in ("C", "oC", "ºC") else yksikot.parse_unit(tu)
        if f1 is None or f2 is None or p is None:
            expect(f"mirror reads {what}", False, f"typed unit {split_unit(x['typed'])!r} -> {k1}; task unit {x['unit']!r} -> {k2}")
            return
        conv = p * f1 / f2
        ans = x["answer"]
        accept = max(0.02 * abs(ans), x["tol"] * abs(ans), x["step"] / 2) if ans != 0 else max(x["tol"], x["step"] / 2)
        if x["exact"]:
            accept = 1e-9 * max(1, abs(ans))
        right = abs(conv - ans) <= accept * (1 + 1e-9)
        expect(f"converted {what}", (st == "ok") == right, f"{(st, m)}, converted {conv:g}")
        if flag == "conv" and st == "no" and abs(p - ans) <= accept * (1 + 1e-9):
            expect(f"wrong unit {what}", m == "unit", f"{(st, m)}")
    else:
        expect(f"bare {what}", st != "hint" or p is None, f"{(st, m)}")


def table_layer():
    rows = load()
    got = run_node(rows)
    for x, (p, s, m) in zip(rows, got):
        want = (x["parse"], x["state"], x["mistake"])
        same = (p is None and want[0] is None or p is not None and want[0] is not None and abs(p - want[0]) <= 1e-12 * max(1, abs(p))) and (s, m) == want[1:]
        expect(f"table {x['typed']!r} for {x['answer']:g} {x['unit']}", same, f"today {(p, s, m)}, table {want}")
        expect(f"flag {x['typed']!r} for {x['answer']:g} {x['unit']}", flag_of(x) == x["flag"], f"{flag_of(x)!r} vs {x['flag']!r}")
        expect_row(x, p, s, m)
    flags = [x["flag"] for x in rows]
    for f in ("same", "conv", "dim", "unknown", "kelvin"):
        expect(f"the table has unit rows of the case {f}", flags.count(f) >= 5, str(flags.count(f)))
    states = {x["state"] for x in rows}
    expect("the table covers ok, close, no, hint and not-a-number", states >= {"ok", "close", "no", "hint", None}, str(states))
    return rows


def table_of_units():
    """the proposed unit table reads the units the plan names, and not the counts (scripts/yksikot.py)."""
    for u, dim, fac in [("m", (1, 0, 0, 0, 0, 0, 0, 0), 1), ("kWh", (2, 1, -2, 0, 0, 0, 0, 0), 3.6e6), ("cm", (1, 0, 0, 0, 0, 0, 0, 0), 0.01), ("J/(kg·K)", (2, 0, -2, 0, -1, 0, 0, 0), 1)]:
        k, d, f = yksikot.parse_unit(u)
        expect(f"unit table reads {u}", k == "si" and d == dim and abs(f / fac - 1) < 1e-9, f"{k} {d} {f}")
    for u in ("kertaa", "kpl", "€", "dB", ""):
        expect(f"unit table does not read {u!r}", yksikot.parse_unit(u)[0] in ("unparsed", "empty"))
    ex, _ = yksikot.collect()
    expect("221 distinct unit strings in the numeric tasks (mol/l came with ke1-8, mrd € with ke1-2, lasillista with ke1-1, mm/m with fy3-8)", len(ex) == 221 and ex["mol/l"] == 6, str(len(ex)))
    # the JS table (virhe.js flUnit) and the Python table (yksikot.py) read every unit string of the tasks alike, and the spellings a student types
    ex, inq = yksikot.collect()
    typed = ["m/s", "m s^-1", "m·s⁻¹", "m s⁻¹", "m*s^-1", "m s-1", "m/s^2", "m/s2", "m s^-2", "km/h", "kW h", "kW·h", "N/kg", "J/(kg K)", "J/(kg·°C)",
             "J kg^-1 K^-1", "Ω", "ohm", "Ohm", "°C", "℃", "µm", "μm", "kΩ", "MeV", "m.", "metriä", "banaania", "kmh", "M", "Km", "kw", "1/s", "s^-1", "1/K"]
    strings = sorted(set(ex) | set(inq) | set(typed))
    r = subprocess.run(["node", "-e", """const vm=require('vm'),fs=require('fs');const c={window:{}};vm.createContext(c);vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);
      console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map((u)=>c.window.flUnit(u))));""", str(ROOT / "templates" / "virhe.js")],
                       input=json.dumps(strings), capture_output=True, text=True)
    if r.returncode:
        sys.exit("node failed: " + r.stderr[-400:])
    for u, js in zip(strings, json.loads(r.stdout)):
        k, d, f = yksikot.parse_unit(u)
        if k in ("unparsed", "empty"):
            expect(f"flUnit and yksikot agree: {u!r} is not read", js is None, str(js))
        else:
            ok = js is not None and js["kind"] == k and tuple(js["dim"]) == tuple(d) and abs(js["f"] / f - 1) < 1e-9
            expect(f"flUnit and yksikot agree: {u!r}", ok, f"js {js}, python {(k, d, f)}")


# a unit that starts with a digit (or "· 10ⁿ"), written after the number: (typed, answer, unit, state). "2 1/2" and the like stay not-a-number.
DIGIT_UNITS = [("0,023 1/a", 0.023, "1/a", "ok"), ("5 1/s", 5, "1/s", "ok"), ("3 1/m", 3, "1/m", "ok"), ("10 000 1/s", 10000, "1/s", "ok"),
               ("5 1 / s", 5, "1/s", "ok"), ("4 1/s", 5, "1/s", "no"), ("51", 5, "1/s", "no"), ("5 1/m", 5, "1/s", "no"), ("5 1/banaani", 5, "1/s", "hint"),
               ("2 1/2", 2, "1/s", None), ("2 1/2", 21, "", None), ("2 1/2", 10.5, "", None), ("2 1/(2)", 2, "", None), ("2 1/,5", 2, "", None), ("5/s", 5, "1/s", None),
               ("3,18 10¹⁵ 1/s", 3.18, "10¹⁵ 1/s", "ok"), ("3,18 10^15 1/s", 3.18, "10¹⁵ 1/s", "ok"), ("4 10⁻⁸ kg/C", 4, "10⁻⁸ kg/C", "ok"),
               ("1,24 · 10⁸ m/s", 1.24, "· 10⁸ m/s", "ok"), ("1,24·10⁸ m/s", 1.24, "· 10⁸ m/s", "ok"), ("1,6 · 10⁵", 1.6, "· 10⁵", "ok"),
               ("3 10¹⁵ 1/s", 3.18, "10¹⁵ 1/s", "no"), ("10¹⁵ 1/s", 1, "10¹⁵ 1/s", None), ("2 1/2 10¹⁵ 1/s", 2, "10¹⁵ 1/s", None),
               ("8 · 10⁰ 1/s", 8, "kertaa", None), ("8,94 · 10³⁷ 1/2", 8.94, "10³⁷ 1/s", None), ("2⁵ 1/s", 3.2, "10¹ 1/s", None)]   # the first: only a task whose own unit starts with 10ⁿ reads superscripts before 1/s


def digit_units():
    got = run_node([{"typed": t, "answer": a, "tol": 0.02, "unit": u, "step": 0, "exact": 0} for t, a, u, _ in DIGIT_UNITS])
    for (t, a, u, want), (_, state, mistake) in zip(DIGIT_UNITS, got):
        expect(f"digit unit {t!r} for {a:g} {u!r} is {want}", state == want, f"got {(state, mistake)}")


# A task whose unit starts with a power of ten: the solution's own form (6,72 · 10⁻¹¹ N·m²/kg²), with or without the unit, is the answer,
# and the same number with another power, another quantity or no power written out is what it was (teacher's audit 2026-12-23, FY5-8 S1).
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def power10_tasks():
    """[(language/file id, answer, tol, unit, exact)] of every numeric task of the three languages whose unit starts with a power of ten."""
    out = []

    def walk(o, where):
        if isinstance(o, dict):
            here = f"{where} {o['id']}" if isinstance(o.get("id"), str) else where
            a, u = o.get("answer", o.get("value")), o.get("unit")
            if isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(u, str) and yksikot.parse_unit(u)[0] == "power10":
                out.append((here, a, o.get("tolerance", 0.02), u, bool(o.get("exact"))))
            for v in o.values():
                walk(v, here)
        elif isinstance(o, list):
            for v in o:
                walk(v, where)
    for lang in ("fi", "en", "fi-easy"):
        for f in sorted((ROOT / "content" / lang).glob("**/*.json")):
            walk(json.loads(f.read_text(encoding="utf-8")), f"{lang} {f.parent.relative_to(ROOT / 'content' / lang)}")
    return out


def power10_layer():
    tasks = power10_tasks()
    # a unit that exists in English only (FY14 Road to Fusion) has no Finnish task to compare with: it is judged below, not counted here
    english_only = lambda where: where.startswith("en ") and not (ROOT / "content" / "fi" / where.split(" ")[1]).is_dir()
    per = {lang: sum(t[0].startswith(lang + " ") and not english_only(t[0]) for t in tasks) for lang in ("fi", "en", "fi-easy")}
    expect("the same power-of-ten tasks in the three languages, at least 50", per["fi"] >= 50 and len(set(per.values())) == 1, str(per))
    rows, want = [], []
    for where, a, tol, u, exact in tasks:
        m = re.match(r"(?:·\s*)?10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)\s*(.*)$", u)
        n, rest = int(m[1].translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-"))), m[2]
        sup, num, tail = (lambda k: str(k).translate(SUP)), f"{a!r}".replace(".", ","), " " + rest if rest else ""
        right = [f"{num} · 10{sup(n)}", f"{num}·10^{n}", f"{num} × 10^{{{n}}}", f"{num}e{n}"]
        right = [num, num + tail] + right + [x + tail for x in right]
        wrong = [f"{num} · 10{sup(n + 1)}{tail}", f"{num}·10^{n - 1}{tail}", f"{num}e{-n}{tail}", f"{num}e{n + 4}", f"-{num} · 10{sup(n)}{tail}", f"{a * 1.2:.4g} · 10^{n}{tail}".replace(".", ",")]
        wrong += [f"{num} · 10{sup(n)} {u}", f"{num}e{n} {u}", f"{num} · 10{sup(0)} {'1/s' if rest != '1/s' else '1/m'}"]   # the power written twice; another quantity
        if rest:
            wrong += [f"{num} · 10^{n} {'m' if rest != 'm' else 's'}", f"{num}e{n} {'K' if rest != 'K' else 'A'}"]
        for typed, ok in [(x, True) for x in right] + [(x, False) for x in wrong]:
            rows.append({"typed": typed, "answer": a, "tol": tol, "unit": u, "step": 0, "exact": exact})
            want.append((where, ok))
    for x, (where, ok), (_, state, mistake) in zip(rows, want, run_node(rows)):
        expect(f"{where}: {x['typed']!r} for {x['answer']:g} {x['unit']!r} is {'ok' if ok else 'not accepted'}", (state == "ok") == ok, f"got {(state, mistake)}")


def write():
    old = load()
    rows = []
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            c = line.split("\t")
            rows.append({"typed": json.loads(c[0]), "answer": float(c[1]), "tol": float(c[2]), "unit": json.loads(c[3]), "step": float(c[4]), "exact": int(c[5])})
    got = run_node(rows)
    lines = ["# " + "\t".join(HEAD), "# 88.1a, 88.1b: the behaviour of flParse/flJudge (templates/virhe.js); `flag` is the unit case of the row, see test_vastaus_nykykaytos.py"]
    for x, (p, s, m) in zip(rows, got):
        x["state"] = s
        x["parse"] = p
        lines.append("\t".join([json.dumps(x["typed"], ensure_ascii=False), f"{x['answer']:g}", f"{x['tol']:g}", json.dumps(x["unit"], ensure_ascii=False), f"{x['step']:g}",
                                str(x["exact"]), json.dumps(p), json.dumps(s), json.dumps(m, ensure_ascii=False), flag_of(x)]))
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
                                                 "check_mistake_magnitude", "check_mistake_time", "check_mistake_kelvin", "check_mistake_unit", "check_mistake_dim", "check_unit_unknown")}}) + "</script>" + forms + "</main></body></html>")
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
    # (typed, state): the bare number as before; the unit cases of 88.1b (the plan's seven examples)
    cases = [("22,5", "ok"), ("22.5", "ok"), ("22,5 m", "ok"), ("22.5 kg", "no"), ("22.5 km", "no"), ("22.5 s", "no"), ("2250 cm", "ok"), ("22,5 banaania", "hint"), ("23", "ok"), ("23,4", "close"), ("20", "no")]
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
                expect(f"built page: {typed!r} is {want}", got == want, f"got {got}")
        b.close()


def main():
    if "--write" in sys.argv:
        return write()
    rows = table_layer()
    table_of_units()
    digit_units()
    power10_layer()
    browser_layer(rows)
    if "--no-built" not in sys.argv:
        built_page_layer()
    print("ok" if not fails else f"{fails} failure(s)")
    sys.exit(1 if fails else 0)


main()
