# Ruukkilabra (Fysiikkalabra)

The site is called **Ruukkilabra**, subtitle *Lukion fysiikka* / *Upper secondary physics* (teacher 2026-10-29); the
folder, the URL and the scripts keep the old working name fysiikkalabra. Logos: `assets/shared/brand/`. Course share images (Open Graph, 1200×630; work queue 75.S1): a course's `share` in `local-courses.json` names the image, alt text, locale and pages; `scripts/jakokuva_tsc.py` draws TSC's `tsc-jakokuva.png` (navy and pink, no people, text, names or logos); `scripts/test_share.py` checks it. New images for the teacher: `assets/shared/brand/tsc-jakokuva.png`. Reviews of that image (B 366, 2026-12-11): visual PASS on the final version (first version FAIL: detached fins, no flame, rocket off the orbit, stray ellipse; redrawn); pedagogy PASS and science PASS on the first version (the redraw only adds a flame and puts the rocket on the orbit; a decorative image, not to be reused as an orbit figure).

A digital textbook for Finnish upper-secondary physics (LOPS 2019): theory, p5.js simulations and exercises,
written and reviewed with Claude Code agents, published from the site that CI builds (the `site` artifact; `site/` is no longer committed, work queue 0g PR 3) at
`https://ruukkilab.fi/` (see "Publishing at ruukkilab.fi" below). House rules for agents: `CLAUDE.md`; writing rules: `NOTES.md`.

## Quick start
```bash
cd fysiikkalabra
pip install -r requirements-ci.txt          # the versions CI uses (Playwright pinned)
python scripts/check_lesson.py fy3-9     # lint, LaTeX, preview build, simulation and inquiry tests, answer positions, 360 px, review state
python scripts/build.py fy3-9            # preview/fy3-9.html (git-ignored), any lesson
python scripts/build.py --all            # preview/ with every lesson, drafts included (what CI tests)
python scripts/build.py                  # site/ from the lessons whose reviews are current (atomic; CI does this: do not commit it into a pull request)
python scripts/reviews.py status         # reviewed | legacy | draft for every lesson, and why
python scripts/reviews.py impact         # which lessons this branch touches and which review each needs
python scripts/test_reviews.py           # tests of the publishing rule
python scripts/test_courses.py           # a temporary FY4 course through the whole pipeline, nothing published
python scripts/usage.py report FY3 --by agent   # tokens and cost per agent and model
```
The browser checks give CI's verdict only in CI's browser: `python scripts/ci_env.py run <command>` runs a command in
CI's image (`mcr.microsoft.com/playwright/python:v<version>-noble`, the version `requirements-ci.txt` pins: the same
Chromium and fonts), e.g. `python scripts/ci_env.py run python scripts/check_layout.py fy3-9 --width 360`; it needs
Docker (in a Claude Code cloud session it starts the installed daemon itself). `check_lesson.py` runs its layout checks
there by itself when Docker is available. A session's own Chromium measured formulas 4-9 px narrower than CI's (fy2-3
at 360 px: 3 clipped formulas locally, 13 in the image). Without Docker, if the pip `playwright` version does not match
the installed browser: `PW_CHROMIUM=/path/to/chrome python scripts/test_sims.py`.

Inside Claude Code, `/lesson fy3-9` runs one lesson through the pipeline (orchestrated on Sonnet): the **developer**
(Sonnet; Opus only for demanding physics or a numerical model) writes or fixes, `check_lesson.py` must pass, the
**science-reviewer** (Opus) and the **pedagogy-reviewer** (Sonnet) judge it independently from packet files, fixes and
re-reviews for at most three rounds, then a draft pull request with a teacher summary and the measured token usage.
Agents live in `.claude/agents/` and the commands in `.claude/commands/` at the repository root (`../.claude/`), so a
session opened at the root, as a cloud session is, finds them; each starts by working in `fysiikkalabra/`.

## A new course
```
/new-course FY4        # scripts/new_course.py FY4: checks curriculum.json against LOPS 2019, creates the folders
/lesson fy4-1          # creates content/fi/FY4/fy4-1/meta.json from the slot, then drafts, checks and reviews it
/lesson fy4-2
```
Everything course-specific comes from the course's entry in `curriculum.json` (LOPS goals and central contents,
lesson slots, `scope_notes`, optional `exercise_levels`); `scripts/courses.py` resolves a lesson id to its course and
folders. Lesson texts go to `content/fi/FY4/<id>/` (the exercises to its `exercises/`), their code (`answers.py`, `figures.py`) to `lessons/FY4/<id>/`, pictures to `assets/pics/fy4/` (text refers to `pics/fy4/<file>`),
simulations to `assets/sims/fy4/<name>/` (published at `sims/fy4/<name>/`), shared assets to `assets/shared/`
(`assets/README.md`). The course page `site/FY4.html` lists the slots and links each lesson once it is reviewed.

## Chemistry chapters (KEMIA_PLAN step 3)
A chemistry chapter goes through the same pipeline as a physics one (`/lesson ke1-7`). `kemia/curriculum.json` holds its slot
(`courses.entry`, `courses.is_chemistry`; `courses.codes()` stays physics only), the folders are `content/fi/KE1/ke1-7/`,
`lessons/KE1/ke1-7/`, `assets/pics/ke1/` and `assets/sims/ke1/ke1-7/`, and `build.py` writes the page to `site/ke/ke1-7.html`
(a translation to `site/<lang>/ke/ke1-7.html`). Its module page links it once its reviews pass; until then the card says "tulossa". The science review is
`chemistry-reviewer`'s, against `docs/chemistry-guardrails.md`. Formulas are mhchem (`$\ce{2H2 + O2 -> 2H2O}$`); only chemistry
pages load `vendor/katex/contrib/mhchem.min.js`.

