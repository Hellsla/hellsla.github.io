"""Render content/ folders into site/. Usage: python scripts/build.py [lesson-id | --all]

Without an argument only lessons whose reviews are current are built (scripts/reviews.py: state reviewed, or
legacy for a prototype lesson kept visible by the teacher), into site/ (committed, served by GitHub Pages).
The exercise set is reviewed on its own (exercises/, README "Exercises"): a published page shows the exercises
both reviewers last passed (reviews.published_exercises: the working tree, or an earlier commit while a new
version waits for review), and a note instead when no version has passed yet.
With a lesson id that lesson is built regardless of its state into the git-ignored preview/; with --all every
lesson is (CI uses this to test drafts too). So a draft can never end up in the published folder.
The plain build renders into site.tmp/, checks that every expected page is there and swaps it in only then,
so a failed build never leaves site/ incomplete. A lesson that is on the live site but whose reviews are no
longer current is left out with a WARNING (an annotation on CI), never silently.

Page anatomy (human decisions 2026-10-25 and 2026-10-26, CLAUDE.md "Lesson page"): the worked example is shown in
stages split by `<!-- vaihe -->` lines (staged_example; also `## Syventävä esimerkki`); the formula section `## Kaava: <law>` is headed by the
law's name (named_sections); a figure sits beside the paragraph it explains on a wide screen (fig_rows). Each
exercise gets a browser-side answer check and, its complete worked solution from solutions.md behind its
own "Näytä ratkaisu" button (teacher 2026-10-27: every exercise, meta.solutions "all"; scripts/check_solutions.py); the exercises close the page, after the exit ticket.
A lesson with inquiry.json (scripts/inquiry.py, docs/inquiry.md) is laid out as inquiry stages: the theory
sections, simulation and exit ticket are placed where the stages say. Without it (the classic layout) the
simulation goes after the formula section (before "## Esimerkki") or where lesson.md has a line `<!-- sim -->`.

Assets come from the course's folders (scripts/courses.py): a simulation folder assets/sims/<course>/<name>/ is
published whole at sims/<course>/<name>/ (sim.js, its sim.css and images; a shared one once, however many lessons use
it), and the pictures the text refers to (pics/<course>/<file>, shared/pics/<file>) at the same path under the
output folder, so every reference is relative and works on GitHub Pages under any base path. FY3's simulations
stay in their lesson folders and keep their <id>-sim.js URLs.
"""
import needs, fnmatch, hashlib, json, os, sys, re, shutil, pathlib, atexit, html as _h, markdown
import kemia
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from reviews import status as review_status, published_exercises, WorkTree
import esitykset, oppituntikalvot, virhe_saannot, rutiini_sivu, koetila, polku, haku, kaavahakemisto, simulaatiogalleria, media_tips, ahjo, answers_shown, figsize, jaksot, kaavat, kilparobo, lumatutor, assigned, booklets, korjaukset, cardgrid, concept_cards, courses, fbdspec, figcat, guides, i18n, inquiry, investigations, local_courses, mathlayout, mixer, module_icons, practice, simload, luvut, tavoitteet, tyomaara, reading_tips, stopthink, subpart, svgids, units, tablefit, valmentaja
from i18n import t as T
figcat.OWNER_CACHE = {}                        # the tree does not change during a build, and owner() lists every lesson folder per call

ROOT = pathlib.Path(os.environ.get("FYSIIKKALABRA_ROOT") or pathlib.Path(__file__).resolve().parents[1])   # tests build a copy
BASE_URL = "https://ruukkilab.fi/"
URL = BASE_URL                                 # where the language being built is published: site/, site/<lang>/
UP = ""                                        # from a page to site/: "" for Finnish, "../" for site/<lang>/
COURSES = {}                                   # content/<lang>/courses.json of the language being built
arg = sys.argv[1] if len(sys.argv) > 1 else None
build_all = arg == "--all"; only = None if build_all else arg
LIVE = ROOT / (os.environ.get("BUILD_SITE_DIR") or "site")   # the plain build swaps its render in here; BUILD_SITE_DIR (a folder under the root, git-ignored, e.g. site-local) keeps site/ untouched (work queue 0g PR 2)
SIM_LIBS = ["vendor/p5.min.js", "sim-embed.js"]   # a lesson's simulation loads these later (scripts/simload.py)
SITE = ROOT / ("preview" if (only or build_all) else "site.tmp")   # the plain build renders here and swaps it in at the end
if SITE.name == "site.tmp":
    if SITE.exists(): shutil.rmtree(SITE)             # leftover of an interrupted build
    SITE.mkdir()
    atexit.register(lambda: shutil.rmtree(SITE, ignore_errors=True))   # a failed build leaves nothing behind (already gone after the swap)
else:
    SITE.mkdir(exist_ok=True)                         # preview/ is shared by agents building at the same time, so it is never wiped
TPL = ROOT / "templates"
for f in ("site.css", "lesson.js", "sim-embed.js", "inquiry.js", "selfassess.js", "investigation.js", "invfilter.js", "padstore.js", "palautus.js", "readaloud.js", "kortit.js", "tehty.js", "omaarvio.js", "valmentaja.js", "koetila.js", "rutiini.js", "jatka.js", "mediafilter.js", "jakso-vaiheet.js", "projektit.js", "ahjo.js", "lumatutor.js", "offline.js", "kaikki.js", "siirto.js", "qr-siirto.js", "edistyminen.js", "poista.js", "virhe.js", "haku.js", "harjoittelu.js", "ohjaus.js"): shutil.copy(TPL / f, SITE / f)
(SITE / "kortit.js").write_text((TPL / "kortit.js").read_text().replace("/*FL_JOINTS*/", ",".join(json.dumps(f"{t[:n]}|{t[n:]}", ensure_ascii=False) for t, n in tablefit.JOINTS)))   # the cards hyphenate as tablefit.py does
card_files = concept_cards.publish(SITE)   # site/kortit/<module>.json, read by Käsitetakomo (scripts/concept_cards.py)
# p5 + KaTeX, no CDN needed. The read-aloud model and onnxruntime-web are not part of the site (teacher 2026-11-04,
# UI fix 3): they are in the repository Hellsla/ruukkilabra-models, copied into the published site's models/ folder
# when it is published, and loaded by readaloud.js from there (MODEL_BASE).
MODEL_DIRS = ("supertonic3-v1", "ort")
shutil.copytree(TPL / "vendor", SITE / "vendor", dirs_exist_ok=True, ignore=shutil.ignore_patterns(*MODEL_DIRS))
for _d in MODEL_DIRS: shutil.rmtree(SITE / "vendor" / _d, ignore_errors=True)
if booklets.DIR.is_dir():                                      # Vihkot: the printable course books (scripts/booklets.py)
    booklets.build_site(SITE / booklets.PUBLISHED)             # the A5 files
if (ROOT / "assets/shared/ahjo/aloitus").is_dir():             # Ahjo's starter files (scripts/ahjo.py STARTERS): models, sketches, templates
    shutil.copytree(ROOT / "assets/shared/ahjo/aloitus", SITE / "ahjo-aloitus", dirs_exist_ok=True)
if (ROOT / "assets/shared/laskuri").is_dir():                 # the school's standalone countdown page, ruukkilab.fi/laskuri (teacher 2026-11-10)
    shutil.copytree(ROOT / "assets/shared/laskuri", SITE / "laskuri", dirs_exist_ok=True)
if (ROOT / "assets/shared/prosessi").is_dir():                # the process page, ruukkilab.fi/prosessi (teacher 2026-11-19, work queue 23); no link from other pages
    shutil.copytree(ROOT / "assets/shared/prosessi", SITE / "prosessi", dirs_exist_ok=True)
if (ROOT / "assets/shared/esitykset").is_dir():               # the presentations, ruukkilab.fi/esitykset (teacher 2026-11-27, work queue 31); standalone like prosessi, no link from other pages
    shutil.copytree(ROOT / "assets/shared/esitykset", SITE / "esitykset", dirs_exist_ok=True)
    _es_errs = esitykset.build(SITE / "esitykset")            # the catalogue of the presentations: esitykset.json and the cards of index.html, made from the presentations (work queue 87.3; scripts/esitykset.py); the previews come in the `site` job of CI (scripts/esitykset_esikatselut.py)
    if _es_errs: sys.exit("ERROR: the presentations (scripts/esitykset.py):\n" + "\n".join(_es_errs))
if (ROOT / "assets/shared/theme-icons").is_dir():             # the chapter icons over the self-assessment map's columns (templates/omaarvio.js)
    shutil.copytree(ROOT / "assets/shared/theme-icons", SITE / "theme-icons", dirs_exist_ok=True)
if (ROOT / "assets/shared/brand").is_dir():                   # the Ruukkilabra logos and favicon (scripts/brand_logos.py); test copies may leave them out
    shutil.copytree(ROOT / "assets/shared/brand", SITE / "brand", dirs_exist_ok=True)
_kalvot = oppituntikalvot.write(SITE, only)                        # Finnish and English (B 879, B 914, B 928); the teacher's lesson slides, ruukkilab.fi/kalvot/<id> (work queue 87.20; scripts/oppituntikalvot.py): no link from any page, noindex, not in the sitemap
if (ROOT / "assets/units").is_dir():                          # the local courses' unit components (scripts/units.py)
    shutil.copytree(ROOT / "assets/units", SITE / "units", dirs_exist_ok=True)
if (ROOT / "assets/audio").is_dir():                          # recorded read-aloud (scripts/readaloud_audio.py): the manifests audio/fi/<page>.json, read by readaloud.js; the mp3 files are in Hellsla/ruukkilabra-audio and join the published site in the deploy
    shutil.copytree(ROOT / "assets/audio", SITE / "audio", dirs_exist_ok=True)
if (ROOT / "assets/shared/sim-esikatselu").is_dir():          # the simulations' preview pictures (scripts/sim_esikatselu.py, work queue 86.6); the gallery (86.7) shows them
    shutil.copytree(ROOT / "assets/shared/sim-esikatselu", SITE / "sim-esikatselu", dirs_exist_ok=True, ignore=shutil.ignore_patterns("manifest.json"))
if module_icons.DIR.is_dir():                                 # one icon per module (scripts/module_icons.py), front page and module pages
    shutil.copytree(module_icons.DIR, SITE / module_icons.PUBLISHED, dirs_exist_ok=True)
tpl = (TPL / "lesson.html").read_text()
page_tpl = (TPL / "page.html").read_text()
curriculum = json.loads((ROOT / "curriculum.json").read_text())
if local_courses.validate(curriculum): sys.exit("\n".join(local_courses.validate(curriculum)))
_ahjo_errs = ahjo.validate({l["id"] for k, m in curriculum.items() if not k.startswith("_") for l in m.get("lessons", [])}, set(investigations.ids()),
                           set(guides.ids()), [p["icon"] for p in local_courses.planned()], list(local_courses.load()),
                           {k: m["title"] for k, m in curriculum.items() if not k.startswith("_")})
if _ahjo_errs: sys.exit("ERROR: ahjo.json (scripts/ahjo.py):\n" + "\n".join(_ahjo_errs))
_jk_errs = jaksot.validate(module_icons.ICONS)   # every unit of jaksot/ has the same header (scripts/jaksot.py, teacher 2026-11-12)
if _jk_errs: sys.exit("ERROR: jaksot/ (scripts/jaksot.py):\n" + "\n".join(_jk_errs))
_kr_errs = kilparobo.validate({l["id"] for k, m in curriculum.items() if not k.startswith("_") for l in m.get("lessons", [])})
if _kr_errs: sys.exit("ERROR: kilparobo.json (scripts/kilparobo.py):\n" + "\n".join(_kr_errs))
_lt_errs = lumatutor.validate({l["id"] for k, m in curriculum.items() if not k.startswith("_") for l in m.get("lessons", [])})
if _lt_errs: sys.exit("ERROR: lumatutor.json (scripts/lumatutor.py):\n" + "\n".join(_lt_errs))


# Submission trial (teacher 2026-11-05): "Lataa kaikki ratkaisut" on the chapters of these courses in these languages
# only (templates/palautus.js; first FY3-1, then every FY3 chapter); the teacher's side is palautus/ (a local grading
# page or a Sheets-bound Apps Script), never part of the site.
SUBMISSION_LANGS = {"fi", "fi-easy", "en"}           # teacher 2026-11-06: also English
SUBMISSION_CHAPTER = re.compile(r"^(?:fy[1-8]|ke[1-7])-\d+$|^fy9-[a-z]+(-[a-z]+)*$")   # teacher 2026-11-06: every course FY1-FY8 (was FY3 only) and the FY9 review lessons (units); 2026-12-31: chemistry too (121.10)


def submits(lang, lesson_id):
    m = SUBMISSION_CHAPTER.match(lesson_id or "")
    return bool(m) and lang in SUBMISSION_LANGS


# Palautukset (teacher 2026-11-06): palautukset.json names the period and each group's Google Forms responder link. The
# chapters with the download button then get a "Palauta" link to palautukset.html, a page with one button per group.
# Only links: the site loads nothing from Google and receives no submission.
FORMS_FILE = ROOT / "palautukset.json"
FORMS_PAGE = "palautukset.html"
FORM_URL = re.compile(r"^https://(forms\.gle/[A-Za-z0-9]{6,40}|docs\.google\.com/forms/d/e/[A-Za-z0-9_-]{20,120}/viewform(\?usp=[a-z_]{1,20})?)$")


RETURN_CODES = courses.codes() + ["FY9"]   # the Palautukset page's courses: FY1-FY8 and the review course FY9 (teacher 2026-11-06)


def submission_forms():
    if not FORMS_FILE.is_file(): return None
    d = json.loads(FORMS_FILE.read_text())
    bad = lambda why: sys.exit(f"palautukset.json: {why}")
    if d.get("period") not in (1, 2, 3, 4, 5): bad("period must be 1-5")
    if not isinstance(d.get("year"), str) or not re.fullmatch(r"20\d\d-\d\d", d["year"]): bad("year must be like 2026-27")
    forms = d.get("forms")
    if not isinstance(forms, list): bad("forms must be a list")
    seen = set()
    for f in forms:
        if not isinstance(f, dict) or not isinstance(f.get("group"), str) or not re.fullmatch(r"[0-9A-Za-zÅÄÖåäö .-]{1,40}", f["group"]): bad(f"bad group in {f!r}")
        if not isinstance(f.get("url"), str) or not FORM_URL.match(f["url"]): bad(f"{f.get('group')}: the url must be a Google Forms responder link (https://forms.gle/...)")
        if f["group"].split(".")[0] not in RETURN_CODES: bad(f"{f['group']}: the group must start with a course code and a dot, e.g. FY3.2")
        if f["group"] in seen: bad(f"{f['group']} twice")
        seen.add(f["group"])
    return d if forms else None


FORMS = submission_forms()


# Guided self-assessment (teacher 2026-11-06, from his 2018 team sheet): in Itsearvio (#tarkista) the chapter's goals
# first and then every task get a level a-d or x (scripts/inquiry.py sa_fieldset, templates/inquiry.js part 8), kept on
# the student's device; the submission file carries only the goals' latest levels (templates/palautus.js, version 3,
# teacher 2026-11-06 evening). FY3 first, then FY1-FY8.
SELF_ASSESS_COURSES = {"FY1", "FY2", "FY3", "FY4", "FY5", "FY6", "FY7", "FY8", "FY9"} | {f"KE{i}" for i in range(1, 8)}   # teacher 2026-11-06: every chapter with the download button, then the review course FY9; 2026-12-31: chemistry


def self_assesses(lang, meta):
    return meta.get("course") in SELF_ASSESS_COURSES and submits(lang, meta.get("id"))


def submission_script(lang, lesson_id):
    if not submits(lang, lesson_id): return ""
    ret = f' data-return="{FORMS_PAGE}"' if FORMS and not courses.is_chemistry(lesson_id) else ""   # palautukset.json has physics groups only
    return f'<script src="palautus.js" data-chapter="{lesson_id}"{ret}></script>'


# Annetut tehtävät (teacher 2026-11-07, FY3 first): the teacher's assigned exercises of a module, by their ids in
# annetut.json (scripts/assigned.py). The pages mark them and templates/tehty.js keeps the student's "Tehty" ticks.
ASSIGNED = assigned.load()
ASSIGNED_IDS = assigned.flat(ASSIGNED)


GOAL_PER_OP = 45   # the progress graph's goal line (teacher 2026-11-07): 90 tasks in a 2 op module, 45 in a 1 op one
COURSE_FILE = {f"FY{i}" for i in range(1, 9)} | {f"KE{i}" for i in range(1, 8)}   # one work file per module (teacher 2026-11-07): FY1-FY8, KE1-KE7; FY9 keeps the chapter file


def self_goals(course, lid, lang):
    """The chapter's verbal self-assessment statements (Itsearvio's tavoite-1, -2, …) as plain text, for the module page's
    Oma itsearvio (templates/omaarvio.js): the same ones inquiry.sa_goals_html shows."""
    extra = inquiry.self_statements(lid, lang)
    if extra: return [inquiry.plain(x) for x in extra]
    inq = inquiry.load(courses.ROOT / "content" / ("fi" if lang == "fi-easy" else lang) / course / lid) or {}
    if inq.get("self_extra"): return [inquiry.plain(x) for x in inq["self_extra"]]
    return [inquiry.plain(T("inquiry.sa_goal_prefix") + " " + x) for x in inq.get("learn") or []]


def guidance_script(course, lid):
    """templates/harjoittelu.js (work queue 115) on the chapters of the course's goal map, with its texts; "" elsewhere."""
    mine = {g["id"].rsplit("-t", 1)[1]: g["main"] for g in goal_map(course) if g["id"].startswith(lid + "-t")}
    if not mine: return ""
    return f'<script src="harjoittelu.js" data-t="{esc(json.dumps(T("harjoittelu"), ensure_ascii=False))}" data-g="{esc(json.dumps(mine))}"></script>'


def goal_map(course):
    path = courses.ROOT / "tavoitteet" / f"{course.lower()}.json"
    return json.loads(path.read_text(encoding="utf-8"))["goals"] if path.is_file() else []


