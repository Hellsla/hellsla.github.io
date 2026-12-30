"""Ahjo Makerspace (teacher 2026-11-08; docs/PORTAL_ARCHITECTURE.md section C): Kiviruukin lukio's makerspace inside
Ruukkilabra, in the school's colours (navy #012169, pink #fca5c7, Lato headings, Work Sans text; site.css "Ahjo") under
the site's common header, with the original Ahjo Makerspace logo (assets/shared/brand/ahjo-makerspace-logo.svg, the
teacher's file byte for byte: never redrawn, recoloured or cropped; LOGO_SHA256 pins it). The front page's course list
shows only the mark (rays and anvil, teacher 2026-11-08) on the same white rounded square as the module icons: MARK,
cut from the logo by mark_svg() with its paths copied unchanged and the name's two paths left out.

jaksot/ahjo/jakso.json is the source (Finnish; "ahjo.json" below, the layout is scripts/jaksot.py's); jaksot/ahjo/<lang>/jakso.json has the same ids in another language, and a language
without one shows the Finnish (fi-easy). build.py renders three pages in every language:
  ahjo.html               the start page: what Ahjo is, Ahjo 1 and Ahjo 2, the bank's topics, the equipment, safety,
                          and the studies linked to Ahjo
  ahjo-materiaalit.html   the resource bank: every resource under its one category, with the courses that use it
  ahjo-turvallisuus.html  the safety section: its topics and their status
  ahjo-projektit.html     the project bank: project cards, approved first, then proposals

Fields of ahjo.json (texts in the file's language):
  title, eyebrow, lead, opening, description   the start page's heading and its lines
  ui                       the section's interface texts; a count is {"one", "other"} with {n}
  courses                  [{code, subtitle, topics, goals?, lessons?, plan_status?}] (goals complete "Opintojaksolla
                           opit"; lessons: 16 x {title, text, example?}; plan_status "draft" until the teacher approves): Ahjo 1 and Ahjo 2. Their name and one-line description come
                           from local-courses.json ("_planned" by icon code, or the course itself once it is a real
                           local course with its own page, which is then linked): one source, never written twice
  categories               [{id, icon, title, text}]: the bank's main categories, in order (ICONS names the icon)
  resources                one entry per resource, each in exactly one category (its one home):
                             {ref, category, why, courses}         an existing Ruukkilabra page (a chapter, an
                                                                    investigation or a TVT-ohje) by its id, linked only
                                                                    where it is published, never copied
                             {id, category, title, text, status, courses, subjects?}
                                                                    an Ahjo guide "ahjo-<name>": "planned" is listed as
                                                                    coming and has no page; "draft" and "ready" need
                                                                    their text in jaksot/ahjo/[<lang>/]kohteet/<id>.md and become
                                                                    <id>.html. "draft" (teacher 2026-11-08) is a written
                                                                    guide nobody has yet tried on Ahjo's own devices: the
                                                                    page and every list mark it "Luonnos", and only the
                                                                    teacher sets "ready". A guide's text has the twelve
                                                                    sections of ui.guide_sections as its ## headings, in
                                                                    that order (one structure for every guide, after
                                                                    SparkFun's experiment guide and Prusa's project
                                                                    template; docs: the benchmark report)
                             {safety: true, category, courses}     the safety section
                           courses: course codes that use the resource (a module, a local or a planned course);
                           subjects: other subjects it suits, as plain words (not courses)
  equipment_status         "tuleva" (coming, the heading says "Ahjon tuleva laitteisto") or "kaytossa"; an item
                           may be {"name", "status"} to differ from it, so no structure changes when devices arrive
  equipment                [{id, icon, title, items}]: equipment groups; what the school's list names, no models
  safety                   [{id, title, covers, status?, approved_by?, date?}]: the safety topics. Status
                           "valmisteilla" (default) shows the topic as being prepared; "hyvaksytty" needs approved_by,
                           date and the text in jaksot/ahjo/[<lang>/]kohteet/turvallisuus/<id>.md (the Finnish as fallback).
                           Only the school's responsible staff approve a topic; nothing here is an approval system
  projects                 [{id, status, title, summary, problem, skills, materials, success, next, level, lessons, courses,
                           subjects, inspiration: [{source, title, url}]}]: the project bank's cards (teacher 2026-11-08),
                           original texts with a link to the page that inspired each (https on a site in SOURCE_HOSTS;
                           checked by hand when written). level 1–3, lessons about how many 75-minute lessons. Status
                           "ehdotus" (a proposal) until the teacher sets "hyvaksytty" with approved_by and date
  links                    [{course, text, categories}]: Ruukkilabra studies linked to Ahjo (existing codes only)

  python scripts/ahjo.py   validate (also run by build.py)
"""
import hashlib, json, re, sys, pathlib, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import i18n, jaksot

JAKSO = "ahjo"                         # jaksot/ahjo/ (scripts/jaksot.py)
SOURCE = jaksot.source(JAKSO)
LOGO = ROOT / "assets/shared/brand/ahjo-makerspace-logo.svg"
LOGO_SRC = "brand/ahjo-makerspace-logo.svg"
LOGO_SHA256 = "53cb75c6c45b7adef3d57c59c75cdc2bb220d25ccf75faa71858a27d59823e26"   # Ahjo_Makerspace_logo.svg as the teacher gave it (2026-11-08)
MARK = ROOT / "assets/shared/brand/ahjo-makerspace-merkki.svg"
MARK_SRC = "brand/ahjo-makerspace-merkki.svg"


TAB_ICONS = {"brand/ruukkilabra-32.png": "brand/ahjo-32.png", "brand/ruukkilabra-symboli.svg": MARK_SRC, "brand/ruukkilabra-180.png": "brand/ahjo-180.png"}


SITE_MARK = ROOT / "assets/shared/brand/ruukkilabra-symboli.svg"
SITE_MARK_KR = ROOT / "assets/shared/brand/ruukkilabra-symboli-kiviruukki.svg"
SITE_MARK_KR_SRC = "brand/ruukkilabra-symboli-kiviruukki.svg"
KIVIRUUKKI_COLOURS = {"#1A4B2E": "#012169", "#D76A10": "#FCA5C7", "#FFC914": "#FDD0E1", "#B5D92D": "#9AA6CF",
                      "#44AF4D": "#4D63A8", "#B85F2A": "#FCA5C7"}   # Ruukkilabra's colours -> navy, pink and their tints


