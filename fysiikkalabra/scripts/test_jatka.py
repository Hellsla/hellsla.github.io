"""Design audit 2026-11-10, P0: the menu on a phone, the skip link, the named self-assessment levels and Jatka
(templates/page.html, lesson.html, site.css, jatka.js, lesson.js). Needs a built site/ (python scripts/build.py).

  python scripts/test_jatka.py

- At 390 px the header's links are gone and one Valikko button opens them all; at 1440 px the links show and the
  button is gone. The first Tab stop of a page is Siirry sisältöön, and it points at <main id="sisalto">.
- A lesson's self-assessment row shows a short name on every level before any choice; a choice shows its sentence.
- Reloading keeps the chosen level, the row and the marks, and closes the menu. A visit alone marks no tile and
  records no stage; a record written before the change (no stage count) is read as started and never rewritten.
- A module page shows no Jatka row and no tile state for a reader who has started nothing; after a chapter has been
  opened its module page shows the row with a link to it, and a finished and a started chapter are marked on their tiles.
- The front page (restyle 1b, teacher 2026-12-06, B 287): the large tile is the first chapter and Aloita for a reader
  who has started nothing, without scripts' storage too; after a chapter has been opened it says "Olet tässä:", names
  that chapter and its stage, and its one link is Jatka; a finished last chapter gives way to the next unfinished one;
  a course tile shows "n/n lukua" and a bar only once a chapter is finished (never 0/n), a tick and "Tehty" when every
  published chapter is, and loses the tick when one is not (a newly published chapter); a record without a stage count
  is not a finished chapter; Tyhjennä works as on the module page; the front page writes nothing to storage; the tile
  is as tall started as not, with no sideways scroll at 360 px.
"""
import json, pathlib, sys, html as _h, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "scripts"))
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += 0 if ok else 1


curriculum = json.loads((ROOT / "curriculum.json").read_text())
COURSE = next(c for c in ("FY5", "FY3", "FY1") if (SITE / f"{c}.html").exists())
ids = [l["id"] for l in curriculum[COURSE]["lessons"] if (SITE / f"{l['id']}.html").exists()]
assert len(ids) >= 4, "the test needs a module with four published chapters"
FIRST, SECOND, THIRD, OPEN = ids[:4]

try:
    from playwright.sync_api import sync_playwright
    from _browser import launch
except ImportError:
    print("(no playwright: browser checks skipped)"); sys.exit(0)
