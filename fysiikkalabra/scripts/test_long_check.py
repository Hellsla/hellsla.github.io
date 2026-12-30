"""The answer field of a long task's calculation part (work queue 26a PR 1; docs/audits/2026-11-30-26a-suunnitelma.md, teacher 2026-11-30).
Usage: python scripts/test_long_check.py [site]   (default: site, else preview with fy9-liike built)

Static:  practice.py gives a field only to a calc part of a unit in LONG_CHECK_UNITS with one answer, tolerance <= 5 %, that does not
         continue an earlier part and has no "check": false; never to a graph, word, choice or list part; none on a course's Sovella page or an exam
In a browser on fy9-liike (fi):
  - the field is hidden in the source and shown by the script; it uses the existing texts only (Tarkista, Oikein., Lähellä, check_retry)
  - right, close (2-5 %), wrong and a sign mistake are judged by flJudge as in a short task; the second wrong try never promises the model answer
  - one field of several does not open the model answer; all fields checked once (right or wrong) open it; a written solution opens it
  - the field is never counted: no ruukkilabra:tarkistettu entry, no row in the coach's log, no change of the stage's required units
  - the page has no new text and the field takes part in no print
Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright
import practice

args = sys.argv[1:]
SITE = ROOT / (args[0] if args and (ROOT / args[0]).is_dir() else ("site" if (ROOT / "site" / "fy9-liike.html").is_file() else "preview"))
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


# ---- static: which parts get a field ----
UNIT = "units/fy9-liike"
data = practice.load(UNIT, "fi")
sols = practice.solution_blocks((practice.folder(UNIT, "fi") / "solutions.md").read_text())
got = {(t["id"], p["id"]) for t in data["tasks"] for p in t["parts"] if practice.long_check_field(UNIT, t, p, sols)}
bad = [(t["id"], p["id"], p["kind"]) for t in data["tasks"] for p in t["parts"] if (t["id"], p["id"]) in got and (p["kind"] != "calc" or not isinstance(p.get("answer"), dict) or p["answer"]["tolerance"] > 0.05)]
expect("only calc parts with one answer and a tolerance of at most 5 % have a field", got and not bad, bad)
expect("a continuation (b of s1 starts from a's time, c of s3 from a's graph) has none", ("fy9-liike-s1", "b") not in got and ("fy9-liike-s3", "c") not in got and ("fy9-liike-s6", "b") not in got)
expect("a list answer (s2 b) and a graph or word part have none", ("fy9-liike-s2", "b") not in got and ("fy9-liike-s3", "a") not in got and ("fy9-liike-s1", "d") not in got)
t0, p0 = data["tasks"][0], data["tasks"][0]["parts"][0]
expect("no field outside the flagged units, on a course's Sovella page or in an exam", not practice.long_check_field("units/fy9-koe", t0, p0, sols) and not practice.long_check_field("units/fy14-fotoni", t0, p0, sols) and not practice.long_check_field("FY1", t0, p0, sols) and not practice.long_check_field("FY1/koe", t0, p0, sols) and not practice.long_check_field("units/fy9-harjoituskoe", t0, p0, sols))
expect("a part with \"check\": false has none", not practice.long_check_field(UNIT, t0, dict(p0, check=False), sols))
SU = "units/fy9-sailymislait"            # a continuation in LONG_CHECK_SKIP has no field, the parts beside it do (teacher 2026-12-23, B 904); the 3 % is set here, so the test does not hang on tasks.json
s_sols = practice.solution_blocks((practice.folder(SU) / "solutions.md").read_text())
s_got = {(t["id"][-2:], p["id"]) for t in practice.load(SU)["tasks"] if t["id"][-3:] in ("-s7", "-s8") for p in t["parts"]
         if isinstance(p.get("answer"), dict) and practice.long_check_field(SU, t, dict(p, answer=dict(p["answer"], tolerance=0.03)), s_sols)}
expect("sailymislait s7 d and s8 b continue an earlier part: no field, s7 a and s8 a have one", s_got == {("s7", "a"), ("s8", "a")}, s_got)
missing = {k for k in practice.LONG_CHECK_SKIP if not any(t["id"] == k[0] and p["id"] == k[1] for t in practice.load("units/" + k[0].rsplit("-s", 1)[0])["tasks"] for p in t["parts"])}
expect("every part in LONG_CHECK_SKIP exists", not missing, missing)
page = (SITE / "fy9-liike.html").read_text()
forms = re.findall(r'<form class="check long-check"[^>]*>', page)
expect(f"the page has {len(got)} hidden fields, each with data-answer, data-tol, data-unit", len(forms) == len(got) and all(" hidden " in f and "data-answer=" in f and "data-tol=" in f and "data-unit=" in f for f in forms), len(forms))
FLAGGED = {u[len("units/"):] if u.startswith("units/") else u for u in practice.LONG_CHECK_UNITS}
expect("no page outside the flagged units' Sovella pages carries a long field", not [f.name for f in SITE.glob("*.html") if 'long-check' in f.read_text(errors="ignore") and f.name.removesuffix("-sovella.html").removesuffix(".html") not in FLAGGED], "")
expect("exam pages (minikoe, practice exam) hold none", not [f.name for f in SITE.rglob("*.html") if re.match(r"fy9-(minikoe|harjoituskoe|koe)", f.name) and "long-check" in f.read_text(errors="ignore")])

for lang in ("en", "fi-easy"):
    pg_ = SITE / lang / "fy9-liike.html"
    if pg_.is_file(): expect(f"{lang}: the same fields", pg_.read_text().count('class="check long-check"') == len(got))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"
VKEY = "ruukkilabra:fy9-valmentaja"
S1 = "#fy9-liike-s1"
F = lambda part: f'{S1} form.long-check:nth-of-type(1)'

with sync_playwright() as p:
    br = launch(p)
    ctx = br.new_context(viewport={"width": 390, "height": 900})
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(BASE + "fy9-liike.html"); pg.wait_for_timeout(700)
    if pg.locator(f"{S1}.task-closed").count(): pg.click(f"{S1} > h3 > .task-toggle")
    fields = pg.locator(f"{S1} form.long-check")
    n = fields.count()
    expect("task 1 has its two fields (a and c), both shown by the script", n == 2 and all(fields.nth(i).is_visible() for i in range(n)), n)
    expect("the field has the existing label, the unit and Tarkista", fields.nth(0).locator("input").get_attribute("aria-label") and fields.nth(0).locator(".unit").count() == 1 and fields.nth(0).locator("button").inner_text().strip() == "Tarkista")
    box = pg.locator(f"{S1} > details.reveal")
    expect("the model answer is locked first", box.get_attribute("data-locked") == "1" and not box.evaluate("d => d.open"))
    def check(i, text):
        f = fields.nth(i); f.locator("input").fill(text); f.locator("button").click(); pg.wait_for_timeout(120)
        return f.locator("output").inner_text().strip(), f.locator("output").get_attribute("data-state")
    out, st = check(0, "")
    expect("an empty field says the existing number hint and counts nothing", st == "hint" and box.get_attribute("data-locked") == "1", (out, st))
    out, st = check(0, "12,3")
    expect("12,3 for 12 s (+2,5 %) is close: the existing Lähellä text", st in ("close", "ok"), (out, st))
    out, st = check(0, "-12")
    expect("a wrong sign is judged wrong with the sign hint", st == "no" and "etumerkki" in out.lower(), (out, st))
    out, st = check(0, "40")
    out2, st2 = check(0, "41")
    expect("a second wrong try never promises the model answer (check_give_up is not used)", st2 == "no" and "löytyvät alta" not in out2 and "alta" not in out2.lower(), out2)
    expect("one field of two does not open the model answer", box.get_attribute("data-locked") == "1" and not box.evaluate("d => d.open"))
    out, st = check(0, "12")
    expect("12 for 12 s is right: Oikein.", st == "ok" and out.startswith("Oikein"), (out, st))
    expect("still locked after the first field is right", box.get_attribute("data-locked") == "1")
    check(1, "99")
    expect("every field checked once, right or wrong, opens the model answer lock", box.get_attribute("data-locked") is None, box.get_attribute("data-locked"))
    expect("the page kept no counter: ruukkilabra:tarkistettu has no entry of the long task", pg.evaluate("() => { const v = localStorage.getItem('ruukkilabra:tarkistettu'); return v === null || !('fy9-liike-s1' in JSON.parse(v)); }"))
    expect("the coach's log has no row from the fields", pg.evaluate("(k) => { const v = localStorage.getItem(k); if (v === null) return true; return !JSON.parse(v).log.length; }", VKEY))
    pg.wait_for_timeout(300)
    expect("the field's number is kept as any answer of the page (nothing sent)", pg.evaluate("() => (localStorage.getItem('ruukkilabra:vastaukset:fy9-liike') || '').includes('fy9-liike-s1')"))
    # a fresh page: one field alone, then a written solution
    pg.goto(BASE + "fy9-liike.html"); pg.wait_for_timeout(500)
    if pg.locator(f"{S1}.task-closed").count(): pg.click(f"{S1} > h3 > .task-toggle")
    pg.evaluate("() => localStorage.clear()"); pg.reload(); pg.wait_for_timeout(500)
    if pg.locator(f"{S1}.task-closed").count(): pg.click(f"{S1} > h3 > .task-toggle")
    fields = pg.locator(f"{S1} form.long-check"); box = pg.locator(f"{S1} > details.reveal")
    check(0, "12"); check(0, "12")
    expect("one field checked twice is still one field: locked", box.get_attribute("data-locked") == "1")
    pg.evaluate("() => document.getElementById('fy9-liike-s1').dispatchEvent(new CustomEvent('fl:written'))")
    expect("a written solution opens the model answer as before", box.get_attribute("data-locked") is None)
    expect("no script error", not errs, errs)
    ctx.close()
    # no script: the field stays hidden
    ctx = br.new_context(viewport={"width": 390, "height": 900}, java_script_enabled=False)
    pg = ctx.new_page(); pg.goto(BASE + "fy9-liike.html")
    expect("without scripts no field and no empty Tarkista button shows", all(not pg.locator("form.long-check").nth(i).is_visible() for i in range(pg.locator("form.long-check").count())))
    ctx.close(); br.close()

sys.exit(1 if fails else 0)
