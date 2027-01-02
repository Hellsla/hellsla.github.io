"""Kemia: the chemistry front page and module pages at site/ke/ (ruukkilab.fi/ke; teacher 2026-12-28).

  python scripts/kemia.py check     validate kemia/curriculum.json (CI; build.py runs the same check)

Step 1 of the chemistry section (plan `docs/KEMIA_PLAN.md`): the pages look and work like the physics front page and
module pages (the same `templates/page.html`, tiles, chapter cards and style), and every chapter is still "tulossa".
A chapter page is written by write_lesson() (build.py renders it like a physics one). Once a chemistry module has concept
cards (kortit/<module>.json), its module page has the review deck and ke/kasitteet.html is the chemistry card page.

`kemia/curriculum.json` is the one source, in the shape of `curriculum.json`:

  "_source"   where the module data comes from
  "_site"     the chemistry section's own page texts: label (the crumb "Kemia"), subtitle (the header's "Lukion
              kemia"), home_title, home_sub, home_description, course_description ({{code}}, {{title}}, {{n}}),
              contents (the heading of a module's core contents)
  "KE1" …     title, op, type ("pakollinen" | "valinnainen" | "paikallinen": KE7 is the school's own review course,
              never a national module), question (the tile's and the page's lead), tavoitteet, keskeiset_sisallot,
              themes [{title, first}] and lessons [{id, title}] as in curriculum.json

kemia/curriculum.json is Finnish. A translation is in content/<lang>/courses.json, beside the physics modules':
"_chemistry" holds the SITE_TEXTS, and "KE1" … hold title, question, tavoitteet, keskeiset_sisallot, themes and lessons
(TRANSLATED; scripts/check_i18n.py). A language without "_chemistry" has no chemistry pages and no language link to one.

The pages live in site/ke/ (site/<lang>/ke/) and share the assets of site/ the way a language folder does
(build.rebase with UP = "../", "../../"); a link to a page that only the physics site has (Näin opiskelet,
Tietosuoja, …) points one folder up, to the same language's page. The folder is not a language of the site
(scripts/deploy_site.py check_worker)."""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import module_icons, haku, inquiry, concept_cards

FILE = ROOT / "kemia/curriculum.json"
FOLDER = "ke"                       # site/ke/, site/<lang>/ke/
CODE = re.compile(r"^KE[1-9]\d?$")
TYPES = ("pakollinen", "valinnainen", "paikallinen")
SITE_TEXTS = ("label", "subtitle", "home_title", "home_sub", "home_description", "course_description", "contents")
TRANSLATED = ("title", "question", "tavoitteet", "keskeiset_sisallot", "themes", "lessons")   # of a module
TR_SITE = "_chemistry"              # the key of content/<lang>/courses.json that holds the SITE_TEXTS


def load():
    return json.loads(FILE.read_text(encoding="utf-8"))


def modules(d):
    return [(k, v) for k, v in d.items() if not k.startswith("_")]


def translated(tr, lang):
    """Has the language the chemistry pages? `tr` is its content/<lang>/courses.json ({} for Finnish)."""
    return lang == "fi" or TR_SITE in tr


def validate(d):
    """Errors of kemia/curriculum.json: codes, required texts, lesson ids, themes and icons."""
    errs = [f"_site.{k} is missing" for k in SITE_TEXTS if not str(d.get("_site", {}).get(k, "")).strip()]
    if not d.get("_source"): errs.append("_source is missing")
    seen = set()
    for code, m in modules(d):
        if not CODE.match(code): errs.append(f"{code}: a chemistry module code is KE<n>"); continue
        for k in ("title", "question"):
            if not str(m.get(k, "")).strip(): errs.append(f"{code}: {k} is missing")
        if m.get("type") not in TYPES: errs.append(f"{code}: type must be one of {', '.join(TYPES)}")
        if m.get("type") != "paikallinen" and not isinstance(m.get("op"), int): errs.append(f"{code}: op (credits) is missing")
        if m.get("type") != "paikallinen":
            errs += [f"{code}: {k} is empty" for k in ("tavoitteet", "keskeiset_sisallot") if not m.get(k)]
        slots = m.get("lessons", [])
        if not slots: errs.append(f"{code}: no lessons")
        for i, l in enumerate(slots, 1):
            if l.get("id") != f"{code.lower()}-{i}": errs.append(f"{code}: lesson {i} must have the id {code.lower()}-{i}, not {l.get('id')!r}")
            if not str(l.get("title", "")).strip(): errs.append(f"{code}: lesson {l.get('id')} has no title")
            if l.get("id") in seen: errs.append(f"{code}: lesson id {l['id']} twice")
            seen.add(l.get("id"))
        firsts = [t.get("first") for t in m.get("themes", [])]
        if firsts and slots and firsts[0] != slots[0]["id"]: errs.append(f"{code}: the first theme must start at {slots[0]['id']}")
        errs += [f"{code}: theme starts at unknown chapter {f}" for f in firsts if f not in {l.get("id") for l in slots}]
        if not module_icons.src(code): errs.append(f"{code}: no icon (assets/shared/module-icons/{code.lower()}.svg and scripts/module_icons.py ICONS)")
    if not modules(d): errs.append("no modules")
    return errs


