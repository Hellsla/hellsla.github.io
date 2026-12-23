"""The language menu keeps the reader's place and numeric answers (templates/lesson.js, work queue 88.3, B 416). In a browser, on fy4-2:
  1. after reading at a task, scrolling to the top and choosing another language lands on that task, under the stage bar (fi -> en ->
     fi-easy, 390 and 1280 px);
  2. the same for each stage of the stage bar; at the top of a freshly opened page no anchor is added;
  3. a link that already has an anchor (the module page's #unavailable-<id> note) is left as it is;
  4. a number typed in one language is shown in the others (read only: nothing is written under the other language's key).
Usage: python scripts/test_kielenvaihto.py   (needs site/ or preview/ built: build.py)"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from playwright.sync_api import sync_playwright
from _browser import launch
ROOT = HERE.parent
base = next((ROOT / d for d in ("site", "preview") if (ROOT / d / "fy4-2.html").is_file()), None)
if not base: sys.exit("build fy4-2 first (python scripts/build.py)")
TASK = "fy4-2-L1-07"
passed = failed = 0


def check(name, cond, detail=""):
    global passed, failed
    passed += bool(cond); failed += not cond
    print(("ok   " if cond else "FAIL ") + name + (f"  {detail}" if detail and not cond else ""))


def still(pg, ms=1300): pg.wait_for_timeout(ms)


# put the element just under the stage bar, as a reader who reads it would have it
READ = """(id) => { const t = document.getElementById(id); for (let d = t.closest('details'); d; d = d.parentElement.closest('details')) d.open = true;
  const bar = document.querySelector('nav.toc'); window.scrollTo(0, t.getBoundingClientRect().top + scrollY - bar.offsetHeight - 8); }"""
# where the target is: its top inside the window and not under the bar
AT = """(id) => { const t = document.getElementById(id); if (!t) return null; const bar = document.querySelector('nav.toc').getBoundingClientRect();
  const r = t.getBoundingClientRect(); return { y: Math.round(scrollY), top: Math.round(r.top), bar: Math.round(bar.bottom), vh: innerHeight }; }"""


def landed(pg, ident):
    a = pg.evaluate(AT, ident)
    return bool(a) and a["y"] > 0 and a["bar"] - 4 <= a["top"] < a["vh"] * 0.6, a


def switch(pg, lang):
    pg.evaluate("() => window.scrollTo(0, 0)"); pg.wait_for_timeout(250)
    pg.click(".lang-menu > summary")
    with pg.expect_navigation():
        pg.click(f'.lang-menu a.lang[hreflang="{lang[0]}"][href*="{lang[1]}"]')
    pg.wait_for_load_state("load"); still(pg)


EN, EASY, FI = ("en", "en/"), ("fi", "fi-easy/"), ("fi", "fy4-2")
with sync_playwright() as p:
    b = launch(p)
    for w, h in ((390, 800), (1280, 900)):
        ctx = b.new_context(viewport={"width": w, "height": h})
        pg = ctx.new_page(); pg.goto((base / "fy4-2.html").as_uri()); still(pg)
        hrefs = pg.eval_on_selector_all("a.lang", "as => as.map(a => a.getAttribute('href'))")
        pg.click(".lang-menu > summary"); pg.eval_on_selector("a.lang", "a => a.dispatchEvent(new MouseEvent('contextmenu', {bubbles: true}))")
        check(f"{w}: at the top of a fresh page no anchor is added", pg.eval_on_selector_all("a.lang", "as => as.map(a => a.getAttribute('href'))") == hrefs)
        pg.keyboard.press("Escape"); pg.reload(); still(pg)
        pg.evaluate(READ, TASK); still(pg)
        for lang in (EN, EASY, FI):
            switch(pg, lang)
            ok, a = landed(pg, TASK)
            check(f"{w}: the task is kept into {lang[1]}", ok and pg.url.endswith("#" + TASK), f"{pg.url} {a}")
        stages = pg.eval_on_selector_all('nav.toc a[href^="#"]', "as => as.map(a => a.getAttribute('href').slice(1)).filter(i => document.getElementById(i))")
        for i, sid in enumerate(stages[1:], 1):
            pg.goto((base / "fy4-2.html").as_uri()); still(pg, 500)
            # the stage's own start, so that no task of it is at the reading line yet
            pg.evaluate(READ, sid); still(pg)
            switch(pg, EN)
            got = pg.url.split("#")[-1]
            inside = pg.evaluate("([s, g]) => { const a = document.getElementById(s), b = document.getElementById(g); return !!a && !!b && (a === b || a.contains(b)); }", [sid, got])
            ok, a = landed(pg, got)
            check(f"{w}: stage {sid} is kept", inside and ok, f"{pg.url} {a}")
        pg.goto((base / "fy10-heiluri.html").as_uri()); still(pg, 500)   # a page the other languages lack
        hrefs = pg.eval_on_selector_all("a.lang", "as => as.map(a => a.getAttribute('href'))")
        pg.evaluate("() => window.scrollTo(0, 2000)"); still(pg)
        pg.eval_on_selector("a.lang", "a => a.dispatchEvent(new MouseEvent('contextmenu', {bubbles: true}))")
        check(f"{w}: a link with its own anchor is left as it is", "#unavailable-" in hrefs[0] and pg.eval_on_selector_all("a.lang", "as => as.map(a => a.getAttribute('href'))") == hrefs, hrefs)
        ctx.close()
    ctx = b.new_context(); pg = ctx.new_page(); pg.goto((base / "fy4-2.html").as_uri()); still(pg)
    box = pg.locator("form.check input").first
    box.evaluate("e => { e.value = '12,5'; e.dispatchEvent(new Event('input', {bubbles: true})); }")
    for path in ("en/fy4-2.html", "fi-easy/fy4-2.html"):
        pg.goto((base / path).as_uri()); still(pg)
        check(f"the number is shown in {path}", pg.locator("form.check input").first.input_value() == "12,5")
    keys = pg.evaluate("() => Object.keys(localStorage).filter(k => k.startsWith('ruukkilabra:vastaukset:'))")
    check("nothing is written under another language's key", keys == ["ruukkilabra:vastaukset:fy4-2"], keys)
    b.close()
print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
