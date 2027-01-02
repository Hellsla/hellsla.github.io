"""The chemistry pages at site/ke/ (teacher 2026-12-28, scripts/kemia.py, docs/KEMIA_PLAN.md).
Usage: python scripts/test_kemia.py [site]

  - kemia/curriculum.json is valid, and the check catches a missing text, a wrong lesson id, a theme at an unknown
    chapter and a module without an icon
  - KE1-KE6 carry the goals and core contents of LOPS 2019 word for word (docs/lops2019/kemia/eperusteet-kemia-lops2019.json)
  - the pipeline knows ke1-7 (courses.py), its science review gets the chemistry guardrails, and \\ce parses with mhchem on
    chemistry pages only
  - a published chapter is a linked card and its page resolves; the others are "tulossa"
  - site/ke/index.html has one tile per module, each one link to its page with the module's icon, code, title and question;
    every module page names its credits, lists every chapter as a card and shows the goals and the core contents
  - the header says "Lukion kemia", there is no language menu, and every relative link and file of a page resolves
    (the shared files and the physics site's pages one folder up)
  - no chemistry page is a link target that does not exist, and the physics front page is unchanged by the folder
  - each translated language (content/<lang>/courses.json "_chemistry") has the same pages in site/<lang>/ke/ with its
    own texts (English goals and core contents = the official LOPS 2019 English), and the language menus of the
    chemistry pages lead to each other; a language without the translation has no pages and no link to them
Then in a browser at 360 and 1440 px: no horizontal scroll on the front page and on a module page, and the tiles show.
Exit status 1 on any failure."""
import copy, html, json, re, subprocess, sys, tempfile, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kemia, courses, review_packet, check_i18n, i18n
from courses import ROOT

SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
KE = SITE / kemia.FOLDER
fails = []
def check(ok, msg):
    if not ok: fails.append(msg)

d = kemia.load()
check(not kemia.validate(d), f"kemia/curriculum.json: {kemia.validate(d)}")
def broken(change):
    c = copy.deepcopy(d); change(c); return kemia.validate(c)
check(broken(lambda c: c["KE1"].pop("question")), "validate: a module without a question passes")
check(broken(lambda c: c["KE3"]["lessons"][2].update(id="ke3-9")), "validate: a wrong lesson id passes")
check(broken(lambda c: c["KE4"]["themes"].append({"title": "x", "first": "ke4-99"})), "validate: a theme at an unknown chapter passes")
check(broken(lambda c: c.update(KE8=dict(c["KE1"], lessons=[{"id": "ke8-1", "title": "x"}], themes=[]))), "validate: a module without an icon passes")
check(broken(lambda c: c["_site"].pop("subtitle")), "validate: a missing page text passes")

# LOPS 2019 word for word
def plain(x): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (x or {}).get("fi", "") if isinstance(x, dict) else x or ""))).strip()
lops = json.loads((ROOT / d["_source"]["modules"]).read_text(encoding="utf-8"))
national = {m["koodi"]["arvo"]: m for m in lops["moduulit"]}
check(set(national) == {c for c, m in kemia.modules(d) if m["type"] != "paikallinen"}, "the national modules are not exactly those of LOPS 2019")
for code, m in national.items():
    mine = d.get(code, {})
    check(mine.get("title") == plain(m["nimi"]), f"{code}: title differs from LOPS")
    check(mine.get("op") == int(m["laajuus"]), f"{code}: credits differ from LOPS")
    check((mine.get("type") == "pakollinen") == bool(m["pakollinen"]), f"{code}: required/optional differs from LOPS")
    check(mine.get("tavoitteet") == [plain(x) for x in m["tavoitteet"]["tavoitteet"]], f"{code}: goals differ from LOPS")
    check(mine.get("keskeiset_sisallot") == [plain(x) for x in m["sisallot"][0]["sisallot"]], f"{code}: core contents differ from LOPS")
    check(len(mine.get("lessons", [])) == 8 * mine.get("op", 0), f"{code}: {8 * mine.get('op', 0)} chapters expected for {mine.get('op')} op")

