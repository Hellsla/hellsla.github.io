"""The routine exercise page: browser, texts, storage (work queue 46.2, PR 2; plan docs/audits/2026-12-04-satunnaistetut-harjoitukset-suunnitelma.md 5-7, 10).
Usage: python scripts/test_rutiini_selain.py

Builds a harness page from the generator's own test template (rutiinit/_testi, course TESTI) and test texts written here, with the page's real body
(scripts/rutiini_sivu.py), styles and scripts, and opens it in Chromium (360 px and 1280 px; fi and en).
  - static: the three languages hold the texts of the page (T1-T3, T6, T7) and the existing check texts; the Tietosuoja pages name the counters;
    the key ruukkilabra:<course>-rutiinit is carried by the whole-work file (the module's own key rule of padstore.js and kaikki.js); no network
    call in the script; missing texts of a language are found against the template
  - number format: golden strings for fi, fi-easy and en (decimal comma or point, thin space, power of ten); the last shown digit; significant digits read
  - tasks: the right answer says Oikein, the instance's own error value says the template's feedback, the general rules come from virhe.js, the solution is
    shut until the first check, the counter counts only the first check of a task (last 20), a task is never repeated before the bag is empty,
    the significant-figures note (T7) only where the variant asks for it
  - storage: one key, counts only (no typed answer, no instance), it survives a reload, the clear button removes it; the page works with storage blocked
  - layout: no sideways scroll, controls at least 40 px, the open solution fits, at 360 and 1280 px
  - choice tasks and a variant's picture (46.8): radio options in a changing order, the option's own feedback, the label as {{a}}, the image with width, height
    and the alt text of each language, inside the card at 360 and 1280 px (--keep-shots <dir> saves two captures)
Exit status 1 on any failure."""
import json, pathlib, re, shutil, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import rutiini, rutiini_sivu
from _browser import launch
from playwright.sync_api import sync_playwright

fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


LANGS = ("fi", "en", "fi-easy")
lang_json = {l: json.loads((ROOT / "lang" / f"{l}.json").read_text(encoding="utf-8")) for l in LANGS}

# ---- static ----
for l, d in lang_json.items():
    expect(f"{l}: the texts of the page", set(rutiini_sivu.TEXT_KEYS) <= set(d.get("rutiini", {})) and all(d["rutiini"][k].strip() for k in rutiini_sivu.TEXT_KEYS), d.get("rutiini"))
    expect(f"{l}: the existing check texts are used as they are", all(d["js"].get(k) for k in rutiini_sivu.JS_KEYS) and d["lesson"]["check"] and d["lesson"]["solution"])
    expect(f"{l}: the counter and the note take their numbers", "{{ok}}" in d["rutiini"]["counter"] and "{{n}}" in d["rutiini"]["counter"] and "{{n}}" in d["rutiini"]["sn_note"])
fi = lang_json["fi"]["rutiini"]
expect("the approved Finnish texts T1, T2, T3, T6, T7 are as approved (B 231)", fi["title"] == "Rutiiniharjoitukset" and fi["new"] == "Uusi tehtävä" and fi["counter"] == "Heti oikein: {{ok}}/{{n}}"
       and fi["clear"] == "Tyhjennä rutiiniharjoitusten tiedot" and fi["sn_note"] == "Arvo on oikein. Vastauksessa pitää olla {{n}} merkitsevää numeroa.", fi)
en = lang_json["en"]["rutiini"]
expect("the English texts", en["title"] == "Routine practice" and en["new"] == "New task" and en["counter"] == "Correct first time: {{ok}}/{{n}}" and en["clear"] == "Clear routine practice data", en)
for l in LANGS:
    md = (ROOT / "content" / l / "tietosuoja.md").read_text(encoding="utf-8")
    expect(f"{l}: Tietosuoja names the routine practice counters and how to clear them", re.search(r"(?i)rutiini|routine|harjoitusten laskurit", md) is not None and
           (lang_json[l]["rutiini"]["clear"] in md or "rutiiniharjoitusten tiedot" in md or "routine practice data" in md or "harjoitusten tiedot" in md))
for l in ("fi", "en", "fi-easy"):   # 46.6 (T4): the automatic link line of a chapter page
    expect(f"{l}: the link text of the chapter pages", lang_json[l]["rutiini"].get("practice_more", "").strip() != "")
