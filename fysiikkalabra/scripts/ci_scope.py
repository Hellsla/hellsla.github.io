"""Which pages a pull request's browser checks must test (teacher 2026-11-01: "testaa vain muuttuneet sivut").

  python scripts/ci_scope.py <base-ref> --built <base site dir> <head site dir>
                                               prints "full", or the page ids to test (space separated; empty: none)
  python scripts/ci_scope.py --changed <base site dir> <head site dir>
                                               the pages two renders differ in: added, removed and changed (a PR's step summary)
  python scripts/ci_scope.py <base-ref> --main --built <base site dir> <head site dir>
                                               as the first, for a push to main: a shared change is "full" there (work queue 83.3)
  python scripts/ci_scope.py --pick-base <head>   reads commit ids (newest first) from stdin, prints the first that is a proper ancestor of <head>
                                               (the last commit of main whose run passed: work queue 83.3); prints nothing when none is

Since work queue 0g PR 2 (2026-11-22) the site/ rows come from two renders of the site (the base commit's and this one's,
built in CI's plan job), never from a committed site/ diff: a `site/` path in the git diff is ignored.

The three slow CI steps (test_sims.py, the per-lesson inquiry tests and check_layout.py at eight widths; together
about 1 h 30 min of a full run) open pages in a browser. On a pull request, and since work queue 83.3 (teacher 2026-12-13, B 415) on a push
to main, they test only the pages the change can alter; every other check, the nightly run and a manual run stay full. The site that is built,
uploaded and published is always the whole site: only the browser steps are scoped (a scoped run publishes the full `site` artifact of its commit).
A page id is a page's file name without .html (fy4-3, fy10-heiluri, tvt-kuvaaja, FY2-sovella) and covers that page in
every language (site/<id>.html, site/en/<id>.html, site/fi-easy/<id>.html).

A changed file maps to pages, or to nothing, or is shared. Since 2026-11-11 (teacher: one axis name must not start 33
jobs over the whole site) a shared change (a script, a template, the style sheet, shared site files, configuration,
other interface texts, the workflow) tested SMOKE, a fixed sample of pages, on a pull request. Work queue 83.8a (teacher 2026-12-14, B 431/B 432): a
shared change is "full" on a pull request too: the pull request tests the whole site before it merges, and the push of the very same tree to main
is then not tested again (scripts/ci_reuse.py: mode `reuse`); the sample SMOKE is kept for the tests that name it. Nothing shared reaches main
with a sample only (since 83.3). The whole site is tested by the nightly run and by a manual run (Actions -> fysiikkalabra-ci -> Run workflow),
and by a push to main whose comparison commit is not known. A push to main is scoped like a pull request, against the LAST COMMIT OF MAIN
WHOSE RUN PASSED (pick_base; every commit since it counts, also the ones whose run was replaced by a newer waiting run or failed), never
against github.event.before: that is the previous push, and a push whose run was cancelled or failed was never tested.
The review system's own files (scripts/reviews.py, review_packet.py, their tests, docs/presentation-only.tsv,
docs/teacher-figures.tsv, docs/teacher-text.tsv) change no page: their unit tests and `reviews.py verify` run in every run.
"full" remains for: a file that decides what publishes (docs/visual-baseline.tsv), and an asset no lesson uses.
  content/<lang>/<COURSE>/<id>/**, lessons/<COURSE>/<id>/**   that page (sovella -> <COURSE>-sovella), any language
  lessons/<COURSE>/ASETTELU.tsv                                the pages of the figures it lists and the pages that show one
                                                               (the picture layout, scripts/figimage.py; work queue 24)
  tests/sims/<id>.json                                         that page
  assets/sims/..., assets/pics/..., assets/shared/{sims,pics}/  the lessons that use it (courses.deps());
                                                               used by none, or by an investigation or guide -> full
  assets/sims/<unit id>/<name>/**                              the pages of the units of jaksot/ whose simulaatio block names it
                                                               (jaksot.sim_uses(), 71.1 PR 2.5s); its lang "sims.<name>" block likewise
  lang/<lang>.json                                             only its "sims" block changed: the lessons of those
                                                               sims; any other text -> full
  site/<id>.html, site/<lang>/<id>.html, site/<id>-sim.js      (rows of the two renders' difference) that page (a lesson that
                                                               publishes or unpublishes, a neighbour whose Edellinen / Seuraava
                                                               luku changed); a page whose only change is ?v= cache tokens: nothing
  site/sims/**, site/pics/**                                   nothing of its own (copies of assets/, mapped above)
  site/index.html, site/<COURSE>.html                          nothing (the course pages are not in the browser
                                                               steps; test_home.py checks them on every run)
  content/<lang>/lukuvinkit.json, site/<lang>/lukuvinkit.html  nothing (the reading list; test_home.py checks it)
  assets/shared/sim-esikatselu/** (the simulations' preview pictures, work queue 86.6; sim_esikatselu.py check), assets/shared/vihkokuvitus/** (the booklet cover pictures, work queue 65), booklets/**, site/vihkot/**, site/<lang>/vihkot.html          nothing (Vihkot, the printable books; test_home.py checks it)
  site/<lang>/korjaukset.html                                  nothing (the booklets' correction list, scripts/korjaukset.py, 45a; test_home.py checks it)
  content/<lang>/tietoa.md, site/<lang>/tietoa.html          nothing (Sivustosta, the about page; test_home.py checks it)
  content/<lang>/tietosuoja.md, site/<lang>/tietosuoja.html  nothing (Tietosuoja, the privacy page; test_home.py checks it)
  site/<lang>/luvut.html                                       nothing (Luvut, the counts of the site, scripts/luvut.py, 73.1: it changes with every content change and is no
                                                               lesson page; test_luvut.py runs in every run and the layout step checks it)
  site/<lang>/nain-opiskelet.html                              nothing (the study guide; test_home.py checks it)
  site/<lang>/kaavat.html                                      nothing (the formula index, scripts/kaavahakemisto.py, 17f PR 1; test_home.py and test_kaavat.py check it)
  site/<lang>/simulaatiot.html                                  nothing (the simulation gallery, scripts/simulaatiogalleria.py, 17f PR 2; test_home.py and test_kaavat.py check it)
  site/<lang>/yo-sekoitin.html                                 nothing (the task mixer and library, scripts/mixer.py; test_home.py and test_kirjasto.py check it)
  site/<lang>/FY*-rutiinit.html                               nothing (a course's routine exercise page, 46.2: test_rutiini_selain.py checks it in every run)
  site/(<lang>/)ke/KE*-rutiinit.html                           nothing (a KE module's routine page, 125.3: the same script and generator)
  site/<lang>/FY9-valmentaja.html                              nothing (the FY9 coach page, 11b PR 4; test_valmentaja_coach.py checks it in every run)
  site/<lang>/fy9-minikoe-*.html                               nothing of its own (the FY9 minikoe pages, 11b PR 6: cut out of the unit pages, which are in the plan; test_koetila.py and a layout step check them in every run)
  tyokalut/luokkanaytto.html, scripts/test_onnenpyora.py       nothing (the classroom screen and its lucky wheel, work queue 76.1-76.2: a single-file tool, no site page; test_onnenpyora.py runs in every run and compares the root copy kiviruukki-classroom-screen.html)
  tyokalut/luokka/**, tyokalut/kehaajastin.html, kehaajastin.html, scripts/test_luokkatyokalut.py   nothing (Luokkahuonetyökalut, work queue 79: standalone static pages beside the site, no lesson page; test_luokkatyokalut.py runs in every run; the old tyokalut/ahjo/ folder was renamed, B 400)
  yo/**, scripts/yo_index.py, test_yo_index.py                 nothing of its own (the YO task index, work queue 47.1; since 47.4 a verified row shows at the end of its chapter, so a data change names its pages in the site/ diff; test_yo_index.py runs every run)
  content/<lang>/polut/**, lessons/polut/**, site/<lang>/fy9-polku-*.html   nothing of its own (the theme paths, scripts/polku.py, 88.6: their page is cut out of
                                                               chapter pages, which are in the plan; test_polku.py and the minikoe layout step check it in every run)
  scripts/csi.py, test_csi_ei_avainta.py                       nothing (the Kiviruukki CSI course base and its key guard, work queue 81.1 B0: checker and tests, no page; the nollakoe unit is checked by units.py check)
  assets/shared/oppituntikalvot/**, scripts/oppituntikalvot.py, kalvot_parit.py, kalvot_sanasto.py, test_oppituntikalvot.py   nothing (the teacher's lesson slides, work queue 87.20: no page links them; test_oppituntikalvot.py runs every full run)
  tyokalut/csi/**, scripts/test_csi_tutkintakansio.py          nothing (the CSI investigation folder, work queue 81.1 B3: a single-folder tool, no site page; test_csi_tutkintakansio.py runs every run)
  content/<lang>/FY9/pankki/**, scripts/pankki.py, test_pankki.py   nothing (the FY9 task bank, work queue 69.1: data, no page until 69.2-69.4; test_pankki.py runs every run)
  scripts/yksikot.py, test_vastaus_nykykaytos.py, vastaus_nykykaytos.tsv   nothing (88.1a: the unit report and the golden table of today's answer check, no page; the test runs every run)
  rutiinit/**, scripts/rutiini.py, test_rutiini.py             nothing (the routine exercise generator, work queue 46.1 PR 1: templates, unit table and checker; test_rutiini.py runs every run)
  kertaus/**, site/<lang>/valmentaja/*.json, scripts/valmentaja.py, test_valmentaja.py   nothing (the FY9 task index, 11b PR 2: data, no page; test_valmentaja.py runs every run)
  haku-synonyymit.tsv, scripts/haku_golden.json, scripts/haku.py, test_haku.py, test_haku_js.py, test_haku_ui.py, site/<lang>/haku/*.json   nothing (the search index, work queue 86.1: generated data and its checker, no page; test_haku.py runs every run)
  kortit/**, site/kortit/**, site/<lang>/kasitteet.html        nothing of its own: the concept cards (concept_cards.py) are
                                                               rendered into the chapters, module and Sovella pages, and
                                                               their site/ diff names them; test_home.py checks the cards
  content/<lang>/courses.json                                  nothing of its own: a module or lesson title is
                                                               rendered into the pages, and their site/ diff names them
  docs/*.md and docs/<dir>/**, *.md outside content/, tests/models/**, news/ newsletter/ tips/   nothing
  docs/visual-baseline.tsv                                     full (decides what publishes)
  templates/sw.js, templates/offline.js, site/sw.js, site/offline.js                shared (every page registers the worker): smoke; scripts/test_offline.py runs in every run
  scripts/, templates/, other site/ files (site.css, lesson.js, vendor/ ...), curriculum.json, competencies.json,
  glossary.json, local-courses.json, the workflow file                                             shared: full, on a pull request and on main (work queue 83.8a)
Light runs (work queue 83.1, teacher 2026-12-12 "Tee 1-4"; `python scripts/ci_scope.py --mode <base> [--draft true|false]` prints the run's mode):
  draft   the pull request is a draft: only the `mode` and `light` jobs run, and `qa` FAILS on purpose (GitHub counts a skipped or neutral
          required check as passed, so a failure is the only way a draft cannot merge); ready_for_review starts the full run
  docs    every changed file is `fysiikkalabra/docs/**` Markdown, an image or HTML (DOCS_ONLY; not docs/painos, lops2019, figures, clipped-formulas,
          assessment, coverage), none is a symlink or submodule and the diff is not empty (an empty diff proves nothing): `plan` and `light`
          run, the browser and the other checks do not, and `qa` passes when they did and the plan names no page (CLAUDE.md rule 4, B 330)
  full    everything else, and every push to main, schedule and manual run; any doubt (git fails, an odd mode) is full
Local shared changes (LOCAL below) are shared files that cannot alter another page: a scripts/test_*.py that neither the base nor the head version
ties to a browser (no "playwright") and no script imports; a NEW file under tyokalut/ (and its copy in site/tyokalut/); a lang/<lang>.json change that
only adds keys to a file the base had. They are not "shared": the pages the two renders differ in are tested, plus SMOKE_LIGHT (three pages),
so a change that did alter a page (a new key a template reads) still tests that page. Anything else in a file of that kind, a modified tyokalut/
file, a changed or removed key, a test that opens a browser: shared as before.
The site/ rows are sound because they come from rendering both commits: every page whose HTML a change alters differs
between the two renders (qa fails if two renders of one commit differ: build-site-b, work queue 83.4b).
"""
import json, re, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses
from courses import ROOT

