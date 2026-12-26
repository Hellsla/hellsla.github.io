# Quality assurance: who checks what

A map, not new rules (teacher 2026-11-13). The rules are in `CLAUDE.md` (this folder's), `NOTES.md`,
`EDITORIAL_QUALITY_STANDARD.md` and `physics-guardrails.md`; the checks are in `.github/workflows/fysiikkalabra-ci.yml`
(each step's name says what it checks). Read this to find the right gate, and add a row when a gate is added.

## The gates, in the order a change meets them
| Gate | Who | Covers | Does not cover |
|---|---|---|---|
| 1. Deterministic checks | `python scripts/check_lesson.py <id>` (developer, before any review; the orchestrator runs it inside `python scripts/round.py <id>`, which also refreshes the catalog cache and runs the assessment and coverage gates (nothing of them is committed), carries, captures and packets) | lint, complete solutions, notation, LaTeX, answers, build, simulation and inquiry tests, layout at 360, 390, 768 and 1280 px (CI's browser image when Docker is available) | anything a script cannot judge |
| 2. Science review | science-reviewer (Opus) | physics and mathematics; the only judge of scientific correctness | readability, layout |
| 3. Pedagogy review | pedagogy-reviewer | whether a 16–19-year-old can learn from it, on a phone and a laptop | physics |
| 4. Visual and editorial review | visual-editorial-reviewer, from the captures | figures, graphs, mathematical typography, Finnish, presentation | physics (sent to the science reviewer) |
| 5. Publication rule | `scripts/reviews.py` | a part is built only when all three PASS for its current hash; `scope` decides who looks again, `carry` records a PASS that holds | whether the teacher agrees |
| 6. CI | `fysiikkalabra-ci` | every check of 1 in full, `reviews.py verify`, the build is deterministic (two renders equal), a page leaves the site only with a row in `docs/site-removals.tsv`, `site-preview` artifact on a pull request; a draft pull request runs only the light set and `qa` fails on it by design, a documentation-only pull request (`fysiikkalabra/docs/**` Markdown, images, HTML) runs plan and the light set only (work queue 83.1, header of the workflow); browser checks (simulations, inquiry, layout at eight widths) only for the pages `ci_scope.py` names; the job `plan` holds only that scope (the head and base builds side by side) and the job `site` makes the artifact (work queue 83.4) | pages outside the scope until the nightly full run |
| 7. Teacher | the teacher | figure approvals (`approve-figures`), presentation-only rows, plans, merging = publication | — |

The three reviewers each see only their own packet and never another's report. Automatic review never replaces the
teacher's approval of a figure, of a plan, or of a material content change: the teacher merges.

## Where each kind of content is checked
| Content | Command | Reviews | CI |
|---|---|---|---|
| FY1–FY8 lesson | `/lesson` | 2–4 for the lesson | full checks; browser checks for its pages |
| Exercise set | `/exercises` | 2–4 for the set (own hash); the page shows the last passed version | as above |
| Sovella itsenäisesti | `/practice` | 2–4 | `practice.py check` |
| Example exam | `/exam` | 2–4 | — |
| Investigation, TVT guide, course unit | `/quality-audit` | 2–4 (or the visual baseline until the first material change) | `investigations.py`, `guides.py`, `units.py` |
| Teacher figures | `/figure-fixes` | none after the teacher's approval; layout checked | `figcat.py`, layout |
| FY9 task bank (`content/<lang>/FY9/pankki/`, work queue 69) | `python scripts/pankki.py check` (files, translation parity, the 25 % picture share; the gate: `python scripts/reviews.py pankki-status`) | – | `valmentaja.py check`, `pankki.py check`, `test_pankki.py`, `reviews.py verify` |
| Routine exercise templates (`rutiinit/`, work queue 46) | `python scripts/rutiini.py check` (PR 1: generator and checks; content from PR 4; the three-review gate: `python scripts/reviews.py rutiini-status <COURSE>`, `rutiini_sivu.status`, 46.3) | `test_rutiini_selain.py` (PR 2: the page, the number format, the counters, 360 and 1280 px) | `rutiini.py check`, `rutiini_sivu.py check`, `test_rutiini.py` (46.3: fingerprint, gate, `check_i18n.py` translation check), `test_rutiini_selain.py` |
| Ahjo, Kilparobotiikka, LUMA-tutor (`jaksot/`) | — | none | their own page tests |
| TSC Flight Plan, menu, previous/next (`jaksot/transatlantic/`, 75.S2) | — | none | `test_tsc_flightplan.py` (one source, derivation, no dead links), `check_tsc_links.py` (browser, 360–1440 px) |
| Course booklets (`scripts/print_book.py`, `booklets/`, work queue 16b, 65) | `python scripts/publish_booklets.py` (all 16 into `print/`; `--publish` into `booklets/`, after the built site is current) | none; the teacher prints and checks | `test_print_book.py` (checks-2: square roots show, QR codes read from the page, page numbers, no page loses its content, boxes and their titles not split), `test_booklet_parts.py`, `test_booklet_whiten.py`; nothing checks that the published PDFs are as new as the pages |
| Presentations (`assets/shared/esitykset/`, work queue 56, 87) | — (the teacher approves content; plan `docs/audits/2026-12-13-esitykset/`) | none yet (87.7–87.13 name them per presentation) | `test_esitykset.py` in `checks-17`: static (files, no network load, alt, fi/en pairs, list), every slide and reveal state in Finnish and English at 1280 and 390 px, slide and step counts (`esitykset_tila/<deck>.json`), deep links `?lang=en#5`, language and back link, phone swipe over a scrolling box, print; the known defects of the 2026-12-13 audit are listed and counted (`known` in the same files) until fixed; `ci_scope.py` tests no lesson page for them; a known defect carries its measure, so a worse fault cannot hide under it; not checked at build level: that `build.py` copies `assets/shared/esitykset/` into `site/esitykset/` (build.py:66) The catalogue page is made from the presentations by `scripts/esitykset.py` (cards, `esitykset.json`; the previews by `scripts/esitykset_esikatselut.py` in the `site` job) and tested by `test_esitykset_katalogi.py` in `checks-17` (work queue 87.3). |
| Numeric answer fields on the built pages (work queue 117.2, QA-05) | — | `python scripts/vastauskentat.py --jobs 4` (whole site, about 20 min; `--pages`, `--shard k/n`) | the nightly and a manual run only (job `answer fields`, eight shards, about 5 min each): every field typed with the printed answer in its forms, inside and outside the tolerance, listed and typical errors, empty and non-numeric input, reload; a P0 or P1 fails the run. Choice tasks and simulation controls are not covered |
| Scripts, templates, CI | developer | none (no content hash) | unit tests; the whole site on the pull request (83.8a); `test_stagebar.py` (sticky stage bar: opaque, marked stage, panel, done timing); `test_tunnistuskaavio.py` (FY9 recognition chart: two layouts from the same rows, which one shows at each width and in print) |
| A check that must have run something (work queue 83.7, B 426/B 437) | `python scripts/ci_ran.py MIN -- <command>` (counts the `ok ` lines; fails on exit ≠ 0 or fewer than MIN); the table `docs/ci-min-tests.tsv` | none | `test_oikotiet.py` runs in checks-7 through `ci_ran.py 400` and fails itself on a missing built directory, a missing `valmentaja/fy9.json`, units that differ from `valmentaja.build()` or fewer than 400 checks (before: no fy9.json → `continue` → "all ok", exit 0); `test_ci_jobs.py` requires every command of the table to run through the wrapper with that MIN; `test_ci_ran.py` is the guard test (empty or missing input fails) |
| Whole-site test of a shared pull request and `reuse` of main (work queue 83.8a, teacher 2026-12-14, B 431/B 432) | a pull request that changes anything shared (`ci_scope.py`: `full`) tests every page before it merges; its `qa` then uploads `tested-<tree>`; the `mode` job of a push to `main` whose `HEAD^{tree}` equals that tree is `reuse` (`scripts/ci_reuse.py decide`: a passed run of this repository's own pull request, an unexpired artifact, a record that says the same tree, `pages=full`, `mode=full`), and only `mode`, `plan`, `site` and `qa` run; `qa` confirms the reuse itself and wants `mode`, `plan`, `site` passed and every other job skipped; the nightly run (01:30 UTC, automatic) and a manual run are never `reuse` | none | `test_ci_reuse.py` (decision, forged or stale proofs, every event but a push, the verdict of each mode), `test_ci_jobs.py` (reuse only on a push, every other job skipped in a reuse run, `site` and the deploy chain unchanged, the schedule is on, the artifact is recorded only after every job passed), `test_ci_scope.py`, `test_ci_scope_built.py` and `test_ci_parallel.py` (a shared change is `full`) |
| The shared build (work queue 83.4b, B 437) | `python scripts/ci_built.py verify site preview` in every job that opens the built pages: the downloaded `site/` and `preview/` are exactly the files the build job listed (SHA-256), before the first check; `qa` compares the manifests of two renders of one commit (`plan`, `build-site-b`) | none | `test_ci_built.py` (checks-2), `test_ci_jobs.py` (only plan, build-site-b and build-preview call `build.py`; every reader waits for, downloads and verifies its build) |

## Known gaps (2026-11-13; 1 and 2 narrowed 2026-11-16, work queue 5)
1. **Browser checks are scoped.** A pull request tests the pages it can change, `main` the pages its push can change
   against the last commit of `main` whose run passed (work queue 83.3), and a shared change tests the whole site there;
   the two can differ. A shared pull request tests the whole site too (83.8a), and a push of exactly its tested tree is not tested again (`reuse`). A page can be broken without any run testing it until the nightly full run (01:30 UTC; it
   replaced the weekly run, 83.3), and a red nightly run is a red `main`. After a merge, look at the run on `main`. A page whose only change is its `?v=` cache tokens is
   not counted as changed (`ci_scope.py`); a layout failure names its task, solution step and element, so a failure on
   `main` can be fixed from the log.
2. **Local runs differ from CI unless run in CI's image.** CI runs the browser checks in
   `mcr.microsoft.com/playwright/python:v<version>-noble`, the version `requirements-ci.txt` pins (`ci_env.py check`
   keeps the two equal). A session's own Chromium is another build with other fonts and measured formulas 4-9 px
   narrower (en/fy1-1 2026-11-13; fy2-3 at 360 px: 3 clipped formulas locally, 13 in the image). `python
   scripts/ci_env.py run <command>` runs a check in that image (Docker), and `check_lesson.py` does it for its layout
   checks by itself; without Docker the gap remains. In a Claude Code cloud session (root, Docker installed, daemon not
   running) `ci_env.py` starts `dockerd` itself and pulls the image through the session's proxy (about 2 GB, once per
   session; checked 2026-11-17, work queue 0d: fy2-3 at 360 px gives 5 + 3 + 5 = 13 known clipped formulas in the image),
   so no change to the environment is needed. The session's own Playwright (the cloud image has 1.63; `pip install -r
   requirements-ci.txt` gives 1.65) matters only when Docker is missing; the browser checks run in the image's 1.65.
   `round.py` also checks the session before a round: a shallow clone (which makes `reviews.py scope` answer FULL for
   "not in git history") is deepened with `git fetch --unshallow`, and a missing Python package stops it with the
   `pip install -r requirements-ci.txt` command.
3. **Reviewers share a model family.** Three independent reviews are independent in their packets, not in their blind
   spots. The teacher's own reading is the check on that, above all for new physics.
4. **Language versions.** en and fi-easy are judged by the same agents and `check_i18n.py`; no person checks them.
5. **The `jaksot/` units** (Ahjo, Dronelabra, Kilparobotiikka, LUMA-tutor) have page tests but no review gate; the
   teacher's reading is their review.
6. **Pages at the repository root** (`*.html` outside `fysiikkalabra/`) are outside this pipeline and its CI.
7. **Volume.** Unreviewed exercise sets are not shown, so nothing wrong is published, but the backlog grows when new
   tasks are written faster than they are reviewed (51 sets on 2026-11-13). Write new tasks for a course after its
   backlog is reviewed (`ROADMAP.md`).

## Overlaps worth knowing
- Layout is checked by `check_lesson.py` (360, 390, 768, 1280 px) and again by CI (eight widths): the local check is the quick filter,
  CI the gate. Do not skip the local one to save time; a CI round costs more.
- Simulation motion in the captures (work queue 93, B 445): `screenshot.py` takes the initial state of a simulation (`sim-<w>`, t0) and,
  from `scripts/sim_motion.py`, the sim running at 25, 50 and 100 % of one run (`sim-t25-<w>`, `sim-t50-<w>`, `sim-t100-<w>`, each
  row of `shots.md` with the simState numbers read at that moment; a `Motion, <w> px:` line says how the sim was driven or that nothing moved).
  The visual packet lists them with the rest. A visual reviewer who sees them does not fail with "verification incomplete" for lack of motion;
  a sim with no motion found has the note and only its initial state. `--no-motion` leaves them out; `test_sim_motion.py` tests the logic.
- Simulations on a phone (work queue 53.2): `scripts/sim_mobile.py` measures every page with a simulation at 360×740 and 390×844 (M1 the picture's
  share of the window, M2 picture, control and readout together, M3 scroll, text and touch size; `--canvas-hash` for M4); it reports and never fails
  until work queue 53.8 (`--strict`). CI runs it on the plan's 12 pages; `test_sim_mobile.py` checks the measurements on made-up pages,
  `test_sim_panel.py` the panel swap button (`sim-embed.js` `flSimPanels`).
- `reviews.py verify` in CI re-derives every carry; a carry written by hand fails there, so never write one.
- A presentation-only change (reflow, paragraphs, caption label) in `en` or `fi-easy`, cut exactly as the Finnish text, needs the visual review of the Finnish page only (`reviews.py scope` category `fi-layout`, work queue 0e; the rule awaits the teacher's approval); `check_layout.py` still runs on every language's page in CI, and a page it passes only with a warning (a known clipped formula) is reviewed in its own language.
- `reviews.py check-report <id> [--lang L] [--exercises]` (and `verify`) rejects a report with a free-form `SCOPE:` line or, in a translation, the Finnish source's hash; run it before accepting a reviewer's report (work queue 0c).

Progress transfer (work queue 80.1): `scripts/test_edistyminen.py` (CI, browser, two profiles as two devices) checks the file `ruukkilabra-edistyminen` v1: what leaves and arrives (the planned keys only), merging, the later self-assessment, the restore point, Korvaa, a task brought from another device, and that a broken, foreign, newer, malicious or oversized file changes nothing. A change to the storage key of a part that is exported (`lesson.js`, `tehty.js`, `inquiry.js`, `kortit.js`, `rutiini.js`, `valmentaja.js`) is a change to its group in `templates/edistyminen.js`.

Deleting the learning data (work queue 88.8): `scripts/test_poista.py` (CI) reads every localStorage, sessionStorage, IndexedDB and Cache Storage access in the code and fails when a key has no rule in `templates/poista.js` (remove, or keep with a reason); in a browser it checks that the button on Tietosuoja asks twice, offers the files first and deletes the learning data and nothing else, at 360 px, by keyboard and in three languages.