def guidance_module(course, lang):
    """The module page's part of the guidance trial (work queue 115, templates/ohjaus.js): the goal map by chapter, the
    running numbers of the mapped tasks and the texts; "" for a course without a goal map."""
    goals = goal_map(course)
    if not goals: return ""
    ids = [l["id"] for l in curriculum[course].get("lessons", [])]
    chapters, nums = {}, {}
    for g in goals:
        lid = g["id"].rsplit("-", 1)[0]
        if lid not in chapters:
            meta = next(m for m in (courses.ROOT / "content" / l / course / lid / "meta.json" for l in (lang, i18n.SOURCE)) if m.is_file())
            chapters[lid] = {"title": f'{T("site.chapter_n", n=ids.index(lid) + 1)} · {json.loads(meta.read_text(encoding="utf-8"))["title"]}', "goals": []}
            acts = inquiry.load(courses.ROOT / "content" / i18n.SOURCE / course / lid)["activities"]   # the ids are the same in every language
            boxes = {a["id"]: n for n, (a, _) in enumerate(inquiry.example_boxes(lid, [a for a in acts if a.get("stage") == "sovella"]), 1)}
            k = 0
            for items in (assigned.exercises(course, lid) or {}).values():
                for e in items: k += 1; nums[e["id"]] = f"{ids.index(lid) + 1}-{k}"
        chapters[lid]["goals"].append({"theory": bool(g["theory"]), "sim": g["sim"][0] if g["sim"] else "", "example": {"id": g["example"], "n": boxes[g["example"]]} if g["example"] else None, "id": g["id"], "main": g["main"], "secondary": g["secondary"]})
    data = {"t": T("harjoittelu"), "chapters": chapters, "nums": nums}
    return ('<script id="fl-ohjaus" type="application/json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + '</script><script src="ohjaus.js"></script>')


def theory_anchors(course, lid, md_text, folder):
    """An anchor span-teoria-tN at the place a goal of the map names (a ### heading or the start of a paragraph), for the
    module page's "Lue teoria". The map names it in Finnish; a translation is found by place (tavoitteet.place)."""
    wanted = [g for g in goal_map(course) if g["id"].startswith(lid + "-t") and g["theory"]]
    if not wanted: return md_text
    return tavoitteet.anchored((courses.ROOT / "content" / i18n.SOURCE / course / lid / "lesson.md").read_text(encoding="utf-8"), md_text, wanted)


def course_block(course, lang, only_ids=None):
    """The module's chapters and their exercise ids (#fl-course) for palautus.js's one work file per module (Tallenna
    työ tiedostoon, Avaa tallennettu työ, Palauta), with the assigned tasks for tehty.js (and the script when there are
    any). Empty outside FY1-FY8 or a language without submissions."""
    if course not in COURSE_FILE or lang not in SUBMISSION_LANGS: return ""
    chs = []
    mod = courses.entry(course)
    for n, l in enumerate(mod.get("lessons", []), 1):
        if only_ids is not None and l["id"] not in only_ids: continue   # chemistry: only published chapters have a column
        ex = assigned.exercises(course, l["id"])   # the ids are the same in every language
        if ex: chs.append({"id": l["id"], "n": n, "tasks": [e["id"] for items in ex.values() for e in items]})
        goals = self_goals(course, l["id"], lang)
        if goals and chs and chs[-1]["id"] == l["id"]: chs[-1]["goals"] = goals
    given = [i for ids in ASSIGNED.get(course, {}).values() for i in ids]
    data = {"course": course, "chapters": chs, "assigned": given, "goal": GOAL_PER_OP * mod.get("op", 2)}
    return ('<script id="fl-course" type="application/json">' + json.dumps(data, separators=(",", ":")) + "</script>"
            + ('<script src="tehty.js"></script>' if given else ""))


def progress_view(themes, given, block, always=False):
    """Näytä edistyminen (teacher 2026-11-07): Oma eteneminen (counter, bar, graph; tehty.js) and Oma itsearvio (the
    verbal statements and the fingerprint under the themes; omaarvio.js) behind one button, shown by the scripts. With
    assigned tasks (FY3) the counter is over them and their Tehty marks; otherwise over every task of the module, a
    task with a saved solution counting as done (FY1-FY9, no marks on the tasks)."""
    strings = {k: v for k, v in T("js").items() if k.startswith(("done_", "progress_", "palautus_", "work_", "selfmap_", "siirto_"))}
    strings.update({k: v for k, v in T("inquiry").items() if k in ("sa_a", "sa_b", "sa_c", "sa_d", "sa_x", "sa_x_short", "sa_a_short", "sa_b_short", "sa_c_short", "sa_d_short")})
    prog = (f'<section class="my-progress" id="oma-eteneminen" hidden><h2>{T("js.progress_title")}</h2>'
            '<p class="pm-count visually-hidden" aria-live="polite"></p><div class="pm-bar" role="progressbar" aria-valuemin="0"><span></span></div>'
            f'<div class="pm-graph" role="group" aria-label="{T("js.progress_graph")}"><div class="pm-chart"></div></div>'
            f'<p class="pm-note">{T("js.progress_note" if given else "js.progress_note_all")}</p></section>')
    mine = (f'<section class="my-selfmap" id="oma-itsearvio" data-themes="{esc(json.dumps(themes, ensure_ascii=False))}" hidden><h2>{T("js.selfmap_title")}</h2>'
            '<p class="sm-count visually-hidden" aria-live="polite"></p><div class="sm-map"></div></section>')
    # the button on one row with Tallenna työ tiedostoon and Avaa tallennettu työ (teacher 2026-11-08); it opens the
    # details below (its own summary hidden), so the work buttons stay beside it
    # always (FY9 course page, work queue 40.3): the view is open and has no button; the scripts only unhide it
    top = '' if always else f'<div class="my-top"><button type="button" class="my-toggle" aria-expanded="false" aria-controls="omat-tiedot" hidden>{T("js.progress_show")}</button></div>'
    return (top +
            f'<details class="my-wrap" id="omat-tiedot"{" open" if always else ""} hidden><summary>{T("js.progress_show")}</summary><div class="my-row">' + prog + mine + '</div></details>'
            '<script id="fl-strings" type="application/json">' + json.dumps({"js": strings}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
            + block + ("" if given else '<script src="tehty.js"></script>') + '<script src="omaarvio.js"></script><script src="siirto.js"></script><script src="qr-siirto.js"></script><script src="edistyminen.js"></script>')


def progress_section(course, lang, mod=None, only_ids=None):
    """The module page's own part (teacher 2026-11-07), after the heading, before the chapters: progress_view and the
    buttons Tallenna työ tiedostoon and Avaa tallennettu työ (palautus.js)."""
    block = course_block(course, lang, only_ids) + ("" if only_ids is not None else guidance_module(course, lang))
    if not block or (only_ids is not None and not only_ids): return ""   # a module with nothing published shows no empty grids
    ret = f' data-return="{FORMS_PAGE}"' if FORMS and not courses.is_chemistry(course) else ""
    themes = [{"t": th["title"], "first": th["first"]} for th in (mod or {}).get("themes", [])]
    view = progress_view(themes, bool(ASSIGNED.get(course)), block)
    return view.replace('</button></div>', '</button><div class="work-tools" id="oma-tyo" hidden></div></div>', 1) + f'<script src="palautus.js" data-course="{course}"{ret}></script>'


def kaikki_block():
    """Whole-work file (work queue 17b PR 1): the texts and scripts of Tallenna kaikki työni tiedostoon / Avaa kaikki
    työni tiedostosta on Tietosuoja (templates/kaikki.js; its place is <div id="kaikki-tyo"> in tietosuoja.md)."""
    strings = {k: v for k, v in T("js").items() if k.startswith("kaikki_") or k.startswith("siirto_") or k.startswith("poista_") or k in ("palautus_busy", "palautus_failed", "palautus_no_storage", "palautus_opened", "palautus_nothing",
                                                                                     "palautus_broken", "palautus_newer", "palautus_conflict", "palautus_open_failed")}
    return ('<script id="fl-kaikki" type="application/json">' + json.dumps(strings, ensure_ascii=False).replace("</", "<\\/") + "</script>"
            '<script src="padstore.js"></script><script src="kaikki.js"></script><script src="siirto.js"></script><script src="qr-siirto.js"></script><script src="edistyminen.js"></script><script src="poista.js"></script>')


FY9_THEME_ICONS = ("koe", "energia-lampo", "liike", "aallot", "sahko-magnetismi", "moderni", "harjoituskoe")   # the course's seven chapters in order (assets/shared/theme-icons/)


def local_progress(code, c, lang):
    """Näytä edistyminen on a local course's page (FY9, teacher 2026-11-07): its units' review tasks (sovella/tasks.json)
    and statements, the course's chapters as the themes. No work file: FY9 keeps its chapter files (palautus.js)."""
    if not c.get("chapters") or code != "FY9": return ""
    chs, themes, n = [], [], 0
    for ci, ch in enumerate(c["chapters"]):
        for k, u in enumerate(ch.get("units", [])):
            n += 1
            f = next((courses.ROOT / "content" / l / "units" / u["id"] / "sovella" / "tasks.json" for l in dict.fromkeys([lang, "fi"])
                      if (courses.ROOT / "content" / l / "units" / u["id"] / "sovella" / "tasks.json").is_file()), None)
            tasks = [t["id"] for t in json.loads(f.read_text()).get("tasks", [])] if f else []
            goals = inquiry.self_statements(u["id"], lang)
            if not tasks and not goals: continue
            if k == 0 or not themes or themes[-1]["t"] != ch["title"]: themes.append({"t": ch["title"], "first": u["id"], **({"icon": ("" if lang == i18n.SOURCE else "../") + f"theme-icons/{FY9_THEME_ICONS[ci]}.svg"} if ci < len(FY9_THEME_ICONS) else {})})
            chs.append({"id": u["id"], "n": n, "tasks": tasks, **({"goals": [inquiry.plain(x) for x in goals]} if goals else {})})
    if not chs: return ""
    block = '<script id="fl-course" type="application/json">' + json.dumps({"course": code, "chapters": chs, "assigned": [], "goal": GOAL_PER_OP * c.get("op", 2)}, separators=(",", ":")) + "</script>"
    return progress_view(themes, False, block, always=True)


def forms_title(): return T("site.returns_title", period=FORMS["period"], year=FORMS["year"])


def grading_file():
    """The running period's local grading page (palautus/arviointi-<year>-p<n>.html, scripts/palautus_tasks.py). It is
    generated and git-ignored (work queue 0h PR 2), and it is made from the built site, so the name comes from
    palautukset.json and the links to it do not wait for the file: the same site whether or not the file exists yet.
    CI (and a developer) runs palautus_tasks.py after build.py, which copies it into site/tyokalut/. Without a period,
    the newest file by name; None when there is none."""
    if FORMS: return ROOT / "palautus" / f"arviointi-{FORMS['year']}-p{FORMS['period']}.html"
    fs = sorted((ROOT / "palautus").glob("arviointi-*.html"))
    return fs[-1] if fs else None


def teacher_page_body(name, extra=""):
    """Työkalut (teacher 2026-11-08; in English too, teacher 2026-11-08 "tee työkalusivu myös enkuksi"): the classroom
    screen and the newest grading tool to download and the steps in short, texts in lang/<lang>.json "teacher". No
    student data: the tool reads the Drive zip on the teacher's own computer and keeps the points in that browser."""
    pal = f'<a href="{FORMS_PAGE}">{esc(forms_title())}</a>' if FORMS else esc(T("teacher.returns_page"))
    return (f'<h1>{esc(T("teacher.title"))}</h1>'
            f'<p class="lead">{esc(T("teacher.lead"))}</p>'
            + extra
            + f'<section class="teacher-tool"><h2>{esc(T("teacher.luokka_h"))}</h2><p>{esc(T("teacher.luokka_p"))}</p>'
            f'<p><a class="pad-btn" href="tyokalut/luokka/{"en/" if URL.endswith("/en/") else ""}index.html">{esc(T("teacher.luokka_open"))}</a></p></section>'   # Luokkahuonetyökalut (work queue 79.1b, named B 400; the separate classroom-screen card was removed in 79.4, B 422: Ruukkitaulu is one of the tools); the English page links the English start page
            + f'<section class="teacher-tool"><h2>{esc(T("teacher.grading_h"))}</h2>'
            f'<p>{esc(T("teacher.grading_p"))}</p>'
            f'<p><a class="pad-btn teacher-download" href="tyokalut/{esc(name)}" download="{esc(name)}">{esc(T("teacher.download", name=name))}</a></p>'
            f'<p>{esc(T("teacher.update_p"))}</p></section>'
            f'<section class="teacher-steps"><h2>{esc(T("teacher.steps_h"))}</h2><ol>'
            + "".join(f'<li>{T(f"teacher.step_{i}", returns=pal)}</li>' for i in range(1, 6)) + '</ol></section>'   # the steps keep their <i> and <b>
            + teacher_video()
            + teacher_pedagogy()
            + teacher_examples())


def teacher_pedagogy():
    """How the material guides study (work queue 37, teacher 2026-11-30 "Hyväksyn 37"): six short points between the video
    and the classroom screen; texts in lang/<lang>.json "teacher.pedagogy_*" (they keep their <b> and <code>)."""
    return (f'<section class="teacher-pedagogy"><h2>{esc(T("teacher.pedagogy_h"))}</h2>'
            f'<p>{esc(T("teacher.pedagogy_lead"))}</p><ul>'
            + "".join(f'<li>{T(f"teacher.pedagogy_{i}")}</li>' for i in range(1, 7)) + '</ul></section>')


def teacher_video():
    """The introduction video at the top of Työkalut (teacher 2026-11-15): narration and music, the picture timed to the
    narration. The page's own language when tyokalut/video/ has it (en), otherwise the Finnish one (fi, fi-easy). Never
    plays by itself and loads only when the viewer starts it (preload="none"); the captions are part of the picture."""
    name = next((n for n in (f"ruukkilabra-esittely-{T.lang}", f"ruukkilabra-esittely-{i18n.SOURCE}") if (TOOLS / "video" / f"{n}.mp4").is_file()), None)
    if not name: return ''
    return (f'<section class="teacher-video"><h2>{esc(T("teacher.video_h"))}</h2>'
            f'<video controls preload="none" playsinline width="1920" height="1080" poster="tyokalut/video/{name}.webp" aria-label="{esc(T("teacher.video_h"))}">'
            f'<source src="tyokalut/video/{name}.mp4" type="video/mp4"></video>'
            f'<p>{esc(T("teacher.video_p"))}</p></section>')


SHOTS = [("opiskelija", 1600, 702), ("opettaja-kooste", 1190, 1140), ("opettaja-sormenjalki", 1594, 656), ("opettaja-arviointi", 1600, 594)]   # captions: lang "teacher.shot_<name>"


def teacher_examples():
    """Example screenshots (teacher 2026-11-08): a student after six weeks and the grading view with 30 made-up students."""
    figs = []
    for name, w, h in SHOTS:
        if not (TOOLS / "kuvat" / f"{name}.webp").is_file(): continue
        cap = T(f"teacher.shot_{name}")
        figs.append(f'<figure class="teacher-shot"><img src="tyokalut/kuvat/{name}.webp" width="{w}" height="{h}" loading="lazy" '
                    f'alt="{esc(cap)}"><figcaption>{esc(cap)}</figcaption></figure>')
    return f'<section class="teacher-examples"><h2>{esc(T("teacher.examples_h"))}</h2>{"".join(figs)}</section>' if figs else ''


def return_title(code):
    """A course's name in this language on the Palautukset page: a curriculum course, or the local review course FY9."""
    if code in courses.codes(): return COURSES.get(code, {}).get("title") or courses.course(code)["title"]
    return ((local_courses.load(T.lang).get(code) or {}).get("title")) or (local_courses.load().get(code) or {}).get("title") or code   # a copy without the local courses (test_i18n)


def forms_page_body():
    """One section per course in curriculum order: the groups' form buttons, or a grey placeholder when the course has
    no forms this period (teacher 2026-11-06: one page for every course, updated when the period changes)."""
    natural = lambda g: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", g)]
    out = []
    for code in RETURN_CODES:
        fs = sorted((f for f in FORMS["forms"] if f["group"].split(".")[0] == code), key=lambda f: natural(f["group"]))
        links = ("".join(f'<a class="return-form" href="{esc(f["url"])}">{esc(f["group"])}</a>' for f in fs)
                 or f'<span class="return-none">{esc(T("site.returns_none"))}</span>')
        out.append(f'<section class="return-course{'' if fs else ' is-empty'}"><h2>{esc(code)} {esc(return_title(code))}</h2>'
                   f'<nav class="return-forms" aria-label="{esc(T("site.returns_aria", code=code))}">{links}</nav></section>')
    return (f'<h1>{esc(forms_title())}</h1>'
            f'<p class="lead">{esc(T("site.returns_lead"))}</p>'
            + "".join(out))


def ol_starts(html, text):
    """A numbered list that goes on from an earlier one ("4. ..." under the next ### heading) keeps its first number:
    markdown drops it, so the page restarted at 1 (work queue 4 batch 1, FY10 TVT guide). Reads the first number of every
    top-level numbered list from the source and gives the matching top-level <ol> a start attribute; when the two counts
    differ (a list made some other way), nothing is changed."""
    starts, in_ol, fence, blank = [], False, False, False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"): fence = not fence
        if fence: continue
        m = re.match(r"(\d{1,3})\. ", line)
        if m:
            if not in_ol: starts.append(int(m.group(1)))
            in_ol, blank = True, False
        elif not line.strip(): blank = True
        elif line.startswith((" ", "\t")): blank = False
        else:
            if blank or re.match(r"(#|[-*+] |>|<)", line): in_ol = False    # after a blank line a flush paragraph ends the list
            blank = False
    parts, depth, tops = re.split(r"(</?ol(?:\s[^>]*)?>)", html), 0, 0
    for t in parts:
        if t.startswith("<ol"):
            depth += 1; tops += depth == 1
        elif t == "</ol>": depth -= 1
    if all(x == 1 for x in starts) or tops != len(starts): return html
    depth, out, n = 0, [], 0
    for t in parts:
        if t.startswith("<ol"):
            depth += 1
            if depth == 1:
                if starts[n] != 1: t = f'<ol start="{starts[n]}">'
                n += 1
        elif t == "</ol>": depth -= 1
        out.append(t)
    return "".join(out)


def render_md(text, **kw):
    """Markdown -> HTML, with LaTeX kept out of markdown's reach, force-diagram specs drawn (scripts/fbdspec.py) and
    figures embedded by id (`<svg data-fig="fy5-2/lauta-voimat"></svg>`, figcat.embed) drawn in the page's language.
    ```latex fences become $$...$$; every $$...$$ and $...$ is swapped for a token first,
    so underscores, backslashes and asterisks inside maths are not read as markdown."""
    text = re.sub(r"```latex\n(.*?)```", lambda m: "\n$$" + m.group(1).strip() + "$$\n", text, flags=re.S)
    text = kaavat.as_html(text, T("lesson.extra_formula"))                         # ```kaavat: named formulas as a formula table
    text = kaavat.johda_html(text, T("lesson.derive"), T("lesson.derive_show"))   # ```johda: "Johda itse", the derivation behind a button
    text = stopthink.as_html(text, T("lesson.stop_think"), T("lesson.answer"))     # ```pysahdy: "Pysähdy ja mieti", a question and an openable answer
    text, fbds = fbdspec.render(text)                                              # ```voimakuvio specs -> drawn diagrams
    text, figrefs = figcat.embed(text)                                             # a model figure by id inside a solution step
    maths = []
    def stash(m):
        x = m.group(0)
        if x.startswith("$$"):                                                       # equals signs of a calculation in one column; a chain split by hand in the source is one row on a wide screen
            x = mathlayout.display_html(m.group(1), m.group(2) or "")                # "$$a = b$$." the mark belongs to the formula's last row, never alone on the next line
        else: x = mathlayout.split_list(x[1:-1]) or x                                # a list of values may wrap between its items
        maths.append(x); return f"MATHTOKEN{len(maths) - 1}X"
    text = re.sub(mathlayout.DISPLAY_OR_INLINE, stash, text, flags=re.S)
    html = markdown.markdown(text, extensions=["fenced_code", "tables"] + kw.get("extensions", []))
    html = ol_starts(html, text)
    html = fbdspec.restore(re.sub(r"MATHTOKEN(\d+)X", lambda m: maths[int(m.group(1))], html), fbds)
    return figcat.restore(html, figrefs, T.lang) if figrefs else html


UNIT = r"(?:N/kg|m/s²|m/s|km/h|kPa|MPa|Pa|°C|K|kN|N|kg|g|km|cm²|cm|mm|m³|m|s|min|h|kJ|J|kW|W|dm³|l|Hz|%)"


def nbsp_units(text):
    """A non-breaking space between a number and its unit in page text, so '9,81 m/s²' never breaks at the
    line end on a phone. Maths and inline SVG are stashed first, so LaTeX spacing and path data ("0,-80 s-18,…") are untouched."""
    maths = []
    def stash(m):
        maths.append(m.group(0)); return f"MATHTOKEN{len(maths) - 1}X"
    text = re.sub(r"<svg\b.*?</svg>|\$\$.*?\$\$|\$[^$\n]+?\$", stash, text, flags=re.S)
    text = re.sub(rf"(?<=\d) (?={UNIT}(?![\wäöå²³/]))", "\u00a0", text)
    text = re.sub(r"(?<=\S) = (?=[\d−\-+(])", "\u00a0=\u00a0", text)   # "s = 0,15 m" never breaks at the equals sign
    return re.sub(r"MATHTOKEN(\d+)X", lambda m: maths[int(m.group(1))], text)


STEP = "<!-- vaihe -->"
DEEPER = "Syventävä esimerkki"   # a second worked example in an optional box (fy5-14), staged like the first (teacher B 719)


def example_heading():
    """Regex of the <h2> of a staged section, before the page is split into activities: `## Esimerkki`, or the second
    example `## Syventävä esimerkki` (in English `## Extension example {Syventävä esimerkki}`, kept in data-section)."""
    return rf'<h2[^>]*>{re.escape(T("sections.Esimerkki"))}</h2>|<h2>{DEEPER}</h2>|<h2 data-section="{DEEPER}">[^<]*</h2>'


def staged_example(lesson_html):
    """Worked example in stages. In lesson.md the solution of `## Esimerkki` (and of `## Syventävä esimerkki`) is split by
    lines `<!-- vaihe -->`: the part before the first marker is the problem, each later part one stage of the solution.
    The page shows the problem and stage 1, and a button reveals the next stage (lesson.js). Without JavaScript, and in
    print, every stage is visible. The problem sits in its own framed box (.example-task), the steps under it in the
    reading column at every width (site.css .example, teacher 2026-11-03)."""
    def stage(m):
        if STEP not in m.group(2): return m.group(0)
        parts = [p.strip() for p in m.group(2).split(STEP)]
        n = len(parts) - 1
        steps = "".join(f'<div class="step" data-step="{i}"><p class="step-label">{T("lesson.example_step", i=i, n=n)}</p>{p}</div>'
                        for i, p in enumerate(parts[1:], 1))
        return (m.group(1) + f'<div class="example"><div class="example-task"><p class="example-label">{T("lesson.example_task")}</p>{parts[0]}</div>'
                f'<div class="worked" data-steps="{n}">{steps}'
                f'<p class="step-controls"><button type="button" class="next-step">{T("lesson.example_next")}</button> '
                f'<button type="button" class="all-steps">{T("lesson.example_all")}</button></p></div></div>')
    return re.sub(rf"({example_heading()})(.*?)(?=<h2|<section|\Z)", stage, lesson_html, flags=re.S)


BOX_SECTIONS = ("Yleinen virhekäsitys", "Tiivistelmä")


def boxed_section(piece):
    """A theory section as a closed <details> box: its heading becomes the summary (opens with Enter/Space), the rest the body."""
    m = re.match(r'<h3 class="theory-h">(.*?)</h3>(.*)\Z', piece, flags=re.S)
    if not m: return piece
    body = m.group(2).replace('class="fig-row side"', 'class="fig-row stack"')   # site.css stacks a unit inside a box; the class says what is rendered (fig_rows)
    return f'<details class="theory-box"><summary>{m.group(1)}</summary><div class="box-body">{body}</div></details>'


def named_sections(html):
    """`## Kaava: Lämpömäärä` is shown as "Lämpömäärä"; the key stays in data-section for the layout (inquiry.heading)."""
    def sub(m):
        key, shown = inquiry.heading(m.group(1))
        return f'<h2 data-section="{esc(key)}">{shown}</h2>' if shown != key else m.group(0)
    return re.sub(r"<h2>(.*?)</h2>", sub, html)


TBL = r"<table>(?:(?!</?table>).)*</table>"
PAIR = r'<div class="tbl-pair">(?:(?!</?div>).)*</div>'
PHOTO_FIG = r'<figure class="unit-photo"><img src="(?:pics/[a-z0-9]+|shared/pics)/[^"]+"[^>]*>(?:<figcaption>.*?</figcaption>)?</figure>'
FIG = re.compile(rf"(<p>(?:(?!</?p>|<svg).)*</p>|{TBL}|{PAIR}|<ul>(?:(?!<ul>).)*?</ul>|<ol>(?:(?!<ol>).)*?</ol>)\s*(<p><svg\b.*?</svg></p>|{PHOTO_FIG})", re.S)
PULL = re.compile(r'\s*(<p>(?:(?!</?p>|<svg).)*</p>|<h3[^>]*>.*?</h3>|<ul>(?:(?!<ul>).)*?</ul>|<ol>(?:(?!<ol>).)*?</ol>)(?!\s*(?:<p><svg|<figure class="unit-photo"))', re.S)
SMALL_TABLES = re.compile(rf"({TBL})\s*({TBL})", re.S)


def table_pairs(html):
    """Two small tables in a row (at most 9 rows and 3 columns each; fy3-8 α and γ) are one .tbl-pair: side by side
    when the column has room for both, one under the other on a phone (teacher 2026-11-13, work queue 8e)."""
    def small(t): return t.count("<tr") <= 9 and len(re.findall(r"<t[hd]\b", t.split("</tr>")[0])) <= 3
    def pair(m):
        return f'<div class="tbl-pair">{m.group(1)}{m.group(2)}</div>' if small(m.group(1)) and small(m.group(2)) else m.group(0)
    return SMALL_TABLES.sub(pair, html)


def fig_rows(html):
    """A figure or photograph with the paragraph, table or list it explains (NOTES.md §3 puts it right after that
    block), as one unit: the text first, then its figure (teacher 2026-10-27, "kuvien sijoittelu"). On a wide screen
    the two stand side by side, the text at the top of the row, when they are about as tall as each other (fig_side).
    A figure clearly taller than its text takes the paragraphs that follow it into the text column (up to three)
    until the two are about as tall; if the text is still far shorter, the figure stands under it. A figure under a
    long text stands under it too. A photograph with its caption stands in the right column the same way (teacher
    2026-11-13 and 2026-11-14, work queue 8e and 11 U3). The text that follows runs on beside what is left of the
    figure (fig_flow). On a phone and in print the figure is always under its text."""
    html = table_pairs(html)
    out, pos = [], 0
    while True:
        m = FIG.search(html, pos)
        if not m: break
        out.append(html[pos:m.start()])
        text, fig, end = m.group(1), m.group(2), m.end()
        # inside a closed box (details) site.css always stacks the unit (a grid there squeezed the text, fy3-6, fy7-14),
        # so the class says what is rendered: only a unit outside every box may be .side (fy5-9, fy5-12, 2026-11-20)
        before = "".join(out)
        in_box = before.count("<details") > before.count("</details>")
        # the steps of the worked example run in a narrower column under their problem (site.css .example; a grid there gave 298 px to the text): the unit stands stacked
        in_box = in_box or re.search(rf"(?:{example_heading()})(?:(?!<h2).)*\Z", before, flags=re.S) is not None
        side = False
        if not in_box:
            h, more = fig_height(fig), ""
            for _ in range(4):
                if h and text_height(text + more) / h >= 0.6: break
                nxt = PULL.match(html, end)
                if not nxt: break
                more, end = more + nxt.group(1), nxt.end()
            side = fig_side(text + more, fig)
            if not side:
                more, end = "", m.end()
        else: more = ""
        # the paragraphs a tall figure takes in stand after the figure in the source (fig-more), so a phone reads text, figure, more
        out.append(f'<div class="fig-row {"side" if side else "stack"}"><div class="fig-text">{text}</div><div class="fig">{fig}</div>'
                   + (f'<div class="fig-more">{more}</div>' if more else "") + '</div>')
        pos = end
    out.append(html[pos:])
    return fig_flow("".join(out))


FLOW_OPEN = re.compile(r'\s*<(p|ul|ol|h3|table|dl|div|aside|figure)\b([^>]*)>')


def block_at(html, pos):
    """(end, tag, attributes, html) of the element that starts at pos, or None."""
    m = FLOW_OPEN.match(html, pos)
    if not m: return None
    depth = 1
    for t in re.compile(rf"<(/?){m.group(1)}\b[^>]*?(/?)>").finditer(html, m.end()):
        depth += -1 if t.group(1) else 0 if t.group(2) else 1
        if not depth: return t.end(), m.group(1), m.group(2), html[pos:t.end()]
    return None


def flows(tag, attrs, chunk):
    """A block that may run on beside a taller figure (test_fig_row.py PULLABLE): text, lists, a subheading (### in
    lesson.md), tables, formulas, "Pysähdy ja mieti", a photograph, a figure that stands under its text. A new section
    (h2), a figure that stands side by side, a wide picture and anything else waits under the figure."""
    cls = (re.search(r'class="([^"]*)"', attrs) or [0, ""])[1]
    if tag in ("ul", "ol", "h3", "table"): return True
    if tag == "p": return "<svg" not in chunk
    if tag == "dl": return cls == "kaavat"
    if tag == "aside": return cls == "stop-think"
    if tag == "figure": return cls == "unit-photo"
    return cls.split()[:1] in (["johda"], ["eq-chain"], ["tbl-pair"]) or cls == "fig-row stack" and not re.search(r'class="fig-(cols|rows)[23]"', chunk)


def flow_height(chunk):
    """About how tall a flowed block is (text_height, plus the drawing or photograph it carries)."""
    figs = re.findall(r'<svg\b.*?</svg>|<figure class="unit-photo">.*?</figure>', chunk, flags=re.S)
    return text_height(re.sub(r'<svg\b.*?</svg>|<figure\b.*?</figure>', "", chunk, flags=re.S)) + sum(fig_height(f) for f in figs)


PHOTO_SHORT = 150   # px of the estimate the text may end above a figure and its photograph (check_layout figgap: 190)


def flow_after(html, pos, have, want):
    """(the blocks from pos that run beside a figure, the column's estimated height with them, where they end): as many
    as it takes for the column to reach want; a photograph never, it stands at the right of the text (fig_flow)."""
    flow = ""
    while have < want:
        nxt = block_at(html, pos)
        if not nxt or nxt[1] == "figure" or not flows(*nxt[1:]): break
        flow, have, pos = flow + nxt[3], have + flow_height(nxt[3]), nxt[0]
    return flow, have, pos


def fig_flow(html):
    """The text runs on beside a figure that is taller than it (teacher 2026-12-25, "pääseekö näistä ylimääräisistä
    rivivaihdoista eroon"): the blocks that follow a side-by-side unit move into its .fig-flow, under the text in the
    text column, until they are clearly taller than the figure. The column is as wide as the reading column, so a
    block too many looks as it did; the source order (text, figure, what follows) does not change, and outside the
    side-by-side layout .fig-flow is a plain block that changes nothing (site.css)."""
    out, pos = [], 0
    for m in re.finditer(r'<div class="fig-row side">', html):
        if m.start() < pos: continue
        end, _, _, row = block_at(html, m.start())
        fig = re.search(r'<div class="fig">(<p><svg\b.*?</svg></p>|<figure\b.*?</figure>)</div>', row, flags=re.S).group(1)
        have, tall = flow_height(row.replace(fig, "")), fig_height(fig)
        out.append(html[pos:m.start()])
        pos = end
        # a photograph that comes next in the source, while the text is still shorter than its figure, stands in the figure's
        # column under it: the reading order (text, figure, photograph, what follows) is the source's. Only when enough text
        # follows to run beside the two, and no .fig-more (it stands after .fig in the source and would be read after the photograph)
        nxt = block_at(html, pos)
        if nxt and nxt[1] == "figure" and flows(*nxt[1:]) and have < tall and 'class="fig-more"' not in row:
            both = tall + flow_height(nxt[3])
            if flow_after(html, nxt[0], have, both)[1] >= both - PHOTO_SHORT:
                row = row.replace(fig + "</div>", fig + nxt[3].strip() + "</div>", 1)
                pos, tall = nxt[0], both
        flow, _, pos = flow_after(html, pos, have, 1.6 * tall)
        out.append(row[:-len("</div>")] + f'<div class="fig-flow">{flow}</div></div>' if flow else row)
    out.append(html[pos:])
    return "".join(out)


SIDE_FIG = 26 * 16          # px: the figure column of a side-by-side unit (site.css .fig-row.side)
LINE, CHARS = 18 * 1.6, 72  # px per line and characters per line of the 38rem text column at 18 px (measured)


def text_height(html):
    """About how tall a block of text is in the reading column: its characters over the line length, maths counted
    by a third of its source, a table row 42 px, a list item a little extra for its spacing, a heading its line and
    its space. Two tables side by side are as tall as the taller one."""
    maths = sum(len(re.sub(r"\\[a-zA-Z]+|[{}\\_^$]", "", x)) * 3 for x in re.findall(r"\$[^$]*\$", html))   # a formula as long as it prints (commands and braces take no room), /3 below: it also takes less than the same number of letters
    plain = re.sub(r"<[^>]+>", " ", re.sub(r"\$[^$]*\$", "", html))
    rows = max((t.count("<tr") for t in re.findall(TBL, html, flags=re.S)), default=0) if "tbl-pair" in html else html.count("<tr")
    return ((len(" ".join(plain.split())) + maths / 3) / CHARS * LINE + rows * 42 + html.count("<li") * LINE * 0.4
            + html.count("<h3") * 40 + html.count("<p>") * 0.4 * LINE + html.count("$$") // 2 * 50)


def fig_height(fig):
    """The height of a figure in the 26 rem figure column: an SVG from its viewBox, a photograph from the size in
    photos.json with its caption (about 55 characters a line) and credit."""
    if fig.startswith("<figure"):
        ref = re.search(r'src="([^"]+)"', fig).group(1)
        c = photo_credits(ref)
        cap = re.sub(r"<[^>]+>", "", (re.search(r"<figcaption>(.*?)</figcaption>", fig, flags=re.S) or [0, ""])[1])
        return min(224, 384 * c["height"] / c["width"]) + (len(cap) / 42 + 2) * 21   # site.css figure.unit-photo: image at most 14 rem tall, 20 rem wide caption
    vb = re.search(r'viewBox="[\d.\s-]*?([\d.]+)\s+([\d.]+)"', fig)
    return SIDE_FIG * float(vb.group(2)) / float(vb.group(1)) + 24 if vb else 0   # + the figure's frame (padding, border, the animation button)


def fig_side(text_html, fig):
    """Side by side only when the text and the figure are of a similar height (0.55 to 1.3 times, measured against pages at 1280 and 1920 px; a photograph with its
    caption may be taller, 0.5: its caption belongs under it and a column of text beside it is enough)."""
    h = fig_height(fig)
    return bool(h) and (0.5 if fig.startswith("<figure") else 0.55) <= text_height(text_html) / h <= 1.3


PHOTO = re.compile(r'<figure class="unit-photo( wide)?"><img src="((?:pics/[a-z0-9]+|shared/pics)/[^"]+)"([^>]*)>(?:<figcaption>(.*?)</figcaption>)?</figure>', re.S)


def photo_credits(ref):
    """The credit of a photograph pics/<course>/<file> from that folder's photos.json (teacher 2026-11-03: FY1–FY3
    photos as in FY14): {file: {title, creator, source, licence, licence_url?, width, height, edit, checked}}; edit (crop, resize) and
    checked (the date the licence was checked) are the record, not shown."""
    f = courses.pic_source(ref).parent / "photos.json"
    data = json.loads(f.read_text()) if f.is_file() else {}
    c = data.get(ref.rsplit("/", 1)[1])
    if not c: sys.exit(f"{ref}: a photograph needs its credit in {f.relative_to(ROOT)} (title, creator, source, licence, width, height)")
    return c


def photos(html):
    """(html, credits section) of a lesson's photographs: each `<figure class="unit-photo"><img src alt><figcaption>`
    (class "unit-photo wide": a data map or chart that needs the column's width, 2026-11-03 FY2 temperature map)
    written in the text gets its size, lazy loading and a short credit under the caption from photos.json, and the
    page ends with the full credits (the FY14 units' form, scripts/units.py tail_html)."""
    used = []
    def one(m):
        wide, ref, attrs, cap = m.group(1) or "", m.group(2), m.group(3), m.group(4) or ""
        c = photo_credits(ref); used.append(c)
        credit = (f'{T("lesson.computed_by")}: {esc(c["creator"])}' if c.get("computed")      # a picture computed from a model (2026-11-07 FY5 ripple tank): no photo, no licence
                  else f'{T("lesson.photo_by")}: {esc(c["creator"])}, {esc(c["licence"])}')
        return (f'<figure class="unit-photo{wide}"><img src="{ref}"{attrs} width="{c["width"]}" height="{c["height"]}" loading="lazy" decoding="async">'
                f'<figcaption>{cap} <span class="photo-credit">{credit}</span></figcaption></figure>')
    html = PHOTO.sub(one, html)
    if not used: return html, ""
    items = "".join(f'<li><strong>{esc(c["title"])}</strong>. {esc(c["creator"])}. '
                    + (T("lesson.computed_note") if c.get("computed") else
                       f'<a href="{esc(c["source"])}">{T("units.credit_source")}</a>, '
                       + (f'<a href="{esc(c["licence_url"])}">{esc(c["licence"])}</a>' if c.get("licence_url") else esc(c["licence"])))
                    + "</li>" for c in used)
    return html, f'<section class="unit-credits" id="credits"><h2>{T("lesson.photos")}</h2><ul>{items}</ul></section>'


def fi(x):
    """Numbers with a decimal comma in page text (JSON keeps the point)."""
    return str(x).replace(".", T("format.decimal")).replace("-", "−") if isinstance(x, (int, float)) else str(x)   # true minus sign


def esc(s): return _h.escape(str(s), quote=True)


plain_tex = courses.plain_tex   # titles with LaTeX as plain text (tab, link previews)


def texts(html):
    """{{t:site.footer}} in a template -> the text in the language being built (lang/<lang>.json)."""
    html = re.sub(r"\{\{t:([\w.]+)\}\}", lambda m: esc(T(m.group(1))), html)
    if grading_file():   # Opettajalle in every language's footers, before Sivustosta (menu plan 2026-12-23: the header and the menu hold
        # only Moduulit, Näin opiskelet and Materiaalit; the footer's Työkalut link of 2026-11-08 led to the same page and is this one link now, teacher 2026-12-23)
        html = html.replace(f'<a href="{ABOUT}">', f'<a href="{TEACHER_PAGE}">{esc(T("site.teacher_nav"))}</a><a href="{ABOUT}">', 1)
    return html


def home_tile(href, icon, tag, title, question, chapters=()):
    """A front page tile (restyle 1a, teacher 2026-12-06, B 287): one link over the whole tile with the course's icon
    (inline, without the icon file's cream square) before its code or name (the tag), under them its title and its whole Miksi
    question (site.css lays them out; teacher 2026-12-06, option A).
    A course without a course code gives its name as the tag (local-courses.json "front_title", teacher 2026-11-12).
    `chapters` (restyle 1b): the course's published chapters in order as (file, number or None, title), carried in the
    tile's data-chapters so that templates/jatka.js can count the finished ones from this browser's own records without
    a request; the static page shows no count and no progress."""
    data = f' data-chapters="{esc(json.dumps([list(c) for c in chapters], ensure_ascii=False, separators=(",", ":")))}"' if chapters else ""
    return (f'<li><a class="tile" href="{href}"{data}>{module_icons.inline(icon, 32)}'
            f'<span class="mod-name">{f"""<span class="mod-code">{esc(tag)}</span> """ if tag else ""}<span class="mod-title">{esc(title)}</span></span>'
            f'<span class="mod-q">{esc(question)}</span></a></li>')


def ahjo_tiles(d, planned):
    """The front page's Ahjo tiles: Ahjo 1, Ahjo 2 and Dronelabra, each to its own course page (teacher 2026-11-08: "tässä
    pitäisi olla Ahjo 1 ja Ahjo 2"); the name and sentence from the course registry (local-courses.json "_planned"), the
    subtitle from ahjo.json, the icon from module-icons/."""
    out = ""
    for c in d["courses"]:
        p = next((p for p in planned if p.get("icon") == c["code"]), {"title": c["code"], "text": ""})
        out += home_tile(ahjo.course_page(c["code"]), c["code"], p["title"], c["subtitle"], p["text"])
    return out


def availability(done, n):
    """Concrete labels for a module: (main, extra), e.g. ("8 oppituntia", "") or ("2 oppituntia saatavilla", "14 tulossa").
    done is what this language's build published, never a hardcoded count. Physics and chemistry module pages."""
    if not done: return T.count("site.lessons_planned", n), ""
    if done == n: return T.count("site.lessons_all", done), ""
    return T.count("site.lessons_available", done), T.count("site.lessons_coming", n - done)


def resume_texts(chem=False):
    extra = {"last": "ruukkilabra:viimeisin-ke"} if chem else {}   # chemistry pages keep their own "opened last" (templates/jatka.js)
    return {**extra, "resume": T("site.resume"), "go": T("site.resume_go"), "stages": T("site.state_stages"), "started": T("site.state_started"), "stage": T("site.resume_stage"), "clear": T("site.resume_clear"), "clear_label": T("site.resume_clear_label"), "clear_confirm": T("site.resume_clear_confirm")}


def resume_box(chem=False):
    """Jatka (design audit 2026-11-10, P0-3): an empty row that templates/jatka.js fills from this browser's own record
    of started chapters; it stays hidden for a reader who has not started one, and without the script. On a module
    page; the front page's large tile does the same there (start_tile, restyle 1b)."""
    return f'<div class="resume" id="jatka" data-t="{esc(json.dumps(resume_texts(chem), ensure_ascii=False))}" hidden></div>'


def start_tile(href, num, title, chem=False):
    """The front page's large tile (restyle 1b, teacher 2026-12-06, B 287 decisions 1 and 2): in the static page the
    first published chapter and the one button Aloita, so the page is whole without scripts; templates/jatka.js turns
    it into "Olet tässä:" with the chapter to go on with, its stage, Jatka and Tyhjennä for a reader who has started.
    The tile is not a link: its one link is the button, stretched over the tile by site.css."""
    ch = T("site.home_chapters")
    t = dict(resume_texts(chem), here=T("site.home_here"), start=T("site.home_start"), done=T("site.home_done"),
             chapters=ch["other"], chapters_one=ch["one"], chapter_n=T("site.chapter_n", n="%n"))
    return (f'<div class="tile tile-start" id="jatka" data-t="{esc(json.dumps(t, ensure_ascii=False))}">'
            f'<p class="tile-start-text"><span class="mod-code">{esc(num)}</span><span class="tile-start-title" id="jatka-title">{esc(title)}</span></p>'
            f'<a class="button" href="{href}" aria-describedby="jatka-title">{esc(T("site.home_start"))}</a></div>')


def search_box(lang, autofocus=False):
    """The site search's field and empty result grid (work queue 86.2, templates/haku.js); hidden until the script runs."""
    t = {k: T("haku." + k) for k in ("none", "one", "other", "fail")}
    t["index"] = f"{haku.DIR}/{lang}.json"
    t["types"] = {"m": T("haku.modules"), "l": T("haku.chapters"), "k": T("haku.concepts"), "f": T("kaavat.title"), "s": T("simulaatiot.title"), "p": T("haku.pages")}
    n = "haku-q"
    return (f'<div class="haku" data-haku="{esc(json.dumps(t, ensure_ascii=False))}"{" data-focus" if autofocus else ""} hidden>'
            f'<label class="visually-hidden" for="{n}">{esc(T("haku.title"))}</label>'
            f'<input id="{n}" type="search" role="combobox" aria-haspopup="grid" aria-expanded="false" aria-controls="haku-r" aria-autocomplete="list" '
            f'autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="go" placeholder="{esc(T("haku.placeholder"))}">'
            f'<p class="visually-hidden" role="status"></p>'
            f'<div id="haku-r" class="haku-results" role="grid" aria-label="{esc(T("haku.results"))}" hidden></div></div>')


def shortcuts(out):
    """Pikalinkit (work queue 86.3): Simulaatiot and YO-kertaus, each when the language really has the page. Kaavat and
    Käsitetakomo are in the menu's Materiaalit (teacher 2026-12-23, templates/page.html and lesson.html)."""
    links = [(SIM_PAGE, T("simulaatiot.title")), ("FY9.html", T("haku.yo"))]
    items = "".join(f'<li><a href="{h}">{esc(n)}</a></li>' for h, n in links if h and (out / h).is_file())
    return f'<nav aria-label="{esc(T("haku.shortcuts"))}"><ul class="shortcuts">{items}</ul></nav>' if items else ""


ABOUT = "tietoa.html"
TEACHER_PAGE = "tyokalut.html"   # Työkalut (teacher 2026-11-08): the newest local grading page and the classroom screen, in every language
TOOLS = ROOT / "tyokalut"        # the classroom screen and its libraries (luokkanaytto.html, lib/), copied to site/tyokalut/
PRIVACY = "tietosuoja.html"   # Tietosuoja (teacher 2026-11-04): no student data, no cookies, what the browser keeps and why


def front_chrome(html):
    """The front page's own header (teacher 2026-11-03): no Moduulit link in its header, as the front page is the module
    list (teacher 2026-11-04). Sivustosta is in every page's footer (menu plan 2026-12-23; it was in this header 2026-11-04)."""
    html = re.sub(r'<a class="nav-modules" [^>]*>[^<]*</a>', "", html, count=1)
    return html


SIM_PAGE = None   # "simulaatiot.html" likewise (17f PR 2)
FORMULA_PAGE = None   # "kaavat.html" while a language's formula index is being built (build_language sets it; K9 links)
STUDY_ID = "nain-opiskelet"
STUDY_PAGE = STUDY_ID + ".html"   # a page of its own (teacher 2026-11-04: Lukuvinkit only the books, Näin opiskelet only the study tips)

# Line icons of the study guide (teacher 2026-11-08, renewed 2026-11-17): 24 x 24, drawn with the text colour, never the only
# carrier of a meaning (every icon sits beside its words, aria-hidden).
STUDY_ICONS = {
    "herata": "M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.1h5c0-.8.4-1.5 1.1-2.1A6 6 0 0 0 12 3z",
    "ennusta": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM9.6 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.2 1-1.2 1.8M12 16.8h.01",
    "tutki": "M9.5 3h5M10.5 3v6L5 18.5A1.5 1.5 0 0 0 6.3 21h11.4a1.5 1.5 0 0 0 1.3-2.5L13.5 9V3M8 15h8",
    "selita": "M12 6.5C9.5 4.8 6.5 4.6 3.5 5.5v13c3-.9 6-.7 8.5 1 2.5-1.7 5.5-1.9 8.5-1v-13c-3-.9-6-.7-8.5 1zM12 6.5v13",
    "sovella": "M5 4h14a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1zM8 9l1.3 1.3L11.8 8M14 9.5h3M8 15l1.3 1.3L11.8 14M14 15.5h3",
    "tarkista": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8 12.3l2.8 2.8 5.5-5.9",
    "retry": "M19.5 12.5a7.5 7.5 0 1 1-2.2-5.8M19.5 3.5v4.8h-4.8",
    "recall": "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zM8 20h8M12 16v4M10.2 8.6a2 2 0 1 1 2.8 1.8c-.6.3-1 .8-1 1.4M12 13.6h.01",
    "spaced": "M5 5h14a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zM4 9.5h16M8 3v4M16 3v4M8 13.5h.01M12 13.5h.01M16 13.5h.01M8 17h.01M12 17h.01",
    "mix": "M3 7h3.5c4 0 5 10 9 10H21M3 17h3.5c1.5 0 2.6-1 3.5-2.4M13.5 9.4C14.4 8 15.5 7 17 7h4M18 4l3 3-3 3M18 14l3 3-3 3",
    "fade": "M3 20h6v-5h6v-5h6V4",
    "explain": "M5 4.5h14a1 1 0 0 1 1 1v9.5a1 1 0 0 1-1 1h-7.5L7 19.5V16H5a1 1 0 0 1-1-1V5.5a1 1 0 0 1 1-1zM8 8.5h8M8 12h5",
    "errors": "M10.5 17a6.5 6.5 0 1 0 0-13 6.5 6.5 0 0 0 0 13zM15.5 15.5L21 21M8.3 10.5l1.6 1.6 2.9-3",
    "graph": "M4 3.5v16.5h16.5M7 16.5c2.5 0 3.5-8.5 6.5-8.5s3 5 6 5",
    "draw": "M4 20l1-4.2L15.6 5.2a2.1 2.1 0 0 1 3 3L8.2 19zM13.6 7.2l3 3",
    "talk": "M4 4.5h10a1 1 0 0 1 1 1V11a1 1 0 0 1-1 1H8.5L5 15v-3H4a1 1 0 0 1-1-1V5.5a1 1 0 0 1 1-1zM18 8.5h2a1 1 0 0 1 1 1V15a1 1 0 0 1-1 1h-1v3l-3.5-3H11a1 1 0 0 1-1-1v-1",
    "together": "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15.5 5.2a3 3 0 0 1 0 5.6M17 14.3c2.3.6 4 2.8 4 5.7",
    "theory": "M12 6.5C9.5 4.8 6.5 4.6 3.5 5.5v13c3-.9 6-.7 8.5 1 2.5-1.7 5.5-1.9 8.5-1v-13c-3-.9-6-.7-8.5 1zM12 6.5v13",
    "hint": "M9.5 18h5M10.5 21h3M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.1h5c0-.8.4-1.5 1.1-2.1A6 6 0 0 0 12 3z",
}
# The six steps of the path diagram, as the chapter's stage bar has them (Pohdinta 1 ... Esimerkit 5, Tehtävät 6, Testaa ja
# arvioi 7): step 5 covers the stage bar's 5 and 6, so its badge reads "5–6" and the numbers agree with the chapter's.
STUDY_STEPS = [("herata", "1"), ("ennusta", "2"), ("tutki", "3"), ("selita", "4"), ("sovella", "5–6"), ("tarkista", "7")]
STUDY_TIPS = ["recall", "spaced", "mix", "fade", "errors"]   # lang guide.tips in this order
STUDY_HELP = ["draw", "theory", "talk", "together"]                                       # lang guide.help in this order
STUDY_AI = ["draw", "hint", "graph", "explain", "recall"]                                   # lang guide.ai in this order
STUDY_FEEDBACK = ["hint", "errors", "retry", "graph"]                                     # lang guide.feedback in this order


# On a phone (a window under 40rem, the width where the tips go to one column) the groups of tips start closed, so the headings come
# first; a link to a group (#jumissa, #tekoaly) opens it. Without scripts they stay open.
STUDY_GROUPS_JS = ("<script>(function(){if(!window.matchMedia||!matchMedia('(max-width:40rem)').matches)return;"
                   "var g=document.querySelectorAll('details.study-group'),h=location.hash.slice(1);"
                   "for(var i=0;i<g.length;i++)if(g[i].id!==h)g[i].open=false;})()</script>")


def study_icon(name, cls="study-icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" focusable="false">'
            f'<path d="{STUDY_ICONS[name]}"/></svg>')


def study_guide():
    """Näin opit fysiikkaa, nain-opiskelet.html (teacher 2026-11-08, renewed 2026-11-17: "Näin opiskelet -sivun pedagoginen
    ja visuaalinen kehittäminen"): three parts. 1 Näin Ruukkilabrassa opiskellaan: the six steps as one diagram (an <ol>
    of six steps with line icons and arrows, 3 x 2 on a wide column, 2 x 3 on a phone) and the feedback loop under it; the
    chapter's stage numbers are the badges. 2 Näin opit tehokkaammin: eight study tips and a short help list (problem
    solving together, asking for help). 3 Näin hyödynnät palautetta ja arvioit osaamistasi: the teacher's feedback (written
    so that it holds for any teacher) and the self-assessment the chapters have. No promise of a step or a feature the
    chapters lack (lesson.html, inquiry stages)."""
    g = lambda k: T("guide." + k)
    def items(cls, icons, key, h="h3"):
        return f'<ul class="{cls}">' + "".join(f'<li>{study_icon(ic)}<div><{h}>{esc(t["title"])}</{h}><p>{esc(t["text"])}</p></div></li>'
                                              for ic, t in zip(icons, g(key))) + '</ul>'
    steps = "".join(f'<li>{study_icon(ic)}<span class="path-no"><span class="visually-hidden">{esc(g("stage_no"))} </span>{no}</span>'
                    f'<h3>{esc(s["title"])}</h3><p>{esc(s["text"])}</p></li>'
                    for (ic, no), s in zip(STUDY_STEPS, g("steps")))
    def group(gid, head, icons, key):
        """A group of the study tips as a card of its own (teacher 2026-12-02: "quite a lot of text and no space in between When you
        are stuck and If you use AI"): its heading (h3, the group's level) is the summary of a <details>, its items one level
        under it (h4). Open in the markup, so without scripts everything shows; on a phone the script below closes the groups
        and the headings come first. No new text: the heading is the lang file's own."""
        return (f'<details class="study-group" id="{gid}" open><summary><h3 class="study-sub">{esc(g(head))}</h3></summary>'
                f'{items("study-tips study-help", icons, key, "h4")}</details>')
    list_ = lambda key: "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in g(key)) + "</ul>"
    return (f'<section class="study-intro" id="{STUDY_ID}" aria-labelledby="h-study"><h1 id="h-study">{esc(g("title"))}</h1><p class="lead">{esc(g("lead"))}</p></section>'
            f'<section class="study-sec" id="polku" aria-labelledby="h-path"><h2 id="h-path">{esc(g("path_h"))}</h2>'
            f'<p class="section-lead">{esc(g("path_lead"))}</p>'
            f'<ol class="study-path">{steps}</ol>'
            f'<div class="path-loop">{study_icon("retry")}<div><h3>{esc(g("loop_title"))}</h3><p>{esc(g("loop_text"))}</p></div></div>'
            f'</section>'
            f'<section class="study-sec" id="vinkit" aria-labelledby="h-learn"><h2 id="h-learn">{esc(g("learn_h"))}</h2>'
            f'<p class="section-lead">{esc(g("learn_lead"))}</p>'
            + (f'<p class="study-more"><a href="{FORMULA_PAGE}">{esc(T("kaavat.link"))}</a></p>' if FORMULA_PAGE else "")
            + (f'<p class="study-more"><a href="{SIM_PAGE}">{esc(T("simulaatiot.link"))}</a></p>' if SIM_PAGE else "")
            + f'{items("study-tips", STUDY_TIPS, "tips")}'
            + group("jumissa", "help_h", STUDY_HELP, "help") + group("tekoaly", "ai_h", STUDY_AI, "ai")
            + STUDY_GROUPS_JS + '</section>'
            f'<section class="study-sec" id="palaute" aria-labelledby="h-feedback"><h2 id="h-feedback">{esc(g("feedback_h"))}</h2>'
            f'<div class="study-two"><div><h3>{esc(g("fb_h"))}</h3><p>{esc(g("fb_text"))}</p>'
            f'<p class="study-when">{esc(g("fb_when"))}</p>{list_("fb_list")}<p class="study-note">{esc(g("fb_note"))}</p></div>'
            f'<div><h3>{esc(g("sa_h"))}</h3><p>{esc(g("sa_text"))}</p><p class="study-when">{esc(g("sa_when"))}</p>{list_("sa_list")}'
            f'<p class="study-note">{esc(g("sa_note"))}</p></div></div></section>'
            f'<section class="study-end"><p>{esc(g("closing"))}</p><a class="study-cta" href="index.html#moduulit">{esc(g("cta"))}<span aria-hidden="true">→</span></a></section>')


def page(title, body, crumbs, name, description, main_class="reading", full_title=None):
    """A front or module page. Its <title> is "<title> — Ruukkilabra"; the front page passes full_title instead, so
    the site's name is not said twice."""
    head = full_title or f"{title} — {T('site.name')}"
    tpl_ = page_tpl
    if re.search(r"\$[^$\s][^$]*\$", body) or 'id="sim-root"' in body:   # a chapter title with a formula (curriculum.json "$pV = nRT$"): the lesson pages' KaTeX
        tpl_ = (tpl_.replace('<link rel="stylesheet" href="site.css">', '<link rel="stylesheet" href="vendor/katex/katex.min.css">\n<link rel="stylesheet" href="site.css">', 1)
                .replace("</body>", '<script src="vendor/katex/katex.min.js"></script><script src="vendor/katex/contrib/auto-render.min.js" '
                         'onload="renderMathInElement(document.querySelector(\'main\'),{delimiters:['
                         + ("{left:\'$$\',right:\'$$\',display:true}," if "$$" in body else "")      # an Ahjo guide's displayed calculation
                         + '{left:\'$\',right:\'$\',display:false}],throwOnError:false})"></script>\n</body>', 1))
    return rebase(texts(tpl_).replace("{{head_title}}", esc(head)).replace("{{title}}", esc(title)).replace("{{body}}", body).replace("{{crumbs}}", crumbs)
            .replace("{{main_class}}", main_class).replace("{{languages}}", languages_nav(name))
            .replace("{{description}}", esc(description)).replace("{{url}}", URL + name))


def description_of(meta, lesson_md):
    """The motivating question makes the best one-line description; fall back to the first goal."""
    words = "|".join(re.escape(T(k)) for k in ("lesson.why_marker", "lesson.what_marker"))
    m = re.search(rf"^> \*\*({words})\*\*\s*(.+)$", lesson_md, re.M)
    if m: return m.group(1) + " " + re.sub(r"[*_`]", "", m.group(2)).strip()
    goals = [re.sub(rf"^(LOPS \w+:|{re.escape(T('lesson.goal_note'))}:)\s*", "", g) for g in meta.get("goals", [])]
    return (meta["title"] + ". " + (goals[0] if goals else "")).strip()


def solution_html(text):
    """A stepwise solution on the page (teacher 2026-10-27, "laskuratkaisujen luettavuus"): every step a block of its
    own with its label on a line of its own, a long chain of equalities in aligned rows, the answer set apart from the
    reasons for its precision (scripts/mathlayout.py). The source keeps the one-line-per-step form NOTES.md §3 asks for."""
    body = mathlayout.solution_md(text, T("lesson.solution_display_steps"))
    return mathlayout.steps_html(nbsp_units(render_md(body, extensions=["nl2br"])), T("lesson.solution_answer_step"))


def example_md(lesson_md):
    """The worked examples' stages with their long chains in display rows, as in a solution (mathlayout)."""
    def stage(part):
        h = re.match(r"\s*\*\*([^*\n]+?)[:.]\*\*", part)
        if not h or h.group(1).strip() not in T("lesson.solution_display_steps"): return part
        body = mathlayout.display_chains(part[h.end():])
        return part[:h.end()] + ("\n\n" if body.startswith("<div") else " ") + body + "\n\n"   # a block is not set inside the label's paragraph
    def section(m):
        if STEP not in m.group(2): return m.group(0)
        return m.group(1) + STEP.join(stage(p) for p in m.group(2).split(STEP))
    heads = rf"{re.escape(T('sections.Esimerkki'))}|{DEEPER}|[^\n]*\{{{DEEPER}\}}"
    return re.sub(rf"^(## (?:{heads})\n)(.*?)(?=^## |\Z)", section, lesson_md, flags=re.S | re.M)


def solutions_of(text):
    """{exercise id: html} from solutions.md, one `## id` block each: every bold step (**Annettu:**, **Periaate:**, ...)
    starts a paragraph of its own so the steps read one by one on a phone; other line breaks are kept (nl2br)."""
    out = {}
    for block in re.split(r"^## ", text or "", flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        out[head.strip()] = solution_html(body)
    return out


def core_ids(ex):
    """The core exercises (teacher 2026-10-29, "harjoituspolku"): those marked `"core": true`, or, in a level where none
    is marked, the first two of levels 1 and 2. Level 3 is challenging practice, the rest additional practice."""
    out = set()
    for lvl, items in ex.items():
        marked = [e["id"] for e in items if e.get("core")]
        out |= set(marked) if any("core" in e for e in items) else ({e["id"] for e in items[:2]} if lvl[-1] in "12" else set())
    return out


NUM_CELL = re.compile(r"[−-]?\d+(?:\.\d+)?")


def exercise_text(text, pid):
    """An exercise's task text. A text in paragraphs (a blank line before each part a), b), c)) keeps them: the
    situation first (split like any long task, inquiry.task_text), then each paragraph as its own (a part "a) …" as a bold question),
    the last one carrying pid (the answer field's description). A text without blank lines renders as before."""
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    if len(paras) < 2: return inquiry.task_text(text, pid=pid)
    head = inquiry.task_text(paras[0])
    idattr = f' id="{esc(pid)}"'
    part = lambda p: "task ask" if re.match(r"[a-h]\)", p) else "task more"   # "a) …" is a question; "Vakiot: …" plain text (never a 2nd bare p.task: test_writepad)
    parts = [f'<p class="{part(p)}"{idattr if i == len(paras) - 2 else ""}>{p}</p>' for i, p in enumerate(paras[1:])]
    return head + "".join(parts)


def data_table(d):
    """An exercise's data ("data": {"caption", "columns", "rows"}, teacher 2026-11-04, aineistotehtävät): a measurement
    table the student reads, copies into a spreadsheet or fits. A cell that is a plain number is written with a point
    in the JSON (the same in every language) and shown with the page language's decimal sign; any other cell, the
    caption and the column heads are text with LaTeX."""
    cell = lambda c: str(c).replace(".", T("format.decimal")).replace("-", "−") if NUM_CELL.fullmatch(str(c)) else nbsp_units(str(c))
    cap = f'<caption>{nbsp_units(d["caption"])}</caption>' if d.get("caption") else ""
    head = "".join(f'<th scope="col">{nbsp_units(h)}</th>' for h in d["columns"])
    body = "".join("<tr>" + "".join(f"<td>{cell(c)}</td>" for c in r) + "</tr>" for r in d["rows"])
    return f'<table class="exp-table ex-data">{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def exercise_reason(e):
    """The second stage of a two-stage task (teacher 2026-11-05): the reason for the answer, chosen from options; after
    a multiple choice or after a number ("reasons" with its optional "reason_prompt")."""
    if not e.get("reasons"): return ""
    md = lambda t: nbsp_units(render_md(t))
    return inquiry.choice_html({"prompt": e.get("reason_prompt") or T("lesson.choose_reason"), "choices": e["reasons"]},
                               md, e["id"].rsplit("-L", 1)[0], e["id"] + "-why")


def exercise_choice(e):
    """A conceptual multiple-choice exercise ("choices", teacher 2026-11-04): the same component as an inquiry choice
    (inquiry.choice_html, inquiry.js: feedback for the chosen option, one change, then the correct one), in an
    exercise's place. Its answer and model solution open after "Olen tehnyt ratkaisun", like a written task's."""
    md = lambda t: nbsp_units(render_md(t))
    lid = e["id"].rsplit("-L", 1)[0]
    if e.get("statements"):                                    # true-or-false statements (teacher 2026-11-05)
        return inquiry.truefalse_html({"prompt": e.get("prompt") or T("lesson.choose_tf"), "statements": e["statements"]}, md, e["id"])
    if e.get("order"):                                         # putting items in order by a quantity (teacher 2026-11-05)
        return inquiry.order_html({"prompt": e.get("prompt") or T("lesson.choose_order"), "order": e["order"]}, md, lid, e["id"])
    layout = "figures" if any(c.get("figure") for c in e["choices"]) else "list"   # options drawn as graphs or force diagrams
    html = inquiry.choice_html({"prompt": e.get("prompt") or T("lesson.choose"), "choices": e["choices"], "layout": layout}, md, lid, e["id"])
    return html + exercise_reason(e)



def chapter_no(course, lid):
    """The chapter's number in its module: its place in curriculum.json's slots, the "Luku N" of the module page."""
    ids = [l["id"] for l in (courses.entry(course) or {}).get("lessons", [])]
    return ids.index(lid) + 1 if lid in ids else None


def number_label(num):
    """An exercise's running number "6-3" (chapter-exercise, teacher 2026-11-04): shown first in the exercise, read
    out with its word ("Tehtävä 6-3") (site.css keeps it on one line)."""
    return f'<span class="ex-num"><span class="visually-hidden">{T("lesson.exercise_word")} </span>{num}</span>'


def chapter_eyebrow(html, code, n):
    """'FY3 · Luku 6' over the page's title, so a student knows the number the exercises carry (6-1, 6-2, ...)."""
    if n is None: return html
    return html.replace("<h1>", f'<span class="eyebrow ch-no">{esc(code)} · {T("site.chapter_n", n=n)}</span><h1>', 1)


def exercise_html(e, solution_html, read=None, core=False, num=None, level=None):
    numeric = isinstance(e["answer"], (int, float))
    ans = nbsp_units(f"{fi(answers_shown.fallback(e['answer']) if numeric else e['answer'])} {e.get('unit', '')}".strip())
    if numeric and solution_html:                                                  # the solution's own rounded answer
        label = T("lesson.solution_answer_step")
        step = re.search(rf'<p class="sol-label">{re.escape(label)}</p>(.*?)</div>', solution_html, re.S)
        tex = answers_shown.shown(f"**{label}:** " + step.group(1).replace("\n", " "), label, e["answer"], e.get("tolerance", 0.02), subpart.asked(e["text"])) if step else None
        if tex: ans = f"${tex}$"
    check = ""
    if numeric:
        unit = esc(e.get("unit", ""))
        st = answers_shown.step(ans.strip("$"), e["answer"]) if ans.startswith("$") else None   # one unit in the shown answer's last digit; the check allows half of it
        check = (f'<form class="check" data-answer="{e["answer"]}" data-tol="{e.get("tolerance", 0.02)}" data-unit="{unit}"' + (f' data-step="{st:g}"' if st else "") + (' data-exact="1"' if e.get("exact") else "") + subpart.attrs(e["text"])
                 + (f" data-mistakes='{esc(json.dumps(e['mistakes'], ensure_ascii=False))}'" if e.get("mistakes") else "")
                 + (f" data-wrong='{esc(wrong)}'" if (wrong := virhe_saannot.page_data(e["id"], e.get("unit", ""))) else "") + ' novalidate>'
                 f'<input type="text" inputmode="decimal" autocomplete="off" enterkeyhint="done" aria-label="{esc(inquiry.answer_label(e.get("unit", "")))}" aria-describedby="{esc(e["id"])}-q" placeholder="?">'
                 + (f'<span class="unit">{unit}</span>' if unit else "")
                 + f'<button type="submit">{T("lesson.check")}</button><output aria-live="polite"></output></form>')
    model = figcat.figure_html(e["model_figure"], T.lang, read) if e.get("model_figure") else ""   # a drawing task's model diagram, inside the solution
    sol = f'<details class="solution"><summary>{T("lesson.solution")}</summary>{model}<div class="steps">{solution_html}</div></details>' if solution_html else ""
    fig = figcat.figure_html(e["figure"], T.lang, read) if e.get("figure") else ""   # a figure by its id (scripts/figcat.py)
    if e.get("data") and fig: fig = f'<div class="data-fig">{data_table(e["data"])}{fig}</div>'   # a small table and a figure in a row: side by side where both fit, stacked on a phone (work queue 22, teacher 2026-11-19)
    else: fig = (data_table(e["data"]) if e.get("data") else "") + fig
    if e.get("choices") or e.get("statements") or e.get("order"): fig += exercise_choice(e)
    else: check += exercise_reason(e)   # the answer first, then its reason
    # an exercise's own hints (teacher 2026-11-12, e.g. a MAFY table task: the table's name): closed boxes under the
    # task, opened by a tap, a click or the keyboard, never by hovering (a phone has no pointer to hover with)
    hints = e.get("hints") or []
    if hints:
        fig += '<div class="hints">' + "".join(f'<details class="hint" data-n="{i + 1}"><summary>{T("lesson.exercise_hint")}'
                                              + (f" {i + 1}" if len(hints) > 1 else "") + f'</summary><div>{nbsp_units(render_md(mathlayout.display_chains(h, hint=True)))}</div></details>'
                                              for i, h in enumerate(hints)) + "</div>"
    tag = f'<span class="ex-core">{T("lesson.core_exercise")}</span>' if core else ""
    if core and level in ("1", "2"): tag += f'<span class="ex-core ex-level">{T("lesson.core_level_" + level)}</span>'   # Perus / Soveltava beside the core tag (teacher 2026-11-14)
    given = e["id"] in ASSIGNED_IDS   # an assigned task (annetut.json, teacher 2026-11-07): "Annettu" beside its number, a green left edge
    if given: tag = f'<span class="ex-core ex-given">{T("lesson.assigned_exercise")}</span>' + tag
    text = e["text"]
    ext = T("lesson.extension_exercise") + "."   # "Syventävä tehtävä." at the start of a task's text: a tag, never a core task (teacher 2026-11-07, LOPS 2019)
    if text.startswith(ext): text, tag = text[len(ext):].lstrip(), tag + f'<span class="ex-core ex-ext">{T("lesson.extension_exercise")}</span>'
    written = "" if numeric else ' data-written="1"'   # a written task opens its answer once the student has written in the editor (lesson.js part 8; the tick "Olen tehnyt ratkaisun" removed, teacher 2026-11-06)
    cls = " ".join(c for c, on in (("core", core), ("assigned", given)) if on)
    return (f'<li id="{e["id"]}"{" class=" + chr(34) + cls + chr(34) if cls else ""}{written}' + (f' data-level="{level}"' if level else "") + (f' data-num="{num}">' + number_label(num) if num else ">") + f'{tag}{exercise_text(nbsp_units(text), f"{e['id']}-q")}{fig}{check}'
            f'<details class="answer"><summary>{T("lesson.answer")}</summary><p>{ans}</p></details>{sol}</li>')


def sim_head(inq):
    """The simulation card's heading. In an inquiry lesson it is a label over the panel, and a status line under it names
    the experiment that drives the simulation now (inquiry.js), so the picture and the task it serves stay linked."""
    if not inq: return f"<h2>{T('lesson.simulation')}</h2>"
    return f'<h3>{T("lesson.simulation")}</h3><p class="sim-context" aria-live="polite"></p>'


def notice(state): return f'<p class="notice" role="note">{T("lesson.notice_" + state)}</p>' if state != "reviewed" else ""


def strings_block(sim_key):
    """The texts the page's scripts read (lesson.js, inquiry.js, sim-embed.js and the simulation): lang "js", the
    number format and the simulation's own block of "sims", as one JSON element in the page."""
    data = {"js": T("js"), "format": {"decimal": T("format.decimal")}, "speech": T("speech")}   # speech: readaloud.js
    if sim_key: data["sim"] = i18n.sim_strings(sim_key, T.lang) or i18n.sim_strings(sim_key)
    return '<script id="fl-strings" type="application/json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
assets = []  # published asset paths (relative to the output folder), checked before the swap


def copy_pics(who, texts):
    """The pictures the texts refer to (pics/<course>/<file>, a figure's base picture by its id), copied to the same relative
    path in site/ and listed as assets; used by a lesson and by a course's Sovella and exam pages (work queue 24)."""
    for ref in courses.pic_refs_in(texts):
        if not courses.pic_source(ref).is_file(): sys.exit(f"{who}: picture {ref} not found (expected assets/{ref})")
        (SITE / ref).parent.mkdir(parents=True, exist_ok=True); shutil.copy(courses.pic_source(ref), SITE / ref); assets.append(ref)
for _jid in jaksot.ids():   # the unit's own pictures (kuva blocks, scripts/jaksot.py): local files shared by every language
    for _f in jaksot.raster_files(_jid):
        _ref = f"{jaksot.PIC_DIR}/{_jid}/{_f.relative_to(jaksot.DIR / _jid / jaksot.PICS).as_posix()}"
        (SITE / _ref).parent.mkdir(parents=True, exist_ok=True); shutil.copy(_f, SITE / _ref); assets.append(_ref)
for _jid, _sims in jaksot.sim_uses().items():   # the simulations a unit's simulaatio blocks use (assets/sims/<unit id>/<name>/): published whole, like a lesson's
    for _name in _sims:
        _pub = jaksot.sim_pub(_jid, _name); _src = jaksot.sim_folder(_jid, _name)
        if not (_src / "sim.js").is_file(): sys.exit(f"ERROR: jaksot/{_jid}: simulation {_src.relative_to(ROOT)}/sim.js is missing (a simulaatio block)")
        shutil.copytree(_src, SITE / _pub, dirs_exist_ok=True)
        assets.extend(f"{_pub}/{_f}" for _f in ("sim.js", "model.js") if (_src / _f).is_file())
UNIT_PAGES = {}  # {(language, unit id): the unit page's html before rebase()}, for the minikoe pages (scripts/koetila.py)
expected = []  # pages every language must have written
removed = []   # lessons on the live site that this build leaves out


def rebase(html):
    """A page of another language lives in site/<lang>/ and shares the assets of site/ (style, scripts, vendor/, the
    simulations and pictures): every relative src, href, poster, data-base and data-sim that is not a page gets the prefix ../ .
    Every page passes here, so here a figure shown twice gets its own definition ids (svgids.py, teacher 2026-10-29)
    and a figure is never drawn larger than it was designed (figsize.py, teacher 2026-11-12),
    and its number fields get a keyboard with a minus sign when an answer is negative (inquiry.minus_keys)."""
    html = inquiry.minus_keys(figsize.natural(svgids.namespace(html)))
    if svgids.duplicates(html): sys.exit(f"ERROR: repeated ids on a page: {', '.join(svgids.duplicates(html))} (scripts/svgids.py)")
    if not UP: return html
    keep = lambda v: re.match(r"[a-z]+:|#|/|\.\./", v) or re.match(r"[\w.-]+\.html([#?]|$)", v) or v == "manifest.webmanifest"   # the manifest is each language's own
    return simload.rebase(re.sub(r'\b(src|href|data-base|poster)="([^"]*)"', lambda m: m.group(0) if keep(m.group(2)) else f'{m.group(1)}="{UP}{m.group(2)}"', html), UP)


def languages_nav(name):
    """{{languages}} in the templates: links to the same page in the site's other languages, empty while the site has
    one. A marker now; link_languages() fills it in once every language is built and it is known which pages exist."""
    return f"<!--fl-languages:{name}-->" if len(LANGS) > 1 else ""


def link_languages():
    """Every page's marker -> the language control: the current language shown, the others in a list (a <details>
    disclosure, so it works with a keyboard and without scripts). A page the other language has not published (a
    lesson not translated or reviewed yet) is never swapped for that language's front page: the link goes to the
    module page there, whose note at #unavailable-<id> says the page is not available in that language, and the
    menu says so before the click (teacher 2026-10-29). Drafts stay out: only built pages count."""
    if len(LANGS) < 2: return
    for lang in LANGS:
        here = i18n.T(lang)
        for f, sub in [(f, sub) for sub in ("", kemia.FOLDER) for f in (OUTS[lang] / sub).glob("*.html")]:
            dirs = {l: OUTS[l] / sub for l in LANGS}
            def control(m):
                items = []
                for other in LANGS:
                    if other == lang: continue
                    there = i18n.T(other); name = m.group(1); note = ""
                    if sub and not (dirs[other] / "index.html").is_file(): continue   # no chemistry in that language: not offered
                    if (dirs[other] / name).is_file(): target = name
                    else:
                        module = name.split("-")[0].upper() + ".html"; key = "site.lang_unavailable"
                        if (dirs[other] / module).is_file(): target = f"{module}#unavailable-{name[:-5]}"
                        else:                    # a local course (or its investigation) this language lacks: the course's front page note
                            home = (OUTS[other] / "index.html").read_text()
                            guide = (("FY10",) if name.startswith("tvt-") else ())   # a TVT-ohje: its course's note (the guides are FY10's, as below)
                            ids = [i for i in (name[:-5], module[:-5]) + guide if f'id="unavailable-{i}"' in home]
                            target = "index.html" + (f"#unavailable-{ids[0]}" if ids else "")
                            key = "site.lang_unavailable_home"
                        note = f'<span class="lang-note" id="lang-note-{other}">{esc(here(key))}</span>'
                    href = os.path.relpath(dirs[other] / target.split("#")[0], dirs[lang]).replace(os.sep, "/") + ("#" + target.split("#")[1] if "#" in target else "")
                    described = f' aria-describedby="lang-note-{other}"' if note else ""
                    items.append(f'<li><a class="lang" href="{href}" hreflang="{there("format.html_lang")}" lang="{there("format.html_lang")}"{described}>'
                                 f'{esc(there("format.language_name"))}</a>{note}</li>')
                if not items: return ""
                return (f'<details class="lang-menu"><summary><span class="visually-hidden">{esc(here("site.language"))}: </span>'
                        f'<span class="lang-current"{" data-long" if len(here("format.language_name")) > 6 else ""}>{esc(here("format.language_name"))}</span></summary>'
                        f'<ul class="lang-list" aria-label="{esc(here("site.language_choose"))}">{"".join(items)}</ul></details>')
            html = re.sub(r"<!--fl-languages:([\w.-]+)-->", control, f.read_text())
            if lang != i18n.SOURCE:   # a link in the text to a page only the source language has (FY10's investigations from FY9): that page
                src = dirs[i18n.SOURCE]
                html = re.sub(r'\bhref="([\w.-]+\.html)([#?][^"]*)?"', lambda m: m.group(0) if (dirs[lang] / m.group(1)).is_file() or not (src / m.group(1)).is_file()
                              else f'href="{os.path.relpath(src / m.group(1), dirs[lang]).replace(os.sep, "/")}{m.group(2) or ""}"', html)
            f.write_text(html)


def chapter_card(html):
    """What a chapter's card on its module page shows (teacher 2026-11-03, "Ruukkikortit"): the chapter's own opening
    illustration and its Miksi question, taken from the built page, so nothing is written twice (scripts/cardgrid.py)."""
    q = re.search(r'<div class="intro-head">.*?<blockquote>\s*<p>(.*?)</p>', html, re.S)
    why = re.sub(r"</?strong>", "", q.group(1)).strip() if q else ""
    return cardgrid.hero(html), why


def chapter_cards(code, mod, slots, built_ids, legacy_ids, cards):
    """The module page's chapters as cards, under the module's themes (curriculum.json "themes": [{title, first}],
    titles translated in content/<lang>/courses.json "themes"); a chapter still coming is a plain row without a link.
    Each theme has a row of its own over its tiles, with its chapters' range, and starts a new row of tiles (teacher
    2026-11-10, variant B of the comparison; until then one continuous grid with the name over the theme's first card,
    which hid where a theme ended). FY9, FY14 and the FY10 bank keep the label over the first card (cardgrid.label)."""
    themes = {th["first"]: th["title"] for th in mod.get("themes", [])}
    if themes and slots[0]["id"] not in themes: sys.exit(f"{code}: the first theme must start at the first chapter {slots[0]['id']}")
    bad = set(themes) - {l["id"] for l in slots}
    if bad: sys.exit(f"{code}: themes start at unknown chapters {sorted(bad)} (curriculum.json)")
    items = ""
    starts = [i for i, l in enumerate(slots, 1) if l["id"] in themes] + [len(slots) + 1]
    for i, l in enumerate(slots, 1):
        lab = ""
        if l["id"] in themes:     # the theme on its own row with its chapters' range (teacher 2026-11-10, variant B)
            last = starts[starts.index(i) + 1] - 1
            items += cardgrid.theme_row(esc(themes[l["id"]]), T("site.theme_chapter", n=i) if last == i else T("site.theme_chapters", a=i, b=last))
        num = T("site.chapter_n", n=i); title = esc(l["title"])
        if l["id"] in built_ids:
            svg, why = cards.get(l["id"], ("", ""))
            tags = f'<span class="tag">{T("site.lesson_prototype")}</span>' if l["id"] in legacy_ids else ""
            items += cardgrid.card(num, title, f'{l["id"]}.html', why, svg, tags, lab=lab)
        else:
            items += cardgrid.card(num, title, None, tags=f'<span class="tag">{T("site.lesson_coming")}</span>', lab=lab)
    return cardgrid.grid(items)


def chapter_titles(code, built=None):
    """{chapter id: title in the page's language} of a module (the card components name chapters by title, never by id)."""
    return {l["id"]: l["title"] for l in course_text(code, courses.entry(code)).get("lessons", []) if built is None or l["id"] in built}


def course_text(code, mod):
    """A module's title, goals and lesson titles in the language being built: curriculum.json is the Finnish source,
    content/<lang>/courses.json holds the translations ({"FY3": {"title", "tavoitteet", "lessons": {id: title}}})."""
    if T.lang == i18n.SOURCE: return mod
    tr = COURSES.get(code, {})
    out = dict(mod, title=tr.get("title", mod["title"]), tavoitteet=tr.get("tavoitteet", mod.get("tavoitteet", [])))
    out["lessons"] = [dict(l, title=tr.get("lessons", {}).get(l["id"], l["title"])) for l in mod.get("lessons", [])]
    if mod.get("themes"): out["themes"] = [dict(th, title=t) for th, t in zip(mod["themes"], tr.get("themes", [th["title"] for th in mod["themes"]]))]
    return out


# Moduulin loppuosiot (teacher 2026-11-10, "omat kortit, samat kaikilla kursseilla"; the same size as the chapter tiles
# and without their lead texts, teacher 2026-11-10 evening): Kertauspakkasi, Esimerkkikoe, Haastetehtävät and Moduulin
# tavoitteet as tiles in a grid of their own under the chapters, each with one shared illustration
# (assets/shared/module-end/, the chapter tiles' 2:1 flat style, no text), the same on every module page and in every
# language; the small line over the title is a count, not a description. The goals tile opens its list in place.
END_DIR = ROOT / "assets/shared/module-end"
def end_img(name):
    f = END_DIR / f"{name}.svg"
    if not f.is_file(): return ""   # test copies (test_reviews.py) may leave the shared assets out
    svg = f.read_text(encoding="utf-8").strip()
    return svg.replace("<svg", '<svg aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid slice"', 1)


def coach_parts(code, c, lang, unit_pub, T, rutiini=""):
    """(row, tile) of the FY9 coach on the course page (scripts/valmentaja.py; work queue 11b PR 4): empty where the course has no coach or
    this language has published none of its units."""
    if not c.get("coach"): return "", ""
    index = valmentaja.build(lang, unit_pub)
    if not index["units"]: return "", ""
    tile = plan = ""   # 68.1 (mockup C9): the coach and the plan are links in the start block, no tile
    return valmentaja.row_html(T, index, rutiini), tile + plan


def end_tiles(code, mod, T, lang, built_ids, exam_built, practice_built, rutiini_built=(), deck=True):
    items = concept_cards.module_section(code, T, lang, chapter_titles(code, built_ids), end_img("deck")) if deck else ""
    if code in exam_built:
        items += cardgrid.card(exam_built[code], T("exam.title"), practice.page_name(code + practice.EXAM), svg=end_img("exam"), cls=" me-tile")
    if code in practice_built:
        items += cardgrid.card(practice_built[code], T("practice.title"), practice.page_name(code), svg=end_img("challenge"), cls=" me-tile")
    if code in rutiini_built:   # Rutiiniharjoitukset (work queue 46.2, plan 7: a tile on the course page; its own shared picture, 46.9)
        items += cardgrid.card("", T("rutiini.title"), rutiini_sivu.page_name(code), svg=end_img("rutiini"), cls=" me-tile")
    goals = mod.get("tavoitteet", [])
    if goals:
        img = end_img("goals")
        items += (f'<li class="live ch-card me-tile me-goals"><details class="goals"><summary>'
                  + (f'<span class="ch-img">{img}</span>' if img else "")
                  + f'<span class="l-num">{T.count("site.course_goals_n", len(goals))}</span><span class="ch-title">{T("site.course_goals")}</span></summary>'
                  f'<div class="me-goals-body"><p>{T("site.course_goals_lead")}</p><ul>{"".join(f"<li>{esc(g)}</li>" for g in goals)}</ul></div></details></li>')
    return cardgrid.grid(items, ' id="moduulin-loppu"') if items else ""


def chapter_nav(out, modules, built_ids, practice_built, exam_built=(), rutiini_links=None):
    """Edellinen luku / Seuraava luku under every lesson and Sovella page of this language (teacher 2026-10-29). The
    order is the module's lesson order in curriculum.json (the teaching order: FY3 is not numeric), only published
    pages are linked, the first chapter leads back to the module page, the last to the Esimerkkikoe and then
    Haastetehtävät (Sovella) when published (else the module page), each back to the one before. Links stay in this language's
    folder, so the language is kept; new chapters join the sequence when they are published."""
    if only:                                       # a preview links the lessons a full build would publish, and itself
        built_ids = built_ids | {f.name for f in courses.lessons(lang=T.lang) if review_status(f)["state"] != "draft"}
    def link(cls, rel, href, direction, name):
        return (f'<a class="{cls}" href="{href}"{f" rel={chr(34)}{rel}{chr(34)}" if rel else ""}>'
                f'<span class="dir">{direction}</span><span class="name">{esc(name)}</span></a>')
    for code, mod in modules:
        seq = [(l["id"] + ".html", l["title"]) for l in mod.get("lessons", []) if l["id"] in built_ids]
        if code in exam_built: seq.append((practice.page_name(code + practice.EXAM), T("exam.title")))     # teacher 2026-11-05: koe, then Haastetehtävät
        if code in practice_built: seq.append((practice.page_name(code), T("practice.title")))
        course = (f"{code}.html", T("lesson.chapter_course", course=code))
        for i, (name, _) in enumerate(seq):
            f = out / name
            if f.is_file(): f.write_text(chapter_crumbs(f.read_text(), code, mod, seq, i, built_ids))
            f = out / name
            if not f.is_file(): continue
            prev = seq[i - 1] if i else None; nxt = seq[i + 1] if i + 1 < len(seq) else None
            nav = (f'<nav class="chapter-nav" aria-label="{esc(T("lesson.chapter_nav"))}">'
                   + (link("prev", "prev", prev[0], T("lesson.chapter_prev"), prev[1]) if prev else link("prev up", "", course[0], T("lesson.chapter_up"), course[1]))
                   + (link("next", "next", nxt[0], T("lesson.chapter_next"), nxt[1]) if nxt else link("next up", "", course[0], T("lesson.chapter_up"), course[1]))
                   + "</nav>")
            link_line = ""   # Harjoittele lisää: the routine page's skills of this chapter (work queue 46.6, T4); an automatic part, no lesson text
            if rutiini_links and name[:-5] in rutiini_links.get(code, {}): link_line = rutiini_sivu.lesson_link_html(code, rutiini_links[code][name[:-5]], T("rutiini.practice_more"))
            f.write_text(f.read_text().replace(f"<!--fl-chapter-nav:{name[:-5]}-->", link_line + nav))


CRUMBS = re.compile(r'(<nav class="crumbs"[^>]*>).*?(</nav>)', re.S)


def chapter_crumbs(html, code, mod, seq, i, built_ids):
    """The path over a chapter page goes from chapter to chapter (teacher 2026-11-08): its last part is a menu
    "Luku 13: title" (on a phone "Luku 13", as the title is right below) that opens the module's chapters under its
    themes, then Esimerkkikoe, Haastetehtävät and the module page; at its right end Edellinen / Seuraava in the same
    order as the links under the page (chapter_nav). No new row: "FY3 · Luku 13" over the title shows only on paper
    (site.css), where the path is not printed. A <details>, so it works without scripts; lesson.js closes it."""
    name, title = seq[i]
    lid = name[:-5]
    slots = mod.get("lessons", [])
    n = next((k for k, l in enumerate(slots, 1) if l["id"] == lid), None)
    here = (f'{T("site.chapter_n", n=n)}<span class="tt">: {esc(title)}</span>' if n else esc(title))
    themes = {th["first"]: th["title"] for th in mod.get("themes", [])}
    items, cur_ol = "", False
    for k, l in enumerate(slots, 1):
        if l["id"] in themes or not cur_ol:
            items += ("</ol>" if cur_ol else "") + (f'<p class="ch-menu-theme">{esc(themes[l["id"]])}</p>' if l["id"] in themes else "") + "<ol>"
            cur_ol = True
        label = f'<span class="n">{k}</span><span>{esc(l["title"])}</span>'
        if l["id"] == lid: items += f'<li><a href="{l["id"]}.html" aria-current="page">{label}</a></li>'
        elif l["id"] in built_ids: items += f'<li><a href="{l["id"]}.html">{label}</a></li>'
        else: items += f'<li><span class="soon">{label}</span></li>'
    items += "</ol>" if cur_ol else ""
    # Esimerkkikoe and Haastetehtävät numbered on after the chapters (17, 18 in a 16-chapter module), no "Moduulin
    # sivulle" row: the path above leads there (teacher 2026-11-08)
    extra = [(h, t) for h, t in seq if not h.startswith(tuple(l["id"] + "." for l in slots))]
    more = "".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == name else ""}><span class="n">{len(slots) + j}</span><span>{esc(t)}</span></a></li>'
                   for j, (h, t) in enumerate(extra, 1))
    prev = seq[i - 1] if i else (f"{code}.html", T("lesson.chapter_up"))
    nxt = seq[i + 1] if i + 1 < len(seq) else (f"{code}.html", T("lesson.chapter_up"))
    arrow = lambda cls, h, label, short, t: (f'<a class="{cls}" href="{h}" aria-label="{esc(label)}: {esc(t)}">'
                                             + (f'‹<span class="lbl">{short}</span>' if cls == "prev" else f'<span class="lbl">{short}</span>›') + "</a>")
    crumbs = (f'<a href="index.html">{T("site.name")}</a> › <a href="{code}.html">{code}</a> › '
              f'<details class="ch-menu"><summary><span class="t">{here}</span></summary>'
              f'<div class="ch-menu-panel">{items}' + (f'<ol class="ch-menu-more">{more}</ol>' if more else '') + '</div></details>'
              f'<span class="ch-arrows">{arrow("prev", prev[0], T("lesson.chapter_prev"), T("lesson.crumb_prev"), prev[1])}'
              f'{arrow("next", nxt[0], T("lesson.chapter_next"), T("lesson.crumb_next"), nxt[1])}</span>')
    return CRUMBS.sub(lambda m: m.group(1) + crumbs + m.group(2), html, count=1)


def unit_sections(md_text):
    """(intro html, {section key: html}) of a unit's text, laid out as a lesson's (figures beside their paragraph,
    the worked example in stages, a formula section named after its law)."""
    html = staged_example(fig_rows(named_sections(nbsp_units(render_md(example_md(md_text))))))
    pieces = re.split(r"(?=<h2[ >])", html)
    intro = pieces[0] if not pieces[0].startswith("<h2") else ""
    sections = {}
    for piece in pieces[1:] if intro or len(pieces) > 1 else []:
        m = re.match(r'<h2(?: data-section="([^"]*)")?>(.*?)</h2>', piece)
        if m: sections[_h.unescape(m.group(1) or m.group(2))] = re.sub(r"^<h2[^>]*>(.*?)</h2>", r'<h3 class="theory-h">\1</h3>',
                                                             re.sub(r"<(/?)h3>", r"<\1h4>", piece), count=1)
    return intro, sections


def build_units(lang, out, unit_pub):
    """The course units in this language, written in it or translated into it (scripts/units.py): each page in the
    lesson template with the inquiry stages, the course's components (units/<course>/units.js and units.css), its
    simulation, its credits, sources and teacher notes, Previous / Next unit in the course's order, "Luvun tärkeät
    käsitteet" in an S2 language and, once another language publishes the unit too, the language links (teacher
    2026-11-04, FY9 in en and fi-easy). A draft is built only as a preview. unit_pub: {unit id: languages published}."""
    published = {f"{u}.html" for u, ls in unit_pub.items() if lang in ls}
    for uid in units.ids(lang):
        if only and only != uid: continue
        if lang not in unit_pub.get(uid, ()): continue
        errs = units.check(uid, lang)
        if errs: sys.exit("\n".join(errs))
        d = units.load(uid, lang); st = units.status(uid, lang); f = units.folder(uid, lang); code = d["course"]
        md_text = (f / "unit.md").read_text()
        fbdspec.SYMBOLS = fbd_symbols(f)                  # as on a lesson page, for unit.md and the unit's task set
        copy_pics(uid, [units.texts_of(uid, lang)])   # the base pictures of figures (scripts/figimage.py, work queue 24)
        inq = json.loads((f / "inquiry.json").read_text())
        intro, sections = unit_sections(md_text)
        sim = ""; sf = units.sim_folder(uid, lang)
        if sf:
            pub = "sims/" + d["sim"]
            shutil.copytree(sf, SITE / pub, dirs_exist_ok=True); assets.append(f"{pub}/sim.js")
            css = f'<link rel="stylesheet" href="{pub}/sim.css">' if (sf / "sim.css").is_file() else ""
            model = (sf / "model.js").is_file()
            sim = (f'<section id="sim">{sim_head(inq)}{css}<div id="sim-root" data-base="{pub}/"{simload.reserve([f"{pub}/sim.js"])}></div>' +
                   simload.tag(SIM_LIBS + ([f"{pub}/model.js"] if model else []) + [f"{pub}/sim.js"]) + '<!--sim-info--></section>')
        exit_html = ""
        if (f / "exit-ticket.json").is_file():
            exit_q = json.loads((f / "exit-ticket.json").read_text())
            exit_html = (f'<div id="exit"><h3>{inquiry.exit_title()}</h3><ol>' + "".join(
                f"<li>{nbsp_units(q['q'])}<details class=\"answer\"><summary>{T('lesson.answer')}</summary><div class=\"answer-body\">{nbsp_units(render_md(q['a']))}</div></details></li>"
                for q in exit_q) + "</ol></div>")
        md = lambda t: nbsp_units(render_md(t))
        tasks_html = ""                                  # the unit's own task set (FY9): its Tehtävät, last on the page
        if units.has_tasks(uid, lang):
            tasks_html, _ = practice.render(units.task_key(uid), lang, md, solution_html, T("practice.title"), embedded=True, prefix=units.number(uid))
            tk = units.task_key(uid)
            copy_pics(uid, [(practice.folder(tk, lang) / n).read_text() for n in practice.TEXTS if (practice.folder(tk, lang) / n).is_file()])   # the base pictures of the task set's figures (work queue 24)
        body, toc = inquiry.render(f, inq, {"intro": intro, "sections": sections, "sim": sim, "exercises": tasks_html, "exit": exit_html,
                                            "concepts": inquiry.key_concepts_html(uid, d.get("key_concepts"), md),
                                            "selfassess": self_assesses(lang, {"course": code, "id": uid})}, md)   # Selkeä suomi only (NOTES.md §12)
        if not tasks_html:
            for key in ("check_practice", "further_practice"):   # a unit without tasks has no exercises section: point to the theory summary only
                body = body.replace(T(f"inquiry.{key}"), re.sub(r'(,| and)[^<]*<a href="#exercises">[^<]*</a>', "", T(f"inquiry.{key}")))
        kspec = koetila.exam_spec(valmentaja.build(lang, unit_pub)) if uid == koetila.EXAM_UNIT else None   # the practice exam's optional exam mode (11b PR 6)
        if kspec: body = body.replace('<section class="stage"', koetila.start_panel(T, kspec) + '<section class="stage"', 1)
        tail = units.tail_html(uid, lang, T, md, teacher=bool(only or build_all))   # sources and teacher notes: previews only
        if "id=\"sources\"" in tail: toc += f'<a href="#sources" class="toc-end"><span class="toc-label">{T("units.sources")}</span></a>'
        cdir = ROOT / "assets" / "units" / code.lower()
        if cdir.is_dir(): assets.append(f"units/{code.lower()}/units.js")
        head = f'<link rel="stylesheet" href="units/{code.lower()}/units.css">' if (cdir / "units.css").is_file() else ""
        block = strings_block(None)
        sb = units.sim_block(uid, lang)
        if sb is not None:
            data = json.loads(re.search(r'>(.*)</script>', block, re.S).group(1).replace("<\\/", "</")); data["sim"] = sb
            block = '<script id="fl-strings" type="application/json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
        embedded = ""                                    # the data files the components read, in the page (works from file: and offline)
        for ref in dict.fromkeys(re.findall(r'data-src=\\?"(units/[^"\\]+\.json)\\?"', md_text + (f / "inquiry.json").read_text())):
            embedded += (f'<script type="application/json" class="fx-src" data-for="{ref}">'
                         + json.dumps(json.loads(units.asset_source(ref).read_text()), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")
        body = chapter_eyebrow(body, code, units.number(uid)) if tasks_html else body   # "FY9 · Luku 1.2": the number its tasks carry
        import pankki   # work queue 78.2 (P3): a revision chapter links to its topic's task bank, when that page is built (the same condition as build_pankki)
        bank_link = (f'<p class="kt-abitti"><a href="{uid}-pankki.html">{esc(T("coach.bank_link"))}</a></p>' if code == "FY9" and pankki.PAGES and lang in valmentaja.languages()
                     and uid in pankki.units_with_bank() and pankki.status(uid)["state"] == "reviewed" else "")
        notice_html = "" if st["state"] == "reviewed" else f'<p class="notice" role="note">{T("units.notice_draft")}</p>'
        html = (texts(tpl).replace("{{title}}", esc(d["title"])).replace("{{course}}", code).replace("{{notice}}", notice_html)
                .replace("{{strings}}", block + head).replace("{{back_to_course}}", esc(T("site.back_to_course", course=code)))
                .replace("{{toc}}", toc).replace("{{main}}", f'<article id="teoria" class="inquiry unit unit-{d["kind"]}" data-course="{code.lower()}">{body}{bank_link}{units.course_nav(uid, lang, T, published)}{tail}</article>' + embedded)   # Previous / Next before the credits (teacher 2026-11-06)
                .replace("{{scripts}}", f'<script src="inquiry.js"></script>' + ('<script src="selfassess.js"></script>' if tasks_html else "") + ('<script src="koetila.js"></script>' if kspec else "")
                         + (f'<script src="units/{code.lower()}/units.js"></script>' if cdir.is_dir() else "")
                         + (f'<script src="valmentaja.js" data-t="{valmentaja.unit_json(T)}"></script>' if code == "FY9" else "")   # the evidence log of the FY9 coach (work queue 11b PR 3; invisible)
                         + (submission_script(lang, uid) if tasks_html else ""))
                .replace("{{description}}", esc(d["description"])).replace("{{url}}", URL + f"{uid}.html")
                .replace("{{languages}}", languages_nav(f"{uid}.html") if len(unit_pub[uid]) > 1 else ""))   # a unit in one language has none
        UNIT_PAGES[(lang, uid)] = html                   # before rebase: the minikoe pages cut their cards out of it (scripts/koetila.py)
        (out / f"{uid}.html").write_text(rebase(html))
        print("built", uid, f"({st['state']})")
    fbdspec.SYMBOLS = {}                                  # the pages after the units: specs as written


def fbd_symbols(folder):
    """A language's own force-diagram symbols, from the "F_v" keys of the folder's figures.json (fbdspec.SYMBOLS)."""
    tr = folder / "figures.json"
    return {k: v for k, v in json.loads(tr.read_text()).items() if re.fullmatch(r"[A-Z]_\w+", k)} if tr.exists() else {}


def pankki_card(t, md):
    """One bank task (scripts/pankki.py) as a task card of the page <unit>-pankki.html (work queue 69.7): the same renderers as a unit's own short
    tasks (inquiry.choice_html, inquiry.numeric_html), so the checks, the feedback, the "Yritä ensin" lock and the evidence log work as there.
    The card's id is the task's id in the bank (p-N); the coach's key is <unit>#<id> (templates/valmentaja.js)."""
    chunks = mathlayout.STEP_RE.split("\n\n".join(t["ratkaisu"]).strip())   # mathlayout.solution_md, but every step's long chains are rows of a calculation, whatever its label (the bank's steps are named Periaate, Muunnos, Päätelmä …), and a shorter relation too, as in a hint box: a phone shows no scrolled formula
    smd = "\n\n".join(f"<!--step:{chunks[k].strip()}-->\n\n{mathlayout.display_chains(chunks[k + 2].strip(), hint=True)}" for k in range(1, len(chunks), 3))
    sol = mathlayout.steps_html(md(smd), T("lesson.solution_answer_step"))
    box = f'<details class="solution"><summary>{T("inquiry.show_solution")}</summary><div class="steps">{sol}</div></details>'
    a = {"prompt": t["kysymys"], "figure": t.get("figure")}
    if t["kind"] == "choice":
        content = inquiry.choice_html(dict(a, choices=t["choices"]), md, "pankki", t["id"]) + box
    else:
        content = re.sub(r'<details class="solution">.*</details>', lambda _: box, inquiry.numeric_html(dict(a, answer=t["answer"], unit=t["unit"], tolerance=t["tolerance"], mistakes=t.get("mistakes", []),
                         solution="\n\n".join(t["ratkaisu"])), md, t["id"]), count=1, flags=re.S)   # the solution is read for the shown answer's precision (answers_shown), and shown in the bank's own layout
    meta = f'{T("coach.tier_" + str(t["tier"]))} · {T("coach.min", n="{n}").replace("{n}", str(t["min"]))}'
    return (f'<div class="activity act-{"choice" if t["kind"] == "choice" else "numeric"} task-card{" bank-choice" if t["kind"] == "choice" else ""}" id="{esc(t["id"])}" data-type="{t["kind"] if t["kind"] == "choice" else "numeric"}" data-tier="{t["tier"]}">'
            f'<h2 class="bank-h">{md(t["nimi"]).replace("<p>", "").replace("</p>", "").strip()} <span class="pts">{meta}</span></h2>{content}</div>')


def build_pankki(lang, out, unit_pub):
    """The pages of the reviewed task banks, <unit>-pankki.html (work queue 69.7; plan docs/audits/2026-12-08-fy9-tehtavapankki-suunnitelma.md): every
    task of the unit's bank (content/<lang>/FY9/pankki/<unit>.json, scripts/pankki.py) as a card with an anchor #p-N, which the coach's index, the heat
    map, the ladders and the library link to (pankki.PAGES). Only a bank whose three reviews pass is built, in the languages the unit is published in;
    the index (valmentaja._bank_tasks) takes the same banks, so no link points at a missing page. Returns the page names."""
    import pankki
    made = []
    if not pankki.PAGES or lang not in valmentaja.languages(): return made
    md = lambda t: nbsp_units(render_md(t))
    for uid in valmentaja.fy9_units(lang):
        if (only and only != uid) or lang not in unit_pub.get(uid, ()) or uid not in pankki.units_with_bank() or pankki.status(uid)["state"] != "reviewed": continue
        d = units.load(uid, lang); data = pankki.load(uid, lang)
        cards = []
        for t in data["tehtavat"]:
            cards.append(pankki_card(t, md))
            if t.get("figure"): copy_pics(uid, [json.dumps({"figure": t["figure"]})])
        name = f"{uid}-pankki.html"; code = d["course"]
        body = (f'<header class="practice-head"><span class="eyebrow ch-no">{esc(code)} · {T("site.chapter_n", n=units.number(uid))}</span><h1>{esc(d["title"])}</h1>'
                f'<p class="kt-abitti bank-back"><a href="{uid}.html">{esc(d["title"])}</a></p></header>'
                f'<section class="stage bank-stage" id="pankki"><div class="visually-hidden"><h2>{T("lesson.exercises")}</h2></div>{"".join(cards)}</section>')
        html = (texts(tpl).replace("{{title}}", esc(f'{d["title"]} · {T("coach.heat_h")}')).replace("{{course}}", code).replace("{{notice}}", "")
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=code)))
                .replace("{{toc}}", "").replace("{{main}}", f'<article id="teoria" class="inquiry practice bank-page" data-course="{code.lower()}">{body}</article>')
                .replace("{{scripts}}", '<script src="inquiry.js"></script>' + f'<script src="valmentaja.js" data-t="{valmentaja.unit_json(T)}"></script>')
                .replace("{{description}}", esc(d["description"])).replace("{{url}}", URL + name)
                .replace("{{languages}}", languages_nav(name) if len(unit_pub[uid]) > 1 else ""))
        (out / name).write_text(rebase(html))
        made.append(name); print("built", name)
    return made


def build_language(lang):
    """Every lesson, course page and the front page of one language into OUTS[lang]."""
    global UP, URL, COURSES
    i18n.set_lang(lang); out = OUTS[lang]; out.mkdir(exist_ok=True)
    UP = "" if lang == i18n.SOURCE else "../"; URL = BASE_URL + ("" if lang == i18n.SOURCE else f"{lang}/")
    f = ROOT / "content" / lang / "courses.json"
    COURSES = json.loads(f.read_text()) if lang != i18n.SOURCE and f.is_file() else {}
    built = {}   # course -> [meta, ...]
    cards = {}   # lesson id -> (opening illustration, Miksi question): the module page's chapter cards
    states = {}  # lesson id -> review state of every lesson seen, also the ones left out
    ke_built = {}   # KE module -> [meta, ...]: the chemistry chapters, apart from `built` so no physics list or index sees them
    path_pages = {}   # lesson id -> the chapter page before rebase(): the theme paths cut their cards out of it (scripts/polku.py)
    for folder in courses.lessons(lang=lang):
        meta = json.loads((folder / "meta.json").read_text())
        if only and meta["id"] != only: continue
        ke = courses.is_chemistry(meta["id"])            # a chemistry chapter: its page in site/ke/, site/<lang>/ke/ (scripts/kemia.py)
        if ke and not kemia.translated(COURSES, lang): continue   # no chemistry pages in this language yet (content/<lang>/courses.json)
        try: rs = review_status(folder)
        except ValueError as e: sys.exit(str(e))
        meta["state"] = rs["state"]; states[meta["id"]] = rs
        fbdspec.SYMBOLS = fbd_symbols(folder)                                      # force-diagram symbols in this language
        if rs["state"] == "draft" and not (only or build_all): continue   # publish only lessons whose reviews are current
        missing = [f for f in ("lesson.md", "exit-ticket.json") if not (folder / f).exists()]
        if (only or build_all): missing += [f"exercises/{f}" for f in courses.EXERCISE_FILES if not courses.lesson_file(folder, f).exists()]
        if missing:                                      # a draft still being written: skip it instead of failing the whole build
            print("skipped", meta["id"], "(missing " + ", ".join(missing) + ")"); continue
        try: ex_src = WorkTree() if (only or build_all) else published_exercises(folder)   # a preview shows the exercises as they are
        except ValueError as e: sys.exit(f"{meta['id']} exercises: {e}")
        ex_text = ex_src and ex_src.read(courses.lesson_rel(folder, "exercises.json")); sol_text = ex_src and ex_src.read(courses.lesson_rel(folder, "solutions.md"))
        if not (only or build_all) and not isinstance(ex_src, WorkTree):
            print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {meta['id']}: exercise reviews are not current; "
                  + (f"the page keeps the exercises last reviewed (commit {ex_src.sha[:7]})" if ex_src else "no version has passed yet, the page says the exercises are coming"))
        ex = json.loads(ex_text) if ex_text else {}
        publish = meta.get("solutions", "all")
        solutions = solutions_of(sol_text) if publish != "none" else {}
        ex_html = "" if ex else f'<p class="notice" role="note">{T("lesson.exercises_pending")}</p>'
        core = core_ids(ex)
        ch_no = chapter_no(meta["course"], meta["id"]); k = 0   # running number over all levels: 6-1 ... 6-12 (teacher 2026-11-04)
        # The core exercises (levels 1 and 2) open in one card under the heading, level 1 first; the other tasks of each level
        # stay in that level's closed box. Every task is in the page once, with its level in data-level (work queue 11, U1).
        nums, k = {}, 0
        for lvl, items in ex.items():
            for e in items: k += 1; nums[e["id"]] = f"{ch_no}-{k}" if ch_no else None
        def task(e, i, lvl, core_card=False):
            show = publish == "all" or (publish == "first" and i == 0)
            return exercise_html(e, solutions.get(e["id"]) if show else None, None if isinstance(ex_src, WorkTree) else ex_src.read, core=e["id"] in core,
                                 num=nums[e["id"]], level=lvl[-1])
        core_items = [task(e, i, lvl) for lvl in ex if lvl[-1] in "12" for i, e in enumerate(ex[lvl]) if e["id"] in core]
        if core_items: ex_html += '<div class="core-card"><ol>' + "".join(core_items) + "</ol></div>"
        for lvl, items in ex.items():
            rest = [(i, e) for i, e in enumerate(items) if not (lvl[-1] in "12" and e["id"] in core)]
            if not rest: continue
            ex_html += (f"<details class=\"level\"><summary>{T('lesson.level', n=lvl[-1])} · {T('lesson.level_kind_' + lvl[-1])} "
                        f"<span class=\"count\">{T.count('lesson.level_count', len(rest))}</span></summary><ol>")
            ex_html += "".join(task(e, i, lvl) for i, e in rest) + "</ol></details>"
        exit_q = json.loads((folder / "exit-ticket.json").read_text())
        exit_items = "<ol>" + "".join(
            f"<li>{nbsp_units(q['q'])}<details class=\"answer\"><summary>{T('lesson.answer')}</summary><div class=\"answer-body\">{nbsp_units(render_md(mathlayout.display_chains(q['a'])))}</div></details></li>"
            for q in exit_q) + "</ol>"
        lesson_md = (folder / "lesson.md").read_text()
        lesson_html = staged_example(fig_rows(named_sections(nbsp_units(render_md(example_md(theory_anchors(meta["course"], meta["id"], lesson_md, folder)))))))
        lesson_raw = lesson_html                          # the inquiry layout credits the photographs of the whole page (theory and tasks)
        lesson_html, photo_tail = photos(lesson_html)
        inq = inquiry.load(folder)
        if inq is not None:
            errs = inquiry.validate(folder, inq, lesson_md)
            if errs: sys.exit("\n".join(errs))
        sim = ""
        where = courses.sim_dir(folder, meta)
        if where and where[0] == "lesson":                # FY3: sim.js in the lesson folder, published as <id>-sim.js
            shutil.copy(courses.lesson_file(folder, "sim.js"), SITE / f"{meta['id']}-sim.js"); assets.append(f"{meta['id']}-sim.js")
            sim = (f'<section id="sim">{sim_head(inq)}<div id="sim-root"{simload.reserve([meta["id"] + "-sim.js"])}></div>' +
                   simload.tag(SIM_LIBS + [f"{meta['id']}-sim.js"]) + '<!--sim-info--></section>')
        elif where:                                       # a simulation folder of the course (or shared): published whole
            src, pub = where[1], where[2]
            if not (src / "sim.js").is_file(): sys.exit(f"{meta['id']}: simulation folder {src.relative_to(ROOT)} has no sim.js")
            shutil.copytree(src, SITE / pub, dirs_exist_ok=True); assets.append(f"{pub}/sim.js")
            css = f'<link rel="stylesheet" href="{pub}/sim.css">' if (src / "sim.css").is_file() else ""
            # model.js: the physics without drawing (README "Simulation models"), loaded first and tested by test_models.py
            model = (src / "model.js").is_file()
            if model: assets.append(f"{pub}/model.js")
            sim = (f'<section id="sim">{sim_head(inq)}{css}<div id="sim-root" data-base="{pub}/"{simload.reserve([f"{pub}/sim.js"])}></div>' +
                   simload.tag(SIM_LIBS + ([f"{pub}/model.js"] if model else []) + [f"{pub}/sim.js"]) + '<!--sim-info--></section>')
        copy_pics(meta["id"], [(courses.lesson_file(folder, n).read_text() if courses.lesson_file(folder, n).exists() else "") for n in courses.LESSON_TEXTS] + [ex_text, sol_text])   # pictures the text refers to, at the same relative path
        name = f"{meta['id']}.html"
        titles = chapter_titles(meta["course"])
        kc_section = concept_cards.lesson_section(meta["course"], meta["id"], T, lang, titles)   # "Kertaa luvun käsitteet": the end of Esimerkit (teacher 2026-11-05)
        if inq is None:                                   # classic layout: theory (with the sim inside), exit ticket, exercises
            sim = sim.replace("<!--sim-info-->", "")
            if sim and "<!-- sim -->" in lesson_html: lesson_html = lesson_html.replace("<!-- sim -->", sim, 1)
            elif sim and re.search(rf"<h2[^>]*>{re.escape(T('sections.Esimerkki'))}", lesson_html):
                lesson_html = re.sub(rf"(<h2[^>]*>{re.escape(T('sections.Esimerkki'))})", lambda m: sim + m.group(1), lesson_html, count=1)
            elif sim: lesson_html += sim
            toc = (f'<a href="#teoria">{T("lesson.theory")}</a>' + (f'<a href="#sim">{T("lesson.simulation")}</a>' if sim else "")
                   + f'<a href="#exit">{inquiry.exit_title()}</a>' + (concept_cards.lesson_nav(T) if kc_section else "") + f'<a href="#exercises">{inquiry.exercises_title()}</a>')
            main = (f'<article id="teoria">{lesson_html}</article>\n'
                    f'<section id="exit"><h2>{inquiry.exit_title()}</h2>{exit_items}</section>\n' + kc_section +
                    f'<section id="exercises"><h2>{inquiry.exercises_title()}</h2>{ex_html}</section><!--fl-chapter-nav:{meta["id"]}-->{photo_tail}')
        else:                                             # inquiry layout: the same parts placed by inquiry.json (scripts/inquiry.py)
            lesson_html = lesson_raw.replace("<!-- sim -->", "")
            pieces = re.split(r"(?=<h2[ >])", lesson_html)
            intro = pieces[0] if not pieces[0].startswith("<h2") else ""
            sections = {}
            for piece in pieces[1:] if intro or len(pieces) > 1 else []:
                m = re.match(r'<h2(?: data-section="([^"]*)")?>(.*?)</h2>', piece)
                if m: sections[_h.unescape(m.group(1) or m.group(2))] = re.sub(r"^<h2[^>]*>(.*?)</h2>", r'<h3 class="theory-h">\1</h3>',
                                                                     re.sub(r"<(/?)h3>", r"<\1h4>", piece), count=1)   # a ### subheading under its section heading
            if kc_section and "Tiivistelmä" in sections:   # the chapter's concept chips after the summary list (concept_cards.chips)
                tv = sections["Tiivistelmä"]; kc = concept_cards.chips(meta["course"], meta["id"], T, lang)
                sections["Tiivistelmä"] = tv.replace("</ul>", "</ul>" + kc, 1) if "</ul>" in tv else tv + kc
            for key in BOX_SECTIONS:                      # "Yleinen virhekäsitys" and Tiivistelmä: each in its own closed box (work queue 8, teacher 2026-11-13)
                if key in sections: sections[key] = boxed_section(sections[key])
            parts = {"intro": intro, "sections": sections, "sim": sim, "exercises": ex_html,
                     "concepts": inquiry.key_concepts_html(meta["id"], meta.get("key_concepts"), lambda t: nbsp_units(render_md(t))),   # Selkeä suomi only (NOTES.md §12)
                     "exit": f'<div id="exit"><h3>{inquiry.exit_title()}</h3>{exit_items}</div>', "cards": kc_section,
                     "selfassess": self_assesses(lang, meta)}
            body, toc = inquiry.render(folder, inq, parts, lambda t: nbsp_units(render_md(t)))
            if kc_section:   # bold terms of Teoriatiivistelmä that name a card open it (never before that stage)
                body = re.sub(r'<section class="stage" id="selita".*?</section>', lambda m: concept_cards.mark_first(concept_cards.mark_terms(m.group(0), meta["course"], lang), meta["course"], meta["id"], lang), body, count=1, flags=re.S)
            body, photo_tail = photos(body)               # a photograph may also open a task (FY4 2026-11-03: Pohdinta)
            main = f'<article id="teoria" class="inquiry">{body}<!--fl-chapter-nav:{meta["id"]}-->{photo_tail}</article>'   # Edellinen / Seuraava luku before the photo credits (teacher 2026-11-06)
        main = chapter_eyebrow(main, meta["course"], ch_no)
        skey = (meta["id"] if where[0] == "lesson" else where[1].name) if where else None   # the sim's block of lang "sims"
        html = (texts(tpl).replace("<title>{{title}}", "<title>" + esc(plain_tex(meta["title"]))).replace('og:title" content="{{title}}', 'og:title" content="' + esc(plain_tex(meta["title"])))
                .replace("{{title}}", esc(meta["title"])).replace("{{course}}", meta["course"]).replace("{{notice}}", notice(meta["state"]))
                .replace("{{strings}}", strings_block(skey)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=meta["course"])))
                .replace("{{toc}}", toc).replace("{{main}}", main)
                .replace("{{scripts}}", ('<script src="inquiry.js"></script>' if inq else "") + (course_block(meta["course"], lang) if submits(lang, meta["id"]) else "") + submission_script(lang, meta["id"]) + guidance_script(meta["course"], meta["id"]))
                .replace("{{description}}", esc(description_of(meta, lesson_md))).replace("{{url}}", URL + name)
                .replace("{{languages}}", languages_nav(name)))
        if ke: kemia.write_lesson(sys.modules[__name__], SITE, name, html)
        else: (out / name).write_text(rebase(html))
        if meta["id"] in polku.lesson_ids(): path_pages[meta["id"]] = html
        (ke_built if ke else built).setdefault(meta["course"], []).append(meta)
        cards[meta["id"]] = chapter_card(html)
        print("built", meta["id"], f"({meta['state']})")

    fbdspec.SYMBOLS = {}                                                           # the pages after the lessons: specs as written
    # Theme paths (scripts/polku.py, work queue 88.6): cards of the chapter pages above and a transfer question; published when
    # the path's own three reviews pass, linked from its course's page. A one-lesson preview builds none (its chapters are not built).
    path_built = {}   # course -> [(page, texts)]
    for p in polku.paths():
        if only: break
        state = polku.status(p["id"])["state"]
        if state != "reviewed" and not build_all: continue
        md = lambda t: nbsp_units(render_md(mathlayout.display_chains(t)))
        body = polku.page_body(p, lang, T, md, lambda t: inquiry.inline(md, t), path_pages)
        if not body: continue
        t, pname, code = polku.texts(p["id"], lang), polku.page_name(p), p["course"]
        html = (texts(tpl).replace("{{title}}", esc(t["title"])).replace("{{course}}", code).replace("{{notice}}", "" if state == "reviewed" else notice("draft"))
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=code)))
                .replace("{{toc}}", "").replace("{{main}}", body).replace("{{scripts}}", '<script src="inquiry.js"></script>')
                .replace("{{description}}", esc(t["description"])).replace("{{url}}", URL + pname).replace("{{languages}}", languages_nav(pname)))
        (out / pname).write_text(rebase(html))
        path_built.setdefault(code, []).append((pname, t))
        print("built", pname, f"({state})")
    # Sovella itsenäisesti: one page per course with module-end tasks (scripts/practice.py, teacher 2026-10-28), published
    # like a lesson only when both its reviews pass; a preview builds it with `build.py <COURSE>-sovella` or --all.
    practice_built = {}; ke_practice_built = {}; ke_exam_built = {}   # chemistry apart, as ke_built: the pages are in ke/
    for code in practice.courses_with(lang):
        pname = practice.page_name(code); chem = courses.is_chemistry(code)
        if only and only != pname[:-5]: continue
        if chem and not kemia.translated(COURSES, lang): continue
        ps = practice.status(code, lang)
        if ps["state"] != "reviewed" and not (only or build_all):
            if (LIVE / out.relative_to(SITE) / ("ke" if chem else "") / pname).is_file():
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {pname} is on the live site but its reviews are not current; this build removes it")
            continue
        body, ptoc = practice.render(code, lang, lambda t: nbsp_units(render_md(t)), solution_html, T("practice.title"))
        copy_pics(pname, [(practice.folder(code, lang) / n).read_text() for n in practice.TEXTS if (practice.folder(code, lang) / n).is_file()])   # the figures' base pictures (work queue 24)
        if not chem: body = body.replace("</header>", "</header>" + concept_cards.practice_section(code, T, lang), 1)   # the deck's cards before the tasks (teacher 2026-11-03)
        ptitle = T("practice.title")
        html = (texts(tpl).replace("{{title}}", esc(ptitle)).replace("{{course}}", code).replace("{{notice}}", notice("reviewed" if ps["state"] == "reviewed" else "draft"))
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=code)))
                .replace("{{toc}}", ptoc).replace("{{main}}", f'<article id="teoria" class="inquiry practice">{body}</article><!--fl-chapter-nav:{code}-sovella-->')
                .replace("{{scripts}}", '<script src="selfassess.js"></script>')
                .replace("{{description}}", esc(T("practice.description", code=code, title=course_text(code, courses.entry(code))["title"]))).replace("{{url}}", URL + pname)
                .replace("{{languages}}", languages_nav(pname)))
        if chem: kemia.write_lesson(sys.modules[__name__], SITE, pname, html)
        else: (out / pname).write_text(rebase(html))
        tasks = practice.load(code, lang)["tasks"]
        (ke_practice_built if chem else practice_built)[code] = T("practice.course_count", tasks=T.count("practice.tasks_n", len(tasks)),
                                                points=T.count("practice.task_points", sum(practice.total(t) for t in tasks if t.get("kind") != "own")))
        print("built", pname, f"({ps['state']})")

    # Esimerkkikoe: a course's example exam (scripts/practice.py render_exam, docs/exam-guidelines.md, teacher 2026-11-05),
    # the same task format and gate as Sovella itsenäisesti, its page after it; a preview builds it with `build.py <COURSE>-koe`.
    exam_built = {}
    for key in practice.exams(lang):
        code, pname = practice.course_of(key), practice.page_name(key); chem = courses.is_chemistry(code)
        if only and only != pname[:-5]: continue
        if chem and not kemia.translated(COURSES, lang): continue
        ps = practice.status(key, lang)
        if ps["state"] != "reviewed" and not (only or build_all):
            if (LIVE / out.relative_to(SITE) / ("ke" if chem else "") / pname).is_file():
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {pname} is on the live site but its reviews are not current; this build removes it")
            continue
        body, ptoc = practice.render(key, lang, lambda t: nbsp_units(render_md(t)), solution_html, T("exam.title"))
        copy_pics(pname, [(practice.folder(key, lang) / n).read_text() for n in practice.TEXTS if (practice.folder(key, lang) / n).is_file()])
        html = (texts(tpl).replace("{{title}}", esc(T("exam.title"))).replace("{{course}}", code).replace("{{notice}}", notice("reviewed" if ps["state"] == "reviewed" else "draft"))
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=code)))
                .replace("{{toc}}", ptoc).replace("{{main}}", f'<article id="teoria" class="inquiry practice exam">{body}</article><!--fl-chapter-nav:{code}-koe-->')
                .replace("{{scripts}}", '<script src="selfassess.js"></script>')
                .replace("{{description}}", esc(T("exam.description", code=code, title=course_text(code, courses.entry(code))["title"]))).replace("{{url}}", URL + pname)
                .replace("{{languages}}", languages_nav(pname)))
        if chem: kemia.write_lesson(sys.modules[__name__], SITE, pname, html)
        else: (out / pname).write_text(rebase(html))
        (ke_exam_built if chem else exam_built)[code] = T("exam.course_count", max=practice.max_points(practice.load(key, lang)))
        print("built", pname, f"({ps['state']})")

    # Rutiiniharjoitukset (work queue 46.2): a course's page of randomised routine tasks, only where the course has templates (rutiinit/<COURSE>/)
    # and this language has their texts; the instance table is generated here from the templates and never committed (decision 14).
    rutiini_built = set(); ke_rutiini_built = set(); rutiini_links = {}; ke_rutiini_links = {}
    routine = [c for c in [*curriculum, *local_courses.load(), *courses.chemistry()] if not c.startswith("_")]
    rutiini_sivu.prewarm(routine)   # the tables in parallel; data() below reads them
    for code in routine:   # the local review course FY9 too (46.9; its link is in the start block, valmentaja.row_html); KE modules in ke/ (125.3)
        chem = courses.is_chemistry(code)
        if chem and not kemia.translated(COURSES, lang): continue
        for tid, why in rutiini_sivu.published(code)[1]: print(f"WARNING {code} routine template {tid} left out ({why})")   # the three-review gate (46.3, plan part 9)
        rd = rutiini_sivu.data(code, lang, T, gate=True, up=UP + "../" if chem else UP)
        if not rd: continue
        for ref in rutiini_sivu.pictures(code):   # a variant's static picture (46.8): the same file for every language
            if not courses.pic_source(ref).is_file(): sys.exit(f"{code}: routine picture {ref} not found (expected assets/{ref})")
            (SITE / ref).parent.mkdir(parents=True, exist_ok=True); shutil.copy(courses.pic_source(ref), SITE / ref); assets.append(ref)
        rname = rutiini_sivu.page_name(code)
        render = lambda up: rutiini_sivu.add_scripts(page(T("rutiini.title"), rutiini_sivu.page_body(code, rd),
                                 f'<a href="{"../" if chem else ""}index.html">{T("site.name")}</a> › <a href="{code}.html">{code}</a> › {T("rutiini.title")}', rname, T("rutiini.title"),
                                 main_class="reading rutiini-page"), up)
        if chem: kemia.write_rutiini(sys.modules[__name__], rname, render)
        else: (out / rname).write_text(render(UP))
        (ke_rutiini_built if chem else rutiini_built).add(code); print("built", rname)
        links = rutiini_sivu.lesson_links(code, rd)
        if links: (ke_rutiini_links if chem else rutiini_links)[code] = links

    # Course pages and front page. Every module in curriculum.json gets a page; lessons built in this run are
    # links, the rest are listed as "tulossa" so students see the whole course and nav links always resolve.
    modules = [(k, course_text(k, v)) for k, v in curriculum.items() if not k.startswith("_")]
    built_ids = {m["id"] for ms in built.values() for m in ms}
    legacy_ids = {m["id"] for ms in built.values() for m in ms if m["state"] == "legacy"}

    # The front page's module tiles (restyle 1a, teacher 2026-12-06, B 287; before it the compact rows of 2026-11-03):
    # one tile per module, the whole tile one link to its page, with the icon, code, title and Miksi question only (no
    # counts or credits). Every module has its tile, with or without published lessons in this language.
    # Availability is what this language's build published (built_ids, practice_built), never a hardcoded count: the
    # module page says it.
    catalogue = ""; big_tile = ""
    for code, mod in modules:
        slots = mod.get("lessons", [])
        done = sum(1 for l in slots if l["id"] in built_ids)
        kind = T("site.course_type_required") if mod.get("type") == "pakollinen" else T("site.course_type_optional")
        main_label, extra_label = availability(done, len(slots))
        credits = f'{T("site.credits", n=mod.get("op", ""))} · {kind}'
        catalogue += home_tile(f"{code}.html", code, code, mod["title"], T("site.module_question." + code),
                               [(f'{l["id"]}.html', i, l["title"]) for i, l in enumerate(slots, 1) if l["id"] in built_ids])
        if not big_tile:          # the large tile (restyle 1b): in the static page the first published chapter of the first module
            first = next(((i, l) for i, l in enumerate(slots, 1) if l["id"] in built_ids), None)
            if first: big_tile = start_tile(f'{first[1]["id"]}.html', f'{code} · {T("site.chapter_n", n=first[0])}', first[1]["title"])

        items = chapter_cards(code, mod, slots, built_ids, legacy_ids, cards)
        # a language link from a page this language lacks lands here (link_languages): the note at its #unavailable-<id> says so
        missing = [(l["id"], l["title"]) for l in slots if l["id"] not in built_ids]
        if code not in practice_built: missing.append((f"{code}-sovella", T("practice.title")))
        if code not in exam_built: missing.append((f"{code}-koe", T("exam.title")))
        notes = "".join(f'<p class="unavailable" id="unavailable-{lid}" role="note" tabindex="-1">{T("site.unavailable_note", title=esc(title))}</p>'
                        for lid, title in missing)
        goals = "".join(f"<li>{esc(g)}</li>" for g in mod.get("tavoitteet", []))
        body = (notes + f'<div class="mod-head">{module_icons.img(code, 56, "mod-head-icon")}<div><span class="eyebrow">{code} · {credits}</span><h1>{esc(mod["title"])}</h1></div></div>'
                f'<p class="lead">{esc(T("site.module_question." + code))}</p>'
                f'<p class="mod-status">{main_label}{(" · " + extra_label) if extra_label else ""}</p>'
                + progress_section(code, lang, mod)
                + resume_box() + f'<h2>{T("site.course_lessons")}</h2>{items}'
                + end_tiles(code, mod, T, lang, built_ids, exam_built, practice_built, rutiini_built) + '<script src="jatka.js"></script>')
        desc = T("site.course_description", code=code, title=mod["title"], done=done, n=len(slots))
        (out / f"{code}.html").write_text(page(T("site.course_title", code=code, title=mod["title"]), body,
                                                f'<a href="index.html">{T("site.name")}</a> › {code}', f"{code}.html", desc, main_class="reading module-page"))

    chapter_nav(out, modules, built_ids, practice_built, exam_built, rutiini_links)

    # Lukiokohtaiset opintojaksot (teacher 2026-10-30, scripts/local_courses.py): school-specific courses from
    # local-courses.json, apart from the national modules; a page and a front-page row in each language that has the
    # course. A language without one keeps a note at its front page's #unavailable-<CODE> for the language links.
    chapters = {l["id"]: (code, l["title"]) for code, mod in modules for l in mod.get("lessons", [])}
    # Kokeelliset tutkimukset (teacher 2026-10-30, scripts/investigations.py): one canonical page each, published like
    # a lesson when both reviews pass; the pages of the courses it names list it.
    # TVT-ohjeet (teacher 2026-10-31, scripts/guides.py): one page per skill, published like an investigation and
    # linked from every investigation that needs it; each guide names the published investigations that use it.
    guide_built = {}
    guide_ok = {g for g in guides.ids(lang) if guides.status(g, lang)["state"] == "reviewed" or (only == g) or build_all}
    for gid in guides.ids(lang):
        if only and only != gid and gid not in guide_ok: continue
        if gid not in guide_ok:
            if (LIVE / out.relative_to(SITE) / f"{gid}.html").is_file():
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {gid}.html is on the live site but its reviews are not current; this build removes it")
            continue
        guide_built[gid] = guides.load(gid, lang)
    inv_ok = [i for i in investigations.ids(lang) if investigations.status(i, lang)["state"] == "reviewed" or build_all]
    published = {f"{i}.html" for i in built_ids} | {f"{g}.html" for g in guide_built}
    for gid, d in guide_built.items():
        if only and only != gid: continue
        st = guides.status(gid, lang)
        users = [(i, investigations.load(i, lang)["title"]) for i in inv_ok
                 if any(gid in p.get("guides", []) for p in investigations.load(i, lang)["prerequisites"])
                 or f"[[ohje:{gid}|" in (investigations.folder(i, lang) / "investigation.md").read_text()]
        body, gtoc = guides.render(gid, lang, T, lambda t: nbsp_units(render_md(t)), published, users)
        for ref in guides.pic_refs(gid, lang):            # screenshots, at the same relative path as a lesson's pictures
            if not courses.pic_source(ref).is_file(): sys.exit(f"{gid}: picture {ref} not found (expected assets/{ref})")
            (SITE / ref).parent.mkdir(parents=True, exist_ok=True); shutil.copy(courses.pic_source(ref), SITE / ref); assets.append(ref)
        html = (texts(tpl).replace("{{title}}", esc(d["title"])).replace("{{course}}", "FY10").replace("{{notice}}", "" if st["state"] == "reviewed" else f'<p class="notice" role="note">{T("guides.notice_draft")}</p>')
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course="FY10")))
                .replace("{{toc}}", gtoc).replace("{{main}}", body).replace("{{scripts}}", "")
                .replace("{{description}}", esc(d["description"])).replace("{{url}}", URL + f"{gid}.html")
                .replace("{{languages}}", languages_nav(f"{gid}.html")))
        (out / f"{gid}.html").write_text(rebase(html))
        print("built", gid, f"({st['state']})")
    inv_built = {}
    for iid in investigations.ids(lang):
        if only and only != iid: continue
        st = investigations.status(iid, lang)
        if st["state"] != "reviewed" and not (only or build_all):
            if (LIVE / out.relative_to(SITE) / f"{iid}.html").is_file():
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {iid}.html is on the live site but its reviews are not current; this build removes it")
            continue
        d = investigations.load(iid, lang); course = d["courses"][0]
        copy_pics(iid, [(investigations.folder(iid, lang) / n).read_text() for n in investigations.TEXTS if (investigations.folder(iid, lang) / n).is_file()])   # the base pictures of figures (scripts/figimage.py, work queue 24)
        body, itoc = investigations.render(iid, lang, T, lambda t: nbsp_units(render_md(t)), chapters, published)
        html = (texts(tpl).replace("{{title}}", esc(d["title"])).replace("{{course}}", course).replace("{{notice}}", "" if st["state"] == "reviewed" else f'<p class="notice" role="note">{T("investigation.notice_draft")}</p>')
                .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=course)))
                .replace("{{toc}}", itoc).replace("{{main}}", body).replace("{{scripts}}", '<script src="investigation.js"></script>')
                .replace("{{description}}", esc(d["description"])).replace("{{url}}", URL + f"{iid}.html")
                .replace("{{languages}}", languages_nav(f"{iid}.html")))
        (out / f"{iid}.html").write_text(rebase(html)); inv_built[iid] = d
        print("built", iid, f"({st['state']})")
    # Course units (teacher's brief 2026-11-01, FY14; scripts/units.py): the lessons of a local course written in its
    # own language and, for a course with "translations" (FY9, teacher 2026-11-04), translated, each language version
    # published in its language's folder when its own three reviews pass (a translation only where that language has
    # the course, so its links to the course page hold). Every language's course page links each unit's version in its
    # own language when published, else the source language's, so this is decided from the reviews, not from built files.
    unit_pub = {}
    for ul, u in units.all_units():
        if not (units.status(u, ul)["state"] == "reviewed" or build_all or only == u): continue
        if units.is_translation(u, ul) and not (build_all or only) and units.load(u, ul)["course"] not in local_courses.load(ul):
            if ul == lang: print(f"note: {ul}/{u}.html waits for {units.load(u, ul)['course']} in content/{ul}/local-courses.json"); continue
        unit_pub.setdefault(u, set()).add(ul)
    if lang in units.languages(): build_units(lang, out, unit_pub)
    pankki_built = build_pankki(lang, out, unit_pub) if lang in units.languages() else []   # the task banks' pages (work queue 69.7); before the library reads which pages exist
    local = local_courses.load(lang)
    local_rows = ""; kr_built = []; lt_built = []
    ahjo_data = ahjo.load(lang)
    for code, c in local.items():
        cu = []
        for u, ls in unit_pub.items():                   # (id, the language linked, href): this language's version, else the source's
            ul = lang if lang in ls else units.lang_of(u) if units.lang_of(u) in ls else None
            if ul and units.load(u, ul)["course"] == code: cu.append((u, ul, os.path.relpath(OUTS[ul] / f"{u}.html", out).replace(os.sep, "/")))
        # the course's staged units as its chapters (B 287 K4: progress only for a course with staged chapters and a record)
        uch = [(os.path.basename(h), None, units.load(u, ul)["title"]) for u, ul, h in cu if ul == lang and "/" not in h] if c.get("chapters") else []
        order = [u["id"] if isinstance(u, dict) else u for ch in c.get("chapters", []) for u in ch["units"]]
        uch.sort(key=lambda x: order.index(x[0][:-5]) if x[0][:-5] in order else len(order))
        if local_courses.tiled(c):
            local_rows += (home_tile(f"{code}.html", code, c["title"], c["front_title"], c.get("front_line") or c["subtitle"]) if c.get("front_title")
                           else home_tile(f"{code}.html", code, local_courses.label(code), c["title"], c.get("front_line") or c["subtitle"], uch))
        kr = kilparobo.load(lang) if code == kilparobo.CODE else None   # Kilparobotiikka's team pages (teacher 2026-11-09, scripts/kilparobo.py)
        lt = lumatutor.load(lang) if code == lumatutor.CODE else None   # LUMA-tutor's pages (teacher 2026-11-09, scripts/lumatutor.py)
        ju = None if kr or lt else jaksot.course_unit(code)             # any other unit of jaksot/ that is this course's pages (71.1 PR 2.2, TSC)
        jd = jaksot.load(ju, lang) if ju else None
        if jd: jd["_course_title"] = c["title"]
        if lt:
            lt["_course_title"] = c["title"]; lt_ws = lumatutor.workshops(lang)
            body = lumatutor.hub_body(lt, local_courses.head(code, c, T), lt_ws)
        elif kr:
            kr["_course_title"] = c["title"]
            body = kilparobo.hub_body(kr, local_courses.head(code, c, T), local_courses.photos_html(c, T, heading=False), local_courses.quotes_html(c, T, heading=False))
        elif jd:
            body = jaksot.page_body(ju, jd, f"{code}.html", lang, dict(zip(("head", "notes"), local_courses.head_split(code, c, T))))
        else:
            body = local_courses.page_body(code, c, T, chapters, {f"{i}.html" for i in built_ids}, [(i, d) for i, d in inv_built.items() if code in d["courses"]],
                                           guides.course_section(T, published, lang) if code == "FY10" else "", cu, coach_parts(code, c, lang, unit_pub, T, rutiini_sivu.page_name(code) if code in rutiini_built else ""))
        prog = local_progress(code, c, lang)                 # Näytä edistyminen before the course's first section (FY9)
        if "<!--fy9-progress-->" in body: body = body.replace("<!--fy9-progress-->", polku.row_html(path_built.get(code)) + prog)   # FY9 (68.1): after the topics
        elif prog and "<h2" in body: body = body.replace("<h2", prog + "<h2", 1)
        for ph in c.get("photos", []):                  # the course's photos (local_courses.py), shared by every language like a lesson's
            (SITE / ph["src"]).parent.mkdir(parents=True, exist_ok=True); shutil.copy(ROOT / "assets" / ph["src"], SITE / ph["src"]); assets.append(ph["src"])
        name = f"{local_courses.label(code)} {c['title']}".strip()
        html = page(name, body + '<script src="invfilter.js"></script>', f'<a href="index.html">{T("site.name")}</a> › {local_courses.label(code) or esc(c["title"])}',
                    f"{code}.html", c["description"], main_class="reading module-page local-course" + (" kr-theme" if c.get("theme") == "kiviruukki" else " csi-theme" if c.get("theme") == "csi" else "") + (" kr-team" if kr or lt or jd else "") + (" lt-course" if lt else ""))
        (out / f"{code}.html").write_text(ahjo.kiviruukki_mark(html) if c.get("theme") == "kiviruukki" else html)
        if kr:                                           # its four other pages, under the course page in the breadcrumb
            ref = lambda rid: (chapters[rid][1], f"{rid}.html") if rid in chapters and rid in built_ids else None
            diary = "ahjo-projektipaivakirja.html" if ahjo_data and "ahjo-projektipaivakirja" in ahjo.ready_guides(ahjo_data) else None
            crumb = f'<a href="index.html">{T("site.name")}</a> › <a href="{code}.html">{esc(c["title"])}</a> › '
            for name, sub in ((kilparobo.PATH, kilparobo.path_body(kr, ref)), (kilparobo.SEASON, kilparobo.season_body(kr, diary)),
                              (kilparobo.MENTOR, kilparobo.mentor_body(kr)), (kilparobo.SAFETY, kilparobo.safety_body(kr, ahjo.SAFETY if ahjo_data else None))):
                title, lead = kilparobo.page(kr, name)["title"], kilparobo.page(kr, name)["lead"]   # the unit's pages are jakso.json's (scripts/jaksot.py)
                (out / name).write_text(ahjo.kiviruukki_mark(page(title, sub + '<script src="ahjo.js"></script>', crumb + esc(title), name, lead,
                                                                  main_class="reading module-page local-course kr-theme kr-team")))
                kr_built.append(name)
        if jd:                                           # the unit's other pages, under the course page in the breadcrumb
            crumb = f'<a href="index.html">{T("site.name")}</a> › <a href="{code}.html">{esc(c["title"])}</a> › '
            mark = ahjo.kiviruukki_mark if jd["jakso"]["theme"] == "kiviruukki" else (lambda h: h)
            for p in jd["pages"][1:]:
                (out / p["file"]).write_text(mark(page(p["title"], jaksot.page_body(ju, jd, p["file"], lang) + '<script src="ahjo.js"></script>', crumb + esc(p["title"]), p["file"], p["lead"],
                                                       main_class="reading module-page local-course kr-theme kr-team")))
                kr_built.append(p["file"])
        if lt:                                           # its parts, toolkit and workshop cards, under the course page in the breadcrumb
            ref = lambda rid: (chapters[rid][1], f"{rid}.html") if rid in chapters and rid in built_ids else None
            crumb = f'<a href="index.html">{T("site.name")}</a> › <a href="{code}.html">{esc(c["title"])}</a> › '
            for name, title, sub, lead in lumatutor.subpages(lt, lt_ws, lang, ref):
                ws_crumb = f'<a href="{lumatutor.section_of(lt, "suunnittele")["page"]}">{esc(lumatutor.section_of(lt, "suunnittele")["title"])}</a> › ' if name.startswith("lumatutor-tyopaja-") else ""
                (out / name).write_text(ahjo.kiviruukki_mark(page(title, sub, crumb + ws_crumb + esc(title), name, lead,
                                                                  main_class="reading module-page local-course kr-theme kr-team lt-course")))
                lt_built.append(name)
    # A unit of jaksot/ written as "pages" (scripts/jaksot.py, teacher 2026-11-12): its pages from jakso.json alone, in its
    # theme, and its row under the school's courses on the front page. No unit has them yet.
    jk_built = []
    for jid in jaksot.ids():
        row = jaksot.front_row(jid, lang)
        if not row: continue
        jd = jaksot.load(jid, lang); theme = jd["jakso"]["theme"]
        cls = {"kiviruukki": "reading module-page local-course kr-theme kr-team", "ahjo": "reading ahjo-page"}.get(theme, "reading module-page local-course")
        mark = ahjo.kiviruukki_mark if theme == "kiviruukki" else ahjo.tab_icons if theme == "ahjo" else (lambda h: h)
        first = jd["pages"][0]
        for name, title, lead, sub in jaksot.pages(jid, lang):
            crumb = f'<a href="index.html">{T("site.name")}</a> › ' + ("" if name == first["file"] else f'<a href="{first["file"]}">{esc(jd["title"])}</a> › ')
            (out / name).write_text(mark(page(title, sub, crumb + esc(title), name, lead, main_class=cls)))
            jk_built.append(name)
        local_rows += home_tile(row["href"], row["icon"], "", row["title"], row["text"])
    mixer_built = []                             # the YO-sekoitin (scripts/mixer.py): every language, when a local course asks for it
    mcode = next((code for code, c in local_courses.load().items() if c.get("mixer")), None)
    if mcode:
        crumb = f' › <a href="{mcode}.html">{mcode}</a>' if mcode in local else ""   # the course page only where this language has it
        mparts, mtiers = [], None                # the library (work queue 69.4): the FY9 short tasks in one light part per unit, fetched on the first search
        if lang in valmentaja.languages():
            midx = valmentaja.build(lang, unit_pub)
            if midx["units"]:
                mtiers = {t["id"]: t["tier"] for t in midx["tasks"] if t["kind"] == "long"}
                mparts = mixer.write_shards(midx, T, out)
                expected.extend((out.relative_to(SITE) / x["url"]).as_posix() for x in mparts)
        (out / mixer.PAGE).write_text(page(T("mixer.title"), mixer.page_body(T, mixer.items(lang, T, list(practice_built), unit_pub, mtiers), mparts) + '<script src="invfilter.js"></script>',
                                           f'<a href="index.html">{T("site.name")}</a>{crumb} › {T("mixer.title")}', mixer.PAGE, T("mixer.description")))
        mixer_built.append(mixer.PAGE)
    if mcode and local_courses.load()[mcode].get("coach") and lang in valmentaja.languages():   # the coach page (scripts/valmentaja.py, work queue 11b PR 4)
        cindex = valmentaja.build(lang, unit_pub)
        if cindex["units"]:
            crumb = f' › <a href="{mcode}.html">{mcode}</a>' if mcode in local else ""
            chapters = {n: c["title"] for n, c in enumerate((local.get(mcode) or local_courses.load()[mcode])["chapters"], 1)}
            (out / valmentaja.PAGE).write_text(page(T("coach.title"), valmentaja.page_body(T, cindex, f"{mcode}.html", lang, koetila.mini_titles(T, cindex, chapters), chapters),
                                                    f'<a href="index.html">{T("site.name")}</a>{crumb} › {T("coach.title")}', valmentaja.PAGE, T("coach.description"), main_class="reading coach-page"))
            mixer_built.append(valmentaja.PAGE)
            by_id = {t["id"]: t for t in cindex["tasks"]}
            pages = {u: UNIT_PAGES[(lang, u)] for u in {x["id"] for x in cindex["units"]} if (lang, u) in UNIT_PAGES}
            for m in cindex["minikokeet"]:           # the minikoe pages (scripts/koetila.py, 11b PR 6): the fixed sets, cut out of the unit pages above
                made = koetila.page_body(T, m, by_id, pages, chapters)
                if not made: continue
                kname, ktitle = koetila.page_name(m["id"]), koetila.title_of(T, m, chapters)
                crumb = f' › <a href="{mcode}.html">{mcode}</a>' if mcode in local else ""
                (out / kname).write_text(rebase(texts(tpl).replace("{{title}}", esc(ktitle)).replace("{{course}}", mcode).replace("{{notice}}", "")
                    .replace("{{strings}}", strings_block(None)).replace("{{back_to_course}}", esc(T("site.back_to_course", course=mcode)))
                    .replace("{{toc}}", made[1]).replace("{{main}}", f'<article id="teoria" class="inquiry practice exam kt-page">{made[0]}</article>')
                    .replace("{{scripts}}", '<script src="inquiry.js"></script><script src="selfassess.js"></script><script src="koetila.js"></script>'
                             f'<script src="valmentaja.js" data-t="{valmentaja.unit_json(T)}"></script>')
                    .replace("{{description}}", esc(T("koetila.mini_lead", minutes=m["minutes"], points=m["points"]))).replace("{{url}}", URL + kname)
                    .replace("{{languages}}", "")))
                mixer_built.append(kname)
    if lang in valmentaja.languages():           # the FY9 task index (scripts/valmentaja.py, work queue 11b PR 2): data for a later page, no page of its own
        vf = valmentaja.write(lang, out, unit_pub)
        if vf: expected.append((out.relative_to(SITE) / vf).as_posix())
    local_notes = "".join(f'<p class="unavailable" id="unavailable-{code}" role="note" tabindex="-1">'
                          f'{T("site.local_unavailable_note", title=esc(code + " " + c["title"]))}</p>'
                          for code, c in local_courses.load().items() if code not in local)
    if lang != i18n.SOURCE and grading_file() and not only:   # the teacher's page that only the Finnish has (B 1201): where its language links lead
        local_notes += (f'<p class="unavailable" id="unavailable-{tyomaara.PAGE[:-5]}" role="note" tabindex="-1">'
                        + T("site.local_unavailable_note", title='<span lang="fi">' + esc(tyomaara.TITLE) + "</span>") + "</p>")

    # The front page (restyle 1a, teacher 2026-12-06, B 287: a bento grid where every course shows; it replaces the
    # compact one-screen page of 2026-11-03, the Tulossa list, the planned courses' grey rows and the work-in-progress
    # badge). The heading and one line under it; the large tile (start_tile: the first chapter and Aloita, or where the
    # reader is and Jatka; restyle 1b); the modules' tiles, each with its chapters for the progress jatka.js draws; then, under the school's logo, the school's own courses' tiles.
    # The study guide is a page of its own, nain-opiskelet.html (study_guide), linked from the header.
    school = next(iter(local.values()))["school"] if local else ""
    ahjo_data = ahjo.load(lang)
    if ahjo_data: local_rows += ahjo_tiles(ahjo_data, local_courses.planned(lang))   # Ahjo 1, Ahjo 2 and Dronelabra close the school's tiles
    home = (local_notes +
        f'<section class="home-intro" aria-labelledby="h-intro"><h1 id="h-intro">{T("site.home_h1")}</h1>'
        f'<p class="lead">{T("site.home_sub")}</p></section>'
        + "<!--haku-->" +
        f'<section class="catalogue" id="moduulit" aria-labelledby="h-modules"><h2 id="h-modules" class="visually-hidden">{T("site.modules")}</h2>'
        f'{big_tile}<ul class="tiles">{catalogue}</ul>'
        # the school's own courses under the school's logo (teacher 2026-11-04: its emblem and name; B 287 K5: the logo is the heading, no new text)
        + (f'<h3 class="mod-school"><img src="brand/kiviruukin-lukio-rivi-musta.svg" alt="{esc(school)}" width="293" height="32"></h3>'
           f'<ul class="tiles local-tiles">{local_rows}</ul>' if local_rows else "")
        + '</section><script src="jatka.js"></script>')
    # Kaavahakemisto (work queue 17f PR 1, scripts/kaavahakemisto.py): the MAFY-named formulas of docs/*/kaavanimet.tsv, linked to
    # the chapters and units this language publishes; linked from Käsitteet and Näin opiskelet (K9), not from the menu
    kaava_pub = {}
    for code, _ in modules:
        kaava_pub.update({cid: (title, f"{cid}.html") for cid, title in chapter_titles(code, built_ids).items()})
    for u, ls in unit_pub.items():
        ul = lang if lang in ls else units.lang_of(u) if units.lang_of(u) in ls else None
        if ul: kaava_pub[u] = (units.load(u, ul)["title"], os.path.relpath(OUTS[ul] / f"{u}.html", out).replace(os.sep, "/"))
    kaava_titles = {c: t["title"] for c, t in modules}
    kaava_titles.update({c: v["title"] for c, v in local.items()})
    kaava_mods = kaavahakemisto.collect(lang, kaava_pub, kaava_titles)
    global FORMULA_PAGE
    FORMULA_PAGE = kaavahakemisto.PAGE if kaava_mods else None
    if kaava_mods:
        (out / kaavahakemisto.PAGE).write_text(page(T("kaavat.title"), kaavahakemisto.body(T, kaava_mods), f'<a href="index.html">{T("site.name")}</a> › {esc(T("kaavat.title"))}',
                                                    kaavahakemisto.PAGE, T("kaavat.lead"), main_class="reading kaava-page"))
    # Simulaatiogalleria (work queue 17f PR 2, scripts/simulaatiogalleria.py): every published chapter with a simulation, linked to its
    # Tutki stage; linked from Käsitteet and Näin opiskelet (K9), not from the menu
    sim_mods = simulaatiogalleria.collect(modules, built_ids, simulaatiogalleria.sim_ids(courses.lessons()))
    global SIM_PAGE
    SIM_PAGE = simulaatiogalleria.PAGE if sim_mods else None
    if sim_mods:
        (out / simulaatiogalleria.PAGE).write_text(page(T("simulaatiot.title"), simulaatiogalleria.body(T, sim_mods, UP), f'<a href="index.html">{T("site.name")}</a> › {esc(T("simulaatiot.title"))}',
                                                        simulaatiogalleria.PAGE, T("simulaatiot.lead"), main_class="reading kaava-page sim-page"))
    # Käsitetakomo (teacher 2026-11-03, scripts/concept_cards.py): every module's cards, topics and the student's own deck
    if concept_cards.modules(concept_cards.data_lang(lang)):
        names = {c: course_text(c, curriculum[c])["title"] for c in concept_cards.modules(concept_cards.data_lang(lang))}
        (out / concept_cards.APP).write_text(page(T("cards.app_title"), concept_cards.app_page_body(T, lang, names, {k: v for c in names for k, v in chapter_titles(c).items()}, FORMULA_PAGE, SIM_PAGE),
                                             f'<a href="index.html">{T("site.name")}</a> › {T("cards.app_title")}', concept_cards.APP, T("cards.app_description"), main_class="reading kc-app-page"))
    home = home.replace("<!--haku-->", f'<div class="home-search">{search_box(lang)}{shortcuts(out)}</div>')
    (out / "index.html").write_text(front_chrome(page(T("site.home_title"), home, "", "index.html", T("site.home_description"), main_class="home",
                                         full_title=f'{T("site.name")} — {T("site.subtitle")}')))
    (out / "haku.html").write_text(page(T("haku.title"), f'<h1>{esc(T("haku.title"))}</h1>{search_box(lang, autofocus=True)}{shortcuts(out)}',
                                        f'<a href="index.html">{T("site.name")}</a> › {esc(T("haku.title"))}', "haku.html", T("haku.placeholder"), main_class="reading haku-page"))
    expected.append((out.relative_to(SITE) / "haku.html").as_posix())
    # Hakuindeksi (work queue 86.1, scripts/haku.py): haku/<lang>.json, generated from the pages and sources above; haku.html and the front page read it (templates/haku.js)
    hk_units = [(u, v[0], v[1]) for u, v in kaava_pub.items() if u in unit_pub]
    hk_pages = [(title, f) for title, f in ((T("simulaatiot.title"), SIM_PAGE), (T("kaavat.title"), FORMULA_PAGE), (T("cards.app_title"), concept_cards.APP),
                                            (T("mixer.title"), mixer.PAGE), (T("coach.title"), valmentaja.PAGE)) if f and (out / f).is_file()]
    expected.append((out.relative_to(SITE) / haku.write(
        lang, out, modules=modules, built=built_ids, kaava_mods=kaava_mods, sim_mods=sim_mods, local={c: v["title"] for c, v in local.items()}, units=hk_units, pages=hk_pages,
        labels={**dict(inquiry.stages()), "exercises": inquiry.exercises_title()},
        type_words={"s": T("simulaatiot.title"), "f": T("kaavat.title"), "k": T("cards.app_title")})).as_posix())
    # Lukuvinkit (teacher 2026-11-03, scripts/reading_tips.py): a reading list of physics books, linked from every header (not the footer, teacher 2026-11-04)
    rt = reading_tips.load(lang) if reading_tips.SOURCE.is_file() else None
    if rt: (out / reading_tips.PAGE).write_text(page(rt["title"], reading_tips.body(T, lang), f'<a href="index.html">{T("site.name")}</a> › {esc(rt["title"])}',
                                              reading_tips.PAGE, rt["description"], main_class="reading reading-tips"))
    # Kuuntele ja katso fysiikkaa (teacher 2026-11-17, scripts/media_tips.py): podcasts, documentaries and videos, linked from every header.
    # Its note to the other language's page: fi and fi-easy -> en, en -> fi (a page every language builds, so the link never misses).
    if media_tips.source_exists():
        mt = media_tips.load(lang)
        other = f"{UP}{media_tips.PAGE}" if lang == "en" else f"{'../' if lang != i18n.SOURCE else ''}en/{media_tips.PAGE}"
        mnames = {c: course_text(c, curriculum[c])["title"] for c in media_tips.MODULES if c in curriculum}
        (out / media_tips.PAGE).write_text(page(mt["title"], media_tips.body(T, lang, mnames, other), f'<a href="index.html">{T("site.name")}</a> › {esc(mt["title"])}',
                                                 media_tips.PAGE, mt["description"], main_class="reading reading-tips media-page"))
    # Vihkot (teacher 2026-11-07, scripts/booklets.py): the printable A5 books of the courses, linked from every header
    bk_titles = {c: course_text(c, curriculum[c])["title"] for c in curriculum if c.startswith("FY")}
    (out / booklets.PAGE).write_text(page(T("site.booklets"), booklets.body(T, lang, bk_titles, lambda c: module_icons.img(c, 40)),
                                          f'<a href="index.html">{T("site.name")}</a> › {esc(T("site.booklets"))}', booklets.PAGE,
                                          T("booklets.lead"), main_class="reading booklets-page"))
    # Korjausluettelo (work queue 45a, B 229): the corrections of the printed booklets, built once its texts are approved and in lang/
    if korjaukset.enabled(T):
        ctitle = {l["id"]: l["title"] for c in curriculum if c.startswith("FY") for l in curriculum[c]["lessons"]}
        (out / korjaukset.PAGE).write_text(page(T("korjaukset.title"), korjaukset.body(T, lang, lambda i: ctitle.get(i, i)),
                                                f'<a href="index.html">{T("site.name")}</a> › <a href="{booklets.PAGE}">{esc(T("site.booklets"))}</a> › {esc(T("korjaukset.title"))}',
                                                korjaukset.PAGE, T("korjaukset.lead", version=korjaukset.current_version()), main_class="reading booklets-page"))
    # Näin opiskelet (teacher 2026-11-04, renewed 2026-11-08): the study guide alone, apart from the books of Kirjavinkit;
    # its header link says it is the page shown
    (out / STUDY_PAGE).write_text(page(T("guide.title"), study_guide(), f'<a href="index.html">{T("site.name")}</a> › {esc(T("site.study"))}',
                                       STUDY_PAGE, T("guide.description"), main_class="reading study-page")
                                  .replace('<a class="nav-study" href=', '<a class="nav-study" aria-current="page" href=', 1))
    # Sivustosta (teacher 2026-11-04): the teacher's own text, content/<lang>/tietoa.md (the Finnish where a language has
    # none). No page of the site links to the teacher's portfolio (teacher 2026-11-04: students should not find it)
    about_md = next((f for f in (ROOT / "content" / lang / "tietoa.md", ROOT / "content" / i18n.SOURCE / "tietoa.md") if f.is_file()), None)
    about_body = render_md(about_md.read_text()) if about_md else f'<h1>{T("site.about")}</h1><p class="lead">{T("site.about_lead")}</p>'
    # in Kiviruukin lukio's colours under the school's logo (teacher 2026-11-04, after his school pages; site.css .about-page)
    h1 = re.match(r"\s*(<h1>.*?</h1>)", about_body, re.S)
    hero = ('<header class="about-hero"><img class="about-logo" src="brand/kiviruukin-lukio-oikea-valkoinen.svg" alt="Kiviruukin lukio" width="175" height="100">'
            + (h1.group(1) if h1 else "") + '</header>')
    about_body = hero + (about_body[h1.end():] if h1 else about_body)
    (out / ABOUT).write_text(ahjo.kiviruukki_mark(page(T("site.about"), f'<article class="about">{about_body}</article>',
                                  f'<a href="index.html">{T("site.name")}</a> › {T("site.about")}', ABOUT, T("site.about_lead"), main_class="reading about-page")))
    if FORMS and lang in SUBMISSION_LANGS:   # Palautukset (teacher 2026-11-06): where the chapters have the button
        (out / FORMS_PAGE).write_text(page(forms_title(), forms_page_body(), f'<a href="index.html">{T("site.name")}</a> › {esc(forms_title())}',
                                           FORMS_PAGE, T("site.returns_desc"), main_class="reading return-page"))
    teacher_built = False
    if grading_file():   # Työkalut (teacher 2026-11-08): the grading tool and the classroom screen, linked from the footers
        gf = grading_file()
        if lang == i18n.SOURCE:   # the tools once, beside the Finnish pages in their own folder; the other languages' pages link there (rebase)
            shutil.rmtree(out / "tyokalut", ignore_errors=True)
            if TOOLS.is_dir(): shutil.copytree(TOOLS, out / "tyokalut")
            (out / "tyokalut").mkdir(exist_ok=True)
            if gf.is_file(): shutil.copyfile(gf, out / "tyokalut" / gf.name)   # else palautus_tasks.py adds it after this build
        workload = ""
        if lang == i18n.SOURCE and not only:   # Ydinpolku ja työmäärä (B 1201): the teacher's, in Finnish
            chem = courses.chemistry()
            chapters = [(code, m["title"], [(("ke/" if code in chem else "") + f'{x["id"]}.html', x["title"],
                                             tyomaara.estimate(courses.find_lesson(x["id"]), core_ids))
                                            for x in sorted(metas, key=lambda x: int(x["id"].rsplit("-", 1)[1]))])
                        for code, m, metas in [(k, v, built.get(k, [])) for k, v in modules] + [(k, chem[k], v) for k, v in sorted(ke_built.items())]
                        if metas]
            (out / tyomaara.PAGE).write_text(page(tyomaara.TITLE, tyomaara.body(chapters), f'<a href="index.html">{T("site.name")}</a> › <a href="{TEACHER_PAGE}">{esc(T("teacher.title"))}</a> › {esc(tyomaara.TITLE)}',
                                                  tyomaara.PAGE, tyomaara.LEAD, main_class="reading teacher-page"))
            workload = f'<p><a href="{tyomaara.PAGE}">{esc(tyomaara.TITLE)}</a></p>'
        (out / TEACHER_PAGE).write_text(page(T("teacher.title"), teacher_page_body(gf.name, workload), f'<a href="index.html">{T("site.name")}</a> › {esc(T("teacher.title"))}',
                                             TEACHER_PAGE, T("teacher.desc"), main_class="reading teacher-page"))
        teacher_built = True
    # Ahjo Makerspace (teacher 2026-11-08, scripts/ahjo.py): its start page, resource bank and safety section in every language
    ahjo_built = []
    if ahjo_data:
        mod_titles = {k: course_text(k, curriculum[k])["title"] for k, _ in modules}
        lesson_titles = {lid: t for k, _ in modules for lid, t in chapter_titles(k).items()}
        def ahjo_ref(rid):
            if rid in built_ids: return lesson_titles[rid], "lesson", False
            if rid in guide_built: return guide_built[rid]["title"], "guide", False
            if rid in inv_built: return inv_built[rid]["title"], "investigation", False
            if lang != i18n.SOURCE and (OUTS[i18n.SOURCE] / f"{rid}.html").is_file():   # only the Finnish page: linked there, marked "in Finnish"
                fi_only = not lang.startswith("fi")
                if rid in guides.ids(): return guides.load(rid)["title"], "guide", fi_only
                if rid in investigations.ids(): return investigations.load(rid)["title"], "investigation", fi_only
                return next(l["title"] for k, m in curriculum.items() if not k.startswith("_") for l in m.get("lessons", []) if l["id"] == rid), "lesson", fi_only
            return None
        planned = local_courses.planned(lang)
        crumb = f'<a href="index.html">{T("site.name")}</a> › '
        home_crumb = crumb + f'<a href="{ahjo.PAGE}">{esc(ahjo_data["title"])}</a> › '
        u = ahjo_data["ui"]; pages = [
            (ahjo.PAGE, ahjo_data["title"], ahjo.start_body(ahjo_data, planned, local, mod_titles, ahjo_ref), crumb + esc(ahjo_data["title"]), ahjo_data["description"]),
            (ahjo.BANK, u["bank_h"], ahjo.bank_body(ahjo_data, planned, local, mod_titles, ahjo_ref), home_crumb + esc(u["bank_h"]), u["bank_page_lead"]),
            (ahjo.SAFETY, u["safety_page_title"], ahjo.safety_body(ahjo_data, lang, render_md), home_crumb + esc(u["safety_h"]), u["safety_page_lead"]),
            (ahjo.PROJECTS, u["projects_h"], ahjo.projects_body(ahjo_data, planned, local, mod_titles), home_crumb + esc(u["projects_h"]), u["projects_page_lead"])]
        for c in ahjo_data["courses"]:            # Ahjo 1 and Ahjo 2 each on its own page (teacher 2026-11-08)
            ct = ahjo.course_info(c["code"], planned, local)[0]
            pages.append((ahjo.course_page(c["code"]), f'{ct}: {c["subtitle"]}', ahjo.course_body(ahjo_data, c, planned, local, mod_titles, ahjo_ref),
                          home_crumb + esc(ct), c["subtitle"]))
            for i, l in enumerate(c.get("lessons", []), 1):   # every lesson its own working view (teacher 2026-11-09)
                lt = l.get("make") or l["title"]
                pages.append((ahjo.lesson_page(c["code"], i), f'{ct}, {u["lesson_n"].replace("{n}", str(i))}: {lt}',
                              ahjo.lesson_body(ahjo_data, c, i, planned, local, ahjo_ref),
                              home_crumb + f'<a href="{ahjo.course_page(c["code"])}">{esc(ct)}</a> › ' + esc(u["lesson_n"].replace("{n}", str(i))), l["text"]))
        for g in ahjo.ready_guides(ahjo_data):   # an Ahjo guide the teacher marked ready: its own page under the bank
            r = next(r for r in ahjo_data["resources"] if r.get("id") == g)
            pages.append((f"{g}.html", r["title"], ahjo.guide_body(ahjo_data, g, lang, render_md),
                          home_crumb + f'<a href="{ahjo.BANK}">{esc(u["bank_h"])}</a> › ' + esc(r["title"]), r["text"]))
        for name, title, body, crumbs, desc in pages:
            (out / name).write_text(ahjo.tab_icons(page(title, body, crumbs, name, desc, main_class="reading ahjo-page")))
            ahjo_built.append(name)
    # Tietosuoja (teacher 2026-11-04): content/<lang>/tietosuoja.md (the Finnish where a language has none), linked from every footer
    priv_md = next((f for f in (ROOT / "content" / lang / "tietosuoja.md", ROOT / "content" / i18n.SOURCE / "tietosuoja.md") if f.is_file()), None)
    if priv_md:
        (out / PRIVACY).write_text(page(T("site.privacy"), f'<article class="privacy">{render_md(priv_md.read_text())}</article>' + kaikki_block(),
                                        f'<a href="index.html">{T("site.name")}</a> › {T("site.privacy")}', PRIVACY, T("site.privacy_lead"), main_class="reading privacy-page"))
    # Luvut (work queue 73.1, teacher 2026-12-09, B 334): the counts of the site, computed here from the sources; Finnish and English,
    # no link from the menu; examples come from the named list scripts/luvut_esimerkit.json (published tasks only, no answers)
    luvut_built = lang in luvut.PAGE_LANGS and not only
    if luvut_built:
        luvut_stats = luvut.stats(states, unit_pub)   # counted once, from the Finnish sources, and shown in both languages
        render = {"md": lambda t: nbsp_units(render_md(t)), "data_table": data_table, "figure": lambda f: figcat.figure_html(f, T.lang, None)}
        (out / luvut.PAGE).write_text(page(T("luvut.title"), f'<article class="luvut">{luvut.body(luvut_stats, T, luvut.today(lang), luvut.examples_html(T, lang, render, unit_pub), {u: units.load(u, lang)['title'] for u in valmentaja.fy9_units(lang)})}</article><script src="lesson.js"></script>',
                                           f'<a href="index.html">{T("site.name")}</a> › {esc(T("luvut.title"))}', luvut.PAGE, T("luvut.note"), main_class="reading luvut-page"))
    if SITE.name == "site.tmp":                  # a lesson leaves the live site only with a warning (an annotation on CI)
        live = LIVE / out.relative_to(SITE)
        for old_page in sorted(live.glob("*.html")):
            lid = old_page.stem
            if lid in states and lid not in built_ids:
                why = ", ".join(f"{n}={v}" for n, v in states[lid]["reports"].items() if v != "missing") or "no reports"
                removed.append(lid if lang == i18n.SOURCE else f"{lang}/{lid}")
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {old_page.relative_to(LIVE)} is on the live site but its reviews are not current ({why}); this build removes it")
    # Kemia (teacher 2026-12-28, scripts/kemia.py, docs/KEMIA_PLAN.md): the chemistry front page and the module pages KE1-KE7 from
    # kemia/curriculum.json with the physics pages' template and parts; a chapter is linked once it is published and "tulossa"
    # until then; a preview has the pages too. Another language has them once its courses.json has "_chemistry".
    expected.extend(kemia.build(sys.modules[__name__], SITE, lang, ke_built, cards, ke_exam_built, ke_practice_built, ke_rutiini_built, ke_rutiini_links))
    pre = out.relative_to(SITE).as_posix() + "/" if out != SITE else ""
    expected.extend(pre + n for n in ["index.html", ABOUT] + ([PRIVACY] if priv_md else []) + ([luvut.PAGE] if luvut_built else []) + ([TEACHER_PAGE] if teacher_built else []) + ([tyomaara.PAGE] if teacher_built and lang == i18n.SOURCE and not only else []) + ([concept_cards.APP] if concept_cards.modules(concept_cards.data_lang(lang)) else []) + ([reading_tips.PAGE] if reading_tips.SOURCE.is_file() else []) + ([media_tips.PAGE] if media_tips.source_exists() else []) + [booklets.PAGE, STUDY_PAGE] + ([korjaukset.PAGE] if korjaukset.enabled(T) else []) + ahjo_built + kr_built + lt_built + jk_built + [f"{c}.html" for c, _ in modules] + [f"{c}.html" for c in local] + [f"{i}.html" for i in built_ids] + [f"{i}.html" for i in inv_built] + [f"{g}.html" for g in guide_built] + [practice.page_name(c) for c in practice_built] + [practice.page_name(c + practice.EXAM) for c in exam_built] + [rutiini_sivu.page_name(c) for c in rutiini_built] + mixer_built + pankki_built
                    + [f"{u}.html" for u, ls in unit_pub.items() if lang in ls and not only])
    if SITE.name == "site.tmp" and lang in units.languages():   # a unit that lost its reviews leaves the site only with a warning
        for u in units.ids(lang):
            if lang not in unit_pub.get(u, ()) and (LIVE / out.relative_to(SITE) / f"{u}.html").is_file():
                print(f"{'::warning::' if os.environ.get('GITHUB_ACTIONS') else 'WARNING:'} {u}.html is on the live site but its reviews are not current; this build removes it")
    print(f"built {pre or ''}index +", len(modules), "module pages ->", ((LIVE if SITE.name == "site.tmp" else SITE) / pre).relative_to(ROOT),
          f"({sum(m['state'] == 'reviewed' for ms in built.values() for m in ms)} reviewed, {len(legacy_ids)} legacy, "
          f"{sum(m['state'] == 'draft' for ms in built.values() for m in ms)} draft" + (f", {len(removed)} removed: {', '.join(removed)}" if removed else "") + ")")


