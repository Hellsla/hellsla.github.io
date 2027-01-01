"""The revision link of a wrong multiple-choice item in the example exams (work queue 117.6, KOE-10). Usage: python scripts/test_koe_kertaus.py
scripts/koe_kertaus.json names, per exam task and part, the chapter the item is revised in; the page shows it under the item only
when the chosen option is wrong and the solution has been opened. The browser part renders the real FY1 exam with templates/selfassess.js."""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, practice

ROOT = courses.ROOT
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


mapping = json.loads(practice.KERTAUS.read_text()) if practice.KERTAUS.is_file() else {}
items = {}
for f in sorted(ROOT.glob("content/fi/[FK][YE]*/koe/tasks.json")):
    code = f.parts[-3]
    for t in json.loads(f.read_text())["tasks"]:
        for p in t["parts"]:
            if p["kind"] == "choice": items[(t["id"], p["id"])] = code
have = {(t, p) for t, parts in mapping.items() for p in parts}
expect("every multiple-choice item of every example exam has a chapter", set(items) <= have, sorted(set(items) - have)[:10])
expect("the table names no item that is not in an exam", have <= set(items), sorted(have - set(items))[:10])
bad = [(t, p, mapping[t][p]) for (t, p), code in items.items() if p in mapping.get(t, {})
       and (courses.course_of(mapping[t][p]) != code or not (ROOT / "content/fi" / code / mapping[t][p] / "meta.json").is_file())]
expect("every chapter is a chapter of the exam's own course", not bad, bad[:10])

langs = [d.name for d in sorted((ROOT / "content").iterdir()) if any(d.glob("FY*/koe/tasks.json"))]
expect("the exams are in Finnish, English and Selkeä suomi", {"fi", "en", "fi-easy"} <= set(langs), langs)
missing = sorted({(lang, lid) for lang in langs for t, parts in mapping.items() for lid in parts.values()
                  if (ROOT / "content" / lang / courses.course_of(t.split("-")[0] + "-1") / "koe/tasks.json").is_file()
                  and not (ROOT / "content" / lang / courses.course_of(lid) / lid / "meta.json").is_file()})
expect("every linked chapter exists in every language that has that exam", not missing, missing[:10])
i18n.set_lang("fi")
body, _ = practice.render_exam("FY1/koe", "fi", lambda s: f"<p>{s}</p>", lambda s: f"<p>{s}</p>")
expect("the exam page holds one hidden link per item", len(re.findall(r'<p class="mc-more" hidden>[^<]*<a href="fy1-\d+\.html">', body)) == 10,
       re.findall(r'<p class="mc-more"[^>]*>.{0,80}', body)[:3])

from playwright.sync_api import sync_playwright
from _browser import launch
strings = json.dumps({"js": json.loads((ROOT / "lang/fi.json").read_text())["js"]}, ensure_ascii=False)
page_html = (f'<!doctype html><meta charset="utf-8"><body>{body}<script type="application/json" id="fl-strings">{strings}</script>'
             f'<script>{(ROOT / "templates/selfassess.js").read_text()}</script></body>')
page_html = f'<style>{(ROOT / "templates/site.css").read_text()}</style>' + page_html
with sync_playwright() as pw:
    browser = launch(pw); page = browser.new_page()
    page.route("**/*", lambda r: r.fulfill(status=200, content_type="text/html", body=page_html))
    page.goto("http://koe.test/FY1-koe.html")
    card = page.locator("#fy1-k1"); more = card.locator(".mc-more")
    shown = lambda: [more.nth(i).is_visible() for i in range(more.count())]
    right = lambda name: int(card.locator(f'ul.mc[data-id="{name}"]').get_attribute("data-correct"))
    pick = lambda name, i: card.locator(f'ul.mc[data-id="{name}"] input[value="{i}"]').check()
    pick("fy1-k1-a", right("fy1-k1-a")); pick("fy1-k1-b", (right("fy1-k1-b") + 1) % 4)
    expect("nothing shows before the solution is opened", shown() == [False] * 10, shown())
    card.locator("details.reveal > summary").click(); page.wait_for_timeout(100)
    expect("only the wrong item shows its link (right and unanswered items none)", shown() == [False, True] + [False] * 8, shown())
    for w in (360, 1280):   # the line stands in the part's text column, not in the narrow letter column of the grid
        page.set_viewport_size({"width": w, "height": 800})
        got_w, list_w = more.nth(1).bounding_box()["width"], card.locator('ul.mc[data-id="fy1-k1-b"]').bounding_box()["width"]
        expect(f"the link line is as wide as the options at {w} px", got_w >= list_w - 2, (got_w, list_w))
    pick("fy1-k1-b", right("fy1-k1-b")); page.wait_for_timeout(100)
    expect("correcting the answer takes the link away", shown() == [False] * 10, shown())
    pick("fy1-k1-c", (right("fy1-k1-c") + 1) % 4); page.reload(); card.locator("details.reveal > summary").click(); page.wait_for_timeout(100)
    expect("a saved wrong answer shows its link again", shown()[2] and sum(shown()) == 1, shown())
    keys = page.evaluate("Object.keys(localStorage).sort()")
    expect("nothing new is stored: only the choice keys", keys == ["fl:FY1-koe.html:fy1-k1-a", "fl:FY1-koe.html:fy1-k1-b", "fl:FY1-koe.html:fy1-k1-c"], keys)
    browser.close()
print(f"\n{'FAILED: ' + ', '.join(failures) if failures else 'all exam revision link tests passed'}")
sys.exit(1 if failures else 0)