with sync_playwright() as pw:
    b = launch(pw)
    # 1. the menu and the skip link
    for name in ("index.html", f"{COURSE}.html", f"{OPEN}.html", "en/index.html"):
        if not (SITE / name).exists(): continue
        pg = b.new_page(viewport={"width": 390, "height": 844}); pg.goto((SITE / name).as_uri())
        shown = pg.evaluate("[...document.querySelectorAll('header.top nav > a:not(.nav-search)')].filter(a => a.offsetParent).length")
        expect(f"{name} at 390 px: no loose header links, one menu button", shown == 0 and pg.is_visible(".nav-menu > summary") and pg.evaluate("(() => { const r = document.querySelector('.nav-menu > summary').getBoundingClientRect(); return r.width >= 44 && r.height >= 44 && document.querySelector('.nav-menu-t').textContent.trim().length > 2; })()"), shown)
        pg.click(".nav-menu > summary")
        links = pg.evaluate("[...document.querySelectorAll('.nav-menu[open] .nav-list a')].filter(a => a.offsetParent && !a.closest('.nav-sub:not([open]) > ul') && a.getBoundingClientRect().height >= 44).map(a => a.getAttribute('href'))")
        want = ["index.html#moduulit", "nain-opiskelet.html"]   # menu plan 2026-12-23: Moduulit, Näin opiskelet and Materiaalit; Haku is the header's magnifier, Opettajalle and Sivustosta are in the footer
        rows = pg.evaluate("[...document.querySelectorAll('.nav-menu[open] .nav-list > li')].map(li => li.firstElementChild.tagName)")
        expect(f"{name} at 390 px: the menu opens Moduulit, Näin opiskelet and Materiaalit (44 px rows), no Haku", [l.split("/")[-1] for l in links] == want and rows == ["A", "A", "DETAILS"]
               and pg.evaluate("document.querySelector('.nav-sub > summary').getBoundingClientRect().height >= 44") and pg.is_visible("header.top a.nav-search"), [links, rows])
        pg.click(".nav-sub > summary")
        links = pg.evaluate("[...document.querySelectorAll('.nav-menu[open] .nav-list a')].filter(a => a.offsetParent && !a.closest('.nav-sub:not([open]) > ul') && a.getBoundingClientRect().height >= 44).map(a => a.getAttribute('href'))")
        expect(f"{name} at 390 px: Materiaalit opens Kirjavinkit, Kuuntele ja katso, Vihkot, Kaavat and Käsitetakomo under it", [l.split("/")[-1] for l in links] == want + ["lukuvinkit.html", "podcastit.html", "vihkot.html", "kaavat.html", "kasitteet.html"], links)
        foot = pg.evaluate("[...document.querySelectorAll('footer.bottom a')].filter(a => a.getBoundingClientRect().height >= 44).map(a => a.getAttribute('href').split('/').pop())")
        expect(f"{name}: the footer links Opettajalle and Sivustosta (44 px)", "tietoa.html" in foot and "tyokalut.html" in foot and foot.index("tyokalut.html") < foot.index("tietoa.html"), foot)
        over = pg.evaluate("document.documentElement.scrollWidth > innerWidth")
        expect(f"{name} at 390 px: the open menu causes no sideways scroll", not over)
        pg.reload(); pg.wait_for_timeout(100)
        expect(f"{name} at 390 px: after a reload the menu is closed and opens again", not pg.is_visible(".nav-menu .nav-list") and (pg.click(".nav-menu > summary") or pg.is_visible(".nav-menu .nav-list")))
        missing = [l for l in links if not (SITE / name).parent.joinpath(l.split("#")[0]).resolve().exists()]
        expect(f"{name}: every menu link leads to a page", not missing, missing)
        pg.close()
        pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto((SITE / name).as_uri())
        expect(f"{name} at 1440 px: the links show, the menu button does not", not pg.is_visible(".nav-menu > summary") and pg.is_visible("header.top nav > a.nav-study") and pg.is_visible(".nav-more > summary")
               and not pg.query_selector("header.top a.nav-teacher, header.top a.nav-about"))
        pg.click(".nav-more > summary")
        more = pg.evaluate("[...document.querySelectorAll('.nav-more[open] .nav-list a')].filter(a => a.offsetParent && a.getBoundingClientRect().height >= 44).map(a => a.getAttribute('href').split('/').pop())")
        expect(f"{name} at 1440 px: Materiaalit opens Kirjavinkit, Kuuntele ja katso, Vihkot, Kaavat and Käsitetakomo, inside the window", more == ["lukuvinkit.html", "podcastit.html", "vihkot.html", "kaavat.html", "kasitteet.html"]
               and pg.evaluate("(() => { const r = document.querySelector('.nav-more .nav-list').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth && document.documentElement.scrollWidth <= innerWidth; })()"), more)
        pg.click(".nav-more > summary")
        for w in (1151, 1152):   # the limit where the links give way to the button (site.css, 72rem): on both sides the header is one row
            pg.set_viewport_size({"width": w, "height": 900}); pg.wait_for_timeout(150)
            row = pg.evaluate("(() => { const h = document.querySelector('header.top'), n = h.querySelector('nav'), v = [...n.children].filter(c => c.getBoundingClientRect().width > 0); return [new Set(v.map(c => Math.round(c.getBoundingClientRect().top))).size, Math.abs(n.getBoundingClientRect().top - h.querySelector('.brand').getBoundingClientRect().top) < 30, document.documentElement.scrollWidth <= innerWidth, n.querySelector('.nav-more').getBoundingClientRect().width > 0]; })()")
            expect(f"{name} at {w} px: the header is one row, {'links' if w == 1152 else 'the menu button'}", row[0] == 1 and row[1] and row[2] and row[3] == (w == 1152), row)
        for w, px in ((1599, 16), (1760, 17.41), (1920, 18.82), (2560, 18.82)):   # a wide screen reads from the back of the classroom (site.css, 2026-11-11): the root size grows from 1600 px, 17 px text is 20 px at 1920 px and no larger beyond
            pg.set_viewport_size({"width": w, "height": 1000}); pg.wait_for_timeout(150)
            got = pg.evaluate("[parseFloat(getComputedStyle(document.documentElement).fontSize), document.documentElement.scrollWidth <= innerWidth, Math.round(document.querySelector('.page').getBoundingClientRect().width)]")
            expect(f"{name} at {w} px: root size {px} px, the page 80rem wide, no sideways scroll", abs(got[0] - px) < 0.06 and got[1] and abs(got[2] - min(80 * got[0], w - 32)) < 2, got)
        pg.set_viewport_size({"width": 1440, "height": 900}); pg.reload()   # a fresh page: the Materiaalit button was clicked above and would be where Tab starts from
        pg.keyboard.press("Tab")
        first = pg.evaluate("(() => { const a = document.activeElement; const r = a.getBoundingClientRect(); return [a.className, a.getAttribute('href'), r.top >= 0 && r.height > 20, !!document.querySelector('main#sisalto')]; })()")
        expect(f"{name}: the first Tab stop is the skip link, in view, to the main content", first == ["skip", "#sisalto", True, True], first)
        pg.close()
    # 1b. no page built from the lesson template scrolls sideways on a phone, closed or with its stage list open: the long
    # section names of an investigation or a guide go on the stage button (2026-11-10)
    kinds = [n for n in (f"{OPEN}.html", "fy10-heiluri.html", "tvt-kuvaaja.html", f"{COURSE}-koe.html", f"{COURSE}-sovella.html", "en/fy14-plasma.html", f"fi-easy/{OPEN}.html") if (SITE / n).exists()]
    for name in kinds:
        for w in (320, 360):
            pg = b.new_page(viewport={"width": w, "height": 780}); pg.goto((SITE / name).as_uri()); pg.wait_for_timeout(300)
            closed = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            opened = None
            if pg.is_visible(".toc-now"):
                pg.click(".toc-now"); pg.wait_for_timeout(100); opened = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            expect(f"{name} at {w} px: no sideways scroll, with the stage list closed and open", closed <= 0 and (opened is None or opened <= 0), (closed, opened))
            if opened is not None:      # the closed bar stays one row high whatever stage is on screen, so a heading scrolled to is not under it
                pg.keyboard.press("Escape")
                tall = pg.evaluate("""async () => { const n = document.querySelector('nav.toc'), out = [];
                    for (const a of n.querySelectorAll('a[href^="#"]')) { const t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); if (!t) continue;
                      t.scrollIntoView(); await new Promise((f) => setTimeout(f, 250)); const h = Math.round(n.getBoundingClientRect().height);
                      const head = t.matches('h1,h2,h3') ? t : t.querySelector('h2,h3'); const under = head ? Math.round(n.getBoundingClientRect().bottom - head.getBoundingClientRect().top) : 0;
                      if (h > 64 || under > 2) out.push([a.getAttribute('href'), h, under]); }
                    return out; }""")
                expect(f"{name} at {w} px: at every stage the bar is one row high and the stage's heading is not under it", not tall, tall)
            pg.close()
    # 2. the self-assessment levels by name
    pg = b.new_page(viewport={"width": 390, "height": 844}); pg.goto((SITE / f"{OPEN}.html").as_uri()); pg.wait_for_timeout(300)
    names = pg.evaluate("""(() => { const fs = document.querySelector('fieldset.sa-rate'); if (!fs) return null;
      return [...fs.querySelectorAll('.sa-opt')].map(o => [o.dataset.level, o.querySelector('.sa-sw').textContent.trim(), getComputedStyle(o.querySelector('.sa-sw')).backgroundColor]); })()""")
    expect("a self-assessment row names all five levels before any choice", bool(names) and [n[0] for n in names] == ["d", "c", "b", "a", "x"] and all(len(n[1]) > 3 for n in names), names)
    expect("every level shows its own colour before it is chosen (teacher 2026-11-13)", bool(names) and len({n[2] for n in names}) == 5, names)
    if names:
        pg.click("fieldset.sa-rate .sa-opt[data-level=c]"); pg.wait_for_timeout(400)
        got = pg.evaluate("(() => { const fs = document.querySelector('fieldset.sa-rate'); return [fs.querySelector('.sa-desc').textContent.trim().length > 10, getComputedStyle(fs.querySelector('.sa-opt[data-level=c] .sa-sw')).backgroundColor !== getComputedStyle(fs.querySelector('.sa-opt[data-level=b] .sa-sw')).backgroundColor, document.documentElement.scrollWidth > innerWidth]; })()")
        expect("the chosen level shows its sentence and its colour, with no sideways scroll at 390 px", got == [True, True, False], got)
        pg.reload(); pg.wait_for_timeout(500)
        back = pg.evaluate("(() => { const fs = document.querySelector('fieldset.sa-rate'); const c = fs.querySelector('input:checked'); return [c && c.value, fs.querySelector('.sa-desc').textContent.trim().length > 10]; })()")
        expect("after a reload the chosen level is still chosen, with its sentence", back == ["c", True], back)
    pg.close()
    # 3. Jatka
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.goto((SITE / f"{COURSE}.html").as_uri()); pg.wait_for_timeout(150)
    quiet = pg.evaluate("document.getElementById('jatka') && document.getElementById('jatka').hidden && !document.querySelector('.ch-state')")
    expect(f"{COURSE}.html: no Jatka row and no tile state before a chapter is started", quiet is True, quiet)
    # the front page's large tile and the course tiles' progress (restyle 1b)
    HOME = (SITE / "index.html").read_text()
    TX = json.loads(_h.unescape(re.search(r'id="jatka" data-t="([^"]*)"', HOME).group(1)))
    BIG = """(() => { const b = document.getElementById('jatka'), a = b.querySelectorAll('a'), r = b.getBoundingClientRect();
      return { links: a.length, href: a[0] && a[0].getAttribute('href'), go: a[0] && a[0].textContent, text: b.querySelector('.tile-start-text').textContent, clear: !!b.querySelector('button.resume-clear'),
        h: Math.round(r.height), over: document.documentElement.scrollWidth > innerWidth, state: b.dataset.state || '',
        prog: Object.fromEntries([...document.querySelectorAll('a.tile .tile-prog')].map((p) => [p.closest('a').getAttribute('href'), [p.textContent, p.classList.contains('is-done'), !!p.querySelector('.tile-bar')]])) }; })()"""
    STATIC_HREF = re.search(r'<a class="button" href="([^"]+)"', HOME).group(1)
    pg.goto((SITE / "index.html").as_uri()); pg.wait_for_timeout(150)
    big0 = pg.evaluate(BIG)
    expect("index.html: nothing started: the large tile is the first chapter with the one link Aloita, no Tyhjennä, no progress on any tile",
           big0["links"] == 1 and big0["href"] == STATIC_HREF and big0["go"] == TX["start"] and not big0["clear"] and big0["prog"] == {} and TX["here"] not in big0["text"], big0)
    expect("index.html: the front page writes nothing to storage", pg.evaluate("localStorage.length") == 0)
    pg.goto((SITE / f"{OPEN}.html").as_uri()); pg.wait_for_timeout(600)
    last = pg.evaluate("JSON.parse(localStorage.getItem('ruukkilabra:viimeisin') || 'null')")
    expect("opening a chapter records it as the last one, with its stage", bool(last) and last.get("file") == f"{OPEN}.html" and last.get("n") == 1 and last.get("of", 0) >= 3 and COURSE in last.get("num", ""), last)
    of = (last or {}).get("of", 7)
    pg.goto((SITE / f"{COURSE}.html").as_uri()); pg.wait_for_timeout(150)
    visit = pg.evaluate("[document.getElementById('jatka').hidden, document.querySelectorAll('.ch-state').length, localStorage.getItem('ruukkilabra:%s')]" % OPEN)
    expect("a visit alone is not progress: the row offers the chapter, but no tile is marked and no stage is recorded", visit == [False, 0, None], visit)
    # a record written before 2026-11-10 has no stage count: it is read as it is, shown as started, and left untouched
    old = json.dumps({"done": ["herata"], "answered": ["herata:0"]})
    pg.evaluate("([k, v]) => localStorage.setItem('ruukkilabra:' + k, v)", [SECOND, old]); pg.reload(); pg.wait_for_timeout(150)
    got = pg.evaluate("""(f) => { const a = document.querySelector('ol.ch-cards a[href="' + f + '.html"]'); const s = a.closest('.ch-box').querySelector('.ch-state'); return [s && s.textContent, s && s.classList.contains('is-done'), localStorage.getItem('ruukkilabra:' + f)]; }""", SECOND)
    expect("an older record without a stage count shows as started, never as finished, and is not rewritten", bool(got[0]) and "/" not in got[0] and got[1] is False and got[2] == old, got)
    pg.goto((SITE / f"{SECOND}.html").as_uri()); pg.wait_for_timeout(600)
    kept = pg.evaluate("JSON.parse(localStorage.getItem('ruukkilabra:%s'))" % SECOND)
    expect("opening that chapter keeps its done stages and answers", kept.get("done") == ["herata"] and kept.get("answered") == ["herata:0"], kept)
    pg.evaluate("([k, last]) => { localStorage.removeItem('ruukkilabra:' + k); localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(last)); }", [SECOND, last])
    pg.evaluate("""([a, b, of]) => { localStorage.setItem('ruukkilabra:' + a, JSON.stringify({ done: Array.from({ length: of }, (x, i) => 's' + i), answered: [], of }));
      localStorage.setItem('ruukkilabra:' + b, JSON.stringify({ done: ['s0', 's1'], answered: [], of })); }""", [FIRST, THIRD, of])
    pg.goto((SITE / "index.html").as_uri()); pg.wait_for_timeout(150)
    NPUB = len(ids); mod_href = f"{COURSE}.html"
    before = pg.evaluate("JSON.stringify(Object.entries(localStorage).sort())")
    big = pg.evaluate(BIG)
    expect("the front page: the large tile says Olet tässä, names the chapter opened last and its stage, and its one link is Jatka; Tyhjennä is there",
           big["links"] == 1 and big["href"] == f"{OPEN}.html" and big["go"] == TX["resume"] and big["clear"] and big["text"].startswith(TX["here"]) and COURSE in big["text"]
           and TX["stage"].replace("%n", str(last["n"])).replace("%of", str(last["of"])) in big["text"], big)
    expect("the front page: the course with one finished chapter shows '1/N lukua' and a bar, no other tile shows anything (never 0/n)",
           big["prog"] == {mod_href: [(TX["chapters_one"] if NPUB == 1 else TX["chapters"]).replace("%n", "1").replace("%of", str(NPUB)), False, True]}, big["prog"])
    expect("the front page: the large tile is as tall started as not (no jump)", abs(big["h"] - big0["h"]) <= 1, (big0["h"], big["h"]))
    expect("the front page reads only: storage is unchanged by it", pg.evaluate("JSON.stringify(Object.entries(localStorage).sort())") == before)
    tab = pg.evaluate("""(() => { const b = document.querySelector('#jatka a.button'), c = getComputedStyle(b); const lum = (s) => { const v = s.match(/[\\d.]+/g).slice(0, 3).map((x) => { x /= 255; return x <= .03928 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
      const a = lum(c.color), g = lum(c.backgroundColor); return [(Math.max(a, g) + .05) / (Math.min(a, g) + .05), b.getBoundingClientRect().height, document.querySelector('#jatka .resume-clear').getBoundingClientRect().height]; })()""")
    expect(f"the front page: Jatka is white on the green at {tab[0]:.1f}:1 (AA), both buttons 44 px", tab[0] >= 4.5 and tab[1] >= 44 and tab[2] >= 44, tab)
    # the last chapter finished: the tile offers the next unfinished chapter of the page's order
    pg.evaluate("([k, of]) => localStorage.setItem('ruukkilabra:' + k, JSON.stringify({ done: Array.from({ length: of }, (x, i) => 's' + i), answered: [], of }))", [OPEN, of]); pg.reload(); pg.wait_for_timeout(150)
    nxt = pg.evaluate(BIG); after = ids[ids.index(OPEN) + 1] if ids.index(OPEN) + 1 < len(ids) else None
    expect("the front page: when the chapter opened last is finished, Jatka leads to the next unfinished chapter", after is None or (nxt["href"] == f"{after}.html" and nxt["go"] == TX["resume"] and COURSE in nxt["text"]), nxt)
    expect("the front page: two finished chapters count as 2/N", nxt["prog"].get(mod_href, [""])[0].startswith("2/"), nxt["prog"])
    # every published chapter finished: a tick and Tehty, no bar; one unfinished again (a new chapter published): the tick goes
    pg.evaluate("([fs, of]) => fs.forEach((k) => localStorage.setItem('ruukkilabra:' + k, JSON.stringify({ done: Array.from({ length: of }, (x, i) => 's' + i), answered: [], of })))", [ids, of]); pg.reload(); pg.wait_for_timeout(150)
    full = pg.evaluate(BIG)
    tick = pg.evaluate("getComputedStyle(document.querySelector('a.tile .tile-prog.is-done .tile-prog-text'), '::before').content")
    expect("the front page: a course with every published chapter finished shows a tick and the word Tehty, no bar and no count", full["prog"].get(mod_href) == [TX["done"], True, False] and "\u2713" in tick, (full["prog"], tick))
    expect("the front page: with the module finished the large tile still has exactly one link, to an unfinished chapter elsewhere", full["links"] == 1 and full["href"] not in [f"{i}.html" for i in ids], full["href"])
    pg.evaluate("(k) => localStorage.setItem('ruukkilabra:' + k, JSON.stringify({ done: ['herata'], answered: [] }))", ids[-1]); pg.reload(); pg.wait_for_timeout(150)
    part = pg.evaluate(BIG)
    expect("the front page: one chapter not finished (a record without a stage count is not finished; a newly published chapter): the tick is gone, the count is N-1/N",
           part["prog"].get(mod_href, ["", True])[1] is False and part["prog"][mod_href][0].startswith(f"{NPUB - 1}/{NPUB}"), part["prog"])
    pg.set_viewport_size({"width": 360, "height": 780}); pg.wait_for_timeout(100)
    narrow = pg.evaluate("(() => { const b = document.getElementById('jatka'), R = (e) => e.getBoundingClientRect(), t = R(b); return [document.documentElement.scrollWidth <= innerWidth, [...b.querySelectorAll('a.button, button, .tile-start-title, .tile-stage')].every((e) => R(e).left >= t.left && R(e).right <= t.right + .5 && R(e).bottom <= t.bottom + .5), [...document.querySelectorAll('a.tile .tile-prog')].every((p) => R(p).right <= R(p.closest('a')).right && R(p).bottom <= R(p.closest('a')).bottom && p.scrollWidth <= p.clientWidth + 1)]; })()")
    expect("the front page at 360 px with progress: no sideways scroll, the large tile's parts and every tile's progress row inside their tiles", narrow == [True, True, True], narrow)
    pg.set_viewport_size({"width": 1440, "height": 900})
    # Tyhjennä on the front page: cancelled keeps, confirmed clears and the static tile is back
    pg.once("dialog", lambda d: d.dismiss()); pg.click("#jatka button.resume-clear"); pg.wait_for_timeout(200)
    expect("the front page: Tyhjennä cancelled clears nothing", pg.evaluate("(f) => localStorage.getItem('ruukkilabra:' + f) !== null && localStorage.getItem('ruukkilabra:viimeisin') !== null", FIRST))
    keep = pg.evaluate("JSON.stringify(Object.entries(localStorage))")
    pg.once("dialog", lambda d: d.accept()); pg.click("#jatka button.resume-clear"); pg.wait_for_timeout(600)
    cleared = pg.evaluate(BIG)
    expect("the front page: Tyhjennä confirmed: no records, the static tile with Aloita is back and no tile shows progress",
           pg.evaluate("localStorage.length") == 0 and cleared["go"] == TX["start"] and cleared["href"] == STATIC_HREF and not cleared["clear"] and cleared["prog"] == {}, cleared)
    pg.evaluate("(kv) => JSON.parse(kv).forEach(([k, v]) => localStorage.setItem(k, v))", keep)
    pg.evaluate("([a, b, c, of, last]) => { [a, b, c].forEach((k) => localStorage.removeItem('ruukkilabra:' + k)); localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(last)); }", [OPEN, SECOND, ids[-1], of, last])
    pg.evaluate("""([all, a, b, of]) => { all.forEach((k) => localStorage.removeItem('ruukkilabra:' + k)); localStorage.setItem('ruukkilabra:' + a, JSON.stringify({ done: Array.from({ length: of }, (x, i) => 's' + i), answered: [], of }));
      localStorage.setItem('ruukkilabra:' + b, JSON.stringify({ done: ['s0', 's1'], answered: [], of })); }""", [ids, FIRST, THIRD, of])
    # storage blocked: the page is the static one
    blocked = b.new_context(viewport={"width": 1440, "height": 900}); bp = blocked.new_page()
    bp.add_init_script("Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } });")
    errs = []; bp.on("pageerror", lambda e: errs.append(str(e)))
    bp.goto((SITE / "index.html").as_uri()); bp.wait_for_timeout(200)
    st = bp.evaluate("[document.querySelector('#jatka a').textContent, document.querySelectorAll('.tile-prog').length]")
    expect("the front page with storage blocked: the static tile, no progress, no script error", st == [TX["start"], 0] and not errs, (st, errs))
    blocked.close()
    if (SITE / "en" / "index.html").exists():   # another language's front page reads only its own records
        pg.goto((SITE / "en" / "index.html").as_uri()); pg.wait_for_timeout(150)
        en = pg.evaluate(BIG); etx = json.loads(_h.unescape(re.search(r'id="jatka" data-t="([^"]*)"', (SITE / "en" / "index.html").read_text()).group(1)))
        expect("en/index.html: Finnish records show nothing on the English front page (Start, no progress)", en["go"] == etx["start"] and en["prog"] == {} and not en["clear"], en)
    pg.goto((SITE / f"{COURSE}.html").as_uri()); pg.wait_for_timeout(150)
    mod = pg.evaluate("""(() => { const b = document.getElementById('jatka'); const st = (f) => { const a = document.querySelector('ol.ch-cards a[href="' + f + '"]'); const s = a && a.closest('.ch-box').querySelector('.ch-state'); return s ? s.textContent : null; };
      return { hidden: b.hidden, href: (b.querySelector('a') || {}).getAttribute?.('href'), states: %s.map(st), over: document.documentElement.scrollWidth > innerWidth }; })()""" % json.dumps([f"{x}.html" for x in (FIRST, SECOND, THIRD)]))
    expect("the module page: Jatka leads to the chapter opened last", mod["hidden"] is False and mod["href"] == f"{OPEN}.html", mod)
    pg.evaluate("(c) => localStorage.setItem('ruukkilabra:' + c + '-koe', JSON.stringify({ done: ['osa-1'], answered: [], of: 3 }))", COURSE)
    pg.reload(); pg.wait_for_timeout(150)
    again = pg.evaluate("[document.getElementById('jatka').hidden, document.querySelector('#jatka a').getAttribute('href'), document.querySelectorAll('.ch-state').length, document.querySelectorAll('#jatka a').length]")
    expect("after a reload the row and the tile marks are the same, drawn once", again == [False, f"{OPEN}.html", 2, 1], again)
    expect("the module's end tiles (exam, challenge tasks, goals) are never marked as chapters", pg.evaluate("!document.querySelector('.me-tile .ch-state')"))
    expect("the module page: a finished chapter and a started one are marked, an unopened one is not",
           bool(mod["states"][0]) and mod["states"][1] is None and bool(mod["states"][2]) and f"2/{of}" in mod["states"][2] and mod["states"][0] != mod["states"][2] and not mod["over"], mod)
    pg.evaluate("localStorage.removeItem('ruukkilabra:viimeisin')"); pg.reload(); pg.wait_for_timeout(150)
    href = pg.evaluate("(document.querySelector('#jatka a') || {}).getAttribute?.('href')")
    expect("without a last chapter the row offers the first unfinished started chapter", href == f"{THIRD}.html", href)
    pg.set_viewport_size({"width": 390, "height": 844}); pg.wait_for_timeout(100)
    expect("the module page with Jatka at 390 px: no sideways scroll, a 44 px link", pg.evaluate("document.documentElement.scrollWidth <= innerWidth && document.querySelector('#jatka a').getBoundingClientRect().height >= 44"))
    # the row (teacher 2026-11-13): the Jatka button first, Tyhjennä at the other end; Tyhjennä clears this language's stage
    # records and the last chapter after a confirmation, and keeps the reader's answers and self-assessment
    order = pg.evaluate("(() => { const b = document.getElementById('jatka'); const k = [...b.children]; return [k[0].matches('a.resume-go'), k[k.length - 1].matches('button.resume-clear'), k[k.length - 1].getBoundingClientRect().height >= 44]; })()")
    expect("the row: the Jatka button first and a 44 px Tyhjennä button last", order == [True, True, True], order)
    pg.evaluate("(f) => { localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify({ pre: '', file: f + '.html', title: 'x', n: 1, of: 7 })); localStorage.setItem('ruukkilabra:vastaukset:' + f, '{\"a\":1}'); localStorage.setItem('ruukkilabra:itsearvio:' + f, '{\"v\":1,\"items\":{}}'); }", OPEN)
    pg.reload(); pg.wait_for_timeout(150)
    pg.once("dialog", lambda d: d.dismiss()); pg.click("#jatka button.resume-clear"); pg.wait_for_timeout(200)
    kept = pg.evaluate("(f) => [localStorage.getItem('ruukkilabra:' + f) !== null, localStorage.getItem('ruukkilabra:viimeisin') !== null, document.getElementById('jatka').hidden]", THIRD)
    expect("Tyhjennä cancelled: nothing is cleared", kept == [True, True, False], kept)
    pg.once("dialog", lambda d: d.accept()); pg.click("#jatka button.resume-clear"); pg.wait_for_timeout(600)
    gone = pg.evaluate("(fs) => [fs.map((f) => localStorage.getItem('ruukkilabra:' + f)), localStorage.getItem('ruukkilabra:viimeisin'), localStorage.getItem('ruukkilabra:vastaukset:' + fs[0]) !== null, localStorage.getItem('ruukkilabra:itsearvio:' + fs[0]) !== null, document.getElementById('jatka').hidden, document.querySelectorAll('.ch-state').length]", [OPEN, FIRST, THIRD])
    expect("Tyhjennä confirmed: the stage records and the last chapter are gone, answers and self-assessment kept, no row and no marks", gone == [[None, None, None], None, True, True, True, 0], gone)
    # 4. a chapter whose title holds a formula (teacher 2026-11-13: the Jatka row showed it three times, KaTeX's text holds
    # its MathML and annotation too): the record keeps $TeX$, the row shows the formula once, and an old record is mended
    FORM = "fy3-6"
    if (SITE / f"{FORM}.html").exists():
        pg.evaluate("localStorage.clear()")
        pg.goto((SITE / f"{FORM}.html").as_uri()); pg.wait_for_timeout(800)
        rec = pg.evaluate("JSON.parse(localStorage.getItem('ruukkilabra:viimeisin') || 'null')")
        expect("a chapter with a formula in its title records the title with the formula once, as $TeX$", bool(rec) and rec["title"].count("cm") == 1 and "$" in rec["title"] and "\\Delta" in rec["title"], rec)
        pg.goto((SITE / "index.html").as_uri()); pg.wait_for_timeout(200)
        row = pg.evaluate("(document.querySelector('#jatka .tile-start-title') || {}).textContent")
        expect("the front page's large tile shows the formula once, plain, without TeX", bool(row) and row.count("cm") == 1 and "\\" not in row and "$" not in row and "Aineen lämpeneminen" in row, row)
        old = {**rec, "title": "Aineen lämpeneminen ja jäähtyminen: Q=cmΔTQ = cm\\Delta TQ=cmΔT"}
        pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", old); pg.reload(); pg.wait_for_timeout(200)
        row = pg.evaluate("(document.querySelector('#jatka .tile-start-title') || {}).textContent")
        expect("an old record with the formula three times is shown with it once", bool(row) and row.count("cm") == 1 and "\\" not in row and "Aineen lämpeneminen ja jäähtyminen: Q = cmΔT" in row, row)
        expect("the old record is not rewritten", pg.evaluate("JSON.parse(localStorage.getItem('ruukkilabra:viimeisin')).title") == old["title"])
        pg.goto((SITE / "FY3.html").as_uri()); pg.wait_for_timeout(500)
        row = pg.evaluate("(() => { const s = document.querySelector('#jatka strong'); if (!s) return null; const c = s.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach((m) => m.remove()); return [c.textContent, s.querySelectorAll('.katex').length]; })()")
        expect("the module page row sets the formula once in KaTeX", bool(row) and row[1] == 1 and "$" not in row[0] and "\\" not in row[0], row)
    # 82.1 (work queue 82, teacher 2026-12-12 B 380): Jatka leads to the stage where the reader was: file#stage-id for stage 2-7
    # (stage 1 keeps the chapter's opening in view), on the front page and the module page, under the sticky stage bar;
    # a record of a chapter the tiles no longer list is not followed; the teacher's own link is not changed by any record
    pg.evaluate("localStorage.clear()")
    pg.goto((SITE / f"{OPEN}.html").as_uri()); pg.wait_for_timeout(500)
    stages = pg.evaluate("[...document.querySelectorAll('section.stage')].map((s) => s.id)")
    expect("82.1: the chapter has its seven stages", len(stages) == 7, stages)
    base = pg.evaluate("JSON.parse(localStorage.getItem('ruukkilabra:viimeisin'))")
    for vp in ((1280, 800), (390, 800)):
        for k, sid in enumerate(stages):
            rec = {**base, "stage": sid, "n": k + 1, "of": 7, "label": f"S{k + 1}", "t": 1}
            want = f"{OPEN}.html" + (f"#{sid}" if k else "")
            pg.set_viewport_size({"width": vp[0], "height": vp[1]})
            pg.goto((SITE / "index.html").as_uri()); pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", rec); pg.reload(); pg.wait_for_timeout(120)
            h1 = pg.evaluate("document.querySelector('#jatka a.button').getAttribute('href')")
            pg.goto((SITE / f"{COURSE}.html").as_uri()); pg.wait_for_timeout(120)
            h2 = pg.evaluate("(document.querySelector('#jatka a') || {}).getAttribute?.('href')")
            expect(f"82.1: stage {k + 1}/7 at {vp[0]} px: Jatka on the front page and on the module page leads to {want}", h1 == want and h2 == want, (h1, h2))
            if k in (0, 3, 6) and vp[0] == 390:
                pg.goto((SITE / "index.html").as_uri()); pg.click("#jatka a.button"); pg.wait_for_timeout(1500)
                pos = pg.evaluate("(id) => { const t = document.getElementById(id).getBoundingClientRect().top, bar = document.querySelector('nav.toc').getBoundingClientRect().bottom, cur = document.querySelector('nav.toc [aria-current]'); return [Math.round(t), Math.round(bar), cur && cur.getAttribute('href'), Math.round(scrollY)]; }", sid)
                ok = (pos[3] == 0) if k == 0 else (pos[0] >= pos[1] - 1 and pos[0] <= pos[1] + 80 and pos[2] == f"#{sid}")
                expect(f"82.1: stage {k + 1}/7: after Jatka the page shows that stage under the stage bar and marks it", ok, pos)
                pg.go_back(); pg.wait_for_timeout(300)
                expect("82.1: the back button returns to the page Jatka was on", pg.url.endswith("index.html"), pg.url)
    stale = {**base, "file": f"{COURSE.lower()}-99.html", "num": f"{COURSE} · Luku 99", "title": "Poistunut luku", "stage": "selita", "n": 4}
    pg.evaluate("localStorage.clear()"); pg.goto((SITE / "index.html").as_uri())
    pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", stale); pg.reload(); pg.wait_for_timeout(150)
    big = pg.evaluate(BIG)
    expect("82.1: a record of a chapter that is no longer published is not followed: the static tile, Aloita, no dead link", big["go"] == TX["start"] and big["href"] == STATIC_HREF and not big["clear"], big)
    pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", {**stale, "stage": "a b<c"}); pg.reload(); pg.wait_for_timeout(100)
    pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", {**base, "stage": "a b<c", "n": 4}); pg.reload(); pg.wait_for_timeout(100)
    expect("82.1: a stage id that is not a plain id gives no anchor", pg.evaluate("document.querySelector('#jatka a.button').getAttribute('href')") == f"{OPEN}.html")
    pg.evaluate("(r) => localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify(r))", {**base, "stage": stages[3], "n": 4})
    pg.goto((SITE / f"{OPEN}.html").as_uri() + "#" + stages[5]); pg.wait_for_timeout(1200)
    expect("82.1: a link with its own anchor (the teacher's) opens that stage whatever the record says",
           pg.evaluate("(id) => { const t = document.getElementById(id).getBoundingClientRect().top; return t > 0 && t < 200; }", stages[5]))
    # the large tile on a phone (teacher 2026-12-23): two columns from 360 px, the rows it had under that; in fi, en and fi-easy
    TILE = ("(() => { const b = document.getElementById('jatka'), R = (e) => e.getBoundingClientRect(), t = R(b), x = R(b.querySelector('.tile-start-text')), c = [...b.querySelectorAll('a.button, button')].map(R);"
            " return { fits: document.documentElement.scrollWidth <= innerWidth && [x, ...c].every(r => r.left >= t.left && r.right <= t.right + .5 && r.top >= t.top && r.bottom <= t.bottom + .5),"
            " big: c.every(r => r.width >= 44 && r.height >= 44), beside: c.every(r => r.left >= x.right - .5), stacked: c.length < 2 || c[0].bottom <= c[1].top, n: c.length, h: Math.round(t.height) }; })()")
    for pre in ("", "en/", "fi-easy/"):
        if not (SITE / pre / "index.html").is_file(): continue
        for w in (320, 360, 390):
            for started in (False, True):
                pg = b.new_page(viewport={"width": w, "height": 740}); pg.goto((SITE / pre / "index.html").as_uri())
                if started:
                    pg.evaluate("([pre, f]) => { localStorage.setItem('ruukkilabra:' + pre + f, JSON.stringify({ done: ['a'], of: 7 })); localStorage.setItem('ruukkilabra:viimeisin', JSON.stringify({ pre, file: f + '.html', num: 'FY1 · 8', title: 'Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi', n: 4, of: 7 })); }", [pre, "fy1-8"])
                    pg.reload(); pg.wait_for_timeout(150)
                t = pg.evaluate(TILE)
                expect(f"{pre}index.html at {w} px, {'started' if started else 'new'}: the large tile holds its text and its 44 px buttons, {'beside the text, Jatka over Tyhjennä' if w >= 360 else 'in rows'}, no sideways scroll",
                       t["fits"] and t["big"] and t["n"] == (2 if started else 1) and (t["beside"] and t["stacked"]) == (w >= 360), t)
                if started and w == 360:   # the narrowest two-column tile: every word of every chapter name fits the text column, so none is cut inside a syllable
                    wide = pg.evaluate("(() => { const t = document.querySelector('.tile-start-title'), col = t.getBoundingClientRect().width, s = document.createElement('span'); s.style.cssText = 'white-space:nowrap;position:absolute;visibility:hidden'; t.append(s);"
                                       " const ws = new Set(); document.querySelectorAll('a.tile[data-chapters]').forEach(a => JSON.parse(a.dataset.chapters).forEach(c => String(c[2]).replace(/\\$[^$]*\\$/g, 'x').split(/\\s+/).forEach(x => x.split(/(?<=-)/).forEach(y => ws.add(y)))));"
                                       " const out = [...ws].filter(x => { s.textContent = x; return s.getBoundingClientRect().width > col; }); s.remove(); return out; })()")
                    expect(f"{pre}index.html at 360 px: no word of a chapter name is wider than the large tile's text column", not wide, wide)
                pg.close()
    b.close()
print("\n" + ("all passed" if not fails else f"{fails} failed")); sys.exit(1 if fails else 0)