if concept_cards.errors(): sys.exit("\n".join(["ERROR: concept cards (scripts/concept_cards.py):"] + concept_cards.errors()))
LANGS = i18n.languages()                          # fi at site/, every other language at site/<lang>/
OUTS = {lang: SITE if lang == i18n.SOURCE else SITE / lang for lang in LANGS}
for lang in LANGS: build_language(lang)
# Installable site (work queue 17a PR 2): one manifest per language, in that language's folder, so start_url is its front page and
# the scope its folder. Names are the interface strings the pages already show; the icons are made from the symbol (scripts/brand_icons.py).
for lang in LANGS:
    i18n.set_lang(lang); _up = "" if lang == i18n.SOURCE else "../"
    _icon = lambda f, sz, purpose="any": {"src": f"{_up}brand/{f}", "sizes": f"{sz}x{sz}", "type": "image/png", "purpose": purpose}
    (OUTS[lang] / "needs.json").write_text(json.dumps(needs.needs_json(lang), ensure_ascii=False, separators=(",", ":")) + "\n")   # the prerequisite map for the learning path (work queue 48 PR 2); no student data
    (OUTS[lang] / "manifest.webmanifest").write_text(json.dumps({
        "name": f'{T("site.name")} – {T("site.subtitle")}', "short_name": T("site.name"), "lang": T("format.html_lang"),
        "start_url": "index.html", "scope": "./", "display": "standalone", "background_color": "#f7f3ec", "theme_color": "#f7f3ec",
        "icons": [_icon("ruukkilabra-192.png", 192), _icon("ruukkilabra-512.png", 512), _icon("ruukkilabra-maskable-512.png", 512, "maskable")]},
        ensure_ascii=False, indent=2) + "\n")