def site_mark_kiviruukki():
    """Ruukkilabra's symbol in Kiviruukin lukio's colours for the Ahjo pages' header (teacher 2026-11-08): the same shapes,
    only the fills changed (green -> navy, the spectrum -> pink and navy tints, the copper door -> pink)."""
    s = SITE_MARK.read_text()
    for a, b in KIVIRUUKKI_COLOURS.items():
        assert a in s, a
        s = s.replace(a, b)
    return s.replace("Ruukkilabra – ahjo ja valoprisma", "Ruukkilabra – ahjo ja valoprisma Kiviruukin lukion väreissä")


COURSE_ICON_TITLES = {"AHJO1": "3D-tulostin Ahjon alasimella", "AHJO2": "Idean hehkulamppu Ahjon alasimella"}


def course_icon_svg(code, tile=True):
    """Ahjo 1's and Ahjo 2's icons (teacher 2026-11-08 chose 1a and 2a): the logo's anvil and arch (its paths copied
    unchanged) on the module icons' tile, with a 3D printer (Ahjo 1) or an idea's light bulb (Ahjo 2) above it."""
    if code not in COURSE_ICON_TITLES:   # another course of Ahjo (Dronelabra): its own module icon, drawn on the same anvil
        svg = (ROOT / "assets/shared/module-icons" / f"{code.lower()}.svg").read_text()
        return svg if tile else re.sub(r'<rect x="0\.5" y="0\.5" width="47" height="47" rx="12"[^>]*/>', "", svg, count=1)
    paths = re.findall(r"<path\b.*?/>", LOGO.read_text(), re.S)
    N, P, PL = "#012169", "#FCA5C7", "#FDD0E1"
    s = f'stroke="{N}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    if code == "AHJO1":
        top = (f'<path d="M230 410V60H712V410" {s}/><path d="M230 120H712" {s}/>'
               f'<rect x="400" y="90" width="142" height="110" rx="18" fill="{N}"/><path d="M445 200h52l-26 50z" fill="{N}"/>'
               + "".join(f'<rect x="380" y="{412 - (i + 1) * 34}" width="182" height="26" rx="8" fill="{P if i % 2 == 0 else PL}"/>' for i in range(4)))
    else:
        top = (f'<path d="M471 70a120 120 0 0 1 70 218v52H401v-52A120 120 0 0 1 471 70z" fill="{P}" stroke="{N}" stroke-width="30" stroke-linejoin="round"/>'
               f'<path d="M411 380h120" {s}/><path d="M440 236l31 34 31-34" stroke="{N}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               + "".join(f'<path d="M{a}" stroke="{P}" stroke-width="26" stroke-linecap="round"/>' for a in ("300 120 340 150", "642 120 602 150", "260 230 310 230", "682 230 632 230")))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48"><title>{COURSE_ICON_TITLES[code]}</title>'
            + ('<rect x="0.5" y="0.5" width="47" height="47" rx="12" fill="#fffdf8" stroke="#e3dccb"/>' if tile else "")
            + '<svg x="5" y="5" width="38" height="38" viewBox="121 -50 700 700">' + top + paths[1] + paths[2] + '</svg></svg>\n')


def kiviruukki_mark(html):
    """The header's Ruukkilabra symbol in Kiviruukin lukio's colours: the Ahjo pages and a local course with the school's
    theme (Kilparobotiikka, teacher 2026-11-08 "ruukkilab logo näillä väreillä vasemmassa yläkulmassa")."""
    return re.sub(r'(<img class="brand-mark" src="(?:\.\./)*)brand/ruukkilabra-symboli\.svg"', rf'\g<1>{SITE_MARK_KR_SRC}"', html, count=1)


def tab_icons(html):
    """An Ahjo page's browser tab and home screen icon is Ahjo's mark, not Ruukkilabra's, and the header shows Ruukkilabra's
    symbol in Kiviruukin lukio's colours (teacher 2026-11-08). The PNGs
    (32 px, and 180 px filling its square) are the mark rendered by scripts/ahjo_tab_icons.js and committed beside it."""
    html = kiviruukki_mark(html)
    for a, b in TAB_ICONS.items():
        assert f'href="{a}"' in html or f'/{a}"' in html, a
        html = re.sub(rf'(<link rel="(?:icon|apple-touch-icon)" href="(?:\.\./)*){re.escape(a)}"', rf'\g<1>{b}"', html)
    return html


def mark_svg():
    """The logo's mark (its first three paths: the rays, the anvil and its arch, byte for byte) on the module icons'
    48 px white rounded square; the paths "Ahjo" and "Kiviruukin Makerspace" (the last two) are left out."""
    paths = re.findall(r"<path\b.*?/>", LOGO.read_text(), re.S)
    assert len(paths) == 5, "the Ahjo logo changed: check which paths are the mark"
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48"><title>Ahjo Makerspace</title>'
            '<rect x="0.5" y="0.5" width="47" height="47" rx="12" fill="#fffdf8" stroke="#e3dccb"/>'
            '<svg x="5" y="5" width="38" height="38" viewBox="153 9 636 636">' + "".join(paths[:3]) + '</svg></svg>\n')
PAGE, BANK, SAFETY, PROJECTS = "ahjo.html", "ahjo-materiaalit.html", "ahjo-turvallisuus.html", "ahjo-projektit.html"
PROJECT_STATUSES = ("ehdotus", "hyvaksytty")
# the sites a project card may name as its inspiration (each link checked by hand when the card was written)
SOURCE_HOSTS = ("projecthub.arduino.cc", "microbit.org", "www.jpl.nasa.gov", "www.teachengineering.org", "www.instructables.com",
                "projects.raspberrypi.org", "fabacademy.org", "www.prusa3d.com", "dschool.stanford.edu", "learn.sparkfun.com")
