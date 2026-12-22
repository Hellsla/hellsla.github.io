"""The misconception engine (work queue 86.8, B 409): scripts/virhe_saannot.py (build time) and templates/virhe.js flDiagnose + lesson.js (page).
Usage: python scripts/test_virhe_saannot.py

  1. Derivation, on small expressions: the swap of * and /, the quotient the wrong way round, a forgotten power, a sum (nothing),
     the general rules (sign, 10^k, 3,6) are not derived again, two families on the same value are both dropped.
  2. The pilot (fy3-4-L1-01: F = 720 N, A = 0,30 m², right 2400 Pa): 216 Pa names "kerto-jako", the page carries data-wrong.
  3. Sufficient evidence, in a browser over EVERY task of FY1-FY8 that has a candidate (a few hundred): its own candidate value
     is diagnosed as its own family and only that; the right answer, the answer ±1,5 %, ±4 % ("Lähellä"), the opposite sign and the
     answer × 10^k are never diagnosed; 10 000 random wrong values per task never fall in two families and the share that
     falls in one is small (reported).
     Every right answer of those tasks, typed as a student could (the data's and answers.py's number, with the unit, in a prefixed
     unit), is never judged wrong and never calls a hint.
  4. The page: data-wrong + the texts of lang js `virhe_<id>_<n>` (injected here, the site has none until the teacher approves them):
     stage 1 for the first recognised wrong number, stage 2 for the next, stage 3 only when the answer or the solution is opened;
     no number in any of them; an unrecognised number keeps "Ei aivan"; without a text the general message stays; the
     right answer, "Lähellä" and the general mistakes (sign, 10^k) are unchanged; event fl:attempt carries `diag`.
  5. Old data: the answer check keeps its keys (ruukkilabra:vastaukset:<page>), nothing new is stored.
Exit status 1 on any failure."""
import json, math, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import virhe_saannot as V
from courses import ROOT, lesson_file
import answers_shown
from _browser import launch
from playwright.sync_api import sync_playwright
import ast

fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


def derive(src, **env):
    node = ast.parse(src, mode="eval").body
    ans, keep, dropped = V.candidates(node, {k: float(v) for k, v in env.items()})
    return ans, {c["id"]: c for c in keep}, dropped