_d = {"cards": [{"id": "fy1-r-yksikot", "nimi": "A"}, {"id": "fy1-r-sn", "nimi": "B"}, {"id": "fy1-r-etuliitteet", "nimi": "C"}]}
_ll = rutiini_sivu.lesson_links("FY1", _d)
expect("46.6: only fy1-2 and fy1-5...7 link, never fy1-1 or fy1-3", set(_ll) == {"fy1-2"} and "fy1-1" not in _ll and "fy1-3" not in _ll, _ll)
expect("46.6: the link goes to the skill's card on the course page", 'href="FY1-rutiinit.html#r-fy1-r-sn"' in rutiini_sivu.lesson_link_html("FY1", _ll["fy1-2"], "X"))
_d2 = {"cards": [{"id": "fy2-r-teho", "nimi": "A"}]}
_tpl2 = [({"id": "fy2-r-teho", "luvut": ["fy2-%d" % i for i in range(1, 9)]}, None)]
expect("101.1a: FY2 links from fy2-3, 2-4, 2-5, 2-7 and 2-8 only (B 531)", set(rutiini_sivu.lesson_links("FY2", _d2, _tpl2)) == {"fy2-3", "fy2-4", "fy2-5", "fy2-7", "fy2-8"})
expect("101.1a: a template that is not on the page (not reviewed) gets no link", rutiini_sivu.lesson_links("FY2", {"cards": []}, _tpl2) == {} and rutiini_sivu.lesson_links("FY2", None, _tpl2) == {})
key = rutiini_sivu.storage_key("FY1")
expect("76.5-G: the routine page has one h1, for screen readers only", rutiini_sivu.page_body("FY9", {"cards": [], "t": {"title": "X", "clear": "Y"}}).count('<h1 class="visually-hidden">X</h1>') == 1)
expect("the storage key", key == "ruukkilabra:fy1-rutiinit", key)
pad = (ROOT / "templates" / "padstore.js").read_text(encoding="utf-8")
kaikki = (ROOT / "templates" / "kaikki.js").read_text(encoding="utf-8")
lit = re.search(r"const MODULE_ID = /(.+)/i;", kaikki)   # kaikki.js's own expression, run here on the keys
module_of = lambda k: (lambda m: m.group(1).upper() if m else None)(re.search(lit.group(1).replace(r"\/", "/"), k, re.I)) if lit else None
ke_key = rutiini_sivu.storage_key("KE1")
expect("the whole-work file carries the key with the module's own (padstore.js KEY_RE, kaikki.js MODULE_ID), physics and chemistry",
       "KEY_RE = new RegExp('(^|[:/])' + CODE.toLowerCase() + '-[a-z0-9]'" in pad
       and lit is not None and lit.group(1) == r"(?:^|[:/])((?:fy|ke)\d+)-[a-z0-9]"
       and [module_of(k) for k in (key, ke_key, "ruukkilabra:kortit", "ruukkilabra:xy1-rutiinit", "ruukkilabra:fy-rutiinit")] == ["FY1", "KE1", None, None, None],
       (lit and lit.group(1), key, ke_key, module_of(key), module_of(ke_key)))
src = (ROOT / "templates" / "rutiini.js").read_text(encoding="utf-8")
code = re.sub(r"//.*", "", re.sub(r"/\*.*?\*/", "", src, flags=re.S))
expect("no network call, no sound, no animation", not [w for w in ("fetch", "XMLHttpRequest", "sendBeacon", "WebSocket", "EventSource", "importScripts", "new Image", "Audio", "animation", "requestAnimationFrame") if w in code])
expect("101.1a: the routine page marks the fraction rows of a chain (site.css gives them room)", "closest('.eq-row').classList.add('eq-frac')" in code)
expect("the script stores counts only", "localStorage.setItem(D.key" in code and code.count("localStorage.setItem") == 1 and "input.value" not in code.split("const record")[1].split("const clearBtn")[0])

# ---- a template and texts of its own ----
TPL = rutiini.load(rutiini.RUTIINIT / "_testi" / "testi-r-yksikot.json")
TEXTS = {
    "fi": {"v": 1, "nimi": "Yksikönmuunnokset", "variantit": {
        "kmh-ms": {"tilanne": {"juoksija": "Juoksija etenee nopeudella $ {{v}}\\,\\text{km/h}$.", "pyorailija": "Pyöräilijä etenee nopeudella $ {{v}}\\,\\text{km/h}$.", "auto": "Auto etenee nopeudella $ {{v}}\\,\\text{km/h}$.", "juna": "Juna etenee nopeudella $ {{v}}\\,\\text{km/h}$."},
                   "kysymys": "Kuinka suuri nopeus on yksikössä $\\text{m/s}$?", "sn_huomautus": True,
                   "ratkaisu": ["**Annettu ja kysytty.** $v = {{v}}\\,\\text{km/h}$, $v = ?\\,\\text{m/s}$.", "**Periaate.** Yksikkömuunnos ($1\\,\\text{m}=1\\,\\text{m}$).", "**Kaava.** $v = v_0/3{,}6$.", "**Muunnokset.** $1\\,\\text{km/h} = 1/3{,}6\\,\\text{m/s}$.",
                                "**Sijoitus.** $v = {{v}}/3{,}6$.", "**Vastaus.** $v = {{a}}\\,\\text{m/s}$ ({{sn}} merkitsevää numeroa).", "**Järkevyys.** Nopeus pienenee."]},
        "cm2-m2": {"tilanne": {"laatta": "Laatan pinta-ala on $ {{A}}\\,\\text{cm}^2$.", "kortti": "Kortin pinta-ala on $ {{A}}\\,\\text{cm}^2$.", "ikkuna": "Ikkunan pinta-ala on $ {{A}}\\,\\text{cm}^2$."}, "kysymys": "Kuinka suuri pinta-ala on yksikössä $\\text{m}^2$?",
                   "ratkaisu": ["**Annettu ja kysytty.** $A = {{A}}\\,\\text{cm}^2$.", "**Periaate.** Pinta-ala on pituuden neliö.", "**Kaava.** $A = A_0\\cdot 10^{-4}$.", "**Muunnokset.** $1\\,\\text{cm}^2 = 10^{-4}\\,\\text{m}^2$.",
                                "**Sijoitus.** $A = {{A}}\\cdot 10^{-4}$.", "**Vastaus.** $A = {{a}}\\,\\text{m}^2$.", "**Järkevyys.** Luku pienenee."]}},
           "virheet": {"ei-muunnosta": "Vastauksessa on sama luku kuin tehtävässä. Muunna yksikkö.", "kerrottu": "Muunnos meni väärään suuntaan.", "jaettu-1000": "Tunnit ovat vielä mukana.",
                       "lineaarinen-kerroin": "Pinta-ala on pituuden neliö.", "kuutiokerroin": "Kerroin on yhden potenssin liikaa.", "kaanteinen": "Muunnos meni väärään suuntaan."}}}
TEXTS["en"] = json.loads(json.dumps(TEXTS["fi"]).replace("Yksikönmuunnokset", "Unit conversions"))
TEXTS["en"]["variantit"]["kmh-ms"]["tilanne"] = {"*": "A body moves at $ {{v}}\\,\\text{km/h}$."}
TEXTS["fi-easy"] = TEXTS["fi"]