def _local(html, own, subtitle_from, subtitle_to):
    """A page rendered for site/ke/ (site/<lang>/ke/): the header says the subject, and every relative link to a page
    the folder does not have (the physics site's shared pages, the manifest) points one folder up. The language menu's
    marker stays for build.link_languages."""
    html = html.replace(f"<small>{subtitle_from}</small>", f"<small>{subtitle_to}</small>", 1)
    html = re.sub(r'(class="brand" href="index\.html" aria-label="[^"]*?)' + re.escape(subtitle_from), lambda m: m.group(1) + subtitle_to, html, count=1)   # the spoken name says what is seen
    def fix(m):
        v = m.group(2)
        if re.match(r"[a-z]+:|#|/|\.\./", v): return m.group(0)
        page = re.match(r"([\w.-]+\.html)([#?].*)?$", v)
        if page and page.group(1) in own: return m.group(0)
        return f'{m.group(1)}="../{v}"' if page or v == "manifest.webmanifest" else m.group(0)
    return re.sub(r'\b(href)="([^"]*)"', fix, html)


MHCHEM = "vendor/katex/contrib/mhchem.min.js"   # \ce{…} and \pu{…}: chemistry pages only; the same KaTeX version as katex.min.js


def _with_mhchem(html, count=1):
    """mhchem right after KaTeX on a page that loads it, before auto-render typesets the page (count 0: after every load of KaTeX, for a
    page that loads it twice, as the routine page does: the second load would otherwise drop \\ce)."""
    return re.sub(r'<script src="((?:\.\./)*)vendor/katex/katex\.min\.js"></script>',
                  lambda m: f'{m.group(0)}<script src="{m.group(1)}{MHCHEM}"></script>', html, count=count)


def _cards(lang):
    """The chemistry modules with concept cards in this language (scripts/concept_cards.py)."""
    dl = concept_cards.data_lang(lang)
    return [c for c in concept_cards.modules(dl, chem=True) if concept_cards.cards_of(c, lang)]


def _own(d, lang):
    """The pages of site/ke/: the front page, the module pages and every planned chapter's page name (a link to a chapter is
    made only when its page is built), and the concept card page once a chemistry module has cards (without one the menu
    keeps leading to the physics page)."""
    mods = modules(d)
    return ({concept_cards.APP} if _cards(lang) else set()) | {"index.html", "haku.html"} | {f"{code}-{kind}.html" for code, _ in mods for kind in ("sovella", "koe", "rutiinit")} | {f"{code}.html" for code, _ in mods} | {f'{l["id"]}.html' for _, m in mods for l in m.get("lessons", [])}


def write_lesson(b, site, name, html):
    """A chemistry chapter page, rendered by build.py like a physics one, into the language's ke/ (`html` before rebase())."""
    d = load(); s = d["_site"] if b.T.lang == "fi" else b.COURSES[TR_SITE]
    up, url = b.UP, b.URL
    out = b.OUTS[b.T.lang] / FOLDER; out.mkdir(exist_ok=True)
    b.UP, b.URL = up + "../", url + FOLDER + "/"
    try: html = b.rebase(html.replace(f'"{url}{name}"', f'"{b.URL}{name}"'))   # canonical and og:url
    finally: b.UP, b.URL = up, url
    (out / name).write_text(_with_mhchem(_local(html, _own(d, b.T.lang), b.esc(b.T("site.subtitle")), b.esc(s["subtitle"]))), encoding="utf-8")


def write_rutiini(b, name, render):
    """A KE module's routine page into the language's ke/: `render(up)` makes the finished page with the links of that folder."""
    d = load(); s = d["_site"] if b.T.lang == "fi" else b.COURSES[TR_SITE]
    up, url = b.UP, b.URL
    out = b.OUTS[b.T.lang] / FOLDER; out.mkdir(exist_ok=True)
    b.UP, b.URL = up + "../", url + FOLDER + "/"
    try: html = render(b.UP)
    finally: b.UP, b.URL = up, url
    (out / name).write_text(_with_mhchem(_local(html, _own(d, b.T.lang), b.esc(b.T("site.subtitle")), b.esc(s["subtitle"])), 0), encoding="utf-8")