LANG = r"[a-z]{2,3}(?:-[a-z]+)?"
REVIEW_SYSTEM = re.compile(r"scripts/(?:yksikot|test_vastaus_nykykaytos|reviews|review_packet|test_reviews|ci_scope|ci_parallel|test_ci_parallel|valmentaja|test_valmentaja|painos_vartija|test_painos_vartija|test_korjaukset|yo_index|test_yo_index|test_needs|rutiini|test_rutiini|test_rutiini_selain|test_onnenpyora|test_luokkatyokalut|pankki|test_pankki|csi|test_csi_ei_avainta|test_csi_tutkintakansio|test_esitykset|ci_reuse|test_ci_reuse|haku|test_haku|test_haku_js|test_haku_ui|oppituntikalvot|test_oppituntikalvot|kalvot_parit|kalvot_sanasto|tavoitteet|test_tavoitteet)\.py")   # tested by their own unit tests and reviews.py verify in every run; they render no page
SMOKE = ("fy1-1", "fy2-1", "fy3-5", "fy3-10", "fy4-14", "fy5-8", "fy5-14", "fy6-2", "fy7-3", "fy8-15", "FY3-sovella", "lumatutor-tyopaja-ilmastodata")   # one or two pages of every course and kind, the ones that have failed before first; at most 12, so one job per check
SMOKE_LIGHT = ("fy1-1", "fy3-5", "FY3-sovella")   # the sample of a local shared change (work queue 83.1): one page of each kind, never none
DOCS_ONLY = re.compile(r"fysiikkalabra/docs/(?!(?:painos|lops2019|figures|clipped-formulas|assessment|coverage)/)[^/\n]+(?:/[^/\n]+)*\.(?:md|png|jpe?g|gif|webp|svg|html)")   # no page is built from these (CLAUDE.md rule 4, B 330)
NOTHING = re.compile(rf"(?:docs/(?!visual-baseline\.tsv$).+|assets/shared/esitykset/.+|assets/shared/oppituntikalvot/.+|scripts/esitykset_tila/.+\.json|(?!content/)[^/]+\.md|(?!content/).+/README\.md|tests/models/.+|(?:news|newsletter|tips)/.+"
                     rf"|site/(?:sims|pics|kortit|vihkot)/.+|kortit/.+|kertaus/.+|yo/.+|rutiinit/.+|scripts/vastaus_nykykaytos\.tsv|tyokalut/luokkanaytto\.html|tyokalut/kehaajastin\.html|tyokalut/(?:luokka|ahjo)/.+|content/{LANG}/FY9/pankki/.+|content/{LANG}/polut/.+|lessons/polut/.+|site/(?:{LANG}/)?valmentaja/.+|booklets/.+|haku-synonyymit\.tsv|scripts/haku_golden\.json|site/(?:{LANG}/)?haku/.+|assets/shared/vihkokuvitus/.+|assets/shared/sim-esikatselu/.+|site/sim-esikatselu/.+|content/{LANG}/(?:courses|lukuvinkit)\.json|content/{LANG}/(?:tietoa|tietosuoja)\.md|site/(?:{LANG}/)?(?:index|luvut|KE\d+|FY\d+(?:-valmentaja|-rutiinit)?|lukuvinkit|vihkot|korjaukset|nain-opiskelet|tietoa|tietosuoja|kasitteet|kaavat|simulaatiot|yo-sekoitin)\.html|site/(?:{LANG}/)?fy9-(?:minikoe|polku)-[a-z0-9-]+\.html|site/(?:{LANG}/)?ke/KE\d+-rutiinit\.html)")


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def diff_entries(base, repo=None):
    """[(path, old mode, new mode, status)] of `git diff base...HEAD` in repo (default: this repository), paths from the repository's root,
    renames split into a deletion and an addition so both paths are seen. Raises when git fails."""
    out = subprocess.run(["git", "-C", str(repo or ROOT), "diff", "--raw", "-z", "--no-renames", "--no-abbrev", f"{base}...HEAD"],
                         capture_output=True, text=True, check=True).stdout.split("\0")
    rows, i = [], 0
    while i + 1 < len(out) and out[i].startswith(":"):
        meta = out[i][1:].split()
        rows.append((out[i + 1], meta[0], meta[1], meta[4])); i += 2
    return rows


