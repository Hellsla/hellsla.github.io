"""Jaksopohja (scripts/jaksot.py, teacher 2026-11-12): the units outside the physics modules share one folder layout.

- The real units: every folder of jaksot/ has the common header, the three page modules find their files through
  jaksot.py, a planned unit is on the front page's planned list from its folder alone (the fixture; Droonilab was one until it became Ahjo's course Dronelabra), and no source of a
  unit is left at the old places (the project's root, content/<lang>/).
- A unit without a page module (tests/jaksot/koejakso, a fixture that is never published): its pages come from
  jakso.json alone, a card per file of kohteet/, a language falls back to the Finnish file by file, and the checks
  name a wrong header, page, block, link, item or translation.

  python scripts/test_jaksot.py"""
import copy, json, pathlib, re, shutil, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n, jaksot, local_courses, module_icons
import ahjo, kilparobo, lumatutor

fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: fails += 1

ROOT = jaksot.ROOT

# 1. the real units
ids = jaksot.ids()
expect("the units are folders of jaksot/: Ahjo, Kilparobotiikka and LUMA-tutor among them", {"ahjo", "kilparobo", "lumatutor"} <= set(ids), ids)
expect("every unit and translation has the common header", jaksot.validate(module_icons.ICONS) == [], jaksot.validate(module_icons.ICONS))
expect("the three page modules read their unit from jaksot/", [m.SOURCE for m in (ahjo, kilparobo, lumatutor)] == [jaksot.source(j) for j in ("ahjo", "kilparobo", "lumatutor")]
       and all(m.load()["jakso"]["id"] == j for m, j in ((ahjo, "ahjo"), (kilparobo, "kilparobo"), (lumatutor, "lumatutor"))))
old = [p for p in ([ROOT / f"{n}.json" for n in ("ahjo", "kilparobo", "lumatutor")] + [ROOT / "content" / l / n for l in i18n.languages() for n in ("ahjo", "ahjo.json", "kilparobo.json", "lumatutor", "lumatutor.json")]) if p.exists()]
expect("no unit's source is left at the root or in content/<lang>/", not old, [str(p.relative_to(ROOT)) for p in old])
expect("Ahjo's guides and LUMA-tutor's workshops are items of their units", ahjo.guide_file("ahjo-arduino", i18n.SOURCE) == jaksot.item_dir("ahjo") / "ahjo-arduino.md"
       and len(lumatutor.ws_files()) == len(list(jaksot.item_dir("lumatutor").glob("*.json"))) > 0)
for lang in i18n.languages():   # Dronelabra (teacher 2026-11-12) took Droonilab's place: a course of Ahjo, planned in the registry
    rows = local_courses.planned(lang)
    d = [r for r in rows if r["icon"] == "DRONELABRA"]
    expect(f"{lang}: Dronelabra is on the planned list once, with a title and a sentence; Droonilab and Myytinmurtajat are not", len(d) == 1 and d[0]["title"] == "Dronelabra" and d[0]["text"].endswith(".")
           and not any("yytinmurtaj" in r["title"] or r["icon"] in ("MYYTIT", "DROONILAB") for r in rows), rows)
expect("Dronelabra is a course of Ahjo, not a unit of its own", "droonilab" not in ids and "dronelabra" not in ids and "DRONELABRA" in [c["code"] for c in ahjo.load()["courses"]])
expect("Dronelabra's icon is in the module icons", "DRONELABRA" in module_icons.ICONS and module_icons.file("DRONELABRA").is_file() and "MYYTIT" not in module_icons.ICONS and "DROONILAB" not in module_icons.ICONS)

# 1b. Kilparobotiikka is written as pages of blocks: its five pages are drawn by jaksot.py from jakso.json alone
kd = jaksot.load("kilparobo")
expect("Kilparobotiikka: pages of blocks, the first the course page of the registry", jaksot.generic(kd) and kd["jakso"].get("course") == kilparobo.CODE
       and [p["file"] for p in kd["pages"]] == [kilparobo.PAGE, *kilparobo.SUBPAGES] and jaksot.front_row("kilparobo") is None)
expect("Kilparobotiikka: every block is of the shared library, and the module draws nothing itself", {b["type"] for _, b in jaksot.blocks_of(kd)} <= set(jaksot.BLOCKS)
       and not re.search(r"<(?:section|div|ul|ol|p|h[1-6])\b", pathlib.Path(kilparobo.__file__).read_text()))
body = kilparobo.path_body(kd, lambda rid: None)
expect("Kilparobotiikka: a page's body is the unit's menu with this page marked and its blocks in order", f'<a href="{kilparobo.PATH}" aria-current="page">' in body
       and body.count('<section class="kr-stage"') == 5 and body.index('class="kr-stage-index"') < body.index('id="ohjeet"'))
expect("Kilparobotiikka: a sentence that leads to a page is left out where that page is not built", "ahjo-projektipaivakirja.html" not in kilparobo.season_body(kd)
       and "ahjo-projektipaivakirja.html" in kilparobo.season_body(kd, "ahjo-projektipaivakirja.html") and kilparobo.block(kd, "paivakirja")["more"] not in kilparobo.season_body(kd))
expect("Kilparobotiikka: the start page takes its title block from the course registry", kilparobo.hub_body(kd, '<header id="x"><p class="local-desc">kuvaus</p></header>', "", "").startswith('<header id="x"></header><nav class="ahjo-nav kr-nav"'))