# Where a guide may send its reader outside Ruukkilabra (Dronelabra, teacher 2026-11-12): the authority's rules and the maker's documents
OFFICIAL_HOSTS = ("traficom.fi", "www.traficom.fi", "www.easa.europa.eu", "www.makekit.no")
EQUIPMENT_STATUSES = ("tuleva", "kaytossa")
RES_STATUSES = ("planned", "draft", "ready")
PAGED = ("draft", "ready")        # a guide with its own page
SAFETY_STATUSES = ("valmisteilla", "hyvaksytty")
# Not part of Ahjo (teacher 2026-11-08): never in its equipment, guides, tasks or texts
FORBIDDEN = re.compile(r"laser|cnc|jyrsin|mill(ing)? machine", re.I)
esc = lambda s: _h.escape(str(s), quote=True)

# 24 x 24 line icons, drawn in the text colour; decorative only (the title beside them carries the meaning)
ICONS = {
    "cube": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "chip": "M7 7h10v10H7zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4",
    "robot": "M6 8h12a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1zM12 4v4M9.5 12.5h.01M14.5 12.5h.01M9.5 15.5h5M2.5 12v3M21.5 12v3",
    "vr": "M3.5 8h17a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-5l-2-2.5h-3L8.5 16h-5a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z",
    "scissors": "M6 8.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM6 20.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM8 7.5L20 18M8 16.5L20 6",
    "tools": "M14.5 5.5a4 4 0 0 0 4.9 4.9L21 12l-2 2-1.6-1.6L8 21.8a2 2 0 0 1-2.8-2.8l9.4-9.4L13 8l2-2zM3.5 3.5l4 4M6 3l-3 3",
    "shield": "M12 3l7 3v5c0 4.5-3 8.4-7 10-4-1.6-7-5.5-7-10V6zM9 12l2 2 4-4",
    "notebook": "M6 3h11a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6zM9 3v18M12 8h3.5M12 12h3.5",
    "box": "M3 8l9-4 9 4v10l-9 4-9-4zM3 8l9 4 9-4M12 12v10",
    "people": "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20v-1a6 6 0 0 1 12 0v1M16 11a2.5 2.5 0 1 0 0-5M17.5 14a4.5 4.5 0 0 1 3.5 4.4V20",
    "download": "M12 4v11M7 10l5 5 5-5M5 20h14",
    "clock": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2",
}
STARTERS = ROOT / "assets/shared/ahjo/aloitus"    # small starter files a lesson links (teacher 2026-11-09), published as ahjo-aloitus/
STARTERS_PUB = "ahjo-aloitus"


ART = ROOT / "assets/shared/ahjo"   # the section's illustrations (scripts/ahjo_art.py), inlined


def art(name):
    f = ART / f"{name}.svg"
    return f.read_text().strip() if f.is_file() else ""


def icon(name, cls="ahjo-icon"):
    return jaksot.icon_svg(ICONS, name, cls)


def data_file(lang=i18n.SOURCE): return jaksot.data_file(JAKSO, lang)
def load(lang=i18n.SOURCE): return jaksot.load(JAKSO, lang)
def guide_file(gid, lang): return jaksot.item_file(JAKSO, f"{gid}.md", lang)                      # jaksot/ahjo/[<lang>/]kohteet/<id>.md, the Finnish as fallback
def safety_file(sid, lang): return jaksot.item_file(JAKSO, f"turvallisuus/{sid}.md", lang)


def item_name(it): return it if isinstance(it, str) else it["name"]


def texts_of(x):
    """Every string in a piece of the data, for the forbidden-equipment check."""
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if not k.startswith("_"): yield from texts_of(v)
    elif isinstance(x, list):
        for v in x: yield from texts_of(v)


def _table_shape(c):
    t = c.get("assessment", {}).get("criteria")
    return (len(t.get("head", [])), len(t.get("rows", []))) if t else None


def check_extras(name, d):
    """Error lines for the optional parts of a plan (teacher approved the Ahjo plans, B 611): a lesson's "predict" and
    "decide" lines, shown in the first level, and the assessment's "criteria" table. A course without them is as before."""
    errs = []; u = d.get("ui", {})
    for c in d.get("courses", []):
        for i, l in enumerate(c.get("lessons", []), 1):
            for key in ("predict", "decide"):
                if key not in l: continue
                if not (isinstance(l[key], str) and l[key].strip()): errs.append(f"{name}: {c['code']} lesson {i}: {key} is one line of text")
                if not l.get("levels"): errs.append(f"{name}: {c['code']} lesson {i}: {key} belongs to a lesson with levels")
                if not u.get(f"lesson_{key}"): errs.append(f"{name}: {c['code']} lesson {i}: {key} needs the ui label lesson_{key}")
        a = c.get("assessment", {})
        if "criteria" not in a: continue
        t = a["criteria"]; head = t.get("head", []) if isinstance(t, dict) else []
        if not (isinstance(t, dict) and t.get("caption") and len(head) >= 2 and all(head) and t.get("rows")
                and all(isinstance(r, list) and len(r) == len(head) and all(r) for r in t["rows"])):
            errs.append(f"{name}: {c['code']}: the criteria table has a caption, a head and rows as long as the head")
    return errs


