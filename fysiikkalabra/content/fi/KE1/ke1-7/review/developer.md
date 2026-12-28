VERDICT: DONE

- `content/fi/KE1/ke1-7/`: new `lesson.md` (theory, 7-stage example, five figures), `inquiry.json` (prediction, two experiments, three checks, optional water/sugar home measurement), `exit-ticket.json`; `meta.json` unchanged.
- `exercises/`: 20 tasks (8 + 7 + 5) with complete solutions.
- `lessons/KE1/ke1-7/`: `answers.py`, `lesson-answers.py`, `figures.py`, `sim-spec.md`.
- `assets/sims/ke1/ke1-7/sim.js`: two scales, one dot = 10²² particles.
- `tests/sims/ke1-7.json`: 18 assertions.
- `lang/fi.json`: `sims.ke1-7` block only.

`check_lesson.py ke1-7`: every line ok. The hero carries one label, "ei mittakaavassa" (teacher's instruction, against the no-text convention).

Not fixable here: `ke1/ke1-7` should join `STATIC` in `templates/sim-embed.js`; `example-names.json` has no ke1-7 name.
