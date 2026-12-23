"""Tutkintakansio (Kiviruukki CSI, work queue 81.1 B3): tyokalut/csi/index.html.
Usage: python scripts/test_csi_tutkintakansio.py   (needs no built site; reads the page from the repository)
In a browser: 17 evidence cards, the map markers (buttons) select a card, a row added from a card is stored under csi:taulu
(and csi:v, csi:paivakirja:<luku>), survives a reload; the diary stores under csi:paivakirja:csi01; export -> clear -> import round-trips;
a foreign or broken file is refused and changes nothing; the page works with localStorage blocked; no key outside csi:, no cookie,
no network request, no score or guilt number; at 360 px nothing sticks out and buttons are at least 40 px. Exit status 1 on any failure."""
import json, pathlib, re, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

TOOL = ROOT / "tyokalut" / "csi"
REAL = (TOOL / "index.html").as_uri()


def variant(ready):
    """A copy of the tool with the given chapters ready (csi.js VALMIIT)."""
    d = pathlib.Path(tempfile.mkdtemp())
    for f in TOOL.iterdir():
        text = f.read_text()
        if f.name == "csi.js":
            assert len(re.findall(r"var VALMIIT = \[.*?\];", text)) == 1
            text = re.sub(r"var VALMIIT = \[.*?\];", "var VALMIIT = " + json.dumps(ready) + ";", text)
        (d / f.name).write_text(text)
    return (d / "index.html").as_uri()


registry = json.loads((ROOT / "local-courses.json").read_text())["CSI"]
shown = sorted({u["id"].split("-")[0] for ch in registry["chapters"] if not ch.get("hidden") for u in ch["units"]} & {"csi01", "csi03", "csi07", "csi09"})
listed = json.loads(re.search(r"var VALMIIT = (\[.*?\]);", (TOOL / "csi.js").read_text()).group(1))
PAGE = variant(["csi01", "csi03", "csi07", "csi09"])
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def keys(page):
    return page.evaluate("Object.keys(localStorage).sort()")


def tuo(page, path):
    """Valitsee tuontitiedoston ja odottaa, että sivu on lukenut sen (FileReader on asynkroninen): viesti tai esikatselu."""
    page.evaluate("document.getElementById('tila').textContent = ''")
    page.set_input_files("#tuo-tiedosto", path)
    page.wait_for_function("document.getElementById('tila').textContent !== '' || !document.getElementById('esikatselu').hidden")