def validate(lessons, investigations, guides, planned_codes, local_codes, modules):
    """Error lines for ahjo.json and its translations: known categories, icons and statuses, refs that exist, course
    codes that exist (a module, a local course or a planned one: no new courses here), unique ids, no equipment the
    school will not have, the logo unchanged, and every translation with the source's ids."""
    if not SOURCE.is_file(): return []
    errs = []
    if not LOGO.is_file() or hashlib.sha256(LOGO.read_bytes()).hexdigest() != LOGO_SHA256:
        errs.append(f"{LOGO.relative_to(ROOT)}: missing or not the teacher's original Ahjo Makerspace logo")
    known_codes = set(planned_codes) | set(local_codes) | set(modules)
    src = load()
    shape = lambda d: ([c["code"] for c in d["courses"]], [c["id"] for c in d["categories"]],
                       [r.get("ref") or r.get("id") or "safety" for r in d["resources"]], [g["id"] for g in d["equipment"]],
                       [len(g["items"]) for g in d["equipment"]], [(len(c.get("goals", [])), len(c.get("lessons", [])), [(l.get("guides", []), bool(l.get("milestone")), bool(l.get("start")), sorted(l.get("levels", {})), bool(l.get("output_plus")), bool(l.get("final"))) for l in c.get("lessons", [])], len(c.get("deepening", [])), (c["start"]["minutes"], len(c["start"]["materials"]), len(c["start"]["steps"])) if c.get("start") else None, len(c["final"]["options"]) if c.get("final") else None, [x["minutes"] for x in c["snacks"]["items"]] if c.get("snacks") else None, bool(c.get("flex")), [len(x["lessons"]) for x in c.get("units", [])], [(len(l.get("needs", [])), l.get("safety"), bool(l.get("safety_note")), bool(l.get("peer")), l.get("starters", []), bool(l.get("goal")), bool(l.get("wait")), l.get("status"), len(l.get("diary", [])), bool(l.get("teacher")), bool(l.get("predict")), bool(l.get("decide"))) for l in c.get("lessons", [])], bool(c.get("pitch")), len(c.get("assessment", {}).get("items", [])), _table_shape(c), len(d["ui"].get("license_check", []))) for c in d["courses"]], [s["id"] for s in d["safety"]], [(f["id"], f["file"]) for f in d.get("starters", [])], [l["course"] for l in d["links"]], sorted(d["ui"]),
                       [(p["id"], p.get("art"), p["status"], p["level"], p["lessons"], p["courses"], [i["url"] for i in p.get("inspiration", [])], len(p.get("steps", [])), p.get("need"), len(p["skills"]), len(p["materials"]), len(p["subjects"])) for p in d.get("projects", [])],
                       [(x["id"], x["minutes"], x["lesson"], bool(x.get("induction")), len(x["subjects"]), len(x["materials"]), sorted(x["levels"]), x.get("guide")) for x in d.get("challenges", [])])
    files = [SOURCE] + jaksot.translations(JAKSO)
    for f in files:
        name = f.relative_to(ROOT)
        try: d = json.loads(f.read_text())
        except Exception as e: errs.append(f"{name}: {e}"); continue
        for k in ("title", "eyebrow", "lead", "opening", "description", "ui", "courses", "categories", "resources", "equipment_status", "equipment", "safety", "links"):
            if k not in d: errs.append(f"{name}: no {k}")
        if any(k not in d for k in ("courses", "categories", "resources", "equipment", "safety", "links", "ui")): continue
        if f != SOURCE:
            try:
                if shape(d) != shape(src): errs.append(f"{name}: its ids, items or ui keys differ from ahjo.json")
            except (KeyError, TypeError) as e: errs.append(f"{name}: {e}")
        errs += check_extras(name, d)
        bad = sorted({m.group(0) for t in texts_of(d) for m in [FORBIDDEN.search(t)] if m})
        if bad: errs.append(f"{name}: names equipment that is not coming to Ahjo ({', '.join(bad)})")
        cats = [c["id"] for c in d["categories"]]
        if len(set(cats)) != len(cats): errs.append(f"{name}: repeated category ids")
        for c in d["categories"] + d["equipment"]:
            if c.get("icon") not in ICONS: errs.append(f"{name}: {c.get('id')}: unknown icon {c.get('icon')!r}")
        for c in d["courses"]:
            if c["code"] not in set(planned_codes) | set(local_codes): errs.append(f"{name}: course {c['code']} is neither a local nor a planned course")
            if not c.get("topics"): errs.append(f"{name}: {c['code']} has no topics")
            if c.get("lessons") and (len(c["lessons"]) != 16 or not all(l.get("title") and l.get("text") for l in c["lessons"])):
                errs.append(f"{name}: {c['code']}: 16 lessons, each with a title and a text (teacher 2026-11-08)")
            if c.get("plan_status", "draft") not in ("draft", "approved"): errs.append(f"{name}: {c['code']}: plan_status draft or approved")
            ahjo_ids = {r["id"] for r in d["resources"] if "id" in r}
            for i, l in enumerate(c.get("lessons", []), 1):
                if not l.get("output"): errs.append(f"{name}: {c['code']} lesson {i}: no output (what the lesson produces)")
                if c.get("lessons") and not l.get("goal"): errs.append(f"{name}: {c['code']} lesson {i}: no goal (what you learn, one short line; teacher 2026-11-09)")
                for gid in l.get("guides", []):
                    if gid not in ahjo_ids | lessons | investigations | guides: errs.append(f"{name}: {c['code']} lesson {i}: no such guide or chapter {gid!r}")
            if sum(1 for l in c.get("lessons", []) if l.get("milestone")) not in (0, 5) and c["code"] == "AHJO2":
                errs.append(f"{name}: AHJO2: the five hand-ins are marked on five lessons")
            if any(not x.get("title") or not x.get("text") for x in c.get("deepening", [])): errs.append(f"{name}: {c['code']}: a deepening item without a title or text")
            hands_on = [l for l in c.get("lessons", []) if l.get("levels") or l.get("start")]
            if hands_on and (len(hands_on) != len(c["lessons"]) or not all(l.get("make") and l.get("start") and sorted(l.get("levels", {})) == ["challenge", "modify", "try"] and all(l["levels"].values()) for l in hands_on)):
                errs.append(f"{name}: {c['code']}: every lesson has what is made, the first 10 minutes and the three levels try, modify, challenge (teacher 2026-11-08)")
            if hands_on and not all(l.get("output") and l.get("output_plus") for l in hands_on):
                errs.append(f"{name}: {c['code']}: every lesson with levels has a basic-level output and a separate challenge output (teacher 2026-11-08)")
            if c.get("lessons"):   # the student's view (teacher 2026-11-09): a pitch, the lessons in groups in order, what each needs and its safety topics
                if not c.get("pitch"): errs.append(f"{name}: {c['code']}: a one-sentence pitch for the student")
                if [i for x in c.get("units", []) for i in x.get("lessons", [])] != list(range(1, len(c["lessons"]) + 1)) or not all(x.get("title") for x in c.get("units", [])):
                    errs.append(f"{name}: {c['code']}: units (groups or project stages) with titles cover lessons 1–16 in order, each once")
                sids = {s["id"] for s in d["safety"]}
                for i, l in enumerate(c["lessons"], 1):
                    if not l.get("needs"): errs.append(f"{name}: {c['code']} lesson {i}: what the student needs (needs)")
                    if any(x not in sids for x in l.get("safety", [])): errs.append(f"{name}: {c['code']} lesson {i}: unknown safety topic in {l.get('safety')}")
                    if any(x not in {f["id"] for f in d.get("starters", [])} for x in l.get("starters", [])): errs.append(f"{name}: {c['code']} lesson {i}: unknown starter file in {l.get('starters')}")
                    if "peer" in l and not l["peer"]: errs.append(f"{name}: {c['code']} lesson {i}: an empty peer activity")
                    if "status" in l and l["status"] not in d["ui"].get("lesson_status", {}): errs.append(f"{name}: {c['code']} lesson {i}: status is one of {sorted(d['ui'].get('lesson_status', {}))}")
                    if "diary" in l and not (isinstance(l["diary"], list) and l["diary"] and all(l["diary"])): errs.append(f"{name}: {c['code']} lesson {i}: diary is a list of what to write down")
                    if "teacher" in l and not (isinstance(l["teacher"], dict) and l["teacher"].get("time") and l["teacher"].get("prep")): errs.append(f"{name}: {c['code']} lesson {i}: teacher has time and prep")
            fin = c.get("final")
            if fin and not (fin.get("title") and fin.get("text") and fin.get("own") and 3 <= len(fin.get("options", [])) <= 5 and all(len(o) == 2 and all(o) for o in fin["options"])):
                errs.append(f"{name}: {c['code']}: the mini project has a title, a text, 3–5 options (title, text) and the own-idea note (teacher 2026-11-08)")
            if fin and sum(1 for l in c["lessons"] if l.get("final")) != 1: errs.append(f"{name}: {c['code']}: one lesson links the mini project options")
            sn = c.get("snacks")
            if sn and not (sn.get("title") and sn.get("text") and 3 <= len(sn.get("items", [])) <= 4 and all(x.get("title") and x.get("text") and 10 <= x.get("minutes", 0) <= 15 for x in sn["items"])):
                errs.append(f"{name}: {c['code']}: the maker snacks have a title, a text and 3–4 items of 10–15 minutes (teacher 2026-11-08)")
            st = c.get("start")
            if st and not (st.get("title") and st.get("text") and st.get("after") and st.get("materials") and 3 <= len(st.get("steps", [])) <= 6 and 15 <= st.get("minutes", 0) <= 45):
                errs.append(f"{name}: {c['code']}: the opening challenge needs a title, a text, 15–45 minutes, materials, 3–6 steps and what you take from it (teacher 2026-11-08)")
        seen = set()
        for r in d["resources"]:
            rid = r.get("ref") or r.get("id") or ("safety" if r.get("safety") else None)
            if not rid: errs.append(f"{name}: a resource without ref, id or safety"); continue
            if rid in seen: errs.append(f"{name}: {rid} is listed twice (a resource has one home)")
            seen.add(rid)
            if r.get("category") not in cats: errs.append(f"{name}: {rid}: unknown category {r.get('category')!r}")
            for code in r.get("courses", []):
                if code not in known_codes: errs.append(f"{name}: {rid}: unknown course {code}")
            if "ref" in r:
                if rid not in lessons | investigations | guides: errs.append(f"{name}: {rid}: no such chapter, investigation or TVT-ohje")
                if not r.get("why"): errs.append(f"{name}: {rid}: no why")
            elif "id" in r:
                if not rid.startswith("ahjo-") or not re.fullmatch(r"[a-z0-9-]+", rid): errs.append(f"{name}: {rid}: an Ahjo guide's id is ahjo-<lowercase-name>")
                if r.get("status") not in RES_STATUSES: errs.append(f"{name}: {rid}: status must be one of {RES_STATUSES}")
                if not r.get("title") or not r.get("text"): errs.append(f"{name}: {rid}: no title or text")
                if r.get("status") in PAGED:
                    lang = "fi" if f == SOURCE else f.parent.name
                    g = guide_file(rid, lang)
                    if not g: errs.append(f"{name}: {rid}: {r['status']} but jaksot/ahjo/kohteet/{rid}.md is missing"); continue
                    if g.parent.parent.name != lang: continue     # falls back to the Finnish text
                    heads = re.findall(r"^## (.+?)\s*$", g.read_text(), re.M)
                    if heads != [d["ui"]["guide_quick"]] + d["ui"]["guide_sections"]:
                        errs.append(f"{g.relative_to(ROOT)}: its ## headings must be the quick start and the twelve guide sections in order: {[d['ui']['guide_quick']] + d['ui']['guide_sections']}, not {heads}")
                    quick = g.read_text().split("\n## ", 2)[0] if g.read_text().startswith("## ") else ""
                    if re.findall(r"^### (.+?)\s*$", quick, re.M) != d["ui"]["lesson_levels"]:
                        errs.append(f"{g.relative_to(ROOT)}: the quick start ends with the three levels {d['ui']['lesson_levels']} as ### headings (teacher 2026-11-08)")
                    if FORBIDDEN.search(g.read_text()): errs.append(f"{g.relative_to(ROOT)}: names equipment Ahjo will not have ({FORBIDDEN.search(g.read_text()).group(0)})")
                    names = FIG_REF.findall(g.read_text()); mod = figure_module(rid) if names else None
                    for fig in names:
                        if not mod or fig not in mod.FIGURES: errs.append(f"{g.relative_to(ROOT)}: no figure {fig!r} in lessons/ahjo/{rid}/figures.py"); continue
                        if lang != i18n.SOURCE:
                            miss = draw(rid, fig, lang, mod)[1]
                            if miss: errs.append(f"{g.relative_to(ROOT)}: figure {fig}: no translation in {rid}.figures.json for {miss}")
        if d["equipment_status"] not in EQUIPMENT_STATUSES: errs.append(f"{name}: equipment_status must be one of {EQUIPMENT_STATUSES}")
        for g in d["equipment"]:
            for it in g["items"]:
                if not isinstance(it, str) and it.get("status") not in EQUIPMENT_STATUSES: errs.append(f"{name}: {g['id']}: {it}: unknown status")
        for s in d["safety"]:
            st = s.get("status", "valmisteilla")
            if st not in SAFETY_STATUSES: errs.append(f"{name}: safety {s['id']}: status must be one of {SAFETY_STATUSES}")
            if st == "hyvaksytty" and not (s.get("approved_by") and s.get("date") and safety_file(s["id"], i18n.SOURCE)):
                errs.append(f"{name}: safety {s['id']}: approved needs approved_by, date and jaksot/ahjo/kohteet/turvallisuus/{s['id']}.md")
        cids = [x.get("id") for x in d.get("challenges", [])]
        if len(set(cids)) != len(cids): errs.append(f"{name}: repeated challenge ids")
        for x in d.get("challenges", []):
            cid = x.get("id") or "?"
            if not (x.get("title") and x.get("make") and x.get("materials") and x.get("subjects")): errs.append(f"{name}: challenge {cid}: title, make, materials and subjects")
            if not (isinstance(x.get("minutes"), int) and 15 <= x["minutes"] <= 45): errs.append(f"{name}: challenge {cid}: 15–45 minutes (teacher 2026-11-08)")
            if not (isinstance(x.get("lesson"), int) and 1 <= x["lesson"] <= 16): errs.append(f"{name}: challenge {cid}: the Ahjo 1 lesson it goes with, 1–16")
            if sorted(x.get("levels", {})) != ["challenge", "modify", "try"] or not all(x["levels"].values()): errs.append(f"{name}: challenge {cid}: the three levels try, modify, challenge")
            if x.get("guide") and not any(r.get("id") == x["guide"] and r.get("status") in PAGED for r in d["resources"]): errs.append(f"{name}: challenge {cid}: its guide {x['guide']} is not a written guide in resources")
        for f in d.get("starters", []):   # starter files (teacher 2026-11-09): each says what is still unchecked
            if not (f.get("id") and f.get("title") and f.get("file") and f.get("note")): errs.append(f"{name}: starter {f.get('id')}: id, title, file and note (what is still unchecked)")
            elif not (STARTERS / f["file"]).is_file(): errs.append(f"{name}: starter {f['id']}: no file assets/shared/ahjo/aloitus/{f['file']}")
        pids = [p.get("id") for p in d.get("projects", [])]
        if len(set(pids)) != len(pids): errs.append(f"{name}: repeated project ids")
        for p in d.get("projects", []):
            pid = p.get("id") or "?"
            if not re.fullmatch(r"[a-z0-9-]+", pid): errs.append(f"{name}: project {pid}: id must be lowercase-with-hyphens")
            for k in ("title", "summary", "problem", "skills", "materials", "success", "next", "courses"):   # inspiration is optional since 2026-11-12: a project of our own has no page behind it
                if not p.get(k): errs.append(f"{name}: project {pid}: no {k}")
            if p.get("status") not in PROJECT_STATUSES: errs.append(f"{name}: project {pid}: status must be one of {PROJECT_STATUSES}")
            if p.get("status") == "hyvaksytty" and not (p.get("approved_by") and p.get("date")):
                errs.append(f"{name}: project {pid}: only the teacher approves a card: approved_by and date")
            if p.get("level") not in (1, 2, 3): errs.append(f"{name}: project {pid}: level 1, 2 or 3")
            if "need" in p and p["need"] not in d["ui"].get("lesson_status", {}): errs.append(f"{name}: project {pid}: need is one of {sorted(d['ui'].get('lesson_status', {}))}")
            if "steps" in p and not (isinstance(p["steps"], list) and all(p["steps"])): errs.append(f"{name}: project {pid}: steps is a list")
            if not (ART / f'{p.get("art", "")}.svg').is_file(): errs.append(f"{name}: project {pid}: art must name a picture in assets/shared/ahjo/")
            if not isinstance(p.get("lessons"), int) or not 1 <= p["lessons"] <= 16: errs.append(f"{name}: project {pid}: lessons 1–16")
            for code in p.get("courses", []):
                if code not in known_codes: errs.append(f"{name}: project {pid}: unknown course {code}")
            for i in p.get("inspiration", []):
                host = re.match(r"https://([^/]+)/", i.get("url", ""))
                if not host or host.group(1) not in SOURCE_HOSTS: errs.append(f"{name}: project {pid}: inspiration {i.get('url')!r} is not https on a known source site")
                if not i.get("title") or not i.get("source"): errs.append(f"{name}: project {pid}: inspiration needs title and source")
        for l in d["links"]:
            if l["course"] not in known_codes: errs.append(f"{name}: link to unknown course {l['course']}")
            for c in l.get("categories", []):
                if c not in cats: errs.append(f"{name}: link {l['course']}: unknown category {c}")
    return errs


