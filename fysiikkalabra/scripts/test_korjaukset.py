"""Unit tests of scripts/korjaukset.py (work queue 45a): the list's checks, the PDF version numbers and the generated page.
The interface texts are not in lang/ until the teacher approves them, so the page is rendered here with stand-in texts."""
import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import korjaukset as k, i18n

def eq(a, b, msg): assert a == b, f"{msg}: {a!r} != {b!r}"

class FakeT:
    TXT = {"korjaukset.title": "TITLE", "korjaukset.lead": "LEAD {{version}}", "korjaukset.none": "NONE", "korjaukset.link": "LINK {{version}}",
           **{f"korjaukset.col_{c}": c.upper() for c in ("lesson", "wrong", "right", "date", "version")}}
    def has(self, key): return key in self.TXT
    def __call__(self, key, **vals): return i18n.fill(self.TXT[key], vals)

def tsv(*rows):
    return "\t".join(k.COLS) + "\n" + "".join("\t".join(r) + "\n" for r in rows)

def parsed(text):
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "korjaukset.tsv"; p.write_text(text, encoding="utf-8")
        return k.check(p), k.rows(p)

R1 = ("2027-01-10", "FY1", "fy1-2", "Väärä <arvo> 9,18", "Oikea arvo 9,81", "2027.1", "1100")
R2 = ("2027-02-01", "FY3", "fy3-4", "x", "y", "2027.2", "1101")
R3 = ("2027-02-02", "FY3", "fy3-5", "x2", "y2", "2027.2", "1102")

# the committed list is valid, empty, and the version is the edition itself
eq(k.check(), [], "committed list")
eq(k.rows(), [], "committed list is empty")
eq(k.current_version([]), "2027", "no correction: 2027")
eq(k.number("2027.12"), 12, "number"); eq(k.number("2026.1"), None, "wrong edition"); eq(k.number("2027.0"), None, "no .0")

# checks
errs, rs = parsed(tsv(R1, R2, R3)); eq(errs, [], "valid rows"); eq(k.current_version(rs), "2027.2", "latest version")
assert parsed(tsv(R2))[0], "version 2027.2 first skips 2027.1"
assert parsed(tsv(R2, R1))[0], "dates and versions must not go back"
assert parsed(tsv(("2027-01-10", "FY1", "fy2-1", "a", "b", "2027.1", "")))[0], "lesson of another course"
assert parsed(tsv(("10.1.2027", "FY1", "fy1-1", "a", "b", "2027.1", "")))[0], "date format"
assert parsed(tsv(("2027-01-10", "FY1", "fy1-1", "", "b", "2027.1", "")))[0], "empty wrong"
assert parsed(tsv(("2027-01-10", "FY9", "fy9-1", "a", "b", "2027.1", "")))[0], "FY9 is not in the edition"
assert parsed("date\tcourse\n")[0], "wrong columns"

# the page
T = FakeT()
none = k.body(T, "fi", lambda i: i, [])
assert "NONE" in none and "<table" not in none, none
page = k.body(T, "en", lambda i: "Chapter " + i, rs)
assert page.index("FY1") < page.index("FY3"), "courses in order"
assert page.index("fy3-5") < page.index("fy3-4") or page.index("Chapter fy3-5") < page.index("Chapter fy3-4"), "newest first"
assert "Väärä &lt;arvo&gt; 9,18" in page and "<arvo>" not in page, "escaped"
assert '<td lang="fi">' in page, "Finnish texts marked on the en page"
assert 'lang="fi"' not in k.body(T, "fi", lambda i: i, rs), "no marker on the fi page"
assert "LEAD 2027.2" in page and "2027.2" in page
eq(k.link(T), '<p class="booklets-fixes"><a href="korjaukset.html">LINK 2027</a></p>', "link on the Vihkot page")

# gated on the approved texts: nothing in lang/ yet means no page and no link
for lang in i18n.languages():
    t = i18n.T(lang)
    eq(k.enabled(t), t.has("korjaukset.title"), "enabled follows the text")
    if not k.enabled(t): eq(k.link(t), "", f"{lang}: no link without texts")
print("test_korjaukset: ok")