link_languages()
i18n.set_lang(i18n.SOURCE)
# Cache busting (teacher 2026-11-03: a page fetched just after a deploy showed new HTML with yesterday's cached site.css):
# every link to a shared stylesheet or script carries ?v=<first 8 hex of its SHA-256>, so a changed file is a new URL.
SHARED = ("site.css", "lesson.js", "sim-embed.js", "inquiry.js", "selfassess.js", "investigation.js", "invfilter.js", "padstore.js", "palautus.js", "readaloud.js", "kortit.js", "tehty.js", "omaarvio.js", "valmentaja.js", "koetila.js", "rutiini.js", "jatka.js", "jakso-vaiheet.js", "projektit.js", "ahjo.js", "lumatutor.js", "offline.js", "kaikki.js", "siirto.js", "qr-siirto.js", "edistyminen.js", "poista.js", "virhe.js", "haku.js", "harjoittelu.js", "ohjaus.js")
_ver = {f: hashlib.sha256((SITE / f).read_bytes()).hexdigest()[:8] for f in SHARED if (SITE / f).is_file()}
# Service worker (work queue 17a PR 1): site/sw.js at the root covers the language folders too. Its text carries the hash of the shared
# files, so a new release is a new worker. FL_SW_KILL=1 publishes the self-removing worker instead (docs/audits/2026-11-15-kehitys-ilman-kirjautumista.md).
if os.environ.get("FL_SW_KILL") == "1": (SITE / "sw.js").write_text((TPL / "sw-kill.js").read_text())
else: (SITE / "sw.js").write_text((TPL / "sw.js").read_text().replace("__FL_BUILD__", hashlib.sha256("".join(sorted(_ver.values())).encode()).hexdigest()[:12]))
_ref = re.compile(r'((?:href|src)="(?:\.\./)*)(' + "|".join(re.escape(f) for f in _ver) + r')(?:\?v=[0-9a-f]*)?"')
def share_meta(html, rel):
    """Share preview (teacher 2026-12-02): og:image with its size and alt text and twitter:card on every page, and the front pages' og:url and
    canonical as the folder (https://ruukkilab.fi/, not .../index.html). The image is the one of the page's language (scripts/jakokuva.py)."""
    m = re.search(r'<meta property="og:url" content="([^"]*)">', html)
    if not m or 'property="og:image"' in html: return html
    lang = "en" if re.search(r'<html[^>]*\blang="en"', html[:400]) else "fi"
    site = json.loads((ROOT / "lang" / (("fi-easy" if rel.parts[0] == "fi-easy" else lang) + ".json")).read_text())["site"]
    img = f'{BASE_URL}brand/ruukkilabra-jakokuva-{lang}.png'
    alt = site["name"] + ": " + site["home_title"]
    for _c in local_courses.load().values():   # a course's own share image, alt text and og:locale (local-courses.json "share", work queue 75.S1)
        _s = _c.get("share")
        if _s and rel.parent == pathlib.Path(".") and any(fnmatch.fnmatch(rel.name, g) for g in _s["pages"]):
            img, alt = f'{BASE_URL}brand/{_s["image"]}', _s["alt"]
            html = re.sub(r'(<meta property="og:locale" content=")[^"]*"', rf'\g<1>{_s["locale"]}"', html, count=1)
    tags = (f'\n<meta property="og:image" content="{img}">\n<meta property="og:image:type" content="image/png">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{esc(alt)}">\n<meta name="twitter:card" content="summary_large_image">')
    html = html.replace(m.group(0), m.group(0) + tags, 1)
    if rel.name == "index.html":
        short = m.group(1)[:-len("index.html")]
        html = html.replace(f'content="{m.group(1)}"', f'content="{short}"', 1).replace(f'rel="canonical" href="{m.group(1)}"', f'rel="canonical" href="{short}"', 1)
    return html