# --- the pages: each a list of blocks (scripts/lohkot_ahjo.py), drawn by scripts/jaksot.py --------------------------------
SCRIPT = {"type": "skripti", "src": "ahjo.js"}


def compose(*blocks):
    import lohkot_ahjo   # noqa: F401 — registers Ahjo's block types; imported here because it imports this module
    return jaksot.draw(blocks)


# --- what the blocks read ----------------------------------------------------------------------------------------

def count(ui, key, n): return ui[key]["one" if n == 1 else "other"].replace("{n}", str(n))


def course_info(code, planned, local):
    """(title, text, href or None) of an Ahjo course: a real local course links its page; a planned one is text."""
    if code in local: return local[code]["title"], local[code]["description"], f"{code}.html"
    p = next((p for p in planned if p.get("icon") == code), None)
    return (p["title"], p["text"], None) if p else (code, "", None)


def course_name(code, planned, local, modules):
    """(label, href or None, planned?) of any course code for the chips and the links section."""
    if code in modules: return f"{code} {modules[code]}", f"{code}.html", False
    if code in local: return f"{code} {local[code]['title']}" if code.startswith("FY") else local[code]["title"], f"{code}.html", False
    p = next((p for p in planned if p.get("icon") == code), None)
    if p and (code.startswith("AHJO") or code in {c["code"] for c in (load() or {}).get("courses", [])}): return p["title"], course_page(code), True   # Ahjo's courses have their own pages here
    return (p["title"] if p else code), None, True


