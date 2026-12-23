"""Lukiokohtaiset opintojaksot: school-specific optional courses (teacher's brief 2026-10-30, docs/PORTAL_ARCHITECTURE.md).

local-courses.json is their registry, apart from curriculum.json (the national LOPS 2019 modules FY1–FY8), so a
local course never has to fake national goals and new_course.py never validates one. Finnish is the source; a
translation is content/<lang>/local-courses.json with the same codes and a course is published only in the
languages that have it. build.py renders each course to <CODE>.html beside the module pages and a row for it in
the front page's own section after the national modules; nothing else names a course.

A course's fields (all texts in the language of the file):
  title, subtitle, school, status        required; status "planning" = the teacher's working version, "pilot" = a pilot in development (81.2 B1), shown as such
  description                            required, one paragraph
  goals, themes                          lists of one line each (goals complete "Opintojaksolla opit …")
  modes                                  [{title, text}]: how much guidance the investigations give
  report                                 [{title, text}]: the sections of the course's report template
  prepare                                [{id, why}]: published Ruukkilabra chapters to study first, by lesson id;
                                         linked only where the language published the chapter, never a broken link
  authors                                optional: the course's authors, shown under its title
  language                               optional: the language its units are written in (FY14: "en"); the course page
                                         of every language says so and links to the units in that language's folder
  translations                           optional: the languages its units are also published in, each unit translated
                                         into content/<lang>/units/<id>/ and reviewed there (FY9: ["en", "fi-easy"],
                                         teacher 2026-11-04 "tunnit pitää olla en ja selkosuomi"; scripts/units.py); the
                                         course page of such a language links each unit's own version once it is
                                         published, the source language's page until then
  chapters                               optional: [{title, question, units: [{id, title}]}], the course's chapters and
                                         their units (scripts/units.py) in teaching order, shown as chapter cards (scripts/cardgrid.py);
                                         a unit not yet published is named as coming; a unit with "optional": true is marked ★ (optional extra material)
  sessions                               optional: about how many lessons the course is taught in; the front page
                                         says "about N lessons" instead of counting the units (FY14: 16)
  overview                               optional: one paragraph after the chapters' lead (FY14: sessions, ★, Fotoni)
  road                                   optional: {title, question, labels{goals,core,task,further,link}, sessions[8-ish], extras}: the
                                         start of a course page, "Your Road to Fusion" (FY14, work queue 97.3): the course's
                                         sessions in teaching order, each {title, question, goals (2-3), core [unit ids],
                                         task {unit, title}, further [unit ids], link (to the course's main question)};
                                         extras [{title, units}] are the other parts (French, Fotoni). Every text is in the
                                         course's own language, so the pages of every language say the same; every unit is a
                                         unit of the course's chapters and stands once (road_html, validate)
  mixer                                  optional: true links the YO-sekoitin page (scripts/mixer.py) from the course
                                         page and has build.py build it in every language that publishes the course
  quotes                                 optional: [{author, paragraphs, lang?, highlight?}], students' own words about the course
                                         (with highlight: that sentence in view, the whole account behind a button),
                                         shown after the description as written (only typos fixed, teacher 2026-11-08);
                                         lang marks a quote kept in its own language on a page of another
  photos                                 optional: [{src, alt, width, height, caption?, wide?}], pictures in assets/pics/<code>/ (src
                                         "pics/<code>/<file>"), faces cropped out (teacher 2026-11-08); photos_heading
                                         optional, the section's heading (default site.local_photos)
  kind_note                              optional: false leaves out the note "Tämä on lukiokohtainen opintojakso …"
                                         (Kilparobotiikka, teacher 2026-11-08 "poista tuo kappale")
  front_line                             optional: the front page's line for the course instead of its subtitle (LUMA-tutor:
                                         subtitle "Tiede kuuluu kaikille.", the front page keeps its one-sentence description)
  front_title                            optional: a course without a course code shows its title in the code's place
                                         (green) and this short title after it on the front page, like Ahjo's rows
                                         (LUMA-tutor, Kilparobotiikka; teacher 2026-11-12)
  hidden                                 optional: true keeps the course off the site (no front-page tile, no course page) while
                                         its units are written; load(registry=True) and units.py still see it
  theme                                  optional: "kiviruukki" = the page in Kiviruukin lukio's colours and fonts with
                                         the header symbol in them, like the Ahjo pages (Kilparobotiikka, teacher 2026-11-08);
                                         "csi" = the Kiviruukki CSI course's graphite, navy and teal (templates/site.css "csi-theme", 81.2 B1)
  chapters[].hidden                      optional: true keeps a chapter (a technical one, the CSI zero test) off the course page;
                                         units.py still needs the unit in a chapter
  pathway                                investigation ids in the course's order; the course page lists its published
                                         investigations in this order, any others after them by title
  python scripts/local_courses.py        validate the registry (also run by build.py and test_home.py)
"""
import json, re, sys, pathlib, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import i18n
import jaksot

