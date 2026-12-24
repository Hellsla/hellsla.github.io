"""Vihkot (teacher 2026-11-07; in parts 2026-12-04, work queue 16b): the printable A5 books of the courses on one page vihkot.html
in every language, linked from the header of every page.

A course is published in parts that a saddle-stitch finisher can fold and staple (scripts/booklet_parts.py). For each part
booklets/<COURSE>-<lang>-osa<k>.pdf holds its A5 pages in reading order (scripts/print_book.py writes them with --publish);
booklets/booklets.json records each part's chapters, pages, sheets, size and date. build.py copies the A5 files to site/vihkot/
(no stapling files: teacher 2026-12-07, B 315) and renders the page: the books of the page's language, for fi-easy the
Finnish ones where it has none of its own.
  python scripts/booklets.py        check that booklets.json and the PDFs agree
"""
import contextlib, fcntl, json, hashlib, sys, pathlib, shutil, tempfile, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import korjaukset

PAGE = "vihkot.html"
DIR = ROOT / "booklets"
INDEX = DIR / "booklets.json"
REVIEW_INDEX = DIR / "kertaus.json"   # the review booklet (Kertausvihko, teacher 2026-12-17): a finished A4 PDF, published as it is, Finnish only
PUBLISHED = "vihkot"          # site/vihkot/<COURSE>-<lang>.pdf
FALLBACK = {"fi-easy": "fi"}  # a language without books of its own shows these


def esc(s): return _h.escape(str(s), quote=True)


def load():
    """{"FY1-fi-osa1": {"course": "FY1", "lang": "fi", "part": 1, "parts": 2, "first": 1, "last": 4, "pages": 48, "sheets": 12,
    "max_sheets": 15, "bytes": 1200000, "date": "2026-12-04"}, ...}"""
    return json.loads(INDEX.read_text()) if INDEX.is_file() else {}


def _save(idx):
    INDEX.write_text(json.dumps(dict(sorted(idx.items(), key=lambda kv: (int(kv[1]["course"][2:]) if kv[1]["course"][2:].isdigit() else 99,
                                                                          kv[1]["lang"], kv[1].get("part", 0)))), ensure_ascii=False, indent=1) + "\n")