**Languages** (teacher 2026-12-28): as for physics (`content/<lang>/KE1/ke1-7/`, its own reviews, `--lang`), except that the
module pages' texts are in the same `content/<lang>/courses.json` under `"_chemistry"` and `"KE1"` … (`scripts/kemia.py`).
A language with `"_chemistry"` has the pages at `site/<lang>/ke/` and the chemistry pages link to it; `check_i18n.py`
requires all of it then.

**The student's own work works as in physics** (work queue 121.10): the work file, self-assessment, Oma eteneminen and Oma
itsearvio on a module page with a published chapter, Siirrä edistyminen, Jatka and Tietosuoja's whole-work file and delete.
The chemistry keys are the chapter ids (`ke1-…`); the chapter opened last is `ruukkilabra:viimeisin-ke`, so the physics
front page's Jatka never points at chemistry. `ke/` has its own search (`ke/haku.html`, chapters and modules only).

**Still physics only** (not on ke1-7's way; do when needed): `new_course.py`; Sovella itsenäisesti and Esimerkkikoe
(`practice.py`); routine tasks; theme paths; concept cards and Käsitetakomo; the formula index, the simulation gallery,
the figure catalogue (`figcat.py find`), Luvut and the booklets; Palautukset (the grading page and the return forms); a chemistry reading of
formulas in read-aloud; line breaks at a reaction arrow (`mathlayout.py` breaks at relations only); the link from the physics
front page to `ke/`.

## The publishing rule
`scripts/reviews.py` decides what is on the site: a lesson is **reviewed** when `review/science.md`,
`review/pedagogy.md` and `review/visual.md` all say `VERDICT: PASS` with the lesson's current `CONTENT-HASH`. The hash covers the lesson
files, its simulation folder, its pictures and its simulation tests (not the exercise set: below), and ignores only line endings, trailing
whitespace, blank-line runs and JSON layout; build scripts and templates are not content. What changed decides who
reviews again (`reviews.py scope`): a physics change needs the science reviewer in full, a learning-design change the
pedagogy reviewer, simulation code both, a figure's styling the pedagogy and visual reviewers, a formula re-set without a change of meaning (category
`typography`) only the visual reviewer, comments and tightened tests none of them; a PASS carried over such a change is recorded in `review/carry.tsv` and re-checked by CI. A **legacy**
lesson (`review/legacy.md`, written by `reviews.py legacy <id>` in the migration) was published before the
pipeline and stays visible, labelled as a prototype, until a content edit retires the marker. Everything else
is a **draft** and never reaches `site/`. The exercise set has the same rule of its own (Exercises, below).

**The visual & editorial review and its baseline** (teacher 2026-10-31). The third reviewer
(`.claude/agents/visual-editorial-reviewer.md`, Sonnet) judges illustrations, graphs, mathematical typography, Finnish
and presentation from the rendered captures (`screenshot.py <id> --if-stale`, contact sheets for triage) against
`docs/EDITORIAL_QUALITY_STANDARD.md`. Everything both other reviewers had passed when the gate was switched on is
listed, hash by hash, in `docs/visual-baseline.tsv` (`reviews.py baseline init`, run once): a row lets exactly that
version stay published without a visual PASS, and no PASS report was written for it. A change the visual reviewer
need not see is carried over the baseline like any carry; any other change needs the first genuine visual review,
in full. A visual FAIL from an audit leaves the row in force (auditing never unpublishes); rows are only removed,
and CI (`reviews.py verify`) fails on an added one. `python scripts/reviews.py baseline` lists what still awaits
its baseline review. Investigations, TVT guides and Sovella sets follow the same three-review rule (their baseline
rows hold for their exact hash). `VISUAL_GATE` in reviews.py is the switch.

Merging a pull request is the teacher's publication decision. CI (`.github/workflows/fysiikkalabra-ci.yml`)
lints every lesson, builds all previews, runs the review and course tests, the simulation tests, every lesson's
inquiry tests, the answer-position check and the LaTeX check, verifies carried reviews from history, lists the
review impact of the branch,
builds `site/` itself (twice, to prove the build deterministic; a pull request's `site-preview` artifact and the plan job's list of changed pages show what it alters), and checks every published page at eight widths. A lesson
whose reviews went stale is left out of the build with a WARNING (a CI annotation), never silently.

On a pull request the browser steps (simulations, inquiry tests, layout at eight widths) test only the pages the change
can alter (teacher 2026-11-01): `python scripts/ci_scope.py origin/main` prints them, or `full` when a shared file
(scripts, templates, shared site files, configuration, interface texts, the visual baseline, the workflow) changed. Its
docstring is the mapping. A push to `main` is scoped like a pull request against the last commit of `main` whose run passed, except that a shared change tests everything there (work queue 83.3); the nightly run (01:30 UTC) and a manual run (`workflow_dispatch`) test everything.

