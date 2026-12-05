"""Korjausluettelo (work queue 45a, teacher 2026-12-04, B 229): the list of corrections to the printed booklets of edition 2027,
generated from docs/painos/2027/korjaukset.tsv, and the PDF version numbers 2027.1, 2027.2, ...

Columns of the list: date, course, lesson, wrong, right, version, pr. One row is one correction; `version` is the PDF version
that carries it (2027.1 is the first corrected PDF; the original print is 2027). Rows are in date order, the version never
goes down, and a version is never skipped. The texts of a row are written in Finnish and stay Finnish on every language's page
(marked lang="fi"): nothing is translated or invented here.

The page korjaukset.html is built only when the interface texts exist (lang/<lang>.json key `korjaukset`; they are added after
the teacher approves them), and the Vihkot page links it only then. No script, no storage, no request.

  python scripts/korjaukset.py       check the list (also in CI)
"""
import csv, html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT

PAGE = "korjaukset.html"
EDITION = "2027"
SOURCE = ROOT / "docs" / "painos" / EDITION / "korjaukset.tsv"
COLS = ["date", "course", "lesson", "wrong", "right", "version", "pr"]
VERSION = re.compile(rf"{EDITION}\.([1-9]\d*)")
LESSON = re.compile(r"(fy[1-8])-\d+")


def esc(s): return html.escape(str(s), quote=True)


def rows(path=None):
    p = pathlib.Path(path or SOURCE)
    if not p.is_file(): return []
    with p.open(encoding="utf-8", newline="") as f:
        return [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f, delimiter="\t") if any((v or "").strip() for v in r.values())]


def number(version):
    m = VERSION.fullmatch(version or "")
    return int(m.group(1)) if m else None


def current_version(rs=None):
    """The version of the latest PDF: the highest row version, or the edition itself when nothing has been corrected."""
    ns = [n for n in (number(r["version"]) for r in (rows() if rs is None else rs)) if n]
    return f"{EDITION}.{max(ns)}" if ns else EDITION


def check(path=None):
    p = pathlib.Path(path or SOURCE)
    errs = []
    if p.is_file():
        head = p.read_text(encoding="utf-8").splitlines()[0].split("\t")
        if head != COLS: errs.append(f"{p.name}: columns are {head}, expected {COLS}")
    last, prev = 0, ""
    for i, r in enumerate(rows(p), 2):
        w = f"{p.name} row {i}"
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]): errs.append(f"{w}: date {r['date']!r} is not YYYY-MM-DD")
        elif r["date"] < prev: errs.append(f"{w}: dates must not go back ({r['date']} after {prev})")
        else: prev = r["date"]
        m = LESSON.fullmatch(r["lesson"])
        if not re.fullmatch(r"FY[1-8]", r["course"]): errs.append(f"{w}: course {r['course']!r} is not FY1-FY8")
        elif not m or m.group(1).upper() != r["course"]: errs.append(f"{w}: lesson {r['lesson']!r} is not a chapter of {r['course']}")
        for c in ("wrong", "right"):
            if not r[c]: errs.append(f"{w}: {c} is empty")
        n = number(r["version"])
        if not n: errs.append(f"{w}: version {r['version']!r} is not {EDITION}.<n>")
        elif n < last or n > last + 1: errs.append(f"{w}: version {r['version']} after {EDITION}.{last} (never down, none skipped)")
        else: last = n
    return errs


def enabled(T): return T.has("korjaukset.title")


def body(T, lang, chapter_title, rs=None):
    """<main> content. chapter_title(lesson id) -> the chapter's name in this language. Newest correction first, grouped by course."""
    rs = rows() if rs is None else rs
    out = f'<h1>{esc(T("korjaukset.title"))}</h1><p class="lead">{esc(T("korjaukset.lead", version=current_version(rs)))}</p>'
    if not rs: return out + f'<p class="korjaukset-none">{esc(T("korjaukset.none"))}</p>'
    fi = "" if lang == "fi" or lang == "fi-easy" else ' lang="fi"'
    by = {}
    for r in sorted(rs, key=lambda r: (r["date"], number(r["version"]) or 0), reverse=True):
        by.setdefault(r["course"], []).append(r)
    for c in sorted(by, key=lambda c: int(c[2:])):
        out += f'<h2 class="korjaukset-h"><span class="mod-code">{esc(c)}</span></h2><div class="table-scroll"><table class="korjaukset"><thead><tr>'
        out += "".join(f"<th>{esc(T('korjaukset.col_' + k))}</th>" for k in ("lesson", "wrong", "right", "date", "version")) + "</tr></thead><tbody>"
        for r in by[c]:
            out += (f'<tr><td>{esc(chapter_title(r["lesson"]))}</td><td{fi}>{esc(r["wrong"])}</td><td{fi}>{esc(r["right"])}</td>'
                    f'<td>{esc(r["date"])}</td><td>{esc(r["version"])}</td></tr>')
        out += "</tbody></table></div>"
    return out


def link(T):
    """The paragraph on the Vihkot page that links the list (empty while the texts are not approved)."""
    return f'<p class="booklets-fixes"><a href="{PAGE}">{esc(T("korjaukset.link", version=current_version()))}</a></p>' if enabled(T) else ""


if __name__ == "__main__":
    e = check()
    print("\n".join(e) if e else f"korjaukset: {len(rows())} row(s), version {current_version()}")
    sys.exit(1 if e else 0)
