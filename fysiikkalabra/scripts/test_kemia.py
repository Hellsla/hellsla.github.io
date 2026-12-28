"""The chemistry pages at site/ke/ (teacher 2026-12-28, scripts/kemia.py, docs/KEMIA_PLAN.md).
Usage: python scripts/test_kemia.py [site]

  - kemia/curriculum.json is valid, and the check catches a missing text, a wrong lesson id, a theme at an unknown
    chapter and a module without an icon
  - KE1-KE6 carry the goals and core contents of LOPS 2019 word for word (docs/lops2019/kemia/eperusteet-kemia-lops2019.json)
  - site/ke/index.html has one tile per module, each one link to its page with the module's icon, code, title and question;
    every module page names its credits, lists every chapter as a card and shows the goals and the core contents
  - the header says "Lukion kemia", there is no language menu, and every relative link and file of a page resolves
    (the shared files and the physics site's pages one folder up)
  - no chemistry page is a link target that does not exist, and the physics front page is unchanged by the folder
Then in a browser at 360 and 1440 px: no horizontal scroll on the front page and on a module page, and the tiles show.
Exit status 1 on any failure."""
import copy, html, json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kemia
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

# the pages
if not (KE / "index.html").is_file():
    fails.append(f"{KE.relative_to(SITE.parent)}/index.html is missing (python scripts/build.py)")
else:
    home = (KE / "index.html").read_text(encoding="utf-8")
    tiles = re.findall(r'<li><a class="tile" href="([^"]+)"[^>]*>(.*?)</a></li>', home, re.S)
    check([h for h, _ in tiles] == [f"{c}.html" for c, _ in kemia.modules(d)], f"front page tiles: {[h for h, _ in tiles]}")
    for (href, inner), (code, m) in zip(tiles, kemia.modules(d)):
        check(inner.lstrip().startswith("<svg"), f"{code}: the tile does not start with its icon")
        for want in (code, m["title"], m["question"]):
            check(html.escape(want, quote=True) in inner, f"{code}: the tile lacks {want!r}")
    check(len(re.findall(r"<h1\b", home)) == 1, "front page: exactly one h1")
    pages = ["index.html"] + [f"{c}.html" for c, _ in kemia.modules(d)]
    for name in pages:
        f = KE / name
        if not f.is_file(): fails.append(f"ke/{name} is missing"); continue
        t = f.read_text(encoding="utf-8")
        check(f'<small>{html.escape(d["_site"]["subtitle"])}</small>' in t, f"ke/{name}: the header does not say {d['_site']['subtitle']}")
        check("fl-languages" not in t, f"ke/{name}: the language menu's marker is on the page")
        check('<a href="../index.html">' in t, f"ke/{name}: no crumb back to the front page of the site")
        want_url = "https://ruukkilab.fi/ke/" + ("" if name == "index.html" else name)
        check(f'<link rel="canonical" href="{want_url}">' in t, f"ke/{name}: canonical is not {want_url}")
        for attr, v in re.findall(r'\b(href|src)="([^"]*)"', t):
            if re.match(r"[a-z]+:|#|//", v) or not v: continue
            target = (KE / v.split("#")[0].split("?")[0]).resolve()
            check(target.exists(), f"ke/{name}: {attr} {v} leads nowhere")
    for code, m in kemia.modules(d):
        f = KE / f"{code}.html"
        if not f.is_file(): continue
        t = f.read_text(encoding="utf-8")
        check(f"<h1>{html.escape(m['title'])}</h1>" in t, f"{code}: h1")
        check(len(re.findall(r'<li class="soon ch-card', t)) == len(m["lessons"]), f"{code}: {len(m['lessons'])} chapter cards expected")
        check(not re.search(r'<li class="live ch-card', t), f"{code}: a chapter is linked although no chemistry lesson is published")
        for th in m.get("themes", []): check(html.escape(th["title"]) in t, f"{code}: theme {th['title']!r} is not on the page")
        for g in m.get("tavoitteet", []) + m.get("keskeiset_sisallot", []): check(html.escape(g) in t, f"{code}: {g[:40]!r} is not on the page")
        if m["type"] != "paikallinen": check(f"{code} · {m['op']} op" in t, f"{code}: credits are not in the heading row")
    check('href="ke/' not in (SITE / "index.html").read_text(encoding="utf-8"), "the physics front page links to ke/ (needs the teacher's decision, docs/KEMIA_PLAN.md)")

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sync_playwright = None; print("playwright missing: browser checks skipped")
    if sync_playwright:
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for width in (360, 1440):
                pg = br.new_page(viewport={"width": width, "height": 900})
                for name in ("index.html", "KE3.html"):
                    pg.goto((KE / name).as_uri()); pg.wait_for_load_state("load")
                    over = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    check(over <= 1, f"ke/{name} at {width} px: horizontal scroll of {over} px")
                    check(pg.evaluate("getComputedStyle(document.body).fontFamily.length > 0 && !!document.querySelector('link[href*=\"site.css\"]').sheet"), f"ke/{name} at {width} px: site.css did not load")
                check(pg.goto((KE / "index.html").as_uri()) is not None and pg.locator("a.tile:visible").count() == len(kemia.modules(d)), f"ke/index.html at {width} px: not every tile shows")
                pg.close()
            br.close()

print("\n".join(fails) or f"ok: {len(kemia.modules(d))} chemistry modules, {sum(len(m['lessons']) for _, m in kemia.modules(d))} chapters planned")
sys.exit(1 if fails else 0)