# the lesson pipeline reads kemia/curriculum.json (plan step 3); the physics lists stay physics only
check(courses.course_of("ke1-7") == "KE1" and courses.slot("ke1-7").get("id") == "ke1-7", "courses: ke1-7 is not a lesson of KE1")
check(courses.course("KE1")["paths"]["content"] == ROOT / "content/fi/KE1", "courses: the folder of KE1")
check(courses.is_chemistry("ke1-7") and courses.is_chemistry("KE1") and not courses.is_chemistry("fy1-1"), "courses: is_chemistry")
check(not [c for c in courses.codes() if c.startswith("KE")], "courses.codes() lists a chemistry module among the physics ones")
g = review_packet.guardrails("ke1-7")
check("docs/chemistry-guardrails.md" in g and "chemistry-reviewer" in g, "review_packet: a chemistry lesson lacks the chemistry guardrails and reviewer")
check("chemistry" not in review_packet.guardrails("fy1-1"), "review_packet: a physics lesson got the chemistry guardrails")

# mhchem: \ce parses in a chemistry folder only, and only chemistry pages load it
ce = "$\\ce{2H2 + O2 -> 2H2O}$ ja $\\pu{18,02 g/mol}$"
with tempfile.TemporaryDirectory() as tmp:
    for name, ok in (("content/fi/KE1/ke1-7", True), ("content/fi/FY1/fy1-1", False)):
        f = pathlib.Path(tmp) / name; f.mkdir(parents=True); (f / "lesson.md").write_text(ce)
        r = subprocess.run([sys.executable, str(ROOT / "scripts/check_latex.py"), str(f)], capture_output=True, text=True)
        check((r.returncode == 0) == ok, f"check_latex: \\ce in {name} " + (f"is rejected: {r.stdout[-300:]}" if ok else "passes without mhchem on the page"))
katex = '<script src="../vendor/katex/katex.min.js"></script><script src="../vendor/katex/contrib/auto-render.min.js"></script>'
check(kemia._with_mhchem(katex).index("mhchem.min.js") < kemia._with_mhchem(katex).index("auto-render"), "mhchem is not loaded between KaTeX and auto-render")
check((ROOT / "templates" / kemia.MHCHEM).is_file(), f"templates/{kemia.MHCHEM} is missing")
check(not [p.name for p in SITE.glob("*.html") if "mhchem" in p.read_text(encoding="utf-8")], "a physics page loads mhchem")

# translations: check_i18n asks for all of it or nothing
def tr_errors(tr, lang="en"):
    errs = []; check_i18n.check_chemistry(lang, tr, errs, []); return errs
langs = []
for lang in i18n.languages()[1:]:
    f = ROOT / "content" / lang / "courses.json"
    tr = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}
    if not kemia.translated(tr, lang): continue
    langs.append(lang)
    check(not tr_errors(tr, lang), f"{lang}: {tr_errors(tr, lang)}")
    for change, what in ((lambda c: c["KE1"].pop("question"), "question"), (lambda c: c["KE3"]["lessons"].pop("ke3-9"), "lesson title"),
                         (lambda c: c["KE4"]["themes"].pop(), "theme"), (lambda c: c["_chemistry"].pop("subtitle"), "page text")):
        c = copy.deepcopy(tr); change(c); check(tr_errors(c, lang), f"{lang}: check_i18n passes a missing {what}")
check(not tr_errors({}), "check_i18n: a language without chemistry is an error")
en = json.loads((ROOT / "content/en/courses.json").read_text(encoding="utf-8")) if "en" in langs else {}
def official(x): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x.get("en", "")))).strip()
for code, m in national.items():
    if not en: break
    check(en[code]["title"] == official(m["nimi"]), f"{code}: the English title differs from LOPS")
    check(en[code]["tavoitteet"] == [official(x) for x in m["tavoitteet"]["tavoitteet"]], f"{code}: the English goals differ from LOPS")
    check(en[code]["keskeiset_sisallot"] == [official(x) for x in m["sisallot"][0]["sisallot"]], f"{code}: the English core contents differ from LOPS")


def local(code, m, tr):
    """The module as a language's pages show it."""
    if not tr: return m
    t = tr[code]
    return dict(m, **{k: t[k] for k in ("title", "question", "tavoitteet", "keskeiset_sisallot") if k in m},
                themes=[{"title": x} for x in t["themes"]], lessons=[dict(l, title=t["lessons"][l["id"]]) for l in m["lessons"]])