REGISTRY = "local-courses.json"
STATUSES = ("planning", "pilot", "building", "ready")        # add one (and its lang key site.local_status_<status>) when a course needs it; "ready" shows no status box (teacher 2026-11-01)
TEXT_FIELDS = ("title", "subtitle", "school", "description")
esc = lambda s: _h.escape(str(s), quote=True)


# The courses without a course code, in the teacher's order after the numbered ones (teacher 2026-11-12: LUMA-tutor
# first, then Kilparobotiikka); a code not listed here comes after them.
UNNUMBERED = ("LUMATUTOR", "KILPAROBO")


def order(code):
    """Sort key of a course code: its letters, then its number as a number (FY9 < FY10 < FY14); the courses without a
    number (UNNUMBERED) after them in the teacher's order."""
    if code in UNNUMBERED: return ("~", UNNUMBERED.index(code))
    if code == "CSI": return ("FY", 14.5)   # right after FY14, before the other courses (teacher 2026-12-13: the CSI tile after the FY courses)
    m = re.fullmatch(r"([A-Za-z]*)(\d*)", code)
    return (m.group(1), int(m.group(2) or 0)) if m else ("~~" + code, 0)


def label(code):
    """The code shown beside a course's name: a real course code (FY10) only, never an internal one (KILPAROBO), as
    Ahjo's course_name does."""
    return code if code.startswith("FY") else ""


# Ahjo's three courses are in the registry (71.9, B 354: school, theme, status, descriptions in every language) but their
# pages, tiles and links are Ahjo's own (scripts/ahjo.py, ahjo.json), so load() leaves them out and nothing builds
# AHJO1.html or a second tile; load(registry=True) and validate() see them.
AHJO_CODES = ("AHJO1", "AHJO2", "DRONELABRA")


def tiled(c):
    """Whether the front page has a tile for the course: a course whose chapters are all hidden has none yet (CSI until its
    first visible chapter; its course page is still built). A course without chapters keeps its tile."""
    return not c.get("chapters") or any(not ch.get("hidden") for ch in c["chapters"])


def load(lang=i18n.SOURCE, registry=False):
    """{code: course} published in lang: the Finnish registry with that language's texts over it. A test copy of the
    project without the registry has no local courses. Ahjo's courses (AHJO_CODES) and a course with "hidden": true (Kiviruukki
    CSI until its theme and the teacher's go-ahead, work queue 81.1) only with registry=True: no tile, no course page."""
    src = ROOT / REGISTRY
    if not src.is_file(): return {}
    # In course-number order (teacher 2026-11-04 "kurssit numeroiden mukaisessa järjestyksessä"): FY9 before FY10, FY14
    base = dict(sorted(((k, v) for k, v in json.loads(src.read_text()).items() if not k.startswith("_") and (registry or (k not in AHJO_CODES and not v.get("hidden")))), key=lambda kv: order(kv[0])))
    if lang == i18n.SOURCE: return base
    tr = ROOT / "content" / lang / REGISTRY
    tr = {k: v for k, v in json.loads(tr.read_text()).items() if not k.startswith("_")} if tr.is_file() else {}
    return {k: dict(base[k], **tr[k]) for k in base if k in tr}


def planned(lang=i18n.SOURCE):
    """The school's planned courses (teacher 2026-11-04): [{icon, title, text}] from the registry's "_planned", shown greyed
    out and unlinked on the front page under the school's own courses, as they have no content yet. A language's own
    content/<lang>/local-courses.json "_planned" replaces the Finnish list; a language without one shows the Finnish."""
    for f in ([ROOT / "content" / lang / REGISTRY] if lang != i18n.SOURCE else []) + [ROOT / REGISTRY]:
        if f.is_file() and "_planned" in (d := json.loads(f.read_text())): return d["_planned"] + jaksot.planned(lang)   # and the planned units of jaksot/ (scripts/jaksot.py, 2026-11-12)
    return []