tmp = pathlib.Path(tempfile.mkdtemp(prefix="rutiini-"))
try:
    (tmp / "rutiinit" / "TESTI").mkdir(parents=True)
    shutil.copy(rutiini.RUTIINIT / "_testi" / "testi-r-yksikot.json", tmp / "rutiinit" / "TESTI" / "testi-r-yksikot.json")
    for l, t in TEXTS.items():
        f = tmp / "content" / l / "TESTI" / "rutiinit" / "testi-r-yksikot.json"
        f.parent.mkdir(parents=True); f.write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
    expect("the test texts fit the template", all(not rutiini_sivu.problems(TPL, t) for t in TEXTS.values()), [rutiini_sivu.problems(TPL, t) for t in TEXTS.values()])
    broken = json.loads(json.dumps(TEXTS["fi"])); del broken["variantit"]["cm2-m2"]; del broken["virheet"]["kerrottu"]; broken["variantit"]["kmh-ms"]["ratkaisu"].pop(); broken["variantit"]["kmh-ms"]["kysymys"] += " {{x}}"
    clash = json.loads(json.dumps(TPL)); clash["varianttia"][0]["muuttujat"]["a"] = {}
    expect("101.1a: a variable named a or sn is refused ({{a}} and {{sn}} are the answer's)", any("may not be named" in x for x in rutiini_sivu.problems(clash, TEXTS["fi"])))
    dot = json.loads(json.dumps(TEXTS["fi"])); dot["variantit"]["kmh-ms"]["kysymys"] += " $\\text{J/(kg\u00b7K)}$"
    expect("101.1a: a middle dot inside \\text{} is refused (KaTeX draws it as a red macro)", any("middle dot" in x for x in rutiini_sivu.problems(TPL, dot)))
    found = rutiini_sivu.problems(TPL, broken)
    expect("a text file that lacks a variant, a feedback, a step or names an unknown placeholder is found", len(found) >= 4 and any("cm2-m2" in x for x in found) and any("kerrottu" in x for x in found)
           and any("seven steps" in x for x in found) and any("{{x}}" not in x and "x" in x for x in found), found)

    # ---- a harness page: the page's own body, styles and scripts ----
    site = tmp / "site"; site.mkdir()
    for f in ("site.css", "virhe.js", "lesson.js", "rutiini.js"): shutil.copy(ROOT / "templates" / f, site / f)
    shutil.copytree(ROOT / "templates" / "vendor" / "katex", site / "vendor" / "katex")
    trans = {l: (lambda d: (lambda k, **kw: d_get(d, k)))(lang_json[l]) for l in LANGS}

    def d_get(d, k):
        for part in k.split("."): d = d[part]
        return d

    def build_page(l):
        data = rutiini_sivu.data("TESTI", l, trans[l], root=tmp / "rutiinit", text_root=tmp / "content")
        body = rutiini_sivu.page_body("TESTI", data)
        html = ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title>'
                '<link rel="stylesheet" href="site.css"></head><body><div class="page"><main class="reading rutiini-page" id="sisalto"><h1>%s</h1>%s</main></div></body></html>'
                % (l[:2], data["t"]["title"], body))
        (site / f"{l}.html").write_text(rutiini_sivu.add_scripts(html), encoding="utf-8")
        return data
    data = {l: build_page(l) for l in LANGS}
    _h = '<link rel="stylesheet" href="../site.css"></head><body></body>'
    _up, _fi = rutiini_sivu.add_scripts(_h, "../"), rutiini_sivu.add_scripts(_h.replace("../", ""))
    expect("a page of another language links the shared assets with the ../ prefix (46.4), the Finnish page without",
           'href="../vendor/katex/katex.min.css"' in _up and 'src="../vendor/katex/katex.min.js"' in _up and 'src="../virhe.js"' in _up and 'src="../rutiini.js"' in _up
           and 'src="vendor/katex/katex.min.js"' in _fi and 'href="vendor/katex/katex.min.css"' in _fi and 'src="rutiini.js"' in _fi and '../' not in _fi, (_up, _fi))
    expect("the page carries the table and the texts as JSON, nothing else of the answers", len(data["fi"]["cards"][0]["varianttia"]) == 2 and data["fi"]["key"] == "ruukkilabra:testi-rutiinit"
           and len(data["fi"]["cards"][0]["varianttia"][0]["rivit"]) >= 50)
    expect("a language without texts gets no page", rutiini_sivu.data("TESTI", "sv", trans["fi"], root=tmp / "rutiinit", text_root=tmp / "content") is None)

    # ---- browser ----
    with sync_playwright() as pw:
        browser = launch(pw)

        def open_page(l, width=360, storage=True, ctx=None):
            ctx = ctx or browser.new_context(viewport={"width": width, "height": 800}, locale="fi-FI")
            page = ctx.new_page(); errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto((site / f"{l}.html").as_uri()); page.wait_for_selector(".rutiini-kortti form.check")
            return ctx, page, errors

        def form(page): return page.locator(".rutiini-kortti form.check").first
        def info(page): return page.evaluate("() => { const f = document.querySelector('form.check'); return { a: f.dataset.answer, exact: f.dataset.exact === '1', text: document.querySelector('.rutiini-teksti').innerText, unit: f.dataset.unit }; }")
        def answer(page, text):
            page.fill(".rutiini-kortti input", text); page.click(".rutiini-kortti form.check button"); return page.inner_text(".rutiini-kortti output")
        def fmt_in(a): return a.replace(".", ",")

        ctx, page, errors = open_page("fi")
        expect("fi: the page draws a task with its field, unit, Tarkista and Uusi tehtävä", form(page).count() == 1 and page.locator(".rutiini-uusi").inner_text() == fi["new"] and page.locator("form.check button").inner_text() == lang_json["fi"]["lesson"]["check"]
               and page.locator(".rutiini-kortti h2").inner_text() == "Yksikönmuunnokset", errors)
        expect("the model solution is shut until the first check", page.locator("details.solution").is_hidden())
        expect("101.1a: a unit written with a middle dot is \\cdot, not a red macro", page.evaluate("() => window.flRutiini.unit('J/(kg\u00b7K)')") == "\\text{J/(kg}\\cdot\\text{K)}")
        units = page.evaluate("() => ['\\u03a9', 'k\\u03a9', '\\u00b5F', 'mAh', 'keV', 'T', 'mSv'].map((u) => { const e = document.createElement('span'); katex.render(window.flRutiini.unit(u), e, { throwOnError: false }); return [u, window.flRutiini.unit(u), e.querySelectorAll('[style*=\\'#cc0000\\']').length + e.querySelectorAll('.katex-error').length]; })")
        expect("101.1b: the new units typeset without a red macro; ohm is \\Omega, mAh one word", all(x[2] == 0 for x in units) and units[0][1] == "\\Omega" and units[1][1] == "\\text{k}\\Omega" and units[3][1] == "\\text{mAh}", units)
        fn = page.evaluate("""() => { const F = window.flRutiini, J = window.flJudge, P = window.flParse, t = (u) => { const e = document.createElement('span'); katex.render(F.unit(u) || 'x', e, { throwOnError: false }); return e.querySelectorAll('[style*="#cc0000"],.katex-error').length; };
            return { red: ['\u00b0', '\u00b0C', 'dB', '\u20ac', 'snt/kWh', 'Mpc', 's^-1'].map(t), one: F.unit('1'),
                fmt: [F.format('4.01e-16', 'fi'), F.format('3.10e15', 'en')], parse: ['1,2·10^-5', '4,01·10⁻¹⁶', '3,10·10^15', '1.2e-5'].map(P),
                ok: [J('1,2·10⁻⁵', 1.20e-5, 0.02, '1', 1e-7, false).state, J('4,01·10^-16', 4.01e-16, 0.02, 'J', 1e-18, false).state, J('0', 4.01e-16, 0.02, 'J', 1e-18, false).state, J('0', 4.0e-16, 0, 'J', 1e-17, true).state] }; }""")
        expect("103.1: the display units typeset without a red macro, a unitless unit is empty", not any(fn["red"]) and fn["one"] == "", fn)
        expect("103.1: tiny and huge numbers are shown, read and judged", fn["fmt"] == ["4{,}01\\cdot10^{-16}", "3.10\\cdot10^{15}"] and fn["parse"] == [1.2e-5, 4.01e-16, 3.1e15, 1.2e-5]
               and fn["ok"][:2] == ["ok", "ok"] and "ok" not in fn["ok"][2:], fn)
        gold = page.evaluate("""() => { const F = window.flRutiini; return [F.format('1.39', 'fi'), F.format('1.39', 'en'), F.format('1.39', 'fi-easy'), F.format('0.00250', 'fi'), F.format('25000', 'fi'),
            F.format('1.5e4', 'fi'), F.format('1.50E+4', 'en'), F.format('120', 'fi'), F.step('1.39'), F.step('0.00250'), F.step('250'), F.digits('0,0025'), F.digits('0,00250'), F.digits('1200'), F.digits('12,0'),
            F.digits('1,39e3'), F.unit('m/s'), F.unit('kg*m/s^2'), F.unit('cm^2'), F.unit('%')]; }""")
        expect("number formats, last digit, significant digits, units", gold == ["1{,}39", "1.39", "1{,}39", "0{,}00250", "25\\,000", "1{,}5\\cdot10^{4}", "1.50\\cdot10^{4}", "120", 0.01, 0.00001, 1, 2, 3, 0, 3, 3,
                                                                              "\\text{m/s}", "\\text{kg}\\cdot\\text{m/s}^{2}", "\\text{cm}^{2}", "\\%"], gold)
        i = info(page)
        for _ in range(200):  # draw until the task is a km/h one with a decimal comma (a whole-number draw has none)
            if "km/h" in i["text"] and "," in page.inner_text(".rutiini-teksti"): break
            page.click(".rutiini-uusi"); i = info(page)
        expect("fi: the task shows its numbers with a decimal comma in KaTeX", "," in page.inner_text(".rutiini-teksti") and ("km/h" in i["text"] or "cm" in i["text"]) and "{{" not in i["text"] and "$" not in i["text"], i["text"])
        # a wrong answer that is the instance's own error value
        out = answer(page, "abc")
        expect("not a number: the number text", out == lang_json["fi"]["js"]["check_number"], out)
        # the error value 'ei-muunnosta' is the number of the task: read it from the text
        shown = page.evaluate("() => document.querySelector('.rutiini-teksti annotation').textContent")
        shown = re.search(r"(\d+(?:\{,\}\d+)?)\\,", shown)
        out = answer(page, shown.group(1).replace("{,}", ",") if shown else "0")
        expect("an error value of the template gets the template's feedback", out in TEXTS["fi"]["virheet"].values(), out)
        expect("the solution opens after the first check", page.locator("details.solution").is_visible())
        expect("the counter counts the first check: 0/1", page.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 0/1", page.locator(".rutiini-laskuri").inner_text())
        out = answer(page, fmt_in(i["a"]))
        expect("the right answer: Oikein", out in (lang_json["fi"]["js"]["correct"], rutiini_sivu.esc(fi["sn_note"].replace("{{n}}", "3"))) or out.startswith("Arvo on oikein"), out)
        expect("a second check does not count again", page.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 0/1")
        page.click(".rutiini-uusi")
        expect("Uusi tehtävä: the focus moves to the task text", page.evaluate("() => document.activeElement.classList.contains('rutiini-teksti')"))
        i2 = info(page)
        out = answer(page, fmt_in(i2["a"]))
        expect("a right first check counts: 1/2", page.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 1/2" and out, page.locator(".rutiini-laskuri").inner_text())
        stored = page.evaluate("(k) => localStorage.getItem(k)", key.replace("fy1", "testi"))
        sj = json.loads(stored)
        expect("the key holds counts only", sj == {"v": 1, "t": {"testi-r-yksikot": {"n": 2, "ok": 1, "viimeiset": [0, 1]}}} and "abc" not in stored and i2["a"] not in stored.replace('"', ""), stored)
        page.reload(); page.wait_for_selector("form.check")
        expect("a reload keeps the counts", page.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 1/2", page.locator(".rutiini-laskuri").inner_text())
        expect("the clear button is there once there is something", page.locator("#rutiini-tyhjenna").is_visible() and page.locator("#rutiini-tyhjenna").inner_text() == fi["clear"])
        page.click("#rutiini-tyhjenna")
        expect("clearing removes the key and the counter", page.evaluate("(k) => localStorage.getItem(k)", "ruukkilabra:testi-rutiinit") is None and page.locator(".rutiini-laskuri").is_hidden() and page.locator("#rutiini-tyhjenna").is_hidden())
        # the last 20 only
        for n in range(23):
            i3 = info(page); answer(page, fmt_in(i3["a"]) if n % 2 == 0 else "0,5"); page.click(".rutiini-uusi")
        l20 = json.loads(page.evaluate("(k) => localStorage.getItem(k)", "ruukkilabra:testi-rutiinit"))["t"]["testi-r-yksikot"]
        expect("the last twenty and the totals", len(l20["viimeiset"]) == 20 and l20["n"] == 23 and l20["ok"] == 12 and page.locator(".rutiini-laskuri").inner_text() == "Heti oikein: %d/20" % sum(l20["viimeiset"]), l20)
        # no repeat before the bag is empty
        seen, repeat = set(), 0
        for n in range(120):
            t = page.inner_text(".rutiini-teksti") + "|" + page.evaluate("() => document.querySelector('form.check').dataset.answer")
            repeat += t in seen; seen.add(t); page.click(".rutiini-uusi")
        expect("120 draws: no task twice", repeat == 0, repeat)
        # the significant digits note, only for the variant that asks for it
        got_note, got_none = False, False
        for n in range(80):
            i4 = info(page)
            if "km/h" in i4["text"]:
                two = "%.2g" % float(i4["a"])
                if "e" not in two and abs(float(two) - float(i4["a"])) / float(i4["a"]) < 0.015 and len(two.replace(".", "").lstrip("0")) == 2:
                    out = answer(page, two.replace(".", ","))
                    got_note = got_note or out == fi["sn_note"].replace("{{n}}", "3")
            else:
                out = answer(page, fmt_in(i4["a"])); got_none = got_none or out == lang_json["fi"]["js"]["correct"]
            page.click(".rutiini-uusi")
        expect("T7 only in the variant that asks for it (and the other variant says Oikein)", got_note and got_none, (got_note, got_none))
        expect("no script error", not errors, errors)
        ctx.close()

        # two error values whose 2 % windows overlap: the nearer one gives the feedback, whatever the order of the list
        d = json.loads(json.dumps(data["fi"]))
        for v in d["cards"][0]["varianttia"]:
            for row in v["rivit"]:
                x = float(row[2]) * 2
                row[4] = [["kerrottu", "%.4g" % x], ["ei-muunnosta", "%.4g" % (x * 1.015)]]
        html = (site / "fi.html").read_text(encoding="utf-8")
        start = html.index('<script id="rutiini-data" type="application/json">'); start = html.index(">", start) + 1
        (site / "lahella.html").write_text(html[:start] + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + html[html.index("</script>", start):], encoding="utf-8")
        ctx, page, errors = open_page("lahella")
        x = float(info(page)["a"]) * 2
        out = answer(page, fmt_in("%.4g" % (x * 1.015)))
        expect("overlapping error values: the nearer one's feedback, though it is second in the list", out == TEXTS["fi"]["virheet"]["ei-muunnosta"], out)
        out = answer(page, fmt_in("%.4g" % x))
        expect("overlapping error values: the first one's own value still gets its feedback", out == TEXTS["fi"]["virheet"]["kerrottu"], out)
        ctx.close()

        # layout at 360 and 1280, solution open
        for w in (360, 1280):
            ctx, page, errors = open_page("fi", w)
            answer(page, "0")
            r = page.evaluate("""() => { const d = document.documentElement, small = [...document.querySelectorAll('.rutiini-kortti button, .rutiini-kortti input, .rutiini-kortti summary')].filter((e) => e.getBoundingClientRect().height < 40).map((e) => e.tagName),
                clipped = [...document.querySelectorAll('.rutiini-kortti .katex-display, .rutiini-kortti .steps p, .rutiini-kortti .rutiini-teksti')].filter((e) => e.scrollWidth > e.clientWidth + 1).length,
                fs = [...document.querySelectorAll('.rutiini-kortti p, .rutiini-kortti .steps p')].map((e) => parseFloat(getComputedStyle(e).fontSize)), card = document.querySelector('.rutiini-kortti').getBoundingClientRect().width;
                return { over: d.scrollWidth - d.clientWidth, small, clipped, minfs: Math.min(...fs), card }; }""")
            g = page.evaluate("""() => { const k = [...document.querySelectorAll('.rutiini-kortti .katex')];
                return { glued: document.querySelectorAll('.rutiini-kortti .math-glue').length, loose: k.map((e) => e.closest('.math-glue') ? e : (e.parentNode.childNodes.length === 1 && !e.parentNode.className ? e.parentNode : e)).filter((e) => (e.nextSibling && e.nextSibling.nodeType === 3 && /^[,.;:!?)\\]]/.test(e.nextSibling.data)) || (e.previousSibling && e.previousSibling.nodeType === 3 && /\\($/.test(e.previousSibling.data))).map((e) => e.textContent), red: document.querySelectorAll('.rutiini-kortti .katex-error, .rutiini-kortti .katex [style*="#cc0000"]').length, lone: [...document.querySelectorAll('.rutiini-kortti .steps p')].filter((e) => /^[\\s.,;:)]+$/.test(e.textContent)).length }; }""")
            expect(f"101.1a {w} px: punctuation stays with its formula, none alone in a paragraph", g["glued"] > 0 and not g["loose"] and g["lone"] == 0 and g["red"] == 0, g)
            expect(f"{w} px: no sideways scroll, controls at least 40 px, nothing clipped, text 15 px or more", r["over"] <= 0 and not r["small"] and r["clipped"] == 0 and r["minfs"] >= 15, r)
            ctx.close()

        # English and fi-easy
        ctx, page, errors = open_page("en")
        tex = ""
        for n in range(30):
            tex = page.evaluate("() => [...document.querySelectorAll('.rutiini-teksti annotation')].map((e) => e.textContent).join(' ')")
            if re.search(r"\d\.\d", tex): break
            page.click(".rutiini-uusi")
        expect("en: a decimal point (no {,}), English texts", re.search(r"\d\.\d", tex) and "{,}" not in tex and page.locator(".rutiini-uusi").inner_text() == "New task" and page.locator("form.check button").inner_text() == lang_json["en"]["lang_check" if False else "lesson"]["check"], tex)
        answer(page, "0"); expect("en: the counter in English", page.locator(".rutiini-laskuri").inner_text() == "Correct first time: 0/1")
        ctx.close()
        ctx, page, errors = open_page("fi-easy")
        for _ in range(200):  # same: a km/h task that shows a decimal comma
            t = page.inner_text(".rutiini-teksti")
            if "km/h" in t and "," in t: break
            page.click(".rutiini-uusi")
        expect("fi-easy: Uusi tehtävä and a decimal comma", page.locator(".rutiini-uusi").inner_text() == "Uusi tehtävä" and "," in page.inner_text(".rutiini-teksti"), page.inner_text(".rutiini-teksti"))
        ctx.close()

        # storage blocked: the page still works
        ctx = browser.new_context(viewport={"width": 360, "height": 800})
        ctx.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
        ctx, page, errors = open_page("fi", ctx=ctx)
        i = info(page); out = answer(page, fmt_in(i["a"]))
        expect("storage blocked: the task still checks", out and page.locator("details.solution").is_visible() and not errors, (out, errors))
        ctx.close()

        # ?ratkaisut=1 opens the solution
        ctx = browser.new_context(viewport={"width": 360, "height": 800}); page = ctx.new_page(); page.goto((site / "fi.html").as_uri() + "?ratkaisut=1"); page.wait_for_selector("form.check")
        expect("?ratkaisut=1 shows the solution at once", page.locator("details.solution").is_visible())
        ctx.close()
        for l in LANGS:     # no test saw the raw key "teacher_mode" on the page (work queue 125.3): every language, the real text
            ctx = browser.new_context(viewport={"width": 360, "height": 800}); page = ctx.new_page(); page.goto((site / f"{l}.html").as_uri() + "?ratkaisut=1"); page.wait_for_selector(".teacher-note")
            note = page.locator(".teacher-note").all_inner_texts()
            want = json.loads((ROOT / "lang" / f"{l}.json").read_text(encoding="utf-8"))["js"]["teacher_mode"]
            expect(f"125.3: {l}: ?ratkaisut=1 shows the teacher's note as text, not its key", note == [want] and "teacher_mode" not in page.locator("body").inner_text(), note); ctx.close()

        # ---- chemistry (work queue 125.3): the litre, a text keyboard where the answer needs an e, and a solution that differs by context
        ctx, page, errors = open_page("fi")
        units_ = page.evaluate("() => [window.flRutiini.unit('mol/l'), window.flRutiini.unit('ml'), window.flRutiini.unit('g/mol')]")
        expect("125.3: the litre is a sans-serif l, other units are as before", units_ == ["\\text{mol/}\\textsf{l}", "\\textsf{ml}", "\\text{g/mol}"], units_)
        ctx.close()

        # ---- choice tasks and a variant's picture (work queue 46.8): course TESTV from rutiinit/_testi/testi-r-valinta.json ----
        import struct, zlib
        tid = "testi-r-valinta"
        vt = rutiini.load(rutiini.RUTIINIT / "_testi" / f"{tid}.json"); vt["kurssi"] = "TESTV"; vt["varianttia"][1]["kuva"] = "pics/testv/mittakaava.png"
        (tmp / "rutiinit" / "TESTV").mkdir(parents=True); (tmp / "rutiinit" / "TESTV" / f"{tid}.json").write_text(json.dumps(vt), encoding="utf-8")
        pics = tmp / "assets" / "pics" / "testv"; pics.mkdir(parents=True)
        W, H = 240, 90
        ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
        rows = b"".join(b"\x00" + bytes(1 + (x // 24) % 2 if 20 < y < 70 else 0 for x in range(W)) for y in range(H))
        (pics / "mittakaava.png").write_bytes(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 3, 0, 0, 0)) + ch(b"PLTE", bytes([255, 255, 255, 30, 90, 160, 200, 220, 240])) + ch(b"IDAT", zlib.compress(rows)) + ch(b"IEND", b""))
        (site / "pics" / "testv").mkdir(parents=True); shutil.copy(pics / "mittakaava.png", site / "pics" / "testv" / "mittakaava.png")
        old_pics = rutiini.PICS; rutiini.PICS = tmp / "assets" / "pics"
        vtexts = {"fi": {"v": 1, "nimi": "Valintatehtävät", "variantit": {
            "sn-maara": {"tilanne": {"lanka": "Langan pituus on $ {{l}}\\,\\text{m}$.", "rata": "Radan pituus on $ {{l}}\\,\\text{m}$."}, "kysymys": "Montako merkitsevää numeroa luvussa on?",
                         "vaihtoehdot": {"n1": "Yksi merkitsevä numero", "n2": "Kaksi merkitsevää numeroa", "n3": "Kolme merkitsevää numeroa", "n4": "Neljä merkitsevää numeroa"},
                         "ratkaisu": ["**Annettu ja kysytty.** $l={{l}}\\,\\text{m}$.", "**Periaate.** Nollasta eroava ensimmäinen numero alkaa.", "**Kaava.** Ei kaavaa.", "**Muunnokset.** Ei tarvita.", "**Sijoitus.** Luku {{l}}.", "**Vastaus.** {{a}}.", "**Järkevyys.** Loppunolla kuuluu lukuun."]},
            "suunta": {"tilanne": {"matka": "Matka on $ {{v}}\\,\\text{km}$.", "reitti": "Reitin pituus on $ {{v}}\\,\\text{km}$."}, "kysymys": "Miten muunnat matkan metreiksi?", "kuva_alt": "Mittakaava, jossa vuorottelevat sinisen sävyn palkit kuvaavat kilometrejä.",
                       "vaihtoehdot": {"kerro": "Kerrotaan luvulla $1000$", "jaa": "Jaetaan luvulla $1000$", "ei-muunnosta": "Luku pysyy samana"},
                       "ratkaisu": ["**Annettu ja kysytty.** $v={{v}}\\,\\text{km}$.", "**Periaate.** Kilometri on tuhat metriä.", "**Kaava.** $s=1000\\,v$.", "**Muunnokset.** $1\\,\\text{km}=1000\\,\\text{m}$.", "**Sijoitus.** $s=1000\\cdot{{v}}$.", "**Vastaus.** {{a}}.", "**Järkevyys.** Metrejä on enemmän kuin kilometrejä."]}},
            "virheet": {"liian-vahan": "Lue myös nollat, jotka tulevat nollasta eroavan numeron jälkeen.", "nollat": "Alussa olevat nollat eivät ole merkitseviä.", "vaara-suunta": "Metrejä on enemmän kuin kilometrejä.", "ei-muunnosta": "Yksikkö vaihtuu, joten luku muuttuu."}}}
        vtexts["en"] = json.loads(json.dumps(vtexts["fi"], ensure_ascii=False).replace("Valintatehtävät", "Choice tasks").replace("Mittakaava, jossa vuorottelevat sinisen sävyn palkit kuvaavat kilometrejä.", "A scale whose alternating blue bars stand for kilometres."))
        vtexts["fi-easy"] = vtexts["fi"]
        for l, t in vtexts.items():
            f = tmp / "content" / l / "TESTV" / "rutiinit" / f"{tid}.json"; f.parent.mkdir(parents=True); f.write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
        expect("the choice texts fit their template", all(not rutiini_sivu.problems(vt, t) for t in vtexts.values()), [rutiini_sivu.problems(vt, t) for t in vtexts.values()])
        noalt = json.loads(json.dumps(vtexts["fi"])); del noalt["variantit"]["suunta"]["kuva_alt"]; noopt = json.loads(json.dumps(vtexts["fi"])); del noopt["variantit"]["sn-maara"]["vaihtoehdot"]["n3"]; nofb = json.loads(json.dumps(vtexts["fi"])); del nofb["virheet"]["nollat"]
        stray = json.loads(json.dumps(vtexts["fi"])); stray["variantit"]["sn-maara"]["kuva_alt"] = "x"
        expect("a missing alt text, a missing option label, a missing option feedback and an alt text without a picture are found",
               any("kuva_alt" in x for x in rutiini_sivu.problems(vt, noalt)) and any("vaihtoehdot" in x for x in rutiini_sivu.problems(vt, noopt)) and any("nollat" in x for x in rutiini_sivu.problems(vt, nofb))
               and any("no kuva" in x for x in rutiini_sivu.problems(vt, stray)))
        for l in LANGS:
            d = rutiini_sivu.data("TESTV", l, trans[l], root=tmp / "rutiinit", text_root=tmp / "content")
            body = rutiini_sivu.page_body("TESTV", d)
            (site / f"v-{l}.html").write_text(rutiini_sivu.add_scripts('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title><link rel="stylesheet" href="site.css"></head><body><div class="page"><main class="reading rutiini-page" id="sisalto"><h1>t</h1>%s</main></div></body></html>' % (l[:2], body)), encoding="utf-8")
        td = rutiini_sivu.data("TESTV", "fi", trans["fi"], root=tmp / "rutiinit", text_root=tmp / "content")["cards"][0]["varianttia"]
        expect("the table carries the options and the picture as [path, width, height]; the right answer of a row is an option id",
               td[1]["kuva"] == ["pics/testv/mittakaava.png", W, H] and "kuva" not in td[0] and [o[0] for o in td[0]["vaihtoehdot"]] == ["n1", "n2", "n3", "n4"] and td[1]["rivit"][0][2] == "kerro", td[1]["kuva"])
        rutiini.PICS = old_pics

        def vpage(l, width=360):
            ctx = browser.new_context(viewport={"width": width, "height": 900}, locale="fi-FI"); pg = ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto((site / f"v-{l}.html").as_uri()); pg.wait_for_selector(".rutiini-kortti form.check")
            return ctx, pg, errs

        def draw(pg, want):   # new tasks until one is of the wanted kind ("sn": the digits task, "suunta": the one with the picture)
            for _ in range(200):
                has_pic = pg.locator("img.rutiini-kuva").count() == 1
                if has_pic == (want == "suunta"): return True
                pg.click(".rutiini-uusi")
            return False
        ctx, pg, errs = vpage("fi")
        expect("choice: a task with radio buttons, their labels, no text field, and Tarkista waiting for a choice", draw(pg, "sn") and pg.locator(".rutiini-kortti input[type=radio]").count() == 4 and pg.locator(".rutiini-kortti input[type=text]").count() == 0
               and pg.locator("form.check button").is_disabled() and pg.locator("[role=radiogroup]").count() == 1, errs)
        labels = pg.locator(".rutiini-vaihtoehto").all_inner_texts()
        expect("the option labels are the text file's, in some order", sorted(x.strip() for x in labels) == sorted(["Yksi merkitsevä numero", "Kaksi merkitsevää numeroa", "Kolme merkitsevää numeroa", "Neljä merkitsevää numeroa"]), labels)
        shown = pg.evaluate("() => [document.querySelector('.rutiini-teksti annotation').textContent, document.querySelector('form.check').dataset.answer]")
        digits = re.search(r"([\d{},]+)\\,", shown[0]).group(1).replace("{,}", ".")
        right = "n%d" % rutiini.count_sn(digits)
        expect("the form's answer is the id of the option with the shown number of digits", shown[1] == right, (shown, right))
        wrong = next(x for x in ("n1", "n2", "n3", "n4") if x != right)
        pg.check(f"input[value={wrong}]", force=True); expect("choosing enables the button", pg.locator("form.check button").is_enabled())
        pg.click("form.check button"); out = pg.inner_text("form.check output")
        expect("a wrong option gets its own feedback, the solution opens and the counter says 0/1", out in vtexts["fi"]["virheet"].values() and pg.locator("details.solution").is_visible() and pg.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 0/1", out)
        pg.check(f"input[value={right}]", force=True); pg.click("form.check button")
        expect("the right option says Oikein, the choices lock, a second check does not count", pg.inner_text("form.check output") == lang_json["fi"]["js"]["correct"] and pg.locator("input[type=radio]").first.is_disabled() and pg.locator(".rutiini-laskuri").inner_text() == "Heti oikein: 0/1")
        sol = pg.locator("details.solution .steps").text_content()
        expect("{{a}} in the solution is the label of the right option", {"n1": "Yksi merkitsevä numero", "n2": "Kaksi merkitsevää numeroa", "n3": "Kolme merkitsevää numeroa", "n4": "Neljä merkitsevää numeroa"}[right] in sol, sol)
        stored = pg.evaluate("(k) => localStorage.getItem(k)", "ruukkilabra:testv-rutiinit")
        expect("storage: counts only, no option or number", json.loads(stored) == {"v": 1, "t": {tid: {"n": 1, "ok": 0, "viimeiset": [0]}}}, stored)
        seen_orders = set()
        for _ in range(40):
            pg.click(".rutiini-uusi")
            if draw(pg, "sn"): seen_orders.add(tuple(x.strip() for x in pg.locator(".rutiini-vaihtoehto").all_inner_texts()))
        expect("the order of the options changes from task to task", len(seen_orders) > 3, len(seen_orders))
        expect("choice: no script error", not errs, errs); ctx.close()
        for l, alt_word in (("fi", "Mittakaava"), ("en", "A scale"), ("fi-easy", "Mittakaava")):
            for w in (360, 1280):
                ctx, pg, errs = vpage(l, w)
                expect(f"{l} {w} px: a task with a picture shows the image with width, height and the alt text of the language", draw(pg, "suunta") and pg.locator("img.rutiini-kuva").count() == 1, errs)
                pg.wait_for_function("() => { const i = document.querySelector('img.rutiini-kuva'); return i && i.complete; }")
                im = pg.evaluate("""() => { const i = document.querySelector('img.rutiini-kuva'), c = document.querySelector('.rutiini-kortti').getBoundingClientRect(), r = i.getBoundingClientRect(), d = document.documentElement,
                    small = [...document.querySelectorAll('.rutiini-vaihtoehto')].filter((e) => e.getBoundingClientRect().height < 40).length;
                    return { alt: i.alt, w: i.getAttribute('width'), h: i.getAttribute('height'), nat: i.naturalWidth, inside: r.left >= c.left - 1 && r.right <= c.right + 1, over: d.scrollWidth - d.clientWidth, small, ratio: r.width / r.height }; }""")
                expect(f"{l} {w} px: alt text, size attributes, loaded, inside the card, no sideways scroll, options at least 40 px tall, aspect kept",
                       im["alt"].startswith(alt_word) and (im["w"], im["h"]) == (str(W), str(H)) and im["nat"] == W and im["inside"] and im["over"] <= 0 and im["small"] == 0 and abs(im["ratio"] - W / H) < 0.05, im)
                if l == "fi" and w == 360:
                    right = pg.evaluate("() => document.querySelector('form.check').dataset.answer")
                    pg.check(f"input[value={right}]", force=True); pg.click("form.check button")
                    pg.screenshot(path=str(tmp / "valinta-kuva-360.png"), full_page=True)
                    if "--keep-shots" in sys.argv: shutil.copy(tmp / "valinta-kuva-360.png", pathlib.Path(sys.argv[sys.argv.index("--keep-shots") + 1]) / "valinta-kuva-360.png")
                ctx.close()
        ctx, pg, errs = vpage("fi", 360)
        draw(pg, "sn")
        if "--keep-shots" in sys.argv: pg.screenshot(path=str(pathlib.Path(sys.argv[sys.argv.index("--keep-shots") + 1]) / "valinta-360.png"), full_page=True)
        ctx.close()
        browser.close()
finally:
    shutil.rmtree(tmp, ignore_errors=True)

sys.exit(1 if fails else 0)
