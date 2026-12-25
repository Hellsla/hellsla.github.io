#!/usr/bin/env python3
"""Theme paths (work queue 88.6, teacher B 548; kertaus/polut.json): one page that takes existing exercise cards of
several chapters and ends with a new transfer question. FY9 course page links to it (the box "Teemapolut").

The cards are the `<li id="…">` elements of the built chapter pages, cut out as they are: the check, the answer, the
solution and the solution editor work as in the chapter (the "done" record and the saved solution go by the task's id).
The page's own texts are content/<lang>/polut/<id>/page.json, its figure lessons/polut/<id>/figures.py. The texts and
the figure have a gate of their own like the FY9 task banks (scripts/pankki.py): the reports are in
content/fi/polut/<id>/review/ and a change stales all three.

  python scripts/polku.py check                    the registry and the three languages' texts (CI)
  python scripts/polku.py hash|status [<id>]       the fingerprint and the gate of a path
"""
import hashlib, json, pathlib, re, sys, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses
from courses import ROOT

LANGS = ("fi", "en", "fi-easy")
SOURCE = "fi"
CARDS = 4
TEXT_KEYS = ("title", "eyebrow", "description", "lead", "row_heading", "row_text", "question_heading", "question_intro")
LIST_KEYS = ("heads", "questions", "model", "criteria")


def paths(root=ROOT):
    """The registry; none where there is none (the tests that build a part of the repository copy no kertaus/)."""
    f = root / "kertaus" / "polut.json"
    return json.loads(f.read_text())["polut"] if f.is_file() else []


def page_name(p): return f"{p['course'].lower()}-polku-{p['id']}.html"


def lesson_of(cid):
    """fy3-2-L1-04 -> fy3-2."""
    return cid.rsplit("-", 2)[0]


def lesson_ids(): return {lesson_of(c) for p in paths() for c in p["cards"]}


def folder(pid, lang, root=ROOT): return root / "content" / lang / "polut" / pid


def texts(pid, lang): return json.loads((folder(pid, lang) / "page.json").read_text())


def content_hash(pid, root=ROOT):
    p = next(p for p in paths(root) if p["id"] == pid)
    h = hashlib.sha256(json.dumps(p, ensure_ascii=False, sort_keys=True).encode())
    files = [folder(pid, l, root) / n for l in LANGS for n in ("page.json", "figures.json")] + [root / "lessons" / "polut" / pid / "figures.py"]
    for f in files:
        if f.is_file(): h.update(f.relative_to(root).as_posix().encode() + b"\0" + f.read_bytes())
    return h.hexdigest()[:16]


def review_dir(pid, root=ROOT): return folder(pid, SOURCE, root)   # reviews.report() reads its review/ subfolder


def status(pid):
    from reviews import item_status
    return item_status("polku", pid, SOURCE, review_dir(pid), content_hash(pid))


def report_problems():
    from reviews import report
    out = []
    for p in paths():
        for name in ("science", "pedagogy", "visual"):
            try: report(review_dir(p["id"]), name)
            except ValueError as e: out.append(str(e))
    return out


def cut_li(page_html, cid):
    """The `<li id="cid">` of a built page with everything inside it (balanced </li>), or None."""
    m = re.search(rf'<li\b[^>]*\bid="{re.escape(cid)}"', page_html)
    if not m: return None
    depth = 0
    for t in re.finditer(r"<(/?)li\b[^>]*>", page_html[m.start():]):
        depth += -1 if t.group(1) else 1
        if depth == 0: return page_html[m.start():m.start() + t.end()]
    return None


def card(page_html, cid, n, head, chapter_href, chapter_label, task_word):
    """The chapter's card as the path shows it: the path's number and heading with a link to the chapter in place of the
    chapter's task number, and without the chapter's core and level tags."""
    li = cut_li(page_html, cid)
    if not li: return None
    head_html = (f'<span class="visually-hidden">{task_word} {n}</span>'
                 f'<h3 class="polku-h">{_h.escape(head)}</h3><p class="polku-src"><a href="{chapter_href}">{chapter_label}</a></p>')
    li = re.sub(r'<span class="ex-core[^"]*">[^<]*</span>', "", li)
    li, k = re.subn(r'<span class="ex-num">(?:<span class="visually-hidden">[^<]*</span>)?[^<]*</span>', lambda _: head_html, li, count=1)
    if not k: return None
    li = li.replace(' class="core"', "", 1)
    return re.sub(r'data-num="[^"]*"', f'data-num="{n}"', li, count=1)


def chapter_label(page_html):
    """"FY3 · Luku 2 · Työ ja energia" from the built chapter page: its own eyebrow and title."""
    eyebrow = re.search(r'class="eyebrow[^"]*">(.*?)</', page_html, re.S)
    title = re.search(r"<h1[^>]*>(.*?)</h1>", page_html, re.S)
    if not eyebrow or not title: return None
    return f'{eyebrow.group(1).strip()} · {title.group(1).strip()}'


