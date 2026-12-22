VERDICT: PASS
CONTENT-HASH: f4803935f76f20b9

## Blocking

## Polish

## Checked
- Hash f4803935f76f20b9 at the start and the end; whole packet read (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails); `git diff origin/main` of sim.js: pos, vel, meetings, CASES and simState unchanged; only drawing and `tx` (decimal sign from `format.decimal`, falls back to `{,}`) changed.
- One script recomputed every lesson and inquiry number from the task data with my own meeting solver: 12 s/36 m, 6,0 s/36 m/12 m/s, greatest gap 9 m (and 25 m in case 3), worked example 8,0 s, 64 m, 16 m/s, −2,0 s; case 1 10 s/50 m; case 4 −10 s; case 5 1,55 s and 6,45 s; transfer 8,0 s, 96 m, 24 m/s; check-2 6,0 s; retrieval 25 m. All agree with lesson-answers.py and the texts.
- Figures to scale: tilanne (36 m at 12 s), kohtaus (B 28 m, A 48 m at 16 s), kaava (x = t², crossing at 6 s/36 m), vt (equal speeds at 3,0 s, triangles 9 m each, v = 12 m/s at 6 s), esimerkki (B 76 m at 10 s).
- Sim drawing: bodies, ruler markers and graph points all use X(x)/GY(pos) from the same model; vehicles mirror with the sign of v; velocity arrow length ∝ |v|, acceleration arrow ∝ |a|, shown only when non-zero; wheel turning follows displacement; meeting rings at the solver's roots only once reached. Captures at 390 and 1280 px match case 1 and case 3 readouts (10,0 m / 70,0 m; 0,0 m / 16,0 m, gap 16,0 m).
- Experiments: tapaus locked, t varied in 0,5 s steps, so t = 8,0 s and 10 s are reachable; simState gives xA, xB, vA, gap, meetings; numeric answers 50 m and 16 m/s and the mistakes (40, 10, 6,0, 64) correct.
- Case 5 gap changes sign twice in 0…12 s (−5, +1 at 2 s, +1 at 6 s, −1,5 at 7 s): exactly one option right.
- Predictions 1–3, Etsi virhe, ei-kohtaa, check-1: one correct option each; distractor feedback physically right.
- Model box states constant acceleration, points, no friction/drag, instant acceleration; "higher line" wording follows the guardrail with the positive-direction condition.
- Explain model answers and exit ticket agree with the theory (equal speeds ≠ meeting; negative root before the start).
- Scope: FY4 uniform and uniformly accelerated straight-line motion; no later-course physics.
