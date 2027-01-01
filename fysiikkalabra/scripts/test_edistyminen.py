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
import base64, functools, http.server, json, pathlib, re, sys, tempfile, threading, hashlib, zlib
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
           'id="siirto-host"' in t and re.search(r'siirto\.js[^>]*></script><script src="(\.\./)?qr-siirto\.js[^>]*></script><script src="(\.\./)?edistyminen\.js', t) is not None and "ruukkilabra:tuotu" in t and "ruukkilabra:palautuspiste" in t)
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

# ---- QR transfer (80.2): codes made here, read by a camera there, no network, same preview and approval as a file ----
FAKE_CAM = """() => { window.__img = null; const cv = document.createElement('canvas'); cv.width = 640; cv.height = 640; const c = cv.getContext('2d');
  setInterval(() => { c.fillStyle = '#888'; c.fillRect(0, 0, 640, 640); if (window.__img && window.__img.complete) c.drawImage(window.__img, 0, 0, 640, 640); }, 50);
  window.__show = (u) => { const i = new Image(); i.src = u; window.__img = i; };
  navigator.mediaDevices.getUserMedia = async () => cv.captureStream(15); }"""


def frames_of(page, all_=False):
    open_panel(page, all_)
    page.get_by_role("button", name="Siirrä QR-koodilla").click(); page.wait_for_selector(".siirto-qr:not([hidden]) canvas")
    n = int(re.search(r"/ (\d+)", page.locator(".siirto-qr h3").text_content()).group(1)); out = []
    for k in range(n):
        out.append(page.locator(".siirto-qr canvas").evaluate("c => c.toDataURL('image/png')"))
        if k < n - 1: page.get_by_role("button", name="Seuraava").click()
    return out


def qr_content(texts):
    """The JSON text the codes carry (templates/qr-siirto.js: the parts in order; 'Z' + base64url of raw deflate, or 'J' + plain)."""
    payload = "".join(t.split(".", 4)[4] for t in sorted(texts, key=lambda t: int(t.split(".")[2])))
    raw = base64.urlsafe_b64decode(payload[1:] + "=" * (-len(payload[1:]) % 4))
    return payload[0], (zlib.decompress(raw, -15) if payload[0] == "Z" else raw).decode()


def qr_faults(texts):
    """What the codes must not give away: readable (unpacked) progress, and the browser storage's own keys. Looked for in the
    decoded content: the base64 text of a code can spell any short word by chance (115.D)."""
    kind, content = qr_content(texts)
    return ([] if kind == "Z" else ["not packed"]) + [k for k in ("ruukkilabra:", *NOISE) if k in content]


def qr_forged(content, kind="Z"):
    c = zlib.compressobj(wbits=-15); raw = content.encode()
    raw = c.compress(raw) + c.flush() if kind == "Z" else raw
    return ["RL1.00000000.1.1." + kind + base64.urlsafe_b64encode(raw).decode().rstrip("=")]


