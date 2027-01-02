"""Front page, module pages and language links of the built site (teacher 2026-10-29, "etusivu ja moduulinavigaatio").
Usage: python scripts/test_home.py [site]

For every language, from the pages that are actually in site/ (so nothing here hardcodes a publication count):
  - the bento front page (restyle 1a, teacher 2026-12-06, B 287; before it the compact rows of 2026-11-03): the
    heading and one line under it, the large tile (restyle 1b: in the static page the first published chapter and the
    one button Aloita, which is the tile's only link; templates/jatka.js turns it into "Olet tässä:" and Jatka), then one
    tile per course: every national module, and under the school's logo every school course this language has, Ahjo's
    courses last; every course tile carries its published chapters (data-chapters) for the progress the browser draws
    (test_jatka.py); the static page holds no progress and no counts; no Tulossa list, no planned greyed rows, no work-in-progress badge; no credits,
    required/optional, "Avaa moduuli →", Käsitetakomo or study guide there
  - every tile is one link, to its course page, with its icon (inline, without the icon file's cream square) before
    its code or name on the first row, under them the title and the whole Miksi question; the module page's lesson links all resolve (two clicks to a lesson)
  - the <title>, og:title and description stay as they were; the header links Näin opiskelet and Sivustosta (the study guide, now at
    its own page nain-opiskelet.html since 2026-11-04, renewed 2026-11-08: three parts and the problem-solving map) and the footer Sivustosta (the teacher's text,
    content/<lang>/tietoa.md); no page links to the teacher's portfolio (teacher 2026-11-04)
  - every language link resolves, and a link to a page the other language has not published goes to that
    language's module page, to a note that exists there
  - the course page's investigation bank (teacher 2026-10-31): every investigation with its topic, F/E levels and
    modes, the filter form hidden without scripts, and in a browser a search that hides all and "Näytä kaikki" that
    brings all back; the TVT-ohjeet it lists are published pages
  - Lukiokohtaiset opintojaksot (teacher 2026-10-30, local-courses.json): under the school's logo, one tile
    and one link per course this language has, no local course among the national rows; its page names itself
    school-specific and says what is still planned,
    and links only chapters published in that language; a language without the course has the note
    #unavailable-<CODE> on its front page
  - Käsitetakomo (teacher 2026-11-03, scripts/concept_cards.py): the card data is valid; the front page's only card
    link is its shortcut (compact front page; B 409); a module page with cards has "Kertauspakkasi"; exactly the chapters with cards have "Kertaa luvun
    käsitteet" after the exit ticket (a definition list without JavaScript) and its "Käsitteet" stage; card terms are
    marked only in Teoriatiivistelmä; in a browser the card turns by keyboard, the marks go to localStorage
    ruukkilabra:kortit (three "Osasin" in a row leave the deck), the popover closes with Esc, the deck shows on the
    module and Sovella pages, and kasitteet.html reads its parameters (old ?kurssi= too)
Then in a browser, at 360, 390, 768, 1440 and 1920 px: no horizontal scroll, the header on one row, titles and
questions not cut, header and tile targets at least 44 px, and at 390 x 844 the first module tile starts in the first
screen; one column of tiles under 560 px, two from 560 px, four from 1000 px, the tiles of a row equally tall, in each tile the icon before the code on one
row and the title and the question under them from the tile's left edge; the
tiles' backgrounds are 60 % opaque; the
page may scroll (B 287 K1), but at 1440 x 900 the large tile and every module's tile are in the first screen; hover
and keyboard focus mark a tile.
Exit status 1 on any failure."""
import json, re, sys, pathlib, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import ahjo, i18n, investigations, jaksot, local_courses, units

SITE = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")
curriculum = {k: v for k, v in json.loads((ROOT / "curriculum.json").read_text()).items() if not k.startswith("_")}
fails = 0


def link_hrefs(html):
    """The href of every link (<a>) in `html`; an <image href="pics/….webp"> of a card's picture is not a link."""
    return re.findall(r'<a\b[^>]*?\bhref="([^"]+)"', html)


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


