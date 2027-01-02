"""Learning guidance, the task marks (work queue 115; templates/harjoittelu.js).
Usage: python scripts/test_harjoittelu.py [site]   (default: site, else preview with fy4-1 built)

Static:  the script is on the goal map's chapters only and makes no network call
In a browser on fy4-1:
  - open without any switch (B 1243): old saved work gives no mark, nothing is recorded before work, old keys stay byte for byte; the
    trial's old link (?ohjaus=1, ?ohjaus=0) raises nothing and its key is removed
  -  right alone, after a hint, after the solution, wrong, own solution;
    a reload keeps the mark and the day's hint; a later day can turn an aided success into an own one; a choice missed
    today is not solved by the next pick; a damaged store is left alone
  - the records in the backup file, the QR packet and the whole-work file, and merged back, on the privacy page
  - the module page's goals panel and practice results, and the task link under a chapter-end rating
  - Tänään sinulle and Muistatko vielä?: the revision days, the limit of three, the skip for one day
  - a student with saved work and no practice data; the keyboard, axe, and the three languages at 390 and 1280 px
Exit status 1 on any failure."""
import datetime, tempfile, functools, http.server, json, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright
from axe_playwright_python.sync_playwright import Axe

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
    expect("no switch needed: nothing recorded before work, old saved work gets no mark, old keys unchanged",
           page.evaluate(f"() => localStorage.getItem('{KEY}')") is None and not page.query_selector(".pr-chip")
           and all(page.evaluate(ALL).get(k) == v for k, v in OLD.items()))
    for old in ("1", "0"):
        seed({**OLD, "ruukkilabra:ohjaus-kokeilu": "1"}, PAGE + "?ohjaus=" + old)
        expect(f"the old link ?ohjaus={old} works and the old switch key is removed",
               page.evaluate("() => localStorage.getItem('ruukkilabra:ohjaus-kokeilu')") is None and not page.query_selector(".pr-chip") and not errors, errors[:2])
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
    # ---- what the review found: looking is not practising ----
    seed({})
    page.evaluate("() => document.getElementById('fy4-1-L1-05').dispatchEvent(new CustomEvent('fl:written', { bubbles: true }))")
    opened("fy4-1-L1-05", "details.solution")
    check("fy4-1-L1-05", answer_of("fy4-1-L1-05"))
    expect("a solution looked at after starting an own one: not 'on your own'", mark("fy4-1-L1-05") == "sol", (mark("fy4-1-L1-05"), record("fy4-1-L1-05")))
    old_rec = {"c": "own", "last": "2026-12-01", "d": [["2026-12-01", "own"]]}
    seed({KEY: json.dumps({"v": 1, "tasks": {"fy4-1-L1-02": old_rec}})})
    opened("fy4-1-L1-02", "details.solution")
    page.evaluate("() => document.getElementById('fy4-1-L1-02').dispatchEvent(new CustomEvent('fl:written', { bubbles: true }))")
    r = record("fy4-1-L1-02")
    expect("looking later moves neither the day last practised nor the history", r["last"] == "2026-12-01" and r["d"] == old_rec["d"] and r["c"] == "own", r)
    seed({})
    page.evaluate("() => { window.dispatchEvent(new Event('beforeprint')); document.querySelectorAll('#exercises details').forEach((d) => { d.open = true; }); }")
    page.wait_for_timeout(200); page.evaluate("() => window.dispatchEvent(new Event('afterprint'))"); page.wait_for_timeout(700)
    expect("printing records nothing", page.evaluate(f"() => localStorage.getItem('{KEY}')") is None, page.evaluate(f"() => localStorage.getItem('{KEY}')"))

    # ---- step 3: the records move with the backup, the QR packet and the whole-work file; open to all ----
    REC = {"v": 1, "tasks": {"fy4-1-L1-01": {"c": "own", "w": 1, "last": "2026-12-01", "d": [["2026-12-01", "own"]], "day": {"d": "2026-12-01", "h": 1}}}}
    PRIV = PAGE.replace("fy4-1.html", "tietosuoja.html")
    COLLECT = "(c) => (window.flTransfer.collect(null, c) || {}).practice || null"
    seed({}, PRIV)
    expect("the privacy page says what is stored; nothing to carry without records",
           "harjoittelutiedot" in page.inner_text("main") and page.evaluate(COLLECT, False) is None and page.evaluate(COLLECT, True) is None, page.evaluate(COLLECT, False))
    with page.expect_download() as dl:
        page.click("#kaikki-tyo button")
    doc = json.loads(pathlib.Path(dl.value.path()).read_text())
    expect("no records: not in the whole-work file", KEY not in doc["site"] and "practice" not in doc)
    seed({KEY: json.dumps(REC)}, PRIV)
    full, compact = page.evaluate(COLLECT, False), page.evaluate(COLLECT, True)
    expect("a backup has outcome, days and history, not today's notes",
           full["tasks"]["fy4-1-L1-01"] == {k: v for k, v in REC["tasks"]["fy4-1-L1-01"].items() if k != "day"}, full)
    expect("a QR packet has the outcome and the day only", compact["tasks"]["fy4-1-L1-01"] == {"c": "own", "last": "2026-12-01"}, compact)
    with page.expect_download() as dl:
        page.click("#kaikki-tyo button")
    doc = json.loads(pathlib.Path(dl.value.path()).read_text())
    expect("in the whole-work file, outside the checksummed parts", json.loads(doc["practice"]) == REC and KEY not in doc["site"])
    def open_work(changes):
        f = pathlib.Path(tempfile.mkdtemp()) / "kaikki.json"
        f.write_text(json.dumps({**doc, **changes}))
        seed({}, PRIV)
        page.set_input_files("#kaikki-tyo input[type=file]", str(f))
        page.wait_for_timeout(1500)
        return page.evaluate(f"() => localStorage.getItem('{KEY}')"), page.inner_text("#kaikki-tyo")
    got, _ = open_work({})
    expect("the whole-work file brings the records back", got is not None and json.loads(got) == REC, got)
    got, said = open_work({"practice": "{broken"})
    expect("a broken practice entry is left out, the file still opens", got is None and "vioitt" not in said, (got, said))
    seed({KEY: "{broken"}, PRIV)
    with page.expect_download() as dl:
        page.click("#kaikki-tyo button")
    expect("a damaged store is not put in the file", "practice" not in json.loads(pathlib.Path(dl.value.path()).read_text()))
    seed({KEY: json.dumps(REC)}, PRIV)
    with page.expect_download() as dl:
        page.click(".siirto .work-row button")
    backup = dl.value.path()
    seed({KEY: json.dumps({"v": 1, "tasks": {"fy4-1-L1-02": {"c": "todo", "last": "2026-12-02"}}})}, PRIV)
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

    # ---- step 4: the module page's goals panel and practice results, and the link under a chapter-end rating ----
    MOD = PAGE.replace("fy4-1.html", "FY4.html")
    def rate(items):
        return json.dumps({"v": 1, "items": {f"tavoite-{k}": {"level": v, "history": []} for k, v in items.items()}})
    def done(**c):
        return json.dumps({"v": 1, "tasks": {i.replace("_", "-"): {"c": v, "last": "2026-12-01"} for i, v in c.items()}})
    seed({"ruukkilabra:itsearvio:fy4-1": rate({1: "c"})}, MOD)
    page.click(".my-toggle")
    page.wait_for_selector(".sm-grid")
    page.evaluate("(v) => { for (const k in v) localStorage.setItem(k, v[k]); }", OLD)
    page.reload(); page.wait_for_load_state("load"); page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    page.click('.oh-col[data-ch="fy4-1"]')
    page.evaluate("() => document.querySelectorAll('.oh-goal').forEach((d) => { d.open = true; })")
    old = [page.locator(".oh-goal").nth(i).inner_text().replace("\xa0", " ") for i in range(3)]
    expect("saved work but no practice data: each goal says nothing is known yet and offers a task",
           all("ei vielä tietoa" in g for g in old) and page.locator(".oh-go").count() >= 3 and not page.query_selector(".oh-res"), old)
    expect("and the saved work is kept", all(page.evaluate(ALL).get(k) == v for k, v in OLD.items()))
    def advised(values, ch="fy4-1"):   # the advice of the chapter's first goal
        seed(values, MOD); page.click(".my-toggle"); page.wait_for_selector(".oh-col"); page.click(f'.oh-col[data-ch="{ch}"]')
        page.click(".oh-goal summary")
        return page.inner_text(".oh-goal .oh-rec")
    few, start = "Tee vielä tehtävä tai kaksi", "Voit aloittaa oppitunnista"
    for name, saved in (("a task counted done", "ruukkilabra:tarkistettu"), ("a saved solution", "ruukkilabra:ratkaistu"), ("a self-assessment", "ruukkilabra:itsearvio:fy4-1")):
        got = advised({saved: OLD[saved]})
        expect(f"{name} in the chapter, no practice data: not 'start with the lesson'", few in got and start not in got, got)
    for name, values in (("nothing saved", {}), ("work of another chapter only (fy4-1 is not fy4-11)", OLD)):
        got = advised(values, "fy4-5" if not values else "fy4-11")
        expect(f"{name}: start with the lesson", start in got, got)
    seed({"ruukkilabra:itsearvio:fy4-1": rate({1: "c", 2: "b"}),
          KEY: done(fy4_1_L1_05="own", fy4_1_L1_09="own", fy4_1_L2_04="own", fy4_1_L1_01="todo", fy4_1_L1_02="sol", fy4_1_L1_04="hint")}, MOD)
    page.click(".my-toggle")
    page.wait_for_selector(".oh-col")
    expect("one button for each mapped chapter's column", sorted(page.eval_on_selector_all(".oh-col", "(b) => b.map((x) => +x.dataset.ch.slice(4))")) == list(range(1, 18)))
    expect("a column's button reaches the grid's last row", page.evaluate("() => { const b = document.querySelector('.oh-col').getBoundingClientRect(), g = document.querySelector('.sm-grid').getBoundingClientRect(); return b.height >= g.height - 4; }"))
    expect("every cell's name says its level", page.eval_on_selector_all(".sm-cell:not(.sm-gap)", "(c) => c.every((x) => x.getAttribute('role') === 'img' && /\\(.+\\)$/.test(x.getAttribute('aria-label')))"))
    expect("the panel is closed until a chapter is chosen", not page.is_visible(".oh-panel"))
    page.click('.oh-col[data-ch="fy4-1"]')
    expect("the chapter's three goals", page.locator(".oh-goal").count() == 3 and page.inner_text(".oh-panel h3").startswith("Luku 1 · "))
    page.evaluate("() => document.querySelectorAll('.oh-goal').forEach((d) => { d.open = true; })")
    goals = [page.locator(".oh-goal").nth(i).inner_text().replace("\xa0", " ") for i in range(3)]
    expect("three own: one more; level in words", "Osaan osittain" in goals[0] and "Tehtävistä: 3 ratkaistu itse" in goals[0] and "Kokeile vielä yhtä" in goals[0], goals[0])
    expect("repeated difficulties with a known goal: check it", "1 vihjeen" not in goals[1] and "Tehtävistä: 1 tehty ratkaisun avulla, 1 vielä harjoiteltavana" in goals[1] and "Varmista osaamisesi" in goals[1], goals[1])
    expect("one task with a hint, not rated: do a task or two more", "ei vielä arvioitu" in goals[2] and "Tehtävistä: 1 ratkaistu vihjeen avulla" in goals[2] and "Tee vielä tehtävä tai kaksi" in goals[2], goals[2])
    href = page.eval_on_selector(".oh-goal:nth-of-type(2) .oh-go", "(a) => a.getAttribute('href')")
    expect("the next task is the one to practise", href == "fy4-1.html#fy4-1-L1-01", href)
    for t in [t for t in page.evaluate("() => [...document.querySelectorAll('.oh-links a, .oh-go')].map((a) => a.getAttribute('href'))") if t.startswith("fy4-1.html#")]:
        anchor = t.split("#")[1]
        if f'id="{anchor}"' not in (SITE / "fy4-1.html").read_text():
            expect("a panel link leads to a place on the page", False, t)
    res = page.inner_text(".oh-res")
    expect("results are closed, and count each outcome", not page.evaluate("() => document.querySelector('.oh-res').open") and "Harjoittelun tulokset" in res)
    page.click(".oh-res > summary")
    res = [x.strip() for x in page.eval_on_selector_all(".oh-res li", "(l) => l.map((x) => x.textContent)")]
    expect("3 own, 1 hint, 1 solution, 1 to practise", [x.split()[0] for x in res] == ["3", "1", "1", "1", "0"], res)
    starts = page.eval_on_selector_all(".oh-res .oh-sym", "(l) => l.map((x) => Math.round(x.getBoundingClientRect().right))")
    expect("the results' texts line up, with and without a symbol", len(starts) == 5 and len(set(starts)) == 1, starts)
    page.set_viewport_size({"width": 390, "height": 900})
    expect("390 px: no horizontal scroll", page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth"))
    page.set_viewport_size({"width": 1280, "height": 900})
    # the open panel is a row of its own under the two cards (not inside the self-assessment card)
    box = lambda sel: page.eval_on_selector(sel, "(e) => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right), Math.round(b.top + scrollY), Math.round(b.bottom + scrollY)]; }")
    row, pan, siirto = box("#omat-tiedot > .my-row"), box("#oh-paneeli"), box("#omat-tiedot > .siirto")
    tops = page.eval_on_selector_all(".oh-goal", "(l) => l.map((x) => Math.round(x.getBoundingClientRect().top))")
    cards = page.eval_on_selector_all("#omat-tiedot > .my-row > section", "(l) => l.map((x) => Math.round(x.getBoundingClientRect().bottom))")
    level = page.evaluate("""() => { const r = (s) => [...document.querySelectorAll(s)].map((x) => x.getBoundingClientRect());
        const x = document.querySelector('.oh-close').getBoundingClientRect(), i = document.querySelector('.oh-close svg').getBoundingClientRect();
        return [r('.oh-goal').map((b) => Math.round(b.height)), r('.oh-goal[open] .oh-go').map((b) => Math.round(b.bottom)),
          Math.abs(x.left + x.width / 2 - i.left - i.width / 2), Math.abs(x.top + x.height / 2 - i.top - i.height / 2)]; }""")
    expect("the three goal cards are as tall, their buttons level, the close mark in the middle",
           len(set(level[0])) == 1 and len(level[1]) == 3 and len(set(level[1])) == 1 and max(level[2:]) < 1, level)
    expect("1280 px: the panel under the cards at full width, three goals side by side",
           pan[:2] == row[:2] and pan[2] >= row[3] and len(set(tops)) == 1, (row, pan, tops))
    expect("the cards are level and Siirrä edistyminen lines up with them", len(set(cards)) == 1 and siirto[:2] == row[:2] and siirto[2] >= pan[3], (cards, row, siirto))
    page.focus(".oh-goal summary"); page.keyboard.press("Escape")
    expect("Escape closes the panel and gives the focus back to the chapter's column",
           not page.is_visible("#oh-paneeli") and page.evaluate("() => document.activeElement.id") == "oh-col-fy4-1" and page.get_attribute("#oh-col-fy4-1", "aria-expanded") == "false")
    page.click("#oh-col-fy4-1")
    page.wait_for_timeout(700)                                        # the scroll to the panel is smooth
    seen = page.evaluate("() => { const a = document.activeElement, b = a.getBoundingClientRect(); return [a.tagName, a.id, Math.round(b.top), innerHeight]; }")
    expect("opening moves the focus to the panel's heading, in view", seen[:2] == ["H3", "oh-goal-h"] and 0 <= seen[2] < seen[3], seen)
    page.focus(".oh-close")
    page.evaluate("() => { window.dispatchEvent(new StorageEvent('storage', { key: 'ruukkilabra:harjoittelu' })); }")    # the panel is drawn again
    expect("a redraw with the focus on the close button keeps it there", page.evaluate("() => document.activeElement.classList.contains('oh-close')"), page.evaluate("() => document.activeElement.tagName"))
    page.click(".oh-close")
    expect("the close button closes it", not page.is_visible("#oh-paneeli"))
    page.click("#oh-col-fy4-1")
    page.set_viewport_size({"width": 390, "height": 900})
    tops = page.eval_on_selector_all(".oh-goal", "(l) => l.map((x) => Math.round(x.getBoundingClientRect().top))")
    expect("390 px: the goals one under another, no horizontal scroll", len(set(tops)) == 3 and page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth"), tops)
    page.set_viewport_size({"width": 1280, "height": 900})
    # each goal's own theory place, simulation and example: every link lands where its target is in view, a closed box opened
    seed({}, MOD)
    page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    hrefs = {}
    for ch in [f"fy4-{n}" for n in range(1, 18)]:
        page.click(f'.oh-col[data-ch="{ch}"]')
        hrefs[ch] = page.eval_on_selector_all(".oh-goal", "(g) => g.map((d) => [...d.querySelectorAll('.oh-links a')].map((a) => [a.textContent, a.getAttribute('href')]))")
    one = hrefs["fy4-1"]
    expect("chapter 1: three goals, three different theory places, simulations and examples",
           all(len({g[k][1] for g in one}) == 3 for k in range(3)), one)
    expect("the example link says which example", [g[-1][0].replace("\xa0", " ") for g in one] == ["Katso esimerkki 3", "Katso esimerkki 2", "Katso esimerkki 1"], [g[-1][0] for g in one])
    lost, hidden = [], []
    for ch, goals in hrefs.items():
        for url in sorted({h for g in goals for _, h in g}):
            page.goto("about:blank"); page.goto(PAGE.replace("fy4-1.html", url)); page.wait_for_load_state("load"); page.wait_for_timeout(700)
            seen = page.evaluate("""() => { const e = document.getElementById(location.hash.slice(1)); if (!e) return null;
                const t = e.tagName === 'SPAN' ? e.parentElement : e, at = e.tagName === 'SPAN' ? e : t, b = t.getBoundingClientRect(), top = at.getBoundingClientRect().top;
                const hit = document.elementFromPoint(b.left + Math.min(20, b.width / 2), Math.max(top, 0) + 4), box = e.closest('details');
                return [Math.round(top), innerHeight, !!(hit && hit.closest('.toc')), t.getClientRects().length > 0 && (!box || box.open)]; }""")
            if seen is None: lost.append(url)
            elif not (seen[3] and not seen[2] and -1 <= seen[0] < seen[1]): hidden.append((url, seen))
    expect("every theory, simulation and example link has its target", not lost, lost)
    expect("and lands with it in view, its box open", not hidden, hidden)
    # ---- step 5: Tänään sinulle and Muistatko vielä?, only inside Näytä edistyminen ----
    def ago(n):
        return (datetime.date.today() - datetime.timedelta(days=n)).isoformat()
    def hist(**c):   # task -> (outcome, days ago)
        return {i.replace("_", "-"): {"c": v, "last": ago(n), "d": [[ago(n), v]]} for i, (v, n) in c.items()}
    def plan(tasks, self_=None, **extra):
        seed({KEY: json.dumps({"v": 1, "tasks": tasks, **extra}), **({"ruukkilabra:itsearvio:fy4-3": rate(self_)} if self_ else {})}, MOD)
        page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    texts = lambda sel: page.eval_on_selector_all(sel, "(l) => l.map((x) => x.textContent)")
    plan({})
    expect("nothing to revise: no box", page.inner_text("#oh-tanaan").strip() == "")
    plan(hist(fy4_1_L1_01=("todo", 2), fy4_1_L1_05=("own", 1), fy4_1_L1_04=("own", 0)), {1: "d"})
    today = [t.replace("\xa0", " ") for t in texts(".oh-today li")]
    expect("a difficulty and an unsure goal today, in that order", len(today) == 2 and "siirtymä ja nopeus" in today[0] and "jäi vielä harjoiteltavaksi: 1" in today[0] and "Newtonin ensimmäinen" in today[1] and "Harjoittelen vielä" in today[1], today)
    href = page.get_attribute(".oh-today .oh-go", "href")
    expect("another task than the last one", href.startswith("fy4-1.html#fy4-1-L") and not href.endswith("L1-01"), href)
    due = texts(".oh-recall li .oh-why")
    expect("an own success a day ago is due; a goal practised today is not offered", len(due) == 1 and "paikka ajan funktiona" in due[0] and "1\xa0tehtävä" in page.text_content(".oh-recall summary") and not page.evaluate("() => document.querySelector('.oh-recall').open"), due)
    page.click(".oh-recall summary"); page.click(".oh-recall .oh-skip")
    expect("skipping hides it today", not page.query_selector(".oh-recall"))
    expect("focus stays in the page's controls", page.evaluate("() => document.activeElement !== document.body"))
    page.reload(); page.wait_for_load_state("load"); page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    expect("the skip is remembered, the records unchanged", not page.query_selector(".oh-recall") and json.loads(page.evaluate(f"() => localStorage.getItem('{KEY}')"))["tasks"]["fy4-1-L1-05"]["c"] == "own")
    plan(hist(fy4_1_L1_05=("own", 2)), None, skip={"d": ago(1), "g": ["fy4-1-t1"]})
    expect("yesterday's skip does not count today", page.locator(".oh-recall li").count() == 1)
    two = {"fy4-1-L1-05": {"c": "own", "last": ago(2), "d": [[ago(5), "own"], [ago(2), "own"]]}}
    plan({"fy4-1-L1-05": {**two["fy4-1-L1-05"], "d": [None, *two["fy4-1-L1-05"]["d"]]}})
    expect("a broken history entry does not empty the box by an error", not errors, errors[:2])
    plan(two)
    expect("two own days: next in three days, not after two", page.inner_text("#oh-tanaan").strip() == "")
    plan(hist(fy4_1_L1_01=("todo", 3), fy4_1_L1_04=("todo", 3), fy4_2_L1_06=("todo", 3), fy4_3_L1_06=("todo", 3), fy4_3_L1_03=("own", 9)))
    expect("at most three a day, one place for something not a difficulty", page.locator(".oh-today li").count() == 2 and page.locator(".oh-recall li").count() == 1,
           (texts(".oh-today li"), texts(".oh-recall li")))
    page.set_viewport_size({"width": 390, "height": 900})
    page.click(".oh-recall summary")
    expect("390 px: no horizontal scroll, today's boxes", page.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth"))
    page.set_viewport_size({"width": 1280, "height": 900})

    # ---- chapters 4-17: the whole module is mapped (a later chapter, a shared theory heading, a chapter without statements) ----
    seed({"ruukkilabra:itsearvio:fy4-9": rate({2: "c"}), KEY: json.dumps({"v": 1, "tasks": hist(fy4_9_L2_07=("todo", 3))})}, MOD)
    page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    today = [t.replace("\xa0", " ") for t in texts(".oh-today li")]
    expect("a later chapter's difficulty is offered today", any("impulssi kuvaajan pinta-alasta" in t for t in today), today)
    for ch in ("fy4-4", "fy4-9", "fy4-13", "fy4-17"):
        page.click(f'.oh-col[data-ch="{ch}"]')
        page.evaluate("() => document.querySelectorAll('.oh-goal').forEach((d) => { d.open = true; })")
        hrefs = page.eval_on_selector_all(".oh-links a, .oh-goal .oh-go", "(a) => a.map((x) => x.getAttribute('href'))")
        text = (SITE / f"{ch}.html").read_text()
        missing = [h for h in hrefs if f'id="{h.split("#")[1]}"' not in text]
        expect(f"{ch}: three goals, every link leads to a place on the chapter", page.locator(".oh-goal").count() == 3 and hrefs and not missing, missing)
    none = [g["id"] for g in json.loads((ROOT / "tavoitteet/fy4.json").read_text())["goals"] if not g["main"]]
    expect("every FY4 goal has a task to offer", not none, none)
    def with_unmeasured_goal(route):   # every fy4 goal has tasks now: the test empties one goal's tasks in the page's data
        response = route.fetch()

        def empty(m):
            data = json.loads(m.group(2))
            data["chapters"]["fy4-7"]["goals"][2]["main"] = []
            return m.group(1) + json.dumps(data).replace("</", "<\\/") + m.group(3)

        route.fulfill(response=response, body=re.sub(r'(<script[^>]*id="fl-ohjaus"[^>]*>)(.*?)(</script>)', empty, response.text(), count=1, flags=re.S))

    page.route("**/FY4.html*", with_unmeasured_goal)
    page.reload(); page.wait_for_load_state("load")
    page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    page.click('.oh-col[data-ch="fy4-7"]')
    page.evaluate("() => document.querySelectorAll('.oh-goal').forEach((d) => { d.open = true; })")
    none = page.locator(".oh-goal").nth(2)
    expect("a goal no task measures: theory and example, no task offered", "Kertaa teoria ja esimerkki" in none.inner_text() and none.locator(".oh-go").count() == 0, none.inner_text())
    page.unroute("**/FY4.html*", with_unmeasured_goal)
    page.set_viewport_size({"width": 390, "height": 800})
    for url in ("fy4-2.html#teoria-t1", "fy4-4.html#teoria-t2"):   # "Lue teoria": the heading is not left under the sticky stage bar
        page.goto("about:blank"); page.goto(PAGE.replace("fy4-1.html", url)); page.wait_for_load_state("load"); page.wait_for_timeout(900)
        seen = page.evaluate("() => { const h = document.getElementById(location.hash.slice(1)).closest('h3,h4'), b = h.getBoundingClientRect(); return [Math.round(b.top), h.contains(document.elementFromPoint(b.left + 5, b.top + 5))]; }")
        expect(f"390 px: {url} shows the whole heading", seen[1] and seen[0] >= 0, seen)
    # every "Lue teoria" mark of every mapped chapter, in the three languages: its landing place is below the stage bar
    # (a mark that ends up in a heading has no scroll margin and the text opens under the bar)
    low, marks = [], 0
    for d in ("", "en/", "fi-easy/"):
        for ch in sorted(chapters):
            if not (SITE / f"{d}{ch}.html").is_file() or 'id="teoria-t' not in (SITE / f"{d}{ch}.html").read_text(): continue
            page.goto(PAGE.replace("fy4-1.html", f"{d}{ch}.html"), wait_until="domcontentloaded")
            got = page.evaluate("() => { const bar = document.querySelector('nav.toc').offsetHeight; return [...document.querySelectorAll('[id^=\"teoria-t\"]')].map((s) => [s.id, parseFloat(getComputedStyle(s).scrollMarginTop), bar]); }")
            marks += len(got)
            low += [(d + ch, i, margin, bar) for i, margin, bar in got if margin < bar]
    expect("every theory mark lands below the stage bar", marks and not low, (marks, low[:5]))
    # a chapter title with a formula ("$pV = nRT$") is typeset in the panel, a plain one stays as it was
    def with_formula_title(route):
        response = route.fetch()

        def titled(m):
            data = json.loads(m.group(2))
            data["chapters"]["fy4-7"]["title"] = "Luku 7 · Paino $G = mg$"
            return m.group(1) + json.dumps(data).replace("</", "<\\/") + m.group(3)

        route.fulfill(response=response, body=re.sub(r'(<script[^>]*id="fl-ohjaus"[^>]*>)(.*?)(</script>)', titled, response.text(), count=1, flags=re.S))

    page.route("**/FY4.html*", with_formula_title)
    seed({}, MOD)
    page.click(".my-toggle"); page.wait_for_selector(".oh-col")
    page.click('.oh-col[data-ch="fy4-7"]')
    title = page.locator("#oh-goal-h")
    expect("a formula in a chapter title is typeset", title.locator(".katex").count() == 1 and "$" not in title.inner_text(), title.inner_text())
    page.click('.oh-col[data-ch="fy4-4"]')
    plain = json.loads(re.search(r'<script[^>]*id="fl-ohjaus"[^>]*>(.*?)</script>', (SITE / "FY4.html").read_text(), flags=re.S).group(1))["chapters"]["fy4-4"]["title"]
    expect("a plain chapter title is unchanged", title.text_content() == plain and title.locator("*").count() == 0, (title.text_content(), plain))
    page.unroute("**/FY4.html*", with_formula_title)
    page.set_viewport_size({"width": 1280, "height": 900})
    seed({}, PAGE.replace("fy4-1.html", "fy4-9.html"))
    page.click('#itsearvio-tavoitteet fieldset[data-sa="tavoite-1"] label[data-level="d"]')
    go = page.query_selector('#itsearvio-tavoitteet fieldset[data-sa="tavoite-1"] .pr-go')
    expect("fy4-9: a goal rated 'harjoittelen vielä' offers a task", go is not None and go.get_attribute("href").startswith("#fy4-9-L"), go and go.get_attribute("href"))

    seed({}, PAGE)
    page.click('#itsearvio-tavoitteet fieldset[data-sa="tavoite-2"] label[data-level="d"]')
    go = page.query_selector('#itsearvio-tavoitteet fieldset[data-sa="tavoite-2"] .pr-go')
    expect("a goal rated 'harjoittelen vielä' offers a task", go is not None and go.get_attribute("href") == "#fy4-1-L1-01" and "1-1" in go.inner_text())
    page.click('#itsearvio-tavoitteet fieldset[data-sa="tavoite-2"] label[data-level="a"]')
    expect("a goal rated 'osaan opettaa' offers none", page.query_selector('#itsearvio-tavoitteet .pr-go') is None)

    # ---- keyboard, axe and the three languages at phone and laptop width ----
    axe = Axe()
    for d in ("", "en/", "fi-easy/"):
        for width in (390, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            seed({"ruukkilabra:itsearvio:fy4-1": rate({1: "c"}), KEY: json.dumps({"v": 1, "tasks": hist(fy4_1_L1_01=("todo", 2))})}, MOD.replace("FY4.html", d + "FY4.html"))
            page.focus(".my-toggle"); page.keyboard.press("Enter"); page.wait_for_selector(".oh-col")
            page.focus("#oh-col-fy4-1"); page.keyboard.press("Enter")
            page.keyboard.press("Tab"); page.keyboard.press("Tab"); page.keyboard.press("Enter")   # the close button, then the first goal
            seen = page.evaluate("() => [!document.getElementById('oh-paneeli').hidden, document.querySelector('.oh-goal').open, !!document.querySelector('.oh-today li'), document.documentElement.scrollWidth <= innerWidth]")
            expect(f"{d or 'fi/'}FY4 {width} px: opened by keyboard, today's box, no horizontal scroll", seen == [True, True, True, True], seen)
            page.wait_for_timeout(700)
            bad = axe.run(page, context="#omat-tiedot", options={"runOnly": {"type": "tag", "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]}}).response["violations"]
            expect(f"{d or 'fi/'}FY4 {width} px: axe finds nothing in the progress part", not bad, [(v["id"], v["nodes"][0]["target"]) for v in bad])
            seed({KEY: json.dumps({"v": 1, "tasks": hist(fy4_1_L1_01=("todo", 2))})}, PAGE.replace("fy4-1.html", d + "fy4-1.html"))
            expect(f"{d or 'fi/'}fy4-1 {width} px: the mark shows, no horizontal scroll", mark("fy4-1-L1-01") == "todo" and page.evaluate("() => document.documentElement.scrollWidth <= innerWidth"))
    page.set_viewport_size({"width": 1280, "height": 900})
    expect("no page errors", not errors, errors[:3])
    browser.close()
srv.shutdown()
sys.exit(1 if fails else 0)