def validate(curriculum):
    """Error lines for the Finnish registry: codes apart from the national modules, required texts, known statuses,
    prepare ids that are lessons of curriculum.json."""
    errs = []; lessons = {l["id"] for k, m in curriculum.items() if not k.startswith("_") for l in m.get("lessons", [])}
    for code, c in load(registry=True).items():
        if not re.fullmatch(r"[A-Z][A-Za-z]*\d*", code): errs.append(f"{REGISTRY} {code}: a code is letters then digits (FY10, MS1)")
        if code in curriculum: errs.append(f"{REGISTRY} {code}: the code of a national module in curriculum.json")
        errs += [f"{REGISTRY} {code}: no {f}" for f in TEXT_FIELDS + ("status",) if not str(c.get(f, "")).strip()]
        if c.get("status") not in STATUSES: errs.append(f"{REGISTRY} {code}: status {c.get('status')!r} is not one of {STATUSES}")
        for p in c.get("prepare", []):
            if p.get("id") not in lessons: errs.append(f"{REGISTRY} {code}: prepare id {p.get('id')!r} is not a lesson of curriculum.json")
            if not p.get("why"): errs.append(f"{REGISTRY} {code}: prepare {p.get('id')} has no why")
        lang = c.get("language")
        if lang is not None and lang not in i18n.languages(): errs.append(f"{REGISTRY} {code}: language {lang!r} is not a site language")
        tr = c.get("translations", [])
        if tr and not (isinstance(tr, list) and lang): errs.append(f"{REGISTRY} {code}: translations is a list of languages, beside the course's language")
        errs += [f"{REGISTRY} {code}: translation {t!r} is not a site language other than {lang!r}" for t in (tr if isinstance(tr, list) else []) if t == lang or t not in i18n.languages()]
        seen = set()
        for i, ch in enumerate(c.get("chapters", []), 1):
            if not (ch.get("title") and ch.get("question") and isinstance(ch.get("units"), list)): errs.append(f"{REGISTRY} {code}: chapter {i} needs title, question and units")
            for u in ch.get("units", []):
                if not (u.get("id") and u.get("title")): errs.append(f"{REGISTRY} {code}: chapter {i}: a unit needs id and title")
                elif u["id"] in seen: errs.append(f"{REGISTRY} {code}: unit {u['id']} is listed twice")
                seen.add(u.get("id"))
        if c.get("chapters") and not lang: errs.append(f"{REGISTRY} {code}: a course with chapters of units names their language")
        for i, q in enumerate(c.get("quotes", [])):
            if not (q.get("author") and q.get("paragraphs") and all(str(x).strip() for x in q["paragraphs"])): errs.append(f"{REGISTRY} {code}: quotes[{i}] needs author and paragraphs")
            if q.get("lang") is not None and q["lang"] not in i18n.languages(): errs.append(f"{REGISTRY} {code}: quotes[{i}] lang {q['lang']!r} is not a site language")
            if "highlight" in q and not (isinstance(q["highlight"], str) and q["highlight"].strip()): errs.append(f"{REGISTRY} {code}: quotes[{i}] highlight is one sentence of the account")
        for i, ph in enumerate(c.get("photos", [])):
            if not (ph.get("src") and ph.get("alt") and ph.get("width") and ph.get("height")): errs.append(f"{REGISTRY} {code}: photos[{i}] needs src, alt, width and height")
            elif not (ROOT / "assets" / ph["src"]).is_file(): errs.append(f"{REGISTRY} {code}: photos[{i}] {ph['src']} is not in assets/")
        if c.get("road"):
            errs += road_errors(code, c)
        if c.get("theme") not in (None, "kiviruukki", "csi"): errs.append(f"{REGISTRY} {code}: theme {c['theme']!r} is not 'kiviruukki' or 'csi'")
        for f in ("modes", "report"):
            errs += [f"{REGISTRY} {code}: {f}[{i}] needs title and text" for i, x in enumerate(c.get(f, [])) if not (x.get("title") and x.get("text"))]
    from module_icons import ICONS
    for lang in i18n.languages():
        for i, x in enumerate(planned(lang)):
            if not (x.get("title") and x.get("text")): errs.append(f"{REGISTRY} _planned[{i}] ({lang}): needs title and text")
            if x.get("icon") not in ICONS: errs.append(f"{REGISTRY} _planned[{i}] ({lang}): icon {x.get('icon')!r} is not in module_icons.ICONS")
    return errs


ROAD_LABELS = ("goals", "core", "task", "further", "link")


def road_errors(code, c):
    """Error lines for a course's "road" (97.3): texts present, 2-3 goals, every unit one of the course's own units and
    placed once, the task a unit of its own session, no field outside the list."""
    r = c["road"]; errs = []; where = f"{REGISTRY} {code}: road"
    units = {u["id"] for ch in c.get("chapters", []) for u in ch["units"]}
    if not (r.get("title") and r.get("question")): errs.append(f"{where} needs title and question")
    labels = r.get("labels", {})
    errs += [f"{where}: label {k!r} is missing" for k in ROAD_LABELS if not str(labels.get(k, "")).strip()]
    seen = set()
    def place(ids, what):
        for i in ids:
            if i not in units: errs.append(f"{where}: {what} {i!r} is not a unit of the course")
            elif i in seen: errs.append(f"{where}: {what} {i!r} is placed twice")
            seen.add(i)
    for n, s in enumerate(r.get("sessions", []), 1):
        w = f"{where}.sessions[{n}]"
        ch = c.get("chapters", [])
        if n <= len(ch) and ch[n - 1]["title"] != s.get("title"): errs.append(f"{w}: title {s.get('title')!r} must equal chapter {n}'s title {ch[n - 1]['title']!r}")
        errs += [f"{w}: no {f}" for f in ("title", "question", "link") if not str(s.get(f, "")).strip()]
        if not 2 <= len(s.get("goals", [])) <= 3: errs.append(f"{w}: 2-3 goals, not {len(s.get('goals', []))}")
        if not s.get("core"): errs.append(f"{w}: no core unit")
        place(s.get("core", []) + s.get("further", []), f"session {n} unit")
        t = s.get("task") or {}
        if not (t.get("unit") in s.get("core", []) and str(t.get("title", "")).strip()): errs.append(f"{w}: task needs a title and a unit of its core")
    for x in r.get("extras", []):
        if not (x.get("title") and x.get("units")): errs.append(f"{where}: an extra needs title and units")
        place(x.get("units", []), "extra unit")
    if r.get("sessions") and seen != units: errs.append(f"{where}: units not placed: {sorted(units - seen)}")
    return errs


