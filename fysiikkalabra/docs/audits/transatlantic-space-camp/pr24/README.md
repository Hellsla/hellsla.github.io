# PR 2.4 (71.1): lesson 2 "Living Beyond Earth", first half (input part)

Page: `jaksot/transatlantic/jakso.json`, page `transatlantic-lesson-2.html` (nav "Lesson 2"); figures in `jaksot/transatlantic/kuvat/` (four original SVGs); link from the Flight Plan card. The second half (experiment, simulation, habitat challenge, wrap-up, exercises) is PR 2.5.

Gate (reviewer agents run by hand, packet `packet.md` written by the worker from the page source; the coordinator agreed this gate 2026-12-08):

| Review | Round 1 | Round 2 |
|---|---|---|
| Science | FAIL (M1 Earth dose caveat, 9 minors) – `science-review-round1.md` | PASS – `science-review.md` |
| Pedagogy | FAIL (3 Majors: two writing tasks, workload, activities buried) – `pedagogy-review-round1.md` | PASS – `pedagogy-review.md` |
| Visual and editorial | FAIL (heat figure: colour alone) – `visual-editorial-review-round1.md` | PASS – `visual-editorial-review.md` |

After round 2 only wording polish was done (oxygen source label, fire-risk sentence, non-breaking spaces, shorter table note); no number, figure or structure changed.

Deterministic: `check_layout.py transatlantic-lesson-2 --site` OK at 360, 390, 640, 768, 1024, 1280, 1440 and 1920 px in en and fi-easy (and the Finnish-named default page); `test_jaksot.py` passes. Screenshots at 360 and 1280 px: `lesson-2-360.png`, `lesson-2-1280.png` (full page) and `s-*-360.png`, `s-*-1280.png` (sections).

Left on purpose, for the teacher or later PRs:
- The pressed and unpressed comparison buttons look alike on a wide screen (a tick or fill cue needs shared `site.css`, so a separate shared PR).
- The Moon temperature cell can wrap inside its range on a phone.
- The Chang'e-4 original paper (Zhang and others, Science Advances 2020) was not read; the value 1.4 mSv/day comes from a secondary report and the DLR page, and the page says "indicative only". Same for the STUK split of the Finnish dose and the NASA fact-sheet values (the science reviewer checked them against memory; two NASA PDFs were fetched).
- Radiation figure for Earth is a population dose from all sources; the table and text say so.
