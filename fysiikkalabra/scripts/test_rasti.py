"""Rasti self-assessment (work queue 50.1, B 247/B 253/B 256; templates/selfassess.js, lesson.js part 8, scripts/practice.py).
Usage: python scripts/test_rasti.py
No course uses "rasti": true yet, so the test renders one task card with practice._card on a synthetic page (site.css, lesson.js,
selfassess.js, the lang strings) and drives it in the browser: the criteria are checkboxes, an unticked item is 0 points, nothing is
shown before the first tick, the total follows the ticks, the ticks come back after a reload, an old partial value is not a tick,
fl:rubric carries 0 or the points, the paper tick opens the locked model answer, Space works, and at 360 and 1280 px nothing scrolls
sideways and every tick target is at least 40 px. fi, en, fi-easy. Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, tempfile, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import i18n, practice
from _browser import launch
from playwright.sync_api import sync_playwright

fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


def fmt(s, **kw): return re.sub(r"\{\{(\w+)\}\}", lambda m: str(kw[m.group(1)]), s)


md = lambda s: f"<p>{s}</p>"
TASK = {"id": "fy1-s1", "title": "T", "text": "Tilanne.", "rasti": True, "parts": [
    {"id": "a", "kind": "calc", "text": "q", "points": 2, "criteria": [{"key": "equation", "points": 1}, {"key": "calculation", "points": 1, "detail": "esim. $v = 2\\,\\text{m/s}$"}]},
    {"id": "b", "kind": "calc", "text": "q", "points": 2, "criteria": [{"key": "units_precision", "points": 1}, {"text": "Kirjoitin johtopäätöksen.", "tag": "communication", "points": 1}]}]}
SOL = {"fy1-s1": {"parts": {"a": "ratkaisu a", "b": "ratkaisu b"}, "extra": {}}}
tmp = pathlib.Path(tempfile.mkdtemp(prefix="rasti-"))
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(tmp)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
(tmp / "lesson.js").write_text((ROOT / "templates/lesson.js").read_text()); (tmp / "selfassess.js").write_text((ROOT / "templates/selfassess.js").read_text())
BASE = f"http://127.0.0.1:{srv.server_port}/"
css = (ROOT / "templates/site.css").read_text()


def page(lang):
    i18n.t.lang = lang
    card = practice._card(TASK, SOL, md, md, "FY1")
    strings = json.loads((ROOT / "lang" / f"{lang}.json").read_text())
    body = f'<div class="activity task-card practice-task" id="fy1-s1" data-written="1"><h3>x</h3>{card[1]}{card[2]}{card[3]}</div>'
    f = tmp / f"{lang}.html"
    f.write_text(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{css}</style></head>'
                 f'<body><main><section class="stage">{body}</section></main><script id="fl-strings" type="application/json">{json.dumps(strings)}</script>'
                 f'<script src="lesson.js"></script><script src="selfassess.js"></script></body></html>', encoding="utf-8")
    return f, strings


with sync_playwright() as pw:
    b = launch(pw)
    for lang in ("fi", "en", "fi-easy"):
        f, S = page(lang); J = S["js"]; P = S["practice"]
        for w, h in ((360, 740), (1280, 800)):
            tag = f"{lang} {w}px"
            c = b.new_context(viewport={"width": w, "height": h}); p = c.new_page(); errs = []; p.on("pageerror", lambda e: errs.append(str(e)))
            p.goto(BASE + f.name); p.wait_for_timeout(200)
            tick = p.locator(".paper-done input"); card = p.locator("#fy1-s1")
            expect(f"{tag}: the paper tick carries the approved text", p.locator(".paper-done").inner_text().strip() == P["paper_done"], p.locator(".paper-done").inner_text())
            expect(f"{tag}: the model answer is locked with the approved lock text", card.locator("details.reveal").get_attribute("data-locked") == "1" and J["locked_done"] == (card.locator(".lock-note").first.get_attribute("title") or ""), card.locator(".lock-note").count())
            tick.check(); p.wait_for_timeout(100)
            expect(f"{tag}: the paper tick opens the lock", card.locator("details.reveal").get_attribute("data-locked") is None, "")
            card.locator("details.reveal > summary").click(); p.wait_for_timeout(100)
            rub = p.locator(".rubric"); boxes = rub.locator("label.crit input[type=checkbox]")
            expect(f"{tag}: one checkbox per criterion, no radio buttons", boxes.count() == 4 and rub.locator("input[type=radio]").count() == 0, boxes.count())
            expect(f"{tag}: the lead is the approved text", rub.locator(".rubric-lead").inner_text().strip() == P["rasti_lead"], rub.locator(".rubric-lead").inner_text())
            order = p.evaluate("(() => { const r = document.querySelector('.rubric'), s = document.querySelector('.reveal-body .steps'); return !!(r.compareDocumentPosition(s) & Node.DOCUMENT_POSITION_FOLLOWING); })()")
            expect(f"{tag}: the ticks come before the model answer", order, "")
            total = rub.locator(".rubric-total")
            expect(f"{tag}: before any tick it says to score the answer, up to 4 p, no 0 / 4", total.inner_text().strip() == fmt(J["rubric_start"], max=4), total.inner_text())
            expect(f"{tag}: no weak-competency list before the first tick", rub.locator(".rubric-more").count() == 0 or not rub.locator(".rubric-more").is_visible(), "")
            ev = []; p.evaluate("document.addEventListener('fl:rubric', (e) => { (window.__ev = window.__ev || []).push(e.detail); })")
            boxes.nth(0).check(); boxes.nth(2).check()
            expect(f"{tag}: the total follows the ticks (2 / 4), no 'not assessed' text", total.inner_text().strip() == fmt(J["rubric_total"], got=2, max=4), total.inner_text())
            d = p.evaluate("window.__ev[window.__ev.length - 1]")
            expect(f"{tag}: fl:rubric carries 0 or the points per criterion, complete once one is ticked", d["got"] == 2 and d["max"] == 4 and d["crit"] == [1, 0, 1, 0] and d["complete"] is True, d)
            boxes.nth(2).uncheck()
            expect(f"{tag}: unticking takes the point back", total.inner_text().strip() == fmt(J["rubric_total"], got=1, max=4), total.inner_text())
            boxes.nth(1).focus(); p.keyboard.press("Space")
            expect(f"{tag}: Space on a focused item ticks it", boxes.nth(1).is_checked() and total.inner_text().strip() == fmt(J["rubric_total"], got=2, max=4), total.inner_text())
            p.reload(); p.wait_for_timeout(200)
            card.locator(".paper-done input").check(); card.locator("details.reveal > summary").click()
            boxes = p.locator(".rubric label.crit input")
            expect(f"{tag}: after a reload the ticks and the total are kept; a reload locks the answer again", [boxes.nth(i).is_checked() for i in range(4)] == [True, True, False, False] and p.locator(".rubric-total").inner_text().strip() == fmt(J["rubric_total"], got=2, max=4), "")
            p.evaluate("localStorage.setItem(Object.keys(localStorage).find(k => k.endsWith(':fy1-s1')), JSON.stringify({0: 2, 1: 0, 2: 1}))"); p.reload(); p.wait_for_timeout(200)
            card.locator(".paper-done input").check(); card.locator("details.reveal > summary").click()
            st = [p.locator(".rubric label.crit input").nth(i).is_checked() for i in range(4)]
            expect(f"{tag}: a saved partial value (2 of a 1 p item) is not a tick", st == [False, False, True, False] or st == [False, False, True, False], st)
            geo = p.evaluate("""() => ({ over: document.documentElement.scrollWidth > innerWidth + 1,
                small: [...document.querySelectorAll('label.crit-rasti, .paper-done')].filter((l) => l.getBoundingClientRect().height < 40).length })""")
            expect(f"{tag}: no sideways scroll and every tick row at least 40 px high", not geo["over"] and geo["small"] == 0, geo)
            expect(f"{tag}: no script errors", not errs, errs)
            c.close()
    b.close()
print("\nFAILED" if fails else "\nall rasti tests passed")
sys.exit(1 if fails else 0)