def docs_only(entries):
    """(True, "") when every changed file is a documentation file no page is built from, else (False, why)."""
    if not entries: return False, "empty diff: nothing proves it is documentation"
    for path, old, new, _ in entries:
        if not DOCS_ONLY.fullmatch(path): return False, f"{path}: not a documentation file"
        if {old, new} & {"120000", "160000"}: return False, f"{path}: a symlink or submodule"
    return True, ""


def mode(base, draft=False, repo=None):
    """("draft" | "docs" | "full", why): how much of the CI a pull request runs (work queue 83.1). Doubt is full."""
    if draft: return "draft", "a draft pull request: the light run only, qa fails until it is ready for review"
    try: entries = diff_entries(base, repo)
    except (subprocess.CalledProcessError, OSError, IndexError) as e: return "full", f"git failed ({e.__class__.__name__}): full run"
    ok, why = docs_only(entries)
    return ("docs", f"only documentation under fysiikkalabra/docs/ ({len(entries)} files)") if ok else ("full", why)


def additions_only(old, new):
    """True when `new` keeps everything `old` has, unchanged, and only adds dictionary keys (lists and values are compared whole)."""
    if isinstance(old, dict) and isinstance(new, dict):
        return all(k in new and additions_only(v, new[k]) for k, v in old.items())
    return old == new


