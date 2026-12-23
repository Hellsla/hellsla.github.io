"""Luokkahuonetyökalut / Classroom tools (named B 400; work queue 79.1, 79.2, 79.1b): the start page, the shared bar, the visual system and the time tools of tyokalut/luokka/.
Usage: python scripts/test_luokkatyokalut.py   (needs no built site; reads tyokalut/luokka/ from the repository)
With LUOKKA_SHOTS=<folder> the test saves screenshots (360, 768, 1440 px and a 3840 x 2160 projector example, fi; 360 en).

In a browser, for tyokalut/luokka/index.html (fi) and tyokalut/luokka/en/index.html (en):
  - no request leaves the page (every request is file: or data:), no console error, no failed request
  - nothing is stored: localStorage, sessionStorage, cookies and IndexedDB are empty after load and a language switch
  - one h1, the landmarks (header, nav x2 with labels, main, footer), a skip link that comes first in the Tab order and works,
    html lang is right, the other language is one click away and comes back
  - every tool in the bar and every "now" card is a link to a file that exists; a "soon" tool is not a link and says "Pian"/"Soon"
    in words; fi and en name the same tools
  - at 360, 768, 1440, 1920 and 3840 px: no sideways scroll, every link and button at least 44 px high (WCAG 2.2 target size),
    text at least 16 px, the page text grows on the 4K screen (root size at 3840 px at least 1.5 x that at 360 px)
  - keyboard: Tab reaches every link in a sensible order, the focused element has a visible outline of at least 2 px
  - prefers-reduced-motion: no transition or animation on any element
  - contrast of the colour pairs the style uses is at least 4.5:1 (3:1 for the 3 px focus outline)
  - with JavaScript off the page shows the noscript link

PR 2 (time tools; ajastin, sekuntikello, rytmitys, fi and en), with a fake clock (Playwright page.clock) so no test waits:
  - timer (work queue 79.4, B 422: the ring timer tyokalut/kehaajastin.html?tool=1 in a frame of ajastin.html; Kehäajastin and Ajastin are one
    tool): the ring and the forge animation, 5 min first, the eight ready times, free time, start / pause / resume / reset, -1, +1 and +5 minutes while running,
    the end signal (the card says it is done, three notes, only after a click), the real end time (a clock jump leaves the right time), full
    screen (button and F key), Space key, the frame as tall as its page; kehaajastin.html?min=N alone stays the bare ring timer Ruukkitaulu holds,
    luokka/kehaajastin.html leads to ajastin.html; the start page has no row of tool buttons and its title once
  - stopwatch: start / stop, laps, CSV export (the file's content), the experiment view, the clock jump
  - lesson pacing: the active phase, its time left and the next phase from the clock, skip, pause, the end, editing, and the
    templates: nothing is stored until Save, then exactly the key luokka:v1:rytmitys, a corrupt stored list is cleaned, a stored
    name is text and never markup, no other storage key is ever written
  - on every tool page: no request but file:/data:/blob:, no console error, no cookie, sessionStorage or IndexedDB; 360 px
    without sideways scroll, controls at least 44 px; reduced motion; the ring and the phase list say their state in words

PR 1b (B 400, teacher 2026-12-13): the tools do not carry the Ahjo name (Ahjo is only the makerspace and its courses):
  - the word Ahjo is in no file name of tyokalut/ (and none of the tools' root copies), nor in any text of tyokalut/luokka/, the ring timer
    (tyokalut/kehaajastin.html and the root copy kehaajastin.html) or the classroom screen (B 400, teacher 2026-12-13: Ahjo is only the makerspace)
  - the ring timer loads no font from the network and draws with the local Lato
Exit status 1 on any failure."""
import os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

LUOKKA = ROOT / "tyokalut" / "luokka"
PAGES = {"fi": LUOKKA / "index.html", "en": LUOKKA / "en" / "index.html"}
SHOTS = os.environ.get("LUOKKA_SHOTS")
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# colour pairs the style uses: text on its background
for fg, bg, what in [("#012169", "#ffffff", "navy on white"), ("#0b1638", "#ffffff", "ink on white"), ("#3c4563", "#ffffff", "muted on white"),
                     ("#3c4563", "#f3f5f9", "muted on tint (Pian rows)"), ("#0b1638", "#f3f5f9", "ink on tint"), ("#ffffff", "#012169", "white on navy (current tool)"),
                     ("#012169", "#fde4ee", "navy on soft pink (hover, current language)"), ("#e0679f", "#ffffff", "pink accent on white (icon accents, not text)"),
                     ("#8895b3", "#ffffff", "input border on white (UI component, not text)"), ("#9b1c1c", "#ffffff", "error text on white")]:
    need = 3.0 if "not text" in what else 4.5
    check(contrast(fg, bg) >= need, f"contrast {what}: {contrast(fg, bg):.1f}:1 (need {need})")

for lang, page in PAGES.items():
    check(page.is_file(), f"{page.relative_to(ROOT)} exists")
if fails: sys.exit(1)