def resolve(d, ref):
    """The bank's entries in display form: [(category, entry)] where entry = dict(kind, title, href, text, ready, fi_only,
    courses, subjects). ref(id) -> (title, kind, fi_only) for a published page, None otherwise."""
    u = d["ui"]; out = []
    for r in d["resources"]:
        e = {"courses": r.get("courses", []), "subjects": r.get("subjects", []), "fi_only": False}
        if "ref" in r:
            got = ref(r["ref"])
            if got: e.update(title=got[0], kind=u["kind_" + got[1]], href=f'{r["ref"]}.html', text=r["why"], ready=True, fi_only=got[2])
            else: continue                         # not published in any language yet: not listed (never a dead link)
        elif r.get("safety"):
            done = any(s.get("status") == "hyvaksytty" for s in d["safety"])
            e.update(title=u["safety_page_title"], kind=u["kind_safety"], href=SAFETY, text=u["safety_page_lead"], ready=done,
                     badge=None if done else u["safety_status_valmisteilla"])
        else:
            ready, draft = r["status"] == "ready", r["status"] == "draft"
            e.update(title=r["title"], kind=u["kind_ahjo"], href=f'{r["id"]}.html' if ready or draft else None, text=r["text"], ready=ready,
                     draft=draft, badge=u["res_draft"] if draft else None)
        out.append((r["category"], e))
    return out