BROWSERISH = re.compile(r"playwright|chromium|browser|check_layout|test_sims|test_inquiry|test_sim_text|test_fig_row|ci_parallel|build\.py|site/", re.I)   # a test that opens a page or builds the site is not local


def local_test(name, head, base_text, importers):
    """True for scripts/test_*.py that cannot alter a page or what a browser job runs: nothing browser-like (BROWSERISH) in the base or the head text, and no
    other script imports it (importers: the texts of the other scripts)."""
    m = re.fullmatch(r"scripts/(test_[A-Za-z0-9_]+)\.py", name)
    if not m or BROWSERISH.search(head or "") or BROWSERISH.search(base_text or ""): return False
    used = re.compile(rf"\b(?:import|from)\s+{m.group(1)}\b|{m.group(1)}\.py")
    return not any(used.search(t) for t in importers)


def page_of(course, lid):
    return f"{course}-{lid}" if lid in ("sovella", "koe") else lid


def base_users(base_dir, rel):
    """Page ids of the base render (any language) whose HTML refers to the picture `rel` (pics/<course>/<file>): the pages a removed picture
    used to be on. Nothing at head names them, so courses.deps() cannot (2026-11-29, #904)."""
    return sorted({f.stem for f in pathlib.Path(base_dir).rglob("*.html") if f.stem != "index" and rel in f.read_text(errors="replace")})