# 1c. Ahjo and LUMA-tutor (work queue 14): every page is a list of blocks of the shared library, and the modules draw nothing
tag = re.compile(r"<(?:section|div|ul|ol|li|p|h[1-6]|a|span|nav|header|table|article|button)\b")
for m, lib in ((ahjo, "lohkot_ahjo.py"), (lumatutor, "lohkot_lumatutor.py")):
    drawn = sorted(set(tag.findall(pathlib.Path(m.__file__).read_text())))
    expect(f"{m.JAKSO}: the page module composes blocks and draws no HTML itself", not drawn, drawn)
    used = set(re.findall(r'"type": "([a-z-]+)"', pathlib.Path(m.__file__).read_text()))
    __import__(lib[:-3])
    expect(f"{m.JAKSO}: every block it composes is registered in the shared library", used and used <= set(jaksot.LIB), used - set(jaksot.LIB))

# 2. a unit without a page module, in a copy of the fixture
T = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-jaksot-"))
real, real_sims = jaksot.DIR, jaksot.SIMS
try:
    shutil.copytree(ROOT / "tests/jaksot", T / "jaksot"); jaksot.DIR = T / "jaksot"
    J = "koejakso"; src = jaksot.source(J); base = json.loads(src.read_text())
    expect("fixture: the unit is valid", jaksot.validate(module_icons.ICONS) == [], jaksot.validate(module_icons.ICONS))
    pages = jaksot.pages(J)
    expect("fixture: two pages from jakso.json, the first named after the unit", [p[0] for p in pages] == ["koejakso.html", "koejakso-turvallisuus.html"])
    body = pages[0][3]
    expect("fixture: one h1, the unit's name over it, the menu marks this page", body.count("<h1>") == 1 and '<p class="ahjo-eyebrow">Koejakso</p>' in body
           and '<a href="koejakso.html" aria-current="page">Aloitus</a>' in body and '<a href="koejakso-turvallisuus.html">Turvallisuus</a>' in body)
    expect("fixture: every block is a section named by its heading, in the file's order", re.findall(r'<section class="ahjo-sec kr-sec" id="([a-z-]+)" aria-labelledby="h-\1"><h2 id="h-\1">', body) == ["mika", "nain", "tyopajat", "lisaa"])
    expect("fixture: steps are a numbered list, a lead stands under its heading", '<p class="ahjo-sec-lead">Kolme askelta.</p><ol class="kr-steps"><li>Ilmoittaudu jaksolle.</li>' in body)
    expect("fixture: one card per file of kohteet/, in their order; an idea says so in words, a ready one says nothing",
           re.findall(r'<li class="kr-card"><h3>([^<]+)(?: <span class="ahjo-tag">([^<]+)</span>)?</h3>', body) == [("Droonin kokoaminen", ""), ("Lentoreitin ohjelmointi", "idea")])
    expect("fixture: an outside link opens in a new tab and says so; a page of the site is a plain link",
           '<a href="https://www.droneinfo.fi/" rel="external noopener" target="_blank">Traficomin droonisivut<span class="visually-hidden"> (avautuu uuteen välilehteen)</span></a>' in body
           and '<li><a href="koejakso-turvallisuus.html">Turvallisuus</a></li>' in body)
    expect("fixture: a card with href is one link", '<li class="kr-card kr-link-card"><a href="koejakso.html"><span class="kr-card-t">Tähystäjä</span>' in pages[1][3])
    expect("fixture: text is escaped", "&lt;b&gt;" in jaksot._block(J, base, {"type": "teksti", "id": "x", "title": "T", "text": ["<b>"]}, i18n.SOURCE))
    expect("fixture: a live unit with pages has its row for the front page", jaksot.front_row(J) == dict(base["front"], href="koejakso.html") and jaksot.planned() == [])

    # a new item is a new file; a language falls back to the Finnish file by file
    (jaksot.item_dir(J) / "kuvaus.json").write_text(json.dumps({"id": "kuvaus", "title": "Ilmakuvaus", "text": "Kuvaat koulun pihan.", "status": "luonnos", "order": 3}, ensure_ascii=False))
    expect("fixture: a new file in kohteet/ is a new card, no code", jaksot.validate() == [] and "Ilmakuvaus <span class=\"ahjo-tag\">luonnos</span>" in jaksot.pages(J)[0][3])
    en = copy.deepcopy(base); en["title"] = "Trial unit"; en["pages"][0]["title"] = "Trial unit"
    (src.parent / "en").mkdir(); (src.parent / "en" / "jakso.json").write_text(json.dumps(en, ensure_ascii=False))
    (src.parent / "en" / "kohteet").mkdir(); (src.parent / "en" / "kohteet" / "reitti.json").write_text(json.dumps({"id": "reitti", "title": "Programming a route", "text": "You program a square.", "status": "idea", "order": 2}))
    b_en = jaksot.pages(J, "en")[0][3]
    expect("fixture: a translation shows its own texts and items, the Finnish where it has none", jaksot.validate() == [] and "<h1>Trial unit</h1>" in b_en and "Programming a route" in b_en and "Droonin kokoaminen" in b_en)
    expect("fixture: a language without the unit's file shows the Finnish", jaksot.pages(J, "fi-easy")[0][1] == "Koejakso")

    # the checks name what is wrong
    def broken(change, part, lang=None):
        f = src if lang is None else src.parent / lang / "jakso.json"; keep = f.read_text()
        d = json.loads(keep); change(d); f.write_text(json.dumps(d, ensure_ascii=False))
        errs = jaksot.validate(module_icons.ICONS); f.write_text(keep)
        return any(part in e for e in errs), errs
    for name, change, part, lang in (
        ("a header with another id", lambda d: d["jakso"].update(id="muu"), "the folder is", None),
        ("an unknown status", lambda d: d["jakso"].update(status="valmis"), "jakso.status", None),
        ("an unknown theme", lambda d: d["jakso"].update(theme="sininen"), "jakso.theme", None),
        ("an extra header field", lambda d: d["jakso"].update(owner="x"), "nothing else", None),
        ("a first page not named after the unit", lambda d: d["pages"][0].update(file="etusivu.html"), "file is koejakso.html", None),
        ("an unknown block type", lambda d: d["pages"][0]["blocks"][0].update(type="kuvio"), "type is one of", None),
        ("two blocks with one id", lambda d: d["pages"][0]["blocks"][1].update(id="mika"), "its own on the page", None),
        ("an http link", lambda d: d["pages"][0]["blocks"][3]["links"][1].update(url="http://example.org/"), "https url", None),
        ("a text block without text", lambda d: d["pages"][0]["blocks"][0].update(text=[]), "text is a list", None),
        ("a planned unit without its front row", lambda d: (d["jakso"].update(status="planned"), d.pop("front")), 'has "front"', None),
        ("an icon that is not a module icon", lambda d: (d["jakso"].update(status="planned"), d["front"].update(icon="EIOLE")), "module_icons.ICONS", None),
        ("a translation with another header", lambda d: d["jakso"].update(status="planned"), "header differs", "en"),
        ("a translation that drops a block", lambda d: d["pages"][0]["blocks"].pop(), "differs from", "en"),
        ("a translation that changes a link", lambda d: d["pages"][0]["blocks"][3]["links"][0].update(href="muu.html"), "stay as in", "en"),
    ):
        ok, errs = broken(change, part, lang)
        expect(f"fixture: {name} is reported", ok, errs)
    bad = jaksot.item_dir(J) / "huono.json"; bad.write_text(json.dumps({"id": "toinen", "title": "T", "text": "x", "status": "kesken"}))
    e = jaksot.validate(); bad.unlink()
    expect("fixture: an item whose id is not its file's name, or with an unknown status, is reported", any("id is the file's name" in x for x in e) and any("status is one of" in x for x in e), e)
    (src.parent / "muut").mkdir(); e = jaksot.validate(); (src.parent / "muut").rmdir()
    expect("fixture: a folder that is neither kohteet/ nor a language is reported", any("a unit's folders are" in x for x in e), e)

    # 71.1 PR 2.4a: the figure, table and comparison blocks
    shutil.rmtree(src.parent / "en")   # the translation is checked above; these blocks are the Finnish file's only
    (src.parent / "kuvat").mkdir(); (src.parent / "kuvat" / "a.svg").write_text('<svg viewBox="0 0 10 10"><title>x</title><circle cx="5" cy="5" r="4"/></svg>')
    (src.parent / "kuvat" / "bad.svg").write_text('<svg><script>alert(1)</script></svg>')
    (src.parent / "kuvat" / "out.svg").write_text('<svg><image href="https://example.org/x.png"/></svg>')
    import base64
    (src.parent / "kuvat" / "p.png").write_bytes(base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="))
    nb = [{"type": "kuvapari", "id": "pr", "title": "A pair", "images": [
              {"file": "p.png", "width": 3, "height": 2, "alt": "A wide dot.", "caption": "Left.", "label": "Left label", "credit": {"text": "Author A, CC BY 4.0", "short": "Author A"}},
              {"file": "p.png", "width": 2, "height": 3, "alt": "A tall dot.", "caption": "Right.", "credit": {"text": "Author B", "url": "https://example.org/b"}}],
           "note": "The scales differ.", "question": "What do you see?"},
          {"type": "kuvapiste", "id": "pd", "title": "A dot", "text": ["One.", "Two."], "image": {"file": "p.png", "width": 4, "height": 4, "alt": "A dark picture with a speck.",
              "caption": "A speck.", "credit": {"text": "Author C", "short": "Author C"}}, "marker": {"x": 0.25, "y": 0.5, "label": "Speck"},
           "zoom": {"file": "p.png", "width": 4, "height": 4, "alt": "The speck, enlarged.", "label": "Zoomed in"}, "question": "Why?"},
          {"type": "kuva", "id": "r", "file": "p.png", "width": 1, "height": 1, "alt": "A dot.", "caption": "Figure 0. A dot.", "wide": True,
           "credit": {"text": "Author, CC BY 4.0", "url": "https://example.org/dot"}},
          {"type": "kuva", "id": "k", "file": "a.svg", "alt": "A circle.", "caption": "Figure 1. A circle."},
          {"type": "kuva", "id": "ks", "file": "a.svg", "alt": "A small circle.", "caption": "Figure 1b.", "size": "small"},
          {"type": "kuva", "id": "km", "file": "a.svg", "alt": "A medium circle.", "caption": "Figure 1c.", "size": "medium"},
          {"type": "kuva", "id": "kd", "file": "a.svg", "alt": "A default circle.", "caption": "Figure 1d.", "size": "default"},
          {"type": "taulukko", "id": "t", "title": "Table", "head": ["Body", "g"], "rows": [["Earth", "$9{,}81\\,\\text{m/s}^2$"], ["Moon", "$1{,}62\\,\\text{m/s}^2$"]]},
          {"type": "vertailu", "id": "v", "title": "Compare", "head": ["Earth", "Moon"], "rows": [{"label": "Gravity", "cells": [{"t": "$9{,}81$", "rel": 1}, {"t": "$1{,}62$", "rel": 0.165}]}]}]
    d2 = json.loads(src.read_text()); d2["pages"][0]["blocks"] += nb; src.write_text(json.dumps(d2, ensure_ascii=False))
    b2 = jaksot.pages(J)[0][3]
    expect("fixture: new blocks are valid", jaksot.validate() == [], jaksot.validate())
    expect("fixture: a picture is inline SVG with its alternative and caption", '<figure class="kr-fig" id="k"><div class="kr-fig-pic" role="img" aria-label="A circle."><svg viewBox' in b2 and "<figcaption>Figure 1. A circle.</figcaption>" in b2)
    expect("fixture: kuva size small and medium add a class; default and none leave the markup as it was",
           '<figure class="kr-fig kr-fig-small" id="ks">' in b2 and '<figure class="kr-fig kr-fig-medium" id="km">' in b2 and '<figure class="kr-fig" id="kd">' in b2)
    expect("fixture: the size classes narrow the figure in the shared CSS", ".kr-fig-small{max-width:22.5rem}" in (ROOT / "templates" / "site.css").read_text())
    expect("fixture: a table has a head, row heads and LaTeX left as written for KaTeX", '<th scope="col">g</th>' in b2 and '<th scope="row">Moon</th><td data-label="g"><span class="kr-cell">$1{,}62\\,\\text{m/s}^2$</span></td>' in b2)
    b3 = jaksot._table_html({"head": ["Body", "Voltage $U$ ($\\text{V}$)", "Start ($^\\circ\\text{C}$)"], "rows": [["a", "1", "2"]]}, "c")
    expect("a card label on a phone is text, not LaTeX (site.css td::before)", 'data-label="Voltage U (V)"' in b3 and 'data-label="Start (°C)"' in b3 and '<th scope="col">Voltage $U$' in b3, b3)
    expect("fixture: a comparison is a table (no script needed) with a bar per value", 'class="kr-table kr-cmp"' in b2 and "--rel:0.165" in b2 and '<th scope="col">Moon</th>' in b2)
    expect("fixture (92.1): a picture pair is two figures in one section, each with its own alt, caption, label and source, the note and the question after them",
           '<section class="ahjo-sec kr-sec kr-pair" id="pr"' in b2 and b2.count('class="kr-fig kr-pair-fig"') == 2 and 'alt="A wide dot."' in b2 and 'alt="A tall dot."' in b2
           and '<h3 class="kr-pair-label">Left label</h3>' in b2 and '<p class="kr-credit">Image: Author A</p>' in b2 and "<figcaption>Right.</figcaption>" in b2
           and '<p class="kr-pair-note">The scales differ.</p><p class="kr-pair-q">What do you see?</p>' in b2)
    expect("fixture (92.1): the pair's columns follow the pictures' proportions (the same height) and its pictures are lazy", "minmax(0,1.500fr) minmax(0,0.667fr)" in b2 and b2.count('loading="lazy"') >= 3)
    expect("fixture (92.1): the pair stands side by side from 44 rem, stacked below, and in print", ".kr-pair .kr-pair-grid{grid-template-columns:var(--cols)}" in (ROOT / "templates" / "site.css").read_text())
    expect("fixture (92.2): a point picture has its marker at the same share of the picture at every width, a zoom, the text and the question after the picture",
           '<section class="ahjo-sec kr-sec kr-dot" id="pd"' in b2 and 'style="--x:25.00%;--y:50.00%"' in b2 and '<span class="kr-dot-label">Speck</span>' in b2
           and '<div class="kr-dot-zoom"><img src="pics/jaksot/koejakso/p.png" alt="The speck, enlarged."' in b2 and '<p class="kr-dot-text">One.</p><p class="kr-dot-text">Two.</p><p class="kr-pair-q">Why?</p>' in b2
           and "<figcaption>A speck.</figcaption>" in b2 and '<p class="kr-credit">Image: Author C</p>' in b2 and ".kr-dot-mark{position:absolute;left:var(--x);top:var(--y)" in (ROOT / "templates" / "site.css").read_text())
    expect("fixture: a raster picture is a local file with its size, a wide class and a credit link",
           '<figure class="kr-fig kr-fig-wide" id="r"><div class="kr-fig-pic"><img src="pics/jaksot/koejakso/p.png" alt="A dot." width="1" height="1" loading="lazy" decoding="async"></div>' in b2
           and '<p class="kr-credit"><a href="https://example.org/dot" rel="external noopener" target="_blank">Author, CC BY 4.0' in b2
           and [f.name for f in jaksot.raster_files(J)] == ["p.png"])
    for name, change, part in (
        ("a raster picture without a size", lambda d: [d["pages"][0]["blocks"][-7].pop("width")], "width and height"),
        ("a picture of an unknown type", lambda d: d["pages"][0]["blocks"][-7].update(file="p.gif"), "an .svg, .jpg"),
        ("a credit with an http link", lambda d: d["pages"][0]["blocks"][-7]["credit"].update(url="http://example.org"), "credit is"),
        ("a picture with a script", lambda d: d["pages"][0]["blocks"][-6].update(file="bad.svg"), "it has a script"),
        ("a picture that points outside", lambda d: d["pages"][0]["blocks"][-6].update(file="out.svg"), "points outside"),
        ("a picture that is not there", lambda d: d["pages"][0]["blocks"][-6].update(file="no.svg"), "no file"),
        ("a picture of an unknown size", lambda d: d["pages"][0]["blocks"][-6].update(size="huge"), "size is one of"),
        ("a wide picture with a size", lambda d: d["pages"][0]["blocks"][-7].update(size="small"), "either wide or"),
        ("a picture without alt", lambda d: d["pages"][0]["blocks"][-6].pop("alt"), "alt"),
        ("a picture pair with one image", lambda d: d["pages"][0]["blocks"][-9]["images"].pop(), "exactly two images"),
        ("a picture pair image without a credit", lambda d: d["pages"][0]["blocks"][-9]["images"][1].pop("credit"), "alt, caption and credit"),
        ("a picture pair image that is an svg", lambda d: d["pages"][0]["blocks"][-9]["images"][0].update(file="a.svg"), "jpg, png or webp"),
        ("a point picture without a marker", lambda d: d["pages"][0]["blocks"][-8].pop("marker"), "marker is"),
        ("a point picture with a marker outside the picture", lambda d: d["pages"][0]["blocks"][-8]["marker"].update(x=1.5), "marker is"),
        ("a point picture without a credit", lambda d: d["pages"][0]["blocks"][-8]["image"].pop("credit"), "alt, caption and credit"),
        ("a point picture whose zoom has no alt", lambda d: d["pages"][0]["blocks"][-8]["zoom"].pop("alt"), "zoom has"),
        ("a table row of the wrong length", lambda d: d["pages"][0]["blocks"][-2]["rows"].append(["x"]), "as many cells"),
        ("a comparison with a bar over 1", lambda d: d["pages"][0]["blocks"][-1]["rows"][0]["cells"][0].update(rel=2), "rel 0..1"),
        ("a comparison with a missing cell", lambda d: d["pages"][0]["blocks"][-1]["rows"][0]["cells"].pop(), "one cell for each"),
    ):
        keep = src.read_text(); dd = json.loads(keep); change(dd); src.write_text(json.dumps(dd, ensure_ascii=False))
        e = jaksot.validate(); src.write_text(keep)
        expect(f"fixture: {name} is reported", any(part in x for x in e), e)
    expect("fixture: a page name the site already has is reported", any("already in use" in x for x in jaksot.validate_pages(J, taken={"koejakso.html"})))

    # 71.1 PR 2.5s: the simulation and the closed box
    jaksot.SIMS = T / "jaksot" / "sims"
    sim = {"type": "simulaatio", "id": "lampo", "title": "Insulation", "lead": "Change the length $L$ and read the value.", "sim": "kokeilu",
           "howto": ["Move the slider $L$."], "model": ["One straight rod."], "calc": ["The rod has the length $L = 5\\,\\text{m}$.", "A second paragraph."]}
    box = {"type": "avattava", "id": "ratkaisu", "summary": "Show the solution", "blocks": [
        {"type": "teksti", "text": ["Given: $m = 2{,}0\\,\\text{kg}$.", "Asked: $F$."]},
        {"type": "lista", "ordered": True, "items": ["Write $F = ma$.", "Substitute."]},
        {"type": "kappale", "text": "$$F = ma = 2{,}0\\,\\text{kg} \\cdot 3{,}0\\,\\text{m/s}^2 = 6{,}0\\,\\text{N}$$"},
        {"type": "taulukko", "caption": "Steps", "head": ["Step", "Result"], "rows": [["1", "$F$"], ["2", "$6{,}0\\,\\text{N}$"]]}]}
    d3 = json.loads(src.read_text()); d3["pages"][1]["blocks"] += [sim, box]; src.write_text(json.dumps(d3, ensure_ascii=False))
    e = jaksot.validate(module_icons.ICONS)
    expect("fixture: a simulation and an avattava are valid", e == [], e)
    b3 = jaksot.pages(J)[1][3]
    expect("fixture: the simulation is a lesson page's card: section #sim, the root with its folder, the strings, p5, sim-embed.js, the sim", 
           '<div class="kr-sim sim-card2" id="lampo"><section id="sim" aria-labelledby="h-lampo"><h2 id="h-lampo">Insulation</h2><div id="sim-root" data-base="sims/koejakso/kokeilu/"></div>' in b3
           and b3.index('id="fl-strings"') < b3.index('src="vendor/p5.min.js"') < b3.index('src="sim-embed.js"') < b3.index('src="sims/koejakso/kokeilu/sim.js"'))
    expect("fixture: the three boxes are closed, in order, with the lesson pages' titles, and the lead stands last",
           re.findall(r'<details class="sim-box"><summary>([^<]+)</summary>', b3) == ["Käyttöohje", "Mallin oletukset", "Laskennan selitys"] and "<details class=\"sim-box\" open" not in b3
           and "<p>The rod has the length $L = 5\\,\\text{m}$.</p><p>A second paragraph.</p>" in b3 and b3.index("sim-info") < b3.index('<div class="sim-lead"><p>Change the length $L$'))
    expect("fixture: the strings are the page's: the js block, the number format, the sim's own block (none here)",
           '"format": {"decimal": ","}' in b3 and '"js": {' in b3 and '"sim": {}' in b3)
    b3en = jaksot.pages(J, "en")[1][3]
    expect("fixture: the boxes and the strings follow the page's language (no new interface text)", 'Assumptions of the model' in b3en and "How to use" in b3en
           and '"decimal": "."' in b3en and "Käyttöohje" not in b3en)
    expect("fixture: an avattava is a closed native details with its summary, the blocks' own markup and no script",
           '<details class="kr-open" id="ratkaisu"><summary>Show the solution</summary><div class="kr-open-body"><p>Given: $m = 2{,}0\\,\\text{kg}$.</p><p>Asked: $F$.</p><ol class="kr-steps"><li>Write $F = ma$.</li>' in b3
           and "<p>$$F = ma = 2{,}0" in b3 and '<table class="kr-table"><caption class="visually-hidden">Steps</caption>' in b3
           and 'class="kr-open" open' not in b3 and "<script" not in b3[b3.index('<details class="kr-open"'):])
    expect("fixture: the simulation and the files it needs are known to the build and to ci_scope", jaksot.sim_uses() == {"koejakso": {"kokeilu": ["koejakso-turvallisuus"]}}
           and jaksot.sim_pub(J, "kokeilu") == "sims/koejakso/kokeilu" and jaksot.sim_blocks(json.loads(src.read_text())) != [])
    for name, change, part in (
        ("a simulation whose folder is not there", lambda d: d["pages"][1]["blocks"][-2].update(sim="puuttuu"), "no simulation assets/sims/koejakso/puuttuu/sim.js"),
        ("a simulation named with a path", lambda d: d["pages"][1]["blocks"][-2].update(sim="../kokeilu"), "name of a folder"),
        ("a lead over 30 words", lambda d: d["pages"][1]["blocks"][-2].update(lead=" ".join(["word"] * 31)), "over 30 words"),
        ("a simulation without a lead", lambda d: d["pages"][1]["blocks"][-2].pop("lead"), "lead of at most"),
        ("a simulation without its calc box", lambda d: d["pages"][1]["blocks"][-2].pop("calc"), "calc is a list"),
        ("a simulation box with an empty paragraph", lambda d: d["pages"][1]["blocks"][-2]["howto"].append(" "), "list of paragraphs"),
        ("a simulation with the card's own id", lambda d: d["pages"][1]["blocks"][-2].update(id="sim"), "card's own"),
        ("two simulations on a page", lambda d: d["pages"][1]["blocks"].insert(0, dict(d["pages"][1]["blocks"][-2], id="toinen")), "one simulation on a page"),
        ("a simulation inside rinnakkain", lambda d: d["pages"][1]["blocks"].append({"type": "rinnakkain", "blocks": [d["pages"][1]["blocks"].pop(-2)]}), "not inside rinnakkain"),
        ("an avattava without a summary", lambda d: d["pages"][1]["blocks"][-1].pop("summary"), "summary is"),
        ("an avattava holding a simulation", lambda d: d["pages"][1]["blocks"][-1]["blocks"].append(dict(sim, id="x")), "type is one of"),
        ("an avattava holding an avattava", lambda d: d["pages"][1]["blocks"][-1]["blocks"].append({"type": "avattava", "summary": "x", "blocks": []}), "type is one of"),
        ("an avattava without blocks", lambda d: d["pages"][1]["blocks"][-1].update(blocks=[]), "blocks is a list"),
        ("a table in an avattava without a caption", lambda d: d["pages"][1]["blocks"][-1]["blocks"][3].pop("caption"), "has a caption"),
        ("a table row of the wrong length in an avattava", lambda d: d["pages"][1]["blocks"][-1]["blocks"][3]["rows"].append(["x"]), "as many cells"),
    ):
        keep = src.read_text(); dd = json.loads(keep); change(dd); src.write_text(json.dumps(dd, ensure_ascii=False))
        e = jaksot.validate(); src.write_text(keep)
        expect(f"fixture: {name} is reported", any(part in x for x in e), e)
    sj = jaksot.sim_folder(J, "kokeilu") / "sim.js"; keep = sj.read_text()
    sj.write_text(keep + "\n__('nappi');\n"); e = jaksot.validate(); sj.write_text(keep)
    expect("fixture: a simulation that uses __() needs its block of lang/fi.json sims", any('has no such block' in x for x in e), e)
    en = copy.deepcopy(json.loads(src.read_text())); en["title"] = "Trial unit"
    (src.parent / "en").mkdir(); (src.parent / "en" / "jakso.json").write_text(json.dumps(en, ensure_ascii=False))
    e = jaksot.validate(); en["pages"][1]["blocks"][-2]["sim"] = "toinen"; (src.parent / "en" / "jakso.json").write_text(json.dumps(en, ensure_ascii=False))
    e2 = jaksot.validate(); shutil.rmtree(src.parent / "en")
    expect("fixture: a translation keeps the simulation's name (and may translate its texts)", e == [] and any("stay as in" in x for x in e2), (e, e2))
finally:
    jaksot.DIR = real; jaksot.SIMS = real_sims; shutil.rmtree(T, ignore_errors=True)
expect("the fixture is not a unit of the site", "koejakso" not in jaksot.ids())

# 71.1 PR 2.2a: a unit whose header names a course (not Kilparobotiikka's own module) is found by course_unit
expect("course_unit finds the unit whose header names the course, and none for a course without one",
       jaksot.course_unit("KILPAROBO") == "kilparobo" and jaksot.course_unit("NONE") is None)

# 71.5 B1: a unit taught in English (TSC) is English content in every site language: marked lang="en", never Finnish soft hyphens
import tablefit
tsc = "transatlantic"
expect("an English-taught unit is English-only in fi and fi-easy, not in en; a Finnish unit is not", jaksot.english_only(tsc, "fi") and jaksot.english_only(tsc, "fi-easy")
       and not jaksot.english_only(tsc, "en") and not jaksot.english_only("kilparobo", "fi"))
for lang in ("fi", "fi-easy", "en"):
    for name, _title, _lead, sub in jaksot.pages(tsc, lang, {"head": ""}):
        page_html = f'<html lang="{"en" if lang == "en" else "fi"}"><body>{sub}</body></html>'
        fitted = tablefit.fit(page_html, tablefit.finnish_page(page_html))
        expect(f"{lang}/{name}: no Finnish soft hyphens in the English unit's page", "\u00ad" not in fitted and (lang == "en" or 'class="kr-en" lang="en"' in sub), name)
fi_table = '<html lang="fi"><table><tr><th>satunnaisvirhe</th></tr></table></html>'
expect("a Finnish page still gets its table hyphenation", "\u00ad" in tablefit.fit(fi_table, tablefit.finnish_page(fi_table)))
# 71.5 B3: a picture's credit is one short line and the whole source in a closed details; nothing of the text is lost
cr = {"text": "A picture. Image credit: NASA/JPL-Caltech/MSSS. Source: NASA. Licence text.", "url": "https://example.org/x"}
expect("credit_short: taken from 'Image credit: X.', given, or empty", jaksot.credit_short(cr) == "NASA/JPL-Caltech/MSSS" and jaksot.credit_short(dict(cr, short="NASA")) == "NASA"
       and jaksot.credit_short({"text": "Author, CC BY 4.0"}) == "")
for b in jaksot.load(tsc)["pages"][0]["blocks"]:
    if b["type"] == "kuva" and b.get("credit"):
        html = jaksot.pages(tsc, i18n.SOURCE, {"head": ""})[0][3]
        expect(f'{b["file"]}: short line "Image: ..." and the whole credit text in a closed details', f'<p class="kr-credit">Image: {jaksot.credit_short(b["credit"])}</p>' in html
               and '<details class="kr-credit-more"><summary>Source and licence</summary>' in html and jaksot.esc(b["credit"]["text"]) in html, b["file"])

# 71.8b (B 355): a lesson page with stages (TSC Lesson 2): one stage bar and a section per stage, every block in exactly one stage,
# nothing of the content dropped, closed boxes for what is read on demand; a page without stages is drawn as before
LESSON = "transatlantic-lesson-2.html"
td = jaksot.load(tsc); lp = next(p for p in td["pages"] if p["file"] == LESSON)
lhtml = next(h for n, _t, _l, h in jaksot.pages(tsc, i18n.SOURCE, {"head": ""}) if n == LESSON)
expect("Lesson 2 has stages and the unit validates", bool(lp.get("stages")) and jaksot.validate_pages(tsc) == [], jaksot.validate_pages(tsc))
expect("the stage bar has one chip per stage, the sections follow, the script is linked once", lhtml.count('class="jk-stagebar"') == 1
       and lhtml.count('<section class="jk-stage"') == len(lp["stages"]) == lhtml.count('<li><a href="#s-') and lhtml.count("jakso-vaiheet.js") == 1)
expect("the stages are Start, Learn, Investigate, Challenge, Exercises, Wrap-up (B 355)", [s["title"] for s in lp["stages"]] == ["Start", "Learn", "Investigate", "Challenge", "Exercises", "Wrap-up"])

IGNORE = {"id", "type", "file", "sim", "href", "url", "class", "list_class", "from", "variant", "icon", "status", "ordered", "open", "width", "height", "size", "wide", "rel", "phase", "who", "photos", "refs"}
def strings(x, key=""):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in IGNORE: yield from strings(v, k)
    elif isinstance(x, list):
        for v in x: yield from strings(v, key)
words = [w for w in strings(lp["blocks"]) if w.strip()] + [s["title"] for s in lp["stages"]]
missing = [w[:60] for w in words if jaksot.esc(w) not in lhtml]
expect(f"every text of Lesson 2 ({len(words)} strings) is in the rendered page", not missing, missing[:3])
dup = [b["id"] for b in lp["blocks"] if b.get("id") and b["type"] not in ("simulaatio", "kappale") and lhtml.count(f'id="{b["id"]}"') != 1]
expect("a block is never shown twice", not dup, dup)
ids_in = [b["id"] for b in lp["blocks"] if b["type"] in jaksot.SECTIONS and b.get("open") is False]
expect("a block with open: false is a closed box with its title (and the number of its rows or items), not a section", all(re.search(rf'<details class="jk-more[^"]*" id="{i}"><summary>', lhtml) for i in ids_in) and len(ids_in) >= 5, ids_in)
expect("an exercise and its solution are one card", lhtml.count('<article class="jk-task">') == 6 and all(f'id="sol-ex{k}"' in lhtml.split('<article class="jk-task">')[k] for k in range(1, 7)))
expect("the pages without stages are drawn as before (no stage bar)", all("jk-stagebar" not in h for n, _t, _l, h in jaksot.pages(tsc, i18n.SOURCE, {"head": ""}) if n != LESSON and not any(q.get("stages") for q in jaksot.load(tsc)["pages"] if q["file"] == n)))
good = copy.deepcopy(lp)
def bad(mut):
    p = copy.deepcopy(good); mut(p); return jaksot._stage_problems("t", p)
expect("a stage check: no errors for the real page", jaksot._stage_problems("t", good) == [])
expect("a stage check: a block in no stage, in two stages, an unknown block, one stage only, a task that is not a solution",
       bool(bad(lambda p: p["stages"][0]["blocks"].remove("question"))) and bool(bad(lambda p: p["stages"][1]["blocks"].append("question")))
       and bool(bad(lambda p: p["stages"][0]["blocks"].append("nope"))) and bool(bad(lambda p: p.update(stages=p["stages"][:1])))
       and bool(bad(lambda p: p["stages"][4]["blocks"][0].update(task=["ex1", "ex2"]))) and bool(bad(lambda p: p["stages"][0].update(blocks=["question", {"x": 1}]))))

# "menu": false keeps a page out of the unit's menu (98.3: project pages are reached from their cards)
_m = {"ui": {"nav_label": "N"}, "pages": [{"file": "u.html", "nav": "One", "title": "One"}, {"file": "u-two.html", "nav": "Two", "title": "Two"},
      {"file": "u-proj.html", "nav": "Proj", "title": "Proj", "menu": False}]}
expect("menu: false leaves a page out of the menu, the others stay", (lambda h: "u-two.html" in h and "u-proj.html" not in h)(jaksot.menu(_m, "u.html")))
expect("menu: false page still shows the menu of the others", "u-two.html" in jaksot.menu(_m, "u-proj.html"))

# 71.10a: one file per lesson page in lessons/, merged after jakso.json's own pages by lesson number
real_dir = jaksot.DIR; T2 = pathlib.Path(tempfile.mkdtemp(prefix="fysiikkalabra-lessons-"))
try:
    shutil.copytree(ROOT / "tests/jaksot", T2 / "jaksot"); jaksot.DIR = T2 / "jaksot"
    J = "koejakso"; src = jaksot.source(J); ld = src.parent / jaksot.LESSONS; ld.mkdir()
    def lesson(n, **kw): return dict({"file": f"{J}-lesson-{n}.html", "nav": f"Lesson {n}", "title": f"Lesson {n}", "lead": "Lead.", "blocks": [{"type": "teksti", "id": f"t{n}", "title": "T", "text": ["x"]}]}, **kw)
    base0 = jaksot.load(J)["pages"]; names0 = [p["file"] for p in base0]
    for n in (3, 1): (ld / f"lesson-{n:02d}.json").write_text(json.dumps(lesson(n)))
    names = [p["file"] for p in jaksot.load(J)["pages"]]
    expect("lessons/: the pages come after jakso.json's own, by lesson number (03 written before 01)", names == names0 + [f"{J}-lesson-1.html", f"{J}-lesson-3.html"], names)
    expect("lessons/: a lesson file is a built page and the unit stays valid", [p[0] for p in jaksot.pages(J)][-2:] == [f"{J}-lesson-1.html", f"{J}-lesson-3.html"] and jaksot.validate(module_icons.ICONS) == [], jaksot.validate(module_icons.ICONS))
    def errs_with(name, page):
        f = ld / name; f.write_text(json.dumps(page)); e = jaksot.validate(module_icons.ICONS); f.unlink(); return e
    expect("lessons/: a file without a number in its name is an error", any("lesson-NN.json" in e for e in errs_with("lesson-x.json", lesson(2))))
    expect("lessons/: a page whose file names another number is an error", any("lesson-5.html" in e for e in errs_with("lesson-04.json", lesson(5))))
    expect("lessons/: a page with no file is an error", any("file is" in e for e in errs_with("lesson-04.json", {k: v for k, v in lesson(4).items() if k != "file"})))
    (ld / "lesson-07.json").write_text(json.dumps(lesson(7))); (ld / "lesson-07-copy.json").write_text(json.dumps(lesson(7)))
    expect("lessons/: the same lesson number twice is an error", any("lesson-NN.json" in e or "also in" in e for e in jaksot.validate(module_icons.ICONS)))
    (ld / "lesson-07-copy.json").unlink()
    expect("lessons/: a lesson page that repeats another lesson's page name is an error", any("also in" in e for e in errs_with("lesson-09.json", lesson(1))) or any("lesson-9.html" in e for e in errs_with("lesson-09.json", lesson(1))))
    (ld / "lesson-07.json").unlink()
    expect("lessons/: an empty folder changes nothing", ([f.unlink() for f in ld.glob("*.json")], [p["file"] for p in jaksot.load(J)["pages"]] == names0)[1])
finally:
    jaksot.DIR = real_dir; shutil.rmtree(T2, ignore_errors=True)

print("\nall jaksot tests passed" if not fails else f"\n{fails} FAILED"); sys.exit(1 if fails else 0)