def start_body(d, planned, local, modules, ref):
    names = lambda c: course_name(c, planned, local, modules)
    return compose(
        {"type": "ahjo-banneri", "d": d, "title": d["title"], "lead": d["lead"], "current": PAGE, "big": True, "opening": d["opening"]},
        {"type": "ahjo-opintojaksot", "d": d, "planned": planned, "local": local},
        {"type": "ahjo-pankin-aiheet", "d": d, "ref": ref},
        {"type": "ahjo-projektinosto", "d": d},
        {"type": "ahjo-laitteisto", "d": d},
        {"type": "ahjo-turvanosto", "d": d},
        {"type": "ahjo-yhteydet", "d": d, "names": names})


def course_slug(code): return f"ahjo-{code[4:].lower()}" if code.startswith("AHJO") else code.lower()   # AHJO1 -> ahjo-1, DRONELABRA -> dronelabra
def course_page(code): return f"{course_slug(code)}.html"


def lesson_page(code, i): return f"{course_slug(code)}-tunti-{i}.html"   # AHJO1, 3 -> ahjo-1-tunti-3.html


def unit_of(c, i):
    """(number, unit) of the group or project stage lesson i belongs to."""
    return next((n, x) for n, x in enumerate(c["units"], 1) if i in x["lessons"])


def course_body(d, c, planned, local, modules, ref):
    """Ahjo 1 or Ahjo 2 as the student's starting point (teacher 2026-11-09): what you get to do, where to start, and
    the 16 lessons, each opening its own page. Ahjo 1 shows its lessons as cards in five parts; Ahjo 2 shows the project
    path. The goals, the licence and the topics are folded at the end; Ahjo's other pages stay in its navigation."""
    u = d["ui"]; title, _, _ = course_info(c["code"], planned, local)
    head = {"type": "ahjo-kurssibanneri", "d": d, "c": c, "title": title}
    if c.get("start"):
        blocks = [{**head, "href": "#aloitushaaste", "label": u["course_begin2"].replace("{t}", c["start"]["title"])},
                  {"type": "ahjo-projektipolku", "d": d, "c": c}, {"type": "ahjo-aloitushaaste", "d": d, "c": c}, {"type": "ahjo-valipalat", "d": d, "c": c}]
    else:
        blocks = [{**head, "href": lesson_page(c["code"], 1), "label": u["course_begin"]}, {"type": "ahjo-kokonaisuudet", "d": d, "c": c}]
    return compose(*blocks, {"type": "ahjo-opintojaksosta", "d": d, "c": c}, SCRIPT)


def lesson_body(d, c, i, planned, local, ref):
    """One lesson as the student's working view (teacher 2026-11-09), generated from ahjo.json like every Ahjo page.
    Ahjo 1: start now (the most visible part), the three levels, what you got done, what you need, the guide and the
    lesson's safety topics. Ahjo 2: what the project does now, the next concrete task, what to save in the project diary
    (and the hand-in), what you need and the guides. Both: back to the course, the previous and the next lesson."""
    u = d["ui"]; l = c["lessons"][i - 1]
    title, _, _ = course_info(c["code"], planned, local)
    hands = bool(l.get("levels")); part = {"u": u, "l": l}; page = {"d": d, "c": c, "i": i, "title": title}
    main = [{"type": "ahjo-ennuste", **part} if l.get("predict") else None,
            {"type": "ahjo-nyt", "title": u["lesson_start"] if hands else u["lesson_task"], "text": l["start"] if hands else l["example"], "d": d, "c": c, "i": i, "ref": ref},
            {"type": "ahjo-tasot", **part} if hands else None,
            {"type": "ahjo-odottaessa", **part} if l.get("wait") else None,
            {"type": "ahjo-valmista", **part},
            {"type": "ahjo-paivakirjaan", **part} if l.get("diary") else None,
            {"type": "ahjo-yhdessa", **part} if l.get("peer") else None,
            {"type": "ahjo-valipalavihje", "c": c} if c.get("snacks") and 8 <= i <= 12 else None]
    # the long parts (Ahjo 2's opening challenge on lesson 1, the mini project options on lesson 14) run the page's full
    # width, before or after the two columns, so the side column never stands beside a long empty gap
    return compose(
        {"type": "ahjo-tunti-ylapalkki", **page},
        {"type": "ahjo-tunti-otsake", **page},
        {"type": "ahjo-aloitushaaste", "d": d, "c": c, "lesson": True} if i == 1 and not hands else None,
        {"type": "ahjo-kaksi-palstaa", "main": main, "side": [{"type": "ahjo-sivupalsta", "d": d, "c": c, "i": i, "ref": ref}]},
        {"type": "ahjo-opettajalle", **part} if l.get("teacher") else None,
        {"type": "ahjo-miniprojekti", "c": c} if l.get("final") and c.get("final") else None,
        {"type": "ahjo-tuntiselaus", **page})


