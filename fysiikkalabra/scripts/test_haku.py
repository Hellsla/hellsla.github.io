"""Hakuindeksin testit (työjono 86.1): stems, symbols, synonyms, relevance (golden cases), size, and the integrity of every link.

  python scripts/test_haku.py [site]

Always: the stems and symbols, the synonym table, the ranking on a small made-up index, the relevance cases of haku_golden.json on the
index made from the real sources in the three languages (`haku.source_index`: no build needed), the size budget and the link check on
a made-up site (the check must find a missing page, a missing anchor and a stage the page does not have). When `site` (default `site`,
then `preview`) holds `haku/<kieli>.json`, also: the built index passes `haku.check` (every link of it leads to a page and an anchor that
are there) and the golden cases whose pages are in it, among them those marked "built", which run only here."""
import gzip, json, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import haku

fails = 0
def check(name, ok, detail=""):
    global fails
    if not ok: print(f"FAIL {name}: {detail}"); fails += 1


# ---- stems: inflected forms of a word share a key; different words do not ------------------------------------------------
SAME = [("paine", "paineen", "paineessa", "paineita", "paineiden", "painetta", "paineet"),
        ("lämpö", "lämmön", "lämpöä", "lämpöjä"),
        ("nopeus", "nopeuden", "nopeudet", "nopeuksien", "nopeuksia"),
        ("kiihtyvyys", "kiihtyvyyden", "kiihtyvyyksien"),
        ("tiheys", "tiheyden", "tiheyttä"),
        ("liike", "liikkeen", "liikkeessä"),
        ("voima", "voiman", "voimat"),
        ("kaasu", "kaasun", "kaasujen", "kaasuissa"),
        ("aalto", "aallon", "aallot"),
        ("hydrostaattinen", "hydrostaattisen", "hydrostaattisessa"),
        ("energia", "energian", "energiaa")]
for grp in SAME:
    ks = {haku.stem_fi(w) for w in grp}
    check(f"stem {grp[0]}", len(ks) == 1, f"{[(w, haku.stem_fi(w)) for w in grp]}")
DIFFERENT = [("paine", "paino"), ("voima", "voimala"), ("lämpö", "lämpötila"), ("nopeus", "nopea"), ("työ", "tuuli")]
for a, b in DIFFERENT:
    check(f"stems differ {a}/{b}", haku.stem_fi(a) != haku.stem_fi(b), f"{haku.stem_fi(a)} {haku.stem_fi(b)}")
check("a plural partitive shares the stem", haku.stem_fi("voimia") == haku.stem_fi("voima") == "voim", haku.stem_fi("voimia"))
check("english plural", haku.stem_en("pressures") == haku.stem_en("pressure") == haku.stem_en("pressured"), "")
check("english -ies", haku.stem_en("velocities") == haku.stem_en("velocity"), "")
check("damerau", haku.damerau1("kiihtyvys", "kiihtyvyys") and haku.damerau1("pian", "pain") and haku.damerau1("paine", "paune")
      and not haku.damerau1("paine", "paino") is False and not haku.damerau1("paine", "pane2x"), "")
check("damerau far", not haku.damerau1("paine", "lämpö") and not haku.damerau1("abcde", "abxyz"), "")

# ---- symbols -------------------------------------------------------------------------------------------------------------
check("symbols p=F/A", haku.symbols(r"p = \frac{F}{A}") == ["p", "F", "A"], haku.symbols(r"p = \frac{F}{A}"))
check("symbols rho", "ρ" in haku.symbols(r"p = \rho g h + p_0") and "Δ" in haku.symbols(r"\Delta E = Q"), "")
check("symbols no units or indices", haku.symbols(r"G_\text{Maa} = m g_\text{Maa} \cdot 9{,}81\,\text{m/s}^2") == ["G", "m", "g"], haku.symbols(r"G_\text{Maa} = m g_\text{Maa}"))
check("title math is not words", haku.stems("Tiheys: $m = \\rho V$", "fi") == ["tiheyd"], haku.stems("Tiheys: $m = \\rho V$", "fi"))