for lang in i18n.languages():
    T = i18n.T(lang); out = SITE if lang == i18n.SOURCE else SITE / lang
    home = (out / "index.html").read_text()
    published = {p.stem for p in out.glob("*.html")}
    live = [c for c, m in curriculum.items() if any(l["id"] in published for l in m["lessons"])]
    TILE = r'<li><a class="tile" href="([^"]+)"(?: data-chapters="[^"]*")?>(.*?)</a></li>'
    grid = re.search(r'<ul class="tiles">(.*?)</ul>', home, re.S)
    mtiles = re.findall(TILE, grid.group(1), re.S) if grid else []
    codes = [h[:-5] for h, _ in mtiles]
    expect(f"{lang}: every module has its tile, in the curriculum's order (B 287: every course shows)", codes == list(curriculum), codes)
    main_home = home[home.find("<main"):home.find("</main>")]
    for gone in ('up-list', 'plan-list', 'wip-badge', 'mod-row', 'class="tile coming', 'mod-soon'):
        expect(f"{lang}: no Tulossa list, planned grey row or work-in-progress badge on the front page ({gone})", gone not in main_home)
    # the large tile (restyle 1b): in the static page the first published chapter of the first module that has one; the
    # tile is not a link, its one link is the button Aloita (jatka.js makes it Jatka)
    first = next(((c, i, l) for c, m in curriculum.items() for i, l in enumerate(m["lessons"], 1) if l["id"] in published), None)
    big = re.search(r'<div class="tile tile-start" id="jatka" data-t="([^"]*)"><p class="tile-start-text"><span class="mod-code">([^<]+)</span><span class="tile-start-title" id="jatka-title">([^<]+)</span></p>'
                    r'<a class="button" href="([\w-]+)\.html" aria-describedby="jatka-title">([^<]+)</a></div><ul class="tiles">', home)
    expect(f"{lang}: the large tile before the modules' tiles names the first published chapter and links it",
           (not first and not big) or (bool(big) and big.group(4) == first[2]["id"] and big.group(5) == _h.escape(T("site.home_start")) and big.group(2) == f'{first[0]} · {_h.escape(T("site.chapter_n", n=first[1]))}'
                                        and big.group(3) in (out / f'{first[2]["id"]}.html').read_text()), big and big.groups())
    bt = json.loads(_h.unescape(big.group(1))) if big else {}
    expect(f"{lang}: the large tile carries the texts jatka.js shows, the four approved ones among them (B 287)",
           [bt.get(k) for k in ("here", "start", "done", "chapters", "chapters_one", "resume", "clear")] == [T("site.home_here"), T("site.home_start"), T("site.home_done"), T("site.home_chapters")["other"], T("site.home_chapters")["one"], T("site.resume"), T("site.resume_clear")], bt)
    expect(f"{lang}: no Jatka row on the front page (the large tile took its place) and jatka.js after the tiles", 'class="resume"' not in home and len(re.findall(r'<script src="(?:\.\./)?jatka\.js', home)) == 1 and home.find('jatka.js') > home.rfind('<ul class="tiles'))
    for code in curriculum:              # each module's tile lists its published chapters in order: file, number, title
        m = re.search(r'<a class="tile" href="' + code + r'\.html"(?: data-chapters="([^"]*)")?>', home)
        got = json.loads(_h.unescape(m.group(1))) if m and m.group(1) else []
        want = [[f'{l["id"]}.html', i] for i, l in enumerate(curriculum[code]["lessons"], 1) if l["id"] in published]
        expect(f"{lang} {code}: the tile carries its {len(want)} published chapters for the progress, each with its number and a title",
               [c[:2] for c in got] == want and all(isinstance(c[2], str) and c[2].strip() for c in got), got[:2])
    for h in re.findall(r'<a class="tile" href="[^"]+" data-chapters="([^"]*)"', home):
        files = [c[0] for c in json.loads(_h.unescape(h))]
        expect(f"{lang}: a tile's chapters are pages of this language ({files[0]}…)", all((out / f).is_file() for f in files), [f for f in files if not (out / f).is_file()][:3])
    mods = {c: (r, curriculum[c]["title"]) for c, (_, r) in zip(codes, mtiles)}
    for li in re.findall(r"<li><a .*?</li>", home[home.find('class="catalogue"'):], re.S):
        expect(f"{lang}: one link per tile ({li[:40]})", len(re.findall(r"<a ", li)) == 1)
    for code, (r, _) in mods.items():
        q = T("site.module_question." + code)
        expect(f"{lang} {code}: the tile has its icon, code, title and the whole Miksi question",
               f'<span class="mod-code">{code}</span>' in r and f'<span class="mod-q">{_h.escape(q)}</span>' in r and r.startswith('<svg class="mod-icon" aria-hidden="true"'), r[:300])
    for code in live:
        slots = curriculum[code]["lessons"]; done = sum(l["id"] in published for l in slots)
        mod = (out / f"{code}.html").read_text()
        hrefs = [h for h in re.findall(r'<li class="live[^"]*">.*?<a href="([^"]+)"', mod) if "kasitteet.html" not in h]   # the card links: below
        expect(f"{lang} {code}: the module page links {done} lessons, each published (two clicks)",
               len([h for h in hrefs if not h.endswith(("-sovella.html", "-koe.html", "-rutiinit.html"))]) == done and all((out / h).is_file() for h in hrefs), hrefs)
        cards = re.findall(r'<li class="live ch-card">(.*?)</li>', mod, re.S)   # chapter cards (teacher 2026-11-03, "Ruukkikortit")
        expect(f"{lang} {code}: every published chapter is a card with one link, its opening illustration and its Miksi question",
               len(cards) == done and all(len(re.findall(r"<a ", c)) == 1 and 'class="ch-img"><svg aria-hidden="true"' in c and 'class="ch-why"' in c for c in cards),
               [re.findall(r'href="([^"]+)"', c)[:1] for c in cards if 'class="ch-why"' not in c or "ch-img" not in c][:3])
        themes = [t["first"] for t in curriculum[code].get("themes", [])]
        expect(f"{lang} {code}: the chapters are under the module's {len(themes)} themes", mod.count('class="ch-theme"') == len(themes))
        # each theme on a row of its own over its tiles, with its chapters' range (teacher 2026-11-10, variant B)
        rows = re.findall(r'<li class="ch-theme-row"><h3 class="ch-theme">([^<]+)</h3><span class="ch-range">([^<]+)</span></li>(.*?)(?=<li class="ch-theme-row"|</ol>)', mod, re.S)
        firsts = [re.search(r'href="([^"]+)\.html"', r[2]) for r in rows]
        live_first = [t for t in themes if (out / f"{t}.html").is_file()]
        ranges = [[int(x) for x in re.findall(r"\d+", r[1])] for r in rows]
        expect(f"{lang} {code}: each theme is a row of its own before its first chapter, with the range of its chapters",
               len(rows) == len(themes) and [f.group(1) for f, t in zip(firsts, themes) if f and t in live_first] == live_first
               and all(len(r) in (1, 2) for r in ranges) and (not ranges or (ranges[0][0] == 1 and ranges[-1][-1] == len(curriculum[code]["lessons"])
               and all(b[0] == a[-1] + 1 for a, b in zip(ranges, ranges[1:])))), [(r[0], r[1]) for r in rows])
        expect(f"{lang} {code}: lessons before the goals, goals behind a disclosure",
               mod.find('class="lessons"') < mod.find('class="goals"') or 'class="goals"' not in mod)
    main_html = re.search(r"<main.*?</main>", home, re.S).group(0)
    for bad in ('class="bar"', 'class="card', 'class="mod-meta"', 'class="mod-avail"', 'class="mod-credits"', 'class="path"', 'class="concept-home"',
                'kasitetakomo.html', T("site.course_type_required"), T("site.course_type_optional"), "→</span></li>"):
        expect(f"{lang}: front page has no {bad!r}", bad not in main_html)
    expect(f"{lang}: no lesson counts on the front page", not re.search(r"\d+ (oppitunti|lesson|tutkimus|investigation)", main_html))
    # restyle 1b: only the browser writes "n/n lukua"; the static page has no count, bar or tick
    shown = re.sub(r"<[^>]+>", " ", main_html)
    expect(f"{lang}: the static front page holds no progress: no 'n/n', no bar, no 'Tehty', no 'Olet tässä'",
           not re.search(r"\d+\s*/\s*\d+", shown) and "tile-prog" not in main_html and "tile-bar" not in main_html and T("site.home_here") not in shown and not re.search(r"\b" + re.escape(T("site.home_done")) + r"\b", shown))
    title = re.search(r"<title>(.*?)</title>", home).group(1)
    expect(f"{lang}: the front page title is unchanged and names the site once", _h.unescape(title) == f'{T("site.name")} — {T("site.subtitle")}', title)
    expect(f"{lang}: og:title and description unchanged", f'<meta property="og:title" content="{_h.escape(T("site.home_title"))}">' in home
           and f'<meta name="description" content="{_h.escape(T("site.home_description"))}">' in home)
    expect(f"{lang}: no sample lesson on the front page and exactly one button, the large tile's (Aloita / Jatka; B 287 decision 2)",
           re.findall(r'class="(featured[^"]*|actions|button|quiet-link)"', home) == ["button"] and len(re.findall(r"<button\b", main_html)) == 0, re.findall(r'class="(featured[^"]*|actions|button|quiet-link)"', home)[:3])
    intro = re.search(r'<section class="home-intro"[^>]*><h1 id="h-intro">(.*?)</h1><p class="lead">(.*?)</p></section>', home)
    expect(f"{lang}: the heading and one line under it, then the tiles",
           bool(intro) and intro.group(1) == T("site.home_h1") and intro.group(2) == T("site.home_sub") and home.find('class="catalogue"') > intro.end())
    hdr = re.search(r'<header class="top">.*?</header>', home, re.S).group(0); ftr = re.search(r'<footer class="bottom">.*?</footer>', home, re.S).group(0)
    expect(f"{lang}: the header links Näin opiskelet and then Materiaalit, no Moduulit on the front page (teacher 2026-11-04; menu plan 2026-12-23)",
           'nav-modules' not in hdr and re.findall(r'<nav [^>]*><a class="nav-study" href="nain-opiskelet.html">([^<]*)</a><details class="nav-more"><summary>([^<]*)</summary>', hdr) == [(_h.escape(T("site.study")), _h.escape(T("site.materials")))], hdr[-400:])
    expect(f"{lang}: the footer is Ruukkilabra, Sivustosta and Tietosuoja (Opettajalle before Sivustosta where the grading file is, and no Työkalut link: one link to that page, teacher 2026-12-23), no Lukuvinkit (teacher 2026-11-04; Sivustosta moved here by the menu plan 2026-12-23)",
           re.search(r'<a href="tietoa\.html">' + re.escape(_h.escape(T("site.about"))) + r'</a><a href="tietosuoja\.html">', ftr) and ftr.count('href="tyokalut.html"') <= 1 and 'href="lukuvinkit.html"' not in ftr and "LOPS" not in ftr, ftr)
    expect(f"{lang}: the footer ends with © 2026 Lauri Hellsten and the rights notice (teacher 2026-11-04, 2026-11-10)",
           ftr.endswith(f'<span class="copyright">© 2026 Lauri Hellsten</span><span class="rights">{_h.escape(T("site.rights"))}</span></footer>'), ftr)
    priv = (out / "tietosuoja.html").read_text() if (out / "tietosuoja.html").is_file() else ""
    psrc = next((f for f in (ROOT / "content" / lang / "tietosuoja.md", ROOT / "content" / "fi" / "tietosuoja.md") if f.is_file()), None)
    pheads = re.findall(r"^#+ (.+)$", psrc.read_text(), re.M) if psrc else []
    expect(f"{lang}: Tietosuoja shows content/{lang}/tietosuoja.md with all its headings (teacher 2026-11-04)",
           '<main class="reading privacy-page" id="sisalto">' in priv and bool(pheads) and all(_h.escape(h) in priv for h in pheads), pheads)
    expect(f"{lang}: no page sets a cookie (Tietosuoja says the site uses none)",
           not [f.name for f in (ROOT / "templates").glob("*.js") if "document.cookie" in f.read_text(errors="ignore")])
    about = (out / "tietoa.html").read_text() if (out / "tietoa.html").is_file() else ""
    expect(f"{lang}: tietoa.html exists", bool(about))
    expect(f"{lang}: Sivustosta opens with Kiviruukin lukio's logo in the school's colours (teacher 2026-11-04)",
           '<main class="reading about-page" id="sisalto">' in about and (SITE / "brand/kiviruukin-lukio-oikea-valkoinen.svg").is_file()
           and f'src="{"" if out == SITE else "../"}brand/kiviruukin-lukio-oikea-valkoinen.svg"' in about)
    leaks = sorted(str(f.relative_to(out)) for f in out.glob("*.html") if ('href="' + "../" * len(out.relative_to(ROOT.parent).parts) + 'index.html"') in f.read_text())
    expect(f"{lang}: no page links out of the site to the teacher's portfolio (teacher 2026-11-04)", not leaks, leaks[:5])
    expect(f"{lang}: the header's Materiaalit holds Kirjavinkit, Kuuntele ja katso, Vihkot, Kaavat and Käsitetakomo; no Haku row, Opettajalle or Sivustosta in the header (menu plan 2026-12-23)",
           f'<ul class="nav-list"><li><a class="nav-reading" href="lukuvinkit.html">{_h.escape(T("site.reading_tips"))}</a></li><li><a class="nav-media" href="podcastit.html">{_h.escape(T("site.media_nav"))}</a></li><li><a class="nav-booklets" href="vihkot.html">{_h.escape(T("site.booklets"))}</a></li><li><a href="kaavat.html">{_h.escape(T("haku.formulas"))}</a></li><li><a href="kasitteet.html">{_h.escape(T("haku.cards"))}</a></li></ul>' in hdr
           and 'tietoa.html' not in hdr and 'tyokalut.html' not in hdr and hdr.count('haku.html') == 1 and 'class="nav-search"' in hdr, hdr[-400:])
    src = next((f for f in (ROOT / "content" / lang / "tietoa.md", ROOT / "content" / "fi" / "tietoa.md") if f.is_file()), None)
    heads = re.findall(r"^#+ (.+)$", src.read_text(), re.M) if src else []
    expect(f"{lang}: Sivustosta shows the teacher's text (content/{lang}/tietoa.md) with all its headings and bold parts",
           bool(heads) and all(_h.escape(h) in about for h in heads) and about.count("<strong>") == src.read_text().count("**") // 2, heads)
    rp = (out / "lukuvinkit.html").read_text(); sp = (out / "nain-opiskelet.html").read_text() if (out / "nain-opiskelet.html").is_file() else ""
    main_sp = re.search(r'<main[^>]*>(.*?)</main>', sp, re.S); main_sp = main_sp.group(1) if main_sp else ""
    heads = re.findall(r'<h2 id="h-[a-z]+">([^<]*)</h2>', main_sp)
    expect(f"{lang}: nain-opiskelet.html: Näin opit fysiikkaa with its three parts in order (teacher 2026-11-17: path, learning, feedback)",
           f'<h1 id="h-study">{_h.escape(T("guide.title"))}</h1>' in main_sp and heads == [_h.escape(T("guide." + k)) for k in ("path_h", "learn_h", "feedback_h")], heads)
    path = re.search(r'<ol class="study-path">(.*?)</ol>', main_sp, re.S)
    stages = [T("inquiry.stage_" + k) for k in ["herata", "ennusta", "tutki", "selita", "sovella"]] + [T("lesson.exercises"), T("inquiry.stage_tarkista")]
    nums = re.findall(r'<span class="path-no"><span class="visually-hidden">[^<]*</span>([^<]*)</span>', path.group(1)) if path else []
    expect(f"{lang}: the path diagram: six steps in an ordered list, each with an icon (aria-hidden) and the chapter stage bar's number (5–6 for examples and exercises, 7 for the test), no stage the chapter lacks",
           bool(path) and path.group(1).count("<li>") == 6 and path.group(1).count('<svg class="study-icon" ') == 6 and path.group(1).count('aria-hidden="true"') == 6
           and nums == ["1", "2", "3", "4", "5–6", "7"] and len(stages) == 7, nums)
    expect(f"{lang}: the feedback loop sits under the path; the path is not repeated as a text list",
           'class="path-loop"' in main_sp and main_sp.find('class="path-loop"') > main_sp.find('class="study-path"') and 'study-steps' not in main_sp and 'stuck-map' not in main_sp)
    expect(f"{lang}: five study tips, four help items and five AI items, then feedback and self-assessment side by side, and the link to the front page's module list",
           main_sp.split('class="study-tips"', 1)[-1].count('<li><svg class="study-icon"') == 14 and 'class="study-two"' in main_sp and '<a class="study-cta" href="index.html#moduulit">' in main_sp)
    expect(f"{lang}: the page promises no weekly points or login: feedback is 'may', no scoring system (teacher 2026-11-17)",
           'viikoittai' not in main_sp.lower() and 'weekly' not in main_sp.lower())
    expect(f"{lang}: every page's header links Näin opiskelet; on its own page it is marked current (teacher 2026-11-08)",
           '<a class="nav-study" aria-current="page" href="nain-opiskelet.html">' in sp
           and not [p.name for p in out.glob("*.html") if '<header class="top">' in p.read_text() and 'class="nav-study"' not in p.read_text()])
    expect(f"{lang}: Kirjavinkit (lukuvinkit.html) holds only the books, no study guide (teacher 2026-11-04)", "study-steps" not in rp and "stuck-map" not in rp)
    local = local_courses.load(lang); everywhere = local_courses.load()
    sec = re.search(r'<ul class="tiles local-tiles">(.*?)</ul>', home, re.S)
    ltiles = re.findall(TILE, sec.group(1), re.S) if sec else []
    acourses = [ahjo.course_page(c["code"]) for c in ahjo.load(lang)["courses"]] if ahjo.load(lang) else []
    jrows = [r["href"] for r in (jaksot.front_row(j, lang) for j in jaksot.ids()) if r]
    if local:
        school = next(iter(local.values()))["school"]
        expect(f"{lang}: the school's courses under its logo (alt = its name), after the modules' tiles",
               bool(sec) and re.search(r'<h3 class="mod-school"><img src="(?:\.\./)?brand/kiviruukin-lukio-rivi-musta\.svg" alt="' + re.escape(_h.escape(school)) + r'"[^>]*></h3><ul class="tiles local-tiles">', home) is not None and grid.end() < sec.start(), sec and sec.start())
        tiled = [c for c in local if local_courses.tiled(local[c])]
        lrows = dict(zip(tiled, [r for _, r in ltiles]))
        lcodes = [h[:-5] for h, _ in ltiles][:len(tiled)]
        expect(f"{lang}: one tile per local course that has a visible chapter or no chapters, in registry order, then the units of jaksot/ and Ahjo's courses",
               [h for h, _ in ltiles] == [f"{c}.html" for c in tiled] + jrows + acourses, [h for h, _ in ltiles])
        # only a course whose chapters are all hidden has no tile (CSI until its first visible chapter); every other course keeps its own
        hid = {"title": "t", "hidden": True}
        expect(f"{lang}: a course gets its tile as soon as one chapter is not hidden",
               not local_courses.tiled({"chapters": [hid]}) and local_courses.tiled({"chapters": [hid, {"title": "u"}]}) and local_courses.tiled({}) and local_courses.tiled({"chapters": []}))
        expect(f"{lang}: no course but CSI is left off the front page", set(local) - set(tiled) <= {"CSI"}, sorted(set(local) - set(tiled)))
        expect(f"{lang}: every tile's page exists", all((out / h).is_file() for h, _ in ltiles), [h for h, _ in ltiles if not (out / h).is_file()])
        for code in local:
            if code in lrows:
                r = lrows[code]
                expect(f"{lang} {code}: the row has its front_line or subtitle as the question", f'<span class="mod-q">{_h.escape(local[code].get("front_line") or local[code]["subtitle"])}</span>' in r, r[:300])
            pg = (out / f"{code}.html").read_text() if (out / f"{code}.html").is_file() else ""
            expect(f"{lang} {code}: the page exists, says it is school-specific and what is planned",
                   bool(pg) and ('class="notice local-kind"' in pg) == local[code].get("kind_note", True) and (('class="notice local-status"' not in pg) if local[code]["status"] == "ready" else ('class="notice local-status"' in pg and T("site.local_status_" + local[code]["status"]) in pg)))
            prep = re.search(r'<ul class="local-prepare">(.*?)</ul>', pg, re.S)
            hrefs = link_hrefs(prep.group(1)) if prep else []
            expect(f"{lang} {code}: chapters to prepare with link only published pages ({len(hrefs)})", all((out / h).is_file() for h in hrefs), hrefs)
            expect(f"{lang} {code}: not a national module tile", code not in codes)
            inv = re.search(r'<ol class="lessons ch-cards local-inv bank-list" id="bank-list">(.*?)</ol>', pg, re.S)   # the bank's cards by topic
            ihrefs = link_hrefs(inv.group(1)) if inv else []
            expect(f"{lang} {code}: listed investigations are published pages that name this course ({len(ihrefs)})",
                   all((out / h).is_file() and code in investigations.load(h[:-5], lang)["courses"] for h in ihrefs), ihrefs)
            if ihrefs:                   # the bank (teacher 2026-10-31): every item carries its filter data, the form starts hidden
                items = re.findall(r'<li class="live ch-card bank-item" data-topic="(\w+)" data-f="([F123 ]+)" data-e="([E123 ]+)" data-mode="([OI ]+)"', inv.group(1))
                expect(f"{lang} {code}: every investigation in the bank has topic, F, E and modes ({len(items)})", len(items) == len(ihrefs), len(items))
                expect(f"{lang} {code}: the filter form starts hidden (all shown without scripts)", '<form class="bank-filter" id="bank-filter" hidden' in pg)
                cards = re.findall(r'<li class="live ch-card bank-item"[^>]*>(.*?)</li>', inv.group(1), re.S)
                trows = re.findall(r'<li class="ch-theme-row" data-topic-label="(\w+)"><h3 class="ch-theme">[^<]+</h3><span class="ch-range"><span data-topic-count[^>]*>(\d+)[^<]*</span></span></li>(.*?)(?=<li class="ch-theme-row"|$)', inv.group(1), re.S)
                expect(f"{lang} {code}: each topic is a row of its own before its investigations, with their count, and no topic is empty (teacher 2026-11-10)",
                       bool(trows) and all(int(n) == len(re.findall(r'data-topic="' + t + '"', body)) > 0 and len(re.findall(r'class="live ch-card bank-item"', body)) == int(n) for t, n, body in trows)
                       and sum(int(n) for _, n, _ in trows) == len(ihrefs), [(t, n) for t, n, _ in trows])
                expect(f"{lang} {code}: every investigation is a card with its opening illustration and its question (teacher 2026-11-04)",
                       len(cards) == len(ihrefs) and all('class="ch-img"><svg aria-hidden="true"' in c and 'class="ch-why"' in c for c in cards))
            seen = [(i, ch) for i, ch in enumerate(local[code].get("chapters", []), 1) if not ch.get("hidden")]   # a hidden chapter is not on the page
            if local[code].get("chapters") and not seen:
                expect(f"{lang} {code}: a course whose chapters are all hidden shows no chapter row or unit card", 'class="ch-theme"' not in pg and '<li class="live ch-card">' not in pg)
            if seen and not local[code].get("coach"):  # units as cards under the course's chapters (teacher 2026-11-04, scripts/cardgrid.py)
                uc = re.search(r'<ol class="lessons ch-cards" id="unit-cards">(.*?)</ol>', pg, re.S)
                live = re.findall(r'<li class="live ch-card">(.*?)</li>', uc.group(1), re.S) if uc else []
                expect(f"{lang} {code}: one section per chapter, its heading without the question (teacher 2026-11-08)", uc and uc.group(1).count('class="ch-theme"') == len(seen) and 'class="ch-theme-q"' not in uc.group(1))
                crows = re.findall(r'<li class="ch-theme-row"><h3 class="ch-theme"[^>]*>(\d+) · [^<]+</h3><span class="ch-range">(\d+)[^<]*</span>(?:<div class="ch-intro".*?</div>)?</li>(.*?)(?=<li class="ch-theme-row"|$)', uc.group(1) if uc else "", re.S)
                expect(f"{lang} {code}: each chapter is a row of its own before its units, in order, with their count (teacher 2026-11-10)",
                       [int(k) for k, _, _ in crows] == [i for i, _ in seen]
                       and [int(n) for _, n, _ in crows] == [len(ch["units"]) for _, ch in seen]
                       and all(len(re.findall(r'<li class="(?:live|soon) ch-card">', body)) == int(n) for _, n, body in crows), [(k, n) for k, n, _ in crows])
                expect(f"{lang} {code}: every published unit is a card with one link, its opening illustration and its question ({len(live)})",
                       all(len(re.findall(r"<a ", c)) == 1 and 'class="ch-img"><svg aria-hidden="true"' in c and 'class="ch-why"' in c for c in live)
                       and all((out / h).resolve().is_file() for c in live for h in link_hrefs(c)))
            if local[code].get("chapters") and local[code].get("coach"):  # units under the course's chapters (teacher 2026-11-04; FY9: topic tiles, 68.1)
                uc = re.search(r'<div class="fy9-topics" id="unit-cards">(.*?)</div></section>|<div class="fy9-topics" id="unit-cards">(.*)', pg, re.S)
                tiles = re.findall(r'<details class="fy9-topic".*?</details>', pg, re.S)
                expect(f"{lang} {code}: one tile per chapter, in order, with the count of its units (teacher 2026-11-10; 68.1)",
                       bool(uc) and len(tiles) == len(local[code]["chapters"])
                       and all(f"<h3" in t and re.search(rf">{i} · ", t) and len(re.findall(r'<li class="(?:live|soon)">', t)) == len(ch["units"]) for i, (t, ch) in enumerate(zip(tiles, local[code]["chapters"]), 1)), len(tiles))
                live = re.findall(r'<li class="live">(.*?)</li>', "".join(tiles), re.S)
                expect(f"{lang} {code}: every published unit is one link to an existing page ({len(live)})",
                       all(len(re.findall(r"<a ", c)) == 1 for c in live) and all((out / h).resolve().is_file() for c in live for h in link_hrefs(c)))
                expect(f"{lang} {code}: the yo exam ring has the whole percentages that add up to 100, a label and an arc per module",
                       sum(int(x) for x in re.findall(r"<b>FY\d</b> (\d+)&nbsp;%", pg)) == 100 and len(re.findall(r"<path d=", pg.split('class="fy9-donut"')[1].split("</svg>")[0])) == 8 and 'role="img" aria-label="' in pg)
                _L = json.loads((ROOT / "lang" / f"{lang}.json").read_text())["coach"]["donut_note"] if code == "FY9" else None
                expect(f"{lang} {code}: the ring has the note that the classification is preliminary and not YTL's (76.5-F), once, after the source line", _L is None or (pg.count(_L) == 1 and pg.index(_L) > pg.index("fy9-src")))
            ghrefs = re.findall(r'href="(tvt-[\w-]+\.html)"', pg)
            expect(f"{lang} {code}: listed TVT-ohjeet are published pages ({len(ghrefs)})", all((out / h).is_file() for h in ghrefs), ghrefs)
    else: expect(f"{lang}: no local-course section without a course in this language", not sec)
    for code in everywhere:
        if code not in local: expect(f"{lang}: front page note for {code}, which this language lacks", f'id="unavailable-{code}"' in home)
    # module icons (teacher 2026-10-31, scripts/module_icons.py): every tile starts with its own course's icon, inline
    # without the icon file's cream square (restyle 1a: the tile is the square) and decorative (aria-hidden, no <title>:
    # the name is text beside it); the module's own page shows the icon file beside the title; never on a chapter page
    import module_icons
    def icon_of(chunk):
        m = re.search(r'<img class="(?:mod-icon|up-icon|mod-head-icon)" src="([^"]+)" alt="" width="\d+" height="\d+" aria-hidden="true">', chunk)
        return m.group(1) if m else None
    all_rows = mtiles + ltiles
    for href, r in all_rows:
        code = next((c for c in module_icons.ICONS if module_icons.inline(c) and r.startswith(module_icons.inline(c))), None)
        expect(f"{lang} {href}: the tile starts with one decorative inline icon, without the cream square or a title",
               code is not None and r.count('class="mod-icon"') == 1 and 'rx="12" fill="#fffdf8"' not in r and "<title" not in r and "<img" not in r, r[:160])
        if href[:-5] not in curriculum and href[:-5] not in local: continue    # Ahjo's courses and the units of jaksot/ have their own themes' pages
        expect(f"{lang} {href}: the icon is the course's own", code == href[:-5], code)
        page_html = (out / href).read_text()
        psrc = icon_of(page_html[page_html.find("<main"):])
        plain = (local.get(href[:-5]) or {}).get("theme") == "kiviruukki"   # the picture inline without its tile (teacher 2026-11-08)
        expect(f"{lang} {href}: the module page shows the same icon beside its title", ((psrc or "").endswith(f"module-icons/{href[:-5].lower()}.svg") and (out / psrc).resolve().is_file()
               or plain and '<svg class="mod-head-icon mod-head-plain"' in page_html and 'rx="12"' not in page_html[page_html.find('class="mod-head-icon'):page_html.find("<h1")])
               and page_html.find("mod-head-icon") < page_html.find("<h1"), psrc)
    expect(f"{lang}: icons are counted once each (one per tile, no stray icons)", len(re.findall(r'class="(?:mod-icon|up-icon)"', main_home)) == len(all_rows), len(all_rows))
    expect(f"{lang}: no icon has alternative text (the name is already said)", not re.search(r'<img class="(?:mod-icon|up-icon|mod-head-icon)"[^>]*alt="[^"]', home))
    lesson_pages = [f for f in out.glob("fy*-*.html")]
    expect(f"{lang}: no module icon on a chapter page ({len(lesson_pages)})", not any("module-icons/" in f.read_text() for f in lesson_pages))
    for gone in ("Kokeile oppituntia", "Esimerkkioppitunti", "Try a lesson", "Sample lesson"):
        expect(f"{lang}: {gone!r} stays off the front page", gone not in home)
    bad_links = []
    for f in out.glob("*.html"):
        for href in re.findall(r'<a class="lang" href="([^"]+)"', f.read_text()):
            target, _, frag = href.partition("#"); t = (f.parent / target).resolve()
            if not t.is_file() or (frag and f'id="{frag}"' not in t.read_text()): bad_links.append(f"{f.name} -> {href}")
            elif not frag and t.name != f.name: bad_links.append(f"{f.name} -> {href} (another page without a note)")
    expect(f"{lang}: every language link resolves (a missing page to the module page's note)", not bad_links, bad_links[:5])


# Lukuvinkit (teacher 2026-11-03, scripts/reading_tips.py): every book of content/fi/lukuvinkit.json in its order, the
# loan tag on exactly the books marked "loan", no subheading inside the list, each title a link to its record, and the
# page reachable from the header of every page of every language (no longer in the footer, teacher 2026-11-04).
import reading_tips
expect("link_hrefs takes the links of a card, not the picture file of its hero (<image href=\"pics/…webp\">, work queue 24)",
       link_hrefs('<li><a class="ch-card" href="fy10-heiluri.html"><span class="ch-img"><svg><image href="pics/fy10/fy10-heiluri-hero.webp" x="0"/></svg></span></a></li>') == ["fy10-heiluri.html"])
expect("content/<lang>/lukuvinkit.json are valid (reading_tips.py)", not reading_tips.check(), reading_tips.check())
for lang in i18n.languages():
    T = i18n.T(lang); out = SITE if lang == i18n.SOURCE else SITE / lang
    rp = (out / reading_tips.PAGE).read_text() if (out / reading_tips.PAGE).is_file() else ""
    want = reading_tips.load(lang)["books"]
    lst = re.search(r'<ol class="books">(.*?)</ol>', rp, re.S)
    items = re.findall(r'<li class="book">(.*?)</li>', lst.group(1), re.S) if lst else []
    titles = [_h.unescape(re.search(r'<h2 class="book-title"><a href="([^"]*)"[^>]*>(.*?)</a></h2>', i).group(2)) if '<h2 class="book-title">' in i else None for i in items]
    expect(f"{lang} {reading_tips.PAGE}: all {len(want)} books in the given order", titles == [b["title"] for b in want], titles)
    hrefs = [_h.unescape(re.search(r'<a href="([^"]*)"', i).group(1)) if "<a " in i else None for i in items]
    expect(f"{lang} {reading_tips.PAGE}: each title links to its record", hrefs == [b["url"] for b in want], hrefs)
    loan = [T("site.reading_loan") in _h.unescape(i) for i in items]
    expect(f"{lang} {reading_tips.PAGE}: the loan tag on exactly books {[n for n, b in enumerate(want, 1) if b['loan']]}", loan == [b["loan"] for b in want], loan)
    expect(f"{lang} {reading_tips.PAGE}: no subheadings inside the list", lst and len(re.findall(r"<h[1-6]", lst.group(1))) == len(items))
    expect(f"{lang} {reading_tips.PAGE}: author, language, level, description and courses for every book",
           all(_h.escape(b["author"]) in i and _h.escape(b["language"]) in i and _h.escape(b["level"]) in i and _h.escape(b["text"]) in i and _h.escape(b["courses"]) in i for b, i in zip(want, items)))
    no_link = [p.name for p in out.glob("*.html") if 'href="lukuvinkit.html"' not in re.search(r'<header class="top">.*?</header>', p.read_text(), re.S).group(0)]
    expect(f"{lang}: every page links to {reading_tips.PAGE} in its header", not no_link, no_link[:10])
    # Vihkot (teacher 2026-11-07, scripts/booklets.py): every header links it; each book of the language (fi-easy: the
    # Finnish where it has none) is listed with its pages and a download link to a PDF that the build copied
    import booklets
    no_bk = [p.name for p in out.glob("*.html") if 'href="vihkot.html"' not in re.search(r'<header class="top">.*?</header>', p.read_text(), re.S).group(0)]
    expect(f"{lang}: every page links to {booklets.PAGE} in its header", not no_bk, no_bk[:10])
    bp = (out / booklets.PAGE).read_text() if (out / booklets.PAGE).is_file() else ""
    want_bk = booklets.books(lang)
    rv = booklets.review(lang)
    got_all = re.findall(r'<a class="booklet-get" href="(?:\.\./)?vihkot/([^"]+)" download', bp)   # one copy of the PDFs, site/vihkot/
    # Kertausvihko (work queue 100, teacher 2026-12-17): the finished A4 file, Finnish page only, listed after the course books
    expect(f"{lang} {booklets.PAGE}: the Kertausvihko {'is' if rv else 'is not'} listed", (got_all[-1:] == [rv["file"]]) if rv else ("booklet-review" not in bp), got_all[-1:])
    got_bk = [n for n in got_all if not rv or n != rv["file"]]
    want_names = [booklets.name(e["course"], e["lang"], e["part"]) for _, e, _ in want_bk]
    expect(f"{lang} {booklets.PAGE}: the parts {want_names} in course and part order, each with its A5 file (no stapling-file button, B 313)", got_bk == want_names, got_bk)
    missing = [n for n in got_bk if not (SITE / booklets.PUBLISHED / n).is_file()]
    expect(f"{lang} {booklets.PAGE}: every listed PDF is on the site", not missing, missing)
    expect(f"{lang} {booklets.PAGE}: pages shown for every book", all(T("booklets.part_meta", pages=e["pages"], sheets=e["sheets"], size="X").split("X")[0] in _h.unescape(bp) for _, e, _ in want_bk))
    # Korjausluettelo (work queue 45a, scripts/korjaukset.py): built with its link on Vihkot once its texts are in lang/, otherwise neither
    import korjaukset
    kj_on = korjaukset.enabled(T)
    expect(f"{lang}: {korjaukset.PAGE} exists exactly when its texts do, and Vihkot links it then", (out / korjaukset.PAGE).is_file() == kj_on and (f'href="{korjaukset.PAGE}"' in bp) == kj_on)
    # Kaavahakemisto (work queue 17f PR 1, scripts/kaavahakemisto.py): kaavat.html lists only formulas with a name, each with links to
    # pages this language publishes; Käsitteet and Näin opiskelet link it; no header or menu entry (K9)
    kp = (out / "kaavat.html").read_text() if (out / "kaavat.html").is_file() else ""
    expect(f"{lang}: kaavat.html exists", bool(kp))
    kl = re.findall(r'<p class="kaava-luvut">.*?</p>', kp, re.S)
    dead = [h for l in kl for h in re.findall(r'href="([^"#]+)"', l) if not (out / h).resolve().is_file()]
    expect(f"{lang} kaavat.html: every formula has a chapter link and every link opens a built page", kl and all('href="' in l for l in kl) and not dead, dead[:5])
    expect(f"{lang} kaavat.html: every formula row has a name and a formula", kp.count('class="kaava-rivi"') == kp.count("<dt>") and "$$" in kp)
    for pg_ in ("kasitteet.html", "nain-opiskelet.html"):
        if (out / pg_).is_file(): expect(f"{lang} {pg_}: links the formula index", 'href="kaavat.html"' in (out / pg_).read_text())
    expect(f"{lang}: the header links kaavat.html in Materiaalit, in the links' list and in the menu (teacher 2026-12-23; not in the menu before, K9)", re.search(r'<header class="top">.*?</header>', kp, re.S).group(0).count('href="kaavat.html"') == 2)
    # Simulaatiogalleria (work queue 17f PR 2): every tile opens a built chapter page at its Tutki stage, where the simulation is
    sp = (out / "simulaatiot.html").read_text() if (out / "simulaatiot.html").is_file() else ""
    expect(f"{lang}: simulaatiot.html exists", bool(sp))
    tl = re.findall(r'<li class="live ch-card[^"]*"[^>]*>.*?href="([^"]+)"', sp, re.S)   # the gallery's tiles carry the filter class "bank-item" (111.5)
    bad = [h for h in tl if not (out / h.split("#")[0]).is_file() or not h.endswith("#tutki") or 'id="sim-root"' not in (out / h.split("#")[0]).read_text()]
    expect(f"{lang} simulaatiot.html: every tile opens a built chapter with a simulation at its Tutki stage", tl and not bad, bad[:5])
    for pg_ in ("kasitteet.html", "nain-opiskelet.html"):
        if (out / pg_).is_file(): expect(f"{lang} {pg_}: links the simulation gallery", 'href="simulaatiot.html"' in (out / pg_).read_text())
    expect(f"{lang}: no header or menu link to simulaatiot.html", 'href="simulaatiot.html"' not in re.search(r'<header class="top">.*?</header>', sp, re.S).group(0))

# Käsitetakomo (teacher 2026-11-03, scripts/concept_cards.py): the cards come to the chapter
import concept_cards
expect("the concept card data is valid (concept_cards.py check)", not concept_cards.errors(), concept_cards.errors()[:5])
for lang in i18n.languages():
    out = SITE if lang == i18n.SOURCE else SITE / lang
    has = bool(concept_cards.modules(concept_cards.data_lang(lang)))
    home = (out / "index.html").read_text()
    expect(f"{lang}: kasitteet.html exists exactly when the language has cards, and the front page's only card links are the menu's (teacher 2026-11-03, compact front page; in Materiaalit since 2026-12-23)", 'kasitteet.html' not in re.sub(r'<header class="top">.*?</header>', '', home, flags=re.S) and (out / "kasitteet.html").is_file() == has)
    for code in curriculum:
        f = out / f"{code}.html"
        if not f.is_file(): continue
        want = bool(concept_cards.cards_of(code, lang))
        expect(f"{lang} {code}.html: {'Kertauspakkasi' if want else 'no deck (no cards in this language)'}", bool(re.search(r'class="[^"]*\bkc-deck\b', f.read_text())) == want)
    wrong = []
    for code, m in curriculum.items():
        for l in m["lessons"]:
            f = out / f"{l['id']}.html"
            if not f.is_file(): continue
            page = f.read_text(); cards = concept_cards.chapter_cards(code, l["id"], lang)
            if bool(cards) != ('id="kertaa-kasitteet"' in page): wrong.append(f"{l['id']}: section {'missing' if cards else 'without cards'}"); continue
            if not cards: continue
            sec = re.search(r'<div class="activity act-concepts kc-section" id="kertaa-kasitteet".*?</script></div>', page, re.S).group(0)
            if not all(f'data-id="{c["id"]}"' in sec for c in cards): wrong.append(f"{l['id']}: a card missing from the list")
            hj = re.search(r'<section class="stage" id="sovella".*?</section>', page, re.S)
            if hj and not hj.group(0).endswith(sec + "</details></section>"): wrong.append(f"{l['id']}: not the last part of Esimerkit")
            toc = re.search(r'<nav class="toc".*?</nav>', page, re.S)
            if not toc or 'href="#kertaa-kasitteet"' in toc.group(0): wrong.append(f"{l['id']}: a Käsitteet stage of its own in the navigation")
            sel = re.search(r'<section class="stage" id="selita".*?</section>', page, re.S)
            if page.count("data-kortti=") != (sel.group(0).count("data-kortti=") if sel else 0): wrong.append(f"{l['id']}: a card term outside Teoria")
            if f'href="kasitteet.html?moduuli={code}"' not in sec: wrong.append(f"{l['id']}: no link to the module's cards")
    expect(f"{lang}: exactly the chapters with cards have 'Kertaa luvun käsitteet' as the last part of Esimerkit, listed, not in the navigation (teacher 2026-11-05), terms only in Teoria", not wrong, wrong[:5])

JS = """() => { const R = (e) => e.getBoundingClientRect(), out = [];
  if (document.scrollingElement.scrollWidth > innerWidth) out.push('horizontal scroll ' + document.scrollingElement.scrollWidth);
  const h = document.querySelector('header.top'), kids = [...h.children].map(R);
  if (Math.max(...kids.map((r) => r.top)) - Math.min(...kids.map((r) => r.top)) > 20) out.push('header wraps');
  for (const e of document.querySelectorAll('.tile .mod-code, .tile .mod-title, .tile .mod-q, .tile-start-title')) if (e.scrollWidth > e.clientWidth + 1 || R(e).right > R(e.closest('.tile')).right + .5) out.push('cut: ' + e.textContent);
  for (const e of document.querySelectorAll('.tile-start .button')) { const t = R(e.closest('.tile'));   // the large tile's one button: 44 px, inside the tile, and the whole tile is its target
    if (R(e).height < 43.5 || R(e).right > t.right || R(e).bottom > t.bottom) out.push('the button of the large tile: ' + Math.round(R(e).height) + ' px or outside');
    const hit = document.elementFromPoint(t.left + 12, t.top + 12); if (R(e).top >= 0 && t.top >= 0 && t.top + 12 < innerHeight && hit !== e) out.push('the large tile is not the target of its button'); }
  for (const e of document.querySelectorAll('header.top a, header.top summary, .tile, details.more-tips > summary'))
    if (e.checkVisibility() && R(e).height < 43.5) out.push(`target ${Math.round(R(e).height)} px: ${e.textContent.trim().slice(0, 30)}`);
  for (const g of document.querySelectorAll('.tiles')) {                      // the bento front page (restyle 1a)
    const want = innerWidth >= 1000 ? 4 : innerWidth >= 560 ? 2 : 1, n = getComputedStyle(g).gridTemplateColumns.split(' ').length;
    if (n !== want) out.push(`${n} columns at ${innerWidth} px`);
    const tiles = [...g.querySelectorAll('.tile')];
    for (let i = 0; i < tiles.length; i += n) {                               // the tiles of a row are equally tall, none overlaps the next row
      const hs = tiles.slice(i, i + n).map((t) => Math.round(R(t).height));
      if (Math.max(...hs) - Math.min(...hs) > 1) out.push('uneven row: ' + hs.join(' '));
      if (tiles[i + n] && R(tiles[i + n]).top < R(tiles[i]).bottom) out.push('rows overlap at ' + tiles[i].getAttribute('href'));
    }
    for (const t of tiles) {
      for (const k of t.querySelectorAll('.mod-icon, .mod-code, .mod-title, .mod-q')) if (R(k).bottom > R(t).bottom + .5 || R(k).right > R(t).right + .5) out.push('content outside its tile: ' + t.getAttribute('href'));
      const i = R(t.querySelector('.mod-icon')), c = t.querySelector('.mod-code'), h = R(t.querySelector('.mod-title')), q = R(t.querySelector('.mod-q'));   // option B, 48 px (teacher 2026-12-06)
      if (c && !(R(c).left >= i.right && R(c).top < i.bottom && R(c).bottom > i.top)) out.push('code not beside its icon: ' + t.getAttribute('href'));
      if (!(h.top >= i.bottom - .5 && q.top >= h.bottom - .5 && Math.abs(h.left - i.left) < 1 && Math.abs(q.left - i.left) < 1)) out.push('title and question not under the icon row: ' + t.getAttribute('href'));
      if (Math.round(i.width) !== 48) out.push('icon ' + Math.round(i.width) + ' px: ' + t.getAttribute('href'));
    }
  }
  return out; }"""
try:
    from playwright.sync_api import sync_playwright
    from _browser import launch
except ImportError:
    print("(no playwright: browser checks skipped)"); sys.exit(1 if fails else 0)
with sync_playwright() as pw:
    b = launch(pw)
    for lang in i18n.languages():
        base = SITE if lang == i18n.SOURCE else SITE / lang
        for w, hgt in ((360, 780), (390, 844), (768, 1024), (1440, 900), (1920, 1080)):
            mix = ("yo-sekoitin.html",) if any(c.get("mixer") for c in local_courses.load().values()) else ()
            for name in ("index.html", "FY4.html", "lukuvinkit.html") + tuple(f"{c}.html" for c in local_courses.load(lang)) + mix:
                pg = b.new_page(viewport={"width": w, "height": hgt}); pg.goto((base / name).as_uri())
                pg.evaluate("document.fonts.ready.then(() => true)"); pg.wait_for_timeout(150)
                found = pg.evaluate(JS)
                expect(f"{lang}/{name} at {w} px: no sideways scroll, header on one row, titles whole, targets 44 px", not found, found)
                if name.startswith("FY10") and pg.query_selector("#bank-filter"):      # the bank filters in place, by keyboard too
                    total = pg.evaluate("document.querySelectorAll('.bank-item').length")
                    pg.focus("#bank-q"); pg.keyboard.type("zzzz-ei-ole")
                    hidden = pg.evaluate("[...document.querySelectorAll('.bank-item')].every(li => li.hidden) && !document.getElementById('bank-none').hidden")
                    # each topic is a row of its own over its cards (teacher 2026-11-10): a topic with nothing shown is hidden, its count follows the filter
                    norows = pg.evaluate("[...document.querySelectorAll('#bank-list .ch-theme-row')].every(r => r.hidden && !r.offsetParent)")
                    pg.fill("#bank-q", ""); pg.select_option('#bank-filter select[name="topic"]', index=1); pg.wait_for_timeout(30)
                    one = pg.evaluate("""(() => { const rows = [...document.querySelectorAll('#bank-list .ch-theme-row')].filter(r => !r.hidden), shown = [...document.querySelectorAll('.bank-item:not([hidden])')];
                      const all = [...document.querySelectorAll('#bank-list > li')].filter(li => !li.hidden);
                      return { rows: rows.length, first: all[0] === rows[0], same: shown.every(li => li.dataset.topic === rows[0].dataset.topicLabel), n: shown.length,
                        count: parseInt(rows[0].querySelector('[data-topic-count]').textContent, 10), over: document.documentElement.scrollWidth > innerWidth }; })()""")
                    expect(f"{lang}/{name} at {w} px: no topic row shows over an empty topic; one topic chosen leaves its row first, over its own investigations, with their count",
                           norows and one["rows"] == 1 and one["first"] and one["same"] and one["n"] == one["count"] > 0 and not one["over"], (norows, one))
                    pg.keyboard.press("Tab"); pg.keyboard.press("ArrowDown")      # topic select by keyboard: the first topic
                    pg.click(".bank-reset"); pg.wait_for_timeout(30)
                    back = pg.evaluate("document.querySelectorAll('.bank-item:not([hidden])').length")
                    expect(f"{lang}/{name} at {w} px: the bank filters without reloading and 'show all' brings all {total} back", hidden and back == total, (hidden, back))
                if name == "yo-sekoitin.html" and w == 390:     # the task mixer: filters in place, a random pick of three, reset (the library, 69.4: the list waits for a search; test_kirjasto.py checks the rest)
                    lazy = pg.query_selector("#bank-prompt") is not None
                    total = pg.evaluate("document.querySelectorAll('.bank-item').length")
                    pg.click("[data-random]"); pg.wait_for_timeout(300)
                    pick = pg.evaluate("document.querySelectorAll('.bank-item:not([hidden])').length")
                    pg.click("button[type=reset]"); pg.wait_for_timeout(100)
                    back = pg.evaluate("document.querySelectorAll('.bank-item:not([hidden])').length")
                    links = pg.evaluate("[...document.querySelectorAll('.bank-item a')].map(a => a.getAttribute('href'))")
                    missing = [h for h in links if not (base / h.split("#")[0]).is_file()]
                    expect(f"{lang}/yo-sekoitin at {w} px: {total} tasks, a random pick shows {min(3, total)}, 'show all' brings " + ("the first 10 of the whole library back" if lazy else "all back") + ", every link reaches a page",
                           total > 0 and pick == min(3, total) and back == (min(10, total) if lazy else total) and not missing, (total, pick, back, missing[:3]))
                if name == "index.html" and (w, hgt) == (1440, 900):   # B 287 K1: the page may scroll; the first screen shows the large tile and every module
                    fs = pg.evaluate("[document.querySelector('.tile-start').getBoundingClientRect().top, Math.max(...[...document.querySelectorAll('.tiles:not(.local-tiles) .tile')].map(e => e.getBoundingClientRect().bottom))]")
                    expect(f"{lang}: at {w} x {hgt} the large tile and every module's tile are in the first screen ({round(fs[1])} px)", fs[0] > 0 and fs[1] <= hgt, fs)
                if name == "index.html" and w == 1440:   # hover and keyboard focus mark a tile: its border changes, focus has an outline
                    rest = pg.evaluate("getComputedStyle(document.querySelector('.tiles .tile')).borderTopColor")
                    pg.hover('.tiles .tile'); pg.wait_for_timeout(250)
                    hov = pg.evaluate("getComputedStyle(document.querySelector('.tiles .tile')).borderTopColor")
                    pg.mouse.move(0, 0); pg.focus('.tiles .tile'); pg.keyboard.press("Shift+Tab"); pg.keyboard.press("Tab"); pg.wait_for_timeout(50)
                    foc = pg.evaluate("(() => { const a = document.activeElement, c = getComputedStyle(a); return [a.matches('.tiles .tile'), c.outlineStyle, parseFloat(c.outlineWidth)]; })()")
                    expect(f"{lang}: hover changes a tile's border and keyboard focus draws an outline on it", hov != rest and foc[0] and foc[1] != "none" and foc[2] >= 2, (rest, hov, foc))
                if name == "index.html" and w == 1440:   # the tiles are 60 % opaque, so the page's green shape shows through (teacher 2026-12-06)
                    al = pg.evaluate("[...document.querySelectorAll('.tile')].map(e => { const m = getComputedStyle(e).backgroundColor.match(/[\\d.]+/g); return m.length > 3 ? +m[m.length - 1] : 1; })")
                    expect(f"{lang}: every tile's background is 60 % opaque", bool(al) and all(abs(a - 0.6) < 0.01 for a in al), sorted(set(al)))
                if name == "index.html" and w == 390:
                    top = pg.evaluate("document.querySelector('.tiles .tile').getBoundingClientRect().top")
                    expect(f"{lang}: at 390 x 844 the first module tile starts in the first screen ({round(top)} px)", top < 844 - 60)
                pg.close()
    # the concept cards in a browser (kortit.js), over http so that Käsitetakomo can read site/kortit/*.json
    import functools, http.server, threading
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    URL = f"http://127.0.0.1:{srv.server_address[1]}/"
    lid = next((l["id"] for c in curriculum for l in curriculum[c]["lessons"] if (SITE / f"{l['id']}.html").is_file()
                and concept_cards.chapter_cards(c, l["id"], "fi") and 'data-kortti=' in (SITE / f"{l['id']}.html").read_text()), None)
    if lid:
        code = lid.split("-")[0].upper()
        ctx = b.new_context(viewport={"width": 1280, "height": 900}); pg = ctx.new_page(); pg.goto(URL + f"{lid}.html"); pg.wait_for_timeout(300)
        expect(f"{lid}: Kertaa luvun käsitteet starts closed and opens from its summary (teacher 2026-11-06)", pg.evaluate("!document.querySelector('details.kc-fold').open"))
        pg.click("details.kc-fold > summary"); pg.wait_for_timeout(200)
        first = concept_cards.chapter_cards(code, lid, "fi")[0]["id"]
        st = lambda: pg.evaluate(f"(JSON.parse(localStorage.getItem('ruukkilabra:kortit') || '{{}}')['{first}'] || null)")
        card = f'#kertaa-kasitteet .kc-card[data-id="{first}"]'
        pg.focus(card + " .kc-face"); pg.keyboard.press("Enter"); pg.wait_for_timeout(500)
        expect(f"{lid}: a card turns with Enter and says so (aria-expanded)", pg.get_attribute(card + " .kc-face", "aria-expanded") == "true")
        n_ch = len(concept_cards.chapter_cards(code, lid, "fi"))
        n = pg.evaluate("document.querySelectorAll('#kertaa-kasitteet .kc-card').length")
        expect(f"{lid}: the section shows two cards at a time (teacher 2026-11-04)", n == min(2, n_ch), n)
        wide = pg.evaluate("(() => { const r = document.querySelector('#kertaa-kasitteet .kc-row'); return r.scrollWidth - r.clientWidth; })()")
        expect(f"{lid}: the cards fit the column, no sideways scroll", wide <= 1, wide)
        pg.click(card + " .kc-again")
        e = st(); expect(f"{lid}: 'Kertaa myöhemmin' puts the card in the deck (ruukkilabra:kortit)", bool(e) and e["tila"] == "kertaa" and e["osasinPutki"] == 0 and e["muokattu"] > 0, e)
        pg.wait_for_timeout(1700)
        ids = pg.evaluate("[...document.querySelectorAll('#kertaa-kasitteet .kc-card')].map(c => c.dataset.id)")
        expect(f"{lid}: an answered card gives its place to the next one", first not in ids and len(ids) == min(2, n_ch - 1), ids)
        for i in range(3):    # three 'Osasin' in a row, one per visit (the card comes back first on a reload)
            pg.reload(); pg.wait_for_timeout(300); pg.click("details.kc-fold > summary"); pg.click(card + " .kc-face"); pg.wait_for_timeout(500); pg.click(card + " .kc-good")
        e = st(); expect(f"{lid}: three 'Osasin' in a row take it out of the deck", bool(e) and e["tila"] == "osasin" and e["osasinPutki"] == 3, e)
        # scheduled review (work queue 17d PR 1, K7): the card comes back after 5, 10 and 20 days, one "Osasin" per step
        day = 86400000
        days_ahead = lambda e: (e["era"] - pg.evaluate("Date.now()")) / day   # whole local days: an hour of DST slack either side
        expect(f"{lid}: a card taken out of the deck is due in 5 days (porras 0, era a local midnight)", e.get("porras") == 0 and 3.9 <= days_ahead(e) <= 5.1, e)
        pg.reload(); pg.wait_for_timeout(300); pg.click("details.kc-fold > summary")
        expect(f"{lid}: before the due day the card is not in the deck", pg.evaluate(f"!document.querySelector('{card}')?.classList.contains('in-deck')"))
        for step, (want, lo, hi) in enumerate([(1, 9, 10), (2, 19, 20), (None, 0, 0)]):
            pg.evaluate(f"(() => {{ const k = JSON.parse(localStorage.getItem('ruukkilabra:kortit')); k['{first}'].era = Date.now() - 1000; localStorage.setItem('ruukkilabra:kortit', JSON.stringify(k)); }})()")
            pg.reload(); pg.wait_for_timeout(300); pg.click("details.kc-fold > summary")
            expect(f"{lid}: step {step + 1}: a card whose day has come is in the deck again", pg.evaluate(f"document.querySelector('{card}')?.classList.contains('in-deck')"))
            pg.click(card + " .kc-face"); pg.wait_for_timeout(500); pg.click(card + " .kc-good")
            e = st()
            if want:
                expect(f"{lid}: step {step + 1}: one 'Osasin' moves it to porras {want}, due in {lo}-{hi} days", e["tila"] == "osasin" and e["porras"] == want and lo - 0.1 <= days_ahead(e) <= hi + 0.1, e)
            else:
                expect(f"{lid}: after the last step (20 days) the card stays out for good", e["tila"] == "osasin" and "porras" not in e and "era" not in e, e)
        pg.evaluate(f"(() => {{ const k = JSON.parse(localStorage.getItem('ruukkilabra:kortit')); k['{first}'] = {{tila: 'osasin', osasinPutki: 3, porras: 1, era: Date.now() - 1000, muokattu: 1}}; localStorage.setItem('ruukkilabra:kortit', JSON.stringify(k)); }})()")
        pg.reload(); pg.wait_for_timeout(300); pg.click("details.kc-fold > summary")
        pg.click(card + " .kc-face"); pg.wait_for_timeout(500); pg.click(card + " .kc-again")
        e = st(); expect(f"{lid}: 'Kertaa myöhemmin' on a returned card starts from the beginning (no porras, no era)", e["tila"] == "kertaa" and e["osasinPutki"] == 0 and "porras" not in e and "era" not in e, e)
        pg.evaluate(f"(() => {{ const k = JSON.parse(localStorage.getItem('ruukkilabra:kortit')); k['{first}'] = {{tila: 'osasin', osasinPutki: 3, muokattu: 1}}; localStorage.setItem('ruukkilabra:kortit', JSON.stringify(k)); }})()")
        pg.reload(); pg.wait_for_timeout(300); pg.click("details.kc-fold > summary")
        expect(f"{lid}: a card taken out before this change (no porras) is never scheduled", pg.evaluate(f"!document.querySelector('{card}')?.classList.contains('in-deck')"))
        term = "#selita .kc-term-btn >> nth=0"
        pg.locator(term).scroll_into_view_if_needed(); pg.click(term); pg.wait_for_timeout(50)
        opened = pg.evaluate("!!document.querySelector('.kc-pop') && document.querySelector('#selita .kc-term-btn').getAttribute('aria-expanded') === 'true'")
        pg.keyboard.press("Escape")
        closed = pg.evaluate("!document.querySelector('.kc-pop') && document.activeElement.classList.contains('kc-term-btn')")
        pg.click(term); pg.mouse.click(5, 300); out_click = pg.evaluate("!document.querySelector('.kc-pop')")
        expect(f"{lid}: a bold term opens its popover, Esc and a click outside close it", opened and closed and out_click, (opened, closed, out_click))
        pg.evaluate("localStorage.clear()")
        # Yleinen virhekäsitys and Tiivistelmä are closed <details> boxes (work queue 8): the chips inside open by keyboard
        box = pg.locator("details.theory-box:has(.kc-chips) > summary"); box.focus(); was_closed = pg.evaluate("!document.querySelector('details.theory-box:has(.kc-chips)').open")
        pg.keyboard.press("Enter"); pg.wait_for_timeout(100)
        expect(f"{lid}: the Tiivistelmä box starts closed and opens with Enter", was_closed and pg.evaluate("document.querySelector('details.theory-box:has(.kc-chips)').open"))
        pg.locator(".kc-chips .kc-chip >> nth=0").scroll_into_view_if_needed(); pg.click(".kc-chips .kc-chip >> nth=0"); pg.click(".kc-pop .kc-add")
        added = pg.evaluate("Object.values(JSON.parse(localStorage.getItem('ruukkilabra:kortit') || '{}')).some(e => e.tila === 'kertaa')")
        expect(f"{lid}: a chip opens the popover and 'Lisää kertauspakkaan' adds the card", added)
        pg.goto(URL + f"{code}.html"); pg.wait_for_timeout(200)
        deck = pg.evaluate("[document.querySelector('.kc-deck .l-num')?.textContent || '', document.querySelector('.kc-deck .ch-box > a')?.getAttribute('href') || '']")
        expect(f"{code}.html: the Kertauspakkasi tile counts the deck and opens it", deck[0].startswith("1 ") and deck[1] == f"kasitteet.html?moduuli={code}&pakka=oma", deck)
        pg.goto(URL + f"kasitteet.html?moduuli={code}&pakka=oma"); pg.wait_for_timeout(300)
        expect("Käsitetakomo: ?pakka=oma studies the student's own deck", pg.evaluate("document.querySelectorAll('.kc-study .kc-card').length === 1"))
        if (SITE / f"{code}-sovella.html").is_file():
            pg.goto(URL + f"{code}-sovella.html"); pg.wait_for_timeout(200)
            expect(f"{code}-sovella.html: 'Varmista käsitteet' shows the deck's cards", pg.evaluate("!document.querySelector('.kc-practice').hidden && document.querySelectorAll('.kc-practice .kc-card').length > 0"))
            pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(200)
            expect(f"{code}-sovella.html: an empty deck shows no section", pg.evaluate("document.querySelector('.kc-practice').hidden"))
        ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900}); pg = ctx.new_page()
        pg.add_init_script("Storage.prototype.setItem = () => { throw new Error('blocked'); }; Storage.prototype.getItem = () => { throw new Error('blocked'); };")
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL + f"{lid}.html"); pg.wait_for_timeout(200); pg.click("details.kc-fold > summary")
        pg.click('#kertaa-kasitteet .kc-face >> nth=0'); pg.wait_for_timeout(500); pg.click('#kertaa-kasitteet .kc-again >> nth=0')
        expect(f"{lid}: a browser that refuses storage still turns and marks cards (try/catch)", not errs and pg.evaluate("document.querySelector('#kertaa-kasitteet .kc-status').textContent.length > 0"), errs)
        ctx.close()
    pg = b.new_page(viewport={"width": 360, "height": 780})
    code = next(c for c in curriculum if concept_cards.cards_of(c, "fi"))
    m = concept_cards.module(code); topics = [a["id"] for a in m["aiheet"]][:2]
    for q, sel, what in ((f"?moduuli={code}&aihe={','.join(topics)}", ".kc-study .kc-card", "a topic link starts the combined topics' cards"),
                         (f"?kurssi={code}&aihe={topics[0]}", ".kc-study .kc-card", "an old ?kurssi= link still works"),
                         (f"?moduuli={code}", ".kc-topics", "a module link opens the topic menu"),
                         (f"?moduuli={code}&pakka=oma", ".kc-empty", "the own deck, empty, says how to fill it"),
                         ("?moduuli=FY99", ".kc-grid", "an unknown module goes to the module menu"),
                         (f"?moduuli={code}&aihe=ei-ole", ".kc-topics", "an unknown topic goes to the topic menu"),
                         ("?aihe=%3Cscript%3E", ".kc-grid", "a malformed topic goes to the module menu")):
        pg.goto(URL + "kasitteet.html" + q); pg.wait_for_timeout(250)
        expect(f"Käsitetakomo: {what}", pg.evaluate(f"!!document.querySelector('{sel}') && document.querySelector('.kc-static').hidden"), q)
    found = pg.evaluate(JS); expect("Käsitetakomo at 360 px: no sideways scroll, header on one row", not found, found)
    pg.close()
    # 115.F: the start row of combined topics shows only when a topic is selected, and nothing under it moves
    shown = "[...document.querySelectorAll('.kc-start, .kc-clear')].filter(e => e.checkVisibility({visibilityProperty: true})).length"
    place = "Math.round(document.querySelector('.kc-mode').getBoundingClientRect().top + scrollY)"
    on_pick = "document.activeElement === document.querySelector('.kc-pick')"
    for page in [("" if l == i18n.SOURCE else l + "/") + "kasitteet.html" for l in i18n.languages()] + ["ke/kasitteet.html"]:
        if not (SITE / page).is_file(): continue
        for w in (390, 1280):
            pg = b.new_page(viewport={"width": w, "height": 900}); pg.goto(URL + page); pg.wait_for_timeout(250)
            pg.click(".kc-tile:not([disabled]) >> nth=0"); pg.wait_for_selector(".kc-pick")
            at = pg.evaluate(place); none = pg.evaluate(shown)
            pg.click(".kc-pick >> nth=0"); one = pg.evaluate(shown), pg.evaluate(place)
            pg.click(".kc-pick >> nth=0"); again = pg.evaluate(shown)
            expect(f"{page} at {w} px: Aloita and Tyhjennä show only with a topic selected, and what is under them does not move", (none, one, again) == (0, (2, at), 0), (none, one, again, at))
            pg.click(".kc-pick >> nth=0"); pg.focus(".kc-clear"); pg.keyboard.press("Enter")
            expect(f"{page} at {w} px: Tyhjennä with the keyboard clears the choice and leaves the focus on the topic that was chosen", pg.evaluate(shown) == 0 and pg.evaluate(on_pick) and pg.get_attribute(".kc-pick >> nth=0", "aria-pressed") == "false", pg.evaluate("document.activeElement.className"))
            pg.close()
    # an exercise's data table fills its frame (the caption sets its least width), two columns as seven, and nothing scrolls sideways
    TABLES = """() => { document.querySelectorAll('details').forEach(d => d.open = true); if (window.flFitTables) flFitTables();
      return [...document.querySelectorAll('table.ex-data')].filter(t => !t.closest('.data-fig') && !t.classList.contains('tbl-stack') && t.checkVisibility())
        .map(t => [t.tHead.rows[0].cells.length, Math.round(t.clientWidth - t.tHead.getBoundingClientRect().width), t.scrollWidth - t.clientWidth]); }"""
    for lid in ("fy1-5", "fy8-12"):          # short captions over two columns; a seven-column table
        if not (SITE / f"{lid}.html").is_file(): continue
        for w in (360, 390, 1280):
            pg = b.new_page(viewport={"width": w, "height": 900}); pg.goto(URL + f"{lid}.html"); pg.wait_for_timeout(600)
            got = pg.evaluate(TABLES)
            bad = [t for t in got if t[1] > 2 or t[2] > 1]          # [columns, empty strip beside the table, sideways scroll]
            expect(f"{lid}.html at {w} px: an exercise's data table fills its frame and does not scroll", got and not bad, bad or got)
            expect(f"{lid}.html at {w} px: the page does not scroll sideways", pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
            pg.close()
    # work queue 8d: a long concept-card title breaks only at a syllable, with a hyphen, and the card's lang matches its text
    BREAKS = """() => { const bad = []; const doc = document;
      for (const f of doc.querySelectorAll('.kc-study .kc-card .kc-front, .kc-topic-label, .kc-tile-name, .kc-dl dt')) {
        if (!f.offsetParent) continue;
        const tn = [...f.childNodes].find(n => n.nodeType === 3); if (!tn) continue;
        const s = tn.data, r = doc.createRange(); let prev = null, shy = false;
        for (let i = 0; i < s.length; i++) {
          if (s[i] === '\\u00ad') { shy = true; continue; }
          r.setStart(tn, i); r.setEnd(tn, i + 1); const q = r.getClientRects()[0]; if (!q || !q.width) continue;
          if (prev && /[A-Za-zÅÄÖåäö]/.test(s[i]) && /[A-Za-zÅÄÖåäö]/.test(s[i - 1]) && !shy && q.top > prev.top + q.height / 2) bad.push(s.slice(Math.max(0, i - 6), i + 3));
          prev = shy ? null : q; shy = false;   // Chromium reports the box of the letter after a soft-hyphen break on the line before it: that letter is no reference
        }
        if (f.scrollWidth > f.clientWidth + 1) bad.push('overflow: ' + s.slice(0, 20));
      }
      return bad; }"""
    for lang in i18n.languages():
        pre = "" if lang == i18n.SOURCE else lang + "/"
        dl = concept_cards.data_lang(lang)
        pairs = [(c, k) for c in concept_cards.modules(dl) for k in concept_cards.cards_of(c, lang)]
        if not pairs: continue
        code, card = max(pairs, key=lambda p: max(len(w) for w in p[1]["kasite"].split()))
        want = "en" if lang == "en" else "fi"
        for w, hgt in ((320, 780), (340, 780), (360, 780), (375, 780), (1280, 900)):   # several narrow widths: the break choice depends on the width and the font
            pg = b.new_page(viewport={"width": w, "height": hgt})
            pg.goto(URL + f"{pre}kasitteet.html?moduuli={code}&aihe={card['aihe']}"); pg.wait_for_timeout(400)
            root = pg.evaluate("document.documentElement.lang")
            expect(f"{lang}/kasitteet.html at {w} px: the page language is {want} and the card texts have no foreign lang", root.startswith(want) and pg.evaluate(f"[...document.querySelectorAll('.kc-app [lang], .kc-card [lang]')].every(e => e.lang.startsWith('{want}'))"), root)
            shy = pg.evaluate("[...document.querySelectorAll('.kc-front')].some(e => e.textContent.includes('\\u00ad'))")
            expect(f"{lang}/kasitteet.html at {w} px: soft hyphens only on Finnish cards ({card['kasite']})", shy == (want == "fi"), shy)
            pg.wait_for_timeout(300)
            found = pg.evaluate(BREAKS)
            expect(f"{lang}/kasitteet.html at {w} px: long card titles break only at a syllable with a hyphen, none overflows", not found, found[:4])
            pg.close()
    srv.shutdown()
    b.close()
sys.exit(1 if fails else 0)