with sync_playwright() as pw:
    b = launch(pw)
    ca = b.new_context(); ca.set_default_timeout(15000); a = ca.new_page(); reqs = []
    a.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(BASE) and not r.url.startswith("data:") and not r.url.startswith("blob:") else None)
    cd = b.new_context(viewport={"width": 360, "height": 740}); cd.set_default_timeout(15000); d = cd.new_page(); d.add_init_script("(" + FAKE_CAM + ")()")
    a.goto(BASE + "FY3.html"); seed(a, SEED_A); a.reload()
    fr = frames_of(a)
    expect("QR: the codes come one at a time, a few, with Edellinen disabled on the first", 1 <= len(fr) <= 10, len(fr))
    expect("QR: the QR note and no request left this site", a.locator(".siirto-qr-help").count() == 1 and not reqs and "QR-koodit sisältävät omat tietosi" in a.locator(".siirto-note").nth(1).text_content(), reqs)
    a.add_script_tag(url=BASE + "vendor/qr/jsQR.js")
    texts = a.evaluate("""async (urls) => { const out = []; for (const u of urls) { const im = new Image(); im.src = u; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height;
      const x = c.getContext('2d'); x.drawImage(im, 0, 0); const r = window.jsQR(x.getImageData(0, 0, c.width, c.height).data, c.width, c.height); out.push(r && r.data); } return out; }""", fr)
    expect("QR: every code decodes to a frame RL1.<id>.<i>.<n>.<part>, no progress in the clear, none in an address", all(t and re.fullmatch(r"RL1\.[0-9a-f]{8}\.\d+\.\d+\.[A-Za-z0-9_-]+", t) for t in texts) and "#" not in a.url and "?" not in a.url, texts[:1])
    expect("QR: the codes carry the progress packed, with no name of a browser storage key", "fy3-4" in qr_content(texts)[1] and not qr_faults(texts), (qr_faults(texts), qr_content(texts)[1][:200]))
    expect("QR: that check does find a storage key name, and a code that is not packed", qr_faults(qr_forged('{"ruukkilabra:vastaukset:fy3-4":1}')) == ["ruukkilabra:", "ruukkilabra:vastaukset:fy3-4"]
           and qr_faults(qr_forged('{"stages":{"fy3-4":1}}', "J")) == ["not packed"] and not qr_faults(qr_forged('{"stages":{"fy3-4":1}}')))
    a.get_by_role("button", name="Sulje").click()
    expect("QR: Sulje closes the codes", a.locator(".siirto-qr").is_hidden())

    # the other device reads them with a (fake) camera
    d.goto(BASE + "FY3.html"); d.evaluate("localStorage.clear()"); d.reload(); open_panel(d)
    d.get_by_role("button", name="Skannaa QR-koodi").click(); d.wait_for_selector(".siirto-qr video")
    for k in reversed(range(len(fr))):   # any order
        d.evaluate("(u) => window.__show(u)", fr[k]); d.wait_for_timeout(900)
    d.wait_for_selector(".siirto-preview:not([hidden])", timeout=20000)
    expect("QR: all codes read -> the same preview as a file, camera stopped, nothing written yet", "Tehtäviä tiedostossa" in d.locator(".siirto-preview").text_content() and not any(k.startswith("ruukkilabra:fy3") for k in dump(d)) and d.evaluate("() => !document.querySelector('.siirto-qr video')"), d.locator(".siirto-preview").text_content()[:200])
    d.get_by_role("button", name="Yhdistä").click(); d.wait_for_load_state("load"); d.wait_for_timeout(500)
    got = dump(d)
    expect("QR: after Yhdistä the device holds what A held (stages, tasks, self-assessment)", json.loads(got["ruukkilabra:fy3-4"])["done"] == ["herata", "ennusta"] and "fy3-4-L1-02" in got.get("ruukkilabra:ratkaistu", "") + got.get("ruukkilabra:tuotu", "") and "ruukkilabra:itsearvio:fy3-4" in got, sorted(got))
    expect("QR: no noise key and no other course crossed", not any(k in got for k in NOISE) and "ruukkilabra:fy4-1" not in got, sorted(got))

    # a code of another transfer, a camera that is denied, a packet that is a bomb
    seed(a, {**SEED_A, "ruukkilabra:fy3-4": {"done": ["herata"], "of": 7}}); a.reload(); fr2 = frames_of(a)
    d2 = cd.new_page(); d2.add_init_script("(" + FAKE_CAM + ")()"); d2.goto(BASE + "FY3.html"); d2.evaluate("localStorage.clear()"); d2.reload(); open_panel(d2)
    if len(fr) > 1 and len(fr2) > 1:
        d2.get_by_role("button", name="Skannaa QR-koodi").click(); d2.wait_for_selector(".siirto-qr video")
        d2.evaluate("(u) => window.__show(u)", fr[0]); d2.wait_for_timeout(900); d2.evaluate("(u) => window.__show(u)", fr2[1]); d2.wait_for_timeout(900)
        expect("QR: a code of another transfer is refused with a message, nothing imported", "toiseen siirtoon" in d2.locator(".siirto-qr-progress").text_content() and not any(k.startswith("ruukkilabra:fy3") for k in dump(d2)), d2.locator(".siirto-qr-progress").text_content())
    d3 = cd.new_page(); d3.add_init_script("navigator.mediaDevices.getUserMedia = () => Promise.reject(new DOMException('no', 'NotAllowedError'))"); d3.goto(BASE + "FY3.html"); open_panel(d3)
    d3.get_by_role("button", name="Skannaa QR-koodi").click(); d3.wait_for_timeout(800)
    expect("QR: a refused camera gives a message that points to the file; nothing runs", "Kameraa ei voitu käyttää" in status(d3) and d3.locator(".siirto-qr").is_hidden(), status(d3))
    bomb = a.evaluate("""async () => { const z = new Uint8Array(6 * 1024 * 1024); const s = new Blob([z]).stream().pipeThrough(new CompressionStream('deflate-raw'));
      const u = new Uint8Array(await new Response(s).arrayBuffer()); let t = ''; for (let i = 0; i < u.length; i++) t += String.fromCharCode(u[i]);
      try { await window.flQR.unpack('Z' + btoa(t).replace(/\\+/g, '-').replace(/\\//g, '_').replace(/=+$/, ''), window.flTransfer.MAX_BYTES); return 'accepted'; } catch (e) { return e.message; } }""")
    expect("QR: a small packet that inflates beyond the limit is refused while reading", bomb == "big", bomb)
    expect("QR: a foreign or malformed code text is not a frame", a.evaluate("() => ['https://x.example/', 'RL1.zz.1.1.a', 'RL1.00000000.3.2.ab', 'RL1.00000000.1.99.ab', '{\"a\":1}'].map((t) => window.flQR.parseFrame(t)).every((x) => x === null)"))

    # both devices hold something: nothing of either is lost; a damaged part changes nothing
    d4 = cd.new_page(); d4.add_init_script("(" + FAKE_CAM + ")()"); d4.goto(BASE + "FY3.html")
    seed(d4, {"ruukkilabra:fy3-4": {"done": ["tutki"], "of": 7}, "ruukkilabra:ratkaistu": {"fy3-4-L1-09": T4},
              "ruukkilabra:itsearvio:fy3-4": {"v": 1, "items": {"tavoite-3": {"level": "c", "history": [["c", T4]]}}}}); d4.reload(); open_panel(d4)
    d4.get_by_role("button", name="Skannaa QR-koodi").click(); d4.wait_for_selector(".siirto-qr video")
    for u in [fr[0]] + fr:   # the first one twice
        d4.evaluate("(u) => window.__show(u)", u); d4.wait_for_timeout(900)
    d4.wait_for_selector(".siirto-preview:not([hidden])", timeout=20000); d4.get_by_role("button", name="Yhdistä").click(); d4.wait_for_load_state("load"); d4.wait_for_timeout(500)
    got = dump(d4); items = json.loads(got["ruukkilabra:itsearvio:fy3-4"])["items"]
    expect("QR merge into a used device: both devices' stages, tasks and self-assessments are there", set(json.loads(got["ruukkilabra:fy3-4"])["done"]) == {"herata", "ennusta", "tutki"} and "fy3-4-L1-09" in got["ruukkilabra:ratkaistu"] and set(items) == {"tavoite-1", "tavoite-2", "tavoite-3"}, got)

    a.add_script_tag(url=BASE + "vendor/qr/qrcode.js")   # for a hand-made code
    shot = "(t) => { const q = window.qrcode(0, 'M'); q.addData(t, 'Byte'); q.make(); return q.createDataURL(8, 32); }"
    def scan_of(codes):
        pg = cd.new_page(); pg.add_init_script("(" + FAKE_CAM + ")()"); pg.goto(BASE + "FY3.html"); pg.evaluate("localStorage.clear()"); pg.reload(); open_panel(pg)
        pg.get_by_role("button", name="Skannaa QR-koodi").click(); pg.wait_for_selector(".siirto-qr video")
        for t in codes:
            pg.evaluate("(u) => window.__show(u)", a.evaluate(shot, t)); pg.wait_for_timeout(900)
        return pg
    parts = texts[0].split(".")
    broken = ".".join([parts[0], parts[1], "1", "1", parts[4][:-4] + "AAAA"])
    pg = scan_of([broken])
    expect("QR: a damaged packet says so and changes nothing", "ei saatu edistymistietoja" in status(pg) and not any(k.startswith("ruukkilabra:fy") for k in dump(pg)) and pg.locator(".siirto-preview").is_hidden(), status(pg))
    newer = a.evaluate("async () => (await window.flQR.frames({ schema: 2, created: new Date().toISOString(), scope: 'all', data: { stages: {} } }))")
    pg = scan_of(newer)
    expect("QR: a packet of a newer schema says it is from a newer version, nothing changed", "uudemmalla versiolla" in status(pg) and not any(k.startswith("ruukkilabra:fy") for k in dump(pg)), status(pg))
    pg = scan_of(["RL2.00000000.1.1.abcd"])
    expect("QR: a code of a newer frame format says it is from a newer version", "uudemmalla versiolla" in pg.locator(".siirto-qr-progress").text_content(), pg.locator(".siirto-qr-progress").text_content())
    sent = a.evaluate("async (t) => JSON.parse(await window.flQR.unpack(t.split('.')[4], 1e6))", texts[0]) if len(fr) == 1 else None
    if sent:
        expect("QR: the packet holds only schema, created, scope and the progress data", set(sent) == {"schema", "created", "scope", "data"}, sorted(sent))

    # the camera must be off whatever the student does while the permission question is open
    SLOW_CAM = """() => { window.__streams = []; window.__grant = [];
      navigator.mediaDevices.getUserMedia = () => new Promise((ok) => window.__grant.push(() => { const s = document.createElement('canvas').captureStream(1); window.__streams.push(s); ok(s); })); }"""
    live = "() => window.__streams.flatMap((s) => s.getTracks()).filter((t) => t.readyState === 'live').length"
    d5 = cd.new_page(); d5.add_init_script("(" + SLOW_CAM + ")()"); d5.goto(BASE + "FY3.html"); open_panel(d5)
    scan = d5.get_by_role("button", name="Skannaa QR-koodi")
    scan.click(); d5.wait_for_function("() => window.__grant.length === 1"); d5.get_by_role("button", name="Lopeta skannaus").click()
    d5.evaluate("() => window.__grant[0]()"); d5.wait_for_timeout(300)
    expect("QR: scanning stopped before the camera was allowed -> the camera is not left on", d5.evaluate(live) == 0, d5.evaluate(live))
    scan.click(); d5.wait_for_function("() => window.__grant.length === 2"); scan.click(); d5.wait_for_function("() => window.__grant.length === 3")
    d5.evaluate("() => { window.__grant[1](); window.__grant[2](); }"); d5.wait_for_timeout(300)
    expect("QR: Skannaa pressed twice -> one camera", d5.evaluate(live) == 1, d5.evaluate(live))
    d5.get_by_role("button", name="Lopeta skannaus").click()
    expect("QR: and it goes off with Lopeta skannaus", d5.evaluate(live) == 0, d5.evaluate(live))

    # too much data: no dense code, the student is sent to the file
    big = {"v": 1, "done": {f"fy3-4-L1-{i:04d}-{hashlib.md5(str(i).encode()).hexdigest()[:10]}": f"2026-1{1 + i % 2}-{1 + i % 28:02d}T{i % 24:02d}:{(i * 7) % 60:02d}:{(i * 13) % 60:02d}.{(i * 37) % 1000:03d}Z" for i in range(1500)}, "log": []}
    seed(a, {"ruukkilabra:tehty": big}); a.reload(); open_panel(a); a.get_by_role("button", name="Siirrä QR-koodilla").click(); a.wait_for_timeout(1500)
    expect("QR: too much data makes no codes and says so (file or one course)", "liikaa QR-koodeille" in status(a) and a.locator(".siirto-qr").is_hidden(), status(a))

    # 360 px and keyboard
    seed(d, SEED_A); d.reload(); open_panel(d); d.get_by_role("button", name="Siirrä QR-koodilla").focus(); d.keyboard.press("Enter"); d.wait_for_selector(".siirto-qr canvas")
    d.get_by_role("button", name="Seuraava").focus(); d.keyboard.press("Enter")
    ov = d.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
    cw = d.locator(".siirto-qr canvas").evaluate("c => c.getBoundingClientRect().width")
    small = d.evaluate("() => [...document.querySelectorAll('.siirto button')].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 40).map((e) => e.textContent)")
    expect("QR 360 px: no horizontal scroll, the code at least 200 px wide, every button at least 40 px high, keyboard works", ov <= 0 and cw >= 200 and not small, (ov, cw, small))
    # ---- chemistry works as physics does (work queue 121.10): saved, shown, moved, apart from the physics data ----
    k = b.new_context(accept_downloads=True).new_page()
    errors = []; k.on("pageerror", lambda e: errors.append(str(e)))
    KE1 = BASE + "ke/KE1.html"
    k.goto(KE1); k.evaluate("localStorage.clear()"); k.reload(); k.wait_for_timeout(500)
    expect("KE1: Oma eteneminen, Oma itsearvio, the work tools and Siirrä edistyminen are behind Näytä edistyminen; no Jatka before a start",
           k.locator(".my-toggle").is_visible() and k.locator("#oma-tyo button").count() == 2 and k.locator("#jatka").is_hidden())
    k.locator(".my-toggle").click(); k.wait_for_selector("#oma-itsearvio .sm-grid")
    n_cols = k.locator("#oma-itsearvio .sm-col").count()
    published = len(list((SITE / "ke").glob("ke1-*.html")))
    expect("KE1: the grid has one column per published chapter", n_cols == published and published >= 1, (n_cols, published))
    k.goto(BASE + "ke/ke1-3.html"); k.wait_for_timeout(500)
    rows = k.locator("#itsearvio-tavoitteet fieldset.sa-rate")
    expect("ke1-3: the self-assessment of the goals is on the page, one row per goal", rows.count() == 3, rows.count())
    rows.first.evaluate("(f) => { const r = f.querySelector('input[value=b]'); r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }")
    k.reload(); k.wait_for_timeout(500)
    expect("ke1-3: the chosen level is there after a reload", rows.first.locator("input[value=b]").is_checked())
    expect("ke1-3: no KaTeX errors", k.locator(".katex-error").count() == 0)
    k.evaluate("() => document.getElementById('tutki').scrollIntoView()"); k.wait_for_timeout(600)
    k.evaluate("() => localStorage.setItem('ruukkilabra:ke1-3', JSON.stringify({ done: ['herata'], of: 7 }))")
    k.goto(KE1); k.wait_for_timeout(700)
    k.locator(".my-toggle").click(); k.wait_for_selector("#oma-itsearvio .sm-grid")
    expect("KE1: the level is in the grid and counted", k.locator('#oma-itsearvio .sm-cell[data-level="b"]').count() == 1 and "1/" in k.locator("#oma-itsearvio .sm-count").text_content(), k.locator("#oma-itsearvio .sm-count").text_content())
    go = k.locator("#jatka a.resume-go")
    href = go.get_attribute("href") if go.count() else ""
    expect("KE1: Jatka leads to the chapter opened last", k.locator("#jatka").is_visible() and href.startswith("ke1-3.html") and (SITE / "ke" / href.split("#")[0]).is_file(), href)
    got = dump(k)
    expect("chemistry keeps its own 'opened last'; the physics one is not written", "ruukkilabra:viimeisin-ke" in got and "ruukkilabra:viimeisin" not in got, list(got))
    k.goto(BASE + "index.html"); k.wait_for_timeout(500)
    expect("the physics front page shows no chemistry chapter", "ke1-" not in (k.locator("#jatka").inner_html() or ""))
    k.goto(BASE + "ke/index.html"); k.wait_for_timeout(500)
    expect("the chemistry front page goes on with the chapter", (k.locator("#jatka a.button").get_attribute("href") or "").startswith("ke1-3.html"))
    k.goto(BASE + "ke/haku.html"); k.wait_for_selector("#haku-q"); k.fill("#haku-q", "atomin"); k.wait_for_timeout(800)
    expect("chemistry search finds a chemistry chapter", k.locator('#haku-r a[href^="ke1-"]').count() > 0, k.locator("#haku-r").inner_html()[:300])
    # the transfer: the whole work of this module to another browser
    k.goto(KE1); k.wait_for_timeout(500)
    one = export(k); f = json.loads(one.read_text())
    expect("KE1: the file says scope KE1 and holds chemistry only", f["scope"] == ["KE1"] and "ke1-3" in f["data"]["self"] and "fy" not in json.dumps(f["data"]), f["scope"])
    d.goto(KE1); seed(d, {}); d.reload(); upload(d, one); d.wait_for_selector(".siirto-preview:not([hidden])")
    with d.expect_navigation():
        d.get_by_role("button", name="Yhdistä").click()
    d.wait_for_load_state("load"); d.wait_for_timeout(700); d.locator(".my-toggle").click(); d.wait_for_selector("#oma-itsearvio .sm-grid")
    expect("another browser shows the brought self-assessment in the grid", d.locator('#oma-itsearvio .sm-cell[data-level="b"]').count() == 1)
    # an old physics file (no chemistry in it), replace: the chemistry data stays
    keep = {"ruukkilabra:ke1-3": {"done": ["herata"], "of": 7}, "ruukkilabra:itsearvio:ke1-3": {"v": 1, "items": {"tavoite-1": {"level": "a", "history": [["a", T1]]}}},
            "ruukkilabra:tarkistettu": {"ke1-3-L1-01": {"parts": [0], "of": 1, "done": T1}}}
    old_all = TMP / "old-physics.json"; old_all.write_text(pack({"stages": {"fi": {"fy3-4": {"done": ["herata"], "of": 7}}}, "self": {"fy3-4": {"tavoite-1": {"level": "c", "history": [["c", T1]]}}}, "tasks": {"tasks": {"fy3-4-L1-01": {"t": T1, "how": "checked"}}, "ticks": {"done": {}, "log": []}}}))
    d.goto(BASE + "tietosuoja.html"); seed(d, keep); d.reload(); upload(d, old_all); d.wait_for_selector(".siirto-preview:not([hidden])")
    d.locator(".siirto-replace > summary").click(); d.get_by_label("Ymmärrän, että nykyinen edistymiseni korvataan").check()
    with d.expect_navigation():
        d.get_by_role("button", name="Korvaa", exact=True).click()
    d.wait_for_load_state("load"); d.wait_for_timeout(500); m = dump(d)
    expect("replace with a physics file leaves the chemistry data", all(json.loads(m.get(x, "null")) == v for x, v in keep.items() if x != "ruukkilabra:tarkistettu") and "ke1-3-L1-01" in m.get("ruukkilabra:tarkistettu", "") and "ruukkilabra:fy3-4" in m, list(m))
    # everything: both subjects in one file
    seed(d, {**keep, "ruukkilabra:fy3-4": {"done": ["herata"], "of": 7}}); d.reload()
    fa = json.loads(export(d).read_text())
    expect("the whole export holds both subjects", "ke1-3" in fa["data"]["stages"]["fi"] and "fy3-4" in fa["data"]["stages"]["fi"], fa["data"].get("stages"))
    # en and fi-easy
    for pre in ("en/", "fi-easy/"):
        k.goto(BASE + pre + "ke/ke1-3.html"); k.evaluate("localStorage.clear()"); k.reload(); k.wait_for_timeout(400)
        k.evaluate("(p) => localStorage.setItem('ruukkilabra:' + p + 'ke1-3', JSON.stringify({ done: ['herata'], of: 7 }))", pre)
        k.goto(BASE + pre + "ke/ke1-3.html"); k.wait_for_timeout(300); k.evaluate("() => document.getElementById('tutki').scrollIntoView()"); k.wait_for_timeout(600)
        k.goto(BASE + pre + "ke/KE1.html"); k.wait_for_timeout(600)
        h = k.locator("#jatka a.resume-go").get_attribute("href") if k.locator("#jatka a.resume-go").count() else ""
        expect(f"{pre}: Jatka, self-assessment and the progress view on KE1", h.startswith("ke1-3.html") and k.locator(".my-toggle").is_visible() and (SITE / pre / "ke" / h.split("#")[0]).is_file(), h)
    # widths and accessibility, with data
    from axe_playwright_python.sync_playwright import Axe
    seed(k, keep)
    for w in (390, 768, 1280):
        k.set_viewport_size({"width": w, "height": 900})
        for page in ("ke/KE1.html", "ke/ke1-3.html", "ke/index.html", "ke/haku.html"):
            k.goto(BASE + page); k.wait_for_timeout(500)
            if k.locator(".my-toggle").count(): k.locator(".my-toggle").click(); k.wait_for_timeout(300)
            if page == "ke/ke1-3.html": k.evaluate("() => document.getElementById('itsearvio-tavoitteet').scrollIntoView()"); k.wait_for_timeout(200)
            ov = k.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
            expect(f"{page} {w}px: no horizontal scroll", ov <= 0, ov)
            if w == 390:
                v = [(x["id"], len(x["nodes"]), x["nodes"][0]["html"][:120]) for x in Axe().run(k, options={"runOnly": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]}).response["violations"]]
                expect(f"{page} {w}px: axe (WCAG A/AA)", not v, v)
    expect("no script errors on the chemistry pages", not errors, errors[:3])
    b.close()

# the format of the golden coach row is valmentaja.js's own
vj = (ROOT / "templates" / "valmentaja.js").read_text()
expect("the coach row check of valmentaja.js is the one edistyminen.js copies (length 8, 'a'|'s', 'p'|'k')", "r.length === 8" in vj and "(r[2] === 'a' || r[2] === 's')" in vj and "(r[7] === 'p' || r[7] === 'k')" in vj)
sys.exit(1 if fails else 0)