def set_deps():
    """{picture: [page ids]} of the course Sovella and exam pages (FY4-sovella, FY4-koe): courses.deps() walks the lessons only, so a
    picture of a task set had no user and the change was a full run (work queue 24). The pictures are the same files in every
    language, so the Finnish texts decide."""
    out = {}
    for d in sorted((courses.ROOT / "content" / courses.SOURCE_LANG).glob("*/*")):
        if d.name not in ("sovella", "koe") or d.parent.name not in courses.all_codes(): continue
        texts = [(d / n).read_text() for n in ("tasks.json", "solutions.md") if (d / n).is_file()]
        for r in courses.pic_refs_in(texts): out.setdefault(r, []).append(page_of(d.parent.name, d.name))
    for d in sorted((courses.ROOT / "content").glob("*/units/*")) + sorted((courses.ROOT / "content").glob("*/tutkimukset/*")):   # a unit's or an investigation's figures drawn on pictures (scripts/figimage.py): the unit page
        for r in courses.pic_refs_in([f.read_text() for f in d.glob("*") if f.suffix in (".md", ".json")]):
            if d.name not in out.setdefault(r, []): out[r].append(d.name)
    return out


def prior_only_change(base):
    """The lesson ids whose `prior` or `prior_none` differ between the base commit's curriculum.json and this one's when that is the
    only difference (a module's `prior_ready` too), else None: any other change of curriculum.json is shared (work queue 48; the
    prerequisite map is drawn on its own chapter's page only)."""
    old = json.loads(subprocess.run(["git", "show", f"{base}:./curriculum.json"], cwd=ROOT, capture_output=True, text=True).stdout or "{}")
    new = json.loads((ROOT / "curriculum.json").read_text())
    MAP = ("prior", "prior_none")
    def strip(c):
        return {k: ({m: v for m, v in mod.items() if m not in MAP + ("prior_ready",) and m != "lessons"} | {"lessons": [{m: v for m, v in l.items() if m not in MAP} for l in mod.get("lessons", [])]}
                    if isinstance(mod, dict) else mod) for k, mod in c.items()}
    if strip(old) != strip(new): return None
    slots = lambda c: {l["id"]: [l.get(m) for m in MAP] for mod in c.values() if isinstance(mod, dict) for l in mod.get("lessons", [])}
    a, b = slots(old), slots(new)
    return sorted(i for i in b if a.get(i) != b[i])


