"""TSC Flight Plan (work queue 75.S2): lessons/ is the one source of which lessons exist and whether they are open; the Flight Plan
cards, the track, the menu, the phase-and-number line and the previous/next row are derived from it and never written by hand.

  - the source: lessons(d) is exactly the page files of lessons/, planned ones are those whose file says "status": "planned"; no card
    of jakso.json has a hand-written href to a lesson; the phases cover the lessons once each
  - the derivation: flipping one lesson's status in a copy of the data changes its card, the pager around it and nothing else
  - the pages: every lesson that is live is linked from the Flight Plan once, a planned one never; nav, cards and previous/next point only to
    pages that are built, and anchors (#phase-N) exist; the menu names Mission Control, Flight Plan, Mission Projects, Book Club only
  - nothing stored, tracked or promised on the track or the pager

  python scripts/test_tsc_flightplan.py"""
import copy, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot

fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: fails += 1

J = "transatlantic"
d = jaksot.load(J)
files = {int(m.group(1)): p for p in (jaksot.DIR / J / jaksot.LESSONS).glob("lesson-*.json") if (m := jaksot.LESSON_RE.fullmatch(p.name))}
L = jaksot.lessons(d)
planned = {n for n, v in L.items() if v["status"] == "planned"}
live = {n for n, v in L.items() if v["status"] == "live"}

expect("the lessons are exactly the page files of lessons/", set(L) == set(files) and len(files) == 16, (sorted(L), sorted(files)))
expect("a lesson's state comes from its own file: live unless it says planned", all(L[n]["status"] == json.loads(p.read_text()).get("status", "live") for n, p in files.items()))
expect("all 16 lessons are live (lesson 2 included; a planned one would say so in its own file)", live == set(range(1, 17)) and not planned, (sorted(live), sorted(planned)))
expect("every lesson belongs to a phase, from the Flight Plan block only", all(v["phase"] for v in L.values()) and jaksot.validate_pages(J) == [], jaksot.validate_pages(J))
hand = [(b.get("id"), c.get("href")) for p in d["pages"] if jaksot.lesson_number(p["file"]) is None for b in p["blocks"] for c in (b.get("cards") or []) if re.search(r"-lesson-\d+\.html", c.get("href") or "")]
expect("no card of jakso.json has a hand-written link to a lesson (cards name the lesson number, the link comes from lessons/)", not hand, hand)

# derivation: flip lesson 5 in a copy
def flipped(n, status):
    c = copy.deepcopy(d)
    for p in c["pages"]:
        if jaksot.lesson_number(p["file"]) == n: p["status"] = status
    return c
base_track = jaksot._track(d, jaksot.track_block(d))
c5 = flipped(5, "planned"); t5 = jaksot._track(c5, jaksot.track_block(c5))
expect("lesson 5 planned: its card has no link and says Planned, the others are as before", "transatlantic-lesson-5.html" not in t5 and t5.count('fp-planned') == 1 and t5.count('href="transatlantic-lesson-') == base_track.count('href="transatlantic-lesson-') - 1)
expect("lesson 5 planned: the pager of lesson 4 and 6 skip it", jaksot.live_neighbours(c5, 4)[1]["n"] == 6 and jaksot.live_neighbours(c5, 6)[0]["n"] == 4)
expect("lesson 2 is linked from the Flight Plan and lesson 1's next is lesson 2", 'href="transatlantic-lesson-2.html"' in base_track and jaksot.live_neighbours(d, 1)[1]["n"] == 2)
expect("previous/next chain: 1 has no previous, 16 no next, 2 follows 1 and 3 follows 2", jaksot.live_neighbours(d, 1)[0] is None and jaksot.live_neighbours(d, 16)[1] is None and jaksot.live_neighbours(d, 1)[1]["n"] == 2 and jaksot.live_neighbours(d, 3)[0]["n"] == 2)
bad = copy.deepcopy(d); bad["pages"][1]["blocks"][0]["phases"][1]["lessons"] = [7, 9]
expect("a gap between phases is an error", any("do not follow" in e for e in jaksot._track_problems(bad, jaksot.track_block(bad), "t")))
bad2 = copy.deepcopy(d); bad2["pages"] = [p for p in bad2["pages"] if jaksot.lesson_number(p["file"]) != 16]
expect("a phase that names a lesson with no file is an error", any("cover lessons" in e for e in jaksot._track_problems(bad2, jaksot.track_block(bad2), "t")))