def check_pages(lang):
    """The pages of one language: site/ke/ or site/<lang>/ke/."""
    pre = "" if lang == "fi" else f"{lang}/"; KE = SITE / pre / kemia.FOLDER; label = f"{pre}ke"
    tr = json.loads((ROOT / "content" / lang / "courses.json").read_text(encoding="utf-8")) if pre else {}
    s = tr.get("_chemistry") or d["_site"]; mods = [(c, local(c, m, tr)) for c, m in kemia.modules(d)]
    if not (KE / "index.html").is_file():
        fails.append(f"{label}/index.html is missing (python scripts/build.py)"); return
    home = (KE / "index.html").read_text(encoding="utf-8")
    tiles = re.findall(r'<li><a class="tile" href="([^"]+)"[^>]*>(.*?)</a></li>', home, re.S)
    check([h for h, _ in tiles] == [f"{c}.html" for c, _ in mods], f"{label} front page tiles: {[h for h, _ in tiles]}")
    for (href, inner), (code, m) in zip(tiles, mods):
        check(inner.lstrip().startswith("<svg"), f"{label} {code}: the tile does not start with its icon")
        for want in (code, m["title"], m["question"]):
            check(html.escape(want, quote=True) in inner, f"{label} {code}: the tile lacks {want!r}")
    check(len(re.findall(r"<h1\b", home)) == 1, f"{label} front page: exactly one h1")
    built = sorted(p.stem for p in KE.glob("*.html") if "-" in p.stem)   # the published chapters: linked, the rest "tulossa"
    for name in ["index"] + [c for c, _ in mods] + built:
        f = KE / f"{name}.html"; where = f"{label}/{name}.html"
        if not f.is_file(): fails.append(f"{where} is missing"); continue
        t = f.read_text(encoding="utf-8")
        check(f'<small>{html.escape(s["subtitle"])}</small>' in t, f"{where}: the header does not say {s['subtitle']}")
        check("fl-languages" not in t, f"{where}: the language menu's marker is on the page")
        check(('class="lang-menu"' in t) == bool(langs), f"{where}: the language menu")
        if "-" not in name: check('<a href="../index.html">' in t, f"{where}: no crumb back to the front page of the site")
        else: check("mhchem.min.js" in t, f"{where}: mhchem missing")
        want_url = f"https://ruukkilab.fi/{pre}ke/" + ("" if name == "index" else f"{name}.html")
        check(f'<link rel="canonical" href="{want_url}">' in t, f"{where}: canonical is not {want_url}")
        for attr, v in re.findall(r'\b(href|src)="([^"]*)"', re.sub(r"<script(?![^>]*\bsrc=)[^>]*>.*?</script>", "", t, flags=re.S)):
            if re.match(r"[a-z]+:|#|//", v) or not v: continue
            path, _, anchor = v.partition("#")
            target = (KE / path.split("?")[0]).resolve()
            check(target.exists(), f"{where}: {attr} {v} leads nowhere")
            if anchor.startswith("unavailable-") and target.is_file():
                check(f'id="{anchor}"' in target.read_text(encoding="utf-8"), f"{where}: {v}: no such note")
    import rutiini_sivu   # the KE module's routine page exists exactly when a template has passed its three reviews (125.3)
    for code, _ in mods:
        want = bool(rutiini_sivu.published(code)[0]) and all(rutiini_sivu.texts_file(code, lang, i).is_file() for i in rutiini_sivu.published(code)[0])
        check((KE / f"{code}-rutiinit.html").is_file() == want, f"{label}/{code}-rutiinit.html: {'missing' if want else 'built without a reviewed template'}")
    for code, m in mods:
        f = KE / f"{code}.html"
        if not f.is_file(): continue
        t = f.read_text(encoding="utf-8")
        check(f"<h1>{html.escape(m['title'])}</h1>" in t, f"{label}/{code}: h1")
        mine = [l["id"] for l in m["lessons"] if l["id"] in built]
        check(len(re.findall(r'<li class="soon ch-card', t)) == len(m["lessons"]) - len(mine), f"{label}/{code}: {len(m['lessons']) - len(mine)} chapters should be \"tulossa\"")
        check(len(re.findall(r'<li class="live ch-card(?! me-tile)', t)) == len(mine) and all(f'href="{i}.html"' in t for i in mine), f"{label}/{code}: the published chapters {mine} are not the linked cards")
        for th in m.get("themes", []): check(html.escape(th["title"]) in t, f"{label}/{code}: theme {th['title']!r} is not on the page")
        for g in m.get("tavoitteet", []) + m.get("keskeiset_sisallot", []): check(html.escape(g) in t, f"{label}/{code}: {g[:40]!r} is not on the page")
        if m["type"] != "paikallinen": check(f"{code} · {m['op']} " in t, f"{label}/{code}: credits are not in the heading row")


