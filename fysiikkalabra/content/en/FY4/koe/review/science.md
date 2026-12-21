VERDICT: PASS
CONTENT-HASH: 17a087b5bcb5663a

Mode: full review of the English translation (task 88.4b, round 2) against the approved Finnish exam.

## Blocking
None.

## Polish
From round 1; none affects an answer or a rubric.
- fy4-k4 c question: "Which measurement affects the result more, the uncertainty of the speed or that of the distance?" compares a measurement with an uncertainty. Better: "Which uncertainty affects the result more, that of the speed or that of the distance?"
- fy4-k5 d question: "the forces the wagons exerted on each other during coupling with each other" is hard to parse.
- fy4-k5, second common mistake: the wording does not say what the mistake is (nor does the Finnish).
- fy4-k6 b model answer: the curve is said to be below the weight line "from about 0.33 s on". The drawn curve crosses 687 N at about 0.34 s. Inherited from the approved Finnish text.

## Checked
- Change since round 1: compared with the text in the round 1 packet, the only difference outside the SVG figures is "ja" -> "and" in the fy4-k5 c substitution line; tasks.json is unchanged. The line is right: 36 000 kg · 0.60 m/s = 21 600 N·s and 21 600 N·s : 0.80 s = 27 000 N. No other untranslated Finnish word found.
- By script, fi against en: tasks.json has the same structure, points, `correct` indices, answers, units, tolerances and numbers. solutions.md has the same numbers and formulas line by line; one line only reorders 0.60 m/s and 0.80 s, with the same meaning. The SVG figures differ only in the description and one box width.
- Criteria points add up in every part; maximum 20 + 30 + 20 = 70. `practice.py check FY4/koe --lang en`: OK.
- All 19 calculated parts (k2–k7) recomputed with own formulas: all agree with tasks.json within tolerance.
- Part 1: exactly one correct option each; the distractor explanations are right.
- Friction terms: static, maximum (fully developed) static and sliding friction are used correctly; "at most mu_0 N" is kept. Energy becomes internal energy, never heat.
- `\text{}` subscripts: A, B, k, p, max and min agree; before/after, peak and plate occur only in solutions.md and are consistent there.
- Figure descriptions: physics, values and force directions match the Finnish. Judged from code and text; the pages were not rendered.