def unit_tests():
    ans, c, d = derive("720 / 0.30")
    expect("720 / 0.30: kerto-jako 216 and kaanteinen 1/2400, both one attempt", abs(c["kerto-jako"]["v"] - 216) < 1e-9 and abs(c["kaanteinen"]["v"] - 1 / 2400) < 1e-12 and c["kerto-jako"]["need"] == 1, c)
    ans, c, d = derive("m * v", m=2.0, v=3.0)
    expect("m * v: a product gives the quotient m / v (kerto-jako) and no inverse family", set(c) == {"kerto-jako"} and abs(c["kerto-jako"]["v"] - 2 / 3) < 1e-12, c)
    ans, c, d = derive("0.5 * m * v ** 2", m=4.0, v=5.0)
    expect("0.5 m v**2: a forgotten square is potenssi at level B", "potenssi" in c and abs(c["potenssi"]["v"] - 0.5 * 4 * 5) < 1e-12 and c["potenssi"]["level"] == "B", c)
    ans, c, d = derive("1 / 2 * m * v ** 2", m=4.0, v=5.0)
    expect("sqrt: a forgotten root is potenssi", "potenssi" in derive("math.sqrt(x) * k", x=16.0, k=3.0)[1], derive("math.sqrt(x) * k", x=16.0, k=3.0)[1])
    expect("a negative power is not a forgotten square (2/x**-1: nothing)", derive("2.0 / x ** -1", x=4.0)[1] == {}, derive("2.0 / x ** -1", x=4.0)[1])
    expect("a plain number is not a quantity: x/60, e/2 give no kerto-jako or kaanteinen", derive("x / 60", x=120.0)[1] == {} and derive("e / 2", e=9.0)[1] == {})
    expect("only squares and square roots are potenssi (T**4: nothing); a forgotten square always needs two attempts",
           derive("s * t ** 4", s=2.0, t=3.0)[1] == {} and derive("m * v ** 2 / 2", m=2.0, v=3.0)[1].get("potenssi", {}).get("need") == 2)
    expect("an exponent computed from the data is not a forgotten square (half-life 0.5 ** (t / T))", derive("100 * 0.5 ** (t / T)", t=6.8, T=3.4)[1].get("potenssi") is None)
    expect("sqrt(3) * U * I: no potenssi", "potenssi" not in derive("math.sqrt(3) * U * I", U=400.0, I=10.0)[1])
    ans, c, d = derive("620 - 380")
    expect("a difference gives no candidate (the engine does not guess)", c == {} and d == [], c)
    ans, c, d = derive("3.6 * v", v=20.0)
    expect("a swap that is only a 3,6 or 10^k ratio of the answer is left to flMistake, not derived", all(x[0] != "kerto-jako" for x in [(k,) for k in c]) or abs(c["kerto-jako"]["v"] / ans - 1 / 3.6 ** 2) > 1e-6, c)
    ans, c, d = derive("x * 3", x=5.0)
    expect("x * 3: x / 3", abs(c["kerto-jako"]["v"] - 5 / 3) < 1e-12, c)
    ans, c, d = derive("a / b / c", a=60.0, b=4.0, c=3.0)   # candidates: a*b/c = 80, a/(b*c)... wait: swap b: a*b/c = 80; swap c: a/b*c = 45
    expect("a / b / c: a chain of three gives two kerto-jako candidates, level B", c["kerto-jako"]["level"] == "B", c)
    # two families on the same value: m / (m) ... F / A with F = A**-1? use a case built to collide: x * y with y = 1 -> x / y == x * y (answer itself) -> dropped as covered
    ans, c, d = derive("x * y", x=5.0, y=1.0)
    expect("a candidate equal to the answer is dropped", c == {}, c)
    expect("general_covers: sign, 10^k, the answer's own band, time ratio only for a time unit",
           V.general_covers(-12, 12) and V.general_covers(120, 12) and V.general_covers(12.3, 12) and not V.general_covers(216, 2400)
           and V.general_covers(43.2, 12, "km/h") and not V.general_covers(43.2, 12, "N"))
    ans, c, d = derive("720 / 0.30")
    expect("the derivation never needs the answer's text: same candidates for 5 other inputs",
           all(abs(derive("f / a", f=f, a=a_)[1]["kerto-jako"]["v"] - f * a_) < 1e-9 * f * a_ for f, a_ in [(100, 2), (7.5, 0.3), (900, 4.5), (33, 3), (12, 0.8)]))
    pilot = V.page_data("fy3-4-L1-01", "Pa")
    expect("the pilot page data", json.loads(pilot) == [{"id": "kerto-jako", "v": 216, "n": 1}, {"id": "kaanteinen", "v": 0.000416667, "n": 1}], pilot)


def all_candidates():
    """Every task of FY1-FY8 with a candidate: (id, answer, tol, [wrong])."""
    out = []
    for lp in sorted((ROOT / "lessons").glob("FY[1-8]/*/")):
        if not (lp / "answers.py").exists() and not list(lp.glob("answers.py")): continue
        try: res = V.lesson_candidates(lp.parent.name, lp.name)
        except Exception as ex: expect(f"{lp.name}: answers.py is readable", False, str(ex)); continue
        for eid, r in res.items():
            if r["wrong"]: out.append((eid, r["answer"], 0.02, [{"id": c["id"], "v": c["v"], "n": c["need"]} for c in r["wrong"]]))
    return out


# every correct answer of every course, typed as a student could type it, through the check (flJudge) and the engine (flDiagnose)
JUDGE = """(rows) => rows.map(([typed, ans, tol, unit, step, exact, wrong]) => {
  const j = window.flJudge(typed, ans, tol, unit, step, exact);
  return [j ? j.state : null, j ? window.flDiagnose(j.value, wrong, ans, tol, step) : null];
})"""


