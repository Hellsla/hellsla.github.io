"""Tests of the prerequisite map (work queue 48; scripts/needs.py, reviews.py `prior-moved`, check_i18n.py). Usage: python scripts/test_needs.py

Golden cases for every error of `needs.check_rows` on a small invented curriculum, the registry and cards read from the files,
the whole present Pohjatiedot material as a graph (`--from-prior`: no error, no cycle, nothing forward inside a module, at most five),
the languages check, the coverage gate, and the hash and `prior-moved` rules of reviews.py. Nothing is written."""
import os, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import needs, reviews, courses

failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


def lessons(code, n, prereq=None):
    return [{"id": f"{code.lower()}-{i}", "title": f"{code} {i}", "prerequisites": (prereq or {}).get(i, [])} for i in range(1, n + 1)]


# a small invented curriculum: A1 (a1-1..a1-4, a1-3 needs a1-2, a1-2 needs a1-1) and B1 (b1-1..b1-3)
FAKE = {"A1": {"lessons": lessons("A1", 4, {2: ["a1-1"], 3: ["a1-2"], 4: ["a1-3"]})}, "B1": {"lessons": lessons("B1", 3, {2: ["b1-1"]})}}
CARDS = {"a1-x": "a1-1", "a1-y": "a1-2", "b1-x": "b1-1"}
MATH = {"vektorit": {"id": "vektorit"}, "potenssit": {"id": "potenssit"}}
needs.modules = lambda: FAKE
needs.cards = lambda: CARDS
needs.math_topics = lambda: MATH


def row(to, use="Käyttö."): return {"to": to, "use": use}


def errs_of(rows, strict=True): return needs.check_rows(rows, strict)[0]


def has(rows, text, strict=True):
    e = errs_of(rows, strict)
    return any(text in x for x in e), e


ok, e = has({"a1-3": [row("a1-2")]}, "")
expect("a good row passes", not errs_of({"a1-3": [row("a1-2"), row("card:a1-x"), row("math:vektorit")]}), errs_of({"a1-3": [row("a1-2"), row("card:a1-x"), row("math:vektorit")]}))
expect("check 2: a sixth prerequisite", has({"b1-3": [row(t) for t in ("math:vektorit", "math:potenssit", "b1-1", "b1-2", "card:b1-x", "a1-1")]}, "at most 5")[0])
expect("check 3: a missing chapter", has({"a1-3": [row("a1-9")]}, "no such chapter")[0])
expect("check 3: a missing card", has({"a1-3": [row("card:nope")]}, "no such card")[0])
expect("check 3: a missing topic", has({"a1-3": [row("math:nope")]}, "no such topic")[0])
expect("kind: a lower-secondary fact has no kind", has({"a1-3": [row("basic:potenssi")]}, "not prerequisites")[0])
expect("check 4: itself", has({"a1-3": [row("a1-3")]}, "itself")[0])
expect("check 4: its own card", has({"a1-2": [row("card:a1-y")]}, "itself")[0])
expect("check 1: an extra field", has({"a1-3": [{"to": "a1-2", "use": "x", "role": "y"}]}, "only")[0])
expect("check 1: an empty line, a line break, a long line", all(has({"a1-3": [row("a1-2", u)]}, "`use`")[0] for u in ("", "a\nb", "x" * 91)))
expect("check 1: a long line is no error in free text", not has({"a1-3": [row("a1-2", "x" * 200)]}, "characters", strict=False)[0])
expect("check 6: forward inside a module", has({"a1-2": [row("a1-3")]}, "not earlier")[0])
expect("check 6: forward by list order, not by id number", has({"a1-1": [row("a1-4")]}, "not earlier")[0])
expect("check 7: a reference between modules is allowed and listed", (lambda r: not r[0] and len(r[2]) == 1)(needs.check_rows({"b1-2": [row("a1-3")]})))
expect("check 5: a cycle between two modules", has({"a1-1": [row("b1-3")], "b1-3": [row("a1-1")]}, "a cycle")[0])
expect("check 5: a cycle through prerequisites", has({"a1-1": [row("b1-1")], "b1-1": [row("a1-4")]}, "a cycle")[0])
expect("check 8: a same-module target outside the closure", has({"b1-3": [row("b1-1")]}, "closure")[0])
expect("check 8: inside the closure is fine", not has({"a1-4": [row("a1-1")]}, "closure")[0])
expect("check 9: a target inside another's closure", any("closure" in w for w in needs.check_rows({"a1-4": [row("a1-3"), row("a1-1")]})[1]))
expect("check 10: a target twice", has({"a1-3": [row("a1-2"), row("a1-2")]}, "twice")[0])
expect("check 10: a card with its own chapter", has({"a1-3": [row("a1-2"), row("card:a1-y")]}, "both in the list")[0])
expect("a card reaches its chapter in the graph", needs.edges({"b1-3": [row("card:a1-x")]}, False) == {"b1-3": {"a1-1"}})
expect("a math target has no edge", needs.edges({"b1-3": [row("math:vektorit")]}, False) == {})
expect("find_cycle: none in a chain", needs.find_cycle({"a": {"b"}, "b": {"c"}}) is None)
expect("find_cycle: reports the loop", needs.find_cycle({"a": {"b"}, "b": {"a"}}) == ["a", "b", "a"])
expect("reverse: a chapter, by card too", needs.reverse({"b1-3": [row("card:a1-x")], "b1-2": [row("a1-1")]}, "a1-1") == ["b1-2", "b1-3"])
expect("unused registry topics", needs.unused_topics({"a1-3": [row("math:vektorit")]}) == ["potenssit"])

