"""TSC Mission Control (work queue 75.C1): the hero, its three counted figures, the four cards, the two workshops and the order of the page.

  - the hero comes first, its photo loads at once (no lazy, high priority) and every other picture of the page is lazy
  - the figures 16 / 12 / 2 are counted from lessons/, the project cards and the workshop cards, never written; adding a lesson card changes them
  - the order: hero, Explore (Flight Plan, Mission Projects, Book Club, Mission Log), two workshops, then the rest
  - every link of the page points to a page of the unit; nothing stored, sent or promised (no money, no script)

  python scripts/test_tsc_missioncontrol.py"""
import copy, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot

fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: fails += 1

J = "transatlantic"; PAGE = "TSC.html"
d = jaksot.load(J)
CTX = {"head": "<header class=\"kr-head\"></header>"}
html = jaksot.page_body(J, d, PAGE, ctx=CTX)
files = {p["file"] for p in d["pages"]}

expect("the page validates", jaksot.validate_pages(J) == [], jaksot.validate_pages(J))
first = re.search(r'<section class="kr-hero"', html)
expect("the hero is the first block, after the menu", first and html.index('class="kr-hero"') < html.index('id="explore"') and 'kr-nav' in html[:first.start()])
imgs = re.findall(r"<img [^>]*>", html)
hero_img = re.search(r'<section class="kr-hero".*?</section>', html, re.S).group(0)
hi = re.findall(r"<img [^>]*>", hero_img)
expect("the hero photo loads at once: high priority, not lazy", len(hi) == 1 and 'fetchpriority="high"' in hi[0] and "lazy" not in hi[0] and 'width="' in hi[0] and 'height="' in hi[0], hi)
rest = [i for i in imgs if i not in hi]
expect("every other photo is lazy", rest and all('loading="lazy"' in i for i in rest), rest)
expect("the hero photo has alt text, a caption and its source", re.search(r'<img [^>]*alt="[^"]{20,}"', hero_img) and "<figcaption>" in hero_img and "Source and licence" in hero_img)
nums = re.findall(r"<li><strong>(\d+)</strong> <span>([^<]+)</span></li>", hero_img)
expect("the figures are 16 lessons, 12 projects, 2 workshops", nums == [("16", "lessons"), ("12", "projects"), ("2", "workshops")], nums)
c = copy.deepcopy(d)
ws = next(b for b in c["pages"][0]["blocks"] if b.get("id") == "workshops"); ws["cards"].append({"title": "Extra", "text": "x"})
expect("the figures are counted: a third workshop card makes it 3", "<strong>3</strong>" in jaksot.page_body(J, c, PAGE, ctx=CTX))
cards = re.search(r'id="explore".*?</section>', html, re.S).group(0)
expect("the four cards are Flight Plan, Mission Projects, Book Club, Mission Log, in that order",
       re.findall(r'<span class="kr-card-t">([^<]+)</span>', cards) == ["Flight Plan", "Mission Projects", "Book Club", "Mission Log"])
expect("two workshops follow", len(re.findall(r"<li", re.search(r'id="workshops".*?</section>', html, re.S).group(0))) == 2 and html.index('id="explore"') < html.index('id="workshops"') < html.index('id="create"'))
links = [h for h in re.findall(r'<a href="([^"#]+)', html) if not h.startswith("http")]
expect("every internal link points to a page of the unit", all(h in files or h == PAGE for h in links), [h for h in links if h not in files])
expect("nothing stored, sent or promised: no form, script, storage or money", not re.search(r"<form|<input|<script|localstorage|€|\bEUR\b|\$\d", html.lower()))
print("\n" + ("all TSC Mission Control tests passed" if not fails else f"{fails} FAILED"))
sys.exit(1 if fails else 0)