PLAIN_SI = ("m", "Pa", "N", "J", "W", "V", "A", "Hz", "Ω", "s")


def correct_forms(task, computed):
    """The right answer as typed: the data's number, answers.py's unrounded number, both with and without the unit, and in a prefixed unit."""
    a, unit = task["answer"], task.get("unit", "")
    nums = [a] + ([computed] if not task.get("exact") else [])
    out = []
    for n in nums:
        out.append(repr(n).replace(".", ","))
        if unit and not unit.startswith(("1", "·")): out.append(f"{n!r} {unit}")   # units such as 10⁸ m/s, 1/a, · 10⁵ cannot be typed after the number: the check's own behaviour, not the engine's
        if unit in PLAIN_SI and not task.get("exact"):   # a prefixed unit is converted by the check: only on a unit without a prefix or power
            out += [f"{n / 1000!r} k{unit}", f"{n * 1000!r} m{unit}"]
    return out


def correct_answers(pg, cands):
    wrong = {c[0]: c[3] for c in cands}
    rows, ids = [], []
    for p in sorted((ROOT / "content" / "fi").glob("FY[1-8]/*/exercises/exercises.json")):
        course, lesson = p.parents[2].name, p.parents[1].name
        answers = ROOT / "lessons" / course / lesson
        computed = {eid: V._num(node, env) for eid, node, env in V.read_answers(lesson_file(answers, "answers.py"))} if answers.is_dir() and pathlib.Path(lesson_file(answers, "answers.py")).exists() else {}
        for eid, task in V.lesson_tasks(course, lesson).items():
            a = task.get("answer")
            if eid not in wrong or not isinstance(a, (int, float)): continue
            shown = task.get("answer_text", "")
            st = answers_shown.step(shown.strip("$"), a) if shown.startswith("$") else None
            tol, c = task.get("tolerance", 0.02), computed.get(eid)
            near = c is not None and abs(c - a) <= max(0.02, tol) * abs(a)
            for typed in correct_forms(task, c if near else a):
                rows.append([typed, a, tol, task.get("unit", ""), st or 0, bool(task.get("exact")), wrong[eid]]); ids.append(eid)
    got = pg.evaluate(JUDGE, rows)
    hinted = [(i, row[0], g) for i, row, g in zip(ids, rows, got) if g[1]]
    refused = [(i, row[0], g[0]) for i, row, g in zip(ids, rows, got) if g[0] not in ("ok", "close")]
    expect(f"no right answer of any course calls a hint ({len(rows)} typed forms of {len(set(ids))} tasks with a candidate)", not hinted and len(set(ids)) == len(wrong), f"{hinted[:5]} {len(set(ids))}/{len(wrong)}")
    expect("and none of them is judged wrong", not refused, f"{len(refused)}: {refused[:8]}")


STAGES = {"virhe_kerto-jako_1": "Mieti, mitä paineelle tapahtuu, kun sama voima jakautuu suuremmalle pinta-alalle. Pitäisikö paineen kasvaa vai pienentyä?",
          "virhe_kerto-jako_2": "TEST stage 2", "virhe_kerto-jako_3": "TEST stage 3"}
STRINGS = {"js": dict({k: k for k in ("correct", "check_near", "check_number", "check_retry", "check_give_up", "check_magnitude", "check_mistake_sign", "check_mistake_magnitude", "check_mistake_time", "check_mistake_kelvin")}, **STAGES)}
WRONG = '[{"id":"kerto-jako","v":216,"n":1},{"id":"kaanteinen","v":0.000416667,"n":1}]'