def head_icon(code, c):
    """The icon beside the course's title: the front page's tile, or on a page in Kiviruukin lukio's theme the picture
    alone, inline without the tile's background and border, like the Ahjo course pages (teacher 2026-11-08)."""
    import module_icons
    if c.get("theme") != "kiviruukki": return module_icons.img(code, 56, "mod-head-icon")
    svg = re.sub(r'<rect x="0\.5" y="0\.5" width="47" height="47" rx="12"[^>]*/>', "", module_icons.file(code).read_text(), count=1)
    svg = re.sub(r"<title>.*?</title>", "", svg, count=1).strip()
    return svg.replace("<svg ", '<svg class="mod-head-icon mod-head-plain" aria-hidden="true" focusable="false" ', 1)


def head_rest(c, T):
    """The course page's notes and description (the closing box of a page with the FY9 start block, about_html)."""
    status = c["status"]
    return ((f'<p class="notice local-kind" role="note">{T("site.local_distinct", school=esc(c["school"]))}</p>' if c.get("kind_note", True) else "")
            + (f'<p class="notice local-status" role="note"><strong>{T("site.local_status_" + status)}.</strong> {T("site.local_status_note_" + status)}</p>' if status != "ready" else "")
            + (f'<p class="local-authors">{T("units.authors")}: {esc(", ".join(c["authors"][:-1]) + " " + T("units.and") + " " + c["authors"][-1] if len(c["authors"]) > 1 else c["authors"][0])}</p>' if c.get("authors") else "")
            + (f'<p class="notice local-language" role="note">{T("units.language_note_" + c["language"])}</p>' if c.get("language") and c["language"] != T.lang and T.lang not in c.get("translations", []) else "")
            + f'<p class="local-desc">{esc(c["description"])}</p>')


def head_split(code, c, T):
    """(top, notes) of a course page drawn from a unit (71.5, B2): the title block (icon, name, line), and the status and
    language notes as ONE notice, which the unit's page puts below its picture and intro, so that on a phone the
    first view is the picture and the sentence about the course. Same texts and meaning as head(); the description
    is the page's meta line (the intro says it on the page)."""
    top = f'<div class="mod-head">{head_icon(code, c)}<div><span class="eyebrow">{label(code) + " · " if label(code) else ""}{T("site.local_course_kind")}</span><h1>{esc(c["title"])}</h1></div></div>' \
          f'<p class="lead">{esc(c["subtitle"])}</p>'
    status = c["status"]
    kind = f'<p class="notice local-kind" role="note">{T("site.local_distinct", school=esc(c["school"]))}</p>' if c.get("kind_note", True) else ""
    parts = ([f'<strong>{T("site.local_status_" + status)}.</strong> {T("site.local_status_note_" + status)}'] if status != "ready" else []) \
        + ([T("units.language_note_" + c["language"])] if c.get("language") and c["language"] != T.lang and T.lang not in c.get("translations", []) else [])
    authors = (f'<p class="local-authors">{T("units.authors")}: {esc(", ".join(c["authors"][:-1]) + " " + T("units.and") + " " + c["authors"][-1] if len(c["authors"]) > 1 else c["authors"][0])}</p>' if c.get("authors") else "")
    notes = kind + (f'<p class="notice local-status" role="note">{" ".join(parts)}</p>' if parts else "") + authors
    return top, notes


def head(code, c, T, start=""):
    """The course page's title block: icon, name, line, notes and description (also Kilparobotiikka's start page)."""
    status = c["status"]
    import module_icons
    top = f'<div class="mod-head">{head_icon(code, c)}<div><span class="eyebrow">{label(code) + " · " if label(code) else ""}{T("site.local_course_kind")}</span><h1>{esc(c["title"])}</h1></div></div>' \
          f'<p class="lead">{esc(c["subtitle"])}</p>'
    rest = ((f'<p class="notice local-kind" role="note">{T("site.local_distinct", school=esc(c["school"]))}</p>' if c.get("kind_note", True) else "")
           + (f'<p class="notice local-status" role="note"><strong>{T("site.local_status_" + status)}.</strong> {T("site.local_status_note_" + status)}</p>' if status != "ready" else "")
           + (f'<p class="local-authors">{T("units.authors")}: {esc(", ".join(c["authors"][:-1]) + " " + T("units.and") + " " + c["authors"][-1] if len(c["authors"]) > 1 else c["authors"][0])}</p>' if c.get("authors") else "")
           + (f'<p class="notice local-language" role="note">{T("units.language_note_" + c["language"])}</p>' if c.get("language") and c["language"] != T.lang and T.lang not in c.get("translations", []) else "")
           + f'<p class="local-desc">{esc(c["description"])}</p>')
    if start:   # FY9 (33.1; 68.1): the way in comes first; description, scope and status go to the closing box (about_html)
        return top + start
    return top + rest