# the pages
sync_ok = False
if not (KE / "index.html").is_file():
    fails.append(f"{KE.relative_to(SITE.parent)}/index.html is missing (python scripts/build.py)")
else:
    for lang in ["fi"] + langs: check_pages(lang)
    for lang in i18n.languages()[1:]:
        if lang in langs: continue
        check(not (SITE / lang / kemia.FOLDER).exists(), f"{lang}: chemistry pages without a translation")
    check('href="ke/' not in (SITE / "index.html").read_text(encoding="utf-8"), "the physics front page links to ke/ (needs the teacher's decision, docs/KEMIA_PLAN.md)")

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sync_playwright = None; print("playwright missing: browser checks skipped")
    sync_ok = bool(sync_playwright)
    if sync_playwright:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for width in (360, 1440):
                pg = br.new_page(viewport={"width": width, "height": 900})
                for name in [f"{p}{n}" for p in [""] + [f"../{l}/ke/" for l in langs] for n in ("index.html", "KE3.html")]:
                    pg.goto((KE / name).resolve().as_uri()); pg.wait_for_load_state("load")
                    over = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    check(over <= 1, f"ke/{name} at {width} px: horizontal scroll of {over} px")
                    check(pg.evaluate("getComputedStyle(document.body).fontFamily.length > 0 && !!document.querySelector('link[href*=\"site.css\"]').sheet"), f"ke/{name} at {width} px: site.css did not load")
                check(pg.goto((KE / "index.html").as_uri()) is not None and pg.locator("a.tile:visible").count() == len(kemia.modules(d)), f"ke/index.html at {width} px: not every tile shows")
                pg.close()
            br.close()

# Concept cards (work queue 125.2): a chemistry module's cards are on the chemistry pages only, the physics cards on the
# physics pages only; one student's deck (ruukkilabra:kortit) holds both by card id.
import concept_cards
check(not concept_cards.errors(), f"concept_cards.errors(): {concept_cards.errors()[:5]}")
for dl in ("fi", "en"):
    check(concept_cards.modules(dl, chem=True) == ["KE1"], f"{dl}: the chemistry card modules are {concept_cards.modules(dl, chem=True)}, not KE1")
    check(not [c for c in concept_cards.modules(dl) if c.startswith("KE")], f"{dl}: a chemistry module among the physics card modules")
check(len(concept_cards.cards_of("KE1", "fi")) == 58, f"KE1 has {len(concept_cards.cards_of('KE1', 'fi'))} cards, the teacher approved 58")
fi_ids = [c["id"] for c in concept_cards.cards_of("KE1", "fi")]
check(fi_ids == [c["id"] for c in concept_cards.cards_of("KE1", "en")], "KE1: the English cards are not the Finnish ones, id for id")
physics_ids = {c["id"] for m in concept_cards.modules("fi") for c in concept_cards.cards_of(m, "fi")}
check(not physics_ids & set(fi_ids), "a card id is in both subjects (the deck is keyed by it)")
glossary = {g["term"].lower() for g in json.loads((ROOT / "glossary.json").read_text(encoding="utf-8"))}
missing = [c["kasite"] for c in concept_cards.cards_of("KE1", "fi") if c["kasite"].lower() in
           ("kemikaali", "lähteen arviointi", "sentrifugointi", "$r_\\mathrm{f}$-arvo", "yhdisteen moolimassa", "kidevesi", "tilavuusprosentti", "ppm") and c["kasite"].lower() not in glossary]
check(not missing, f"glossary.json lacks {missing}")