FAKE["A1"]["prior_ready"] = True
FAKE["A1"]["lessons"][0]["prior_none"] = "the first chapter"
FAKE["A1"]["lessons"][1]["prior"] = [row("a1-1")]
e14 = needs.check_modules()
expect("check 14: a ready module needs a list or a reason on every chapter", sorted(x.split(":")[0] for x in e14) == ["a1-3", "a1-4"], e14)
del FAKE["A1"]["prior_ready"]
FAKE["A1"]["lessons"][1]["prior"] = [row("a1-1", "Yksi.")]
expect("check 11: a translation with the Finnish targets", needs.lang_problems("a1-2", "en", {"prior": {"a1-1": "One."}}) == [])
expect("check 11: a missing translation", needs.lang_problems("a1-2", "en", {}) != [])
expect("check 11: an extra key", needs.lang_problems("a1-2", "en", {"prior": {"a1-1": "One.", "a1-9": "x"}}) != [])
expect("check 11: an empty line", needs.lang_problems("a1-2", "en", {"prior": {"a1-1": " "}}) != [])
expect("check 11: a translation of a chapter without a map is silent", needs.lang_problems("a1-1", "en", {}) == [])

# ---- the real files (the fakes are put back)
del needs.modules, needs.cards, needs.math_topics
import importlib; importlib.reload(needs)
topics = needs.math_topics()
expect("the registry holds the six approved topics with every language", sorted(topics) == ["logaritmi", "potenssit", "sinifunktio", "toisen-asteen-yhtalo", "trigonometria-suorakulmainen", "vektorit"]
       and all(all(t.get(k) for k in ("fi", "en", "fi-easy")) for t in topics.values()))
cm = needs.cards()
expect("cards: 600+ with a chapter that exists", len(cm) > 600 and all(l in needs.lesson_slots() for l in cm.values() if l), len(cm))
errs, warns, info, summary = needs.run_check(from_prior=True)
expect("the present Pohjatiedot of every chapter pass the graph checks (no error, no cycle, nothing forward inside a module, at most five)", not errs, errs[:5])
rows, dropped = needs.from_prior_rows()
expect("from-prior reads about 245 rows in all 114 chapters", len(rows) == 114 and 230 <= sum(map(len, rows.values())) <= 275, summary)
expect("from-prior: every cross-module reference points to a smaller module number", all(int(b[2:]) < int(a[2:]) for _, _, a, b in needs.cross_edges(rows)), [x for x in needs.cross_edges(rows) if int(x[3][2:]) >= int(x[2][2:])])
expect("the field itself is empty today and passes", needs.run_check()[0] == [], needs.run_check()[0])

# ---- reviews.py: the hash and `prior-moved`
class Src(reviews.Source):
    def __init__(self, files): self.files, self.sha = files, f"fake{id(files)}"
    def read(self, rel, binary=False): return self.files.get(rel)