## Publishing at ruukkilab.fi
Teacher 2026-11-04: the source stays in this repository, and the public repository `Hellsla/ruukkilabra` holds only
the published copy, served by its GitHub Pages (branch `main`, folder `/`, custom domain `ruukkilab.fi`).
`.github/workflows/ruukkilabra-deploy.yml` runs when `fysiikkalabra-ci` has passed on a main commit (a merged pull
request, the nightly run or a manual run; never a pull request's own run). It takes the `site` artifact of that CI run (a manual run builds the commit itself),
puts it at the root of the publishing repository, adds the read-aloud models of `Hellsla/ruukkilabra-models`
(`supertonic3-v1/`, `ort/`) under `models/`, and pushes. The published repository's `.source-sha` names the live commit; an older commit is never published over a newer one. A rollback is
the manual run with the input `sha`. A manual run (Actions → ruukkilabra-deploy → Run workflow) publishes the newest main
commit whose CI passed.

`python scripts/deploy_site.py OUT [--models DIR]` assembles the copy: `site/` contents, `CNAME`, `.nojekyll`,
`robots.txt` and `sitemap.xml` for `https://ruukkilab.fi/`. It fails (and nothing is pushed) when a published text
file names `hellsla.github.io` or `github.com/Hellsla` (Ruukkilabra must never lead to the teacher's other sites),
when a page's canonical address is not on ruukkilab.fi, or when a relative link, image or script points outside the
site or to a missing file. CI runs the same check on every pull request. `BASE_URL` in `build.py` and
`print_book.py` (canonical, og:url, QR codes of the printed book) is `https://ruukkilab.fi/`.

Push access: the repository secret `RUUKKILABRA_DEPLOY_KEY` is the private half of an SSH deploy key with write access
to `Hellsla/ruukkilabra` only. `Hellsla/ruukkilabra-models` must be public (it is checked out without a token).
The other sites of this repository (its root GitHub Pages) are not affected; the old copy at
`/fysiikkalabra/site/` keeps being served from this repository too, with its canonical addresses on ruukkilab.fi.

## Libraries
p5.js 1.9.4 and KaTeX 0.16.11 are vendored in `templates/vendor/` and copied to `site/vendor/` on build; fonts
are self-hosted. Pages and headless tests work without a CDN.

## Printed A5 booklets (in parts for saddle stitch)
`python scripts/print_book.py FY1 [--lang fi|en|fi-easy] [--max-sheets 15]` prints a course from the built `site/` pages
(teacher 2026-11-03): the theory and worked examples of every chapter as the site shows them, and a QR code per chapter to
its web page for the simulation, tasks and model solutions. Tasks, predictions, the investigation and model solutions are
left out by print CSS only; the content is not edited. The school's finisher (Toshiba e-STUDIO5516AC) staples at most
15 A4 sheets = 60 pages, so each course is cut into **parts** of whole chapters (`scripts/booklet_parts.py`: fewest parts,
module boundaries preferred, the pages of a part a multiple of four; the limit is `MAX_SHEETS`, teacher 2026-12-04).
A part is front cover, inside cover (the course contents with its parts), the chapters (page numbers run through the course),
blank filler pages and back cover. For each part it writes (git-ignored `print/`):
`<C>-<lang>-osa<k>.pdf`, the A5 pages in reading order (screen, or the driver's booklet function).
`scripts/test_booklet_parts.py` checks the parts (CI). Needs `pip install playwright segno pypdf reportlab`.

With `--publish` the parts also go to `booklets/` (recorded in `booklets/booklets.json`) and onto the site's **Vihkot** page
(`vihkot.html`, scripts/booklets.py), linked from every header; rebuild the site after it. Run en before fi: a language keeps
the parts of the other one when its chapters still fit them, so a course has the same parts in every language.

## Curriculum
`curriculum.json` covers FY1–FY8 with module goals, central contents and a proposed lesson-slot list per
module, generated from the LOPS 2019 texts in `docs/lops2019/`. The reference lesson is `content/_gold/`.

## Inquiry sequence

A lesson with `inquiry.json` is rendered as inquiry stages (Pohdinta → Ennusta → Tutki → Teoriatiivistelmä → Sovella → Tarkista osaamisesi, then Tehtävät last) around the same theory, simulation, exercises and exit ticket; the page form (wide-screen columns, the closed Ennusta box, the simulation's boxes, named formula sections) is CLAUDE.md "Lesson page". Format, activity types, the simulation adapter, migration steps and tests: `docs/inquiry.md`; the teacher's brief: `docs/inquiry-spec.md`. Validate with `python scripts/inquiry.py <id>`, test with `python scripts/test_inquiry.py`.

## Exercises
A lesson's exercises are a part of their own (teacher 2026-10-28), so they can be added to and reworked without the
lesson text, and without touching the lesson's reviews:

```
content/fi/<COURSE>/<id>/exercises/exercises.json   the tasks (schema below)
content/fi/<COURSE>/<id>/exercises/solutions.md     one complete solution per task (CLAUDE.md "Lesson form" 7)
content/fi/<COURSE>/<id>/exercises/review/          their own science.md, pedagogy.md, carry.tsv
lessons/<COURSE>/<id>/answers.py                    every exercise answer (lesson-answers.py holds the lesson's own numbers)
```

- **Reviews**: `reviews.py hash|scope|carry <id> --exercises` work on the exercise set as the plain commands do on the
  lesson; `reviews.py status` shows both. Changing an exercise stales only the exercise reviews; changing the lesson
  only the lesson's.
- **Publishing**: a lesson on the site shows the exercises both exercise reviewers last passed. While a new version
  waits for review, the page keeps the previous one (taken from git, `reviews.published_exercises`) and the build
  warns; when no version has passed yet, the page says the exercises are coming.
- **Agents**: `/exercises <id> <task>` runs the developer and the two reviewers on the exercise set alone.
  `review_packet.py <id> --role developer|science|pedagogy --exercises` writes their packets to
  `exercises/review/`: the **exercise brief** (the lesson's formula sections, worked example, misconception and summary,
  figures left out) and the current exercises, so an agent never reads the lesson text, the inquiry or the simulation.
  A new lesson's first review covers both parts in one run per reviewer, which writes both reports.
- **The split itself** (2026-10-28) moved `exercises.json` and `solutions.md` into `exercises/` and cut seven
  `answers.py` files line for line into `answers.py` and `lesson-answers.py`. Every PASS from before carried over
  (category `split`, `review/carry.tsv` and `exercises/review/carry.tsv`): `reviews.py verify` re-derives each one from
  git history, checking that every file is the one that was passed and that each answers file's lines and values come
  from the one passed `answers.py`.
- **Solution editor** (teacher 2026-11-01): every exercise gets "Kirjoita ratkaisu" from `templates/lesson.js`
  (part 6), which opens Abitti's own Digabi rich-text-editor under the task and adds "Kopioi ratkaisu" for L'Math or
  Abitti. It finds the exercises by `#exercises li[id]`, the markup `build.py exercise_html` writes, and the Sovella
  itsenäisesti tasks by `section.practice-task` (`practice.py`), so no lesson or task file says anything about it and a
  new lesson or course has it at once. The editor (`templates/vendor/digabi/`,
  versions and licences in its README) loads on the first click only; texts are `js.pad_*` in `lang/<lang>.json`.
  Tested by `scripts/test_writepad.py` (CI).

## Exercise schema
```json
{ "id": "fy3-2-L2-03", "level": 2, "text": "...", "answer": 2.0, "unit": "m/s²", "tolerance": 0.05 }
```
Exercise-bank additions (teacher 2026-11-04, CLAUDE.md "Exercise levels"):

```json
{ "id": "fy1-4-L1-06", "level": 1, "text": "...", "kind": ["concept"], "unit": "", "tolerance": 0.02,
  "answer": "Suora kulkee pisteiden lomassa.",
  "choices": [{ "text": "Suora kulkee pisteiden lomassa.", "correct": true, "feedback": "Oikein: ..." },
              { "text": "Suora kulkee jokaisen pisteen kautta.", "feedback": "Mittauksissa on satunnaisvaihtelua: ..." }] }
{ "id": "fy1-4-L2-05", "level": 2, "text": "...", "kind": ["data", "graph"], "answer": 0.50, "unit": "m/s", "tolerance": 0.04,
  "data": { "caption": "Kärryn paikka", "columns": ["$t\\,(\\text{s})$", "$x\\,(\\text{m})$"], "rows": [["0.0", "0.10"], ["1.0", "0.61"]] } }
```

- `"choices"`: a conceptual multiple-choice exercise, 3–5 options, one `"correct": true`, every option with its own
  feedback (a wrong one names the misconception); `answer` is the correct option's text and the solution is a
  written one (Kysytty · Periaate · Mallivastaus). The page shows the inquiry choice component (inquiry.js); the
  answer and solution open after "Olen tehnyt ratkaisun".
- YO-skill forms (teacher 2026-11-05, `docs/exercise-types.md`): an option may be a figure (`"figure": "<id>"`, a graph
  or a force diagram to choose; the options are then laid out as a grid); `"reasons"` (same form as `choices`, with an
  optional `"reason_prompt"`) makes a two-stage task, the answer and then its reason; `"statements": [{"text", "true",
  "feedback"}]` (3–6, at least one true and one false) is a true-or-false list; `"order": [{"text", "figure"?}]` (3–6,
  written in the correct order, shuffled on the page, the `prompt` names the quantity and the direction) is an ordering
  task. One form per task; `answer` gives the right answers in words. inquiry.js marks the wrong items once, allows one
  change, then shows the right answers.
- `"data"`: a measurement table shown under the task (`build.py data_table`); numbers are strings with a decimal point
  (`"2.50"`, trailing zeros are significant figures), shown with the page language's decimal sign, the same in
  every translation (check_i18n.py); other cells, the caption and the column heads are translated text.
- `"kind"`: what the task practises, a list of `data`, `graph`, `experiment`, `error`, `concept`, `reasoning`,
  `model` (`courses.EXERCISE_KINDS`); `scripts/exercise_bank.py <COURSE>` counts them per chapter.

Optional `"core": true` marks an exercise as a core exercise (*Ydintehtävä*, teacher 2026-10-29): the page tags it and the exercise path says core first, then extra practice, then the challenging level. Without any `core` flag the first two exercises of levels 1 and 2 are core (build.py `core_ids`).

Force-diagram tasks (docs/force-diagrams.md, teacher 2026-10-29): `"fbd": "identify" | "select" | "error" | "draw" | "equations"` says which force-diagram skill an exercise practises (`coverage.py` checks the lesson's plan in curriculum.json). A drawing task (`"fbd": "draw"`) asks the student to draw on paper and shows its model diagram, `"model_figure": "<owner>/<name>"`, at the top of the solution.

`answers.py` in `lessons/<course>/<id>/` computes every exercise answer and prints `{id: value}`; the lint compares it with
`exercises/exercises.json`. The page checks a typed answer within `tolerance` in the browser; nothing is stored or sent.
Every exercise shows its complete worked solution from `solutions.md` behind its own *Näytä ratkaisu* button (`meta.solutions` is `all`, teacher 2026-10-27); `scripts/check_solutions.py --all` lists any missing or incomplete solution.

## Languages
Every text a visitor sees is outside the code, so a new language is two things and nothing else:

```
lang/<lang>.json                     short interface texts: menus, buttons, headings, messages, the simulations' labels
content/<lang>/<COURSE>/<id>/        a lesson's texts: lesson.md, inquiry.json, exit-ticket.json, meta.json,
                                     exercises/exercises.json, exercises/solutions.md (+ figures.json: the figures' words, below)
content/<lang>/courses.json          course titles, goals and lesson titles ({"FY3": {"title", "tavoitteet", "lessons": {id: title}}})
```

Finnish (`fi`) is the source: `lang/fi.json`, `content/fi/` and `curriculum.json`. To add English, copy
`lang/fi.json` to `lang/en.json` and translate the values (keep every `{{placeholder}}`, formula, number and unit;
`format` sets `html_lang`, `og_locale`, the decimal sign and the language's own name for the language menu), then
copy a lesson folder from `content/fi/` to `content/en/` (without `review/` and `exercises/review/`) and translate its texts. The `##`
headings of lesson.md are translated through `sections` in the language file; inquiry.json keeps the Finnish keys.
The code half of a lesson (`lessons/<COURSE>/<id>/`: answers.py, lesson-answers.py, figures.py, sim.js, sim-spec.md), the simulations,
pictures, templates and scripts are shared by every language.

- **Figures**: `figures.py` is written once. `content/<lang>/<COURSE>/<id>/figures.json` maps each Finnish text it
  draws (the words in `\text{}` and each figure's description) to the translation, and
  `python scripts/figures.py <id> --lang en` writes the figures into that language's lesson.md with its decimal sign.
- **Check**: `python scripts/check_i18n.py` (CI) lists lessons not translated yet and fails when a language misses
  a key, a course title or a figure text, or when a translation differs from the Finnish lesson in anything but its
  texts: an answer, unit, tolerance, correct option, experiment setting, id, section, figure or formula.
- **Reviews**: a translation is a lesson of its own for `reviews.py`: its hash covers its texts (and the simulation
  with that language's labels), its reports go in its own `review/` (and `exercises/review/` for its exercises), and `build.py` publishes it only when both
  reviews pass, like a Finnish lesson.
- **Build**: Finnish stays at `site/`; every other language is built into `site/<lang>/` with the same page names,
  sharing the style, scripts, simulations and pictures of `site/`. While there is one language the pages have no
  language menu; with two or more, each page has a language control linking to the same page in the other languages;
  when that language has not published the page, the link goes to its module page, whose note `#unavailable-<id>`
  says so (teacher 2026-10-29; `scripts/test_home.py`).
- **Selkeä suomi** (`fi-easy`, an S2 language: `check_i18n.S2_LANGS`) follows NOTES.md §12: the same physics in
  clearer Finnish, and `key_concepts` in each lesson's `meta.json` (`translate_kit.py` hands them to the translator as
  `key_concepts.json`), rendered as *Luvun tärkeät käsitteet* (term and plain explanation; the student writes notes in a notebook).
- **Course units** (teacher 2026-11-04, FY9 in en and fi-easy): a local course lists its translation languages in
  `local-courses.json` `"translations"`; `python scripts/translate_kit.py extract|apply <unit id> <lang> <dir>` makes
  `content/<lang>/units/<id>/` (fi-easy with `key_concepts` in `unit.json`), `check_i18n.py` checks it like a lesson,
  and it has its own hash and three reviews (`units.py hash <id> --lang <lang>`). `build.py` publishes it at
  `site/<lang>/<id>.html` once `content/<lang>/local-courses.json` has the course; until then the course page links the
  source version (`scripts/test_unit_i18n.py`).
- Finnish only, for now: the agents' briefs, the lint's text rules (`lint_lesson.py`, `check_solutions.py`) and the
  reference lesson `content/_gold/`.

## Physics consistency
Lessons are reviewed one by one; three small tools keep one physics idea the same across chapters (teacher 2026-10-28):
- `docs/physics-guardrails.md`: the rules the FY1–FY3 audit (`docs/audits/fy1-fy3-physics-audit.md`) found broken,
  with the agreed Finnish wordings. Every developer and science-reviewer packet carries it.
- `python scripts/physics_phrases.py [<folder>]`: high-precision warnings for known wrong claims taught as fact (a wrong
  option, a named misconception and a stated model are skipped); the lint prints them, `test_physics_phrases.py` (CI)
  tests every rule on right and wrong sentences and fails if one is taught again.
- `python scripts/concepts.py list | packet <concept> | changed [<ref>]`: the sentences about one concept (uncertainty,
  fit, internal-energy, temperature, phase-change, efficiency, heat-transfer, gas, fuel) from every chapter, with file
  and place, in a packet of about 15–25 k tokens instead of the courses' 2 MB of sources; `changed` names the concepts a
  pull request touches, so a concept-wide correction gets one cross-chapter science review (`.claude/commands/lesson.md`).

## Esimerkkikoe
Each course may end with an example exam after Sovella itsenäisesti (teacher 2026-11-05): the same task format, key
`<COURSE>/koe` (`content/<lang>/<COURSE>/koe/`, `lessons/<COURSE>/koe/`, ids `<slug>-k<n>`, page `<COURSE>-koe.html`),
plus `"sections": [{"title": "Osa 2: …", "choose": 2, "tasks": ["fy1-k2", …]}]` (no `choose`: every task counts),
`"max_points"` (checked against the selection rules), `"minutes"`, and multiple-choice parts
`{"id": "a", "kind": "choice", "points": 2, "text": "…", "options": ["…", "…", "…", "…"], "correct": 1, "tag": "concept"}`
whose solution is one `**Perustelu:**` step. The page scores multiple choice when its solution is opened and counts the
exam total per section under its rule (templates/selfassess.js). Design brief: `docs/exam-guidelines.md`; command
`/exam <COURSE>`; checks `python scripts/practice.py check <COURSE>/koe`; reviews as for Sovella
(`practice.py packet <COURSE>/koe --role science|pedagogy|visual`).

## Sovella itsenäisesti
Each course ends with a few independent, exam-style tasks (teacher 2026-10-28; principles in NOTES.md §9), a part of
their own like an exercise set:

```
content/<lang>/<COURSE>/sovella/tasks.json     the tasks (schema below)
content/<lang>/<COURSE>/sovella/solutions.md   ## <task id>, ### a) … per part, ### Yleisiä virheitä, ### Hyväksytään myös
content/<lang>/<COURSE>/sovella/review/        science.md, pedagogy.md (hash: practice.py hash <COURSE>)
lessons/<COURSE>/sovella/answers.py            every number of the solutions; figures.py the model graphs
```
```json
{"intro": "…", "tasks": [{"id": "fy3-s1", "title": "Aurinkokeräin", "source": "example", "source_note": "…", "text": "situation + data (markdown)",
  "parts": [{"id": "a", "kind": "graph|calc|word", "points": 3, "text": "…", "answer": {"value": 240, "unit": "W", "tolerance": 0.08},
             "criteria": [{"key": "graph_axes", "points": 1}, {"key": "units_precision", "points": 1, "detail": "…"},
                          {"text": "task-specific criterion", "tag": "transfer", "points": 1}]}],
  "links": {"graph": "fy3-13", "math": "fy3-6"}}]}
```
A part that asks for several quantities (two waxes' coefficients) gives `"answer"` as a list of such objects, each
with a `name`; answers.py computes each as `<task>-<part>-<name>`, so every asked value is checked, not only the first.
Any task may also name `"skills": ["fy1-4", "fy4-5"]`, the chapters whose skills it uses, shown as "Taidot luvuista"
with chapter-name links. A written part may carry `"hints"`: one to three texts (a guiding question, the relation,
an intermediate step; never the part's answer), shown under the part by the numeric task's hint component and hidden
in exam mode; never in an example exam or on a `choice` or `own` part (work queue 11c, 2026-11-25; model
`content/fi/units/fy9-liike`, reviewers' brief `docs/fy9/vihjeet-review-brief.md`). A course unit (scripts/units.py) can carry its own task set in this format in
`content/<lang>/units/<id>/sovella/` (key `units/<id>`, task ids `<id>-s<n>`; FY9, docs/FY9_PLAN.md): it is reviewed
with the unit and shown at the end of the unit page.
A task with `"rasti": true` (work queue 50) is self-assessed with one checkbox per criterion: each criterion is then
worth 1 point and is an observable act in the first person past (NOTES.md §9; `practice.py check` requires it, and
for the other tasks prints how many criteria would not pass, `--warnings` lists them).
A task of `"kind": "own"` (with one part of kind `own`) is a rubric for the student's own work, such as the FY1
investigation report, and has no solution. `python scripts/practice.py check` (CI) checks ids, points against
criteria, competency tags and shared keys (`competencies.json`), their texts in every language, chapter links,
complete solutions, answers against answers.py, figures against figures.py and translations against Finnish;
`test_practice.py` proves each check fires. `build.py` publishes `site/<COURSE>-sovella.html` when both reviews pass
(`build.py <COURSE>-sovella` previews it) and links it from the course page. Every lesson with `learn` also gets
`python scripts/coverage.py <COURSE>` writes `docs/coverage/<COURSE>.md` and `python scripts/assessment.py <COURSE>`
`docs/assessment/<COURSE>.md` (checks, figure tasks, exit ticket and possible repeats per chapter). Both are generated and git-ignored
(work queue 0h PR 2): CI builds them (`--gate`; the coverage gate fails when a planned force-diagram skill has no task) and
attaches them as the `generated-docs` artifact of the run; a developer's copy is a local cache.

## Figures in tasks
Figures are drawn once, in `lessons/<COURSE>/<id>/figures.py` (or `lessons/<COURSE>/sovella/figures.py`) with
`scripts/figlib.py`. The catalog `docs/figures/catalog.json` (generated and git-ignored since work queue 0h PR 2: `python scripts/figcat.py build` or the first `find`; CI: `build --gate`) makes
them findable without opening a lesson: one line per figure with its id `<owner>/<name>`, kind, description,
labels, source, where it is used and a `reuse` note (`safe`, `reveals: …`, `decorative`, `unchecked`; the only hand
annotation, `REUSE = {name: note}` in figures.py). Lesson topics are stored once per lesson in `lessons`.
```
python scripts/figcat.py find paine syvyys --course FY3    # id, kind, reuse, use count, chapter | description
python scripts/figcat.py show fy3-9/boyle-points           # the entry and the code that draws it (no SVG)
python scripts/figcat.py render fy3-9/boyle-points --lang en
```
A task refers to a figure by id, and the build draws it in the page's language:
```json
{ "id": "fy3-9-L1-03", "level": 1, "text": "Kuvaajassa on …", "figure": "fy3-9/boyle-points", "answer": 80, "unit": "kPa", "tolerance": 0.03 }
```
The same key works on inquiry tasks (hook, text, choice, numeric, explain, interpret and an interpret task's
`question`) and on Sovella tasks and parts. A variant for a task (the same data without the fitted line or curve) is
one more FIGURES entry in the owner's figures.py with its own description. The exercise set's hash (and a lesson's,
for its inquiry tasks; Sovella's, for another chapter's figure) covers the code slice that draws each referenced
figure (`figcat.source_slice`), so only a change to that figure stales the review. In another language the figure's
words come from the owner's `content/<lang>/…/figures.json`, its decimal sign from `lang/<lang>.json`.
`python scripts/test_figcat.py` tests all of this.

## FY9 heat map (work queue 69.2)
The coach page `FY9-valmentaja.html` has a section *Harjoittele*: 16 units × 6 competencies (`templates/valmentaja.js` `showHeat`, styles `.coach-heat*` in `templates/site.css`, texts `coach.heat_*`, `coach.tier_*`, `coach.open_pack` in `lang/`). A cell is the state `flCoach.cells` already computes (mark, word and colour, never colour alone); opening it shows the pack: the unit's tasks of that competency by tier (Rutiini, Perus, YO-tyyli) and *Avaa paketti* (the easiest task not yet tried). Nothing is stored or sent; the grid is one tab stop with arrow-key movement. Tests: `scripts/test_valmentaja_coach.py` (heat map cases, 360 and 1280 px, three languages). Captures (example log, not real data): `docs/audits/2026-12-11-fy9-lampokartta/lampokartta-360.png` and `lampokartta-1280.png`.

![360 px](docs/audits/2026-12-11-fy9-lampokartta/lampokartta-360.png)
![1280 px](docs/audits/2026-12-11-fy9-lampokartta/lampokartta-1280.png)

Review log (69.2): visual PASS; pedagogy FAIL on the first version (the done state only by colour, abbreviations at 360 px unreadable), fixed (✓ and hidden "Tehty", the full name of the focused or open cell above the grid, *Avaa paketti* under the heading with the named first task, tasks by minutes), then pedagogy PASS on the second round.
For the teacher: the Harjoittele state was a yellow cell with "!" in the approved mockup; the pedagogy reviewer found it pressuring. Chosen instead: the mark "→" and a paler yellow, same information (mark, word, colour). New texts to read: "N tehtävää" (`heat_n`), the short column and row names (`heat_comp`, `heat_unit`), "Tehty" reused from `path_done`. The pack stands under the grid also at 1280 px (one 38 rem reading column), not beside it as in the mockup. The older *Osaamisalueet* box is kept; whether it stays is the coordinator's decision.

## FY9 task library (work queue 69.4)
`yo-sekoitin.html` (the task mixer) is now the searchable library. The list is empty, with a one-line prompt, until a search word is typed, a filter (module, competency, task type, level) is chosen, *Arvo kolme tehtävää* is pressed or *Näytä kaikki* is pressed; then 10 tasks show, easiest level first, and *Näytä 10 lisää* adds 10 more. The FY9 short tasks (the coach index: tiers 1–3, bank tasks) are not in the page: one light JSON part per unit (`valmentaja/kirjasto/<unit>.json`, `mixer.write_shards`, at most 60 kB each, 182 tasks in all) is fetched by `templates/invfilter.js` on the first search or filter, never with the page. Nothing is stored and the search word is in no request. The long tasks stay in the page as before. If a part cannot be fetched (page opened from a file) the count line says so and the embedded tasks still search. `scripts/test_kirjasto.py` (CI) checks the parts, the lazy loading, 10 at a time, keyboard, no storage and 360/1280 px.

![empty, 360 px](docs/audits/2026-12-11-fy9-kirjasto/tyhja-360.png)
![after a filter, 360 px](docs/audits/2026-12-11-fy9-kirjasto/haku-360.png)
![empty, 1280 px](docs/audits/2026-12-11-fy9-kirjasto/tyhja-1280.png)
![after a filter, 1280 px](docs/audits/2026-12-11-fy9-kirjasto/haku-1280.png)

Review log (69.4): pedagogy PASS, visual PASS (both from the screenshots and the code, first round).
For the teacher (new texts, fi, fi-easy, en; not in the approved list of the plan): `mixer.tier` "Taso", `mixer.prompt` "Kirjoita hakusana tai valitse suodatin, niin tehtävät näkyvät tässä.", `mixer.more` "Näytä 10 lisää", `mixer.fail` "Tehtäviä ei voitu ladata. Avaa sivu sen verkko-osoitteesta ja yritä uudelleen."; the level names reuse *Rutiini · Perus · YO-tyyli* (`coach.tier_*`) and "~N min". Reviewers' suggestions that need your word (general UI line): (1) in the library *Perus* is level 2 while in the chapters *Perus* is level 1, so a clarifying word may be wanted; (2) *Näytä kaikki* (the form's old reset text, now "list everything, 10 at a time") could be *Selaa kirjastoa*; (3) the lead text names only module, competency and task type, not search or level; (4) the count line scrolls out of sight on a long list, a count beside the button would need a new text. Content, not code: many diagnostic tasks are titled "Lähtötaso N: …", so the first rows look alike; the unit name shows under each title.

## FY9 difficulty ladders and one task at a time (work queue 69.3)
Two sections of the coach page `FY9-valmentaja.html`, both views of the log the coach already keeps (`ruukkilabra:fy9-valmentaja`, `{v:1, log}`; the only other keys are the settings `fy9-tavoite`, `fy9-polku` and the exam key `fy9-koetila`, all this device only and carried by the whole-work file). **Nothing new is stored, sent or tracked**: the ladder and the card are pure functions of the log, the task index and the day (`flCoach.ladder`, `flCoach.nextOne` in `templates/valmentaja.js`), and a skipped task lives in the page's memory only, gone at the next load.
- **Ladder** (inside *Harjoittele*, under the pack): a topic choice and a card for each tier the topic has, Rutiini · Perus · YO-tyyli (tier 1, 2, 3 of the index; a task with no tier counts as Perus). A rung is five tasks of the tier answered **right at the first attempt** (automatically checked tasks, log result ok; a hint opened first does not take it away; own assessments and later attempts do not count). Five right makes the next tier the current one (highlighted); fewer or wrong answers never lower anything, nothing is locked and every card has its own link (*Jatka* on the current tier, *Aloita* on the others).
- **One at a time** (section *Seuraava tehtävä*, between *Seuraavaksi* and *Harjoittele*): the first of `recommend`, except that a task above the topic's current rung is replaced by an untried task of the current tier; the counter *Tehtävä n / 5* counts today's first attempts (after five: *Tehtävä n*), the bar the same, one reason from the fixed list; *Ohita* takes the next one, *Aloita* opens the task on its page (the task cards are the same as before). No points, no percentages.
- Tests: `scripts/test_valmentaja_coach.py` (golden cases of the ladder and the card, then the pages in fi, en, fi-easy at 360 and 1280 px, controls 44 px, no storage write, no request). Captures (example log, not real data): `docs/audits/2026-12-11-fy9-portaat/portaat-360.png`, `portaat-1280.png`, `yksi-kerrallaan-360.png`, `yksi-kerrallaan-1280.png`.

![ladder 360 px](docs/audits/2026-12-11-fy9-portaat/portaat-360.png)
![ladder 1280 px](docs/audits/2026-12-11-fy9-portaat/portaat-1280.png)
![one at a time 360 px](docs/audits/2026-12-11-fy9-portaat/yksi-kerrallaan-360.png)
![one at a time 1280 px](docs/audits/2026-12-11-fy9-portaat/yksi-kerrallaan-1280.png)

For the teacher: texts that are in the approved plan (B 323): *Harjoittele*, Rutiini · Perus · YO-tyyli, *Seuraava tehtävä*, *Tehtävä 2 / 5*; the sentence "Väärä vastaus ei laske tasoa …" is left out as allowed. Texts that are **not** in the plan and need your reading (fi, fi-easy, en in `lang/`, keys `coach.*`): *Aloita* (`one_go`, "Start"), *Ohita* (`skip`, "Skip"), *Jatka* (`cont`, "Continue"), *n/5 oikein* (`right_n`, "n/5 right"), *Tehtävä n* (`one_more`, "Task n", after five tasks in a day). The mockup's "TASO 1" labels and the one-line level descriptions were left out (UI line: less text); the topic is chosen from a select (16 topics) instead of chips. The mockup's *Tarkista* button became *Aloita*, because the task is answered on its own page, as before. The card and the older three-task list *Seuraavaksi* can differ (the card follows the ladder); whether the list stays is the coordinator's and the teacher's decision.

Review log (69.3): pedagogy PASS and visual PASS, no Major findings. Fixed from the Minor ones: focus goes to the heading when Ohita uses up the proposals, a static `aria-live` on the card, the topic in the names of the ladder's select and links. Left as they are, for the teacher: the card's counter (*Tehtävä n / 5*, today's tasks) and the ladder's *n/5 oikein* are two different fives; *Aloita* also stands on tiers already worked on.

Bank tasks and the coach (work queue 69.7, done): every reviewed bank (`content/<lang>/FY9/pankki/`, three PASS reviews, a file in every language) has its page `<unit>-pankki.html` (`build.py build_pankki`; fi, en, fi-easy, in the languages the unit is published in; one card per task, anchor `#p-N`, the same renderers, checks and evidence log as a unit's own short tasks, key `<unit>#p-N`; a choice task's solution opens after Vastaa, a number task's after Tarkista; no new interface text). The coach's index takes the bank (`pankki.PAGES` True, `valmentaja.build`), and with it the recommendations, the heat map pack, the ladders and the library, so no link ends in a missing page (`test_pankki.py` part 6 and `test_valmentaja.py` check every href against the built pages). Setting `pankki.PAGES` False takes the banks out of the index and the pages out of the site together. `valmentaja.py check` and `report` still read every bank (drafts).