def pick_base(candidates, head, is_ancestor=None):
    """The first of `candidates` (commit ids, newest run first) that is a proper ancestor of `head`, else None (then the run is full).
    The candidates are the heads of the successful runs of main: a run passes only when every job passed, and a scoped run's base was itself such a
    commit, so a passed run vouches for everything up to its commit (work queue 83.3). A commit equal to head is skipped (a re-run proves nothing
    about what it re-tests); one that is not an ancestor (a force-pushed history) is skipped; `is_ancestor(sha, head)` is git's by default."""
    if is_ancestor is None:
        head = git("rev-parse", head).strip()
        is_ancestor = lambda a, b: subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=ROOT, capture_output=True).returncode == 0
    for c in candidates:
        c = c.strip()
        if re.fullmatch(r"[0-9a-f]{40}", c) and c != head and is_ancestor(c, head): return c
    return None


def scope(base, built, main=False):
    """("full", reason) or ("pages", {page id: [why, ...]}).
    built = (base_site_dir, head_site_dir): the two renders give the site/ rows; a committed site/ diff is not read (work queue 0g).
    main: a push to main (work queue 83.3). Since work queue 83.8a a shared change is full on a pull request too (the SMOKE sample is no longer a scope; it is kept
    as the list of pages test_ci_parallel.py and the local runs name)."""
    names = [n for n in git("diff", "--name-only", "--relative", f"{base}...HEAD").split() if not n.startswith("site/")] + built_names(*built)
    # the workflow first: it lies outside fysiikkalabra/, so a pull request that changes nothing else has no name above,
    # and returning "no page" for it skipped every browser check of a change to how they are run (2026-11-11)
    wf = git("diff", "--name-only", f"{base}...HEAD", "--", f"{git('rev-parse', '--show-toplevel').strip()}/.github/").split()
    shared = [f"workflow changed: {wf[0]}"] if wf else []
    if not names and not shared: return "pages", {}
    deps, pages, rendered = courses.deps(), {}, {}
    for r, us in set_deps().items(): deps.setdefault(r, []).extend(us)   # the task-set pages use pictures too
    import jaksot
    for jid, sims in jaksot.sim_uses().items():                          # a unit's simulaatio block uses a simulation folder (71.1 PR 2.5s)
        for name, files in sims.items(): deps.setdefault(jaksot.sim_pub(jid, name), []).extend(files)
    add = lambda p, n: pages.setdefault(p, []).append(n)
    added = set(git("diff", "--name-only", "--diff-filter=A", "--relative", f"{base}...HEAD").split())   # new files: a new tyokalut/ file is local
    local = []                                                                                           # local shared changes (work queue 83.1)
    def base_text(n):
        return subprocess.run(["git", "show", f"{base}:./{n}"], cwd=ROOT, capture_output=True, text=True).stdout
    for n in names:
        if NOTHING.fullmatch(n) or REVIEW_SYSTEM.fullmatch(n): continue
        if n == "docs/visual-baseline.tsv": return "full", f"{n}: decides what publishes"
        m = re.fullmatch(rf"content/{LANG}/([^/]+)/([^/]+)/.+", n) or re.fullmatch(r"lessons/([^/]+)/([^/]+)/.+", n)
        if m: add(page_of(*m.groups()), n); continue
        m = re.fullmatch(r"lessons/([^/]+)/ASETTELU\.tsv", n)      # the picture layout of a module (scripts/figimage.py): the pages of the figures it lists, and every page that shows one
        if m:
            import figimage
            for fid in figimage.layout(m.group(1)):
                add(re.sub(r"^([a-z]+\d+)-(koe|sovella)$", lambda m: page_of(m.group(1).upper(), m.group(2)), fid.split("/")[0]), n)   # fy4-koe/x is the page FY4-koe
                for u in deps.get(figimage.pic(fid), []): add(u, n)
            continue
        m = re.fullmatch(r"tests/sims/([^/]+)\.json", n)
        if m: add(m.group(1), n); continue
        m = re.fullmatch(rf"site/(?:{LANG}/)?(?:ke/)?([^/]+)\.html", n) or re.fullmatch(r"site/([^/]+)-sim\.js", n)
        if m: rendered.setdefault(m.group(1), []).append(n); continue   # counted below, unless a shared change re-rendered every page
        m = re.fullmatch(r"assets/((?:sims/[^/]+|shared/sims)/[^/]+)/.+", n) or re.fullmatch(r"assets/((?:pics/[^/]+|shared/pics)/[^/]+)", n)
        if m:
            users = deps.get(m.group(1), [])
            if not users and n.startswith("assets/pics/") and not (ROOT / n).exists():
                users = base_users(built[0], n[len("assets/"):])   # a removed picture: the pages that showed it in the base render, like a changed ASETTELU row
            if not users: return "full", f"{n}: no lesson uses it (an investigation, a guide or a new asset)"
            for u in users: add(u, n)
            continue
        if n == "curriculum.json" and (pr := prior_only_change(base)) is not None:   # only the prerequisite map (work queue 48): the pages of the chapters whose `prior` changed
            for lid in pr: add(page_of(courses.course_of(lid), lid), n)
            continue
        m = re.fullmatch(r"(?:site/)?(tyokalut/.+)", n)       # a NEW file of tyokalut/ (and its copy in site/tyokalut/): nothing existing refers to it
        if m and m.group(1) in added and not (ROOT / m.group(1)).is_symlink(): local.append(n); continue
        if re.fullmatch(r"scripts/test_[A-Za-z0-9_]+\.py", n):
            others = [f.read_text(errors="replace") for d in ("scripts", "templates") for f in (ROOT / d).glob("*") if f.is_file() and f.suffix in (".py", ".js", ".sh") and f.name != pathlib.Path(n).name]
            if (ROOT / n).is_file() and not (ROOT / n).is_symlink() and local_test(n, (ROOT / n).read_text(errors="replace"), base_text(n), others): local.append(n); continue
        if re.fullmatch(rf"lang/{LANG}\.json", n):
            old = json.loads(base_text(n) or "{}")
            new = json.loads((ROOT / n).read_text()) if (ROOT / n).exists() else {}
            rest = lambda d: {k: v for k, v in d.items() if k != "sims"}
            if old and additions_only(rest(old), rest(new)):
                if rest(old) != rest(new): local.append(f"{n}: keys added")   # a key nothing used before cannot alter a page; one a template reads now shows in the two renders' difference
            elif rest(old) != rest(new):
                shared.append(f"{n}: interface texts changed")
            o, w = old.get("sims", {}), new.get("sims", {})
            for key in sorted(k for k in set(o) | set(w) if o.get(k) != w.get(k)):
                users = [key] if any(f.name == key for f in courses.lessons()) else deps.get(next((d for d in deps if d.endswith(f"/{key}")), ""), [])
                if not users: return "full", f"{n} sims.{key}: no lesson uses it"
                for u in users: add(u, f"{n} sims.{key}")
            continue
        shared.append(f"{n}: shared by every page (scripts, templates, site files, configuration)")
    if shared: return "full", f"shared change{' on main' if main else ''}: {shared[0]}"   # work queue 83.8a (B 431): a shared pull request tests the whole site itself, so a push of its identical tree to main is not tested again (scripts/ci_reuse.py)
    else:
        for q, why in rendered.items(): pages.setdefault(q, []).extend(why)
        if local:                                       # a local shared change tests the pages the renders differ in and a small sample, never nothing
            for q in SMOKE_LIGHT: add(q, f"local shared change ({local[0]})")
    return "pages", pages