folder = pathlib.Path(courses.ROOT / "content/fi/FY4/fy4-5")
cur = lambda rows: json.dumps({"FY4": {"lessons": [{"id": "fy4-5", "prior": rows}] if rows is not None else [{"id": "fy4-5"}]}})
inq = lambda prior: json.dumps({"prior": prior, "x": 1})
LINES = ["Newtonin toinen laki $\\Sigma\\overline{F} = m\\overline{a}$ luvusta *Newtonin toinen laki*", "Suorakulmaisen kolmion sini ja kosini"]
INQ = "content/fi/FY4/fy4-5/inquiry.json"
old = Src({INQ: inq(LINES), "curriculum.json": cur(None)})
new = Src({INQ: inq([]), "curriculum.json": cur([{"to": "card:fy4-newtonin-toinen-laki", "use": LINES[0]}, {"to": "math:trigonometria-suorakulmainen", "use": LINES[1]}])})
expect("hash: a chapter without a map has no prior entry", reviews.prior_of(old, "fy4-5") is None)
expect("hash: a chapter with a map has one", reviews.prior_of(new, "fy4-5") is not None)
a, b = reviews.prior_moved_view(INQ, old.read(INQ), new.read(INQ), folder, old, new)
expect("prior-moved: inquiry.json lines now words of the map are taken out of both sides", json.loads(a) == json.loads(b), (a, b))
pa, pb = reviews.prior_moved_view("prior:fy4-5.json", None, new.source("prior:fy4-5.json"), folder, old, new)
expect("prior-moved: map rows that are the old lines are taken out", json.loads(pb) == [] and json.loads(pa) == [], (pa, pb))
changed = Src({INQ: inq([]), "curriculum.json": cur([{"to": "card:fy4-newtonin-toinen-laki", "use": "Toinen sana."}, {"to": "math:trigonometria-suorakulmainen", "use": LINES[1]}])})
pa, pb = reviews.prior_moved_view("prior:fy4-5.json", None, changed.source("prior:fy4-5.json"), folder, old, changed)
expect("prior-moved: a new or changed line stays a change", [r["use"] for r in json.loads(pb)] == ["Toinen sana."], pb)
expect("prior-moved: a line moved with other words is not moved", reviews.prior_moved_view(INQ, old.read(INQ), changed.read(INQ), folder, old, changed) is not None
       and json.loads(reviews.prior_moved_view(INQ, old.read(INQ), changed.read(INQ), folder, old, changed)[0])["prior"] == [LINES[0]])
expect("prior-moved: nothing moved, no view", reviews.prior_moved_view(INQ, old.read(INQ), old.read(INQ), folder, old, old) is None)
expect("prior-moved needs no review", reviews.RULES["prior-moved"] == ("none", "none", "none") and "prior-moved" in reviews.WHY)
tr_old = Src({"content/en/FY4/fy4-5/inquiry.json": inq(["Line"]), "content/en/FY4/fy4-5/meta.json": json.dumps({"id": "fy4-5"})})
tr_new = Src({"content/en/FY4/fy4-5/inquiry.json": inq([]), "content/en/FY4/fy4-5/meta.json": json.dumps({"id": "fy4-5", "prior": {"card:x": "Line"}})})
en = pathlib.Path(courses.ROOT / "content/en/FY4/fy4-5")
va, vb = reviews.prior_moved_view("content/en/FY4/fy4-5/meta.json", tr_old.read("content/en/FY4/fy4-5/meta.json"), tr_new.read("content/en/FY4/fy4-5/meta.json"), en, tr_old, tr_new)
expect("prior-moved: a translation's line moved into meta.json prior", json.loads(vb) == {"id": "fy4-5"}, vb)
va, vb = reviews.prior_moved_view("content/en/FY4/fy4-5/inquiry.json", tr_old.read("content/en/FY4/fy4-5/inquiry.json"), tr_new.read("content/en/FY4/fy4-5/inquiry.json"), en, tr_old, tr_new)
expect("prior-moved: ... and out of the translation's inquiry.json", json.loads(va) == json.loads(vb), (va, vb))

# ---- the page, needs.json, checks 12 and 13 (PR 2)
needs.field_rows = lambda: {"fy4-5": [{"to": "card:fy4-newtonin-toinen-laki", "use": "Voimakuvio."}, {"to": "math:vektorit", "use": "Voimat ovat vektoreita."}, {"to": "fy4-4", "use": "Liike."}]}
pr = needs.page_rows("fy4-5")
expect("page rows: a card names its concept and links to its chapter (P8)", pr[0]["kind"] == "card" and pr[0]["name"] == "Newtonin toinen laki" and pr[0]["href"] == "fy4-4.html", pr[0])
expect("page rows: a mathematics row has the registry name and no link", pr[1]["name"] == "Vektorit" and pr[1]["href"] is None, pr[1])
expect("page rows: a chapter names its title before the colon", pr[2]["href"] == "fy4-4.html" and ":" not in pr[2]["name"], pr[2])
expect("page rows: a chapter without the field gives None (the old list is shown)", needs.page_rows("fy4-6") is None)
expect("page rows: the English card name", needs.page_row({"to": "card:fy4-paikka", "use": "x"}, "en")["name"] == "Position")
expect("needs.json: the direct rows of the chapters that have a field", list(needs.needs_json()) == ["fy4-5"] and len(needs.needs_json()["fy4-5"]) == 3)
expect("needs.json holds no student data: only the row fields", all(set(r) == {"to", "kind", "name", "href", "use"} for r in needs.needs_json()["fy4-5"]))
importlib.reload(needs)
li = '<li class="prior-row" data-page="fy4-4.html"><a class="prior-link" href="fy4-4.html">N</a><span class="prior-use">x</span></li>'
h, w, e = needs.fix_links(li, ".", lambda n: n == "fy4-4.html")
expect("check 12: a link to a built page stays", h == li and not w and not e)
h, w, e = needs.fix_links(li, ".", lambda n: False)
expect("check 12: a link to a page that is not built is taken out with a warning", 'prior-link' not in h and ">N<" in h and len(w) == 1 and not e, (h, w))
nolink = '<li class="prior-row" data-page="fy4-4.html"><span class="prior-name">N</span></li>'
expect("check 12: a built chapter shown without a link is an error", len(needs.fix_links(nolink, ".", lambda n: True)[2]) == 1)
import tempfile                                        # check 12 and the pages an earlier build left in preview/
with tempfile.TemporaryDirectory() as _d:
    pg = pathlib.Path(_d) / "a.html"; pg.write_text(nolink); left = {pg: pg.stat().st_mtime_ns}
    err = needs.fix_links(nolink, _d, lambda n: True)[2]
    expect("check 12: a page an earlier build left, not written again, does not stop the build", needs.fatal_errors(err, pg, left) == [])
    os.utime(pg, ns=(left[pg] + 1_000_000, left[pg] + 1_000_000))
    expect("check 12: the same page written again by this run stops it", needs.fatal_errors(err, pg, left) == err)
    expect("check 12: the site build (an empty folder at the start) stops on every page", needs.fatal_errors(err, pg, {}) == err)