def bank_body(d, planned, local, modules, ref):
    u = d["ui"]; names = lambda c: course_name(c, planned, local, modules)
    return compose(
        {"type": "ahjo-banneri", "d": d, "title": u["bank_h"], "lead": u["bank_page_lead"], "current": BANK},
        {"type": "ahjo-hyppyrivi", "d": d},
        {"type": "ahjo-haasteet", "d": d},
        {"type": "ahjo-aineistoluokat", "d": d, "ref": ref, "names": names},
        SCRIPT)


def projects_body(d, planned, local, modules):
    """The project bank (ahjo-projektit.html): the approved topics first, then the proposals; every card a proposal
    ("ehdotus") until the teacher marks it approved ("hyvaksytty", with approved_by and date)."""
    u = d["ui"]; names = lambda c: course_name(c, planned, local, modules)
    ps = d.get("projects", [])
    ok = [p for p in ps if p["status"] == "hyvaksytty"]; prop = [p for p in ps if p["status"] != "hyvaksytty"]
    sec = {"type": "ahjo-projektit", "d": d, "names": names}
    return compose(
        {"type": "ahjo-banneri", "d": d, "title": u["projects_h"], "lead": u["projects_page_lead"], "current": PROJECTS},
        {"type": "ahjo-huomio", "icon": "notebook", "text": u["projects_note"]},
        {"type": "ahjo-suodatin", "u": u, "label": u["filter_level"], "key": "level", "values": tuple((str(n), t) for n, t in enumerate(u["proj_levels"], 1))},
        {**sec, "id": "hyvaksytyt", "title": u["projects_approved_h"], "items": ok, "empty": u["projects_none_approved"]},
        {**sec, "id": "ehdotukset", "title": u["projects_proposed_h"], "items": prop, "empty": ""} if prop else None,
        SCRIPT)


def safety_body(d, lang, render_md):
    u = d["ui"]
    draft = all(s.get("status", "valmisteilla") != "hyvaksytty" for s in d["safety"])
    return compose(
        {"type": "ahjo-banneri", "d": d, "title": u["safety_page_title"], "lead": u["safety_page_lead"], "current": SAFETY},
        {"type": "ahjo-huomio", "icon": "shield", "text": u["safety_draft_note"]} if draft else None,
        {"type": "ahjo-turvaaiheet", "d": d, "lang": lang, "render_md": render_md})


# --- a guide's figures: lessons/ahjo/<id>/figures.py (scripts/figlib.py), drawn when the page is built -----------------
FIG_REF = re.compile(r'<svg data-fig="([A-Za-z0-9_-]+)"></svg>')   # an empty placeholder in a guide's markdown


def figure_module(gid):
    import importlib.util
    f = ROOT / "lessons" / "ahjo" / gid / "figures.py"
    if not f.is_file(): return None
    spec = importlib.util.spec_from_file_location(f"ahjo_figures_{gid.replace('-', '_')}", f)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


def figure_texts(gid, lang):
    """{Finnish text: translation} of a guide's figures in `lang` (jaksot/ahjo/<lang>/kohteet/<id>.figures.json), or None."""
    f = jaksot.item_file(JAKSO, f"{gid}.figures.json", lang, fallback=False) if lang != i18n.SOURCE else None
    return json.loads(f.read_text()) if f else None


def draw(gid, name, lang, mod=None):
    """(svg, Finnish texts drawn without a translation) of one figure of a guide, in `lang`."""
    import figlib
    mod = mod or figure_module(gid); texts = figure_texts(gid, lang)
    if texts is not None: figlib.set_language(texts, i18n.T(lang)("format.decimal"))
    try: return mod.FIGURES[name](), list(figlib.MISSING)
    finally:
        if texts is not None: figlib.set_language({}, ",")


def guide_md(gid, lang):
    """A guide's markdown with each `<svg data-fig="name"></svg>` as a token paragraph; (text, {token: name})."""
    figs = {}
    def sub(m):
        tok = f"AHJOFIGTOKEN{len(figs)}X"; figs[tok] = m.group(1); return f"\n\n{tok}\n\n"
    return FIG_REF.sub(sub, guide_file(gid, lang).read_text()), figs


def guide_body(d, gid, lang, render_md):
    """An Ahjo guide's page: a draft says so first, in a note nobody can miss; then the quick start (a first success in
    about ten minutes, then try, modify, challenge yourself) and Learn more, the twelve sections, with the figures drawn
    in the page's language (teacher 2026-11-08)."""
    r = next(r for r in d["resources"] if r.get("id") == gid)
    return compose(
        {"type": "ahjo-banneri", "d": d, "title": r["title"], "lead": r["text"], "current": BANK},
        {"type": "ahjo-ohje", "d": d, "r": r, "id": gid, "lang": lang, "render_md": render_md},
        SCRIPT)


def front_page_planned(planned, d):
    """The front page's planned courses without Ahjo's own (teacher 2026-11-08: Ahjo 1 and Ahjo 2 only on the Ahjo page)."""
    codes = {c["code"] for c in d["courses"]} if d else set()
    return [p for p in planned if p.get("icon") not in codes]


def ready_guides(d): return [r["id"] for r in d["resources"] if r.get("id") and r.get("status") in PAGED]   # every guide with a page, drafts too


if __name__ == "__main__":
    import courses as _c, investigations, guides, local_courses
    cur = json.loads((ROOT / "curriculum.json").read_text())
    lessons = {l["id"] for k, m in cur.items() if not k.startswith("_") for l in m.get("lessons", [])}
    errs = validate(lessons, set(investigations.ids()), set(guides.ids()), [p["icon"] for p in local_courses.planned()],
                    list(local_courses.load()), {k: m["title"] for k, m in cur.items() if not k.startswith("_")})
    print("\n".join(errs) or "ahjo.json OK")
    sys.exit(1 if errs else 0)
