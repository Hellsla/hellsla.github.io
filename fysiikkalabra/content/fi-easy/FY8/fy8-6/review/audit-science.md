VERDICT: PASS
CONTENT-HASH: b9627e0914017471

## Blocking

## Polish
- lesson.md:19 — the red LED's gap is "noin 1,9 eV" while hf at 630 nm is 1,97 eV (lesson.md:128) and inquiry.json (ennuste-1, tarkistus-3) says "noin 2,0 eV" — use 2,0 eV. (Minor)
- inquiry.json:306 (virhe, right option's feedback) — "Tämän luvun mittauksissa" is said of data that `source` marks as simulated — write "Tämän luvun aineistossa". (Minor)

## Checked
- Read every line of the fi-easy packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Recomputed: fit k = 4,054e-15 V s, b = -0,050 V, h = 6,494e-34 J s; example 6,515e-34 (-1,7 %); siirto 953,8 nm; tarkistus-2 6,675e-34; exit 3,06 V.
- Recomputed model currents at 2,20 V for six LEDs and the red curve 1,50–2,40 V: the values quoted in this version agree; extrapolation gives 1,88 V.
- Boxes: gap ratio 1,4; 500 nm gives 2,5 V; slope 4,2e-15 gives 6,7e-34.
- Simplified sentences keep the approximations (eU_k ≈ E_g ≈ hf) and the statement that the offset varies between LEDs.
- Free fit against a line forced through the origin (6,36e-34): the feedback is right.
- Experiments lock the other parameter; simState gives I; one right option per choice.
- Not done: no screenshots existed; no figure or simulation was looked at rendered. The option and task figures were not opened again for this version.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — all numbers recompute, conditions stated.
- Dimension 6 (physics of the assessment): 5 — one right option each, feedback numbers correct.