with sync_playwright() as pw:
    b = launch(pw)
    ctx = b.new_context(viewport={"width": 1280, "height": 800}, accept_downloads=True)
    reqs = []
    ctx.on("request", lambda r: reqs.append(r.url) if not r.url.startswith("file:") else None)
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    check(sorted(listed) == shown, f"csi.js VALMIIT matches the registry's visible chapters {listed} {shown}")
    for ready, ids, marks in (([], [], 0), (["csi03"], ["EV-03"], 0), (["csi01", "csi09"], ["EV-01", "EV-15"], 2)):
        page.goto(variant(ready))
        got = page.locator("#kortit .card").evaluate_all("c => c.map(e => e.id)")
        check(got == ids and page.locator("#merkit .mk").count() == marks and page.locator("#todisteet").is_visible() == bool(ids), f"chapters {ready}: cards {got}, {marks} markers")
    page.goto(PAGE)

    check(page.locator("#kortit .card").evaluate_all("c => c.map(e => e.id)") == ["EV-01", "EV-03", "EV-12", "EV-15"], "all four chapters: cards EV-01, 03, 12, 15")
    check(page.locator("#kortit details[open]").count() == 0, "evidence cards start closed")
    n_mk = page.locator("#merkit .mk").count()
    check(n_mk == 2 and all(page.locator("#merkit .mk").nth(i).get_attribute("role") == "button" for i in range(n_mk)), "2 located evidence markers are buttons")
    page.locator('#merkit .mk[data-ev="EV-01"]').click()
    check("sel" in (page.locator("#EV-01").get_attribute("class") or ""), "marker click selects its evidence card")
    check(page.locator("#EV-01 details[open]").count() == 1 and page.locator("#kortit details[open]").count() == 1, "marker click opens that card only")
    page.locator('#merkit .mk[data-ev="EV-15"]').focus(); page.keyboard.press("Enter")
    check("sel" in (page.locator("#EV-15").get_attribute("class") or ""), "Enter on a marker selects its card")

    page.locator('#EV-15 button').click()
    check(page.locator("#rivit .row").count() == 1 and page.locator("#rivit .row input[type=text]").first.input_value() == "EV-15", "row added from a card carries its EV id")
    page.locator("#rivit .row textarea").first.fill("Testihavainto 12,0 cm")
    page.locator('#rivit .row label:has-text("H1") input').first.check()   # first checkbox set = tukee
    page.locator("#rivit .row select").nth(1).select_option("3")
    page.locator("#p-luku").select_option("csi01"); page.locator("#p-teksti").fill("Päiväkirjan testimerkintä"); page.locator("#p-lisaa").click()
    ks = keys(page)
    check(ks == ["csi:paivakirja:csi01", "csi:paivakirja:csi03", "csi:paivakirja:csi07", "csi:paivakirja:csi09", "csi:paivakirja:muu", "csi:taulu", "csi:v"], f"only csi: keys, as designed {ks}")
    row = json.loads(page.evaluate("localStorage.getItem('csi:taulu')"))[0]
    check(row["todiste"] == "EV-15" and row["havaittu"].startswith("Testihavainto") and row["tukee"] == ["H1"] and row["luotettavuus"] == 3, "row stored with its fields")
    check(not any(k in row for k in ("pisteet", "syyllisyys", "todennakoisyys", "summa")), "no scoring field in a row")
    page.reload()
    check(page.locator("#rivit .row textarea").first.input_value().startswith("Testihavainto"), "table survives reload")
    page.locator("#p-luku").select_option("csi01")
    check("Päiväkirjan testimerkintä" in page.locator("#p-lista").inner_text(), "diary survives reload")

    # export -> clear -> import
    with page.expect_download() as dl:
        page.locator("#vie").click()
    tmp = pathlib.Path(tempfile.mkdtemp()) / "vienti.json"; dl.value.save_as(tmp)
    data = json.loads(tmp.read_text())
    check(data["format"] == "ruukkilabra-csi" and data["versio"] == 1 and len(data["taulu"]) == 1, "export file has format, version and the row")
    page.evaluate("localStorage.clear()"); page.reload()
    check(page.locator("#rivit .row").count() == 0, "cleared")
    tuo(page, str(tmp))
    check(page.locator("#esikatselu").is_visible() and "1 riviä" in page.locator("#esi-teksti").inner_text(), "import shows a preview first")
    check(page.locator("#rivit .row").count() == 0, "nothing changed before the user accepts")
    page.locator("#yhdista").click()
    check(page.locator("#rivit .row").count() == 1, "import merged the row")
    page.locator("#p-luku").select_option("csi01")
    check("Päiväkirjan testimerkintä" in page.locator("#p-lista").inner_text(), "import restored the diary entry")
    tuo(page, str(tmp)); page.locator("#yhdista").click()
    check(page.locator("#rivit .row").count() == 1, "importing the same file twice does not duplicate")

    bad = pathlib.Path(tmp.parent / "vieras.json"); bad.write_text('{"format":"muu","versio":1}')
    tuo(page, str(bad))
    check(page.locator("#tila").inner_text() != "" and page.locator("#esikatselu").is_hidden() and page.locator("#rivit .row").count() == 1, "a foreign file is refused, nothing changes")
    bad.write_text("ei json"); tuo(page, str(bad))
    check("JSON" in page.locator("#tila").inner_text(), "a broken file is refused")
    near = page.locator("p.near")   # the visible copy of the message, beside the export/import buttons
    check(near.count() == 1 and "JSON" in near.inner_text() and near.get_attribute("aria-hidden") == "true"
          and near.evaluate("e => e.closest('section').id") == "vienti", "the message is shown beside the action, once, hidden from screen readers")
    evil = {"format": "ruukkilabra-csi", "versio": 1, "taulu": [{"id": "x1", "todiste": "<img src=x onerror=window.__pwn=1>", "havaittu": "<b>x</b>", "tukee": ["H9", "H2"], "luotettavuus": 99}], "paivakirja": {}}
    old = {"format": "ruukkilabra-csi", "versio": 1, "taulu": [{"id": "vanha", "todiste": "EV-08", "havaittu": "vanha rivi"}], "paivakirja": {}}
    bad.write_text(json.dumps(old)); tuo(page, str(bad)); page.locator("#yhdista").click()
    check("EV-08" in page.locator("#rivit .row input[type=text]").evaluate_all("i => i.map(e => e.value)") and not errs, "a row of an evidence that is not shown imports and stays")
    bad.write_text(json.dumps(evil)); tuo(page, str(bad)); page.locator("#yhdista").click()
    check(page.evaluate("window.__pwn") is None and page.locator("#rivit .row b").count() == 0, "imported text is shown as text, never as HTML")
    r2 = [r for r in json.loads(page.evaluate("localStorage.getItem('csi:taulu')")) if r["id"] == "x1"][0]
    check(r2["tukee"] == ["H2"] and r2["luotettavuus"] == 0, "import drops unknown hypotheses and out-of-range values")

    # no scoring on the page
    txt = page.locator("body").inner_text().lower()
    check(not any(w in txt for w in ("pisteet", "syyllisyyspiste", "todennäköisyys %")), "no score text on the page")
    check(page.evaluate("document.cookie") == "", "no cookie")

    # 360 px
    p2 = ctx.new_page(); p2.set_viewport_size({"width": 360, "height": 740}); p2.goto(PAGE)
    p2.locator('#EV-01 summary').click(); p2.locator('#EV-01 button').click()
    check(p2.evaluate("document.documentElement.scrollWidth <= 360"), "360 px: no horizontal page scroll")
    small = p2.evaluate("""[...document.querySelectorAll('button,.btn,select,input[type=text],#merkit .mk,nav.anchors a,.hyp label,.card summary')]
        .filter(e=>e.offsetParent!==null||e.ownerSVGElement).map(e=>{const r=e.getBoundingClientRect();return [e.textContent.slice(0,20),r.width,r.height]}).filter(x=>x[2]<39.5||x[1]<39.5)""")
    check(not small, f"360 px: every control is at least 40 px {small[:3]}")

    p4 = ctx.new_page(); p4.set_viewport_size({"width": 360, "height": 740}); p4.goto(PAGE)
    over = "(()=>{const m=[...document.querySelectorAll('#merkit .mk circle')].map(c=>c.getBoundingClientRect());return m.every((a,i)=>m.every((b,k)=>i===k||Math.hypot(a.x-b.x,a.y-b.y)>=a.width-0.5))})()"
    fits = "(()=>{const w=document.querySelector('.mapwrap');return w.scrollWidth<=w.clientWidth})()"
    check(p4.evaluate(fits) and p4.evaluate(over), "360 px: the map fits the width, markers do not overlap")
    p4.locator("#suurenna").click()
    check(not p4.evaluate(fits) and p4.locator("#kartta").get_attribute("viewBox") == "0 0 1090 730", "360 px: the map can be enlarged to the full drawing")

    # storage blocked
    p3 = ctx.new_page()
    p3.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
    e3 = []; p3.on("pageerror", lambda e: e3.append(str(e))); p3.goto(PAGE)
    p3.locator('#EV-03 summary').click(); p3.locator('#EV-03 button').click(); p3.locator("#rivit .row textarea").first.fill("ilman tallennusta")
    check(p3.locator("#rivit .row").count() == 1 and not e3 and "ei ole käytössä" in p3.locator("#tallennusinfo").inner_text(), "works with storage blocked, says so")

    check(not reqs, f"no network request {reqs[:2]}")
    check(not errs, f"no page error {errs[:2]}")
    b.close()

if fails:
    print(f"\n{len(fails)} failed"); sys.exit(1)
print("\ntest_csi_tutkintakansio: all ok")
