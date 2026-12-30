"""TSC Mission Log (work queue 75.S4), without a browser: a printable list with an entry for each open lesson (or for the entries a block names),
the lessons' own wrap-up questions, ruled boxes to write in, and the "Add this to your Mission Log" row of a lesson page. Nothing is stored,
sent or tracked: no form, input, script, storage or network call.

  python scripts/test_tsc_missionlog.py"""
import copy, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot

fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: fails += 1

J = "transatlantic"; PAGE = "transatlantic-mission-log.html"
d = jaksot.load(J); L = jaksot.lessons(d)
live = sorted(n for n, v in L.items() if v["status"] == "live")
b = jaksot.log_block(d)
html = jaksot.page_body(J, d, PAGE)
low = html.lower()

expect("the Mission Log page exists, is in the menu and validates", jaksot.log_file(d) == PAGE and 'href="transatlantic-mission-log.html"' in jaksot.menu(d, "TSC.html") and jaksot.validate_pages(J) == [], jaksot.validate_pages(J))
ents = re.findall(r'<li class="ml-entry" id="([^"]+)">', html)
expect("one entry for each open lesson, in order, derived from lessons/", ents == [f"log-{n}" for n in live], ents)
expect("each entry has the four boxes to write in, named by the block", html.count('class="ml-box ') == 4 * len(live) and all(f'<p class="ml-label">{jaksot.esc(f)}</p>' in html for f in b["fields"]))
expect("the boxes are empty and hidden from assistive technology (they are paper, not form fields)", all(re.fullmatch(r'<div class="ml-box ml-box-\d" aria-hidden="true"></div>', m) for m in re.findall(r'<div class="ml-box [^>]*>.*?</div>', html)))
expect("each entry shows the questions its lesson's wrap-up asks (the same text, written once)", all(jaksot.esc(q) in html for n in live for q in jaksot.log_prompts(d, n)) and all(jaksot.log_prompts(d, n) for n in live))
expect("each entry links its lesson", all(f'<a href="transatlantic-lesson-{n}.html">' in html for n in live))
expect("nothing stored or sent: no form, input, textarea, script, storage or network call", not re.search(r"<form|<input|<textarea|<script|contenteditable|localstorage|sessionstorage|fetch\(|indexeddb", low))
expect("no names, money or promises in the page", not re.search(r"€|\bEUR\b|guarantee|prize|credit points", jaksot.json.dumps(next(p for p in d["pages"] if p["file"] == PAGE))))
css = (jaksot.ROOT / "templates" / "site.css").read_text()
expect("the print rules: A4 on a named page, entries kept whole, the way back and the note not printed", "@page mission-log{size:A4" in css and "page:mission-log" in css and re.search(r"@media print\{[^@]*\.ml-entry\{[^}]*break-inside:avoid", css) is not None and ".ml-note{display:none}" in css)
expect("the named page covers the whole Mission Log page (a change of named page would put the footer on a sheet of its own)", "body:has(.ml){page:mission-log}" in css)
expect("the Mission Log row of a lesson page is no wider than the reading column", re.search(r"\n\.ml-add\{max-width:44rem;", css) is not None)

# the row of a lesson page
p5 = next(p for p in d["pages"] if p["file"] == "transatlantic-lesson-5.html")
c = copy.deepcopy(d); p5c = next(p for p in c["pages"] if p["file"] == "transatlantic-lesson-5.html")
p5c["blocks"].append({"type": "lokirivi", "id": "log-add", "text": "Your test log and one sentence about the hardest fault."}); p5c["stages"][-1]["blocks"].append("log-add")
row = jaksot.page_body(J, c, "transatlantic-lesson-5.html")
m = re.search(r'<aside class="ml-add" id="log-add" aria-label="Add this to your Mission Log">.*?</aside>', row, re.S)
expect("the 'Add this to your Mission Log' row says what to write down and links the entry of this lesson", m and "Your test log" in m.group(0) and 'href="transatlantic-mission-log.html#log-5"' in m.group(0), m and m.group(0))
expect("the row is a label, a sentence and a link (no input)", m and "<input" not in m.group(0) and m.group(0).count("<a ") == 1)
_read = jaksot.read
def errors(x):
    """validate_pages for a changed copy of the unit"""
    jaksot.read = lambda f: x if pathlib.Path(f) == jaksot.source(J) else _read(f)
    try: return jaksot.validate_pages(J)
    finally: jaksot.read = _read
expect("the copy with the row validates", errors(c) == [], errors(c))
bad = copy.deepcopy(c); next(x for x in next(p for p in bad["pages"] if p["file"] == "transatlantic-lesson-5.html")["blocks"] if x["type"] == "lokirivi")["text"] = ""
expect("a row without text does not validate", any("text is what to write down" in e for e in errors(bad)))
bad = copy.deepcopy(c); bad["pages"][0]["blocks"].append({"type": "lokirivi", "id": "log-add", "text": "x"})
expect("a row on a page that is not a lesson does not validate", any("belongs on a lesson page" in e for e in errors(bad)))
bad = copy.deepcopy(c); next(p for p in bad["pages"] if p["file"] == PAGE)["blocks"].pop()
expect("a row without a Mission Log to point to does not validate", any("no Mission Log" in e for e in errors(bad)))

# a block that names its entries (the milestones of 75.C3): the entries are those, each lesson in one, the row links the entry that holds the lesson
m = copy.deepcopy(c); mb = next(x for p in m["pages"] for x in p["blocks"] if x["type"] == "logi")
mb["milestones"] = [{"id": "ms-1", "title": "Start", "lessons": [1, 5]}, {"id": "ms-2", "title": "Build", "lessons": [6, 16]}]
mh = jaksot.page_body(J, m, PAGE)
expect("named entries replace the lesson-by-lesson ones; the questions of each of their lessons are in the entry", re.findall(r'<li class="ml-entry" id="([^"]+)">', mh) == ["ms-1", "ms-2"] and all(jaksot.esc(q) in mh for n in (1, 5, 16) for q in jaksot.log_prompts(d, n)))
expect("the row links the entry that holds its lesson", 'href="transatlantic-mission-log.html#ms-1"' in jaksot.page_body(J, m, "transatlantic-lesson-5.html"))
expect("named entries validate", errors(m) == [], errors(m))
for name, ms in (("a lesson in two entries", [{"id": "a", "title": "A", "lessons": [1, 5]}, {"id": "b", "title": "B", "lessons": [5, 16]}]),
                 ("a lesson that does not exist", [{"id": "a", "title": "A", "lessons": [1, 17]}]),
                 ("a row for a lesson that is in no entry", [{"id": "a", "title": "A", "lessons": [1, 4]}])):
    bad = copy.deepcopy(m); next(x for p in bad["pages"] for x in p["blocks"] if x["type"] == "logi")["milestones"] = ms
    expect(f"{name} does not validate", errors(bad) != [], errors(bad))
# opening or closing a lesson changes the log and nothing else
pl = copy.deepcopy(d); next(p for p in pl["pages"] if p["file"] == "transatlantic-lesson-3.html")["status"] = "planned"
ph = jaksot.page_body(J, pl, PAGE)
expect("a lesson that is planned has no entry yet", 'id="log-3"' not in ph and 'id="log-2"' in ph and 'id="log-4"' in ph)

print("\nfailures:", fails); sys.exit(1 if fails else 0)