for _page in SITE.rglob("*.html"):
    if "vendor" in _page.relative_to(SITE).parts: continue
    _old = _page.read_text(); _new = share_meta(_ref.sub(lambda m: f'{m[1]}{m[2]}?v={_ver[m[2]]}"', _old), _page.relative_to(SITE))
    if _page.parent == SITE and (SITE / "audio" / "fi" / f"{_page.stem}.json").is_file():   # recorded read-aloud (readaloud.js "audio"): only a page that has recordings asks for them
        _new = _new.replace('<script id="fl-strings" type="application/json">{"js"', f'<script id="fl-strings" type="application/json">{{"audio": "{_page.stem}", "js"', 1)
    if "<table" in _new: _new = tablefit.fit(_new, tablefit.finnish_page(_new))   # no table scrolls sideways (2026-11-08)
    if 'class="ch-box"' in _new: _new = tablefit.cards(_new, tablefit.finnish_page(_new))   # a card's very long word breaks at a syllable (2026-11-11)
    if 'class="kc-item"' in _new: _new = tablefit.kc_items(_new, tablefit.finnish_page(_new))   # the card list without scripts (work queue 8d)
    if 'practice-task' in _new: _new = tablefit.practice_titles(_new, tablefit.finnish_page(_new))   # a Sovella task title's very long word breaks at a syllable (work queue 44.7)
    if 'class="prior-link"' in _new or 'class="prior-row"' in _new:   # check 12: a prior-knowledge link must lead to a built page
        _new, _w, _e = needs.fix_links(_new, _page.parent)
        for _m in _w: print(f"WARNING {_page.relative_to(SITE)}: {_m}")
        for _m in _e: print(f"WARNING {_page.relative_to(SITE)}: {_m}")
        _e = needs.fatal_errors(_e, _page.stem, only)
        if _e: sys.exit("\n".join(f"{_page.relative_to(SITE)}: {_m}" for _m in _e))
    if tablefit.EN_ONLY in _new and "\u00ad" in _new:   # 71.5: a unit written in English never carries Finnish soft hyphens, in any site language
        sys.exit(f"{_page.relative_to(SITE)}: English-only unit content has soft hyphens (Finnish hyphenation of English words, scripts/tablefit.py finnish_page)")
    if _new != _old: _page.write_text(_new)