VER = re.compile(r"\?v=[0-9a-f]*")


def changed_pages(base_dir, head_dir):
    """(added, removed, changed) HTML pages (paths under site/) between two renders; ?v= tokens alone are no change."""
    names = built_names(base_dir, head_dir)
    base_dir, head_dir = pathlib.Path(base_dir), pathlib.Path(head_dir)
    add, gone, ch = [], [], []
    for n in names:
        if not n.endswith(".html"): continue
        rel = n[len("site/"):]
        (ch if (base_dir / rel).is_file() and (head_dir / rel).is_file() else add if (head_dir / rel).is_file() else gone).append(rel)
    return add, gone, ch


def built_names(base_dir, head_dir):
    """The site/ paths (as `site/<path>`) that differ between two renders of the site, as the committed site/ diff names
    them (work queue 0g): added, removed or changed files; a page that differs only in its ?v= cache tokens is equal."""
    base_dir, head_dir = pathlib.Path(base_dir), pathlib.Path(head_dir)
    files = lambda d: {p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file()}
    a, b, out = files(base_dir), files(head_dir), []
    for rel in sorted(a | b):
        if rel in a and rel in b:
            x, y = (base_dir / rel).read_bytes(), (head_dir / rel).read_bytes()
            if x == y: continue
            if rel.endswith(".html") and VER.sub("", x.decode("utf-8", "replace")) == VER.sub("", y.decode("utf-8", "replace")): continue
        out.append(f"site/{rel}")
    return out