def photos_html(c, T, heading=True):
    """The course's photo grid (heading=False: without its h2, under another section)."""
    out = ""
    if c.get("photos"):                  # pictures of the course's events, cropped so that no face shows (teacher 2026-11-08)
        out += ((f'<h2 id="kuvia">{esc(c.get("photos_heading") or T("site.local_photos"))}</h2>' if heading else '') + '<div class="local-photos">'
                + "".join(f'<figure class="local-photo{" wide" if p.get("wide") else ""}"><img src="{esc(p["src"])}" alt="{esc(p["alt"])}" width="{p["width"]}" height="{p["height"]}" loading="lazy" decoding="async">'
                          + (f'<figcaption>{esc(p["caption"])}</figcaption>' if p.get("caption") else "") + '</figure>' for p in c["photos"])
                + '</div>')
    return out


def quotes_html(c, T, heading=True):
    """The students' quotes (heading=False: without their h2)."""
    out = ""
    if c.get("quotes"):                  # students' own words (teacher 2026-11-08), a Finnish quote marked so on other pages
        out += f'<h2 id="kokemuksia">{T("site.local_quotes")}</h2>' if heading else ''
        for q in c["quotes"]:
            lang = f' lang="{q["lang"]}"' if q.get("lang") and q["lang"] != T.lang else ""
            whole = "".join(f"<p>{esc(x)}</p>" for x in q["paragraphs"])
            if q.get("highlight"):   # one sentence of the account in view, the whole of it behind "Lue koko kokemus" (teacher 2026-11-12: five accounts on one page)
                out += (f'<figure class="local-quote local-quote-hl"><blockquote{lang}><p class="local-quote-lead">{esc(q["highlight"])}</p></blockquote>'
                        f'<figcaption>– {esc(q["author"])}</figcaption>'
                        f'<details class="local-quote-more"><summary>{T("site.local_quote_more")}</summary><blockquote{lang}>{whole}</blockquote></details></figure>')
                continue
            out += (f'<figure class="local-quote"><blockquote{lang}>{whole}</blockquote>'
                    f'<figcaption>– {esc(q["author"])}</figcaption></figure>')
    return out


# ---- FY9's course page (work queue 68.1, mockup C9 in docs/audits/2026-12-08-fy9-kurssisivu-mockupit.md) -----------------

TOPIC_ICONS = ("theme:koe", "FY3", "FY4", "FY5", "FY6", "FY8", "theme:harjoituskoe")   # the seven topics in order: the front page's course icons (FY3-FY6, FY8) and the two new ones (assets/shared/theme-icons/)
TOPIC_SPAN = {2: 2, 5: 2, 6: 2}   # tiles 3, 6 and 7 are two columns wide (0-based): with the chart (2) the rows of four columns are 2+1+1, 2+1+1 and 2+2, no gap
DONUT = (("FY1", 4, "#7d9a86"), ("FY2", 9, "#d9b26a"), ("FY3", 24, "#b85f2a"), ("FY4", 25, "#1a4b2e"),
         ("FY5", 27, "#2f74b5"), ("FY6", 22, "#a9d1f0"), ("FY7", 24, "#a97a35"), ("FY8", 25, "#dfe6d5"))   # tasks of the yo physics exams K2019-S2026 by main module (docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md section 6)