if SITE.name == "site.tmp":                      # check the render, then swap it in; the old site comes back if the swap fails
    expected += ["site.css", "lesson.js", "sim-embed.js", "inquiry.js", "selfassess.js", "investigation.js", "invfilter.js", "padstore.js", "palautus.js", "readaloud.js", "kortit.js", "tehty.js", "omaarvio.js", "valmentaja.js", "koetila.js", "rutiini.js", "jatka.js", "jakso-vaiheet.js", "projektit.js", "ahjo.js", "lumatutor.js", "offline.js", "kaikki.js", "siirto.js", "qr-siirto.js", "edistyminen.js", "poista.js", "virhe.js", "haku.js", "harjoittelu.js", "ohjaus.js", "sw.js"] + [("" if l == i18n.SOURCE else l + "/") + f for l in LANGS for f in ("manifest.webmanifest", "needs.json")] + card_files + assets + _kalvot
    broken = [n for n in expected if not (SITE / n).is_file() or (SITE / n).stat().st_size == 0]
    if broken or not (SITE / "vendor").is_dir(): sys.exit(f"build check failed, site/ left unchanged: missing or empty {broken or ['vendor/']}")
    old = ROOT / "site.old"
    if old.exists(): shutil.rmtree(old)
    if LIVE.exists(): LIVE.rename(old)
    try: SITE.rename(LIVE)
    except BaseException:
        if old.exists(): old.rename(LIVE)
        raise
    shutil.rmtree(old, ignore_errors=True)