expect("check 13: a target the base named that is gone is an error", needs.removed_targets({"a": [{"to": "fy4-4", "use": "x"}, {"to": "card:zz", "use": "x"}, {"to": "math:v", "use": "x"}]}, {"fy4-4"}) == ["card:zz"])
expect("check 13: nothing gone, nothing reported", needs.removed_targets({"a": [{"to": "fy4-4", "use": "x"}]}, {"fy4-4", "fy4-5"}) == [])
expect("check 13: the real head holds every chapter and card", "fy4-4" in needs.head_ids() and "card:fy4-paikka" in needs.head_ids())

# PR 3a: propose and migrate
expect("propose: a case ending still finds the concept", needs._stem("Kiihtyvyys") == "kiihtyvy" and "kiihtyvy" in "kiihtyvyyden".lower())
expect("propose: mathematics hits are counted", dict(needs.math_hits(r"$\\sin\\alpha$ ja $\\sqrt{2}$, sini")).get("trigonometria") == 2, needs.math_hits(r"$\\sin\\alpha$ sini"))
expect("propose: no mathematics, no hit", needs.math_hits("Pelkkää tekstiä.") == [])
CUR = '{\n  "A1": {\n    "lessons": [\n      {\n        "id": "a1-2",\n        "title": "T",\n        "prerequisites": [\n          "a1-1"\n        ],\n        "sim": true\n      },\n      {\n        "id": "a1-3",\n        "prerequisites": [],\n        "sim": true\n      }\n    ]\n  }\n}\n'
r2 = needs._insert_after_prerequisites(CUR, "a1-2", [row("a1-1", "Yksi.")])
expect("migrate: the field lands after prerequisites and the file stays valid JSON", r2 and json.loads(r2)["A1"]["lessons"][0]["prior"] == [row("a1-1", "Yksi.")] and json.loads(r2)["A1"]["lessons"][1] == json.loads(CUR)["A1"]["lessons"][1], r2)
r3 = needs._insert_after_prerequisites(CUR, "a1-3", [row("a1-1")])
expect("migrate: an empty prerequisites list on one line works", r3 and json.loads(r3)["A1"]["lessons"][1]["prior"] == [row("a1-1")], r3)
expect("migrate: a chapter that has the field, or none, is left alone", needs._insert_after_prerequisites(r2, "a1-2", [row("a1-1")]) is None and needs._insert_after_prerequisites(CUR, "a1-9", []) is None)

# 82.3b: a Pohjatiedot line finds its chapter when the chapter's title ends in a formula
import inquiry
for ref, title in (("Polttoaineet ja lämpöarvo", "Polttoaineet ja lämpöarvo $E = Hm$"), ("Teho", "Teho: $P = \\Delta E/\\Delta t$"),
                   ("Polttoaineet ja  lämpöarvo", "Polttoaineet ja lämpöarvo $E = Hm$"), ("Paine", "Paine")):
    expect(f"title: '{ref}' names '{title}'", inquiry.same_title(ref, title), inquiry.title_keys(title))
expect("title: a part of a title does not name it", not inquiry.same_title("Polttoaineet", "Polttoaineet ja lämpöarvo $E = Hm$"))
expect("title: a formula alone leaves no empty name", "" not in inquiry.title_keys("$E = Hm$"))

print(f"\n{len(failures)} failures" if failures else "\nall passed")
sys.exit(1 if failures else 0)