@contextlib.contextmanager
def _lock():
    """One writer of booklets.json at a time: publish_booklets.py runs several print_book.py --publish together."""
    with open(pathlib.Path(tempfile.gettempdir()) / "fysiikkalabra-booklets.lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        yield


def name(course, lang, part):
    return f"{course}-{lang}-osa{part}.pdf"


def forget(course, lang):
    """Removes every published part (and any whole-course book of the earlier kind) of a course and language."""
    DIR.mkdir(exist_ok=True)
    with _lock():
        idx = load()
        for key in [k for k, e in idx.items() if e["course"] == course and e["lang"] == lang]:
            del idx[key]
        for f in DIR.glob(f"{course}-{lang}.pdf"):
            f.unlink()
        for f in DIR.glob(f"{course}-{lang}-osa*.pdf"):
            f.unlink()
        _save(idx)


def record(course, lang, part, parts, first, last, a5, pages, max_sheets, date):
    """Called by print_book.py --publish: copies the part's A5 file in and records it."""
    DIR.mkdir(exist_ok=True)
    d5 = DIR / name(course, lang, part)
    d5.write_bytes(pathlib.Path(a5).read_bytes())
    with _lock():
        idx = load()
        idx[f"{course}-{lang}-osa{part}"] = {"course": course, "lang": lang, "part": part, "parts": parts, "first": first, "last": last,
                                             "pages": pages, "sheets": pages // 4, "max_sheets": max_sheets,
                                             "bytes": d5.stat().st_size, "date": date,
                                             "version": korjaukset.current_version()}   # the edition's PDF version, 2027 or 2027.<n> (work queue 45a)
        _save(idx)
    return d5


def review(lang):
    """The Kertausvihko entry shown on the page in `lang` (Finnish only), or None."""
    if lang != "fi" or not REVIEW_INDEX.is_file():
        return None
    return next(iter(json.loads(REVIEW_INDEX.read_text()).values()), None)


def review_html(T, lang):
    e = review(lang)
    if not e:
        return ""
    meta = T("booklets.review_meta", pages=e["pages"], size=size_text(e["bytes"], lang))
    return (f'<h2 class="booklets-h">{esc(T("booklets.review_h"))}</h2><p>{esc(T("booklets.review_lead"))}</p>'
            f'<ul class="booklets"><li class="booklet booklet-review"><div class="booklet-text"><span class="booklet-part-name">{esc(T("booklets.review_name"))}</span>'
            f'<span class="booklet-meta">{esc(meta)}</span></div><span class="booklet-gets"><a class="booklet-get" href="{PUBLISHED}/{e["file"]}" download type="application/pdf">'
            f'{esc(T("booklets.review_download"))}</a></span></li></ul>')


def build_site(dest, keys=None):
    """Copies the A5 files to `dest` (site/vihkot/); `keys`: only these parts (the test)."""
    dest.mkdir(parents=True, exist_ok=True)
    if keys is None and (e := review("fi")):
        shutil.copy2(DIR / e["file"], dest / e["file"])
    for key, e in load().items():
        if keys is not None and key not in keys:
            continue
        a5 = DIR / name(e["course"], e["lang"], e["part"])
        shutil.copy2(a5, dest / a5.name)


def books(lang):
    """The parts shown on the page in `lang`, in course and part order: (course, entry, own language?)."""
    idx = load()
    out = [(e["course"], e, True) for e in idx.values() if e["lang"] == lang]
    if lang in FALLBACK:
        have = {c for c, *_ in out}
        out += [(e["course"], e, False) for e in idx.values() if e["lang"] == FALLBACK[lang] and e["course"] not in have]
    return sorted(out, key=lambda b: (int(b[0][2:]) if b[0][2:].isdigit() else 99, b[1]["part"]))


def size_text(n, lang):
    mb = n / 1e6
    s = f"{mb:.1f}"
    return (s if lang == "en" else s.replace(".", ",")) + (" MB" if lang == "en" else " Mt")


def body(T, lang, titles, icon):
    """The page's <main> content. titles = {course: title in this language}; icon(course) -> the module's icon <img>.
    One row for each course with a line for each of its parts: the part, its chapters, pages, sheets and size, and the A5 file (the stapling file's download button was removed, B 313)."""
    rows, course = "", None
    for c, e, own in books(lang):
        if c != course:
            rows += (f'</ul></li>' if course else '') + (f'<li class="booklet">{icon(c)}<div class="booklet-text"><h2 class="booklet-title">'
                     f'<span class="mod-code">{esc(c)}</span> {esc(titles.get(c, c))}</h2><ul class="booklet-parts">')
            course = c
        label = T("booklets.part", course=c, k=e["part"], n=e["parts"], a=e["first"], b=e["last"])
        meta = T("booklets.part_meta", pages=e["pages"], sheets=e["sheets"], size=size_text(e["bytes"], lang))
        name_a5 = name(e["course"], e["lang"], e["part"])
        rows += (f'<li class="booklet-part"><div class="booklet-part-text"><span class="booklet-part-name">{esc(label)}</span>'
                 f'<span class="booklet-meta">{esc(meta)}</span></div><span class="booklet-gets">'
                 f'<a class="booklet-get" href="{PUBLISHED}/{name_a5}" download type="application/pdf">{esc(T("booklets.download_a5"))}'
                 f'<span class="visually-hidden"> {esc(label)}</span></a></span></li>')
    if course:
        rows += '</ul></li>'
    lst = f'<ul class="booklets">{rows}</ul>' if rows else f'<p class="booklets-none">{esc(T("booklets.none"))}</p>'
    return (f'<h1>{esc(T("site.booklets"))}</h1><p class="lead">{esc(T("booklets.lead"))}</p>' + lst + review_html(T, lang)
            + f'<h2 class="booklets-h">{esc(T("booklets.print_h"))}</h2>'
            + "".join(f'<p>{esc(p)}</p>' for p in (T("booklets.print_2"),)) + korjaukset.link(T))


def check():
    errs = []
    idx = load()
    files = set()
    for key, e in idx.items():
        if key != f'{e["course"]}-{e["lang"]}-osa{e["part"]}': errs.append(f"{key}: key does not match course, lang and part")
        f = DIR / name(e["course"], e["lang"], e["part"])
        files.add(f.name)
        if not f.is_file(): errs.append(f"{key}: {f.name} missing")
        elif f.stat().st_size != e["bytes"]: errs.append(f"{key}: {f.name} size {f.stat().st_size} but booklets.json says {e['bytes']}")
        if e["pages"] % 4 or e["sheets"] * 4 != e["pages"] or e["sheets"] > e["max_sheets"]:
            errs.append(f"{key}: {e['pages']} pages, {e['sheets']} sheets (limit {e['max_sheets']}) is not a stapleable booklet")
    if REVIEW_INDEX.is_file():
        for key, e in json.loads(REVIEW_INDEX.read_text()).items():
            f = DIR / e["file"]
            files.add(f.name)
            if not f.is_file(): errs.append(f"{key}: {f.name} missing")
            elif f.stat().st_size != e["bytes"] or hashlib.sha256(f.read_bytes()).hexdigest() != e["sha256"]:
                errs.append(f"{key}: {f.name} differs from kertaus.json (size {e['bytes']}, sha256); the file is published as the teacher made it, never edited")
    for f in DIR.glob("*.pdf") if DIR.is_dir() else []:
        if f.name not in files: errs.append(f"{f.name}: not in booklets.json (the stapling files are made in the build, never stored here)")
    return errs


if __name__ == "__main__":
    errs = check()
    print("\n".join(errs) if errs else "booklets: ok")
    sys.exit(1 if errs else 0)
