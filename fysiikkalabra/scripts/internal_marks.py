"""No internal marks in the text a student reads (external review 2026-12-25, item 28; work queue 110.9).

  python scripts/internal_marks.py             fails on a finding that is not in docs/internal-marks-known/
  python scripts/internal_marks.py --all       lists every finding, known ones included
  python scripts/internal_marks.py --write     rewrites the known lists from what is there now (after a review)

Read: every text of content/<lang>/ (lessons, inquiry, exit ticket, exercises, solutions, Sovella, exams) and jaksot/,
reviews left out. A JSON file is read value by value, so an escape the file needs is not a finding.
The known lists (one per course, `file<TAB>rule<TAB>text`) hold what the course work has still to correct: a row is
matched by its file, rule and text, not by its line; delete it with the correction (a stale row is only warned)."""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
KNOWN = ROOT / "docs" / "internal-marks-known"

RULES = {
    "tehtavatunnus": r"(?<![\w-])L[123]-\d{2}\b",                                             # "tehtävän L2-01 pizzauunin"
    "tyomuistio": r"tarkista (?:sanamuoto|lähde|arvo|luku)|check the (?:wording|source)\b|\bTODO\b|\bFIXME\b",
    "tarkistin": r"toleranssi kattaa|tolerance covers",
    "oletustarkkuus": r"oletustarkkuu|default (?:precision|accuracy)",
    "ei-kuvaajaa": r"Ei kuvaajaa[;:.,]|\bNo graph[;:.,]",                                     # an empty step written out
    "kenoviiva": r"\\n(?![A-Za-z])|\\n\\n|\\[\"”“]",                                           # an escape that reaches the page
}
RX = {k: re.compile(v) for k, v in RULES.items()}


COMPONENT = re.compile(r'<script type="application/json">(.*?)</script>', re.S)


def strings(o):
    """Every text value of a JSON tree; ids, keys and file names are not prose."""
    if isinstance(o, str):
        yield COMPONENT.sub(" ", o)
        for m in COMPONENT.finditer(o): yield from strings(json.loads(m.group(1)))   # a component's JSON inside a text: read its values
    elif isinstance(o, list):
        for v in o: yield from strings(v)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("id", "figure", "model_figure", "sim", "src", "href", "after", "kortti"): yield from strings(v)


def texts(f):
    raw = f.read_text(encoding="utf-8")
    if f.suffix == ".json": return list(strings(json.loads(raw)))
    return re.sub(r"<!--.*?-->|<svg\b.*?</svg>|^## fy\S+.*$", " ", raw, flags=re.S if "<svg" in raw or "<!--" in raw else 0).split("\n")


def files():
    for base in (ROOT / "content", ROOT / "jaksot"):
        for f in sorted(base.rglob("*")):
            if f.suffix in (".md", ".json") and "review" not in f.parts and f.name not in ("meta.json", "README.md", "NOTES.md"): yield f


def course_of(rel):
    m = re.search(r"/(FY\d+)/", "/" + rel)
    return m.group(1) if m else "muut"


def findings():
    out = []
    for f in files():
        rel = f.relative_to(ROOT).as_posix()
        for t in texts(f):
            for rule, rx in RX.items():
                for m in rx.finditer(t):
                    snip = " ".join(t[max(0, m.start() - 40):m.end() + 40].split())
                    out.append((rel, rule, snip))
    return out


def known():
    return {tuple(l.split("\t", 2)) for f in sorted(KNOWN.glob("*.tsv")) for l in f.read_text(encoding="utf-8").splitlines()
            if l and not l.startswith("#")}


def self_test():
    assert RX["tehtavatunnus"].search("tehtävän L2-01 pizzauunin") and not RX["tehtavatunnus"].search("fy7-9-L2-01")
    assert RX["kenoviiva"].search("laki\\n\\nhyvin") and RX["kenoviiva"].search('kirjoittaa: \\"Matka') and not RX["kenoviiva"].search("$\\nu = \\neq$")
    nested = {"text": '<script type="application/json">' + json.dumps({"t": 'a "quoted" word'}) + "</script>"}
    assert not any(RX["kenoviiva"].search(t) for t in strings(nested))   # an escape the nested JSON needs
    assert RX["tarkistin"].search("Viiden prosentin toleranssi kattaa vajeen") and not RX["tarkistin"].search("toleranssi $5\\,\\%$")
    assert not RX["tarkistin"].search("vastaus hyväksytään noin ±4 %")   # tells the student how far a reading may vary (PED-17)


if __name__ == "__main__":
    self_test()
    found, listed = findings(), known()
    if "--write" in sys.argv:
        KNOWN.mkdir(exist_ok=True)
        by = {}
        for row in found: by.setdefault(course_of(row[0]), set()).add(row)
        for old in KNOWN.glob("*.tsv"): old.unlink()
        for c, rows in by.items():
            (KNOWN / f"{c}.tsv").write_text("# file<TAB>rule<TAB>text (scripts/internal_marks.py); delete a row with its correction\n"
                                            + "".join("\t".join(r) + "\n" for r in sorted(rows)), encoding="utf-8")
        print(f"{len(set(found))} known findings written"); sys.exit(0)
    new = [r for r in found if r not in listed]
    for r in (found if "--all" in sys.argv else new): print(f"{r[0]}: {r[1]}: {r[2]}")
    for r in sorted(listed - set(found)): print(f"warning: known finding no longer there, delete its row: {r[0]} {r[1]}")
    print(f"{len(found)} findings, {len(new)} new" + ("" if new else ": no new internal marks"))
    sys.exit(1 if new else 0)