def build(b, site, lang="fi", built=None, cards=None, exams=None, practices=None, rutiinit=(), rutiini_links=None):
    """Write the chemistry front and module pages of `lang` with the build module `b`, set to that language (its page(),
    home_tile(), chapter_cards(), course_text() and chapter_nav()); `built` = {KE module: [meta]} of the chapter pages
    already written there, `cards` their module-page cards; `exams`, `practices` = {KE module: count line} and `rutiinit` = the
    modules whose example exam, module-end tasks and routine page are already written there. Returns the files written, relative to `site`."""
    if not FILE.is_file():   # a test's small copy of the project; scripts/test_kemia.py requires the pages in the real one
        print(f"WARNING no chemistry pages: {FILE} is missing", file=sys.stderr); return []
    d = load()
    errs = validate(d)
    if errs: sys.exit("ERROR: kemia/curriculum.json (scripts/kemia.py):\n" + "\n".join(errs))
    if not translated(b.COURSES, lang): return []
    T, esc, s = b.T, b.esc, d["_site"]
    out = b.OUTS[lang] / FOLDER; out.mkdir(exist_ok=True)
    mods = modules(d)
    if lang != "fi":
        s = b.COURSES[TR_SITE]
        mods = [(code, dict(b.course_text(code, m), **{k: b.COURSES.get(code, {}).get(k, m.get(k)) for k in ("question", "keskeiset_sisallot") if k in m}))
                for code, m in mods]
    several = any(TR_SITE in json.loads(f.read_text(encoding="utf-8")) for f in (ROOT / "content").glob("*/courses.json"))
    own = _own(d, lang); exams = exams or {}; practices = practices or {}
    # the module pages a language lacks but Finnish has: a language link from the Finnish page lands on the note for it
    written = {(c, kind) for c, _ in mods for kind, rel in (("sovella", f"{c}/sovella/tasks.json"), ("koe", f"{c}/koe/tasks.json"), ("rutiinit", f"{c}/rutiinit")) if (ROOT / "content/fi" / rel).exists()}
    built_ids = {m["id"] for ms in (built or {}).values() for m in ms}
    legacy_ids = {m["id"] for ms in (built or {}).values() for m in ms if m["state"] == "legacy"}
    up, url = b.UP, b.URL
    b.UP, b.URL = up + "../", url + FOLDER + "/"
    try:
        home_crumb = f'<a href="../index.html">{T("site.name")}</a> › '
        def write(name, html):
            (out / name).write_text(_with_mhchem(_local(html, own, esc(T("site.subtitle")), esc(s["subtitle"]))), encoding="utf-8")
        tiles = ""; big_tile = ""
        for code, m in mods:
            slots = m["lessons"]
            chapters = [(f'{l["id"]}.html', i, l["title"]) for i, l in enumerate(slots, 1) if l["id"] in built_ids]
            tiles += b.home_tile(f"{code}.html", code, code, m["title"], m["question"], chapters)
            if chapters and not big_tile:     # the large tile as on the physics front page: the first published chapter
                big_tile = b.start_tile(chapters[0][0], f'{code} · {T("site.chapter_n", n=chapters[0][1])}', chapters[0][2], chem=True)
            progress = b.progress_section(code, lang, m, only_ids={l["id"] for l in slots if l["id"] in built_ids})
            local = m["type"] == "paikallinen"
            kind = "" if local else (T("site.course_type_required") if m["type"] == "pakollinen" else T("site.course_type_optional"))
            eyebrow = code if local else f'{code} · {T("site.credits", n=m["op"])} · {kind}'
            goals = "".join(f"<li>{esc(g)}</li>" for g in m.get("tavoitteet", []))
            contents = "".join(f"<li>{esc(g)}</li>" for g in m.get("keskeiset_sisallot", []))
            # a language link from a chapter page this language lacks lands here (build.link_languages)
            notes = "".join(f'<p class="unavailable" id="unavailable-{l["id"]}" role="note" tabindex="-1">{T("site.unavailable_note", title=esc(l["title"]))}</p>'
                            for l in slots if l["id"] not in built_ids) if several else ""
            if several: notes += "".join(f'<p class="unavailable" id="unavailable-{code}-{kind}" role="note" tabindex="-1">{T("site.unavailable_note", title=esc(title))}</p>'
                                         for kind, have, title in (("sovella", practices, T("practice.title")), ("koe", exams, T("exam.title")), ("rutiinit", rutiinit, T("rutiini.title"))) if code not in have and (code, kind) in written)
            body = (notes + f'<div class="mod-head">{module_icons.img(code, 56, "mod-head-icon")}<div><span class="eyebrow">{eyebrow}</span><h1>{esc(m["title"])}</h1></div></div>'
                    f'<p class="lead">{esc(m["question"])}</p>'
                    f'<p class="mod-status">{" · ".join(x for x in b.availability(sum(l["id"] in built_ids for l in slots), len(slots)) if x)}</p>'
                    + progress + (b.resume_box(chem=True) if chapters else "")
                    + f'<h2>{T("site.course_lessons")}</h2>{b.chapter_cards(code, m, slots, built_ids, legacy_ids, cards or {})}'
                    # the module-end tiles, as on a physics module page: "Kertauspakkasi", the example exam, Sovella and routine pages
                    + b.end_tiles(code, dict(m, tavoitteet=[]), T, lang, built_ids, exams, practices, rutiinit)
                    + (f'<h2 id="tavoitteet">{T("site.course_goals")}</h2><p>{esc(s["goals_lead"]) if "goals_lead" in s else T("site.course_goals_lead")}</p><ul>{goals}</ul>' if goals else "")
                    + (f'<h2 id="sisallot">{esc(s["contents"])}</h2><ul>{contents}</ul>' if contents else "")
                    + ('<script src="jatka.js"></script>' if chapters else ""))
            desc = s["course_description"].replace("{{code}}", code).replace("{{title}}", m["title"]).replace("{{n}}", str(len(slots)))
            write(f"{code}.html", b.page(T("site.course_title", code=code, title=m["title"]), body,
                                         f'{home_crumb}<a href="index.html">{esc(s["label"])}</a> › {code}', f"{code}.html", desc, main_class="reading module-page"))
        home = (f'<section class="home-intro" aria-labelledby="h-intro"><h1 id="h-intro">{T("site.home_h1")}</h1>'
                f'<p class="lead">{esc(s["home_sub"])}</p>'
                f'<div class="home-search">{b.search_box(lang)}</div></section>{big_tile}'
                f'<section class="catalogue" id="moduulit" aria-labelledby="h-modules"><h2 id="h-modules" class="visually-hidden">{T("site.modules")}</h2>'
                f'<ul class="tiles">{tiles}</ul></section>' + ('<script src="jatka.js"></script>' if big_tile else ""))
        write("index.html", b.front_chrome(b.page(s["home_title"], home, home_crumb + esc(s["label"]), "index.html", s["home_description"], main_class="home",
                                                  full_title=f'{T("site.name")} — {s["subtitle"]}')))
        write("haku.html", b.page(T("haku.title"), f'<h1>{esc(T("haku.title"))}</h1>{b.search_box(lang, autofocus=True)}',
                                  home_crumb + f'<a href="index.html">{esc(s["label"])}</a> › {esc(T("haku.title"))}', "haku.html", T("haku.placeholder"), main_class="reading haku-page"))
        app = []
        if _cards(lang):   # the chemistry concept card page (work queue 125.2), the physics page's parts
            names = {c: dict(mods)[c]["title"] for c in _cards(lang)}
            body = concept_cards.app_page_body(T, lang, names, {k: v for c in names for k, v in b.chapter_titles(c).items()}, chem=True)
            write(concept_cards.APP, b.page(T("cards.app_title"), body, f'{home_crumb}<a href="index.html">{esc(s["label"])}</a> › {T("cards.app_title")}',
                                            concept_cards.APP, T("cards.app_description_ke"), main_class="reading kc-app-page"))
            app = [concept_cards.APP]
        # the chemistry section's own index (scripts/haku.py): chapters and modules only, so the physics search stays as it is (B 1153)
        search = haku.write(lang, out, modules=mods, built=built_ids, kaava_mods=[], sim_mods=[], local={}, units=[], pages=[(T("cards.app_title"), f) for f in app],
                            labels={**dict(inquiry.stages()), "exercises": inquiry.exercises_title()}, type_words={"s": "", "f": "", "k": T("cards.app_title") if app else ""})
        b.chapter_nav(out, mods, built_ids, practices, exams, rutiini_links)
    finally:
        b.UP, b.URL = up, url
    return sorted((out / n).relative_to(site).as_posix() for n in ["index.html", "haku.html", search] + app + [f"{code}.html" for code, _ in mods] + [f"{i}.html" for i in built_ids]
                  + [f"{c}-sovella.html" for c in practices] + [f"{c}-koe.html" for c in exams] + [f"{c}-rutiinit.html" for c in rutiinit])


if __name__ == "__main__":
    if sys.argv[1:] != ["check"]: sys.exit(__doc__)
    errs = validate(load())
    print("\n".join(errs) or f"ok: {len(modules(load()))} chemistry modules")
    sys.exit(1 if errs else 0)
