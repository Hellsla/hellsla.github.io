#!/usr/bin/env python3
"""Siirrä edistyminen (work queue 80.1, teacher 2026-12-12, B 374): the progress file "ruukkilabra-edistyminen" v1,
Lataa varmuuskopio and Tuo varmuuskopio (templates/siirto.js, templates/edistyminen.js).
Usage: python scripts/test_edistyminen.py [site]     (default site/; a preview build: preview)

Two browser profiles stand for two devices. Checks: an empty browser exports nothing; one module and all modules; only the
planned keys leave and arrive (never the whole localStorage); merge keeps what both devices did and never un-does a stage or
a task; conflicting self-assessments (the later wins, the student can switch per row); the restore point and Peruuta
viimeisin tuonti; Korvaa only with the confirmation; a task brought from another device stays done on the module page
(ruukkilabra:tuotu); a broken, foreign, old-checksum, newer, malicious or too large file changes nothing; the file names no
storage key; the golden coach row is the format of valmentaja.js. Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, tempfile, threading, hashlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

SITE = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {str(detail)[:700]}"))
    fails += not ok


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); super().end_headers()


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"
TMP = pathlib.Path(tempfile.mkdtemp())

# ---- static: the texts, the scripts and the privacy text in every language ----
for lang, pre in (("fi", ""), ("en", "en/"), ("fi-easy", "fi-easy/")):
    f = SITE / pre / "tietosuoja.html"
    if not f.is_file():
        continue
    t = f.read_text()
    expect(f"{lang}: Tietosuoja has the host, the texts and the scripts in order (siirto.js before edistyminen.js)",
           'id="siirto-host"' in t and re.search(r'siirto\.js[^>]*></script><script src="(\.\./)?edistyminen\.js', t) is not None and "ruukkilabra:tuotu" in t and "ruukkilabra:palautuspiste" in t)
    k = json.loads(re.search(r'<script id="fl-kaikki" type="application/json">(.*?)</script>', t, re.S).group(1).replace("<\\/", "</"))
    expect(f"{lang}: the texts are there", all(k.get(x) for x in ("siirto_title", "siirto_lead", "siirto_save", "siirto_open", "siirto_note", "siirto_broken", "siirto_replace_ok")), [x for x in k if x.startswith("siirto")])
fi = json.loads(re.search(r'<script id="fl-kaikki" type="application/json">(.*?)</script>', (SITE / "tietosuoja.html").read_text(), re.S).group(1).replace("<\\/", "</"))
expect("the teacher's sentence is shown as given (B 374)", fi["siirto_lead"] == "Edistymistietosi tallennetaan omalle laitteellesi. Voit siirtää ne toiselle laitteelle tai varmuuskopioida ne ilman kirjautumista.")
expect("no button on the front page", "edistyminen.js" not in (SITE / "index.html").read_text())

T1, T2, T3, T4 = "2026-12-01T10:00:00.000Z", "2026-12-05T10:00:00.000Z", "2026-12-09T10:00:00.000Z", "2026-12-11T10:00:00.000Z"
ROW = ["fy9-liike#a1", "2026-12-10", "a", 0.5, 1, 1, None, "p"]
NOISE = {"ruukkilabra:vastaukset:fy3-4": {"v": 1, "items": {"x:num1": "12,5"}}, "ruukkilabra:viimeisin": {"pre": "", "file": "fy3-4.html"}, "fl-ra-rate": "1.2",
         "ruukkilabra:palautus:FY3": {"sha": "x"}, "ruukkilabra:fy9-koetila": {"v": 1}, "fl:fy3-4.html:q": {"a": 1}}
SEED_A = {"ruukkilabra:fy3-4": {"done": ["herata", "ennusta"], "of": 7}, "ruukkilabra:en/fy3-4": {"done": ["herata"], "of": 7}, "ruukkilabra:fy4-1": {"done": ["herata"], "of": 7},
          "ruukkilabra:tarkistettu": {"fy3-4-L1-01": {"parts": [0], "of": 1, "done": T1}, "fy4-1-L1-01": {"parts": [0], "of": 1, "done": T1}},
          "ruukkilabra:ratkaistu": {"fy3-4-L1-02": T2},
          "ruukkilabra:tehty": {"v": 1, "done": {"fy3-4-L1-03": T2}, "log": [["fy3-4-L1-03", T2, 1]]},
          "ruukkilabra:itsearvio:fy3-4": {"v": 1, "items": {"tavoite-1": {"level": "b", "history": [["c", T1], ["b", T3]]}, "tavoite-2": {"level": "a", "history": [["a", T2]]}}},
          "ruukkilabra:kortit": {"voima": {"tila": "kertaa", "osasinPutki": 1, "muokattu": T3 and 1733000000000}},
          "ruukkilabra:fy3-rutiinit": {"v": 1, "t": {"voima-1": {"n": 5, "ok": 3, "viimeiset": [1, 0, 1]}}},
          "ruukkilabra:fy9-valmentaja": {"v": 1, "log": [ROW]}, "ruukkilabra:fy9-tavoite": {"v": 1, "goal": "BA", "courses": [1, 2]}, **NOISE}


def seed(page, kv):
    page.evaluate("(kv) => { localStorage.clear(); Object.keys(kv).forEach((k) => localStorage.setItem(k, typeof kv[k] === 'string' ? kv[k] : JSON.stringify(kv[k]))); }", kv)


def dump(page):
    return page.evaluate("() => { const o = {}; for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); o[k] = localStorage.getItem(k); } return o; }")


def open_panel(page, all_=False):
    page.wait_for_selector(".siirto > summary", state="attached")
    tg = page.locator(".my-toggle")
    if tg.count() and tg.first.is_visible() and not page.locator("#omat-tiedot").evaluate("e => e.open"):
        tg.first.click()
    if not page.locator(".siirto").evaluate("e => e.open"):
        page.locator(".siirto > summary").click()
    if all_:
        page.locator("input[name=siirto-scope][value=all]").check()


def export(page, all_=False):
    open_panel(page, all_)
    with page.expect_download() as d:
        page.get_by_role("button", name="Lataa varmuuskopio").click()
    p = TMP / d.value.suggested_filename
    d.value.save_as(p)
    return p


def upload(page, path_or_text, name="ruukkilabra-edistyminen-2026-12-12.json"):
    open_panel(page)
    buf = path_or_text.read_bytes() if isinstance(path_or_text, pathlib.Path) else (path_or_text if isinstance(path_or_text, bytes) else path_or_text.encode())
    page.locator(".siirto input[type=file]").set_input_files(files=[{"name": name, "mimeType": "application/json", "buffer": buf}])


def status(page):
    return page.locator(".siirto .palautus-status").text_content()


def sha(data): return hashlib.sha256(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def pack(data, **kw):
    f = {"format": "ruukkilabra-edistyminen", "schema": 1, "created": "2026-12-12T09:00:00.000Z", "scope": "all", "data": data, **kw}
    f.setdefault("sha256", sha(data))
    return json.dumps(f, ensure_ascii=False, separators=(",", ":"))


with sync_playwright() as pw:
    b = launch(pw)
    a = b.new_context(accept_downloads=True).new_page()
    d = b.new_context(accept_downloads=True).new_page()

    # ---- empty history ----
    a.goto(BASE + "FY3.html"); a.evaluate("localStorage.clear()"); a.reload(); open_panel(a)
    a.get_by_role("button", name="Lataa varmuuskopio").click(); a.wait_for_timeout(300)
    expect("an empty browser exports nothing and says so", "ei ole vietävää" in status(a), status(a))
    expect("the panel is shown also on a fresh device (the import is its purpose)", a.locator(".siirto").is_visible() and a.get_by_role("button", name="Tuo varmuuskopio").is_visible())

    # ---- one module, then everything ----
    seed(a, SEED_A); a.reload()
    one = export(a)
    f1 = json.loads(one.read_text())
    expect("file name ruukkilabra-edistyminen-YYYY-MM-DD.json", re.fullmatch(r"ruukkilabra-edistyminen-\d{4}-\d\d-\d\d\.json", one.name), one.name)
    expect("format, schema, time, scope FY3 and a checksum", f1["format"] == "ruukkilabra-edistyminen" and f1["schema"] == 1 and f1["created"].endswith("Z") and f1["scope"] == ["FY3"] and re.fullmatch(r"[0-9a-f]{64}", f1["sha256"]), f1.keys())
    blob = one.read_text()
    expect("only FY3: no FY4 stage or task, no cards, no coach", "fy4-" not in blob and "cards" not in f1["data"] and "coach" not in f1["data"], list(f1["data"]))
    expect("nothing outside the plan: no answers, last chapter, settings, exam, per-field state, palautus id",
           not any(x in blob for x in ("vastaukset", "viimeisin", "fl-ra", "palautus", "koetila", "12,5", "fl:")), blob[:300])
    expect("stages by language, tasks by how they became done, ticks with the log, self-assessment with history, routines",
           f1["data"]["stages"]["fi"]["fy3-4"]["done"] == ["herata", "ennusta"] and "en" in f1["data"]["stages"] and f1["data"]["tasks"]["tasks"]["fy3-4-L1-01"]["how"] == "checked"
           and f1["data"]["tasks"]["tasks"]["fy3-4-L1-02"]["how"] == "saved" and f1["data"]["tasks"]["ticks"]["done"] == {"fy3-4-L1-03": T2}
           and f1["data"]["self"]["fy3-4"]["tavoite-1"]["history"][-1] == ["b", T3] and f1["data"]["routines"]["fy3"]["voima-1"]["n"] == 5, json.dumps(f1["data"])[:600])
    allf = export(a, True)
    fa = json.loads(allf.read_text())
    expect("all modules: scope all, FY4 included, cards, FY9 coach log, goal", fa["scope"] == "all" and "fy4-1" in fa["data"]["stages"]["fi"] and "voima" in fa["data"]["cards"]
           and fa["data"]["coach"]["log"] == [ROW] and fa["data"]["coach"]["goal"] == "BA", list(fa["data"]))
    expect("the whole localStorage is never exported", len(allf.read_text()) < 3000)

    # ---- import into a clean device: merge, preview, only planned keys ----
    d.goto(BASE + "FY3.html"); d.evaluate("localStorage.clear()"); d.reload(); open_panel(d)
    upload(d, allf); d.wait_for_selector(".siirto-preview:not([hidden])")
    pv = d.locator(".siirto-preview").inner_text()
    expect("the preview names the modules, the tasks (new and done), stages, self-assessments, other data", "Kaikki opintojaksot" in pv and "Tehtäviä tiedostossa 4: uusia 4, jo tehtyjä 0" in pv and "Luvun vaiheita" in pv and "Itsearvioita: uusia 2, ristiriitaisia 0" in pv and "Valmentajan kirjauksia 1" in pv, pv)
    expect("nothing is written before Yhdistä", dump(d) == {}, dump(d))
    with d.expect_navigation():
        d.get_by_role("button", name="Yhdistä").click()
    d.wait_for_load_state("load"); d.wait_for_timeout(500)
    said = status(d)
    got = dump(d)
    allowed = re.compile(r"^ruukkilabra:((en/|fi-easy/)?fy\d+-[a-z0-9-]+|tarkistettu|tehty|tuotu|kortit|palautuspiste|itsearvio:fy\d+-[a-z0-9-]+|fy\d+-rutiinit|fy9-(valmentaja|tavoite|polku))$")
    expect("only the planned keys are written", all(allowed.match(k) for k in got), [k for k in got if not allowed.match(k)])
    tuotu = json.loads(got["ruukkilabra:tuotu"])
    expect("tasks done elsewhere are in ruukkilabra:tuotu (checked, saved and ticked)", set(tuotu["done"]) == {"fy3-4-L1-01", "fy3-4-L1-02", "fy3-4-L1-03", "fy4-1-L1-01"}, tuotu)
    expect("stages, self-assessment, tick and log, cards, routines, coach arrive", json.loads(got["ruukkilabra:fy3-4"])["done"] == ["herata", "ennusta"] and json.loads(got["ruukkilabra:en/fy3-4"])["done"] == ["herata"]
           and json.loads(got["ruukkilabra:itsearvio:fy3-4"])["items"]["tavoite-1"]["level"] == "b" and json.loads(got["ruukkilabra:tehty"])["log"][0][0] == "fy3-4-L1-03" and "voima" in json.loads(got["ruukkilabra:kortit"])
           and json.loads(got["ruukkilabra:fy3-rutiinit"])["t"]["voima-1"]["n"] == 5 and json.loads(got["ruukkilabra:fy9-valmentaja"])["log"] == [ROW], list(got))
    expect("the page said what came back", "Tuonti onnistui" in said, said)

    # ---- a task brought from another device counts on the module page (tehty.js, no solution here) ----
    tid = d.evaluate("() => { const c = JSON.parse(document.getElementById('fl-course').textContent); return ((c.assigned || []).concat((c.chapters || []).flatMap((x) => x.tasks || [])))[0] || null; }")
    seed(d, {}); d.reload(); d.wait_for_timeout(1200); none = d.locator("#oma-eteneminen .pm-count").text_content()
    seed(d, {"ruukkilabra:tuotu": {"v": 1, "done": {tid: T2}}}); d.reload(); d.wait_for_timeout(1200); one_done = d.locator("#oma-eteneminen .pm-count").text_content()
    expect("a task brought from another device counts done on the module page without a saved solution", tid and none != one_done and re.search(r"\b1/\d+", one_done or ""), (tid, none, one_done))
    if d.evaluate("() => !!(JSON.parse(document.getElementById('fl-course').textContent).assigned || []).length"):
        seed(d, {"ruukkilabra:tehty": {"v": 1, "done": {tid: T2}, "log": []}, "ruukkilabra:tuotu": {"v": 1, "done": {tid: T2}}}); d.reload(); d.wait_for_timeout(1200)
        expect("a brought tick stays although no solution is saved here", tid in json.loads(d.evaluate("localStorage.getItem('ruukkilabra:tehty')") or "{}").get("done", {}), tid)

    # ---- two devices: merge never undoes, conflicts, restore point ----
    LOCAL = {"ruukkilabra:fy3-4": {"done": ["tutki"], "of": 7}, "ruukkilabra:tarkistettu": {"fy3-4-L1-09": {"parts": [0], "of": 1, "done": T3}},
             "ruukkilabra:itsearvio:fy3-4": {"v": 1, "items": {"tavoite-1": {"level": "d", "history": [["d", T4]]}, "tavoite-3": {"level": "c", "history": [["c", T1]]}}}, **NOISE}
    seed(d, LOCAL); d.reload(); before = dump(d); upload(d, one); d.wait_for_selector(".siirto-preview:not([hidden])")
    pv = d.locator(".siirto-preview").inner_text()
    expect("the preview counts one conflict and offers both choices, the later one selected", "ristiriitaisia 1" in pv and d.locator(".siirto-conflicts input:checked").count() == 1
           and d.locator(".siirto-conflicts input:checked").get_attribute("value") == "local" and "Tämä laite: D" in pv, pv)
    d.locator(".siirto-conflicts input[value=file]").check()
    with d.expect_navigation():
        d.get_by_role("button", name="Yhdistä").click()
    d.wait_for_load_state("load"); d.wait_for_timeout(500)
    m = dump(d); st = json.loads(m["ruukkilabra:fy3-4"]); sa = json.loads(m["ruukkilabra:itsearvio:fy3-4"])["items"]
    expect("both devices' stages are kept, none lost", set(st["done"]) == {"tutki", "herata", "ennusta"}, st)
    expect("the chosen file level won; the other goals and the device's own goal stay; histories merged", sa["tavoite-1"]["level"] == "b" and sa["tavoite-2"]["level"] == "a" and sa["tavoite-3"]["level"] == "c"
           and {tuple(x) for x in sa["tavoite-1"]["history"]} == {("c", T1), ("b", T3), ("d", T4)}, sa)
    expect("the device's own task stays done next to the brought ones", "fy3-4-L1-09" in json.loads(m["ruukkilabra:tarkistettu"]) and "fy3-4-L1-01" in json.loads(m["ruukkilabra:tuotu"])["done"])
    expect("noise keys are untouched", all(m[k] == before[k] for k in NOISE if k in before))
    open_panel(d); expect("Peruuta viimeisin tuonti is offered", d.get_by_role("button", name="Peruuta viimeisin tuonti").is_visible())
    with d.expect_navigation():
        d.get_by_role("button", name="Peruuta viimeisin tuonti").click()
    d.wait_for_load_state("load"); d.wait_for_timeout(500)
    after = dump(d); after.pop("ruukkilabra:palautuspiste", None); before.pop("ruukkilabra:palautuspiste", None)
    expect("the restore point puts back exactly what was there", after == before, {k: after.get(k) for k in set(after) ^ set(before)})
    # the later one wins by default also the other way round
    seed(d, {"ruukkilabra:itsearvio:fy3-4": {"v": 1, "items": {"tavoite-1": {"level": "d", "history": [["d", T1]]}}}}); d.reload(); upload(d, one); d.wait_for_selector(".siirto-preview:not([hidden])")
    expect("an older local level loses by default (the file's is selected)", d.locator(".siirto-conflicts input:checked").get_attribute("value") == "file")
    d.get_by_role("button", name="Peruuta", exact=True).click()
    expect("Peruuta closes the preview and writes nothing", d.locator(".siirto-preview").is_hidden() and "tuotu" not in "".join(dump(d)))

    # ---- replace: separate, confirmed ----
    seed(d, LOCAL); d.reload(); upload(d, one); d.wait_for_selector(".siirto-preview:not([hidden])")
    d.locator(".siirto-replace > summary").click()
    expect("Korvaa is disabled until the student confirms", d.get_by_role("button", name="Korvaa", exact=True).is_disabled())
    d.get_by_label("Ymmärrän, että nykyinen edistymiseni korvataan").check()
    with d.expect_navigation():
        d.get_by_role("button", name="Korvaa", exact=True).click()
    d.wait_for_load_state("load"); d.wait_for_timeout(500)
    m = dump(d)
    expect("replace: the module's own earlier progress is gone, the file's is in; other modules and noise stay", json.loads(m["ruukkilabra:fy3-4"])["done"] == ["herata", "ennusta"] and "fy3-4-L1-09" not in m.get("ruukkilabra:tarkistettu", "")
           and json.loads(m["ruukkilabra:itsearvio:fy3-4"])["items"]["tavoite-1"]["level"] == "b" and "tavoite-3" not in m["ruukkilabra:itsearvio:fy3-4"] and all(m[k] == LOCAL[k] if isinstance(LOCAL[k], str) else json.loads(m[k]) == LOCAL[k] for k in NOISE), list(m))

    # ---- bad files change nothing ----
    good = json.loads(one.read_text())
    def mutate(f): g = json.loads(json.dumps(good)); f(g); return json.dumps(g)
    huge = pack({"stages": {"fi": {"fy3-4": {"done": ["herata"], "of": 7}}}}, junk="x" * (2 * 1024 * 1024 + 10))
    bads = {
        "not JSON": "{nope",
        "a foreign JSON": json.dumps({"a": 1}),
        "a work file (ruukkilabra-tyo)": json.dumps({"format": "ruukkilabra-tyo", "version": 1}),
        "a whole-work file": json.dumps({"format": "ruukkilabra-kaikki", "version": 1}),
        "wrong checksum": mutate(lambda g: g["data"]["stages"]["fi"]["fy3-4"]["done"].append("tutki")),
        "newer schema": mutate(lambda g: g.update(schema=2)),
        "schema as text": mutate(lambda g: g.update(schema="1")),
        "a stage id with markup": pack({"stages": {"fi": {"fy3-4": {"done": ["<img src=x onerror=alert(1)>"], "of": 7}}}}),
        "a chapter id naming a storage key": pack({"stages": {"fi": {"x:../kortit": {"done": ["herata"], "of": 7}}}}),
        "an unknown language": pack({"stages": {"xx": {"fy3-4": {"done": ["herata"], "of": 7}}}}),
        "a level outside a-d, x": pack({"self": {"fy3-4": {"tavoite-1": {"level": "<b>", "history": []}}}}),
        "__proto__ key": '{"format":"ruukkilabra-edistyminen","schema":1,"created":"2026-12-12T09:00:00.000Z","scope":"all","sha256":"x","data":{"__proto__":{"polluted":1}}}',
        "a task id with a script": pack({"tasks": {"tasks": {"fy3-4-<script>": {"t": T1, "how": "checked"}}, "ticks": {"done": {}, "log": []}}}),
        "a bad time": pack({"tasks": {"tasks": {"fy3-4-L1-01": {"t": "yesterday", "how": "checked"}}, "ticks": {"done": {}, "log": []}}}),
        "a coach row of the wrong shape": pack({"coach": {"log": [["fy9-liike#a1", "2026-12-10", "z", 0.5, 1, 1, None, "p"]]}}),
        "a card with html as its state": pack({"cards": {"voima": {"tila": "<i>", "osasinPutki": 1}}}),
        "far too deep": pack({"stages": json.loads("[" * 9 + "]" * 9)}),
        "over 2 MB": huge,
    }
    seed(d, SEED_A); d.reload(); ref = dump(d)
    for name, text in bads.items():
        upload(d, text); d.wait_for_timeout(250)
        st = status(d)
        expect(f"refused, nothing changed: {name}", dump(d) == ref and d.locator(".siirto-preview").is_hidden() and d.locator(".siirto .palautus-status").get_attribute("data-state") == "no" and "Mitään ei muutettu" in st, (name, st, [k for k in dump(d) if dump(d)[k] != ref.get(k)]))
    expect("a work file gets its own message", "työtiedosto" in (upload(d, bads["a work file (ruukkilabra-tyo)"]) or d.wait_for_timeout(200) or status(d)))
    expect("a newer file gets the newer-version message", (upload(d, bads["newer schema"]) or d.wait_for_timeout(200) or "uudemmalla versiolla" in status(d)))

    # ---- layout at 360 px, keyboard ----
    m360 = b.new_context(viewport={"width": 360, "height": 740}).new_page()
    m360.goto(BASE + "FY3.html"); m360.evaluate("localStorage.clear()"); m360.reload(); open_panel(m360)
    upload(m360, pack({"stages": {"fi": {"fy3-4": {"done": ["herata"], "of": 7}}}}, scope=["FY3"])); m360.wait_for_selector(".siirto-preview:not([hidden])")
    ov = m360.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    small = m360.evaluate("() => [...document.querySelectorAll('.siirto button, .siirto summary, .siirto label')].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 40).map((e) => e.textContent.trim())")
    expect("360 px: no horizontal scroll, every control at least 40 px high", ov <= 0 and not small, (ov, small))
    m360.get_by_role("button", name="Yhdistä").focus(); m360.keyboard.press("Enter"); m360.wait_for_timeout(300); m360.wait_for_load_state("load"); m360.wait_for_timeout(300)
    expect("keyboard: Enter on Yhdistä imports (status is a polite live region)", "fy3-4" in m360.evaluate("() => Object.keys(localStorage).join(' ')") and m360.locator(".siirto .palautus-status").get_attribute("aria-live") == "polite")
    b.close()

# the format of the golden coach row is valmentaja.js's own
vj = (ROOT / "templates" / "valmentaja.js").read_text()
expect("the coach row check of valmentaja.js is the one edistyminen.js copies (length 8, 'a'|'s', 'p'|'k')", "r.length === 8" in vj and "(r[2] === 'a' || r[2] === 's')" in vj and "(r[7] === 'p' || r[7] === 'k')" in vj)
sys.exit(1 if fails else 0)