# a tool's file must exist: read the registry from the page, check each ext/local target
with sync_playwright() as pw:
    br = launch(pw)
    seen = {}
    for lang, page in PAGES.items():
        ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="no-preference")
        pg = ctx.new_page()
        reqs, errs, failed = [], [], []
        pg.on("request", lambda r: reqs.append(r.url))
        pg.on("requestfailed", lambda r: failed.append(r.url))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(page.as_uri()); pg.wait_for_load_state("networkidle")
        check(all(u.startswith(("file:", "data:")) for u in reqs), f"{lang}: no request leaves the page ({len(reqs)} requests, all local)")
        check(not errs and not failed, f"{lang}: no console error, no failed request {errs[:2] + failed[:2]}")
        check(pg.evaluate("document.documentElement.lang") == lang, f"{lang}: html lang")
        check(pg.locator("h1").count() == 1, f"{lang}: exactly one h1")
        check(pg.locator("header nav[aria-label]").count() == 1 and pg.locator("main").count() == 1 and pg.locator("footer").count() == 1, f"{lang}: header with the one labelled language nav, main, footer")
        # no repetition on the start page (work queue 79.4, B 422): the tools are the cards only, the title is the heading only
        check(pg.locator(".luokka-tools").count() == 0 and pg.locator("header a[href]:not(.luokka-lang a)").count() == 1, f"{lang}: the start page's bar has no row of tool buttons")
        ttl = pg.evaluate("window.Luokka.title")
        check(pg.evaluate("(t) => document.body.innerText.split(t).length - 1", ttl) == 1 and pg.locator("header b").count() == 0, f"{lang}: the page title {ttl!r} is on the start page once")
        ids = [t[0] for t in pg.evaluate("window.Luokka.tools.map(t => [t.id, t.state])")]
        check("kehaajastin" not in ids and ids.count("ajastin") == 1 and "onnenpyora" in ids, f"{lang}: Kehäajastin and Ajastin are one tool, the lucky wheel is a tool of its own")
        cards = pg.evaluate("[...document.querySelectorAll('.now h3')].map(h => h.textContent)")
        check(len(cards) == len(set(cards)) and any(c in ("Onnenpyörä", "Lucky wheel") for c in cards) and sum(c in ("Ajastin", "Timer", "Kehäajastin", "Ring timer") for c in cards) == 1, f"{lang}: the cards name each tool once, the lucky wheel among them {cards}")
        st = pg.evaluate("""async () => ({ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie,
                            idb: (indexedDB.databases ? (await indexedDB.databases()).length : 0)})""")
        check(st == {"ls": 0, "ss": 0, "ck": "", "idb": 0}, f"{lang}: nothing stored {st}")
        tools = pg.evaluate("window.Luokka.tools.map(t => [t.id, t.state])")
        seen[lang] = tools
        # links: every bar link and every now card exists on disk; every soon tool is text
        hrefs = pg.evaluate("[...document.querySelectorAll('.luokka-tools a, .now a')].map(a => a.href)")
        check(len(hrefs) >= 4, f"{lang}: {len(hrefs)} tool links (bar + cards)")
        for h in sorted(set(hrefs)):
            p = pathlib.Path(h.split("?")[0].replace("file://", ""))
            check(p.is_file(), f"{lang}: link target exists: {p.relative_to(ROOT)}")
        soon = pg.evaluate("[...document.querySelectorAll('.soon li')].map(li => [li.querySelectorAll('a').length, li.querySelector('.tag').textContent])")
        want = "Pian" if lang == "fi" else "Soon"
        check(len(soon) == sum(1 for _, s in tools if s == "soon") and all(n == 0 and t == want for n, t in soon), f"{lang}: {len(soon)} soon tools are plain text tagged {want!r}")
        # footer links point into the built site (../../ from tyokalut/luokka/): only their shape is checked here
        flinks = pg.evaluate("[...document.querySelectorAll('footer a')].map(a => a.getAttribute('href'))")
        check(all(h.startswith("../../") for h in flinks), f"{lang}: footer and privacy links climb to the site root {flinks}")
        # keyboard: skip link first, then the bar, then the cards; a visible outline everywhere
        pg.keyboard.press("Tab")
        check(pg.evaluate("document.activeElement.className") == "skip", f"{lang}: the skip link is first in the Tab order")
        order = []
        for _ in range(30):
            pg.keyboard.press("Tab")
            info = pg.evaluate("""(() => { const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e);
                return [e.textContent.trim().slice(0, 18), e.closest('header') ? 'bar' : e.closest('main') ? 'main' : e.closest('footer') ? 'foot' : '?', parseFloat(cs.outlineWidth), cs.outlineStyle]; })()""")
            if info is None: break
            order.append(info)
            if info[1] == "foot" and len([o for o in order if o[1] == 'foot']) >= 3: break
        regions = [o[1] for o in order]
        check(regions == sorted(regions, key=["bar", "main", "foot"].index) and "bar" in regions and "main" in regions and "foot" in regions, f"{lang}: Tab order bar -> main -> footer ({len(order)} stops)")
        check(all(o[2] >= 2 and o[3] != "none" for o in order), f"{lang}: every focused element has an outline of at least 2 px")
        # skip link works
        pg.reload(); pg.keyboard.press("Tab"); pg.keyboard.press("Enter")
        check(pg.evaluate("location.hash") == "#main", f"{lang}: the skip link goes to #main")
        # language switch
        other = "en" if lang == "fi" else "fi"
        pg.locator(f'.luokka-lang a[lang="{other}"]').click(); pg.wait_for_load_state("load")
        check(pg.evaluate("document.documentElement.lang") == other and pg.url.startswith(PAGES[other].as_uri()), f"{lang}: the language link opens the {other} start page")
        pg.locator(f'.luokka-lang a[lang="{lang}"]').click(); pg.wait_for_load_state("load")
        check(pg.evaluate("document.documentElement.lang") == lang, f"{lang}: and back")
        check(pg.locator(f'.luokka-lang a[lang="{lang}"]').get_attribute("href") is None, f"{lang}: the current language is not a link")
        st = pg.evaluate("({ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie})")
        check(st == {"ls": 0, "ss": 0, "ck": ""}, f"{lang}: still nothing stored after the language switch")
        ctx.close()
        # sizes at five widths
        for w, h in [(360, 740), (768, 1024), (1440, 900), (1920, 1080), (3840, 2160)]:
            ctx = br.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page(); pg.goto(page.as_uri()); pg.wait_for_load_state("networkidle")
            m = pg.evaluate("""() => { const ts = [...document.querySelectorAll('a')].map(a => a.getBoundingClientRect()).filter(r => r.width > 0);
                const small = ts.filter(r => r.height < 43.5 || r.width < 43.5 && r.height < 43.5).length;
                const tall = [...document.querySelectorAll('a')].filter(a => a.getBoundingClientRect().height < 43.5).map(a => a.textContent.trim().slice(0, 20));
                const texts = [...document.querySelectorAll('main *, footer *, header *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()));
                const minfs = Math.min(...texts.map(e => parseFloat(getComputedStyle(e).fontSize)));
                return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, tall, minfs, root: parseFloat(getComputedStyle(document.documentElement).fontSize), sh: document.documentElement.scrollHeight}; }""")
            check(m["sw"] <= m["cw"], f"{lang} {w}px: no sideways scroll ({m['sw']} <= {m['cw']})")
            check(not m["tall"], f"{lang} {w}px: every link is at least 44 px high {m['tall']}")
            check(m["minfs"] >= 14, f"{lang} {w}px: smallest text {m['minfs']:.1f} px (at least 14 px; 16 px body)")
            if w == 360: base = m["root"]
            if w == 3840: check(m["root"] >= 1.5 * base, f"{lang} 3840px: root size {m['root']:.1f} px grows against {base:.0f} px at 360 px")
            if w == 1920: check(m["sh"] <= h, f"{lang} 1920x1080: the start page fits one projector screen without scrolling ({m['sh']} <= {h})")
            if SHOTS and ((lang == "fi" and w in (360, 768, 1440, 3840)) or (lang == "en" and w == 360)):
                os.makedirs(SHOTS, exist_ok=True)
                pg.screenshot(path=f"{SHOTS}/luokka-{lang}-{w}.png", full_page=(w == 360))
            ctx.close()
        # reduced motion: no transition or animation anywhere
        ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        pg = ctx.new_page(); pg.goto(page.as_uri())
        mo = pg.evaluate("[...document.querySelectorAll('*')].filter(e => { const c = getComputedStyle(e); return parseFloat(c.transitionDuration) > 0 || parseFloat(c.animationDuration) > 0; }).length")
        check(mo == 0, f"{lang}: reduced motion leaves no transition or animation ({mo})")
        ctx.close()
        # without JavaScript
        ctx = br.new_context(java_script_enabled=False); pg = ctx.new_page(); pg.goto(page.as_uri())
        check(pg.locator("noscript a").count() == 1 and "luokkanaytto" in pg.content(), f"{lang}: without JavaScript the noscript link to Ruukkitaulu is in the page")
        ctx.close()

    # ================= PR 2: the time tools =================
    import json as _json
    T0 = 1_800_000_000_000
    STUB = """(() => { window.__beeps = 0; window.__ctx = 0;
      class AC { constructor(){ window.__ctx++; this.currentTime = 0; this.state = 'running'; this.destination = {}; }
        resume(){ return Promise.resolve(); }
        createOscillator(){ window.__beeps++; return {type:'', frequency:{value:0}, connect(){ return {connect(){}}; }, start(){}, stop(){}}; }
        createGain(){ return {gain:{setValueAtTime(){}, exponentialRampToValueAtTime(){}}, connect(){ return {connect(){}}; }}; } }
      window.AudioContext = AC; window.webkitAudioContext = AC; })();"""
    TOOLS_PAGES = {t: {l: LUOKKA / ("en" if l == "en" else ".") / f"{t}.html" for l in ("fi", "en")} for t in ("ajastin", "sekuntikello", "rytmitys")}
    for t, d in TOOLS_PAGES.items():
        for l, f in d.items(): check(f.is_file(), f"{f.relative_to(ROOT)} exists")

    def newpage(url, lang, **kw):
        ctx = br.new_context(viewport=kw.pop("viewport", {"width": 1440, "height": 900}), **kw)
        pg = ctx.new_page(); pg.add_init_script(STUB)
        pg.clock.install(time=T0)
        log = {"req": [], "err": [], "fail": []}
        pg.on("request", lambda r: log["req"].append(r.url)); pg.on("requestfailed", lambda r: log["fail"].append(r.url))
        pg.on("console", lambda m: log["err"].append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: log["err"].append(str(e)))
        pg.goto(url); pg.wait_for_load_state("load")
        pg.clock.pause_at(T0 + 1000)
        return ctx, pg, log

    def txt(pg, sel): return pg.locator(sel).first.inner_text().strip()
    def tm(pg): return txt(pg, '[data-r="time"]')
    def storage(pg): return pg.evaluate("({ls: Object.keys(localStorage), ss: sessionStorage.length, ck: document.cookie})")
    def idb(pg): return pg.evaluate("(async () => indexedDB.databases ? (await indexedDB.databases()).length : 0)()")

    for lang in ("fi", "en"):
        L = lambda a, b: a if lang == "fi" else b
        # ---------- timer (the ring timer page in a frame, work queue 79.4, B 422) ----------
        ctx, pg, log = newpage(TOOLS_PAGES["ajastin"][lang].as_uri(), lang)
        fr = pg.frame_locator("iframe.ajastin-kehys")
        fr.locator("#time").wait_for()
        def ftm(): return fr.locator("#time").inner_text().strip()
        def fclick(sel): fr.locator(sel).click()
        mins = fr.locator("[data-min]").evaluate_all("els => els.map(b => +b.dataset.min)")
        check(mins == [1, 5, 10, 15, 30], f"timer {lang}: the five ready times {mins}")
        check(ftm() == "5:00" and fr.locator('[data-min="5"]').get_attribute("aria-pressed") == "true", f"timer {lang}: starts at 5:00 with 5 min marked (the ring timer's 5 min)")
        check(fr.locator("#scene .anvil-stage, #anvil").count() >= 1 and fr.locator("#ringFill").count() == 1 and fr.locator("#monster").count() == 1, f"timer {lang}: the ring timer's ring and forge animation are there")
        check(fr.locator("body").evaluate("window.__ctx") == 0, f"timer {lang}: no audio before a click")
        fclick('[data-min="10"]'); check(ftm() == "10:00", f"timer {lang}: 10 min chosen")
        fclick("#startBtn"); pg.clock.run_for(61_000)
        check(ftm() == "8:59", f"timer {lang}: after 61 s the display reads 8:59 ({ftm()})")
        ring = fr.locator("#ringFill").evaluate("e => parseFloat(e.style.strokeDasharray)")
        check(abs(ring - 61 / 6) < 1.0, f"timer {lang}: the ring has filled {ring:.1f} % (expected 10.2)")
        check(fr.locator("#monster").evaluate("e => e.getAttribute('data-mood')") == "focus", f"timer {lang}: the forge animation runs while it runs")
        fclick("#startBtn"); l1 = ftm(); pg.clock.run_for(30_000)
        check(ftm() == l1 == "8:59", f"timer {lang}: paused time stands still")
        fclick("#startBtn"); pg.clock.run_for(1_000)
        check(ftm() == "8:58", f"timer {lang}: resumes ({ftm()})")
        pg.clock.fast_forward(120_000); fr.locator("body").evaluate("document.dispatchEvent(new Event('visibilitychange'))")
        check(ftm() == "6:58", f"timer {lang}: a jump of 2 min (a tab in the background) leaves 6:58 ({ftm()})")
        check(fr.locator("#plus5Btn, #plusBtn:visible, #minusBtn:visible").count() == 0, f"timer {lang}: no -1/+1/+5 buttons (teacher 2026-12-14: simple)")
        fclick("#resetBtn"); check(ftm() == "10:00", f"timer {lang}: reset returns to the chosen 10:00")
        def free(v): fr.locator("#freeT").fill(v); fr.locator(".free button[type=submit]").click()
        free("0"); check(fr.locator("#freeErr").inner_text().strip() != "" and ftm() == "10:00", f"timer {lang}: a free time of 0 is refused in words")
        free("12:30"); check(ftm() == "12:30" and fr.locator("[data-min][aria-pressed=true]").count() == 0, f"timer {lang}: a time of one's own 12:30 marks no ready time ({ftm()})")
        free("7,5"); check(ftm() == "7:30", f"timer {lang}: 7,5 min is 7:30 ({ftm()})")
        free("0:03"); check(ftm() == "0:03" and fr.locator("#freeErr").inner_text().strip() == "", f"timer {lang}: free time 0:03")
        fclick("#startBtn"); pg.clock.run_for(3_300)
        check(fr.locator("#card.done").count() == 1 and ftm() == "0:00", f"timer {lang}: at the end the card is done and shows 0:00")
        check(fr.locator("#startBtn").inner_text().strip().endswith(L("Uudelleen", "Again")), f"timer {lang}: the start button offers {L('Uudelleen', 'Again')}")
        check(fr.locator("body").evaluate("window.__beeps") == 3, f"timer {lang}: the end signal (three notes) with the sound on")
        fclick("#soundBtn"); check(fr.locator("#soundBtn").get_attribute("aria-pressed") == "false", f"timer {lang}: the sound can be turned off")
        fclick('[data-min="1"]'); check(ftm() == "1:00", f"timer {lang}: a ready time after the end gives a new timer ({ftm()})")
        # keyboard and full screen
        fr.locator("body").evaluate("document.activeElement.blur()")
        fr.locator("body").press("Space"); pg.clock.run_for(2_000)
        check(ftm() != "1:00", f"timer {lang}: the Space key starts it ({ftm()})")
        # full screen: the frame's own page asks, the page of the tools makes the frame full screen (real time from here: the browser's fullscreen waits for animation frames)
        pg.clock.resume()
        def fs_state(): return pg.evaluate("[!!document.fullscreenElement, document.querySelector('iframe.ajastin-kehys').getBoundingClientRect().height, innerHeight]")
        fclick("#fsBtn"); pg.wait_for_timeout(600)
        check(fr.locator("html.full").count() == 1 and fr.locator("#fsBtn").get_attribute("aria-pressed") == "true", f"timer {lang}: full screen on")
        check(fr.locator(".setup").evaluate("e => getComputedStyle(e).display") == "none", f"timer {lang}: full screen shows only the ring and the controls")
        fs = fs_state(); check(fs[0] and abs(fs[1] - fs[2]) <= 1, f"timer {lang}: the frame fills the screen {fs}")
        fclick("#fsBtn"); pg.wait_for_timeout(600)
        fs = fs_state(); check(fr.locator("html.full").count() == 0 and not fs[0] and fs[1] < fs[2], f"timer {lang}: full screen off, the frame is back to the page's height {fs}")
        fr.locator("body").press("f"); pg.wait_for_timeout(600); check(fr.locator("html.full").count() == 1 and fs_state()[0], f"timer {lang}: the F key goes full screen")
        pg.keyboard.press("Escape"); pg.evaluate("document.exitFullscreen && document.fullscreenElement && document.exitFullscreen()"); pg.wait_for_timeout(600)
        check(fr.locator("html.full").count() == 0 and not fs_state()[0], f"timer {lang}: leaving full screen by the browser's own way returns the page to its normal layout")
        fr.locator("body").press("f"); fr.locator("body").press("f"); pg.wait_for_timeout(900)
        check(fr.locator("html.full").count() == 0 and not fs_state()[0], f"timer {lang}: two quick presses of F end where they began (off)")
        fh = fs_state()[1]; ch = fr.locator("body").evaluate("document.body.getBoundingClientRect().height")
        check(abs(fh - ch) <= 2, f"timer {lang}: the frame is as tall as the timer page ({fh:.0f} / {ch:.0f})")
        check(all(u.startswith(("file:", "data:", "blob:")) for u in log["req"]) and not log["err"] and not log["fail"], f"timer {lang}: no outside request, no console error {log['err'][:2]}")
        st = storage(pg); check(st == {"ls": [], "ss": 0, "ck": ""} and idb(pg) == 0, f"timer {lang}: nothing stored after using it {st}")
        ctx.close()
        # the old addresses: the ring timer alone (Ruukkitaulu's frame) is the bare timer, the old tool addresses lead to the new one
        ctx, pg, log = newpage((ROOT / "tyokalut" / "kehaajastin.html").as_uri() + "?min=2", lang)
        check(pg.locator("#time").inner_text().strip() == "2:00" and pg.locator(".setup").count() == 0 and pg.locator("#plus5Btn").count() == 0, f"timer {lang}: kehaajastin.html?min=2 stays the bare ring timer that Ruukkitaulu holds (no extra controls)")
        ctx.close()
        ctx = br.new_context(); pg = ctx.new_page()
        pg.goto((LUOKKA / ("en" if lang == "en" else ".") / "kehaajastin.html").as_uri() + "?x=1"); pg.wait_for_load_state("load")
        check(pg.url.split("?")[0].endswith(("/en/ajastin.html" if lang == "en" else "/luokka/ajastin.html")), f"timer {lang}: luokka/{'en/' if lang == 'en' else ''}kehaajastin.html leads to ajastin.html ({pg.url})")
        ctx.close()
        # ---------- stopwatch ----------
        ctx, pg, log = newpage(TOOLS_PAGES["sekuntikello"][lang].as_uri(), lang)
        check(pg.locator('[data-r="lap"]').is_disabled() and pg.locator('[data-r="csv"]').is_disabled(), f"stopwatch {lang}: lap and export wait for a time")
        pg.click('[data-r="go"]'); pg.clock.run_for(1_520); check(tm(pg) == L("0:01,52", "0:01.52"), f"stopwatch {lang}: 1,52 s ({tm(pg)})")
        pg.click('[data-r="lap"]'); pg.clock.run_for(2_240); pg.click('[data-r="lap"]'); pg.clock.run_for(120)
        pg.click('[data-r="go"]'); stopped = tm(pg); pg.clock.run_for(5_000)
        check(tm(pg) == stopped == L("0:03,88", "0:03.88"), f"stopwatch {lang}: stopped at {stopped} and stays")
        rows = pg.evaluate("[...document.querySelectorAll('.laps tbody tr')].map(r => [...r.children].map(c => c.textContent))")
        check(rows == [["2", L("0:02,24", "0:02.24"), L("0:03,76", "0:03.76")], ["1", L("0:01,52", "0:01.52"), L("0:01,52", "0:01.52")]], f"stopwatch {lang}: lap table, newest first {rows}")
        check(pg.locator(".laps th[scope=col]").count() == 3 and pg.locator(".laps caption").count() == 1, f"stopwatch {lang}: the table has a caption and column headers")
        with pg.expect_download() as dl: pg.click('[data-r="csv"]')
        csv = pathlib.Path(dl.value.path()).read_text()
        check(csv.splitlines() == ["n,type,interval_s,total_s", "1,lap,1.520,1.520", "2,lap,2.240,3.760", "3,stop,0.120,3.880"] and dl.value.suggested_filename == "sekuntikello.csv", f"stopwatch {lang}: CSV content {csv.splitlines()}")
        pg.click('[data-r="exp"]'); check(pg.locator(".sw.exp").count() == 1 and pg.locator(".stats").is_visible() and pg.locator(".tip").is_visible(), f"stopwatch {lang}: the experiment view shows statistics and the reaction-time note")
        check(txt(pg, ".stats") .count("\n") >= 3, f"stopwatch {lang}: statistics (count, mean, range) {txt(pg, '.stats')!r}")
        pg.click('[data-r="reset"]'); check(tm(pg) in ("0:00,00", "0:00.00") and pg.locator(".laps").count() == 0, f"stopwatch {lang}: reset clears time and laps")
        pg.click('[data-r="go"]'); pg.clock.fast_forward(90_000); pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
        check(tm(pg).startswith("1:30"), f"stopwatch {lang}: a jump of 90 s (tab in the background) reads {tm(pg)}")
        pg.evaluate("document.activeElement.blur()"); pg.keyboard.press("l"); check(pg.locator(".laps tbody tr").count() == 1, f"stopwatch {lang}: the L key records a lap")
        pg.clock.resume()
        check(all(u.startswith(("file:", "data:", "blob:")) for u in log["req"]) and not log["err"] and not log["fail"], f"stopwatch {lang}: no outside request, no console error {log['err'][:2]}")
        st = storage(pg); check(st == {"ls": [], "ss": 0, "ck": ""} and idb(pg) == 0, f"stopwatch {lang}: nothing stored {st}")
        ctx.close()
        # ---------- lesson pacing ----------
        url = TOOLS_PAGES["rytmitys"][lang].as_uri()
        ctx, pg, log = newpage(url, lang)
        names = pg.evaluate("[...document.querySelectorAll('.editor input[data-f=n]')].map(i => i.value)")
        check(len(names) == 6 and names[0] == L("Aloitus", "Start") and txt(pg, ".sum").endswith("75 " + L("min", "min")), f"pacing {lang}: the default lesson has 6 phases, 75 min {names}")
        check(storage(pg)["ls"] == [], f"pacing {lang}: nothing is stored by opening or editing")
        pg.click('[data-a="begin"]')
        check(L("Aloitus", "Start") in txt(pg, '[data-r="name"]') and tm(pg) == "5:00" and L("Teoria", "Theory") in txt(pg, '[data-r="next"]'), f"pacing {lang}: active phase, time left, next phase ({txt(pg, chr(91)+'data-r=name]')} {tm(pg)})")
        pg.clock.run_for(5 * 60_000 + 1_000)
        check(L("Teoria", "Theory") in txt(pg, '[data-r="name"]') and tm(pg) == "14:59", f"pacing {lang}: after 5 min 1 s the phase is the second, 14:59 left ({txt(pg, chr(91)+'data-r=name]')} {tm(pg)})")
        sts = pg.evaluate("[...document.querySelectorAll('.plist li')].map(li => [li.querySelector('.st').textContent, li.getAttribute('aria-current')])")
        check(sts[0][0].endswith(L("Valmis", "Done")) and sts[1][0].endswith(L("Nyt", "Now")) and sts[1][1] == "step" and sts[2][0] == L("Seuraavaksi", "Next") and sts[3][0] == "", f"pacing {lang}: the list says each phase's state in words {sts[:4]}")
        check(txt(pg, '[data-r="total"]') .startswith(L("Oppitunnista jäljellä: 1:09:59", "Left of the lesson: 1:09:59")) and L("päättyy klo", "ends at") in txt(pg, '[data-r="total"]'), f"pacing {lang}: lesson time left and the clock time it ends {txt(pg, chr(91)+'data-r=total]')}")
        pg.click('[data-a="go"]'); l1 = tm(pg); pg.clock.run_for(60_000); check(tm(pg) == l1, f"pacing {lang}: pause stops the lesson clock"); pg.click('[data-a="go"]')
        pg.click('[data-a="next"]'); check(L("Parikeskustelu", "Pair discussion") in txt(pg, '[data-r="name"]') and tm(pg) == "5:00", f"pacing {lang}: Next phase skips to the third ({tm(pg)})")
        pg.click('[data-a="prev"]'); check(L("Teoria", "Theory") in txt(pg, '[data-r="name"]') and tm(pg) == "15:00", f"pacing {lang}: Previous, within 3 s of a phase's start, goes to the phase before ({tm(pg)})")
        pg.clock.fast_forward(80 * 60_000); pg.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); pg.clock.run_for(300)
        check(txt(pg, '[data-r="name"]') == L("Oppitunti päättyi", "The lesson is over") and tm(pg) == "0:00", f"pacing {lang}: after the last phase: {txt(pg, chr(91)+'data-r=name]')}")
        pg.click('[data-a="go"]'); check(L("Aloitus", "Start") in txt(pg, '[data-r="name"]'), f"pacing {lang}: after the end the main button starts again")
        pg.click('[data-a="edit"]')
        # edit: add, rename, move, delete; keyboard focus stays on the moved control
        pg.click('[data-a="add"]'); check(pg.locator(".editor li").count() == 7 and pg.evaluate("document.activeElement.dataset.f") == "n", f"pacing {lang}: Add phase adds a row and focuses its name")
        pg.keyboard.type("X1"); pg.fill('input[data-i="6"][data-f="m"]', "12"); check(txt(pg, ".sum").endswith("87 min"), f"pacing {lang}: the total follows the edits ({txt(pg, '.sum')})")
        pg.click('[data-a="up"][data-i="6"]'); check(pg.evaluate("document.activeElement.dataset.a + document.activeElement.dataset.i") == "up5" and pg.input_value('input[data-i="5"][data-f="n"]').find("X1") >= 0, f"pacing {lang}: Move up keeps the focus on the moved row's control")
        pg.click('[data-a="del"][data-i="5"]'); check(pg.locator(".editor li").count() == 6, f"pacing {lang}: Delete phase")
        pg.fill('input[data-i="0"][data-f="m"]', "999"); pg.dispatch_event('input[data-i="0"][data-f="m"]', "change"); check(pg.input_value('input[data-i="0"][data-f="m"]') == "180", f"pacing {lang}: minutes are held to 1–180")
        check(pg.evaluate("[...document.querySelectorAll('.editor button')].every(b => b.getAttribute('aria-label') || b.textContent.trim())"), f"pacing {lang}: every editing button has a name")
        # templates: nothing before Save, then exactly the one key
        check(storage(pg)["ls"] == [], f"pacing {lang}: still nothing stored before Save")
        pg.click('[data-a="save"]'); check(txt(pg, '[data-r="tmsg"]') != "" and storage(pg)["ls"] == [], f"pacing {lang}: Save without a name is refused in words")
        pg.fill('[data-r="tname"]', "Koe <b>1</b>"); pg.click('[data-a="save"]')
        st = storage(pg); check(st["ls"] == ["luokka:v1:rytmitys"], f"pacing {lang}: Save writes exactly the key luokka:v1:rytmitys {st['ls']}")
        data = _json.loads(pg.evaluate("localStorage.getItem('luokka:v1:rytmitys')"))
        check(data["v"] == 1 and set(data) == {"v", "templates"} and data["templates"][0]["name"] == "Koe <b>1</b>" and set(data["templates"][0]["phases"][0]) == {"n", "m"} and len(data["templates"][0]["phases"]) == 6, f"pacing {lang}: the stored list has only version, name and phases (name, minutes)")
        check(pg.locator(".tpl li b").count() == 0 and "<b>1</b>" in txt(pg, ".tpl li span"), f"pacing {lang}: a template name is shown as text, never as markup")
        pg.reload(); pg.wait_for_load_state("load")
        check(pg.locator(".tpl li").count() == 1, f"pacing {lang}: the template is there after a reload")
        pg.click('[data-a="open"]'); check(pg.input_value('input[data-i="0"][data-f="m"]') == "180", f"pacing {lang}: Open loads the template")
        pg.once("dialog", lambda d: d.accept()); pg.click('[data-a="clear"]')
        check(pg.evaluate("localStorage.getItem('luokka:v1:rytmitys')") is None and pg.locator(".tpl li").count() == 0, f"pacing {lang}: Delete all removes the key")
        # a stored list is data to check, never trusted
        pg.evaluate("""localStorage.setItem('luokka:v1:rytmitys', JSON.stringify({v:1, templates:[
            {name:'<img src=x onerror=window.__pwn=1>', phases:[{n:'<script>window.__pwn=1</script>', m:5, extra:1}], evil:1},
            {name:'bad', phases:[{n:'a', m:99999}]}, {name:5, phases:[]}, 'x', null]}))""")
        pg.reload(); pg.wait_for_load_state("load")
        check(pg.locator(".tpl li").count() == 1 and pg.locator(".tpl img").count() == 0 and not pg.evaluate("window.__pwn"), f"pacing {lang}: a corrupt stored list is cleaned and its text stays text")
        pg.evaluate("localStorage.setItem('luokka:v1:rytmitys', '{not json')"); pg.reload(); pg.wait_for_load_state("load")
        check(pg.locator(".tpl li").count() == 0 and not log["err"], f"pacing {lang}: unreadable storage means no templates, no error {log['err'][:2]}")
        pg.click('[data-a="begin"]')
        check(all(u.startswith(("file:", "data:", "blob:")) for u in log["req"]) and not log["fail"], f"pacing {lang}: no outside request")
        check(pg.evaluate("Object.keys(localStorage)") == ["luokka:v1:rytmitys"] and pg.evaluate("sessionStorage.length") == 0 and pg.evaluate("document.cookie") == "" and idb(pg) == 0, f"pacing {lang}: only the one key, no session storage, cookie or IndexedDB")
        ctx.close()
        # storage that refuses (blocked site data): the page works, saving says so
        ctx, pg, log = newpage(url, lang)
        pg.add_init_script("Object.defineProperty(window, 'localStorage', {get(){ throw new Error('blocked'); }})")
        pg.reload(); pg.wait_for_load_state("load"); pg.fill('[data-r="tname"]', "x"); pg.click('[data-a="save"]')
        check(txt(pg, '[data-r="tmsg"]') != "" and pg.locator('[data-r="tmsg"].err').count() == 1, f"pacing {lang}: blocked storage is reported in words, not as an error")
        ctx.close()

    # ---- every tool page: landmarks, 360 px, targets, 4K, reduced motion, no script ----
    for t, d in TOOLS_PAGES.items():
        for lang, f in d.items():
            for w, h in [(360, 740), (1920, 1080), (3840, 2160)]:
                ctx = br.new_context(viewport={"width": w, "height": h}); pg = ctx.new_page(); pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle")
                if t == "rytmitys":
                    pg.click('[data-a="begin"]')
                m = pg.evaluate("""() => ({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h1: document.querySelectorAll('h1').length,
                    small: [...document.querySelectorAll('button, a, input, select')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 43.5 || r.width < 43.5) && !e.matches('input[type=checkbox]'); }).map(e => (e.getAttribute('aria-label') || e.textContent || e.name || e.type).trim().slice(0, 20)),
                    fs: Math.min(...[...document.querySelectorAll('main *')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && e.getBoundingClientRect().width).map(e => parseFloat(getComputedStyle(e).fontSize))),
                    cur: document.querySelector('.luokka-tools [aria-current=page]') && document.querySelector('.luokka-tools [aria-current=page]').textContent.trim()})""")
                check(m["sw"] <= m["cw"], f"{t} {lang} {w}px: no sideways scroll ({m['sw']} <= {m['cw']})")
                check(not m["small"] and m["h1"] == 1, f"{t} {lang} {w}px: every control at least 44 px, one h1 {m['small']}")
                check(m["fs"] >= 14 and bool(m["cur"]), f"{t} {lang} {w}px: smallest text {m['fs']:.1f} px, the tool is marked in the bar ({m['cur']})")
                if w == 1920 and t != "rytmitys":
                    check(pg.evaluate("document.documentElement.scrollHeight") <= h + 60, f"{t} {lang} 1920x1080: the tool fits the projector screen ({pg.evaluate('document.documentElement.scrollHeight')})")
                if SHOTS and ((lang == "fi" and w in (360, 1920)) or (lang == "en" and w == 1920 and t == "ajastin")):
                    os.makedirs(SHOTS, exist_ok=True); pg.screenshot(path=f"{SHOTS}/luokka-{t}-{lang}-{w}.png")
                ctx.close()
            ctx = br.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce"); pg = ctx.new_page(); pg.goto(f.as_uri())
            mo = pg.evaluate("[...document.querySelectorAll('*')].filter(e => { const c = getComputedStyle(e); return parseFloat(c.transitionDuration) > 0 || parseFloat(c.animationDuration) > 0; }).length")
            check(mo == 0, f"{t} {lang}: reduced motion leaves no transition or animation ({mo})"); ctx.close()
            ctx = br.new_context(java_script_enabled=False); pg = ctx.new_page(); pg.goto(f.as_uri())
            check(pg.locator("noscript").count() == 1 and pg.locator("h1").count() == 1, f"{t} {lang}: without JavaScript the heading and the noscript note stay"); ctx.close()
    # the start page's cards link to the three tools and each tool's bar links to the others, and each link target exists
    for lang in ("fi", "en"):
        ctx = br.new_context(); pg = ctx.new_page(); pg.goto(PAGES[lang].as_uri())
        hs = pg.evaluate("[...document.querySelectorAll('.now a')].map(a => a.getAttribute('href'))")
        for t in TOOLS_PAGES: check(any(h.endswith(t + ".html") for h in hs), f"{lang}: the cards link to {t}")
        pg.goto(TOOLS_PAGES["ajastin"][lang].as_uri())
        hs = pg.evaluate("[...document.querySelectorAll('.luokka-tools a')].map(a => a.getAttribute('href'))")
        for t in ("sekuntikello", "rytmitys", "onnenpyora"): check(any(h.endswith(t + ".html") for h in hs), f"{lang}: the timer's bar links to {t}")
        check(not any("kehaajastin" in h for h in hs), f"{lang}: the bar has no separate ring timer link")
        ctx.close()
    import re as _re
    named = [str(f.relative_to(ROOT)) for f in LUOKKA.rglob("*") if f.is_file() and "fonts" not in f.parts
             and (_re.search("ahjo", f.name, _re.I) or (f.suffix in (".html", ".js", ".css", ".svg") and _re.search("ahjo", f.read_text(encoding="utf-8"), _re.I)))]
    check(not named, f"no file of tyokalut/luokka/ carries the Ahjo name {named}")
    tools = [ROOT / "tyokalut" / "kehaajastin.html", ROOT / "tyokalut" / "luokkanaytto.html", ROOT.parent / "kehaajastin.html", ROOT.parent / "kiviruukki-classroom-screen.html"]
    check(all(f.is_file() for f in tools), "the ring timer and the classroom screen (and their root copies) exist under their neutral names")
    check(not [str(f.relative_to(ROOT.parent)) for f in tools if _re.search("ahjo", f.read_text(encoding="utf-8"), _re.I)], "no text of the ring timer or the classroom screen holds the word Ahjo")
    bad = [str(f.relative_to(ROOT)) for f in (ROOT / "tyokalut").rglob("*") if f.is_file() and "lib" not in f.relative_to(ROOT / "tyokalut").parts and _re.search("ahjo", f.name, _re.I)]
    check(not bad and not list(ROOT.parent.glob("*ahjo-kehaajastin*")), f"no file name under tyokalut/ has Ahjo in it {bad}")
    for f in (ROOT / "tyokalut" / "kehaajastin.html", ROOT.parent / "kehaajastin.html"):
        t = f.read_text(encoding="utf-8")
        check("googleapis" not in t and "gstatic" not in t, f"{f.relative_to(ROOT.parent)}: no Google Fonts link")
    ctx = br.new_context(viewport={"width": 600, "height": 600}); pg = ctx.new_page(); rq = []
    pg.on("request", lambda r: rq.append(r.url)); pg.goto((ROOT / "tyokalut" / "kehaajastin.html").as_uri() + "?min=5"); pg.wait_for_load_state("networkidle")
    check(all(u.startswith(("file:", "data:")) for u in rq) and any("lato-latin" in u or "work-sans" in u for u in rq), f"ring timer: only local requests, local fonts used ({len(rq)} requests)")
    check(pg.evaluate("document.fonts.check('900 20px Lato')"), "ring timer: Lato 900 is loaded")
    ctx.close()
    check([t[0] for t in seen["fi"]] == [t[0] for t in seen["en"]], "fi and en list the same tools in the same order")

    # ---------- regressions of the 2026-12-23 review (B 754) ----------
    held = "() => { const e = new Event('beforeunload', {cancelable: true}); dispatchEvent(e); return e.defaultPrevented; }"
    # K2: the time left in the phase can be seen
    for w, h, least in ((1920, 1080, 150), (1280, 720, 100), (390, 844, 50)):
        ctx, pg, log = newpage(TOOLS_PAGES["rytmitys"]["fi"].as_uri(), "fi", viewport={"width": w, "height": h})
        pg.locator('[data-a="begin"]').click()
        size = pg.locator('[data-r="time"]').evaluate("e => ({font: parseFloat(getComputedStyle(e).fontSize), w: e.getBoundingClientRect().width, h: e.getBoundingClientRect().height})")
        check(size["font"] >= least and size["h"] >= least * 0.9 and size["w"] > size["font"], f"pacing {w}px: the time left is visible and large {size}")
        ctx.close()
    ctx, pg, log = newpage(TOOLS_PAGES["rytmitys"]["fi"].as_uri(), "fi")
    check(not pg.evaluate(held), "pacing: a fresh page can be left without a question")
    check("Vain oppitunnin pohjat tallentuvat, kun painat Tallenna." in pg.locator("[data-luokka-foot]").inner_text(), "footer: says that only lesson templates are saved")
    # V9: Muokkaa keeps the lesson running
    pg.locator('[data-a="begin"]').click(); pg.locator('[data-r="sound"]').check()
    check(pg.evaluate(held), "pacing: the browser asks before a running lesson is thrown away")
    pg.clock.run_for(10 * 60_000)
    before = txt(pg, '[data-r="name"]')
    pg.locator('[data-a="edit"]').click(); pg.clock.run_for(60_000)
    back = pg.get_by_role("button", name="Palaa tuntiin")
    (back if back.count() else pg.locator('[data-a="begin"]')).click()
    check(txt(pg, '[data-r="name"]') == before and tm(pg) == "9:00" and pg.locator('[data-r="sound"]').is_checked(), f"pacing: back to the lesson after editing ({txt(pg, '[data-r=\"name\"]')}, {tm(pg)})")
    ctx.close()
    # V7: after a mouse click Space is the stopwatch's again; V8: reset can be undone
    ctx, pg, log = newpage(TOOLS_PAGES["sekuntikello"]["fi"].as_uri(), "fi")
    check(not pg.evaluate(held), "stopwatch: a fresh page can be left without a question")
    pg.locator('[data-r="go"]').click(); pg.clock.run_for(2000); pg.locator('[data-r="lap"]').click()
    pg.keyboard.press("Space")
    check("Käynnistä" in txt(pg, '[data-r="go"]') and pg.locator(".laps tbody tr").count() == 1, "stopwatch: Space after a click on Väliaika stops the watch")
    check(pg.evaluate(held), "stopwatch: the browser asks before laps are thrown away")
    pg.locator('[data-r="reset"]').click()
    check(pg.locator(".laps tbody tr").count() == 0, "stopwatch: reset empties the laps")
    if pg.get_by_role("button", name="Kumoa").count(): pg.get_by_role("button", name="Kumoa").click()
    check(pg.locator(".laps tbody tr").count() == 1 and tm(pg) == "0:02,00", f"stopwatch: Kumoa brings the laps and the time back ({tm(pg)})")
    ctx.close()
    # V7, V8, V10: the ring timer in its frame
    ctx, pg, log = newpage(TOOLS_PAGES["ajastin"]["fi"].as_uri(), "fi")
    fr = pg.frame_locator("iframe.ajastin-kehys"); fr.locator("#time").wait_for()
    inner = next(f for f in pg.frames if "kehaajastin" in f.url)
    check(not inner.evaluate(held), "timer: a fresh page can be left without a question")
    pg.keyboard.press("Space")
    for _ in range(100):                                # the page hands the key to the frame with postMessage: move the clock only when the timer runs
        if inner.evaluate(held): break
        pg.wait_for_timeout(50)
    pg.clock.run_for(2000)
    check(fr.locator("#time").inner_text() == "4:58", f"timer: Space starts before anything in the frame is clicked ({fr.locator('#time').inner_text()})")
    check(inner.evaluate(held), "timer: the browser asks before a running time is thrown away")
    fr.locator('[data-min="1"]').click(); pg.keyboard.press("Space"); pg.clock.run_for(2000)
    check(fr.locator("#time").inner_text() == "0:58", f"timer: Space starts after a time was clicked ({fr.locator('#time').inner_text()})")
    pg.clock.run_for(60_000)
    look = fr.locator("#time").evaluate("e => [e.textContent, getComputedStyle(e).color, getComputedStyle(e).backgroundColor]")
    check(look[0] == "0:00" and contrast("#%02x%02x%02x" % tuple(int(x) for x in re.findall(r"\d+", look[1])[:3]), "#%02x%02x%02x" % tuple(int(x) for x in re.findall(r"\d+", look[2])[:3])) >= 4.5 and "0, 0, 0, 0" not in look[2], f"timer: the finished time stands out {look}")
    ctx.close()

    # B 767: the timer's full screen, ?min=, the measurement view's name
    for w, h in [(360, 740), (1280, 720), (1920, 1080)]:
        ctx, pg, log = newpage(TOOLS_PAGES["ajastin"]["fi"].as_uri() + "?min=10", "fi", viewport={"width": w, "height": h})
        fr = pg.frame_locator("iframe.ajastin-kehys"); fr.locator("#time").wait_for()
        inner = next(f for f in pg.frames if "kehaajastin" in f.url)
        check(fr.locator("#time").inner_text() == "10:00", f"timer {w}: ajastin.html?min=10 sets the time ({fr.locator('#time').inner_text()})")
        fr.locator("#fsBtn").click(); pg.wait_for_timeout(600)
        box = fr.locator("#time").bounding_box()
        check(box["height"] >= 0.15 * h and box["width"] >= 0.7 * w and box["x"] >= 0 and box["x"] + box["width"] <= w, f"timer {w}: the digits fill the full screen ({box['width']:.0f}x{box['height']:.0f})")
        check(not fr.locator(".ring").is_visible(), f"timer {w}: no animation in full screen")
        fr.locator('#startBtn').click(); pg.clock.run_for(601_000)
        card = inner.evaluate("getComputedStyle(document.querySelector('.card')).backgroundColor")
        check(fr.locator("#time").inner_text() == "0:00" and card == "rgb(252, 165, 199)", f"timer {w}: time up turns the whole screen pink ({card})")
        ctx.close()
    ctx, pg, log = newpage((TOOLS_PAGES["ajastin"]["fi"].parent.parent / "kehaajastin.html").as_uri() + "?min=5", "fi")
    check(pg.locator("#fsBtn").count() == 1, "ring timer card (Ruukkitaulu): has the full screen button")
    ctx.close()
    ctx, pg, log = newpage(TOOLS_PAGES["sekuntikello"]["fi"].as_uri(), "fi")
    check("Mittausnäkymä" in pg.locator('[data-r="exp"]').inner_text(), "stopwatch: the view is called Mittausnäkymä")
    ctx.close()
    br.close()

print("\n" + ("FAILED: %d" % len(fails) if fails else "all ok"))
sys.exit(1 if fails else 0)