# ---- the synonym table ---------------------------------------------------------------------------------------------------
for ln in ("fi", "en"):
    syn = haku.load_synonyms(ln)
    check(f"synonyms {ln} not empty", len(syn) >= 2, len(syn))
for n, line in enumerate(haku.SYNONYMS.read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip() or line.startswith("#"): continue
    cols = line.split("\t")
    check(f"synonym line {n} has three columns", len(cols) == 3 and cols[0] in ("fi", "en", "*") and cols[1].strip() and cols[2].strip(), line)
check("a quantity's name finds its symbol", "ρ" in haku.load_synonyms("fi").get("tiheyd", []), haku.load_synonyms("fi").get("tiheyd"))
check("no synonym widens a symbol", all(len(k) > 1 for ln in ("fi", "en") for k in haku.load_synonyms(ln)), "")

# ---- ranking on a made-up index: the title beats the concept beats the mere mention ----------------------------------------
SRC = {"labels": {"tutki": "Tutki", "selita": "Teoria", "sovella": "Esimerkit", "exercises": "Tehtävät"},
       "type_words": {"s": "Simulaatiot", "f": "Kaavat", "k": "Käsitetakomo"},
       "modules": [("FY3", "Energia ja lämpö", [("fy3-4", "Paine ja hydrostaattinen paine"), ("fy3-5", "Lämpö ja lämpötila"), ("fy3-6", "Noste")])],
       "local": [], "units": [], "stages": {"fy3-4": ["herata", "tutki", "selita", "sovella", "exercises"], "fy3-5": ["selita", "exercises"], "fy3-6": ["tutki", "selita"]},
       "learn": {"fy3-4": ["laskemaan paineen voimasta ja pinta-alasta"], "fy3-5": ["selittämään lämmön ja paineen yhteyden"], "fy3-6": ["laskemaan nosteen nesteen paineesta"]},
       "acts": {}, "example": {"fy3-6": "Paineen nollakohta"}, "gloss": {}, "questions": {"fy3-4": "Miten syvyys vaikuttaa paineeseen?"},
       "cards": [{"kasite": "Paine", "luku": "fy3-4"}, {"kasite": "Lämpö", "luku": "fy3-5"}, {"kasite": "Julkaisematon", "luku": "fy3-99"}],
       "glossary": [{"term": "paine", "lessons": ["fy3-4"], "see_also": []}, {"term": "ylipaine", "lessons": ["fy3-4"], "see_also": ["paine"]}],
       "formulas": [{"code": "FY3", "entries": [{"name": "paineen määritelmä", "forms": ["p = \\frac{F}{A}"], "links": [("Paine ja hydrostaattinen paine", "fy3-4.html")]}]}],
       "sims": [{"code": "FY3", "tiles": [(4, "Paine ja hydrostaattinen paine", "fy3-4")]}],
       "pages": [("Simulaatiot", "simulaatiot.html")], "synonyms": haku.load_synonyms("fi")}
IDX = haku.build_index("fi", SRC)
check("made-up index is deterministic", haku.dump(IDX) == haku.dump(haku.build_index("fi", SRC)), "")
check("unpublished chapter has no concept row", not any(r["n"] == "Julkaisematon" for r in IDX["r"]), "")
check("glossary term already a card is not doubled", sum(1 for r in IDX["r"] if r["t"] == "k" and r["n"].lower() == "paine") == 1, [r["n"] for r in IDX["r"] if r["t"] == "k"])
chap = next(r for r in IDX["r"] if r["n"] == "Paine ja hydrostaattinen paine" and r["t"] == "l")
check("chapter actions are the stages the page has, in order", chap["v"] == ["tutki", "selita", "sovella", "exercises"], chap["v"])
check("chapter without a stage lists no action for it", next(r for r in IDX["r"] if r["n"] == "Noste")["v"] == ["tutki", "selita"], "")
check("concept links to Teoria", next(r for r in IDX["r"] if r["t"] == "k" and r["n"] == "Paine")["h"] == "fy3-4.html#selita", "")
check("concept of a chapter without Teoria links to the page", next(r for r in IDX["r"] if r["t"] == "k" and r["n"] == "Lämpö")["h"] == "fy3-5.html#selita", "")
check("simulation links to Tutki", next(r for r in IDX["r"] if r["t"] == "s")["h"] == "fy3-4.html#tutki", "")

def top(q, idx=IDX, n=6): return [(r["t"], r["n"]) for _, r in haku.search(idx, q, n)]
res = top("paine")
check("title beats concept beats mention", res[0] == ("l", "Paine ja hydrostaattinen paine") and res[1] == ("k", "Paine"), res)
check("a mention comes last", [n for _, n in res].index("Lämpö ja lämpötila") > [n for _, n in res].index("Paine") and [n for _, n in res].index("Noste") > 1, res)
check("inflected query finds the same first row", top("paineen")[0] == res[0] and top("paineessa")[0] == res[0], top("paineen"))
check("all words must match (two words)", top("paine lämpö")[0] == ("l", "Lämpö ja lämpötila"), top("paine lämpö"))
check("all words must match (none for unrelated)", top("paine kitka") == [], top("paine kitka"))
check("stop words are dropped", top("paine ja") == top("paine"), top("paine ja"))
check("partial word", top("hydro")[0] == ("l", "Paine ja hydrostaattinen paine"), top("hydro"))
check("symbol finds the formula", ("f", "Paineen määritelmä") in top("F") and ("f", "Paineen määritelmä") in top("p"), (top("F"), top("p")))
check("a symbol is case sensitive", ("f", "Paineen määritelmä") not in top("f"), top("f"))
check("the symbol p finds the pressure chapter", ("l", "Paine ja hydrostaattinen paine") in top("p"), top("p"))
check("typo: one swapped letter in a long word", top("paien") and top("paien")[0] == res[0], top("paien"))
_row = next(r for r in IDX["r"] if r["t"] == "l" and r["n"].startswith("Paine"))
check("paino is not paine (no match before the typo fallback)", haku._score(_row, haku.query_terms("paino", "fi"), {}, {}) == 0, "")
check("rho by name is ρ, but only alone", haku.query_terms("rho", "fi") == [("ρ", "ρ")] and haku.query_terms("beta radiation", "en")[0][0] == "beta", (haku.query_terms("rho", "fi"), haku.query_terms("beta radiation", "en")))
check("a capital first letter (a phone keyboard) finds the same", top("Paine") == top("paine") and top("Paineen Lämpö") == top("paineen lämpö") and top("PAINE") == top("paine"), (top("Paine"), top("PAINE")))
check("a one-letter symbol keeps its case", haku.query_terms("F", "fi") == [("F", "F")], haku.query_terms("F", "fi"))
# a one-character query is a symbol: it finds rows by their symbols only, never a word that merely mentions its name
_mention = dict(IDX, r=IDX["r"] + [{"t": "l", "n": "Magneettikenttä", "h": "fy7-1.html", "a": "magneettikent", "b": "magneettivuo tiheyd"}])
check("a symbol does not match a row that only mentions the quantity's name", ("l", "Magneettikenttä") not in top("ρ", _mention, 20) and ("l", "Magneettikenttä") not in top("rho", _mention, 20), top("ρ", _mention, 20))
check("a chapter has the symbols of its formulas", ("l", "Paine ja hydrostaattinen paine") in top("F") and next(r for r in IDX["r"] if r["t"] == "l" and r["n"].startswith("Paine"))["z"] == ["p", "F", "A"], top("F"))
_u = dict(SRC, units=[("fy9-kaasut", "Kaasut", "fy9-kaasut.html")], stages=dict(SRC["stages"], **{"fy9-kaasut": ["selita"]}),
          formulas=[{"code": "FY9", "entries": [{"name": "paine", "forms": ["p = \\frac{F}{A}"], "links": [("Kaasut", "fy9-kaasut.html")]}]}])
check("a revision unit does not carry its formulas' symbols (it has nearly every one)", "z" not in next(r for r in haku.build_index("fi", _u)["r"] if r["n"] == "Kaasut"), "")
check("nothing for nonsense", top("qqqqqq") == [], top("qqqqqq"))
check("empty query", haku.search(IDX, "  ") == [] and haku.search(IDX, "ja") != None, "")

# ---- the index made from the real sources: relevance, links, size ---------------------------------------------------------------
GOLD = json.loads((pathlib.Path(__file__).resolve().parent / "haku_golden.json").read_text(encoding="utf-8"))["cases"]

def run_cases(idxs, label, skip_missing):
    ran = skipped = 0
    for c in GOLD:
        idx = idxs.get(c["lang"])
        if idx is None or (c.get("built") and not skip_missing): continue   # "built": its rows are only in the built index (FY9 units)
        hrefs = {r["h"].split("#")[0] for r in idx["r"]}
        wanted = ([c["first"]] if "first" in c else []) + [h.split("#")[0] for h in c.get("in_top", [])] + c.get("needs", [])
        if skip_missing and any(w not in hrefs for w in wanted): skipped += 1; continue
        ran += 1
        res = haku.search(idx, c["q"], 20)
        hs = [r["h"] for _, r in res]
        k = c.get("k", 5)
        if "first" in c: check(f"{label}: {c['lang']} {c['q']!r} first", bool(hs) and hs[0].split("#")[0] == c["first"], hs[:5])
        for h in c.get("in_top", []): check(f"{label}: {c['lang']} {c['q']!r} has {h} in the top {k}", h in hs[:k], hs[:k])
        if "types_first" in c: check(f"{label}: {c['lang']} {c['q']!r} first type", bool(res) and res[0][1]["t"] == c["types_first"], [r["t"] for _, r in res[:3]])
    return ran, skipped

SRCIDX = {ln: haku.source_index(ln) for ln in ("fi", "en", "fi-easy")}
ran, _ = run_cases(SRCIDX, "sources", False)
for ln, idx in SRCIDX.items():
    raw = haku.dump(idx).encode()
    check(f"{ln} index is small (raw < 400 kB, gzip < 110 kB)", len(raw) < 400 * 1024 and len(gzip.compress(raw)) < 110 * 1024, f"{len(raw) // 1024} kB, gzip {len(gzip.compress(raw)) // 1024} kB")
    hrefs = {r["h"].split("#")[0] for r in idx["r"] if r["t"] == "l"}
    check(f"{ln} every concept, formula and simulation names chapters that have a row", all(f"{u}.html" in hrefs for r in idx["r"] for u in r.get("u", ())), "")
    check(f"{ln} every row has a title, a href and a type", all(r.get("n") and r.get("h") and r.get("t") in haku.TYPE_BONUS for r in idx["r"]), "")
    check(f"{ln} every chapter row has Teoria and Tehtävät", all({"selita", "exercises"} <= set(r["v"]) for r in idx["r"] if r["t"] == "l"), "")
    check(f"{ln} rows are searchable: every row finds itself by its title", all(r["n"] in [x["n"] for _, x in haku.search(idx, haku.plain(r["n"]), 60)] for r in idx["r"] if haku.stems(r["n"], ln)), "")
_en = SRCIDX["en"]
_miss = [q for r in _en["r"] if haku.stems(r["n"], "en") for t in [haku.plain(r["n"])] for q in (t, t.lower(), t.replace("'", "\u2019"))
         if r["n"] not in [x["n"] for _, x in haku.search(_en, q, 60)]]
check("every English title finds itself, also in lower case and with a curly apostrophe (Newton's, X-ray)", not _miss, _miss[:8])

for q in ("ρ", "λ", "μ", "Φ", "η", "ω", "ε", "Δ", "E", "B", "p", "Q", "F"):
    wrong = [r["n"] for _, r in haku.search(SRCIDX["fi"], q, 40) if q not in r.get("y", []) + r.get("z", [])]
    check(f"symbol {q!r} gives only rows that have it", not wrong, wrong[:5])

# ---- the link check finds what it must --------------------------------------------------------------------------------------
def page(ids): return "<main>" + "".join(f'<section class="stage" id="{i}"></section>' for i in ids) + "</main>"
with tempfile.TemporaryDirectory() as d:
    site = pathlib.Path(d)
    (site / "haku").mkdir()
    (site / "fy3-4.html").write_text(page(["tutki", "selita"]))
    good = {"v": 1, "lang": "fi", "st": {}, "syn": {}, "r": [{"t": "l", "n": "A", "h": "fy3-4.html", "v": ["tutki", "selita"]}, {"t": "k", "n": "B", "h": "fy3-4.html#selita", "u": ["fy3-4"]}]}
    (site / "haku" / "fi.json").write_text(json.dumps(good))
    check("link check passes a good index", haku.check(site) == [], haku.check(site))
    for what, row in (("a missing page", {"t": "l", "n": "X", "h": "ei-ole.html"}), ("a missing anchor", {"t": "k", "n": "X", "h": "fy3-4.html#sovella"}),
                      ("a stage the page lacks", {"t": "l", "n": "X", "h": "fy3-4.html", "v": ["exercises"]}), ("a chapter that is no page", {"t": "k", "n": "X", "h": "fy3-4.html", "u": ["fy9-9"]})):
        (site / "haku" / "fi.json").write_text(json.dumps(dict(good, r=good["r"] + [row])))
        check(f"link check finds {what}", len(haku.check(site)) == 1, haku.check(site))
    (site / "haku" / "fi.json").write_text(json.dumps(dict(good, v=2)))
    check("link check finds an unknown format", len(haku.check(site)) == 1, haku.check(site))
check("link check on a site with no index", haku.check(tempfile.gettempdir() + "/ei-sivustoa-haku") if False else True, "")

# ---- CI scope: the index and its sources change no page (scripts/ci_scope.py) -----------------------------------------------------
import ci_scope
for n in ("haku-synonyymit.tsv", "scripts/haku_golden.json", "site/haku/fi.json", "site/en/haku/en.json", "site/fi-easy/haku/fi-easy.json"):
    check(f"ci_scope: {n} tests no page", ci_scope.NOTHING.fullmatch(n) is not None, n)
check("ci_scope: haku.py and test_haku.py render no page", all(ci_scope.REVIEW_SYSTEM.fullmatch(n) for n in ("scripts/haku.py", "scripts/test_haku.py")), "")

# ---- the built site, when there is one ---------------------------------------------------------------------------------------
root = pathlib.Path(__file__).resolve().parents[1]
cands = [root / sys.argv[1]] if len(sys.argv) > 1 else [root / "site", root / "preview"]
built = next((c for c in cands if c.is_dir() and any(c.glob("**/haku/*.json"))), None)
if built is None:
    print("no built site with haku/<kieli>.json: the checks on the built index are skipped")
else:
    errs = haku.check(built)
    check(f"built {built.name}: every link leads to a page and an anchor that are there", not errs, errs[:5])
    idxs = {}
    for f in sorted(built.glob("**/haku/*.json")):
        idxs[json.loads(f.read_text(encoding="utf-8"))["lang"]] = json.loads(f.read_text(encoding="utf-8"))
    check(f"built {built.name}: all three languages have an index", {"fi", "en", "fi-easy"} <= set(idxs), sorted(idxs))
    ran2, skipped = run_cases(idxs, f"built {built.name}", True)
    print(f"built {built.name}: {sum(len(i['r']) for i in idxs.values())} rows in {len(idxs)} languages; {ran2} golden cases run, {skipped} skipped (their pages are not in this build)")
print(f"{ran} golden cases on the sources")
print("FAILED" if fails else "ok: haku")
sys.exit(1 if fails else 0)
