"""TSC lesson 1: the interactive space timeline (work queue 71.11 and 75.G, B 383). Usage: python scripts/test_tsc_timeline.py

Data (assets/sims/transatlantic/space-timeline/model.js, read in the browser): 24 to 28 events, oldest first, each with a date, a text,
a picture that exists, an alt text, a credit line, a source page on nasa.gov or esa.int, themes from the five; no logos or portraits.
Page (the built lesson 1, preview/ or site/): at 360 and 1280 px no overflow; every row is a button with aria-expanded and aria-controls;
the keyboard opens a row (Enter), moves (arrows, Home, End) and closes it (Escape); a theme filter shows only its events and All events
shows all; Play runs the clock (the year and the current event advance, the current event opens, later events are dimmed) and Pause stops
it; the scroll moves the year; with prefers-reduced-motion there is no clock (Play and speed are hidden, no slide-in class) and
Previous/Next step one event; the page makes no request outside itself and stores nothing."""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
from courses import ROOT

OUT = ROOT / "preview" if (ROOT / "preview" / "transatlantic-lesson-1.html").exists() else ROOT / "site"
PAGE = OUT / "transatlantic-lesson-1.html"
FOLDER = ROOT / "assets/sims/transatlantic/space-timeline"
fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {str(detail)[:300]}"))
    if not ok: fails += 1

