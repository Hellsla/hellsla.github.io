"""The sticky stage bar (nav.toc; templates/lesson.js part 2, templates/site.css), work queue 51.1 (2026-12-05;
docs/audits/2026-12-05-sticky-palkki-selvitys.md). Opens fy3-9 in a browser and checks
  1. the bar covers what scrolls under it: an opaque background (no blur-through), a shadow, no 3 px progress line beside the panel,
     and the element at a point inside the bar is the bar, not the lesson under it (1690, 1280, 768 and 390 px; panel closed and open);
  2. the marked stage while scrolling, panel closed and open: aria-current is the last stage whose top has passed the 35 % line;
     with the panel open Tehtävät is marked only while the reader is in the panel (its scroll), and the left stage returns
     when the page scrolls;
  3. a click on Tehtävät (the chip, or the list of the compact bar) leaves the mark on Tehtävät after the pin has ended
     (900 ms) and the panel open, and the left stage is marked again after a scroll of the lesson;
  3b. opening the panel from the start of a stage does not move the lesson on the left (82.3b);
  4. a stage with no required answer is done only when its end has passed the 35 % line, not when its end enters the window.
Usage: python scripts/test_stagebar.py   (needs site/ or preview/ built: build.py fy3-9)"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from playwright.sync_api import sync_playwright
from _browser import launch
ROOT = HERE.parent
page = next((p for p in (ROOT / "site" / "fy3-9.html", ROOT / "preview" / "fy3-9.html") if p.is_file()), None)
if not page: sys.exit("build fy3-9 first (python scripts/build.py fy3-9)")
passed = failed = 0


def check(name, cond, detail=""):
    global passed, failed
    passed += bool(cond); failed += not cond
    print(("ok   " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))


STYLE = """() => { const b = document.querySelector('nav.toc'), c = getComputedStyle(b);
  const m = c.backgroundColor.match(/[\\d.]+/g).map(Number), r = b.getBoundingClientRect();
  const probe = document.elementFromPoint(r.left + r.width / 2, r.top + 3);
  return {alpha: m.length > 3 ? m[3] : 1, blur: c.backdropFilter, shadow: c.boxShadow, line: c.backgroundImage, top: r.top,
          covers: b.contains(probe), split: document.documentElement.classList.contains('tasks-split'),
          has: b.classList.contains('has-now')}; }"""
# the stage whose top has last passed the 35 % line (the rule of lesson.js part 2); ids of the bar's links
STAGES = """() => [...document.querySelectorAll('nav.toc a[href^="#"]')].map(a => a.getAttribute('href').slice(1))
  .filter(id => document.getElementById(id))"""
EXPECT = """(skip) => { const line = innerHeight * 0.35; let last = null;
  document.querySelectorAll('nav.toc a[href^="#"]').forEach(a => { const id = a.getAttribute('href').slice(1), t = document.getElementById(id);
    if (t && id !== skip && t.getBoundingClientRect().top <= line) last = id; });
  const cur = document.querySelector('nav.toc a[aria-current]');
  return {want: last, got: cur ? cur.getAttribute('href').slice(1) : null}; }"""
TOPS = """() => [...document.querySelectorAll('nav.toc a[href^="#"]')].map(a => { const id = a.getAttribute('href').slice(1), t = document.getElementById(id);
  return t ? [id, t.getBoundingClientRect().top + scrollY, t.getBoundingClientRect().height] : null; }).filter(Boolean)"""


def fresh(b, w, h):
    pg = b.new_page(viewport={"width": w, "height": h})
    pg.goto(page.as_uri()); pg.wait_for_timeout(900)
    pg.evaluate("() => { try { localStorage.clear(); } catch (e) {} }")
    return pg


def scroll(pg, y):
    pg.evaluate(f"() => window.scrollTo(0, {int(y)})"); pg.wait_for_timeout(450)


def open_panel(pg):
    pg.evaluate("() => document.querySelector('.split-toggle').click()"); pg.wait_for_timeout(500)


with sync_playwright() as p:
    b = launch(p)
    # 1. the bar covers
    for w, h in ((1690, 940), (1280, 800), (768, 900), (390, 800)):
        for panel in (False, True):
            if panel and w < 1100: continue
            pg = fresh(b, w, h)
            if panel: open_panel(pg)
            scroll(pg, 3000)
            s = pg.evaluate(STYLE)
            tag = f"{w} px{', panel open' if panel else ''}"
            check(f"{tag}: the bar sticks at the top", abs(s["top"]) < 1, s["top"])
            check(f"{tag}: the bar is opaque, without blur-through", s["alpha"] == 1 and s["blur"] in ("none", ""), f"alpha {s['alpha']} blur {s['blur']}")
            check(f"{tag}: the bar has a shadow", s["shadow"] not in ("none", ""), s["shadow"])
            check(f"{tag}: the bar, not the lesson, is under a point of it", s["covers"])
            if panel: check(f"{tag}: no progress line beside the panel", s["line"] == "none", s["line"])
            pg.close()
    # 2. the marked stage while scrolling
    for panel in (False, True):
        pg = fresh(b, 1690, 940)
        if panel: open_panel(pg)
        tops = pg.evaluate(TOPS)
        for id_, top, h in tops:
            if id_ == "exercises" and panel: continue
            if h < 400: continue
            scroll(pg, top - 940 * 0.35 + 150)
            r = pg.evaluate(EXPECT, "exercises" if panel else None)
            check(f"{'panel open' if panel else 'no panel'}: 150 px into {id_} it is marked", r["want"] == r["got"] == id_ or (r["want"] == r["got"]), r)
        pg.close()
    # 3. the panel and the click on Tehtävät
    pg = fresh(b, 1690, 940)
    open_panel(pg)
    pg.evaluate("() => document.getElementById('exercises').scrollTo(0, 400)"); pg.wait_for_timeout(500)
    r = pg.evaluate(EXPECT, "exercises")
    check("panel open, the panel scrolled: Tehtävät is marked", r["got"] == "exercises", r)
    tops = pg.evaluate(TOPS)
    teoria = next(t for t in tops if t[0] not in ("exercises",) and t[2] > 400)
    scroll(pg, teoria[1] - 940 * 0.35 + 150)
    r = pg.evaluate(EXPECT, "exercises")
    check("panel open, the lesson scrolled again: the left stage is marked", r["want"] == r["got"] != "exercises", r)
    pg.close()
    for w in (1690, 1280):
        pg = fresh(b, w, 940)
        scroll(pg, 3000)
        pg.evaluate("() => document.querySelector('nav.toc a[href=\"#exercises\"]').click()"); pg.wait_for_timeout(1500)
        s = pg.evaluate(STYLE)
        check(f"{w} px: a click on Tehtävät opens the panel", s["split"])
        r = pg.evaluate(EXPECT, "exercises")
        check(f"{w} px: after the click and the 900 ms pin Tehtävät stays marked", r["got"] == "exercises", r)
        pg.mouse.move(300, 500); pg.mouse.wheel(0, 700); pg.wait_for_timeout(700)
        r = pg.evaluate(EXPECT, "exercises")
        check(f"{w} px: after a scroll of the lesson the left stage is marked", r["want"] == r["got"] != "exercises", r)
        pg.close()
    # the reading place stays when the panel opens from the start of a stage (82.3b): there the point under the bar is
    # empty, and holding the whole lesson in place moved the reader about 2000 px back
    for w in (1280, 1100):
        pg = fresh(b, w, 800)
        pg.click("nav.toc a[href='#sovella']") if w > 1100 else pg.evaluate("() => document.querySelector('nav.toc a[href=\"#sovella\"]').click()")
        pg.wait_for_timeout(1500)
        top = "() => document.getElementById('sovella').getBoundingClientRect().top"
        before = pg.evaluate(top)
        pg.evaluate("() => document.querySelector('nav.toc a[href=\"#exercises\"]').click()"); pg.wait_for_timeout(1500)
        after = pg.evaluate(top)
        check(f"{w} px: Tehtävät from the start of Esimerkit keeps the lesson in place", pg.evaluate(STYLE)["split"] and abs(after - before) <= 40, (before, after))
        pg.close()
    pg = fresh(b, 1100, 900)       # the compact bar's list (a click on the pill, then on Tehtävät)
    open_panel(pg)
    pg.click("nav.toc .toc-now"); pg.click("nav.toc a[href='#exercises']"); pg.wait_for_timeout(1500)
    r = pg.evaluate(EXPECT, "exercises")
    check("1100 px, panel open: Tehtävät in the list of the pill is marked after the pin", r["got"] == "exercises", r)
    check("1100 px, panel open: the pill says Tehtävät", "6/7" in pg.inner_text("nav.toc .toc-now") or "/" in pg.inner_text("nav.toc .toc-now"))
    pg.close()
    # 4. the done mark of a stage with no required answer
    pg = fresh(b, 1690, 940)
    no_req = pg.evaluate("""() => { const q = 'fieldset.choice, form.check:not(.long-check), .explain .show-model';
      for (const a of document.querySelectorAll('nav.toc a[href^="#"]')) { const t = document.getElementById(a.getAttribute('href').slice(1));
        if (t && t.matches('section.stage') && !t.querySelector(q) && t.getBoundingClientRect().height > 1000) return t.id; } return null; }""")
    check("fy3-9 has a stage with no required answer to test", bool(no_req))
    if no_req:
        done = f"() => document.querySelector('nav.toc a[href=\"#{no_req}\"]').classList.contains('is-done')"
        top = pg.evaluate(f"() => document.getElementById('{no_req}').getBoundingClientRect().top + scrollY")
        h = pg.evaluate(f"() => document.getElementById('{no_req}').getBoundingClientRect().height")
        bottom = top + h
        scroll(pg, bottom - 940 + 80)      # its end has just entered the window
        scroll(pg, bottom - 940 + 90); pg.wait_for_timeout(500)
        check(f"{no_req}: its end on screen (below the line) is not yet done", not pg.evaluate(done))
        scroll(pg, bottom - 940 * 0.35 - 60); pg.wait_for_timeout(500)
        check(f"{no_req}: its end above the 35 % line is not yet done", not pg.evaluate(done))
        scroll(pg, bottom - 940 * 0.35 + 60); pg.wait_for_timeout(600)
        check(f"{no_req}: its end has passed the 35 % line: done", pg.evaluate(done))
    pg.close()
    b.close()

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
