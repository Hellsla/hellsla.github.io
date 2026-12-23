VERDICT: PASS
CONTENT-HASH: 968b3b4deebcf585

Mode: delta review (task 88.4b, approved correction B 535) since the version passed with hash 17a087b5bcb5663a.

## Blocking
None.

## Polish
From earlier rounds; none affects an answer or a rubric.
- fy4-k4 c question: "Which measurement affects the result more, the uncertainty of the speed or that of the distance?" compares a measurement with an uncertainty. Better: "Which uncertainty affects the result more, that of the speed or that of the distance?"
- fy4-k5 d question: "the forces the wagons exerted on each other during coupling with each other" is hard to parse.
- fy4-k5, second common mistake: the wording does not say what the mistake is (nor does the Finnish).

## Checked
Delta (this round):
- `git diff` against HEAD and against the kielipariteetti branch: the only change in the English exam is fy4-k6 b, 0.33 s -> 0.34 s. LaTeX, unit and sentence are intact; the Finnish solution has the same value.
- Recomputed: 1100 N at 0.30 s to 600 N at 0.35 s crosses 687 N at 0.341 s; the drawn curve crosses the weight line at about 0.342 s. The earlier Polish item on this is resolved.
- No other mention of the crossing time in tasks.json, solutions.md or figures.json; the rubric and the answers of parts c-e do not use it. `practice.py check FY4/koe`: OK (fi, en, fi-easy).

From the earlier full review (round 2), text otherwise unchanged:
- By script, fi against en: same structure, points, `correct` indices, answers, units, tolerances, numbers and formulas.
- Criteria points add up in every part; maximum 20 + 30 + 20 = 70. `practice.py check FY4/koe --lang en`: OK.
- All 19 calculated parts (k2–k7) recomputed with own formulas: all agree with tasks.json within tolerance.
- Part 1: exactly one correct option each; the distractor explanations are right.
- Friction terms: static, maximum (fully developed) static and sliding friction are used correctly; "at most mu_0 N" is kept. Energy becomes internal energy, never heat.
- `\text{}` subscripts: A, B, k, p, max and min agree; before/after, peak and plate occur only in solutions.md and are consistent there.
- Figure descriptions: physics, values and force directions match the Finnish. Judged from code and text; the pages were not rendered.
