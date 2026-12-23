VERDICT: PASS
CONTENT-HASH: 1ef5f890f0cc72ae

## Blocking

## Polish
- lesson.md:15 — the red LED's gap is "noin 1,9 eV" while hf at 630 nm is 1,97 eV and inquiry.json (ennuste-1, tarkistus-3) says "noin 2,0 eV" — use one value, 2,0 eV. (Minor)
- inquiry.json:306 (virhe, right option's feedback) — "mitattu kynnysjännite" is said of this chapter's data, which `source` marks as simulated — write "aineiston kynnysjännite". (Minor)

## Checked
- Read every line of the packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Recomputed: fit k = 4,054e-15 V s, b = -0,050 V, h = 6,494e-34 J s; example 6,515e-34 (-1,7 %); siirto 953,8 nm; tarkistus-2 6,675e-34; exit 3,06 V.
- Recomputed model currents at 2,20 V for six LEDs and the red curve 1,50–2,40 V: all quoted values agree; extrapolation gives 1,88 V.
- Coordinates in the SVG code of iu, sovitus and spektrit spot-checked against the data (U_k points, axis scales, LED half width 20 nm): agree.
- Forcing the line through the origin gives 6,36e-34, worse than the free fit, as the feedback says.
- Mechanism and approximations (eU_k ≈ E_g ≈ hf, offset varies between LEDs) stated in the theory.
- Experiments lock the other parameter; simState gives I; one correct option per choice.
- Figure tarkistus-2: read in figures.py only. Not done: no screenshots existed, no figure or simulation was looked at rendered, and the simulation was judged from its code.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — all numbers recompute, conditions stated.
- Dimension 6 (physics of the assessment): 5 — one right option each, feedback numbers correct.
