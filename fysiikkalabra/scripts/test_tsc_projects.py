"""TSC Mission Projects (work queue 75.S3), without a browser: twelve project cards in four missions A-D, each with its picture on the card;
the comparison table is taken from the cards (one row per card, no data of its own); the filter is radio buttons (works without script);
nothing is stored or tracked; no invented figures (duration, difficulty, result) in the table.

  python scripts/test_tsc_projects.py"""
import copy, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot

fails = 0
def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: fails += 1

J = "transatlantic"; PAGE = "transatlantic-mission-projects.html"
d = jaksot.load(J)
page = next(p for p in d["pages"] if p["file"] == PAGE)
miss = [b for b in page["blocks"] if b["type"] == "kortit" and b.get("mission")]
cards = [(b["mission"], c) for b in miss for c in b["cards"]]
html = jaksot.page_body(J, d, PAGE)

expect("four missions A-D, in order", [b["mission"] for b in miss] == list("abcd"), [b["mission"] for b in miss])
expect("twelve project cards, three in each mission", len(cards) == 12 and all(len(b["cards"]) == 3 for b in miss))
expect("every card has a picture (file and text alternative) that is a file of kuvat/", all(c.get("image", {}).get("file") and c["image"].get("alt") and (jaksot.DIR / J / jaksot.PICS / c["image"]["file"]).is_file() for _, c in cards))
expect("the page validates", jaksot.validate_pages(J) == [], jaksot.validate_pages(J))
expect("each card shows its picture inside the card, with the text alternative", html.count('class="kr-card-fig"') == 12 and html.count('role="img" aria-label=') >= 12)
expect("each card has an anchor (proj-a1 ...) the table links to", all(f'id="proj-{c["title"].split()[0].lower()}"' in html and f'href="#proj-{c["title"].split()[0].lower()}"' in html for _, c in cards))
built = [(p["file"], jaksot.page_body(J, d, p["file"])) for p in d["pages"] if p.get("title")]
labels = [(f, x) for f, h in built for x in re.findall(r'data-label="([^"]*)"', h) if "$" in x or "\\" in x]
expect("no table card label holds raw LaTeX on any page of the unit", len(built) > 10 and not labels, (len(built), labels[:3]))
rows = re.findall(r'<tr data-mission="([a-d])"><th scope="row"><a href="#(proj-[a-d]\d)">([^<]*)</a></th><td data-label="[^"]*">([^<]*)</td><td data-label="[^"]*">([^<]*)</td></tr>', html)
expect("the table has one row per card, in the cards' order, with the project's own title", [(m, t) for m, _, t, _, _ in rows] == [(m, jaksot.esc(c["title"])) for m, c in cards], rows)
expect("each row's question is the first sentence of the card's own text (nothing written twice)", all(q == jaksot.esc(jaksot._first_sentence(c["text"])) for (_, _, _, _, q), (_, c) in zip(rows, cards)))
expect("the filter is radio buttons: all + four missions, 'all' chosen, no script needed", html.count('type="radio" name="kr-mission"') == 5 and 'id="kf-all" value="all" checked' in html and 'onclick' not in html)
expect("the filter's labels name every mission", all(f'for="kf-{m}"' in html for m in "abcd"))
expect("a picture of a mission is hidden with it (the habitat figure belongs to A)", 'data-mission="a"' in html and all(x.get("mission") == "a" for x in page["blocks"] if x.get("id") == "fig-habitat"))
low = html.lower()
expect("nothing stored or tracked: no form, input of text, storage or network call", "<form" not in low and 'type="text"' not in low and "localstorage" not in pathlib.Path(jaksot.ROOT / "templates" / "projektit.js").read_text().lower() and "fetch(" not in pathlib.Path(jaksot.ROOT / "templates" / "projektit.js").read_text())
_pb = next(b for b in page["blocks"] if b["type"] == "projektit")
expect("a duration, level and result column is never invented: it exists only as the page's own six-name head, and the page then says the values are proposed", len(_pb["head"]) == 3 or (len(_pb["head"]) == 6 and all("proposed" in h.lower() for h in _pb["head"][3:]) and "proposed" in _pb.get("note", "").lower()), _pb["head"])
_six = copy.deepcopy(d); _pg6 = next(p for p in _six["pages"] if p["file"] == PAGE); _pb6 = next(b for b in _pg6["blocks"] if b["type"] == "projektit")
_pb6["head"] = ["Project", "Mission", "Question", "Duration", "Level", "Result"]; _pb6["note"] = "N"
for _b in _pg6["blocks"]:
    if _b["type"] == "kortit" and _b.get("mission"):
        for _i, _c in enumerate(_b["cards"]): _c.update(duration=f"{_i+1} h", level="easy", result="a poster")
expect("six columns: the extra cells come from the cards and the note stands under the table", (lambda h: h.count("<td data-label=\"Duration\">") == 12 and 'data-label="Result">a poster</td>' in h and '<p class="kr-table-note">N</p>' in h)(jaksot._projects(_six, next(b for b in _pg6["blocks"] if b["type"] == "projektit"))))
expect("no money, prize or promise wording in the page", not re.search(r"€|\bEUR\b|guarantee|prize", jaksot.json.dumps(page)))

# derivation: a card's text changed in a copy changes its table row, nothing else
c2 = copy.deepcopy(d); p2 = next(p for p in c2["pages"] if p["file"] == PAGE)
p2["blocks"][next(i for i, b in enumerate(p2["blocks"]) if b.get("mission") == "b" and b["type"] == "kortit")]["cards"][0]["text"] = "Does it change? More text."
h2 = jaksot.page_body(J, c2, PAGE)
expect("changing a card changes its row's question", h2.count("Does it change?</td>") == 1, h2.count("Does it change?"))
print("\nfailures:", fails); sys.exit(1 if fails else 0)