for lang in ["fi"] + langs:
    pre = "" if lang == "fi" else f"{lang}/"; K = SITE / pre / kemia.FOLDER; app = K / concept_cards.APP
    if not app.is_file(): fails.append(f"{pre}ke/{concept_cards.APP} is missing"); continue
    a = app.read_text(encoding="utf-8")
    files = json.loads(html.unescape(re.search(r"data-files='([^']*)'", a).group(1)))
    want = "kortit/ke1.json" if lang != "en" else "kortit/en/ke1.json"
    check(files == {"KE1": want}, f"{pre}ke/{concept_cards.APP}: the data files are {files}")
    check(len(re.findall(r'class="kc-item"', a)) == 58 and "mhchem.min.js" in a, f"{pre}ke/{concept_cards.APP}: the static list of 58 cards (with mhchem)")
    check("fysiik" not in a.split("<main", 1)[1].lower() and "physics" not in a.split("<main", 1)[1].split("</main>")[0].lower(), f"{pre}ke/{concept_cards.APP} speaks of physics")
    check('href="kaavat.html"' not in a.split("<main", 1)[1].split("</main>")[0], f"{pre}ke/{concept_cards.APP}: a physics page link in the page's head")
    physics = (SITE / pre / concept_cards.APP).read_text(encoding="utf-8")
    check("ke1" not in physics.lower(), f"{pre}{concept_cards.APP}: chemistry cards on the physics page")
    for name in ("index", "KE1", "KE2", "ke1-7"):
        t = (K / f"{name}.html").read_text(encoding="utf-8")
        check(f'<a href="{concept_cards.APP}">' in t and f'href="../{concept_cards.APP}"' not in t, f"{pre}ke/{name}.html: the menu's concept link is not the chemistry page")
    m1 = (K / "KE1.html").read_text(encoding="utf-8")
    check('me-tile kc-deck' in m1 and f'href="{concept_cards.APP}?moduuli=KE1"' in m1, f"{pre}ke/KE1.html: no review deck box")
    check('kc-deck' not in (K / "KE2.html").read_text(encoding="utf-8"), f"{pre}ke/KE2.html: a deck box without cards")
    l7 = (K / "ke1-7.html").read_text(encoding="utf-8")
    check('id="kertaa-kasitteet"' in l7 and 'data-kortti="ke1-' in l7, f"{pre}ke/ke1-7.html: no concept cards")
    index = json.loads((K / "haku" / f"{lang}.json").read_text(encoding="utf-8"))
    ks = [r for r in index["r"] if r["t"] == "k"]
    check(any(r["n"] == concept_cards.cards_of("KE1", lang)[0]["kasite"] for r in ks), f"{pre}ke search: the card concepts are missing")

if sync_ok:   # the app in a browser over http (it reads the card files): topics, one chapter, the shared deck
    import functools, http.server, threading
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_port}/"
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 390, "height": 844})
        pg.goto(base + "ke/kasitteet.html"); pg.evaluate("localStorage.setItem('ruukkilabra:kortit', JSON.stringify({'fy1-x': {tila: 'kertaa'}, 'ke1-mooli': {tila: 'kertaa', osasinPutki: 0}}))")
        pg.reload(); pg.wait_for_selector(".kc-tile")
        check(pg.locator(".kc-tile-code").all_inner_texts() == ["KE1"], f"ke app: modules {pg.locator('.kc-tile-code').all_inner_texts()}")
        pg.goto(base + "ke/kasitteet.html?moduuli=KE1&luku=ke1-7"); pg.wait_for_selector(".kc-study")
        pg.goto(base + "ke/kasitteet.html?moduuli=KE1&pakka=oma"); pg.wait_for_selector(".kc-study")
        check("0/1" in pg.locator(".kc-tally").inner_text().replace(" ", ""), f"ke app: own deck {pg.locator('.kc-tally').inner_text()!r}")
        check("fy1-x" in pg.evaluate("localStorage.getItem('ruukkilabra:kortit')"), "ke app: the physics marks are gone")
        pg.goto(base + "ke/KE1.html"); pg.wait_for_selector(".kc-deck a[href*='pakka=oma']")
        check(pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth") <= 1, "ke/KE1.html at 390: horizontal scroll")
        br.close()
    srv.shutdown()

print("\n".join(fails) or f"ok: {len(kemia.modules(d))} chemistry modules, {sum(len(m['lessons']) for _, m in kemia.modules(d))} chapters planned")
sys.exit(1 if fails else 0)