def whole_percents(counts):
    """Whole percentages that add up to 100: the largest remainder, a tie to the larger count (68.1: FY1 2, FY2 5, FY3 15, FY4 16, FY5 17, FY6 14, FY7 15, FY8 16)."""
    tot = sum(counts); low = [n * 100 // tot for n in counts]
    rest = sorted(range(len(counts)), key=lambda i: (-(counts[i] * 100 % tot), -counts[i], i))[:100 - sum(low)]
    return [v + (i in rest) for i, v in enumerate(low)]


def inline_icon(spec, size, cls="fy9-topic-ico"):
    """A topic's icon inline without the file's cream square and title, decorative (module_icons.inline for a course, a theme icon for a topic of its own)."""
    import module_icons
    if not spec.startswith("theme:"): return module_icons.inline(spec, size, cls)
    f = ROOT / "assets" / "shared" / "theme-icons" / f"{spec[6:]}.svg"
    svg = re.sub(r'<rect x="0\.5" y="0\.5" width="47" height="47" rx="12"[^>]*/>', "", f.read_text(), count=1)
    svg = re.sub(r"<title>.*?</title>", "", svg, count=1).strip()
    return re.sub(r'<svg ([^>]*?)width="48" height="48"', rf'<svg class="{cls}" aria-hidden="true" focusable="false" \1width="{size}" height="{size}"', svg, count=1)


def donut_html(T):
    """The yo exam's division by module as a ring (SVG, no script): the arcs by the exact shares, the legend with whole percentages and the module's name,
    so colour is never the only information."""
    import math
    tot = sum(n for _, n, _ in DONUT); pct = whole_percents([n for _, n, _ in DONUT])
    R, r, a0, arcs = 50, 32, -math.pi / 2, ""
    for code, n, col in DONUT:
        a1 = a0 + 2 * math.pi * n / tot; big = 1 if a1 - a0 > math.pi else 0
        pt = lambda rad, a: f"{60 + rad * math.cos(a):.2f} {60 + rad * math.sin(a):.2f}"
        arcs += f'<path d="M{pt(R, a0)}A{R} {R} 0 {big} 1 {pt(R, a1)}L{pt(r, a1)}A{r} {r} 0 {big} 0 {pt(r, a0)}Z" fill="{col}" stroke="#fffdf8" stroke-width="1.2"/>'
        a0 = a1
    legend = "".join(f'<li><span class="fy9-sw" style="background:{col}"></span><b>{code}</b> {p}&nbsp;%</li>' for (code, _, col), p in zip(DONUT, pct))
    alt = T("coach.donut_alt", n=tot) + ": " + ", ".join(f"{c} {p} %" for (c, _, _), p in zip(DONUT, pct))
    return (f'<section class="fy9-donut" aria-labelledby="fy9-donut-h"><h3 id="fy9-donut-h">{T("coach.donut_title")}</h3><div class="fy9-donut-row">'
            f'<svg viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="{esc(alt)}" focusable="false">{arcs}'
            f'<text x="60" y="59" text-anchor="middle" class="fy9-d-n">{tot}</text><text x="60" y="73" text-anchor="middle" class="fy9-d-t">{T("coach.donut_n")}</text></svg>'
            f'<ul class="fy9-legend">{legend}</ul></div><p class="fy9-src">{T("coach.donut_src")}</p><p class="fy9-src fy9-note">{T("coach.donut_note")}</p></section>')


def topics_html(c, T, hrefs, lang_attr):
    """The topics as tiles of different sizes (no gaps), each with its icon beside its name and its lessons as a list; on a phone every tile but the first is closed."""
    import units
    out = ""
    for i, ch in enumerate(c["chapters"]):
        lessons = ""
        for j, u in enumerate(ch["units"], 1):
            num = T("site.chapter_n", n=f"{i + 1}.{j}"); title = f'<span{lang_attr}>{esc(u["title"])}</span>' if lang_attr else esc(u["title"])
            star = f' <span class="tag">★ {T("units.optional_mark")}</span>' if u.get("optional") else ""
            if u["id"] in hrefs: lessons += f'<li class="live"><span class="l-num">{num}</span> <a href="{hrefs[u["id"]][1]}">{title}</a>{star}</li>'
            else: lessons += f'<li class="soon"><span class="l-num">{num}</span> <span class="ch-title">{title}</span>{star} <span class="tag">{T("site.lesson_coming")}</span></li>'
        ico = inline_icon(TOPIC_ICONS[i], 36) if i < len(TOPIC_ICONS) else ""
        out += (f'<details class="fy9-topic" open data-span="{TOPIC_SPAN.get(i, 1)}"><summary>{ico}<span class="fy9-tt"><h3{lang_attr}>{i + 1} · {esc(ch["title"])}</h3>'
                f'<span class="ch-range">{T.count("units.row_units", len(ch["units"]))}</span></span></summary><ul class="fy9-lessons">{lessons}</ul></details>')
    return f'<div class="fy9-topics" id="unit-cards">{donut_html(T)}{out}</div>'


def road_intro(c, T, i, hrefs, lang_attr=""):
    """Chapter i's opening on the course page (97.20, teacher 2026-12-20): the chapter's question, "You will learn to" with
    its goals and its task, from road.sessions[i-1] (session i is chapter i, same title: road_errors), under the chapter's
    row over its cards. The cards below are the one list of the lessons; the optional ones carry the star."""
    r = c.get("road") or {}; ss = r.get("sessions", [])
    if i > len(ss): return ""
    s = ss[i - 1]; L = r["labels"]; t = s["task"]
    titles = {u["id"]: u["title"] for ch in c["chapters"] for u in ch["units"]}
    task = (f'<a href="{hrefs[t["unit"]][1]}">{esc(t["title"])}</a>' if t["unit"] in hrefs else f'<span>{esc(t["title"])}</span> <span class="tag">{T("site.lesson_coming")}</span>')
    return (f'<div class="ch-intro"{lang_attr}><p class="ch-q">{esc(s["question"])}</p><h4>{esc(L["goals"])}</h4><ul>'
            + "".join(f"<li>{esc(g)}</li>" for g in s["goals"]) + f'</ul><p class="ch-task"><strong>{esc(L["task"])}:</strong> {task}</p></div>')


def about_html(c, T, chapters, published):
    """The page's closing box (68.1: Tietoa opintojaksosta, Opintojaksolla opit and Valmistaudu jo nyt in one closed part): the description and notes, the goals in two columns, the chapters to prepare as chips."""
    body = head_rest(c, T)
    if c.get("goals"):
        body += f'<h3 id="tavoitteet">{T("site.local_goals")}</h3><ul class="local-goals">' + "".join(f"<li>{esc(g)}</li>" for g in c["goals"]) + "</ul>"
    if c.get("prepare"):
        items = ""
        for p in c["prepare"]:
            mod, title = chapters[p["id"]]
            name = (f'<a href="{p["id"]}.html" title="{esc(p["why"])}">{esc(title)}</a>' if f'{p["id"]}.html' in published
                    else f'<span title="{esc(p["why"])}">{esc(title)}</span> <span class="tag">{T("site.lesson_coming")}</span>')
            items += f'<li><span class="mod-code">{mod}</span> {name}</li>'
        body += f'<h3 id="valmistaudu">{T("site.local_prepare")}</h3><ul class="local-prepare">{items}</ul>'
    return f'<details class="fy9-about" id="fy9-about"><summary>{T("coach.about")}</summary>{body}</details>'


def page_body(code, c, T, chapters, published, investigations=(), guides_html="", course_units=(), coach=("", "")):
    """The course landing page. chapters: lesson id -> (module code, title) in this language; published: the page
    names this language built. Planned parts say so, and a chapter not published here is named without a link."""
    out = head(code, c, T, coach[0] + coach[1] if c.get("coach") else "") + ("" if c.get("coach") else coach[0]) + photos_html(c, T) + quotes_html(c, T)   # coach: the FY9 coach's row under the heading and its tile (scripts/valmentaja.py)
    if c.get("coach") and c.get("chapters"):   # FY9 (68.1, mockup C9): tiles of different sizes, the progress view after them, one closing box
        lang_attr = f' lang="{c["language"]}"' if c.get("language") and c["language"] != T.lang and T.lang not in c.get("translations", []) else ""
        hrefs = {u: (ul, href) for u, ul, href in course_units}
        out += f'<h2 id="chapters">{T("units.chapters")}</h2>' + topics_html(c, T, hrefs, lang_attr) + "<!--fy9-progress-->"
        if T.lang in c.get("translations", []):
            out += "".join(f'<p class="unavailable" id="unavailable-{u["id"]}" role="note" tabindex="-1">{T("site.unavailable_note", title=esc(u["title"]))}</p>'
                           for ch in c["chapters"] for u in ch["units"] if hrefs.get(u["id"], (T.lang,))[0] != T.lang)
        return out + about_html(c, T, chapters, published)
    shown = [(i, ch) for i, ch in enumerate(c.get("chapters", []), 1) if not ch.get("hidden")]   # a hidden chapter (the CSI zero test) is not on the page
    if shown:                            # the course's chapters and their units (scripts/units.py) as cards (scripts/cardgrid.py,
        import cardgrid, units           # teacher 2026-11-04): a section per chapter with its question, a card per unit with
        hrefs = {u: (ul, href) for u, ul, href in course_units}   # its opening illustration and question; a unit still coming is dashed
        lang_attr = f' lang="{c["language"]}"' if c.get("language") and c["language"] != T.lang and T.lang not in c.get("translations", []) else ""
        css = ROOT / "assets" / "units" / code.lower() / "units.css"
        if css.is_file(): out += f'<link rel="stylesheet" href="units/{code.lower()}/units.css">'
        out += (f'<h2 id="chapters">{T("units.chapters")}</h2>'
                + ("" if c.get("coach") else f'<p class="section-lead">{T("units.chapters_lead")}</p>'      # FY9 (work queue 40.3): no lead paragraphs under the heading
                   + (f'<p class="section-lead local-overview">{esc(c["overview"])}</p>' if c.get("overview") else "")))
        items = ""
        for i, ch in shown:
            # the course's chapter on a row of its own over its units, with their count (teacher 2026-11-10; the heading
            # only, no question under it, teacher 2026-11-08)
            items += cardgrid.theme_row(f'{i} · {esc(ch["title"])}', T.count("units.row_units", len(ch["units"])), h_attrs=lang_attr,
                                        intro=road_intro(c, T, i, hrefs, lang_attr))
            for j, u in enumerate(ch["units"], 1):
                lab = ""
                num = T("site.chapter_n", n=f"{i}.{j}"); title = f'<span{lang_attr}>{esc(u["title"])}</span>' if lang_attr else esc(u["title"])
                star = (f'<span class="tag">★ {T("units.optional_mark")}</span>') if u.get("optional") else ""
                if u["id"] in hrefs:             # the version linked: this language's, else the source language's (units.py)
                    ul, href = hrefs[u["id"]]; src = units.folder(u["id"], ul) / "unit.md"
                    text = src.read_text() if src.is_file() else ""
                    why = cardgrid.md_question(text); q_attr = f' lang="{ul}"' if ul != T.lang else ""
                    items += cardgrid.card(num, title, href, f'<span{q_attr}>{why}</span>' if q_attr and why else why, cardgrid.hero(text), star, lab=lab)
                else:
                    items += cardgrid.card(num, title, None, tags=star + f'<span class="tag">{T("site.lesson_coming")}</span>', lab=lab)
        out += cardgrid.grid(items, ' id="unit-cards"')
        if T.lang in c.get("translations", []):      # where a language link from a unit this language lacks lands (build.py link_languages)
            out += "".join(f'<p class="unavailable" id="unavailable-{u["id"]}" role="note" tabindex="-1">{T("site.unavailable_note", title=esc(u["title"]))}</p>'
                           for ch in c["chapters"] for u in ch["units"] if hrefs.get(u["id"], (T.lang,))[0] != T.lang)
    if c.get("mixer"):                   # the YO-sekoitin: every exam-style task of the site (scripts/mixer.py)
        out += (f'<h2 id="sekoitin">{T("mixer.course_heading")}</h2><p class="section-lead">{T("mixer.course_lead")}</p>'
                f'<ul class="lessons practice-link"><li class="live"><a href="yo-sekoitin.html">{T("mixer.title")}</a></li></ul>')
    if not c.get("coach"): out += coach[1]   # the FY9 coach's tile is at the top of the page (work queue 40.3)
    if investigations:                   # the course's published investigations: canonical pages it refers to, never copies
        import investigations as inv     # the bank with its filter (teacher 2026-10-31)
        order = {i: n for n, i in enumerate(c.get("pathway", []))}
        investigations = sorted(investigations, key=lambda x: (order.get(x[0], len(order)), x[1]["title"]))
        out += (f'<h2 id="tutkimukset">{T("investigation.course_heading")}</h2><p class="section-lead">{T.count("investigation.course_lead_n", len(investigations))} '
                f'{T("investigation.bank_note")}</p>' + inv.bank(T, investigations, T.lang))
    out += guides_html                   # the TVT-ohjeet the investigations link to (scripts/guides.py), right after them
    if c.get("goals"):
        out += (f'<h2 id="tavoitteet">{T("site.local_goals")}</h2>' + ("" if c.get("coach") else f'<p class="section-lead">{T("site.local_goals_note")}</p>')
                + '<ul class="local-goals">' + "".join(f"<li>{esc(g)}</li>" for g in c["goals"]) + "</ul>")
    if c.get("themes"):
        out += (f'<h2 id="eteneminen">{T("site.local_themes")}</h2><p class="section-lead">{T("site.local_themes_lead")}</p><ol class="lessons">'
                + "".join(f'<li class="soon"><span class="l-num">{i}</span><span>{esc(t)}</span></li>'
                          for i, t in enumerate(c["themes"], 1)) + "</ol>")
    if c.get("modes"):
        out += (f'<h2 id="tyotavat">{T("site.local_modes")}</h2><p class="section-lead">{T("site.local_modes_lead")}</p><dl class="local-modes">'
                + "".join(f'<dt>{esc(m["title"])}</dt><dd>{esc(m["text"])}</dd>' for m in c["modes"]) + "</dl>")
    if c.get("report"):
        out += (f'<h2 id="tyoselostus">{T("site.local_report")}</h2><p class="section-lead">{T("site.local_report_lead")}</p><ol class="local-report">'
                + "".join(f'<li><strong>{esc(r["title"])}</strong>: {esc(r["text"])}</li>' for r in c["report"]) + "</ol>")
    if c.get("prepare"):
        items = ""
        for p in c["prepare"]:
            mod, title = chapters[p["id"]]
            name = (f'<a href="{p["id"]}.html">{esc(title)}</a>' if f'{p["id"]}.html' in published
                    else f'<span>{esc(title)}</span> <span class="tag">{T("site.lesson_coming")}</span>')
            items += f'<li><span class="mod-code">{mod}</span> {name}<span class="local-why">{esc(p["why"])}</span></li>'
        out += f'<h2 id="valmistaudu">{T("site.local_prepare")}</h2><p class="section-lead">{T("site.local_prepare_lead")}</p><ul class="local-prepare">{items}</ul>'
    return out


if __name__ == "__main__":
    errs = validate(json.loads((ROOT / "curriculum.json").read_text()))
    print("\n".join(errs) or f"{REGISTRY}: {len(load())} course(s) ok")
    sys.exit(1 if errs else 0)