def page_body(p, lang, T, md, inline, pages):
    """The page's article, or None when a chapter or a card is missing. pages: {lesson id: its built html before rebase()}."""
    import figcat, inquiry
    t = texts(p["id"], lang)
    cards = []
    for n, cid in enumerate(p["cards"], 1):
        page = pages.get(lesson_of(cid))
        label = page and chapter_label(page)
        if not label: return None
        c = card(page, cid, n, f"{n} · {t['heads'][n - 1]}", f"{lesson_of(cid)}.html#{cid}", label, T("lesson.exercise_word"))
        if not c: return None
        cards.append(c)
    ex = {"prompt": t["question_intro"], "model": "\n\n".join(t["model"]), "criteria": t["criteria"],
          "practice": f"[{inquiry.exercises_title()}](#exercises)"}
    q = inquiry.explain_html(ex, md, "siirto-q")
    # the figure and the questions a-d between the situation and the student's own answer
    asked = figcat.figure_html(p["figure"], lang) + "".join(f'<p class="task">{inline(x)}</p>' for x in t["questions"])
    q = q.replace("<textarea", asked + "<textarea", 1)
    return (f'<article id="teoria" class="inquiry practice polku"><header class="practice-head"><span class="eyebrow">{_h.escape(t["eyebrow"])}</span>'
            f'<h1>{_h.escape(t["title"])}</h1><p class="lead">{inline(t["lead"])}</p></header>'
            f'<section class="stage stage-practice" id="exercises" data-stage="exercises"><div class="activity act-exercises" id="harjoitukset" data-type="exercises">'
            f'<ol class="polku-cards">{"".join(cards)}</ol></div></section>'
            f'<section class="stage" id="siirto"><h2>{_h.escape(t["question_heading"])}</h2><div class="activity" id="siirto-q" data-type="explain">{q}</div></section></article>')


def row_html(built):
    """The course page's box: built = [(page name, texts)] of the paths whose pages exist in this language."""
    if not built: return ""
    items = "".join(f'<li><a href="{name}">{_h.escape(t["title"])}</a><p>{_h.escape(t["row_text"])}</p></li>' for name, t in built)
    return f'<section class="polku-box" aria-labelledby="polut-h"><h2 id="polut-h">{_h.escape(built[0][1]["row_heading"])}</h2><ul>{items}</ul></section>'


def _numbers(s): return sorted(re.sub(r"\{,\}|(?<=\d),(?=\d)", ".", x) for x in re.findall(r"\d+(?:(?:\{,\}|[.,])\d+)?", s))


def check():
    errs, seen = [], set()
    for p in paths():
        pid = p["id"]
        if len(p["cards"]) != CARDS or len(set(p["cards"])) != CARDS: errs.append(f"{pid}: {CARDS} different cards")
        if page_name(p) in seen: errs.append(f"{pid}: two paths with one page name")
        seen.add(page_name(p))
        ref = None
        for lang in LANGS:
            where = f"{lang}/{pid}"
            try: t = texts(pid, lang)
            except (OSError, ValueError) as e: errs.append(f"{where}: {e}"); continue
            if set(t) != set(TEXT_KEYS) | set(LIST_KEYS): errs.append(f"{where}: keys differ from {TEXT_KEYS + LIST_KEYS}"); continue
            if not all(isinstance(t[k], str) and t[k].strip() for k in TEXT_KEYS): errs.append(f"{where}: an empty text")
            if len(t["heads"]) != CARDS: errs.append(f"{where}: {CARDS} card headings")
            if len(t["lead"].split()) >= 120: errs.append(f"{where}: the lead is under 120 words")
            if ref is None: ref = t
            else:
                for k in LIST_KEYS:
                    if len(t[k]) != len(ref[k]): errs.append(f"{where}: {k} has {len(t[k])} items, {SOURCE} {len(ref[k])}")
                for k in ("questions", "model"):
                    if _numbers(" ".join(t[k])) != _numbers(" ".join(ref[k])): errs.append(f"{where}: the numbers of {k} differ from {SOURCE}")
            for cid in p["cards"]:
                course = lesson_of(cid).split("-")[0].upper()
                f = ROOT / "content" / lang / course / lesson_of(cid) / "exercises" / "exercises.json"
                if not f.is_file() or f'"{cid}"' not in f.read_text(): errs.append(f"{where}: {cid} is not an exercise of {lesson_of(cid)}")
        import figcat
        if not figcat.exists(p["figure"]): errs.append(f"{pid}: no figure {p['figure']}")
    return errs


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["check"]:
        e = check()
        print("\n".join(e) if e else f"polku: {len(paths())} path(s) fine"); sys.exit(1 if e else 0)
    if a[:1] in (["hash"], ["status"]):
        for i in a[1:] or [p["id"] for p in paths()]:
            if a[0] == "hash": print(content_hash(i))
            else: s = status(i); print(f"{i}: {s['state']} ({', '.join(f'{n}={v}' for n, v in s['reports'].items())}) hash {s['hash']}")
        sys.exit(0)
    sys.exit(__doc__)