if not PAGE.exists(): sys.exit(f"no built page {PAGE}: run python scripts/build.py transatlantic-lesson-1 first")
THEMES = {"people", "moon", "deep", "orbit", "company"}
with sync_playwright() as pw:
    b = launch(pw)
    def page(width=1280, reduced=False):
        ctx = b.new_context(viewport={"width": width, "height": 800}, reduced_motion="reduce" if reduced else "no-preference")
        pg = ctx.new_page(); pg.errors = []; pg.requests = []
        pg.on("pageerror", lambda e: pg.errors.append(str(e))); pg.on("request", lambda r: pg.requests.append(r.url))
        pg.goto(PAGE.as_uri()); pg.wait_for_function("window.simState !== undefined", timeout=15000)
        return pg
    pg = page()
    ev = pg.evaluate("window.TimelineData.EVENTS")
    expect("24 to 28 events", 24 <= len(ev) <= 28, len(ev))
    expect("oldest first, by date", all(a["t"] <= c["t"] for a, c in zip(ev, ev[1:])))
    expect("ids are unique", len({e["id"] for e in ev}) == len(ev))
    expect("every event has a date, a text of at most 60 words and a short line", all(e["d"] and e["s"] and 0 < len(e["x"].split()) <= 60 for e in ev), [e["id"] for e in ev if not (e["d"] and e["s"] and 0 < len(e["x"].split()) <= 60)])
    expect("every picture exists", all((FOLDER / "img" / e["img"]).is_file() for e in ev), [e["img"] for e in ev if not (FOLDER / "img" / e["img"]).is_file()])
    expect("every picture has an alt text of at least 20 characters", all(len(e["alt"]) >= 20 for e in ev))
    expect("every credit line says who made the picture (photo credit, or drawing made for this course)", all(e["c"].startswith(("Drawing made for this course", "Photo: NASA")) for e in ev))
    expect("every photo credit names the licence statement", all("NASA is acknowledged as the source" in e["c"] for e in ev if e["c"].startswith("Photo")))
    expect("every source is a page of nasa.gov, science.nasa.gov or esa.int with a title", all(re.match(r"https://(www\.nasa\.gov|science\.nasa\.gov|www\.esa\.int)/", e["src"]["url"]) and e["src"]["title"] for e in ev), [e["id"] for e in ev])
    expect("themes are among the five", all(e["th"] and set(e["th"]) <= THEMES for e in ev))
    expect("no logos or portraits in the picture files", not [f.name for f in (FOLDER / "img").iterdir() if re.search(r"logo|portrait|face", f.name, re.I)])
    expect("the first event is 1957 and the last 2026", ev[0]["y"] == 1957 and ev[-1]["y"] == 2026)

    st = pg.evaluate("window.simState")
    expect("the list has every event and no console error", st["total"] == len(ev) and st["shown"] == len(ev) and not pg.errors, pg.errors)
    expect("the bar shows the year and the count, no era name", pg.locator("#sim-root .tl-year").inner_text() == "1957" and pg.locator("#sim-root .tl-mid").inner_text().strip() == f"{len(ev)} events", pg.locator("#sim-root .tl-bar").inner_text())
    rows = pg.locator("#sim-root .stl-btn")
    expect("every row is a button with aria-expanded and aria-controls", rows.count() == len(ev) and all(rows.nth(i).get_attribute("aria-expanded") == "false" and rows.nth(i).get_attribute("aria-controls") for i in range(len(ev))))
    rows.nth(2).focus(); pg.keyboard.press("Enter")
    expect("Enter opens a row", rows.nth(2).get_attribute("aria-expanded") == "true" and pg.evaluate("simState.count") == 1)
    pg.keyboard.press("Escape")
    expect("Escape closes it", rows.nth(2).get_attribute("aria-expanded") == "false")
    pg.keyboard.press("ArrowDown"); expect("ArrowDown moves to the next row", pg.evaluate("document.activeElement.id") == "stl-b3")
    pg.keyboard.press("End"); expect("End moves to the last row", pg.evaluate("document.activeElement.id") == f"stl-b{len(ev) - 1}")
    pg.keyboard.press("Home"); expect("Home moves to the first row", pg.evaluate("document.activeElement.id") == "stl-b0")
    pg.keyboard.press("ArrowUp"); expect("the first row wraps to the last", pg.evaluate("document.activeElement.id") == f"stl-b{len(ev) - 1}")
    # two open at once
    rows.nth(0).click(); rows.nth(1).click()
    expect("any number of rows can be open", pg.evaluate("simState.count") == 2)
    rows.nth(0).click(); rows.nth(1).click()
    # filters
    moon = [e for e in ev if "moon" in e["th"]]
    pg.locator("#sim-root").get_by_role("button", name="The Moon", exact=True).click()
    expect("a theme shows only its events", pg.evaluate("simState.shown") == len(moon) and pg.locator("#sim-root .stl-item:visible").count() == len(moon), pg.evaluate("simState.shown"))
    expect("the pressed theme says so", pg.locator("#sim-root").get_by_role("button", name="The Moon", exact=True).get_attribute("aria-pressed") == "true")
    pg.locator("#sim-root").get_by_role("button", name="All events", exact=True).click()
    expect("All events shows every event again", pg.evaluate("simState.shown") == len(ev))
    # the clock
    pg.locator("#sim-root").get_by_role("button", name="Fast", exact=True).click()
    pg.locator("#sim-root").get_by_role("button", name="Play", exact=True).click(); pg.wait_for_timeout(2800)
    st = pg.evaluate("simState")
    expect("Play: the clock runs, the year advances and the current event is open", st["playing"] == 1 and st["current"] >= 2 and st["open"] != "", st)
    expect("Play: later events are dimmed", pg.locator("#sim-root .stl-item.is-ahead").count() > 0 and pg.locator("#sim-root .stl.tl-clock").count() == 1)
    pg.locator("#sim-root").get_by_role("button", name="Pause", exact=True).click(); y = pg.evaluate("simState.current"); pg.wait_for_timeout(1200)
    expect("Pause stops the clock", pg.evaluate("simState.playing") == 0 and pg.evaluate("simState.current") == y and pg.locator("#sim-root .stl-item.is-ahead").count() == 0)
    pg.locator("#sim-root").get_by_role("button", name="Restart", exact=True).click(); pg.wait_for_timeout(1000)
    expect("Restart goes back to 1957", pg.evaluate("simState.year") == 1957)
    pg.locator("#sim-root").get_by_role("button", name="Next", exact=True).click(); pg.locator("#sim-root").get_by_role("button", name="Next", exact=True).click()
    expect("Next steps one event at a time", pg.evaluate("simState.current") == 2)
    expect("Play at the speed Fast takes 0.8 s an event; Normal is 1.6 s", pg.evaluate("simState.speed") == 0.8)
    # scroll moves the year
    pg.locator("#sim-root").get_by_role("button", name="Restart", exact=True).click(); pg.wait_for_timeout(1400)
    pg.evaluate("window.scrollTo(0, document.querySelector('#stl-b15').getBoundingClientRect().top + scrollY - 280)"); pg.wait_for_timeout(700)
    expect("scrolling moves the year to the event in view", pg.evaluate("simState.current") >= 13, pg.evaluate("simState.current"))
    expect("nothing is stored, nothing is requested outside the page", not [r for r in pg.requests if not r.startswith("file:")] and pg.evaluate("localStorage.length + sessionStorage.length") == 0, [r for r in pg.requests if not r.startswith("file:")][:3])
    pg.context.close()

    for w in (360, 1280):
        pg = page(w)
        expect(f"no horizontal overflow at {w} px, with a row open", (pg.click("#stl-b3") or True) and pg.evaluate("document.documentElement.scrollWidth - innerWidth") <= 0)
        small = pg.evaluate("[...document.querySelectorAll('#sim-root button')].filter(b => b.offsetParent && b.getBoundingClientRect().height < 40).map(b => b.textContent)")
        expect(f"every button is at least 40 px high at {w} px", not small, small)
        bar = pg.evaluate("(() => { const r = document.querySelector('.tl-bar').getBoundingClientRect(); return r.height; })()")
        expect(f"the sticky bar takes at most a third of a phone screen at {w} px", bar <= 800 / 3 + 1, bar)
        pg.context.close()

    pg = page(360, reduced=True)
    expect("reduced motion: no Play, no speed, no slide-in class, no clock", pg.locator("#sim-root .tl-primary").is_hidden() and pg.locator("#sim-root .tl-speed").is_hidden() and pg.locator("#sim-root .tl-anim").count() == 0 and pg.evaluate("simState.playing") == 0)
    pg.locator("#sim-root").get_by_role("button", name="Next", exact=True).click(); pg.locator("#sim-root").get_by_role("button", name="Next", exact=True).click()
    expect("reduced motion: Next steps one event", pg.evaluate("simState.current") == 2)
    pg.context.close(); b.close()
print("FAIL" if fails else "PASS", fails, "failed")
sys.exit(1 if fails else 0)
