# Ruukkilabra: roadmap

The order of work the teacher approved on 2026-11-13. What each item means in detail is in `docs/tyojono.md` (the
queue) and in the course plans (`FY9_PLAN.md`, `FY10_PLAN.md`, `FY14_PLAN.md`, `DRONELABRA_PLAN.md`,
`PORTAL_ARCHITECTURE.md`). This file only orders them and says what may run at the same time; how sessions share the
work is in `CLAUDE.md` at the repository root. Update it when the teacher changes the order.

## Areas
| Area | Covers | Tools |
|---|---|---|
| A. Physics content and pedagogy | lessons, exercises, Sovella itsenäisesti, example exams, MAFY notation | `/lesson`, `/exercises`, `/practice`, `/exam`; developer, science-reviewer, pedagogy-reviewer |
| B. Site, simulations, UI/UX | `scripts/`, `templates/`, `site/site.css`, simulations, CI | developer; shared files, so one change at a time |
| C. Figures and visual consistency | SVG figures, illustration audit, first visual reviews | `/figure-fixes`, `/quality-audit`; visual-editorial-reviewer; teacher approves figures |
| D. Ahjo Makerspace and new courses | `jaksot/ahjo/` (Ahjo 1–2, Dronelabra), FY9, FY10, FY14, Kilparobotiikka, LUMA-tutor | `/new-course`, the plans above; nothing is built before the teacher approves the plan |

## State on 2026-11-13
- Every FY1–FY8 lesson is reviewed. Exercise sets reviewed: FY2, FY3, FY4 (except fy4-8), FY8.
- 51 exercise sets wait for their reviews and are not shown to students: FY1 (8), fy4-8 (1), FY5 (13), FY6 (15),
  FY7 (14), each in fi, en and fi-easy (`python scripts/reviews.py status`).
- 36 published parts wait for their first visual review: the 27 FY10 investigations and 9 TVT guides
  (`python scripts/reviews.py baseline`).
- `main` was red after #528 (`test_writepad.py`, en/fy1-1 at 360 px), green again after #534.