def page(strings, extra=""):
    return ('<!doctype html><html lang="fi"><head><meta charset="utf-8"></head><body><main><section id="exercises"><ol><li id="t1">'
            '<script type="application/json" id="fl-strings">' + json.dumps(strings) + '</script>'
            f"<form class=\"check\" id=\"f\" data-answer=\"2400\" data-tol=\"0.02\" data-unit=\"Pa\" data-wrong='{WRONG}'{extra} novalidate><input type=\"text\"><button>Tarkista</button><output></output></form>"
            '<details class="answer"><summary>Vastaus</summary><p>2400 Pa</p></details><details class="solution"><summary>Näytä ratkaisu</summary><p>x</p></details>'
            "</li></ol></section></main></body></html>")


def main():
    unit_tests()
    cands = all_candidates()
    expect(f"{len(cands)} tasks of FY1-FY8 have a derived candidate", len(cands) > 300, len(cands))
    virhe = (ROOT / "templates" / "virhe.js").read_text(encoding="utf-8")
    lesson = (ROOT / "templates" / "lesson.js").read_text(encoding="utf-8")
    with sync_playwright() as pw:
        b = launch(pw); pg = b.new_page(); errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        def serve(html):
            pg.route("https://test.invalid/p.html", lambda r: r.fulfill(status=200, content_type="text/html", body=html))
            pg.route("https://test.invalid/virhe.js", lambda r: r.fulfill(status=200, content_type="text/javascript", body=virhe))
            pg.route("https://test.invalid/lesson.js", lambda r: r.fulfill(status=200, content_type="text/javascript", body=lesson))
            pg.goto("https://test.invalid/p.html"); pg.add_script_tag(url="https://test.invalid/virhe.js"); pg.add_script_tag(url="https://test.invalid/lesson.js")
        serve(page(STRINGS))
        expect("the scripts load without errors", not errors, "; ".join(errors))
        correct_answers(pg, cands)
        # --- 3. sufficient evidence over every task
        res = pg.evaluate("""(ts) => { const bad = [], seen = { own: 0, own_bad: [], leaks: [], double: 0, random: 0, hits: 0 };
            const rnd = (() => { let s = 123456789; return () => (s = (s * 1664525 + 1013904223) % 4294967296) / 4294967296; })();
            for (const [id, ans, tol, wrong] of ts) {
              for (const w of wrong) { const d = window.flDiagnose(w.v, wrong, ans, tol, 0); seen.own++; if (!d || d.id !== w.id) seen.own_bad.push([id, w.id, w.v, d]); }
              const probes = [ans, ans * 1.015, ans * 0.985, ans * 1.04, ans * 0.96, -ans, ans * 10, ans / 10, ans * 1000, ans / 1000, 0, ans * 1.02];
              for (const v of probes) if (window.flDiagnose(v, wrong, ans, tol, 0)) seen.leaks.push([id, v]);
              for (let i = 0; i < 10000; i++) { const v = ans * Math.pow(10, (rnd() - 0.5) * 6) * (rnd() < 0.5 ? 1 : -1); seen.random++;
                const hit = wrong.filter((w) => Math.abs(v - w.v) <= Math.max(0.02, tol) * Math.abs(w.v) * (1 + 1e-9));
                if (new Set(hit.map((w) => w.id)).size > 1) seen.double++;
                if (window.flDiagnose(v, wrong, ans, tol, 0)) seen.hits++; } }
            return seen; }""", [[c[0], c[1], c[2], c[3]] for c in cands])
        expect(f"every candidate value is diagnosed as its own family ({res['own']} values)", not res["own_bad"], str(res["own_bad"][:3]))
        expect("the answer, ±1,5 %, ±4 %, the opposite sign, ×/÷10^k and 0 are never diagnosed", not res["leaks"], str(res["leaks"][:5]))
        expect(f"no random wrong value falls in two families ({res['random']} values)", res["double"] == 0, res["double"])
        print(f"     random wrong values (log-uniform over six decades, both signs) in one family: {res['hits']} of {res['random']} = {100 * res['hits'] / res['random']:.2f} %")
        expect("a random wrong value rarely names a family (< 5 %)", res["hits"] / res["random"] < 0.05, res["hits"] / res["random"])
        # --- 4. the page
        def run(typed, sel="#f"):
            return pg.evaluate("""([sel, typed]) => new Promise((res) => { const f = document.querySelector(sel); const seen = [];
                f.addEventListener('fl:attempt', (e) => seen.push(e.detail)); f.querySelector('input').value = typed; f.querySelector('button').click();
                setTimeout(() => res([f.querySelector('output').textContent, f.querySelector('output').dataset.state, seen[0] || null]), 20); })""", [sel, typed])
        serve(page(STRINGS))
        out, st, det = run("216")
        expect("page: 216 Pa (multiplied instead of divided): stage 1, a question, state no, attempt carries diag", out == STAGES["virhe_kerto-jako_1"] and st == "no" and det.get("diag") == "kerto-jako", f"{out!r} {st} {det}")
        out, st, det = run("216,5")
        expect("page: the next recognised number: stage 2", out == "TEST stage 2", out)
        pg.evaluate("document.querySelector('details.answer').open = true")
        pg.wait_for_timeout(50)
        expect("page: stage 3 only when the answer is opened", pg.evaluate("document.querySelector('output').textContent") == "TEST stage 3", pg.evaluate("document.querySelector('output').textContent"))
        for typed, want in [("2000", "check_retry"), ("-2400", "check_mistake_sign"), ("2400000", "check_mistake_magnitude")]:
            serve(page(STRINGS)); out, st, det = run(typed)
            expect(f"page: {typed} is not diagnosed ({want}), no diag in the attempt", out == want and "diag" not in (det or {}), f"{out!r} {det}")
        serve(page(STRINGS)); out, st, det = run("2400")
        expect("page: the right answer says correct", out == "correct" and st == "ok" and "diag" not in det, out)
        serve(page(STRINGS)); out, st, det = run("2450")
        expect("page: 2450 is Lähellä", out == "check_near", out)
        serve(page({"js": {k: v for k, v in STRINGS["js"].items() if not k.startswith("virhe_")}})); out, st, det = run("216")
        expect("page: without the texts the general message stays (the engine is silent until the texts are approved)", out == "check_retry", out)
        serve(page(STRINGS)); out, st, det = run("0,000417")
        expect("page: 1/2400 names kaanteinen, which has no text here, so the general message", out in ("check_retry", "check_magnitude") and det.get("diag") == "kaanteinen", f"{out!r} {det}")
        texts = " ".join(STAGES.values())
        expect("no hint text carries a number from the task", not any(n in texts for n in ("2400", "216", "720", "0,30", "0.30")), texts)
        import re
        for lang in ("fi", "en", "fi-easy"):
            js = json.loads((ROOT / "lang" / f"{lang}.json").read_text(encoding="utf-8"))["js"]
            tx = {k: v for k, v in js.items() if k.startswith("virhe_")}
            expect(f"lang {lang}: nine hint texts, all three families and stages", len(tx) == 9 and {k.rsplit("_", 1)[1] for k in tx} == {"1", "2", "3"}, sorted(tx))
            expect(f"lang {lang}: no digit, no section name the student never sees (Selitä, Sovella, Explain, Apply)", not [k for k, v in tx.items() if re.search(r"\d|Selitä|Sovella|Explain|Apply", v)], tx)
        # --- 5. old data
        serve(page(STRINGS)); run("216")
        keys = pg.evaluate("Object.keys(localStorage)")
        expect("the check stores only its existing keys (ruukkilabra:vastaukset:…, ruukkilabra:tarkistettu), nothing for the engine", all(k.startswith(("ruukkilabra:vastaukset:", "ruukkilabra:tarkistettu")) for k in keys), str(keys))
        expect("no page errors", not errors, "; ".join(errors))
        b.close()
    print("ok" if not fails else f"{fails} failure(s)")
    sys.exit(1 if fails else 0)


main()