# the pages
pages = {f: (t, b) for f, t, _l, b in jaksot.pages(J, ctx={"head": "<h1>head</h1>"})}
exist = set(pages)
anchors = {f: set(re.findall(r'\bid="([^"]+)"', b)) for f, (t, b) in pages.items()}
dead = []
for f, (t, b) in pages.items():
    for h in re.findall(r'<a [^>]*href="([^"]*)"', b):
        if h.startswith(("https://", "http://", "mailto:")): continue
        name, _, frag = h.partition("#")
        if (name and name not in exist) or (frag and frag not in anchors.get(name or f, set())): dead.append((f, h))
expect("no dead link on a TSC page: every internal href is a built page and every #anchor is on it", not dead, dead[:5])
fp = jaksot.track_file(d)
track_links = re.findall(r'<li class="fp-card"><a href="([^"]+)"', pages[fp][1])
expect("the Flight Plan links every live lesson once and no planned one", sorted(track_links) == sorted(L[n]["file"] for n in live), track_links)
expect("the Flight Plan has no planned card while every lesson is live", pages[fp][1].count('fp-card fp-planned') == 0 and "fp-card-state" not in pages[fp][1])
card = re.search(r'<li class="fp-card"><a href="[^"]+">(.*?)</a></li>', pages[fp][1]).group(1)
expect("an open lesson card has the number, title and question and no state chip; a planned one has the chip", all(c in card for c in ("fp-card-n", "fp-card-t", "fp-card-q")) and "fp-card-state" not in card and "Lesson 1" in card and t5.count("fp-card-state") == 1)
expect("the Mission Control cards link lessons 1 and 2, from lessons/", all(f'transatlantic-lesson-{n}.html' in pages["TSC.html"][1] for n in (1, 2)))
c9 = flipped(2, "planned"); tc = jaksot._block(J, c9, next(b for b in c9["pages"][0]["blocks"] if b.get("id") == "next"), "fi")
expect("a Mission Control card of a planned lesson has no link", 'transatlantic-lesson-2.html' not in tc and 'transatlantic-lesson-1.html' in tc)
menu_names = {f: re.findall(r'<nav class="ahjo-nav kr-nav"[^>]*><ul>(.*?)</ul>', b, re.S) for f, (t, b) in pages.items()}
want = ["Mission Control", "Flight Plan", "Mission Projects", "Book Club"]
expect("the menu of every TSC page is Mission Control, Flight Plan, Mission Projects, Book Club (Mission Log joins when its page exists)",
       all(len(m) == 1 and re.findall(r">([^<]+)</a>", m[0]) == want for m in menu_names.values()), {f: m for f, m in menu_names.items() if not (len(m) == 1 and re.findall(r">([^<]+)</a>", m[0]) == want)})
expect("on a lesson page the menu marks the Flight Plan as the page it belongs to", all(re.search(r'<a href="transatlantic-flight-plan.html" aria-current="true">', pages[L[n]["file"]][1]) for n in L))
expect("every lesson page says its phase and number", all(re.search(rf'<p class="fp-where">Phase (I|II|III|IV) · [^<]+ · Lesson {n} of 16</p>', pages[L[n]["file"]][1]) for n in L))
pg = {n: re.search(r'<nav class="fp-pager".*?</nav>', pages[L[n]["file"]][1], re.S) for n in L}
expect("every lesson page has a pager with the way back to the Flight Plan", all(pg[n] and 'class="fp-pager-up" href="transatlantic-flight-plan.html"' in pg[n].group(0) for n in L))
def pager_targets(n): return re.findall(r'<a rel="(prev|next)"[^>]*href="([^"]+)"', pg[n].group(0))
sane = all(dict(pager_targets(n)).get("prev") == (L[p["n"]]["file"] if (p := jaksot.live_neighbours(d, n)[0]) else None) and dict(pager_targets(n)).get("next") == (L[q["n"]]["file"] if (q := jaksot.live_neighbours(d, n)[1]) else None) for n in L)
expect("the pager of every lesson page goes to the live neighbours only (never to a planned lesson)", sane)
expect("the pager runs through lesson 2: 1 -> 2 -> 3", dict(pager_targets(1)).get("next") == "transatlantic-lesson-2.html" and dict(pager_targets(2)).get("prev") == "transatlantic-lesson-1.html" and dict(pager_targets(2)).get("next") == "transatlantic-lesson-3.html")
track_html = "".join(pages[fp][1] + "".join(pg[n].group(0) for n in L))
expect("the track and pager have no script, form, storage or tracking", not re.search(r"<script|<form|<input|localStorage|analytics|gtag", track_html))

print("\n" + ("all TSC flight plan tests passed" if not fails else f"{fails} FAILED"))
sys.exit(1 if fails else 0)
