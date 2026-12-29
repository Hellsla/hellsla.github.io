"""Learning guidance, the task marks (work queue 115; templates/harjoittelu.js).
Usage: python scripts/test_harjoittelu.py [site]   (default: site, else preview with fy4-1 built)

Static:  the script is on the goal map's chapters only and makes no network call
In a browser on fy4-1:
  - without the trial switch: nothing is recorded or marked, even with old saved work; old keys stay byte for byte
  - with it (?ohjaus=1): old saved work gives no mark; right alone, after a hint, after the solution, wrong, own solution;
    a reload keeps the mark and the day's hint; a later day can turn an aided success into an own one; a choice missed
    today is not solved by the next pick; a damaged store is left alone; ?ohjaus=0 switches it off
  - the records in the backup file, the QR packet and the whole-work file, and merged back, on the privacy page; none of
    it, and no sentence about it there, without the switch
Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
SITE = ROOT / (args[0] if args and (ROOT / args[0]).is_dir() else ("site" if (ROOT / "site" / "fy4-1.html").is_file() else "preview"))
KEY = "ruukkilabra:harjoittelu"
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


code = re.sub(r"/\*.*?\*/|//.*", "", (ROOT / "templates/harjoittelu.js").read_text(), flags=re.S)
expect("no network call", not [w for w in ("fetch", "XMLHttpRequest", "sendBeacon", "WebSocket", "EventSource", "importScripts") if w in code])
if not (SITE / "fy4-1.html").is_file():
    print("FAIL fy4-1.html is not built in", SITE); sys.exit(1)
chapters = {g["id"].rsplit("-", 1)[0] for f in (ROOT / "tavoitteet").glob("*.json") for g in json.loads(f.read_text())["goals"]}
with_js = {p.stem for p in SITE.rglob("*.html") if re.search(r'<script src="harjoittelu\.js[?"]', p.read_text(errors="ignore"))}
expect("the script is on the goal map's chapters only", with_js and with_js <= chapters, with_js - chapters)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
PAGE = f"http://127.0.0.1:{srv.server_port}/fy4-1.html"
OLD = {"ruukkilabra:tarkistettu": json.dumps({"fy4-1-L1-02": {"parts": [0], "of": 1, "done": "2026-11-01T10:00:00.000Z"}}),
       "ruukkilabra:ratkaistu": json.dumps({"fy4-1-L2-05": "2026-11-01T10:00:00.000Z"}),
       "ruukkilabra:itsearvio:fy4-1": json.dumps({"v": 1, "items": {"tavoite-1": {"level": "b", "history": []}}})}
ALL = "() => Object.fromEntries(Object.keys(localStorage).map((k) => [k, localStorage.getItem(k)]))"

with sync_playwright() as pw:
    browser = launch(pw)
    page = browser.new_page(service_workers="block")   # the worker would serve the page past page.route
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    HINTED = "fy4-1-L1-04"   # fy4 has no hints in its exercises: the test puts one into this task's card

    def with_hint(route):
        response = route.fetch()
        body = re.sub(rf'(id="{HINTED}-q">.*?</p>)', r'\1<div class="hints"><details class="hint"><summary>Vihje</summary><p>x</p></details></div>', response.text(), count=1, flags=re.S)
        route.fulfill(response=response, body=body)

    page.route("**/fy4-1.html*", with_hint)

    def seed(values, url=PAGE):
        page.goto(PAGE.replace("fy4-1.html", "tietosuoja.html"))
        page.evaluate("(v) => { localStorage.clear(); for (const k in v) localStorage.setItem(k, v[k]); }", values)
        page.goto(url); page.wait_for_load_state("load")
        page.evaluate("() => document.querySelectorAll('#exercises details.level').forEach((d) => { d.open = true; })")

    def mark(tid):
        return page.evaluate("(i) => { const m = document.querySelector('#' + i + ' .pr-chip'); return m ? m.className.replace('pr-chip pr-', '') : ''; }", tid)

    def record(tid):
        v = page.evaluate(f"() => localStorage.getItem('{KEY}')")
        return json.loads(v)["tasks"].get(tid, {}) if v else {}

    def check(tid, value):
        page.fill(f"#{tid} form.check input[type=text]", value)
        page.click(f"#{tid} form.check button[type=submit]")

    def opened(tid, selector):
        page.evaluate("([i, s]) => { document.querySelector('#' + i + ' ' + s).open = true; }", [tid, selector]); page.wait_for_timeout(80)

    def answer_of(tid):
        return page.get_attribute(f"#{tid} form.check", "data-answer").replace(".", ",")

    seed(OLD)
    before = page.evaluate(ALL)
    check("fy4-1-L1-03", "1")
    expect("switch off: no record, no mark, old keys unchanged", page.evaluate(f"() => localStorage.getItem('{KEY}')") is None and not page.query_selector(".pr-chip")
           and all(page.evaluate(ALL).get(k) == OLD[k] for k in ("ruukkilabra:ratkaistu", "ruukkilabra:itsearvio:fy4-1")))

    seed(OLD, PAGE + "?ohjaus=1")
    expect("switch on: old saved work gets no mark", not page.query_selector(".pr-chip"))
    check("fy4-1-L1-03", answer_of("fy4-1-L1-03"))
    expect("right alone", mark("fy4-1-L1-03") == "own", record("fy4-1-L1-03"))
    opened("fy4-1-L1-03", "details.solution")
    check("fy4-1-L1-03", "1")
    expect("the solution afterwards and a repeat take nothing away", mark("fy4-1-L1-03") == "own", record("fy4-1-L1-03"))
    check("fy4-1-L1-01", "999")
    expect("wrong", mark("fy4-1-L1-01") == "todo" and record("fy4-1-L1-01")["w"] == 1, record("fy4-1-L1-01"))
    opened("fy4-1-L1-01", "details.solution")
    check("fy4-1-L1-01", answer_of("fy4-1-L1-01"))
    expect("after the solution", mark("fy4-1-L1-01") == "sol", record("fy4-1-L1-01"))
    opened(HINTED, "details.hint")
    page.reload(); page.wait_for_load_state("load")
    page.evaluate("() => document.querySelectorAll('#exercises details.level').forEach((d) => { d.open = true; })")
    check(HINTED, answer_of(HINTED))
    expect("a hint is remembered over a reload", mark(HINTED) == "hint", record(HINTED))
    expect("marks stay after a reload", mark("fy4-1-L1-01") == "sol" and mark("fy4-1-L1-03") == "own")
    page.evaluate(f"""() => {{ const v = JSON.parse(localStorage.getItem('{KEY}')); for (const r of Object.values(v.tasks)) {{ r.day.d = '2000-01-01'; r.d = r.d.map((e) => ['2000-01-01', e[1]]); }} localStorage.setItem('{KEY}', JSON.stringify(v)); }}""")
    check("fy4-1-L1-01", answer_of("fy4-1-L1-01"))
    expect("a later day turns an aided success into an own one", mark("fy4-1-L1-01") == "own" and len(record("fy4-1-L1-01")["d"]) == 2, record("fy4-1-L1-01"))

    choice = page.evaluate("() => { const li = [...document.querySelectorAll('#exercises li[id]')].find((l) => l.querySelector('fieldset.choice') && !l.querySelector('form.check')); return li ? li.id : null; }")
    if choice:
        def pick(right):
            page.evaluate("([i, r]) => { const f = document.querySelector('#' + i + ' fieldset.choice'); [...f.querySelectorAll('input[type=radio]')].find((x) => (x.dataset.correct === '1') === r).click(); [...f.querySelectorAll('button')].pop().click(); }", [choice, right])
        pick(False); pick(True)
        expect("a choice missed today is not solved by the next pick", mark(choice) == "todo", record(choice))
    else: expect("fy4-1 has a choice task", False)

    written = page.evaluate("() => { const li = document.querySelector('#exercises li#fy4-1-L2-06'); return li ? li.id : null; }")
    page.evaluate("(i) => { localStorage.setItem('ruukkilabra:ratkaistu', JSON.stringify({ [i]: new Date().toISOString() })); document.getElementById(i).dispatchEvent(new CustomEvent('fl:written')); }", written)
    expect("an own solution", mark(written) == "saved", record(written))
    expect("the old keys are untouched", all(page.evaluate(ALL).get(k) == v for k, v in OLD.items() if k == "ruukkilabra:itsearvio:fy4-1")
           and "fy4-1-L1-02" in page.evaluate("() => localStorage.getItem('ruukkilabra:tarkistettu')"))

    page.evaluate(f"() => localStorage.setItem('{KEY}', '{{broken')")
    page.reload(); page.wait_for_load_state("load")
    page.evaluate("() => document.querySelectorAll('#exercises details.level').forEach((d) => { d.open = true; })")
    check("fy4-1-L1-03", "1")
    expect("a damaged store is left alone", page.evaluate(f"() => localStorage.getItem('{KEY}')") == "{broken" and not page.query_selector(".pr-chip"))
    # ---- step 3: the records move with the backup, the QR packet and the whole-work file; only where the trial is on ----
    REC = {"v": 1, "tasks": {"fy4-1-L1-01": {"c": "own", "w": 1, "last": "2026-12-01", "d": [["2026-12-01", "own"]], "day": {"d": "2026-12-01", "h": 1}}}}
    PRIV = PAGE.replace("fy4-1.html", "tietosuoja.html")
    COLLECT = "(c) => (window.flTransfer.collect(null, c) || {}).practice || null"
    shown = "() => [...document.querySelectorAll('.ohjaus-vain')].map((n) => n.hidden)"
    seed({KEY: json.dumps(REC)}, PRIV)
    expect("switch off: no privacy sentence, nothing in a backup or a QR packet",
           page.evaluate(shown) == [True, True, True] and page.evaluate(COLLECT, False) is None and page.evaluate(COLLECT, True) is None,
           (page.evaluate(shown), page.evaluate(COLLECT, False)))
    with page.expect_download() as dl:
        page.click("#kaikki-tyo button")
    expect("switch off: not in the whole-work file", KEY not in json.loads(pathlib.Path(dl.value.path()).read_text())["site"])
    seed({KEY: json.dumps(REC), "ruukkilabra:ohjaus-kokeilu": "1"}, PRIV)
    expect("switch on: the privacy sentences show", page.evaluate(shown) == [False, False, False], page.evaluate(shown))
    full, compact = page.evaluate(COLLECT, False), page.evaluate(COLLECT, True)
    expect("a backup has outcome, days and history, not today's notes",
           full["tasks"]["fy4-1-L1-01"] == {k: v for k, v in REC["tasks"]["fy4-1-L1-01"].items() if k != "day"}, full)
    expect("a QR packet has the outcome and the day only", compact["tasks"]["fy4-1-L1-01"] == {"c": "own", "last": "2026-12-01"}, compact)
    with page.expect_download() as dl:
        page.click("#kaikki-tyo button")
    expect("switch on: in the whole-work file", json.loads(json.loads(pathlib.Path(dl.value.path()).read_text())["site"][KEY]) == REC)
    with page.expect_download() as dl:
        page.click(".siirto .work-row button")
    backup = dl.value.path()
    seed({"ruukkilabra:ohjaus-kokeilu": "1", KEY: json.dumps({"v": 1, "tasks": {"fy4-1-L1-02": {"c": "todo", "last": "2026-12-02"}}})}, PRIV)
    page.set_input_files(".siirto input[type=file]", backup)
    page.wait_for_selector(".siirto-preview button")
    page.click(".siirto-preview .work-row button")
    page.wait_for_load_state("load"); page.wait_for_function(f"() => (localStorage.getItem('{KEY}') || '').includes('L1-01')")
    got = json.loads(page.evaluate(f"() => localStorage.getItem('{KEY}')"))["tasks"]
    expect("a backup adds its records and keeps this browser's own", got.get("fy4-1-L1-01", {}).get("c") == "own" and got.get("fy4-1-L1-02", {}).get("c") == "todo", got)
    merged = page.evaluate("""() => { const X = window.flTransfer, data = { practice: X.groups.find((g) => g.name === 'practice').check({ tasks: {
        'fy4-1-L1-01': { c: 'todo', last: '2026-11-30', d: [['2026-11-30', 'todo']] }, 'fy4-1-L1-02': { c: 'own', last: '2026-12-03' } } }) };
        const pl = X.plan(data, null); X.apply(pl, { data }); return [pl.counts.practiceNew, JSON.parse(localStorage.getItem('ruukkilabra:harjoittelu')).tasks]; }""")
    expect("the newer outcome wins, an older one changes nothing", merged[0] == 1 and merged[1]["fy4-1-L1-01"]["c"] == "own" and merged[1]["fy4-1-L1-02"]["c"] == "own", merged)
    bad = page.evaluate("""() => { try { window.flTransfer.groups.find((g) => g.name === 'practice').check({ tasks: { 'fy4-1-L1-01': { c: '<b>', last: 'x' } } }); return 'taken'; } catch (e) { return 'refused'; } }""")
    expect("a wrong record is refused", bad == "refused", bad)

    page.goto(PAGE + "?ohjaus=0")
    expect("?ohjaus=0 switches it off", page.evaluate("() => localStorage.getItem('ruukkilabra:ohjaus-kokeilu')") is None)
    expect("no page errors", not errors, errors[:3])
    browser.close()
srv.shutdown()
sys.exit(1 if fails else 0)