if __name__ == "__main__":
    argv = sys.argv[1:]
    if argv[:1] == ["--changed"]:                      # --changed <base site dir> <head site dir>: the pages the two renders differ in
        add, gone, changed = changed_pages(argv[1], argv[2])
        print(f"added {len(add)}, removed {len(gone)}, changed {len(changed)} pages")
        for label, ps in (("added", add), ("removed", gone), ("changed", changed)):
            for p in ps: print(f"  {label}: {p}")
        sys.exit(0)
    if argv[:1] == ["--mode"]:                         # --mode <base> [--draft true|false]: draft, docs or full (work queue 83.1)
        m, why = mode(argv[1], "--draft" in argv and argv[argv.index("--draft") + 1:][:1] == ["true"])
        print(m); print(f"{m} run: {why}", file=sys.stderr)
        sys.exit(0)
    if argv[:1] == ["--pick-base"]:                    # --pick-base <head>: commit ids on stdin, newest first (work queue 83.3)
        b = pick_base(sys.stdin.read().split(), argv[1] if len(argv) > 1 else "HEAD")
        if b: print(b)
        sys.exit(0)
    main = "--main" in argv
    if main: argv.remove("--main")
    if "--built" not in argv or len(argv) < 4:
        sys.exit("usage: ci_scope.py <base-ref> --built <base site dir> <head site dir>")   # the plan job falls back to a full run
    i = argv.index("--built"); built = (argv[i + 1], argv[i + 2]); del argv[i:i + 3]
    kind, what = scope(argv[0] if argv else "origin/main", built, main)
    if kind == "full":
        print("full"); print(f"full run: {what}", file=sys.stderr)
    else:
        print(" ".join(sorted(what)))
        for p, why in sorted(what.items()): print(f"{p}: {', '.join(why[:3])}{' …' if len(why) > 3 else ''}", file=sys.stderr)
        if not what: print("no page changed: the browser steps have nothing to test", file=sys.stderr)