## Order
0. Making the update work itself cheaper (queue 0, teacher 2026-11-17: next, before new course-by-course passes): one
   command for a review round (0a), short instruction files (0b), one general presentation-only review category (0c),
   CI's browser in cloud sessions (0d), visual delta in Finnish only for language-neutral changes (0e), one pass per
   course (0f, a working rule, in force at once), `site/` out of content pull requests (0g: a plan first, stops for
   the teacher's approval). 0a–0e and 0g change shared files: alone, one at a time, merged before content.
1. ~~`main` green (en/fy1-1 editor at 360 px)~~: done (#534, 2026-11-13; the failure did not recur, the test now names an overflowing element if it does).
2. ~~Exercise reviews FY1, fy4-8, FY5, FY6, FY7~~: done (#537, #555, #540, #556, #557; 2026-11-14).
3. Formulas in the data-book (taulukkokirja) form: FY5–FY8, FY10, FY14 (FY5 started 2026-11-14).
4. Fixes to the FY10 investigations and TVT guides after the audit (#536): the eight Major findings first, fy10-liukukitka
   with a science review; Minor findings in a later batch.
5. CI tooling: a way to run the browser checks in CI's container image locally, and failure messages that name the
   overflowing element. Shared files: alone, merged first.
6. Picture tasks for FY8, FY9, FY10 and FY14; table tasks for FY8 and FY9 only (teacher 2026-11-14) (queue). They add review work, so they start when step 2
   is done.
7. ~~Desktop layout: a centred text column and a margin column~~: dropped (teacher 2026-11-14 chose option B: the
   38 rem column stays and the figure rows are fixed, step 11 U3).
8. Misconception as its own component in Teoria: the component once, then content chapter by chapter, each with
   all three reviews.
9. Example exams for FY7 and FY8 (`/exam`). FY8 can start any time; FY7 after its exercise reviews (step 2).
10. Simulation interface (queue 10, `docs/audits/2026-11-14-simulaatioiden-kayttoliittyma.md`): PR 1–PR 5 in order,
    pilots stop for the teacher's approval. Shared files: alone, one at a time, merged before content.
11. Task view and theory layout (queue 11, teacher 2026-11-14): U4 first, as soon as no other shared change is open;
    then U1, U2, U3, which start only after step 10's PR 1–PR 5 are merged (same `site.css`, `lesson.js`). Shared
    files: alone, one at a time, merged before content. No new interface text without the teacher's permission.
11b. FY9 adaptive exam coach (queue 11b, `docs/FY9_ADAPTIVE_PLAN.md`, teacher approved 2026-11-14): PR 1 (YTL facts)
    any time; the shared PR 2–8 one at a time after step 10's PR 1–PR 5 and step 11's U1.
12. Targeted content corrections in FY3–FY8 (queue 12, teacher 2026-11-14, `docs/audits/2026-11-14-kohdennetut-sisaltokorjaukset.md`):
    thirteen small fixes to reviewed content, delta reviews of the changed passages only, one pull request.
17. Development without logins (queue 17, teacher 2026-11-15, `docs/audits/2026-11-15-kehitys-ilman-kirjautumista.md`,
    decisions K1–K9): offline use and installing (17a), the whole work in one file (17b), recognising common mistakes in
    numeric tasks (17c), spaced review of the concept cards (17d), a class summary on the grading page (17e), indexes
    and search (17f). Order: 17a PR 1–2, 17b PR 1, 17f PR 1–2, 17c PR 1, 17e, 17d PR 1, then 17f PR 3, 17a PR 3,
    17b PR 2; 17c PR 2 course by course with content changes, 17d PR 2 after queue 11b PR 4. Nearly every part changes
    shared files, so one at a time. The order is a proposal that the teacher approves by merging this pull request.
18. Proofreading corrections in FY1–FY9 (queue 18, teacher 2026-11-15, `docs/audits/2026-11-15-oikoluku.md`,
    decisions P1–P9): every chapter, course by course, no pilot stop; delta reviews of the changed passages only. The
    shared part (curriculum, glossary, rules, `physics_phrases.py`) goes with step 8m and merges first; each course
    starts once 8m and that course's clipped-formula fixes (5d) are on main.
13. English concept cards for FY6 and FY8 (queue: later, the teacher's decision; teacher 2026-11-15: after step 18 and before the final review, step 15).
15. Editorial final review of FY1–FY8 (queue 15, teacher 2026-11-14): after steps 17, 18 and 13 and every other step except 14 and the booklets (teacher 2026-11-15); a report first, course by course, with verified
    errors, possible problems and optional improvements apart; no source changes until the teacher has read it.
24. New figures on the site (queue 24, teacher 2026-11-19; 662 figures approved 15–18.11): part 1 (the shared pipeline
    change and the FY2 pilot, alone, stops for the teacher's approval) right after queue 23 (process page) and before
    queue 0g PR 2; parts 2–11 (FY1, FY3–FY10, FY14) one module at a time after part 1, alongside the shared items that
    follow; the teacher looks at each module once on the finished page and merges. Before the booklets (step 16).
14. Ahjo and LUMA-tutor onto the shared unit template (`jaksot.py` blocks, as Kilparobotiikka). Shared files,
    so alone. Teacher 2026-11-15: just before the booklets (step 16).
16. Last (teacher 2026-11-14; after steps 17 and 18, teacher 2026-11-15: no proofreading after the booklets): printed A5 booklets for FY1–FY8 in the current compact layout (`print_book.py --publish`): FY1–FY4 again, FY5–FY8
    new; each course after its data-book formulas (step 3) are merged.
25. After the booklets (teacher 2026-11-20): an individual learning path, pilot in FY1, entirely in the browser: a short
    pre-test on typical misconceptions recommends a route (review first / core tasks / challenges); no server, login or
    student data. Planned first in a Claude project and approved by the teacher; a teacher view is a separate project.
80. Progress export, import and transfer between devices (queue 80, teacher 2026-12-12, B 374, `docs/audits/2026-12-12-edistyminen-vienti-tuonti/`): 80.1 PR A the progress file `ruukkilabra-edistyminen` (Lataa/Tuo varmuuskopio on a module's progress area and Tietosuoja; shared, alone: `templates/siirto.js` core for the teacher's tools too (queue 79), `templates/edistyminen.js`, `ruukkilabra:tuotu`, `test_edistyminen.py`); 80.2 PR B the QR transfer, only after PR A is merged.

81. **Ehdotus, odottaa opettajan hyväksyntää** (Kiviruukki CSI, opettaja 2026-12-12, työjono 81; suunnitelma `docs/audits/2026-12-12-csi-suunnittelu/`, erityisesti `D5`):
    uusi paikallinen opintojakso (suunniteltu 2 op, 23 × 75 min, vahvistettava). Vaihe A (suunnittelu, 81.0a–d) on docs-PR:issä; vaihe B (pilotti: CSI-etusivu, polku, CSI.01, CSI.03, CSI.07, CSI.09, tutkintakansio) alkaa vasta hyväksynnän
    jälkeen: ensin yksi jaettu PR (rekisteririvi, `units.py`, CI-portit, "ei avainta" -vartija), sitten teema ja sisältö; jaetut muutokset yksin eivätkä samaan aikaan 80.1, 52.1, 58.1, 79.1b tai TSC:n jaettujen PR:ien kanssa.
    Sijoitus: kohdan 25 jälkeen alueeseen D; ei häiritse FY9:ää, TSC:tä, Ahjo 79:ää eikä edistymisen vientiä (80). Ratkaisuavain ei koskaan repoon.

Area D waits for the teacher's decision on which plan (FY10, Dronelabra, others) is approved for building.

## In parallel
At most three worker sessions, each on a different course or area:
- now, once `main` is green: FY1 exercises, FY5 exercises, FY10 visual audit;
- not with anything else: step 5 and any other change to shared files;
- one after another: two items on the same course.
